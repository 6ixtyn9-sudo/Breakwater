# Breakwater daily print — 2026-12-29 05:02 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-29T04:35:39) | Mode: **readonly** | VALR equity: **327.90 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2384.15 ZAR** (seed 2000) | lifetime: **+384.15 ZAR** | closed: 790
- All-fills sizing equity: **2435.24 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **+4.31 ZAR**
- 7d: **-10.45 ZAR** | 30d: **-10.10 ZAR**

## 2b. Claimed vs realised

- Book: 142 slices (native 20 | hip3 122); validated pools: native 58 | hip3 595; book slices absent from pools: 38
  - absent: `hip3_io_equity_c0:feat_ret_vol:1:LONG:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h10` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h11` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h11` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_of_vol:2:SHORT:h12` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h19` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_autocorr:0:SHORT:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_trend_strength_20:1:SHORT:h10` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_squeeze_20:0:SHORT:h11` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h14` (hip3)
  - ... and 28 more
- Claimed edge (median mean_ret_costadj over 104 book slices present in the validated pools): +0.140% | at 141.96 ZAR mean notional/trade: +0.20 ZAR/trade
- Realised (790 real closes per lane_gate._is_real_close, net of fees): +0.49 ZAR/trade | sd 4.68 | SE 0.17
- Gap: +0.29 ZAR/trade | t = +1.72 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.166% over 20/20 slices (pool 58) ~ +0.23 ZAR | realised 724 closes +0.61 ZAR sd 4.70 SE 0.17 | gap +0.37 t +2.13 | EXCEEDS
- hip3: claimed median +0.124% over 84/122 slices (pool 595) ~ +0.19 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -1.02 t -1.89 | NOT ESTABLISHED
- Ledger: 922 decision rows; 790 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 724 | wins: 367 | win%: 50.7 | P&L: **+438.58 ZAR** | today: +4.31 | 7d: +0.75 | 30d: -0.18
- By exit: target +516.3, trail_stop +477.5, horizon +106.3, max_bars +2.8, regime_shift -11.9, stop -652.4
- By entry regime (n/pnl): bull 150/+226.5, neutral 314/+189.3, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 86n +36.48; ETHUSDC 95n +23.49
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; PUMPUSDC 12n -15.42; LITUSDC 5n -15.38; ETHZAR 4n -14.36

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -11.20 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **15.43 ZAR**
  - DOGEUSDC SELL ntl=243 risk=5.82 bars=6 stop=0.048295750000000001260 peak=0.047869
  - PUMPUSDC BUY ntl=122 risk=4.57 bars=0 stop=0.0033754285714285718 peak=0.003507
  - NEARUSDC BUY ntl=122 risk=2.59 bars=1 stop=2.205907142857143 peak=2.2741
  - LITUSDC BUY ntl=122 risk=2.46 bars=1 stop=2.472185714285714 peak=2.5255

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **15.43 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **15.43 / 170.47 ZAR | 9.9% | ok**
- Remaining: 153.5158 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 1, "pair_held": 0, "signals": 1, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **DOGEUSDC** 5.8174 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 20 | HIP-3: 122
- Native top (by paper P&L):
  - `feat_premium@oi_hi:2:SHORT:h24` edge=0.0010 n=3732 p=0.2529 src=validated_walk_forward unproven=False paper=3n/+24.15
  - `feat_premium:2:SHORT:h24` edge=0.0012 n=12170 p=0.1658 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_range_pos_20:0:SHORT:h20` edge=0.0015 n=9395 p=0.8956 src=validated_walk_forward unproven=False paper=2n/+13.87
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0045 n=3383 p=0.0142 src=validated_walk_forward unproven=False paper=6n/+12.02
  - `feat_funding_rate@oi_hi:2:SHORT:h15` edge=0.0042 n=984 p=0.9231 src=validated_walk_forward unproven=False paper=4n/+6.23
  - `feat_funding_cum_24:2:SHORT:h15` edge=0.0017 n=11162 p=0.2357 src=validated_walk_forward unproven=False paper=1n/+0.14
  - `feat_stoch_d_14:0:SHORT:h12` edge=0.0017 n=9660 p=0.9947 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vwap_upper_dist:0:SHORT:h12` edge=0.0010 n=9286 p=0.8371 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_ret_1:0:LONG:h16` edge=0.0016 n=677 p=0.4298 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_intraday_mom:1:LONG:h19` edge=0.0045 n=640 p=0.3363 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_ret_1:0:LONG:h14` edge=0.0023 n=426 p=0.5096 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_hl_range:2:LONG:h16` edge=0.0032 n=330 p=0.5959 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_ret_3:0:LONG:h18` edge=0.0024 n=428 p=0.6592 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_price_accel:0:LONG:h18` edge=0.0020 n=439 p=0.6669 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_trend_neutral:0:LONG:h17` edge=0.0031 n=737 p=0.5251 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h15` edge=0.0058 n=561 p=0.1483 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-29T00:32:31.533959+00:00 | discovered 2240 | validated 58 | reg-confounded 1449 | hostile-unproven 8
- floors: "" | book: {"rows": 20, "by_status": {"monitored": 20}, "in_validated_pool": 20, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=57 eligible=12 best=69.4b best_fail=direction_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_time_since_high_20:L0S2:h24: mean=-122.9b t_no=4.98 folds=00000 mkt_corr=-0.48 dd=0b legs=9.0/3.4 fail=n_nonoverlap,mean<=0,folds,market_corr
  - feat_macd_12_26:L0S2:h20: mean=+20.9b t_no=3.04 folds=01011 mkt_corr=+0.01 dd=211b legs=11.5/11.2 fail=n_nonoverlap,folds
  - feat_kc_width:L0S2:h24: mean=+25.9b t_no=2.66 folds=11000 mkt_corr=-0.25 dd=266b legs=19.0/6.8 fail=n_nonoverlap,folds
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

- Label: **bull** | breadth bear=0.0625 bull=0.5 neutral=0.4375 | symbols=16
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 2
- as_of: 2026-12-29T05:01:20Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 31 | observations: 119 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=69.4b n=857 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=53.9b n=3310 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h20` edge=53.8b n=983 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=53.7b n=4650 breadth=28 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=53.3b n=1849 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=50.9b n=1818 breadth=10 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29832 validated=29832 passing=292 eligible=77 best=84.6b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+5.51 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-9.93 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 3
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` pnl=+2.96
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **20/20** | hip3 **122/122**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 69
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
  - `feat_kc_width:2:SHORT:h24` slice_pnl=-5.51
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
  - `hip3_para_equity_c0:feat_adx_14:0:LONG:h22` lane_not_green
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16` lane_not_green

## 13. Signal activity

- Latest scan 2026-12-29T05:02:00: errors=0 signals=1 regime_blocked=0
- this cycle: closed=0 new_signals=1 skipped=0 slot_full=0 slice_full=0 pair_held=0
- Action funnel: regime_blocked=0 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=0 | slot_full=0 | skipped=0
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 0, "regime_blocked": 0, "skipped": 0, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=3 blocks=69
- aggregate_risk: ok open=10.8619 cap=170.4668 used=0.0994 remaining=153.5158 replayed=3 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
