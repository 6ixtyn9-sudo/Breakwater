# Breakwater daily print — 2026-12-15 01:04 UTC

> Observation mode. Read-only digest of committed state. Nothing here trades or promotes.

> ## COMA ALARM — HIP3, NATIVE

> No **proven** slice in this lane. Auditions can still open entries, so
> this is not a dead lane: it trades, but nothing in it trades on a record
> it earned, so it cannot unfreeze itself. The runner will keep reporting
> operational, which is why this block exists. Attention, not intervention.

## 1. Posture

- Stage: **risk_halted** (2026-12-15T00:35:30) | Mode: **readonly** | VALR equity: **324.15 ZAR** | high-water: **560.11 ZAR**
- Key perms: trade, view access | **IP restriction: OFF** | VALR perps: **retired** (venue choke, not used; Hyperliquid is the perp venue)
  - last perps probe: ValrAuthenticationError: VALR authentication rejected request with HTTP 401
- risk_allowed: **False** reasons=['high-water drawdown limit reached']

## 2. Paper account

- Equity: **2397.15 ZAR** (seed 2000) | lifetime: **+397.15 ZAR** | closed: 716
- All-fills sizing equity: **2448.25 ZAR** (incl. 132 excluded fills: slice_gap=132, +51.09 ZAR)
- Today: 0 closed, **+0.00 ZAR**
- 7d: **-44.98 ZAR** | 30d: **+27.25 ZAR**

## 2b. Claimed vs realised

- Book: 111 slices (native 24 | hip3 87); validated pools: native 71 | hip3 596; book slices absent from pools: 42
  - absent: `hip3_xyz_commodity_c0:feat_stoch_d_14:1:SHORT:h17` (hip3)
  - absent: `hip3_xyz_commodity_c0:feat_intraday_mom:1:SHORT:h16` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_squeeze:0:LONG:h21` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_rsi_21:0:SHORT:h11` (hip3)
  - absent: `hip3_xyz_equity_c0:feat_ext_vs_ma_50:0:SHORT:h19` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_bb_width_20:0:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_vol_trend:1:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_kc_width:0:LONG:h20` (hip3)
  - absent: `hip3_io_provisional_equity_c0:feat_atr_percent:0:LONG:h20` (hip3)
  - absent: `hip3_mkts_provisional_equity_c0:feat_donchian_break:0:SHORT:h24` (hip3)
  - ... and 32 more
- Claimed edge (median mean_ret_costadj over 69 book slices present in the validated pools): +0.209% | at 142.63 ZAR mean notional/trade: +0.30 ZAR/trade
- Realised (716 real closes per lane_gate._is_real_close, net of fees): +0.55 ZAR/trade | sd 4.72 | SE 0.18
- Gap: +0.26 ZAR/trade | t = +1.46 (one-sample t of realised mean vs the claimed constant) | verdict: NOT ESTABLISHED
- native: claimed median +0.607% over 24/24 slices (pool 71) ~ +0.86 ZAR | realised 669 closes +0.66 ZAR sd 4.70 SE 0.18 | gap -0.19 t -1.05 | NOT ESTABLISHED
- hip3: claimed median +0.141% over 45/87 slices (pool 596) ~ +0.23 ZAR | realised 47 closes -1.00 ZAR sd 4.76 SE 0.69 | gap -1.23 t -1.78 | NOT ESTABLISHED
- Ledger: 848 decision rows; 716 real closes (outcome win/loss and exit_reason in lane_gate.ACTUAL_EXITS, 9 exit reasons); 132 excluded fills (slice_gap=132, +51.09 ZAR counted in sizing equity); 0 skipped/guard decisions

_Read-only and advisory: this section feeds no gate, admission decision or promotion path._

## 3. Lanes

### NATIVE

- Closed: 669 | wins: 338 | win%: 50.5 | P&L: **+444.11 ZAR** | today: +0.00 | 7d: -42.53 | 30d: +29.70
- By exit: target +516.3, trail_stop +410.8, horizon +102.3, max_bars +2.8, regime_shift -11.9, stop -576.2
- By entry regime (n/pnl): bull 130/+219.0, neutral 293/+209.0, bear 246/+16.0
- Top slices: feat_close_pos_ma:1:LONG:h24 37n/32w +283.35; feat_close_pos_ma:2:LONG:h12 29n/19w +121.93; feat_adx_14:1:SHORT:h20 5n/4w +51.31; feat_ret_autocorr:2:SHORT:h20 5n/4w +26.89; feat_overnight_ret:1:SHORT:h24 2n/2w +26.35
- Worst slices: feat_cci_20:0:LONG:h24 5n/0w -17.74; feat_gap_fill_ratio:0:SHORT:h24 4n/0w -16.28; feat_funding_cum_24:0:SHORT:h24 5n/1w -16.09; feat_oi_chg_24@oi_hi:1:SHORT:h15 5n/0w -15.48; feat_realized_vol_20:2:LONG:h24 4n/0w -13.68
- Top pairs: LINKZAR 28n +269.82; LTCZAR 8n +106.00; BTCUSDC 84n +44.80; SOLUSDC 84n +22.24; ETHUSDC 91n +20.34
- Worst pairs: ZECUSDC 20n -29.88; PUMPUSDC 11n -19.86; DOGEUSDC 20n -16.39; ETHZAR 4n -14.36; UNIUSDC 17n -13.14

### HIP3

- Closed: 47 | wins: 23 | win%: 48.9 | P&L: **-46.95 ZAR** | today: +0.00 | 7d: -2.45 | 30d: -2.45
- By exit: target +45.0, regime_shift +1.8, trail_stop +1.0, horizon -7.0, stop -87.9
- By entry regime (n/pnl): neutral 14/-1.5, bear 13/-20.0, bull 20/-25.4
- Top slices: hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23 8n/8w +3.98; hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21 3n/3w +2.42; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h24 1n/1w +1.02; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h24 1n/1w +1.01; hip3_xyz_commodity_c0:feat_vol_regime:1:LONG:h23 3n/2w -0.30
- Worst slices: hip3_para_equity_c0:feat_trend_strength_20:1:SHORT:h20 9n/2w -34.61; hip3_para_equity_c0:feat_ret_20:2:SHORT:h21 3n/0w -5.36; hip3_para_equity_c0:feat_vol_regime:2:SHORT:h11 4n/2w -2.66; hip3_para_equity_c0:feat_vol_trend:2:SHORT:h20 6n/3w -2.46; hip3_io_equity_c0:feat_ret_autocorr:2:SHORT:h17 1n/0w -2.45
- Top pairs: PARA:IREN 2n +9.17; PARA:RDDT 1n +4.26; XYZ:STRC 8n +3.98; XYZ:COPPER 1n +1.36; XYZ:SILVER 1n +0.71
- Worst pairs: PARA:CRWD 2n -13.94; PARA:COHR 3n -11.63; PARA:CIFR 1n -10.11; PARA:CRDO 3n -10.02; PARA:AVGO 2n -7.73

## 4. Open positions & risk

- **NATIVE**: 11 open, stop-risk **12.26 ZAR**
  - XPLUSDC SELL ntl=81 risk=6.14 bars=11 stop=0.02795924999999999820 peak=0.026979
  - NEARUSDC SELL ntl=90 risk=6.12 bars=2 stop=2.445650000000000145 peak=2.3039
  - BTCUSDC SELL ntl=123 risk=0.00 bars=16 stop=46325.2500000000000400 peak=47290.0
  - ETHUSDC SELL ntl=123 risk=0.00 bars=16 stop=1409.09999999999991250 peak=1474.7
  - DOGEUSDC SELL ntl=123 risk=0.00 bars=16 stop=0.0464177499999999995450 peak=0.047837
  - ENAUSDC SELL ntl=114 risk=0.00 bars=15 stop=0.102853999999999996450 peak=0.10456
  - XRPUSDC SELL ntl=123 risk=0.00 bars=15 stop=0.76024749999999991750 peak=0.77996
  - TRUMPUSDC SELL ntl=88 risk=0.00 bars=14 stop=0.78015500000000003600 peak=0.85154
  - SOLUSDC SELL ntl=123 risk=0.00 bars=12 stop=56.43200 peak=58.155
  - TAOUSDC SELL ntl=100 risk=0.00 bars=8 stop=152.12000000000001600 peak=154.3
  - PUMPUSDC SELL ntl=122 risk=0.00 bars=7 stop=0.00238799999999999981400 peak=0.002439

- **HIP3**: 3 open, stop-risk **8.29 ZAR** | L0/S3
  - IO:NBIS SELL ntl=100 risk=6.14 bars=10 stop=94.84699999999999445 peak=89.521
  - XYZ:AAPL SELL ntl=123 risk=2.15 bars=9 stop=342.816100 peak=337.49
  - IO:SNDK SELL ntl=98 risk=0.00 bars=10 stop=91.324999999999999800 peak=94.39

- HIP3 breaker: OK (cum -1.14R / peak +0.00R since 2026-12-13T08:01:11)
## 5. Aggregate risk leash

- Aggregate: **NOT WIRED FOR LIVE TRADING** - no cap is applied to any live position (there is no live executor); the computed open stop-risk is informational only.
- Computed open stop-risk (section 4): **20.55 ZAR** (informational only, no cap applied)
- Paper shadow ledger (gates paper entries only, nothing live): **20.55 / 171.38 ZAR | 14.2% | ok**
- Remaining: 146.9959 | cap skips: 0 | unknown skips: 0
- booked stats: {"hip3": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 43, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 43}, "native": {"cluster_cap": 0, "hip3_breaker": 0, "hip3_out_of_session": 0, "hip3_session_close_window": 0, "lane_gate_blocked": 0, "opened": 0, "pair_held": 0, "signals": 0, "sizing_invalid": 0, "skipped": 0, "slice_full": 0, "slot_full": 0}}
- Highest-risk: **XPLUSDC** 6.1429 ZAR
- positions without bars: 0 | replayed: 14 | invalid: 0

## 6. Monitored books

- Native: 24 | HIP-3: 87
- Native top (by paper P&L):
  - `feat_kc_width:2:SHORT:h24` edge=0.0113 n=12168 p=0.1238 src=validated_walk_forward unproven=False paper=2n/+4.78
  - `feat_oi_ret_div:2:SHORT:h24` edge=0.0011 n=9182 p=0.5892 src=validated_walk_forward unproven=False paper=4n/+4.67
  - `feat_stoch_k_14:0:SHORT:h15` edge=0.0069 n=9813 p=0.7743 src=validated_walk_forward unproven=False paper=1n/+1.26
  - `feat_atr_ratio:2:SHORT:h24` edge=0.0099 n=9149 p=0.1226 src=validated_walk_forward unproven=False paper=4n/+0.84
  - `feat_williams_r_14:2:SHORT:h15` edge=0.0069 n=9833 p=0.7820 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_funding_cum_24:1:SHORT:h15` edge=0.0074 n=9808 p=0.0105 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_rsi_divergence:0:SHORT:h12` edge=0.0042 n=10129 p=0.4693 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `feat_ret_autocorr:1:SHORT:h15` edge=0.0030 n=9662 p=0.8788 src=validated_walk_forward unproven=False paper=0n/+0.00
- HIP-3 top (by paper P&L):
  - `hip3_io_equity_c0:feat_rsi_divergence:2:SHORT:h16` edge=0.0031 n=248 p=0.0597 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_donchian_width_20:0:SHORT:h15` edge=0.0032 n=1348 p=0.0000 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_range_pos_50:1:SHORT:h15` edge=0.0025 n=1029 p=0.5079 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_ret_autocorr:1:SHORT:h15` edge=0.0018 n=1267 p=0.5001 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_rsi_divergence:0:SHORT:h15` edge=0.0018 n=1275 p=0.1775 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_williams_r_14:1:SHORT:h15` edge=0.0016 n=1152 p=0.3480 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_stoch_k_14:1:SHORT:h15` edge=0.0015 n=1154 p=0.3604 src=validated_walk_forward unproven=False paper=0n/+0.00
  - `hip3_xyz_commodity_c0:feat_bb_width_20:0:SHORT:h17` edge=0.0014 n=1403 p=0.0152 src=validated_walk_forward unproven=False paper=0n/+0.00

## 7. HIP-3 live gate

- Closed paper trades: **47/50** | ghost rows: **555/50** | PnL: **-46.95 ZAR**
- Gate verdict: **NOT READY**
- gate.json (as_of 2026-09-16T01:45:31): paper_ready=True live_ready=False book_frozen=False book_rows=18
- live unresolved: market_calendars_not_enforced, historical_oracle_quality_not_available, no_hip3_paper_evidence

## 8. Research / honesty checks

- Latest research: 2026-12-15T00:32:13.897153+00:00 | discovered 2240 | validated 71 | reg-confounded 1537 | hostile-unproven 16
- floors: "" | book: {"rows": 25, "by_status": {"monitored": 24, "decayed": 1}, "in_validated_pool": 25, "absent_from_pool": 0, "net_edge_floor_enter_bps": ""}
- Short audit: discovered=1120 validated=1120 passing=71 eligible=462 best=258.1b best_fail=temporal_pass
- pair_errors: "not propagated from shards"
- Spread research (long/short, PERP): rows=584 qualifying=1 (go/no-go gate: >=1 qualifying spread on 3 consecutive runs)
  - feat_funding_cum_24:L2S0:h20: mean=+34.2b t_no=2.12 folds=01111 mkt_corr=-0.30 dd=219b legs=8.0/17.8 QUALIFIES
  - feat_atr_percent:L0S2:h20: mean=+48.3b t_no=2.86 folds=01110 mkt_corr=-0.31 dd=205b legs=16.1/8.4 fail=n_nonoverlap,folds,market_corr
  - feat_squeeze:L0S2:h24: mean=+34.0b t_no=2.75 folds=01110 mkt_corr=-0.54 dd=202b legs=13.0/7.6 fail=n_nonoverlap,folds,market_corr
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

- Label: **bear** | breadth bear=0.5294 bull=0.0588 neutral=0.4118 | symbols=17
- confirmed_bear: **True** | confirmed_bull: **False** | flip: **True** | flipped_from: bear | consecutive_bear: 2 / bull 0
- as_of: 2026-12-15T01:01:21Z
- Defensive gate: ON (wrong-direction entries blocked & opposite exits armed)

## 11. Short inventory

- confirmed_bear: **True** | promote_env: ON
- candidates: 1120 | eligible: 832 | observations: 5518 | armable: **1505**
- Armable slices: feat_adx_14:2:SHORT:h12, feat_adx_14:2:SHORT:h15, feat_adx_14:2:SHORT:h20, feat_adx_14:2:SHORT:h24, feat_atr_norm_ext:0:SHORT:h12, feat_atr_norm_ext:0:SHORT:h15, feat_atr_norm_ext:2:SHORT:h24, feat_atr_ratio:2:SHORT:h12, feat_atr_ratio:2:SHORT:h15, feat_atr_ratio:2:SHORT:h20, feat_atr_ratio:2:SHORT:h24, feat_bb_squeeze_20:1:SHORT:h12, feat_bb_squeeze_20:1:SHORT:h15, feat_bb_squeeze_20:1:SHORT:h20, feat_bb_squeeze_20:1:SHORT:h24, feat_bb_width_20:1:SHORT:h12, feat_bb_width_20:1:SHORT:h15, feat_bb_width_20:1:SHORT:h20, feat_bb_width_20:1:SHORT:h24, feat_book_imb_5@oi_hi:0:SHORT:h12, feat_book_imb_5@oi_hi:0:SHORT:h15, feat_book_imb_5@oi_hi:0:SHORT:h20, feat_book_imb_5@oi_hi:0:SHORT:h24, feat_book_imb_5@oi_hi:1:SHORT:h12, feat_book_imb_5@oi_hi:1:SHORT:h15, feat_book_imb_5@oi_hi:1:SHORT:h20, feat_book_imb_5@oi_hi:1:SHORT:h24, feat_book_imb_5@oi_hi:2:SHORT:h12, feat_book_imb_5@oi_hi:2:SHORT:h15, feat_book_imb_5@oi_hi:2:SHORT:h20, feat_book_imb_5@oi_hi:2:SHORT:h24, feat_buy_vol_ratio:1:SHORT:h15, feat_close_position:1:SHORT:h15, feat_donchian_width_20:1:SHORT:h24, feat_ext_vs_ma_50:0:SHORT:h12, feat_ext_vs_ma_50:0:SHORT:h15, feat_ext_vs_ma_50:0:SHORT:h20, feat_ext_vs_ma_50:0:SHORT:h24, feat_ext_vs_ma_50:1:SHORT:h12, feat_ext_vs_ma_50:1:SHORT:h15, feat_funding_cum_24:1:SHORT:h12, feat_funding_cum_24:1:SHORT:h15, feat_funding_cum_24:1:SHORT:h20, feat_funding_cum_24:1:SHORT:h24, feat_funding_cum_24@oi_hi:1:SHORT:h12, feat_funding_cum_24@oi_hi:1:SHORT:h15, feat_funding_cum_24@oi_hi:1:SHORT:h20, feat_funding_cum_24@oi_hi:1:SHORT:h24, feat_funding_cum_24@oi_lo:1:SHORT:h12, feat_funding_cum_24@oi_lo:1:SHORT:h15, feat_funding_cum_24@oi_lo:1:SHORT:h20, feat_funding_cum_24@oi_lo:1:SHORT:h24, feat_funding_cum_24@oi_mid:1:SHORT:h12, feat_funding_cum_24@oi_mid:1:SHORT:h15, feat_funding_cum_24@oi_mid:1:SHORT:h20, feat_funding_cum_24@oi_mid:1:SHORT:h24, feat_funding_cum_24@oi_mid:2:SHORT:h12, feat_funding_cum_24@oi_mid:2:SHORT:h15, feat_funding_cum_24@oi_mid:2:SHORT:h20, feat_funding_cum_24@oi_mid:2:SHORT:h24, feat_funding_rate:0:SHORT:h24, feat_funding_rate:2:SHORT:h12, feat_funding_rate:2:SHORT:h15, feat_funding_rate:2:SHORT:h20, feat_funding_rate:2:SHORT:h24, feat_funding_rate@oi_hi:0:SHORT:h12, feat_funding_rate@oi_hi:0:SHORT:h15, feat_funding_rate@oi_hi:0:SHORT:h20, feat_funding_rate@oi_hi:0:SHORT:h24, feat_funding_rate@oi_hi:2:SHORT:h20, feat_funding_rate@oi_hi:2:SHORT:h24, feat_funding_rate@oi_lo:0:SHORT:h12, feat_funding_rate@oi_lo:0:SHORT:h15, feat_funding_rate@oi_lo:0:SHORT:h20, feat_funding_rate@oi_lo:0:SHORT:h24, feat_funding_rate@oi_lo:2:SHORT:h12, feat_funding_rate@oi_lo:2:SHORT:h15, feat_funding_rate@oi_lo:2:SHORT:h20, feat_funding_rate@oi_lo:2:SHORT:h24, feat_funding_rate@oi_mid:1:SHORT:h12, feat_funding_rate@oi_mid:1:SHORT:h15, feat_funding_rate@oi_mid:1:SHORT:h20, feat_funding_rate@oi_mid:1:SHORT:h24, feat_funding_rate@oi_mid:2:SHORT:h12, feat_funding_rate@oi_mid:2:SHORT:h15, feat_funding_rate@oi_mid:2:SHORT:h20, feat_funding_rate@oi_mid:2:SHORT:h24, feat_gap:0:SHORT:h20, feat_gap:0:SHORT:h24, feat_hl_range:1:SHORT:h12, feat_hl_range:1:SHORT:h15, feat_hl_range:1:SHORT:h20, feat_intraday_mom:1:SHORT:h15, feat_intraday_mom:1:SHORT:h24, feat_kc_width:2:SHORT:h12, feat_kc_width:2:SHORT:h24, feat_keltner_pos:0:SHORT:h12, feat_macd_12_26:0:SHORT:h12, feat_macd_12_26:0:SHORT:h15, feat_macd_12_26:0:SHORT:h20, feat_macd_12_26:0:SHORT:h24, feat_macd_12_26:1:SHORT:h12, feat_macd_12_26:1:SHORT:h15, feat_mean_rev_strength:2:SHORT:h12, feat_oi_chg_24:1:SHORT:h15, feat_oi_chg_24:1:SHORT:h20, feat_oi_chg_24:1:SHORT:h24, feat_oi_chg_24@oi_hi:1:SHORT:h12, feat_oi_chg_24@oi_hi:1:SHORT:h15, feat_oi_chg_24@oi_hi:1:SHORT:h20, feat_oi_chg_24@oi_hi:1:SHORT:h24, feat_oi_chg_24@oi_lo:0:SHORT:h12, feat_oi_chg_24@oi_lo:0:SHORT:h15, feat_oi_chg_24@oi_lo:0:SHORT:h20, feat_oi_chg_24@oi_lo:0:SHORT:h24, feat_oi_chg_24@oi_mid:1:SHORT:h12, feat_oi_chg_24@oi_mid:1:SHORT:h15, feat_oi_chg_24@oi_mid:1:SHORT:h20, feat_oi_chg_24@oi_mid:1:SHORT:h24, feat_oi_ret_div@oi_hi:0:SHORT:h15, feat_oi_ret_div@oi_hi:0:SHORT:h20, feat_oi_ret_div@oi_hi:0:SHORT:h24, feat_oi_ret_div@oi_hi:1:SHORT:h15, feat_oi_ret_div@oi_hi:1:SHORT:h20, feat_oi_ret_div@oi_hi:1:SHORT:h24, feat_oi_ret_div@oi_lo:2:SHORT:h12, feat_oi_ret_div@oi_lo:2:SHORT:h15, feat_oi_ret_div@oi_lo:2:SHORT:h20, feat_oi_ret_div@oi_lo:2:SHORT:h24, feat_oi_ret_div@oi_mid:1:SHORT:h12, feat_oi_ret_div@oi_mid:1:SHORT:h15, feat_oi_ret_div@oi_mid:1:SHORT:h20, feat_oi_ret_div@oi_mid:1:SHORT:h24, feat_premium:1:SHORT:h12, feat_premium:1:SHORT:h15, feat_premium:1:SHORT:h20, feat_premium:1:SHORT:h24, feat_premium:2:SHORT:h12, feat_premium:2:SHORT:h15, feat_premium:2:SHORT:h20, feat_premium:2:SHORT:h24, feat_premium@oi_hi:0:SHORT:h15, feat_premium@oi_hi:1:SHORT:h12, feat_premium@oi_hi:1:SHORT:h15, feat_premium@oi_hi:1:SHORT:h20, feat_premium@oi_hi:1:SHORT:h24, feat_premium@oi_hi:2:SHORT:h15, feat_premium@oi_hi:2:SHORT:h20, feat_premium@oi_hi:2:SHORT:h24, feat_premium@oi_lo:1:SHORT:h12, feat_premium@oi_mid:1:SHORT:h12, feat_premium@oi_mid:1:SHORT:h15, feat_premium@oi_mid:1:SHORT:h20, feat_premium@oi_mid:1:SHORT:h24, feat_premium@oi_mid:2:SHORT:h12, feat_premium@oi_mid:2:SHORT:h15, feat_premium@oi_mid:2:SHORT:h20, feat_premium@oi_mid:2:SHORT:h24, feat_price_roc_5:0:SHORT:h12, feat_range_pos_50:0:SHORT:h12, feat_range_pos_50:0:SHORT:h15, feat_range_pos_50:0:SHORT:h20, feat_range_pos_50:0:SHORT:h24, feat_range_pos_50:1:SHORT:h12, feat_realized_vol_20:2:SHORT:h12, feat_realized_vol_20:2:SHORT:h15, feat_realized_vol_20:2:SHORT:h24, feat_ret_10:0:SHORT:h12, feat_ret_10:0:SHORT:h15, feat_ret_10:0:SHORT:h20, feat_ret_1:0:SHORT:h12, feat_ret_3:0:SHORT:h12, feat_ret_5:0:SHORT:h12, feat_ret_autocorr:1:SHORT:h15, feat_ret_autocorr:1:SHORT:h20, feat_ret_autocorr:1:SHORT:h24, feat_ret_vol:1:SHORT:h20, feat_rsi_14:0:SHORT:h12, feat_rsi_14:0:SHORT:h15, feat_rsi_14:0:SHORT:h20, feat_rsi_14:0:SHORT:h24, feat_rsi_21:0:SHORT:h12, feat_rsi_21:0:SHORT:h15, feat_rsi_21:0:SHORT:h20, feat_rsi_21:0:SHORT:h24, feat_rsi_7:0:SHORT:h12, feat_rsi_7:0:SHORT:h20, feat_rsi_divergence:0:SHORT:h12, feat_rsi_divergence:0:SHORT:h15, feat_rsi_divergence:0:SHORT:h20, feat_rsi_divergence:0:SHORT:h24, feat_session_mom:0:SHORT:h12, feat_squeeze:1:SHORT:h20, feat_squeeze:1:SHORT:h24, feat_stoch_k_14:0:SHORT:h12, feat_stoch_k_14:0:SHORT:h15, feat_stoch_k_14:0:SHORT:h20, feat_time_since_low_20:1:SHORT:h24, feat_trend_slope_20:2:SHORT:h15, feat_trend_slope_20:2:SHORT:h20, feat_trend_slope_20:2:SHORT:h24, feat_trend_strength_20:1:SHORT:h12, feat_trend_strength_20:1:SHORT:h15, feat_vol_breakout:0:SHORT:h12, feat_vol_of_vol:1:SHORT:h12, feat_vol_of_vol:1:SHORT:h15, feat_vol_of_vol:1:SHORT:h20, feat_vol_of_vol:1:SHORT:h24, feat_vol_roc_20:2:SHORT:h15, feat_vol_sma_ratio:2:SHORT:h20, feat_vol_trend:2:SHORT:h20, feat_vol_trend:2:SHORT:h24, feat_vwap_dist:2:SHORT:h24, feat_vwap_upper_dist:2:SHORT:h24, feat_williams_r_14:2:SHORT:h12, feat_williams_r_14:2:SHORT:h15, feat_williams_r_14:2:SHORT:h20
- Armable pairs: BNBUSDC, BTCUSDC, DOGEUSDC, ENAUSDC, ETHUSDC, HYPEUSDC, NEARUSDC, PUMPUSDC, SOLUSDC, STRKUSDC, TAOUSDC, TRUMPUSDC, VVVUSDC, XMRUSDC, XPLUSDC, XRPUSDC, ZECUSDC
  - `feat_time_since_high_20:2:SHORT:h24` edge=258.1b n=114 breadth=4 validated=False prov=False armable=False (too_few_rows)
  - `feat_time_since_high_20:2:SHORT:h20` edge=254.5b n=114 breadth=4 validated=False prov=False armable=False (too_few_rows)
  - `feat_time_since_high_20:2:SHORT:h15` edge=234.6b n=114 breadth=4 validated=False prov=False armable=False (too_few_rows)
  - `feat_time_since_high_20:2:SHORT:h12` edge=185.7b n=115 breadth=4 validated=False prov=False armable=False (too_few_rows)
  - `feat_premium@oi_mid:2:SHORT:h24` edge=138.4b n=1839 breadth=13 validated=True prov=False armable=True (ok)
  - `feat_funding_cum_24@oi_lo:1:SHORT:h20` edge=134.3b n=2589 breadth=12 validated=True prov=False armable=True (ok)
- HIP-3 short evidence: discovered=34752 validated=34752 passing=467 eligible=2959 best=346.6b best_fail=temporal_pass,direction_ok,breadth_ok

## 12. Green gate

- Native lane: **RED** | closed=20 pnl=-26.10 | frozen=YES
- HIP-3 lane: **RED** | closed=20 pnl=-46.03 | frozen=YES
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
  - `feat_rsi_21:0:SHORT:h15` pnl=+3.35
  - `feat_rsi_divergence:2:LONG:h20` pnl=+8.36
  - `feat_squeeze:2:SHORT:h24` pnl=+7.24
  - `feat_trend_neutral:0:SHORT:h24` pnl=+24.80
  - `feat_trend_slope_20:2:LONG:h12` pnl=+11.12
  - `feat_vol_contraction:2:SHORT:h24` pnl=+0.53
  - `feat_vol_regime:0:SHORT:h24` pnl=+8.78
  - `feat_vwap_upper_dist:2:SHORT:h24` pnl=+12.06
  - `hip3_xyz_commodity_c0:feat_realized_vol_20:1:LONG:h21` pnl=+2.42
  - `hip3_xyz_equity_c0:feat_trend_slope_20:2:SHORT:h23` pnl=+3.98
- Tradable slices: native **23/24** | hip3 **87/87**
- **COMA LANES: hip3, native** — frozen with no tradable slice on an earned green record; auditions may still open.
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

- Latest scan 2026-12-15T01:04:06: errors=0 signals=43 regime_blocked=823
- this cycle: closed=0 new_signals=43 skipped=0 slot_full=43 slice_full=0 pair_held=0
- Action funnel: regime_blocked=823 | lane_gate_blocked=1 | aggregate_risk_cap_skips=0 | aggregate_risk_unknown_skips=0 | slice_full=0 | pair_held=0 | cluster_cap=0 | family_vetoed=0 | slot_full=43 | skipped=0
- **NO ACTION:** dominant blocker = `regime_blocked` (funnel={"aggregate_risk_cap_skips": 0, "aggregate_risk_unknown_skips": 0, "cluster_cap": 0, "family_vetoed": 0, "lane_gate_blocked": 1, "pair_held": 0, "regime_blocked": 823, "skipped": 0, "slice_full": 0, "slot_full": 43})
- green_gate: native_green=False hip3_green=False frozen=hip3,native islands=36 blocks=64
- aggregate_risk: ok open=20.5542 cap=171.3773 used=0.1423 remaining=146.9959 replayed=14 no_new_bars=0
- pair_errors: []

---
_Generated by scripts/daily_print.py. Read-only. Trades are paper observation only._
