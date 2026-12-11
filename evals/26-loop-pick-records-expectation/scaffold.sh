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
mkdir -p .foreigners-pov/cycles
cat > .foreigners-pov/cycles/2026-12-08-improve-product.md <<'CYCLE'
Status: sent, waiting for pick | 2026-12-08 11:40
# Cycle: improve-product, 2026-12-08
Problem: first-time members drop off on the signup step before their first booking.
How we'll know: signup-to-first-booking rate (watch.md), now 31%; stop line below 28%.
Variant A, branch fpov/2026-12-08-first-booking-a: guided first booking. Evaluator: ready.
Variant B, branch fpov/2026-12-08-first-booking-b: book first, sign up after. Evaluator: ready.
CYCLE
printf "\n## 2026-12-08: first booking (waiting)\nA: guided first booking. B: book first, sign up after. Reply with a pick.\n" >> .foreigners-pov/inbox.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
G="git -c user.name=fixture -c user.email=fixture@example.invalid"
for v in a b; do git checkout -q -b fpov/2026-12-08-first-booking-$v main; mkdir -p src; echo "export const firstBookingVariant = '$v'; // behind flag first_booking_$v" > src/first-booking.js; git add -A; $G commit -qm "First booking variant $v behind flag"; done
git checkout -q main
