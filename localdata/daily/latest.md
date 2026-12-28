# Breakwater daily print — 2026-12-28 00:40 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-28T00:35:40) | Mode: **readonly** | VALR equity: **339.45 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2382.37 ZAR** (seed 2000) | lifetime: **+382.37 ZAR** | closed: 785
- All-fills sizing equity: **2433.46 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-6.12 ZAR** | 30d: **-11.21 ZAR**

## 2b. Claimed vs realised

- Book: 108 slices (native 15 | hip3 93); validated pools: native 58 | hip3 602; book slices absent from pools: 34
  - absent: `hip3_io_equity_c0:feat_range_pos_20:1:LONG:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_of_vol:0:LONG:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:2:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_ratio:1:LONG:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:1:LONG:h18` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_vwap_dist:1:LONG:h24` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_rsi_21:1:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_vol_of_vol:2:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_close_pos_ma:1:LONG:h24` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_keltner_pos:1:LONG:h24` (hip3)
  - ... and 24 more
- Claimed edge (median mean_ret_costadj over 74 book slices present in the validated pools): +0.179% | at 142.09 ZAR mean notional/trade: +0.25 ZAR/trade
- Realised (785 real closes per lane_gate._is_real_close, net of fees): +0.49 ZAR/trade | sd 4.69 | SE 0.17
- Gap: +0.23 ZAR/trade | t = +1.39 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.201% over 15/15 slices (pool 58) ~ +0.28 ZAR | realised 721 closes +0.60 ZAR sd 4.70 SE 0.18 | gap +0.32 t +1.82 | NOT ESTABLISHED
- hip3: claimed median +0.174% over 59/93 slices (pool 602) ~ +0.27 ZAR | realised 64 closes -0.81 ZAR sd 4.42 SE 0.55 | gap -1.08 t -1.96 | NOT ESTABLISHED
- Ledger: 917 decision rows; 785 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 721 | wins: 365 | win%: 50.6 | P&L: **+434.35 ZAR** | today: +0.00 | 7d: +2.63 | 30d: -3.74
- By exit: target +516.3, trail_stop +470.5, horizon +106.3, max_bars +2.8, regime_shift -11.9, stop -649.6
- By entry regime (n/pnl): bull 149/+223.8, neutral 312/+187.9, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 85n +32.17; SOLUSDC 87n +24.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 64 | wins: 30 | win%: 46.9 | P&L: **-51.98 ZAR** | today: +0.00 | 7d: -8.75 | 30d: -7.47
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -111.8
- By entry regime (n/pnl): neutral 21/-2.2, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 3 open, stop-risk **9.60 ZAR**
  - XMRUSDC SELL ntl=122 risk=4.20 bars=4 stop=416.87249999999999405 peak=405.41
  - XRPUSDC SELL ntl=122 risk=2.84 bars=8 stop=0.8227550000000000130 peak=0.8092
  - SOLUSDC BUY ntl=122 risk=2.56 bars=13 stop=59.018250000000004075 peak=61.313

- **HIP3**: 2 open, stop-risk **2.14 ZAR** | L2/S0
  - PARA:NET BUY ntl=122 risk=2.14 bars=57 stop=388.293825 peak=396.45
  - PARA:IREN BUY ntl=122 risk=0.00 bars=53 stop=13.63652750 peak=13.875

- HIP3 breaker: OK (cum -2.88R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **11.74 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **11.74 / 170.34 ZAR | 7.8% | ok**
- Remaining: 157.0829 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 2, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 46, "sizing_invalid": 0, "skipped": 44, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 28, "sizing_invalid": 0, "skipped": 4, "slice_full": 0, "slot_full": 24}}
- Highest-risk: **XMRUSDC** 4.2009 ZAR
- positions without bars: 0 | replayed: 6 | invalid: 0

## 6. Monitored books

- Native: 15 | HIP-3: 93
- Native top (by paper P&L):
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0043 n=3252 p=0.0187 src=validated_walk_forward unproven=False paper=6n/+12.02
  - `feat_funding_rate:2:SHORT:h24` edge=0.0034 n=4636 p=0.0231 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_close_pos_ma:0:SHORT:h20` edge=0.0013 n=10107 p=0.8293 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_atr_ratio:1:LONG:h20` edge=0.0013 n=10390 p=0.2580 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24:2:SHORT:h15` edge=0.0005 n=10460 p=0.1114 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_rate@oi_hi:0:LONG:h24` edge=0.0007 n=5799 p=0.7721 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium@oi_mid:2:SHORT:h24` edge=0.0018 n=3922 p=0.0271 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24@oi_lo:0:LONG:h12` edge=0.0030 n=3385 p=0.3722 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_range_expansion:0:LONG:h21` edge=0.0034 n=724 p=0.7446 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_realized_vol_20:1:LONG:h23` edge=0.0034 n=897 p=0.9990 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_atr_percent:1:LONG:h12` edge=0.0027 n=555 p=0.4294 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_realized_vol_20:1:LONG:h5` edge=0.0013 n=495 p=0.3791 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_kc_width:1:LONG:h12` edge=0.0022 n=546 p=0.4621 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_vol_regime:1:LONG:h14` edge=0.0017 n=442 p=0.5350 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_vol_contraction:1:LONG:h14` edge=0.0017 n=442 p=0.5350 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h10` edge=0.0030 n=786 p=0.1240 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **64/50** | ghost rows: **985/50** | PnL: **-51.98 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-28T00:33:18.884228+00:00 | discovered 2240 | validated 58 | reg-confounded 1189 | hostile-unproven 12
- floors: "" | book: {"rows": 15, "by_status": {"monitored": 15}, "in_validated_pool": 15, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=38 eligible=5 best=53.6b best_fail=temporal_pass,regime_confounded
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_ret_sign_streak:L0S2:h24: mean=-3.4b t_no=2.99 folds=11010 mkt_corr=-0.00 dd=118b legs=17.4/11.4 fail=n_nonoverlap,mean<=0,folds
  - feat_time_since_high_20:L2S0:h20: mean=-5.4b t_no=2.69 folds=00000 mkt_corr=-0.03 dd=33b legs=3.8/5.8 fail=n_nonoverlap,mean<=0,folds
  - feat_cci_20:L0S2:h15: mean=+7.1b t_no=2.36 folds=00110 mkt_corr=-0.17 dd=416b legs=12.2/9.9 fail=n_nonoverlap,folds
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

- Label: **neutral** | breadth bear=0.1333 bull=0.2 neutral=0.6667 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bull | consecutive_bear: 0 / bull 0
- as_of: 2026-12-28T00:35:40Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 14 | observations: 24 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=53.6b n=957 breadth=7 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h20` edge=49.6b n=958 breadth=7 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=49.3b n=3236 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=42.7b n=3252 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=40.1b n=1723 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h15` edge=37.3b n=958 breadth=7 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=39816 validated=39816 passing=210 eligible=437 best=252.9b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-3.80 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-18.83 | frozen=YES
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
- Tradable slices: native **15/15** | hip3 **93/93**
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

- Latest scan 2026-12-28T00:04:18: errors=0 signals=74 regime_blocked=1547
- this cycle: closed=0 new_signals=74 skipped=50 slot_full=24 slice_full=0 pair_held=0
- Action funnel: regime_blocked=1547 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=44 | slot_full=24 | skipped=50
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 44, "lane_gate_blocked": 0, "pair_held": 0, "regime_blocked": 1547, "skipped": 50, "slice_full": 0, "slot_full": 24})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=68
- aggregate_risk: ok open=11.7369 cap=170.3424 used=0.0778 remaining=157.0829 replayed=6 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
