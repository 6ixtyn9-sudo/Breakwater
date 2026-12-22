# Breakwater daily print — 2026-12-22 04:40 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-22T04:35:41) | Mode: **readonly** | VALR equity: **343.92 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2394.60 ZAR** (seed 2000) | lifetime: **+394.60 ZAR** | closed: 766
- All-fills sizing equity: **2445.69 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-2.56 ZAR** | 30d: **-69.95 ZAR**

## 2b. Claimed vs realised

- Book: 228 slices (native 39 | hip3 189); validated pools: native 121 | hip3 1325; book slices absent from pools: 45
  - absent: `hip3_io_equity_c0:feat_range_pos_50:2:LONG:h13` (hip3)
  - absent: `hip3_io_equity_c0:feat_range_pos_20:2:LONG:h24` (hip3)
  - absent: `hip3_para_equity_c0:feat_vwap_dist:1:LONG:h18` (hip3)
  - absent: `hip3_para_equity_c0:feat_ret_autocorr:0:LONG:h16` (hip3)
  - absent: `hip3_para_equity_c0:feat_vol_breakout:2:LONG:h24` (hip3)
  - absent: `hip3_para_equity_c0:feat_stoch_k_14:1:LONG:h23` (hip3)
  - absent: `hip3_para_equity_c0:feat_williams_r_14:1:LONG:h23` (hip3)
  - absent: `hip3_para_equity_c0:feat_ret_vol:2:LONG:h24` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_time_since_high_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vwap_lower_dist:0:SHORT:h15` (hip3)
  - ... and 35 more
- Claimed edge (median mean_ret_costadj over 183 book slices present in the validated pools): +0.207% | at 142.43 ZAR mean notional/trade: +0.30 ZAR/trade
- Realised (766 real closes per lane_gate._is_real_close, net of fees): +0.52 ZAR/trade | sd 4.72 | SE 0.17
- Gap: +0.22 ZAR/trade | t = +1.29 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.207% over 39/39 slices (pool 121) ~ +0.29 ZAR | realised 708 closes +0.62 ZAR sd 4.72 SE 0.18 | gap +0.33 t +1.83 | NOT ESTABLISHED
- hip3: claimed median +0.209% over 144/189 slices (pool 1325) ~ +0.33 ZAR | realised 58 closes -0.75 ZAR sd 4.58 SE 0.60 | gap -1.08 t -1.79 | NOT ESTABLISHED
- Ledger: 898 decision rows; 766 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 708 | wins: 360 | win%: 50.8 | P&L: **+437.82 ZAR** | today: +0.00 | 7d: -6.28 | 30d: -71.22
- By exit: target +516.3, trail_stop +457.0, horizon +109.2, max_bars +2.8, regime_shift -11.9, stop -635.5
- By entry regime (n/pnl): bull 143/+221.6, neutral 305/+193.5, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 90n +40.05; XRPUSDC 82n +29.01; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 25n -16.73; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 58 | wins: 29 | win%: 50.0 | P&L: **-43.23 ZAR** | today: +0.00 | 7d: +3.73 | 30d: +1.28
- By exit: target +45.0, trail_stop +7.8, horizon +4.9, regime_shift +1.8, stop -102.9
- By entry regime (n/pnl): neutral 19/+3.6, bear 16/-17.6, bull 23/-29.1
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **6.99 ZAR**
  - BTCUSDC SELL ntl=122 risk=3.62 bars=12 stop=46508.249999999999960 peak=45875.0
  - DOGEUSDC SELL ntl=122 risk=3.37 bars=13 stop=0.04914349999999999505 peak=0.048178
  - TAOUSDC SELL ntl=122 risk=0.00 bars=38 stop=169.499999999999984550 peak=176.01
  - XRPUSDC SELL ntl=122 risk=0.00 bars=33 stop=0.76598250000000001850 peak=0.79017

- **HIP3**: 3 open, stop-risk **13.76 ZAR** | L3/S0
  - IO:IONQ BUY ntl=122 risk=6.11 bars=13 stop=34.79125000000000010 peak=36.808
  - IO:GPRO BUY ntl=122 risk=5.44 bars=13 stop=0.4621674999999999945 peak=0.49278
  - PARA:AVGO BUY ntl=122 risk=2.21 bars=10 stop=386.5224999999999710 peak=399.04

- HIP3 breaker: OK (cum -0.59R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **20.75 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **20.75 / 171.20 ZAR | 13.4% | ok**
- Remaining: 148.3091 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 115, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 115}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 1, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 1}}
- Highest-risk: **IO:IONQ** 6.1142 ZAR
- positions without bars: 1 | replayed: 6 | invalid: 0

## 6. Monitored books

- Native: 39 | HIP-3: 189
- Native top (by paper P&L):
  - `feat_ret_5:0:SHORT:h20` edge=0.0024 n=9306 p=0.5458 src=validated_walk_forward unproven=False paper=1n/+5.01
  - `feat_close_position:0:SHORT:h24` edge=0.0008 n=10568 p=0.9780 src=validated_walk_forward unproven=False paper=1n/+2.70
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0026 n=1739 p=0.2368 src=validated_walk_forward unproven=False paper=1n/+1.69
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0000 n=10481 p=0.3247 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_buy_vol_ratio:0:SHORT:h24` edge=0.0008 n=10568 p=0.9780 src=validated_walk_forward unproven=False paper=4n/+1.10
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0070 n=2854 p=0.0032 src=validated_walk_forward unproven=False paper=3n/+0.96
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0028 n=8902 p=0.0761 src=validated_walk_forward unproven=False paper=1n/+0.46
  - `feat_williams_r_14:2:SHORT:h12` edge=0.0026 n=9421 p=0.9443 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_adx_14:0:LONG:h5` edge=0.0023 n=427 p=0.2934 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_cci_20:2:LONG:h21` edge=0.0065 n=577 p=0.0161 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_range_pos_20:1:LONG:h19` edge=0.0048 n=500 p=0.3989 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_macd_12_26:0:SHORT:h14` edge=0.0001 n=398 p=0.8780 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_io_equity_c0:feat_vwap_lower_dist:2:LONG:h21` edge=0.0064 n=603 p=0.0290 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_trend_strength_20:0:LONG:h19` edge=0.0018 n=434 p=0.7487 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_ext_vs_ma_20:2:LONG:h23` edge=0.0075 n=582 p=0.0939 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_ret_10:2:LONG:h22` edge=0.0063 n=537 p=0.1892 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **58/50** | ghost rows: **820/50** | PnL: **-43.23 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-22T00:33:18.556437+00:00 | discovered 2240 | validated 121 | reg-confounded 1429 | hostile-unproven 6
- floors: "" | book: {"rows": 39, "by_status": {"monitored": 39}, "in_validated_pool": 39, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=117 eligible=17 best=152.0b best_fail=breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_atr_norm_ext:L0S2:h15: mean=-0.5b t_no=2.68 folds=11011 mkt_corr=-0.19 dd=362b legs=12.4/10.1 fail=n_nonoverlap,mean<=0
  - feat_donchian_break:L2S0:h20: mean=+24.6b t_no=2.53 folds=00101 mkt_corr=+0.10 dd=210b legs=10.9/12.6 fail=n_nonoverlap,folds
  - feat_trend_neutral:L0S2:h20: mean=+7.1b t_no=2.40 folds=00101 mkt_corr=-0.26 dd=171b legs=23.1/13.4 fail=folds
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

- Label: **neutral** | breadth bear=0.1765 bull=0.0 neutral=0.8235 | symbols=17
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bull | consecutive_bear: 0 / bull 0
- as_of: 2026-12-22T04:35:41Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 120 | observations: 488 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=152.0b n=260 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=148.5b n=263 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_gap_fill_ratio:2:SHORT:h15` edge=112.8b n=264 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=87.5b n=1605 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_gap_fill_ratio:2:SHORT:h12` edge=84.7b n=265 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=84.0b n=2673 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29832 validated=29832 passing=480 eligible=483 best=171.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-41.86 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-37.59 | frozen=YES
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
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` pnl=+0.96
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
- Tradable slices: native **39/39** | hip3 **189/189**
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

- Latest scan 2026-12-22T04:04:17: errors=1 signals=116 regime_blocked=1649
- this cycle: closed=0 new_signals=116 skipped=0 slot_full=116 slice_full=0 pair_held=0
- Action funnel: regime_blocked=1649 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=0 | slot_full=116 | skipped=0
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 0, "regime_blocked": 1649, "skipped": 0, "slice_full": 0, "slot_full": 116})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=68
- aggregate_risk: ok open=20.7525 cap=171.1982 used=0.1337 remaining=148.3091 replayed=6 no_new_bars=1
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:XBI"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
