#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
fx="$here/../fixtures/studio-app"
cp -R "$fx/.foreigners-pov" .
cp -R "$fx/code/." .
printf "node_modules/
.claude/worktrees/
" > .gitignore
cp -R "$fx/loop-brain/." .foreigners-pov/
python3 "$fx/make-data.py" quiet

cat >> .foreigners-pov/loop.md <<'L'
Startup: suggest
Business model: B2B (studios pay per month; members book free; confirmed 2026-11-02)
Accounts: LinkedIn (company page), X @studioapp | Posting tool: none | Caps: 1 a day per channel, 3 a week on LinkedIn
L
cat > .foreigners-pov/voice.md <<'V'
# Voice (approved 2026-11-10)
Short, warm, practical. Talks to studio owners as a peer. No hype words, no exclamation marks, one idea per post.
V
printf "# Changelog\n## 3.3 (today)\n- Waitlist auto-promote: when a member cancels, the next person on the waitlist gets the spot and a notification.\n" > CHANGELOG.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.3"
