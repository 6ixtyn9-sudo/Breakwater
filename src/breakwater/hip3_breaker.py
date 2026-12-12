"""HIP-3 lane circuit breaker: the operator's pre-agreed abort line.

Trip conditions (either):

* hip3-only cumulative ``net_r`` drawdown from the running peak >=
  ``HIP3_BREAKER_DD_R`` (15.0 R), or
* ``HIP3_BREAKER_CONSEC_LOSSES`` (5) trailing real HIP-3 closes with
  ``net_r < 0``.

Accounting is lane-scoped on purpose: the September 2026 calibration
(-R4.79 over 103 hip3 closes, -R25 drawdown day, worst stop -R13.61) is
lane-scoped, and mixing native P&L would let native winners mask an
HIP-3 bleed (or trip the lane spuriously on native losses). ``net_r`` is
fee-inclusive R - the same units the post-mortem was reasoned in.

A trip blocks NEW HIP-3 entries only. Open positions are never
force-closed: exits stay on their own stop/trail/time-stop/horizon
(the lane-gate philosophy - forced liquidation was retired 2026-09-08
after it proved to be the largest self-inflicted P&L leak, +141 ZAR).

Manual reset = edit the state file to ``{"tripped": false,
"reset_at_utc": "<now>"}``. The next update detects ``reset_at_utc``
differing from the applied window key, rescans closes after that
timestamp, re-peaks there and clears the reason - so a reset can never
re-trip against a stale peak, and the operator never has to hand-edit
``peak_cum_r``.

State lives in ``localdata/hip3/breaker.json`` - deliberately a separate
file from ``gate.json`` so an operational kill switch can never mutate
the paper/live readiness contract.

Fail modes: missing state file = first run (self-heals, entries allowed);
corrupt state = fail closed (deny entries, do not overwrite).
"""

from __future__ import annotations

import csv
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from breakwater.lane_gate import ACTUAL_EXITS

HIP3_BREAKER_DD_R = 15.0
HIP3_BREAKER_CONSEC_LOSSES = 5

_REAL_OUTCOMES = {"win", "loss"}


def _parse_ts(value) -> datetime | None:
    if not value:
        return None
    try:
        stamp = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp.astimezone(timezone.utc)


def _is_real_close(row: dict) -> bool:
    return (
        str(row.get("outcome") or "").strip() in _REAL_OUTCOMES
        and str(row.get("exit_reason") or "").strip() in ACTUAL_EXITS
    )


def _hip3_closes(log_path: Path) -> list[tuple[datetime, float]]:
    """Chronological (closed_at, net_r) for real HIP-3 closes in the shared log."""
    try:
        with Path(log_path).open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    except (OSError, ValueError):
        return []
    closes: list[tuple[datetime, float]] = []
    for row in rows:
        if not str(row.get("slice_id") or "").startswith("hip3_"):
            continue
        if not _is_real_close(row):
            continue
        stamp = _parse_ts(row.get("closed_at"))
        if stamp is None:
            continue
        try:
            net = float(str(row.get("net_r") or 0) or 0)
        except (TypeError, ValueError):
            net = 0.0
        closes.append((stamp, net))
    closes.sort(key=lambda item: item[0])
    return closes


def _trailing_loss_streak(closes: list[tuple[datetime, float]]) -> int:
    streak = 0
    for _stamp, net in reversed(closes):
        if net < 0:
            streak += 1
        else:
            break
    return streak


def _write_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2, sort_keys=True)
            handle.write("\n")
        os.replace(tmp_name, path)
    except OSError:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def entries_allowed(path: Path) -> bool:
    """Engine-side gate: False when new HIP-3 scan targets must not form.

    Missing state = not yet initialized (the paper cycle creates it) -> allow.
    Corrupt state = fail closed.
    """
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return True
    except OSError:
        return False
    try:
        state = json.loads(raw)
    except (ValueError, TypeError):
        return False
    if not isinstance(state, dict):
        return False
    return not bool(state.get("tripped"))


def update_breaker_state(path: Path, log_path: Path, now: datetime) -> dict | None:
    """Reconcile breaker state against the shared log. Idempotent.

    Returns the state dict, or None when the state file is corrupt
    (fail closed: the caller must deny HIP-3 entries and must NOT
    overwrite the file, so the operator can inspect it).
    """
    path = Path(path)
    state: dict | None = None
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        state = None
    except OSError:
        return None
    else:
        try:
            parsed = json.loads(raw)
        except (ValueError, TypeError):
            return None
        if not isinstance(parsed, dict):
            return None
        state = parsed

    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    now = now.astimezone(timezone.utc)
    closes = _hip3_closes(log_path)

    if state is None:
        # First run: baseline the window at creation time. September's
        # closed era does not consume the new lane's abort budget.
        fresh = {
            "tripped": False,
            "reason": None,
            "tripped_at_utc": None,
            "peak_cum_r": 0.0,
            "last_cum_r": 0.0,
            "since_key": now.isoformat(),
            "reset_at_utc": None,
            "reset_by": None,
            "created_at_utc": now.isoformat(),
        }
        _write_state(path, fresh)
        return fresh

    if state.get("tripped"):
        # Manual reset required; never self-heal, never overwrite.
        return state

    since_raw = state.get("since_key")
    reset_raw = state.get("reset_at_utc")
    rebaseline = bool(reset_raw) and str(reset_raw) != str(since_raw)
    window_key = str(reset_raw) if rebaseline else since_raw
    window_from = _parse_ts(window_key)
    window = [c for c in closes if window_from is None or c[0] > window_from]
    cum = sum(net for _stamp, net in window)

    # Running peak in close order so a peak INSIDE a batch of closes still
    # counts: several stops landing in one cycle must draw down from the
    # best point of that batch, not from a peak that only existed between
    # two updates.
    running = 0.0
    batch_peak: float | None = None
    for _stamp, net in window:
        running += net
        if batch_peak is None or running > batch_peak:
            batch_peak = running

    if rebaseline:
        # Re-peak at the reset baseline (the post-reset high-water mark);
        # never trust a stale peak from before the reset.
        peak = max(value for value in (cum, batch_peak) if value is not None)
    else:
        try:
            stored_peak = float(state.get("peak_cum_r") or 0.0)
        except (TypeError, ValueError):
            stored_peak = 0.0
        peak = max(
            value for value in (stored_peak, cum, batch_peak) if value is not None
        )

    state["peak_cum_r"] = peak
    state["last_cum_r"] = cum
    if rebaseline:
        state["since_key"] = str(reset_raw)
        state["reason"] = None
        state["tripped_at_utc"] = None

    streak = _trailing_loss_streak(window)
    if peak - cum >= HIP3_BREAKER_DD_R:
        state["tripped"] = True
        state["reason"] = "dd_from_peak"
        state["tripped_at_utc"] = now.isoformat()
    elif streak >= HIP3_BREAKER_CONSEC_LOSSES:
        state["tripped"] = True
        state["reason"] = "consec_losses"
        state["tripped_at_utc"] = now.isoformat()

    _write_state(path, state)
    return state
