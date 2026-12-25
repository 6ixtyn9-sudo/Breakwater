# Breakwater daily print — 2026-12-25 16:39 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-25T16:35:43) | Mode: **readonly** | VALR equity: **345.34 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2389.34 ZAR** (seed 2000) | lifetime: **+389.34 ZAR** | closed: 778
- All-fills sizing equity: **2440.43 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **+2.35 ZAR**
- 7d: **-18.25 ZAR** | 30d: **-36.29 ZAR**

## 2b. Claimed vs realised

- Book: 153 slices (native 27 | hip3 126); validated pools: native 82 | hip3 425; book slices absent from pools: 60
  - absent: `hip3_xyz_equity_c0:feat_ret_vol:1:LONG:h22` (hip3)
  - absent: `hip3_io_equity_c0:feat_adx_14:0:LONG:h5` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ext_vs_ma_10:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_10:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_3:0:SHORT:h15` (hip3)
  - ... and 50 more
- Claimed edge (median mean_ret_costadj over 93 book slices present in the validated pools): +0.127% | at 142.27 ZAR mean notional/trade: +0.18 ZAR/trade
- Realised (778 real closes per lane_gate._is_real_close, net of fees): +0.50 ZAR/trade | sd 4.71 | SE 0.17
- Gap: +0.32 ZAR/trade | t = +1.89 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.134% over 27/27 slices (pool 82) ~ +0.19 ZAR | realised 717 closes +0.61 ZAR sd 4.71 SE 0.18 | gap +0.43 t +2.42 | EXCEEDS
- hip3: claimed median +0.122% over 66/126 slices (pool 425) ~ +0.19 ZAR | realised 61 closes -0.84 ZAR sd 4.53 SE 0.58 | gap -1.03 t -1.79 | NOT ESTABLISHED
- Ledger: 910 decision rows; 778 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 717 | wins: 364 | win%: 50.8 | P&L: **+440.83 ZAR** | today: +2.35 | 7d: -9.99 | 30d: -29.30
- By exit: target +516.3, trail_stop +470.5, horizon +108.9, max_bars +2.8, regime_shift -11.9, stop -645.6
- By entry regime (n/pnl): bull 147/+229.4, neutral 310/+188.7, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 84n +31.99; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 61 | wins: 30 | win%: 49.2 | P&L: **-51.49 ZAR** | today: +0.00 | 7d: -8.26 | 30d: -6.99
- By exit: target +45.0, trail_stop +7.8, horizon +5.6, regime_shift +1.8, stop -111.8
- By entry regime (n/pnl): neutral 21/-2.2, bear 16/-17.6, bull 24/-31.6
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 2 open, stop-risk **9.43 ZAR**
  - VVVUSDC BUY ntl=122 risk=5.78 bars=7 stop=31.297999999999997925 peak=33.05
  - TAOUSDC SELL ntl=122 risk=3.65 bars=2 stop=174.61249999999999760 peak=170.02

- **HIP3**: 3 open, stop-risk **6.41 ZAR** | L3/S0
  - PARA:MELI BUY ntl=122 risk=2.14 bars=0 stop=1503.42150 peak=1530.2
  - PARA:LRCX BUY ntl=122 risk=2.14 bars=0 stop=174.993075 peak=178.11
  - PARA:NET BUY ntl=122 risk=2.14 bars=0 stop=388.293825 peak=395.21

- HIP3 breaker: OK (cum -2.65R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **15.84 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **15.84 / 170.83 ZAR | 10.2% | ok**
- Remaining: 153.4653 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 1042, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 1042}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 3, "opened": 0, "pair_held": 1, "signals": 59, "sizing_invalid": 0, "skipped": 55, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **VVVUSDC** 5.7826 ZAR
- positions without bars: 3 | replayed: 2 | invalid: 0

## 6. Monitored books

- Native: 27 | HIP-3: 126
- Native top (by paper P&L):
  - `feat_premium@oi_hi:2:SHORT:h24` edge=0.0011 n=3795 p=0.2955 src=validated_walk_forward unproven=False paper=3n/+24.15
  - `feat_premium:2:SHORT:h24` edge=0.0013 n=11581 p=0.1215 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0004 n=9391 p=0.3747 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_realized_vol_20:2:SHORT:h12` edge=0.0019 n=8997 p=0.1760 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_divergence:0:SHORT:h12` edge=0.0013 n=10622 p=0.2702 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_close_pos_ma:0:SHORT:h15` edge=0.0038 n=11316 p=0.7270 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_squeeze:1:LONG:h15` edge=0.0015 n=11706 p=0.0594 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_zscore_20:1:SHORT:h12` edge=0.0001 n=9770 p=0.3995 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_realized_vol_20:1:LONG:h24` edge=0.0034 n=591 p=0.5449 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_atr_ratio:1:LONG:h24` edge=0.0081 n=511 p=0.5174 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_kc_width:1:LONG:h24` edge=0.0031 n=581 p=0.4475 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_atr_percent:1:LONG:h24` edge=0.0034 n=588 p=0.2260 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_realized_vol_20:1:LONG:h14` edge=0.0010 n=531 p=0.0246 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_atr_ratio:1:LONG:h24` edge=0.0043 n=491 p=0.6116 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_gap_fill_ratio:2:LONG:h16` edge=0.0009 n=389 p=0.9436 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_squeeze:2:SHORT:h16` edge=0.0033 n=6716 p=0.3903 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **61/50** | ghost rows: **840/50** | PnL: **-51.49 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-25T12:33:11.776133+00:00 | discovered 2248 | validated 82 | reg-confounded 1526 | hostile-unproven 8
- floors: "" | book: {"rows": 27, "by_status": {"monitored": 27}, "in_validated_pool": 27, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=53 eligible=10 best=89.0b best_fail=direction_ok,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=2 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_intraday_mom:L0S2:h15: mean=+1.2b t_no=2.68 folds=11011 mkt_corr=+0.03 dd=457b legs=11.7/12.6 QUALIFIES
  - feat_realized_vol_20:L0S2:h12: mean=+43.4b t_no=2.64 folds=11110 mkt_corr=-0.13 dd=249b legs=17.6/7.5 QUALIFIES
  - feat_time_since_high_20:L2S0:h20: mean=-0.1b t_no=5.71 folds=00000 mkt_corr=+0.16 dd=0b legs=3.4/5.1 fail=n_nonoverlap,mean<=0,folds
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

- Label: **bull** | breadth bear=0.0667 bull=0.6 neutral=0.3333 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 50
- as_of: 2026-12-25T16:35:44Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 79 | observations: 461 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=89.0b n=334 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h12` edge=73.3b n=337 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h15` edge=73.1b n=336 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=73.1b n=335 breadth=3 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=54.4b n=2180 breadth=9 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=48.0b n=3329 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29856 validated=29856 passing=113 eligible=301 best=179.1b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-9.99 | frozen=YES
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
- Tradable slices: native **27/27** | hip3 **126/126**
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

- Latest scan 2026-12-25T16:08:41: errors=1 signals=1101 regime_blocked=266
- this cycle: closed=0 new_signals=1101 skipped=58 slot_full=1042 slice_full=0 pair_held=1
- Action funnel: regime_blocked=266 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=1 | cluster_cap=0 | family_vetoed=14 | slot_full=1042 | skipped=58
- **NO ACTION:** dominant blocker = `slot_full` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 14, "lane_gate_blocked": 0, "pair_held": 1, "regime_blocked": 266, "skipped": 58, "slice_full": 0, "slot_full": 1042})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=68
- aggregate_risk: ok open=15.8395 cap=170.8300 used=0.1016 remaining=153.4653 replayed=2 no_new_bars=3
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:PALLADIUM"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
