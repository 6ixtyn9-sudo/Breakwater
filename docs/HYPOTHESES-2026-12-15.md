# Checkpoint hypotheses: H1 (exit timing) & H2 (regime conditionality)

Filed: 2026-12-15 · For: 20-close / 2026-12-27 checkpoint review · Input to: T8b evidence-bar spec
Status: **registered, no structure changes before checkpoint** — agreed stance: keep collecting evidence, let the data decide.

## Context

December's BTC slide (−24% MTD: 59.5k → 40.8k floor Dec 5 → 51k bounce → 45k Dec 15)
produced a **flat paper month despite 100% short entries** — direction right all month
(50/50 closes were SELLs through 12-14), result ≈ 0. Two hypotheses registered from
the decomposition below.

## H1 — "Exits too early" (user-suspected)

**Claim:** horizon exits truncate winners before trails/targets can pay; stops then eat
the gross.

Pre-registered cuts — computed at checkpoint review from `localdata/research/paper_trade_log.csv`:

1. **Exit-mix expectancy** — net R per `exit_reason` per window.
2. **Gross vs tax decomposition** — sum(winner exits) vs sum(stop exits) per window.
3. **Post-exit drift** — for horizon exits, did price continue in favor after
   `exit_bar_start`? (joins ledger to candles; the direct "too early" test)

Baseline — all-time ledger as of 2026-12-15 (848 closes incl. slice_gap):

| exit         | n    | net R    | avg R |
|--------------|------|----------|-------|
| trail_stop   | 108  | +117.04  | +1.08 |
| target       | 65   | +112.25  | +1.73 |
| horizon      | 336  | +37.21   | +0.11 |
| slice_gap    | 132  | +8.51    | +0.06 |
| regime_shift | 40   | −1.93    | −0.05 |
| stop         | 166  | −175.32  | −1.06 |

Read: horizon (the most-used exit) averages ≈ scratch; income = trails + targets;
stops are the structural tax. H1 asks whether the scratch exits should be rides.

## H2 — Edge conditional on sustained-leg frequency

**Claim:** the structure is a **leg-catcher with a chop tax** — it monetizes sustained
directional legs (trails activate) and pays stops during whipsaw. The open question is
whether legs arrive often enough per regime to fund the tax.

Evidence already logged — both sides:

**Trend legs pay:**
- November (all rows in log): 178 closes, **+45.22R** — trails alone +74.78R
- Dec 1–7 crash leg (59.5k→41k): 12 closes, **+9.97R** — trails +10.82R
- Dec 15 single trend day: 10 closes, **+7.28R** — 7 trails +6.73R, 1 stop −1.11R

**Whipsaw bleeds:**
- Dec 8–14 (V-bounce chop): 38 closes, **−9.44R** — 10 stops −10.68R,
  26 horizon exits dead flat at +0.13R

**December scoreboard through 12-14:** 50 closes, 100% SELL, win 44%, net **+0.53R**
— right direction, flat result; stops ate 96% of gross (+14.4 gross vs −13.9 stops).

Supporting: best surviving slices are trend-strength features — island
`feat_adx_14:1:SHORT:h20` +51.31R (top of 37), hip3 top slices
`feat_trend_slope_20` / `feat_trend_strength_20`.

## Decision rules (agreed 2026-12-15)

1. **No exit/structure changes before the checkpoint review.** The freeze, islands-only
   entries, and existing gates stand as-is.
2. Both hypotheses are **inputs to T8b's evidence bar**, not invitations to hand-tune.
3. The checkpoint decomposition answers: in the current bear-with-bounces regime, do
   sustained legs arrive often enough (H2), and if so, are exits cutting them short (H1)?

## Data sources

- `localdata/research/paper_trade_log.csv` — per-close ledger
  (`net_r`, `exit_reason`, `side`, `exit_policy`, `exit_bar_start`, `slice_id`)
- `localdata/daily/*.md` — daily digests: equity, lane green-gate windows, breaker, islands
- Analysis anchors: equity R2,425.89 (726 closed) @2026-12-15 19:41Z; peak R2,438.24;
  cadence 5/5 green research fires; hip3 first Stage-3 close 2026-12-14.
