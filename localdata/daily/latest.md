# Breakwater daily print — 2026-12-29 19:02 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-29T18:35:41) | Mode: **readonly** | VALR equity: **330.73 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2381.40 ZAR** (seed 2000) | lifetime: **+381.40 ZAR** | closed: 791
- All-fills sizing equity: **2432.50 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 2 closed, **+1.57 ZAR**
- 7d: **-3.98 ZAR** | 30d: **-23.51 ZAR**

## 2b. Claimed vs realised

- Book: 160 slices (native 35 | hip3 125); validated pools: native 106 | hip3 806; book slices absent from pools: 26
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_regime:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_contraction:2:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_trend_neutral:1:SHORT:h20` (hip3)
  - absent: `hip3_io_equity_c0:feat_time_since_low_20:0:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_atr_ratio:1:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_ret_3:0:LONG:h24` (hip3)
  - absent: `hip3_io_equity_c0:feat_session_mom:0:LONG:h24` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ext_vs_ma_20:2:SHORT:h19` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_mean_rev_strength:0:SHORT:h23` (hip3)
  - ... and 16 more
- Claimed edge (median mean_ret_costadj over 134 book slices present in the validated pools): +0.147% | at 141.93 ZAR mean notional/trade: +0.21 ZAR/trade
- Realised (791 real closes per lane_gate._is_real_close, net of fees): +0.48 ZAR/trade | sd 4.68 | SE 0.17
- Gap: +0.27 ZAR/trade | t = +1.64 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.155% over 35/35 slices (pool 106) ~ +0.22 ZAR | realised 725 closes +0.60 ZAR sd 4.70 SE 0.17 | gap +0.38 t +2.19 | EXCEEDS
- hip3: claimed median +0.143% over 99/125 slices (pool 806) ~ +0.22 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -1.04 t -1.95 | NOT ESTABLISHED
- Ledger: 923 decision rows; 791 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 725 | wins: 367 | win%: 50.6 | P&L: **+435.83 ZAR** | today: +1.57 | 7d: -1.04 | 30d: -13.58
- By exit: target +516.3, trail_stop +477.5, horizon +106.3, max_bars +2.8, regime_shift -11.9, stop -655.2
- By entry regime (n/pnl): bull 151/+223.8, neutral 314/+189.3, bear 260/+22.7
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 86n +36.48; ETHUSDC 95n +23.49
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 28n -27.42; LITUSDC 6n -18.12; PUMPUSDC 12n -15.42; ETHZAR 4n -14.36

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -2.94 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 5 open, stop-risk **17.64 ZAR**
  - ONDOUSDC SELL ntl=243 risk=9.78 bars=5 stop=0.15337000000000000495 peak=0.14904
  - PUMPUSDC BUY ntl=122 risk=4.57 bars=14 stop=0.0033754285714285718 peak=0.003535
  - XRPUSDC SELL ntl=122 risk=3.29 bars=7 stop=0.7753524999999999810 peak=0.7574
  - DOGEUSDC SELL ntl=243 risk=0.00 bars=20 stop=0.0468377500000000012600 peak=0.047943
  - NEARUSDC BUY ntl=122 risk=0.00 bars=15 stop=2.2672071428571430 peak=2.3151

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **17.64 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **17.64 / 170.27 ZAR | 11.6% | ok**
- Remaining: 150.5092 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 4, "signals": 90, "sizing_invalid": 0, "skipped": 20, "slice_full": 0, "slot_full": 66}}
- Highest-risk: **ONDOUSDC** 9.7834 ZAR
- positions without bars: 0 | replayed: 5 | invalid: 0

## 6. Monitored books

- Native: 35 | HIP-3: 125
- Native top (by paper P&L):
  - `feat_range_pos_20:0:SHORT:h20` edge=0.0011 n=9533 p=0.8359 src=validated_walk_forward unproven=False paper=2n/+13.87
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0054 n=3481 p=0.0122 src=validated_walk_forward unproven=False paper=6n/+12.02
  - `feat_funding_rate@oi_hi:2:SHORT:h15` edge=0.0049 n=944 p=0.8551 src=validated_walk_forward unproven=False paper=4n/+6.23
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0022 n=1101 p=0.0067 src=validated_walk_forward unproven=False paper=1n/+1.69
  - `feat_funding_rate:2:SHORT:h20` edge=0.0058 n=3729 p=0.1539 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_stoch_k_14:0:SHORT:h12` edge=0.0016 n=9586 p=0.9172 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_williams_r_14:2:SHORT:h12` edge=0.0016 n=9600 p=0.9136 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_stoch_d_14:0:SHORT:h12` edge=0.0017 n=9428 p=0.9491 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_ret_1:0:LONG:h14` edge=0.0011 n=690 p=0.5014 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_vol_of_vol:2:LONG:h14` edge=0.0002 n=488 p=0.0023 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_intraday_mom:1:LONG:h18` edge=0.0038 n=640 p=0.4185 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_buy_vol_ratio:1:LONG:h20` edge=0.0021 n=638 p=0.4672 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_close_position:1:LONG:h20` edge=0.0021 n=638 p=0.4672 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_vwap_lower_dist:1:LONG:h18` edge=0.0015 n=1010 p=0.6317 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_io_equity_c0:feat_trend_strength_20:1:LONG:h23` edge=0.0018 n=724 p=0.3499 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_atr_percent:1:LONG:h14` edge=0.0014 n=562 p=0.7605 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-29T12:32:44.231203+00:00 | discovered 2248 | validated 106 | reg-confounded 1209 | hostile-unproven 4
- floors: "" | book: {"rows": 35, "by_status": {"monitored": 35}, "in_validated_pool": 35, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=83 eligible=18 best=90.2b best_fail=direction_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=2 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_bb_squeeze_20:L0S2:h12: mean=+18.3b t_no=2.40 folds=11011 mkt_corr=-0.18 dd=366b legs=14.5/12.2 QUALIFIES
  - feat_donchian_width_20:L0S2:h15: mean=+15.4b t_no=2.03 folds=11011 mkt_corr=-0.10 dd=486b legs=14.7/12.1 QUALIFIES
  - feat_bb_width_20:L0S2:h20: mean=+22.1b t_no=2.36 folds=11010 mkt_corr=-0.25 dd=183b legs=16.0/9.0 fail=folds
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

- Label: **neutral** | breadth bear=0.2667 bull=0.2667 neutral=0.4667 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bull | consecutive_bear: 0 / bull 0
- as_of: 2026-12-29T19:01:25Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 30 | observations: 86 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_lo:2:SHORT:h20` edge=90.2b n=659 breadth=6 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=88.0b n=829 breadth=6 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=65.0b n=3257 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=65.0b n=940 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=64.9b n=3638 breadth=25 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=61.6b n=2121 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=24912 validated=24912 passing=238 eligible=43 best=65.1b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+6.23 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-9.93 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 3
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` pnl=+2.96
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **35/35** | hip3 **125/125**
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

- Latest scan 2026-12-29T19:02:15: errors=0 signals=90 regime_blocked=103
- this cycle: closed=0 new_signals=90 skipped=20 slot_full=66 slice_full=0 pair_held=4
- Action funnel: regime_blocked=103 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=4 | cluster_cap=0 | family_vetoed=0 | slot_full=66 | skipped=20
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 4, "regime_blocked": 103, "skipped": 20, "slice_full": 0, "slot_full": 66})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=3 blocks=69
- aggregate_risk: ok open=17.6368 cap=170.2747 used=0.1161 remaining=150.5092 replayed=5 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
