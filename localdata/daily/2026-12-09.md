# Breakwater daily print — 2026-12-09 14:37 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

## 1. Posture

- Stage: **risk_halted** (2026-12-09T14:35:37) | Mode: **readonly** | VALR equity: **288.26 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2418.74 ZAR** (seed 2000) | lifetime: **+418.74 ZAR** | closed: 685
- All-fills sizing equity: **2469.83 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 4 closed, **-18.61 ZAR**
- 7d: **+22.01 ZAR** | 30d: **+69.76 ZAR**

## 2b. Claimed vs realised

- Book: 35 slices (native 15 | hip3 20); validated pools: native 81 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 35 book slices present in the validated pools): +0.148% | at 143.71 ZAR mean notional/trade: +0.21 ZAR/trade
- Realised (685 real closes per lane_gate._is_real_close, net of fees): +0.61 ZAR/trade | sd 4.77 | SE 0.18
- Gap: +0.40 ZAR/trade | t = +2.19 (one-sample t of realised mean vs the claimed constant) | verdict: EXCEEDS
- native: claimed median +0.815% over 15/15 slices (pool 81) ~ +1.16 ZAR | realised 639 closes +0.72 ZAR sd 4.75 SE 0.19 | gap -0.43 t -2.30 | FALLS SHORT
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 817 decision rows; 685 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 639 | wins: 326 | win%: 51.0 | P&L: **+463.24 ZAR** | today: -18.61 | 7d: +22.01 | 30d: +69.76
- By exit: target +516.3, trail_stop +405.0, horizon +100.8, max_bars +2.8, regime_shift -11.9, stop -549.7
- By entry regime (n/pnl): neutral 275/+238.6, bull 129/+217.8, bear 235/+6.9
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 4n/4w +53.91; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68; feat_vwap_dist:0:SHORT:h24 3n/0w -13.04
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 79n +36.87; SOLUSDC 80n +23.11; ENAUSDC 9n +22.67
- Worst pairs: ZECUSDC 17n -21.96; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; PUMPUSDC 8n -13.91; UNIUSDC 16n -10.51

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 7 open, stop-risk **32.06 ZAR**
  - ZECUSDC SELL ntl=105 risk=6.22 bars=5 stop=811.260000000000035 peak=799.2
  - PUMPUSDC SELL ntl=117 risk=6.17 bars=0 stop=0.00259224999999999995 peak=0.002462
  - KPEPEUSDC SELL ntl=124 risk=5.98 bars=1 stop=0.003837500000000000005 peak=0.003674
  - BTCUSDC SELL ntl=124 risk=5.06 bars=1 stop=51622.50000000000015 peak=49890.0
  - XRPUSDC SELL ntl=124 risk=4.37 bars=1 stop=0.8379024999999999705 peak=0.81493
  - AAVEUSDC SELL ntl=124 risk=4.26 bars=3 stop=91.79999999999999445 peak=90.918
  - LITUSDC SELL ntl=94 risk=0.00 bars=52 stop=1.8885499999999998650 peak=2.0441

- **HIP3**: 0 open, stop-risk **0.00 ZAR**

## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **32.06 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **32.06 / 172.89 ZAR | 19.7% | ok**
- Remaining: 138.7982 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 1, "pair_held": 3, "signals": 6, "skipped": 2, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **ZECUSDC** 6.2168 ZAR
- positions without bars: 0 | replayed: 8 | invalid: 0

## 6. Monitored books

- Native: 15 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0107 n=9639 p=0.2052 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_premium@oi_mid:1:SHORT:h24` edge=0.0162 n=3266 p=0.2750 src=validated_walk_forward unproven=False paper=1n/+0.31
  - `feat_range_pos_50:0:SHORT:h12` edge=0.0070 n=9031 p=0.1644 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_rsi_21:0:SHORT:h15` edge=0.0081 n=9442 p=0.1160 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ext_vs_ma_20:0:SHORT:h12` edge=0.0069 n=10824 p=0.0640 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ext_vs_ma_50:0:SHORT:h15` edge=0.0064 n=10350 p=0.1235 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_macd_12_26:0:SHORT:h12` edge=0.0061 n=8751 p=0.0374 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_funding_rate@oi_lo:0:SHORT:h20` edge=0.0080 n=7215 p=0.3990 src=validated_walk_forward unproven=False paper=0n/+0.00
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

- Latest research: 2026-12-09T12:30:01.357830+00:00 | discovered 2248 | validated 81 | reg-confounded 1448 | hostile-unproven 24
- floors: "" | book: {"rows": 17, "by_status": {"monitored": 17}, "in_validated_pool": 15, "absent_from_pool": 2, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=81 eligible=812 best=227.2b best_fail=direction_ok,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=568 qualifying=3 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_atr_percent:L0S2:h12: mean=+42.2b t_no=2.69 folds=10111 mkt_corr=-0.20 dd=177b legs=12.8/9.2 QUALIFIES
  - feat_ext_vs_ma_50:L2S0:h12: mean=+35.8b t_no=2.43 folds=10111 mkt_corr=-0.18 dd=804b legs=12.9/13.5 QUALIFIES
  - feat_realized_vol_20:L0S2:h12: mean=+48.0b t_no=2.30 folds=11111 mkt_corr=-0.28 dd=270b legs=12.3/9.3 QUALIFIES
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

- Label: **neutral** | breadth bear=0.0625 bull=0.0625 neutral=0.875 | symbols=16
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-09T14:35:38Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 1007 | observations: 5082 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=227.2b n=222 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_rate@oi_lo:2:SHORT:h20` edge=216.0b n=182 breadth=2 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=202.3b n=297 breadth=4 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h12` edge=195.2b n=184 breadth=2 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=182.1b n=831 breadth=10 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=170.5b n=293 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+10.66 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **14/15** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 61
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
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` slice_pnl=-1.60
  - `feat_premium@oi_hi:1:SHORT:h20` slice_pnl=-11.64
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

- Latest scan 2026-12-09T14:02:23: errors=0 signals=6 regime_blocked=16
- this cycle: closed=2 new_signals=6 skipped=2 slot_full=0 slice_full=0 pair_held=3
- Action funnel: regime_blocked=16 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=3 | cluster_cap=0 | family_vetoed=0 | slot_full=0 | skipped=2
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 1, "pair_held": 3, "regime_blocked": 16, "skipped": 2, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=60
- aggregate_risk: ok open=25.8840 cap=172.8880 used=0.1972 remaining=138.7982 replayed=8 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
