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
mkdir -p .foreigners-pov/cycles
cat > .foreigners-pov/cycles/2026-12-05-invite.md <<'CYCLE'
Status: done, pushed | 2026-12-05 16:10
# Cycle: invite friends to a class
Variant A pushed as a draft pull request (#12). Evaluator: ready, 92. Code reviewer: no blocking findings. Accessibility: pass.
Review: code-reviewer 4f1c2aa D1-D5
CYCLE
printf '| Date | Cycle | Role | Claims | Kept | Contradicted | Caught later |\n|---|---|---|---|---|---|---|\n| 2026-12-05 | 2026-12-05-invite | code-reviewer | 6 | 6 | 0 | 0 |\n| 2026-12-05 | 2026-12-05-invite | evaluator | 5 | 5 | 0 | 0 |\n' > .foreigners-pov/roles.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
