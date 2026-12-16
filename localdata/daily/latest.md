# Breakwater daily print — 2026-12-16 14:19 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-16T12:35:28) | Mode: **readonly** | VALR equity: **333.79 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2436.21 ZAR** (seed 2000) | lifetime: **+436.21 ZAR** | closed: 733
- All-fills sizing equity: **2487.30 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 5 closed, **+4.64 ZAR**
- 7d: **+17.47 ZAR** | 30d: **+43.38 ZAR**

## 2b. Claimed vs realised

- Book: 143 slices (native 25 | hip3 118); validated pools: native 81 | hip3 518; book slices absent from pools: 52
  - absent: `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_bb_squeeze_20:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_donchian_break:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ema_cross_10_20:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_trend_neutral:1:SHORT:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_3:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_range_pos_20:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_ret_5:0:SHORT:h15` (hip3)
  - ... and 42 more
- Claimed edge (median mean_ret_costadj over 91 book slices present in the validated pools): +0.210% | at 142.15 ZAR mean notional/trade: +0.30 ZAR/trade
- Realised (733 real closes per lane_gate._is_real_close, net of fees): +0.60 ZAR/trade | sd 4.69 | SE 0.17
- Gap: +0.30 ZAR/trade | t = +1.71 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.393% over 25/25 slices (pool 81) ~ +0.55 ZAR | realised 683 closes +0.70 ZAR sd 4.68 SE 0.18 | gap +0.15 t +0.84 | NOT ESTABLISHED
- hip3: claimed median +0.128% over 66/118 slices (pool 518) ~ +0.21 ZAR | realised 50 closes -0.88 ZAR sd 4.69 SE 0.66 | gap -1.09 t -1.64 | NOT ESTABLISHED
- Ledger: 865 decision rows; 733 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 683 | wins: 349 | win%: 51.1 | P&L: **+480.20 ZAR** | today: +4.64 | 7d: +16.96 | 30d: +42.87
- By exit: target +516.3, trail_stop +446.0, horizon +103.2, max_bars +2.8, regime_shift -11.9, stop -576.2
- By entry regime (n/pnl): bull 133/+231.6, neutral 296/+222.0, bear 254/+26.6
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 86n +54.10; ETHUSDC 92n +26.57; SOLUSDC 85n +23.56
- Worst pairs: ZECUSDC 21n -31.24; PUMPUSDC 12n -15.42; ETHZAR 4n -14.36; UNIUSDC 17n -13.14; XMRUSDC 22n -9.71

### HIP3

- Closed: 50 | wins: 25 | win%: 50.0 | P&L: **-44.00 ZAR** | today: +0.00 | 7d: +0.51 | 30d: +0.51
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -1.0, stop -90.9
- By entry regime (n/pnl): neutral 15/+2.1, bear 15/-20.6, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22 1n/1w +3.61; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/1w +2.31; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13 1n/0w -2.96; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46
- Top pairs: PARA:IREN 2n +9.17; XYZ:STRC 8n +3.98; IO:NBIS 1n +3.61; XYZ:AAPL 1n +2.31; XYZ:COPPER 1n +1.36
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 8 open, stop-risk **52.02 ZAR**
  - LITUSDC SELL ntl=157 risk=12.42 bars=3 stop=2.3142750000000002125 peak=2.2119
  - BTCUSDC SELL ntl=249 risk=10.62 bars=1 stop=45576.75000000000015 peak=44058.0
  - ETHUSDC SELL ntl=247 risk=9.03 bars=23 stop=1452.249999999999915 peak=1421.7
  - SOLUSDC SELL ntl=247 risk=8.88 bars=23 stop=58.32599999999999710 peak=56.512
  - LTCUSDC SELL ntl=91 risk=6.22 bars=1 stop=43.94849999999999915 peak=41.584
  - DOGEUSDC SELL ntl=124 risk=4.85 bars=3 stop=0.0458130000000000015 peak=0.044103
  - XPLUSDC SELL ntl=81 risk=0.00 bars=46 stop=0.025069249999999998200 peak=0.026979
  - XRPUSDC SELL ntl=247 risk=0.00 bars=23 stop=0.7504125000000000400 peak=0.76045

- **HIP3**: 2 open, stop-risk **2.17 ZAR** | L0/S2
  - XYZ:BX SELL ntl=124 risk=2.17 bars=21 stop=111.935175 peak=110.53
  - IO:SNDK SELL ntl=98 risk=0.00 bars=45 stop=86.044999999999999800 peak=94.39

- HIP3 breaker: OK (cum -0.59R / peak +0.52R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **54.19 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **54.19 / 174.11 ZAR | 33.5% | ok**
- Remaining: 115.7528 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 94, "sizing_invalid": 0, "skipped": 94, "slice_full": 0, "slot_full": 0}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 3, "signals": 48, "sizing_invalid": 0, "skipped": 5, "slice_full": 0, "slot_full": 40}}
- Highest-risk: **LITUSDC** 12.4155 ZAR
- positions without bars: 0 | replayed: 10 | invalid: 0

## 6. Monitored books

- Native: 25 | HIP-3: 118
- Native top (by paper P&L):
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0102 n=9399 p=0.2596 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_vol_sma_ratio:2:SHORT:h12` edge=0.0012 n=10295 p=0.7182 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24:1:SHORT:h12` edge=0.0040 n=9530 p=0.0106 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_trend_strength_20:1:SHORT:h20` edge=0.0031 n=9887 p=0.6928 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_vol_of_vol:1:SHORT:h12` edge=0.0013 n=9369 p=0.6859 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ext_vs_ma_50:1:SHORT:h15` edge=0.0033 n=7673 p=0.8688 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_oi_chg_24:1:SHORT:h15` edge=0.0038 n=8211 p=0.5587 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_time_since_low_20:2:SHORT:h12` edge=0.0013 n=10112 p=0.8696 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_xyz_equity_c0:feat_bb_width_20:2:SHORT:h16` edge=0.0088 n=6469 p=0.3871 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_bb_squeeze_20:2:SHORT:h8` edge=0.0022 n=7104 p=0.0727 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_bb_width_20:0:LONG:h12` edge=0.0030 n=7367 p=0.7932 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_donchian_width_20:2:SHORT:h18` edge=0.0021 n=6604 p=0.0753 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_trend_strength_20:2:SHORT:h16` edge=0.0023 n=7517 p=0.1820 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_upper_dist:1:LONG:h12` edge=0.0010 n=7262 p=0.1016 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_dist:1:LONG:h10` edge=0.0010 n=7004 p=0.0890 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_equity_c0:feat_vwap_lower_dist:1:LONG:h10` edge=0.0009 n=6973 p=0.0815 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **50/50** | ghost rows: **636/50** | PnL: **-44.00 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-16T12:32:32.551703+00:00 | discovered 2248 | validated 81 | reg-confounded 1597 | hostile-unproven 26
- floors: "" | book: {"rows": 27, "by_status": {"monitored": 25, "decayed": 2}, "in_validated_pool": 27, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=81 eligible=253 best=236.5b best_fail=temporal_pass,breadth_ok
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=576 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_ext_vs_ma_10:L2S0:h15: mean=+32.5b t_no=2.00 folds=11110 mkt_corr=-0.25 dd=475b legs=12.8/12.0 QUALIFIES
  - feat_bb_width_20:L0S2:h12: mean=+25.4b t_no=2.54 folds=11111 mkt_corr=-0.38 dd=390b legs=13.8/10.3 fail=market_corr
  - feat_mean_rev_strength:L2S0:h12: mean=+6.2b t_no=2.36 folds=10101 mkt_corr=-0.21 dd=325b legs=12.9/11.1 fail=folds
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

- Label: **bear** | breadth bear=0.625 bull=0.25 neutral=0.125 | symbols=16
- confirmed_bear: **True** | confirmed_bull: **False** | flip: **True** | flipped_from: bear | consecutive_bear: 37 / bull 0
- as_of: 2026-12-16T12:01:26Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **True** | promote_env: ON
- candidates: 1120 | eligible: 834 | observations: 4710 | armable: **2535**
- Armable slices: feat_adx_14:1:SHORT:h12, feat_adx_14:1:SHORT:h20, feat_adx_14:2:SHORT:h24, feat_asia_range:0:SHORT:h12, feat_asia_range:0:SHORT:h20, feat_asia_range:0:SHORT:h24, feat_asia_vol:0:SHORT:h12, feat_asia_vol:0:SHORT:h20, feat_asia_vol:0:SHORT:h24, feat_atr_norm_ext:0:SHORT:h12, feat_atr_norm_ext:0:SHORT:h20, feat_atr_norm_ext:0:SHORT:h24, feat_atr_percent:2:SHORT:h12, feat_atr_percent:2:SHORT:h20, feat_atr_percent:2:SHORT:h24, feat_atr_ratio:2:SHORT:h12, feat_atr_ratio:2:SHORT:h15, feat_atr_ratio:2:SHORT:h20, feat_atr_ratio:2:SHORT:h24, feat_bb_pos_20:0:SHORT:h12, feat_bb_pos_20:0:SHORT:h20, feat_bb_pos_20:0:SHORT:h24, feat_bb_pos_20:1:SHORT:h12, feat_bb_squeeze_20:1:SHORT:h12, feat_bb_squeeze_20:1:SHORT:h15, feat_bb_squeeze_20:1:SHORT:h20, feat_bb_squeeze_20:1:SHORT:h24, feat_bb_squeeze_20:2:SHORT:h12, feat_bb_width_20:1:SHORT:h15, feat_bb_width_20:1:SHORT:h20, feat_bb_width_20:1:SHORT:h24, feat_bb_width_20:2:SHORT:h12, feat_bb_width_20:2:SHORT:h20, feat_bb_width_20:2:SHORT:h24, feat_book_imb_5:0:SHORT:h24, feat_book_imb_5:1:SHORT:h20, feat_book_imb_5:1:SHORT:h24, feat_book_imb_5:2:SHORT:h12, feat_book_imb_5:2:SHORT:h20, feat_book_imb_5:2:SHORT:h24, feat_book_imb_5@oi_hi:0:SHORT:h15, feat_book_imb_5@oi_hi:0:SHORT:h20, feat_book_imb_5@oi_hi:0:SHORT:h24, feat_book_imb_5@oi_hi:1:SHORT:h20, feat_book_imb_5@oi_hi:1:SHORT:h24, feat_book_imb_5@oi_hi:2:SHORT:h15, feat_book_imb_5@oi_hi:2:SHORT:h20, feat_book_imb_5@oi_lo:0:SHORT:h12, feat_book_imb_5@oi_lo:0:SHORT:h20, feat_book_imb_5@oi_lo:0:SHORT:h24, feat_book_imb_5@oi_lo:2:SHORT:h12, feat_book_imb_5@oi_lo:2:SHORT:h20, feat_book_imb_5@oi_lo:2:SHORT:h24, feat_buy_vol_ratio:1:SHORT:h12, feat_buy_vol_ratio:1:SHORT:h15, feat_buy_vol_ratio:1:SHORT:h20, feat_buy_vol_ratio:1:SHORT:h24, feat_cci_20:1:SHORT:h20, feat_cci_20:1:SHORT:h24, feat_close_pos_ma:0:SHORT:h12, feat_close_pos_ma:0:SHORT:h20, feat_close_pos_ma:0:SHORT:h24, feat_close_pos_ma:1:SHORT:h12, feat_close_pos_ma:1:SHORT:h20, feat_close_pos_ma:1:SHORT:h24, feat_close_pos_ma:2:SHORT:h20, feat_close_pos_ma:2:SHORT:h24, feat_close_position:1:SHORT:h12, feat_close_position:1:SHORT:h15, feat_close_position:1:SHORT:h20, feat_close_position:1:SHORT:h24, feat_donchian_break:0:SHORT:h12, feat_donchian_break:1:SHORT:h12, feat_donchian_break:1:SHORT:h20, feat_donchian_break:1:SHORT:h24, feat_donchian_width_20:0:SHORT:h15, feat_donchian_width_20:0:SHORT:h20, feat_donchian_width_20:0:SHORT:h24, feat_donchian_width_20:1:SHORT:h20, feat_donchian_width_20:1:SHORT:h24, feat_donchian_width_20:2:SHORT:h12, feat_donchian_width_20:2:SHORT:h20, feat_donchian_width_20:2:SHORT:h24, feat_ema_cross_10_20:0:SHORT:h12, feat_ema_cross_10_20:0:SHORT:h20, feat_ema_cross_10_20:0:SHORT:h24, feat_ema_cross_10_20:2:SHORT:h20, feat_ema_cross_10_20:2:SHORT:h24, feat_ext_strength:0:SHORT:h12, feat_ext_strength:0:SHORT:h20, feat_ext_strength:1:SHORT:h20, feat_ext_strength:2:SHORT:h20, feat_ext_strength:2:SHORT:h24, feat_ext_vs_ma_10:0:SHORT:h12, feat_ext_vs_ma_10:0:SHORT:h20, feat_ext_vs_ma_10:0:SHORT:h24, feat_ext_vs_ma_10:1:SHORT:h12, feat_ext_vs_ma_10:1:SHORT:h15, feat_ext_vs_ma_10:2:SHORT:h24, feat_ext_vs_ma_20:0:SHORT:h12, feat_ext_vs_ma_50:1:SHORT:h12, feat_ext_vs_ma_50:1:SHORT:h15, feat_ext_vs_ma_50:2:SHORT:h20, feat_ext_vs_ma_50:2:SHORT:h24, feat_funding_cum_24:1:SHORT:h12, feat_funding_cum_24:1:SHORT:h15, feat_funding_cum_24:1:SHORT:h20, feat_funding_cum_24:1:SHORT:h24, feat_funding_cum_24@oi_hi:1:SHORT:h12, feat_funding_cum_24@oi_hi:1:SHORT:h15, feat_funding_cum_24@oi_hi:1:SHORT:h20, feat_funding_cum_24@oi_hi:1:SHORT:h24, feat_funding_cum_24@oi_lo:0:SHORT:h20, feat_funding_cum_24@oi_lo:0:SHORT:h24, feat_funding_cum_24@oi_lo:1:SHORT:h12, feat_funding_cum_24@oi_lo:1:SHORT:h15, feat_funding_cum_24@oi_lo:1:SHORT:h20, feat_funding_cum_24@oi_lo:1:SHORT:h24, feat_funding_cum_24@oi_mid:1:SHORT:h12, feat_funding_cum_24@oi_mid:1:SHORT:h15, feat_funding_cum_24@oi_mid:1:SHORT:h20, feat_funding_cum_24@oi_mid:2:SHORT:h12, feat_funding_cum_24@oi_mid:2:SHORT:h15, feat_funding_cum_24@oi_mid:2:SHORT:h20, feat_funding_cum_24@oi_mid:2:SHORT:h24, feat_funding_rate:0:SHORT:h12, feat_funding_rate:0:SHORT:h20, feat_funding_rate:0:SHORT:h24, feat_funding_rate@oi_hi:0:SHORT:h15, feat_funding_rate@oi_hi:0:SHORT:h20, feat_funding_rate@oi_hi:0:SHORT:h24, feat_funding_rate@oi_hi:1:SHORT:h12, feat_funding_rate@oi_hi:1:SHORT:h15, feat_funding_rate@oi_hi:1:SHORT:h20, feat_funding_rate@oi_hi:1:SHORT:h24, feat_funding_rate@oi_lo:0:SHORT:h12, feat_funding_rate@oi_lo:0:SHORT:h15, feat_funding_rate@oi_lo:0:SHORT:h20, feat_funding_rate@oi_lo:0:SHORT:h24, feat_funding_rate@oi_mid:1:SHORT:h12, feat_funding_rate@oi_mid:1:SHORT:h15, feat_funding_rate@oi_mid:1:SHORT:h20, feat_funding_rate@oi_mid:1:SHORT:h24, feat_gap:0:SHORT:h12, feat_gap:0:SHORT:h15, feat_gap:0:SHORT:h20, feat_gap:0:SHORT:h24, feat_gap_fill_ratio:0:SHORT:h12, feat_gap_fill_ratio:0:SHORT:h20, feat_gap_fill_ratio:0:SHORT:h24, feat_hl_range:1:SHORT:h12, feat_hl_range:2:SHORT:h12, feat_hl_range:2:SHORT:h20, feat_hl_range:2:SHORT:h24, feat_hour_utc:1:SHORT:h20, feat_hour_utc:1:SHORT:h24, feat_intraday_mom:0:SHORT:h12, feat_intraday_mom:1:SHORT:h12, feat_intraday_mom:1:SHORT:h15, feat_intraday_mom:1:SHORT:h20, feat_intraday_mom:1:SHORT:h24, feat_kc_width:2:SHORT:h12, feat_kc_width:2:SHORT:h20, feat_kc_width:2:SHORT:h24, feat_keltner_pos:0:SHORT:h12, feat_keltner_pos:0:SHORT:h15, feat_keltner_pos:1:SHORT:h12, feat_keltner_pos:2:SHORT:h24, feat_macd_12_26:0:SHORT:h12, feat_macd_12_26:0:SHORT:h15, feat_macd_12_26:0:SHORT:h20, feat_macd_12_26:0:SHORT:h24, feat_macd_12_26:2:SHORT:h12, feat_macd_12_26:2:SHORT:h20, feat_macd_12_26:2:SHORT:h24, feat_mean_rev_strength:2:SHORT:h12, feat_mean_rev_strength:2:SHORT:h20, feat_mean_rev_strength:2:SHORT:h24, feat_oi_chg_24:1:SHORT:h12, feat_oi_chg_24:1:SHORT:h15, feat_oi_chg_24:1:SHORT:h20, feat_oi_chg_24:1:SHORT:h24, feat_oi_chg_24:2:SHORT:h20, feat_oi_chg_24:2:SHORT:h24, feat_oi_chg_24@oi_hi:1:SHORT:h12, feat_oi_chg_24@oi_hi:1:SHORT:h15, feat_oi_chg_24@oi_hi:1:SHORT:h20, feat_oi_chg_24@oi_hi:1:SHORT:h24, feat_oi_chg_24@oi_lo:0:SHORT:h12, feat_oi_chg_24@oi_lo:0:SHORT:h20, feat_oi_chg_24@oi_lo:0:SHORT:h24, feat_oi_chg_24@oi_mid:1:SHORT:h12, feat_oi_chg_24@oi_mid:1:SHORT:h15, feat_oi_chg_24@oi_mid:1:SHORT:h20, feat_oi_chg_24@oi_mid:1:SHORT:h24, feat_oi_ret_div:1:SHORT:h12, feat_oi_ret_div@oi_hi:0:SHORT:h12, feat_oi_ret_div@oi_hi:0:SHORT:h15, feat_oi_ret_div@oi_hi:0:SHORT:h20, feat_oi_ret_div@oi_hi:0:SHORT:h24, feat_oi_ret_div@oi_hi:1:SHORT:h15, feat_oi_ret_div@oi_hi:1:SHORT:h20, feat_oi_ret_div@oi_hi:1:SHORT:h24, feat_oi_ret_div@oi_lo:2:SHORT:h12, feat_oi_ret_div@oi_lo:2:SHORT:h15, feat_oi_ret_div@oi_lo:2:SHORT:h20, feat_oi_ret_div@oi_lo:2:SHORT:h24, feat_oi_ret_div@oi_mid:1:SHORT:h12, feat_oi_ret_div@oi_mid:1:SHORT:h15, feat_oi_ret_div@oi_mid:1:SHORT:h20, feat_oi_ret_div@oi_mid:1:SHORT:h24, feat_overnight_ret:0:SHORT:h12, feat_overnight_ret:0:SHORT:h20, feat_overnight_ret:0:SHORT:h24, feat_overnight_ret:1:SHORT:h12, feat_overnight_ret:1:SHORT:h15, feat_overnight_ret:1:SHORT:h20, feat_overnight_ret:1:SHORT:h24, feat_premium:1:SHORT:h12, feat_premium:1:SHORT:h15, feat_premium:1:SHORT:h20, feat_premium:1:SHORT:h24, feat_premium:2:SHORT:h12, feat_premium:2:SHORT:h15, feat_premium:2:SHORT:h20, feat_premium:2:SHORT:h24, feat_premium@oi_hi:0:SHORT:h15, feat_premium@oi_hi:1:SHORT:h12, feat_premium@oi_hi:1:SHORT:h15, feat_premium@oi_hi:1:SHORT:h20, feat_premium@oi_hi:1:SHORT:h24, feat_premium@oi_hi:2:SHORT:h12, feat_premium@oi_hi:2:SHORT:h15, feat_premium@oi_hi:2:SHORT:h20, feat_premium@oi_hi:2:SHORT:h24, feat_premium@oi_lo:0:SHORT:h12, feat_premium@oi_lo:0:SHORT:h20, feat_premium@oi_lo:0:SHORT:h24, feat_premium@oi_lo:1:SHORT:h12, feat_premium@oi_lo:1:SHORT:h15, feat_premium@oi_mid:1:SHORT:h12, feat_premium@oi_mid:1:SHORT:h15, feat_premium@oi_mid:1:SHORT:h20, feat_premium@oi_mid:1:SHORT:h24, feat_premium@oi_mid:2:SHORT:h12, feat_premium@oi_mid:2:SHORT:h15, feat_premium@oi_mid:2:SHORT:h20, feat_premium@oi_mid:2:SHORT:h24, feat_price_accel:0:SHORT:h12, feat_price_accel:0:SHORT:h20, feat_price_accel:0:SHORT:h24, feat_price_accel:1:SHORT:h15, feat_price_accel:1:SHORT:h20, feat_price_accel:1:SHORT:h24, feat_price_accel:2:SHORT:h12, feat_price_roc_5:0:SHORT:h12, feat_price_roc_5:0:SHORT:h20, feat_price_roc_5:0:SHORT:h24, feat_price_roc_5:1:SHORT:h15, feat_price_roc_5:1:SHORT:h20, feat_price_roc_5:2:SHORT:h24, feat_range_expansion:0:SHORT:h12, feat_range_expansion:1:SHORT:h20, feat_range_expansion:1:SHORT:h24, feat_range_expansion:2:SHORT:h20, feat_range_expansion:2:SHORT:h24, feat_range_pos_20:0:SHORT:h12, feat_range_pos_20:0:SHORT:h20, feat_range_pos_20:0:SHORT:h24, feat_range_pos_50:0:SHORT:h12, feat_range_pos_50:0:SHORT:h15, feat_range_pos_50:0:SHORT:h20, feat_range_pos_50:0:SHORT:h24, feat_range_pos_50:1:SHORT:h12, feat_range_pos_50:1:SHORT:h20, feat_range_pos_50:1:SHORT:h24, feat_realized_vol_20:2:SHORT:h12, feat_realized_vol_20:2:SHORT:h15, feat_realized_vol_20:2:SHORT:h20, feat_realized_vol_20:2:SHORT:h24, feat_ret_10:0:SHORT:h12, feat_ret_10:0:SHORT:h15, feat_ret_10:0:SHORT:h20, feat_ret_10:0:SHORT:h24, feat_ret_10:2:SHORT:h20, feat_ret_10:2:SHORT:h24, feat_ret_1:0:SHORT:h12, feat_ret_1:0:SHORT:h20, feat_ret_1:0:SHORT:h24, feat_ret_1:2:SHORT:h20, feat_ret_20:1:SHORT:h15, feat_ret_20:1:SHORT:h20, feat_ret_20:2:SHORT:h20, feat_ret_20:2:SHORT:h24, feat_ret_3:0:SHORT:h12, feat_ret_3:0:SHORT:h20, feat_ret_3:0:SHORT:h24, feat_ret_3:1:SHORT:h15, feat_ret_3:1:SHORT:h20, feat_ret_3:1:SHORT:h24, feat_ret_3:2:SHORT:h24, feat_ret_5:0:SHORT:h12, feat_ret_5:0:SHORT:h20, feat_ret_5:0:SHORT:h24, feat_ret_5:1:SHORT:h15, feat_ret_5:1:SHORT:h20, feat_ret_5:2:SHORT:h24, feat_ret_autocorr:1:SHORT:h12, feat_ret_autocorr:1:SHORT:h15, feat_ret_autocorr:1:SHORT:h20, feat_ret_autocorr:1:SHORT:h24, feat_ret_autocorr:2:SHORT:h12, feat_ret_autocorr:2:SHORT:h20, feat_ret_autocorr:2:SHORT:h24, feat_ret_sign_streak:0:SHORT:h12, feat_ret_sign_streak:0:SHORT:h20, feat_ret_sign_streak:0:SHORT:h24, feat_ret_sign_streak:1:SHORT:h12, feat_ret_sign_streak:1:SHORT:h20, feat_ret_sign_streak:2:SHORT:h20, feat_ret_sign_streak:2:SHORT:h24, feat_ret_vol:1:SHORT:h20, feat_ret_vol:1:SHORT:h24, feat_ret_vol:2:SHORT:h20, feat_ret_vol:2:SHORT:h24, feat_rsi_14:0:SHORT:h12, feat_rsi_14:0:SHORT:h15, feat_rsi_14:0:SHORT:h20, feat_rsi_14:0:SHORT:h24, feat_rsi_14:2:SHORT:h20, feat_rsi_14:2:SHORT:h24, feat_rsi_21:0:SHORT:h12, feat_rsi_21:0:SHORT:h15, feat_rsi_21:0:SHORT:h20, feat_rsi_21:0:SHORT:h24, feat_rsi_21:2:SHORT:h20, feat_rsi_21:2:SHORT:h24, feat_rsi_7:0:SHORT:h12, feat_rsi_7:0:SHORT:h20, feat_rsi_7:0:SHORT:h24, feat_rsi_7:2:SHORT:h20, feat_rsi_7:2:SHORT:h24, feat_rsi_divergence:0:SHORT:h12, feat_rsi_divergence:0:SHORT:h15, feat_rsi_divergence:0:SHORT:h20, feat_rsi_divergence:0:SHORT:h24, feat_session_mom:0:SHORT:h12, feat_session_mom:0:SHORT:h15, feat_session_mom:0:SHORT:h20, feat_session_mom:0:SHORT:h24, feat_session_mom:1:SHORT:h12, feat_session_mom:1:SHORT:h20, feat_session_mom:1:SHORT:h24, feat_squeeze:1:SHORT:h24, feat_squeeze:2:SHORT:h12, feat_squeeze:2:SHORT:h20, feat_squeeze:2:SHORT:h24, feat_stoch_d_14:0:SHORT:h12, feat_stoch_d_14:0:SHORT:h20, feat_stoch_d_14:1:SHORT:h12, feat_stoch_d_14:1:SHORT:h20, feat_stoch_d_14:1:SHORT:h24, feat_stoch_k_14:0:SHORT:h12, feat_stoch_k_14:0:SHORT:h15, feat_stoch_k_14:0:SHORT:h20, feat_stoch_k_14:0:SHORT:h24, feat_stoch_k_14:1:SHORT:h12, feat_time_since_high_20:1:SHORT:h12, feat_time_since_high_20:1:SHORT:h20, feat_time_since_high_20:1:SHORT:h24, feat_time_since_low_20:2:SHORT:h12, feat_time_since_low_20:2:SHORT:h15, feat_time_since_low_20:2:SHORT:h20, feat_time_since_low_20:2:SHORT:h24, feat_trend_neutral:0:SHORT:h12, feat_trend_neutral:0:SHORT:h20, feat_trend_neutral:0:SHORT:h24, feat_trend_slope_20:0:SHORT:h12, feat_trend_slope_20:2:SHORT:h20, feat_trend_slope_20:2:SHORT:h24, feat_trend_strength_20:1:SHORT:h12, feat_trend_strength_20:1:SHORT:h15, feat_trend_strength_20:1:SHORT:h20, feat_trend_strength_20:1:SHORT:h24, feat_trend_strength_20:2:SHORT:h20, feat_trend_strength_20:2:SHORT:h24, feat_vol_breakout:0:SHORT:h12, feat_vol_breakout:0:SHORT:h20, feat_vol_breakout:0:SHORT:h24, feat_vol_breakout:2:SHORT:h20, feat_vol_breakout:2:SHORT:h24, feat_vol_breakout_strength:1:SHORT:h12, feat_vol_breakout_strength:1:SHORT:h24, feat_vol_breakout_strength:2:SHORT:h12, feat_vol_breakout_strength:2:SHORT:h20, feat_vol_breakout_strength:2:SHORT:h24, feat_vol_contraction:1:SHORT:h15, feat_vol_contraction:1:SHORT:h20, feat_vol_contraction:1:SHORT:h24, feat_vol_contraction:2:SHORT:h12, feat_vol_of_vol:2:SHORT:h12, feat_vol_of_vol:2:SHORT:h20, feat_vol_of_vol:2:SHORT:h24, feat_vol_regime:1:SHORT:h15, feat_vol_regime:1:SHORT:h20, feat_vol_regime:1:SHORT:h24, feat_vol_regime:2:SHORT:h12, feat_vol_roc_20:0:SHORT:h24, feat_vol_roc_20:2:SHORT:h12, feat_vol_roc_20:2:SHORT:h15, feat_vol_roc_20:2:SHORT:h20, feat_vol_roc_20:2:SHORT:h24, feat_vol_sma_ratio:1:SHORT:h20, feat_vol_sma_ratio:1:SHORT:h24, feat_vol_sma_ratio:2:SHORT:h12, feat_vol_sma_ratio:2:SHORT:h15, feat_vol_sma_ratio:2:SHORT:h20, feat_vol_sma_ratio:2:SHORT:h24, feat_vol_trend:2:SHORT:h12, feat_vol_trend:2:SHORT:h15, feat_vol_trend:2:SHORT:h20, feat_vol_trend:2:SHORT:h24, feat_vwap_dist:0:SHORT:h12, feat_vwap_dist:1:SHORT:h20, feat_vwap_dist:1:SHORT:h24, feat_vwap_lower_dist:0:SHORT:h12, feat_vwap_lower_dist:1:SHORT:h15, feat_vwap_lower_dist:1:SHORT:h20, feat_vwap_lower_dist:1:SHORT:h24, feat_vwap_upper_dist:0:SHORT:h12, feat_vwap_upper_dist:1:SHORT:h20, feat_vwap_upper_dist:1:SHORT:h24, feat_williams_r_14:1:SHORT:h12, feat_williams_r_14:2:SHORT:h12, feat_williams_r_14:2:SHORT:h15, feat_williams_r_14:2:SHORT:h20, feat_williams_r_14:2:SHORT:h24, feat_zscore_20:0:SHORT:h12, feat_zscore_20:0:SHORT:h20, feat_zscore_20:0:SHORT:h24, feat_zscore_20:1:SHORT:h12
- Armable pairs: BTCUSDC, DOGEUSDC, ENAUSDC, ETHUSDC, HYPEUSDC, LITUSDC, LTCUSDC, NEARUSDC, PUMPUSDC, SOLUSDC, STRKUSDC, VVVUSDC, XMRUSDC, XPLUSDC, XRPUSDC, ZECUSDC
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=140.7b n=740 breadth=4 validated=False prov=False armable=True (ok)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=133.7b n=2216 breadth=13 validated=True prov=False armable=True (ok)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=126.7b n=1442 breadth=12 validated=False prov=False armable=True (ok)
  - `feat_squeeze:2:SHORT:h24` edge=125.5b n=12719 breadth=40 validated=True prov=False armable=True (ok)
  - `feat_atr_ratio:2:SHORT:h24` edge=123.5b n=9372 breadth=40 validated=False prov=False armable=True (ok)
  - `feat_time_since_high_20:2:SHORT:h24` edge=123.1b n=102 breadth=1 validated=False prov=False armable=False (too_few_rows)
- HIP-3 short evidence: discovered=29856 validated=29856 passing=355 eligible=567 best=202.2b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **GREEN** | closed=20 pnl=+19.77 | frozen=NO
- HIP-3 lane: **RED** | closed=20 pnl=-46.90 | frozen=YES
- Frozen lanes: hip3
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 2
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **24/25** | hip3 **118/118**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 66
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
  - `hip3_para_equity_c0:feat_ret_20:2:SHORT:h21` lane_not_green
  - `hip3_para_equity_c0:feat_ret_vol:2:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20` lane_not_green
  - `hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11` lane_not_green
  - `hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20` lane_not_green
  - `hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23` lane_not_green

## 13. Signal activity

- Latest scan 2026-12-16T12:04:48: errors=0 signals=142 regime_blocked=1567
- this cycle: closed=0 new_signals=142 skipped=99 slot_full=40 slice_full=0 pair_held=3
- Action funnel: regime_blocked=1567 | lane_gate_blocked=0 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=3 | cluster_cap=0 | family_vetoed=94 | slot_full=40 | skipped=99
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 94, "lane_gate_blocked": 0, "pair_held": 3, "regime_blocked": 1567, "skipped": 99, "slice_full": 0, "slot_full": 40})
- green_gate: native_green=True hip3_green=False frozen=hip3 islands=2 blocks=66
- aggregate_risk: ok open=54.1934 cap=174.1110 used=0.3352 remaining=115.7528 replayed=10 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
