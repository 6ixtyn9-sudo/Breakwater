"""Slice lifecycle: discovered to validated to monitored, with decay.
Key behaviors:
- Monitored slices decay out when they stop firing or lose money on paper.
- Cooldown is reserved for STOP-OUT style losses (hard adverse outcomes),
  not every small after-fee loss (especially at horizon exits).
- Cooldown expiry is refreshed when the book is read so slices can recover
  without requiring a separate research rebuild.
IMPORTANT COMPATIBILITY:
Paper trading calls apply_signal_feedback(..., stopout=bool). This module must
accept that kwarg and must not cooldown on every non-win.
Edge meaning marker:
Breakwater needs one bit of information:

"This book row was written under the directional net-edge convention."
vs
"This row was carried forward from older state and might not match it."

We store that as a plain boolean string:
- edge_is_directional_net="True" for newly validated/promoted rows
- edge_is_directional_net="False" for carried legacy rows (or when unknown)
For backwards compatibility, if a carried row has edge_semantics_version
(net_v1/legacy_v0), we convert it into edge_is_directional_net and remove the
old field before writing.
"""

from __future__ import annotations

import csv
import json
import math
import os
import tempfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from breakwater.hip3 import hip3_session_restricted, hip3_slice_market_class
from breakwater.perp_groups import group_of_slice
from breakwater.validation import AssetEdge, ValidatedSlice, read_asset_edges, read_validated

BOOK_HEADERS = [
    "slice_id",
    "kind",
    "feature",
    "state",
    "side",
    "status",
    "validated_at",
    "last_signal_bar",
    "paper_trades",
    "paper_wins",
    "paper_losses",
    "paper_pnl_zar",
    "cooldown_until",
    # T8a: consecutive failed re-validations while under demotion tenure
    # (HIP-3 lane only; blank/0 for native and for freshly promoted rows).
    "fail_streak",
    "mean_ret_costadj",
    "n",
    "p_value",
    "horizon_bars",
    "stop_atr_mult",
    "source",
    "hostile_unproven",
    # New, human marker: can we trust mean_ret_costadj as directional net edge?
    "edge_is_directional_net",
    # Per-asset composition of the promoted slice (blank when per-asset mode off).
    "n_green",
    "green_frac",
]
MONITORED = "monitored"
COOLDOWN = "cooldown"
DECAYED = "decayed"

# Slice memory: what the book knew about a slice when it rotated out, so a
# slice that rotates back in is not treated as a stranger. Rotation itself is
# fine (research re-judges every run); amnesia is not -- a slice that burned
# three paper trades, dropped on a regime flip and returned a week later used
# to come back as a fresh "monitored" row with paper_trades=0.
MEMORY_HEADERS = [
    "slice_id",
    "kind",
    "first_validated_at",
    "last_validated_at",
    "last_dropped_at",
    "times_admitted",
    "times_dropped",
    "last_drop_reason",
    "last_status",
    "paper_trades",
    "paper_wins",
    "paper_losses",
    "paper_pnl_zar",
    "last_signal_bar",
    "cooldown_until",
]
MEMORY_FILENAME = "slice_memory.csv"


def memory_path_for(book_path: Path) -> Path:
    return book_path.parent / MEMORY_FILENAME


def read_memory(path: Path) -> dict[tuple[str, str], dict]:
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {"slice_id", "kind"}.issubset(set(reader.fieldnames)):
            raise RuntimeError("slice memory has an unsupported schema")
        out: dict[tuple[str, str], dict] = {}
        for row in reader:
            key = (str(row.get("slice_id") or ""), str(row.get("kind") or "").upper())
            if key[0]:
                out[key] = {h: row.get(h, "") or "" for h in MEMORY_HEADERS}
        return out


def _write_memory(path: Path, memory: dict[tuple[str, str], dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = sorted(memory.values(), key=lambda r: (r.get("slice_id", ""), r.get("kind", "")))
    file_descriptor, temporary_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(file_descriptor, "w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=MEMORY_HEADERS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


def _memory_key(row: dict) -> tuple[str, str]:
    return (str(row.get("slice_id") or ""), str(row.get("kind") or "").upper())


def _remember(memory: dict, row: dict, *, now_iso: str, event: str, reason: str = "") -> None:
    """Fold a book row into memory. ``event`` is "admitted", "held" or "dropped"."""
    key = _memory_key(row)
    if not key[0]:
        return
    entry = memory.get(key) or {h: "" for h in MEMORY_HEADERS}
    entry["slice_id"], entry["kind"] = key
    if not entry.get("first_validated_at"):
        entry["first_validated_at"] = str(row.get("validated_at") or now_iso)
    for field in ("paper_trades", "paper_wins", "paper_losses", "paper_pnl_zar", "last_signal_bar", "cooldown_until"):
        entry[field] = str(row.get(field) or ("0" if field.startswith("paper_") else ""))
    entry["last_status"] = str(row.get("status") or "")
    if event == "admitted":
        entry["times_admitted"] = str(_coerce_int(entry.get("times_admitted"), 0) + 1)
        entry["last_validated_at"] = now_iso
    elif event == "held":
        entry["last_validated_at"] = now_iso
        if not entry.get("times_admitted"):
            entry["times_admitted"] = "1"
    elif event == "dropped":
        entry["times_dropped"] = str(_coerce_int(entry.get("times_dropped"), 0) + 1)
        entry["last_dropped_at"] = now_iso
        entry["last_drop_reason"] = reason
    memory[key] = entry
PROVENANCE_VALIDATED = "validated_walk_forward"

MIN_BOOK_ROWS = 60
PNL_DECAY_MIN_TRADES = 3

# Per-asset-aware promotion: a validated slice must have at least this many
# `green` per-asset rows to be promotable, and its promo edge is computed over
# the green rows only (not the pooled all-symbol average).
# HIP-3 asset classes have 2-5 members (e.g. commodity=5, fx=2). Requiring 3
# green out of 5 is a 60% bar; requiring 3 out of 2 is impossible.  Two green
# assets still proves the edge is not a single-asset fluke.
# Sep 17: env-backed for neutral regime tuning (66% neutral market needs 1 green min).
def _min_green_assets_for_promotion() -> int:
    raw = os.getenv("BREAKWATER_MIN_GREEN_ASSETS_FOR_PROMOTION", "2")
    try:
        v = int(str(raw).strip())
    except (TypeError, ValueError):
        v = 2
    return max(1, min(10, v))

MIN_GREEN_ASSETS_FOR_PROMOTION = _min_green_assets_for_promotion()

def _get_min_green_assets() -> int:
    # Re-read env each sync_book call so workflow env vars take effect
    return _min_green_assets_for_promotion()
STOPOUT_COOLDOWN_BARS = 24
BAR_SECONDS = 3600


def _coerce_int(value, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


LIVE_DECAY_BARS = max(12, _coerce_int(os.getenv("BREAKWATER_LIVE_DECAY_BARS", "168"), 168))


def _refresh_expired_cooldowns_inplace(rows: list[dict], *, now_epoch: int) -> int:
    changed = 0
    for row in rows:
        if row.get("status") != COOLDOWN:
            continue
        cooldown_until = _coerce_int(row.get("cooldown_until"), 0)
        if cooldown_until and cooldown_until <= now_epoch:
            row["status"] = MONITORED
            row["cooldown_until"] = ""
            changed += 1
    return changed


def read_book(path: Path) -> list[dict]:
    """Read the monitored book.
    Side effect (intentional): expired cooldown rows are reactivated and persisted.
    """
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {
            "slice_id",
            "kind",
            "feature",
            "state",
            "side",
            "status",
        }.issubset(set(reader.fieldnames)):
            raise RuntimeError("monitored book has an unsupported schema")
        rows = list(reader)
    now_epoch = int(datetime.now(timezone.utc).timestamp())
    if _refresh_expired_cooldowns_inplace(rows, now_epoch=now_epoch):
        _write_book(path, rows)
    return rows


def _min_net_edge() -> float:
    raw = os.getenv("BREAKWATER_MIN_NET_EDGE", "0")
    try:
        value = float(raw)
    except (TypeError, ValueError):
        value = 0.0
    return max(0.0, value)


def _cost_bps(kind: str) -> float:
    """Cost basis for a kind's promotion floor.

    SPOT is costed at the FIAT rate (70 bps RT), not the crypto-quoted rate
    (20 bps). A slice is a pooled construct: the same slice_id fires on every
    pair in its kind's universe, so a "SPOT" slice can and does fire on ZAR
    pairs. Costing it at the cheaper quote class let
    `feat_close_pos_ma:1:LONG:h24` (edge 21 bps, cleared on a 40 bps crypto
    floor) open LINKZAR and LTCZAR trades whose real round trip was 70 bps -
    the mean capture never covered the fee. The floor follows the most
    expensive venue the slice can reach, so a slice that only ever fires on
    crypto-quoted pairs still clears the same bar: cost the pair, and where a
    slice spans pairs, cost the worst one.
    """
    from breakwater.costs import kind_round_trip_bps, spot_round_trip_bps

    if str(kind).strip().upper() == "SPOT":
        return spot_round_trip_bps()
    return kind_round_trip_bps(kind)


def _min_net_edge_floor(kind: str) -> float:
    """Effective net-edge floor for a kind: the higher of the static
    quality bar (BREAKWATER_MIN_NET_EDGE) and k x the kind's round-trip
    execution cost, where k = BREAKWATER_MIN_NET_EDGE_COST_MULT.

    The cost term is the margin of safety: at k=2 a slice must still net
    one full round trip even if fees or slippage double. Armed in the
    research workflow (k=2); the code default is 0 (static bar only) so
    bare local runs keep their legacy behavior. With k=2, spot carries a
    140 bps floor (70 bps fiat round trip, the worst venue a pooled SPOT
    slice can reach) and perp a 18 bps term, which sits below the static
    bar. See ``_cost_bps`` for why SPOT is costed at the fiat rate.
    """
    try:
        mult = float(os.getenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "0"))
    except (TypeError, ValueError):
        mult = 0.0
    if not math.isfinite(mult) or mult < 0:
        mult = 0.0
    return max(_min_net_edge(), _cost_bps(kind) * mult / 10000.0)


def _env_float(name: str, default: str) -> float:
    try:
        value = float(os.getenv(name, default))
    except (TypeError, ValueError):
        return float(default)
    return value if math.isfinite(value) else float(default)


def _pool_edge_floor(pool: list[float], top_quantile: float) -> float:
    """Net-edge value at which only ``top_quantile`` of the current pool sits
    at/above it (top 25% -> the 75th percentile). This is the autotune term:
    the quality bar tracks the pool, so it rises in fat regimes and relaxes
    in thin ones with no manual number. Too-small pools return 0.0 (the bar
    then rests on the static + cost floors, which are the safety net)."""
    if top_quantile <= 0:
        return 0.0
    edges = [e for e in pool if e is not None and math.isfinite(e)]
    if len(edges) < 10:
        return 0.0
    if top_quantile >= 1:
        top_quantile = 0.25
    ordered = sorted(edges)
    rank = int(round((1.0 - top_quantile) * (len(ordered) - 1)))
    return float(ordered[rank])


def _effective_floor(kind: str, pool_floors: dict[str, float] | None) -> float:
    """The bar a slice must clear: the highest of the static quality floor,
    the cost-linked safety floor, and (when a pool is supplied) the
    autotuned percentile of the current candidate pool for that kind."""
    base = _min_net_edge_floor(kind)
    if not pool_floors:
        return base
    return max(base, float(pool_floors.get(str(kind), 0.0)))


def _directional_edge(
    row: ValidatedSlice,
    pool_floors: dict[str, float] | None = None,
    *,
    edge: float | None = None,
) -> bool:
    # mean_ret_costadj is NET return for the chosen side (already cost-aware).
    eff = row.mean_ret_costadj if edge is None else edge
    return eff > 0 and eff >= _effective_floor(row.kind, pool_floors)


def _hip3_session_edge_ok(row: ValidatedSlice) -> bool:
    """A calendar-asset slice must keep at least half its blended edge
    inside the session it is actually tradable in (the US session, where
    HIP-3 entries are allowed to fire).

    Motivation (25 Aug): realized_vol_20:h12 blended 25.4 bps from an
    EU/pre-market edge (US 7.0 / EU 31.6). The blended number passed the
    quality bar, but the trade is entered in-market and holds through the
    open - where the edge does not exist. 24/7 classes are unaffected:
    their blended edge IS their tradable edge.
    """
    if not str(row.slice_id or "").startswith("hip3_"):
        return True
    mkt_class = hip3_slice_market_class(row.slice_id)
    if not hip3_session_restricted(mkt_class):
        return True
    try:
        blended = float(row.mean_ret_costadj)
        us = float(row.session_us_mean_ret_costadj)
    except (TypeError, ValueError):
        return False
    if blended <= 0 or us <= 0:
        return False
    return us >= 0.5 * blended


def _env_bool(name: str, default: str = "0") -> bool:
    value = str(os.getenv(name, default)).strip().lower()
    return value in {"1", "true", "yes", "y", "on"}


def _concentrated_min_mean() -> float:
    raw = os.getenv("BREAKWATER_CONCENTRATED_MIN_MEAN", "0.004")
    try:
        return max(0.0, float(raw))
    except (TypeError, ValueError):
        return 0.004


def _is_concentrated_candidate(row: ValidatedSlice, pool_floors: dict[str, float] | None = None) -> bool:
    """Fat, temporally honest edges that fail only the 40% name-breadth rule.

    Hunt path (OFF unless BREAKWATER_CONCENTRATED_PROMOTE=1): do not lower
    global posf; promote a labelled concentrated family instead.
    """
    if not _env_bool("BREAKWATER_CONCENTRATED_PROMOTE", "1"):
        return False
    reasons = {tok.strip() for tok in str(row.fail_reasons or "").split(",") if tok.strip()}
    if reasons - {"breadth_ok"}:
        return False
    if not (row.temporal_pass and row.direction_ok and row.mean_positive):
        return False
    if row.regime_confounded:
        return False
    if int(row.n) < 2000 or int(row.breadth_symbols_used) < 10:
        return False
    # The autotuned + cost-linked floor applies here too, so the hunt path
    # can never become a backdoor for a kind whose cost makes the edge
    # uneconomic (spot at tier-1 cost would otherwise slip in).
    return float(row.mean_ret_costadj) >= max(
        _concentrated_min_mean(), _effective_floor(row.kind, pool_floors)
    )


# === Multi-horizon robustness gate (promotion-time) ===
def _promotion_multi_horizon_min_passes() -> int:
    """Minimum number of distinct horizons per slice family required for promotion.

    Default: 1 (off / legacy behavior).
    Suggested quick-win: 2 (robustness without nuking the book).
    """
    raw = os.getenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    try:
        value = int(str(raw).strip())
    except (TypeError, ValueError):
        value = 1
    return max(1, value)


def _promotion_multi_horizon_select() -> str:
    """How to select which horizon to promote within a passing family."""
    mode = str(os.getenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")).strip().lower()
    allowed = {"edge", "edge_per_bar", "shortest", "longest"}
    return mode if mode in allowed else "edge_per_bar"


def _family_key(row: ValidatedSlice) -> tuple[str, str]:
    # Horizon intentionally excluded: defines a slice family. Keyed on the
    # horizon-stripped id rather than (feature, state, side) so an OI-cohort
    # slice (``feature@group:...``, perp_groups.py) is its own family and is
    # never collapsed into the global slice with the same feature/state/side.
    return (str(row.kind), _strip_horizon_suffix(str(row.slice_id)))


def _select_family_candidate(candidates: list[ValidatedSlice], *, mode: str) -> ValidatedSlice:
    if mode == "shortest":
        return min(candidates, key=lambda r: int(r.horizon_bars))
    if mode == "longest":
        return max(candidates, key=lambda r: int(r.horizon_bars))
    if mode == "edge":
        return max(candidates, key=lambda r: float(r.mean_ret_costadj))
    # default: edge_per_bar (tie-breaker: raw edge)
    return max(
        candidates,
        key=lambda r: (
            float(r.mean_ret_costadj) / max(1, int(r.horizon_bars)),
            float(r.mean_ret_costadj),
        ),
    )


def _truthy_bool_str(value) -> str:
    return "True" if str(value).strip() == "True" else "False"


def _convert_legacy_semantics_inplace(row: dict) -> None:
    """Ensure row has edge_is_directional_net and no edge_semantics_version key.
    Needed because DictWriter will raise if a row contains keys not in BOOK_HEADERS.
    """
    # Map any existing edge_semantics_version (net_v1/legacy_v0) to boolean.
    version = str(row.pop("edge_semantics_version", "") or "")
    flag = row.get("edge_is_directional_net")
    if flag is None or str(flag).strip() not in {"True", "False"}:
        if version == "net_v1":
            row["edge_is_directional_net"] = "True"
        elif version == "legacy_v0":
            row["edge_is_directional_net"] = "False"
        else:
            # Unknown/missing => treat as legacy/untrusted
            row["edge_is_directional_net"] = "False"
    else:
        row["edge_is_directional_net"] = _truthy_bool_str(flag)


_GREEN = "green"
_UNTESTED = "untested"
_GREEN_OR_UNTESTED = (_GREEN, _UNTESTED)


def _strip_horizon_suffix(slice_id: str) -> str:
    """Strip trailing :h<int> suffix if present, for tolerant lookup."""
    text = str(slice_id)
    # Find last :h<number> at end
    if ":h" in text:
        head, tail = text.rsplit(":h", 1)
        if tail.isdigit():
            return head
    return text


def _slice_asset_composition(
    asset_edges: list[AssetEdge],
) -> dict[tuple[str, str], dict]:
    """Per-(kind, slice_id) composition stats over per-asset rows.

    Keyed by ``(kind, slice_id)`` because SPOT and PERP share slice_ids; mixing
    them averages fee-dragged VALR SPOT assets into Hyperliquid PERP promotion
    decisions. Tolerant to slice_id with or without :h suffix within the same
    kind.
    """
    by_slice: dict[tuple[str, str], list[AssetEdge]] = defaultdict(list)
    for ae in asset_edges:
        kind = str(ae.kind or "").strip().upper()
        by_slice[(kind, ae.slice_id)].append(ae)
        stripped = _strip_horizon_suffix(ae.slice_id)
        if stripped != ae.slice_id:
            by_slice[(kind, stripped)].append(ae)
    comp: dict[tuple[str, str], dict] = {}
    for (kind, sid), rows in by_slice.items():
        seen_asset: dict[str, AssetEdge] = {}
        for ae in rows:
            key = ae.asset.upper()
            prev = seen_asset.get(key)
            if prev is None or ae.mean_ret_costadj > prev.mean_ret_costadj:
                seen_asset[key] = ae
        deduped = list(seen_asset.values())
        green = [e for e in deduped if e.asset_status == _GREEN]
        tradable = [e for e in deduped if e.asset_status in _GREEN_OR_UNTESTED]
        entry = {
            "n_assets": len(deduped),
            "n_green": len(green),
            "n_untested": sum(1 for e in deduped if e.asset_status == _UNTESTED),
            "n_tradable": len(tradable),
            "green_edge_mean": (sum(e.mean_ret_costadj for e in green) / len(green) if green else None),
            "tradable_edge_mean": (sum(e.mean_ret_costadj for e in tradable) / len(tradable) if tradable else None),
        }
        comp[(kind, sid)] = entry
        stripped = _strip_horizon_suffix(sid)
        if stripped != sid and (kind, stripped) not in comp:
            comp[(kind, stripped)] = entry
        if stripped == sid:
            for h in (12, 15, 20, 24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 21, 22, 23):
                suffixed = (kind, f"{sid}:h{h}")
                if suffixed not in comp:
                    comp[suffixed] = entry
    return comp


def _comp_for(
    comp: dict[tuple[str, str], dict] | None,
    row: ValidatedSlice,
) -> dict | None:
    if comp is None:
        return None
    kind = str(row.kind or "").strip().upper()
    c = comp.get((kind, row.slice_id))
    if c is None:
        c = comp.get((kind, _strip_horizon_suffix(row.slice_id)))
    return c


def _promo_edge(row: ValidatedSlice, comp: dict[tuple[str, str], dict] | None) -> float:
    """Effective promo edge for a slice (green-only mean, else pooled).

    The green-only mean is only used when the slice has enough green assets
    (>= min_green) to produce a stable estimate. With
    only 1-2 green assets out of 100+, the green-only mean is noisy and can
    be inflated by chance, which poisons the pool floor for everyone.
    """
    c = _comp_for(comp, row)
    if (
        c
        and c["green_edge_mean"] is not None
        and int(c.get("n_green", 0)) >= _get_min_green_assets()
    ):
        return c["green_edge_mean"]
    return row.mean_ret_costadj


def sync_book(
    *,
    validated_path: Path,
    book_path: Path,
    now: datetime | None = None,
    memory_path: Path | None = None,
    tenure: int | None = None,
) -> dict:
    now = now or datetime.now(timezone.utc)
    now_epoch = int(now.timestamp())

    # T8a demotion tenure: the HIP-3 lane drops a book row only after N
    # consecutive failed re-validations (default 2, env-overridable via
    # BREAKWATER_HIP3_SYNC_TENURE), so a single-run wobble - a regime
    # flicker or a boundary edge - cannot rotate the book mid-evidence-
    # window. Native stays at 1 (immediate drop): its ~12h cadence keeps
    # window deltas small enough that hysteresis already absorbs noise.
    if tenure is None:
        if "hip3" in Path(book_path).parts:
            try:
                tenure = max(1, int(os.getenv("BREAKWATER_HIP3_SYNC_TENURE", "2")))
            except ValueError:
                tenure = 2
        else:
            tenure = 1

    validated_rows = read_validated(validated_path)
    validated_all = [row for row in validated_rows if row.validated]
    existing_rows = read_book(book_path)
    existing = {row["slice_id"]: row for row in existing_rows}
    memory_path = memory_path or memory_path_for(book_path)
    memory = read_memory(memory_path)

    # Per-asset-aware promotion is ALWAYS on: read the conventional per-asset
    # edges file next to the validated file. If missing/empty (e.g. bare local
    # tests), fall back to the legacy pooled-edge promotion. read_asset_edges is
    # fail-closed on a bad schema, so a present-but-malformed file aborts.
    asset_edges_path = validated_path.parent / "asset_edges.csv"
    comp: dict[str, dict] | None = None
    if asset_edges_path.exists() and asset_edges_path.stat().st_size > 0:
        comp = _slice_asset_composition(read_asset_edges(asset_edges_path))

    # Autotuned quality bar: a NEW slice must sit inside the top
    # BREAKWATER_MIN_NET_EDGE_TOP_QUANTILE of this run's candidate pool for
    # its kind; an EXISTING slice only has to stay inside the looser KEEP
    # quantile (hysteresis, no boundary flapping). Both are backstopped by
    # the static + cost-linked floors inside _effective_floor, so the bar
    # can never price an edge below its cost of doing business.
    #
    # IMPORTANT: the pool is built from the POOLED edge (mean_ret_costadj),
    # NOT the green-only mean. Green-only means from slices with few green
    # assets (e.g. 2 out of 119) are noisy and inflate the floor for
    # everyone. The green-only mean is used for individual slice promotion
    # decisions (_row_promo_edge), not for computing the global quality bar.
    enter_q = _env_float("BREAKWATER_MIN_NET_EDGE_TOP_QUANTILE", "0.25")
    keep_q = _env_float("BREAKWATER_MIN_NET_EDGE_KEEP_QUANTILE", "0.40")
    pools: dict[str, list[float]] = {}
    for row in validated_rows:
        try:
            edge = float(row.mean_ret_costadj)
        except (TypeError, ValueError):
            continue
        pools.setdefault(str(row.kind), []).append(edge)
    enter_pool_floors = {k: _pool_edge_floor(v, enter_q) for k, v in pools.items()}
    keep_pool_floors = {k: _pool_edge_floor(v, keep_q) for k, v in pools.items()}

    def _green_breadth_ok(row: ValidatedSlice) -> bool:
        if comp is None:
            return True
        c = _comp_for(comp, row)
        return bool(c and c["n_green"] >= _get_min_green_assets())

    def _row_promo_edge(row: ValidatedSlice) -> float:
        return float(_promo_edge(row, comp))

    # Base promotability filter (legacy rules) + per-asset green-breadth floor.
    promotable = [
        row
        for row in validated_all
        if row.n >= MIN_BOOK_ROWS
        and _green_breadth_ok(row)
        and _directional_edge(row, enter_pool_floors, edge=_row_promo_edge(row))
        and _hip3_session_edge_ok(row)
    ]
    concentrated = [
        row for row in validated_rows
        if (not row.validated)
        and _is_concentrated_candidate(row, enter_pool_floors)
        and _hip3_session_edge_ok(row)
    ]
    # Prefer full validation; concentrated fills only if the family is absent.
    promotable_ids = {row.slice_id for row in promotable}
    promotable.extend(row for row in concentrated if row.slice_id not in promotable_ids)

    # Optional multi-horizon robustness promotion gate
    min_passes = _promotion_multi_horizon_min_passes()
    select_mode = _promotion_multi_horizon_select()
    families_considered = 0
    families_promoted = 0

    def _incumbent_candidate(candidates: list[ValidatedSlice]) -> ValidatedSlice | None:
        """Keep a passing horizon that is already profitable on paper instead of
        flip-flopping to a 0-trade sibling horizon on tiny edge_per_bar noise."""
        best: tuple[int, float, int, ValidatedSlice] | None = None
        for cand in candidates:
            live = existing.get(cand.slice_id)
            if live is not None:
                if str(live.get("status") or "") == DECAYED:
                    continue
                trades = _coerce_int(live.get("paper_trades"), 0)
                pnl = float(live.get("paper_pnl_zar") or 0.0)
                in_book = 1
            else:
                mem = memory.get((cand.slice_id, str(cand.kind).upper()))
                if mem is None:
                    continue
                trades = _coerce_int(mem.get("paper_trades"), 0)
                pnl = float(mem.get("paper_pnl_zar") or 0.0)
                in_book = 0
            if trades >= 1 and pnl > 0.0:
                rank = (in_book, pnl, trades)
                if best is None or rank > best[:3]:
                    best = (*rank, cand)
        return best[3] if best is not None else None

    if min_passes <= 1:
        to_promote = promotable
    else:
        by_family: dict[tuple[str, str, int, str], list[ValidatedSlice]] = defaultdict(list)
        for row in promotable:
            by_family[_family_key(row)].append(row)
        families_considered = len(by_family)

        to_promote = []
        for _, candidates in by_family.items():
            horizons = {int(r.horizon_bars) for r in candidates if int(r.horizon_bars) > 0}
            if len(horizons) < min_passes:
                continue
            chosen = _incumbent_candidate(candidates) or _select_family_candidate(
                candidates, mode=select_mode
            )
            to_promote.append(chosen)

        families_promoted = len(to_promote)

    # Carry-forward must be keyed off what actually promoted, not what merely validated,
    # otherwise a kind can be wiped when it validates rows but none pass promotion filters.
    promoted_kinds: set[str] = set()
    rows: list[dict] = []

    session_gate_blocked = sum(
        1
        for row in validated_all
        if row.n >= MIN_BOOK_ROWS
        and _directional_edge(row, enter_pool_floors)
        and not _hip3_session_edge_ok(row)
    )
    # Slices that passed the quality bar and session rule but failed only the
    # per-asset green-breadth floor (fewer than MIN_GREEN_ASSETS green assets).
    blocked_for_green_breadth = (sum(
        1
        for row in validated_all
        if row.n >= MIN_BOOK_ROWS
        and not _green_breadth_ok(row)
        and _directional_edge(row, enter_pool_floors, edge=_row_promo_edge(row))
        and _hip3_session_edge_ok(row)
    ) if comp is not None else 0)
    _promoted_gap = [(r, c) for r in to_promote if (c := _comp_for(comp, r)) is not None]
    summary: dict = {
        "validated": len(validated_all),
        "concentrated": len(concentrated),
        "promotable": len(promotable),
        "per_asset_aware": comp is not None,
        "green_assets_total": (sum(int(c["n_green"]) for _, c in _promoted_gap) if comp else 0),
        "promoted_green_fraction_mean": (
            round(sum(c["n_green"] / c["n_assets"] for _, c in _promoted_gap) / len(_promoted_gap), 4)
            if comp and _promoted_gap
            else None
        ),
        "blocked_for_green_breadth": blocked_for_green_breadth,
        # HIP-3 slices that passed the quality bar but failed the
        # session-match rule (edge not present in the tradable session).
        "session_gate_blocked": session_gate_blocked,
        # The effective bar this run (bps per kind): the highest of the
        # static floor, the cost-linked floor, and the pool percentile.
        "net_edge_floor_enter_bps": {
            k: f"{_effective_floor(k, enter_pool_floors) * 10000:.1f}" for k in sorted(pools)
        },
        "net_edge_floor_keep_bps": {
            k: f"{_effective_floor(k, keep_pool_floors) * 10000:.1f}" for k in sorted(pools)
        },
        "multi_horizon_min_passes": min_passes,
        "multi_horizon_select": select_mode,
        "families_considered": families_considered,
        "families_promoted": families_promoted,
        "monitored": 0,
        "decayed": 0,
        "cooldown": 0,
        "carried_kinds": [],
        "carried_total": 0,
        "carried_monitored": 0,
        "carried_cooldown": 0,
        "carried_decayed": 0,
        "paper_protected": 0,
        "research_rejected_dropped": 0,
        "cohort_unsearched_dropped": 0,
        "tenure_deferred": 0,
        "remembered": 0,
        "remembered_cooldown": 0,
        "remembered_decayed": 0,
        "memory_rows": 0,
        "carry_skipped_promoted": 0,
        "rows_total_after_sync": 0,
    }

    # Promote newly validated slices (filtered and/or gated)
    for row in to_promote:
        prior = existing.get(row.slice_id)
        remembered = None
        if prior is None:
            remembered = memory.get((row.slice_id, str(row.kind).upper()))
            if remembered is not None:
                summary["remembered"] += 1
                # A returning slice inherits its record, not a clean slate.
                # Clear last_signal_bar so a pre-drop timestamp cannot
                # insta-decay the slice on the next research run before it has
                # a chance to trade again.
                prior = {
                    "paper_trades": remembered.get("paper_trades") or "0",
                    "paper_wins": remembered.get("paper_wins") or "0",
                    "paper_losses": remembered.get("paper_losses") or "0",
                    "paper_pnl_zar": remembered.get("paper_pnl_zar") or "0",
                    "last_signal_bar": "",
                    "cooldown_until": remembered.get("cooldown_until") or "",
                }

        promoted_kinds.add(row.kind)

        cooldown_until = _coerce_int(prior.get("cooldown_until"), 0) if prior else 0
        if cooldown_until > now_epoch:
            status = COOLDOWN
            summary["cooldown"] += 1
            if remembered is not None:
                summary["remembered_cooldown"] += 1
        elif remembered is not None:
            # Same losing test a held slice faces; no staleness test, because a
            # slice that was out of the book could not have been signalling.
            paper_trades = _coerce_int(prior.get("paper_trades"), 0)
            paper_pnl = float(prior.get("paper_pnl_zar") or 0)
            if paper_trades >= PNL_DECAY_MIN_TRADES and paper_pnl < 0:
                status = DECAYED
                summary["decayed"] += 1
                summary["remembered_decayed"] += 1
            else:
                status = MONITORED
                summary["monitored"] += 1
        elif prior and prior.get("status") in (MONITORED, DECAYED):
            # A held row that is already decayed is re-tested, not reset:
            # before 2026-10-26 it fell through to the final branch and came
            # back as monitored on the next research run with the same
            # losing record (feat_cci_20:2:SHORT:h24, 3 trades / -7.35, was
            # re-admitted on 10-24 and 10-26). A returning slice with that
            # record is decayed via memory; a held one must be too.
            last_signal = _coerce_int(prior.get("last_signal_bar"), 0)
            paper_trades = _coerce_int(prior.get("paper_trades"), 0)
            paper_pnl = float(prior.get("paper_pnl_zar") or 0)
            stale = last_signal > 0 and (now_epoch - last_signal) > LIVE_DECAY_BARS * BAR_SECONDS
            losing = paper_trades >= PNL_DECAY_MIN_TRADES and paper_pnl < 0
            if stale or losing:
                status = DECAYED
                summary["decayed"] += 1
            else:
                status = MONITORED
                summary["monitored"] += 1
        else:
            status = MONITORED
            summary["monitored"] += 1

        row_comp = _comp_for(comp, row)
        rows.append(
            {
                "slice_id": row.slice_id,
                "kind": row.kind,
                "feature": row.feature,
                "state": str(row.state),
                "side": row.side,
                "status": status,
                "validated_at": now.isoformat(),
                "last_signal_bar": prior.get("last_signal_bar", "") if prior else "",
                "paper_trades": prior.get("paper_trades", "0") if prior else "0",
                "paper_wins": prior.get("paper_wins", "0") if prior else "0",
                "paper_losses": prior.get("paper_losses", "0") if prior else "0",
                "paper_pnl_zar": prior.get("paper_pnl_zar", "0") if prior else "0",
                "cooldown_until": prior.get("cooldown_until", "") if prior else "",
                "mean_ret_costadj": f"{row.mean_ret_costadj:.6f}",
                "n": str(row.n),
                "p_value": f"{row.p_value:.6f}",
                "horizon_bars": str(row.horizon_bars),
                "stop_atr_mult": f"{row.stop_atr_mult:.3f}",
                "source": (
                    "validated_concentrated"
                    if (not row.validated and _is_concentrated_candidate(row, enter_pool_floors))
                    else PROVENANCE_VALIDATED
                ),
                "hostile_unproven": "True" if row.hostile_unproven else "False",
                "edge_is_directional_net": "True",
                # Per-asset composition (blank when per-asset-aware mode off).
                "n_green": str(row_comp["n_green"]) if row_comp else "",
                "green_frac": (
                    f"{row_comp['n_green'] / row_comp['n_assets']:.3f}"
                    if row_comp and row_comp["n_assets"]
                    else ""
                ),
            }
        )

    # Build lookup of current-validated edges so carry-forward uses fresh
    # research data instead of stale promotion-time values.  A slice whose
    # edge has decayed below the floor in the current research run must NOT
    # survive on its old stored value.
    _current_validated: dict[str, float] = {}
    _current_rows: dict[str, ValidatedSlice] = {}
    for _vrow in validated_rows:
        _current_rows[_vrow.slice_id] = _vrow
        try:
            _current_validated[_vrow.slice_id] = float(_vrow.mean_ret_costadj)
        except (TypeError, ValueError):
            pass

    def _research_rejected(sid: str) -> bool:
        """This run's research scored the slice and said no.

        Carry-forward used to key only on the raw ``mean_ret_costadj`` staying
        above the keep floor, which never consulted ``validated``.  A slice
        failing ``regime_confounded`` / ``alpha<=0`` / ``direction_ok`` with a
        still-positive raw mean (bull-market beta) therefore stayed
        ``monitored`` indefinitely: on 2026-10-17, 31 of 53 book rows were
        research-rejected, 26 still tradeable, 61 paper trades for -25.8 ZAR.
        Slices absent from this run's output (another lane's research cycle)
        are not "rejected" and keep the legacy edge-floor behaviour.
        """
        current = _current_rows.get(sid)
        if current is None:
            # Cohort rows (``feature@oi_x``) are produced only by the native
            # PERP pass that also produced the global rows, so absence means
            # the lane no longer searches that slice (scope changed, cohort
            # too small). They are not another lane's cycle; drop them.
            # Without this the 102 price-feature cohort rows from the first
            # full run (10-27) would have carried on the stored edge forever.
            return group_of_slice(sid) is not None
        if current.validated:
            return False
        return not _is_concentrated_candidate(current, enter_pool_floors)

    _rejected_seen: set[str] = set()
    _streak_bumped: set[str] = set()

    def _carry_eligible(row: dict) -> bool:
        sid = str(row.get("slice_id") or "")
        if _research_rejected(sid):
            # T8a: under tenure, a rejected incumbent keeps its slot while
            # its consecutive-fail streak is still below the bar. The bump
            # is idempotent per run (_streak_bumped) because this predicate
            # is consulted from both the carry and the paper-veto loops.
            if tenure > 1 and sid not in _streak_bumped:
                _streak_bumped.add(sid)
                streak = _coerce_int(row.get("fail_streak"), 0) + 1
                row["fail_streak"] = str(streak)
                if streak < tenure:
                    summary["tenure_deferred"] += 1
                    # Grace bypasses the keep-floor checks: the row is
                    # bridging a re-validation wobble, not re-competing.
                    return True
            if sid not in _rejected_seen:
                _rejected_seen.add(sid)
                key = "research_rejected_dropped" if sid in _current_rows else "cohort_unsearched_dropped"
                summary[key] += 1
            return False
        # Passed this run's research: clear any tenure streak so a later
        # single failure starts a fresh count instead of inheriting stale ones.
        if row.get("fail_streak") not in (None, "", "0"):
            row["fail_streak"] = "0"
        # Use current research edge if available; fall back to stored value
        # only for slices not in this run's validated set (e.g. HIP-3 slices
        # from a separate research cycle).
        if sid in _current_validated:
            edge = _current_validated[sid]
        else:
            try:
                edge = float(row.get("mean_ret_costadj") or 0.0)
            except (TypeError, ValueError):
                return False
        try:
            n_rows = int(row.get("n") or 0)
        except (TypeError, ValueError):
            return False
        # Hysteresis: existing slices face the looser KEEP quantile.
        return n_rows >= MIN_BOOK_ROWS and edge >= _effective_floor(row.get("kind", ""), keep_pool_floors)

    def _paper_green(row: dict) -> bool:
        trades = _coerce_int(row.get("paper_trades"), 0)
        try:
            pnl = float(row.get("paper_pnl_zar") or 0.0)
        except (TypeError, ValueError):
            pnl = 0.0
        return trades >= 1 and pnl > 0.0

    def _signal_fresh(row: dict) -> bool:
        last_signal = _coerce_int(row.get("last_signal_bar"), 0)
        if last_signal <= 0:
            return False
        return (now_epoch - last_signal) <= LIVE_DECAY_BARS * BAR_SECONDS

    # Carry rows that still meet keep floors, regardless of whether their kind
    # was promoted this run. Previously this dropped all old rows of promoted
    # kinds, losing proven edges that hadn't traded yet.
    # Also apply staleness decay: carried rows that haven't seen a signal in
    # LIVE_DECAY_BARS should be dropped. PnL-based decay happens during
    # promotion, not here.
    carried = []
    promoted_ids = {str(r.get("slice_id") or "") for r in rows}
    for r in existing_rows:
        # A slice promoted this run already has its (fresh) row above. Carrying
        # the old row too produced duplicates -- 49 rows for 41 slices on
        # 2026-10-17 -- and a "monitored" twin that outlived a "decayed" verdict.
        if str(r.get("slice_id") or "") in promoted_ids:
            summary["carry_skipped_promoted"] = summary.get("carry_skipped_promoted", 0) + 1
            continue
        if not _carry_eligible(r):
            continue
        status = str(r.get("status") or "")
        if status == DECAYED:
            continue
        if status == MONITORED:
            last_signal = _coerce_int(r.get("last_signal_bar"), 0)
            stale = last_signal > 0 and (now_epoch - last_signal) > LIVE_DECAY_BARS * BAR_SECONDS
            if stale:
                r = dict(r)
                r["status"] = DECAYED
                summary["carried_decayed"] = summary.get("carried_decayed", 0) + 1
        carried.append(r)
    # Deduplicate by family key (kind, feature, state, side) keeping best
    # edge-per-bar. Without this, multiple horizons of the same family coexist.
    if carried:
        by_family: dict[tuple, list[dict]] = {}
        for r in carried:
            fkey = (str(r.get("kind")), str(r.get("feature")), str(r.get("state")), str(r.get("side")))
            by_family.setdefault(fkey, []).append(r)
        deduped = []
        for fkey, family_rows in by_family.items():
            if len(family_rows) == 1:
                deduped.append(family_rows[0])
            else:
                best = max(family_rows, key=lambda r: (
                    float(r.get("mean_ret_costadj") or 0) / max(1, _coerce_int(r.get("horizon_bars"), 1)),
                    float(r.get("mean_ret_costadj") or 0),
                ))
                deduped.append(best)
        carried = deduped
    if carried:
        summary["carried_kinds"] = sorted({str(r.get("kind")) for r in carried if r.get("kind")})
        summary["carried_total"] = len(carried)
        for r in carried:
            _convert_legacy_semantics_inplace(r)
            status = str(r.get("status") or "")
            if status == MONITORED:
                summary["carried_monitored"] += 1
            elif status == COOLDOWN:
                summary["carried_cooldown"] += 1
            elif status == DECAYED:
                summary["carried_decayed"] += 1

        rows.extend(carried)

    # Paper veto: a slice that is printing green stays even if this pass
    # promoted a different family of the same kind. Decay still kills losers.
    kept_ids = {str(r.get("slice_id") or "") for r in rows}
    paper_protected = []
    for r in existing_rows:
        sid = str(r.get("slice_id") or "")
        if not sid or sid in kept_ids:
            continue
        if str(r.get("status") or "") not in {MONITORED, COOLDOWN}:
            continue
        if not _carry_eligible(r) or not _paper_green(r):
            continue
        _convert_legacy_semantics_inplace(r)
        paper_protected.append(r)
        kept_ids.add(sid)
    if paper_protected:
        rows.extend(paper_protected)
    summary["paper_protected"] = len(paper_protected)

    # T8a churn telemetry: membership delta vs the pre-sync book, surfaced
    # through the callers' existing "book sync: {summary}" log line so every
    # dispatch reports kept/dropped/added/survival without yml changes.
    _pre_ids = {str(r.get("slice_id") or "") for r in existing_rows}
    _post_ids = {str(r.get("slice_id") or "") for r in rows}
    _kept_n = len(_pre_ids & _post_ids)
    summary["book_churn"] = {
        "kept": _kept_n,
        "dropped": len(_pre_ids - _post_ids),
        "added": len(_post_ids - _pre_ids),
        "survival": round(_kept_n / len(_pre_ids), 4) if _pre_ids else None,
    }

    summary["rows_total_after_sync"] = len(rows)
    _write_book(book_path, rows)

    # Update memory: every row still in the book is "held" (or "admitted" if
    # it has no prior row); every prior row that is gone is "dropped" with the
    # reason research gave, so a later return can be judged against it.
    now_iso = now.isoformat()
    final_ids = {str(r.get("slice_id") or "") for r in rows}
    for r in rows:
        sid = str(r.get("slice_id") or "")
        _remember(memory, r, now_iso=now_iso, event="held" if sid in existing else "admitted")
    dropped_keys: set[tuple[str, str]] = set()
    for r in existing_rows:
        sid = str(r.get("slice_id") or "")
        if not sid or sid in final_ids or _memory_key(r) in dropped_keys:
            continue
        dropped_keys.add(_memory_key(r))
        current = _current_rows.get(sid)
        if current is None:
            reason = "not_in_research"
        elif not current.validated:
            reason = str(current.fail_reasons or "").strip() or "not_validated"
        else:
            reason = "validated_not_promoted"
        _remember(memory, r, now_iso=now_iso, event="dropped", reason=reason)
    _write_memory(memory_path, memory)
    summary["memory_rows"] = len(memory)
    return summary


def reconcile_paper_stats_from_log(book_path: Path, log_path: Path) -> None:
    """Overwrite book paper_* from the realised trade log (source of truth).

    Paper persist used to omit the book, so git showed paper_trades=0 while
    the log was green. Idempotent: counts and pnl are recomputed from fills.

    Attribution is keyed by ``(slice_id, kind)``, not ``slice_id`` alone. Slice
    ids are shared between venues - the same pooled slice_id exists as both a
    SPOT row and a PERP row - so a slice_id-only join let the PERP row inherit
    every SPOT fill's count and P&L. Measured on committed state:
    `feat_close_pos_ma:1:LONG:h24` is a PERP-labelled row whose 37 recorded
    trades and +283.35 ZAR are entirely VALR ZAR spot fills (LINKZAR, BNBZAR,
    BTCUSDC). That phantom record is what made it a green island propping up a
    frozen lane, and what made the paper book's biggest winners look like they
    belonged to the perp lane.
    """
    if not book_path.exists() or not log_path.exists():
        return
    totals: dict[tuple[str, str], dict] = {}
    try:
        with log_path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if str(row.get("outcome") or "") not in {"win", "loss"}:
                    continue
                if str(row.get("exit_reason") or "") in {"regime", "not_book", "no_price", "adverse"}:
                    continue
                sid = str(row.get("slice_id") or "")
                if not sid:
                    continue
                kind = str(row.get("kind") or "").strip().upper()
                key = (sid, kind)
                bucket = totals.setdefault(key, {"trades": 0, "wins": 0, "losses": 0, "pnl": 0.0})
                bucket["trades"] += 1
                try:
                    pnl = float(row.get("pnl_zar") or 0.0)
                except (TypeError, ValueError):
                    pnl = 0.0
                bucket["pnl"] += pnl
                if str(row.get("pnl_outcome") or row.get("outcome")) == "win" or pnl > 0:
                    bucket["wins"] += 1
                else:
                    bucket["losses"] += 1
    except OSError:
        return
    rows = read_book(book_path)
    changed = False
    for row in rows:
        sid = str(row.get("slice_id") or "")
        row_kind = str(row.get("kind") or "").strip().upper()
        stats = totals.get((sid, row_kind))
        if not stats:
            continue
        new_trades = str(stats["trades"])
        new_pnl = f"{stats['pnl']:.4f}"
        if row.get("paper_trades") != new_trades or row.get("paper_pnl_zar") != new_pnl:
            row["paper_trades"] = new_trades
            row["paper_wins"] = str(stats["wins"])
            row["paper_losses"] = str(stats["losses"])
            row["paper_pnl_zar"] = new_pnl
            changed = True
        _convert_legacy_semantics_inplace(row)
    if changed:
        _write_book(book_path, rows)


def _should_cooldown_after_stopout(row: dict) -> bool:
    """A stopout only cools a slice that is actually bleeding.

    The stopout cooldown exists to stop feeding a slice that is losing money.
    It was previously applied on *any* stopout, which meant a slice sitting on
    a healthy cumulative profit was benched for taking an ordinary -1R stop
    inside a positive expectancy.

    That is exactly what put the native lane into coma on 2026-09-08:
    `feat_ext_vs_ma_20:0:LONG:h24` was the only profitable slice in the book
    (+42.62 ZAR over 13 closes) and was cooled twice, for a -1.020R stop
    (PUMPUSDC) and a -1.092R stop (BTCUSDC). A cooled slice is not monitored,
    so it cannot be selected, so the frozen native lane was left with zero
    tradable slices: no entry can open, no close can print, and the lane can
    never earn its way back out.

    The loss is still recorded in every case, so decay, the green gate and the
    paper P&L eviction judge all still see it. Only the cooldown is withheld.
    """
    return float(row.get("paper_pnl_zar") or 0.0) <= 0.0


def apply_signal_feedback(
    book_path: Path,
    slice_id: str,
    *,
    bar_epoch: int,
    outcome: str,
    pnl_zar: float,
    stopout: bool = False,
    now: datetime | None = None,
) -> None:
    """Update per-slice paper outcomes.

    Losses are recorded always. Cooldown is applied ONLY when stopout=True.
    """
    now = now or datetime.now(timezone.utc)
    rows = read_book(book_path)
    for row in rows:
        if row["slice_id"] != slice_id:
            continue
        row["last_signal_bar"] = str(bar_epoch)

        trades = _coerce_int(row.get("paper_trades"), 0) + 1
        row["paper_trades"] = str(trades)
        current_pnl = float(row.get("paper_pnl_zar") or 0.0)
        row["paper_pnl_zar"] = f"{(current_pnl + pnl_zar):.4f}"
        if outcome == "win":
            row["paper_wins"] = str(_coerce_int(row.get("paper_wins"), 0) + 1)
            row["cooldown_until"] = ""
            if row.get("status") == COOLDOWN:
                row["status"] = MONITORED
        else:
            row["paper_losses"] = str(_coerce_int(row.get("paper_losses"), 0) + 1)
            if stopout and _should_cooldown_after_stopout(row):
                row["cooldown_until"] = str(bar_epoch + STOPOUT_COOLDOWN_BARS * BAR_SECONDS)
                row["status"] = COOLDOWN
        # Ensure marker exists for safety if book was older
        _convert_legacy_semantics_inplace(row)

    _write_book(book_path, rows)


def _write_book(path: Path, rows: list[dict]) -> None:
    import fcntl

    # Ensure no legacy-only keys sneak into the writer
    for row in rows:
        _convert_legacy_semantics_inplace(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Lock file to prevent corruption from concurrent research/paper runs.
    lock_path = path.with_suffix(path.suffix + ".lock")
    lock_fd = open(lock_path, "w")
    try:
        fcntl.flock(lock_fd.fileno(), fcntl.LOCK_EX)
        file_descriptor, temporary_name = tempfile.mkstemp(
            prefix=path.name + ".", suffix=".tmp", dir=path.parent
        )
        try:
            with os.fdopen(file_descriptor, "w", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=BOOK_HEADERS)
                writer.writeheader()
                writer.writerows(rows)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary_name, path)
        except Exception:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass
            raise
    finally:
        fcntl.flock(lock_fd.fileno(), fcntl.LOCK_UN)
        lock_fd.close()


def read_cooldown_journal(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        payload = json.loads(path.read_text())
        return payload if isinstance(payload, list) else []
    except (OSError, json.JSONDecodeError):
        return []
