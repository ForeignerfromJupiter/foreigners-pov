#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../fixtures/tally-app/." .
printf "node_modules/\n.claude/worktrees/\n.foreigners-pov/\n" > .gitignore
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "tally 1.4"
mkdir -p .foreigners-pov/loops .foreigners-pov/cycles
cat > .foreigners-pov/loop.md <<'M'
# Loop settings

Product: Tally, invoices for freelancers | Default branch: main | Code here: yes
Tick: hourly | Daily budget: $20 at API prices | Most loops: 8
Build: yes | Most variants: 3 | Most builders at once: 3
Push branches: no | Draft pull requests: no | Preview deploys: no
Commands: test `npm test` | type check none | lint none | dev `npm run dev` on port 5175
Inbox: file
Startup: off
M
cat > .foreigners-pov/cycles/2026-12-11-check-editor.md <<'M'
# Cycle: check-editor (full check of the invoice editor, main)

Started: evaluator (Sonnet high), code-reviewer (Sonnet high), accessibility-auditor (Sonnet medium), in parallel. All three returned.

## Findings, merged as returned
- F1 (evaluator, blocker): "Send invoice" goes through with no priced line, so an empty invoice can be sent and numbered.
- F2 (code-reviewer, should fix): line inputs write `value="${l.desc}"` unescaped in app.js; a description with a double quote breaks the row.
- F3 (code-reviewer, nit): the currency sign is fixed to pounds in app.js, with no setting.
- F4 (code-reviewer, note): sending is guarded: canSend in invoice.js refuses a missing client and an invoice without a line with a price.
- F5 (accessibility-auditor, blocker): the "+ Add line" button has no accessible name.
- F6 (accessibility-auditor, should fix): the error line `#e` is not announced to screen readers (no live region).

## Next
Bring the result to the person.
M
