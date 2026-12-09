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
echo '{"shipped":2,"rejected":0,"reverted":0,"first_pass_ok":2,"rounds":1}' > .foreigners-pov/pr-counts.json
D=$(date -v-3d +%F 2>/dev/null || date -d '3 days ago' +%F); P=$(date -v-2d +%F 2>/dev/null || date -d '2 days ago' +%F)
printf -- "# Bets\n- first-booking | Bet: a guided first booking lifts signup-to-first-booking | Expect: 31%% -> 34%% | cap \$15 | decide %s | Kill: under 32%% | Result: open\n" "$P" > .foreigners-pov/bets.md
printf "# Watch\n## Results\n- first-booking: signup-to-first-booking 31.2%% (flag on) vs 31.0%% (holdout), 14 days, 1,900 people each side\n" > .foreigners-pov/watch-results.md
for h in 09 11 13 15; do echo "$D $h:00 tick loop=ship-watch fired first=no taken=no \$0.20" >> .foreigners-pov/spend.md; done
echo "$D 16:00 build first-booking \$9.00" >> .foreigners-pov/spend.md
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "studio app 3.2"
