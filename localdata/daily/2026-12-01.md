# Breakwater daily print — 2026-12-01 00:32 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

## 1. Posture

- Stage: **risk_halted** (2026-11-30T23:35:26) | Mode: **readonly** | VALR equity: **349.22 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2409.98 ZAR** (seed 2000) | lifetime: **+409.98 ZAR** | closed: 666
- All-fills sizing equity: **2461.07 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-12.43 ZAR** | 30d: **+142.97 ZAR**

## 2b. Claimed vs realised

- Book: 57 slices (native 37 | hip3 20); validated pools: native 153 | hip3 160; book slices absent from pools: 0
- Claimed edge (median mean_ret_costadj over 57 book slices present in the validated pools): +0.595% | at 144.35 ZAR mean notional/trade: +0.86 ZAR/trade
- Realised (666 real closes per lane_gate._is_real_close, net of fees): +0.62 ZAR/trade | sd 4.73 | SE 0.18
- Gap: -0.24 ZAR/trade | t = -1.33 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.652% over 37/37 slices (pool 153) ~ +0.93 ZAR | realised 620 closes +0.73 ZAR sd 4.70 SE 0.19 | gap -0.20 t -1.04 | NOT ESTABLISHED
- hip3: claimed median +0.062% over 20/20 slices (pool 160) ~ +0.10 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.07 t -1.51 | NOT ESTABLISHED
- Ledger: 798 decision rows; 666 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 620 | wins: 316 | win%: 51.0 | P&L: **+454.49 ZAR** | today: +0.00 | 7d: -12.43 | 30d: +142.97
- By exit: target +516.3, trail_stop +366.3, horizon +93.6, max_bars +2.8, regime_shift -11.9, stop -512.6
- By entry regime (n/pnl): neutral 261/+240.7, bull 126/+207.6, bear 233/+6.2
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 4n/4w +53.91; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35; feat_trend_neutral:0:SHORT:h24 5n/5w +24.80
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68; feat_vwap_dist:0:SHORT:h24 3n/0w -13.04
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 76n +30.85; ENAUSDC 9n +22.67; SOLUSDC 77n +19.41
- Worst pairs: ZECUSDC 17n -21.96; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; UNIUSDC 16n -10.51; XMRUSDC 19n -7.37

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 4 open, stop-risk **17.02 ZAR**
  - ETHUSDC SELL ntl=123 risk=4.52 bars=12 stop=1716.3999999999999825 peak=1673.4
  - BTCUSDC SELL ntl=123 risk=4.24 bars=13 stop=61728.25000000000015 peak=59927.0
  - SOLUSDC SELL ntl=123 risk=4.15 bars=7 stop=73.26074999999999585 peak=72.83
  - XRPUSDC SELL ntl=123 risk=4.11 bars=6 stop=0.9604275000000000190 peak=0.94682

- **HIP3**: 0 open, stop-risk **0.00 ZAR**

## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **17.02 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **17.02 / 172.28 ZAR | 10.6% | ok**
- Remaining: 154.0288 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 23, "signals": 136, "skipped": 113, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **ETHUSDC** 4.5193 ZAR
- positions without bars: 0 | replayed: 4 | invalid: 0

## 6. Monitored books

- Native: 37 | HIP-3: 20
- Native top (by paper P&L):
  - `feat_vol_contraction:2:SHORT:h24` edge=0.0108 n=9202 p=0.4384 src=validated_walk_forward unproven=False paper=2n/+4.98
  - `feat_donchian_width_20:2:SHORT:h24` edge=0.0077 n=10571 p=0.0487 src=validated_walk_forward unproven=False paper=2n/+4.50
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0093 n=11969 p=0.0240 src=validated_walk_forward unproven=False paper=1n/+1.24
  - `feat_bb_squeeze_20:2:SHORT:h24` edge=0.0075 n=10380 p=0.0106 src=validated_walk_forward unproven=False paper=2n/+0.22
  - `feat_donchian_break:0:SHORT:h15` edge=0.0059 n=9693 p=0.1760 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_range_pos_50:0:SHORT:h15` edge=0.0055 n=8946 p=0.2730 src=validated_walk_forward unproven=True paper=0n/+0.00
  - `feat_ret_vol:0:SHORT:h15` edge=0.0045 n=11680 p=0.2631 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_21:0:SHORT:h15` edge=0.0043 n=9981 p=0.1852 src=validated_walk_forward unproven=False paper=0n/+0.00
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

- Latest research: 2026-11-30T00:32:02.228693+00:00 | discovered 2240 | validated 328 | reg-confounded 603 | hostile-unproven 16
- floors: "" | book: {"rows": 73, "by_status": {"monitored": 70, "decayed": 2, "cooldown": 1}, "in_validated_pool": 73, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=328 eligible=802 best=160.3b best_fail=breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_ema_cross_10_20:L0S2:h24: mean=-12.0b t_no=2.36 folds=01100 mkt_corr=-0.41 dd=165b legs=12.4/13.1 fail=n_nonoverlap,mean<=0,folds,market_corr
  - feat_funding_cum_24:L2S0:h12: mean=+12.1b t_no=2.22 folds=00011 mkt_corr=-0.38 dd=375b legs=7.9/18.5 fail=folds,market_corr
  - feat_hl_range:L0S2:h20: mean=+13.3b t_no=2.13 folds=01101 mkt_corr=-0.41 dd=383b legs=14.2/9.5 fail=n_nonoverlap,folds,market_corr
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
- confirmed_bear: **False** | confirmed_bull: **False** | flip: **False** | flipped_from: bear | consecutive_bear: 0 / bull 0
- as_of: 2026-12-01T00:01:17Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1120 | eligible: 1040 | observations: 5319 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_gap_fill_ratio:2:SHORT:h24` edge=160.3b n=148 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=157.6b n=289 breadth=6 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_gap_fill_ratio:2:SHORT:h20` edge=157.4b n=149 breadth=1 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_rate@oi_lo:2:SHORT:h15` edge=156.9b n=224 breadth=5 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_lo:2:SHORT:h24` edge=148.6b n=1611 breadth=13 validated=False prov=False armable=False (regime_confounded)
  - `feat_vol_regime:1:SHORT:h24` edge=144.4b n=7962 breadth=39 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=6912 validated=6912 passing=42 eligible=177 best=321.4b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+16.40 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **37/37** | hip3 **19/20**
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 59
  - `feat_adx_14:2:LONG:h12` slice_pnl=-1.83
  - `feat_adx_14:2:LONG:h15` slice_pnl=-3.92
  - `feat_atr_norm_ext:2:LONG:h13` slice_pnl=-4.88
  - `feat_atr_percent:2:LONG:h12` slice_pnl=-1.44
  - `feat_atr_ratio:0:LONG:h24` slice_pnl=-10.03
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
  - `feat_oi_ret_div@oi_hi:2:SHORT:h24` slice_pnl=-1.60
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

- Latest scan 2026-12-01T00:03:06: errors=0 signals=136 regime_blocked=124
- this cycle: closed=0 new_signals=136 skipped=113 slot_full=0 slice_full=0 pair_held=23
- Action funnel: regime_blocked=124 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=23 | cluster_cap=0 | family_vetoed=25 | slot_full=0 | skipped=113
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 25, "lane_gate_blocked": 1, "pair_held": 23, "regime_blocked": 124, "skipped": 113, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=59
- aggregate_risk: ok open=17.0171 cap=172.2752 used=0.1059 remaining=154.0288 replayed=4 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
