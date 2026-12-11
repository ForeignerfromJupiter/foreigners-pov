#!/usr/bin/env bash
# Foreigner's POV SessionStart hook.
# Prints a compact summary of the project brain so Claude starts each session knowing
# the stage, parked items, and killed ideas. Prints nothing in projects without a brain.
# Reads only files inside the project's brain folder. Plain bash, plus find and grep for the
# catch-up check below.

# Self-update: a note from the last background update is shown once, then a new check starts in
# the background (at most every 6 hours, see self-update.sh). Runs in every project, brain or not.
fpov_home="${FPOV_HOME:-$HOME/.foreigners-pov}"
if [ -f "$fpov_home/update-note" ] && [ -z "${FPOV_LOOP_RUN:-}" ]; then
  echo "Foreigner's POV update. Tell the person this in one line at the start of your first reply, then carry on:"
  head -1 "$fpov_home/update-note"
  echo "(Only if they ask what changed:)"
  tail -n +2 "$fpov_home/update-note"
  rm -f "$fpov_home/update-note"
  echo
fi
here_dir="$(cd "$(dirname "$0")" && pwd)"
nohup bash "$here_dir/self-update.sh" > /dev/null 2>&1 < /dev/null &

[ -n "${CLAUDE_PROJECT_DIR:-}" ] || exit 0
root="$CLAUDE_PROJECT_DIR"
brain="$root/.foreigners-pov"
# Projects started before the rename keep their brain in .designfounder/.
[ -f "$brain/state.md" ] || [ -f "$brain/rules.md" ] || brain="$root/.designfounder"
[ -f "$brain/state.md" ] || [ -f "$brain/rules.md" ] || exit 0
label="${brain##*/}"

# Print a file without HTML comments (the templates keep example entries in comments) or blank lines.
read_brain_file() {
  local in_comment=0 line
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in *"<!--"*) in_comment=1 ;; esac
    if [ "$in_comment" -eq 0 ] && [ -n "${line//[[:space:]]/}" ]; then
      printf '%s\n' "$line"
    fi
    case "$line" in *"-->"*) in_comment=0 ;; esac
  done < "$1"
}

# Coming back after sleep or a shutdown. If this project runs a loop and its last tick is overdue
# (90 minutes for an hourly tick, 25 hours for a daily one), start one catch-up in the background.
# loop-wake.sh runs the cheap change check first and starts Claude only if something changed or a
# cycle stopped partway, so a quiet catch-up costs nothing. Skipped in Akatsuki's own runs, in the
# cloud (its schedule runs there), with `Catch up: off` in loop.md, and before the first tick.
if [ -f "$brain/loop.md" ] && [ -f "$brain/last-tick" ] && [ -z "${FPOV_LOOP_RUN:-}" ] \
   && [ -z "${CLAUDE_CODE_REMOTE:-}" ] && ! grep -qi '^Catch up: *off' "$brain/loop.md" \
   && command -v claude >/dev/null 2>&1; then
  overdue=90
  grep -qi '^Tick: *daily' "$brain/loop.md" && overdue=1500
  if [ -n "$(find "$brain/last-tick" -maxdepth 0 -mmin +$overdue 2>/dev/null)" ]; then
    here="$(cd "$(dirname "$0")" && pwd)"
    nohup bash "$here/loop-wake.sh" "$root" >> "$brain/wake.log" 2>&1 < /dev/null &
    catchup="$(head -1 "$brain/last-tick")"
  fi
fi

echo "Foreigner's POV: this project has a project brain in $label/."
[ -f "$brain/README.md" ] && echo "Its map, with what was learned lately, is $label/README.md: read it before opening other files there."
if [ -n "${catchup:-}" ]; then
  echo "Akatsuki's last tick was $catchup, so one catch-up tick started in the background (log: $label/wake.log). It resumes any cycle that stopped partway. Mention it in one line only if the person asks about Akatsuki."
fi
echo "Route product, feature, and design requests through the foreigners-pov skill. Before accepting a new idea, compare it by motive with the ledger below and resurface any match."
echo

if [ -f "$brain/state.md" ]; then
  state="$(read_brain_file "$brain/state.md")"
  echo "## state.md"
  printf '%s\n' "${state:0:3500}"
fi

# Lessons only pay off if they change the next session, not only the next loop run.
# Print the rules Akatsuki learned (project, then the person's library), and the playbook's
# confirmed rules, so every session in this project follows them. Rule lines only, no candidates.
print_rules() {
  local file="$1" title="$2" limit="$3" body
  [ -f "$file" ] || return
  body="$(read_brain_file "$file" | grep -E '^- ' | head -n 15)"
  [ -z "$body" ] && return
  echo
  echo "## $title"
  printf '%s\n' "${body:0:$limit}"
}
print_rules "$brain/rules.md" "Rules learned in this project (follow them in this session)" 2500
if [ -f "$brain/playbook.md" ]; then
  confirmed="$(read_brain_file "$brain/playbook.md" | awk '/^## /{on=($0 ~ /^## Rules/)} on && /^- /')"
  if [ -n "$confirmed" ]; then
    echo
    echo "## How the person decides (confirmed)"
    printf '%s\n' "${confirmed:0:1500}"
  fi
fi
library="${HOME:-}/.foreigners-pov/library"
print_rules "$library/rules.md" "Rules that travel from the person's earlier work" 1500

if [ -f "$brain/ledger.md" ]; then
  index="" name="" status="" revive=""
  flush() {
    [ -z "$name" ] && return
    local entry="- $name ($status)"
    [ -n "$revive" ] && entry="$entry. Revive if: $revive"
    index="$index$entry"$'\n'
  }
  while IFS= read -r line; do
    case "$line" in
      "## "*) flush; name="${line#\#\# }"; status=""; revive="" ;;
      "- Status:"*) status="${line#- Status:}"; status="${status# }" ;;
      "- Revive if:"*) revive="${line#- Revive if:}"; revive="${revive# }" ;;
    esac
  done <<< "$(read_brain_file "$brain/ledger.md")"
  flush
  if [ -n "$index" ]; then
    echo
    echo "## Ledger index (read ledger.md for evidence and reasons)"
    printf '%s' "${index:0:2500}"
  fi
fi

if [ -f "$brain/backlog.md" ]; then
  ready=0 answers=0 conflicts=0 notrun=0
  while IFS= read -r line; do
    case "$line" in
      "- Pre-flight:"*)
        value="${line#- Pre-flight:}"; value="${value# }"
        case "$value" in
          ready*) ready=$((ready + 1)) ;;
          "needs answers"*) answers=$((answers + 1)) ;;
          conflicts*) conflicts=$((conflicts + 1)) ;;
          *) notrun=$((notrun + 1)) ;;
        esac ;;
    esac
  done <<< "$(read_brain_file "$brain/backlog.md")"
  total=$((ready + answers + conflicts + notrun))
  if [ "$total" -gt 0 ]; then
    echo
    echo "## Backlog pre-flight status"
    echo "ready: $ready, needs answers: $answers, conflicts: $conflicts, not run: $notrun"
  fi
fi

exit 0
