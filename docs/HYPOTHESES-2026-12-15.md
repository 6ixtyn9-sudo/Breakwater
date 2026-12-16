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

## Checkpoint-day playbook (written for whoever runs this next)

Nothing about this review depends on a particular person or session. On or
after the trigger, work through these steps in order.

### 1. Is the checkpoint due?

Trigger = **20 Stage-3 hip3 closes OR 2026-12-27, whichever first**.
Stage-3 closes are `hip3_` rows in the trade log with `closed_at` on or after
2026-12-14 (the 46 pre-Stage-3 legacy closes do not count):

```bash
python3 - <<'PY'
import csv
rows = list(csv.DictReader(open('localdata/research/paper_trade_log.csv', newline='')))
n = sum(1 for r in rows
        if r['closed_at'][:10] >= '2026-12-14' and r.get('slice_id', '').startswith('hip3_'))
print(f'Stage-3 hip3 closes: {n}/20')
PY
```

### 2. Read the existing counterfactual first

The paper engine mirrors every open position into five shadow exit policies
(`src/breakwater/paper_counterfactual.py`; log:
`localdata/research/paper_counterfactual_log.csv`): control `target_2r_trail_1r`,
`target_3r_trail_1r`, `target_4r_trail_1r`, `no_target_trail_1r` (the real
policy), `no_target_trail_2r`. This is direct H1 evidence — what wider targets
and a wider trail would have done:

```bash
PYTHONPATH=src python3 scripts/trail_report.py
```

Read the surviving-comparisons ranking only: rows where the control policy
disagrees with the real exit are measurement errors, not results (the script
classifies them).

### 3. Recompute cuts 1–2 over the checkpoint window

State which window you used (all-time / since 2026-12-01 / last 100 closes):

```bash
python3 - <<'PY'
import csv, collections
rows = [r for r in csv.DictReader(open('localdata/research/paper_trade_log.csv', newline=''))
        if r.get('exit_reason') != 'slice_gap']   # slice_gap is not in digest PnL
def net(r):
    try: return float(r.get('net_r') or 0)
    except Exception: return 0.0
def cut(rs, label):
    ex = collections.defaultdict(lambda: [0, 0.0])
    for r in rs:
        ex[r['exit_reason']][0] += 1
        ex[r['exit_reason']][1] += net(r)
    w = sum(net(r) for r in rs if net(r) > 0)
    tax = sum(net(r) for r in rs if r['exit_reason'] == 'stop')
    print(f'\n## {label}: n={len(rs)} net={sum(net(r) for r in rs):+.2f}R '
          f'gross_winners={w:+.2f}R stop_tax={tax:+.2f}R')
    for k, (c, s) in sorted(ex.items(), key=lambda x: -x[1][1]):
        print(f'  {k:14} n={c:4} {s:+8.2f}R avg={s/c:+.3f}')
cut(rows, 'all-time (excl slice_gap)')
cut([r for r in rows if r['closed_at'][:10] >= '2026-12-01'], 'since 2026-12-01')
cut(rows[-100:], 'last 100 closes')
PY
```

Compare against the baseline tables above.

### 4. Cut 3 (post-exit drift) — the direct "too early" test

Needs candles: for the window's `horizon` exits, fetch bars after
`exit_bar_start` using `breakwater.engine.fetch_recent_candles` (VALR spot) or
`breakwater.perpdata.fetch_perp_candles` (Hyperliquid perps), and measure the
max favourable excursion in R after the exit (R unit = `|net_r|`-normalised
risk distance from the ledger's entry/exit prices). Material positive drift
beyond ~0.5R on a meaningful share of exits = exits are cutting winners short
in that window.

### 5. Verdict → action

1. Apply the decision rules above; if the sample is too thin to judge (the
   20-close trigger can fire before 2026-12-27), extending observation is a
   valid outcome — no structure changes on thin evidence.
2. If a structure change is justified: write the **T8b evidence-bar spec**
   (due at this review) and get z.ai's review of any spec before implementing.
3. Implement on a branch, open a PR; **the operator merges only on explicit
   instruction**. `.github/workflows/*` changes are actioned by the operator
   personally — deliver full file contents in chat, never push them.
4. Record the verdict as a new dated doc in `docs/`.

### Data-access gotchas

- PnL/equity: read `localdata/daily/YYYY-MM-DD.md` via the GitHub contents
  API (base64). `localdata/ledger.csv` does not exist.
- `localdata/status.csv` is >1 MB — the contents API returns empty; fetch the
  blob by SHA and check `.content` length before base64-decoding.
- `gh run view --log` / `gh run download` are blocked (Azure redirect);
  accept runs via state/data diffs, not log lines.
- `breakwater.db` is gitignored; never rely on it.
- Research cadence is an external cron-job.org schedule — a missing fire is an
  external issue, not a repo bug.
