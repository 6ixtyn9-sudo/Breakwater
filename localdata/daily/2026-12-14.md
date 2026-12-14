# Breakwater daily print — 2026-12-14 02:07 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-14T00:35:23) | Mode: **readonly** | VALR equity: **319.13 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2414.86 ZAR** (seed 2000) | lifetime: **+414.86 ZAR** | closed: 710
- All-fills sizing equity: **2465.95 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-27.27 ZAR** | 30d: **+48.27 ZAR**

## 2b. Claimed vs realised

- Book: 164 slices (native 35 | hip3 129); validated pools: native 146 | hip3 690; book slices absent from pools: 43
  - absent: `hip3_io_equity_c0:feat_trend_strength_20:2:SHORT:h12` (hip3)
  - absent: `hip3_io_equity_c0:feat_bb_squeeze_20:2:SHORT:h11` (hip3)
  - absent: `hip3_io_equity_c0:feat_cci_20:2:SHORT:h15` (hip3)
  - absent: `hip3_io_equity_c0:feat_bb_width_20:0:LONG:h18` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h15` (hip3)
  - absent: `hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h8` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_vol_breakout_strength:1:SHORT:h17` (hip3)
  - absent: `hip3_mkts_provisional_equity_c0:feat_trend_neutral:2:LONG:h21` (hip3)
  - absent: `hip3_io_equity_c0:feat_hl_range:1:SHORT:h23` (hip3)
  - ... and 33 more
- Claimed edge (median mean_ret_costadj over 121 book slices present in the validated pools): +0.439% | at 142.83 ZAR mean notional/trade: +0.63 ZAR/trade
- Realised (710 real closes per lane_gate._is_real_close, net of fees): +0.58 ZAR/trade | sd 4.72 | SE 0.18
- Gap: -0.04 ZAR/trade | t = -0.24 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.650% over 35/35 slices (pool 146) ~ +0.92 ZAR | realised 664 closes +0.69 ZAR sd 4.70 SE 0.18 | gap -0.23 t -1.24 | NOT ESTABLISHED
- hip3: claimed median +0.261% over 86/129 slices (pool 690) ~ +0.44 ZAR | realised 46 closes -0.97 ZAR sd 4.81 SE 0.71 | gap -1.41 t -1.98 | NOT ESTABLISHED
- Ledger: 842 decision rows; 710 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 664 | wins: 337 | win%: 50.8 | P&L: **+459.37 ZAR** | today: +0.00 | 7d: -27.27 | 30d: +48.27
- By exit: target +516.3, trail_stop +410.8, horizon +104.7, max_bars +2.8, regime_shift -11.9, stop -563.3
- By entry regime (n/pnl): neutral 290/+224.5, bull 129/+217.8, bear 245/+17.1
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 83n +43.54; SOLUSDC 83n +23.25; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 20n -29.88; PUMPUSDC 11n -19.86; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; UNIUSDC 16n -10.51

### HIP3

- Closed: 46 | wins: 23 | win%: 50.0 | P&L: **-44.50 ZAR** | today: +0.00 | 7d: +0.00 | 30d: +0.00
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -85.5
- By entry regime (n/pnl): neutral 14/-1.5, bear 12/-17.5, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20 5n/1w -2.30
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 3 open, stop-risk **12.62 ZAR**
  - UNIUSDC SELL ntl=121 risk=6.16 bars=13 stop=4.159075000000000080 peak=4.0126
  - SOLUSDC SELL ntl=123 risk=3.31 bars=13 stop=59.001499999999995710 peak=58.078
  - BTCUSDC SELL ntl=123 risk=3.14 bars=13 stop=48874.50 peak=48154.0

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: OK (cum +0.00R / peak +0.00R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **12.62 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **12.62 / 172.62 ZAR | 7.8% | ok**
- Remaining: 159.0760 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 92, "sizing_invalid": 0, "skipped": 92, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 25, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 25}}
- Highest-risk: **UNIUSDC** 6.1649 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 35 | HIP-3: 129
- Native top (by paper P&L):
  - `feat_squeeze:2:SHORT:h24` edge=0.0120 n=11997 p=0.1605 src=validated_walk_forward unproven=False paper=3n/+13.67
  - `feat_donchian_width_20:2:SHORT:h24` edge=0.0032 n=10344 p=0.6484 src=validated_walk_forward unproven=False paper=5n/+13.66
  - `feat_oi_ret_div:2:SHORT:h24` edge=0.0013 n=9775 p=0.7203 src=validated_walk_forward unproven=False paper=4n/+4.67
  - `feat_oi_chg_24:2:SHORT:h20` edge=0.0029 n=10115 p=0.5773 src=validated_walk_forward unproven=False paper=1n/+2.26
  - `feat_intraday_mom:0:SHORT:h24` edge=0.0068 n=10183 p=0.7873 src=validated_walk_forward unproven=False paper=1n/+1.50
  - `feat_ext_vs_ma_10:0:SHORT:h20` edge=0.0080 n=10578 p=0.5878 src=validated_walk_forward unproven=False paper=1n/+1.16
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0143 n=8869 p=0.0473 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_mean_rev_strength:2:SHORT:h12` edge=0.0054 n=9777 p=0.8341 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_squeeze:0:LONG:h15` edge=0.0041 n=410 p=0.3318 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0033 n=1318 p=0.0001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_range_pos_50:1:SHORT:h15` edge=0.0024 n=1012 p=0.5863 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_hl_range:1:SHORT:h15` edge=0.0018 n=1267 p=0.2300 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` edge=0.0016 n=1256 p=0.5893 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_stoch_k_14:1:SHORT:h15` edge=0.0015 n=1167 p=0.4042 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_williams_r_14:1:SHORT:h15` edge=0.0014 n=1168 p=0.4015 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0014 n=1323 p=0.2657 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **46/50** | ghost rows: **550/50** | PnL: **-44.50 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-14T00:33:50.163872+00:00 | discovered 2240 | validated 146 | reg-confounded 1344 | hostile-unproven 12
- floors: "" | book: {"rows": 35, "by_status": {"monitored": 35}, "in_validated_pool": 35, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=146 eligible=578 best=175.4b best_fail=temporal_pass,direction_ok,alpha<=0
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=2 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_kc_width:L0S2:h15: mean=+44.5b t_no=2.84 folds=11110 mkt_corr=-0.30 dd=372b legs=14.8/8.8 QUALIFIES
  - feat_atr_percent:L0S2:h15: mean=+46.4b t_no=2.09 folds=11110 mkt_corr=-0.25 dd=352b legs=14.8/8.7 QUALIFIES
  - feat_gap_fill_ratio:L2S0:h24: mean=+14.5b t_no=36.45 folds=00001 mkt_corr=-0.90 dd=0b legs=3.1/12.1 fail=n_nonoverlap,folds,market_corr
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
- as_of: 2026-12-14T00:01:20Z
- Defensive gate: off (no confirmed flip)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 942 | observations: 4783 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_premium@oi_mid:2:SHORT:h24` edge=189.2b n=1642 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_premium@oi_mid:2:SHORT:h20` edge=160.3b n=1705 breadth=13 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=157.4b n=966 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=149.3b n=508 breadth=4 validated=False prov=False armable=False (not_confirmed_bear)
  - `feat_time_since_high_20:2:SHORT:h20` edge=138.8b n=182 breadth=4 validated=False prov=False armable=False (too_few_rows)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=137.5b n=1003 breadth=12 validated=False prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=44664 validated=44664 passing=513 eligible=3554 best=338.9b best_fail=breadth_ok,regime_confounded

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+0.51 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-47.39 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **33/35** | hip3 **129/129**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 64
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

- Latest scan 2026-12-14T00:04:07: errors=0 signals=117 regime_blocked=973
- this cycle: closed=0 new_signals=117 skipped=92 slot_full=25 slice_full=0 pair_held=0
- Action funnel: regime_blocked=973 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=92 | slot_full=25 | skipped=92
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 92, "lane_gate_blocked": 0, "pair_held": 0, "regime_blocked": 973, "skipped": 92, "slice_full": 0, "slot_full": 25})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=64
- aggregate_risk: ok open=12.6212 cap=172.6168 used=0.0784 remaining=159.0760 replayed=3 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
