# Breakwater daily print — 2026-12-13 00:02 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## WARNING — only 2 proven slice(s) trading (native 1, hip3 1); 25 slices are auditioning in frozen lanes. One bad proven trade from coma.

## 1. Posture

- Stage: **risk_halted** (2026-12-12T23:35:28) | Mode: **readonly** | VALR equity: **322.05 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2423.27 ZAR** (seed 2000) | lifetime: **+423.27 ZAR** | closed: 706
- All-fills sizing equity: **2474.36 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-18.86 ZAR** | 30d: **+72.25 ZAR**

## 2b. Claimed vs realised

- Book: 26 slices (native 6 | hip3 20); validated pools: native 45 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 26 book slices present in the validated pools): +0.083% | at 142.94 ZAR mean notional/trade: +0.12 ZAR/trade
- Realised (706 real closes per lane_gate._is_real_close, net of fees): +0.60 ZAR/trade | sd 4.73 | SE 0.18
- Gap: +0.48 ZAR/trade | t = +2.70 (one-sample t of realised mean vs the claimed constant) | verdict: EXCEEDS
- native: claimed median +0.891% over 6/6 slices (pool 45) ~ +1.26 ZAR | realised 660 closes +0.71 ZAR sd 4.71 SE 0.18 | gap -0.55 t -3.00 | FALLS SHORT
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 838 decision rows; 706 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 660 | wins: 337 | win%: 51.1 | P&L: **+467.77 ZAR** | today: +0.00 | 7d: -18.86 | 30d: +72.25
- By exit: target +516.3, trail_stop +410.8, horizon +110.2, max_bars +2.8, regime_shift -11.9, stop -560.4
- By entry regime (n/pnl): neutral 288/+231.2, bull 129/+217.8, bear 243/+18.8
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 82n +46.45; SOLUSDC 82n +23.89; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 19n -28.81; DOGEUSDC 20n -16.39; PUMPUSDC 10n -16.07; ETHZAR 4n -14.36; UNIUSDC 16n -10.51

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **15.03 ZAR**
  - ZECUSDC SELL ntl=124 risk=4.86 bars=5 stop=751.9075 peak=728.14
  - PUMPUSDC SELL ntl=124 risk=4.39 bars=15 stop=0.0024022499999999999720 peak=0.002378
  - SOLUSDC SELL ntl=124 risk=3.14 bars=14 stop=59.25725000000000090 peak=58.351
  - BTCUSDC SELL ntl=124 risk=2.64 bars=14 stop=48641.75000000000005 peak=48264.0

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: not initialized (state file is created on the first HIP-3 paper cycle)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **15.03 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **15.03 / 173.21 ZAR | 9.4% | ok**
- Remaining: 156.9387 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 2, "signals": 14, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 12}}
- Highest-risk: **ZECUSDC** 4.8630 ZAR
- positions without bars: 0 | replayed: 4 | invalid: 0

## 6. Monitored books

- Native: 6 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_rsi_21:0:SHORT:h15` edge=0.0071 n=8852 p=0.1602 src=validated_walk_forward unproven=False paper=4n/+4.42
  - `feat_funding_cum_24@oi_lo:2:SHORT:h12` edge=0.0094 n=1774 p=0.4611 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium@oi_mid:2:SHORT:h20` edge=0.0158 n=1378 p=0.1054 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24:1:SHORT:h20` edge=0.0095 n=9003 p=0.1939 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_14:0:SHORT:h20` edge=0.0084 n=9562 p=0.1907 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_keltner_pos:0:SHORT:h20` edge=0.0081 n=9679 p=0.2223 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` edge=0.0003 n=9570 p=0.3356 src=validated_walk_forward unproven=False paper=15n/+4.27
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h11` edge=0.0015 n=1260 p=0.0162 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h9` edge=0.0006 n=1272 p=0.4321 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ext_vs_ma_50:1:LONG:h22` edge=0.0006 n=1354 p=0.8646 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ext_strength:1:LONG:h18` edge=0.0001 n=1420 p=0.9829 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_20:1:LONG:h18` edge=0.0001 n=1563 p=0.9678 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_trend_slope_20:0:LONG:h20` edge=0.0008 n=1576 p=0.1320 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_norm_ext:0:LONG:h23` edge=0.0009 n=1577 p=0.0441 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **46/50** | ghost rows: **550/50** | PnL: **-44.50 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-12T12:32:15.436944+00:00 | discovered 2248 | validated 45 | reg-confounded 1422 | hostile-unproven 22
- floors: "" | book: {"rows": 7, "by_status": {"monitored": 6, "cooldown": 1}, "in_validated_pool": 7, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=45 eligible=777 best=219.7b best_fail=temporal_pass,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=568 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_stoch_d_14:L2S0:h12: mean=+22.5b t_no=2.64 folds=11111 mkt_corr=-0.11 dd=294b legs=12.2/12.2 QUALIFIES
  - feat_atr_ratio:L0S2:h12: mean=+31.9b t_no=3.69 folds=01111 mkt_corr=-0.22 dd=65b legs=10.3/7.4 fail=n_nonoverlap
  - feat_time_since_low_20:L2S0:h12: mean=+23.3b t_no=3.18 folds=10110 mkt_corr=-0.26 dd=157b legs=14.7/14.4 fail=folds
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

- Label: **neutral** | breadth bear=0.4667 bull=0.4 neutral=0.1333 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-13T00:01:13Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 995 | observations: 4836 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=219.7b n=911 breadth=11 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=176.8b n=1534 breadth=13 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=164.2b n=846 breadth=11 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h20` edge=157.5b n=1378 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:1:SHORT:h24` edge=156.1b n=3018 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:1:SHORT:h24` edge=151.8b n=3373 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-1.26 | frozen=YES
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
  - `feat_rsi_21:0:SHORT:h15` pnl=+4.42
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+13.67
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **6/6** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 63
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

- Latest scan 2026-12-13T00:02:30: errors=0 signals=14 regime_blocked=11
- this cycle: closed=0 new_signals=14 skipped=0 slot_full=12 slice_full=0 pair_held=2
- Action funnel: regime_blocked=11 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=2 | cluster_cap=0 | family_vetoed=0 | slot_full=12 | skipped=0
- **NO ACTION:** dominant blocker = `slot_full` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 2, "regime_blocked": 11, "skipped": 0, "slice_full": 0, "slot_full": 12})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=36 blocks=63
- aggregate_risk: ok open=15.0295 cap=173.2054 used=0.0939 remaining=156.9387 replayed=4 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
