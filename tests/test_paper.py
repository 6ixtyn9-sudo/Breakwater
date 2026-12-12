import dataclasses
import json
from datetime import datetime, timezone
from decimal import Decimal

import pandas as pd
import pytest

from breakwater.models import Side
from breakwater.monitor import SliceSignal
from breakwater.paper_trade import (
    PAPER_LOG_HEADERS,
    append_log,
    read_positions,
    run_paper_cycle,
)
from breakwater.risk import RiskPolicy

BOOK = {"feat:0:LONG", "feat:0:SHORT"}



def _decision_log(tmp_path):
    """Full decision journal: ledger (trades) followed by the skip sidecar.

    Skip/guard rows no longer live in the ledger file (they were 99.85% of a
    file heading for GitHub's blob limit); they are journaled beside it.  The
    visibility contract -- every denied entry is written down with its
    reason -- is what these tests check, so read both.
    """
    import csv
    import io

    from breakwater.paper_trade import PAPER_LOG_HEADERS, iter_paper_log

    rows = list(iter_paper_log(tmp_path / "log.csv", include_skips=True))
    if not rows:
        raise FileNotFoundError(tmp_path / "log.csv")
    # Round-trip through CSV so dtype inference matches pd.read_csv exactly.
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=PAPER_LOG_HEADERS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    buffer.seek(0)
    return pd.read_csv(buffer)

def policy():
    return RiskPolicy(
        initial_equity_zar=Decimal("331.45"),
        absolute_equity_floor_zar=Decimal("222.07"),
        max_total_loss_zar=Decimal("109.38"),
        max_drawdown_fraction=Decimal("0.33"),
        risk_per_trade_zar=Decimal("6.63"),
        daily_loss_limit_zar=Decimal("9.94"),
        seven_day_loss_limit_zar=Decimal("19.89"),
        max_aggregate_open_risk_zar=Decimal("6.63"),
        max_position_notional_zar=Decimal("200.00"),
        max_effective_leverage=Decimal("1"),
        perp_leverage_cap=Decimal("3"),
        max_positions=1,
    )


def frame_with_bars(rows):
    return pd.DataFrame(
        [
            {
                "start": pd.Timestamp(start),
                "symbol": "BTCUSDC",
                "open": close,
                "high": high,
                "low": low,
                "close": close,
                "volume": 100,
            }
            for start, close, high, low in rows
        ]
    )


def frame_with_bar(close, high=None, low=None, start="2026-08-14T10:00:00Z"):
    return pd.DataFrame(
        [
            {
                "start": pd.Timestamp(start),
                "symbol": "BTCUSDC",
                "open": close,
                "high": high if high is not None else close,
                "low": low if low is not None else close,
                "close": close,
                "volume": 100,
            }
        ]
    )


def open_position(side="BUY", entry="100", stop="95", bars="3"):
    return [
        {
            "signal_id": "sig1",
            "pair": "BTCUSDC",
            "kind": "PERP",
            "slice_id": "feat:0:LONG",
            "side": side,
            "entry_price": entry,
            "stop_price": stop,
            "notional_zar": "150",
            "bars_held": bars,
            "missing_bars": "0",
            "entry_guard": "passed",
        }
    ]


def signal(
    pair="BTCZAR",
    slice_id="feat:0:LONG",
    side=Side.BUY,
    entry="100",
    stop="95",
    atr="1",
    kind="SPOT",
    edge=0.001,
    horizon=0,
    asset_status="",
):
    now = datetime.now(timezone.utc)
    return SliceSignal(
        signal_id=f"sig-{slice_id}-{pair}",
        pair=pair,
        kind=kind,
        slice_id=slice_id,
        feature="feat",
        state=0,
        side=side,
        observed_at=now,
        bar_start=now,
        entry_price=Decimal(entry),
        stop_price=Decimal(stop),
        atr=Decimal(atr),
        edge=float(edge),
        stop_atr_mult=2.0,
        regime="neutral",
        horizon_bars=int(horizon),
        asset_status=asset_status,
    )


def spot_frame(close, high=None, low=None):
    return pd.DataFrame(
        [
            {
                "start": pd.Timestamp("2026-08-14T10:00:00Z"),
                "symbol": "BTCZAR",
                "open": close,
                "high": high if high is not None else close,
                "low": low if low is not None else close,
                "close": close,
                "volume": 100,
            }
        ]
    )


@pytest.fixture(autouse=True)
def _pre_2026_10_31_paper_knobs(monkeypatch):
    """The mechanics tests predate the cluster cap and stop-fill slippage:
    slot tests open several same-side positions per cycle on purpose, and
    exit tests assert exact stop-price fills. Both knobs have their own
    tests below at the production defaults."""
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "MAX_ENTRIES_PER_CYCLE_PER_SIDE", 0)
    monkeypatch.setattr(pt, "STOP_SLIP_BPS", Decimal(0))
    monkeypatch.setattr(pt, "FAMILY_VETO", False)
    monkeypatch.setenv("BREAKWATER_PAPER_STOP_SLIP_BPS", "0")  # counterfactual tracker reads env


def cycle(tmp_path, signals, frames, positions=None, book=BOOK, monkeypatch=None, server_time=None, green_gate=None):
    import os
    os.environ.setdefault("BREAKWATER_PAPER_MAX_RISK_FRACTION", "1")
    os.environ.setdefault("BREAKWATER_PAPER_HARD_RISK_CEILING", "1")
    os.environ.setdefault("BREAKWATER_PAPER_SIZE_FROM_EQUITY", "0")
    os.environ.setdefault("BREAKWATER_PAPER_RISK_TO_MEAN_K", "0")
    os.environ.setdefault("BREAKWATER_PAPER_AGGREGATE_RISK_BUFFER_BPS", "0")
    # Disable tiered warming in tests: they test paper mechanics, not the
    # warming gate. Warming is tested separately in its own test.
    os.environ.setdefault("BREAKWATER_PAPER_WARMING_ENABLED", "0")
    os.environ.setdefault("BREAKWATER_REGIME_GATE_BLOCK_NEUTRAL", "0")
    positions_path = tmp_path / "positions.json"
    if positions is not None:
        positions_path.write_text(json.dumps(positions))
    return run_paper_cycle(
        signals=signals,
        frames=frames,
        policy=policy(),
        usdc_zar=Decimal("16.29"),
        positions_path=positions_path,
        log_path=tmp_path / "log.csv",
        cooldown_path=tmp_path / "cooldown.json",
        book_path=tmp_path / "book.csv",
        book_slice_ids=book,
        server_time=server_time or datetime.now(timezone.utc),
        green_gate=green_gate,
    )


def test_green_gate_denial_is_counted_without_book_stats_keyerror(tmp_path):
    """A green-gate denial must be attributed per book without crashing.

    The green gate can reject a signal that reached the paper entry loop
    (e.g. a fallback/replay signal with no book row to pre-filter). The
    per-book guard counters must include lane_gate_blocked or `_deny` raises
    KeyError and kills the whole shadow-scan/paper cycle.
    """
    from breakwater.lane_gate import GreenGate, LaneStats, SliceStats

    gate = GreenGate(
        native=LaneStats(closed=0, pnl=0.0, wins=0, losses=0),
        hip3=LaneStats(closed=0, pnl=0.0, wins=0, losses=0),
        slices={"feat:0:LONG": SliceStats(closed=0, pnl=0.0, wins=0, losses=0)},
        native_green=False,
        hip3_green=False,
        frozen_lanes={"native", "hip3"},
        warmup_lanes=set(),
        blocked_slices={"feat:0:LONG": "lane_not_green"},
        enabled=True,
    )
    result = cycle(
        tmp_path,
        signals=[signal(pair="BTCUSDC", slice_id="feat:0:LONG", kind="PERP")],
        frames={"BTCUSDC": frame_with_bar(close=100)},
        green_gate=gate,
    )
    assert result["open"] == 0
    assert result["book_stats"]["native"]["lane_gate_blocked"] == 1


def test_open_position_stops_out_and_journals(tmp_path):
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=94, low=93)},
        positions=open_position(),
    )
    assert result["closed"] == 1
    assert result["open"] == 0
    journal = json.loads((tmp_path / "cooldown.json").read_text())
    assert journal[0]["slice_id"] == "feat:0:LONG"
    assert journal[0]["pnl_zar"].startswith("-")


def test_paper_fee_uses_configured_bps(tmp_path, monkeypatch):
    """The close fee must follow the configured round-trip bps, so the cost
    model is a fact we set, not a number buried in the source."""
    from breakwater import paper_trade

    monkeypatch.setattr(paper_trade, "PERP_FEE_BPS", Decimal("100"))
    # notional 150 @ 100 bps round trip — fee now on both entry and exit notionals.
    # entry 100, stop hit at 95: exit_notional = 150*95/100 = 142.5
    # fee = (150 + 142.5) * (100/2) / 10000 = 1.4625
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=94, low=93)},
        positions=open_position(),
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert Decimal(str(log.iloc[0]["fee_zar"])) == Decimal("1.4625")


def test_replays_unseen_bars_stop_first_after_runner_delay(tmp_path):
    position = open_position(entry="100", stop="95", bars="0")
    position[0]["initial_stop_price"] = "95"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={
            "BTCUSDC": frame_with_bars(
                [
                    ("2026-08-14T09:00:00Z", 96, 101, 94),
                    ("2026-08-14T10:00:00Z", 111, 112, 110),
                ]
            )
        },
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "stop"
    assert log.iloc[0]["bars_held"] == 1
    assert str(log.iloc[0]["exit_bar_start"]).startswith("2026-08-14T09:00:00")


def test_repeated_same_bar_does_not_increment_holding_time(tmp_path):
    position = open_position(entry="100", stop="95", bars="3")
    position[0]["initial_stop_price"] = "95"
    position[0]["last_processed_bar_start"] = "2026-08-14T10:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=100, high=101, low=99)},
        positions=position,
    )
    assert result["closed"] == 0
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["bars_held"] == "3"


def test_replay_ratchets_then_hits_trail_on_next_unseen_bar(tmp_path):
    position = open_position(entry="100", stop="95", bars="0")
    position[0]["initial_stop_price"] = "95"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={
            "BTCUSDC": frame_with_bars(
                [
                    ("2026-08-14T09:00:00Z", 105, 106, 100),
                    ("2026-08-14T10:00:00Z", 100, 102, 100),
                ]
            )
        },
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "trail_stop"
    assert float(log.iloc[0]["exit_price"]) == 101.0
    assert log.iloc[0]["bars_held"] == 2


def test_horizon_does_not_cut_a_plus_one_r_winner(tmp_path):
    """R-gate: once MFE >= +1R (in PRIOR bars), horizon is a loser timer only."""
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "6"
    position[0]["initial_stop_price"] = "95"
    # Prior peak must be >= entry + 1R = 105 for r_gate to activate.
    # R-gate now uses previous peak, not current bar.
    position[0]["peak_price"] = "106"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=106, high=106, low=105)},
        positions=position,
    )
    assert result["closed"] == 0
    assert result["open"] == 1
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["trail_active"] == "1"


def test_peak_and_trough_are_recorded_on_every_bar(tmp_path):
    """Regression: excursion state must be persisted whether or not trailing ran.

    It used to be written only inside the trailing branch, which for a book
    position (horizon_bars > 0) required the R-gate, which required a peak
    that only that same branch ever wrote. Peak stayed pinned at the entry
    price forever, so the R-gate could never open and the trail could never
    arm. Measured on committed state before the fix: all 7 open positions had
    peak_price == trough_price == entry_price, 126 of the 244 closes held
    >= 10 bars logged mfe_r == 0.000000, and the ledger held 56 "stop" exits
    with zero wins against exactly one "trail_stop".

    This bar is deliberately below +1R, so nothing trails and the only thing
    under test is that the excursion was written down at all.
    """
    position = open_position(entry="100", stop="95", bars="1")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=102, high=104, low=98)},
        positions=position,
    )
    assert result["closed"] == 0
    held = read_positions(tmp_path / "positions.json")
    assert Decimal(held[0]["peak_price"]) == Decimal("104")
    assert Decimal(held[0]["trough_price"]) == Decimal("98")
    assert held[0]["trail_active"] == "0"
    assert Decimal(held[0]["stop_price"]) == Decimal("95")


def test_recorded_peak_arms_the_r_gate_on_the_next_bar(tmp_path):
    """The two halves together: bar one records the peak, bar two trails on it.

    Before the persistence fix this sequence was unreachable for any book
    slice — which is why the lifetime ledger contains exactly one trail_stop.
    """
    position = open_position(entry="100", stop="95", bars="1")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    first = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=106, high=106, low=100,
                                          start="2026-08-14T09:00:00Z")},
        positions=position,
    )
    assert first["closed"] == 0
    held = read_positions(tmp_path / "positions.json")
    assert Decimal(held[0]["peak_price"]) == Decimal("106")

    second = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=108, high=109, low=107,
                                          start="2026-08-14T10:00:00Z")},
    )
    assert second["closed"] == 0
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["trail_active"] == "1"
    # prior peak 106 >= +1R armed the gate; new peak 109 - 1R = 104.
    assert Decimal(held[0]["stop_price"]) == Decimal("104")


def test_trail_enable_off_really_disables_trailing_for_an_r_gated_position(tmp_path, monkeypatch):
    """TRAIL_ENABLE is the master switch.

    It used to be bypassed entirely whenever the R-gate was on
    (`(TRAIL_ENABLE and horizon_bars == 0) or r_gate_on`), so the kill switch
    did nothing for exactly the positions that trail the most.
    """
    from breakwater import paper_trade

    monkeypatch.setattr(paper_trade, "TRAIL_ENABLE", False)
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    position[0]["peak_price"] = "106"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=108, high=109, low=107)},
        positions=position,
    )
    assert result["closed"] == 0
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["trail_active"] == "0"
    assert Decimal(held[0]["stop_price"]) == Decimal("95")
    # Excursion tracking is independent of the trail and must keep running.
    assert Decimal(held[0]["peak_price"]) == Decimal("109")


def test_max_bars_caps_a_trailing_winner(tmp_path):
    """Without a target, an R-gated winner has horizon and time stop both
    suppressed and rides the trail. PAPER_MAX_BARS is what stops that from
    becoming an immortal position."""
    from breakwater import paper_trade

    position = open_position(entry="100", stop="145", bars=str(paper_trade.PAPER_MAX_BARS - 1))
    position[0]["side"] = "BUY"
    position[0]["stop_price"] = "145"
    position[0]["initial_stop_price"] = "95"
    position[0]["horizon_bars"] = "24"
    position[0]["peak_price"] = "200"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=150, high=150, low=149)},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "max_bars"
    assert log.iloc[0]["outcome"] == "win"


def test_max_bars_counts_as_a_real_close_for_the_lane_verdict(tmp_path):
    """A money-bearing exit that lane_gate did not recognise would be spent
    P&L the green gate never sees."""
    from breakwater import lane_gate

    assert "max_bars" in lane_gate.ACTUAL_EXITS
    assert lane_gate._is_real_close({"outcome": "win", "exit_reason": "max_bars"})


def test_slice_gap_disabled_by_default(tmp_path):
    """SLICE_GAP_BARS defaults to 0 so unbanked positions exit on stop/horizon."""
    import breakwater.paper_trade as pt

    assert pt.SLICE_GAP_BARS == 0
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    position[0]["peak_price"] = "102"
    position[0]["slice_gap_bars"] = "11"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=101, high=102, low=100,
                                          start="2026-08-14T09:00:00Z")},
        positions=position,
    )
    assert result["closed"] == 0
    assert result["open"] == 1


def test_slice_gap_does_not_close_a_banked_winner(tmp_path, monkeypatch):
    """With target exits retired, the slice-gap timer would otherwise become
    the winner cap the counterfactual just priced out — and no shadow policy
    ever modelled a slice_gap exit."""
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "SLICE_GAP_BARS", 12)
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    position[0]["peak_price"] = "106"
    position[0]["slice_gap_bars"] = "11"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=106, high=106, low=105,
                                          start="2026-08-14T09:00:00Z")},
        positions=position,
    )
    assert result["closed"] == 0
    assert result["open"] == 1


def test_slice_gap_still_closes_a_thesis_that_never_banked(tmp_path, monkeypatch):
    """When explicitly enabled, the gap monitor still closes unbanked theses."""
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "SLICE_GAP_BARS", 12)
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    position[0]["peak_price"] = "102"
    position[0]["slice_gap_bars"] = "11"
    position[0]["last_processed_bar_start"] = "2026-08-14T08:00:00+00:00"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=101, high=102, low=100,
                                          start="2026-08-14T09:00:00Z")},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "slice_gap"


def test_horizon_still_cuts_a_thesis_that_never_confirmed(tmp_path):
    position = open_position(entry="100", stop="95", bars="5")
    position[0]["horizon_bars"] = "6"
    position[0]["initial_stop_price"] = "95"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=101, high=101, low=100)},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "horizon"


def test_target_is_retired_by_default_so_the_winner_keeps_running(tmp_path):
    """The fixed +2R target is OFF by default (no_target_trail_1r).

    This is the exact bar that used to book an exact +2R exit. The position
    must now survive it, and the bar's high must be recorded as the peak so
    the R-gate can arm on a later bar.
    """
    position = open_position(entry="100", stop="95", bars="1")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=110, high=111, low=109)},
        positions=position,
    )
    assert result["closed"] == 0
    assert result["open"] == 1
    held = read_positions(tmp_path / "positions.json")
    assert Decimal(held[0]["peak_price"]) == Decimal("111")
    # R-gate reads the PRIOR peak, so the trail cannot arm on the same bar
    # that made the peak: the stop is still the untouched MAE stop.
    assert Decimal(held[0]["stop_price"]) == Decimal("95")


def test_two_r_target_fires_when_explicitly_re_enabled(tmp_path, monkeypatch):
    """BREAKWATER_PAPER_TARGET_ENABLE=1 restores the retired 2R exit."""
    from breakwater import paper_trade

    monkeypatch.setattr(paper_trade, "TARGET_ENABLE", True)
    position = open_position(entry="100", stop="95", bars="1")
    position[0]["horizon_bars"] = "24"
    position[0]["initial_stop_price"] = "95"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=110, high=111, low=109)},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "target"
    assert float(log.iloc[0]["pnl_zar"]) > 0
    assert float(log.iloc[0]["mfe_r"]) == 2.2
    assert float(log.iloc[0]["mae_r"]) == 0.0
    assert float(log.iloc[0]["gross_r"]) == 2.0
    assert log.iloc[0]["excursion_ordering"] == "ohlc_upper_bound_stop_first_exit"
    assert result["counterfactual"]["completed_this_cycle"] == 1
    assert result["counterfactual"]["active_trackers"] == 1
    assert result["counterfactual"]["control"] == {"comparisons": 1, "mismatches": 0}
    assert result["performance"]["by_side"]["BUY"]["trades"] == 1
    assert result["performance"]["by_side"]["BUY"]["wins"] == 1
    counterfactual_log = pd.read_csv(tmp_path / "paper_counterfactual_log.csv")
    assert list(counterfactual_log["policy"]) == ["target_2r_trail_1r"]
    assert counterfactual_log.iloc[0]["actual_exit_reason"] == "target"


def test_open_position_hits_target_and_wins(tmp_path, monkeypatch):
    from breakwater import paper_trade

    monkeypatch.setattr(paper_trade, "TARGET_ENABLE", True)
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=111, high=111)},
        positions=open_position(),
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "win"
    assert log.iloc[0]["exit_reason"] == "target"
    assert float(log.iloc[0]["pnl_zar"]) > 0


def test_without_a_target_the_trail_ratchets_instead_of_booking(tmp_path):
    """Same +2R bar, default policy: no exit, the stop ratchets to peak-1R.

    This is the whole point of no_target_trail_1r — the winner is handed to
    the trail rather than capped, so the exit price is discovered by the
    market instead of fixed in advance.
    """
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=111, high=111)},
        positions=open_position(),
    )
    assert result["closed"] == 0
    assert result["open"] == 1
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["trail_active"] == "1"
    # peak 111, 1R = 5 -> trailed stop 106, locking in a profit the old
    # policy would have booked at exactly 110 and never above.
    assert Decimal(held[0]["stop_price"]) == Decimal("106")


def test_new_book_signal_opens_position_when_slot_free(tmp_path):
    result = cycle(
        tmp_path,
        signals=[signal()],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 1
    positions = read_positions(tmp_path / "positions.json")
    assert positions[0]["slice_id"] == "feat:0:LONG"
    assert positions[0]["entry_guard"] == "passed"


def test_cluster_cap_keeps_one_entry_per_side_per_cycle(tmp_path, monkeypatch):
    """Same-hour, same-direction entries are one bet at N-times size: the
    best-ranked signal per (kind, side) opens, the rest are journaled as
    ``cluster_cap``. Opposite directions do not cap each other."""
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "MAX_ENTRIES_PER_CYCLE_PER_SIDE", 1)  # the production default
    result = cycle(
        tmp_path,
        signals=[
            signal(pair="BTCZAR", slice_id="feat:0:LONG"),
            signal(pair="ETHZAR", slice_id="feat:1:LONG"),
            signal(pair="XRPZAR", slice_id="feat:0:SHORT", side=Side.SELL, entry="100", stop="105"),
        ],
        frames={
            "BTCZAR": spot_frame(close=100),
            "ETHZAR": spot_frame(close=100),
            "XRPZAR": spot_frame(close=100),
        },
        book=BOOK | {"feat:1:LONG"},
    )
    assert result["open"] == 2
    assert result["cluster_cap"] == 1
    assert result["book_stats"]["native"]["cluster_cap"] == 1
    assert {p["pair"] for p in read_positions(tmp_path / "positions.json")} == {"BTCZAR", "XRPZAR"}
    from breakwater.paper_trade import iter_paper_log

    rows = list(iter_paper_log(tmp_path / "log.csv", include_skips=True))
    capped = [r for r in rows if r["exit_reason"] == "cluster_cap"]
    assert len(capped) == 1 and capped[0]["pair"] == "ETHZAR" and capped[0]["outcome"] == "skipped"


def test_stop_fill_takes_slippage_bounded_by_the_bar_extreme(tmp_path, monkeypatch):
    """A stop fills STOP_SLIP_BPS through the level, never worse than the
    bar's own extreme. Entry 100 / stop 95 / 15 bps: 94.8575 on a bar that
    printed 94; 94.9 on a bar whose low was 94.9. The row's stop_price keeps
    the level so the slip is readable from the log."""
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "STOP_SLIP_BPS", Decimal("15"))  # the production default
    result = cycle(tmp_path, signals=[], frames={"BTCUSDC": spot_frame(close=96, low=94)}, positions=open_position())
    assert result["closed"] == 1
    log = pd.read_csv(tmp_path / "log.csv")
    assert float(log.iloc[0]["exit_price"]) == 94.8575
    assert float(log.iloc[0]["stop_price"]) == 95.0
    assert log.iloc[0]["exit_reason"] == "stop"

    second = tmp_path / "b"
    second.mkdir()
    result = cycle(second, signals=[], frames={"BTCUSDC": spot_frame(close=96, low=94.9)}, positions=open_position())
    assert result["closed"] == 1
    log = pd.read_csv(second / "log.csv")
    assert float(log.iloc[0]["exit_price"]) == 94.9


def _book_row(slice_id, *, trades, pnl, status="monitored"):
    feature, state, side = slice_id.split(":")[:3]
    return {
        "slice_id": slice_id, "kind": "SPOT", "feature": feature, "state": state, "side": side,
        "status": status, "validated_at": "", "last_signal_bar": "", "paper_trades": str(trades),
        "paper_wins": "0", "paper_losses": str(trades), "paper_pnl_zar": str(pnl), "cooldown_until": "",
        "mean_ret_costadj": "0.002", "n": "500", "p_value": "0.3", "horizon_bars": "12",
        "stop_atr_mult": "2.0", "source": "validated_walk_forward", "hostile_unproven": "",
        "edge_is_directional_net": "True",
    }


def test_family_veto_blocks_horizon_siblings_of_a_burned_thesis(tmp_path, monkeypatch):
    """feat:0:LONG:h12 burned three paper trades; feat:0:LONG:h24 is the same
    thesis with a research artefact on the end and must not get a fresh start.
    A different state (feat:1:LONG) is a different family and still enters."""
    import breakwater.paper_trade as pt
    from breakwater.research_lifecycle import _write_book

    monkeypatch.setattr(pt, "FAMILY_VETO", True)
    _write_book(tmp_path / "book.csv", [
        _book_row("feat:0:LONG:h12", trades=3, pnl=-6.0),
        _book_row("feat:0:LONG:h24", trades=0, pnl=0.0),
        _book_row("feat:1:LONG:h24", trades=0, pnl=0.0),
    ])
    result = cycle(
        tmp_path,
        signals=[
            signal(pair="BTCZAR", slice_id="feat:0:LONG:h24", horizon=24),
            signal(pair="ETHZAR", slice_id="feat:1:LONG:h24", horizon=24),
        ],
        frames={"BTCZAR": spot_frame(close=100), "ETHZAR": spot_frame(close=100)},
        book={"feat:0:LONG:h12", "feat:0:LONG:h24", "feat:1:LONG:h24"},
    )
    assert result["family_vetoed"] == 1
    assert [p["slice_id"] for p in read_positions(tmp_path / "positions.json")] == ["feat:1:LONG:h24"]
    # the denial is journaled so the read can see WHICH slice was silenced
    from breakwater.paper_trade import iter_paper_log

    vetoed = [r for r in iter_paper_log(tmp_path / "log.csv", include_skips=True) if r["entry_guard"] == "family_veto"]
    assert len(vetoed) == 1 and vetoed[0]["slice_id"] == "feat:0:LONG:h24" and vetoed[0]["outcome"] == "skipped"

    # kill switch: per-slice lookup only, the sibling enters
    monkeypatch.setattr(pt, "FAMILY_VETO", False)
    second = tmp_path / "b"
    second.mkdir()
    _write_book(second / "book.csv", [
        _book_row("feat:0:LONG:h12", trades=3, pnl=-6.0),
        _book_row("feat:0:LONG:h24", trades=0, pnl=0.0),
    ])
    result = cycle(
        second,
        signals=[signal(pair="BTCZAR", slice_id="feat:0:LONG:h24", horizon=24)],
        frames={"BTCZAR": spot_frame(close=100)},
        book={"feat:0:LONG:h12", "feat:0:LONG:h24"},
    )
    assert result["open"] == 1 and result["family_vetoed"] == 0


def test_family_veto_reads_siblings_from_slice_memory(tmp_path, monkeypatch):
    """The burned sibling has rotated out of the book; its record lives in
    slice_memory.csv and still counts."""
    import csv

    import breakwater.paper_trade as pt
    from breakwater.research_lifecycle import MEMORY_HEADERS, _write_book, memory_path_for

    monkeypatch.setattr(pt, "FAMILY_VETO", True)
    _write_book(tmp_path / "book.csv", [_book_row("feat:0:LONG:h24", trades=0, pnl=0.0)])
    with memory_path_for(tmp_path / "book.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=MEMORY_HEADERS)
        writer.writeheader()
        writer.writerow({**{h: "" for h in MEMORY_HEADERS}, "slice_id": "feat:0:LONG:h12", "kind": "SPOT",
                         "paper_trades": "4", "paper_losses": "4", "paper_pnl_zar": "-9.1"})
    result = cycle(
        tmp_path,
        signals=[signal(pair="BTCZAR", slice_id="feat:0:LONG:h24", horizon=24)],
        frames={"BTCZAR": spot_frame(close=100)},
        book={"feat:0:LONG:h24"},
    )
    assert result["family_vetoed"] == 1 and result["open"] == 0


def test_cluster_cap_zero_restores_unlimited_same_side_entries(tmp_path, monkeypatch):
    import breakwater.paper_trade as pt

    monkeypatch.setattr(pt, "MAX_ENTRIES_PER_CYCLE_PER_SIDE", 0)
    result = cycle(
        tmp_path,
        signals=[signal(pair="BTCZAR"), signal(pair="ETHZAR", slice_id="feat:1:LONG")],
        frames={"BTCZAR": spot_frame(close=100), "ETHZAR": spot_frame(close=100)},
        book=BOOK | {"feat:1:LONG"},
    )
    assert result["open"] == 2
    assert result["cluster_cap"] == 0


def test_winner_capture_premium_raises_long_reference(tmp_path, monkeypatch):
    # Premium is opt-in; default mode is aligned.
    monkeypatch.setenv("BREAKWATER_PAPER_ENTRY_MODE", "premium")

    cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    positions = read_positions(tmp_path / "positions.json")
    reference = Decimal(positions[0]["entry_price"])
    assert reference > Decimal("100")
    assert reference <= Decimal("100.25") + Decimal("0.001")
    stop = Decimal(positions[0]["stop_price"])
    assert stop > Decimal("95")


def test_falling_knife_entry_is_blocked_and_visible(tmp_path):
    result = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=95)},
    )
    assert result["open"] == 0
    assert result["skipped"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "skipped"
    assert log.iloc[0]["entry_guard"] == "adverse_blocked"


def test_entry_through_target_is_blocked_and_visible(tmp_path):
    """Mirror of the falling-knife guard: the move already happened.

    entry 100 / stop 95 -> +2R target is 110. A latest price of 111 means the
    thesis already paid out; filling at the signal close would book a profit
    the market never offered. This is the shape of the 28x LINKZAR artifact.
    """
    result = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=111)},
    )
    assert result["open"] == 0
    assert result["through_target_blocked"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "skipped"
    assert log.iloc[0]["entry_guard"] == "through_target_blocked"
    assert log.iloc[0]["exit_reason"] == "through_target"


def test_short_entry_through_its_target_is_blocked(tmp_path):
    """The guard is symmetric: a short whose -2R target has printed is spent."""
    result = cycle(
        tmp_path,
        signals=[signal(side=Side.SELL, entry="100", stop="105", atr="1")],
        frames={"BTCZAR": spot_frame(close=89)},
    )
    assert result["open"] == 0
    assert result["through_target_blocked"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["entry_guard"] == "through_target_blocked"


def test_normal_follow_through_still_enters(tmp_path):
    """The guard must not eat ordinary entries: a price short of target enters."""
    result = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=104)},
    )
    assert result["open"] == 1
    assert result["through_target_blocked"] == 0


def test_signal_does_not_reenter_after_its_position_closed(tmp_path):
    """One signal, one position.

    Pinned against the 28x LINKZAR artifact: signal 0be56cd44780fb6e closed 28
    times over three days, every one an exact +2R target. A signal that has
    already traded must not open again, while a *fresh* signal on a new bar
    still must - otherwise the guard would silently retire the whole book.
    """
    bar_one = frame_with_bars([("2026-08-14T10:00:00Z", 100, 100, 100)])
    bar_two = frame_with_bars(
        [
            ("2026-08-14T10:00:00Z", 100, 100, 100),
            ("2026-08-14T11:00:00Z", 94, 94, 93),
        ]
    )

    result = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": bar_one},
    )
    assert result["open"] == 1

    # Close it. The 2R target that produced the original artifact is retired,
    # so the position is closed here by its stop instead; the re-entry guard
    # under test cares that the signal has traded, not how it ended.
    cycle(tmp_path, signals=[], frames={"BTCZAR": bar_two})
    log = _decision_log(tmp_path)
    assert (log["exit_reason"] == "stop").any()

    # Same signal again: refused, and the refusal is visible.
    again = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": bar_one},
    )
    assert again["open"] == 0
    assert again["reentry_blocked"] == 1
    assert again["one_entry_per_signal"] is True
    log = _decision_log(tmp_path)
    last = log.iloc[-1]
    assert last["outcome"] == "skipped"
    assert last["entry_guard"] == "reentry_blocked"
    assert last["exit_reason"] == "reentry"

    # A different signal (new bar -> new digest) is still allowed to trade.
    fresh = dataclasses.replace(signal(entry="100", stop="95", atr="1"), signal_id="sig-fresh-bar")
    after = cycle(
        tmp_path,
        signals=[fresh],
        frames={"BTCZAR": bar_one},
    )
    assert after["open"] == 1


def test_falling_knife_block_does_not_retire_the_signal(tmp_path):
    """A guard row is not an entry.

    Only fills make a signal spent. If a skipped row counted, one adverse tick
    would permanently retire a signal and quietly shrink the book - a guard
    that stops entries by accident is not a guard.
    """
    blocked = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=95)},
    )
    assert blocked["open"] == 0
    later = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert later["open"] == 1
    assert later["reentry_blocked"] == 0


def test_one_entry_per_signal_can_be_disabled(tmp_path, monkeypatch):
    import breakwater.paper_trade as paper_trade

    monkeypatch.setattr(paper_trade, "ONE_ENTRY_PER_SIGNAL", False)
    cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    cycle(
        tmp_path,
        signals=[],
        frames={"BTCZAR": spot_frame(close=111, high=111)},
    )
    again = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="1")],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert again["open"] == 1


def test_missing_price_fails_open_with_visible_guard(tmp_path):
    result = cycle(
        tmp_path,
        signals=[signal()],
        frames={},
    )
    assert result["open"] == 0
    assert result["skipped"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "skipped"
    assert log.iloc[0]["entry_guard"] == "no_price"
    assert log.iloc[0]["exit_reason"] == "no_price"


def test_unvalidated_signal_is_not_paper_traded(tmp_path):
    result = cycle(
        tmp_path,
        signals=[signal(slice_id="big-wave", side=Side.BUY)],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 0
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "skipped"
    assert log.iloc[0]["exit_reason"] == "not_book"


def test_hostile_regime_entry_is_blocked_and_visible(tmp_path):
    bearish = signal(side=Side.BUY)
    bearish = SliceSignal(**{**bearish.__dict__, "regime": "bear"})
    result = cycle(
        tmp_path,
        signals=[bearish],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 0
    log = _decision_log(tmp_path)
    assert str(log.iloc[0]["entry_guard"]).startswith("regime_blocked")


def test_stale_data_exits_instead_of_living_forever(tmp_path):
    position = open_position(bars="5")
    position[0]["missing_bars"] = "23"
    result = cycle(
        tmp_path,
        signals=[],
        frames={},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "stale_data"
    assert float(log.iloc[0]["pnl_zar"]) < 0


def test_perp_signal_below_minimum_notional_is_skipped(tmp_path):
    tiny = signal(pair="TINYUSDC", entry="0.001", stop="0.0009", atr="0.0001", kind="PERP")
    result = cycle(
        tmp_path,
        signals=[tiny],
        frames={"TINYUSDC": frame_with_bar(close=Decimal("0.001"))},
    )
    assert result["open"] == 0
    assert result["skipped"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["outcome"] == "skipped"
    assert log.iloc[0]["exit_reason"] == "below_perp_min_notional"


@pytest.mark.parametrize(
    ("seed", "expected_notional"),
    [("2000", "400"), ("4000", "800")],
)
def test_equity_mode_notional_cap_tracks_equity(
    tmp_path, monkeypatch, seed, expected_notional
):
    """Compounding sizing: in equity mode the notional ceiling is a fraction
    of equity, so a doubled account doubles the notional it can deploy.
    Stop 97 vs entry 100 -> rf 0.03; the 1% risk budget (20 ZAR on 2000)
    wants 666 ZAR notional, so the 20% equity ceiling binds (400, then 800)."""
    monkeypatch.setenv("BREAKWATER_PAPER_SIZE_FROM_EQUITY", "1")
    monkeypatch.setenv("BREAKWATER_PAPER_EQUITY_SEED", seed)
    monkeypatch.setenv("BREAKWATER_PAPER_RISK_OF_EQUITY", "0.01")
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_POSITION_NOTIONAL_OF_EQUITY", "0.20")
    sig = signal(pair="BTCZAR", kind="SPOT", slice_id="feat:0:LONG", entry="100", stop="97")
    result = cycle(
        tmp_path,
        signals=[sig],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 1
    positions = read_positions(tmp_path / "positions.json")
    assert Decimal(positions[0]["notional_zar"]) == Decimal(expected_notional)


def test_flat_mode_notional_cap_stays_absolute(tmp_path, monkeypatch):
    """Flat mode (SIZE_FROM_EQUITY=0) is untouched by the equity fraction:
    the mandate's absolute 200 ZAR cap still binds. R 6.63 ZAR at rf 0.02
    wants 331.5 ZAR notional, capped at 200 ZAR."""
    monkeypatch.setenv("BREAKWATER_PAPER_SIZE_FROM_EQUITY", "0")
    sig = signal(pair="BTCZAR", kind="SPOT", slice_id="feat:0:LONG", entry="100", stop="98")
    result = cycle(
        tmp_path,
        signals=[sig],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 1
    positions = read_positions(tmp_path / "positions.json")
    assert Decimal(positions[0]["notional_zar"]) == Decimal("200")


def test_one_paper_slot_per_kind(tmp_path):
    """Paper holds up to three positions per kind, so both spot and perp
    evidence accumulate without the spot slot starving perps. Extra spot
    signals after the spot slots are full must not abort the loop before
    perp signals are considered."""
    spot_a = signal(pair="BTCZAR", kind="SPOT", slice_id="feat:0:LONG")
    spot_b = signal(pair="ETHZAR", kind="SPOT", slice_id="feat:1:LONG")
    perp = signal(pair="BTCUSDC", kind="PERP", slice_id="feat:perp:LONG", entry="1500", stop="1485", atr="3")
    result = cycle(
        tmp_path,
        signals=[spot_a, spot_b, perp],
        frames={
            "BTCZAR": spot_frame(close=100),
            "ETHZAR": spot_frame(close=100),
            "BTCUSDC": frame_with_bar(close=1500),
        },
        book={"feat:0:LONG", "feat:1:LONG", "feat:perp:LONG"},
    )
    assert result["open"] == 3
    positions = read_positions(tmp_path / "positions.json")
    kinds = {position["kind"] for position in positions}
    assert kinds == {"SPOT", "PERP"}


def test_per_kind_paper_cap_is_enforced(tmp_path):
    """Three slots per kind: a fourth eligible spot signal must be counted
    as slot_full and not open a position."""
    frames = {
        "BTCZAR": spot_frame(close=100),
        "ETHZAR": spot_frame(close=100),
        "XRPZAR": spot_frame(close=100),
        "SOLZAR": spot_frame(close=100),
    }
    signals = [
        signal(pair=pair, kind="SPOT", slice_id=f"feat:{i}:LONG", edge=0.004 - i * 0.001)
        for i, pair in enumerate(frames)
    ]
    result = cycle(
        tmp_path,
        signals=signals,
        frames=frames,
        book={f"feat:{i}:LONG" for i in range(4)},
    )
    assert result["open"] == 3
    assert result["slot_full"] >= 1


def test_fat_new_slices_fill_before_old_incumbents(tmp_path, monkeypatch):
    """Untested high-mean promotions take free seats before old/green hunt."""
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_POSITIONS", "3")
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_POSITIONS_PER_KIND", "3")
    from breakwater.research_lifecycle import _write_book

    hunt_id = "feat_ext_vs_ma_50:2:LONG:h21"
    _write_book(
        tmp_path / "book.csv",
        [
            {
                "slice_id": hunt_id,
                "kind": "PERP",
                "feature": "feat_ext_vs_ma_50",
                "state": "2",
                "side": "LONG",
                "status": "monitored",
                "validated_at": "",
                "last_signal_bar": "",
                "paper_trades": "13",
                "paper_wins": "12",
                "paper_losses": "1",
                "paper_pnl_zar": "114.00",
                "cooldown_until": "",
                "mean_ret_costadj": "0.005465",
                "n": "2282",
                "p_value": "0.65",
                "horizon_bars": "21",
                "stop_atr_mult": "3.500",
                "source": "validated_concentrated",
                "hostile_unproven": "True",
                "edge_is_directional_net": "True",
            }
        ],
    )
    frames = {
        "BTCUSDC": frame_with_bar(close=1500),
        "ETHUSDC": frame_with_bar(close=1500),
        "SOLUSDC": frame_with_bar(close=1500),
        "XRPUSDC": frame_with_bar(close=1500),
    }
    hunt = signal(
        pair="BTCUSDC", kind="PERP", slice_id=hunt_id, entry="1500", stop="1485", atr="3", edge=0.001
    )
    fat = [
        signal(pair=p, kind="PERP", slice_id=f"new:{i}:LONG", entry="1500", stop="1485", atr="3", edge=0.02)
        for i, p in enumerate(["ETHUSDC", "SOLUSDC", "XRPUSDC"])
    ]
    result = cycle(
        tmp_path,
        signals=fat + [hunt],
        frames=frames,
        book={hunt_id, "new:0:LONG", "new:1:LONG", "new:2:LONG"},
    )
    opened = {p["slice_id"] for p in read_positions(tmp_path / "positions.json")}
    assert result["open"] == 3
    assert hunt_id not in opened


def test_weakest_edge_is_excluded_when_slots_are_limited(tmp_path):
    """Selection is by edge strength, not iteration order: the lowest-edge
    candidate loses the slot even if it appears first."""
    frames = {
        "BTCZAR": spot_frame(close=100),
        "ETHZAR": spot_frame(close=100),
        "XRPZAR": spot_frame(close=100),
        "SOLZAR": spot_frame(close=100),
    }
    weakest = signal(pair="SOLZAR", kind="SPOT", slice_id="feat:weak:LONG", edge=0.0001)
    strong = [
        signal(pair=pair, kind="SPOT", slice_id=f"feat:{i}:LONG", edge=0.004 - i * 0.001)
        for i, pair in enumerate(["BTCZAR", "ETHZAR", "XRPZAR"])
    ]
    result = cycle(
        tmp_path,
        signals=[weakest] + strong,
        frames=frames,
        book={signal_.slice_id for signal_ in [weakest] + strong},
    )
    positions = read_positions(tmp_path / "positions.json")
    assert result["open"] == 3
    assert all(position["pair"] != "SOLZAR" for position in positions)


def test_one_position_per_pair(tmp_path):
    """Two signals for the same pair must not open two positions on it."""
    first = signal(pair="BTCZAR", kind="SPOT", slice_id="feat:0:LONG")
    second = signal(pair="BTCZAR", kind="SPOT", slice_id="feat:1:LONG")
    result = cycle(
        tmp_path,
        signals=[first, second],
        frames={"BTCZAR": spot_frame(close=100)},
        book={"feat:0:LONG", "feat:1:LONG"},
    )
    positions = read_positions(tmp_path / "positions.json")
    assert result["pair_held"] >= 1
    assert len(positions) == 1
    assert positions[0]["pair"] == "BTCZAR"


def test_log_header_migration_preserves_audit_columns(tmp_path):
    """A legacy 13-column log must be migrated to the 20-column header with
    no data lost, so exit_reason / entry_guard / regime become readable."""
    legacy_header = (
        "closed_at,signal_id,pair,kind,slice_id,side,entry_price,exit_price,"
        "stop_price,notional_zar,pnl_zar,outcome,bars_held"
    )
    path = tmp_path / "log.csv"
    with path.open("w", newline="") as handle:
        handle.write(legacy_header + "\n")
        handle.write("t0,id1,TRXZAR,SPOT,s:0:LONG,SELL,5,5.5,5.5,200,-1.2,loss,3\n")
        handle.write(
            "t1,id2,SHIBZAR,SPOT,s:1:LONG,SELL,1,1.01,1.01,200,-3.5,loss,2,"
            "stop,passed,bear\n"
        )

    append_log(
        path,
        {
            "closed_at": "t2",
            "signal_id": "id3",
            "pair": "ETHZAR",
            "kind": "SPOT",
            "slice_id": "s:2:LONG",
            "side": "SELL",
            "entry_price": "",
            "exit_price": "",
            "stop_price": "",
            "notional_zar": "0",
            "pnl_zar": "0",
            "outcome": "loss",
            "bars_held": "0",
            "exit_reason": "regime",
            "entry_guard": "regime_blocked",
            "regime": "bull",
        },
    )

    import csv

    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == PAPER_LOG_HEADERS
        rows = list(reader)

    assert len(rows) == 3
    assert rows[0]["exit_reason"] == ""
    assert rows[1]["exit_reason"] == "stop"
    assert rows[1]["entry_guard"] == "passed"
    assert rows[1]["regime"] == "bear"
    assert rows[2]["entry_guard"] == "regime_blocked"
    assert rows[2]["regime"] == "bull"


def test_log_header_migration_is_idempotent(tmp_path):
    path = tmp_path / "log.csv"
    append_log(
        path,
        {
            "closed_at": "t0",
            "signal_id": "x",
            "pair": "A",
            "kind": "SPOT",
            "slice_id": "s",
            "side": "SELL",
            "entry_price": "",
            "exit_price": "",
            "stop_price": "",
            "notional_zar": "0",
            "pnl_zar": "0",
            "outcome": "loss",
            "bars_held": "0",
            "exit_reason": "",
            "entry_guard": "",
            "regime": "",
        },
    )

    import csv

    with path.open(newline="") as handle:
        first = next(csv.reader(handle))

    assert first == PAPER_LOG_HEADERS

    append_log(
        path,
        {
            "closed_at": "t1",
            "signal_id": "y",
            "pair": "B",
            "kind": "PERP",
            "slice_id": "s",
            "side": "SELL",
            "entry_price": "",
            "exit_price": "",
            "stop_price": "",
            "notional_zar": "0",
            "pnl_zar": "0",
            "outcome": "loss",
            "bars_held": "0",
            "exit_reason": "",
            "entry_guard": "",
            "regime": "",
        },
    )

    with path.open(newline="") as handle:
        lines = handle.read().strip().splitlines()
    assert len(lines) == 3
    assert lines[0].split(",")[0] == "closed_at"


def test_risk_cap_skips_wide_stop(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_RISK_FRACTION", "0.03")
    result = cycle(
        tmp_path,
        signals=[signal(entry="100", stop="95", atr="2")],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 0
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "risk_cap"


def test_aggregate_risk_cap_blocks_new_position(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR", "10")
    result = cycle(
        tmp_path,
        signals=[signal(pair="ETHZAR", slice_id="feat:0:SHORT")],
        frames={
            "BTCUSDC": frame_with_bar(close=100, high=101, low=99),
            "ETHZAR": spot_frame(close=100),
        },
        positions=open_position(),
    )
    assert result["open"] == 1
    assert result["aggregate_open_risk_zar"] == "7.5000"
    assert result["aggregate_risk_cap_skips"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "aggregate_risk_cap"


def test_breakeven_trailing_stop_contributes_zero_aggregate_risk(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR", "7")
    position = open_position(stop="100")
    position[0]["initial_stop_price"] = "95"
    position[0]["trail_active"] = "1"
    result = cycle(
        tmp_path,
        signals=[signal(pair="ETHZAR", slice_id="feat:0:SHORT")],
        frames={
            "BTCUSDC": frame_with_bar(close=101, high=101, low=101),
            "ETHZAR": spot_frame(close=100),
        },
        positions=position,
    )
    assert result["open"] == 2
    assert result["aggregate_open_risk_zar"] == "6.6300"
    assert result["aggregate_risk_unknown"] is False


def test_invalid_position_is_quarantined_and_cycle_fails_closed(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR", "100")
    position = open_position(stop="105")
    position[0]["side"] = "UNKNOWN"
    result = cycle(
        tmp_path,
        signals=[signal(pair="ETHZAR", slice_id="feat:0:SHORT")],
        frames={
            "BTCUSDC": frame_with_bar(close=100, high=101, low=99),
            "ETHZAR": spot_frame(close=100),
        },
        positions=position,
    )
    assert result["open"] == 0
    assert result["aggregate_open_risk_zar"] is None
    assert result["aggregate_risk_unknown"] is True
    assert result["aggregate_risk_unknown_skips"] == 1
    assert result["invalid_positions_quarantined"] == 1
    quarantine = json.loads((tmp_path / "paper_position_quarantine.json").read_text())
    assert quarantine[0]["reason"] == "invalid_side"
    assert quarantine[0]["position"]["signal_id"] == "sig1"
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "aggregate_risk_unknown"


def test_aggregate_stress_buffer_can_block_entry(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR", "6.8")
    monkeypatch.setenv("BREAKWATER_PAPER_AGGREGATE_RISK_BUFFER_BPS", "25")
    result = cycle(
        tmp_path,
        signals=[signal()],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 0
    assert result["aggregate_risk_cap_skips"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "aggregate_risk_cap"


def test_unreadable_position_state_is_preserved_and_fails_closed(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_AGGREGATE_OPEN_RISK_ZAR", "100")
    positions_path = tmp_path / "positions.json"
    positions_path.write_text("{broken")
    result = cycle(
        tmp_path,
        signals=[signal()],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 0
    assert result["positions_state_error"] == "invalid_json"
    assert result["aggregate_risk_status"] == "unknown"
    assert positions_path.read_text() == "{broken"


def test_rotated_sibling_exits_at_close(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_PAPER_ROTATED_EXIT", "1")
    position = open_position(entry="100", stop="95", bars="2")
    position[0]["slice_id"] = "feat_ret_10:2:LONG:h14"
    position[0]["horizon_bars"] = "14"
    position[0]["initial_stop_price"] = "95"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=101, high=101, low=100)},
        positions=position,
        book={"feat_ret_10:2:LONG:h15"},
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "rotated"


HIP3_HEADERS = [
    "slice_id", "kind", "feature", "state", "side", "status", "validated_at",
    "last_signal_bar", "paper_trades", "paper_wins", "paper_losses",
    "paper_pnl_zar", "cooldown_until", "mean_ret_costadj", "n", "p_value",
    "horizon_bars", "stop_atr_mult", "source", "hostile_unproven",
    "edge_is_directional_net",
]


def write_book_row(path, slice_id, *, horizon="5", kind="PERP", side="LONG", trades="0", pnl="0.0000"):
    row = {header: "" for header in HIP3_HEADERS}
    row.update(
        {
            "slice_id": slice_id,
            "kind": kind,
            "feature": "feat",
            "state": "0",
            "side": side,
            "status": "monitored",
            "validated_at": "2026-08-14T00:00:00+00:00",
            "paper_trades": trades,
            "paper_wins": "0",
            "paper_losses": "0",
            "paper_pnl_zar": pnl,
            "mean_ret_costadj": "0.0021",
            "n": "100",
            "p_value": "0.010000",
            "horizon_bars": horizon,
            "stop_atr_mult": "2.000",
            "source": "validated_walk_forward",
            "hostile_unproven": "False",
            "edge_is_directional_net": "True",
        }
    )
    path.write_text(
        ",".join(HIP3_HEADERS) + "\n" + ",".join(row[h] for h in HIP3_HEADERS) + "\n"
    )
    return path


def read_book_rows(path):
    import csv

    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def hip3_cycle(tmp_path, signals, frames, positions=None, hip3_book=None, book=BOOK, server_time=None):
    import os

    os.environ.setdefault("BREAKWATER_PAPER_MAX_RISK_FRACTION", "1")
    os.environ.setdefault("BREAKWATER_PAPER_HARD_RISK_CEILING", "1")
    os.environ.setdefault("BREAKWATER_PAPER_SIZE_FROM_EQUITY", "0")
    os.environ.setdefault("BREAKWATER_PAPER_RISK_TO_MEAN_K", "0")
    os.environ.setdefault("BREAKWATER_PAPER_AGGREGATE_RISK_BUFFER_BPS", "0")
    os.environ.setdefault("BREAKWATER_PAPER_WARMING_ENABLED", "0")
    os.environ.setdefault("BREAKWATER_REGIME_GATE_BLOCK_NEUTRAL", "0")
    positions_path = tmp_path / "positions.json"
    if positions is not None:
        positions_path.write_text(json.dumps(positions))
    return run_paper_cycle(
        signals=signals,
        frames=frames,
        policy=policy(),
        usdc_zar=Decimal("16.29"),
        positions_path=positions_path,
        log_path=tmp_path / "log.csv",
        cooldown_path=tmp_path / "cooldown.json",
        book_path=tmp_path / "book.csv",
        book_slice_ids=book,
        server_time=server_time or datetime.now(timezone.utc),
        hip3_book_path=hip3_book,
        hip3_breaker_path=tmp_path / "breaker.json",
    )


def test_paper_performance_summary_by_session(tmp_path):
    """The status performance block breaks PnL down by ENTRY session, so
    timing questions ('did EU entries into US equities lose?') are answerable
    from status.csv without a scratch script."""
    import csv

    from breakwater import paper_trade as pt

    log = tmp_path / "log.csv"
    rows = [
        # entry = 11:00 - 2h = 09:00Z -> eu
        {"pnl_zar": "1.0", "side": "BUY", "exit_reason": "horizon",
         "exit_bar_start": "2026-08-25T11:00:00+00:00", "bars_held": "2"},
        # entry = 14:00 - 1h = 13:00Z -> us
        {"pnl_zar": "-2.0", "side": "BUY", "exit_reason": "stop",
         "exit_bar_start": "2026-08-25T14:00:00+00:00", "bars_held": "1"},
        # entry = 05:00 - 1h = 04:00Z -> asia
        {"pnl_zar": "0.5", "side": "SELL", "exit_reason": "horizon",
         "exit_bar_start": "2026-08-25T05:00:00+00:00", "bars_held": "1"},
        # no exit_bar_start -> unknown, never an error
        {"pnl_zar": "0.25", "side": "BUY", "exit_reason": "stale_data",
         "exit_bar_start": "", "bars_held": "0"},
    ]
    with log.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=pt.PAPER_LOG_HEADERS)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in pt.PAPER_LOG_HEADERS} | {"outcome": "win" if Decimal(r["pnl_zar"]) > 0 else "loss"})

    s = pt._paper_performance_summary(log)
    assert s["closed"] == 4
    assert s["by_session"]["eu"] == {"trades": 1, "wins": 1, "pnl_zar": "1.0000"}
    assert s["by_session"]["us"] == {"trades": 1, "wins": 0, "pnl_zar": "-2.0000"}
    assert s["by_session"]["asia"] == {"trades": 1, "wins": 1, "pnl_zar": "0.5000"}
    assert s["by_session"]["unknown"] == {"trades": 1, "wins": 1, "pnl_zar": "0.2500"}


def test_hip3_subpool_caps_positions_per_slice(tmp_path, monkeypatch):
    """The HIP-3 sub-pool caps positions per slice (default 3) so one edge
    cannot occupy half the pool with correlated bets."""
    from breakwater import paper_trade

    monkeypatch.setattr(paper_trade, "MAX_PAPER_POSITIONS_PER_KIND", 6)
    # The lane seat cap now equals the per-slice cap (both 3 after the
    # default 6->3 change); raise seats for this test so the PER-SLICE cap
    # is the guard under test, not the seat ring-fence.
    monkeypatch.setenv("BREAKWATER_HIP3_MAX_POSITIONS", "6")
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", "hip3_xyz_index_c0:feat:0:LONG:h5")
    positions = []
    for i in range(3):
        position = dict(open_position()[0])
        position.update(pair=f"XYZ:TICK{i}", slice_id="hip3_xyz_index_c0:feat:0:LONG:h5")
        positions.append(position)
    sig = signal(
        pair="XYZ:TICK3",
        kind="PERP",
        slice_id="hip3_xyz_index_c0:feat:0:LONG:h5",
        entry="100",
        stop="95",
    )
    result = hip3_cycle(
        tmp_path,
        signals=[sig],
        frames={"XYZ:TICK3": frame_with_bar(close=100)},
        positions=positions,
        hip3_book=hip3_book,
        book={"hip3_xyz_index_c0:feat:0:LONG:h5"},
    )
    # The three incumbents survive; the fourth seat on the same slice is
    # refused at the HIP-3 per-slice cap.
    assert result["open"] == 3
    assert result["slice_full"] == 1


def test_hip3_position_exits_on_hip3_book_horizon(tmp_path):
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", "hip3_xyz_index_c0:feat:0:LONG:h5")
    position = dict(open_position()[0])
    position.update(pair="XYZ:NVDA", slice_id="hip3_xyz_index_c0:feat:0:LONG:h5", bars_held="6")
    from datetime import datetime, timezone

    # 2026-08-14 is a Friday. Cycle at 14:00:30Z = 10:00:30 ET, in-session:
    # the planned horizon exit fills (a pre-market fill time would defer it).
    result = hip3_cycle(
        tmp_path,
        signals=[],
        frames={"XYZ:NVDA": frame_with_bar(close=100, start="2026-08-14T14:00:00Z")},
        positions=[position],
        hip3_book=hip3_book,
        book={"hip3_xyz_index_c0:feat:0:LONG:h5"},
        server_time=datetime(2026, 8, 14, 14, 0, 30, tzinfo=timezone.utc),
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "horizon"
    # Feedback landed in the HIP-3 book, not the (absent) native book.
    rows = read_book_rows(hip3_book)
    assert rows[0]["paper_trades"] == "1"


def recent_frame(pair, close, high=None, low=None):
    # Bar at the current hour: a stop-out cooldown (24h) must not already be
    # expired when read_book's reactivation pass runs.
    start = pd.Timestamp(datetime.now(timezone.utc).replace(second=0, microsecond=0))
    return pd.DataFrame(
        [
            {
                "start": start,
                "symbol": pair,
                "open": close,
                "high": high if high is not None else close,
                "low": low if low is not None else close,
                "close": close,
                "volume": 100,
            }
        ]
    )


def test_hip3_stop_out_routes_feedback_to_hip3_book_only(tmp_path):
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", "hip3_xyz_index_c0:feat:0:LONG:h5")
    native_book = write_book_row(tmp_path / "book.csv", "feat:0:LONG", horizon="5")
    position = dict(open_position()[0])
    position.update(pair="XYZ:NVDA", slice_id="hip3_xyz_index_c0:feat:0:LONG:h5")
    result = hip3_cycle(
        tmp_path,
        signals=[],
        frames={"XYZ:NVDA": recent_frame("XYZ:NVDA", 94, low=93)},
        positions=[position],
        hip3_book=hip3_book,
        book={"feat:0:LONG", "hip3_xyz_index_c0:feat:0:LONG:h5"},
    )
    assert result["closed"] == 1
    hip3_rows = read_book_rows(hip3_book)
    assert hip3_rows[0]["paper_trades"] == "1"
    assert hip3_rows[0]["status"] == "cooldown"
    native_rows = read_book_rows(native_book)
    assert native_rows[0]["paper_trades"] == "0"
    assert native_rows[0]["status"] == "monitored"


def _frame_for(pair, close):
    return pd.DataFrame(
        [
            {
                "start": pd.Timestamp("2026-08-14T10:00:00Z"),
                "symbol": pair,
                "open": close,
                "high": close,
                "low": close,
                "close": close,
                "volume": 100,
            }
        ]
    )


def test_hip3_positions_respect_dedicated_seat_cap(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_HIP3_MAX_POSITIONS", "1")
    book = {
        "hip3_xyz_equity_c0:feat:0:LONG:h5",
        "feat:0:LONG",
    }
    hip3_a = signal(
        pair="HIP3A",
        slice_id="hip3_xyz_equity_c0:feat:0:LONG:h5",
        kind="PERP",
        entry="100",
        stop="99",
        atr="0.5",
    )
    hip3_b = signal(
        pair="HIP3B",
        slice_id="hip3_xyz_equity_c0:feat:0:LONG:h5",
        kind="PERP",
        entry="100",
        stop="99",
        atr="0.5",
    )
    native = signal(
        pair="BTCZAR",
        slice_id="feat:0:LONG",
        kind="PERP",
        entry="100",
        stop="99",
        atr="0.5",
    )
    frames = {
        "HIP3A": _frame_for("HIP3A", 100),
        "HIP3B": _frame_for("HIP3B", 100),
        "BTCZAR": _frame_for("BTCZAR", 100),
    }
    result = hip3_cycle(
        tmp_path,
        signals=[hip3_a, hip3_b, native],
        frames=frames,
        book=book,
        # In-session Tuesday 11:00 ET: the entry session gate is time-based.
        server_time=datetime(2026, 8, 25, 15, 0, tzinfo=timezone.utc),
    )
    # One HIP-3 seat: exactly one HIP-3 position opens, the second is
    # slot-full, and the native book is unaffected by the HIP-3 cap.
    assert result["open"] == 2
    assert result["slot_full"] == 1
    assert result["hip3_open"] == 1
    positions = read_positions(tmp_path / "positions.json")
    pairs = {p["pair"] for p in positions}
    assert "BTCZAR" in pairs
    assert len([p for p in positions if p["pair"].startswith("HIP3")]) == 1
    # Per-book breakdown: the denial is attributed to the HIP-3 pool, and
    # each book's signals/opens are counted separately.
    bs = result["book_stats"]
    assert bs["hip3"]["signals"] == 2
    assert bs["hip3"]["opened"] == 1
    assert bs["hip3"]["slot_full"] == 1
    assert bs["native"]["signals"] == 1
    assert bs["native"]["opened"] == 1
    assert bs["native"]["slot_full"] == 0


def test_hip3_signal_opens_position_with_hip3_book_horizon(tmp_path):
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", "hip3_xyz_index_c0:feat:0:LONG:h5")
    sig = signal(
        pair="XYZ:NVDA",
        slice_id="hip3_xyz_index_c0:feat:0:LONG:h5",
        kind="PERP",
        entry="100",
        stop="99",
        atr="0.5",
    )
    result = hip3_cycle(
        tmp_path,
        signals=[sig],
        frames={"XYZ:NVDA": frame_with_bar(close=100)},
        hip3_book=hip3_book,
        book={"hip3_xyz_index_c0:feat:0:LONG:h5"},
        # In-session Tuesday 11:00 ET: the entry session gate is time-based.
        server_time=datetime(2026, 8, 25, 15, 0, tzinfo=timezone.utc),
    )
    assert result["open"] == 1
    positions = read_positions(tmp_path / "positions.json")
    assert positions[0]["slice_id"] == "hip3_xyz_index_c0:feat:0:LONG:h5"
    assert positions[0]["entry_guard"] == "passed"
    assert positions[0]["horizon_bars"] == "5"


def _hip3_position(**overrides):
    position = dict(open_position()[0])
    position.update(
        {
            "pair": "XYZ:COIN",
            "slice_id": "hip3_xyz_equity_c0:feat:0:LONG:h2",
            "entry_price": "100",
            "stop_price": "97",
            "initial_stop_price": "97",
            "peak_price": "100",
            "trough_price": "100",
            "bars_held": "1",
            "horizon_bars": "2",
            "last_processed_bar_start": "2026-08-25T07:00:00+00:00",
        }
    )
    position.update(overrides)
    return position


def _hour_frame(starts, close=101.0):
    return pd.DataFrame(
        [
            {
                "start": pd.Timestamp(start),
                "symbol": "XYZ:COIN",
                "open": close,
                "high": close + 0.5,
                "low": close - 0.5,
                "close": close,
                "volume": 100,
            }
            for start in starts
        ]
    )


def test_hip3_planned_exit_defers_to_market_session(tmp_path):
    """A US-equity position whose horizon deadline lands in the pre-market
    must NOT exit there: the planned exit defers to the next in-session
    close (summer dates: 14:00Z close = 10:00 ET)."""
    from datetime import datetime, timezone

    bars = [f"2026-08-25T{h:02d}:00:00Z" for h in (8, 9, 10, 11, 12, 13)]
    # Single replay cycle at 14:00:30Z (10:00:30 ET, in-session). Each
    # replayed bar fills at its own close; the deadline (09:00 bar, close
    # 10:00Z = 06:00 ET pre-market) defers bar by bar until the 13:00 bar,
    # whose close 14:00Z = 10:00 ET is the first in-session fill.
    result = cycle(
        tmp_path,
        signals=[],
        frames={"XYZ:COIN": _hour_frame(bars)},
        positions=[_hip3_position()],
        server_time=datetime(2026, 8, 25, 14, 0, 30, tzinfo=timezone.utc),
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "horizon"
    assert log.iloc[0]["exit_bar_start"].startswith("2026-08-25T13:00")

    # Same bars, but the cycle runs at 13:00:24Z (09:00:24 ET, pre-open):
    # the 13:00 bar's fill (min(now, close) = 13:00:24Z) is pre-market, so
    # even the 13:00 bar defers - nothing closes. This is the 26 Aug bug:
    # bar-close checking would have exited all four here, 30 min pre-open.
    late = tmp_path / "late"
    late.mkdir()
    result = cycle(
        late,
        signals=[],
        frames={"XYZ:COIN": _hour_frame(bars)},
        positions=[_hip3_position()],
        server_time=datetime(2026, 8, 25, 13, 0, 24, tzinfo=timezone.utc),
    )
    assert result["closed"] == 0


def test_hip3_stop_still_fires_outside_session(tmp_path):
    """Protective exits never sleep: a stop during the pre-market still
    closes the position."""
    bars = [
        "2026-08-25T08:00:00Z",
        "2026-08-25T09:00:00Z",
    ]
    frame = _hour_frame(bars)
    frame.loc[frame["start"].astype(str).str.contains("08:00"), "low"] = 96.0
    result = cycle(
        tmp_path,
        signals=[],
        frames={"XYZ:COIN": frame},
        positions=[_hip3_position(horizon_bars="6")],
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "stop"


def test_native_planned_exit_unaffected_by_session(tmp_path):
    """The same timing on a NATIVE (24/7 crypto) slice exits on the
    horizon bar regardless of session - the gate is HIP-3 only."""
    position = dict(open_position()[0])
    position.update(
        {
            "entry_price": "100",
            "stop_price": "97",
            "initial_stop_price": "97",
            "bars_held": "1",
            "horizon_bars": "2",
            "last_processed_bar_start": "2026-08-25T07:00:00+00:00",
        }
    )
    bars = [
        "2026-08-25T08:00:00Z",
        "2026-08-25T09:00:00Z",
        "2026-08-25T10:00:00Z",
    ]
    frame = pd.DataFrame(
        [
            {
                "start": pd.Timestamp(start),
                "symbol": "BTCUSDC",
                "open": 101.0,
                "high": 101.5,
                "low": 100.5,
                "close": 101.0,
                "volume": 100,
            }
            for start in bars
        ]
    )
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame},
        positions=[position],
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "horizon"
    # Native exits on the FIRST bar that reaches the horizon (the 08:00
    # bar, whose close at 09:00Z is outside US market hours) - no deferral,
    # unlike the identical HIP-3 position in the test above.
    assert log.iloc[0]["exit_bar_start"].startswith("2026-08-25T08:00")


def _session_tape(end_start, n=220):
    """Hourly tape ending with the bar that STARTS at end_start: flat at
    100, then a steady rise to ~106 so feat_ext_vs_ma_10 is state 2."""
    from datetime import timedelta

    end = pd.Timestamp(end_start)
    rows = []
    for i in range(n):
        start = end - timedelta(hours=n - 1 - i)
        close = 100.0 if i < n - 10 else 100.6 + (i - (n - 10)) * 0.6
        rows.append(
            {
                "start": start,
                "symbol": "XYZ:COIN",
                "open": close,
                "high": close + 0.5,
                "low": close - 0.5,
                "close": close,
                "volume": 100,
            }
        )
    return pd.DataFrame(rows)


def test_hip3_entry_gated_to_derived_market_session(tmp_path, monkeypatch):
    """HIP-3 equity entries are gated to the underlying's live session,
    DERIVED from the slice's market class, checked at the FILL time
    (server_time for a forming bar) - not the bar's nominal close. The
    operator's crypto session variable does not apply."""
    from datetime import datetime, timezone

    from breakwater.monitor import monitor_book

    monkeypatch.setenv("BREAKWATER_PAPER_SESSIONS", "eu")
    monkeypatch.setenv("BREAKWATER_DISCOVERY_ROLLING_MIN_PERIODS", "60")

    row = {
        "slice_id": "hip3_xyz_equity_c0:feat_ext_vs_ma_10:2:LONG",
        "kind": "PERP",
        "feature": "feat_ext_vs_ma_10",
        "state": "2",
        "side": "LONG",
        "status": "monitored",
        "stop_atr_mult": "2.0",
        "horizon_bars": "12",
        "mean_ret_costadj": "0.005",
        "hostile_unproven": "False",
        "edge_is_directional_net": "True",
    }

    # Regression (26 Aug): the 13:00Z cycle fills at 13:00:24Z = 09:00:24
    # ET - 30 minutes PRE-OPEN - even though the bar nominally closes at
    # 14:00Z (10:00 ET, in-session). Checking the bar close let four
    # pre-market horizon fills through. Fill-time check blocks it.
    pre = _session_tape("2026-08-25T13:00:00Z")
    signals, blocked = monitor_book(
        [dict(row)], {"PERP": {"XYZ:COIN": pre}},
        server_time=datetime(2026, 8, 25, 13, 0, 24, tzinfo=timezone.utc),
    )
    assert signals == []
    assert len(blocked) == 1
    assert blocked[0]["guard"] == "session_blocked"
    assert blocked[0]["market_class"] == "equity"

    # 14:00:30Z cycle fills at 10:00:30 ET: in session, signals normally.
    intraday = _session_tape("2026-08-25T14:00:00Z")
    signals, blocked = monitor_book(
        [dict(row)], {"PERP": {"XYZ:COIN": intraday}},
        server_time=datetime(2026, 8, 25, 14, 0, 30, tzinfo=timezone.utc),
    )
    assert len(signals) == 1
    assert blocked == []


def test_asset_not_green_reaching_paper_is_denied(tmp_path):
    """A per-asset blocked signal that bypasses the monitor must still be
    denied by the paper loop with an explicit asset_not_green reason."""
    sig = signal(pair="BTCUSDC", kind="PERP", slice_id="feat:0:LONG",
                 entry="1500", stop="1485", atr="3", asset_status="blocked")
    result = cycle(tmp_path, signals=[sig], frames={"BTCUSDC": frame_with_bar(close=1500)})
    assert result["open"] == 0
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "asset_not_green"
    assert log.iloc[0]["entry_guard"] == "asset_not_green"



def test_frozen_lane_does_not_force_close_open_position(tmp_path):
    """A frozen lane blocks entries. It must NOT dump open positions.

    Regression for the 02-08 Sep bleed: 32 of 72 closes (44%) were forced
    `lane_gate` exits rather than stop/target/horizon, and the ghost control
    scored +4.56 ZAR/trade better on the 31 liquidated trades (+141.4 ZAR) while
    matching real exits to the cent on every natural exit. Closing a position
    early at an arbitrary bar is not risk control - the stop is.
    """
    from breakwater.lane_gate import GreenGate, LaneStats, SliceStats

    dead_slice = "feat:0:LONG"
    gate = GreenGate(
        native=LaneStats(closed=20, pnl=-50.0, wins=5, losses=15),
        hip3=LaneStats(closed=0, pnl=0.0, wins=0, losses=0),
        slices={dead_slice: SliceStats(closed=5, pnl=-20.0, wins=1, losses=4)},
        native_green=False,
        hip3_green=False,
        frozen_lanes={"native"},
        warmup_lanes=set(),
        blocked_slices={dead_slice: "lane_not_green"},
        enabled=True,
    )
    # Price is flat and well inside the stop: nothing about the position itself
    # justifies an exit. Before 2026-09-08 the gate would have dumped it anyway.
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=101, high=102, low=100)},
        positions=open_position(entry="100", stop="95", bars="1"),
        green_gate=gate,
    )
    assert result["closed"] == 0
    assert result["open"] == 1
    log_path = tmp_path / "log.csv"
    assert not log_path.exists() or "lane_gate" not in log_path.read_text()


def test_frozen_lane_still_protects_via_stop(tmp_path):
    """Removing forced liquidation must not remove protection.

    The same frozen-lane position still dies on its own stop when price gets
    there. The gate no longer trades for the position; the stop still does.
    """
    from breakwater.lane_gate import GreenGate, LaneStats, SliceStats

    dead_slice = "feat:0:LONG"
    gate = GreenGate(
        native=LaneStats(closed=20, pnl=-50.0, wins=5, losses=15),
        hip3=LaneStats(closed=0, pnl=0.0, wins=0, losses=0),
        slices={dead_slice: SliceStats(closed=5, pnl=-20.0, wins=1, losses=4)},
        native_green=False,
        hip3_green=False,
        frozen_lanes={"native"},
        warmup_lanes=set(),
        blocked_slices={dead_slice: "lane_not_green"},
        enabled=True,
    )
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=94, low=93)},
        positions=open_position(entry="100", stop="95", bars="1"),
        green_gate=gate,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_reason"] == "stop"


# ── Exit-policy stamping ───────────────────────────────────────────────────
# Evidence gathered under one set of exit mechanics must be separable from
# evidence gathered under another, or the promotion gate's ">= 10 shadow
# trades over >= 14 shadow days" is satisfied by trades from a policy that
# no longer exists.


def test_exit_policy_id_tracks_the_live_knobs(monkeypatch):
    """The stamp is derived, not hard-coded, so it cannot describe mechanics
    that are no longer in force."""
    from breakwater import paper_trade

    assert paper_trade.exit_policy_id() == "notarget_trail1r"

    monkeypatch.setattr(paper_trade, "TARGET_ENABLE", True)
    assert paper_trade.exit_policy_id() == "target2r_trail1r"

    monkeypatch.setattr(paper_trade, "TRAIL_ENABLE", False)
    assert paper_trade.exit_policy_id() == "target2r_notrail"


def test_a_new_position_is_stamped_with_the_active_policy(tmp_path):
    result = cycle(
        tmp_path,
        signals=[signal()],
        frames={"BTCZAR": spot_frame(close=100)},
    )
    assert result["open"] == 1
    held = read_positions(tmp_path / "positions.json")
    assert held[0]["exit_policy"] == "notarget_trail1r"


def test_the_close_row_carries_the_entry_policy_stamp(tmp_path):
    position = open_position(entry="100", stop="95", bars="3")
    position[0]["exit_policy"] = "notarget_trail1r"
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=94, low=93)},
        positions=position,
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["exit_policy"] == "notarget_trail1r"


def test_a_legacy_position_closes_with_a_blank_stamp(tmp_path):
    """Positions opened before the stamp existed must not inherit it."""
    result = cycle(
        tmp_path,
        signals=[],
        frames={"BTCUSDC": frame_with_bar(close=94, low=93)},
        positions=open_position(),
    )
    assert result["closed"] == 1
    log = _decision_log(tmp_path)
    assert pd.isna(log.iloc[0]["exit_policy"]) or log.iloc[0]["exit_policy"] == ""


def test_max_book_slices_prioritizes_profitable_incumbents(tmp_path, monkeypatch):
    """Book trimming must not lock out a profitable incumbent behind higher-mean
    zero-trade newcomers."""
    from breakwater import paper_trade
    from breakwater.research_lifecycle import _write_book

    monkeypatch.setattr(paper_trade, "MAX_BOOK_SLICES", 2)
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_POSITIONS", "5")
    monkeypatch.setenv("BREAKWATER_PAPER_MAX_POSITIONS_PER_KIND", "5")

    def _row(sid, mean, trades="0", pnl="0"):
        return {
            "slice_id": sid, "kind": "PERP", "feature": sid.split(":")[0], "state": "2",
            "side": "SHORT", "status": "monitored", "validated_at": "", "last_signal_bar": "",
            "paper_trades": trades, "paper_wins": trades, "paper_losses": "0",
            "paper_pnl_zar": pnl, "cooldown_until": "", "mean_ret_costadj": mean,
            "n": "500", "p_value": "0.01", "horizon_bars": "20", "stop_atr_mult": "2.5",
            "source": "validated_walk_forward", "hostile_unproven": "False",
            "edge_is_directional_net": "True",
        }

    inc_id = "feat_inc:2:SHORT:h20"
    new_a = "feat_new_a:2:SHORT:h20"
    new_b = "feat_new_b:2:SHORT:h20"
    _write_book(
        tmp_path / "book.csv",
        [
            _row(inc_id, mean="0.0055", trades="4", pnl="25.00"),
            _row(new_a, mean="0.0120"),
            _row(new_b, mean="0.0110"),
        ],
    )
    frames = {
        p: frame_with_bar(close=1500) for p in ("BTCUSDC", "ETHUSDC", "SOLUSDC")
    }
    sigs = [
        signal(pair="BTCUSDC", kind="PERP", slice_id=inc_id, side=Side.SELL, entry="1500", stop="1515", atr="3", edge=0.0055),
        signal(pair="ETHUSDC", kind="PERP", slice_id=new_a, side=Side.SELL, entry="1500", stop="1515", atr="3", edge=0.012),
        signal(pair="SOLUSDC", kind="PERP", slice_id=new_b, side=Side.SELL, entry="1500", stop="1515", atr="3", edge=0.011),
    ]
    result = cycle(tmp_path, signals=sigs, frames=frames, book={inc_id, new_a, new_b})
    opened = {p["slice_id"] for p in read_positions(tmp_path / "positions.json")}
    assert result["open"] == 2
    assert inc_id in opened
    assert new_a in opened
    assert new_b not in opened



# ── HIP-3 lane guards: circuit breaker / session / sizing / cluster / family ──


def test_sizing_invalid_zero_stop_is_named_and_journaled(tmp_path):
    """A signal whose stop equals its entry cannot be risk-sized.

    It must fail closed with the named sizing_invalid deny (book counter +
    skip-sidecar row) instead of folding into below_perp_min_notional.
    """
    sig = signal(
        pair="BTCZAR", slice_id="feat:0:LONG", kind="SPOT",
        entry="100", stop="100", atr="1",
    )
    result = cycle(
        tmp_path, signals=[sig], frames={"BTCZAR": frame_with_bar(close=100)}
    )
    assert result["open"] == 0
    assert result["book_stats"]["native"]["sizing_invalid"] == 1
    log = _decision_log(tmp_path)
    assert log.iloc[0]["entry_guard"] == "sizing_invalid"
    assert log.iloc[0]["exit_reason"] == "sizing_invalid"


def test_hip3_cluster_cap_counts_per_book(tmp_path, monkeypatch):
    """HIP-3 candidates count against their own bucket under the SAME cap.

    Regression for the September cluster lesson: hip3 was exempt from the
    per-cycle cap entirely. Lanes get separate buckets so they cannot starve
    each other, and neither lane can open more than B per cycle per side.
    """
    from breakwater import paper_trade as pt

    monkeypatch.setattr(pt, "MAX_ENTRIES_PER_CYCLE_PER_SIDE", 3)
    # Raise the lane seat cap so the CLUSTER cap (not seats) is under test.
    monkeypatch.setenv("BREAKWATER_HIP3_MAX_POSITIONS", "6")
    # The native-era PER-KIND cap (3 PERP seats) is shared across books;
    # raise it (same trick as the subpool test) so the native companion is
    # not denied by kind seats before the per-book cluster is exercised.
    monkeypatch.setattr(pt, "MAX_PAPER_POSITIONS_PER_KIND", 6)
    slices = [
        "hip3_xyz_commodity_c0:feat:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat1:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat2:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat3:0:LONG:h5",
    ]
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", slices[0])
    sigs = [
        signal(pair=f"XYZ:C{i}", kind="PERP", slice_id=sid,
               entry="100", stop="99", atr="0.5")
        for i, sid in enumerate(slices)
    ]
    # One native same-side signal: its bucket is separate and must not be
    # capped by the hip3 entries (lanes do not starve each other). Tight
    # stop keeps its aggregate-risk contribution inside the cycle budget.
    native_sig = signal(
        pair="BTCZAR", slice_id="feat:0:LONG", kind="PERP",
        entry="100", stop="99.9", atr="0.5",
    )
    frames = {f"XYZ:C{i}": frame_with_bar(close=100) for i in range(4)}
    frames["BTCZAR"] = frame_with_bar(close=100)
    result = hip3_cycle(
        tmp_path,
        signals=sigs + [native_sig],
        frames=frames,
        hip3_book=hip3_book,
        book=set(slices) | {"feat:0:LONG"},
    )
    assert result["open"] == 4  # 3 hip3 (cluster cap) + 1 native
    assert result["cluster_cap"] == 1
    assert result["book_stats"]["hip3"]["cluster_cap"] == 1
    assert result["book_stats"]["hip3"]["opened"] == 3
    assert result["book_stats"]["native"]["opened"] == 1
    assert result["book_stats"]["native"]["cluster_cap"] == 0
    log = _decision_log(tmp_path)
    capped = log[log["exit_reason"] == "cluster_cap"]
    assert len(capped) == 1
    assert str(capped.iloc[0]["slice_id"]).startswith("hip3_")


def test_hip3_family_veto_is_class_scoped_and_lane_local(tmp_path, monkeypatch):
    """The family veto sees HIP-3 history under a lane-local namespace.

    A losing HIP-3 class (aggregated from the hip3 book) vetoes further
    candidates of that class - but HIP-3 families can never veto native
    candidates (namespace separation keeps native behaviour unchanged).
    """
    from breakwater import paper_trade as pt

    monkeypatch.setattr(pt, "FAMILY_VETO", True)
    hip3_book = write_book_row(
        tmp_path / "hip3_book.csv",
        "hip3_xyz_commodity_c0:feat_other:0:LONG:h5",
        trades="3",
        pnl="-10.0000",
    )
    hip3_sig = signal(
        pair="XYZ:NEW", kind="PERP",
        slice_id="hip3_xyz_commodity_c0:feat:0:LONG:h5",
        entry="100", stop="99", atr="0.5",
    )
    native_sig = signal(
        pair="BTCZAR", slice_id="feat:0:LONG", kind="PERP",
        entry="100", stop="99", atr="0.5",
    )
    frames = {"XYZ:NEW": frame_with_bar(close=100), "BTCZAR": frame_with_bar(close=100)}
    result = hip3_cycle(
        tmp_path,
        signals=[hip3_sig, native_sig],
        frames=frames,
        hip3_book=hip3_book,
        book={
            "hip3_xyz_commodity_c0:feat:0:LONG:h5",
            "hip3_xyz_commodity_c0:feat_other:0:LONG:h5",
            "feat:0:LONG",
        },
    )
    assert result["family_vetoed"] == 1
    assert result["book_stats"]["hip3"]["opened"] == 0
    assert result["book_stats"]["native"]["opened"] == 1
    log = _decision_log(tmp_path)
    veto_rows = log[log["entry_guard"] == "family_veto"]
    assert len(veto_rows) == 1
    assert str(veto_rows.iloc[0]["slice_id"]).startswith("hip3_")


def test_hip3_breaker_tripped_blocks_new_entries_lane_scoped(tmp_path):
    """A tripped breaker blocks HIP-3 entries only; native is untouched."""
    import json as _json

    (tmp_path / "breaker.json").write_text(
        _json.dumps({
            "tripped": True,
            "reason": "dd_from_peak",
            "tripped_at_utc": "2026-12-12T00:00:00+00:00",
            "peak_cum_r": 20.0,
            "last_cum_r": 4.0,
            "since_key": "2026-12-10T00:00:00+00:00",
            "reset_at_utc": None,
            "reset_by": None,
        }),
        encoding="utf-8",
    )
    hip3_book = write_book_row(
        tmp_path / "hip3_book.csv", "hip3_xyz_commodity_c0:feat:0:LONG:h5"
    )
    hip3_sig = signal(
        pair="XYZ:BRK", kind="PERP",
        slice_id="hip3_xyz_commodity_c0:feat:0:LONG:h5",
        entry="100", stop="99", atr="0.5",
    )
    native_sig = signal(
        pair="BTCZAR", slice_id="feat:0:LONG", kind="PERP",
        entry="100", stop="99", atr="0.5",
    )
    frames = {"XYZ:BRK": frame_with_bar(close=100), "BTCZAR": frame_with_bar(close=100)}
    result = hip3_cycle(
        tmp_path,
        signals=[hip3_sig, native_sig],
        frames=frames,
        hip3_book=hip3_book,
        book={"hip3_xyz_commodity_c0:feat:0:LONG:h5", "feat:0:LONG"},
    )
    assert result["open"] == 1  # native only
    assert result["book_stats"]["hip3"]["hip3_breaker"] == 1
    assert result["book_stats"]["native"]["opened"] == 1
    assert result["book_stats"]["hip3"]["opened"] == 0
    log = _decision_log(tmp_path)
    brk_rows = log[log["entry_guard"] == "hip3_breaker"]
    assert len(brk_rows) == 1
    assert str(brk_rows.iloc[0]["slice_id"]).startswith("hip3_")


def test_hip3_session_gates_calendar_classes_only(tmp_path):
    """Equity entries: fill-time session check + 30-minute close buffer.

    24/7 classes (commodity) pass at any hour - covered implicitly by the
    cluster/cap tests above, which run on wall-clock server_time.
    """
    equity_slice = "hip3_xyz_equity_c0:feat:0:LONG:h5"
    equity_book = write_book_row(tmp_path / "eq_book.csv", equity_slice)
    frames = {"XYZ:EQ": frame_with_bar(close=100)}

    def _equity_sig():
        return signal(
            pair="XYZ:EQ", kind="PERP", slice_id=equity_slice,
            entry="100", stop="99", atr="0.5",
        )

    # 19:45Z = 15:45 ET: in session, but the close buffer (16:15 > 16:00)
    # denies - a position opened here cannot be managed across the close.
    late = tmp_path / "late"
    late.mkdir()
    r = hip3_cycle(
        late, signals=[_equity_sig()], frames=frames, hip3_book=equity_book,
        book={equity_slice},
        server_time=datetime(2026, 8, 25, 19, 45, tzinfo=timezone.utc),
    )
    assert r["open"] == 0
    assert r["book_stats"]["hip3"]["hip3_session_close_window"] == 1

    # 12:00Z = 08:00 ET: pre-open -> out of session.
    pre = tmp_path / "pre"
    pre.mkdir()
    r = hip3_cycle(
        pre, signals=[_equity_sig()], frames=frames, hip3_book=equity_book,
        book={equity_slice},
        server_time=datetime(2026, 8, 25, 12, 0, tzinfo=timezone.utc),
    )
    assert r["open"] == 0
    assert r["book_stats"]["hip3"]["hip3_out_of_session"] == 1

    # 14:00Z = 10:00 ET: mid-session, buffer satisfied -> opens.
    mid = tmp_path / "mid"
    mid.mkdir()
    r = hip3_cycle(
        mid, signals=[_equity_sig()], frames=frames, hip3_book=equity_book,
        book={equity_slice},
        server_time=datetime(2026, 8, 25, 14, 0, tzinfo=timezone.utc),
    )
    assert r["open"] == 1
    assert r["book_stats"]["hip3"]["opened"] == 1


def test_hip3_max_positions_default_is_three(tmp_path, monkeypatch):
    """The lane seat cap default is 3 (was 6): half the September exposure."""
    monkeypatch.delenv("BREAKWATER_HIP3_MAX_POSITIONS", raising=False)
    slices = [
        "hip3_xyz_commodity_c0:feat:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat1:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat2:0:LONG:h5",
        "hip3_xyz_commodity_c0:feat3:0:LONG:h5",
    ]
    hip3_book = write_book_row(tmp_path / "hip3_book.csv", slices[0])
    sigs = [
        signal(pair=f"XYZ:D{i}", kind="PERP", slice_id=sid,
               entry="100", stop="99", atr="0.5")
        for i, sid in enumerate(slices)
    ]
    frames = {f"XYZ:D{i}": frame_with_bar(close=100) for i in range(4)}
    result = hip3_cycle(
        tmp_path, signals=sigs, frames=frames,
        hip3_book=hip3_book, book=set(slices),
    )
    assert result["open"] == 3
    assert result["hip3_open"] == 3
    assert result["slot_full"] == 1
    assert result["book_stats"]["hip3"]["slot_full"] == 1
