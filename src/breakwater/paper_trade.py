"""Paper trading over monitored-slice signals.

Open paper positions persist between runs. Each run marks positions against
the latest completed bar: an MAE-calibrated ATR stop, a trailing stop, a
horizon/time stop or a hard age cap closes the position, and the realised
result is logged, journaled and fed back into the slice book so decay gates
see honest paper results.

Exit policy (changed 2026-09-29): the fixed +2R target is RETIRED by
default. The prospective counterfactual ledger measured five alternative
exit policies over 303 comparisons and all five beat the live 2R policy;
the best, `no_target_trail_1r`, by +145.94 ZAR. See the TARGET_ENABLE /
PAPER_MAX_BARS / SLICE_GAP_RESPECT_R_GATE block below for the numbers and
the reasoning. Set BREAKWATER_PAPER_TARGET_ENABLE=1 to restore the target.

Paper is simulation only: it holds at most one position per kind (SPOT,
PERP) so evidence accumulates in both markets. The live-account mandate
(one position) is untouched.

Entry-side guards inherited from the predecessor system's lessons:
- book-only: only slices present in the monitored book are paper-traded;
  unvalidated fallback signals (big-wave) are research-only;
- falling-knife guard: a signal whose latest price has moved adversely
  beyond min(1.0 ATR, 2 percent) of the signal close is skipped;
- winner-capture premium: the reference entry is raised by
  min(0.25 ATR, 1 percent) for longs (lowered for shorts) so modest
  follow-through can fill instead of only adverse moves;
- through-target guard: the mirror of the falling-knife guard — a signal
  whose +2R target has already printed is not an entry, because the move
  it was trying to capture is already gone (see "Re-entry accounting"
  below the guards);
- one entry per signal: a signal_id may open at most one position, so a
  re-emitted signal cannot pay the same trade out repeatedly;
- fail-open visibility: every skipped entry is journaled with its reason
  (adverse / no_price / regime / not_book / reentry / through_target)
  instead of vanishing silently;
- immortal-trade guard: positions whose pair data has gone missing for
  more than 24 consecutive bars are closed at entry with fees, so no
  paper position lives forever on vanished data.

Optional trailing (profit-protection) feature (ON by default):
- A trailing stop can ratchet in the favorable direction once the position
  has moved +ACTIVATE_R in your favor (measured in R = initial risk).
- The trailing stop sits TRAIL_DISTANCE_R behind the best price seen.
- If enabled, a stop can become a profitable exit (so "stop" can be a win).

Horizon alignment (IMPORTANT):
If a position carries `horizon_bars` (>0), a thesis that never reached +1R
exits at the bar close once that many bars have elapsed (stop still wins
intrabar). A trade that has already made +1R (R-gate) is NOT horizon-cut:
the trail ratchets the stop and decides the exit, bounded only by
PAPER_MAX_BARS. Horizon is a loser timer, not a winner cap. The same
applies to the per-slice gap monitor (SLICE_GAP_RESPECT_R_GATE). Disable
the whole R-gate with BREAKWATER_PAPER_R_GATE=0.

Migration (IMPORTANT):
Legacy open positions may predate `horizon_bars`/`regime` persistence. Each
cycle we load slice -> horizon from the monitored book (book_path) and
backfill any positions with missing/zero horizon, and any missing regime.

Evidence quality fixes:
- Cooldown feedback is STOP-OUT only: only stop/trail_stop/stale_data passes stopout=True.
- Diversified sampling: prefer under-sampled slices and cap open positions per slice.
- Truth metric: we preserve `outcome` (directional) and log `pnl_outcome` (after fees).
  Lifecycle feedback is based on pnl_outcome.
"""

from __future__ import annotations

import csv
import fcntl
import gzip
import json
import os
import shutil
import tempfile
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from functools import wraps
from pathlib import Path

from breakwater.costs import perp_round_trip_bps, spot_round_trip_decimal
from breakwater.hip3 import hip3_in_market_session, hip3_slice_market_class
from breakwater.hip3_breaker import update_breaker_state
from breakwater.monitor import SliceSignal, regime_of
from breakwater.paper_counterfactual import (
    advance_counterfactuals,
    append_counterfactual_rows,
    attach_actual_closures,
    counterfactual_summary,
    read_counterfactual_trackers,
    sync_open_positions,
    write_counterfactual_trackers,
)
from breakwater.research_lifecycle import (
    _strip_horizon_suffix,
    apply_signal_feedback,
    memory_path_for,
    read_book,
    read_memory,
    reconcile_paper_stats_from_log,
)

PAPER_LOG_HEADERS = [
    "closed_at",
    "signal_id",
    "pair",
    "kind",
    "slice_id",
    "side",
    "entry_price",
    "exit_price",
    "stop_price",
    "notional_zar",
    "pnl_zar",
    "outcome",        # directional label (legacy)
    "bars_held",
    "exit_reason",
    "entry_guard",
    "regime",
    "pnl_outcome",    # NEW: after-fee truth label (appended to avoid misalignment)
    # Stop tightness diagnostics (entry-time, stable even if trailing later changes stop_price).
    "atr",
    "stop_atr_mult",
    "risk_fraction",
    # Prospective excursion/R diagnostics (legacy rows migrate with blanks).
    "initial_stop_price",
    "peak_price",
    "trough_price",
    "mfe_r",
    "mae_r",
    "gross_r",
    "fee_zar",
    "net_r",
    "excursion_ordering",
    "exit_bar_start",
    # Which exit policy governed this trade (see exit_policy_id). Legacy rows
    # migrate blank, which is what makes them excludable: evidence gathered
    # under the retired 2R target must not be counted toward a gate decision
    # about the policy that replaced it.
    "exit_policy",
]

# Retained even though target exits are OFF by default (see TARGET_ENABLE):
# the through-target ENTRY guard is keyed off this multiple, and refusing to
# chase a move that has already run +2R is a "don't buy what's gone" guard
# in its own right, independent of where the trade is exited.
TARGET_R_MULTIPLE = Decimal("2")
TIME_STOP_BARS = int(os.getenv("BREAKWATER_PAPER_TIME_STOP_BARS", "20"))
MISSING_BARS_EXIT = 24

MAX_PAPER_POSITIONS = int(os.getenv("BREAKWATER_PAPER_MAX_POSITIONS", "6"))
MAX_PAPER_POSITIONS_PER_KIND = int(os.getenv("BREAKWATER_PAPER_MAX_POSITIONS_PER_KIND", "3"))
MAX_PAPER_POSITIONS_PER_SLICE = int(os.getenv("BREAKWATER_PAPER_MAX_POSITIONS_PER_SLICE", "1"))
# The HIP-3 sub-pool (default 6 seats) gets a tighter per-slice cap so one
# edge cannot occupy half the pool: five correlated positions on one slice
# is one bet in six costumes. 0 disables new HIP-3 entries (kill switch).
HIP3_MAX_POSITIONS_PER_SLICE = int(os.getenv("BREAKWATER_HIP3_MAX_POSITIONS_PER_SLICE", "3"))
# Entry close-buffer for session-restricted HIP-3 classes: deny new entries
# with less than this many minutes left before the session closes. Module
# constant on purpose - not an env knob (this project rejects config bloat).
HIP3_ENTRY_CLOSE_BUFFER_MIN = 30
OLD_PAPER_SEATS = max(0, int(os.getenv("BREAKWATER_PAPER_OLD_SEATS", "5")))
FAT_PAPER_SEATS = max(0, int(os.getenv("BREAKWATER_PAPER_FAT_SEATS", "10")))

ADVERSE_ATR_MULT = Decimal("1.0")
ADVERSE_CAP_BPS = Decimal("200")

# Stop-fill slippage. Live protection is an exchange-side stop-limit with a
# 2% band (risk.py), so the fill lands near the stop, not at the bar close -
# but not AT the stop either: the trigger is a trade through the level and
# the fill is the next liquidity. Paper used to fill every stop and trail
# at exactly the stop price (gross_r == -1.0000 on all 60 October stops).
# This applies an adverse offset of STOP_SLIP_BPS to stop and trail fills,
# bounded by the bar's own extreme so a fill is never worse than a price
# that printed. 0 restores the exact-stop fill. Logged implicitly: the row's
# exit_price differs from stop_price by the slip.
STOP_SLIP_BPS = Decimal(os.getenv("BREAKWATER_PAPER_STOP_SLIP_BPS", "15"))
PREMIUM_ATR_MULT = Decimal("0.25")
PREMIUM_CAP_BPS = Decimal("100")

# ── Re-entry accounting ────────────────────────────────────────────────────
# A signal is one decision, not a recurring coupon, and the ledger was treating
# it as one. Measured on committed state (2026-09-24): 251 counted closes came
# from only 208 distinct signal_ids, and the 43 duplicate closes carried
# +387.65 of the +474.64 lifetime P&L. The worst case was LINKZAR
# `feat_close_pos_ma:1:LONG:h24`, whose signal `0be56cd44780fb6e` closed 28
# times over three days — every one entered at 160.39, every one an exact +2R
# target at 166.003650, every one "held" for a single bar — while the market
# was already trading ~3.5 percent above that entry. Deduplicated to one close
# per signal the spot lane is +13.50 ZAR, not +398.78.
#
# Two guards, because there are two distinct lies in that record:
#   ONE_ENTRY_PER_SIGNAL  the same signal_id must not open a second position
#                         after the first one closed (the 28x LINKZAR coupon);
#   THROUGH_TARGET_GUARD  an entry whose +2R target has already printed is not
#                         an entry, it is a filled trade booked at a price the
#                         market left hours ago. This is the exact mirror of the
#                         inherited falling-knife guard: that one refuses to buy
#                         after an adverse move, this one refuses to buy after
#                         the move the trade was trying to capture.
#
# Resolved below ``_env_bool`` rather than here so a bare import cannot trip on
# definition order.
ONE_ENTRY_PER_SIGNAL_DEFAULT = "1"
THROUGH_TARGET_GUARD_DEFAULT = "1"

# Per-slice gap monitor: if an open position's slice has not produced a signal
# in this many bars of price data, force-close at the latest close.
# Disabled by default (0): counterfactual control (no_target_trail_1r) measured
# a -27.37 ZAR drag across 45 notarget_trail1r slice_gap exits (-11.00 post-11-16).
SLICE_GAP_BARS = int(os.getenv("BREAKWATER_PAPER_SLICE_GAP_BARS", "0"))

# Book cap: only the top N distinct slices (ranked by mean return, then P&L)
# are eligible for new entries each cycle.  Slices already holding an open
# position are always allowed so we never strand a live trade.  This prevents
# the book from bloating to 48+ stale slices that dilute capital across dead
# edges.  Set to 0 to disable.
MAX_BOOK_SLICES = int(os.getenv("BREAKWATER_PAPER_MAX_BOOK_SLICES", "20"))

# Cluster cap: at most N NEW native entries per (kind, side) per cycle. The
# book fires the same direction on BTC/ETH/XRP/SOL in the same hour when the
# market moves together; measured 2026-10-01..31, entries opened in an hour
# with >=2 entries lost -135 ZAR over 109 trades, solo entries -26 over 111,
# and seven single hours with >=3 simultaneous stops were 42% of all stop
# losses. One such cluster is one bet at 3-4x size that the per-pair hold
# rule cannot see. Candidates are already ranked (fat by mean, then
# incumbents by paper P&L), so the cap keeps the best-ranked signal per
# direction and journals the rest as ``cluster_cap``. HIP-3 has its own
# pool and is exempt. 0 disables.
MAX_ENTRIES_PER_CYCLE_PER_SIDE = int(os.getenv("BREAKWATER_PAPER_MAX_ENTRIES_PER_CYCLE_PER_SIDE", "1"))


def _env_bool(name: str, default: str = "0") -> bool:
    value = str(os.getenv(name, default)).strip().lower()
    return value in {"1", "true", "yes", "y", "on"}


# Re-entry accounting switches (see "Re-entry accounting" above).
ONE_ENTRY_PER_SIGNAL = _env_bool(
    "BREAKWATER_PAPER_ONE_ENTRY_PER_SIGNAL", ONE_ENTRY_PER_SIGNAL_DEFAULT
)
THROUGH_TARGET_GUARD = _env_bool(
    "BREAKWATER_PAPER_THROUGH_TARGET_GUARD", THROUGH_TARGET_GUARD_DEFAULT
)


def _env_decimal(name: str, default: str) -> Decimal:
    raw = os.getenv(name, default)
    try:
        return Decimal(str(raw))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal(default)


# Round-trip execution cost in bps (entry + exit), charged once per closed
# trade. Quote-aware for VALR spot (see breakwater.costs):
#   Fiat quote (BTCZAR): 70 bps. Crypto quote (BTCUSDT): 20 bps.
#   Hyperliquid perp: 9 bps.
SPOT_FEE_BPS = _env_decimal("BREAKWATER_SPOT_FEE_BPS", "70")
PERP_FEE_BPS = _env_decimal("BREAKWATER_PERP_FEE_BPS", "9")


def _position_fee_bps(position: dict) -> Decimal:
    if str(position.get("kind") or "").upper() == "PERP":
        return Decimal(str(perp_round_trip_bps()))
    return spot_round_trip_decimal(str(position.get("pair") or ""))


# ── Exit policy: no_target_trail_1r (adopted 2026-09-29) ──────────────────
# The paper engine used to exit every winner at a fixed +2R target. The
# prospective counterfactual ledger (localdata/research/paper_counterfactuals
# .json, tracked bar-by-bar by breakwater.paper_counterfactual, never
# retrofitted) measured five alternative exit policies against that actual
# over 303 comparisons:
#
#   no_target_trail_1r   +192.50 ZAR   delta vs actual  +145.94   <- adopted
#   target_3r_trail_1r   +126.00 ZAR   delta vs actual   +89.27
#   target_4r_trail_1r   +105.66 ZAR   delta vs actual   +68.93
#   target_2r_trail_1r    +94.40 ZAR   delta vs actual   +61.75
#   no_target_trail_2r   +113.85 ZAR   delta vs actual   +28.90
#
# Every alternative beat the live policy. The fixed 2R target was capping
# winners while the MAE stop ran losers to the full stop distance: lifetime
# the stop bucket was -214.05 ZAR over 56 trades with ZERO wins, against
# +561.30 over 65 targets. Capping the right tail while leaving the left
# tail uncapped is the shape the counterfactual priced.
#
# The adopted policy is exactly the measured one:
#   - no fixed profit target (TARGET_ENABLE=0);
#   - keep the MAE-calibrated initial stop;
#   - once the trade banks +1R (the R-gate), trail the stop TRAIL_DISTANCE_R
#     behind the best price seen and suppress the horizon/time exit, so the
#     trail — not a timer and not a fixed cap — decides where a winner ends;
#   - a hard PAPER_MAX_BARS cap so a trailing winner cannot become immortal
#     (the counterfactual applied the same 120-bar cap).
#
# TARGET_ENABLE=1 restores the old +2R exit. The `target_2r_trail_1r` shadow
# policy stays in paper_counterfactual.POLICIES, so the retired policy keeps
# being measured against the new default and the comparison simply runs in
# the opposite direction from here on.
TARGET_ENABLE = _env_bool("BREAKWATER_PAPER_TARGET_ENABLE", "0")

# Hard cap on how long any paper position may live. Without a target, an
# R-gated winner rides the trail with its horizon suppressed; this bounds
# that. Matches paper_counterfactual.advance_counterfactuals(max_bars=120).
# 0 disables the cap.
PAPER_MAX_BARS = int(os.getenv("BREAKWATER_PAPER_MAX_BARS", "120"))

# Trailing feature flags: ON by default. Activate at +0.75R (faster breakeven
# ratchet) and trail at 1.0R distance. This converts many stop-losses into
# small wins or breakeven exits. NOTE: for a position carrying horizon_bars>0
# (every book slice) the trail only engages once the R-gate is on, so the
# effective activation there is +1R and TRAIL_ACTIVATE_R only governs
# horizon-less positions. That is deliberate: it keeps the live policy
# identical to the measured no_target_trail_1r shadow, which ratchets only
# after mfe >= 1R.
TRAIL_ENABLE = _env_bool("BREAKWATER_TRAIL_ENABLE", "1")
TRAIL_ACTIVATE_R = _env_decimal("BREAKWATER_TRAIL_ACTIVATE_R", "0.75")
TRAIL_DISTANCE_R = _env_decimal("BREAKWATER_TRAIL_DISTANCE_R", "1.0")
TRAIL_IGNORE_TIME_STOP = _env_bool("BREAKWATER_TRAIL_IGNORE_TIME_STOP", "1")

# Let winners win: horizon is a loser timer. Default ON.
R_GATE_ENABLE = _env_bool("BREAKWATER_PAPER_R_GATE", "1")
R_GATE_SUPPRESS_R = _env_decimal("BREAKWATER_PAPER_R_GATE_R", "1.0")

# The per-slice gap monitor force-closes a position whose slice has gone
# quiet. Without a profit target that timer would become the de-facto winner
# cap — the exact failure the counterfactual just priced out — and the
# shadow policies never modelled a slice_gap exit at all. So a position that
# has already banked the R-gate is left to its stop/trail, consistent with
# "planned exits are loser timers". 0 restores unconditional gap closure.
SLICE_GAP_RESPECT_R_GATE = _env_bool("BREAKWATER_PAPER_SLICE_GAP_RESPECT_R_GATE", "1")


def _read_positions_with_error(path: Path) -> tuple[list, str | None]:
    if not path.exists():
        return [], None
    try:
        payload = json.loads(path.read_text())
    except OSError:
        return [], "unreadable"
    except json.JSONDecodeError:
        return [], "invalid_json"
    if not isinstance(payload, list):
        return [], "unsupported_schema"
    return payload, None


def read_positions(path: Path) -> list[dict]:
    positions, _ = _read_positions_with_error(path)
    return positions


def write_positions(path: Path, positions: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(file_descriptor, "w") as handle:
            json.dump(positions, handle, indent=2, sort_keys=True)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


@contextmanager
def _paper_cycle_lock(positions_path: Path):
    """Serialize paper position read/modify/write cycles on this host."""
    positions_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = Path(f"{positions_path}.lock")
    with lock_path.open("a+") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _serialized_paper_cycle(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        positions_path = kwargs.get("positions_path")
        if positions_path is None:
            raise TypeError("run_paper_cycle requires positions_path")
        with _paper_cycle_lock(Path(positions_path)):
            return function(*args, **kwargs)

    return wrapper


def _position_validation_error(position) -> str | None:
    if not isinstance(position, dict):
        return "not_an_object"
    for key in ("signal_id", "pair", "kind", "slice_id", "side"):
        if not str(position.get(key) or "").strip():
            return f"missing_{key}"
    if str(position["kind"]).upper() not in {"SPOT", "PERP"}:
        return "invalid_kind"
    if str(position["side"]).upper() not in {"BUY", "SELL"}:
        return "invalid_side"

    numeric_fields = ["entry_price", "stop_price", "notional_zar"]
    numeric_fields.extend(
        key
        for key in ("initial_stop_price", "peak_price", "trough_price")
        if position.get(key) is not None and position.get(key) != ""
    )
    parsed: dict[str, Decimal] = {}
    for key in numeric_fields:
        try:
            value = Decimal(str(position[key]))
        except (InvalidOperation, KeyError, TypeError, ValueError):
            return f"invalid_{key}"
        if not value.is_finite():
            return f"invalid_{key}"
        parsed[key] = value
    if parsed["entry_price"] <= 0:
        return "nonpositive_entry_price"
    if parsed["stop_price"] <= 0:
        return "nonpositive_stop_price"
    if parsed["notional_zar"] < 0:
        return "negative_notional_zar"
    last_processed = str(position.get("last_processed_bar_start") or "").strip()
    if last_processed:
        try:
            datetime.fromisoformat(last_processed.replace("Z", "+00:00"))
        except ValueError:
            return "invalid_last_processed_bar_start"
    return None


def _quarantine_positions(path: Path, invalid: list[tuple[object, str]], now: datetime) -> None:
    if not invalid:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    records = []
    if path.exists():
        try:
            payload = json.loads(path.read_text())
            if isinstance(payload, list):
                records = payload
        except (OSError, json.JSONDecodeError):
            records = []
    records.extend(
        {
            "quarantined_at": now.isoformat(),
            "reason": reason,
            "position": position,
        }
        for position, reason in invalid
    )
    write_positions(path, records[-100:])


def _migrate_log_header(path: Path) -> None:
    """Rewrite a log file whose header predates the current columns.
    Idempotent: a file with the current header is left untouched.
    """
    with path.open(newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration:
            return
        if header == PAPER_LOG_HEADERS:
            return
        rows = list(reader)
    width = len(PAPER_LOG_HEADERS)
    migrated = [PAPER_LOG_HEADERS]
    for row in rows:
        if len(row) > width:
            row = row[:width]
        migrated.append(row + [""] * (width - len(row)))
    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(file_descriptor, "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerows(migrated)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------
# Ledger layout
#
# ``paper_trade_log.csv`` is the committed source of truth for realised paper
# PnL and is read by every gate (lane_gate, promotion_evidence, live_readiness,
# hip3_research, daily print).  All of those filter to outcome in {win, loss}.
#
# Skip/guard rows ("fail-open visibility: every skipped entry is journaled")
# are ~6k/day and were 99.85% of the file; at ~1 MB/day it was going to hit
# GitHub's 100 MB blob limit and break commit_state.sh.  They now live beside
# the ledger in ``paper_skip_log/YYYY-Www.csv`` (ISO week); when a new week
# opens, older weeks are gzipped in place (~12x).  The open week stays plain
# CSV on purpose: git delta-compresses appended text well, whereas a gzip
# that changes hourly would store a fresh blob every commit.  Nothing reads
# skips for a decision, so the ledger readers are unchanged;
# ``iter_paper_log(include_skips=True)`` exists for the full journal.
# ---------------------------------------------------------------------------

SKIP_LOG_DIRNAME = "paper_skip_log"
SKIP_OUTCOMES = frozenset({"skipped"})


def skip_log_dir(log_path: Path) -> Path:
    return log_path.parent / SKIP_LOG_DIRNAME


def _period_key(closed_at: str) -> str:
    """ISO-week bucket, e.g. ``2026-W42``; falls back to the current week."""
    text = str(closed_at or "").strip()
    stamp = None
    if len(text) >= 10:
        try:
            stamp = datetime.fromisoformat(text[:10])
        except ValueError:
            stamp = None
    if stamp is None:
        stamp = datetime.now(timezone.utc)
    year, week, _ = stamp.isocalendar()
    return f"{year}-W{week:02d}"


def skip_log_path(log_path: Path, closed_at: str = "") -> Path:
    return skip_log_dir(log_path) / f"{_period_key(closed_at)}.csv"


def _compress_stale_skip_logs(directory: Path, keep: Path) -> None:
    """Gzip every plain skip file except ``keep`` (the open period)."""
    for plain in sorted(directory.glob("*.csv")):
        if plain == keep:
            continue
        packed = plain.with_suffix(".csv.gz")
        if packed.exists():
            # Both exist only if a previous run died between steps; the
            # plain file is the newer one, so re-pack it.
            packed.unlink()
        tmp = packed.with_name(packed.name + ".tmp")
        try:
            with plain.open("rb") as src, gzip.open(tmp, "wb", compresslevel=6) as dst:
                shutil.copyfileobj(src, dst)
            os.replace(tmp, packed)
            plain.unlink()
        except OSError:
            try:
                tmp.unlink()
            except OSError:
                pass
            # Leave the plain file; the next rollover will try again.
            return


def _append_csv_row(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    if exists:
        _migrate_log_header(path)
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=PAPER_LOG_HEADERS)
        if not exists:
            writer.writeheader()
        writer.writerow(row)
        handle.flush()


def append_log(path: Path, row: dict) -> None:
    """Append one decision row; skip/guard rows are routed to the monthly
    sidecar so the committed ledger only carries trades."""
    if str(row.get("outcome") or "") in SKIP_OUTCOMES:
        target = skip_log_path(path, str(row.get("closed_at") or ""))
        new_period = not target.exists()
        _append_csv_row(target, row)
        if new_period:
            _compress_stale_skip_logs(target.parent, keep=target)
        return
    _append_csv_row(path, row)


def rotate_skips_out_of_log(path: Path) -> int:
    """One-time, idempotent split of an old mixed ledger.

    Streams ``path``; skip rows are appended to their weekly sidecar files,
    the ledger is atomically rewritten with only the remaining rows.  Returns
    the number of rows moved.  On a ledger that is already trade-only this is
    a single read of a ~100 KB file.
    """
    if not path.exists():
        return 0
    _migrate_log_header(path)
    moved = 0
    kept: list[dict] = []
    buckets: dict[str, list[dict]] = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if str(row.get("outcome") or "") in SKIP_OUTCOMES:
                buckets.setdefault(_period_key(str(row.get("closed_at") or "")), []).append(row)
                moved += 1
            else:
                kept.append(row)
    if not moved:
        return 0

    directory = skip_log_dir(path)
    directory.mkdir(parents=True, exist_ok=True)
    periods = sorted(buckets)
    for period in periods:
        target = directory / f"{period}.csv"
        packed = target.with_suffix(".csv.gz")
        # If this period was already packed, append into a plain file and let
        # the compressor fold it: simplest correct path for a re-run.
        if packed.exists():
            with gzip.open(packed, "rt", newline="") as handle:
                existing = list(csv.DictReader(handle))
            packed.unlink()
            with target.open("w", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=PAPER_LOG_HEADERS)
                writer.writeheader()
                writer.writerows(existing)
        exists = target.exists()
        with target.open("a", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=PAPER_LOG_HEADERS)
            if not exists:
                writer.writeheader()
            writer.writerows(buckets[period])
            handle.flush()

    # Rewrite the ledger with trades only, atomically.
    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(file_descriptor, "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=PAPER_LOG_HEADERS)
            writer.writeheader()
            writer.writerows(kept)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise

    # Only the newest period stays plain.
    _compress_stale_skip_logs(directory, keep=directory / f"{periods[-1]}.csv")
    return moved


def iter_paper_log(path: Path, *, include_skips: bool = False):
    """Yield ledger rows, optionally followed by the skip journal (oldest
    period first, gz or plain)."""
    if path.exists():
        with path.open(newline="") as handle:
            yield from csv.DictReader(handle)
    if not include_skips:
        return
    directory = skip_log_dir(path)
    if not directory.exists():
        return
    files = sorted(directory.glob("*.csv*"), key=lambda p: p.name.split(".")[0])
    for file in files:
        if file.suffix == ".gz":
            with gzip.open(file, "rt", newline="") as handle:
                yield from csv.DictReader(handle)
        else:
            with file.open(newline="") as handle:
                yield from csv.DictReader(handle)


def append_cooldown(path: Path, entry: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    journal = []
    if path.exists():
        try:
            journal = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            journal = []
    if not isinstance(journal, list):
        journal = []
    journal.append(entry)
    journal = journal[-200:]
    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(file_descriptor, "w") as handle:
            json.dump(journal, handle, indent=2, sort_keys=True)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


def _paper_size(
    signal: SliceSignal,
    policy,
    usdc_zar: Decimal,
    *,
    risk_zar: Decimal | None = None,
    notional_cap_zar: Decimal | None = None,
) -> Decimal:
    risk_fraction = abs(signal.entry_price - signal.stop_price) / signal.entry_price
    if risk_fraction <= 0:
        return Decimal(0)
    budget = policy.risk_per_trade_zar if risk_zar is None else risk_zar
    if budget <= 0:
        budget = policy.risk_per_trade_zar
    # Flat mode is bounded by the mandate's absolute notional cap; equity
    # mode passes a cap that scales with equity so the position compounds.
    cap = notional_cap_zar if notional_cap_zar is not None else policy.max_position_notional_zar
    notional_zar = min(budget / risk_fraction, cap)
    # Hyperliquid's native minimum order value is 10 USDC.
    if signal.kind == "PERP" and usdc_zar > 0 and notional_zar / usdc_zar < Decimal("10"):
        return Decimal(0)
    return notional_zar


def _trade_excursion_diagnostics(
    *,
    side: str,
    entry: Decimal,
    initial_stop: Decimal,
    peak: Decimal,
    trough: Decimal,
    exit_price: Decimal,
    notional_zar: Decimal,
    fee_zar: Decimal,
    pnl_zar: Decimal,
) -> dict:
    risk_distance = abs(entry - initial_stop)
    risk_zar = (
        notional_zar * risk_distance / entry
        if entry > 0 and risk_distance > 0
        else Decimal(0)
    )
    if risk_distance > 0:
        mfe_r = (
            (peak - entry) / risk_distance
            if side == "BUY"
            else (entry - trough) / risk_distance
        )
        mae_r = (
            (entry - trough) / risk_distance
            if side == "BUY"
            else (peak - entry) / risk_distance
        )
        gross_r = (
            (exit_price - entry) / risk_distance
            if side == "BUY"
            else (entry - exit_price) / risk_distance
        )
    else:
        mfe_r = mae_r = gross_r = Decimal(0)
    net_r = pnl_zar / risk_zar if risk_zar > 0 else Decimal(0)
    return {
        "initial_stop_price": str(initial_stop),
        "peak_price": str(peak),
        "trough_price": str(trough),
        "mfe_r": f"{mfe_r:.6f}",
        "mae_r": f"{mae_r:.6f}",
        "gross_r": f"{gross_r:.6f}",
        "fee_zar": f"{fee_zar:.4f}",
        "net_r": f"{net_r:.6f}",
        "excursion_ordering": "ohlc_upper_bound_stop_first_exit",
    }


def exit_policy_id() -> str:
    """Stable identifier for the exit policy currently in force.

    Derived from the live knobs rather than hard-coded, so it cannot drift
    away from the behaviour it claims to describe: flip TARGET_ENABLE back on
    and the stamp changes by itself, which keeps two policies' trades from
    silently pooling into one evidence set.

    Names match paper_counterfactual.POLICIES so a live record and its shadow
    can be compared without a translation table:
        notarget_trail1r  <- the adopted policy
        target2r_trail1r  <- the retired one
    """
    if TARGET_ENABLE:
        multiple = TARGET_R_MULTIPLE.normalize()
        target = f"target{multiple}r"
    else:
        target = "notarget"
    if not TRAIL_ENABLE:
        return f"{target}_notrail"
    return f"{target}_trail{TRAIL_DISTANCE_R.normalize()}r"


def _position_mfe_r(position: dict) -> Decimal:
    """Maximum favourable excursion so far, in R, from persisted state.

    Reads the same ``peak_price``/``trough_price`` the bar marker maintains,
    so it is only meaningful now that those are persisted on every bar (see
    the excursion-state note in ``_mark_position_bar``). Returns 0 for any
    position whose state cannot be parsed, which keeps every caller's
    r-gate check fail-closed: an unreadable position is not a banked winner.
    """
    try:
        entry = Decimal(str(position["entry_price"]))
        initial_stop = Decimal(
            str(position.get("initial_stop_price") or position["stop_price"])
        )
        peak = Decimal(str(position.get("peak_price") or entry))
        trough = Decimal(str(position.get("trough_price") or entry))
    except (InvalidOperation, KeyError, TypeError, ValueError):
        return Decimal(0)
    r_dist = abs(entry - initial_stop)
    if r_dist <= 0:
        return Decimal(0)
    if str(position.get("side") or "").upper() == "BUY":
        return (peak - entry) / r_dist
    return (entry - trough) / r_dist


def _active_stop_risk_zar(position: dict) -> Decimal | None:
    """Return the position's current downside at its active stop.

    The current (possibly trailed) stop is used rather than the initial stop.
    Once a stop has reached or crossed breakeven, the position contributes no
    downside risk.  ``None`` is deliberately fail-closed: a malformed legacy
    position must not allow another entry through the aggregate guard.
    """
    try:
        entry = Decimal(str(position["entry_price"]))
        stop = Decimal(str(position["stop_price"]))
        notional = Decimal(str(position["notional_zar"]))
    except (InvalidOperation, KeyError, TypeError, ValueError):
        return None
    if not entry.is_finite() or not stop.is_finite() or not notional.is_finite():
        return None
    if entry <= 0 or notional < 0:
        return None

    side = str(position.get("side") or "").upper()
    if side == "BUY":
        risk_fraction = max((entry - stop) / entry, Decimal(0))
    elif side == "SELL":
        risk_fraction = max((stop - entry) / entry, Decimal(0))
    else:
        return None
    return notional * risk_fraction


def _aggregate_stop_risk_zar(positions: list[dict]) -> tuple[Decimal, bool]:
    total = Decimal(0)
    unknown = False
    for position in positions:
        risk = _active_stop_risk_zar(position)
        if risk is None:
            unknown = True
        else:
            total += risk
    return total, unknown


def _risk_buffer_zar(position: dict) -> Decimal | None:
    try:
        notional = Decimal(str(position["notional_zar"]))
    except (InvalidOperation, KeyError, TypeError, ValueError):
        return None
    buffer_bps = _env_decimal("BREAKWATER_PAPER_AGGREGATE_RISK_BUFFER_BPS", "25")
    if not notional.is_finite() or not buffer_bps.is_finite() or buffer_bps < 0:
        return None
    return notional * buffer_bps / Decimal(10000)


def _aggregate_risk_buffer_zar(positions: list[dict]) -> tuple[Decimal, bool]:
    total = Decimal(0)
    for position in positions:
        buffer = _risk_buffer_zar(position)
        if buffer is None:
            return total, True
        total += buffer
    return total, False


def _cost_adjusted_risk_zar(positions: list[dict]) -> tuple[Decimal, bool]:
    total = Decimal(0)
    for position in positions:
        stop_risk = _active_stop_risk_zar(position)
        try:
            notional = Decimal(str(position["notional_zar"]))
        except (InvalidOperation, KeyError, TypeError, ValueError):
            return total, True
        if stop_risk is None or not notional.is_finite():
            return total, True
        fee_bps = _position_fee_bps(position)
        total += stop_risk + notional * fee_bps / Decimal(10000)
    return total, False


def _realised_paper_pnl(log_path: Path) -> Decimal:
    if not log_path.exists():
        return Decimal(0)
    total = Decimal(0)
    try:
        with log_path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if str(row.get("outcome") or "") not in {"win", "loss"}:
                    continue
                if str(row.get("exit_reason") or "") in {
                    "regime",
                    "not_book",
                    "no_price",
                    "adverse",
                    "risk_cap",
                    "edge_cap",
                    "below_perp_min_notional",
                }:
                    continue
                try:
                    total += Decimal(str(row.get("pnl_zar") or 0))
                except (InvalidOperation, ValueError):
                    continue
    except OSError:
        return Decimal(0)
    return total


def _entry_session_utc(row: dict) -> str:
    """UTC session of a closed trade's ENTRY bar (exit_bar_start - bars_held).

    Sessions mirror the paper gate's hours: asia 00-07, eu 07-13, us 13-21,
    late 21-24. Unreadable rows are "unknown", never an error.
    """
    try:
        bar_start = str(row.get("exit_bar_start") or "").strip()
        if not bar_start:
            return "unknown"
        ts = datetime.fromisoformat(bar_start.replace("Z", "+00:00"))
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=timezone.utc)
        entry = ts.astimezone(timezone.utc) - timedelta(
            hours=int(str(row.get("bars_held") or 0))
        )
    except (ValueError, TypeError):
        return "unknown"
    hour = entry.hour
    if hour < 7:
        return "asia"
    if hour < 13:
        return "eu"
    if hour < 21:
        return "us"
    return "late"


def _paper_performance_summary(log_path: Path) -> dict:
    summary = {
        "closed": 0,
        "wins": 0,
        "pnl_zar": Decimal(0),
        "by_side": {},
        "by_exit": {},
        "by_session": {},
    }
    if not log_path.exists():
        return {
            "closed": 0,
            "wins": 0,
            "pnl_zar": "0.0000",
            "by_side": {},
            "by_exit": {},
            "by_session": {},
        }

    def update(mapping: dict, key: str, pnl: Decimal) -> None:
        bucket = mapping.setdefault(key or "unknown", {"trades": 0, "wins": 0, "pnl": Decimal(0)})
        bucket["trades"] += 1
        bucket["wins"] += int(pnl > 0)
        bucket["pnl"] += pnl

    try:
        with log_path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if str(row.get("outcome") or "") not in {"win", "loss"}:
                    continue
                try:
                    pnl = Decimal(str(row.get("pnl_zar") or 0))
                except (InvalidOperation, ValueError):
                    continue
                summary["closed"] += 1
                summary["wins"] += int(pnl > 0)
                summary["pnl_zar"] += pnl
                update(summary["by_side"], str(row.get("side") or ""), pnl)
                update(summary["by_exit"], str(row.get("exit_reason") or ""), pnl)
                update(summary["by_session"], _entry_session_utc(row), pnl)
    except OSError:
        return {"closed": 0, "wins": 0, "pnl_zar": "0.0000", "by_side": {}, "by_exit": {}, "by_session": {}, "error": "unreadable"}

    def serialize(mapping: dict) -> dict:
        return {
            key: {
                "trades": value["trades"],
                "wins": value["wins"],
                "pnl_zar": f"{value['pnl']:.4f}",
            }
            for key, value in sorted(mapping.items())
        }

    return {
        "closed": summary["closed"],
        "wins": summary["wins"],
        "pnl_zar": f"{summary['pnl_zar']:.4f}",
        "by_side": serialize(summary["by_side"]),
        "by_exit": serialize(summary["by_exit"]),
        "by_session": serialize(summary["by_session"]),
    }


def _paper_equity_zar(log_path: Path) -> Decimal:
    seed = _env_decimal(
        "BREAKWATER_PAPER_EQUITY_SEED",
        str(_env_decimal("BREAKWATER_INITIAL_EQUITY_ZAR", "2000")),
    )
    return max(seed + _realised_paper_pnl(log_path), Decimal(0))


def _aggregate_risk_cap_zar(log_path: Path) -> Decimal | None:
    """Resolve the paper-only aggregate-risk ceiling.

    An explicit ZAR override takes precedence. Invalid explicit values fail
    closed (``None``) instead of silently falling back to a larger allowance.
    """
    override = os.getenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR")
    if override is not None and str(override).strip():
        try:
            cap = Decimal(str(override))
        except (InvalidOperation, TypeError, ValueError):
            return None
        return cap if cap.is_finite() and cap >= 0 else None

    fraction = _env_decimal("BREAKWATER_PAPER_MAX_AGGREGATE_RISK_OF_EQUITY", "0.05")
    if not fraction.is_finite() or fraction < 0:
        return None
    return _paper_equity_zar(log_path) * fraction


def _latest_close(frame):
    if frame is None or frame.empty:
        return None
    return Decimal(str(frame.iloc[-1]["close"]))


def _traded_signal_ids(log_path: Path) -> set[str]:
    """signal_ids that already opened a position in the committed ledger.

    Only rows that actually traded (``win``/``loss``) count. A guard row is not
    an entry: a signal the falling-knife or regime guard turned away must stay
    eligible next cycle, or a guard that fires once would permanently retire it
    and quietly shrink the book.
    """
    out: set[str] = set()
    if not log_path.exists():
        return out
    try:
        with log_path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if str(row.get("outcome") or "") not in {"win", "loss"}:
                    continue
                signal_id = str(row.get("signal_id") or "").strip()
                if signal_id:
                    out.add(signal_id)
    except OSError:
        # Fail open on an unreadable ledger: the per-cycle view of open
        # positions still applies, and a missing duplicate guard is less
        # damaging than refusing every entry.
        return set()
    return out


def _paper_entry_mode() -> str:
    """Entry mode for paper trading.

    aligned (default): enter at the signal close (matches validation semantics).
    premium: apply the legacy winner-capture premium to the reference entry.
    """
    mode = str(os.getenv("BREAKWATER_PAPER_ENTRY_MODE", "aligned")).strip().lower()
    return mode if mode in {"aligned", "premium"} else "aligned"


def _entry_guard(signal: SliceSignal, frame, atr: Decimal) -> tuple[str, Decimal]:
    """Return (guard_verdict, reference_entry_price)."""
    reference = signal.entry_price
    mode = _paper_entry_mode()

    if mode == "premium":
        # Winner-capture premium: conservative reference entry that requires follow-through.
        # (Opt-in now: default paper mode is aligned with validation semantics.)
        premium_frac = min(
            PREMIUM_ATR_MULT * atr / reference,
            PREMIUM_CAP_BPS / Decimal(10000),
        )
        if signal.side.value == "BUY":
            reference = signal.entry_price * (Decimal(1) + premium_frac)
        else:
            reference = signal.entry_price * (Decimal(1) - premium_frac)

    latest = _latest_close(frame)
    if latest is None:
        return "no_price", reference

    adverse_frac = min(
        ADVERSE_ATR_MULT * atr / signal.entry_price,
        ADVERSE_CAP_BPS / Decimal(10000),
    )
    if signal.side.value == "BUY" and latest < signal.entry_price * (Decimal(1) - adverse_frac):
        return "adverse_blocked", reference
    if signal.side.value == "SELL" and latest > signal.entry_price * (Decimal(1) + adverse_frac):
        return "adverse_blocked", reference
    return "passed", reference


def _coerce_bool(value) -> bool:
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    return text in {"1", "true", "yes", "y", "on"}


def _coerce_int(value, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _load_book_horizon_map(book_path: Path) -> dict[str, int]:
    if not book_path or not book_path.exists():
        return {}
    try:
        with book_path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                return {}
            out: dict[str, int] = {}
            for row in reader:
                sid = row.get("slice_id")
                if not sid:
                    continue
                hb = _coerce_int(row.get("horizon_bars"), 0)
                if hb > 0:
                    out[str(sid)] = hb
            return out
    except OSError:
        return {}


def _migrate_legacy_positions(open_positions: list[dict], *, horizon_map: dict[str, int], frames: dict) -> None:
    for position in open_positions:
        sid = str(position.get("slice_id") or "")
        hb_existing = _coerce_int(position.get("horizon_bars"), 0)
        if hb_existing <= 0 and sid:
            hb_book = horizon_map.get(sid, 0)
            if hb_book > 0:
                position["horizon_bars"] = str(hb_book)
        if not position.get("regime"):
            frame = frames.get(str(position.get("pair") or "").upper())
            if frame is not None and not frame.empty:
                position["regime"] = regime_of(frame)
            else:
                position["regime"] = "unknown"


# Negative-paper veto at FAMILY level. The veto ("3+ paper closes and
# negative P&L: no new entries") keyed on the exact slice_id, so a thesis
# that burned out at :h12 kept trading as :h15 and :h20 - the horizon
# suffix is a research artefact, not a different idea. Measured on
# 2026-10-01..31: 38 trades (-32.8 ZAR) were opened after their family
# already had >=3 closes and negative P&L; the per-slice rule saw 20 of
# them. Stats come from the live book rows plus slice memory for siblings
# that have rotated out (memory wins only where the book has no row).
# BREAKWATER_PAPER_FAMILY_VETO=0 restores the per-slice lookup.
FAMILY_VETO = _env_bool("BREAKWATER_PAPER_FAMILY_VETO", "1")


def _family_paper_stats(book_path: Path) -> dict[str, tuple[int, float]]:
    """family (slice_id minus :hN) -> (paper_trades, paper_pnl_zar) summed
    over the book rows and remembered siblings."""
    try:
        rows = read_book(book_path)
    except Exception:
        rows = []
    seen: dict[str, dict] = {str(r.get("slice_id") or ""): r for r in rows if r.get("slice_id")}
    try:
        for (sid, _kind), entry in read_memory(memory_path_for(book_path)).items():
            if sid and sid not in seen:
                seen[sid] = entry
    except Exception:
        pass
    out: dict[str, tuple[int, float]] = {}
    for sid, row in seen.items():
        fam = _strip_horizon_suffix(sid)
        try:
            pnl = float(row.get("paper_pnl_zar") or 0.0)
        except (TypeError, ValueError):
            pnl = 0.0
        trades, total = out.get(fam, (0, 0.0))
        out[fam] = (trades + _coerce_int(row.get("paper_trades"), 0), total + pnl)
    return out


def _slice_trade_counts(book_path: Path) -> dict[str, int]:
    """slice_id -> paper_trades from the book (best-effort)."""
    try:
        rows = read_book(book_path)
    except Exception:
        return {}
    counts: dict[str, int] = {}
    for row in rows:
        sid = str(row.get("slice_id") or "")
        if not sid:
            continue
        counts[sid] = _coerce_int(row.get("paper_trades"), 0)
    return counts


def _slice_means(book_path: Path) -> dict[str, float]:
    try:
        rows = read_book(book_path)
    except Exception:
        return {}
    out: dict[str, float] = {}
    for row in rows:
        sid = str(row.get("slice_id") or "")
        if not sid:
            continue
        try:
            out[sid] = float(row.get("mean_ret_costadj") or 0.0)
        except (TypeError, ValueError):
            out[sid] = 0.0
    return out


def _incumbent_slice_ids(book_path: Path) -> set[str]:
    """Slices that have earned a reserved paper seat.

    Concentrated hunt rows, or any row with realised paper profit.
    Untested promotions do not qualify.
    """
    try:
        rows = read_book(book_path)
    except Exception:
        return set()
    out: set[str] = set()
    for row in rows:
        sid = str(row.get("slice_id") or "")
        if not sid:
            continue
        source = str(row.get("source") or "")
        trades = _coerce_int(row.get("paper_trades"), 0)
        try:
            pnl = float(row.get("paper_pnl_zar") or 0.0)
        except (TypeError, ValueError):
            pnl = 0.0
        if source == "validated_concentrated" or (trades >= 1 and pnl > 0.0):
            out.add(sid)
    return out


def _slice_family(slice_id: str) -> str:
    text = str(slice_id)
    base, sep, rest = text.rpartition(":h")
    if sep and rest.isdigit():
        return base
    return text


def _bkey_book(signal) -> str:
    """Which book a signal belongs to: HIP-3 slices are namespaced."""
    return "hip3" if str(getattr(signal, "slice_id") or "").startswith("hip3_") else "native"


def _is_rotated_sibling(slice_id: str, book_ids: set[str]) -> bool:
    if slice_id in book_ids:
        return False
    family = _slice_family(slice_id)
    if family == slice_id:
        return False
    return any(_slice_family(other) == family for other in book_ids)


def _slice_paper_pnl(book_path: Path) -> dict[str, float]:
    try:
        rows = read_book(book_path)
    except Exception:
        return {}
    out: dict[str, float] = {}
    for row in rows:
        sid = str(row.get("slice_id") or "")
        if not sid:
            continue
        try:
            out[sid] = float(row.get("paper_pnl_zar") or 0.0)
        except (TypeError, ValueError):
            out[sid] = 0.0
    return out


def _bar_start_iso(value) -> str:
    timestamp = value.to_pydatetime() if hasattr(value, "to_pydatetime") else value
    if not isinstance(timestamp, datetime):
        timestamp = datetime.fromisoformat(str(timestamp).replace("Z", "+00:00"))
    return timestamp.isoformat()


def _unseen_bars(position: dict, frame):
    """Return unseen bars in order; legacy positions process latest once."""
    if frame is None or frame.empty:
        return frame
    ordered = frame.sort_values("start").drop_duplicates("start")
    raw_last = str(position.get("last_processed_bar_start") or "").strip()
    if not raw_last:
        return ordered.tail(1)
    try:
        last_processed = datetime.fromisoformat(raw_last.replace("Z", "+00:00"))
    except ValueError as exc:
        raise RuntimeError("paper position last_processed_bar_start is invalid") from exc
    starts = ordered["start"]
    if getattr(starts.dt, "tz", None) is not None and last_processed.tzinfo is None:
        from datetime import timezone

        last_processed = last_processed.replace(tzinfo=timezone.utc)
    return ordered[starts > last_processed]


def _mark_position_bar(
    position: dict,
    last,
    *,
    horizon_bars: int,
    book_slice_ids: set[str],
    now: datetime,
    regime_shift: object | None = None,
):
    """Mark one position against one completed bar.

    No ``green_gate`` argument any more: the gate used to force-close positions
    here when its lane flipped red, and that is retired (see the comment at the
    removed call site and ``breakwater.lane_gate``). Entry gating still uses the
    gate; position management does not.
    """
    side = str(position["side"])
    entry = Decimal(str(position["entry_price"]))
    stop = Decimal(str(position["stop_price"]))
    close = Decimal(str(last["close"]))
    high = Decimal(str(last["high"]))
    low = Decimal(str(last["low"]))
    bars_held = _coerce_int(position.get("bars_held"), 0) + 1
    initial_stop_price = Decimal(str(position.get("initial_stop_price") or stop))
    r_dist = abs(entry - initial_stop_price)
    prev_peak = Decimal(str(position.get("peak_price") or entry))
    prev_trough = Decimal(str(position.get("trough_price") or entry))
    peak_seen = max(prev_peak, high)
    trough_seen = min(prev_trough, low)
    # R-gate uses PREVIOUS peak (excluding current bar) so a bar that just
    # touches +1R does not suppress its own horizon exit. "Already banked"
    # means prior bars, not the current forming bar.
    prev_mfe_r = Decimal(0)
    if r_dist > 0:
        prev_mfe_r = (
            (prev_peak - entry) / r_dist
            if side == "BUY"
            else (entry - prev_trough) / r_dist
        )
    r_gate_on = bool(R_GATE_ENABLE and r_dist > 0 and prev_mfe_r >= R_GATE_SUPPRESS_R)
    target = (
        entry + (entry - initial_stop_price) * TARGET_R_MULTIPLE
        if side == "BUY"
        else entry - (initial_stop_price - entry) * TARGET_R_MULTIPLE
    )
    exit_price = exit_reason = outcome = None
    # Target exits are OFF by default (see TARGET_ENABLE): winners run on the
    # trail instead of being capped at +2R.
    allow_target = TARGET_ENABLE and (horizon_bars == 0 or R_GATE_ENABLE)
    slip = STOP_SLIP_BPS / Decimal(10000)
    if side == "BUY":
        if low <= stop:
            exit_price = max(low, stop * (Decimal(1) - slip))
            outcome = "win" if exit_price >= entry else "loss"
            exit_reason = "trail_stop" if stop != initial_stop_price else "stop"
        elif allow_target and high >= target:
            exit_price, exit_reason, outcome = target, "target", "win"
    else:
        if high >= stop:
            exit_price = min(high, stop * (Decimal(1) + slip))
            outcome = "win" if exit_price <= entry else "loss"
            exit_reason = "trail_stop" if stop != initial_stop_price else "stop"
        elif allow_target and low <= target:
            exit_price, exit_reason, outcome = target, "target", "win"
    # Rotated exits disabled by default.
    # Historical data: 3W/8L, -53.72 ZAR — self-inflicted wounds from
    # churning positions because a sibling slice entered the book.  A
    # position's fate is decided by stop/target/horizon/regime, not book
    # mechanics.  Set BREAKWATER_PAPER_ROTATED_EXIT=1 to re-enable.
    if (
        exit_price is None
        and str(os.getenv("BREAKWATER_PAPER_ROTATED_EXIT", "0")).strip().lower() in {"1", "true", "yes", "y", "on"}
        and _is_rotated_sibling(str(position.get("slice_id") or ""), book_slice_ids)
        and not r_gate_on
    ):
        exit_price, exit_reason = close, "rotated"
        outcome = "win" if (close > entry if side == "BUY" else close < entry) else "loss"
    # Defensive macro exit: a confirmed regime shift is a same-cycle signal.
    # The overnight research path is too slow to react to a flip, so the paper
    # engine closes opposite-direction positions here, before the stop/horizon.
    # Per-asset evidence decides the individual asset: only a per-asset BLOCKED
    # position is closed, so a sustained global macro reading cannot churn every
    # open BUY/SELL. Winners that already triggered the R-gate are left alone.
    if exit_price is None:
        from breakwater.regime_tracker import defensive_exit

        if defensive_exit(
            position,
            regime_shift,
            r_gate_on=r_gate_on,
            asset_status=str(position.get("asset_status", "") or ""),
        ):
            exit_price, exit_reason = close, "regime_shift"
            outcome = "win" if (close > entry if side == "BUY" else close < entry) else "loss"
    # FORCED GREEN-GATE LIQUIDATION IS RETIRED (2026-09-08).
    #
    # This used to force-close any open position whose lane had flipped red, at
    # the latest bar close, with exit_reason="lane_gate". Measured on committed
    # state it was the single largest P&L line in the book and it was entirely
    # self-inflicted: 32 of 72 closes (44%) were these forced exits, and the
    # ghost control scores +4.56 ZAR/trade better on the 31 liquidated trades
    # (+141.4 ZAR total) while matching real exits to the cent on every natural
    # exit. It also fed back into its own verdict - forced exits realise losers,
    # which keeps the lane red, which forces the next liquidation.
    #
    # A frozen lane now blocks NEW ENTRIES only. Open positions are left to
    # their own stop, target or horizon, which is what those mechanisms are
    # for. See breakwater.lane_gate "Forced liquidation is retired".
    # `exit_reason="lane_gate"` is no longer produced, but remains recognised in
    # lane_gate.ACTUAL_EXITS so historical rows stay countable.
    # HIP-3 calendar assets: PLANNED exits (horizon, time stop) must land on
    # the underlying's live tape. The paper fills at the latest known price:
    # a bar still forming fills at `now`, a completed (replayed) bar fills
    # at its close - so the session is checked at min(now, bar close).
    # If that fill time is outside the session, the planned exit defers to
    # the next bar whose fill time is in-session (bars_held keeps counting;
    # the position simply outlives its original deadline). Protective exits
    # (stop, trail, target, rotated, stale-data) are untouched - protection
    # never sleeps.
    planned_exit_allowed = True
    pos_slice = str(position.get("slice_id") or "")
    if pos_slice.startswith("hip3_"):
        bar_start = last["start"]
        if hasattr(bar_start, "to_pydatetime"):
            bar_start = bar_start.to_pydatetime()
        fill_time = min(now, bar_start + timedelta(hours=1))
        planned_exit_allowed = hip3_in_market_session(
            hip3_slice_market_class(pos_slice), fill_time
        )
    if (
        exit_price is None
        and horizon_bars > 0
        and bars_held >= horizon_bars
        and not r_gate_on
        and planned_exit_allowed
    ):
        exit_price, exit_reason = close, "horizon"
        outcome = "win" if (close > entry if side == "BUY" else close < entry) else "loss"
    trail_active = _coerce_bool(position.get("trail_active"))
    if (
        exit_price is None
        and horizon_bars == 0
        and bars_held >= TIME_STOP_BARS
        and not (TRAIL_ENABLE and TRAIL_IGNORE_TIME_STOP and trail_active)
        and not r_gate_on
        and planned_exit_allowed
    ):
        exit_price, exit_reason = close, "time_stop"
        outcome = "win" if (close > entry if side == "BUY" else close < entry) else "loss"
    # Hard age cap. With no profit target an R-gated winner has both its
    # horizon and its time stop suppressed and rides the trail, so this is
    # the only thing standing between a drifting position and immortality.
    # Deliberately NOT r-gate suppressed - that is the whole point of a cap.
    if (
        exit_price is None
        and PAPER_MAX_BARS > 0
        and bars_held >= PAPER_MAX_BARS
        and planned_exit_allowed
    ):
        exit_price, exit_reason = close, "max_bars"
        outcome = "win" if (close > entry if side == "BUY" else close < entry) else "loss"
    if exit_price is None:
        # TRAIL_ENABLE is the master switch: it used to be bypassed entirely
        # whenever the R-gate was on, so BREAKWATER_TRAIL_ENABLE=0 did not
        # actually disable trailing for the positions that trail the most.
        if TRAIL_ENABLE and (horizon_bars == 0 or r_gate_on) and r_dist > 0:
            if not trail_active:
                trail_active = (
                    peak_seen >= entry + TRAIL_ACTIVATE_R * r_dist
                    if side == "BUY"
                    else trough_seen <= entry - TRAIL_ACTIVATE_R * r_dist
                )
            if trail_active:
                new_stop = (
                    max(stop, peak_seen - TRAIL_DISTANCE_R * r_dist)
                    if side == "BUY"
                    else min(stop, trough_seen + TRAIL_DISTANCE_R * r_dist)
                )
                stop = new_stop
                position["stop_price"] = str(stop)
                # The ratchet takes effect from the NEXT bar; it is not
                # re-tested against the bar that produced the new peak.
                # A same-bar re-check used to sit here, but it was dead code
                # (it set exit_price inside a branch that then returned None
                # unconditionally, so the exit always landed on the next bar
                # anyway) and its comment claimed the opposite.
                #
                # Keeping ratchet-at-bar-end is also the correct call on the
                # merits: within one OHLC bar the path is unknown, so a stop
                # derived from that same bar's high cannot be shown to have
                # been touched after the high was made. This is exactly what
                # paper_counterfactual.advance_counterfactuals does, which
                # keeps the live engine and the measured shadow policy on
                # identical mechanics rather than merely similar ones.
        # ── Excursion state is persisted on EVERY marked bar ──────────────
        # This used to live inside the trailing branch above, which made the
        # trail unreachable for the entire real book. A book position carries
        # horizon_bars>0, so it can only trail once r_gate_on; r_gate_on needs
        # prev_mfe_r >= 1R; prev_mfe_r is computed from position["peak_price"]
        # — which was only ever written inside the branch that required
        # r_gate_on. Peak stayed pinned at the entry price forever, mfe_r
        # stayed 0, the gate never opened and the trail never armed.
        #
        # Measured on committed state before this fix: all 7 open positions
        # had peak_price == trough_price == entry_price (one of them 21 bars
        # old), 126 of the 244 closes held >=10 bars logged mfe_r == 0.000000
        # exactly, and the lifetime ledger contains 56 "stop" exits with zero
        # wins against exactly ONE "trail_stop".
        #
        # The corruption was not confined to the trail. mfe_r/mae_r in the
        # trade log are derived from this same peak/trough state, so every
        # excursion diagnostic only ever saw the final bar — and the
        # MAE-calibrated per-slice stop distance is the 90th percentile of
        # that understated adverse excursion, i.e. stops were being sized off
        # a single bar of damage instead of the trade's worst point.
        position["initial_stop_price"] = str(initial_stop_price)
        position["peak_price"] = str(peak_seen)
        position["trough_price"] = str(trough_seen)
        position["trail_active"] = "1" if trail_active else "0"
        position["bars_held"] = str(bars_held)
        position["missing_bars"] = "0"
        position["last_processed_bar_start"] = _bar_start_iso(last["start"])
        if horizon_bars > 0:
            position["horizon_bars"] = str(horizon_bars)
        return None
    return {
        "exit_price": exit_price, "exit_reason": exit_reason, "outcome": outcome,
        "bars_held": bars_held, "initial_stop_price": initial_stop_price,
        "peak_seen": peak_seen, "trough_seen": trough_seen, "stop": stop, "bar": last,
    }


@_serialized_paper_cycle
def run_paper_cycle(
    *,
    signals: list[SliceSignal],
    frames: dict,
    policy,
    usdc_zar: Decimal,
    positions_path: Path,
    log_path: Path,
    cooldown_path: Path,
    book_path: Path,
    book_slice_ids: set[str],
    server_time: datetime,
    missing_bars_exit: int = MISSING_BARS_EXIT,
    hip3_book_path: Path | None = None,
    hip3_breaker_path: Path | None = None,
    regime_shift: object | None = None,
    green_gate: object | None = None,
) -> dict:
    closed_rows: list[dict] = []
    # Split any legacy skip rows out of the ledger before anything reads it.
    # Idempotent; a no-op single read once the ledger is trade-only.
    try:
        rotate_skips_out_of_log(log_path)
    except OSError:
        pass
    reconcile_paper_stats_from_log(book_path, log_path)
    if hip3_book_path is not None:
        reconcile_paper_stats_from_log(hip3_book_path, log_path)
    hip3_breaker_state: dict | None = None
    if hip3_book_path is not None:
        # HIP-3 circuit breaker: rescan this lane's closes every cycle
        # (idempotent - paper and guardian both reconcile). A corrupt state
        # file returns None and fails closed at the entry gate below.
        breaker_path = (
            hip3_breaker_path
            if hip3_breaker_path is not None
            else hip3_book_path.parent / "breaker.json"
        )
        hip3_breaker_state = update_breaker_state(breaker_path, log_path, server_time)

    def _apply_feedback(slice_id: str, **kwargs) -> None:
        # HIP-3 slices carry their feedback in the HIP-3 book; the shared
        # trade log is the source of truth for both books.
        target = (
            hip3_book_path
            if hip3_book_path is not None and str(slice_id).startswith("hip3_")
            else book_path
        )
        apply_signal_feedback(target, slice_id, **kwargs)
    loaded_positions, positions_load_error = _read_positions_with_error(positions_path)
    invalid_positions: list[tuple[object, str]] = []
    open_positions: list[dict] = []
    for position in loaded_positions:
        error = _position_validation_error(position)
        if error is None:
            open_positions.append(position)
        else:
            invalid_positions.append((position, error))
    quarantine_path = positions_path.with_name("paper_position_quarantine.json")
    _quarantine_positions(quarantine_path, invalid_positions, server_time)
    # Migration: upgrade legacy positions so horizon exits engage.
    book_horizon_map = _load_book_horizon_map(book_path)
    if hip3_book_path is not None:
        # Slice ids are namespaced (hip3_ prefix), so the maps cannot collide.
        book_horizon_map = {**book_horizon_map, **_load_book_horizon_map(hip3_book_path)}
    # HIP-3 seat ring-fence: a dedicated sub-pool inside the shared wallet so
    # the immature lane can neither starve the native book nor flood it.
    # Read per cycle so it is testable and hot-adjustable via env.
    hip3_max_positions = max(
        0, min(50, _coerce_int(os.getenv("BREAKWATER_HIP3_MAX_POSITIONS", "3"), 3))
    )
    if open_positions:
        _migrate_legacy_positions(open_positions, horizon_map=book_horizon_map, frames=frames)

    counterfactual_path = positions_path.with_name("paper_counterfactuals.json")
    counterfactual_log_path = positions_path.with_name("paper_counterfactual_log.csv")
    counterfactual_trackers, counterfactual_state_error = read_counterfactual_trackers(
        counterfactual_path
    )
    if counterfactual_state_error is None:
        try:
            sync_open_positions(
                counterfactual_trackers,
                open_positions,
                server_time=server_time,
                spot_fee_bps=SPOT_FEE_BPS,
                perp_fee_bps=PERP_FEE_BPS,
            )
        except Exception as exc:
            counterfactual_state_error = f"{type(exc).__name__}: {exc}"[:240]

    surviving: list[dict] = []
    replayed_bars = 0
    positions_without_new_bars = 0
    # 1) Mark-to-market and close eligible existing positions
    for position in open_positions:
        frame = frames.get(str(position["pair"]).upper())
        side = str(position["side"])
        entry = Decimal(str(position["entry_price"]))
        stop = Decimal(str(position["stop_price"]))
        notional_zar = Decimal(str(position["notional_zar"]))
        horizon_bars = _coerce_int(position.get("horizon_bars"), 0)
        if horizon_bars < 0:
            horizon_bars = 0
        if horizon_bars <= 0:
            sid = str(position.get("slice_id") or "")
            horizon_bars = book_horizon_map.get(sid, 0)
        position_regime = str(position.get("regime") or "")
        if not position_regime:
            if frame is not None and not frame.empty:
                position_regime = regime_of(frame)
            else:
                position_regime = "unknown"
        if frame is None or frame.empty:
            missing = _coerce_int(position.get("missing_bars"), 0) + 1
            if missing >= missing_bars_exit:
                fee_bps = _position_fee_bps(position)
                fees = notional_zar * fee_bps / Decimal(10000)
                pnl_zar = -fees
                outcome = "loss"
                pnl_outcome = "loss"
                initial_stop = Decimal(str(position.get("initial_stop_price") or stop))
                peak = Decimal(str(position.get("peak_price") or entry))
                trough = Decimal(str(position.get("trough_price") or entry))
                diagnostics = _trade_excursion_diagnostics(
                    side=side,
                    entry=entry,
                    initial_stop=initial_stop,
                    peak=peak,
                    trough=trough,
                    exit_price=entry,
                    notional_zar=notional_zar,
                    fee_zar=fees,
                    pnl_zar=pnl_zar,
                )
                closed_rows.append(
                    {
                        "closed_at": server_time.isoformat(),
                        "signal_id": str(position["signal_id"]),
                        "pair": str(position["pair"]),
                        "kind": str(position["kind"]),
                        "slice_id": str(position["slice_id"]),
                        "side": side,
                        "entry_price": str(entry),
                        "exit_price": str(entry),
                        "stop_price": str(stop),
                        "notional_zar": str(notional_zar),
                        "pnl_zar": f"{pnl_zar:.4f}",
                        "outcome": outcome,
                        "bars_held": str(position.get("bars_held") or 0),
                        "exit_reason": "stale_data",
                        "exit_policy": str(position.get("exit_policy") or ""),
                        "entry_guard": str(position.get("entry_guard") or ""),
                        "regime": position_regime,
                        "pnl_outcome": pnl_outcome,
                        "atr": str(position.get("atr") or ""),
                        "stop_atr_mult": str(position.get("stop_atr_mult") or ""),
                        "risk_fraction": str(position.get("risk_fraction") or ""),
                        **diagnostics,
                    }
                )
                _apply_feedback(
                    str(position["slice_id"]),
                    bar_epoch=int(server_time.timestamp()),
                    outcome=pnl_outcome,
                    pnl_zar=float(pnl_zar),
                    stopout=True,
                )
                append_cooldown(
                    cooldown_path,
                    {
                        "stopped_at": server_time.isoformat(),
                        "slice_id": str(position["slice_id"]),
                        "pair": str(position["pair"]),
                        "signal_id": str(position["signal_id"]),
                        "pnl_zar": f"{pnl_zar:.4f}",
                        "reason": "stale_data",
                    },
                )
                continue
            position["missing_bars"] = str(missing)
            if horizon_bars > 0:
                position["horizon_bars"] = str(horizon_bars)
            position["regime"] = position_regime
            surviving.append(position)
            continue

        unseen = _unseen_bars(position, frame)
        if unseen is None or unseen.empty:
            positions_without_new_bars += 1
            position["missing_bars"] = "0"
            if horizon_bars > 0:
                position["horizon_bars"] = str(horizon_bars)
            position["regime"] = position_regime
            surviving.append(position)
            continue

        replayed_bars += len(unseen)
        exit_state = None
        for _, bar in unseen.iterrows():
            exit_state = _mark_position_bar(
                position,
                bar,
                horizon_bars=horizon_bars,
                book_slice_ids=book_slice_ids,
                now=server_time,
                regime_shift=regime_shift,
            )
            if exit_state is not None:
                break
        if exit_state is None:
            position["regime"] = position_regime
            surviving.append(position)
            continue

        last = exit_state["bar"]
        exit_price = exit_state["exit_price"]
        exit_reason = exit_state["exit_reason"]
        outcome = exit_state["outcome"]
        bars_held = exit_state["bars_held"]
        initial_stop_price = exit_state["initial_stop_price"]
        peak_seen = exit_state["peak_seen"]
        trough_seen = exit_state["trough_seen"]
        stop = exit_state["stop"]
        fee_bps = PERP_FEE_BPS if position["kind"] == "PERP" else SPOT_FEE_BPS
        direction = Decimal(1) if side == "BUY" else Decimal(-1)
        gross = (exit_price - entry) / entry * direction * notional_zar
        # Fee on both entry and exit notionals (half fee per side).
        exit_notional = notional_zar * exit_price / entry if entry > 0 else notional_zar
        fees = (notional_zar + exit_notional) * (fee_bps / Decimal(2)) / Decimal(10000)
        pnl_zar = gross - fees
        diagnostics = _trade_excursion_diagnostics(
            side=side,
            entry=entry,
            initial_stop=initial_stop_price,
            peak=peak_seen,
            trough=trough_seen,
            exit_price=exit_price,
            notional_zar=notional_zar,
            fee_zar=fees,
            pnl_zar=pnl_zar,
        )

        pnl_outcome = "win" if pnl_zar > 0 else "loss"
        stopout = exit_reason in {"stop", "trail_stop", "stale_data"}
        closed_rows.append(
            {
                "closed_at": server_time.isoformat(),
                "signal_id": str(position["signal_id"]),
                "pair": str(position["pair"]),
                "kind": str(position["kind"]),
                "slice_id": str(position["slice_id"]),
                "side": side,
                "entry_price": str(entry),
                "exit_price": str(exit_price),
                "stop_price": str(stop),
                "notional_zar": str(notional_zar),
                "pnl_zar": f"{pnl_zar:.4f}",
                "outcome": outcome,
                "bars_held": str(bars_held),
                "exit_reason": exit_reason,
                "exit_policy": str(position.get("exit_policy") or ""),
                "entry_guard": str(position.get("entry_guard") or ""),
                "regime": position_regime,
                "pnl_outcome": pnl_outcome,
                "atr": str(position.get("atr") or ""),
                "stop_atr_mult": str(position.get("stop_atr_mult") or ""),
                "risk_fraction": str(position.get("risk_fraction") or ""),
                **diagnostics,
                "exit_bar_start": _bar_start_iso(last["start"]),
            }
        )
        _apply_feedback(
            str(position["slice_id"]),
            bar_epoch=int(last["start"].timestamp()),
            outcome=pnl_outcome,
            pnl_zar=float(pnl_zar),
            stopout=stopout,
        )
        if pnl_outcome == "loss" and stopout:
            append_cooldown(
                cooldown_path,
                {
                    "stopped_at": server_time.isoformat(),
                    "slice_id": str(position["slice_id"]),
                    "pair": str(position["pair"]),
                    "signal_id": str(position["signal_id"]),
                    "pnl_zar": f"{pnl_zar:.4f}",
                    "reason": exit_reason,
                },
            )
    for row in closed_rows:
        append_log(log_path, row)

    # ── Per-slice gap monitor ──────────────────────────────────────────
    # If an open position's slice has not produced a signal in
    # SLICE_GAP_BARS bars, the thesis is dead — force-close at latest close.
    signal_slice_ids = {sig.slice_id for sig in signals}
    if SLICE_GAP_BARS > 0:
        gap_surviving: list[dict] = []
        gap_closed = 0
        for position in surviving:
            sid = str(position.get("slice_id") or "")
            prev_gap = _coerce_int(position.get("slice_gap_bars"), 0)
            held = _coerce_int(position.get("bars_held"), 0)
            if sid in signal_slice_ids:
                position["slice_gap_bars"] = "0"
                gap_surviving.append(position)
                continue
            # At least 1 bar gap per cycle even if no new bars arrived.
            # Only increment gap when new bars actually arrived to avoid
            # premature closes from low-frequency runs.
            cycle_bars = max(1, replayed_bars // max(1, len(open_positions))) if replayed_bars else 0
            new_gap = prev_gap + cycle_bars
            position["slice_gap_bars"] = str(new_gap)
            if (
                new_gap >= SLICE_GAP_BARS
                and SLICE_GAP_RESPECT_R_GATE
                and R_GATE_ENABLE
                and _position_mfe_r(position) >= R_GATE_SUPPRESS_R
            ):
                # Banked winner: the slice going quiet is not a reason to
                # hand back an open profit. With target exits retired this
                # timer would otherwise become the winner cap the
                # counterfactual just priced out, and no shadow policy ever
                # modelled a slice_gap exit. Let the stop/trail finish it.
                gap_surviving.append(position)
                continue
            if new_gap >= SLICE_GAP_BARS:
                # Force-close at the latest known price.
                pair_frame = frames.get(str(position["pair"]).upper())
                close_price = _latest_close(pair_frame)
                if close_price is None:
                    close_price = Decimal(str(position["entry_price"]))
                entry = Decimal(str(position["entry_price"]))
                notional = Decimal(str(position["notional_zar"]))
                side = str(position["side"])
                fee_bps = _position_fee_bps(position)
                direction = Decimal(1) if side == "BUY" else Decimal(-1)
                gross = (close_price - entry) / entry * direction * notional
                exit_notional = notional * close_price / entry if entry > 0 else notional
                fees = (notional + exit_notional) * (fee_bps / Decimal(2)) / Decimal(10000)
                pnl_zar = gross - fees
                initial_stop = Decimal(str(position.get("initial_stop_price") or position["stop_price"]))
                peak = Decimal(str(position.get("peak_price") or entry))
                trough = Decimal(str(position.get("trough_price") or entry))
                diagnostics = _trade_excursion_diagnostics(
                    side=side, entry=entry, initial_stop=initial_stop,
                    peak=peak, trough=trough, exit_price=close_price,
                    notional_zar=notional, fee_zar=fees, pnl_zar=pnl_zar,
                )
                pnl_outcome = "win" if pnl_zar > 0 else "loss"
                closed_rows.append(
                    {
                        "closed_at": server_time.isoformat(),
                        "signal_id": str(position["signal_id"]),
                        "pair": str(position["pair"]),
                        "kind": str(position["kind"]),
                        "slice_id": str(position["slice_id"]),
                        "side": side,
                        "entry_price": str(entry),
                        "exit_price": str(close_price),
                        "stop_price": str(position["stop_price"]),
                        "notional_zar": str(notional),
                        "pnl_zar": f"{pnl_zar:.4f}",
                        "outcome": pnl_outcome,
                        "bars_held": str(held),
                        "exit_reason": "slice_gap",
                        "exit_policy": str(position.get("exit_policy") or ""),
                        "entry_guard": str(position.get("entry_guard") or ""),
                        "regime": str(position.get("regime") or ""),
                        "pnl_outcome": pnl_outcome,
                        "atr": str(position.get("atr") or ""),
                        "stop_atr_mult": str(position.get("stop_atr_mult") or ""),
                        "risk_fraction": str(position.get("risk_fraction") or ""),
                        **diagnostics,
                    },
                )
                _apply_feedback(
                    sid,
                    bar_epoch=int(server_time.timestamp()),
                    outcome=pnl_outcome,
                    pnl_zar=float(pnl_zar),
                    stopout=True,
                )
                append_cooldown(
                    cooldown_path,
                    {
                        "stopped_at": server_time.isoformat(),
                        "slice_id": sid,
                        "pair": str(position["pair"]),
                        "signal_id": str(position["signal_id"]),
                        "pnl_zar": f"{pnl_zar:.4f}",
                        "reason": "slice_gap",
                    },
                )
                gap_closed += 1
            else:
                gap_surviving.append(position)
        if gap_closed > 0:
            surviving = gap_surviving
            # Re-log gap closures (they happened after the main log flush).
            for row in closed_rows[-gap_closed:]:
                append_log(log_path, row)

    counterfactual_completed_rows: list[dict] = []
    if counterfactual_state_error is None:
        attach_actual_closures(counterfactual_trackers, closed_rows)
        counterfactual_advance = advance_counterfactuals(
            counterfactual_trackers,
            frames=frames,
            server_time=server_time,
            missing_bars_exit=missing_bars_exit,
            time_stop_bars=TIME_STOP_BARS,
        )
        counterfactual_state_error = counterfactual_advance.state_error
        if counterfactual_state_error is None:
            counterfactual_trackers = counterfactual_advance.trackers
            counterfactual_completed_rows = counterfactual_advance.completed_rows
            append_counterfactual_rows(
                counterfactual_log_path, counterfactual_completed_rows
            )

    # 2) Open new positions from signals (diversified)
    skipped = 0
    slot_full = 0
    slice_full = 0
    pair_held = 0
    cluster_capped = 0
    opened_this_cycle: dict[tuple[str, str, str], int] = {}
    reentry_blocked = 0
    through_target_blocked = 0
    aggregate_risk_cap_skips = 0
    aggregate_risk_unknown_skips = 0
    aggregate_open_risk_zar, aggregate_position_risk_unknown = _aggregate_stop_risk_zar(
        surviving
    )
    aggregate_risk_buffer_zar, buffer_unknown = _aggregate_risk_buffer_zar(surviving)
    aggregate_position_risk_unknown = (
        aggregate_position_risk_unknown
        or buffer_unknown
        or bool(invalid_positions)
        or positions_load_error is not None
    )
    aggregate_start_risk_zar = aggregate_open_risk_zar
    aggregate_guard_risk_zar = aggregate_open_risk_zar + aggregate_risk_buffer_zar
    aggregate_risk_added_zar = Decimal(0)
    aggregate_risk_cap_zar = _aggregate_risk_cap_zar(log_path)
    paper_equity_zar = _paper_equity_zar(log_path)
    aggregate_cap_source = (
        "explicit_zar"
        if str(os.getenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR") or "").strip()
        else "equity_fraction"
    )

    open_pairs = {(str(position["pair"]).upper(), str(position.get("kind") or "").upper()) for position in surviving}
    open_signal_ids: set[str] = {
        str(position.get("signal_id") or "").strip() for position in surviving
    } - {""}
    # Signals that have already taken a position at some point in the ledger.
    # See "Re-entry accounting" at the top of this module: this is the guard
    # that stops one signal from paying out 28 times.
    traded_signal_ids = _traded_signal_ids(log_path) if ONE_ENTRY_PER_SIGNAL else set()
    open_slice_counts: dict[str, int] = {}
    for position in surviving:
        sid = str(position.get("slice_id") or "")
        if sid:
            open_slice_counts[sid] = open_slice_counts.get(sid, 0) + 1

    trade_counts = _slice_trade_counts(book_path)
    paper_pnls = _slice_paper_pnl(book_path)
    family_stats = _family_paper_stats(book_path) if FAMILY_VETO else {}
    family_vetoed = 0
    incumbents = _incumbent_slice_ids(book_path)
    means = _slice_means(book_path)
    if hip3_book_path is not None:
        # Per-slice stats merge so the losing-slice guard sees each book's own
        # history (slice ids are namespaced, so nothing mixes). Incumbents
        # stay native-only on purpose: HIP-3 runs its own sub-pool and must
        # not interact with the native old/fat split.
        trade_counts.update(_slice_trade_counts(hip3_book_path))
        paper_pnls.update(_slice_paper_pnl(hip3_book_path))
        means.update(_slice_means(hip3_book_path))
        if FAMILY_VETO:
            # Class-scoped HIP-3 families under a lane-local namespace so the
            # family veto can see HIP-3 history without touching native keys.
            for _fam, (_ft, _fp) in _family_paper_stats(hip3_book_path).items():
                _fcls = hip3_slice_market_class(_fam)
                _fkey = f"hip3:{_fcls}" if _fcls else _fam
                _pt, _pp = family_stats.get(_fkey, (0, 0.0))
                family_stats[_fkey] = (_pt + _ft, _pp + _fp)
    size_from_equity = _env_bool("BREAKWATER_PAPER_SIZE_FROM_EQUITY", "1")
    risk_zar: Decimal | None = None
    notional_cap_zar: Decimal | None = None
    if size_from_equity:
        # Compounding sizing: the per-trade risk budget AND the notional
        # ceiling are both fractions of current equity, so the account takes
        # bigger absolute bets as it grows. The mandate's absolute notional
        # cap is a flat-mode boundary and is deliberately not applied here.
        risk_pct = _env_decimal("BREAKWATER_PAPER_RISK_OF_EQUITY", "0.01")
        risk_zar = paper_equity_zar * risk_pct
        notional_pct = _env_decimal("BREAKWATER_PAPER_MAX_POSITION_NOTIONAL_OF_EQUITY", "0.20")
        notional_cap_zar = paper_equity_zar * notional_pct

    selection_mode = str(os.getenv("BREAKWATER_PAPER_SELECTION_MODE", "explore")).strip().lower()
    if selection_mode == "profit":
        def _base_key(sig):
            return (-abs(sig.edge), trade_counts.get(sig.slice_id, 0), sig.pair)
    else:
        def _base_key(sig):
            return (trade_counts.get(sig.slice_id, 0), -abs(sig.edge), sig.pair)

    # Fat first (new high-mean book rows with no paper yet), then old/green
    # incumbents (concentrated or already printing). MAX / PER_SLICE unchanged.
    fat_sigs = sorted(
        [sig for sig in signals if sig.slice_id not in incumbents],
        key=lambda sig: (-means.get(sig.slice_id, 0.0),) + tuple(_base_key(sig)),
    )
    old_sigs = sorted(
        [sig for sig in signals if sig.slice_id in incumbents],
        key=lambda sig: (-paper_pnls.get(sig.slice_id, 0.0),) + tuple(_base_key(sig)),
    )
    candidates = fat_sigs + old_sigs

    # Per-book view of the shared guard counters: which book generated how
    # many signals and how many each guard turned away. This is what makes
    # "how many HIP-3 trades couldn't get a seat?" a number instead of an
    # inference. Shared counters above stay the source of truth.
    book_stats = {
        "native": {"signals": 0, "opened": 0, "slot_full": 0, "slice_full": 0, "pair_held": 0, "cluster_cap": 0, "skipped": 0, "lane_gate_blocked": 0, "sizing_invalid": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0},
        "hip3": {"signals": 0, "opened": 0, "slot_full": 0, "slice_full": 0, "pair_held": 0, "cluster_cap": 0, "skipped": 0, "lane_gate_blocked": 0, "sizing_invalid": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0},
    }
    for sig in signals:
        book_stats[_bkey_book(sig)]["signals"] += 1

    def _deny(signal, key: str) -> None:
        book_stats[_bkey_book(signal)][key] += 1

    def _journal_entry_deny(signal, reason: str) -> None:
        """Skip-sidecar row so every new guard denial stays auditable.

        The visibility contract of this module: denied entries are written
        down with their reason (ledger rows are trades only).
        """
        append_log(
            log_path,
            {
                "closed_at": server_time.isoformat(),
                "signal_id": signal.signal_id,
                "pair": signal.pair,
                "kind": signal.kind,
                "slice_id": signal.slice_id,
                "side": signal.side.value,
                "entry_price": str(signal.entry_price),
                "exit_price": "",
                "stop_price": str(signal.stop_price),
                "notional_zar": "0",
                "pnl_zar": "0",
                "outcome": "skipped",
                "bars_held": "0",
                "exit_reason": reason,
                "entry_guard": reason,
                "regime": str(getattr(signal, "regime", "") or ""),
                "pnl_outcome": "",
                "atr": str(getattr(signal, "atr", "") or ""),
                "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                "risk_fraction": "",
            },
        )

    # ── Book trimming ──────────────────────────────────────────────────
    # Only the top MAX_BOOK_SLICES distinct NATIVE slices (ranked by mean
    # return then P&L) are eligible for new entries.  Slices already holding
    # an open position are always included so we never strand a live trade.
    # HIP-3 slices are EXEMPT: they have their own seat ring-fence
    # (hip3_max_positions, HIP3_MAX_POSITIONS_PER_SLICE) and must not be
    # silently killed by a native-centric mean-return ranking.
    if MAX_BOOK_SLICES > 0:
        open_slice_ids = {str(p.get("slice_id") or "") for p in surviving}
        all_signal_slices = {sig.slice_id for sig in candidates}
        dormant = all_signal_slices - open_slice_ids
        # Only rank native dormant slices; HIP-3 slices pass through.
        native_dormant = {sid for sid in dormant if not sid.startswith("hip3_")}
        hip3_dormant = dormant - native_dormant
        ranked = sorted(
            native_dormant,
            key=lambda sid: (
                0 if sid in incumbents else 1,
                -paper_pnls.get(sid, 0.0) if sid in incumbents else 0.0,
                -means.get(sid, 0.0),
                sid,
            ),
        )
        allowed_slices = open_slice_ids | hip3_dormant | set(ranked[:MAX_BOOK_SLICES])
        trimmed: list = []
        for sig in candidates:
            if sig.slice_id in allowed_slices:
                trimmed.append(sig)
            else:
                skipped += 1
                _deny(sig, "skipped")
        candidates = trimmed

    for signal in candidates:
        if len(surviving) >= MAX_PAPER_POSITIONS:
            slot_full += 1
            _deny(signal, "slot_full")
            continue

        kind_open = sum(1 for position in surviving if position.get("kind") == signal.kind)
        if kind_open >= MAX_PAPER_POSITIONS_PER_KIND:
            slot_full += 1
            _deny(signal, "slot_full")
            continue
        old_open = 0
        hip3_open = 0
        for position in surviving:
            sid = str(position.get("slice_id") or "")
            if sid.startswith("hip3_"):
                hip3_open += 1
            elif sid in incumbents:
                old_open += 1
        fat_open = len(surviving) - old_open - hip3_open
        if str(signal.slice_id or "").startswith("hip3_"):
            # HIP-3 runs its own sub-pool: it neither consumes native
            # old/fat seats nor is governed by the native split.
            if hip3_open >= hip3_max_positions:
                slot_full += 1
                _deny(signal, "slot_full")
                continue
        elif signal.slice_id in incumbents:
            if OLD_PAPER_SEATS and old_open >= OLD_PAPER_SEATS:
                slot_full += 1
                _deny(signal, "slot_full")
                continue
        elif FAT_PAPER_SEATS and fat_open >= FAT_PAPER_SEATS:
            slot_full += 1
            _deny(signal, "slot_full")
            continue
        # HIP-3 sub-pool gets its own (tighter) per-slice cap so a single
        # edge cannot occupy half the pool; native keeps the global cap.
        slice_cap = (
            HIP3_MAX_POSITIONS_PER_SLICE
            if str(signal.slice_id or "").startswith("hip3_")
            else MAX_PAPER_POSITIONS_PER_SLICE
        )
        if open_slice_counts.get(signal.slice_id, 0) >= slice_cap:
            slice_full += 1
            _deny(signal, "slice_full")
            continue
        if trade_counts.get(signal.slice_id, 0) >= 3 and paper_pnls.get(signal.slice_id, 0.0) < 0:
            skipped += 1
            _deny(signal, "skipped")
            continue
        if str(signal.slice_id or "").startswith("hip3_"):
            # HIP-3 circuit breaker (operator abort line, hip3_breaker.py):
            # tripped or unreadable state blocks NEW entries only - open
            # positions exit on their own stops/horizons as always. Only
            # enforced while the lane is active (book loaded); with no HIP-3
            # book there is no lane to protect and no production path can
            # deliver HIP-3 signals anyway.
            if hip3_book_path is not None and (
                hip3_breaker_state is None or hip3_breaker_state.get("tripped")
            ):
                skipped += 1
                _deny(signal, "hip3_breaker")
                _journal_entry_deny(signal, "hip3_breaker")
                continue
            # Session gate for calendar classes (equity/index/...): fill-time
            # check plus a close buffer so a position cannot be opened with
            # less than HIP3_ENTRY_CLOSE_BUFFER_MIN left before the close.
            # 24/7 classes (incl. commodity) always pass; unknown classes
            # fail closed inside hip3_in_market_session.
            _mkt_cls = hip3_slice_market_class(str(signal.slice_id))
            if not hip3_in_market_session(_mkt_cls, server_time):
                skipped += 1
                _deny(signal, "hip3_out_of_session")
                _journal_entry_deny(signal, "hip3_out_of_session")
                continue
            if not hip3_in_market_session(
                _mkt_cls,
                server_time + timedelta(minutes=HIP3_ENTRY_CLOSE_BUFFER_MIN),
            ):
                skipped += 1
                _deny(signal, "hip3_session_close_window")
                _journal_entry_deny(signal, "hip3_session_close_window")
                continue
        if FAMILY_VETO:
            _fam_sid = str(signal.slice_id or "")
            if _fam_sid.startswith("hip3_"):
                # Lane-local namespace: an HIP-3 class family can only veto
                # HIP-3 candidates, never native ones - zero native behaviour
                # change while the lane is re-enabled.
                _fam_cls = hip3_slice_market_class(_fam_sid)
                _fam_key = (
                    f"hip3:{_fam_cls}" if _fam_cls else _strip_horizon_suffix(_fam_sid)
                )
            else:
                _fam_key = _strip_horizon_suffix(_fam_sid)
            fam_trades, fam_pnl = family_stats.get(_fam_key, (0, 0.0))
            if fam_trades >= 3 and fam_pnl < 0:
                skipped += 1
                family_vetoed += 1
                _deny(signal, "skipped")
                # Journal the denial (same shape as the cluster_cap row) so the
                # 9-Nov read can see WHICH slices the family veto silenced, not
                # just how many per cycle.
                append_log(
                    log_path,
                    {
                        "closed_at": server_time.isoformat(),
                        "signal_id": signal.signal_id,
                        "pair": signal.pair,
                        "kind": signal.kind,
                        "slice_id": signal.slice_id,
                        "side": signal.side.value,
                        "entry_price": str(signal.entry_price),
                        "exit_price": "",
                        "stop_price": str(signal.stop_price),
                        "notional_zar": "0",
                        "pnl_zar": "0",
                        "outcome": "skipped",
                        "bars_held": "0",
                        "exit_reason": "family_veto",
                        "entry_guard": "family_veto",
                        "regime": str(getattr(signal, "regime", "") or ""),
                        "pnl_outcome": "",
                        "atr": str(getattr(signal, "atr", "") or ""),
                        "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                        "risk_fraction": "",
                    },
                )
                continue

        # Green-account entry freeze: a frozen lane or a slice whose own paper
        # history is negative must not open new exposure even if it reaches the
        # paper entry loop (e.g. from a fallback or a replay of stale signals).
        from breakwater.lane_gate import GreenGate

        if isinstance(green_gate, GreenGate) and not green_gate.green(signal.slice_id):
            skipped += 1
            _deny(signal, "lane_gate_blocked")
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "lane_gate_blocked",
                    "entry_guard": "lane_gate_blocked",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            continue

        if (signal.pair.upper(), signal.kind.upper()) in open_pairs:
            pair_held += 1
            _deny(signal, "pair_held")
            continue

        # Per-book lane-scoped counting: HIP-3 gets its own bucket under the
        # SAME cap, so the lanes cannot starve each other and HIP-3 can no
        # longer bypass the cycle cap (September 2026 cluster lesson).
        cluster_key = (
            str(signal.kind).upper(),
            str(signal.side.value),
            _bkey_book(signal),
        )
        if (
            MAX_ENTRIES_PER_CYCLE_PER_SIDE > 0
            and opened_this_cycle.get(cluster_key, 0) >= MAX_ENTRIES_PER_CYCLE_PER_SIDE
        ):
            cluster_capped += 1
            _deny(signal, "cluster_cap")
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "cluster_cap",
                    "entry_guard": "cluster_cap",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            continue

        # Re-entry accounting: one signal, one position. A signal that is still
        # open, or that has already opened and closed a position, must not open
        # another. See "Re-entry accounting" at the top of this module.
        if ONE_ENTRY_PER_SIGNAL and (
            signal.signal_id in open_signal_ids or signal.signal_id in traded_signal_ids
        ):
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "reentry",
                    "entry_guard": "reentry_blocked",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            reentry_blocked += 1
            skipped += 1
            _deny(signal, "skipped")
            continue

        if _is_rotated_sibling(signal.slice_id, book_slice_ids):
            skipped += 1
            _deny(signal, "skipped")
            continue
        # Engine signals (multi-engine) bypass the book filter — they are
        # independent of the book and trade on their own edge.
        is_engine_signal = signal.slice_id.startswith("engine_")
        if signal.slice_id not in book_slice_ids and not is_engine_signal:
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "not_book",
                    "entry_guard": "not_book",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        hostile_unproven = bool(getattr(signal, "hostile_unproven", True))
        from breakwater.regime_tracker import regime_gate

        gate_blocked, gate_reason = regime_gate(
            signal.side.value,
            signal.regime,
            hostile_unproven,
            regime_shift,
            asset_status=str(getattr(signal, "asset_status", "") or ""),
        )
        if gate_blocked:
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": gate_reason or "regime",
                    "entry_guard": (
                        "asset_not_green"
                        if gate_reason == "asset_not_green"
                        else f"regime_blocked(hostile_unproven={hostile_unproven})"
                    ),
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        frame = frames.get(signal.pair.upper())
        guard, reference = _entry_guard(signal, frame, signal.atr)

        if guard == "no_price":
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "no_price",
                    "entry_guard": "no_price",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        if guard == "adverse_blocked":
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "adverse",
                    "entry_guard": "adverse_blocked",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        # Sizing choke point (shared by both lanes): a signal with a
        # missing/zero stop or entry cannot be risk-sized. Fail closed with
        # a named deny instead of folding into below_perp_min_notional.
        if (
            signal.entry_price <= 0
            or signal.stop_price <= 0
            or signal.entry_price == signal.stop_price
        ):
            skipped += 1
            _deny(signal, "sizing_invalid")
            _journal_entry_deny(signal, "sizing_invalid")
            continue

        notional_zar = _paper_size(
            signal, policy, usdc_zar, risk_zar=risk_zar, notional_cap_zar=notional_cap_zar
        )
        # Tiered sizing: new slices get reduced exposure for their first closes.
        # This limits damage from bad new slices before they earn a track record.
        # <5 closes: 25% size | 5-10 closes: 50% | 10+: full size.
        warming_enabled = _env_bool("BREAKWATER_PAPER_WARMING_ENABLED", "1")
        if warming_enabled:
            slice_closes = trade_counts.get(signal.slice_id, 0)
            if slice_closes < 5:
                notional_zar = notional_zar * Decimal("0.25")
            elif slice_closes < 10:
                notional_zar = notional_zar * Decimal("0.50")
        if notional_zar <= 0:
            # Hyperliquid 10 USDC floor (or zero risk distance). Same refuse, named.
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(signal.entry_price),
                    "exit_price": "",
                    "stop_price": str(signal.stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": "below_perp_min_notional",
                    "entry_guard": "below_perp_min_notional",
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(getattr(signal, "atr", "") or ""),
                    "stop_atr_mult": str(getattr(signal, "stop_atr_mult", "") or ""),
                    "risk_fraction": "",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        risk_distance = (
            (signal.entry_price - signal.stop_price)
            if signal.side.value == "BUY"
            else (signal.stop_price - signal.entry_price)
        )
        initial_stop_price = (
            reference - risk_distance if signal.side.value == "BUY" else reference + risk_distance
        )
        # Stop tightness diagnostics (entry-time).
        initial_risk_distance = abs(reference - initial_stop_price)
        risk_fraction = (initial_risk_distance / reference) if reference > 0 else Decimal(0)
        stop_atr_mult = (initial_risk_distance / signal.atr) if signal.atr > 0 else Decimal(0)

        # Through-target guard: the mirror of the inherited falling-knife guard.
        # A trade whose +2R target is already at or beyond the latest price is
        # not an entry — the move the slice was trying to capture has already
        # happened, so filling at the signal close would book a profit the
        # market never offered. Refuse, and journal the refusal so a guard that
        # cannot see a price never silently pretends it blocked anything.
        if THROUGH_TARGET_GUARD and initial_risk_distance > 0:
            latest = _latest_close(frame)
            if latest is not None:
                target = (
                    reference + initial_risk_distance * TARGET_R_MULTIPLE
                    if signal.side.value == "BUY"
                    else reference - initial_risk_distance * TARGET_R_MULTIPLE
                )
                through = (
                    latest >= target if signal.side.value == "BUY" else latest <= target
                )
                if through:
                    append_log(
                        log_path,
                        {
                            "closed_at": server_time.isoformat(),
                            "signal_id": signal.signal_id,
                            "pair": signal.pair,
                            "kind": signal.kind,
                            "slice_id": signal.slice_id,
                            "side": signal.side.value,
                            "entry_price": str(reference),
                            "exit_price": "",
                            "stop_price": str(initial_stop_price),
                            "notional_zar": "0",
                            "pnl_zar": "0",
                            "outcome": "skipped",
                            "bars_held": "0",
                            "exit_reason": "through_target",
                            "entry_guard": "through_target_blocked",
                            "regime": str(getattr(signal, "regime", "") or ""),
                            "pnl_outcome": "",
                            "atr": str(signal.atr),
                            "stop_atr_mult": (
                                f"{stop_atr_mult:.6f}" if signal.atr > 0 else ""
                            ),
                            "risk_fraction": f"{risk_fraction:.8f}",
                        },
                    )
                    through_target_blocked += 1
                    skipped += 1
                    _deny(signal, "skipped")
                    continue
        # Risk cap: env var but hard-capped at 4% to prevent 5-6% risk trades
        # that were 47% of book in Sep 14 audit. Workflow currently sets 0.06,
        # but we enforce max 0.04 regardless to protect R2000 book.
        # Hard ceiling itself is env-configurable for tests (default 0.04).
        env_risk_cap = _env_decimal("BREAKWATER_PAPER_MAX_RISK_FRACTION", "0.03")
        hard_ceiling = _env_decimal("BREAKWATER_PAPER_HARD_RISK_CEILING", "0.04")
        if env_risk_cap > 0:
            risk_cap = min(env_risk_cap, hard_ceiling)
        else:
            risk_cap = hard_ceiling
        mean = Decimal(str(means.get(signal.slice_id, 0.0) or 0.0))
        k_mean = _env_decimal("BREAKWATER_PAPER_RISK_TO_MEAN_K", "8")
        edge_cap_hit = mean > 0 and k_mean > 0 and risk_fraction > k_mean * mean
        hard_cap_hit = risk_cap > 0 and risk_fraction > risk_cap
        if edge_cap_hit or hard_cap_hit:
            reason = "edge_cap" if edge_cap_hit and not hard_cap_hit else "risk_cap"
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(reference),
                    "exit_price": "",
                    "stop_price": str(initial_stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": reason,
                    "entry_guard": reason,
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(signal.atr),
                    "stop_atr_mult": f"{stop_atr_mult:.6f}" if signal.atr > 0 else "",
                    "risk_fraction": f"{risk_fraction:.8f}",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        proposed_risk_zar = notional_zar * risk_fraction
        buffer_bps = _env_decimal("BREAKWATER_PAPER_AGGREGATE_RISK_BUFFER_BPS", "25")
        proposed_buffer_zar = notional_zar * max(buffer_bps, Decimal(0)) / Decimal(10000)
        aggregate_reason = None
        if aggregate_position_risk_unknown or aggregate_risk_cap_zar is None:
            aggregate_reason = "aggregate_risk_unknown"
            aggregate_risk_unknown_skips += 1
        elif (
            aggregate_guard_risk_zar + proposed_risk_zar + proposed_buffer_zar
            > aggregate_risk_cap_zar
        ):
            aggregate_reason = "aggregate_risk_cap"
            aggregate_risk_cap_skips += 1
        if aggregate_reason is not None:
            append_log(
                log_path,
                {
                    "closed_at": server_time.isoformat(),
                    "signal_id": signal.signal_id,
                    "pair": signal.pair,
                    "kind": signal.kind,
                    "slice_id": signal.slice_id,
                    "side": signal.side.value,
                    "entry_price": str(reference),
                    "exit_price": "",
                    "stop_price": str(initial_stop_price),
                    "notional_zar": "0",
                    "pnl_zar": "0",
                    "outcome": "skipped",
                    "bars_held": "0",
                    "exit_reason": aggregate_reason,
                    "entry_guard": aggregate_reason,
                    "regime": str(getattr(signal, "regime", "") or ""),
                    "pnl_outcome": "",
                    "atr": str(signal.atr),
                    "stop_atr_mult": f"{stop_atr_mult:.6f}" if signal.atr > 0 else "",
                    "risk_fraction": f"{risk_fraction:.8f}",
                },
            )
            skipped += 1
            _deny(signal, "skipped")
            continue

        signal_horizon = _coerce_int(getattr(signal, "horizon_bars", 0), 0)
        if signal_horizon <= 0:
            signal_horizon = book_horizon_map.get(signal.slice_id, 0)

        book_stats[_bkey_book(signal)]["opened"] += 1
        opened_this_cycle[cluster_key] = opened_this_cycle.get(cluster_key, 0) + 1
        surviving.append(
            {
                "signal_id": signal.signal_id,
                "pair": signal.pair,
                "kind": signal.kind,
                "slice_id": signal.slice_id,
                "side": signal.side.value,
                "opened_at": server_time.isoformat(),
                "entry_price": str(reference),
                "stop_price": str(initial_stop_price),
                "initial_stop_price": str(initial_stop_price),
                "peak_price": str(reference),
                "trough_price": str(reference),
                "trail_active": "0",
                # Stamped at ENTRY: a trade is evidence for the policy it was
                # opened under. A mid-flight policy flip leaves this row
                # describing the entry regime only, which is why the readiness
                # tooling also requires a close inside the policy's window.
                "exit_policy": exit_policy_id(),
                "notional_zar": str(notional_zar),
                "bars_held": "0",
                "missing_bars": "0",
                "entry_guard": guard,
                "horizon_bars": str(int(signal_horizon or 0)),
                "regime": str(getattr(signal, "regime", "") or ""),
                "atr": str(signal.atr),
                "stop_atr_mult": (f"{stop_atr_mult:.6f}" if signal.atr > 0 else ""),
                "risk_fraction": (f"{risk_fraction:.8f}" if reference > 0 else ""),
                "asset_status": str(getattr(signal, "asset_status", "") or ""),
                "last_processed_bar_start": _bar_start_iso(frame.iloc[-1]["start"]),
                "slice_gap_bars": "0",
            }
        )
        aggregate_open_risk_zar += proposed_risk_zar
        aggregate_guard_risk_zar += proposed_risk_zar + proposed_buffer_zar
        aggregate_risk_added_zar += proposed_risk_zar
        open_pairs.add((signal.pair.upper(), signal.kind.upper()))
        open_slice_counts[signal.slice_id] = open_slice_counts.get(signal.slice_id, 0) + 1

    # Never overwrite an unreadable state file with an empty list. Operators
    # need the original bytes intact for recovery and audit.
    if positions_load_error is None:
        write_positions(positions_path, surviving)
    if counterfactual_state_error is None:
        try:
            sync_open_positions(
                counterfactual_trackers,
                surviving,
                server_time=server_time,
                spot_fee_bps=SPOT_FEE_BPS,
                perp_fee_bps=PERP_FEE_BPS,
            )
            write_counterfactual_trackers(counterfactual_path, counterfactual_trackers)
        except Exception as exc:
            counterfactual_state_error = f"{type(exc).__name__}: {exc}"[:240]
    aggregate_unknown = aggregate_position_risk_unknown or aggregate_risk_cap_zar is None
    remaining_risk = (
        max(aggregate_risk_cap_zar - aggregate_guard_risk_zar, Decimal(0))
        if aggregate_risk_cap_zar is not None and not aggregate_position_risk_unknown
        else None
    )
    cost_adjusted_risk_zar, cost_risk_unknown = _cost_adjusted_risk_zar(surviving)
    if invalid_positions or positions_load_error is not None:
        cost_risk_unknown = True
    position_risks = [
        (risk, position)
        for position in surviving
        if (risk := _active_stop_risk_zar(position)) is not None
    ]
    highest_risk_position = None
    if position_risks:
        highest_risk, highest_position = max(position_risks, key=lambda item: item[0])
        highest_risk_position = {
            "signal_id": str(highest_position.get("signal_id") or ""),
            "pair": str(highest_position.get("pair") or ""),
            "risk_zar": f"{highest_risk:.4f}",
        }
    utilization = None
    if aggregate_risk_cap_zar is not None and aggregate_risk_cap_zar > 0:
        utilization = aggregate_guard_risk_zar / aggregate_risk_cap_zar
    aggregate_over_cap = bool(
        aggregate_risk_cap_zar is not None
        and not aggregate_position_risk_unknown
        and aggregate_guard_risk_zar > aggregate_risk_cap_zar
    )
    if aggregate_unknown:
        aggregate_risk_status = "unknown"
    elif aggregate_over_cap:
        aggregate_risk_status = "over_cap"
    elif utilization is not None and utilization >= Decimal("0.8"):
        aggregate_risk_status = "warning"
    else:
        aggregate_risk_status = "ok"
    performance_summary = _paper_performance_summary(log_path)
    counterfactual_status = counterfactual_summary(counterfactual_log_path)
    counterfactual_status.update(
        {
            "active_trackers": len(counterfactual_trackers),
            "completed_this_cycle": len(counterfactual_completed_rows),
            "state_error": counterfactual_state_error,
            "prospective_only": True,
            "limitations": [
                "funding_not_modeled",
                "slippage_modeled_on_stop_fills_only",
                "hourly_intrabar_path_unknown",
            ],
        }
    )
    return {
        "closed": len(closed_rows),
        "open": len(surviving),
        "hip3_open": sum(
            1 for p in surviving if str(p.get("slice_id") or "").startswith("hip3_")
        ),
        "book_stats": book_stats,
        "new_signals": len(signals),
        "skipped": skipped,
        "slot_full": slot_full,
        "slice_full": slice_full,
        "pair_held": pair_held,
        "cluster_cap": cluster_capped,
        "family_vetoed": family_vetoed,
        "reentry_blocked": reentry_blocked,
        "through_target_blocked": through_target_blocked,
        "one_entry_per_signal": ONE_ENTRY_PER_SIGNAL,
        "through_target_guard": THROUGH_TARGET_GUARD,
        "replayed_bars": replayed_bars,
        "positions_without_new_bars": positions_without_new_bars,
        "paper_equity_zar": f"{paper_equity_zar:.4f}",
        "aggregate_risk_start_zar": (
            None if aggregate_position_risk_unknown else f"{aggregate_start_risk_zar:.4f}"
        ),
        "aggregate_open_risk_zar": (
            None if aggregate_position_risk_unknown else f"{aggregate_open_risk_zar:.4f}"
        ),
        "aggregate_cost_adjusted_risk_zar": (
            None if cost_risk_unknown else f"{cost_adjusted_risk_zar:.4f}"
        ),
        "aggregate_risk_buffer_zar": (
            None
            if aggregate_position_risk_unknown
            else f"{aggregate_guard_risk_zar - aggregate_open_risk_zar:.4f}"
        ),
        "aggregate_risk_added_zar": f"{aggregate_risk_added_zar:.4f}",
        "aggregate_risk_cap_zar": (
            None if aggregate_risk_cap_zar is None else f"{aggregate_risk_cap_zar:.4f}"
        ),
        "aggregate_risk_cap_source": aggregate_cap_source,
        "aggregate_risk_remaining_zar": (
            None if remaining_risk is None else f"{remaining_risk:.4f}"
        ),
        "aggregate_risk_utilization": (
            None if utilization is None else f"{utilization:.4f}"
        ),
        "aggregate_risk_unknown": aggregate_unknown,
        "aggregate_risk_over_cap": aggregate_over_cap,
        "aggregate_risk_status": aggregate_risk_status,
        "aggregate_risk_cap_skips": aggregate_risk_cap_skips,
        "aggregate_risk_unknown_skips": aggregate_risk_unknown_skips,
        "positions_state_error": positions_load_error,
        "invalid_positions_quarantined": len(invalid_positions),
        "invalid_position_reasons": sorted({reason for _, reason in invalid_positions}),
        "highest_risk_position": highest_risk_position,
        "performance": performance_summary,
        "counterfactual": counterfactual_status,
    }
