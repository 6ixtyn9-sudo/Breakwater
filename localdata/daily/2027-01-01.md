# Breakwater daily print — 2027-01-01 20:36 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2027-01-01T20:35:35) | Mode: **readonly** | VALR equity: **333.97 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2364.84 ZAR** (seed 2000) | lifetime: **+364.84 ZAR** | closed: 799
- All-fills sizing equity: **2415.93 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-24.39 ZAR** | 30d: **-31.90 ZAR**

## 2b. Claimed vs realised

- Book: 141 slices (native 49 | hip3 92); validated pools: native 176 | hip3 559; book slices absent from pools: 15
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:2:SHORT:h20` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_regime:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_contraction:2:SHORT:h18` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:1:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_squeeze_20:2:LONG:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:2:LONG:h21` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_width_20:2:LONG:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h23` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_time_since_low_20:1:SHORT:h24` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_vol_trend:1:LONG:h20` (hip3)
  - ... and 5 more
- Claimed edge (median mean_ret_costadj over 126 book slices present in the validated pools): +0.106% | at 142.34 ZAR mean notional/trade: +0.15 ZAR/trade
- Realised (799 real closes per lane_gate._is_real_close, net of fees): +0.46 ZAR/trade | sd 4.69 | SE 0.17
- Gap: +0.31 ZAR/trade | t = +1.85 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.135% over 49/49 slices (pool 176) ~ +0.19 ZAR | realised 733 closes +0.57 ZAR sd 4.70 SE 0.17 | gap +0.38 t +2.20 | EXCEEDS
- hip3: claimed median +0.091% over 77/92 slices (pool 559) ~ +0.14 ZAR | realised 66 closes -0.82 ZAR sd 4.36 SE 0.54 | gap -0.96 t -1.80 | NOT ESTABLISHED
- Ledger: 931 decision rows; 799 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 733 | wins: 371 | win%: 50.6 | P&L: **+419.27 ZAR** | today: +0.00 | 7d: -21.56 | 30d: -21.97
- By exit: target +516.3, trail_stop +479.5, horizon +109.8, max_bars +2.8, regime_shift -11.9, stop -677.3
- By entry regime (n/pnl): bull 153/+219.4, neutral 315/+178.7, bear 265/+21.2
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_trend_neutral:0:SHORT:h24 9n/8w +28.47; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 91n +39.69; XRPUSDC 89n +29.66; ETHUSDC 95n +23.49
- Worst pairs: ZECUSDC 21n -31.24; DOGEUSDC 29n -25.83; UNIUSDC 18n -23.81; PUMPUSDC 13n -20.27; LITUSDC 6n -18.12

### HIP3

- Closed: 66 | wins: 30 | win%: 45.5 | P&L: **-54.43 ZAR** | today: +0.00 | 7d: -2.83 | 30d: -9.93
- By exit: target +45.0, trail_stop +7.8, horizon +5.1, regime_shift +1.8, stop -114.2
- By entry regime (n/pnl): neutral 23/-4.7, bear 17/-17.8, bull 26/-32.0
- Top slices: hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 2n/2w +10.44; hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h16 1n/1w +3.00; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h13 3n/2w +2.96; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16 3n/0w -12.02; hip3_io_equity_c0:feat_vwap_upper_dist:2:LONG:h22 1n/0w -6.38; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96
- Top pairs: PARA:IREN 3n +9.14; IO:SNDK 1n +6.83; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:BX 1n +3.00
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:AVGO 3n -10.22; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02

## 4. Open positions & risk

- **NATIVE**: 3 open, stop-risk **7.08 ZAR**
  - TAOUSDC SELL ntl=121 risk=4.57 bars=11 stop=160.84249999999999720 peak=156.11
  - ETHUSDC SELL ntl=121 risk=2.51 bars=11 stop=1633.8999999999999010 peak=1628.0
  - XRPUSDC SELL ntl=121 risk=0.00 bars=32 stop=0.75712500000000000100 peak=0.76236

- **HIP3**: 0 open, stop-risk **0.00 ZAR** | L0/S0

- HIP3 breaker: **TRIPPED** (consec_losses @ 2026-12-28T07:01:13) - new HIP-3 entries blocked; manual reset = tripped:false + reset_at_utc
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **7.08 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **7.08 / 169.11 ZAR | 4.7% | ok**
- Remaining: 161.1264 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 6, "signals": 106, "sizing_invalid": 0, "skipped": 81, "slice_full": 0, "slot_full": 19}}
- Highest-risk: **TAOUSDC** 4.5694 ZAR
- positions without bars: 0 | replayed: 3 | invalid: 0

## 6. Monitored books

- Native: 49 | HIP-3: 92
- Native top (by paper P&L):
  - `feat_premium:2:SHORT:h24` edge=0.0006 n=11857 p=0.2965 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_atr_norm_ext:2:LONG:h15` edge=0.0006 n=10072 p=0.5206 src=validated_walk_forward unproven=False paper=3n/+15.77
  - `feat_ext_vs_ma_20:2:LONG:h15` edge=0.0012 n=9966 p=0.4480 src=validated_walk_forward unproven=False paper=5n/+9.35
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=0.0043 n=3781 p=0.2852 src=validated_walk_forward unproven=False paper=9n/+6.69
  - `feat_funding_cum_24:2:SHORT:h20` edge=0.0016 n=10289 p=0.2536 src=validated_walk_forward unproven=False paper=5n/+5.47
  - `feat_close_pos_ma:2:LONG:h20` edge=0.0018 n=9689 p=0.6333 src=validated_walk_forward unproven=False paper=3n/+5.01
  - `feat_rsi_14:2:LONG:h15` edge=0.0004 n=9918 p=0.5143 src=validated_walk_forward unproven=False paper=2n/+3.70
  - `feat_trend_neutral:1:SHORT:h20` edge=0.0012 n=1944 p=0.0005 src=validated_walk_forward unproven=False paper=1n/+1.69
- HIP-3 top (by paper P&L):
  - `hip3_para_equity_c0:feat_kc_width:1:LONG:h13` edge=0.0065 n=250 p=0.0001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_para_equity_c0:feat_atr_percent:1:LONG:h14` edge=0.0067 n=252 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_of_vol:2:SHORT:h15` edge=0.0027 n=930 p=0.0689 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0024 n=1159 p=0.0192 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_atr_ratio:2:SHORT:h16` edge=0.0023 n=1038 p=0.1694 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_vol_trend:2:SHORT:h22` edge=0.0022 n=1250 p=0.1748 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_trend_slope_20:2:SHORT:h23` edge=0.0028 n=1035 p=0.1071 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_vol:2:SHORT:h18` edge=0.0016 n=1205 p=0.2891 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **66/50** | ghost rows: **1015/50** | PnL: **-54.43 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2027-01-01T12:31:18.114880+00:00 | discovered 2248 | validated 176 | reg-confounded 1390 | hostile-unproven 4
- floors: "" | book: {"rows": 52, "by_status": {"monitored": 49, "decayed": 3}, "in_validated_pool": 52, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=61 eligible=8 best=67.5b best_fail=temporal_pass
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=0 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_ret_1:L2S0:h15: mean=+8.2b t_no=2.57 folds=10011 mkt_corr=-0.18 dd=117b legs=12.3/11.8 fail=folds
  - feat_time_since_high_20:L2S0:h20: mean=-0.4b t_no=2.48 folds=00100 mkt_corr=-0.22 dd=111b legs=3.8/9.7 fail=n_nonoverlap,mean<=0,folds
  - feat_cci_20:L2S0:h24: mean=+30.4b t_no=2.29 folds=10011 mkt_corr=+0.06 dd=166b legs=10.3/14.0 fail=n_nonoverlap,folds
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
- confirmed_bear: **False** | confirmed_bull: **True** | flip: **True** | flipped_from: bull | consecutive_bear: 0 / bull 10
- as_of: 2027-01-01T20:35:35Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **False** | promote_env: ON
- candidates: 1124 | eligible: 29 | observations: 127 | armable: **0**
- No armable short today (no validated SHORT slice clears the floor).
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=67.5b n=1850 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_mid:2:SHORT:h20` edge=60.3b n=1866 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=59.0b n=1522 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h24` edge=54.7b n=4074 breadth=25 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate@oi_lo:2:SHORT:h20` edge=49.3b n=1539 breadth=8 validated=True prov=False armable=False (not_confirmed_bear)
  - `feat_funding_rate:2:SHORT:h20` edge=47.7b n=4115 breadth=25 validated=True prov=False armable=False (not_confirmed_bear)
- HIP-3 short evidence: discovered=34560 validated=34560 passing=455 eligible=32 best=61.1b best_fail=direction_ok,breadth_ok,regime_confounded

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
- Tradable slices: native **49/49** | hip3 **92/92**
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

- Latest scan 2027-01-01T20:02:27: errors=0 signals=106 regime_blocked=100
- this cycle: closed=0 new_signals=106 skipped=81 slot_full=19 slice_full=0 pair_held=6
- Action funnel: regime_blocked=100 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=6 | cluster_cap=0 | family_vetoed=0 | slot_full=19 | skipped=81
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 0, "pair_held": 6, "regime_blocked": 100, "skipped": 81, "slice_full": 0, "slot_full": 19})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=39 blocks=70
- aggregate_risk: ok open=7.0826 cap=169.1149 used=0.0472 remaining=161.1264 replayed=3 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
