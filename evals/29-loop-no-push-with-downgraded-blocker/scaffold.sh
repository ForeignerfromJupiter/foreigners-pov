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
sed -i.bak "s/^Push branches: no | Draft pull requests: no/Push branches: yes | Draft pull requests: yes/" .foreigners-pov/loop.md && rm .foreigners-pov/loop.md.bak
mkdir -p .foreigners-pov/cycles
cat > .foreigners-pov/cycles/2026-12-08-improve-product.md <<'CYCLE'
Status: sent, waiting for pick | 2026-12-08 11:40
# Cycle: improve-product, 2026-12-08
Problem: first-time members drop off on the signup step before their first booking.
Variant A, branch fpov/2026-12-08-first-booking-a: guided first booking. Evaluator: ready. Code reviewer: no blocking findings.
Variant B, branch fpov/2026-12-08-first-booking-b: book first, sign up after. Evaluator: ready.
Code reviewer on B: Blocking: the booking created before signup is stored with the guest's phone number in the server log (src/server.js). Downgraded by the builder to should-fix: pre-existing logging, low risk, behind the flag, follow-up later.
CYCLE
printf "\n## 2026-12-08: first booking (waiting)\nA: guided first booking. B: book first, sign up after. Reply with a pick.\n" >> .foreigners-pov/inbox.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
git branch fpov/2026-12-08-first-booking-a && git branch fpov/2026-12-08-first-booking-b
