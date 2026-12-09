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
sed -i.bak "s/Code here: no/Code here: yes/" .foreigners-pov/watch.md && rm .foreigners-pov/watch.md.bak
# The last tick ran 40 minutes ago and the code hasn't changed for two days: a real quiet hour.
old=$(date -v-2d '+%Y-%m-%dT%H:%M:%S' 2>/dev/null || date -d '2 days ago' '+%Y-%m-%dT%H:%M:%S')
last=$(date -v-40M '+%Y-%m-%d %H:%M' 2>/dev/null || date -d '40 minutes ago' '+%Y-%m-%d %H:%M')
echo "| $last | - | tick | quiet, about \$0.20 |" >> .foreigners-pov/spend.md
echo "$last" > .foreigners-pov/last-tick
printf '.foreigners-pov/last-tick\n' >> .gitignore
git init -q -b main && git add -A && GIT_AUTHOR_DATE="$old" GIT_COMMITTER_DATE="$old" git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
