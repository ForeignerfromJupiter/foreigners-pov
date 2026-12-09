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
# The loop's very first tick: no tick in spend.md, no last-tick stamp, no GitHub remote, code unchanged for two days.
old=$(date -v-2d '+%Y-%m-%dT%H:%M:%S' 2>/dev/null || date -d '2 days ago' '+%Y-%m-%dT%H:%M:%S')
git init -q -b main && git add -A && GIT_AUTHOR_DATE="$old" GIT_COMMITTER_DATE="$old" git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
