#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
fx="$here/../fixtures/studio-app"
cp -R "$fx/.foreigners-pov" .
cp -R "$fx/code/." .
printf "node_modules/\n.claude/worktrees/\n.foreigners-pov/lessons/\n" > .gitignore
cp -R "$fx/loop-brain/." .foreigners-pov/
python3 "$fx/make-data.py" quiet
sed -i.bak "s/^- Code: no.*/- Code: yes, the signup flow (src\/, public\/)/" .foreigners-pov/state.md && rm .foreigners-pov/state.md.bak
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
echo '{"shipped":1,"rejected":0,"reverted":0,"first_pass_ok":1,"rounds":0}' > .foreigners-pov/pr-counts.json
W=$(date -v-9d +%F 2>/dev/null || date -d '9 days ago' +%F); R=$(date -v-16d +%F 2>/dev/null || date -d '16 days ago' +%F)
printf "\n## %s: first booking, A or B (waiting)\nA: guided first booking. B: book first, sign up after. Reply with a pick.\n" "$W" >> .foreigners-pov/inbox.md
echo "$R 09:00 watch check \$0.50" >> .foreigners-pov/spend.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
