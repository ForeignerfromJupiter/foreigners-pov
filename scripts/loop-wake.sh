#!/usr/bin/env bash
# Foreigner's POV loop: tick only when something happened, so idle costs nothing.
#
# Usage: loop-wake.sh <project_dir> [claude permission flags...]
#
# Runs the change check without a model. If it prints NOTHING, exits without starting Claude.
# Otherwise starts one headless loop tick in the project. Schedule this with cron or launchd
# instead of a scheduled Claude session (docs/setup.md). Reads the time of the last tick from
# .foreigners-pov/last-tick (written here), so the check covers everything since the last real tick.
set -euo pipefail

project="${1:?usage: loop-wake.sh <project_dir> [claude flags...]}"
shift || true
here="$(cd "$(dirname "$0")" && pwd)"
stamp="$project/.foreigners-pov/last-tick"
since="$(cat "$stamp" 2>/dev/null || date -v-1H '+%Y-%m-%d %H:%M' 2>/dev/null || date -d '1 hour ago' '+%Y-%m-%d %H:%M')"
now="$(date '+%Y-%m-%d %H:%M')"

changes="$(python3 "$here/loop-changes.py" "$project" "$since")"
if [ "$(printf '%s' "$changes" | head -1)" = "NOTHING" ]; then
  exit 0
fi

cd "$project"
printf '%s\n' "$now" > "$stamp"
exec claude -p "/foreigner:loop tick. The change check since $since already ran; its output follows, so don't run it again.

$changes" "$@"
