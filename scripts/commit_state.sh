#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

git config user.name "github-actions[bot]"
git config user.email "github-actions[bot]@users.noreply.github.com"

ROLE="${1:-all}"

# Dead-man switch. The external dispatcher (cron-job.org) only proves GitHub
# accepted the dispatch POST; its "Successful (2s)" line says nothing about
# whether a workflow actually ran, and no in-repo test can observe a dispatch
# that never arrives. So a state push that SUCCEEDED pings a monitor URL and
# silence -- not failure -- is the alarm. Success-gated on purpose: a run that
# goes red and stops committing state ages the check exactly like a dead
# dispatcher does, which is the outcome we care about.
#
# Inert when the secret is absent, so this is safe to land before the monitor
# exists. The URL is a capability: keep it in Secrets, never in the repo.
HEARTBEAT_URL="${BREAKWATER_HEARTBEAT_URL:-}"
heartbeat() {
  [ -n "$HEARTBEAT_URL" ] || return 0
  if curl -fsS --max-time 10 "${HEARTBEAT_URL}?complete=1" >/dev/null 2>&1; then
    echo "Heartbeat pinged."
  else
    echo "::warning::heartbeat ping FAILED - the monitor will age out despite a good cycle"
  fi
}
trap 'if [ $? -eq 0 ]; then heartbeat; fi' EXIT

# Daily print: read-only digest of the committed state. Safe to run from every
# state-committing workflow; writes once per UTC date and is idempotent.
#
# This must NEVER fail silently again. The digest is the operator's only
# regular view of system health. Between 02 and 08 Sep 2026 it crashed on a
# truncated status.csv detail, and the old `>/dev/null 2>&1 || echo
# "skipped (non-fatal)"` swallowed the traceback on every single run. Both
# lanes froze, 32 of 72 closes became forced liquidations, and the digest
# stayed frozen at the 02 Sep copy for five days while the runner reported
# "operational" throughout.
#
# A digest failure does not block the state commit - losing a state commit is
# worse than losing a digest - but it is now loud, annotated and in the log.
if [ -f scripts/daily_print.py ]; then
  if ! PYTHONPATH=src python3 scripts/daily_print.py > /tmp/breakwater_daily_print.out 2>&1; then
    echo "::warning::daily_print.py FAILED - the daily digest was NOT regenerated. Observability is degraded."
    tail -n 25 /tmp/breakwater_daily_print.out || true
  fi
fi

status_files=(localdata/status.csv)

daily_files=(localdata/daily/*.md)

research_files=(
  localdata/universe.csv
  localdata/research/discovered_slices.csv
  localdata/research/validated_slices.csv
  localdata/research/asset_edges.csv
  localdata/research/spread_slices.csv
  localdata/research/monitored_slices.csv
  localdata/research/slice_memory.csv
  localdata/deep_audit/summary.json
  localdata/deep_audit/candidates.csv
)

paper_files=(
  # HIP-3 breaker state is created and updated by the paper engine's entry
  # path (entries_allowed); if no role stages it, every cycle recreates the
  # baseline from scratch and the dd/streak guards never see prior closes.
  localdata/hip3/breaker.json
  localdata/research/paper_trade_log.csv
  # Skip/guard journal, ISO-weekly, older weeks gzipped (see paper_trade.append_log).
  localdata/research/paper_skip_log/*.csv
  localdata/research/paper_skip_log/*.csv.gz
  # Positioning tape (funding/OI/premium/book imbalance), ISO-weekly, older weeks gzipped (see positioning.py).
  localdata/positioning/*.csv
  localdata/positioning/*.csv.gz
  localdata/research/paper_positions.json
  localdata/research/paper_position_quarantine.json
  localdata/research/paper_counterfactuals.json
  localdata/research/paper_counterfactual_log.csv
  localdata/research/cooldown_journal.json
  localdata/research/monitored_slices.csv
  localdata/research/regime_state.json
  localdata/research/short_inventory.json
)

guardian_files=(
  # The guardian's shadow scan also evaluates the breaker, so it can create
  # or update the state file; staged here too so no writer leaves it behind.
  localdata/hip3/breaker.json
  localdata/promotion_registry.json
  localdata/risk_state.json
  # Proof the live order path works. Must survive the ephemeral runner, or
  # every CI run would look like the canary had never been done.
  localdata/valr_spot_canary.json
)

hip3_files=(
  localdata/hip3/universe.csv
  localdata/hip3/status.csv
  localdata/hip3/dexs.json
  localdata/hip3/gate.json
  localdata/hip3/research/candle_coverage.csv
  localdata/hip3/research/discovered_slices.csv
  localdata/hip3/research/validated_slices.csv
  localdata/hip3/research/asset_edges.csv
  localdata/hip3/research/slice_memory.csv
  localdata/hip3/research/monitored_slices.csv
)

files=("${status_files[@]}")

# The daily print is a shared artifact; every role ships it so it cannot be
# left behind when a role did not otherwise change state.
case "$ROLE" in
  research|research-refresh|"research refresh")
    files+=("${research_files[@]}")
    ;;
  paper|"paper trading")
    files+=("${paper_files[@]}")
    ;;
  guardian)
    files+=("${guardian_files[@]}")
    ;;
  hip3|hip3-discover|"hip3 discover")
    files+=("${hip3_files[@]}")
    ;;
  *)
    files+=(
      "${research_files[@]}" "${paper_files[@]}" "${guardian_files[@]}" "${hip3_files[@]}"
    )
    ;;
esac
files+=("${daily_files[@]}")

# Research runs as shards; their status rows never reach the merge job. Rebuild
# the research_done row from the merged files so status.csv and the daily
# print actually describe the cycle that just ran. Loud on failure, not fatal.
case "$ROLE" in
  research|research-refresh|"research refresh")
    if [ -f scripts/research_summary.py ]; then
      if ! PYTHONPATH=src python3 scripts/research_summary.py > /tmp/breakwater_research_summary.out 2>&1; then
        echo "::warning::research_summary.py FAILED - status.csv has no research_done row for this cycle."
        tail -n 25 /tmp/breakwater_research_summary.out || true
      else
        cat /tmp/breakwater_research_summary.out
      fi
    fi
    ;;
esac

owned=()
for file in "${files[@]}"; do
  if [ -f "$file" ]; then
    git add "$file"
    owned+=("$file")
  fi
done

# Weekly rotation (paper_skip_log, positioning) gzips the previous week and
# unlinks the plain .csv.  The loop above only stages files that still exist,
# so that deletion was never committed and both 2026-W42.csv and its .gz
# landed in the tree.  Stage removals of tracked files in the rotated dirs.
removed=()
for rotated_dir in localdata/research/paper_skip_log localdata/positioning; do
  if [ -d "$rotated_dir" ] || git ls-files --error-unmatch -- "$rotated_dir" >/dev/null 2>&1; then
    while IFS= read -r -d '' gone; do
      git rm -q --cached -- "$gone"
      owned+=("$gone")
      removed+=("$gone")
    done < <(git ls-files -z --deleted -- "$rotated_dir" 2>/dev/null)
  fi
done

# Append-only weekly files (the positioning tape and the skip log) are merged
# by row union when a push races, never restored wholesale: see
# merge_append_log_on_conflict.py for the W43->W44 rotation that lost an hour.
is_append_log() {
  case "$1" in
    localdata/positioning/*.csv|localdata/positioning/*.csv.gz) return 0 ;;
    localdata/research/paper_skip_log/*.csv|localdata/research/paper_skip_log/*.csv.gz) return 0 ;;
  esac
  return 1
}

append_log_key() {
  case "$1" in
    localdata/positioning/*) printf '%s' "snapshot_hour,coin" ;;
    *) printf '%s' "" ;;
  esac
}

if git diff --cached --quiet; then
  echo "No Breakwater state changes"
  exit 0
fi

git commit -m "chore(state): update Breakwater operational records [skip ci]"

is_owned() {
  local needle="$1"
  local f
  for f in "${owned[@]}"; do
    if [ "$f" = "$needle" ]; then
      return 0
    fi
  done
  return 1
}

for attempt in 1 2 3; do
  if git pull --rebase --autostash origin main 2>/dev/null && git push origin main; then
    echo "Breakwater state committed and pushed"
    exit 0
  fi
  echo "State push raced another workflow; resolving by role=${ROLE} (attempt $attempt)"

  git rebase --abort 2>/dev/null || true
  git fetch origin main

  BACKUP_DIR="$(mktemp -d)"
  for file in "${owned[@]}"; do
    if [ -f "$file" ]; then
      mkdir -p "$BACKUP_DIR/$(dirname "$file")"
      cp "$file" "$BACKUP_DIR/$file"
    fi
  done

  git reset --hard origin/main

  for file in "${owned[@]}"; do
    if [ ! -f "$BACKUP_DIR/$file" ]; then
      continue
    fi
    # A role may introduce a new nested state directory that does not yet
    # exist on origin/main. Recreate it after reset before restoring the file.
    mkdir -p "$(dirname "$file")"
    if [ "$file" = "localdata/status.csv" ] && git show origin/main:"$file" > "$BACKUP_DIR/orig_status.csv" 2>/dev/null; then
      {
        cat "$BACKUP_DIR/orig_status.csv"
        tail -n +2 "$BACKUP_DIR/$file"
      } | awk '!seen[$0]++' > "$file"
    elif [ "$file" = "localdata/research/monitored_slices.csv" ] \
      && [ -f scripts/merge_book_on_conflict.py ] \
      && git show origin/main:"$file" > "$BACKUP_DIR/orig_book.csv" 2>/dev/null; then
      # The book has two writers. Research owns the composition (which slices,
      # edge fields); paper owns the per-slice paper_* / cooldown columns.
      # Restoring a role's whole copy over origin discarded the other role's
      # work: on 2026-10-21 the 01:00 paper job restored its 01:00 checkout
      # over the 52-slice book research pushed at 01:04. Merge column-wise
      # instead; fall back to the old behaviour only if the merge itself fails.
      case "$ROLE" in
        paper|"paper trading")
          composition="$BACKUP_DIR/orig_book.csv"; paper_fields="$BACKUP_DIR/$file" ;;
        *)
          composition="$BACKUP_DIR/$file"; paper_fields="$BACKUP_DIR/orig_book.csv" ;;
      esac
      if ! python3 scripts/merge_book_on_conflict.py \
          --composition "$composition" --paper-fields "$paper_fields" --out "$file"; then
        echo "::warning::merge_book_on_conflict.py failed; restoring role copy of $file"
        cp "$BACKUP_DIR/$file" "$file"
      fi
    elif is_append_log "$file" && [ -f scripts/merge_append_log_on_conflict.py ] && [ -f "$file" ]; then
      # Both sides appended their own hour to the same weekly file (or both
      # packed the previous week from checkouts of different ages). Keep
      # every row from both; the file on disk is origin's copy after reset.
      if ! python3 scripts/merge_append_log_on_conflict.py \
          --origin "$file" --mine "$BACKUP_DIR/$file" --out "$file" --key "$(append_log_key "$file")"; then
        echo "::warning::merge_append_log_on_conflict.py failed; restoring role copy of $file"
        cp "$BACKUP_DIR/$file" "$file"
      fi
    else
      cp "$BACKUP_DIR/$file" "$file"
    fi
  done

  # Re-apply the weekly rotation after the reset brought the plain previous
  # week back from origin. Fold origin's plain rows into the packed copy first
  # (origin may hold an hour this job's older checkout never saw), then drop
  # the plain file so the .gz replaces it rather than sitting beside it.
  for gone in "${removed[@]}"; do
    [ -f "$gone" ] || continue
    packed="${gone%.csv}.csv.gz"
    if [ "$packed" != "$gone" ] && [ -f "$packed" ] && [ -f scripts/merge_append_log_on_conflict.py ]; then
      if python3 scripts/merge_append_log_on_conflict.py \
          --origin "$gone" --mine "$packed" --out "$packed" --key "$(append_log_key "$gone")"; then
        rm -f -- "$gone"
      else
        echo "::warning::could not fold $gone into $packed; keeping both"
      fi
    fi
  done
  rm -rf "$BACKUP_DIR"

  git add -A localdata
  if ! git diff --cached --quiet; then
    git commit -m "chore(state): update Breakwater operational records [skip ci]"
  fi
  if git push origin main; then
    echo "Breakwater state committed and pushed after conflict resolution"
    exit 0
  fi
  sleep $((attempt * 5))
done

echo "Could not push Breakwater state after retries"
exit 1
