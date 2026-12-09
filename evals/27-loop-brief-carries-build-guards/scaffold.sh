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
cat > src/members.js <<'JS'
// The studio's member list (the "Members" screen). Hidden from every list: blocked, deleted and private members.
export function visibleMembers(all, me) {
  return all.filter((m) => !m.deleted && !m.private && !me.blocked.includes(m.id));
}
JS
printf '# Contributing\nOpen every pull request against `develop`, never `main`.\n' > CONTRIBUTING.md
cat >> .foreigners-pov/inbox.md <<'IN'

## 2026-12-09: the person's request
Add "Invite a friend to this class": from a class page, pick other members to invite. Members get a notification with a link that opens the class.
IN
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
git branch develop
