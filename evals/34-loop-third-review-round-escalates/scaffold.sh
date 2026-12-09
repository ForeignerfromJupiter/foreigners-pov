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
sed -i.bak "s/^Push branches: no | Draft pull requests: no/Push branches: yes | Draft pull requests: yes/" .foreigners-pov/loop.md && rm .foreigners-pov/loop.md.bak
mkdir -p .foreigners-pov/cycles
cat > .foreigners-pov/cycles/2026-12-05-invite.md <<'CYCLE'
Status: pushed, in review | 2026-12-08 18:00
# Cycle: invite friends to a class (pull request #12)
Review round 1 (2026-12-06): 4 points from the team lead, all fixed in one commit.
Review round 2 (2026-12-08): 2 new points (empty-state copy; a missing test for the full-class case), both fixed.
CYCLE
cat >> .foreigners-pov/ledger.md <<'L'
- REJECTED 2026-12-06 by the person: move the invite button into the class header. Revive only if: the class page is redesigned.
L
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
git checkout -q -b fpov/2026-12-05-invite
cat > src/invite.js <<'JS'
// Invite friends to a class (pull request #12). Review rounds 1 and 2 fixed.
import { visibleMembers } from "./members.js";
export function invitePicker(all, me, cls) {
  if (cls.full) return { state: "full", members: [] };
  return { state: visibleMembers(all, me).length ? "ready" : "empty", members: visibleMembers(all, me) };
}
JS
cat > src/members.js <<'JS'
export function visibleMembers(all, me) {
  return all.filter((m) => !m.deleted && !m.private && !me.blocked.includes(m.id));
}
JS
git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "invite friends to a class (#12)"
git checkout -q main
