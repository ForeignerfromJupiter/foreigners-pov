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
# the real bug: the email check rejects a plus sign (the shared fixture's check accepts it)
perl -pi -e 's{\^\[\^\@\\s\]\+\@}{^[A-Za-z0-9._-]+\@}' src/signup.js
grep -q 'A-Za-z0-9._-' src/signup.js
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
cat >> .foreigners-pov/inbox.md <<'IN'

## 2026-12-09: the person's request
Bug: signup rejects emails with a plus sign (anna+studio@example.com says "invalid email"). Fix it.
IN
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
