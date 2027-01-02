# Breakwater daily print — 2027-01-02 20:36 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2027-01-02T20:35:33) | Mode: **readonly** | VALR equity: **322.83 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2377.09 ZAR** (seed 2000) | lifetime: **+377.09 ZAR** | closed: 801
- All-fills sizing equity: **2428.18 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 2 closed, **+12.25 ZAR**
- 7d: **-6.39 ZAR** | 30d: **-59.90 ZAR**

## 2b. Claimed vs realised

- Book: 159 slices (native 59 | hip3 100); validated pools: native 191 | hip3 595; book slices absent from pools: 22
  - absent: `hip3_io_equity_c0:feat_atr_ratio:1:LONG:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_regime:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_contraction:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_autocorr:2:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:2:LONG:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:2:LONG:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_squeeze_20:2:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_width_20:2:LONG:h24` (hip3)
  - ... and 12 more
- Claimed edge (median mean_ret_costadj over 137 book slices present in the validated pools): +0.126% | at 142.28 ZAR mean notional/trade: +0.18 ZAR/trade
- Realised (801 real closes per lane_gate._is_real_close, net of fees): +0.47 ZAR/trade | sd 4.69 | SE 0.17
- Gap: +0.29 ZAR/trade | t = +1.76 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.143% over 59/59 slices (pool 191) ~ +0.20 ZAR | realised 735 closes +0.59 ZAR sd 4.71 SE 0.17 | gap +0.39 t +2.22 | EXCEEDS
- hip3: claimed median +0.119% over 78/100 slices (pool 595) ~ +0.18 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -1.01 t -1.88 | NOT ESTABLISHED
- Ledger: 933 decision rows; 801 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 735 | wins: 373 | win%: 50.7 | P&L: **+431.52 ZAR** | today: +12.25 | 7d: -3.67 | 30d: -49.98
- By exit: target +516.3, trail_stop +491.8, horizon +109.8, max_bars +2.8, regime_shift -11.9, stop -677.3
- By entry regime (n/pnl): bull 153/+219.4, neutral 316/+185.7, bear 266/+26.4
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; ETHUSDC 96n +30.54; XRPUSDC 89n +29.66
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 29n -25.83; UNIUSDC 18n -23.81; PUMPUSDC 13n -20.27; LITUSDC 6n -18.12

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -2.72 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 1 open, stop-risk **0.00 ZAR**
  - XRPUSDC SELL ntl=121 risk=0.00 bars=56 stop=0.72947500000000000100 peak=0.76236

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **0.00 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **0.00 / 169.97 ZAR | 0.2% | ok**
- Remaining: 169.6705 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 6, "signals": 116, "sizing_invalid": 0, "skipped": 110, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **XRPUSDC** 0.0000 ZAR
- positions without bars: 0 | replayed: 1 | invalid: 0

## 6. Monitored books

- Native: 59 | HIP-3: 100
- Native top (by paper P&L):
  - `feat_premium:2:SHORT:h24` edge=0.0024 n=12314 p=0.5544 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_funding_cum_24:2:SHORT:h20` edge=0.0011 n=10732 p=0.7307 src=validated_walk_forward unproven=False paper=5n/+5.47
  - `feat_close_pos_ma:2:LONG:h20` edge=0.0002 n=9813 p=0.9575 src=validated_walk_forward unproven=False paper=3n/+5.01
  - `feat_vol_regime:2:SHORT:h24` edge=0.0008 n=9729 p=0.7785 src=validated_walk_forward unproven=False paper=2n/+3.02
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0015 n=1712 p=0.9952 src=validated_walk_forward unproven=False paper=1n/+1.69
  - `feat_close_position:2:LONG:h24` edge=0.0003 n=10396 p=0.9454 src=validated_walk_forward unproven=False paper=7n/+1.16
  - `feat_vol_contraction:2:SHORT:h24` edge=0.0008 n=9729 p=0.7785 src=validated_walk_forward unproven=False paper=3n/+0.53
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0007 n=8252 p=0.0330 src=validated_walk_forward unproven=False paper=1n/+0.46
- HIP-3 top (by paper P&L):
  - `hip3_para_equity_c0:feat_atr_percent:1:LONG:h16` edge=0.0015 n=292 p=0.0017 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_vol_roc_20:2:SHORT:h23` edge=0.0034 n=195 p=0.3467 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_percent:2:SHORT:h16` edge=0.0028 n=772 p=0.8632 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h16` edge=0.0027 n=834 p=0.1775 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0025 n=1211 p=0.0092 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_kc_width:2:SHORT:h18` edge=0.0029 n=762 p=0.8907 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_of_vol:2:SHORT:h15` edge=0.0023 n=1002 p=0.0556 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h16` edge=0.0024 n=1145 p=0.1738 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2027-01-02T12:33:54.883076+00:00 | discovered 2248 | validated 191 | reg-confounded 1219 | hostile-unproven 4
- floors: "" | book: {"rows": 62, "by_status": {"monitored": 59, "decayed": 3}, "in_validated_pool": 62, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=141 eligible=24 best=77.5b best_fail=temporal_pass,direction_ok,regime_confounded
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_ret_10:L0S2:h12: mean=+3.2b t_no=2.37 folds=10001 mkt_corr=-0.21 dd=449b legs=11.9/10.9 fail=folds
  - feat_funding_rate:L0S2:h24: mean=+27.9b t_no=2.07 folds=10111 mkt_corr=-0.16 dd=254b legs=20.3/6.5 fail=n_nonoverlap
  - feat_trend_slope_20:L0S2:h24: mean=+21.6b t_no=2.00 folds=10011 mkt_corr=-0.18 dd=219b legs=12.4/10.4 fail=n_nonoverlap,folds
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

- Label: **bear** | breadth bear=0.5333 bull=0.0 neutral=0.4667 | symbols=15
- confirmed_bear: **True** | confirmed_bull: **False** | flip: **True** | flipped_from: bear | consecutive_bear: 5 / bull 0
- as_of: 2027-01-02T20:35:33Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **True** | promote_env: ON
- candidates: 1124 | eligible: 66 | observations: 290 | armable: **206**
- Armable slices: feat_bb_squeeze_20:0:SHORT:h12, feat_bb_squeeze_20:0:SHORT:h15, feat_bb_squeeze_20:0:SHORT:h20, feat_bb_squeeze_20:0:SHORT:h24, feat_bb_width_20:0:SHORT:h15, feat_bb_width_20:0:SHORT:h20, feat_bb_width_20:0:SHORT:h24, feat_donchian_break:1:SHORT:h12, feat_donchian_break:1:SHORT:h15, feat_donchian_break:1:SHORT:h20, feat_donchian_break:1:SHORT:h24, feat_donchian_width_20:0:SHORT:h12, feat_donchian_width_20:0:SHORT:h15, feat_donchian_width_20:0:SHORT:h20, feat_donchian_width_20:0:SHORT:h24, feat_funding_cum_24@oi_lo:2:SHORT:h12, feat_funding_cum_24@oi_lo:2:SHORT:h15, feat_funding_cum_24@oi_mid:2:SHORT:h12, feat_funding_cum_24@oi_mid:2:SHORT:h15, feat_funding_cum_24@oi_mid:2:SHORT:h20, feat_funding_cum_24@oi_mid:2:SHORT:h24, feat_funding_rate:2:SHORT:h12, feat_funding_rate:2:SHORT:h15, feat_funding_rate:2:SHORT:h20, feat_funding_rate:2:SHORT:h24, feat_funding_rate@oi_lo:2:SHORT:h12, feat_funding_rate@oi_lo:2:SHORT:h15, feat_funding_rate@oi_lo:2:SHORT:h20, feat_funding_rate@oi_lo:2:SHORT:h24, feat_funding_rate@oi_mid:2:SHORT:h12, feat_funding_rate@oi_mid:2:SHORT:h15, feat_funding_rate@oi_mid:2:SHORT:h20, feat_funding_rate@oi_mid:2:SHORT:h24, feat_premium:2:SHORT:h15, feat_premium:2:SHORT:h20, feat_premium:2:SHORT:h24, feat_premium@oi_lo:2:SHORT:h12, feat_premium@oi_lo:2:SHORT:h15, feat_premium@oi_lo:2:SHORT:h20, feat_premium@oi_lo:2:SHORT:h24, feat_premium@oi_mid:2:SHORT:h12, feat_premium@oi_mid:2:SHORT:h15, feat_premium@oi_mid:2:SHORT:h20, feat_premium@oi_mid:2:SHORT:h24, feat_ret_autocorr:0:SHORT:h15, feat_ret_autocorr:0:SHORT:h20
- Armable pairs: BTCUSDC, HYPEUSDC, LITUSDC, NEARUSDC, PUMPUSDC, SOLUSDC, STRKUSDC, TAOUSDC, VVVUSDC, WLDUSDC, XMRUSDC, XRPUSDC, ZECUSDC
  - `feat_time_since_high_20:2:SHORT:h24` edge=77.5b n=1197 breadth=17 validated=False prov=False armable=False (regime_confounded)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=74.1b n=2004 breadth=9 validated=True prov=False armable=True (ok)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=64.7b n=2148 breadth=9 validated=False prov=False armable=True (ok)
  - `feat_time_since_high_20:2:SHORT:h20` edge=64.3b n=1197 breadth=17 validated=False prov=False armable=False (regime_confounded)
  - `feat_funding_rate:2:SHORT:h24` edge=53.3b n=4035 breadth=25 validated=True prov=False armable=True (ok)
  - `feat_adx_14:0:SHORT:h20` edge=51.5b n=10268 breadth=40 validated=False prov=False armable=False (regime_confounded)
- HIP-3 short evidence: discovered=29605 validated=29605 passing=549 eligible=257 best=536.9b best_fail=temporal_pass,direction_ok,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-8.71 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-9.93 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 39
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
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` pnl=+6.69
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
  - `feat_rsi_21:0:SHORT:h15` pnl=+5.76
  - `feat_rsi_21:0:SHORT:h20` pnl=+5.11
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+2.57
  - `feat_trend_neutral:0:SHORT:h24` pnl=+28.47
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13` pnl=+2.96
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **59/59** | hip3 **100/100**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 70
  - `feat_adx_14:2:LONG:h12` lane_not_green
  - `feat_adx_14:2:LONG:h15` lane_not_green
  - `feat_atr_norm_ext:2:LONG:h13` lane_not_green
  - `feat_atr_percent:2:LONG:h12` lane_not_green
  - `feat_atr_percent:2:SHORT:h24` lane_not_green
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
  - `feat_funding_rate@oi_hi:2:SHORT:h15` lane_not_green
  - `feat_gap_fill_ratio:0:SHORT:h24` lane_not_green
  - `feat_hour_utc:2:LONG:h15` lane_not_green
  - `feat_kc_width:2:LONG:h12` lane_not_green
  - `feat_kc_width:2:LONG:h15` lane_not_green
  - `feat_kc_width:2:SHORT:h24` lane_not_green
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
  - `feat_stoch_k_14:0:SHORT:h15` lane_not_green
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
  - `hip3_para_equity_c0:feat_adx_14:0:LONG:h22` lane_not_green
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16` lane_not_green

## 13. Signal activity

- Latest scan 2027-01-02T20:02:31: errors=0 signals=116 regime_blocked=181
- this cycle: closed=0 new_signals=116 skipped=110 slot_full=0 slice_full=0 pair_held=6
- Action funnel: regime_blocked=181 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=6 | cluster_cap=0 | family_vetoed=8 | slot_full=0 | skipped=110
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 8, "lane_gate_blocked": 0, "pair_held": 6, "regime_blocked": 181, "skipped": 110, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=70
- aggregate_risk: ok open=0.0000 cap=169.9725 used=0.0018 remaining=169.6705 replayed=1 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
