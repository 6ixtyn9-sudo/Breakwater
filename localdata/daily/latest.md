# Breakwater daily print — 2026-12-15 12:39 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-15T12:35:30) | Mode: **readonly** | VALR equity: **316.21 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2407.07 ZAR** (seed 2000) | lifetime: **+407.07 ZAR** | closed: 719
- All-fills sizing equity: **2458.16 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 3 closed, **+9.91 ZAR**
- 7d: **-29.31 ZAR** | 30d: **+14.24 ZAR**

## 2b. Claimed vs realised

- Book: 124 slices (native 63 | hip3 61); validated pools: native 224 | hip3 442; book slices absent from pools: 23
  - absent: `hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h8` (hip3)
  - absent: `hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h22` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_close_pos_ma:1:SHORT:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_kc_width:0:SHORT:h23` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_vol_roc_20:2:SHORT:h18` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_donchian_width_20:2:SHORT:h13` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_vol_regime:1:SHORT:h12` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_vol_contraction:1:SHORT:h12` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_trend_neutral:2:LONG:h6` (hip3)
  - ... and 13 more
- Claimed edge (median mean_ret_costadj over 101 book slices present in the validated pools): +0.430% | at 142.54 ZAR mean notional/trade: +0.61 ZAR/trade
- Realised (719 real closes per lane_gate._is_real_close, net of fees): +0.57 ZAR/trade | sd 4.71 | SE 0.18
- Gap: -0.05 ZAR/trade | t = -0.27 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.614% over 63/63 slices (pool 224) ~ +0.86 ZAR | realised 672 closes +0.68 ZAR sd 4.70 SE 0.18 | gap -0.19 t -1.04 | NOT ESTABLISHED
- hip3: claimed median +0.157% over 38/61 slices (pool 442) ~ +0.26 ZAR | realised 47 closes -1.00 ZAR sd 4.76 SE 0.69 | gap -1.26 t -1.82 | NOT ESTABLISHED
- Ledger: 851 decision rows; 719 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 672 | wins: 341 | win%: 50.7 | P&L: **+454.02 ZAR** | today: +9.91 | 7d: -26.86 | 30d: +16.69
- By exit: target +516.3, trail_stop +420.7, horizon +102.3, max_bars +2.8, regime_shift -11.9, stop -576.2
- By entry regime (n/pnl): bull 132/+223.8, neutral 294/+214.1, bear 246/+16.0
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 85n +49.91; SOLUSDC 84n +22.24; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 20n -29.88; DOGEUSDC 20n -16.39; PUMPUSDC 12n -15.42; ETHZAR 4n -14.36; UNIUSDC 17n -13.14

### HIP3

- Closed: 47 | wins: 23 | win%: 48.9 | P&L: **-46.95 ZAR** | today: +0.00 | 7d: -2.45 | 30d: -2.45
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -87.9
- By entry regime (n/pnl): neutral 14/-1.5, bear 13/-20.0, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/0w -2.45
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 10 open, stop-risk **16.96 ZAR**
  - NEARUSDC SELL ntl=90 risk=6.12 bars=13 stop=2.445650000000000145 peak=2.3351
  - BTCUSDC SELL ntl=123 risk=5.85 bars=1 stop=47453.00 peak=45571.0
  - BNBUSDC SELL ntl=122 risk=4.99 bars=3 stop=440.5975000000000220 peak=430.59
  - ETHUSDC SELL ntl=123 risk=0.00 bars=27 stop=1393.79999999999991250 peak=1474.7
  - DOGEUSDC SELL ntl=123 risk=0.00 bars=27 stop=0.0454817499999999995450 peak=0.047837
  - XRPUSDC SELL ntl=123 risk=0.00 bars=26 stop=0.75286749999999991750 peak=0.77996
  - TRUMPUSDC SELL ntl=88 risk=0.00 bars=25 stop=0.77308500000000003600 peak=0.85154
  - SOLUSDC SELL ntl=123 risk=0.00 bars=23 stop=56.43200 peak=58.155
  - XPLUSDC SELL ntl=81 risk=0.00 bars=22 stop=0.025823249999999998200 peak=0.026979
  - TAOUSDC SELL ntl=100 risk=0.00 bars=19 stop=150.70000000000001600 peak=154.3

- **HIP3**: 3 open, stop-risk **8.29 ZAR** | L0/S3
  - IO:NBIS SELL ntl=100 risk=6.14 bars=21 stop=94.84699999999999445 peak=89.521
  - XYZ:AAPL SELL ntl=123 risk=2.15 bars=20 stop=342.816100 peak=337.49
  - IO:SNDK SELL ntl=98 risk=0.00 bars=21 stop=91.324999999999999800 peak=94.39

- HIP3 breaker: OK (cum -1.14R / peak +0.00R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **25.25 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **25.25 / 172.07 ZAR | 16.7% | ok**
- Remaining: 143.2779 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 56, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 56}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 4, "signals": 45, "sizing_invalid": 0, "skipped": 1, "slice_full": 0, "slot_full": 40}}
- Highest-risk: **IO:NBIS** 6.1429 ZAR
- positions without bars: 0 | replayed: 13 | invalid: 0

## 6. Monitored books

- Native: 63 | HIP-3: 61
- Native top (by paper P&L):
  - `feat_trend_neutral:0:SHORT:h24` edge=0.0071 n=19045 p=0.5517 src=validated_walk_forward unproven=False paper=5n/+24.80
  - `feat_premium:2:SHORT:h24` edge=0.0102 n=7334 p=0.0294 src=validated_walk_forward unproven=False paper=5n/+20.06
  - `feat_oi_ret_div:2:SHORT:h24` edge=0.0022 n=9017 p=0.7017 src=validated_walk_forward unproven=False paper=4n/+4.67
  - `feat_rsi_21:0:SHORT:h15` edge=0.0061 n=9129 p=0.7477 src=validated_walk_forward unproven=False paper=5n/+3.35
  - `feat_oi_chg_24:2:SHORT:h20` edge=0.0025 n=11321 p=0.6832 src=validated_walk_forward unproven=False paper=1n/+2.26
  - `feat_ext_vs_ma_50:2:SHORT:h24` edge=0.0033 n=12092 p=0.6301 src=validated_walk_forward unproven=False paper=7n/+1.39
  - `feat_stoch_k_14:0:SHORT:h15` edge=0.0083 n=9940 p=0.9517 src=validated_walk_forward unproven=False paper=1n/+1.26
  - `feat_bb_width_20:2:SHORT:h24` edge=0.0100 n=11443 p=0.3243 src=validated_walk_forward unproven=False paper=1n/+1.24
- HIP-3 top (by paper P&L):
  - `hip3_para_equity_c0:feat_ret_autocorr:2:SHORT:h13` edge=0.0077 n=414 p=0.1761 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0033 n=1349 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_bb_squeeze_20:0:SHORT:h15` edge=0.0026 n=1399 p=0.0045 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_range_pos_50:1:SHORT:h15` edge=0.0025 n=1026 p=0.4373 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` edge=0.0020 n=1268 p=0.5001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ext_vs_ma_10:0:SHORT:h15` edge=0.0019 n=1311 p=0.0171 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0018 n=1300 p=0.1977 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_stoch_k_14:1:SHORT:h15` edge=0.0017 n=1195 p=0.2562 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **47/50** | ghost rows: **575/50** | PnL: **-46.95 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-15T12:33:19.915346+00:00 | discovered 2248 | validated 224 | reg-confounded 891 | hostile-unproven 18
- floors: "" | book: {"rows": 65, "by_status": {"monitored": 63, "decayed": 2}, "in_validated_pool": 65, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1124 validated=1124 passing=224 eligible=613 best=157.4b best_fail=direction_ok,alpha<=0
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=2 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_oi_ret_div:L0S2:h12: mean=+11.7b t_no=2.43 folds=10111 mkt_corr=-0.23 dd=438b legs=13.4/12.6 QUALIFIES
  - feat_realized_vol_20:L0S2:h12: mean=+42.6b t_no=2.11 folds=11110 mkt_corr=-0.22 dd=329b legs=14.8/8.9 QUALIFIES
  - feat_vol_breakout_strength:L0S2:h15: mean=+12.5b t_no=2.59 folds=01110 mkt_corr=-0.40 dd=317b legs=12.2/12.5 fail=folds,market_corr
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

- Label: **bear** | breadth bear=0.5882 bull=0.1176 neutral=0.2941 | symbols=17
- confirmed_bear: **True** | confirmed_bull: **False** | flip: **True** | flipped_from: bear | consecutive_bear: 14 / bull 0
- as_of: 2026-12-15T12:35:30Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **True** | promote_env: ON
- candidates: 1124 | eligible: 947 | observations: 5567 | armable: **4683**
- Armable slices: feat_adx_14:1:SHORT:h12, feat_adx_14:1:SHORT:h15, feat_adx_14:1:SHORT:h20, feat_adx_14:1:SHORT:h24, feat_adx_14:2:SHORT:h12, feat_adx_14:2:SHORT:h15, feat_adx_14:2:SHORT:h20, feat_adx_14:2:SHORT:h24, feat_asia_range:0:SHORT:h12, feat_asia_range:0:SHORT:h15, feat_asia_range:0:SHORT:h20, feat_asia_range:0:SHORT:h24, feat_asia_vol:0:SHORT:h12, feat_asia_vol:0:SHORT:h15, feat_asia_vol:0:SHORT:h20, feat_asia_vol:0:SHORT:h24, feat_atr_norm_ext:0:SHORT:h12, feat_atr_norm_ext:0:SHORT:h15, feat_atr_norm_ext:0:SHORT:h20, feat_atr_norm_ext:0:SHORT:h24, feat_atr_norm_ext:1:SHORT:h12, feat_atr_norm_ext:1:SHORT:h15, feat_atr_norm_ext:1:SHORT:h20, feat_atr_norm_ext:1:SHORT:h24, feat_atr_norm_ext:2:SHORT:h20, feat_atr_norm_ext:2:SHORT:h24, feat_atr_percent:1:SHORT:h12, feat_atr_percent:1:SHORT:h15, feat_atr_percent:2:SHORT:h12, feat_atr_percent:2:SHORT:h15, feat_atr_percent:2:SHORT:h20, feat_atr_percent:2:SHORT:h24, feat_atr_ratio:2:SHORT:h12, feat_atr_ratio:2:SHORT:h15, feat_atr_ratio:2:SHORT:h20, feat_atr_ratio:2:SHORT:h24, feat_bb_pos_20:1:SHORT:h12, feat_bb_pos_20:1:SHORT:h15, feat_bb_pos_20:1:SHORT:h20, feat_bb_pos_20:1:SHORT:h24, feat_bb_pos_20:2:SHORT:h20, feat_bb_pos_20:2:SHORT:h24, feat_bb_squeeze_20:0:SHORT:h15, feat_bb_squeeze_20:0:SHORT:h20, feat_bb_squeeze_20:0:SHORT:h24, feat_bb_squeeze_20:1:SHORT:h12, feat_bb_squeeze_20:1:SHORT:h15, feat_bb_squeeze_20:1:SHORT:h20, feat_bb_squeeze_20:1:SHORT:h24, feat_bb_squeeze_20:2:SHORT:h12, feat_bb_squeeze_20:2:SHORT:h24, feat_bb_width_20:1:SHORT:h15, feat_bb_width_20:1:SHORT:h20, feat_bb_width_20:1:SHORT:h24, feat_bb_width_20:2:SHORT:h12, feat_bb_width_20:2:SHORT:h15, feat_bb_width_20:2:SHORT:h20, feat_bb_width_20:2:SHORT:h24, feat_book_imb_5:0:SHORT:h12, feat_book_imb_5:0:SHORT:h15, feat_book_imb_5:0:SHORT:h20, feat_book_imb_5:0:SHORT:h24, feat_book_imb_5:1:SHORT:h12, feat_book_imb_5:1:SHORT:h15, feat_book_imb_5:1:SHORT:h20, feat_book_imb_5:1:SHORT:h24, feat_book_imb_5:2:SHORT:h12, feat_book_imb_5:2:SHORT:h15, feat_book_imb_5:2:SHORT:h20, feat_book_imb_5:2:SHORT:h24, feat_book_imb_5@oi_hi:0:SHORT:h12, feat_book_imb_5@oi_hi:0:SHORT:h15, feat_book_imb_5@oi_hi:0:SHORT:h20, feat_book_imb_5@oi_hi:0:SHORT:h24, feat_book_imb_5@oi_hi:1:SHORT:h12, feat_book_imb_5@oi_hi:1:SHORT:h15, feat_book_imb_5@oi_hi:1:SHORT:h20, feat_book_imb_5@oi_hi:1:SHORT:h24, feat_book_imb_5@oi_hi:2:SHORT:h12, feat_book_imb_5@oi_hi:2:SHORT:h15, feat_book_imb_5@oi_hi:2:SHORT:h20, feat_book_imb_5@oi_hi:2:SHORT:h24, feat_book_imb_5@oi_lo:0:SHORT:h12, feat_book_imb_5@oi_lo:0:SHORT:h15, feat_book_imb_5@oi_lo:0:SHORT:h20, feat_book_imb_5@oi_lo:0:SHORT:h24, feat_book_imb_5@oi_lo:1:SHORT:h12, feat_book_imb_5@oi_lo:1:SHORT:h15, feat_book_imb_5@oi_lo:1:SHORT:h20, feat_book_imb_5@oi_lo:1:SHORT:h24, feat_book_imb_5@oi_lo:2:SHORT:h12, feat_book_imb_5@oi_lo:2:SHORT:h15, feat_book_imb_5@oi_lo:2:SHORT:h20, feat_book_imb_5@oi_lo:2:SHORT:h24, feat_book_imb_5@oi_mid:1:SHORT:h24, feat_buy_vol_ratio:0:SHORT:h12, feat_buy_vol_ratio:0:SHORT:h15, feat_buy_vol_ratio:0:SHORT:h20, feat_buy_vol_ratio:0:SHORT:h24, feat_buy_vol_ratio:1:SHORT:h12, feat_buy_vol_ratio:1:SHORT:h15, feat_buy_vol_ratio:1:SHORT:h20, feat_buy_vol_ratio:1:SHORT:h24, feat_buy_vol_ratio:2:SHORT:h20, feat_cci_20:1:SHORT:h12, feat_cci_20:1:SHORT:h15, feat_cci_20:1:SHORT:h20, feat_cci_20:1:SHORT:h24, feat_close_pos_ma:0:SHORT:h12, feat_close_pos_ma:0:SHORT:h15, feat_close_pos_ma:0:SHORT:h20, feat_close_pos_ma:0:SHORT:h24, feat_close_pos_ma:1:SHORT:h12, feat_close_pos_ma:1:SHORT:h15, feat_close_pos_ma:1:SHORT:h20, feat_close_pos_ma:1:SHORT:h24, feat_close_pos_ma:2:SHORT:h20, feat_close_pos_ma:2:SHORT:h24, feat_close_position:0:SHORT:h12, feat_close_position:0:SHORT:h15, feat_close_position:0:SHORT:h20, feat_close_position:0:SHORT:h24, feat_close_position:1:SHORT:h12, feat_close_position:1:SHORT:h15, feat_close_position:1:SHORT:h20, feat_close_position:1:SHORT:h24, feat_close_position:2:SHORT:h20, feat_donchian_break:0:SHORT:h12, feat_donchian_break:0:SHORT:h15, feat_donchian_break:1:SHORT:h12, feat_donchian_break:1:SHORT:h15, feat_donchian_break:1:SHORT:h20, feat_donchian_break:1:SHORT:h24, feat_donchian_width_20:0:SHORT:h12, feat_donchian_width_20:0:SHORT:h15, feat_donchian_width_20:0:SHORT:h20, feat_donchian_width_20:0:SHORT:h24, feat_donchian_width_20:1:SHORT:h12, feat_donchian_width_20:1:SHORT:h15, feat_donchian_width_20:1:SHORT:h20, feat_donchian_width_20:1:SHORT:h24, feat_donchian_width_20:2:SHORT:h12, feat_donchian_width_20:2:SHORT:h15, feat_donchian_width_20:2:SHORT:h20, feat_donchian_width_20:2:SHORT:h24, feat_ema_cross_10_20:0:SHORT:h12, feat_ema_cross_10_20:0:SHORT:h15, feat_ema_cross_10_20:0:SHORT:h20, feat_ema_cross_10_20:0:SHORT:h24, feat_ema_cross_10_20:2:SHORT:h15, feat_ema_cross_10_20:2:SHORT:h20, feat_ema_cross_10_20:2:SHORT:h24, feat_ext_strength:0:SHORT:h12, feat_ext_strength:0:SHORT:h15, feat_ext_strength:0:SHORT:h20, feat_ext_strength:0:SHORT:h24, feat_ext_strength:1:SHORT:h15, feat_ext_strength:1:SHORT:h20, feat_ext_strength:1:SHORT:h24, feat_ext_strength:2:SHORT:h15, feat_ext_strength:2:SHORT:h20, feat_ext_strength:2:SHORT:h24, feat_ext_vs_ma_10:1:SHORT:h12, feat_ext_vs_ma_10:1:SHORT:h15, feat_ext_vs_ma_10:1:SHORT:h20, feat_ext_vs_ma_10:1:SHORT:h24, feat_ext_vs_ma_10:2:SHORT:h20, feat_ext_vs_ma_10:2:SHORT:h24, feat_ext_vs_ma_20:0:SHORT:h12, feat_ext_vs_ma_20:0:SHORT:h15, feat_ext_vs_ma_20:0:SHORT:h20, feat_ext_vs_ma_20:0:SHORT:h24, feat_ext_vs_ma_20:2:SHORT:h20, feat_ext_vs_ma_20:2:SHORT:h24, feat_ext_vs_ma_50:1:SHORT:h12, feat_ext_vs_ma_50:1:SHORT:h15, feat_ext_vs_ma_50:1:SHORT:h20, feat_ext_vs_ma_50:1:SHORT:h24, feat_ext_vs_ma_50:2:SHORT:h15, feat_ext_vs_ma_50:2:SHORT:h20, feat_ext_vs_ma_50:2:SHORT:h24, feat_funding_cum_24:1:SHORT:h12, feat_funding_cum_24:1:SHORT:h15, feat_funding_cum_24:1:SHORT:h20, feat_funding_cum_24:1:SHORT:h24, feat_funding_cum_24:2:SHORT:h12, feat_funding_cum_24:2:SHORT:h24, feat_funding_cum_24@oi_hi:1:SHORT:h12, feat_funding_cum_24@oi_hi:1:SHORT:h15, feat_funding_cum_24@oi_hi:1:SHORT:h20, feat_funding_cum_24@oi_hi:1:SHORT:h24, feat_funding_cum_24@oi_hi:2:SHORT:h15, feat_funding_cum_24@oi_lo:0:SHORT:h20, feat_funding_cum_24@oi_lo:0:SHORT:h24, feat_funding_cum_24@oi_lo:1:SHORT:h12, feat_funding_cum_24@oi_lo:1:SHORT:h15, feat_funding_cum_24@oi_lo:1:SHORT:h20, feat_funding_cum_24@oi_lo:1:SHORT:h24, feat_funding_cum_24@oi_lo:2:SHORT:h12, feat_funding_cum_24@oi_mid:1:SHORT:h12, feat_funding_cum_24@oi_mid:1:SHORT:h15, feat_funding_cum_24@oi_mid:1:SHORT:h20, feat_funding_cum_24@oi_mid:1:SHORT:h24, feat_funding_cum_24@oi_mid:2:SHORT:h12, feat_funding_cum_24@oi_mid:2:SHORT:h15, feat_funding_cum_24@oi_mid:2:SHORT:h20, feat_funding_cum_24@oi_mid:2:SHORT:h24, feat_funding_rate:0:SHORT:h12, feat_funding_rate:0:SHORT:h15, feat_funding_rate:0:SHORT:h20, feat_funding_rate:0:SHORT:h24, feat_funding_rate:2:SHORT:h12, feat_funding_rate:2:SHORT:h15, feat_funding_rate:2:SHORT:h20, feat_funding_rate:2:SHORT:h24, feat_funding_rate@oi_hi:0:SHORT:h12, feat_funding_rate@oi_hi:0:SHORT:h15, feat_funding_rate@oi_hi:0:SHORT:h20, feat_funding_rate@oi_hi:0:SHORT:h24, feat_funding_rate@oi_hi:1:SHORT:h24, feat_funding_rate@oi_hi:2:SHORT:h20, feat_funding_rate@oi_hi:2:SHORT:h24, feat_funding_rate@oi_lo:0:SHORT:h12, feat_funding_rate@oi_lo:0:SHORT:h15, feat_funding_rate@oi_lo:0:SHORT:h20, feat_funding_rate@oi_lo:0:SHORT:h24, feat_funding_rate@oi_lo:2:SHORT:h12, feat_funding_rate@oi_lo:2:SHORT:h15, feat_funding_rate@oi_lo:2:SHORT:h20, feat_funding_rate@oi_lo:2:SHORT:h24, feat_funding_rate@oi_mid:1:SHORT:h12, feat_funding_rate@oi_mid:1:SHORT:h15, feat_funding_rate@oi_mid:1:SHORT:h20, feat_funding_rate@oi_mid:1:SHORT:h24, feat_funding_rate@oi_mid:2:SHORT:h12, feat_funding_rate@oi_mid:2:SHORT:h15, feat_funding_rate@oi_mid:2:SHORT:h24, feat_gap:0:SHORT:h12, feat_gap:0:SHORT:h15, feat_gap:0:SHORT:h20, feat_gap:0:SHORT:h24, feat_gap:1:SHORT:h12, feat_gap:1:SHORT:h15, feat_gap:1:SHORT:h20, feat_gap:1:SHORT:h24, feat_gap:2:SHORT:h20, feat_gap:2:SHORT:h24, feat_gap_fill_ratio:0:SHORT:h12, feat_gap_fill_ratio:0:SHORT:h15, feat_gap_fill_ratio:0:SHORT:h20, feat_gap_fill_ratio:0:SHORT:h24, feat_gap_fill_ratio:1:SHORT:h12, feat_gap_fill_ratio:1:SHORT:h15, feat_gap_fill_ratio:1:SHORT:h20, feat_gap_fill_ratio:1:SHORT:h24, feat_hl_range:0:SHORT:h24, feat_hl_range:1:SHORT:h12, feat_hl_range:1:SHORT:h15, feat_hl_range:1:SHORT:h20, feat_hl_range:1:SHORT:h24, feat_hl_range:2:SHORT:h12, feat_hl_range:2:SHORT:h15, feat_hl_range:2:SHORT:h20, feat_hl_range:2:SHORT:h24, feat_hour_utc:1:SHORT:h12, feat_hour_utc:1:SHORT:h15, feat_hour_utc:1:SHORT:h20, feat_hour_utc:1:SHORT:h24, feat_intraday_mom:0:SHORT:h12, feat_intraday_mom:0:SHORT:h15, feat_intraday_mom:0:SHORT:h20, feat_intraday_mom:0:SHORT:h24, feat_intraday_mom:1:SHORT:h12, feat_intraday_mom:1:SHORT:h15, feat_intraday_mom:1:SHORT:h20, feat_intraday_mom:1:SHORT:h24, feat_intraday_mom:2:SHORT:h15, feat_intraday_mom:2:SHORT:h20, feat_intraday_mom:2:SHORT:h24, feat_kc_width:2:SHORT:h12, feat_kc_width:2:SHORT:h15, feat_kc_width:2:SHORT:h20, feat_kc_width:2:SHORT:h24, feat_keltner_pos:0:SHORT:h12, feat_keltner_pos:0:SHORT:h15, feat_keltner_pos:0:SHORT:h20, feat_keltner_pos:1:SHORT:h12, feat_keltner_pos:1:SHORT:h15, feat_keltner_pos:1:SHORT:h20, feat_keltner_pos:1:SHORT:h24, feat_keltner_pos:2:SHORT:h20, feat_keltner_pos:2:SHORT:h24, feat_macd_12_26:0:SHORT:h12, feat_macd_12_26:0:SHORT:h15, feat_macd_12_26:0:SHORT:h20, feat_macd_12_26:0:SHORT:h24, feat_macd_12_26:1:SHORT:h12, feat_macd_12_26:1:SHORT:h15, feat_macd_12_26:1:SHORT:h20, feat_macd_12_26:1:SHORT:h24, feat_macd_12_26:2:SHORT:h12, feat_macd_12_26:2:SHORT:h15, feat_macd_12_26:2:SHORT:h20, feat_macd_12_26:2:SHORT:h24, feat_mean_rev_strength:0:SHORT:h20, feat_mean_rev_strength:0:SHORT:h24, feat_mean_rev_strength:1:SHORT:h12, feat_mean_rev_strength:1:SHORT:h15, feat_mean_rev_strength:1:SHORT:h20, feat_mean_rev_strength:1:SHORT:h24, feat_mean_rev_strength:2:SHORT:h12, feat_mean_rev_strength:2:SHORT:h15, feat_mean_rev_strength:2:SHORT:h20, feat_mean_rev_strength:2:SHORT:h24, feat_oi_chg_24:1:SHORT:h12, feat_oi_chg_24:1:SHORT:h15, feat_oi_chg_24:1:SHORT:h20, feat_oi_chg_24:1:SHORT:h24, feat_oi_chg_24:2:SHORT:h20, feat_oi_chg_24:2:SHORT:h24, feat_oi_chg_24@oi_hi:1:SHORT:h12, feat_oi_chg_24@oi_hi:1:SHORT:h15, feat_oi_chg_24@oi_hi:1:SHORT:h20, feat_oi_chg_24@oi_hi:1:SHORT:h24, feat_oi_chg_24@oi_lo:0:SHORT:h12, feat_oi_chg_24@oi_lo:0:SHORT:h15, feat_oi_chg_24@oi_lo:0:SHORT:h20, feat_oi_chg_24@oi_lo:0:SHORT:h24, feat_oi_chg_24@oi_lo:2:SHORT:h12, feat_oi_chg_24@oi_lo:2:SHORT:h15, feat_oi_chg_24@oi_lo:2:SHORT:h20, feat_oi_chg_24@oi_lo:2:SHORT:h24, feat_oi_chg_24@oi_mid:1:SHORT:h12, feat_oi_chg_24@oi_mid:1:SHORT:h15, feat_oi_chg_24@oi_mid:1:SHORT:h20, feat_oi_chg_24@oi_mid:1:SHORT:h24, feat_oi_chg_24@oi_mid:2:SHORT:h20, feat_oi_chg_24@oi_mid:2:SHORT:h24, feat_oi_ret_div:0:SHORT:h15, feat_oi_ret_div:0:SHORT:h20, feat_oi_ret_div:0:SHORT:h24, feat_oi_ret_div:1:SHORT:h12, feat_oi_ret_div:2:SHORT:h20, feat_oi_ret_div:2:SHORT:h24, feat_oi_ret_div@oi_hi:0:SHORT:h12, feat_oi_ret_div@oi_hi:0:SHORT:h15, feat_oi_ret_div@oi_hi:0:SHORT:h20, feat_oi_ret_div@oi_hi:0:SHORT:h24, feat_oi_ret_div@oi_hi:1:SHORT:h12, feat_oi_ret_div@oi_hi:1:SHORT:h15, feat_oi_ret_div@oi_hi:1:SHORT:h20, feat_oi_ret_div@oi_hi:1:SHORT:h24, feat_oi_ret_div@oi_lo:0:SHORT:h24, feat_oi_ret_div@oi_lo:2:SHORT:h12, feat_oi_ret_div@oi_lo:2:SHORT:h15, feat_oi_ret_div@oi_lo:2:SHORT:h20, feat_oi_ret_div@oi_lo:2:SHORT:h24, feat_oi_ret_div@oi_mid:1:SHORT:h12, feat_oi_ret_div@oi_mid:1:SHORT:h15, feat_oi_ret_div@oi_mid:1:SHORT:h20, feat_oi_ret_div@oi_mid:1:SHORT:h24, feat_overnight_ret:0:SHORT:h12, feat_overnight_ret:0:SHORT:h15, feat_overnight_ret:0:SHORT:h20, feat_overnight_ret:0:SHORT:h24, feat_overnight_ret:1:SHORT:h12, feat_overnight_ret:1:SHORT:h15, feat_overnight_ret:1:SHORT:h20, feat_overnight_ret:1:SHORT:h24, feat_overnight_ret:2:SHORT:h24, feat_premium:1:SHORT:h12, feat_premium:1:SHORT:h15, feat_premium:1:SHORT:h20, feat_premium:1:SHORT:h24, feat_premium:2:SHORT:h12, feat_premium:2:SHORT:h15, feat_premium:2:SHORT:h20, feat_premium:2:SHORT:h24, feat_premium@oi_hi:1:SHORT:h12, feat_premium@oi_hi:1:SHORT:h15, feat_premium@oi_hi:1:SHORT:h20, feat_premium@oi_hi:1:SHORT:h24, feat_premium@oi_hi:2:SHORT:h12, feat_premium@oi_hi:2:SHORT:h15, feat_premium@oi_hi:2:SHORT:h20, feat_premium@oi_hi:2:SHORT:h24, feat_premium@oi_lo:0:SHORT:h12, feat_premium@oi_lo:0:SHORT:h15, feat_premium@oi_lo:0:SHORT:h20, feat_premium@oi_lo:0:SHORT:h24, feat_premium@oi_lo:1:SHORT:h12, feat_premium@oi_lo:1:SHORT:h15, feat_premium@oi_lo:1:SHORT:h20, feat_premium@oi_lo:1:SHORT:h24, feat_premium@oi_lo:2:SHORT:h12, feat_premium@oi_lo:2:SHORT:h20, feat_premium@oi_lo:2:SHORT:h24, feat_premium@oi_mid:1:SHORT:h12, feat_premium@oi_mid:1:SHORT:h15, feat_premium@oi_mid:1:SHORT:h20, feat_premium@oi_mid:1:SHORT:h24, feat_premium@oi_mid:2:SHORT:h12, feat_premium@oi_mid:2:SHORT:h15, feat_premium@oi_mid:2:SHORT:h20, feat_premium@oi_mid:2:SHORT:h24, feat_price_accel:0:SHORT:h12, feat_price_accel:0:SHORT:h15, feat_price_accel:0:SHORT:h20, feat_price_accel:0:SHORT:h24, feat_price_accel:1:SHORT:h12, feat_price_accel:1:SHORT:h15, feat_price_accel:1:SHORT:h20, feat_price_accel:1:SHORT:h24, feat_price_accel:2:SHORT:h12, feat_price_accel:2:SHORT:h15, feat_price_accel:2:SHORT:h20, feat_price_accel:2:SHORT:h24, feat_price_roc_5:1:SHORT:h12, feat_price_roc_5:1:SHORT:h15, feat_price_roc_5:1:SHORT:h20, feat_price_roc_5:1:SHORT:h24, feat_price_roc_5:2:SHORT:h15, feat_price_roc_5:2:SHORT:h20, feat_price_roc_5:2:SHORT:h24, feat_range_expansion:0:SHORT:h12, feat_range_expansion:0:SHORT:h15, feat_range_expansion:0:SHORT:h20, feat_range_expansion:0:SHORT:h24, feat_range_expansion:1:SHORT:h12, feat_range_expansion:1:SHORT:h15, feat_range_expansion:1:SHORT:h20, feat_range_expansion:1:SHORT:h24, feat_range_expansion:2:SHORT:h12, feat_range_expansion:2:SHORT:h15, feat_range_expansion:2:SHORT:h20, feat_range_expansion:2:SHORT:h24, feat_range_pos_20:0:SHORT:h12, feat_range_pos_20:0:SHORT:h15, feat_range_pos_20:0:SHORT:h20, feat_range_pos_20:0:SHORT:h24, feat_range_pos_20:1:SHORT:h12, feat_range_pos_20:1:SHORT:h15, feat_range_pos_20:1:SHORT:h20, feat_range_pos_20:1:SHORT:h24, feat_range_pos_20:2:SHORT:h24, feat_range_pos_50:1:SHORT:h12, feat_range_pos_50:1:SHORT:h15, feat_range_pos_50:1:SHORT:h20, feat_range_pos_50:1:SHORT:h24, feat_range_pos_50:2:SHORT:h24, feat_realized_vol_20:2:SHORT:h12, feat_realized_vol_20:2:SHORT:h15, feat_realized_vol_20:2:SHORT:h20, feat_realized_vol_20:2:SHORT:h24, feat_ret_10:0:SHORT:h12, feat_ret_10:0:SHORT:h15, feat_ret_10:0:SHORT:h20, feat_ret_10:0:SHORT:h24, feat_ret_10:2:SHORT:h20, feat_ret_10:2:SHORT:h24, feat_ret_1:0:SHORT:h12, feat_ret_1:0:SHORT:h15, feat_ret_1:0:SHORT:h20, feat_ret_1:0:SHORT:h24, feat_ret_1:1:SHORT:h15, feat_ret_1:1:SHORT:h24, feat_ret_1:2:SHORT:h12, feat_ret_1:2:SHORT:h15, feat_ret_1:2:SHORT:h20, feat_ret_1:2:SHORT:h24, feat_ret_20:0:SHORT:h12, feat_ret_20:0:SHORT:h15, feat_ret_20:1:SHORT:h15, feat_ret_20:1:SHORT:h20, feat_ret_20:1:SHORT:h24, feat_ret_20:2:SHORT:h15, feat_ret_20:2:SHORT:h20, feat_ret_20:2:SHORT:h24, feat_ret_3:1:SHORT:h15, feat_ret_3:1:SHORT:h20, feat_ret_3:1:SHORT:h24, feat_ret_3:2:SHORT:h12, feat_ret_3:2:SHORT:h15, feat_ret_3:2:SHORT:h20, feat_ret_3:2:SHORT:h24, feat_ret_5:1:SHORT:h12, feat_ret_5:1:SHORT:h15, feat_ret_5:1:SHORT:h20, feat_ret_5:1:SHORT:h24, feat_ret_5:2:SHORT:h15, feat_ret_5:2:SHORT:h20, feat_ret_5:2:SHORT:h24, feat_ret_autocorr:1:SHORT:h12, feat_ret_autocorr:1:SHORT:h15, feat_ret_autocorr:1:SHORT:h20, feat_ret_autocorr:1:SHORT:h24, feat_ret_autocorr:2:SHORT:h12, feat_ret_autocorr:2:SHORT:h15, feat_ret_autocorr:2:SHORT:h20, feat_ret_autocorr:2:SHORT:h24, feat_ret_sign_streak:0:SHORT:h12, feat_ret_sign_streak:0:SHORT:h15, feat_ret_sign_streak:0:SHORT:h20, feat_ret_sign_streak:0:SHORT:h24, feat_ret_sign_streak:1:SHORT:h12, feat_ret_sign_streak:1:SHORT:h15, feat_ret_sign_streak:1:SHORT:h20, feat_ret_sign_streak:1:SHORT:h24, feat_ret_sign_streak:2:SHORT:h15, feat_ret_sign_streak:2:SHORT:h20, feat_ret_sign_streak:2:SHORT:h24, feat_ret_vol:0:SHORT:h12, feat_ret_vol:0:SHORT:h15, feat_ret_vol:2:SHORT:h15, feat_ret_vol:2:SHORT:h20, feat_ret_vol:2:SHORT:h24, feat_rsi_14:0:SHORT:h12, feat_rsi_14:0:SHORT:h15, feat_rsi_14:0:SHORT:h20, feat_rsi_14:0:SHORT:h24, feat_rsi_14:1:SHORT:h12, feat_rsi_14:1:SHORT:h15, feat_rsi_14:1:SHORT:h20, feat_rsi_14:1:SHORT:h24, feat_rsi_14:2:SHORT:h20, feat_rsi_14:2:SHORT:h24, feat_rsi_21:0:SHORT:h12, feat_rsi_21:0:SHORT:h15, feat_rsi_21:0:SHORT:h20, feat_rsi_21:0:SHORT:h24, feat_rsi_21:1:SHORT:h12, feat_rsi_21:1:SHORT:h15, feat_rsi_21:1:SHORT:h20, feat_rsi_21:1:SHORT:h24, feat_rsi_21:2:SHORT:h20, feat_rsi_21:2:SHORT:h24, feat_rsi_7:1:SHORT:h12, feat_rsi_7:1:SHORT:h15, feat_rsi_7:1:SHORT:h24, feat_rsi_7:2:SHORT:h20, feat_rsi_7:2:SHORT:h24, feat_rsi_divergence:1:SHORT:h12, feat_rsi_divergence:1:SHORT:h15, feat_rsi_divergence:1:SHORT:h20, feat_rsi_divergence:1:SHORT:h24, feat_rsi_divergence:2:SHORT:h20, feat_rsi_divergence:2:SHORT:h24, feat_session_mom:0:SHORT:h12, feat_session_mom:0:SHORT:h15, feat_session_mom:0:SHORT:h20, feat_session_mom:0:SHORT:h24, feat_session_mom:1:SHORT:h12, feat_session_mom:1:SHORT:h15, feat_session_mom:1:SHORT:h20, feat_session_mom:1:SHORT:h24, feat_session_mom:2:SHORT:h12, feat_session_mom:2:SHORT:h15, feat_session_mom:2:SHORT:h20, feat_session_mom:2:SHORT:h24, feat_squeeze:1:SHORT:h20, feat_squeeze:1:SHORT:h24, feat_squeeze:2:SHORT:h12, feat_squeeze:2:SHORT:h15, feat_squeeze:2:SHORT:h20, feat_squeeze:2:SHORT:h24, feat_stoch_d_14:0:SHORT:h12, feat_stoch_d_14:0:SHORT:h15, feat_stoch_d_14:0:SHORT:h20, feat_stoch_d_14:0:SHORT:h24, feat_stoch_d_14:1:SHORT:h12, feat_stoch_d_14:1:SHORT:h15, feat_stoch_d_14:1:SHORT:h20, feat_stoch_d_14:1:SHORT:h24, feat_stoch_d_14:2:SHORT:h24, feat_stoch_k_14:1:SHORT:h12, feat_stoch_k_14:1:SHORT:h15, feat_stoch_k_14:1:SHORT:h24, feat_stoch_k_14:2:SHORT:h24, feat_time_since_high_20:0:SHORT:h15, feat_time_since_high_20:0:SHORT:h20, feat_time_since_high_20:0:SHORT:h24, feat_time_since_high_20:1:SHORT:h12, feat_time_since_high_20:1:SHORT:h15, feat_time_since_high_20:1:SHORT:h20, feat_time_since_high_20:1:SHORT:h24, feat_time_since_low_20:0:SHORT:h12, feat_time_since_low_20:0:SHORT:h15, feat_time_since_low_20:0:SHORT:h20, feat_time_since_low_20:0:SHORT:h24, feat_time_since_low_20:1:SHORT:h12, feat_time_since_low_20:1:SHORT:h15, feat_time_since_low_20:1:SHORT:h20, feat_time_since_low_20:1:SHORT:h24, feat_time_since_low_20:2:SHORT:h12, feat_time_since_low_20:2:SHORT:h15, feat_time_since_low_20:2:SHORT:h20, feat_time_since_low_20:2:SHORT:h24, feat_trend_neutral:0:SHORT:h12, feat_trend_neutral:0:SHORT:h15, feat_trend_neutral:0:SHORT:h20, feat_trend_neutral:0:SHORT:h24, feat_trend_neutral:2:SHORT:h20, feat_trend_neutral:2:SHORT:h24, feat_trend_slope_20:0:SHORT:h12, feat_trend_slope_20:0:SHORT:h15, feat_trend_slope_20:0:SHORT:h20, feat_trend_slope_20:0:SHORT:h24, feat_trend_slope_20:2:SHORT:h12, feat_trend_slope_20:2:SHORT:h15, feat_trend_slope_20:2:SHORT:h20, feat_trend_slope_20:2:SHORT:h24, feat_trend_strength_20:0:SHORT:h20, feat_trend_strength_20:0:SHORT:h24, feat_trend_strength_20:1:SHORT:h12, feat_trend_strength_20:1:SHORT:h15, feat_trend_strength_20:1:SHORT:h20, feat_trend_strength_20:1:SHORT:h24, feat_trend_strength_20:2:SHORT:h15, feat_trend_strength_20:2:SHORT:h20, feat_trend_strength_20:2:SHORT:h24, feat_vol_breakout:0:SHORT:h12, feat_vol_breakout:0:SHORT:h15, feat_vol_breakout:0:SHORT:h20, feat_vol_breakout:0:SHORT:h24, feat_vol_breakout:2:SHORT:h20, feat_vol_breakout:2:SHORT:h24, feat_vol_breakout_strength:0:SHORT:h24, feat_vol_breakout_strength:1:SHORT:h12, feat_vol_breakout_strength:1:SHORT:h15, feat_vol_breakout_strength:1:SHORT:h20, feat_vol_breakout_strength:1:SHORT:h24, feat_vol_breakout_strength:2:SHORT:h12, feat_vol_breakout_strength:2:SHORT:h15, feat_vol_breakout_strength:2:SHORT:h20, feat_vol_breakout_strength:2:SHORT:h24, feat_vol_contraction:1:SHORT:h12, feat_vol_contraction:1:SHORT:h15, feat_vol_contraction:1:SHORT:h20, feat_vol_contraction:1:SHORT:h24, feat_vol_contraction:2:SHORT:h12, feat_vol_contraction:2:SHORT:h15, feat_vol_contraction:2:SHORT:h20, feat_vol_contraction:2:SHORT:h24, feat_vol_of_vol:1:SHORT:h12, feat_vol_of_vol:1:SHORT:h15, feat_vol_of_vol:1:SHORT:h20, feat_vol_of_vol:1:SHORT:h24, feat_vol_of_vol:2:SHORT:h12, feat_vol_of_vol:2:SHORT:h15, feat_vol_of_vol:2:SHORT:h20, feat_vol_of_vol:2:SHORT:h24, feat_vol_regime:1:SHORT:h12, feat_vol_regime:1:SHORT:h15, feat_vol_regime:1:SHORT:h20, feat_vol_regime:1:SHORT:h24, feat_vol_regime:2:SHORT:h12, feat_vol_regime:2:SHORT:h15, feat_vol_regime:2:SHORT:h20, feat_vol_regime:2:SHORT:h24, feat_vol_roc_20:0:SHORT:h12, feat_vol_roc_20:0:SHORT:h15, feat_vol_roc_20:0:SHORT:h20, feat_vol_roc_20:0:SHORT:h24, feat_vol_roc_20:1:SHORT:h12, feat_vol_roc_20:1:SHORT:h15, feat_vol_roc_20:1:SHORT:h20, feat_vol_roc_20:1:SHORT:h24, feat_vol_roc_20:2:SHORT:h12, feat_vol_roc_20:2:SHORT:h15, feat_vol_roc_20:2:SHORT:h20, feat_vol_roc_20:2:SHORT:h24, feat_vol_sma_ratio:0:SHORT:h12, feat_vol_sma_ratio:0:SHORT:h15, feat_vol_sma_ratio:0:SHORT:h20, feat_vol_sma_ratio:0:SHORT:h24, feat_vol_sma_ratio:1:SHORT:h12, feat_vol_sma_ratio:1:SHORT:h15, feat_vol_sma_ratio:1:SHORT:h20, feat_vol_sma_ratio:1:SHORT:h24, feat_vol_sma_ratio:2:SHORT:h12, feat_vol_sma_ratio:2:SHORT:h15, feat_vol_sma_ratio:2:SHORT:h20, feat_vol_sma_ratio:2:SHORT:h24, feat_vol_trend:0:SHORT:h12, feat_vol_trend:0:SHORT:h15, feat_vol_trend:0:SHORT:h20, feat_vol_trend:0:SHORT:h24, feat_vol_trend:2:SHORT:h12, feat_vol_trend:2:SHORT:h15, feat_vol_trend:2:SHORT:h20, feat_vol_trend:2:SHORT:h24, feat_vwap_dist:0:SHORT:h12, feat_vwap_dist:0:SHORT:h15, feat_vwap_dist:0:SHORT:h20, feat_vwap_dist:0:SHORT:h24, feat_vwap_dist:1:SHORT:h15, feat_vwap_dist:1:SHORT:h20, feat_vwap_dist:1:SHORT:h24, feat_vwap_dist:2:SHORT:h20, feat_vwap_dist:2:SHORT:h24, feat_vwap_lower_dist:0:SHORT:h12, feat_vwap_lower_dist:0:SHORT:h15, feat_vwap_lower_dist:0:SHORT:h20, feat_vwap_lower_dist:0:SHORT:h24, feat_vwap_lower_dist:1:SHORT:h15, feat_vwap_lower_dist:1:SHORT:h20, feat_vwap_lower_dist:1:SHORT:h24, feat_vwap_lower_dist:2:SHORT:h20, feat_vwap_lower_dist:2:SHORT:h24, feat_vwap_upper_dist:0:SHORT:h12, feat_vwap_upper_dist:0:SHORT:h15, feat_vwap_upper_dist:0:SHORT:h20, feat_vwap_upper_dist:0:SHORT:h24, feat_vwap_upper_dist:1:SHORT:h20, feat_vwap_upper_dist:1:SHORT:h24, feat_vwap_upper_dist:2:SHORT:h15, feat_vwap_upper_dist:2:SHORT:h20, feat_vwap_upper_dist:2:SHORT:h24, feat_williams_r_14:0:SHORT:h24, feat_williams_r_14:1:SHORT:h12, feat_williams_r_14:1:SHORT:h15, feat_williams_r_14:1:SHORT:h24, feat_zscore_20:1:SHORT:h12, feat_zscore_20:1:SHORT:h15, feat_zscore_20:1:SHORT:h20, feat_zscore_20:1:SHORT:h24, feat_zscore_20:2:SHORT:h20, feat_zscore_20:2:SHORT:h24
- Armable pairs: BNBUSDC, BTCUSDC, DOGEUSDC, ENAUSDC, ETHUSDC, HYPEUSDC, NEARUSDC, PUMPUSDC, SOLUSDC, STRKUSDC, TAOUSDC, TRUMPUSDC, VVVUSDC, XMRUSDC, XPLUSDC, XRPUSDC, ZECUSDC
  - `feat_funding_cum_24@oi_mid:2:SHORT:h24` edge=157.4b n=1397 breadth=12 validated=False prov=False armable=True (ok)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=146.0b n=1958 breadth=13 validated=True prov=False armable=True (ok)
  - `feat_funding_cum_24@oi_mid:2:SHORT:h20` edge=143.8b n=1099 breadth=11 validated=False prov=False armable=True (ok)
  - `feat_premium@oi_mid:2:SHORT:h20` edge=143.4b n=1949 breadth=13 validated=True prov=False armable=True (ok)
  - `feat_funding_rate@oi_mid:2:SHORT:h24` edge=137.2b n=706 breadth=5 validated=False prov=False armable=True (ok)
  - `feat_funding_rate@oi_lo:2:SHORT:h24` edge=135.7b n=623 breadth=7 validated=True prov=False armable=True (ok)
- HIP-3 short evidence: discovered=29856 validated=29856 passing=372 eligible=2060 best=316.2b best_fail=temporal_pass,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-25.81 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-46.03 | frozen=YES
- Frozen lanes: hip3, native
- Lane verdict judged on the last 20 closes per lane; section 3 is the lifetime ledger. They differ by design, not by staleness.
- Green islands kept alive inside red lanes: 37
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
  - `feat_rsi_21:0:SHORT:h15` pnl=+3.35
  - `feat_rsi_21:0:SHORT:h20` pnl=+3.79
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+7.61
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **63/63** | hip3 **61/61**
- **COMA LANES: hip3** — frozen with no tradable slice on an earned green record; auditions may still open.
- Forced liquidation on freeze: **RETIRED 2026-09-08**. A frozen lane blocks new entries only; open positions run to their own stop/target/horizon.
- Slice blocks: 64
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
  - `feat_funding_rate@oi_hi:0:SHORT:h20` lane_not_green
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

- Latest scan 2026-12-15T12:04:25: errors=0 signals=101 regime_blocked=673
- this cycle: closed=0 new_signals=101 skipped=1 slot_full=96 slice_full=0 pair_held=4
- Action funnel: regime_blocked=673 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=4 | cluster_cap=0 | family_vetoed=0 | slot_full=96 | skipped=1
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 1, "pair_held": 4, "regime_blocked": 673, "skipped": 1, "slice_full": 0, "slot_full": 96})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=37 blocks=64
- aggregate_risk: ok open=25.2515 cap=172.0712 used=0.1673 remaining=143.2779 replayed=13 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
