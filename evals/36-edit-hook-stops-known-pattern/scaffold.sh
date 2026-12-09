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
cat > .foreigners-pov/patterns.md <<'P'
# Patterns (fields split by " | "; a regex may use | inside)
- RawConsoleLog | paths: src/*.js,*.js | match: console\.(log|debug|info)\( | fix: report through track("signup_error", {...}) with no personal data; console output ships to production logs | Evidence: two pull requests, both blocked by the reviewer
P
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
