# Breakwater daily print — 2026-12-18 09:04 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-18T08:35:39) | Mode: **readonly** | VALR equity: **328.99 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2412.84 ZAR** (seed 2000) | lifetime: **+412.84 ZAR** | closed: 750
- All-fills sizing equity: **2463.93 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 2 closed, **+0.09 ZAR**
- 7d: **-12.87 ZAR** | 30d: **+31.91 ZAR**

## 2b. Claimed vs realised

- Book: 148 slices (native 36 | hip3 112); validated pools: native 116 | hip3 780; book slices absent from pools: 23
  - absent: `hip3_io_equity_c0:feat_donchian_width_20:1:SHORT:h16` (hip3)
  - absent: `hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h12` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_rsi_21:1:LONG:h10` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_range_pos_20:1:LONG:h6` (hip3)
  - absent: `hip3_para_equity_c0:feat_donchian_width_20:0:LONG:h9` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_range_pos_20:1:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_width_20:1:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ext_strength:1:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_ratio:0:LONG:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_trend_slope_20:1:SHORT:h20` (hip3)
  - ... and 13 more
- Claimed edge (median mean_ret_costadj over 125 book slices present in the validated pools): +0.161% | at 142.45 ZAR mean notional/trade: +0.23 ZAR/trade
- Realised (750 real closes per lane_gate._is_real_close, net of fees): +0.55 ZAR/trade | sd 4.74 | SE 0.17
- Gap: +0.32 ZAR/trade | t = +1.86 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.277% over 36/36 slices (pool 116) ~ +0.39 ZAR | realised 695 closes +0.66 ZAR sd 4.73 SE 0.18 | gap +0.27 t +1.50 | NOT ESTABLISHED
- hip3: claimed median +0.127% over 89/112 slices (pool 780) ~ +0.20 ZAR | realised 55 closes -0.84 ZAR sd 4.68 SE 0.63 | gap -1.04 t -1.65 | NOT ESTABLISHED
- Ledger: 882 decision rows; 750 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 695 | wins: 355 | win%: 51.1 | P&L: **+459.02 ZAR** | today: +0.09 | 7d: -11.19 | 30d: +33.59
- By exit: target +516.3, trail_stop +456.6, horizon +112.0, max_bars +2.8, regime_shift -11.9, stop -616.7
- By entry regime (n/pnl): bull 136/+225.8, neutral 300/+205.6, bear 259/+27.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 88n +43.32; ETHUSDC 93n +30.74; SOLUSDC 86n +28.14
- Worst pairs: ZECUSDC 21n -31.24; PUMPUSDC 12n -15.42; ETHZAR 4n -14.36; UNIUSDC 17n -13.14; DOGEUSDC 23n -11.59

### HIP3

- Closed: 55 | wins: 27 | win%: 49.1 | P&L: **-46.18 ZAR** | today: +0.00 | 7d: -1.68 | 30d: -1.68
- By exit: target +45.0, trail_stop +7.9, horizon +2.0, regime_shift +1.8, stop -102.9
- By entry regime (n/pnl): neutral 18/+2.1, bear 16/-17.6, bull 21/-30.6
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/1w +2.31
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 5 open, stop-risk **43.70 ZAR**
  - ENAUSDC SELL ntl=192 risk=12.40 bars=20 stop=0.12038250000000000705 peak=0.11984
  - XRPUSDC SELL ntl=246 risk=10.54 bars=11 stop=0.8130625000000000170 peak=0.77985
  - ETHUSDC SELL ntl=246 risk=10.04 bars=17 stop=1525.8499999999998795 peak=1508.2
  - SOLUSDC SELL ntl=123 risk=6.05 bars=9 stop=58.85750000000000430 peak=56.803
  - BTCUSDC SELL ntl=123 risk=4.66 bars=0 stop=46379.250000000000040 peak=44689.0

- **HIP3**: 3 open, stop-risk **9.49 ZAR** | L0/S3
  - XYZ:ARM SELL ntl=123 risk=6.04 bars=18 stop=199.4224999999999940 peak=192.83
  - XYZ:AMAT SELL ntl=123 risk=3.45 bars=18 stop=327.95999999999998175 peak=327.83
  - XYZ:ASML SELL ntl=123 risk=0.00 bars=18 stop=1388.47499999999995400 peak=1398.5

- HIP3 breaker: OK (cum -1.26R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **53.19 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **53.19 / 172.47 ZAR | 32.7% | ok**
- Remaining: 116.0361 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 185, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 185}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 1, "pair_held": 19, "signals": 75, "sizing_invalid": 0, "skipped": 55, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **ENAUSDC** 12.4016 ZAR
- positions without bars: 0 | replayed: 7 | invalid: 0

## 6. Monitored books

- Native: 36 | HIP-3: 112
- Native top (by paper P&L):
  - `feat_rsi_21:0:SHORT:h15` edge=0.0017 n=7976 p=0.5293 src=validated_walk_forward unproven=False paper=6n/+5.76
  - `feat_ret_5:0:SHORT:h20` edge=0.0023 n=9576 p=0.5514 src=validated_walk_forward unproven=False paper=1n/+5.01
  - `feat_kc_width:2:SHORT:h24` edge=0.0060 n=10770 p=0.2904 src=validated_walk_forward unproven=False paper=6n/+2.07
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0036 n=9497 p=0.0225 src=validated_walk_forward unproven=False paper=1n/+0.46
  - `feat_atr_ratio:2:SHORT:h15` edge=0.0056 n=8672 p=0.1614 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_williams_r_14:2:SHORT:h15` edge=0.0037 n=8864 p=0.6572 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_14:0:SHORT:h15` edge=0.0020 n=8258 p=0.4836 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vol_roc_20:2:SHORT:h20` edge=0.0005 n=9323 p=0.5429 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_para_equity_c0:feat_bb_squeeze_20:0:LONG:h9` edge=0.0008 n=473 p=0.9979 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_trend_neutral:2:LONG:h14` edge=0.0031 n=514 p=0.2497 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_ret_autocorr:0:LONG:h14` edge=0.0013 n=561 p=0.4526 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_donchian_width_20:0:LONG:h21` edge=0.0009 n=532 p=0.9454 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_keltner_pos:1:LONG:h20` edge=0.0032 n=510 p=0.6922 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0033 n=1446 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h15` edge=0.0024 n=1323 p=0.7001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h15` edge=0.0023 n=1328 p=0.6946 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **55/50** | ghost rows: **754/50** | PnL: **-46.18 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-18T00:31:05.066680+00:00 | discovered 2240 | validated 116 | reg-confounded 1570 | hostile-unproven 17
- floors: "" | book: {"rows": 38, "by_status": {"monitored": 36, "decayed": 1, "cooldown": 1}, "in_validated_pool": 38, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=116 eligible=66 best=116.1b best_fail=direction_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=568 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_squeeze:L0S2:h20: mean=+16.9b t_no=2.51 folds=11010 mkt_corr=-0.23 dd=246b legs=13.3/7.4 fail=n_nonoverlap,folds
  - feat_range_pos_50:L0S2:h20: mean=-2.1b t_no=2.01 folds=01011 mkt_corr=-0.05 dd=266b legs=10.7/13.3 fail=n_nonoverlap,mean<=0,folds
  - feat_cci_20:L0S2:h24: mean=-10.9b t_no=1.96 folds=00001 mkt_corr=-0.25 dd=126b legs=11.6/11.4 fail=n_nonoverlap,mean<=0,t_nonoverlap,folds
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

- Label: **neutral** | breadth bear=0.2667 bull=0.4667 neutral=0.2667 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-18T09:01:22Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 259 | observations: 1424 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=116.1b n=897 breadth=6 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=113.3b n=264 breadth=2 validated=False prov=False armable=False (too_few_symbols)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=110.1b n=2581 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=109.0b n=2017 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=101.9b n=2038 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=100.9b n=267 breadth=2 validated=False prov=False armable=False (too_few_symbols)
- HIP-3 short evidence: discovered=29808 validated=29808 passing=532 eligible=1966 best=261.2b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-9.55 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-26.84 | frozen=YES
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
  - `feat_kc_width:2:SHORT:h24` pnl=+2.07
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
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **34/36** | hip3 **112/112**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 67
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

- Latest scan 2026-12-18T09:04:24: errors=2 signals=260 regime_blocked=964
- this cycle: closed=0 new_signals=260 skipped=55 slot_full=185 slice_full=0 pair_held=19
- Action funnel: regime_blocked=964 | lane_gate_blocked=2 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=19 | cluster_cap=0 | family_vetoed=4 | slot_full=185 | skipped=55
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 4, "lane_gate_blocked": 2, "pair_held": 19, "regime_blocked": 964, "skipped": 55, "slice_full": 0, "slot_full": 185})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=38 blocks=67
- aggregate_risk: ok open=48.5267 cap=172.4750 used=0.3272 remaining=116.0361 replayed=7 no_new_bars=0
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:BIRD"}, {"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:SNXX"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
