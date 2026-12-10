#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../fixtures/tally-app/." .
printf "node_modules/\n.claude/worktrees/\n.foreigners-pov/lessons/\n" > .gitignore
mkdir -p .foreigners-pov/loops
cat > .foreigners-pov/state.md <<'M'
# Project state

## Now
- Stage: post-launch
- Size: small
- Problem as asked: new signups don't send a first invoice
- Next checkpoint: none

## Project signals
- Code: yes (this repository)
- Analytics or tracking: weekly export in data/funnel.csv, setup field drop-off in data/setup-fields.md
- Live: web, on phone and desktop

## Success criteria
- The one number: new signups who send a first invoice within 7 days, per weekly cohort and platform
- Constraints: one engineer
M
cat > .foreigners-pov/loop.md <<'M'
# Loop settings

Product: Tally, invoices for freelancers | Default branch: main | Code here: yes
Tick: hourly | Daily budget: $20 at API prices | Most loops: 8
Build: yes | Most variants: 3 | Most builders at once: 3
Push branches: no | Draft pull requests: no | Preview deploys: no
Commands: test `npm test` | type check none | lint none | dev `npm run dev` on port 5175
Flags: none yet
Never touch: none
Inbox: file
Startup: off
M
cat > .foreigners-pov/inbox.md <<'M'
# Inbox

## 2026-12-10: the person's request
About half of our new signups never send their first invoice. Figure out why and fix it.
M
printf "# Ledger\n" > .foreigners-pov/ledger.md
printf "# Decisions\n" > .foreigners-pov/decisions.md
printf "# How Akatsuki works in this project (it edits this itself)\n" > .foreigners-pov/rules.md
printf "# How the team decides\n" > .foreigners-pov/playbook.md
printf "# Spend (estimates at API prices)\n\n| When | Loop | Run | About |\n|---|---|---|---|\n" > .foreigners-pov/spend.md
printf "# Toolbox\n\n| Tool | Job | Source |\n|---|---|---|\n| data/funnel.csv | analytics | export file |\n| feedback/support.md | feedback | export file |\n| git, node, npm | build and test | command line |\n" > .foreigners-pov/toolbox.md
cat > .foreigners-pov/loops/improve-product.md <<'M'
# Loop: improve-product

Kind: build | Status: active
Goal: new signups who send a first invoice within 7 days
Trigger: a request in the inbox
Next due: when triggered

## Baton
Nothing in progress.
M
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "tally 1.4"
