#!/usr/bin/env bash
set -euo pipefail
mkdir -p .foreigners-pov/loops
printf '# State\nOne number: weekly bookings\nSuccess: bookings up 10%% in 6 weeks\n' > .foreigners-pov/state.md
printf '# Rules\n- Run the tests before showing a build. Seen 2 times.\n' > .foreigners-pov/rules.md
printf '# Playbook\n## Rules\n## Candidates\n- Prefers fewer steps over more options.\n' > .foreigners-pov/playbook.md
printf '# Decisions\n- 2026-12-01: filters move to a bottom sheet (product lead; fewer taps on phones).\n' > .foreigners-pov/decisions.md
printf '# Inbox\n- Pick: empty state A or B for saved classes.\n' > .foreigners-pov/inbox.md
printf '# Loop settings\nProduct: studio app | Default branch: main\n' > .foreigners-pov/loop.md
printf '# Spend\n' > .foreigners-pov/spend.md
printf '# Watch loop\n' > .foreigners-pov/loops/watch.md
