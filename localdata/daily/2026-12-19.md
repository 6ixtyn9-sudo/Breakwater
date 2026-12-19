# Breakwater daily print — 2026-12-19 00:27 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — NATIVE

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-18T23:35:35) | Mode: **readonly** | VALR equity: **344.33 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2399.89 ZAR** (seed 2000) | lifetime: **+399.89 ZAR** | closed: 758
- All-fills sizing equity: **2450.98 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-37.39 ZAR** | 30d: **+15.79 ZAR**

## 2b. Claimed vs realised

- Book: 156 slices (native 23 | hip3 133); validated pools: native 79 | hip3 1028; book slices absent from pools: 16
  - absent: `hip3_para_equity_c0:feat_keltner_pos:1:LONG:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_time_since_low_20:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_norm_ext:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_hl_range:0:LONG:h14` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_realized_vol_20:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_donchian_break:1:LONG:h6` (hip3)
  - absent: `hip3_para_equity_c0:feat_atr_norm_ext:1:LONG:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_break:1:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_21:2:SHORT:h23` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_time_since_low_20:0:SHORT:h22` (hip3)
  - ... and 6 more
- Claimed edge (median mean_ret_costadj over 140 book slices present in the validated pools): +0.182% | at 142.67 ZAR mean notional/trade: +0.26 ZAR/trade
- Realised (758 real closes per lane_gate._is_real_close, net of fees): +0.53 ZAR/trade | sd 4.73 | SE 0.17
- Gap: +0.27 ZAR/trade | t = +1.56 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.231% over 23/23 slices (pool 79) ~ +0.33 ZAR | realised 700 closes +0.63 ZAR sd 4.73 SE 0.18 | gap +0.31 t +1.71 | NOT ESTABLISHED
- hip3: claimed median +0.160% over 117/133 slices (pool 1028) ~ +0.25 ZAR | realised 58 closes -0.75 ZAR sd 4.58 SE 0.60 | gap -1.00 t -1.66 | NOT ESTABLISHED
- Ledger: 890 decision rows; 758 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 700 | wins: 356 | win%: 50.9 | P&L: **+443.12 ZAR** | today: +0.00 | 7d: -38.67 | 30d: +14.51
- By exit: target +516.3, trail_stop +456.6, horizon +100.9, max_bars +2.8, regime_shift -11.9, stop -621.5
- By entry regime (n/pnl): bull 138/+218.1, neutral 303/+197.4, bear 259/+27.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 88n +43.32; XRPUSDC 81n +26.59; ETHUSDC 94n +25.43
- Worst pairs: ZECUSDC 21n -31.24; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36; UNIUSDC 17n -13.14

### HIP3

- Closed: 58 | wins: 29 | win%: 50.0 | P&L: **-43.23 ZAR** | today: +0.00 | 7d: +1.28 | 30d: +1.28
- By exit: target +45.0, trail_stop +7.8, horizon +4.9, regime_shift +1.8, stop -102.9
- By entry regime (n/pnl): neutral 19/+3.6, bear 16/-17.6, bull 23/-29.1
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 3 open, stop-risk **16.05 ZAR**
  - ETHUSDC SELL ntl=113 risk=6.13 bars=1 stop=1602.1000000000000430 peak=1520.9
  - DOGEUSDC SELL ntl=123 risk=5.26 bars=2 stop=0.04961649999999999960 peak=0.048261
  - BTCUSDC SELL ntl=123 risk=4.66 bars=15 stop=46379.250000000000040 peak=46200.0

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: OK (cum -0.59R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **16.05 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **16.05 / 171.57 ZAR | 9.9% | ok**
- Remaining: 154.6197 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 2, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 94, "sizing_invalid": 0, "skipped": 92, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 2, "signals": 51, "sizing_invalid": 0, "skipped": 3, "slice_full": 0, "slot_full": 46}}
- Highest-risk: **ETHUSDC** 6.1275 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 23 | HIP-3: 133
- Native top (by paper P&L):
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0023 n=9366 p=0.0655 src=validated_walk_forward unproven=False paper=1n/+0.46
  - `feat_atr_ratio:2:SHORT:h15` edge=0.0048 n=9422 p=0.2328 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vol_roc_20:2:SHORT:h20` edge=0.0008 n=9200 p=0.4389 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_time_since_high_20:1:SHORT:h15` edge=0.0017 n=17218 p=0.2512 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_trend_strength_20:1:SHORT:h24` edge=0.0021 n=9120 p=0.8336 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium:1:SHORT:h20` edge=0.0019 n=9246 p=0.7095 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_ret_div@oi_hi:0:SHORT:h20` edge=0.0042 n=2720 p=0.5350 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_chg_24@oi_hi:0:SHORT:h20` edge=0.0021 n=2254 p=0.2811 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h18` edge=0.0150 n=187 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_bb_width_20:2:SHORT:h13` edge=0.0085 n=232 p=0.0000 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_io_equity_c0:feat_donchian_width_20:2:SHORT:h19` edge=0.0082 n=239 p=0.0000 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_io_equity_c0:feat_bb_squeeze_20:2:SHORT:h17` edge=0.0089 n=226 p=0.0000 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_io_equity_c0:feat_trend_strength_20:2:SHORT:h19` edge=0.0075 n=295 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_trend_neutral:2:LONG:h14` edge=0.0031 n=514 p=0.2577 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_atr_norm_ext:1:LONG:h15` edge=0.0033 n=504 p=0.6924 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_ext_strength:1:LONG:h15` edge=0.0025 n=474 p=0.4981 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **58/50** | ghost rows: **820/50** | PnL: **-43.23 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-18T12:33:11.048927+00:00 | discovered 2248 | validated 95 | reg-confounded 1699 | hostile-unproven 21
- floors: "" | book: {"rows": 37, "by_status": {"monitored": 34, "decayed": 2, "cooldown": 1}, "in_validated_pool": 37, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=95 eligible=79 best=150.9b best_fail=temporal_pass,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=5 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_squeeze:L0S2:h15: mean=+17.6b t_no=2.77 folds=11111 mkt_corr=-0.27 dd=285b legs=13.2/8.6 QUALIFIES
  - feat_vol_regime:L0S2:h12: mean=+42.3b t_no=2.37 folds=01111 mkt_corr=-0.28 dd=292b legs=11.1/10.6 QUALIFIES
  - feat_vol_contraction:L0S2:h12: mean=+42.3b t_no=2.37 folds=01111 mkt_corr=-0.28 dd=292b legs=11.1/10.6 QUALIFIES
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

- Label: **bull** | breadth bear=0.0 bull=0.5714 neutral=0.4286 | symbols=14
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 8
- as_of: 2026-12-19T00:01:19Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 285 | observations: 833 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=150.9b n=116 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=145.1b n=117 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_gap_fill_ratio:2:SHORT:h12` edge=134.2b n=118 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_gap_fill_ratio:2:SHORT:h15` edge=125.0b n=117 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=103.3b n=2230 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=97.3b n=1209 breadth=8 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29832 validated=29832 passing=580 eligible=1803 best=264.1b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-31.85 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-37.59 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 38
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
- Tradable slices: native **23/23** | hip3 **132/133**
- **COMA LANES: native** — frozen with no tradable slice on an earned green record; auditions may still open.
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

- Latest scan 2026-12-19T00:05:16: errors=2 signals=145 regime_blocked=1346
- this cycle: closed=0 new_signals=145 skipped=97 slot_full=46 slice_full=0 pair_held=2
- Action funnel: regime_blocked=1346 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=2 | cluster_cap=0 | family_vetoed=92 | slot_full=46 | skipped=97
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 92, "lane_gate_blocked": 1, "pair_held": 2, "regime_blocked": 1346, "skipped": 97, "slice_full": 0, "slot_full": 46})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=38 blocks=68
- aggregate_risk: ok open=16.0508 cap=171.5687 used=0.0988 remaining=154.6197 replayed=3 no_new_bars=0
- pair_errors: [{"error": "HTTPError: 500 Server Error: Internal Server Error for url: https://api.hyperliquid.xyz/info", "pair": "KFLOKIUSDC"}, {"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:NCLD"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
