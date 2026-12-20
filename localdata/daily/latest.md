# Breakwater daily print — 2026-12-20 00:04 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — NATIVE

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-19T23:35:43) | Mode: **readonly** | VALR equity: **360.72 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2387.42 ZAR** (seed 2000) | lifetime: **+387.42 ZAR** | closed: 761
- All-fills sizing equity: **2438.51 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-35.85 ZAR** | 30d: **+3.13 ZAR**

## 2b. Claimed vs realised

- Book: 119 slices (native 26 | hip3 93); validated pools: native 88 | hip3 543; book slices absent from pools: 26
  - absent: `hip3_xyz_equity_c0:feat_vol_roc_20:0:LONG:h23` (hip3)
  - absent: `hip3_io_equity_c0:feat_trend_strength_20:2:SHORT:h12` (hip3)
  - absent: `hip3_para_equity_c0:feat_trend_neutral:2:LONG:h14` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_gap:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_donchian_width_20:2:SHORT:h19` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_para_equity_c0:feat_trend_strength_20:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:0:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_1:1:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_break:2:SHORT:h22` (hip3)
  - ... and 16 more
- Claimed edge (median mean_ret_costadj over 93 book slices present in the validated pools): +0.108% | at 142.58 ZAR mean notional/trade: +0.15 ZAR/trade
- Realised (761 real closes per lane_gate._is_real_close, net of fees): +0.51 ZAR/trade | sd 4.73 | SE 0.17
- Gap: +0.35 ZAR/trade | t = +2.07 (one-sample t of realised mean vs the claimed constant) | verdict: EXCEEDS
- native: claimed median +0.149% over 26/26 slices (pool 88) ~ +0.21 ZAR | realised 703 closes +0.61 ZAR sd 4.73 SE 0.18 | gap +0.40 t +2.26 | EXCEEDS
- hip3: claimed median +0.107% over 67/93 slices (pool 543) ~ +0.17 ZAR | realised 58 closes -0.75 ZAR sd 4.58 SE 0.60 | gap -0.91 t -1.52 | NOT ESTABLISHED
- Ledger: 893 decision rows; 761 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 703 | wins: 356 | win%: 50.6 | P&L: **+430.65 ZAR** | today: +0.00 | 7d: -37.13 | 30d: +1.86
- By exit: target +516.3, trail_stop +456.6, horizon +99.0, max_bars +2.8, regime_shift -11.9, stop -632.1
- By entry regime (n/pnl): bull 139/+216.1, neutral 304/+191.8, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 89n +38.36; XRPUSDC 81n +26.59; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 24n -17.15; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 58 | wins: 29 | win%: 50.0 | P&L: **-43.23 ZAR** | today: +0.00 | 7d: +1.28 | 30d: +1.28
- By exit: target +45.0, trail_stop +7.8, horizon +4.9, regime_shift +1.8, stop -102.9
- By entry regime (n/pnl): neutral 19/+3.6, bear 16/-17.6, bull 23/-29.1
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 3 open, stop-risk **9.88 ZAR**
  - XRPUSDC SELL ntl=122 risk=3.87 bars=12 stop=0.8244849999999999790 peak=0.80015
  - AAVEUSDC SELL ntl=122 risk=3.19 bars=6 stop=97.34349999999999560 peak=96.762
  - BTCUSDC SELL ntl=122 risk=2.82 bars=5 stop=47926.000000000000095 peak=47306.0

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: OK (cum -0.59R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **9.88 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **9.88 / 170.70 ZAR | 6.3% | ok**
- Remaining: 159.9032 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 107, "sizing_invalid": 0, "skipped": 107, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 1, "signals": 49, "sizing_invalid": 0, "skipped": 1, "slice_full": 0, "slot_full": 47}}
- Highest-risk: **XRPUSDC** 3.8747 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 26 | HIP-3: 93
- Native top (by paper P&L):
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0029 n=8918 p=0.0015 src=validated_walk_forward unproven=False paper=1n/+0.46
  - `feat_ret_10:0:SHORT:h15` edge=0.0005 n=9039 p=0.9684 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_adx_14:1:SHORT:h15` edge=0.0008 n=9983 p=0.4878 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_time_since_high_20:1:SHORT:h15` edge=0.0004 n=18028 p=0.5186 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ret_5:0:SHORT:h15` edge=0.0006 n=9338 p=0.5566 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_price_roc_5:0:SHORT:h15` edge=0.0006 n=9338 p=0.5566 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0035 n=1623 p=0.0834 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_book_imb_5:2:SHORT:h20` edge=0.0006 n=9863 p=0.3420 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` edge=0.0043 n=7007 p=0.2438 src=validated_walk_forward unproven=False paper=3n/+2.96
  - `hip3_io_equity_c0:feat_range_pos_50:0:SHORT:h4` edge=0.0053 n=610 p=0.9671 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `hip3_para_equity_c0:feat_range_pos_50:1:LONG:h14` edge=0.0112 n=166 p=0.0003 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0032 n=1416 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h15` edge=0.0026 n=1211 p=0.7023 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h15` edge=0.0020 n=1264 p=0.3338 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0019 n=1321 p=0.0213 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_keltner_pos:1:SHORT:h15` edge=0.0017 n=1233 p=0.2823 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **58/50** | ghost rows: **820/50** | PnL: **-43.23 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-19T12:32:34.889057+00:00 | discovered 2248 | validated 88 | reg-confounded 1615 | hostile-unproven 17
- floors: "" | book: {"rows": 29, "by_status": {"monitored": 26, "decayed": 2, "cooldown": 1}, "in_validated_pool": 29, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=87 eligible=30 best=116.5b best_fail=temporal_pass,direction_ok,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=568 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_vol_regime:L0S2:h15: mean=+32.7b t_no=2.59 folds=01111 mkt_corr=-0.09 dd=279b legs=11.3/10.1 fail=n_nonoverlap
  - feat_vol_contraction:L0S2:h15: mean=+32.7b t_no=2.59 folds=01111 mkt_corr=-0.09 dd=279b legs=11.3/10.1 fail=n_nonoverlap
  - feat_realized_vol_20:L0S2:h20: mean=+37.6b t_no=2.46 folds=11101 mkt_corr=-0.17 dd=188b legs=14.2/8.8 fail=n_nonoverlap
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

- Label: **bull** | breadth bear=0.0 bull=0.8 neutral=0.2 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 32
- as_of: 2026-12-20T00:01:23Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 122 | observations: 420 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_time_since_high_20:2:SHORT:h24` edge=116.5b n=187 breadth=2 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=86.7b n=1087 breadth=6 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_time_since_high_20:2:SHORT:h20` edge=74.8b n=187 breadth=2 validated=False prov=False armable=False (too_few_rows)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=73.6b n=2771 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=73.0b n=2436 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=70.6b n=2522 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=34754 validated=34754 passing=497 eligible=1102 best=213.9b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-49.56 | frozen=YES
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
- Tradable slices: native **26/26** | hip3 **93/93**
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

- Latest scan 2026-12-20T00:04:19: errors=1 signals=156 regime_blocked=684
- this cycle: closed=0 new_signals=156 skipped=108 slot_full=47 slice_full=0 pair_held=1
- Action funnel: regime_blocked=684 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=1 | cluster_cap=0 | family_vetoed=107 | slot_full=47 | skipped=108
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 107, "lane_gate_blocked": 0, "pair_held": 1, "regime_blocked": 684, "skipped": 108, "slice_full": 0, "slot_full": 47})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=38 blocks=68
- aggregate_risk: ok open=9.8776 cap=170.6958 used=0.0632 remaining=159.9032 replayed=3 no_new_bars=0
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:KSTR"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
