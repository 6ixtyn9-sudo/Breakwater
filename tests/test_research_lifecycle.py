from datetime import datetime, timedelta, timezone

from breakwater.research_lifecycle import (
    COOLDOWN,
    DECAYED,
    MONITORED,
    apply_signal_feedback,
    read_book,
    sync_book,
)
from breakwater.validation import ValidatedSlice, write_validated


def validated_row(
    mean=0.001,
    n=80,
    validated=True,
    side="LONG",
    *,
    slice_id="feat:0:LONG",
    horizon_bars=1,
):
    return ValidatedSlice(
        slice_id=slice_id,
        kind="SPOT",
        feature="feat",
        state=0,
        side=side,
        folds=5,
        walk_forward_pass_pattern="11111",
        walk_forward_pass_count=5,
        fold_mean_rets="0.001,0.001,0.001,0.001,0.001",
        fold_sizes="20,20,20,20,20",
        n=n,
        mean_ret_costadj=mean,
        p_value=0.001,
        validated=validated,
        horizon_bars=horizon_bars,
    )


def test_sync_book_promotes_validated_slices(tmp_path):
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["monitored"] == 1
    rows = read_book(book_path)
    assert rows[0]["status"] == MONITORED
    assert rows[0]["slice_id"] == "feat:0:LONG"


def test_sync_book_skips_too_few_rows(tmp_path):
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row(n=30)])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["monitored"] == 0


def test_sync_book_multi_horizon_gate_promotes_only_if_two_horizons_pass(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "2")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"

    rows = [
        validated_row(slice_id="feat:0:LONG:h6", horizon_bars=6, mean=0.00120),
        validated_row(slice_id="feat:0:LONG:h12", horizon_bars=12, mean=0.00130),
    ]
    write_validated(validated_path, rows)

    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["monitored"] == 1

    book = read_book(book_path)
    assert len(book) == 1
    # edge_per_bar prefers h6 here (0.0012/6 > 0.0013/12)
    assert book[0]["slice_id"] == "feat:0:LONG:h6"


def test_sync_book_multi_horizon_gate_filters_thin_single_horizon(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "2")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"

    write_validated(validated_path, [validated_row(slice_id="feat:0:LONG:h6", horizon_bars=6, mean=0.00120)])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["monitored"] == 0
    assert read_book(book_path) == []


def test_sync_book_multi_horizon_gate_does_not_wipe_existing_kind(tmp_path, monkeypatch):
    """If a kind has promotable rows but fails the multi-horizon gate, it must carry forward."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "2")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"

    from breakwater.research_lifecycle import _write_book

    existing_row = {
        "slice_id": "feat:0:LONG",
        "kind": "SPOT",
        "feature": "feat",
        "state": "0",
        "side": "LONG",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": "",
        "paper_trades": "7",
        "paper_wins": "3",
        "paper_losses": "4",
        "paper_pnl_zar": "-0.10",
        "cooldown_until": "",
        "mean_ret_costadj": "0.001000",
        "n": "100",
        "p_value": "0.000001",
        "horizon_bars": "1",
        "stop_atr_mult": "2.000",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
    }
    _write_book(book_path, [existing_row])

    # One promotable horizon validates, but fails multi-horizon gate (min_passes=2).
    write_validated(validated_path, [validated_row(slice_id="feat:0:LONG:h6", horizon_bars=6, mean=0.00120)])

    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["monitored"] == 0
    rows = read_book(book_path)
    assert len(rows) == 1
    assert rows[0]["slice_id"] == "feat:0:LONG"
    assert rows[0]["paper_trades"] == "7"


def test_sync_book_demotes_stale_monitored_slices(tmp_path):
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    now = datetime.now(timezone.utc)
    apply_signal_feedback(
        book_path,
        "feat:0:LONG",
        bar_epoch=int((now - timedelta(days=10)).timestamp()),
        outcome="win",
        pnl_zar=1.0,
        now=now,
    )
    summary = sync_book(validated_path=validated_path, book_path=book_path, now=now)
    assert summary["decayed"] == 1


def test_stopout_sets_cooldown_then_recovers(tmp_path):
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    now = datetime.now(timezone.utc)
    apply_signal_feedback(
        book_path,
        "feat:0:LONG",
        bar_epoch=int(now.timestamp()),
        outcome="loss",
        pnl_zar=-2.0,
        stopout=True,
        now=now,
    )
    rows = read_book(book_path)
    assert rows[0]["status"] == "cooldown"
    assert int(rows[0]["cooldown_until"]) > int(now.timestamp())
    assert rows[0]["paper_losses"] == "1"


def test_book_carries_stop_calibration_and_provenance(tmp_path):
    from breakwater.research_lifecycle import PROVENANCE_VALIDATED

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    rows = read_book(book_path)
    assert rows[0]["stop_atr_mult"]
    assert float(rows[0]["stop_atr_mult"]) >= 1.5
    assert rows[0]["source"] == PROVENANCE_VALIDATED


def test_sync_book_preserves_kind_when_validated_but_not_promoted(tmp_path):
    """Regression: if a kind has validated rows, but none pass promotion filters
    (MIN_BOOK_ROWS / min edge), sync_book must NOT wipe that kind's existing book.
    """
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"

    from breakwater.research_lifecycle import _write_book

    existing_row = {
        "slice_id": "feat:0:LONG",
        "kind": "SPOT",
        "feature": "feat",
        "state": "0",
        "side": "LONG",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": "",
        "paper_trades": "7",
        "paper_wins": "3",
        "paper_losses": "4",
        "paper_pnl_zar": "-0.10",
        "cooldown_until": "",
        "mean_ret_costadj": "0.001000",
        "n": "100",
        "p_value": "0.000001",
        "horizon_bars": "1",
        "stop_atr_mult": "2.000",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
    }
    _write_book(book_path, [existing_row])
    # Validated row exists (so SPOT is "validated") but it cannot promote due to MIN_BOOK_ROWS.
    write_validated(validated_path, [validated_row(n=30, validated=True)])

    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["validated"] == 1
    assert summary["monitored"] == 0
    assert summary["carried_kinds"] == ["SPOT"]
    rows = read_book(book_path)
    assert len(rows) == 1
    assert rows[0]["slice_id"] == "feat:0:LONG"
    assert rows[0]["paper_trades"] == "7"
    assert rows[0]["status"] == "monitored"


def test_sync_book_preserves_kinds_without_fresh_validation(tmp_path):
    """Standing lesson (rerun wipe): a run that produces no validated rows for
    a kind must not wipe that kind's existing book rows."""
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    from breakwater.research_lifecycle import _write_book

    perp_row = {
        "slice_id": "perp:0:SHORT",
        "kind": "PERP",
        "feature": "feat",
        "state": "0",
        "side": "SHORT",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": "",
        "paper_trades": "2",
        "paper_wins": "1",
        "paper_losses": "1",
        "paper_pnl_zar": "-0.50",
        "cooldown_until": "",
        "mean_ret_costadj": "0.002500",
        "n": "120",
        "p_value": "0.000001",
        "horizon_bars": "1",
        "stop_atr_mult": "2.500",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
    }
    _write_book(book_path, [perp_row])
    write_validated(validated_path, [validated_row()])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["carried_kinds"] == ["PERP"]
    rows = read_book(book_path)
    assert {row["slice_id"] for row in rows} == {"feat:0:LONG", "perp:0:SHORT"}
    carried = next(row for row in rows if row["slice_id"] == "perp:0:SHORT")
    assert carried["paper_trades"] == "2"
    assert carried["status"] == "monitored"


def test_concentrated_promote_takes_fail_only_breadth_fat_family(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.002")
    monkeypatch.setenv("BREAKWATER_CONCENTRATED_PROMOTE", "1")
    monkeypatch.setenv("BREAKWATER_CONCENTRATED_MIN_MEAN", "0.004")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "2")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")

    def fat(slice_id, horizon, mean):
        row = validated_row(mean=mean, n=2200, validated=False, slice_id=slice_id, horizon_bars=horizon)
        return ValidatedSlice(
            **{
                **row.__dict__,
                "temporal_pass": True,
                "direction_ok": True,
                "mean_positive": True,
                "breadth_ok": False,
                "breadth_symbols_used": 17,
                "fail_reasons": "breadth_ok",
                "regime_confounded": False,
            }
        )

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [fat("feat:2:LONG:h18", 18, 0.0042), fat("feat:2:LONG:h24", 24, 0.0059)])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["concentrated"] == 2
    assert summary["monitored"] == 1
    book = read_book(book_path)
    assert book[0]["slice_id"] == "feat:2:LONG:h24"
    assert book[0]["source"] == "validated_concentrated"


def test_sync_book_keeps_green_paper_slice_when_kind_promotes_other_family(tmp_path, monkeypatch):
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    from breakwater.research_lifecycle import _write_book

    hunt = {
        "slice_id": "feat_ext_vs_ma_50:2:LONG:h21",
        "kind": "PERP",
        "feature": "feat_ext_vs_ma_50",
        "state": "2",
        "side": "LONG",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": str(int(datetime.now(timezone.utc).timestamp())),
        "paper_trades": "5",
        "paper_wins": "5",
        "paper_losses": "0",
        "paper_pnl_zar": "34.80",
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
    _write_book(book_path, [hunt])
    other = validated_row(mean=0.003, n=80, slice_id="other:0:LONG:h6", horizon_bars=6)
    other = ValidatedSlice(**{**other.__dict__, "kind": "PERP"})
    write_validated(validated_path, [other])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    ids = {row["slice_id"] for row in read_book(book_path)}
    assert "feat_ext_vs_ma_50:2:LONG:h21" in ids
    assert "other:0:LONG:h6" in ids
    assert summary["paper_protected"] == 0


def test_sync_book_never_wipes_on_empty_validated(tmp_path):
    """A totally empty validated file (data failure) leaves the book intact."""
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    from breakwater.research_lifecycle import _write_book

    existing_row = {
        "slice_id": "feat:0:LONG",
        "kind": "SPOT",
        "feature": "feat",
        "state": "0",
        "side": "LONG",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": "",
        "paper_trades": "1",
        "paper_wins": "0",
        "paper_losses": "1",
        "paper_pnl_zar": "-1.20",
        "cooldown_until": "",
        "mean_ret_costadj": "0.001000",
        "n": "100",
        "p_value": "0.000001",
        "horizon_bars": "1",
        "stop_atr_mult": "2.000",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
    }
    _write_book(book_path, [existing_row])
    write_validated(validated_path, [])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["validated"] == 0
    rows = read_book(book_path)
    assert len(rows) == 1
    assert rows[0]["slice_id"] == "feat:0:LONG"
    assert rows[0]["paper_trades"] == "1"


def test_min_net_edge_floor_is_kind_aware(monkeypatch):
    """Spot's floor is driven by its (much higher) fiat cost; perp's by the static bar."""
    from breakwater import research_lifecycle as rl

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.002")
    monkeypatch.setenv("BREAKWATER_SPOT_FEE_BPS", "70")
    monkeypatch.setenv("BREAKWATER_SPOT_CRYPTO_FEE_BPS", "20")
    monkeypatch.setenv("BREAKWATER_PERP_FEE_BPS", "9")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "2")
    # Spot promotion uses the FIAT round trip: 2 x 70 bps = 140 bps. A pooled
    # SPOT slice can fire on ZAR pairs, so its floor follows the dearest venue.
    assert rl._min_net_edge_floor("SPOT") == 0.014
    # Perp: cost term 2 x 9 bps = 18 bps sits below the static 20 bps.
    assert rl._min_net_edge_floor("PERP") == 0.002


def test_spot_floor_follows_the_fiat_rate_not_the_crypto_rate(monkeypatch):
    """The bug this pins: a ZAR-filling slice clearing a crypto-quoted bar.

    `feat_close_pos_ma:1:LONG:h24` carried a 21 bps edge and every one of its
    fills was a VALR ZAR spot round trip at 70 bps. A 40 bps crypto-quoted bar
    would not have stopped it either - only the fiat bar does. Costs belong to
    the pair, and for a pooled slice the pair that matters is the dearest one
    it can reach.
    """
    from breakwater import research_lifecycle as rl

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.002")
    monkeypatch.setenv("BREAKWATER_SPOT_FEE_BPS", "70")
    monkeypatch.setenv("BREAKWATER_SPOT_CRYPTO_FEE_BPS", "20")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "2")
    # The basis itself is the fiat round trip, not the crypto one.
    assert rl._cost_bps("SPOT") == 70.0
    assert rl._cost_bps("PERP") == 9.0
    # At mult 2 that is a 140 bps bar, and the real promoted value (21 bps)
    # sits far below it. Costing spot at 20 bps would have put the base bar at
    # 40 bps and still admitted it on a "cheaper" ladder than the one it filled on.
    fiat_floor = rl._min_net_edge_floor("SPOT")
    assert fiat_floor == 0.014
    assert 0.0021 < fiat_floor


def test_min_net_edge_floor_static_bar_raises_perp(monkeypatch):
    from breakwater import research_lifecycle as rl

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.004")
    monkeypatch.setenv("BREAKWATER_SPOT_FEE_BPS", "70")
    monkeypatch.setenv("BREAKWATER_SPOT_CRYPTO_FEE_BPS", "20")
    monkeypatch.setenv("BREAKWATER_PERP_FEE_BPS", "9")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "2")
    assert rl._min_net_edge_floor("PERP") == 0.004
    # The static bar still governs perp; spot is already above it on cost alone.
    assert rl._min_net_edge_floor("SPOT") == 0.014


def test_min_net_edge_floor_mult_zero_disables_cost_term(monkeypatch):
    from breakwater import research_lifecycle as rl

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.002")
    monkeypatch.setenv("BREAKWATER_SPOT_FEE_BPS", "70")
    monkeypatch.setenv("BREAKWATER_PERP_FEE_BPS", "9")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "0")
    assert rl._min_net_edge_floor("SPOT") == 0.002
    assert rl._min_net_edge_floor("PERP") == 0.002


def test_pool_edge_floor_percentile():
    from breakwater import research_lifecycle as rl

    pool = list(range(1, 101))
    assert rl._pool_edge_floor(pool, 0.25) == 75  # top 25% of 1..100 starts at 75
    assert rl._pool_edge_floor(pool, 0.0) == 0.0
    assert rl._pool_edge_floor([1, 2, 3], 0.25) == 0.0  # too small to trust


def _perp_row(mean_bps, *, slice_id, validated=False, n=100):
    return ValidatedSlice(
        slice_id=slice_id,
        kind="PERP",
        feature="feat",
        state=0,
        side="LONG",
        folds=5,
        walk_forward_pass_pattern="11111",
        walk_forward_pass_count=5,
        fold_mean_rets="0.001,0.001,0.001,0.001,0.001",
        fold_sizes="20,20,20,20,20",
        n=n,
        mean_ret_costadj=mean_bps / 10000.0,
        p_value=0.001,
        validated=validated,
        horizon_bars=1,
    )


def _autotune_env(monkeypatch):
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.002")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "0")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_TOP_QUANTILE", "0.25")


def test_autotune_bar_rises_with_a_fat_pool(tmp_path, monkeypatch):
    """Static bar is 20 bps, but the pool's top-25% mark sits at 30 bps, so
    the effective bar rises to 30: a 25 bps slice is refused, 35 bps passes."""
    _autotune_env(monkeypatch)
    pool = (
        [_perp_row(10, slice_id=f"p10:{i}") for i in range(10)]
        + [_perp_row(20, slice_id=f"p20:{i}") for i in range(10)]
        + [_perp_row(30, slice_id=f"p30:{i}") for i in range(10)]
        + [_perp_row(40, slice_id=f"p40:{i}") for i in range(8)]
        + [_perp_row(25, slice_id="mid:25:LONG", validated=True)]
        + [_perp_row(35, slice_id="top:35:LONG", validated=True)]
    )
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, pool)
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["net_edge_floor_enter_bps"]["PERP"] == "30.0"
    assert summary["promotable"] == 1
    rows = read_book(book_path)
    assert [r["slice_id"] for r in rows] == ["top:35:LONG"]


def test_autotune_bar_never_stricter_than_static_in_thin_pool(tmp_path, monkeypatch):
    """A thin pool (top-25% mark ~15 bps) must not tighten the bar below the
    static 20 bps guarantee: the 25 bps slice still promotes."""
    _autotune_env(monkeypatch)
    pool = (
        [_perp_row(5, slice_id=f"t5:{i}") for i in range(13)]
        + [_perp_row(10, slice_id=f"t10:{i}") for i in range(13)]
        + [_perp_row(15, slice_id=f"t15:{i}") for i in range(13)]
        + [_perp_row(25, slice_id="solo:25:LONG", validated=True)]
    )
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, pool)
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["net_edge_floor_enter_bps"]["PERP"] == "20.0"
    assert summary["monitored"] == 1
    assert read_book(book_path)[0]["slice_id"] == "solo:25:LONG"


def test_concentrated_path_respects_cost_linked_floor(monkeypatch):
    """The hunt path must not be a backdoor: a spot edge above the static bar
    but below the crypto-quoted cost-linked floor is not promotable."""
    from breakwater import research_lifecycle as rl

    monkeypatch.setenv("BREAKWATER_CONCENTRATED_PROMOTE", "1")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.004")
    monkeypatch.setenv("BREAKWATER_SPOT_FEE_BPS", "70")
    monkeypatch.setenv("BREAKWATER_SPOT_CRYPTO_FEE_BPS", "20")
    monkeypatch.setenv("BREAKWATER_PERP_FEE_BPS", "9")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "2")
    monkeypatch.setenv("BREAKWATER_CONCENTRATED_MIN_MEAN", "0.002")

    def row(kind):
        # Perp 50 bps clears 40 bps static. Spot 30 bps fails crypto 40 bps floor.
        return ValidatedSlice(
            slice_id=f"feat:0:LONG:{kind}",
            kind=kind,
            feature="feat",
            state=0,
            side="LONG",
            folds=5,
            walk_forward_pass_pattern="11111",
            walk_forward_pass_count=5,
            fold_mean_rets="0.001,0.001,0.001,0.001,0.001",
            fold_sizes="400,400,400,400,400",
            n=5000,
            mean_ret_costadj=0.005 if kind == "PERP" else 0.003,
            p_value=0.001,
            validated=False,
            temporal_pass=True,
            direction_ok=True,
            breadth_ok=False,
            breadth_symbols_used=20,
            mean_positive=True,
            fail_reasons="breadth_ok",
        )

    assert rl._is_concentrated_candidate(row("PERP")) is True
    assert rl._is_concentrated_candidate(row("SPOT")) is False


def _hip3_validated_row(slice_id, blended_bps, us_bps):
    return ValidatedSlice(
        slice_id=slice_id,
        kind="PERP",
        feature="feat",
        state=2,
        side="LONG",
        folds=5,
        walk_forward_pass_pattern="11111",
        walk_forward_pass_count=5,
        fold_mean_rets="0.001,0.001,0.001,0.001,0.001",
        fold_sizes="20,20,20,20,20",
        n=2000,
        mean_ret_costadj=blended_bps / 10000.0,
        p_value=0.001,
        validated=True,
        horizon_bars=12,
        session_us_n=4000,
        session_us_mean_ret_costadj=us_bps / 10000.0,
        session_us_hit_rate=0.5,
    )


def test_hip3_promotion_requires_session_matched_edge(tmp_path, monkeypatch):
    """A calendar-asset slice whose edge does not exist in the tradable
    (US) session is not promoted, even when the blended edge passes the
    quality bar. 24/7 classes are unaffected."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE_COST_MULT", "0")

    rows = [
        # EU/pre-market-only edge (the realized_vol_20:h12 shape): US 7.0
        # bps is < 50% of the 25.4 bps blend -> session gate refuses.
        _hip3_validated_row("hip3_xyz_equity_c0:feat_a:2:LONG:h12", 25.4, 7.0),
        # Matched edge: US 50.4 of 56.3 blended -> promoted.
        _hip3_validated_row("hip3_xyz_equity_c0:feat_b:1:LONG:h19", 56.3, 50.4),
        # 24/7 class: blended edge IS the tradable edge -> unaffected.
        _hip3_validated_row("hip3_hyna_builder_crypto_c0:feat_c:2:LONG:h6", 25.4, 7.0),
    ]
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, rows)
    summary = sync_book(validated_path=validated_path, book_path=book_path)

    assert summary["session_gate_blocked"] == 1
    ids = {row["slice_id"] for row in read_book(book_path)}
    assert "hip3_xyz_equity_c0:feat_a:2:LONG:h12" not in ids
    assert "hip3_xyz_equity_c0:feat_b:1:LONG:h19" in ids
    assert "hip3_hyna_builder_crypto_c0:feat_c:2:LONG:h6" in ids


def _asset_edge_row(slice_id="feat:0:LONG", asset="A", mean=0.01, status="green", n=80):
    from breakwater.validation import AssetEdge
    return AssetEdge(slice_id=slice_id, asset=asset, kind="SPOT", feature="feat", state=0,
        side="LONG", horizon_bars=1, n=n, mean_ret_costadj=mean, folds_positive=5,
        folds_with_rows=5, fold_positive_fraction=1.0, asset_status=status, reason="")


def test_sync_book_per_asset_green_breadth_blocks_thin_slice(tmp_path):
    """< MIN_GREEN green assets -> not promoted even though pooled mean passes."""
    from breakwater.research_lifecycle import MIN_GREEN_ASSETS_FOR_PROMOTION
    from breakwater.validation import write_asset_edges
    vp = tmp_path / "validated.csv"
    bp = tmp_path / "book.csv"
    ap = tmp_path / "asset_edges.csv"
    write_validated(vp, [validated_row(mean=0.01)])
    edges = [_asset_edge_row(asset=f"A{i}", mean=0.01, status="green") for i in range(1)]
    edges += [_asset_edge_row(asset=f"B{i}", mean=-0.01, status="blocked") for i in range(9)]
    write_asset_edges(ap, edges)
    s = sync_book(validated_path=vp, book_path=bp)
    assert s["per_asset_aware"] is True and s["monitored"] == 0 and s["blocked_for_green_breadth"] == 1
    assert MIN_GREEN_ASSETS_FOR_PROMOTION > 1 and read_book(bp) == []


def test_sync_book_per_asset_promo_edge_not_pooled(tmp_path, monkeypatch):
    """Green-only mean used, not pooled: slice not promoted when green edge low."""
    from breakwater.validation import write_asset_edges
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.004")
    vp = tmp_path / "validated.csv"
    bp = tmp_path / "book.csv"
    ap = tmp_path / "asset_edges.csv"
    write_validated(vp, [validated_row(mean=0.01)])
    edges = [_asset_edge_row(asset=f"A{i}", mean=0.001, status="green") for i in range(5)]
    edges += [_asset_edge_row(asset=f"B{i}", mean=-0.01, status="blocked") for i in range(5)]
    write_asset_edges(ap, edges)
    s = sync_book(validated_path=vp, book_path=bp)
    assert s["monitored"] == 0 and read_book(bp) == []
    pd = tmp_path / "no_asset"
    pd.mkdir()
    vp2 = pd / "validated.csv"
    bp2 = pd / "book.csv"
    write_validated(vp2, [validated_row(mean=0.01)])
    s2 = sync_book(validated_path=vp2, book_path=bp2)
    assert s2["monitored"] == 1


def test_sync_book_per_asset_promotes_and_records_green(tmp_path):
    """Enough green assets + passing green-only edge -> promotes, records n_green."""
    from breakwater.validation import write_asset_edges
    vp = tmp_path / "validated.csv"
    bp = tmp_path / "book.csv"
    ap = tmp_path / "asset_edges.csv"
    write_validated(vp, [validated_row(mean=0.01)])
    edges = [_asset_edge_row(asset=f"A{i}", mean=0.01, status="green") for i in range(6)]
    edges += [_asset_edge_row(asset=f"B{i}", mean=-0.01, status="blocked") for i in range(4)]
    write_asset_edges(ap, edges)
    s = sync_book(validated_path=vp, book_path=bp)
    assert s["monitored"] == 1 and s["green_assets_total"] == 6 and s["promoted_green_fraction_mean"] == 0.6
    rows = read_book(bp)
    assert rows[0]["n_green"] == "6" and rows[0]["green_frac"] == "0.600"


def test_stopout_does_not_cool_a_net_profitable_slice(tmp_path):
    """A slice in profit must not be benched for taking an ordinary stop.

    Regression: feat_ext_vs_ma_20:0:LONG:h24 was the only profitable slice in
    the native book (+42.62 ZAR over 13 closes) and was cooled twice for
    -1.020R and -1.092R stops. A cooled slice is not monitored, cannot be
    selected, and the frozen native lane was left with zero tradable slices
    (coma) on 2026-09-08.
    """
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    now = datetime.now(timezone.utc)
    epoch = int(now.timestamp())

    for _ in range(4):
        apply_signal_feedback(
            book_path, "feat:0:LONG", bar_epoch=epoch,
            outcome="win", pnl_zar=12.0, now=now,
        )
    assert float(read_book(book_path)[0]["paper_pnl_zar"]) == 48.0

    apply_signal_feedback(
        book_path, "feat:0:LONG", bar_epoch=epoch,
        outcome="loss", pnl_zar=-5.0, stopout=True, now=now,
    )
    rows = read_book(book_path)
    assert rows[0]["status"] == "monitored", "net-profitable slice must not be cooled"
    assert rows[0]["cooldown_until"] == ""
    # The loss is still recorded: decay, the green gate and the P&L eviction
    # judge all still see it. Only the cooldown is withheld.
    assert rows[0]["paper_losses"] == "1"
    assert float(rows[0]["paper_pnl_zar"]) == 43.0


def test_stopout_still_cools_once_the_slice_is_net_negative(tmp_path):
    """The exemption is not a free pass: a slice that bled below zero cools."""
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    now = datetime.now(timezone.utc)
    epoch = int(now.timestamp())

    apply_signal_feedback(
        book_path, "feat:0:LONG", bar_epoch=epoch,
        outcome="win", pnl_zar=4.0, now=now,
    )
    # A loss bigger than the profit takes the slice net-negative.
    apply_signal_feedback(
        book_path, "feat:0:LONG", bar_epoch=epoch,
        outcome="loss", pnl_zar=-10.0, stopout=True, now=now,
    )
    rows = read_book(book_path)
    assert float(rows[0]["paper_pnl_zar"]) == -6.0
    assert rows[0]["status"] == "cooldown"
    assert int(rows[0]["cooldown_until"]) > epoch


def test_stopout_cools_a_slice_that_is_exactly_flat(tmp_path):
    """Boundary: exactly zero cumulative P&L is not 'profitable', so it cools."""
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    now = datetime.now(timezone.utc)
    epoch = int(now.timestamp())

    apply_signal_feedback(
        book_path, "feat:0:LONG", bar_epoch=epoch,
        outcome="win", pnl_zar=5.0, now=now,
    )
    apply_signal_feedback(
        book_path, "feat:0:LONG", bar_epoch=epoch,
        outcome="loss", pnl_zar=-5.0, stopout=True, now=now,
    )
    rows = read_book(book_path)
    assert float(rows[0]["paper_pnl_zar"]) == 0.0
    assert rows[0]["status"] == "cooldown"


def test_paper_stats_attribution_is_per_venue(tmp_path):
    """A PERP row must not inherit a SPOT row's fills.

    The same pooled slice_id exists as both a SPOT row and a PERP row. Joining
    the ledger on slice_id alone let the PERP row `feat_close_pos_ma:1:LONG:h24`
    claim 37 trades and +283.35 ZAR that were entirely VALR ZAR spot fills -
    which is what made it a green island inside a frozen lane. Attribution is
    keyed by (slice_id, kind) so each row only counts its own venue's fills.
    """
    from breakwater.research_lifecycle import (
        _write_book,
        read_book,
        reconcile_paper_stats_from_log,
    )

    book_path = tmp_path / "book.csv"
    log_path = tmp_path / "log.csv"
    base = {
        "slice_id": "feat_close_pos_ma:1:LONG:h24",
        "feature": "feat_close_pos_ma",
        "state": "1",
        "side": "LONG",
        "status": "monitored",
        "validated_at": "",
        "last_signal_bar": "",
        "paper_trades": "0",
        "paper_wins": "0",
        "paper_losses": "0",
        "paper_pnl_zar": "0",
        "cooldown_until": "",
        "mean_ret_costadj": "0.002122",
        "n": "100",
        "p_value": "0.01",
        "horizon_bars": "24",
        "stop_atr_mult": "3.500",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
    }
    _write_book(
        book_path,
        [{**base, "kind": "PERP"}, {**base, "kind": "SPOT"}],
    )
    log_path.write_text(
        "closed_at,signal_id,pair,kind,slice_id,side,pnl_zar,outcome,pnl_outcome,exit_reason\n"
        "2026-09-19T06:00:00+00:00,sig1,LINKZAR,SPOT,feat_close_pos_ma:1:LONG:h24,LONG,"
        "12.50,win,win,target\n"
        "2026-09-20T06:00:00+00:00,sig2,LINKZAR,SPOT,feat_close_pos_ma:1:LONG:h24,LONG,"
        "-2.50,loss,loss,stop\n"
    )
    reconcile_paper_stats_from_log(book_path, log_path)

    rows = {row["kind"]: row for row in read_book(book_path)}
    spot = rows["SPOT"]
    perp = rows["PERP"]
    assert spot["paper_trades"] == "2"
    assert spot["paper_wins"] == "1"
    assert spot["paper_losses"] == "1"
    assert float(spot["paper_pnl_zar"]) == 10.0
    # The perp row has never filled: it must stay empty rather than wear the
    # spot lane's record.
    assert perp["paper_trades"] == "0"
    assert float(perp["paper_pnl_zar"]) == 0.0


def _book_row(slice_id, *, kind="PERP", status="monitored", trades="5", pnl="6.68", edge="0.007"):
    return {
        "slice_id": slice_id,
        "kind": kind,
        "feature": slice_id.split(":")[0],
        "state": slice_id.split(":")[1],
        "side": slice_id.split(":")[2],
        "status": status,
        "validated_at": "",
        "last_signal_bar": str(int(datetime.now(timezone.utc).timestamp())),
        "paper_trades": trades,
        "paper_wins": trades,
        "paper_losses": "0",
        "paper_pnl_zar": pnl,
        "cooldown_until": "",
        "mean_ret_costadj": edge,
        "n": "9423",
        "p_value": "0.000001",
        "horizon_bars": slice_id.rsplit("h", 1)[-1],
        "stop_atr_mult": "2.000",
        "source": "validated_walk_forward",
        "hostile_unproven": "False",
        "edge_is_directional_net": "True",
    }


def test_sync_book_drops_slices_this_run_rejected_even_if_raw_edge_and_paper_are_green(tmp_path, monkeypatch):
    """Regression (2026-10-17): research rejected 31/53 book rows
    (regime_confounded / alpha<=0) but carry-forward kept them because their
    raw mean_ret_costadj still cleared the keep floor.  Research says no ->
    out, regardless of raw edge or a thin green paper record."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    from breakwater.research_lifecycle import _write_book

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    _write_book(book_path, [
        _book_row("feat_vol_regime:2:LONG:h12"),                       # rejected this run
        _book_row("feat_atr_norm_ext:2:LONG:h15", pnl="15.77"),       # rejected, paper green
        _book_row("hip3_x:feat_a:1:LONG:h20", edge="0.004"),           # not in this run's output
    ])
    keep = validated_row(mean=0.003, n=9000, slice_id="feat_ret_1:0:LONG:h12")
    keep = ValidatedSlice(**{**keep.__dict__, "kind": "PERP", "feature": "feat_ret_1"})
    rejected = []
    for sid, reasons in (
        ("feat_vol_regime:2:LONG:h12", "temporal_pass,regime_confounded"),
        ("feat_atr_norm_ext:2:LONG:h15", "temporal_pass,direction_ok,regime_confounded,alpha<=0"),
    ):
        base = validated_row(mean=0.007, n=9423, validated=False, slice_id=sid)
        rejected.append(ValidatedSlice(**{
            **base.__dict__, "kind": "PERP", "feature": sid.split(":")[0],
            "fail_reasons": reasons, "regime_confounded": True, "temporal_pass": False,
            "direction_ok": True, "mean_positive": True, "breadth_ok": True,
        }))
    write_validated(validated_path, [keep, *rejected])

    summary = sync_book(validated_path=validated_path, book_path=book_path)
    ids = {row["slice_id"] for row in read_book(book_path)}
    assert "feat_ret_1:0:LONG:h12" in ids
    assert "feat_vol_regime:2:LONG:h12" not in ids
    assert "feat_atr_norm_ext:2:LONG:h15" not in ids
    # Another lane's slice is not "rejected" by this run; legacy carry applies.
    assert "hip3_x:feat_a:1:LONG:h20" in ids
    assert summary["research_rejected_dropped"] >= 2
    assert summary["paper_protected"] == 0


def _perp_validated(sid, *, validated=True, mean=0.007, reasons=""):
    base = validated_row(mean=mean, n=9423, validated=validated, slice_id=sid)
    return ValidatedSlice(**{
        **base.__dict__, "kind": "PERP", "feature": sid.split(":")[0],
        "fail_reasons": reasons, "regime_confounded": "regime_confounded" in reasons,
    })


def _rotate(tmp_path, monkeypatch, *, book_rows, rejected_reasons, days=(0, 1, 2)):
    """Admit -> research rejects -> research re-admits. Returns the three summaries."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    from breakwater.research_lifecycle import _write_book

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    _write_book(book_path, book_rows)
    sids = [r["slice_id"] for r in book_rows]
    t0 = datetime(2026, 10, 18, tzinfo=timezone.utc)
    summaries = []
    # Day 0: everything validated, book rows are "held".
    write_validated(validated_path, [_perp_validated(s) for s in sids])
    summaries.append(sync_book(validated_path=validated_path, book_path=book_path, now=t0 + timedelta(days=days[0])))
    # Day 1: research rejects them all (plus one unrelated keeper so the book is non-empty).
    write_validated(validated_path, [
        _perp_validated("feat_keep:0:LONG:h12", mean=0.003),
        *[_perp_validated(s, validated=False, reasons=rejected_reasons) for s in sids],
    ])
    summaries.append(sync_book(validated_path=validated_path, book_path=book_path, now=t0 + timedelta(days=days[1])))
    assert not ({*sids} & {r["slice_id"] for r in read_book(book_path)})
    # Day 2: they validate again.
    write_validated(validated_path, [_perp_validated("feat_keep:0:LONG:h12", mean=0.003), *[_perp_validated(s) for s in sids]])
    summaries.append(sync_book(validated_path=validated_path, book_path=book_path, now=t0 + timedelta(days=days[2])))
    return summaries, book_path


def test_returning_slice_remembers_its_paper_record_and_losers_come_back_decayed(tmp_path, monkeypatch):
    """A slice may rotate out on a regime flip and back in a run later. It used
    to return as a stranger: paper_trades=0, status=monitored. Now it returns
    with its record, and a record that would have decayed it had it stayed
    decays it on return."""
    from breakwater.research_lifecycle import memory_path_for, read_memory

    loser = _book_row("feat_a:2:LONG:h12", trades="4", pnl="-12.50")
    loser["paper_wins"], loser["paper_losses"] = "1", "3"
    winner = _book_row("feat_b:0:LONG:h24", trades="5", pnl="6.68")
    thin = _book_row("feat_c:1:LONG:h15", trades="2", pnl="-3.00")  # below PNL_DECAY_MIN_TRADES
    summaries, book_path = _rotate(
        tmp_path, monkeypatch, book_rows=[loser, winner, thin], rejected_reasons="temporal_pass,regime_confounded",
    )
    drop, back = summaries[1], summaries[2]
    assert drop["research_rejected_dropped"] == 3 and drop["memory_rows"] == 4

    memory = read_memory(memory_path_for(book_path))
    entry = memory[("feat_a:2:LONG:h12", "PERP")]
    # held on day 0, dropped on day 1, re-admitted on day 2
    assert entry["times_admitted"] == "2" and entry["times_dropped"] == "1"
    assert entry["last_drop_reason"] == "temporal_pass,regime_confounded"
    assert entry["paper_trades"] == "4" and entry["paper_pnl_zar"] == "-12.50"

    assert back["remembered"] == 3
    assert back["remembered_decayed"] == 1
    rows = {r["slice_id"]: r for r in read_book(book_path)}
    assert rows["feat_a:2:LONG:h12"]["status"] == DECAYED
    assert rows["feat_a:2:LONG:h12"]["paper_trades"] == "4"
    assert rows["feat_a:2:LONG:h12"]["paper_pnl_zar"] == "-12.50"
    assert rows["feat_b:0:LONG:h24"]["status"] == MONITORED
    assert rows["feat_b:0:LONG:h24"]["paper_trades"] == "5"
    assert rows["feat_c:1:LONG:h15"]["status"] == MONITORED  # 2 trades: not enough to judge
    assert entry["last_status"] == DECAYED


def test_returning_slice_still_in_cooldown_comes_back_as_cooldown(tmp_path, monkeypatch):
    far = str(int(datetime.now(timezone.utc).timestamp()) + 30 * 86400)  # a month out, never stale
    cooled = _book_row("feat_d:2:LONG:h12", status=COOLDOWN, trades="3", pnl="-1.00")
    cooled["cooldown_until"] = far
    summaries, book_path = _rotate(tmp_path, monkeypatch, book_rows=[cooled], rejected_reasons="alpha<=0")
    assert summaries[2]["remembered"] == 1 and summaries[2]["remembered_cooldown"] == 1
    row = {r["slice_id"]: r for r in read_book(book_path)}["feat_d:2:LONG:h12"]
    assert row["status"] == COOLDOWN and row["cooldown_until"] == far


def test_memory_is_keyed_by_kind(tmp_path, monkeypatch):
    """SPOT and PERP share slice_ids; a SPOT record must not judge a PERP return."""
    from breakwater.research_lifecycle import _write_memory, memory_path_for

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    _write_memory(memory_path_for(book_path), {("feat_e:2:LONG:h12", "SPOT"): {
        "slice_id": "feat_e:2:LONG:h12", "kind": "SPOT", "paper_trades": "4", "paper_pnl_zar": "-9.00",
        "times_admitted": "1", "times_dropped": "1",
    }})
    write_validated(validated_path, [_perp_validated("feat_e:2:LONG:h12")])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["remembered"] == 0
    row = {r["slice_id"]: r for r in read_book(book_path)}["feat_e:2:LONG:h12"]
    assert row["kind"] == "PERP" and row["status"] == MONITORED and row["paper_trades"] == "0"


def test_revalidated_slice_is_not_duplicated_by_carry(tmp_path, monkeypatch):
    """Regression: the book held 49 rows for 41 slices because a slice promoted
    this run was also carried from the previous book. One slice, one row."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    from breakwater.research_lifecycle import _write_book

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    loser = _book_row("feat_a:2:LONG:h12", trades="4", pnl="-12.50")
    _write_book(book_path, [loser])
    write_validated(validated_path, [_perp_validated("feat_a:2:LONG:h12")])
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    rows = read_book(book_path)
    assert [r["slice_id"] for r in rows] == ["feat_a:2:LONG:h12"]
    assert rows[0]["status"] == DECAYED  # the verdict is no longer shadowed by a monitored twin
    assert summary["carry_skipped_promoted"] == 1


def test_held_decayed_row_is_retested_not_reset_on_revalidation(tmp_path, monkeypatch):
    """A held row already marked decayed used to fall through to the final
    branch of sync_book and come back as monitored on the next run with the
    same losing record (feat_cci_20:2:SHORT:h24, 10-24 and 10-26). It must get
    the same test a monitored row gets: still losing -> still decayed."""
    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    from breakwater.research_lifecycle import _write_book

    still_losing = _book_row("feat_a:2:SHORT:h24", status=DECAYED, trades="3", pnl="-7.35")
    still_losing["paper_wins"], still_losing["paper_losses"] = "0", "3"
    # Decayed for staleness (2 trades), signalled again since: recovers.
    was_stale = _book_row("feat_b:2:SHORT:h24", status=DECAYED, trades="2", pnl="-4.86")
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    _write_book(book_path, [still_losing, was_stale])
    write_validated(validated_path, [_perp_validated(r["slice_id"]) for r in (still_losing, was_stale)])

    summary = sync_book(validated_path=validated_path, book_path=book_path, now=datetime.now(timezone.utc))
    rows = {r["slice_id"]: r for r in read_book(book_path)}
    assert rows["feat_a:2:SHORT:h24"]["status"] == DECAYED
    assert rows["feat_a:2:SHORT:h24"]["paper_trades"] == "3"
    assert rows["feat_b:2:SHORT:h24"]["status"] == MONITORED
    assert summary["decayed"] == 1 and summary["monitored"] == 1


def test_per_asset_composition_is_keyed_by_kind(tmp_path, monkeypatch):
    """SPOT rows sharing a slice_id must not pollute PERP green_edge_mean."""
    from breakwater.validation import AssetEdge, write_asset_edges

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.006")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "1")
    vp = tmp_path / "validated.csv"
    bp = tmp_path / "book.csv"
    ap = tmp_path / "asset_edges.csv"
    sid = "feat_ret_autocorr:2:SHORT:h24"
    write_validated(vp, [_perp_validated(sid, mean=0.009)])
    edges = [
        AssetEdge(
            slice_id=sid, asset=f"P{i}USDC", kind="PERP", feature="feat_ret_autocorr",
            state=2, side="SHORT", horizon_bars=24, n=200, mean_ret_costadj=0.009,
            folds_positive=5, folds_with_rows=5, fold_positive_fraction=1.0,
            asset_status="green", reason="",
        )
        for i in range(4)
    ] + [
        AssetEdge(
            slice_id=sid, asset=f"S{i}ZAR", kind="SPOT", feature="feat_ret_autocorr",
            state=2, side="SHORT", horizon_bars=24, n=200, mean_ret_costadj=0.001,
            folds_positive=4, folds_with_rows=5, fold_positive_fraction=0.8,
            asset_status="green", reason="",
        )
        for i in range(12)
    ]
    write_asset_edges(ap, edges)
    summary = sync_book(validated_path=vp, book_path=bp)
    assert summary["monitored"] == 1
    rows = read_book(bp)
    assert len(rows) == 1
    assert rows[0]["n_green"] == "4"
    assert rows[0]["green_frac"] == "1.000"


def test_returning_slice_resets_stale_last_signal_bar(tmp_path, monkeypatch):
    """A slice returning from memory must not inherit an ancient last_signal_bar
    that insta-decays it on the very next research run."""
    t0 = datetime(2026, 11, 20, tzinfo=timezone.utc)
    ancient = str(int((t0 - timedelta(days=15)).timestamp()))
    winner = _book_row("feat_b:0:SHORT:h24", trades="4", pnl="12.50")
    winner["last_signal_bar"] = ancient
    summaries, book_path = _rotate(
        tmp_path, monkeypatch, book_rows=[winner], rejected_reasons="temporal_pass",
    )
    rows = {r["slice_id"]: r for r in read_book(book_path)}
    assert rows["feat_b:0:SHORT:h24"]["status"] == MONITORED
    assert rows["feat_b:0:SHORT:h24"]["last_signal_bar"] == ""
    assert rows["feat_b:0:SHORT:h24"]["paper_trades"] == "4"
    # Day 3 (next research run): stays monitored instead of insta-decaying.
    validated_path = tmp_path / "validated.csv"
    write_validated(validated_path, [_perp_validated("feat_b:0:SHORT:h24")])
    next_summary = sync_book(
        validated_path=validated_path,
        book_path=book_path,
        now=datetime(2026, 10, 21, tzinfo=timezone.utc),
    )
    assert next_summary["monitored"] == 1 and next_summary["decayed"] == 0


def test_multi_horizon_keeps_profitable_incumbent_horizon(tmp_path, monkeypatch):
    """Do not flip-flop a profitable live horizon to a 0-trade sibling on tiny
    edge_per_bar differences, while still letting losing horizons rotate."""
    from breakwater.research_lifecycle import _write_book

    monkeypatch.setenv("BREAKWATER_MIN_NET_EDGE", "0.004")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_MIN_PASSES", "2")
    monkeypatch.setenv("BREAKWATER_PROMOTION_MULTI_HORIZON_SELECT", "edge_per_bar")
    vp = tmp_path / "validated.csv"
    bp = tmp_path / "book.csv"
    inc = _book_row("feat_adx_14:1:SHORT:h20", trades="4", pnl="53.91")
    loser = _book_row("feat_bad:1:SHORT:h20", trades="2", pnl="-5.00")
    _write_book(bp, [inc, loser])

    def _vh(sid, h, mean):
        base = _perp_validated(sid, mean=mean)
        return ValidatedSlice(**{**base.__dict__, "horizon_bars": h})

    write_validated(
        vp,
        [
            # h15 has slightly higher edge_per_bar (3.80bp) than h20 (3.72bp)
            _vh("feat_adx_14:1:SHORT:h15", 15, 0.00570),
            _vh("feat_adx_14:1:SHORT:h20", 20, 0.00744),
            # Losing family: h15 beats h20 and SHOULD replace the losing h20
            _vh("feat_bad:1:SHORT:h15", 15, 0.00570),
            _vh("feat_bad:1:SHORT:h20", 20, 0.00744),
        ],
    )
    sync_book(validated_path=vp, book_path=bp)
    ids = {r["slice_id"] for r in read_book(bp)}
    assert "feat_adx_14:1:SHORT:h20" in ids
    assert "feat_adx_14:1:SHORT:h15" not in ids
    assert "feat_bad:1:SHORT:h15" in ids



# --- T8a: demotion tenure + churn telemetry -------------------------------


def _promote_then_fail(tmp_path, *, hip3_dir=False, tenure=None, env_tenure=None, monkeypatch=None):
    """Promote one slice, then return a sync where it fails re-validation.

    Returns (summary, book_rows) of the failing sync.
    """
    if env_tenure is not None:
        monkeypatch.setenv("BREAKWATER_HIP3_SYNC_TENURE", env_tenure)
    validated_path = tmp_path / "validated.csv"
    if hip3_dir:
        (tmp_path / "hip3").mkdir(exist_ok=True)
        book_path = tmp_path / "hip3" / "book.csv"
    else:
        book_path = tmp_path / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    assert {r["slice_id"] for r in read_book(book_path)} == {"feat:0:LONG"}

    write_validated(validated_path, [validated_row(validated=False)])
    kwargs = {} if tenure is None else {"tenure": tenure}
    summary = sync_book(validated_path=validated_path, book_path=book_path, **kwargs)
    return summary, read_book(book_path)


def test_tenure_hip3_lane_defers_then_drops(tmp_path):
    """Default hip3 tenure (2): first failed re-validation is deferred with
    a streak bump; the second consecutive failure demotes the row."""
    summary, rows = _promote_then_fail(tmp_path, hip3_dir=True)
    assert [r["slice_id"] for r in rows] == ["feat:0:LONG"]
    assert rows[0]["fail_streak"] == "1"
    assert summary["tenure_deferred"] == 1
    assert summary["research_rejected_dropped"] == 0

    # Second consecutive failure (same book, same failing pool).
    validated_path = tmp_path / "validated.csv"
    write_validated(validated_path, [validated_row(validated=False)])
    summary2 = sync_book(validated_path=validated_path, book_path=tmp_path / "hip3" / "book.csv")
    assert read_book(tmp_path / "hip3" / "book.csv") == []
    assert summary2["research_rejected_dropped"] == 1
    assert summary2["tenure_deferred"] == 0


def test_tenure_native_lane_drops_immediately(tmp_path):
    """Native lane (no hip3 path part): tenure is 1 - the proven behaviour,
    a single failed re-validation demotes."""
    summary, rows = _promote_then_fail(tmp_path, hip3_dir=False)
    assert rows == []
    assert summary["research_rejected_dropped"] == 1
    assert summary["tenure_deferred"] == 0


def test_tenure_env_override_forces_immediate_drop_on_hip3(tmp_path, monkeypatch):
    """BREAKWATER_HIP3_SYNC_TENURE=1 restores the pre-T8a behaviour on the
    hip3 lane without a code change."""
    summary, rows = _promote_then_fail(
        tmp_path, hip3_dir=True, env_tenure="1", monkeypatch=monkeypatch
    )
    assert rows == []
    assert summary["research_rejected_dropped"] == 1


def test_tenure_streak_resets_when_slice_revalidates(tmp_path):
    """A slice that fails once (deferred, streak=1) and then re-validates is
    kept with its streak cleared - the next failure starts a fresh count."""
    summary, rows = _promote_then_fail(tmp_path, hip3_dir=True)
    assert rows[0]["fail_streak"] == "1"

    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "hip3" / "book.csv"
    write_validated(validated_path, [validated_row()])
    sync_book(validated_path=validated_path, book_path=book_path)
    rows_after = read_book(book_path)
    assert [r["slice_id"] for r in rows_after] == ["feat:0:LONG"]
    assert rows_after[0].get("fail_streak", "") in ("", "0")


def test_sync_book_reports_book_churn(tmp_path):
    """Membership delta is reported as book_churn in the sync summary."""
    validated_path = tmp_path / "validated.csv"
    book_path = tmp_path / "book.csv"
    write_validated(
        validated_path,
        [validated_row(slice_id="feat:0:LONG"), validated_row(slice_id="feat:1:SHORT", side="SHORT")],
    )
    sync_book(validated_path=validated_path, book_path=book_path)
    assert {r["slice_id"] for r in read_book(book_path)} == {"feat:0:LONG", "feat:1:SHORT"}

    # feat:1 fails re-validation (native -> immediate drop); feat:2 is new.
    write_validated(
        validated_path,
        [
            validated_row(slice_id="feat:0:LONG"),
            validated_row(slice_id="feat:1:SHORT", side="SHORT", validated=False),
            validated_row(slice_id="feat:2:SHORT", side="SHORT"),
        ],
    )
    summary = sync_book(validated_path=validated_path, book_path=book_path)
    assert summary["book_churn"] == {
        "kept": 1,
        "dropped": 1,
        "added": 1,
        "survival": 0.5,
    }
