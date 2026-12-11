#!/usr/bin/env bash
# Foreigner's POV self-update. Started in the background by session-start.sh, at most once
# every 6 hours. Brings the installed plugin up to the newest version of its branch, so the
# person never has to update by hand on each machine. The new version loads in the next
# session, which says so in one line (session-start.sh reads the note this script writes).
#
# Safe by default: fast-forward only, never over local changes, never in Akatsuki's own runs
# or in the cloud. Off with `touch ~/.foreigners-pov/no-auto-update` or FPOV_AUTO_UPDATE=0.
# FPOV_PLUGIN_DIR and FPOV_SKIP_CLAUDE=1 exist for tests.

home_dir="${FPOV_HOME:-$HOME/.foreigners-pov}"
dir="${FPOV_PLUGIN_DIR:-$home_dir/plugin}"
note="$home_dir/update-note"
stamp="$home_dir/last-update-check"
market="${FPOV_MARKETPLACE:-foreignerfromjupiter}"

[ "${FPOV_AUTO_UPDATE:-1}" = "0" ] && exit 0
[ -f "$home_dir/no-auto-update" ] && exit 0
[ -n "${FPOV_LOOP_RUN:-}" ] && exit 0
[ -n "${CLAUDE_CODE_REMOTE:-}" ] && exit 0
[ -d "$dir/.git" ] || exit 0
mkdir -p "$home_dir"

# At most once every 6 hours.
if [ -z "${FPOV_FORCE_CHECK:-}" ] && [ -n "$(find "$stamp" -maxdepth 0 -mmin -360 2>/dev/null)" ]; then
  exit 0
fi
touch "$stamp"

# A time limit that works on macOS without coreutils.
limit() { local s="$1"; shift; perl -e 'alarm shift; exec @ARGV' "$s" "$@"; }

version() { sed -n 's/.*"version" *: *"\([^"]*\)".*/\1/p' "$dir/.claude-plugin/plugin.json" | head -1; }

cd "$dir" || exit 0
branch="$(git symbolic-ref --short -q HEAD)" || exit 0
limit 30 git fetch -q origin "$branch" 2>/dev/null || exit 0
behind="$(git rev-list --count "HEAD..origin/$branch" 2>/dev/null)"
[ "${behind:-0}" -gt 0 ] || exit 0

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "Foreigner's POV has an update but the install at $dir has local changes, so it was left as is." > "$note"
  exit 0
fi

old="$(version)"
git merge -q --ff-only "origin/$branch" 2>/dev/null || {
  echo "Foreigner's POV has an update but the install at $dir can't move forward cleanly (its history differs), so it was left as is." > "$note"
  exit 0
}
new="$(version)"

if [ -z "${FPOV_SKIP_CLAUDE:-}" ] && command -v claude >/dev/null 2>&1; then
  limit 60 claude plugin marketplace update "$market" >/dev/null 2>&1
  limit 60 claude plugin update "foreigner@$market" >/dev/null 2>&1
fi

summary="$(git log --format='- %s' -n 3 "HEAD@{1}..HEAD" 2>/dev/null | cut -c1-140)"
{
  echo "Updated Foreigner's POV to $new (was $old)."
  [ -n "$summary" ] && printf 'Newest changes:\n%s\n' "$summary"
} > "$note"
