# Breakwater daily print — 2026-12-17 00:33 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-16T23:35:23) | Mode: **readonly** | VALR equity: **325.93 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2442.99 ZAR** (seed 2000) | lifetime: **+442.99 ZAR** | closed: 740
- All-fills sizing equity: **2494.08 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 2 closed, **-17.96 ZAR**
- 7d: **+27.19 ZAR** | 30d: **+51.36 ZAR**

## 2b. Claimed vs realised

- Book: 138 slices (native 20 | hip3 118); validated pools: native 66 | hip3 518; book slices absent from pools: 52
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_squeeze_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_break:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ema_cross_10_20:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_trend_neutral:1:SHORT:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_3:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_range_pos_20:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_5:0:SHORT:h15` (hip3)
  - ... and 42 more
- Claimed edge (median mean_ret_costadj over 86 book slices present in the validated pools): +0.214% | at 142.49 ZAR mean notional/trade: +0.30 ZAR/trade
- Realised (740 real closes per lane_gate._is_real_close, net of fees): +0.60 ZAR/trade | sd 4.72 | SE 0.17
- Gap: +0.29 ZAR/trade | t = +1.70 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.510% over 20/20 slices (pool 66) ~ +0.72 ZAR | realised 687 closes +0.70 ZAR sd 4.70 SE 0.18 | gap -0.02 t -0.10 | NOT ESTABLISHED
- hip3: claimed median +0.128% over 66/118 slices (pool 518) ~ +0.21 ZAR | realised 53 closes -0.74 ZAR sd 4.74 SE 0.65 | gap -0.95 t -1.46 | NOT ESTABLISHED
- Ledger: 872 decision rows; 740 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 687 | wins: 352 | win%: 51.2 | P&L: **+482.30 ZAR** | today: -12.82 | 7d: +21.99 | 30d: +46.16
- By exit: target +516.3, trail_stop +452.2, horizon +112.0, max_bars +2.8, regime_shift -11.9, stop -589.0
- By entry regime (n/pnl): neutral 296/+222.0, bull 134/+218.8, bear 257/+41.5
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 8n/8w +39.71; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 86n +54.10; ETHUSDC 93n +30.74; XRPUSDC 79n +29.49
- Worst pairs: ZECUSDC 21n -31.24; PUMPUSDC 12n -15.42; ETHZAR 4n -14.36; UNIUSDC 17n -13.14; LITUSDC 4n -10.54

### HIP3

- Closed: 53 | wins: 27 | win%: 50.9 | P&L: **-39.31 ZAR** | today: -5.14 | 7d: +5.20 | 30d: +5.20
- By exit: target +45.0, trail_stop +7.9, horizon +2.0, regime_shift +1.8, stop -96.0
- By entry regime (n/pnl): neutral 16/+8.9, bear 16/-17.6, bull 21/-30.6
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/1w +2.31
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 1n/0w -5.14; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66
- Top pairs: PARA:IREN 2n +9.17; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **21.70 ZAR**
  - BTCUSDC SELL ntl=249 risk=10.62 bars=13 stop=45576.75000000000015 peak=44420.0
  - LTCUSDC SELL ntl=91 risk=6.22 bars=13 stop=43.94849999999999915 peak=41.584
  - DOGEUSDC SELL ntl=124 risk=4.85 bars=15 stop=0.0458130000000000015 peak=0.044192
  - XPLUSDC SELL ntl=81 risk=0.00 bars=58 stop=0.024518249999999998200 peak=0.026979

- **HIP3**: 2 open, stop-risk **6.45 ZAR** | L0/S2
  - XYZ:AMAT SELL ntl=125 risk=3.57 bars=9 stop=312.3375000000000080 peak=308.82
  - XYZ:ASML SELL ntl=125 risk=2.88 bars=9 stop=1360.1500000000000645 peak=1339.0

- HIP3 breaker: OK (cum +1.90R / peak +1.90R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **28.14 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **28.14 / 174.59 ZAR | 17.3% | ok**
- Remaining: 144.4554 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 6, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 87, "sizing_invalid": 0, "skipped": 81, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 30, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 30}}
- Highest-risk: **BTCUSDC** 10.6227 ZAR
- positions without bars: 0 | replayed: 8 | invalid: 0

## 6. Monitored books

- Native: 20 | HIP-3: 118
- Native top (by paper P&L):
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0105 n=9514 p=0.1735 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0059 n=10053 p=0.0083 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_chg_24:1:SHORT:h15` edge=0.0035 n=8054 p=0.8258 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_adx_14:2:SHORT:h12` edge=0.0008 n=9976 p=0.5022 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_ret_div@oi_hi:0:SHORT:h15` edge=0.0044 n=2932 p=0.7104 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_ret_div@oi_mid:1:SHORT:h15` edge=0.0058 n=2864 p=0.2906 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24@oi_lo:1:SHORT:h15` edge=0.0082 n=2891 p=0.0001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_rate@oi_lo:0:SHORT:h12` edge=0.0028 n=7365 p=0.1583 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16` edge=0.0088 n=6469 p=0.3871 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_bb_squeeze_20:2:SHORT:h8` edge=0.0022 n=7104 p=0.0727 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_bb_width_20:0:LONG:h12` edge=0.0030 n=7367 p=0.7932 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_donchian_width_20:2:SHORT:h18` edge=0.0021 n=6604 p=0.0753 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_trend_strength_20:2:SHORT:h16` edge=0.0023 n=7517 p=0.1820 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_upper_dist:1:LONG:h12` edge=0.0010 n=7262 p=0.1016 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_dist:1:LONG:h10` edge=0.0010 n=7004 p=0.0890 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_lower_dist:1:LONG:h10` edge=0.0009 n=6973 p=0.0815 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **53/50** | ghost rows: **659/50** | PnL: **-39.31 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-16T12:32:32.551703+00:00 | discovered 2248 | validated 81 | reg-confounded 1597 | hostile-unproven 26
- floors: "" | book: {"rows": 27, "by_status": {"monitored": 25, "decayed": 2}, "in_validated_pool": 27, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=81 eligible=253 best=236.5b best_fail=temporal_pass,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_rsi_7:L2S0:h12: mean=+23.6b t_no=2.20 folds=11110 mkt_corr=-0.29 dd=454b legs=12.5/11.6 QUALIFIES
  - feat_ext_strength:L2S0:h20: mean=+35.4b t_no=2.15 folds=01110 mkt_corr=-0.17 dd=419b legs=13.4/12.9 fail=n_nonoverlap,folds
  - feat_vol_sma_ratio:L0S2:h20: mean=-3.9b t_no=2.11 folds=00011 mkt_corr=-0.39 dd=214b legs=12.7/11.8 fail=mean<=0,folds,market_corr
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

- Label: **neutral** | breadth bear=0.4375 bull=0.1875 neutral=0.375 | symbols=16
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-17T00:01:15Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 617 | observations: 3053 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h15` edge=236.5b n=101 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=143.6b n=843 breadth=5 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=124.4b n=2199 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=120.3b n=1698 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=119.9b n=881 breadth=6 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=111.4b n=1706 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29856 validated=29856 passing=355 eligible=567 best=202.2b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+25.31 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-21.20 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **19/20** | hip3 **118/118**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 66
  - `feat_adx_14:2:LONG:h12` slice_pnl=-1.83
  - `feat_adx_14:2:LONG:h15` slice_pnl=-3.92
  - `feat_atr_norm_ext:2:LONG:h13` slice_pnl=-4.88
  - `feat_atr_percent:2:LONG:h12` slice_pnl=-1.44
  - `feat_atr_percent:2:SHORT:h24` slice_pnl=-1.78
  - `feat_atr_ratio:0:LONG:h24` slice_pnl=-10.03
  - `feat_atr_ratio:2:SHORT:h24` slice_pnl=-0.40
  - `feat_bb_squeeze_20:2:LONG:h20` slice_pnl=-10.15
  - `feat_bb_width_20:2:LONG:h15` slice_pnl=-6.62
  - `feat_book_imb_5:1:SHORT:h24` slice_pnl=-2.08
  - `feat_book_imb_5@oi_hi:1:SHORT:h20` slice_pnl=-3.93
  - `feat_buy_vol_ratio:2:LONG:h24` slice_pnl=-6.57
  - `feat_cci_20:0:LONG:h24` slice_pnl=-17.74
  - `feat_cci_20:2:SHORT:h24` slice_pnl=-7.35
  - `feat_donchian_break:2:LONG:h15` slice_pnl=-2.57
  - `feat_ema_cross_10_20:2:LONG:h12` slice_pnl=-3.12
  - `feat_ema_cross_10_20:2:SHORT:h24` slice_pnl=-5.49
  - `feat_ext_vs_ma_10:0:SHORT:h20` slice_pnl=-4.22
  - `feat_ext_vs_ma_50:0:LONG:h20` slice_pnl=-11.21
  - `feat_funding_cum_24:0:SHORT:h24` slice_pnl=-16.09
  - `feat_funding_cum_24:2:SHORT:h12` slice_pnl=-1.14
  - `feat_funding_rate:2:SHORT:h12` slice_pnl=-7.96
  - `feat_funding_rate@oi_hi:0:SHORT:h20` slice_pnl=-7.34
  - `feat_gap_fill_ratio:0:SHORT:h24` slice_pnl=-16.28
  - `feat_hour_utc:2:LONG:h15` slice_pnl=-1.61
  - `feat_kc_width:2:LONG:h12` slice_pnl=-6.60
  - `feat_kc_width:2:LONG:h15` slice_pnl=-0.19
  - `feat_macd_12_26:2:SHORT:h15` slice_pnl=-11.55
  - `feat_oi_chg_24@oi_hi:1:SHORT:h15` slice_pnl=-15.48
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` slice_pnl=-1.60
  - `feat_premium@oi_hi:1:SHORT:h20` slice_pnl=-6.74
  - `feat_price_roc_5:2:LONG:h20` slice_pnl=-5.02
  - `feat_range_pos_20:2:LONG:h15` slice_pnl=-3.77
  - `feat_range_pos_50:0:LONG:h24` slice_pnl=-6.24
  - `feat_range_pos_50:2:SHORT:h24` slice_pnl=-10.55
  - `feat_realized_vol_20:1:SHORT:h20` slice_pnl=-0.52
  - `feat_realized_vol_20:2:LONG:h14` slice_pnl=-0.40
  - `feat_realized_vol_20:2:LONG:h20` slice_pnl=-2.15
  - `feat_realized_vol_20:2:LONG:h21` slice_pnl=-2.71
  - `feat_realized_vol_20:2:LONG:h22` slice_pnl=-1.39
  - `feat_realized_vol_20:2:LONG:h23` slice_pnl=-0.13
  - `feat_realized_vol_20:2:LONG:h24` slice_pnl=-13.68
  - `feat_ret_1:2:LONG:h24` slice_pnl=-1.95
  - `feat_ret_20:0:LONG:h24` slice_pnl=-3.42
  - `feat_ret_vol:0:LONG:h24` slice_pnl=-4.69
  - `feat_rsi_divergence:0:SHORT:h20` slice_pnl=-5.36
  - `feat_stoch_d_14:0:SHORT:h20` slice_pnl=-4.76
  - `feat_stoch_k_14:0:SHORT:h15` slice_pnl=-2.32
  - `feat_time_since_high_20:0:LONG:h12` slice_pnl=-4.14
  - `feat_trend_slope_20:2:SHORT:h24` slice_pnl=-2.57
  - `feat_trend_strength_20:2:SHORT:h24` slice_pnl=-5.00
  - `feat_vol_breakout:2:LONG:h15` slice_pnl=-6.39
  - `feat_vol_of_vol:1:LONG:h24` slice_pnl=-3.36
  - `feat_vol_of_vol:2:LONG:h12` slice_pnl=-1.49
  - `feat_vol_of_vol:2:LONG:h15` slice_pnl=-10.82
  - `feat_vol_sma_ratio:0:LONG:h24` slice_pnl=-2.20
  - `feat_vol_trend:0:LONG:h24` slice_pnl=-4.17
  - `feat_vwap_dist:0:SHORT:h24` slice_pnl=-13.04
  - `feat_vwap_upper_dist:0:SHORT:h20` slice_pnl=-4.20
  - `feat_williams_r_14:0:SHORT:h24` slice_pnl=-1.23
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green

## 13. Signal activity

- Latest scan 2026-12-17T00:04:13: errors=0 signals=117 regime_blocked=1247
- this cycle: closed=2 new_signals=117 skipped=87 slot_full=30 slice_full=0 pair_held=0
- Action funnel: regime_blocked=1247 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=81 | slot_full=30 | skipped=87
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 81, "lane_gate_blocked": 1, "pair_held": 0, "regime_blocked": 1247, "skipped": 87, "slice_full": 0, "slot_full": 30})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=66
- aggregate_risk: ok open=28.1423 cap=174.5859 used=0.1726 remaining=144.4554 replayed=8 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
