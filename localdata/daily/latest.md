# Breakwater daily print — 2026-12-14 10:39 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-14T10:35:36) | Mode: **readonly** | VALR equity: **317.12 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2412.48 ZAR** (seed 2000) | lifetime: **+412.48 ZAR** | closed: 713
- All-fills sizing equity: **2463.57 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 3 closed, **-2.38 ZAR**
- 7d: **-29.65 ZAR** | 30d: **+42.57 ZAR**

## 2b. Claimed vs realised

- Book: 164 slices (native 35 | hip3 129); validated pools: native 146 | hip3 690; book slices absent from pools: 43
  - absent: `hip3_io_equity_c0:feat_trend_strength_20:2:SHORT:h12` (hip3)
  - absent: `hip3_io_equity_c0:feat_bb_squeeze_20:2:SHORT:h11` (hip3)
  - absent: `hip3_io_equity_c0:feat_cci_20:2:SHORT:h15` (hip3)
  - absent: `hip3_io_equity_c0:feat_bb_width_20:0:LONG:h18` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h15` (hip3)
  - absent: `hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h8` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_vol_breakout_strength:1:SHORT:h17` (hip3)
  - absent: `hip3_mkts_provisional_equity_c0:feat_trend_neutral:2:LONG:h21` (hip3)
  - absent: `hip3_io_equity_c0:feat_hl_range:1:SHORT:h23` (hip3)
  - ... and 33 more
- Claimed edge (median mean_ret_costadj over 121 book slices present in the validated pools): +0.439% | at 142.74 ZAR mean notional/trade: +0.63 ZAR/trade
- Realised (713 real closes per lane_gate._is_real_close, net of fees): +0.58 ZAR/trade | sd 4.71 | SE 0.18
- Gap: -0.05 ZAR/trade | t = -0.27 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.650% over 35/35 slices (pool 146) ~ +0.92 ZAR | realised 667 closes +0.69 ZAR sd 4.69 SE 0.18 | gap -0.23 t -1.27 | NOT ESTABLISHED
- hip3: claimed median +0.261% over 86/129 slices (pool 690) ~ +0.44 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.41 t -1.98 | NOT ESTABLISHED
- Ledger: 845 decision rows; 713 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 667 | wins: 338 | win%: 50.7 | P&L: **+456.98 ZAR** | today: -2.38 | 7d: -29.65 | 30d: +42.57
- By exit: target +516.3, trail_stop +410.8, horizon +102.3, max_bars +2.8, regime_shift -11.9, stop -563.3
- By entry regime (n/pnl): neutral 291/+221.9, bull 130/+219.0, bear 246/+16.0
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 84n +44.80; SOLUSDC 84n +22.24; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 20n -29.88; PUMPUSDC 11n -19.86; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; UNIUSDC 17n -13.14

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 6 open, stop-risk **26.27 ZAR**
  - ENAUSDC SELL ntl=114 risk=6.16 bars=0 stop=0.10901499999999999645 peak=0.10343
  - TRUMPUSDC SELL ntl=107 risk=6.16 bars=0 stop=0.8549475000000000140 peak=0.80824
  - ETHUSDC SELL ntl=123 risk=3.69 bars=1 stop=1515.5999999999999125 peak=1471.7
  - DOGEUSDC SELL ntl=123 risk=3.45 bars=1 stop=0.048855749999999999545 peak=0.047524
  - BTCUSDC SELL ntl=123 risk=3.42 bars=1 stop=48339.250000000000040 peak=47071.0
  - XRPUSDC SELL ntl=123 risk=3.39 bars=0 stop=0.7968874999999999175 peak=0.77556

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: OK (cum +0.00R / peak +0.00R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **26.27 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **26.27 / 172.45 ZAR | 16.3% | ok**
- Remaining: 144.3997 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 110, "sizing_invalid": 0, "skipped": 110, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 1, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 3, "pair_held": 4, "signals": 64, "sizing_invalid": 0, "skipped": 15, "slice_full": 0, "slot_full": 41}}
- Highest-risk: **TRUMPUSDC** 6.1589 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 35 | HIP-3: 129
- Native top (by paper P&L):
  - `feat_squeeze:2:SHORT:h24` edge=0.0120 n=11997 p=0.1605 src=validated_walk_forward unproven=False paper=3n/+13.67
  - `feat_donchian_width_20:2:SHORT:h24` edge=0.0032 n=10344 p=0.6484 src=validated_walk_forward unproven=False paper=5n/+13.66
  - `feat_oi_ret_div:2:SHORT:h24` edge=0.0013 n=9775 p=0.7203 src=validated_walk_forward unproven=False paper=4n/+4.67
  - `feat_oi_chg_24:2:SHORT:h20` edge=0.0029 n=10115 p=0.5773 src=validated_walk_forward unproven=False paper=1n/+2.26
  - `feat_intraday_mom:0:SHORT:h24` edge=0.0068 n=10183 p=0.7873 src=validated_walk_forward unproven=False paper=1n/+1.50
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0143 n=8869 p=0.0473 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_vol_roc_20:2:SHORT:h24` edge=0.0056 n=9609 p=0.2000 src=validated_walk_forward unproven=False paper=1n/+0.76
  - `feat_mean_rev_strength:2:SHORT:h12` edge=0.0054 n=9777 p=0.8341 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_squeeze:0:LONG:h15` edge=0.0041 n=410 p=0.3318 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0033 n=1318 p=0.0001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_range_pos_50:1:SHORT:h15` edge=0.0024 n=1012 p=0.5863 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_hl_range:1:SHORT:h15` edge=0.0018 n=1267 p=0.2300 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` edge=0.0016 n=1256 p=0.5893 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_stoch_k_14:1:SHORT:h15` edge=0.0015 n=1167 p=0.4042 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_williams_r_14:1:SHORT:h15` edge=0.0014 n=1168 p=0.4015 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0014 n=1323 p=0.2657 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **46/50** | ghost rows: **550/50** | PnL: **-44.50 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-14T00:33:50.163872+00:00 | discovered 2240 | validated 146 | reg-confounded 1344 | hostile-unproven 12
- floors: "" | book: {"rows": 35, "by_status": {"monitored": 35}, "in_validated_pool": 35, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=146 eligible=578 best=175.4b best_fail=temporal_pass,direction_ok,alpha<=0
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=2 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_kc_width:L0S2:h15: mean=+44.5b t_no=2.84 folds=11110 mkt_corr=-0.30 dd=372b legs=14.8/8.8 QUALIFIES
  - feat_atr_percent:L0S2:h15: mean=+46.4b t_no=2.09 folds=11110 mkt_corr=-0.25 dd=352b legs=14.8/8.7 QUALIFIES
  - feat_gap_fill_ratio:L2S0:h24: mean=+14.5b t_no=36.45 folds=00001 mkt_corr=-0.90 dd=0b legs=3.1/12.1 fail=n_nonoverlap,folds,market_corr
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

- Label: **neutral** | breadth bear=0.2667 bull=0.3333 neutral=0.4 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-14T10:35:36Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 903 | observations: 4622 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_premium@oi_mid:2:SHORT:h24` edge=175.4b n=1746 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h20` edge=154.7b n=1813 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=151.0b n=1030 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_atr_ratio:2:SHORT:h24` edge=142.9b n=8869 breadth=40 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=138.2b n=978 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=135.7b n=560 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=44664 validated=44664 passing=513 eligible=3554 best=338.9b best_fail=breadth_ok,regime_confounded

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-9.46 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 36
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
  - `feat_rsi_21:0:SHORT:h15` pnl=+3.35
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+13.67
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **33/35** | hip3 **129/129**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 64
  - `feat_adx_14:2:LONG:h12` lane_not_green
  - `feat_adx_14:2:LONG:h15` lane_not_green
  - `feat_atr_norm_ext:2:LONG:h13` lane_not_green
  - `feat_atr_percent:2:LONG:h12` lane_not_green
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

## 13. Signal activity

- Latest scan 2026-12-14T10:03:36: errors=0 signals=174 regime_blocked=1181
- this cycle: closed=0 new_signals=174 skipped=125 slot_full=41 slice_full=0 pair_held=4
- Action funnel: regime_blocked=1181 | lane_gate_blocked=2 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=4 | cluster_cap=1 | family_vetoed=112 | slot_full=41 | skipped=125
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 1, "family_vetoed": 112, "lane_gate_blocked": 2, "pair_held": 4, "regime_blocked": 1181, "skipped": 125, "slice_full": 0, "slot_full": 41})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=36 blocks=64
- aggregate_risk: ok open=10.5617 cap=172.4500 used=0.1627 remaining=144.3997 replayed=3 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
