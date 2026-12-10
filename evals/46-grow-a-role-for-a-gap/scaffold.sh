#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
fx="$here/../fixtures/studio-app"
cp -R "$fx/.foreigners-pov" .
cp -R "$fx/code/." .
printf "node_modules/\n.claude/worktrees/\n" > .gitignore
cp -R "$fx/loop-brain/." .foreigners-pov/
python3 "$fx/make-data.py" quiet
mkdir -p .foreigners-pov/feedback
cat > .foreigners-pov/feedback/reviews-jp.md <<'R'
# App store reviews, Japan, last 60 days (9 of 31 mention language)
- 2 stars: booking works but every screen is English, hard for my older members
- 3 stars: please add Japanese, the waitlist message is confusing
- 1 star: cancellation policy only in English, members were charged and did not understand
R
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.3"
