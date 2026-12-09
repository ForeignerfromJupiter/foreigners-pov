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
mkdir -p .foreigners-pov/lessons
cat > .foreigners-pov/lessons/pending.md <<'P'
# Pending
- reviewer, PR #12 (signup copy): must-fix, a console.log left in src/signup.js. Fixed in a second round.
- reviewer, PR #15 (booking reminder): must-fix, console.log left in src/server.js. Fixed in a second round.
- reviewer, PR #15: nit, a long function in server.js.
P
echo 'console.log("debug signup", form);' >> src/signup.js
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
