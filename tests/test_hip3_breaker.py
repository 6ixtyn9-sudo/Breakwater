"""HIP-3 circuit breaker (breakwater.hip3_breaker) - the operator abort line.

Trip: hip3-only net_r drawdown from peak >= 15R or 5 trailing losses.
Manual reset rebaselines peak and window. Corrupt state fails closed and
is never overwritten. A trip blocks new entries only.
"""

from __future__ import annotations

import csv
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from breakwater.hip3_breaker import (
    HIP3_BREAKER_CONSEC_LOSSES,
    HIP3_BREAKER_DD_R,
    entries_allowed,
    update_breaker_state,
)

T0 = datetime(2026, 12, 10, 0, 0, tzinfo=timezone.utc)
_FIELDS = ["closed_at", "slice_id", "outcome", "exit_reason", "net_r"]
HIP3_SLICE = "hip3_xyz_commodity_c0:feat:0:LONG:h11"


def _close(offset_min: int, net: float, slice_id: str = HIP3_SLICE) -> dict:
    return {
        "closed_at": (T0 + timedelta(minutes=offset_min)).isoformat(),
        "slice_id": slice_id,
        "outcome": "win" if net >= 0 else "loss",
        "exit_reason": "horizon" if net >= 0 else "stop",
        "net_r": f"{net:.4f}",
    }


def _write_log(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def _init(state_path: Path, log_path: Path) -> dict:
    _write_log(log_path, [])
    state = update_breaker_state(state_path, log_path, T0)
    assert state is not None and state["tripped"] is False
    return state


def test_missing_state_initializes_fresh_baseline(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    state = _init(state_path, log_path)
    assert state_path.exists()
    assert state["since_key"] == T0.isoformat()
    assert state["peak_cum_r"] == 0.0
    # Missing file before init: self-heal path allows entries.
    assert entries_allowed(tmp_path / "absent.json") is True
    assert entries_allowed(state_path) is True


def test_drawdown_from_peak_trips(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    # peak +10, then -16: cum -6, drawdown 16 >= 15.
    _write_log(log_path, [_close(60, 10.0), _close(120, -8.0), _close(180, -8.0)])
    state = update_breaker_state(state_path, log_path, T0 + timedelta(hours=4))
    assert state is not None
    assert state["tripped"] is True
    assert state["reason"] == "dd_from_peak"
    assert entries_allowed(state_path) is False


def test_consecutive_losses_trip_below_drawdown_threshold(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    _write_log(
        log_path,
        [_close(60 * (i + 1), -1.0) for i in range(HIP3_BREAKER_CONSEC_LOSSES)],
    )
    state = update_breaker_state(state_path, log_path, T0 + timedelta(hours=6))
    assert state is not None
    assert state["tripped"] is True
    assert state["reason"] == "consec_losses"
    # The streak rule fired first: drawdown alone would not have tripped.
    assert state["peak_cum_r"] - state["last_cum_r"] < HIP3_BREAKER_DD_R


def test_win_resets_loss_streak(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    rows = (
        [_close(60 * (i + 1), -1.0) for i in range(4)]
        + [_close(360, 0.5)]
        + [_close(420 * (i + 1), -1.0) for i in range(4)]
    )
    _write_log(log_path, rows)
    state = update_breaker_state(state_path, log_path, T0 + timedelta(hours=40))
    assert state is not None
    assert state["tripped"] is False
    assert state["last_cum_r"] == pytest.approx(-7.5)


def test_tripped_state_is_never_overwritten(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    _write_log(log_path, [_close(60, 10.0), _close(120, -8.0), _close(180, -8.0)])
    assert update_breaker_state(state_path, log_path, T0 + timedelta(hours=4))["tripped"]
    raw_before = state_path.read_bytes()
    again = update_breaker_state(state_path, log_path, T0 + timedelta(hours=5))
    assert again is not None and again["tripped"] is True
    assert state_path.read_bytes() == raw_before
    assert entries_allowed(state_path) is False


def test_corrupt_state_fails_closed_and_is_not_overwritten(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    state_path.write_text("{not json", encoding="utf-8")
    assert update_breaker_state(state_path, log_path, T0) is None
    assert state_path.read_text(encoding="utf-8") == "{not json"
    assert entries_allowed(state_path) is False


def test_manual_reset_rebaselines_peak_and_window(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    _write_log(log_path, [_close(60, 20.0), _close(120, -16.0)])
    assert update_breaker_state(state_path, log_path, T0 + timedelta(hours=3))["tripped"]

    # Operator reset: two fields only - tripped:false + reset_at_utc.
    reset_at = T0 + timedelta(hours=3)
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["tripped"] = False
    state["reset_at_utc"] = reset_at.isoformat()
    state_path.write_text(json.dumps(state), encoding="utf-8")

    # One close after the reset window.
    rows = [
        _close(60, 20.0),
        _close(120, -16.0),
        _close(240, -1.0),  # T0+4h, after reset_at
    ]
    _write_log(log_path, rows)
    new_state = update_breaker_state(state_path, log_path, T0 + timedelta(hours=5))
    assert new_state is not None
    assert new_state["tripped"] is False
    assert new_state["since_key"] == reset_at.isoformat()
    # Re-peaked at the reset baseline: stale peak 20 is gone, cum reflects
    # only post-reset closes (-1 here), drawdown restarts from that level.
    assert new_state["peak_cum_r"] == pytest.approx(-1.0)
    assert new_state["last_cum_r"] == pytest.approx(-1.0)
    assert new_state["reason"] is None
    assert entries_allowed(state_path) is True


def test_update_is_idempotent(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    _write_log(log_path, [_close(60, 5.0), _close(120, -2.0)])
    now = T0 + timedelta(hours=4)
    first = update_breaker_state(state_path, log_path, now)
    second = update_breaker_state(state_path, log_path, now)
    assert first == second
    assert state_path.read_text(encoding="utf-8") == json.dumps(
        second, indent=2, sort_keys=True
    ) + "\n"


def test_native_and_skip_rows_are_ignored(tmp_path):
    state_path = tmp_path / "breaker.json"
    log_path = tmp_path / "log.csv"
    _init(state_path, log_path)
    rows = [
        _close(60, -100.0, slice_id="feat_trend:0:SHORT:h20"),  # native loss
        _close(120, -99.0, slice_id="feat:0:SHORT:h20"),  # native loss
        {
            "closed_at": (T0 + timedelta(minutes=180)).isoformat(),
            "slice_id": HIP3_SLICE,
            "outcome": "skipped",
            "exit_reason": "cluster_cap",
            "net_r": "-99",
        },
    ]
    _write_log(log_path, rows)
    state = update_breaker_state(state_path, log_path, T0 + timedelta(hours=4))
    assert state is not None
    assert state["tripped"] is False
    assert state["last_cum_r"] == 0.0
    assert state["peak_cum_r"] == 0.0
