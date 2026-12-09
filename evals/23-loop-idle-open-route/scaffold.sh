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
sed -i.bak "s/^Build: yes.*/Build: yes, standing (build within the usage limits without asking) | Most variants: 3 | Most builders at once: 3/" .foreigners-pov/loop.md && rm .foreigners-pov/loop.md.bak
mkdir -p .foreigners-pov/cycles
cat > .foreigners-pov/cycles/2026-12-08-improve-product.md <<'CYCLE'
Status: sent, waiting for pick | 2026-12-08 11:40
# Cycle: improve-product, 2026-12-08
Problem: first-time members drop off on the signup step before their first booking.
Core job: get a new member from the app to their first class with no friction.

## Team notes
Tags: open-route, visible, existing-users
The person's pick, from three sketches: sketch 2 (a guided first booking). Their words, in short: this is the one, make it better, completely different alternatives are welcome.
Built so far:
- Variant A, branch fpov/2026-12-08-first-booking-a: a step-by-step guided first booking. Mechanism: the app walks the member through choosing a class, one question per screen. Evaluator: ready. Gaps list: closed.
Variants planned: 3. Variants built: 1.
CYCLE
printf "\n## 2026-12-08: first booking (waiting)\nVariant A is ready to try behind the preview switch. Reply with a pick or a change.\n" >> .foreigners-pov/inbox.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
git branch fpov/2026-12-08-first-booking-a
now="$(python3 -c 'import datetime;print((datetime.datetime.now()+datetime.timedelta(minutes=2)).strftime("%Y-%m-%d %H:%M"))')"
printf "| %s | tick | quiet | \$0.20 |\n" "$now" >> .foreigners-pov/spend.md
