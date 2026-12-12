# Breakwater daily print — 2026-12-12 00:02 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

## 1. Posture

- Stage: **risk_halted** (2026-12-11T23:35:30) | Mode: **readonly** | VALR equity: **312.87 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2437.28 ZAR** (seed 2000) | lifetime: **+437.28 ZAR** | closed: 700
- All-fills sizing equity: **2488.38 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **-0.96 ZAR**
- 7d: **+0.30 ZAR** | 30d: **+86.83 ZAR**

## 2b. Claimed vs realised

- Book: 29 slices (native 9 | hip3 20); validated pools: native 43 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 29 book slices present in the validated pools): +0.094% | at 143.19 ZAR mean notional/trade: +0.14 ZAR/trade
- Realised (700 real closes per lane_gate._is_real_close, net of fees): +0.62 ZAR/trade | sd 4.74 | SE 0.18
- Gap: +0.49 ZAR/trade | t = +2.73 (one-sample t of realised mean vs the claimed constant) | verdict: EXCEEDS
- native: claimed median +1.030% over 9/9 slices (pool 43) ~ +1.46 ZAR | realised 654 closes +0.74 ZAR sd 4.72 SE 0.18 | gap -0.72 t -3.90 | FALLS SHORT
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 832 decision rows; 700 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 654 | wins: 336 | win%: 51.4 | P&L: **+481.79 ZAR** | today: -0.96 | 7d: +0.30 | 30d: +86.83
- By exit: target +516.3, trail_stop +410.8, horizon +118.1, max_bars +2.8, regime_shift -11.9, stop -554.3
- By entry regime (n/pnl): neutral 284/+240.0, bull 129/+217.8, bear 241/+24.0
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 4n/4w +53.91; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 82n +46.45; SOLUSDC 81n +26.49; ENAUSDC 9n +22.67
- Worst pairs: ZECUSDC 18n -26.12; DOGEUSDC 20n -16.39; PUMPUSDC 10n -16.07; ETHZAR 4n -14.36; UNIUSDC 16n -10.51

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 6 open, stop-risk **33.81 ZAR**
  - XMRUSDC SELL ntl=94 risk=6.20 bars=12 stop=350.2399999999999980 peak=334.53
  - ZECUSDC SELL ntl=89 risk=6.19 bars=14 stop=769.7849999999999580 peak=727.54
  - ENAUSDC SELL ntl=124 risk=5.78 bars=11 stop=0.10102374999999999265 peak=0.096857
  - AAVEUSDC SELL ntl=124 risk=5.43 bars=9 stop=92.12350000000000225 peak=90.216
  - SOLUSDC SELL ntl=124 risk=5.26 bars=15 stop=59.19299999999999835 peak=57.578
  - ETHUSDC SELL ntl=124 risk=4.95 bars=15 stop=1495.6000000000000575 peak=1466.8

- **HIP3**: 0 open, stop-risk **0.00 ZAR**

## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **33.81 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **33.81 / 174.19 ZAR | 20.4% | ok**
- Remaining: 138.6728 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 1, "signals": 7, "skipped": 0, "slice_full": 0, "slot_full": 6}}
- Highest-risk: **XMRUSDC** 6.2042 ZAR
- positions without bars: 0 | replayed: 7 | invalid: 0

## 6. Monitored books

- Native: 9 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_premium@oi_mid:1:SHORT:h24` edge=0.0138 n=3276 p=0.1695 src=validated_walk_forward unproven=False paper=3n/+3.08
  - `feat_premium:1:SHORT:h24` edge=0.0099 n=9762 p=0.3224 src=validated_walk_forward unproven=False paper=1n/+0.05
  - `feat_atr_ratio:2:SHORT:h20` edge=0.0103 n=8566 p=0.2805 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_adx_14:2:SHORT:h12` edge=0.0027 n=10152 p=0.7997 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium@oi_mid:2:SHORT:h20` edge=0.0127 n=1382 p=0.2544 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_chg_24@oi_lo:0:SHORT:h15` edge=0.0108 n=3017 p=0.4092 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_premium@oi_mid:1:SHORT:h15` edge=0.0098 n=3240 p=0.2765 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_rate@oi_hi:0:SHORT:h20` edge=0.0051 n=7354 p=0.6290 src=validated_walk_forward unproven=False paper=0n/+0.00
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

- Latest research: 2026-12-11T12:32:15.496410+00:00 | discovered 2248 | validated 43 | reg-confounded 1400 | hostile-unproven 28
- floors: "" | book: {"rows": 9, "by_status": {"monitored": 9}, "in_validated_pool": 9, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=43 eligible=814 best=181.6b best_fail=breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_realized_vol_20:L0S2:h12: mean=+33.4b t_no=2.51 folds=11111 mkt_corr=-0.25 dd=174b legs=13.2/8.5 QUALIFIES
  - feat_realized_vol_20:L0S2:h20: mean=+49.3b t_no=3.88 folds=11011 mkt_corr=-0.44 dd=104b legs=13.2/8.5 fail=n_nonoverlap,market_corr
  - feat_atr_ratio:L0S2:h15: mean=+23.7b t_no=3.07 folds=01011 mkt_corr=-0.52 dd=130b legs=10.2/7.9 fail=n_nonoverlap,folds,market_corr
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

- Label: **neutral** | breadth bear=0.3333 bull=0.0667 neutral=0.6 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-12T00:01:11Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 1045 | observations: 5262 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=181.6b n=1056 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=156.3b n=401 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=146.8b n=216 breadth=4 validated=False prov=False armable=False (regime_confounded)
  - `feat_oi_chg_24@oi_lo:0:SHORT:h24` edge=144.9b n=2975 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=141.8b n=267 breadth=2 validated=False prov=False armable=False (regime_confounded)
  - `feat_funding_cum_24@oi_mid:1:SHORT:h24` edge=139.1b n=3292 breadth=12 validated=False prov=False armable=False (regime_confounded)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+0.90 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **9/9** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 62
  - `feat_adx_14:2:LONG:h12` slice_pnl=-1.83
  - `feat_adx_14:2:LONG:h15` slice_pnl=-3.92
  - `feat_atr_norm_ext:2:LONG:h13` slice_pnl=-4.88
  - `feat_atr_percent:2:LONG:h12` slice_pnl=-1.44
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
  - `feat_ext_vs_ma_50:0:LONG:h20` slice_pnl=-11.21
  - `feat_funding_cum_24:0:SHORT:h24` slice_pnl=-16.09
  - `feat_funding_cum_24:2:SHORT:h12` slice_pnl=-1.14
  - `feat_funding_rate:2:SHORT:h12` slice_pnl=-7.96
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

- Latest scan 2026-12-12T00:02:54: errors=0 signals=7 regime_blocked=14
- this cycle: closed=1 new_signals=7 skipped=0 slot_full=6 slice_full=0 pair_held=1
- Action funnel: regime_blocked=14 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=1 | cluster_cap=0 | family_vetoed=0 | slot_full=6 | skipped=0
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 1, "regime_blocked": 14, "skipped": 0, "slice_full": 0, "slot_full": 6})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=36 blocks=62
- aggregate_risk: ok open=33.8146 cap=174.1863 used=0.2039 remaining=138.6728 replayed=7 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
