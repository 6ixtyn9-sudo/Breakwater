# Breakwater daily print — 2026-12-30 14:35 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-30T12:35:35) | Mode: **readonly** | VALR equity: **328.67 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2383.03 ZAR** (seed 2000) | lifetime: **+383.03 ZAR** | closed: 796
- All-fills sizing equity: **2434.12 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 3 closed, **+6.05 ZAR**
- 7d: **-5.71 ZAR** | 30d: **-22.93 ZAR**

## 2b. Claimed vs realised

- Book: 158 slices (native 19 | hip3 139); validated pools: native 58 | hip3 641; book slices absent from pools: 55
  - absent: `hip3_para_equity_c0:feat_ret_1:0:LONG:h13` (hip3)
  - absent: `hip3_para_equity_c0:feat_realized_vol_20:1:LONG:h13` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_kc_width:1:LONG:h24` (hip3)
  - absent: `hip3_para_equity_c0:feat_ret_3:0:LONG:h17` (hip3)
  - absent: `hip3_para_equity_c0:feat_hl_range:2:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h10` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h10` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_of_vol:2:SHORT:h7` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h6` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_macd_12_26:2:SHORT:h12` (hip3)
  - ... and 45 more
- Claimed edge (median mean_ret_costadj over 103 book slices present in the validated pools): +0.119% | at 142.11 ZAR mean notional/trade: +0.17 ZAR/trade
- Realised (796 real closes per lane_gate._is_real_close, net of fees): +0.48 ZAR/trade | sd 4.67 | SE 0.17
- Gap: +0.31 ZAR/trade | t = +1.88 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.165% over 19/19 slices (pool 58) ~ +0.23 ZAR | realised 730 closes +0.60 ZAR sd 4.69 SE 0.17 | gap +0.37 t +2.12 | EXCEEDS
- hip3: claimed median +0.119% over 84/139 slices (pool 641) ~ +0.18 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -1.01 t -1.88 | NOT ESTABLISHED
- Ledger: 928 decision rows; 796 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 730 | wins: 371 | win%: 50.8 | P&L: **+437.46 ZAR** | today: +6.05 | 7d: -2.77 | 30d: -13.00
- By exit: target +516.3, trail_stop +479.5, horizon +110.8, max_bars +2.8, regime_shift -11.9, stop -660.0
- By entry regime (n/pnl): bull 153/+219.4, neutral 314/+189.3, bear 263/+28.8
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 87n +37.18; ETHUSDC 95n +23.49
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 29n -25.83; PUMPUSDC 13n -20.27; LITUSDC 6n -18.12; ETHZAR 4n -14.36

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -2.94 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 2 open, stop-risk **12.85 ZAR**
  - UNIUSDC SELL ntl=243 risk=10.07 bars=14 stop=4.722099999999999495 peak=4.6816
  - XRPUSDC SELL ntl=121 risk=2.78 bars=12 stop=0.7670974999999999660 peak=0.76057

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **12.85 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **12.85 / 170.39 ZAR | 8.1% | ok**
- Remaining: 156.6271 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 2, "signals": 13, "sizing_invalid": 0, "skipped": 11, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **UNIUSDC** 10.0677 ZAR
- positions without bars: 0 | replayed: 2 | invalid: 0

## 6. Monitored books

- Native: 19 | HIP-3: 139
- Native top (by paper P&L):
  - `feat_premium:2:SHORT:h24` edge=0.0007 n=11144 p=0.3320 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0040 n=3593 p=0.6096 src=validated_walk_forward unproven=False paper=8n/+17.36
  - `feat_funding_rate@oi_hi:2:SHORT:h15` edge=0.0049 n=703 p=0.9876 src=validated_walk_forward unproven=False paper=4n/+6.23
  - `feat_close_pos_ma:2:LONG:h15` edge=0.0016 n=9291 p=0.5482 src=validated_walk_forward unproven=False paper=7n/+4.06
  - `feat_funding_rate@oi_hi:2:SHORT:h12` edge=0.0035 n=1050 p=0.9266 src=validated_walk_forward unproven=False paper=1n/+0.70
  - `feat_funding_rate:2:SHORT:h24` edge=0.0040 n=4044 p=0.4543 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_time_since_high_20:0:LONG:h15` edge=0.0003 n=10193 p=0.6419 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_chg_24:2:LONG:h15` edge=0.0012 n=10107 p=0.2196 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h15` edge=0.0046 n=665 p=0.1445 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h15` edge=0.0039 n=628 p=0.5029 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h15` edge=0.0037 n=630 p=0.5074 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_of_vol:2:SHORT:h15` edge=0.0031 n=894 p=0.0860 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0026 n=1173 p=0.0031 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h15` edge=0.0022 n=1262 p=0.1819 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_macd_12_26:2:SHORT:h19` edge=0.0028 n=900 p=0.0146 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ema_cross_10_20:2:SHORT:h20` edge=0.0026 n=923 p=0.0402 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-30T12:33:41.469682+00:00 | discovered 2248 | validated 58 | reg-confounded 1769 | hostile-unproven 4
- floors: "" | book: {"rows": 19, "by_status": {"monitored": 19}, "in_validated_pool": 19, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=32 eligible=9 best=79.5b best_fail=regime_confounded
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_bb_pos_20:L0S2:h20: mean=+1.4b t_no=2.78 folds=10010 mkt_corr=-0.18 dd=272b legs=13.0/10.0 fail=n_nonoverlap,folds
  - feat_zscore_20:L0S2:h20: mean=+1.4b t_no=2.78 folds=10010 mkt_corr=-0.18 dd=272b legs=13.0/10.0 fail=n_nonoverlap,folds
  - feat_oi_ret_div:L0S2:h20: mean=+8.4b t_no=1.82 folds=01010 mkt_corr=-0.14 dd=196b legs=13.6/11.7 fail=t_nonoverlap,folds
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

- Label: **bull** | breadth bear=0.1875 bull=0.5 neutral=0.3125 | symbols=16
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 2
- as_of: 2026-12-30T12:01:21Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 34 | observations: 94 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_hi:2:SHORT:h20` edge=77.8b n=1138 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=72.6b n=2128 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=66.4b n=923 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=64.4b n=3191 breadth=12 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=57.6b n=2143 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=56.8b n=4448 breadth=27 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=29826 validated=29826 passing=383 eligible=320 best=283.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+0.59 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-9.93 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 3
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` pnl=+2.96
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **19/19** | hip3 **139/139**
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

- Latest scan 2026-12-30T12:02:26: errors=0 signals=13 regime_blocked=23
- this cycle: closed=0 new_signals=13 skipped=11 slot_full=0 slice_full=0 pair_held=2
- Action funnel: regime_blocked=23 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=2 | cluster_cap=0 | family_vetoed=0 | slot_full=0 | skipped=11
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 2, "regime_blocked": 23, "skipped": 11, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=3 blocks=69
- aggregate_risk: ok open=12.8510 cap=170.3887 used=0.0808 remaining=156.6271 replayed=2 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
