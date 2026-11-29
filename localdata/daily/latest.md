# Breakwater daily print — 2026-11-29 06:37 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## WARNING — only 2 proven slice(s) trading (native 1, hip3 1); 83 slices are auditioning in frozen lanes. One bad proven trade from coma.

## 1. Posture

- Stage: **risk_halted** (2026-11-29T06:35:26) | Mode: **readonly** | VALR equity: **349.26 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2394.25 ZAR** (seed 2000) | lifetime: **+394.25 ZAR** | closed: 647
- All-fills sizing equity: **2445.34 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-70.29 ZAR** | 30d: **+125.10 ZAR**

## 2b. Claimed vs realised

- Book: 84 slices (native 64 | hip3 20); validated pools: native 307 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 84 book slices present in the validated pools): +0.516% | at 144.99 ZAR mean notional/trade: +0.75 ZAR/trade
- Realised (647 real closes per lane_gate._is_real_close, net of fees): +0.61 ZAR/trade | sd 4.77 | SE 0.19
- Gap: -0.14 ZAR/trade | t = -0.74 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.608% over 64/64 slices (pool 307) ~ +0.87 ZAR | realised 601 closes +0.73 ZAR sd 4.75 SE 0.19 | gap -0.14 t -0.73 | NOT ESTABLISHED
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 779 decision rows; 647 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 601 | wins: 303 | win%: 50.4 | P&L: **+438.75 ZAR** | today: +0.00 | 7d: -70.29 | 30d: +125.10
- By exit: target +516.3, trail_stop +350.3, horizon +78.5, max_bars +2.8, regime_shift -11.9, stop -497.2
- By entry regime (n/pnl): neutral 248/+231.9, bull 122/+199.3, bear 231/+7.5
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 4n/4w +53.91; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35; feat_trend_neutral:0:SHORT:h24 5n/5w +24.80
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68; feat_vwap_dist:0:SHORT:h24 3n/0w -13.04
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 74n +32.88; SOLUSDC 74n +18.63; ENAUSDC 8n +18.35
- Worst pairs: ZECUSDC 17n -21.96; UNIUSDC 15n -17.05; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; XMRUSDC 19n -7.37

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 11 open, stop-risk **34.67 ZAR**
  - PUMPUSDC SELL ntl=122 risk=4.74 bars=12 stop=0.0026374999999999996295 peak=0.002592
  - HYPEUSDC SELL ntl=122 risk=4.71 bars=8 stop=64.7602500000000005 peak=63.05
  - UNIUSDC SELL ntl=122 risk=4.68 bars=15 stop=4.837125000000000520 peak=4.7084
  - ENAUSDC SELL ntl=122 risk=4.58 bars=20 stop=0.10584750000000000080 peak=0.10208
  - NEARUSDC SELL ntl=122 risk=4.32 bars=19 stop=3.1098000000000001860 peak=3.0061
  - AAVEUSDC SELL ntl=122 risk=3.68 bars=13 stop=95.58074999999999175 peak=93.007
  - ADAUSDC SELL ntl=122 risk=3.01 bars=17 stop=0.14982250000000000180 peak=0.14671
  - SOLUSDC SELL ntl=122 risk=2.82 bars=16 stop=72.49624999999999910 peak=70.947
  - BNBUSDC SELL ntl=122 risk=2.14 bars=9 stop=559.665700 peak=552.78
  - ETHUSDC SELL ntl=122 risk=0.00 bars=43 stop=1686.35000000000007750 peak=1731.2
  - XRPUSDC SELL ntl=122 risk=0.00 bars=41 stop=0.95912250000000003350 peak=0.97708

- **HIP3**: 0 open, stop-risk **0.00 ZAR**

## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **34.67 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **34.67 / 171.17 ZAR | 22.2% | ok**
- Remaining: 133.1495 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 14, "skipped": 14, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 3, "skipped": 0, "slice_full": 0, "slot_full": 3}}
- Highest-risk: **PUMPUSDC** 4.7433 ZAR
- positions without bars: 0 | replayed: 11 | invalid: 0

## 6. Monitored books

- Native: 64 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_adx_14:1:SHORT:h20` edge=0.0072 n=8921 p=0.6301 src=validated_walk_forward unproven=False paper=4n/+53.91
  - `feat_kc_width:2:SHORT:h24` edge=0.0078 n=13822 p=0.5153 src=validated_walk_forward unproven=False paper=2n/+4.78
  - `feat_oi_chg_24@oi_hi:2:SHORT:h12` edge=0.0042 n=2646 p=0.3096 src=validated_walk_forward unproven=False paper=1n/+1.67
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0100 n=9906 p=0.0971 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0079 n=11118 p=0.1358 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_vol_contraction:2:SHORT:h24` edge=0.0091 n=9826 p=0.2042 src=validated_walk_forward unproven=False paper=1n/+0.67
  - `feat_oi_chg_24@oi_mid:2:SHORT:h15` edge=0.0081 n=2657 p=0.1161 src=validated_walk_forward unproven=False paper=1n/+0.63
  - `feat_close_pos_ma:1:SHORT:h24` edge=0.0084 n=10206 p=0.5007 src=validated_walk_forward unproven=False paper=1n/+0.54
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

- Latest research: 2026-11-29T00:31:20.671989+00:00 | discovered 2240 | validated 307 | reg-confounded 901 | hostile-unproven 8
- floors: "" | book: {"rows": 66, "by_status": {"decayed": 2, "monitored": 64}, "in_validated_pool": 66, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=307 eligible=692 best=154.0b best_fail=temporal_pass,direction_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_gap_fill_ratio:L0S2:h20: mean=+10.5b t_no=4.78 folds=00001 mkt_corr=-0.01 dd=0b legs=15.7/3.1 fail=n_nonoverlap,folds
  - feat_time_since_high_20:L0S2:h12: mean=+9.4b t_no=2.75 folds=01111 mkt_corr=-0.30 dd=61b legs=10.7/5.1 fail=n_nonoverlap
  - feat_range_expansion:L0S2:h12: mean=-0.2b t_no=2.46 folds=01001 mkt_corr=-0.16 dd=298b legs=12.9/10.2 fail=mean<=0,folds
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

- Label: **neutral** | breadth bear=0.4 bull=0.0 neutral=0.6 | symbols=20
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-11-29T06:35:26Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 1041 | observations: 6830 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=154.0b n=365 breadth=5 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_lo:1:SHORT:h24` edge=139.5b n=2197 breadth=11 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_oi_chg_24@oi_lo:1:SHORT:h24` edge=137.8b n=2757 breadth=14 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_oi_ret_div@oi_lo:0:SHORT:h24` edge=133.1b n=3102 breadth=14 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_vol_regime:1:SHORT:h24` edge=132.7b n=8077 breadth=40 validated=False prov=False armable=False (regime_confounded)
  - `feat_vol_contraction:1:SHORT:h24` edge=132.7b n=8077 breadth=40 validated=False prov=False armable=False (regime_confounded)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-28.16 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 31
  - `feat_adx_14:1:SHORT:h20` pnl=+53.91
  - `feat_atr_norm_ext:2:LONG:h15` pnl=+15.77
  - `feat_bb_pos_20:2:LONG:h15` pnl=+16.17
  - `feat_bb_width_20:2:LONG:h20` pnl=+1.39
  - `feat_cci_20:2:LONG:h15` pnl=+10.70
  - `feat_close_pos_ma:1:LONG:h24` pnl=+283.35
  - `feat_close_pos_ma:2:LONG:h12` pnl=+121.93
  - `feat_close_pos_ma:2:LONG:h15` pnl=+4.06
  - `feat_close_pos_ma:2:LONG:h20` pnl=+5.01
  - `feat_close_position:2:LONG:h24` pnl=+1.16
  - `feat_ext_strength:2:LONG:h15` pnl=+24.00
  - `feat_ext_vs_ma_20:2:LONG:h15` pnl=+9.35
  - `feat_ext_vs_ma_50:2:SHORT:h24` pnl=+1.39
  - `feat_funding_cum_24:2:SHORT:h20` pnl=+5.47
  - `feat_intraday_mom:2:LONG:h24` pnl=+7.09
  - `feat_macd_12_26:2:SHORT:h24` pnl=+1.90
  - `feat_premium:2:SHORT:h24` pnl=+20.06
  - `feat_premium@oi_hi:2:SHORT:h24` pnl=+24.15
  - `feat_price_roc_5:1:LONG:h24` pnl=+0.70
  - `feat_realized_vol_20:2:LONG:h12` pnl=+0.61
  - `feat_ret_10:2:LONG:h19` pnl=+14.58
  - `feat_ret_20:2:LONG:h14` pnl=+13.42
  - `feat_ret_autocorr:2:SHORT:h20` pnl=+15.53
  - `feat_ret_autocorr:2:SHORT:h24` pnl=+8.16
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **64/64** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 55
  - `feat_adx_14:2:LONG:h12` lane_not_green
  - `feat_adx_14:2:LONG:h15` lane_not_green
  - `feat_atr_norm_ext:2:LONG:h13` lane_not_green
  - `feat_atr_percent:2:LONG:h12` lane_not_green
  - `feat_atr_ratio:0:LONG:h24` lane_not_green
  - `feat_bb_squeeze_20:2:LONG:h20` lane_not_green
  - `feat_bb_width_20:2:LONG:h15` lane_not_green
  - `feat_book_imb_5@oi_hi:1:SHORT:h20` lane_not_green
  - `feat_buy_vol_ratio:2:LONG:h24` lane_not_green
  - `feat_cci_20:0:LONG:h24` lane_not_green
  - `feat_cci_20:2:SHORT:h24` lane_not_green
  - `feat_donchian_break:2:LONG:h15` lane_not_green
  - `feat_ema_cross_10_20:2:LONG:h12` lane_not_green
  - `feat_ema_cross_10_20:2:SHORT:h24` lane_not_green
  - `feat_ext_vs_ma_50:0:LONG:h20` lane_not_green
  - `feat_funding_cum_24:0:SHORT:h24` lane_not_green
  - `feat_funding_cum_24:2:SHORT:h12` lane_not_green
  - `feat_funding_rate:2:SHORT:h12` lane_not_green
  - `feat_gap_fill_ratio:0:SHORT:h24` lane_not_green
  - `feat_hour_utc:2:LONG:h15` lane_not_green
  - `feat_kc_width:2:LONG:h12` lane_not_green
  - `feat_kc_width:2:LONG:h15` lane_not_green
  - `feat_macd_12_26:2:SHORT:h15` lane_not_green
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` lane_not_green
  - `feat_price_roc_5:2:LONG:h20` lane_not_green
  - `feat_range_pos_20:2:LONG:h15` lane_not_green
  - `feat_range_pos_50:0:LONG:h24` lane_not_green
  - `feat_range_pos_50:2:SHORT:h24` lane_not_green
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
  - `feat_williams_r_14:0:SHORT:h24` lane_not_green
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green

## 13. Signal activity

- Latest scan 2026-11-29T05:05:13: errors=1 signals=17 regime_blocked=50
- this cycle: closed=0 new_signals=17 skipped=14 slot_full=3 slice_full=0 pair_held=0
- Action funnel: regime_blocked=50 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=0 | slot_full=3 | skipped=14
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 1, "pair_held": 0, "regime_blocked": 50, "skipped": 14, "slice_full": 0, "slot_full": 3})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=31 blocks=55
- aggregate_risk: ok open=34.6663 cap=171.1740 used=0.2221 remaining=133.1495 replayed=11 no_new_bars=0
- pair_errors: [{"error": "HTTPError: 429 Client Error: Too Many Requests for url: https://api.hyperliquid.xyz/info", "pair": "XYZ:AVGO"}]

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
