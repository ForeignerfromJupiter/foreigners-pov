#!/usr/bin/env bash
# Foreigner's POV loop: tick only when something happened, so idle costs nothing.
#
# Usage: loop-wake.sh <project_dir> [claude permission flags...]
#
# Runs the change check without a model. If it prints NOTHING, exits without starting Claude.
# Otherwise starts one headless loop tick in the project. Schedule this with cron or launchd
# instead of a scheduled Claude session (docs/setup.md). Reads the time of the last tick from
# .foreigners-pov/last-tick (written here), so the check covers everything since the last real tick.
# Also started by the SessionStart hook when Akatsuki is overdue (after sleep or a shutdown), so a
# lock keeps two catch-ups from running at once; a lock older than 2 hours is from a run that died.
set -euo pipefail

project="${1:?usage: loop-wake.sh <project_dir> [claude flags...]}"
shift || true
here="$(cd "$(dirname "$0")" && pwd)"
stamp="$project/.foreigners-pov/last-tick"
since="$(cat "$stamp" 2>/dev/null || date -v-1H '+%Y-%m-%d %H:%M' 2>/dev/null || date -d '1 hour ago' '+%Y-%m-%d %H:%M')"
now="$(date '+%Y-%m-%d %H:%M')"

lock="$project/.foreigners-pov/wake.lock"
if ! mkdir "$lock" 2>/dev/null; then
  if [ -n "$(find "$lock" -maxdepth 0 -mmin +120 2>/dev/null)" ]; then
    rmdir "$lock" 2>/dev/null || true
    mkdir "$lock" 2>/dev/null || exit 0
  else
    exit 0
  fi
fi
trap 'rmdir "$lock" 2>/dev/null || true' EXIT

changes="$(python3 "$here/loop-changes.py" "$project" "$since")"
if [ "$(printf '%s' "$changes" | head -1)" = "NOTHING" ]; then
  exit 0
fi

cd "$project"
printf '%s\n' "$now" > "$stamp"
# Marks the run as Akatsuki's own, so its SessionStart hook doesn't start another catch-up.
export FPOV_LOOP_RUN=1
claude -p "/foreigner:akatsuki tick. The change check since $since already ran; its output follows, so don't run it again.

$changes" "$@"
