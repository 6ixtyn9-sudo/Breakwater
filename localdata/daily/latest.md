# Breakwater daily print — 2026-12-23 14:04 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-23T13:35:41) | Mode: **readonly** | VALR equity: **341.64 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2388.74 ZAR** (seed 2000) | lifetime: **+388.74 ZAR** | closed: 776
- All-fills sizing equity: **2439.83 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **+3.00 ZAR**
- 7d: **-63.06 ZAR** | 30d: **-33.68 ZAR**

## 2b. Claimed vs realised

- Book: 186 slices (native 32 | hip3 154); validated pools: native 119 | hip3 1095; book slices absent from pools: 28
  - absent: `hip3_xyz_equity_c0:feat_macd_12_26:0:SHORT:h14` (hip3)
  - absent: `hip3_io_equity_c0:feat_trend_strength_20:0:LONG:h20` (hip3)
  - absent: `hip3_io_equity_c0:feat_ema_cross_10_20:2:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_stoch_d_14:1:LONG:h22` (hip3)
  - absent: `hip3_io_equity_c0:feat_range_pos_50:2:LONG:h20` (hip3)
  - absent: `hip3_para_equity_c0:feat_williams_r_14:1:LONG:h23` (hip3)
  - absent: `hip3_para_equity_c0:feat_stoch_k_14:1:LONG:h23` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_buy_vol_ratio:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_close_position:0:SHORT:h15` (hip3)
  - ... and 18 more
- Claimed edge (median mean_ret_costadj over 158 book slices present in the validated pools): +0.218% | at 142.16 ZAR mean notional/trade: +0.31 ZAR/trade
- Realised (776 real closes per lane_gate._is_real_close, net of fees): +0.50 ZAR/trade | sd 4.72 | SE 0.17
- Gap: +0.19 ZAR/trade | t = +1.13 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.166% over 32/32 slices (pool 119) ~ +0.23 ZAR | realised 715 closes +0.62 ZAR sd 4.72 SE 0.18 | gap +0.38 t +2.17 | EXCEEDS
- hip3: claimed median +0.236% over 126/154 slices (pool 1095) ~ +0.37 ZAR | realised 61 closes -0.84 ZAR sd 4.53 SE 0.58 | gap -1.21 t -2.09 | FALLS SHORT
- Ledger: 908 decision rows; 776 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 715 | wins: 363 | win%: 50.8 | P&L: **+440.23 ZAR** | today: +3.00 | 7d: -48.73 | 30d: -26.69
- By exit: target +516.3, trail_stop +470.5, horizon +108.3, max_bars +2.8, regime_shift -11.9, stop -645.6
- By entry regime (n/pnl): bull 147/+229.4, neutral 308/+188.1, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 83n +33.74; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 61 | wins: 30 | win%: 49.2 | P&L: **-51.49 ZAR** | today: +0.00 | 7d: -14.33 | 30d: -6.99
- By exit: target +45.0, trail_stop +7.8, horizon +5.6, regime_shift +1.8, stop -111.8
- By entry regime (n/pnl): neutral 21/-2.2, bear 16/-17.6, bull 24/-31.6
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 1 open, stop-risk **4.52 ZAR**
  - XRPUSDC SELL ntl=122 risk=4.52 bars=2 stop=0.7937274999999999710 peak=0.76958

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: OK (cum -2.65R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **4.52 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **4.52 / 170.79 ZAR | 2.8% | ok**
- Remaining: 165.9650 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 1, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 96, "sizing_invalid": 0, "skipped": 95, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 11, "signals": 77, "sizing_invalid": 0, "skipped": 66, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **XRPUSDC** 4.5182 ZAR
- positions without bars: 0 | replayed: 1 | invalid: 0

## 6. Monitored books

- Native: 32 | HIP-3: 154
- Native top (by paper P&L):
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0066 n=3142 p=0.0074 src=validated_walk_forward unproven=False paper=5n/+9.67
  - `feat_vwap_lower_dist:2:LONG:h15` edge=0.0008 n=10686 p=0.7855 src=validated_walk_forward unproven=False paper=2n/+6.23
  - `feat_close_pos_ma:2:LONG:h20` edge=0.0020 n=8805 p=0.4366 src=validated_walk_forward unproven=False paper=3n/+5.01
  - `feat_ret_5:0:SHORT:h20` edge=0.0009 n=9277 p=0.6422 src=validated_walk_forward unproven=False paper=1n/+5.01
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0011 n=1444 p=0.1348 src=validated_walk_forward unproven=False paper=1n/+1.69
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0016 n=9839 p=0.5196 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_range_pos_20:0:SHORT:h15` edge=0.0025 n=9552 p=0.6589 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vwap_lower_dist:0:SHORT:h15` edge=0.0024 n=8954 p=0.7993 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_ext_vs_ma_20:2:LONG:h22` edge=0.0069 n=615 p=0.1195 src=validated_walk_forward unproven=False paper=1n/+0.62
  - `hip3_io_equity_c0:feat_adx_14:0:LONG:h6` edge=0.0030 n=419 p=0.2149 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_cci_20:2:LONG:h24` edge=0.0064 n=567 p=0.1341 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_macd_12_26:2:LONG:h22` edge=0.0040 n=804 p=0.6516 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_io_equity_c0:feat_vol_breakout:2:LONG:h22` edge=0.0062 n=610 p=0.1557 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_ret_10:2:LONG:h22` edge=0.0060 n=582 p=0.1800 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_rsi_14:2:LONG:h22` edge=0.0041 n=626 p=0.1323 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_ema_cross_10_20:0:SHORT:h14` edge=0.0002 n=423 p=0.8341 src=validated_walk_forward unproven=True paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **61/50** | ghost rows: **840/50** | PnL: **-51.49 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-23T12:33:04.296851+00:00 | discovered 2248 | validated 119 | reg-confounded 1143 | hostile-unproven 8
- floors: "" | book: {"rows": 35, "by_status": {"monitored": 32, "decayed": 3}, "in_validated_pool": 35, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=91 eligible=26 best=97.2b best_fail=breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_atr_percent:L0S2:h15: mean=+38.3b t_no=2.23 folds=11100 mkt_corr=-0.12 dd=268b legs=17.7/8.5 fail=folds
  - feat_vol_regime:L0S2:h24: mean=+18.3b t_no=2.00 folds=01010 mkt_corr=-0.04 dd=242b legs=11.2/10.4 fail=n_nonoverlap,t_nonoverlap,folds
  - feat_vol_contraction:L0S2:h24: mean=+18.3b t_no=2.00 folds=01010 mkt_corr=-0.04 dd=242b legs=11.2/10.4 fail=n_nonoverlap,t_nonoverlap,folds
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

- Label: **bull** | breadth bear=0.2 bull=0.5333 neutral=0.2667 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 5
- as_of: 2026-12-23T14:01:24Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 81 | observations: 533 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=97.2b n=270 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=92.1b n=271 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h15` edge=81.4b n=258 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=69.0b n=3124 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_gap_fill_ratio:2:SHORT:h12` edge=68.1b n=271 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=66.7b n=1888 breadth=9 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29832 validated=29832 passing=259 eligible=527 best=198.0b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-18.79 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-52.39 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 39
  - `feat_adx_14:1:SHORT:h20` pnl=+51.31
  - `feat_atr_norm_ext:2:LONG:h15` pnl=+15.77
  - `feat_bb_pos_20:2:LONG:h15` pnl=+16.17
  - `feat_bb_width_20:2:LONG:h20` pnl=+1.39
  - `feat_cci_20:2:LONG:h15` pnl=+10.70
  - `feat_close_pos_ma:1:LONG:h24` pnl=+283.35
  - `feat_close_pos_ma:2:LONG:h12` pnl=+121.93
  - `feat_close_pos_ma:2:LONG:h15` pnl=+4.06
  - `feat_close_pos_ma:2:LONG:h20` pnl=+5.01
  - `feat_close_position:2:LONG:h24` pnl=+1.16
  - `feat_donchian_width_20:2:SHORT:h24` pnl=+13.66
  - `feat_ext_strength:2:LONG:h15` pnl=+24.00
  - `feat_ext_vs_ma_20:2:LONG:h15` pnl=+9.35
  - `feat_ext_vs_ma_50:2:SHORT:h24` pnl=+1.39
  - `feat_funding_cum_24:2:SHORT:h20` pnl=+5.47
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` pnl=+9.67
  - `feat_intraday_mom:2:LONG:h24` pnl=+7.09
  - `feat_macd_12_26:2:SHORT:h24` pnl=+1.90
  - `feat_premium:2:SHORT:h24` pnl=+20.06
  - `feat_premium@oi_hi:2:SHORT:h24` pnl=+24.15
  - `feat_premium@oi_mid:1:SHORT:h24` pnl=+3.15
  - `feat_price_roc_5:1:LONG:h24` pnl=+0.70
  - `feat_realized_vol_20:2:LONG:h12` pnl=+0.61
  - `feat_ret_10:2:LONG:h19` pnl=+14.58
  - `feat_ret_20:2:LONG:h14` pnl=+13.42
  - `feat_ret_autocorr:2:SHORT:h20` pnl=+26.89
  - `feat_ret_autocorr:2:SHORT:h24` pnl=+8.16
  - `feat_rsi_21:0:SHORT:h15` pnl=+5.76
  - `feat_rsi_21:0:SHORT:h20` pnl=+5.11
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+2.57
  - `feat_trend_neutral:0:SHORT:h24` pnl=+28.47
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` pnl=+2.96
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **32/32** | hip3 **154/154**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 68
  - `feat_adx_14:2:LONG:h12` lane_not_green
  - `feat_adx_14:2:LONG:h15` lane_not_green
  - `feat_atr_norm_ext:2:LONG:h13` lane_not_green
  - `feat_atr_percent:2:LONG:h12` lane_not_green
  - `feat_atr_percent:2:SHORT:h24` lane_not_green
  - `feat_atr_ratio:0:LONG:h24` lane_not_green
  - `feat_atr_ratio:2:SHORT:h24` lane_not_green
  - `feat_bb_squeeze_20:2:LONG:h20` lane_not_green
  - `feat_bb_width_20:2:LONG:h15` lane_not_green
  - `feat_book_imb_5:1:SHORT:h24` lane_not_green
  - `feat_book_imb_5@oi_hi:1:SHORT:h20` lane_not_green
  - `feat_buy_vol_ratio:2:LONG:h24` lane_not_green
  - `feat_cci_20:0:LONG:h24` lane_not_green
  - `feat_cci_20:2:SHORT:h24` lane_not_green
  - `feat_donchian_break:2:LONG:h15` lane_not_green
  - `feat_ema_cross_10_20:2:LONG:h12` lane_not_green
  - `feat_ema_cross_10_20:2:SHORT:h24` lane_not_green
  - `feat_ext_vs_ma_10:0:SHORT:h20` lane_not_green
  - `feat_ext_vs_ma_50:0:LONG:h20` lane_not_green
  - `feat_funding_cum_24:0:SHORT:h24` lane_not_green
  - `feat_funding_cum_24:2:SHORT:h12` lane_not_green
  - `feat_funding_rate:2:SHORT:h12` lane_not_green
  - `feat_funding_rate@oi_hi:0:SHORT:h20` lane_not_green
  - `feat_gap_fill_ratio:0:SHORT:h24` lane_not_green
  - `feat_hour_utc:2:LONG:h15` lane_not_green
  - `feat_kc_width:2:LONG:h12` lane_not_green
  - `feat_kc_width:2:LONG:h15` lane_not_green
  - `feat_kc_width:2:SHORT:h24` lane_not_green
  - `feat_macd_12_26:2:SHORT:h15` lane_not_green
  - `feat_oi_chg_24@oi_hi:1:SHORT:h15` lane_not_green
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` lane_not_green
  - `feat_premium@oi_hi:1:SHORT:h20` lane_not_green
  - `feat_price_roc_5:2:LONG:h20` lane_not_green
  - `feat_range_pos_20:2:LONG:h15` lane_not_green
  - `feat_range_pos_50:0:LONG:h24` lane_not_green
  - `feat_range_pos_50:2:SHORT:h24` lane_not_green
  - `feat_realized_vol_20:1:SHORT:h20` lane_not_green
  - `feat_realized_vol_20:2:LONG:h14` lane_not_green
  - `feat_realized_vol_20:2:LONG:h20` lane_not_green
  - `feat_realized_vol_20:2:LONG:h21` lane_not_green
  - `feat_realized_vol_20:2:LONG:h22` lane_not_green
  - `feat_realized_vol_20:2:LONG:h23` lane_not_green
  - `feat_realized_vol_20:2:LONG:h24` lane_not_green
  - `feat_ret_1:2:LONG:h24` lane_not_green
  - `feat_ret_20:0:LONG:h24` lane_not_green
  - `feat_ret_vol:0:LONG:h24` lane_not_green
  - `feat_rsi_divergence:0:SHORT:h20` lane_not_green
  - `feat_stoch_d_14:0:SHORT:h20` lane_not_green
  - `feat_stoch_k_14:0:SHORT:h15` lane_not_green
  - `feat_time_since_high_20:0:LONG:h12` lane_not_green
  - `feat_trend_slope_20:2:SHORT:h24` lane_not_green
  - `feat_trend_strength_20:2:SHORT:h24` lane_not_green
  - `feat_vol_breakout:2:LONG:h15` lane_not_green
  - `feat_vol_of_vol:1:LONG:h24` lane_not_green
  - `feat_vol_of_vol:2:LONG:h12` lane_not_green
  - `feat_vol_of_vol:2:LONG:h15` lane_not_green
  - `feat_vol_sma_ratio:0:LONG:h24` lane_not_green
  - `feat_vol_trend:0:LONG:h24` lane_not_green
  - `feat_vwap_dist:0:SHORT:h24` lane_not_green
  - `feat_vwap_upper_dist:0:SHORT:h20` lane_not_green
  - `feat_williams_r_14:0:SHORT:h24` lane_not_green
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16` lane_not_green

## 13. Signal activity

- Latest scan 2026-12-23T14:04:47: errors=0 signals=173 regime_blocked=1481
- this cycle: closed=0 new_signals=173 skipped=162 slot_full=0 slice_full=0 pair_held=11
- Action funnel: regime_blocked=1481 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=11 | cluster_cap=0 | family_vetoed=100 | slot_full=0 | skipped=162
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 100, "lane_gate_blocked": 0, "pair_held": 11, "regime_blocked": 1481, "skipped": 162, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=68
- aggregate_risk: ok open=4.5182 cap=170.7882 used=0.0282 remaining=165.9650 replayed=1 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
