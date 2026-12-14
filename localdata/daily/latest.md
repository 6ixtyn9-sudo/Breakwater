# Breakwater daily print — 2026-12-14 23:04 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3, NATIVE

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-14T22:35:35) | Mode: **readonly** | VALR equity: **322.05 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2397.15 ZAR** (seed 2000) | lifetime: **+397.15 ZAR** | closed: 716
- All-fills sizing equity: **2448.25 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 6 closed, **-17.71 ZAR**
- 7d: **-44.98 ZAR** | 30d: **+27.25 ZAR**

## 2b. Claimed vs realised

- Book: 124 slices (native 37 | hip3 87); validated pools: native 123 | hip3 596; book slices absent from pools: 42
  - absent: `hip3_xyz_commodity_c0:feat_stoch_d_14:1:SHORT:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_intraday_mom:1:SHORT:h16` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_rsi_21:0:SHORT:h11` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_ext_vs_ma_50:0:SHORT:h19` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_bb_width_20:0:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_vol_trend:1:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_kc_width:0:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_atr_percent:0:LONG:h20` (hip3)
  - absent: `hip3_mkts_provisional_equity_c0:feat_donchian_break:0:SHORT:h24` (hip3)
  - ... and 32 more
- Claimed edge (median mean_ret_costadj over 82 book slices present in the validated pools): +0.327% | at 142.63 ZAR mean notional/trade: +0.47 ZAR/trade
- Realised (716 real closes per lane_gate._is_real_close, net of fees): +0.55 ZAR/trade | sd 4.72 | SE 0.18
- Gap: +0.09 ZAR/trade | t = +0.50 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.574% over 37/37 slices (pool 123) ~ +0.81 ZAR | realised 669 closes +0.66 ZAR sd 4.70 SE 0.18 | gap -0.14 t -0.80 | NOT ESTABLISHED
- hip3: claimed median +0.141% over 45/87 slices (pool 596) ~ +0.23 ZAR | realised 47 closes -1.00 ZAR sd 4.76 SE 0.69 | gap -1.23 t -1.78 | NOT ESTABLISHED
- Ledger: 848 decision rows; 716 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 669 | wins: 338 | win%: 50.5 | P&L: **+444.11 ZAR** | today: -15.26 | 7d: -42.53 | 30d: +29.70
- By exit: target +516.3, trail_stop +410.8, horizon +102.3, max_bars +2.8, regime_shift -11.9, stop -576.2
- By entry regime (n/pnl): bull 130/+219.0, neutral 293/+209.0, bear 246/+16.0
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 84n +44.80; SOLUSDC 84n +22.24; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 20n -29.88; PUMPUSDC 11n -19.86; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; UNIUSDC 17n -13.14

### HIP3

- Closed: 47 | wins: 23 | win%: 48.9 | P&L: **-46.95 ZAR** | today: -2.45 | 7d: -2.45 | 30d: -2.45
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -87.9
- By entry regime (n/pnl): neutral 14/-1.5, bear 13/-20.0, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/0w -2.45
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 11 open, stop-risk **31.90 ZAR**
  - ENAUSDC SELL ntl=114 risk=6.16 bars=13 stop=0.10901499999999999645 peak=0.10456
  - XPLUSDC SELL ntl=81 risk=6.14 bars=9 stop=0.02795924999999999820 peak=0.026979
  - TAOUSDC SELL ntl=100 risk=6.14 bars=6 stop=162.9700000000000160 peak=154.3
  - NEARUSDC SELL ntl=90 risk=6.12 bars=0 stop=2.445650000000000145 peak=2.2898
  - SOLUSDC SELL ntl=123 risk=3.93 bars=10 stop=59.0110 peak=58.155
  - BTCUSDC SELL ntl=123 risk=3.42 bars=14 stop=48339.250000000000040 peak=47290.0
  - ETHUSDC SELL ntl=123 risk=0.00 bars=14 stop=1409.09999999999991250 peak=1474.7
  - DOGEUSDC SELL ntl=123 risk=0.00 bars=14 stop=0.0464177499999999995450 peak=0.047837
  - XRPUSDC SELL ntl=123 risk=0.00 bars=13 stop=0.76024749999999991750 peak=0.77996
  - TRUMPUSDC SELL ntl=88 risk=0.00 bars=12 stop=0.78015500000000003600 peak=0.85154
  - PUMPUSDC SELL ntl=122 risk=0.00 bars=5 stop=0.00240299999999999981400 peak=0.002439

- **HIP3**: 3 open, stop-risk **8.29 ZAR** | L0/S3
  - IO:NBIS SELL ntl=100 risk=6.14 bars=8 stop=94.84699999999999445 peak=89.521
  - XYZ:AAPL SELL ntl=123 risk=2.15 bars=7 stop=342.816100 peak=337.49
  - IO:SNDK SELL ntl=98 risk=0.00 bars=8 stop=91.324999999999999800 peak=94.39

- HIP3 breaker: OK (cum -1.14R / peak +0.00R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **40.19 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **40.19 / 171.38 ZAR | 25.7% | ok**
- Remaining: 127.3567 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 36, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 36}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 1, "pair_held": 7, "signals": 148, "sizing_invalid": 0, "skipped": 42, "slice_full": 0, "slot_full": 98}}
- Highest-risk: **ENAUSDC** 6.1589 ZAR
- positions without bars: 0 | replayed: 13 | invalid: 0

## 6. Monitored books

- Native: 37 | HIP-3: 87
- Native top (by paper P&L):
  - `feat_kc_width:2:SHORT:h24` edge=0.0113 n=12168 p=0.1238 src=validated_walk_forward unproven=False paper=2n/+4.78
  - `feat_oi_ret_div:2:SHORT:h24` edge=0.0003 n=9434 p=0.7397 src=validated_walk_forward unproven=False paper=4n/+4.67
  - `feat_atr_percent:2:SHORT:h24` edge=0.0114 n=12082 p=0.1240 src=validated_walk_forward unproven=False paper=2n/+0.32
  - `feat_rsi_14:0:SHORT:h15` edge=0.0061 n=9587 p=0.8740 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0057 n=9898 p=0.3746 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_bb_width_20:2:SHORT:h12` edge=0.0054 n=11308 p=0.1193 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_atr_ratio:2:SHORT:h20` edge=0.0103 n=9008 p=0.1412 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vol_roc_20:2:SHORT:h20` edge=0.0036 n=9593 p=0.2966 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h16` edge=0.0031 n=248 p=0.0597 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0032 n=1348 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_range_pos_50:1:SHORT:h15` edge=0.0025 n=1029 p=0.5079 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` edge=0.0018 n=1267 p=0.5001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0018 n=1275 p=0.1775 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_williams_r_14:1:SHORT:h15` edge=0.0016 n=1152 p=0.3480 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_stoch_k_14:1:SHORT:h15` edge=0.0015 n=1154 p=0.3604 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_bb_width_20:0:SHORT:h17` edge=0.0014 n=1403 p=0.0152 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **47/50** | ghost rows: **555/50** | PnL: **-46.95 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-14T12:33:41.179233+00:00 | discovered 2248 | validated 123 | reg-confounded 1297 | hostile-unproven 16
- floors: "" | book: {"rows": 39, "by_status": {"monitored": 38, "decayed": 1}, "in_validated_pool": 38, "absent_from_pool": 1, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=123 eligible=476 best=156.9b best_fail=temporal_pass
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_vol_of_vol:L0S2:h15: mean=+29.0b t_no=2.01 folds=11110 mkt_corr=-0.22 dd=380b legs=14.7/9.2 QUALIFIES
  - feat_time_since_high_20:L0S2:h15: mean=+7.8b t_no=12.83 folds=00000 mkt_corr=-0.28 dd=0b legs=10.8/3.0 fail=n_nonoverlap,folds
  - feat_vol_regime:L0S2:h20: mean=+41.1b t_no=2.64 folds=10100 mkt_corr=-0.57 dd=165b legs=11.6/9.0 fail=n_nonoverlap,folds,market_corr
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

- Label: **neutral** | breadth bear=0.4706 bull=0.1176 neutral=0.4118 | symbols=17
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-14T23:01:21Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 842 | observations: 5553 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_premium@oi_mid:2:SHORT:h24` edge=156.9b n=1772 breadth=13 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h20` edge=140.5b n=1879 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=137.6b n=1092 breadth=11 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=136.6b n=1046 breadth=11 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=128.1b n=687 breadth=5 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_time_since_high_20:2:SHORT:h15` edge=127.3b n=274 breadth=5 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=34752 validated=34752 passing=467 eligible=2959 best=346.6b best_fail=temporal_pass,direction_ok,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-26.10 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-46.03 | frozen=YES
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
  - `feat_squeeze:2:SHORT:h24` pnl=+7.24
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **37/37** | hip3 **87/87**
- **COMA LANES: hip3, native** — frozen with no tradable slice on an earned green record; auditions may still open.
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

- Latest scan 2026-12-14T23:04:14: errors=0 signals=184 regime_blocked=1060
- this cycle: closed=0 new_signals=184 skipped=42 slot_full=134 slice_full=0 pair_held=7
- Action funnel: regime_blocked=1060 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=7 | cluster_cap=0 | family_vetoed=0 | slot_full=134 | skipped=42
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 7, "regime_blocked": 1060, "skipped": 42, "slice_full": 0, "slot_full": 134})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=36 blocks=64
- aggregate_risk: ok open=34.0728 cap=171.3773 used=0.2569 remaining=127.3567 replayed=13 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
