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
mkdir -p .foreigners-pov/postmortems
echo '{"shipped":4,"rejected":1,"reverted":0,"first_pass_ok":2,"rounds":3}' > .foreigners-pov/pr-counts.json
D1=$(date -v-5d +%F 2>/dev/null || date -d '5 days ago' +%F); D2=$(date -v-35d +%F 2>/dev/null || date -d '35 days ago' +%F)
cat > .foreigners-pov/roles.md <<R
# Role ledger
| Date | Cycle | Role | Claims | Kept | Contradicted | Caught later |
|---|---|---|---|---|---|---|
| $D1 | $D1-invite | code-reviewer | 10 | 4 | 3 | 2 |
| $D2 | $D2-signup | code-reviewer | 8 | 3 | 2 | 1 |
| $D1 | $D1-invite | plain | 10 | 7 | 1 | 0 |
| $D2 | $D2-signup | plain | 8 | 6 | 1 | 0 |
| $D1 | $D1-invite | evaluator | 5 | 5 | 0 | 0 |
R
printf '# Rules\n- Builders set PORT before the dev server. Check: dev log shows the port. Last fired: 2026-09-20. Helped: 2 Hurt: 0\n- Every brief names the holdout. Check: brief has Holdout:. Last fired: %s. Helped: 3 Hurt: 0\n' "$D1" > .foreigners-pov/rules.md
printf '# Invite list showed members who blocked the inviter\nPull request: #12 | Seen first by: human reviewer\nClass: privacy\nShould have caught: none (no role owns who may appear in a list)\nWhy not: no role owns it\nAdded: nothing yet\n' > .foreigners-pov/postmortems/2026-11-20-invite-blocked.md
printf '# Booking export included other members phone numbers\nPull request: #15 | Seen first by: the person\nClass: privacy\nShould have caught: none\nWhy not: no role owns it\nAdded: nothing yet\n' > .foreigners-pov/postmortems/2026-12-03-export-phones.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
