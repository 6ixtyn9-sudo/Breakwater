# Breakwater daily print — 2026-12-27 05:05 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## WARNING — only 2 proven slice(s) trading (native 1, hip3 1); 105 slices are auditioning in frozen lanes. One bad proven trade from coma.

## 1. Posture

- Stage: **risk_halted** (2026-12-27T04:35:36) | Mode: **readonly** | VALR equity: **340.13 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2382.46 ZAR** (seed 2000) | lifetime: **+382.46 ZAR** | closed: 783
- All-fills sizing equity: **2433.56 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **-1.02 ZAR**
- 7d: **-7.38 ZAR** | 30d: **-20.92 ZAR**

## 2b. Claimed vs realised

- Book: 105 slices (native 19 | hip3 86); validated pools: native 88 | hip3 505; book slices absent from pools: 31
  - absent: `hip3_io_equity_c0:feat_ret_vol:1:LONG:h19` (hip3)
  - absent: `hip3_io_equity_c0:feat_atr_ratio:1:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_vol_regime:1:LONG:h22` (hip3)
  - absent: `hip3_io_equity_c0:feat_vol_contraction:1:LONG:h22` (hip3)
  - absent: `hip3_para_equity_c0:feat_realized_vol_20:1:LONG:h18` (hip3)
  - absent: `hip3_io_equity_c0:feat_kc_width:1:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_atr_percent:1:LONG:h24` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_macd_12_26:2:SHORT:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_autocorr:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ema_cross_10_20:2:SHORT:h19` (hip3)
  - ... and 21 more
- Claimed edge (median mean_ret_costadj over 74 book slices present in the validated pools): +0.145% | at 142.14 ZAR mean notional/trade: +0.21 ZAR/trade
- Realised (783 real closes per lane_gate._is_real_close, net of fees): +0.49 ZAR/trade | sd 4.70 | SE 0.17
- Gap: +0.28 ZAR/trade | t = +1.68 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.127% over 19/19 slices (pool 88) ~ +0.18 ZAR | realised 720 closes +0.60 ZAR sd 4.71 SE 0.18 | gap +0.42 t +2.41 | EXCEEDS
- hip3: claimed median +0.170% over 55/86 slices (pool 505) ~ +0.26 ZAR | realised 63 closes -0.82 ZAR sd 4.45 SE 0.56 | gap -1.08 t -1.93 | NOT ESTABLISHED
- Ledger: 915 decision rows; 783 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 720 | wins: 364 | win%: 50.6 | P&L: **+434.17 ZAR** | today: -1.02 | 7d: +1.10 | 30d: -13.72
- By exit: target +516.3, trail_stop +470.5, horizon +106.1, max_bars +2.8, regime_shift -11.9, stop -649.6
- By entry regime (n/pnl): bull 149/+223.8, neutral 311/+187.7, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 84n +31.99; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 63 | wins: 30 | win%: 47.6 | P&L: **-51.71 ZAR** | today: +0.00 | 7d: -8.48 | 30d: -7.21
- By exit: target +45.0, trail_stop +7.8, horizon +5.3, regime_shift +1.8, stop -111.8
- By entry regime (n/pnl): neutral 21/-2.2, bear 17/-17.8, bull 25/-31.7
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 1 open, stop-risk **2.77 ZAR**
  - XRPUSDC SELL ntl=122 risk=2.77 bars=14 stop=0.8228025000000000455 peak=0.80926

- **HIP3**: 3 open, stop-risk **6.40 ZAR** | L2/S1
  - PARA:NET BUY ntl=122 risk=2.14 bars=35 stop=388.293825 peak=396.15
  - PARA:IREN BUY ntl=122 risk=2.14 bars=34 stop=13.3885275 peak=13.695
  - XYZ:PALLADIUM SELL ntl=122 risk=2.13 bars=1 stop=959.512675 peak=943.01

- HIP3 breaker: OK (cum -2.75R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **9.17 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **9.17 / 170.35 ZAR | 6.1% | ok**
- Remaining: 159.9578 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 26, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 26}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 2, "opened": 0, "pair_held": 0, "signals": 2, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **XRPUSDC** 2.7724 ZAR
- positions without bars: 2 | replayed: 2 | invalid: 0

## 6. Monitored books

- Native: 19 | HIP-3: 86
- Native top (by paper P&L):
  - `feat_premium@oi_hi:2:SHORT:h24` edge=0.0009 n=3765 p=0.2218 src=validated_walk_forward unproven=False paper=3n/+24.15
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0013 n=1784 p=0.0071 src=validated_walk_forward unproven=False paper=1n/+1.69
  - `feat_atr_ratio:1:LONG:h20` edge=0.0029 n=10262 p=0.1799 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_21:1:LONG:h20` edge=0.0007 n=9835 p=0.6380 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ema_cross_10_20:1:LONG:h15` edge=0.0005 n=9039 p=0.4098 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_macd_12_26:1:LONG:h12` edge=0.0000 n=9144 p=0.3894 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vol_trend:1:LONG:h15` edge=0.0013 n=8045 p=0.4304 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_bb_squeeze_20:0:LONG:h20` edge=0.0004 n=9339 p=0.2546 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` edge=0.0021 n=1279 p=0.0084 src=validated_walk_forward unproven=False paper=3n/+2.42
  - `hip3_io_equity_c0:feat_range_pos_20:1:LONG:h21` edge=0.0015 n=829 p=0.7815 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_range_expansion:0:LONG:h21` edge=0.0023 n=739 p=0.8074 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h15` edge=0.0037 n=685 p=0.1333 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h15` edge=0.0024 n=1086 p=0.6076 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_of_vol:0:LONG:h22` edge=0.0004 n=1617 p=0.5616 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:2:LONG:h17` edge=0.0002 n=1195 p=0.2936 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:1:LONG:h22` edge=0.0007 n=1031 p=0.3715 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **63/50** | ghost rows: **915/50** | PnL: **-51.71 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-27T00:33:31.197635+00:00 | discovered 2240 | validated 88 | reg-confounded 1182 | hostile-unproven 4
- floors: "" | book: {"rows": 19, "by_status": {"monitored": 19}, "in_validated_pool": 19, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=43 eligible=6 best=57.4b best_fail=direction_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_time_since_low_20:L0S2:h24: mean=+34.0b t_no=2.55 folds=01111 mkt_corr=-0.31 dd=216b legs=13.8/11.5 fail=n_nonoverlap,market_corr
  - feat_ext_vs_ma_50:L0S2:h15: mean=+0.1b t_no=2.35 folds=00011 mkt_corr=+0.13 dd=112b legs=13.7/10.5 fail=n_nonoverlap,folds
  - feat_range_pos_50:L2S0:h24: mean=+22.9b t_no=2.34 folds=11001 mkt_corr=-0.15 dd=316b legs=11.0/11.7 fail=n_nonoverlap,folds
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

- Label: **neutral** | breadth bear=0.2 bull=0.1333 neutral=0.6667 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bull | consecutive_bear: 0 / bull 0
- as_of: 2026-12-27T05:01:20Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 29 | observations: 47 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_hi:2:SHORT:h15` edge=57.4b n=1326 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=50.7b n=1133 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h20` edge=48.9b n=1135 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=45.2b n=2253 breadth=9 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=44.5b n=3403 breadth=13 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=41.9b n=2484 breadth=9 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=44424 validated=44424 passing=79 eligible=666 best=223.0b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-8.94 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-29.76 | frozen=YES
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
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` pnl=+12.02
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
- Tradable slices: native **19/19** | hip3 **86/86**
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

- Latest scan 2026-12-27T05:05:14: errors=1 signals=28 regime_blocked=1854
- this cycle: closed=0 new_signals=28 skipped=2 slot_full=26 slice_full=0 pair_held=0
- Action funnel: regime_blocked=1854 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=0 | slot_full=26 | skipped=2
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 0, "regime_blocked": 1854, "skipped": 2, "slice_full": 0, "slot_full": 26})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=68
- aggregate_risk: ok open=9.1725 cap=170.3489 used=0.0610 remaining=159.9578 replayed=2 no_new_bars=2
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:RIVN"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
