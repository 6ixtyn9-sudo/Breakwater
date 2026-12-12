"""Restart-safe guardian, universe scanner and guarded executor.

Upgrades:
- _frames() now honors BREAKWATER_SPOT_CANDLE_COUNT / BREAKWATER_PERP_CANDLE_COUNT
  (instead of hardcoding 300).
- research_pass() now supports multi-horizon research via BREAKWATER_RESEARCH_HORIZONS.
  When multiple horizons are used, slice_id is tagged with :h{horizon} to avoid
  collisions in the book (sync_book uses slice_id as the primary key).
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

import pandas as pd

from breakwater import perp_groups
from breakwater.account import (
    EquityValuator,
    aggregate_open_stop_risk_zar,
    unprotected_positions,
    validate_api_key_permissions,
)
from breakwater.config import Settings
from breakwater.discovery import prepare_pooled
from breakwater.execution import TradeExecutor
from breakwater.features import FEATURE_COLUMNS, candle_frame, compute_price_features
from breakwater.hip3 import read_hip3_universe
from breakwater.hip3_breaker import entries_allowed
from breakwater.hip3_research import classify_market
from breakwater.hyperliquid import HyperliquidReadOnlyVenue
from breakwater.lane_gate import (
    compute_green_gate,
    filter_green_book_rows,
    lane_tradability,
)
from breakwater.ledger import Ledger
from breakwater.market import (
    MarketCatalog,
    authoritative_server_time,
    fetch_recent_candles,
)
from breakwater.models import Candle, Lifecycle, PairType, Side
from breakwater.monitor import SliceSignal, monitor_book, regime_of, signal_pair_type
from breakwater.paper_trade import append_log, read_positions, run_paper_cycle
from breakwater.perpdata import fetch_perp_candles, fetch_perp_candles_for_pair, pair_to_coin
from breakwater.positioning_features import POSITIONING_FEATURE_COLUMNS, PositioningContext
from breakwater.promotion import PromotionRegistry
from breakwater.regime_tracker import (
    compute_regime_snapshot,
    regime_shift_dict,
    update_regime_state,
)
from breakwater.research_lifecycle import read_book
from breakwater.risk import RiskManager
from breakwater.risk_state import RiskStateStore
from breakwater.short_inventory import (
    compute_short_inventory,
    write_short_inventory,
)
from breakwater.spread_research import spread_stats, write_spreads
from breakwater.status import append_status
from breakwater.strategy import detect_big_wave
from breakwater.universe import (
    UniverseSnapshot,
    has_direct_hyperliquid_perps,
    ingest_universe,
    is_legacy_universe,
    read_universe,
    write_universe,
)
from breakwater.validation import (
    AssetEdge,
    build_asset_edge_lookup,
    read_asset_edges,
    write_asset_edges,
)
from breakwater.valr import ValrClient


class GuardianHalt(RuntimeError):
    pass


def _env_bool(name: str, default: str = "0") -> bool:
    value = str(os.getenv(name, default)).strip().lower()
    return value in {"1", "true", "yes", "y", "on"}


# VALR Perps are retired as a venue (2026-09-24).
#
# The account cannot reach them: every authenticated /simple-futures endpoint
# answers HTTP 401 (code -93). ``scripts/perps_canary.py`` exists to prove
# exactly that, and it used to end with "will detect automatically when this
# changes". That assumption is dead - the choke is at the venue, not in this
# code, and it is not going to clear.
#
# Why the halt had to go: ``guardian()`` raised GuardianHalt whenever perp state
# was unverifiable **in live mode**. An endpoint that can never answer therefore
# made live mode impossible to start - a permanent, silent block on the entire
# live path, including the spot path, which needs nothing from VALR Perps.
#
# The halt existed so live trading would not run blind on perp exposure. That
# concern does not reach here: the executor refuses VALR futures unconditionally
# (``execution.TradeExecutor`` -> ``PerpetualActivationBlocked``), so this system
# cannot open a VALR perp position to be blind to. Hyperliquid is the
# authoritative perp venue and carries its own read-only position state.
#
# Residual risk, stated plainly: a position opened by hand in the VALR web app
# would not be visible on this path. That is why the retirement is a named,
# visible switch instead of a deleted check -
# ``BREAKWATER_VALR_PERPS_RETIRED=0`` restores the old halt exactly.
VALR_PERPS_RETIRED = _env_bool("BREAKWATER_VALR_PERPS_RETIRED", "1")


def _coerce_int(value, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _fee_bps_env(name: str, default: str) -> float:
    try:
        value = float(os.getenv(name, default))
    except (TypeError, ValueError):
        return float(default)
    return value if math.isfinite(value) and value >= 0 else float(default)


def _research_max_pairs(default: int = 60) -> int:
    raw = _coerce_int(os.getenv("BREAKWATER_RESEARCH_MAX_PAIRS", str(default)), default)
    return max(8, min(200, raw))


def _compact_paper_status(paper_result: dict) -> dict:
    compact = {
        key: value
        for key, value in paper_result.items()
        if key not in {"counterfactual", "performance"}
    }
    performance = paper_result.get("performance") or {}
    compact["performance"] = {
        key: performance.get(key)
        for key in ("closed", "wins", "pnl_zar", "by_side", "by_exit")
    }
    counterfactual = paper_result.get("counterfactual") or {}
    compact["counterfactual"] = {
        key: counterfactual.get(key)
        for key in (
            "active_trackers",
            "completed",
            "completed_this_cycle",
            "state_error",
            "prospective_only",
            "limitations",
            "control",
            "by_policy",
        )
    }
    return compact


def _parse_horizons_env() -> list[int]:
    """Parse research horizons.

    Preferred:
      BREAKWATER_RESEARCH_HORIZONS="6,12,24"

    Fallback (existing behavior):
      BREAKWATER_RESEARCH_HORIZON_BARS="6"
    """
    raw = str(os.getenv("BREAKWATER_RESEARCH_HORIZONS", "")).strip()
    if raw:
        horizons: list[int] = []
        for chunk in raw.split(","):
            chunk = chunk.strip()
            if not chunk:
                continue
            try:
                h = int(chunk)
            except ValueError:
                continue
            if h < 1:
                continue
            if h not in horizons:
                horizons.append(h)
        if horizons:
            # Safety clamp: avoid accidental huge runs from bad config.
            # Default stays 8; raise via BREAKWATER_RESEARCH_HORIZONS_MAX.
            max_h = _coerce_int(os.getenv("BREAKWATER_RESEARCH_HORIZONS_MAX", "8"), 8)
            max_h = max(1, min(24, max_h))
            return horizons[:max_h]

    horizon = _coerce_int(os.getenv("BREAKWATER_RESEARCH_HORIZON_BARS", "1"), 1)
    if horizon < 1:
        horizon = 1
    return [horizon]


def _hip3_decimal_env(name: str, default: str) -> Decimal:
    from decimal import InvalidOperation

    try:
        value = Decimal(os.getenv(name, default))
    except (InvalidOperation, TypeError, ValueError):
        value = Decimal(default)
    return value if value.is_finite() else Decimal(default)


def _read_json_quiet(path) -> dict:
    try:
        payload = json.loads(Path(path).read_text())
        return payload if isinstance(payload, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def _read_discovered_objects(path) -> list:
    """Minimal duck-typed SHORT/LONG rows for the research audit helper."""
    import csv

    out = []
    if not Path(path).exists():
        return out
    try:
        with Path(path).open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                class _Row:
                    pass
                obj = _Row()
                obj.slice_id = str(row.get("slice_id") or "")
                obj.side = str(row.get("side") or "")
                obj.mean_ret_costadj = _coerce_float(row.get("mean_ret_costadj"), 0.0)
                obj.validated = False
                obj.fail_reasons = ""
                out.append(obj)
    except OSError:
        return []
    return out


def _coerce_float(value, default: float) -> float:
    try:
        return float(str(value))
    except (TypeError, ValueError):
        return default


def _asset_edge_status_counts(
    lookup: dict[tuple[str, str], str],
) -> dict[str, int]:
    """Count per-asset verdicts in a lookup so operators can see the gate's effect.

    The lookup maps (slice_id, asset) -> asset_status. Counting the statuses
    makes it obvious whether the per-asset gate is actually discriminating
    (blocked > 0) or is largely decorative (most assets untested/allowed).
    """
    counts = {"green": 0, "blocked": 0, "untested": 0}
    for status in lookup.values():
        counts[status] = counts.get(status, 0) + 1
    return counts


def _short_research_audit(validated, discovered) -> dict:
    """Compact research-side SHORT audit.

    Returns how many shorts the discovery produced, how many validated, the
    best validated/eligible short edge, and the dominant reasons the rest
    failed. This makes "the system has no short inventory" a researched fact
    rather than an inference.
    """
    from collections import Counter

    shorts_validated = [row for row in validated if str(row.side).upper() == "SHORT"]
    shorts_discovered = [row for row in discovered if str(getattr(row, "side", "") or "").upper() == "SHORT"]
    shorts_ok = [row for row in shorts_validated if row.validated]

    floor = _coerce_float(os.getenv("BREAKWATER_MIN_NET_EDGE", "0.004"), 0.004)
    eligible = [row for row in shorts_validated if row.mean_ret_costadj >= floor]
    best = max(shorts_validated, key=lambda row: row.mean_ret_costadj, default=None)
    best_failing = max(
        [row for row in shorts_validated if not row.validated],
        key=lambda row: row.mean_ret_costadj,
        default=None,
    )

    reasons = Counter()
    for row in shorts_validated:
        for token in str(row.fail_reasons or "").split(","):
            token = token.strip()
            if token:
                reasons[token] += 1

    return {
        "shorts_discovered": len(shorts_discovered),
        "shorts_validated": len(shorts_validated),
        "shorts_passing": len(shorts_ok),
        "shorts_eligible_floor_bps": int(floor * 10_000),
        "shorts_eligible": len(eligible),
        "best_short_edge_bps": round(best.mean_ret_costadj * 10_000, 1) if best else 0.0,
        "best_short_fail_reasons": str(best.fail_reasons or "") if best else "",
        "best_short_n": int(getattr(best, "n", 0)) if best else 0,
        "best_short_breadth": int(getattr(best, "breadth_symbols_used", 0)) if best else 0,
        "best_short_regime_confounded": bool(getattr(best, "regime_confounded", False)) if best else False,
        "best_failing_short_edge_bps": round(best_failing.mean_ret_costadj * 10_000, 1) if best_failing else 0.0,
        "best_failing_short_fail_reasons": str(best_failing.fail_reasons or "") if best_failing else "",
        "short_fail_reasons": reasons.most_common(6),
    }


def _tag_slice_id(slice_id: str, horizon_bars: int, *, multi: bool) -> str:
    """Ensure slice_id is unique per horizon when multi-horizon research is enabled."""
    if not multi:
        return slice_id
    suffix = f":h{int(horizon_bars)}"
    text = str(slice_id)
    return text if text.endswith(suffix) else f"{text}{suffix}"


def _retag_candidates_for_horizon(candidates, *, horizon_bars: int, multi: bool):
    """Return new candidate objects with horizon-tagged slice_id if multi-horizon enabled.

    Works for both discovery.SliceStat and validation.ValidatedSlice because both are
    dataclasses and both include slice_id.
    """
    if not multi:
        return candidates
    retagged = []
    for row in candidates:
        payload = asdict(row)
        payload["slice_id"] = _tag_slice_id(payload["slice_id"], horizon_bars, multi=True)
        retagged.append(type(row)(**payload))
    return retagged


class BreakwaterEngine:
    def __init__(
        self,
        settings: Settings,
        *,
        client: ValrClient | None = None,
        perp_venue=None,
    ):
        self.settings = settings
        self.client = client or ValrClient(
            api_key=settings.api_key,
            api_secret=settings.api_secret,
            allow_writes=settings.writes_allowed,
        )
        self.ledger = Ledger(
            settings.ledger_path,
            high_water_seed=(
                settings.mandate.initial_equity_zar if settings.mandate else Decimal(0)
            ),
        )
        self.catalog = MarketCatalog(self.client)
        # Injected VALR clients are primarily offline tests/tools; keep their
        # explicit metadata path unless a PERP venue is also injected.
        self.perp_venue = (
            perp_venue
            if perp_venue is not None
            else (HyperliquidReadOnlyVenue() if client is None else None)
        )
        self.risk = RiskManager(settings.mandate) if settings.mandate else None
        self.risk_state = RiskStateStore(
            settings.risk_state_path,
            high_water_seed=(
                settings.mandate.initial_equity_zar if settings.mandate else Decimal(0)
            ),
        )
        self.registry = PromotionRegistry(settings.registry_path)

    def _server_state(self) -> tuple[datetime, dict]:
        status = self.client.exchange_status()
        if str(status.get("status", "")).lower() != "online":
            raise GuardianHalt("VALR exchange does not report online")
        server_time = authoritative_server_time(self.client.server_time())
        drift = abs((datetime.now(timezone.utc) - server_time).total_seconds())
        if drift > 30:
            raise GuardianHalt("runner clock differs from VALR by more than 30 seconds")
        return server_time, status

    def _universe(self) -> UniverseSnapshot:
        snapshot = None
        try:
            snapshot = read_universe(self.settings.universe_path)
        except RuntimeError:
            # Corrupt universe file — re-ingest instead of halting
            snapshot = None
        if (
            snapshot is not None
            and not is_legacy_universe(snapshot)
            and has_direct_hyperliquid_perps(snapshot)
        ):
            try:
                as_of = datetime.fromisoformat(snapshot.as_of)
                if datetime.now(timezone.utc) - as_of < timedelta(days=7):
                    return snapshot
            except (TypeError, ValueError):
                pass
        snapshot = ingest_universe(self.client, perp_venue=self.perp_venue)
        write_universe(self.settings.universe_path, snapshot)
        return snapshot

    def _frames(self, targets: list[tuple[str, str]], server_time: datetime):
        """Fetch frames for targets.

        Env:
          - BREAKWATER_SPOT_CANDLE_COUNT (default 300, max 5000)
          - BREAKWATER_PERP_CANDLE_COUNT (default 300, max 5000)

        Notes:
          - Spot supports counts > 300 because market.fetch_recent_candles() pages now.
          - Perps supports counts up to 5000 via Hyperliquid public API.
        """
        frames = {}
        errors = {}

        spot_count = _coerce_int(os.getenv("BREAKWATER_SPOT_CANDLE_COUNT", "300"), 300)
        perp_count = _coerce_int(os.getenv("BREAKWATER_PERP_CANDLE_COUNT", "300"), 300)

        spot_count = max(60, min(5000, spot_count))
        perp_count = max(60, min(5000, perp_count))

        # Positioning inputs (funding / basis / OI / book) for native perps.
        # Loaded once per call; attached as pos_* columns so the feature pass
        # can derive the positioning features. Advisory: a failure here leaves
        # the columns NaN and the price-state features untouched.
        positioning = PositioningContext(
            self.settings.data_dir, now=server_time, lookback_hours=perp_count
        )

        for pair, kind in targets:
            if kind == "PERP":
                coin = pair_to_coin(pair) or (pair if ":" in pair else None)
                if coin is None:
                    # Designed skip (unmapped native pair). Not a fetch error.
                    continue
            else:
                coin = None
            try:
                if kind == "PERP":
                    # Native pairs resolve through the USDC mapping; HIP-3
                    # prefixed coins (dex:ASSET) are their own coin on the
                    # same public candle endpoint.
                    candles = (
                        fetch_perp_candles(coin, count=perp_count, server_time=server_time)
                        if ":" in pair
                        else fetch_perp_candles_for_pair(pair, count=perp_count, server_time=server_time)
                    )
                else:
                    candles = fetch_recent_candles(
                        self.client, pair, server_time, count=spot_count
                    )
                frame = candle_frame(candles)
                frame["symbol"] = pair.upper()
                if kind == "PERP" and ":" not in pair:
                    frame = positioning.attach(pair, kind, frame)
                frames[pair.upper()] = frame
            except Exception as exc:
                errors[pair.upper()] = f"{type(exc).__name__}: {exc}"[:140]

        self._positioning_summary = positioning.summary()
        return frames, errors

    def guardian(self) -> dict:
        server_time, exchange_status = self._server_state()
        specs = self.catalog.refresh()
        active_spot = self.catalog.active(PairType.SPOT)
        result = {
            "server_time": server_time.isoformat(),
            "exchange_status": exchange_status.get("status"),
            "active_spot_pairs": len(active_spot),
            "authenticated": self.settings.has_credentials,
            "mode": self.settings.mode,
        }
        if not self.settings.has_credentials:
            append_status(
                self.settings.status_path,
                "public_ok",
                self.settings.mode,
                json.dumps(result, sort_keys=True),
            )
            return result
        if self.risk is None:
            raise GuardianHalt("capital mandate is not configured for authenticated runs")
        key_info = self.client.current_api_key()
        permissions = validate_api_key_permissions(
            key_info, live=self.settings.mode == "live"
        )
        balances = self.client.balances()
        positions = self.client.open_positions()
        open_orders = self.client.open_orders()
        conditionals = self.client.conditional_orders() if positions else []
        missing_protection = unprotected_positions(positions, open_orders, conditionals)
        if missing_protection:
            pairs = ",".join(position.pair for position in missing_protection)
            append_status(
                self.settings.status_path,
                "unprotected_position",
                self.settings.mode,
                pairs,
            )
            raise GuardianHalt(f"open positions lack confirmed stop protection: {pairs}")
        perp_positions: list[dict] = []
        perp_error = None
        try:
            perp_positions = self.client.perps_positions()
        except Exception as exc:
            perp_error = f"{type(exc).__name__}: {exc}"
            # Retired venue: the choke is permanent, so an unreachable perps API
            # is an expected state, not a risk condition. See VALR_PERPS_RETIRED
            # above for why this no longer blocks live mode - and for the
            # residual risk that switch exists to make visible.
            if self.settings.mode == "live" and not VALR_PERPS_RETIRED:
                raise GuardianHalt(f"perp position state is unverifiable: {exc}") from exc
        if perp_error is None:
            perps_api = "available"
        elif VALR_PERPS_RETIRED:
            perps_api = "retired"
        else:
            perps_api = "unavailable"
        valuator = EquityValuator(self.client, specs)
        equity_zar = valuator.equity_zar(balances, positions)
        if perp_positions:
            usdc_zar = valuator.rate_to_zar("USDC")
            for row in perp_positions:
                margin = Decimal(str(row.get("margin") or 0))
                pnl = Decimal(str(row.get("unrealised_pnl") or 0))
                equity_zar += (margin + pnl) * usdc_zar
        high_water = self.risk_state.observe_equity(equity_zar)
        exposure_symbols = {position.pair for position in positions}
        exposure_symbols.update(str(row.get("pair") or "") for row in perp_positions)
        exposure_symbols.update(
            str(row.get("currencyPair") or row.get("pair") or "").upper()
            for row in open_orders
            if row.get("currencyPair") or row.get("pair")
        )
        # Aggregate risk leash. This used to pass a hard-coded Decimal(0),
        # which reads as "nothing at risk" and means the policy's
        # max_aggregate_open_risk_zar check could never fire - the limit was
        # configured, printed, and inert. It is now measured from the live book:
        # the distance from each position to its own resting stop. Anything the
        # guardian cannot measure (a protected position whose stop price or FX
        # rate will not resolve) is reported as unknown and fails closed.
        try:
            valuator = EquityValuator(self.client, specs)
            open_stop_risk_zar, risk_unknown = aggregate_open_stop_risk_zar(
                positions,
                open_orders,
                conditionals,
                last_price=lambda pair: self.client.market_summary(pair).last,
                quote_to_zar=valuator.rate_to_zar,
            )
        except Exception as exc:  # noqa: BLE001 - any failure means "unknown"
            open_stop_risk_zar = Decimal(0)
            risk_unknown = [f"aggregate open risk unavailable: {type(exc).__name__}"]
        if risk_unknown:
            append_status(
                self.settings.status_path,
                "aggregate_risk_unknown",
                self.settings.mode,
                "; ".join(risk_unknown)[:240],
            )
        # Realized-P&L reconciliation. The daily and seven-day loss limits
        # below read risk_state, and nothing ever wrote to it: outside the
        # tests, append_realized_pnl had no call sites, so realized_pnl_events
        # stayed empty, both figures were permanently 0 and neither limit
        # could fire. Same shape of bug as the aggregate leash above.
        # No-op until something trades live (no live_entry events to resolve).
        reconciliation = None
        try:
            from breakwater.reconcile import reconcile_realized_pnl

            valuator = EquityValuator(self.client, specs)
            reconciliation = reconcile_realized_pnl(
                client=self.client,
                ledger=self.ledger,
                risk_state=self.risk_state,
                server_time=server_time,
                quote_to_zar=valuator.rate_to_zar,
            ).as_dict()
        except Exception as exc:  # noqa: BLE001 - never break the guardian
            reconciliation = {"errors": [f"{type(exc).__name__}: {exc}"[:200]]}
        if reconciliation.get("errors") or reconciliation.get("unprotected"):
            append_status(
                self.settings.status_path,
                "reconcile_attention",
                self.settings.mode,
                json.dumps(reconciliation, sort_keys=True)[:900],
            )

        risk_state = self.risk.check_account(
            equity_zar=equity_zar,
            high_water_zar=high_water,
            daily_pnl_zar=self.risk_state.daily_pnl(server_time),
            seven_day_pnl_zar=self.risk_state.seven_day_pnl(server_time),
            open_positions=len(exposure_symbols),
            aggregate_open_risk_zar=open_stop_risk_zar,
            aggregate_open_risk_unknown=bool(risk_unknown),
        )
        result.update(
            {
                "equity_zar": str(equity_zar.quantize(Decimal("0.01"))),
                "high_water_zar": str(high_water.quantize(Decimal("0.01"))),
                "positions": len(positions),
                "perp_positions": len(perp_positions),
                "perps_api": perps_api,
                "perp_state_error": perp_error,
                "valr_perps_retired": VALR_PERPS_RETIRED,
                "open_orders": len(open_orders),
                "exposure_slots": len(exposure_symbols),
                "risk_allowed": risk_state.allowed,
                "risk_reasons": list(risk_state.reasons),
                "aggregate_open_risk_zar": str(
                    open_stop_risk_zar.quantize(Decimal("0.01"))
                ),
                "aggregate_open_risk_unknown": risk_unknown,
                "max_aggregate_open_risk_zar": str(
                    self.risk.policy.max_aggregate_open_risk_zar
                ),
                "key_permissions": sorted(permissions),
                "key_ip_restricted": bool(key_info.get("allowedIpAddressCidr")),
                "mandate_configured": self.risk is not None,
                "reconciliation": reconciliation,
                "daily_pnl_zar": str(self.risk_state.daily_pnl(server_time)),
                "seven_day_pnl_zar": str(self.risk_state.seven_day_pnl(server_time)),
            }
        )
        event_id = hashlib.sha256(
            f"guardian|{server_time.isoformat()}|{equity_zar}".encode()
        ).hexdigest()
        self.ledger.append(event_id=event_id, kind="guardian", payload=result)
        append_status(
            self.settings.status_path,
            "guardian_ok" if risk_state.allowed else "risk_halted",
            self.settings.mode,
            json.dumps(result, sort_keys=True),
        )
        return result

    def _hip3_paper_ready(self) -> bool:
        """True when the latest HIP-3 research run armed the paper book.

        The gate file is written by the HIP-3 research workflow; a missing or
        unreadable file fails closed (no HIP-3 paper entries).
        """
        try:
            payload = json.loads(self.settings.hip3_gate_path.read_text())
        except (OSError, ValueError, TypeError):
            return False
        return bool(payload.get("paper_ready"))

    @staticmethod
    def _hip3_group_from_slice(slice_id: str) -> str:
        head = str(slice_id).split(":", 1)[0]
        return head[len("hip3_"):] if head.startswith("hip3_") else head

    def short_inventory_audit(self, *, max_pairs: int = 12) -> dict:
        """On-demand same-cycle short observation.

        Unlike shadow_scan it does not touch paper, monitor, or the book. It
        fetches current frames, computes the native regime shift, and records
        validated SHORT slices whose feature state is active right now. The
        output is read-only and is persisted under research/short_inventory.json.
        """
        server_time, _ = self._server_state()
        self.catalog.refresh()
        universe = self._universe()
        targets = [
            (pair, kind)
            for kind in ("SPOT", "PERP")
            for pair in universe.ranked(kind, max_pairs)
        ]
        frames, frame_errors = self._frames(targets, server_time)
        frames_by_kind: dict[str, dict] = {"SPOT": {}, "PERP": {}}
        for pair, kind in targets:
            frame = frames.get(pair.upper())
            if frame is None:
                continue
            frames_by_kind[kind][pair.upper()] = frame

        regimes = {}
        for kind, bucket in frames_by_kind.items():
            for pair, frame in bucket.items():
                if frame is None or getattr(frame, "empty", True) or len(frame) < 200:
                    continue
                regimes[f"{kind}:{pair.upper()}"] = regime_of(frame)
        bear = sum(1 for value in regimes.values() if value == "bear")
        bull = sum(1 for value in regimes.values() if value == "bull")
        neutral = sum(1 for value in regimes.values() if value == "neutral")
        confirmed_bear = bool(bear / max(1, len(regimes)) >= 0.5 and bear > bull)

        short_inventory = compute_short_inventory(
            validated_path=self.settings.validated_path,
            discovered_path=self.settings.discovered_path,
            frames_by_kind=frames_by_kind,
            server_time=server_time,
            confirmed_bear=confirmed_bear,
        )
        if short_inventory.get("enabled"):
            write_short_inventory(
                self.settings.data_dir / "research" / "short_inventory.json",
                short_inventory,
            )
        return {
            "server_time": server_time.isoformat(),
            "regime_breadth": {"bear": bear, "bull": bull, "neutral": neutral},
            "confirmed_bear": confirmed_bear,
            "short_inventory": short_inventory,
            "frame_errors": frame_errors,
        }

    def hip3_short_audit(self, *, max_pairs: int = 60, apply_book: bool = False) -> dict:
        """On-demand HIP-3 short class-breadth audit (network required).

        Unlike the daily hip3-research run, this revalidates only SHORT rows on
        current HIP-3 class-pooled frames, so a single-name equity/index short
        that failed only ``breadth_ok`` can be upgraded without waiting for the
        03:40 cron. It is audit-only by default; ``apply_book`` (plus an
        existing paper-ready gate) is required to mutate validated/book state.
        """
        from breakwater.hip3 import read_hip3_universe
        from breakwater.hip3_research import (
            _apply_hip3_class_breadth,
            _candidate_rows,
            _stratified_select,
        )
        from breakwater.research_lifecycle import sync_book
        from breakwater.validation import read_validated, write_validated

        server_time, _ = self._server_state()
        self.catalog.refresh()
        universe = read_hip3_universe(self.settings.hip3_universe_path)
        if universe is None or not universe.rows:
            raise GuardianHalt("HIP-3 universe is missing; run hip3-discover first")

        native_venue = self.perp_venue or HyperliquidReadOnlyVenue()
        native_crypto = {instrument.coin.upper() for instrument in native_venue.instruments()}
        max_deviation = _hip3_decimal_env("BREAKWATER_HIP3_MAX_ORACLE_DEVIATION", "0.02")
        # Reuse the same selection/filtering as the HIP-3 research workflow.
        candidates = _candidate_rows(
            universe.rows,
            native_crypto=native_crypto,
            max_oracle_deviation=max_deviation,
        )
        selected = _stratified_select(
            candidates,
            max_pairs=max(8, min(150, max(8, max_pairs))),
        )
        if not selected:
            return {
                "server_time": server_time.isoformat(),
                "selected": 0,
                "error": "no active HIP-3 instruments passed pre-research safety gates",
            }

        targets = [(str(row.coin).upper(), "PERP") for row, _ in selected]
        frames, frame_errors = self._frames(targets, server_time)
        frames_by_class: dict[str, dict[str, pd.DataFrame]] = {}
        group_to_class: dict[str, str] = {}
        for row, market_class in selected:
            frame = frames.get(str(row.coin).upper())
            if frame is None or getattr(frame, "empty", True):
                continue
            group = f"{row.dex}_{market_class}_c{row.collateral_token}"
            frames_by_class.setdefault(market_class, {})[str(row.coin).upper()] = frame
            group_to_class[group] = market_class
        if not frames_by_class:
            return {
                "server_time": server_time.isoformat(),
                "selected": len(selected),
                "classes": 0,
                "error": "no HIP-3 frames could be fetched for the audit",
                "frame_errors": frame_errors,
            }

        validated = read_validated(self.settings.hip3_validated_path)
        discovered = _read_discovered_objects(self.settings.hip3_discovered_path)
        short_horizons = sorted({int(row.horizon_bars) for row in validated if str(row.side).upper() == "SHORT"})
        effective_cost = float(_hip3_decimal_env("BREAKWATER_HIP3_COST_BPS", "30"))
        merged = _apply_hip3_class_breadth(
            validated,
            frames_by_class=frames_by_class,
            group_to_class=group_to_class,
            effective_cost=effective_cost,
            horizons=short_horizons,
        )
        audit = _short_research_audit(merged, discovered)
        upgraded = [
            row
            for row in merged
            if str(row.side).upper() == "SHORT"
            and row.validated
            and str(getattr(row, "breadth_scope", "") or "") == "class"
        ]

        book_summary: dict = {"applied": False, "reason": "apply_book_flag_off"}
        if apply_book:
            gate = _read_json_quiet(self.settings.hip3_gate_path)
            paper_ready = bool((gate or {}).get("paper_ready"))
            if not paper_ready:
                book_summary = {"applied": False, "reason": "paper_gate_not_ready"}
            else:
                write_validated(self.settings.hip3_validated_path, merged)
                book_summary = sync_book(
                    validated_path=self.settings.hip3_validated_path,
                    book_path=self.settings.hip3_book_path,
                )
                book_summary = {"applied": True, **book_summary}

        result = {
            "server_time": server_time.isoformat(),
            "selected": len(selected),
            "classes": len(frames_by_class),
            "symbols_by_class": {
                market_class: len(frames)
                for market_class, frames in sorted(frames_by_class.items())
            },
            "short_horizons": short_horizons,
            "short_audit": audit,
            "class_upgraded_shorts": len(upgraded),
            "class_upgraded_ids": [str(row.slice_id) for row in upgraded[:20]],
            "book": book_summary,
            "frame_errors": frame_errors,
        }
        append_status(
            self.settings.hip3_status_path,
            "hip3_short_audit_done",
            self.settings.mode,
            json.dumps(result, sort_keys=True, default=str),
        )
        return result

    def shadow_scan(self, *, max_pairs: int = 12) -> dict:
        server_time, _ = self._server_state()
        self.catalog.refresh()
        universe = self._universe()
        book_rows = [
            row
            for row in read_book(self.settings.book_path)
            if row.get("status") == "monitored"
        ]
        # Green-account gate: a lane that has not printed positive paper P&L is
        # frozen (no new entries, no open continuation), and an individually
        # negative slice is blocked even inside a green lane.
        green_gate = compute_green_gate(self.settings.paper_log_path)
        book_rows, native_gate_blocked = filter_green_book_rows(book_rows, green_gate)
        lane_gate_blocked: list[dict] = list(native_gate_blocked)
        # Per-asset research map: which assets research proved carry (or do not
        # carry) each slice edge. Lookups are built lazily per lane so the gate
        # is only required when that lane is actually going to monitor/trade:
        # - native file is read only if the native book has monitored rows;
        # - HIP-3 file is read only if HIP-3 paper is active.
        # A missing file for a lane that IS active raises (fail-closed), so the
        # paper cycle never silently trades without the per-asset gate. A lane
        # that is not active does not need its file and must not crash the run.
        asset_edge_lookup: dict[tuple[str, str], str] = {}
        hip3_asset_edge_lookup: dict[tuple[str, str], str] = {}
        targets = [
            (pair, kind)
            for kind in ("SPOT", "PERP")
            for pair in universe.ranked(kind, max_pairs)
        ]
        seen = {(pair.upper(), kind) for pair, kind in targets}

        # HIP-3 paper path: opt-in (BREAKWATER_HIP3_PAPER) AND the research
        # run must have armed it in gate.json. Off by default, in which case
        # the native scan below runs exactly as before.
        hip3_active = False
        hip3_book_rows: list[dict] = []
        hip3_universe = None
        native_crypto: set[str] = set()
        hip3_flag = str(os.getenv("BREAKWATER_HIP3_PAPER", "0")).strip().lower() in {
            "1", "true", "yes", "on",
        }
        if hip3_flag and self._hip3_paper_ready():
            hip3_book_rows = [
                row
                for row in read_book(self.settings.hip3_book_path)
                if row.get("status") == "monitored"
            ]
            hip3_book_rows, hip3_gate_blocked = filter_green_book_rows(
                hip3_book_rows, green_gate
            )
            lane_gate_blocked.extend(hip3_gate_blocked)
            if hip3_book_rows:
                hip3_universe = read_hip3_universe(self.settings.hip3_universe_path)
                native_crypto = {
                    coin
                    for coin in (
                        pair_to_coin(pair) for pair in universe.symbols("PERP")
                    )
                    if coin
                }
                groups_in_book = {
                    self._hip3_group_from_slice(str(row["slice_id"]))
                    for row in hip3_book_rows
                }
                if hip3_universe is not None:
                    # Circuit breaker: while tripped (or its state file is
                    # unreadable) no NEW HIP-3 scan targets are appended, so
                    # no HIP-3 signals can form. Open positions are appended
                    # below unconditionally and still exit normally.
                    if entries_allowed(self.settings.hip3_breaker_path):
                        for row in hip3_universe.rows:
                            if not row.active:
                                continue
                            market_class = classify_market(
                                row.coin, native_crypto,
                                annotation_category=row.annotation_category,
                            )
                            group = f"{row.dex}_{market_class}_c{row.collateral_token}"
                            if group not in groups_in_book:
                                continue
                            key = (row.coin.upper(), "PERP")
                            if key not in seen:
                                targets.append((row.coin, "PERP"))
                                seen.add(key)
                    hip3_active = True

        for position in read_positions(
            self.settings.data_dir / "research" / "paper_positions.json"
        ):
            pair = str(position.get("pair") or "").upper()
            kind = str(position.get("kind") or "")
            if pair and kind and (pair, kind) not in seen:
                targets.append((pair, kind))
                seen.add((pair, kind))
        frames, frame_errors = self._frames(targets, server_time)
        frames_by_kind: dict[str, dict] = {"SPOT": {}, "PERP": {}}
        hip3_frames: dict[str, dict] = {}
        for pair, kind in targets:
            frame = frames.get(pair.upper())
            if frame is None:
                continue
            if kind == "PERP" and ":" in pair.upper():
                hip3_frames[pair.upper()] = frame
            else:
                frames_by_kind[kind][pair.upper()] = frame

        # Intraday regime-shift awareness. Detective only: it never promotes, it
        # only carries the current regime snapshot into this same paper cycle so
        # the system can (a) stop taking the wrong-direction entries and (b) exit
        # opposite-direction open positions when the macro game has flipped.
        # Hip-3 frames are excluded: calendar assets should not drive a crypto
        # regime call, and their own session gates already govern them.
        regime_shift = None
        native_regime_frames = {}
        if frames_by_kind.get("PERP"):
            native_regime_frames = {"PERP": frames_by_kind["PERP"]}
        elif frames_by_kind.get("SPOT"):
            native_regime_frames = frames_by_kind
        if native_regime_frames:
            regime_snapshot = compute_regime_snapshot(native_regime_frames)
            regime_shift = update_regime_state(
                self.settings.data_dir / "research" / "regime_state.json",
                regime_snapshot,
                now=server_time,
            )
        # Intraday short inventory: read-only observation of validated SHORT
        # slices (and clearly marked provisional fallback if opted in). It is
        # NEVER written to the book/paper; it only tells the system whether
        # there is a valid short it could arm when a bear macro shift confirms.
        short_inventory = None
        short_inventory_path = self.settings.data_dir / "research" / "short_inventory.json"
        if regime_shift is not None:
            short_inventory = compute_short_inventory(
                validated_path=self.settings.validated_path,
                discovered_path=self.settings.discovered_path,
                frames_by_kind=frames_by_kind,
                server_time=server_time,
                confirmed_bear=regime_shift.confirmed_bear,
            )
            if short_inventory.get("enabled"):
                write_short_inventory(short_inventory_path, short_inventory)
        signals: list[SliceSignal] = []
        blocked: list[dict] = []
        if book_rows:
            # Fail-closed for the active native lane.
            asset_edge_lookup = build_asset_edge_lookup(
                read_asset_edges(self.settings.asset_edges_path)
            )
            plain_rows, cohort_rows = perp_groups.split_book_rows(book_rows)
            signals, blocked = monitor_book(
                plain_rows,
                frames_by_kind,
                server_time=server_time,
                regime_shift=regime_shift,
                asset_edge_lookup=asset_edge_lookup,
            )
            # OI-cohort slices (perp_groups.py) fire only on the pairs research
            # judged them on: the per-asset edge rows name exactly those pairs.
            cohort_members = perp_groups.group_members_from_asset_edges(asset_edge_lookup)
            for group, rows in cohort_rows.items():
                members = cohort_members.get(group) or set()
                group_frames = {
                    pair: frame
                    for pair, frame in (frames_by_kind.get("PERP") or {}).items()
                    if pair.upper() in members
                }
                if not group_frames:
                    continue
                group_signals, group_blocked = monitor_book(
                    rows,
                    {"PERP": group_frames},
                    server_time=server_time,
                    regime_shift=regime_shift,
                    asset_edge_lookup=asset_edge_lookup,
                )
                signals.extend(group_signals)
                blocked.extend(group_blocked)
        else:
            signals = self._big_wave_fallback(targets, frames, server_time)

        # --- Multi-engine signals (momentum, mean reversion, lead/lag) ---
        # Run engines on the same frames the book monitor uses. Engine signals
        # are independent of the book — they don't need validated slices.
        engine_signals = self._run_engines(
            frames_by_kind, frames, server_time, regime_shift,
        )
        signals.extend(engine_signals)

        if hip3_active:
            # Fail-closed for the active HIP-3 lane.
            hip3_asset_edge_lookup = build_asset_edge_lookup(
                read_asset_edges(self.settings.hip3_asset_edges_path)
            )
            # Group-scoped matching: a HIP-3 slice validated on one
            # dex/class/collateral group must only fire on frames from that
            # group, never on native frames or other HIP-3 groups.
            groups_rows: dict[str, list[dict]] = {}
            for row in hip3_book_rows:
                groups_rows.setdefault(
                    self._hip3_group_from_slice(str(row["slice_id"])), []
                ).append(row)
            groups_frames: dict[str, dict] = {}
            if hip3_universe is not None:
                for coin, frame in hip3_frames.items():
                    row = next(
                        (u for u in hip3_universe.rows if u.coin.upper() == coin),
                        None,
                    )
                    if row is None:
                        continue
                    market_class = classify_market(
                        row.coin, native_crypto,
                        annotation_category=row.annotation_category,
                    )
                    groups_frames.setdefault(
                        f"{row.dex}_{market_class}_c{row.collateral_token}", {}
                    )[coin] = frame
            for group, rows in groups_rows.items():
                group_frames = groups_frames.get(group)
                if not group_frames:
                    continue
                group_signals, group_blocked = monitor_book(
                    rows,
                    {"PERP": group_frames},
                    server_time=server_time,
                    regime_shift=regime_shift,
                    asset_edge_lookup=hip3_asset_edge_lookup,
                )
                signals.extend(group_signals)
                blocked.extend(group_blocked)
        paper_result = None
        if self.settings.mode in {"shadow", "live"} and self.risk is not None:
            valuator = EquityValuator(self.client, self.catalog.refresh())
            # Paper only uses this rate for Hyperliquid's 10 USDC minimum-order
            # check, so a stale fallback cannot mis-size or mis-value a trade -
            # but it must be visible. The live guardian path has no fallback
            # and halts (fail closed) when the rate will not resolve.
            usdc_zar_fallback = False
            try:
                usdc_zar = valuator.rate_to_zar("USDC")
            except Exception:
                usdc_zar = Decimal("16.29")
                usdc_zar_fallback = True
            book_slice_ids = {
                str(row["slice_id"]) for row in book_rows
            } | {str(row["slice_id"]) for row in hip3_book_rows}
            paper_result = run_paper_cycle(
                signals=signals,
                frames=frames,
                policy=self.risk.policy,
                usdc_zar=usdc_zar,
                positions_path=self.settings.data_dir
                / "research"
                / "paper_positions.json",
                log_path=self.settings.paper_log_path,
                cooldown_path=self.settings.cooldown_path,
                book_path=self.settings.book_path,
                book_slice_ids=book_slice_ids,
                server_time=server_time,
                hip3_book_path=self.settings.hip3_book_path if hip3_active else None,
                hip3_breaker_path=(
                    self.settings.hip3_breaker_path if hip3_active else None
                ),
                regime_shift=regime_shift,
                green_gate=green_gate,
            )
            if usdc_zar_fallback:
                paper_result["usdc_zar_fallback"] = True
            def _append_blocked(entry: dict, guard: str) -> None:
                append_log(
                    self.settings.paper_log_path,
                    {
                        "closed_at": server_time.isoformat(),
                        "signal_id": "",
                        "pair": str(entry.get("pair") or ""),
                        "kind": str(entry.get("kind") or ""),
                        "slice_id": str(entry.get("slice_id") or ""),
                        "side": str(entry.get("side") or ""),
                        "entry_price": "",
                        "exit_price": "",
                        "stop_price": "",
                        "notional_zar": "0",
                        "pnl_zar": "0",
                        "outcome": "skipped",
                        "bars_held": "0",
                        "exit_reason": str(entry.get("reason") or guard),
                        "entry_guard": guard,
                        "regime": str(entry.get("regime") or ""),
                    },
                )

            for entry in blocked:
                _append_blocked(entry, str(entry.get("guard", "regime_blocked")))
            for entry in lane_gate_blocked:
                _append_blocked(
                    entry,
                    (
                        "lane_frozen"
                        if entry.get("reason") == "lane_not_green"
                        else "slice_not_green"
                    ),
                )
            paper_result["regime_blocked"] = len(blocked)
            paper_result["lane_gate_blocked"] = len(lane_gate_blocked)
            paper_result["session_blocked"] = sum(
                1 for entry in blocked if entry.get("guard") == "session_blocked"
            )
            paper_result["asset_not_green_blocked"] = sum(
                1 for entry in blocked if entry.get("guard") == "asset_not_green"
            )
        payloads = []
        for signal in signals:
            payload = {
                **{key: str(value) for key, value in asdict(signal).items()},
                "pair_type": signal_pair_type(signal.kind).value,
            }
            payloads.append(payload)
            self.ledger.append(
                event_id=signal.signal_id,
                kind="shadow_signal",
                payload=payload,
                strategy_id=signal.slice_id,
                pair=signal.pair,
            )
        errors = [{"pair": pair, "error": error} for pair, error in sorted(frame_errors.items())]
        result = {
            "server_time": server_time.isoformat(),
            "universe_symbols": {
                kind: len(universe.symbols(kind)) for kind in ("SPOT", "PERP")
            },
            "regime_shift": regime_shift_dict(regime_shift) if regime_shift is not None else None,
            "green_gate": green_gate.summary,
            # Coma alarm: a frozen lane with zero tradable slices can never
            # print the closes that would unfreeze it. That is an absorbing
            # state and must be visible, not silent.
            "lane_tradability": lane_tradability(
                green_gate,
                (row.get("slice_id") for row in book_rows),
                (row.get("slice_id") for row in hip3_book_rows),
            ),
            "per_asset_gate": {
                "native_rows": len(asset_edge_lookup),
                "native": _asset_edge_status_counts(asset_edge_lookup),
                "hip3_rows": len(hip3_asset_edge_lookup),
                "hip3": _asset_edge_status_counts(hip3_asset_edge_lookup),
                "asset_not_green_blocked": sum(
                    1 for entry in blocked if entry.get("guard") == "asset_not_green"
                ),
            },
            "short_inventory": (
                {
                    "candidates": short_inventory.get("candidates"),
                    "eligible": short_inventory.get("eligible"),
                    "observations": short_inventory.get("observations"),
                    "armable": short_inventory.get("armable"),
                    "armable_slices": short_inventory.get("armable_slices", []),
                    "armable_pairs": short_inventory.get("armable_pairs", []),
                }
                if short_inventory is not None
                else None
            ),
            "book_slices": len(book_rows),
            "hip3_paper": {
                "active": hip3_active,
                "book_slices": len(hip3_book_rows),
            },
            "pairs_checked": len(frames),
            "pair_errors": errors,
            "signals": payloads,
            "regime_blocked": len(blocked),
            "paper": paper_result,
            "mode": self.settings.mode,
        }
        status_detail = {
            "pairs_checked": len(frames),
            "signals": len(signals),
            "errors": len(errors),
            "pair_errors": errors[:8],
            "regime_blocked": len(blocked),
            "lane_gate_blocked": len(lane_gate_blocked),
            "asset_not_green_blocked": sum(
                1 for entry in blocked if entry.get("guard") == "asset_not_green"
            ),
        }
        if regime_shift is not None:
            status_detail["regime_shift"] = regime_shift_dict(regime_shift)
        status_detail["green_gate"] = green_gate.summary
        status_detail["per_asset_gate"] = {
            "native_rows": len(asset_edge_lookup),
            "native": _asset_edge_status_counts(asset_edge_lookup),
            "hip3_rows": len(hip3_asset_edge_lookup),
            "hip3": _asset_edge_status_counts(hip3_asset_edge_lookup),
        }
        if short_inventory is not None:
            status_detail["short_inventory"] = {
                "candidates": short_inventory.get("candidates"),
                "eligible": short_inventory.get("eligible"),
                "observations": short_inventory.get("observations"),
                "armable": short_inventory.get("armable"),
                "armable_slices": short_inventory.get("armable_slices", []),
                "armable_pairs": short_inventory.get("armable_pairs", []),
                "confirmed_bear": short_inventory.get("confirmed_bear"),
                "promote_enabled": short_inventory.get("promote_enabled"),
            }
        if paper_result is not None:
            status_detail["paper"] = _compact_paper_status(paper_result)
            # Hard no-action telemetry: when the book produced signals but the
            # paper cycle opened none, name the dominant blocker. This turns
            # "the system is doing nothing" into a diagnosable event rather
            # than an inference from several CSV files.
            if signals and int(paper_result.get("opened") or 0) == 0:
                funnel = {
                    "regime_blocked": int(paper_result.get("regime_blocked", len(blocked)) or 0),
                    "aggregate_risk_cap_skips": int(paper_result.get("aggregate_risk_cap_skips") or 0),
                    "aggregate_risk_unknown_skips": int(paper_result.get("aggregate_risk_unknown_skips") or 0),
                    "slice_full": int(paper_result.get("slice_full") or 0),
                    "pair_held": int(paper_result.get("pair_held") or 0),
                    "cluster_cap": int(paper_result.get("cluster_cap") or 0),
                    "family_vetoed": int(paper_result.get("family_vetoed") or 0),
                    "slot_full": int(paper_result.get("slot_full") or 0),
                    "skipped": int(paper_result.get("skipped") or 0),
                    "lane_gate_blocked": int(paper_result.get("lane_gate_blocked", len(lane_gate_blocked)) or 0),
                }
                dominant = max(funnel, key=funnel.get)
                status_detail["no_action_reason"] = dominant
                status_detail["no_action_funnel"] = funnel
        append_status(
            self.settings.status_path,
            "shadow_scan_done",
            self.settings.mode,
            json.dumps(status_detail, sort_keys=True),
        )
        return result

    def _run_engines(
        self,
        frames_by_kind: dict[str, dict],
        all_frames: dict[str, pd.DataFrame],
        server_time: datetime,
        regime_shift: object | None,
    ) -> list[SliceSignal]:
        """Run momentum, mean reversion, and lead/lag engines.

        These engines are independent of the book — they produce signals
        from price data alone, without needing validated slices.

        Fixes (Sep 17 audit, data-driven):
        - LONG only: SHORT has 0 positive mean in 7488 discovered, engine SELL -37 ZAR
        - Asia session only: Asia 37 bps vs US 9 bps in discovered, engine Asia 02 UTC +4.57 best
        - Min edge 20 bps (2x PERP cost): engine edge 1-8 bps <9 bps cost needs 70% win, actual 45%
        - Block losing hours 08-09,13 UTC: -13,-10,-15 ZAR in paper
        - Volume filter + profitable pairs focus
        """
        engine_flag = str(os.getenv("BREAKWATER_MULTI_ENGINE", "1")).strip().lower()
        if engine_flag not in {"1", "true", "yes", "on"}:
            return []

        # Data-driven session gate: Asia 00-07 UTC is 4x edge (37 bps vs 9 bps US)
        # Engine previously had NO gate and bled in EU open 08-09 UTC (-13,-10 ZAR)
        hour_utc = server_time.astimezone(timezone.utc).hour
        # Allow Asia (0-7) and US afternoon 18-21 where paper shows +10 ZAR at 18 UTC
        # Block EU open 08-09 and 13 UTC which are worst
        if hour_utc in (8, 9, 13):
            return []
        # Only allow Asia + US afternoon for engine, not full 24h
        # Env override: BREAKWATER_ENGINE_SESSIONS=asia,us
        allowed_engine_sessions = str(os.getenv("BREAKWATER_ENGINE_SESSIONS", "asia,us")).lower()
        # Map hour to session
        if 0 <= hour_utc <= 7:
            sess = "asia"
        elif 8 <= hour_utc <= 15:
            sess = "eu"
        elif 16 <= hour_utc <= 23:
            sess = "us"
        else:
            sess = "unknown"
        if sess not in allowed_engine_sessions:
            # If env says asia,us, block eu
            if not (sess == "asia" or (sess == "us" and 18 <= hour_utc <= 21)):
                # Strict Asia only outside 18-21
                if "asia" in allowed_engine_sessions and sess != "asia":
                    # Allow 18-21 US as exception because paper shows +10 ZAR at 18
                    if not (sess == "us" and 18 <= hour_utc <= 21):
                        return []

        from breakwater.engines.lead_lag import scan_lead_lag
        from breakwater.engines.mean_reversion import scan_mean_reversion
        from breakwater.engines.momentum import scan_momentum
        from breakwater.engines.ranker import rank_signals
        from breakwater.engines.simple_trend import scan_simple_trend

        engine_frames: dict[str, pd.DataFrame] = {}
        pair_kind: dict[str, str] = {}
        for kind, kind_frames in frames_by_kind.items():
            for pair, frame in kind_frames.items():
                if frame is not None and not frame.empty and len(frame) >= 60:
                    engine_frames[pair] = frame
                    pair_kind[pair] = kind

        if not engine_frames:
            return []

        regime = "unknown"
        if regime_shift is not None:
            regime = getattr(regime_shift, "label", "unknown")

        # Profitable pairs from paper: ARB +7.76, TAO +5.69, SUI +5.47
        # Ranking the engine universe by paper PnL was intended here and never
        # implemented: a BREAKWATER_ENGINE_TOP_PAIRS read used to sit on this
        # line, unused. It was removed rather than left as a knob that looks
        # load-bearing but is not (a malformed value would also have raised
        # inside the engine loop). Engines still scan every pair and rely on
        # edge filtering downstream.

        engine_results: dict[str, list] = {}
        for engine_name, scan_fn in [
            ("simple_trend", scan_simple_trend),
            ("momentum", scan_momentum),
            ("mean_reversion", scan_mean_reversion),
            ("lead_lag", scan_lead_lag),
        ]:
            try:
                result = scan_fn(engine_frames)
                if not result:
                    continue
                # FIX 1: LONG only — SHORT has 0 positive in 7488 discovered, SELL -37 ZAR in paper
                result = [r for r in result if r.side == "BUY"]
                # FIX 2: SELL in bull disabled, BUY in bear disabled (both directions)
                if regime == "bear":
                    result = [r for r in result if r.side != "BUY"]
                if regime == "bull":
                    result = [r for r in result if r.side != "SELL"]
                # FIX 3: Min edge 20 bps (2x PERP cost 9 bps) — was 1 bps, needs 70% win
                result = [r for r in result if r.edge >= 20.0]
                # FIX 4: Min confidence 0.4 (was 0.2) — filter noise
                result = [r for r in result if getattr(r, 'confidence', 0) >= 0.4]
                # FIX 5: Volume filter
                filtered = []
                for sig in result:
                    frame = engine_frames.get(sig.pair)
                    if frame is not None and "volume" in frame.columns:
                        vol = frame["volume"].astype(float)
                        if len(vol) >= 20:
                            avg_vol = vol.iloc[-20:-1].mean()
                            cur_vol = vol.iloc[-1]
                            if avg_vol > 0 and cur_vol < avg_vol * 0.5:
                                continue
                    # FIX 6: Profitable pairs filter — ARB, TAO, SUI, etc. have +7,+5,+5
                    # For now, allow all but boost confidence for top pairs in ranker
                    filtered.append(sig)
                if filtered:
                    engine_results[engine_name] = filtered
            except Exception as exc:
                import sys
                print(
                    f"[engine] {engine_name} raised {type(exc).__name__}: {exc}",
                    file=sys.stderr,
                )

        if not engine_results:
            return []

        max_engine_signals = int(os.getenv("BREAKWATER_MAX_ENGINE_SIGNALS", "3"))
        ranked = rank_signals(engine_results, max_signals=max_engine_signals, regime=regime)

        # Convert to SliceSignal format
        signals: list[SliceSignal] = []
        seen: set[str] = set()
        for r in ranked:
            side = Side.BUY if r.side == "BUY" else Side.SELL
            slice_id = f"engine_{r.engine}:{r.signal_type}:2:{r.side}:h{r.horizon_bars}:{r.pair}"
            bar_start = server_time.astimezone(timezone.utc)
            digest = hashlib.sha256(
                f"{r.pair}|{slice_id}|{bar_start.isoformat()}".encode()
            ).hexdigest()[:16]
            if digest in seen:
                continue
            seen.add(digest)

            kind = pair_kind.get(r.pair, "PERP")  # preserve original kind (SPOT/PERP)
            entry = Decimal(str(r.entry_price))
            stop = Decimal(str(r.stop_price))
            atr = Decimal(str(r.atr))

            if entry <= 0 or stop <= 0 or atr <= 0:
                continue

            # Convert edge from bps to fractional (SliceSignal.edge is fractional return)
            edge_fractional = r.edge / 10000.0

            signals.append(SliceSignal(
                signal_id=digest,
                pair=r.pair,
                kind=kind,
                slice_id=slice_id,
                feature=r.engine,
                state=2,
                side=side,
                observed_at=server_time.astimezone(timezone.utc),
                bar_start=bar_start,
                entry_price=entry,
                stop_price=stop,
                atr=atr,
                edge=edge_fractional,
                horizon_bars=r.horizon_bars,
                stop_atr_mult=1.5,
                regime=regime,
                hostile_unproven=True,
                asset_status="untested",
            ))

        return signals

    def _big_wave_fallback(
        self,
        targets: list[tuple[str, str]],
        frames: dict,
        server_time: datetime,
    ) -> list[SliceSignal]:
        signals: list[SliceSignal] = []
        for pair, kind in targets:
            frame = frames.get(pair.upper())
            if frame is None or frame.empty:
                continue
            pair_type = PairType.SPOT if kind == "SPOT" else PairType.FUTURE
            signal = detect_big_wave(
                self._candles_from_frame(frame),
                pair=pair.upper(),
                pair_type=pair_type,
                server_time=server_time,
            )
            if signal is None:
                continue
            signals.append(
                SliceSignal(
                    signal_id=signal.signal_id,
                    pair=pair.upper(),
                    kind=kind,
                    slice_id="big-wave",
                    feature="big-wave",
                    state=0,
                    side=signal.side,
                    observed_at=signal.observed_at,
                    bar_start=signal.candle_start,
                    entry_price=signal.entry_price,
                    stop_price=signal.stop_price,
                    atr=signal.atr,
                    edge=0.0,
                )
            )
        return signals

    def _candles_from_frame(self, frame) -> list[Candle]:
        candles = []
        for _, row in frame.iterrows():
            candles.append(
                Candle(
                    pair=str(row["symbol"]),
                    period_seconds=3600,
                    start=row["start"],
                    open=Decimal(str(row["open"])),
                    high=Decimal(str(row["high"])),
                    low=Decimal(str(row["low"])),
                    close=Decimal(str(row["close"])),
                    volume=Decimal(str(row["volume"])),
                )
            )
        return candles

    def operational_pass(self, *, max_pairs: int = 12) -> dict:
        guardian = self.guardian()
        scan = self.shadow_scan(max_pairs=max_pairs)
        result = {"guardian": guardian, "scan": scan, "execution": None}
        if self.settings.mode != "live":
            return result
        if guardian.get("risk_allowed") is not True:
            raise GuardianHalt("account risk gate blocks live execution")
        if guardian.get("exposure_slots", 0) != 0:
            return result
        specs = self.catalog.refresh()
        for payload in scan["signals"]:
            if payload.get("slice_id") != "big-wave":
                continue
            strategy_id = f"big-wave-{payload['pair']}-{str(payload['side']).lower()}"
            if self.registry.lifecycle(strategy_id) is not Lifecycle.LIVE_CAPPED:
                continue
            pair = str(payload["pair"])
            spec = specs[pair]
            summary = self.client.market_summary(pair)
            signal = detect_big_wave(
                fetch_recent_candles(
                    self.client,
                    pair,
                    datetime.fromisoformat(scan["server_time"]),
                ),
                pair=pair,
                pair_type=spec.pair_type,
                server_time=datetime.fromisoformat(scan["server_time"]),
                source_candidate_id=payload.get("source_candidate_id"),
            )
            if signal is None or signal.signal_id != payload["signal_id"]:
                raise GuardianHalt("signal changed during pre-execution confirmation")
            valuator = EquityValuator(self.client, specs)
            quote_to_zar = valuator.rate_to_zar(spec.quote_currency)
            plan = self.risk.plan_order(
                signal,
                spec,
                summary,
                quote_to_zar=quote_to_zar,
                equity_zar=Decimal(str(guardian["equity_zar"])),
            )
            receipt = TradeExecutor(self.client).execute(plan)
            execution = {
                "strategy_id": strategy_id,
                "signal_id": signal.signal_id,
                "pair": pair,
                "entry_order_id": receipt.entry_order_id,
                "protection_order_id": receipt.protection_order_id,
                "filled_quantity": str(receipt.filled_quantity),
                "average_price": str(receipt.average_price),
                # Required by breakwater.reconcile to price the close. Without
                # the side it cannot sign the P&L and refuses to guess; without
                # the quote currency it cannot convert to ZAR.
                "side": str(signal.side.value),
                "quote_currency": str(spec.quote_currency).upper(),
            }
            self.ledger.append(
                event_id=f"entry-{receipt.entry_order_id}",
                kind="live_entry",
                payload=execution,
                strategy_id=strategy_id,
                pair=pair,
            )
            append_status(
                self.settings.status_path,
                "live_entry_protected",
                self.settings.mode,
                json.dumps(execution, sort_keys=True),
            )
            result["execution"] = execution
            break
        return result

    def research_pass(self, *, max_pairs: int | None = None) -> dict:
        if max_pairs is None:
            max_pairs = _research_max_pairs()
        server_time, _ = self._server_state()
        self.catalog.refresh()
        universe = self._universe()

        from breakwater.discovery import _slice_stats, write_discovered
        from breakwater.research_lifecycle import sync_book
        from breakwater.validation import validate_slices, write_validated

        write_universe(self.settings.universe_path, universe)
        spot_targets = [(pair, "SPOT") for pair in universe.ranked("SPOT", max_pairs)]
        perp_targets = [(pair, "PERP") for pair in universe.ranked("PERP", max_pairs)]
        all_targets = spot_targets + perp_targets

        frames, frame_errors = self._frames(all_targets, server_time)
        if not frames:
            raise GuardianHalt(
                "no research frames could be fetched; refusing to overwrite "
                "research artifacts with empty results"
            )

        horizons = _parse_horizons_env()
        # Sharded runs have single horizon per shard but will be merged across horizons,
        # so we must still tag slice_ids with :h to keep them unique and to match asset_edges.
        shard_env = os.getenv("BREAKWATER_RESEARCH_SHARD", "").strip()
        multi = len(horizons) > 1 or bool(shard_env)

        discovered = []
        validated = []
        asset_edges: list[AssetEdge] = []

        # Round-trip execution cost in bps, shared with the paper engine.
        # Cost the PAIR, not the kind: VALR spot is 70 bps RT on ZAR quotes and
        # 20 bps on USDC/USDT, Hyperliquid perp is 9 bps. The pool default is
        # the fiat rate (the most expensive venue a pooled SPOT slice can
        # reach) and ``cost_bps_for_symbol`` applies each pair's own rate on top.
        #
        # Fiat-quoted spot used to be dropped from the research pool outright.
        # That did not stop it being traded: the paper engine was still filling
        # LINKZAR and LTCZAR at a real 70 bps round trip off rows promoted on a
        # cheaper ladder. Excluding a venue from research does not exclude it
        # from fills, it only hides its cost. Fiat pairs are now researched at
        # their true cost and must clear the same floor as everything else.
        from breakwater.costs import perp_round_trip_bps, spot_round_trip_bps

        perp_cost_bps = perp_round_trip_bps()
        spreads = []
        spread_errors: list[str] = []
        perp_group_summary: dict = {"enabled": perp_groups.enabled()}
        for kind, cost_bps in (("SPOT", spot_round_trip_bps()), ("PERP", perp_cost_bps)):
            # IMPORTANT: only include frames that actually exist (avoid KeyError).
            kind_frames = {}
            for pair, k in all_targets:
                if k != kind:
                    continue
                frame = frames.get(pair.upper())
                if frame is None:
                    continue
                kind_frames[pair.upper()] = frame

            pooled = _pool_frames(kind_frames)

            for horizon_bars in horizons:
                prepared = prepare_pooled(
                    pooled,
                    FEATURE_COLUMNS,
                    cost_bps,
                    horizon_bars=horizon_bars,
                    cost_bps_for_symbol=(spot_round_trip_bps if kind == "SPOT" else None),
                )
                found = _slice_stats(
                    prepared, kind, FEATURE_COLUMNS, horizon_bars=horizon_bars
                )

                # Make IDs horizon-unique if multi-horizon research is enabled.
                found = _retag_candidates_for_horizon(
                    found, horizon_bars=horizon_bars, multi=multi
                )

                checked = validate_slices(prepared, found, asset_edges=asset_edges)

                discovered.extend(found)
                validated.extend(checked)

                # Market-neutral spread evidence (advisory, perps only: both
                # legs need a short-able venue). Feeds no gate; see
                # docs/market_neutral_engine.md for the go/no-go read.
                if kind == "PERP":
                    try:
                        spreads.extend(
                            spread_stats(
                                prepared,
                                kind=kind,
                                feature_columns=FEATURE_COLUMNS,
                                horizon_bars=horizon_bars,
                            )
                        )
                    except Exception as exc:  # research-only; never fail the run
                        spread_errors.append(f"h{horizon_bars}: {exc}")

            # OI-cohort lane (perp_groups.py): the same discovery and
            # validation, run once per cohort beside the global pass. Cohort
            # slices carry ``feature@group`` ids; their per-asset edges are
            # written for cohort members only, which is what scopes them at
            # trade time. Advisory failure: the global pass is already done.
            if kind == "PERP" and perp_groups.enabled():
                try:
                    from breakwater.positioning_features import load_tape

                    assignment = perp_groups.assign_oi_groups(
                        kind_frames.keys(), load_tape(self.settings.data_dir), now=server_time
                    )
                except Exception as exc:
                    assignment = {}
                    perp_group_summary["error"] = f"{type(exc).__name__}: {exc}"[:140]
                group_features = perp_groups.feature_columns(FEATURE_COLUMNS)
                perp_group_summary["features"] = len(group_features)
                for group in perp_groups.GROUP_NAMES:
                    group_frames = {p: f for p, f in kind_frames.items() if assignment.get(p) == group}
                    perp_group_summary.setdefault("pairs", {})[group] = len(group_frames)
                    if not group_features or len(group_frames) < perp_groups.MIN_GROUPABLE_PAIRS // 3:
                        continue
                    group_pooled = _pool_frames(group_frames)
                    for horizon_bars in horizons:
                        group_prepared = prepare_pooled(
                            group_pooled, group_features, cost_bps, horizon_bars=horizon_bars
                        )
                        group_found = _slice_stats(
                            group_prepared, kind, group_features, horizon_bars=horizon_bars
                        )
                        group_found = perp_groups.retag_candidates(group_found, group)
                        group_found = _retag_candidates_for_horizon(
                            group_found, horizon_bars=horizon_bars, multi=multi
                        )
                        group_checked = validate_slices(
                            group_prepared, group_found, asset_edges=asset_edges
                        )
                        discovered.extend(group_found)
                        validated.extend(group_checked)
                        counts = perp_group_summary.setdefault("validated", {})
                        counts[group] = counts.get(group, 0) + sum(1 for r in group_checked if r.validated)

        write_discovered(self.settings.discovered_path, discovered)
        write_validated(self.settings.validated_path, validated)
        write_asset_edges(self.settings.asset_edges_path, asset_edges)
        spreads.sort(key=lambda row: (not row.qualifies, -row.t_nonoverlap))
        write_spreads(self.settings.spread_slices_path, spreads)

        # Research-side short audit: the daily pass must say plainly whether it
        # produced any short that qualifies. Shorts that cleared the floor but
        # failed on breadth/regime are reported so the operator knows *why* the
        # system has no short inventory, rather than only seeing zero.
        short_audit = _short_research_audit(validated, discovered)

        book_summary = sync_book(
            validated_path=self.settings.validated_path,
            book_path=self.settings.book_path,
            now=server_time,
        )

        # Record knob state in the committed research_done payload
        validation_require_bonferroni = os.getenv(
            "BREAKWATER_VALIDATION_REQUIRE_BONFERRONI", ""
        )
        validation_relaxed_min_passes = os.getenv(
            "BREAKWATER_VALIDATION_RELAXED_MIN_PASSES", ""
        )
        # Optional knobs (may be blank if not set)
        validation_strict_pass_floor = os.getenv("BREAKWATER_VALIDATION_STRICT_PASS_FLOOR", "")
        breadth_min_symbols = os.getenv("BREAKWATER_BREADTH_MIN_SYMBOLS", "")
        breadth_min_rows_per_symbol = os.getenv("BREAKWATER_BREADTH_MIN_ROWS_PER_SYMBOL", "")
        breadth_min_positive_fraction = os.getenv("BREAKWATER_BREADTH_MIN_POSITIVE_FRACTION", "")
        promotion_min_passes = os.getenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "")
        promotion_select = os.getenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "")
        promotion_require_contiguous = os.getenv(
            "BREAKWATER_PROMOTION_MULTI_HORIZON_REQUIRE_CONTIGUOUS", ""
        )
        min_net_edge = os.getenv("BREAKWATER_MIN_NET_EDGE", "")

        # Summarize dominant fail reasons (compact; durable)
        from collections import Counter

        fail_tokens = Counter()
        for row in validated:
            for tok in str(getattr(row, "fail_reasons", "") or "").split(","):
                tok = tok.strip()
                if tok:
                    fail_tokens[tok] += 1

        result = {
            "server_time": server_time.isoformat(),
            "universe": {k: len(universe.symbols(k)) for k in ("SPOT", "PERP")},
            "pairs_researched": len(frames),
            "frame_errors": [
                {"pair": pair, "error": error}
                for pair, error in sorted(frame_errors.items())
            ],
            "research_horizons": horizons,
            "spot_candle_count": _coerce_int(os.getenv("BREAKWATER_SPOT_CANDLE_COUNT", "300"), 300),
            "perp_candle_count": _coerce_int(os.getenv("BREAKWATER_PERP_CANDLE_COUNT", "300"), 300),
            "discovery_state_quantiles": os.getenv("BREAKWATER_DISCOVERY_STATE_QUANTILES", ""),
            "discovery_rolling_min_periods": os.getenv("BREAKWATER_DISCOVERY_ROLLING_MIN_PERIODS", ""),
            "discovered_slices": len(discovered),
            "validated_slices": len([row for row in validated if row.validated]),
            "regime_confounded_slices": len(
                [row for row in validated if row.regime_confounded]
            ),
            "hostile_unproven_slices": len(
                [row for row in validated if row.hostile_unproven]
            ),
            "per_asset_edges": {
                "rows": len(asset_edges),
                "green": sum(1 for row in asset_edges if row.asset_status == "green"),
                "blocked": sum(1 for row in asset_edges if row.asset_status == "blocked"),
                "untested": sum(1 for row in asset_edges if row.asset_status == "untested"),
            },
            "short_audit": short_audit,
            "spread_research": {
                "rows": len(spreads),
                "qualifying": sum(1 for row in spreads if row.qualifies),
                "best": [
                    {
                        "spread_id": row.spread_id,
                        "mean_bps": round(row.mean_ret_costadj * 10000.0, 2),
                        "t_nonoverlap": round(row.t_nonoverlap, 2),
                        "folds": row.fold_pattern,
                        "market_corr": round(row.market_corr, 3),
                        "qualifies": row.qualifies,
                    }
                    for row in spreads[:5]
                ],
                "errors": spread_errors,
            },
            "validation_require_bonferroni": validation_require_bonferroni,
            "validation_relaxed_min_passes": validation_relaxed_min_passes,
            "perp_groups": perp_group_summary,
            "book": book_summary,
        }

        # status.csv detail is bounded at 64 000 chars; a payload that ever
        # exceeds it drops its bulkiest keys under a _truncated block that names
        # the dropped keys and the original length.
        status_detail = {
            "server_time": server_time.isoformat(),
            "pairs_researched": len(frames),
            "frame_errors": len(frame_errors),
            "pair_errors": [
                {"pair": pair, "error": error}
                for pair, error in sorted(frame_errors.items())
            ][:8],
            "research_horizons": horizons,
            "discovered_slices": len(discovered),
            "validated_slices": len([row for row in validated if row.validated]),
            "regime_confounded_slices": len([row for row in validated if row.regime_confounded]),
            "hostile_unproven_slices": len([row for row in validated if row.hostile_unproven]),
            "per_asset_edges": {
                "rows": len(asset_edges),
                "green": sum(1 for row in asset_edges if row.asset_status == "green"),
                "blocked": sum(1 for row in asset_edges if row.asset_status == "blocked"),
                "untested": sum(1 for row in asset_edges if row.asset_status == "untested"),
            },
            "short_audit": short_audit,
            "positioning": getattr(self, "_positioning_summary", None),
            "positioning_validated": sum(
                1 for row in validated if str(row.feature) in POSITIONING_FEATURE_COLUMNS
            ),
            "fail_top": fail_tokens.most_common(6),
            "knobs": {
                "BREAKWATER_MIN_NET_EDGE": min_net_edge,
                "BREAKWATER_VALIDATION_REQUIRE_BONFERRONI": validation_require_bonferroni,
                "BREAKWATER_VALIDATION_RELAXED_MIN_PASSES": validation_relaxed_min_passes,
                "BREAKWATER_VALIDATION_STRICT_PASS_FLOOR": validation_strict_pass_floor,
                "BREAKWATER_BREADTH_MIN_SYMBOLS": breadth_min_symbols,
                "BREAKWATER_BREADTH_MIN_ROWS_PER_SYMBOL": breadth_min_rows_per_symbol,
                "BREAKWATER_BREADTH_MIN_POSITIVE_FRACTION": breadth_min_positive_fraction,
                "BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES": promotion_min_passes,
                "BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT": promotion_select,
                "BREAKWATER_PROMOTION_MULTI_HORIZON_REQUIRE_CONTIGUOUS": promotion_require_contiguous,
                "BREAKWATER_RESEARCH_MAX_PAIRS": str(max_pairs),
                "BREAKWATER_SPOT_CANDLE_COUNT": os.getenv("BREAKWATER_SPOT_CANDLE_COUNT", ""),
                "BREAKWATER_PERP_CANDLE_COUNT": os.getenv("BREAKWATER_PERP_CANDLE_COUNT", ""),
            },
            "book": book_summary,
        }
        append_status(
            self.settings.status_path,
            "research_done",
            self.settings.mode,
            json.dumps(status_detail, sort_keys=True),
        )
        return result

    def health(self) -> dict:
        """Local one-glance heartbeat; performs no network calls.

        Standing lesson (green != live): a green workflow run is not proof
        that anything traded or that the book is alive. This digest
        surfaces universe freshness, book composition and paper activity
        from the committed state files.
        """
        from collections import Counter

        result: dict = {"mode": self.settings.mode}
        snapshot = read_universe(self.settings.universe_path)
        if snapshot is None:
            result["universe"] = {"status": "missing"}
        else:
            age_hours = None
            try:
                as_of = datetime.fromisoformat(snapshot.as_of)
                age_hours = round(
                    (datetime.now(timezone.utc) - as_of).total_seconds() / 3600,
                    1,
                )
            except (TypeError, ValueError):
                pass
            result["universe"] = {
                "status": ("ok" if age_hours is not None and age_hours < 168 else "stale"),
                "age_hours": age_hours,
                "spot_symbols": len(snapshot.symbols("SPOT")),
                "perp_symbols": len(snapshot.symbols("PERP")),
            }
        book_rows = read_book(self.settings.book_path)
        result["book"] = {
            "rows": len(book_rows),
            "statuses": dict(Counter(row.get("status") for row in book_rows)),
            "kinds": dict(Counter(row.get("kind") for row in book_rows)),
            "sides": dict(Counter(row.get("side") for row in book_rows)),
            "hostile_unproven": sum(
                1 for row in book_rows if row.get("hostile_unproven") == "True"
            ),
        }
        positions = read_positions(self.settings.data_dir / "research" / "paper_positions.json")
        result["paper_open_positions"] = len(positions)
        result["paper_positions"] = [
            {
                "pair": position.get("pair"),
                "side": position.get("side"),
                "bars_held": position.get("bars_held"),
            }
            for position in positions
        ]
        return result

    def startup_assertions(self) -> None:
        if self.settings.mode == "live" and not self.settings.writes_allowed:
            raise GuardianHalt("live mode is not armed")
        if self.settings.mode == "live" and not self.settings.has_credentials:
            raise GuardianHalt("live mode requires VALR credentials")
        if self.settings.mode == "live" and self.risk is None:
            raise GuardianHalt("live mode requires a configured capital mandate")
        if self.settings.mode == "live":
            live = [
                row
                for row in self.registry.load()["strategies"].values()
                if row.get("lifecycle") == Lifecycle.LIVE_CAPPED.value
            ]
            if not live:
                raise GuardianHalt("no strategy has passed the live-capped promotion gate")


def _pool_frames(frames: dict):
    import pandas as pd

    parts = []
    for pair, frame in frames.items():
        if frame is None or frame.empty:
            continue
        featured = compute_price_features(frame)
        featured["symbol"] = pair.upper()
        parts.append(featured)
    if not parts:
        return pd.DataFrame()
    return pd.concat(parts, ignore_index=True)
