# Breakwater daily print — 2026-12-31 15:36 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-31T15:35:35) | Mode: **readonly** | VALR equity: **336.89 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2364.84 ZAR** (seed 2000) | lifetime: **+364.84 ZAR** | closed: 799
- All-fills sizing equity: **2415.93 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 1 closed, **-6.57 ZAR**
- 7d: **-22.15 ZAR** | 30d: **-27.96 ZAR**

## 2b. Claimed vs realised

- Book: 103 slices (native 47 | hip3 56); validated pools: native 153 | hip3 294; book slices absent from pools: 22
  - absent: `hip3_io_equity_c0:feat_ret_vol:1:LONG:h23` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_donchian_width_20:0:LONG:h19` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_session_mom:0:LONG:h19` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_ret_autocorr:0:LONG:h17` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_bb_width_20:1:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_5:0:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_price_roc_5:0:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_buy_vol_ratio:0:SHORT:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_close_position:0:SHORT:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_1:0:SHORT:h21` (hip3)
  - ... and 12 more
- Claimed edge (median mean_ret_costadj over 81 book slices present in the validated pools): +0.120% | at 142.34 ZAR mean notional/trade: +0.17 ZAR/trade
- Realised (799 real closes per lane_gate._is_real_close, net of fees): +0.46 ZAR/trade | sd 4.69 | SE 0.17
- Gap: +0.29 ZAR/trade | t = +1.72 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.120% over 47/47 slices (pool 153) ~ +0.17 ZAR | realised 733 closes +0.57 ZAR sd 4.70 SE 0.17 | gap +0.40 t +2.31 | EXCEEDS
- hip3: claimed median +0.126% over 34/56 slices (pool 294) ~ +0.19 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -1.02 t -1.90 | NOT ESTABLISHED
- Ledger: 931 decision rows; 799 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 733 | wins: 371 | win%: 50.6 | P&L: **+419.27 ZAR** | today: -6.57 | 7d: -19.22 | 30d: -18.04
- By exit: target +516.3, trail_stop +479.5, horizon +109.8, max_bars +2.8, regime_shift -11.9, stop -677.3
- By entry regime (n/pnl): bull 153/+219.4, neutral 315/+178.7, bear 265/+21.2
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 89n +29.66; ETHUSDC 95n +23.49
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 29n -25.83; UNIUSDC 18n -23.81; PUMPUSDC 13n -20.27; LITUSDC 6n -18.12

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -2.94 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 1 open, stop-risk **4.04 ZAR**
  - XRPUSDC SELL ntl=121 risk=4.04 bars=3 stop=0.7844250000000000010 peak=0.76236

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **4.04 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **4.04 / 169.11 ZAR | 2.6% | ok**
- Remaining: 164.7714 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 5, "signals": 105, "sizing_invalid": 0, "skipped": 100, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **XRPUSDC** 4.0415 ZAR
- positions without bars: 0 | replayed: 1 | invalid: 0

## 6. Monitored books

- Native: 47 | HIP-3: 56
- Native top (by paper P&L):
  - `feat_premium:2:SHORT:h24` edge=0.0008 n=11773 p=0.1991 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0024 n=3821 p=0.8581 src=validated_walk_forward unproven=False paper=9n/+6.69
  - `feat_close_pos_ma:2:LONG:h20` edge=0.0023 n=9786 p=0.4642 src=validated_walk_forward unproven=False paper=3n/+5.01
  - `feat_funding_rate@oi_hi:2:SHORT:h12` edge=0.0009 n=820 p=0.6878 src=validated_walk_forward unproven=False paper=1n/+0.70
  - `feat_vol_trend:2:LONG:h12` edge=0.0012 n=12002 p=0.2196 src=validated_walk_forward unproven=False paper=2n/+0.69
  - `feat_funding_rate:2:SHORT:h20` edge=0.0035 n=4039 p=0.4774 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_stoch_k_14:0:SHORT:h12` edge=0.0006 n=10184 p=0.0864 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_range_pos_20:0:SHORT:h12` edge=0.0004 n=10106 p=0.2092 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h15` edge=0.0042 n=617 p=0.1774 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_regime:2:SHORT:h18` edge=0.0032 n=977 p=0.5450 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_contraction:2:SHORT:h18` edge=0.0032 n=977 p=0.5450 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0017 n=1210 p=0.1733 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ema_cross_10_20:2:SHORT:h23` edge=0.0015 n=911 p=0.1620 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_macd_12_26:2:SHORT:h23` edge=0.0019 n=897 p=0.1858 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_bb_squeeze_20:2:LONG:h15` edge=0.0003 n=1237 p=0.6632 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_3:0:SHORT:h15` edge=0.0003 n=1155 p=0.8118 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-31T12:33:03.451668+00:00 | discovered 2248 | validated 153 | reg-confounded 1649 | hostile-unproven 4
- floors: "" | book: {"rows": 49, "by_status": {"monitored": 47, "decayed": 2}, "in_validated_pool": 49, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=39 eligible=4 best=58.8b best_fail=regime_confounded
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_bb_width_20:L0S2:h15: mean=+13.4b t_no=2.30 folds=11110 mkt_corr=-0.23 dd=254b legs=15.6/9.1 QUALIFIES
  - feat_gap_fill_ratio:L2S0:h20: mean=+6.7b t_no=2.78 folds=00001 mkt_corr=-0.17 dd=0b legs=3.2/14.0 fail=n_nonoverlap,folds
  - feat_gap_fill_ratio:L2S0:h15: mean=-1.4b t_no=2.38 folds=00000 mkt_corr=-0.34 dd=56b legs=3.2/13.9 fail=n_nonoverlap,mean<=0,folds,market_corr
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

- Label: **bull** | breadth bear=0.1333 bull=0.5333 neutral=0.3333 | symbols=15
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 3
- as_of: 2026-12-31T15:35:35Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 16 | observations: 66 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=58.8b n=2184 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=46.4b n=2137 breadth=9 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h24` edge=41.0b n=803 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=40.7b n=4062 breadth=25 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h20` edge=35.1b n=4039 breadth=25 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_hi:2:SHORT:h20` edge=33.8b n=810 breadth=10 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=34560 validated=34560 passing=173 eligible=1201 best=235.6b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-23.58 | frozen=YES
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
- Tradable slices: native **47/47** | hip3 **56/56**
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

- Latest scan 2026-12-31T15:02:23: errors=0 signals=105 regime_blocked=118
- this cycle: closed=0 new_signals=105 skipped=100 slot_full=0 slice_full=0 pair_held=5
- Action funnel: regime_blocked=118 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=5 | cluster_cap=0 | family_vetoed=3 | slot_full=0 | skipped=100
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 3, "lane_gate_blocked": 0, "pair_held": 5, "regime_blocked": 118, "skipped": 100, "slice_full": 0, "slot_full": 0})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=70
- aggregate_risk: ok open=4.0415 cap=169.1149 used=0.0257 remaining=164.7714 replayed=1 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
