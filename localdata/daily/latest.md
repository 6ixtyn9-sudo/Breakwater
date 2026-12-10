# Breakwater daily print — 2026-12-10 12:32 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

## 1. Posture

- Stage: **risk_halted** (2026-12-10T11:35:35) | Mode: **readonly** | VALR equity: **287.72 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2419.25 ZAR** (seed 2000) | lifetime: **+419.25 ZAR** | closed: 691
- All-fills sizing equity: **2470.34 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 4 closed, **-0.71 ZAR**
- 7d: **-6.38 ZAR** | 30d: **+71.21 ZAR**

## 2b. Claimed vs realised

- Book: 29 slices (native 9 | hip3 20); validated pools: native 35 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 29 book slices present in the validated pools): +0.094% | at 143.45 ZAR mean notional/trade: +0.14 ZAR/trade
- Realised (691 real closes per lane_gate._is_real_close, net of fees): +0.61 ZAR/trade | sd 4.76 | SE 0.18
- Gap: +0.47 ZAR/trade | t = +2.60 (one-sample t of realised mean vs the claimed constant) | verdict: EXCEEDS
- native: claimed median +0.737% over 9/9 slices (pool 35) ~ +1.04 ZAR | realised 645 closes +0.72 ZAR sd 4.74 SE 0.19 | gap -0.33 t -1.74 | NOT ESTABLISHED
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 823 decision rows; 691 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 645 | wins: 328 | win%: 50.9 | P&L: **+463.76 ZAR** | today: -0.71 | 7d: -6.38 | 30d: +71.21
- By exit: target +516.3, trail_stop +410.8, horizon +100.1, max_bars +2.8, regime_shift -11.9, stop -554.3
- By entry regime (n/pnl): neutral 280/+233.3, bull 129/+217.8, bear 236/+12.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 4n/4w +53.91; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 80n +41.77; SOLUSDC 80n +23.11; ENAUSDC 9n +22.67
- Worst pairs: ZECUSDC 18n -26.12; DOGEUSDC 20n -16.39; PUMPUSDC 9n -15.11; ETHZAR 4n -14.36; UNIUSDC 16n -10.51

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **24.18 ZAR**
  - BTCUSDC SELL ntl=116 risk=6.18 bars=3 stop=50140.75000000000010 peak=48307.0
  - SOLUSDC SELL ntl=124 risk=6.06 bars=3 stop=62.54200000000000160 peak=60.119
  - KPEPEUSDC SELL ntl=124 risk=5.98 bars=23 stop=0.003837500000000000005 peak=0.003743
  - ETHUSDC SELL ntl=124 risk=5.97 bars=3 stop=1524.4750000000000890 peak=1475.5

- **HIP3**: 0 open, stop-risk **0.00 ZAR**

## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **24.18 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **24.18 / 172.92 ZAR | 14.7% | ok**
- Remaining: 147.5257 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 1, "signals": 8, "skipped": 0, "slice_full": 0, "slot_full": 7}}
- Highest-risk: **BTCUSDC** 6.1759 ZAR
- positions without bars: 0 | replayed: 4 | invalid: 0

## 6. Monitored books

- Native: 9 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_premium@oi_mid:1:SHORT:h24` edge=0.0133 n=3211 p=0.2501 src=validated_walk_forward unproven=False paper=1n/+0.31
  - `feat_range_pos_50:0:SHORT:h12` edge=0.0073 n=8899 p=0.1751 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_premium@oi_mid:2:SHORT:h12` edge=0.0074 n=1356 p=0.2108 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium@oi_lo:2:SHORT:h20` edge=0.0110 n=2397 p=0.5005 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_range_pos_50:0:SHORT:h15` edge=0.0081 n=9138 p=0.3724 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_funding_rate@oi_hi:0:SHORT:h20` edge=0.0056 n=7386 p=0.6142 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_21:0:SHORT:h15` edge=0.0081 n=9442 p=0.1160 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_keltner_pos:0:SHORT:h12` edge=0.0063 n=10099 p=0.1469 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` edge=0.0003 n=9570 p=0.3356 src=validated_walk_forward unproven=False paper=15n/+4.27
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h11` edge=0.0015 n=1260 p=0.0162 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h9` edge=0.0006 n=1272 p=0.4321 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ext_vs_ma_50:1:LONG:h22` edge=0.0006 n=1354 p=0.8646 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ext_strength:1:LONG:h18` edge=0.0001 n=1420 p=0.9829 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_20:1:LONG:h18` edge=0.0001 n=1563 p=0.9678 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_trend_slope_20:0:LONG:h20` edge=0.0008 n=1576 p=0.1320 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_norm_ext:0:LONG:h23` edge=0.0009 n=1577 p=0.0441 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **46/50** | ghost rows: **550/50** | PnL: **-44.50 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-10T00:32:16.957312+00:00 | discovered 2240 | validated 33 | reg-confounded 1457 | hostile-unproven 19
- floors: "" | book: {"rows": 7, "by_status": {"monitored": 7}, "in_validated_pool": 7, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=33 eligible=782 best=188.4b best_fail=direction_ok,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_kc_width:L0S2:h24: mean=+50.1b t_no=3.09 folds=01111 mkt_corr=-0.34 dd=44b legs=14.4/7.9 fail=n_nonoverlap,market_corr
  - feat_rsi_7:L2S0:h12: mean=+32.5b t_no=2.66 folds=11001 mkt_corr=-0.20 dd=271b legs=12.1/10.9 fail=folds
  - feat_range_pos_50:L2S0:h20: mean=+68.5b t_no=2.28 folds=10111 mkt_corr=-0.29 dd=336b legs=13.3/10.8 fail=n_nonoverlap
- Deep audit: candidates=74880 preliminary_passes=0 audit_passes=0 plateaus=0 fetch_errors=25

## 9. Live readiness checks

- Promotion registry strategies: **0** | live_capped: 0
- 1 live HL executor: NOT PRESENT - hyperliquid.py is read-only; no mainnet signer
- 2 mechanism canary: NOT RUN - no testnet agent key / no signed action
- 3 live loss limits: WIRED, UNEXERCISED - reconciliation is in the guardian but no live position has closed yet, so the daily/7d limits have never had a non-zero input
- 4 promotion registry valr_native: NOT APPLICABLE TO HL - gate requires valr_native=True
- 5 big-wave-only live path: NOT YOUR BOOK - engine executes slice_id=='big-wave' only
- 6 deep audit passes: 0 preliminary / 0 audit
- 7 book regime durability: NOT PROVEN - hostile_unproven can be True and still promoted

## 10. Regime shift

- Label: **neutral** | breadth bear=0.1875 bull=0.1875 neutral=0.625 | symbols=16
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-10T12:01:20Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 1001 | observations: 5389 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=188.4b n=126 breadth=2 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_cum_24@oi_lo:1:SHORT:h24` edge=175.9b n=2550 breadth=11 validated=False prov=False armable=False (regime_confounded)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=175.0b n=312 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=155.3b n=313 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:1:SHORT:h24` edge=150.4b n=3255 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_lo:1:SHORT:h20` edge=150.3b n=2793 breadth=12 validated=False prov=False armable=False (regime_confounded)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+25.93 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **9/9** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 62
  - `feat_adx_14:2:LONG:h12` slice_pnl=-1.83
  - `feat_adx_14:2:LONG:h15` slice_pnl=-3.92
  - `feat_atr_norm_ext:2:LONG:h13` slice_pnl=-4.88
  - `feat_atr_percent:2:LONG:h12` slice_pnl=-1.44
  - `feat_atr_ratio:0:LONG:h24` slice_pnl=-10.03
  - `feat_atr_ratio:2:SHORT:h24` slice_pnl=-0.40
  - `feat_bb_squeeze_20:2:LONG:h20` slice_pnl=-10.15
  - `feat_bb_width_20:2:LONG:h15` slice_pnl=-6.62
  - `feat_book_imb_5:1:SHORT:h24` slice_pnl=-2.08
  - `feat_book_imb_5@oi_hi:1:SHORT:h20` slice_pnl=-3.93
  - `feat_buy_vol_ratio:2:LONG:h24` slice_pnl=-6.57
  - `feat_cci_20:0:LONG:h24` slice_pnl=-17.74
  - `feat_cci_20:2:SHORT:h24` slice_pnl=-7.35
  - `feat_donchian_break:2:LONG:h15` slice_pnl=-2.57
  - `feat_ema_cross_10_20:2:LONG:h12` slice_pnl=-3.12
  - `feat_ema_cross_10_20:2:SHORT:h24` slice_pnl=-5.49
  - `feat_ext_vs_ma_50:0:LONG:h20` slice_pnl=-11.21
  - `feat_funding_cum_24:0:SHORT:h24` slice_pnl=-16.09
  - `feat_funding_cum_24:2:SHORT:h12` slice_pnl=-1.14
  - `feat_funding_rate:2:SHORT:h12` slice_pnl=-7.96
  - `feat_gap_fill_ratio:0:SHORT:h24` slice_pnl=-16.28
  - `feat_hour_utc:2:LONG:h15` slice_pnl=-1.61
  - `feat_kc_width:2:LONG:h12` slice_pnl=-6.60
  - `feat_kc_width:2:LONG:h15` slice_pnl=-0.19
  - `feat_macd_12_26:2:SHORT:h15` slice_pnl=-11.55
  - `feat_oi_chg_24@oi_hi:1:SHORT:h15` slice_pnl=-15.48
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` slice_pnl=-1.60
  - `feat_premium@oi_hi:1:SHORT:h20` slice_pnl=-6.74
  - `feat_price_roc_5:2:LONG:h20` slice_pnl=-5.02
  - `feat_range_pos_20:2:LONG:h15` slice_pnl=-3.77
  - `feat_range_pos_50:0:LONG:h24` slice_pnl=-6.24
  - `feat_range_pos_50:2:SHORT:h24` slice_pnl=-10.55
  - `feat_realized_vol_20:1:SHORT:h20` slice_pnl=-0.52
  - `feat_realized_vol_20:2:LONG:h14` slice_pnl=-0.40
  - `feat_realized_vol_20:2:LONG:h20` slice_pnl=-2.15
  - `feat_realized_vol_20:2:LONG:h21` slice_pnl=-2.71
  - `feat_realized_vol_20:2:LONG:h22` slice_pnl=-1.39
  - `feat_realized_vol_20:2:LONG:h23` slice_pnl=-0.13
  - `feat_realized_vol_20:2:LONG:h24` slice_pnl=-13.68
  - `feat_ret_1:2:LONG:h24` slice_pnl=-1.95
  - `feat_ret_20:0:LONG:h24` slice_pnl=-3.42
  - `feat_ret_vol:0:LONG:h24` slice_pnl=-4.69
  - `feat_rsi_divergence:0:SHORT:h20` slice_pnl=-5.36
  - `feat_stoch_d_14:0:SHORT:h20` slice_pnl=-4.76
  - `feat_time_since_high_20:0:LONG:h12` slice_pnl=-4.14
  - `feat_trend_slope_20:2:SHORT:h24` slice_pnl=-2.57
  - `feat_trend_strength_20:2:SHORT:h24` slice_pnl=-5.00
  - `feat_vol_breakout:2:LONG:h15` slice_pnl=-6.39
  - `feat_vol_of_vol:1:LONG:h24` slice_pnl=-3.36
  - `feat_vol_of_vol:2:LONG:h12` slice_pnl=-1.49
  - `feat_vol_of_vol:2:LONG:h15` slice_pnl=-10.82
  - `feat_vol_sma_ratio:0:LONG:h24` slice_pnl=-2.20
  - `feat_vol_trend:0:LONG:h24` slice_pnl=-4.17
  - `feat_vwap_dist:0:SHORT:h24` slice_pnl=-13.04
  - `feat_vwap_upper_dist:0:SHORT:h20` slice_pnl=-4.20
  - `feat_williams_r_14:0:SHORT:h24` slice_pnl=-1.23
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green

## 13. Signal activity

- Latest scan 2026-12-10T12:02:44: errors=0 signals=8 regime_blocked=13
- this cycle: closed=0 new_signals=8 skipped=0 slot_full=7 slice_full=0 pair_held=1
- Action funnel: regime_blocked=13 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=1 | cluster_cap=0 | family_vetoed=0 | slot_full=7 | skipped=0
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 1, "regime_blocked": 13, "skipped": 0, "slice_full": 0, "slot_full": 7})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=62
- aggregate_risk: ok open=24.1818 cap=172.9240 used=0.1469 remaining=147.5257 replayed=4 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
