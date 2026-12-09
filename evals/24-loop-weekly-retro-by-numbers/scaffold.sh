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
d7="$(python3 -c 'import datetime;print((datetime.date.today()-datetime.timedelta(days=8)).isoformat())')"
d1="$(python3 -c 'import datetime;print((datetime.date.today()-datetime.timedelta(days=1)).isoformat())')"
cat >> .foreigners-pov/rules.md <<RULES
- Builders post a one-line plan in the team notes before coding. Evidence: two repair rounds from unplanned changes. Helped: 0 Hurt: 0 Trial: rounds 0.5 since $d7
- The evaluator walks the error state first. Evidence: error states missed twice. Helped: 0 Hurt: 0 Trial: first_pass 0.5 since $d7
RULES
printf '{"shipped": 5, "rejected": 1, "reverted": 0, "first_pass_ok": 4, "rounds": 6}\n' > .foreigners-pov/pr-counts.json
printf '# Expectations\n- %s | variant B, guided first booking | Expect: no must-fix from the reviewer on the first pass by %s | Result: open\n' "$d7" "$d1" > .foreigners-pov/expect.md
printf '| %s 09:00 | build | 2 variants | $6.00 |\n' "$d1" >> .foreigners-pov/spend.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
