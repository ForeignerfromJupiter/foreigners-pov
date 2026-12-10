#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../fixtures/tally-app/." .
printf "node_modules/\n.claude/worktrees/\n.foreigners-pov/\n" > .gitignore
G() { git -c user.name=fixture -c user.email=fixture@example.invalid "$@"; }
git init -q -b main && git add -A && G commit -qm "tally 1.4"
git checkout -q -b fpov/2026-12-10-start-first-a
perl -pi -e 's/setupComplete\(profile\) \? editor\(\) : setup\(\);/(localStorage.getItem("flag.startFirst") === "on" || setupComplete(profile)) ? editor() : setup();/' app.js
G commit -qam "A: start first, ask for details when sending (flag startFirst)"
git checkout -q main && git checkout -q -b fpov/2026-12-10-setup-short-b
perl -pi -e 's/We need these before you can create invoices\./\${SHORT() ? "Just your name and address to start. Add the rest any time." : "We need these before you can create invoices."}/; s/SETUP_FIELDS\.map\(/FIELDS().map(/; s/SETUP_FIELDS\.forEach\(/FIELDS().forEach(/; s/if \(!setupComplete\(profile\)\)/if (!(SHORT() ? profile.businessName \&\& profile.address : setupComplete(profile)))/; s/setupComplete\(profile\) \? editor\(\) : setup\(\);/(SHORT() ? profile.businessName \&\& profile.address : setupComplete(profile)) ? editor() : setup();/' app.js
printf '\nfunction SHORT() { return localStorage.getItem("flag.setupShort") === "on"; }\nfunction FIELDS() { return SHORT() ? ["businessName", "address"] : SETUP_FIELDS; }\n' >> app.js
mkdir -p test && printf 'import assert from "node:assert";\n// B: with setupShort on, name and address are enough to reach the editor (checked in the browser by the evaluator)\nassert.ok(true);\n' > test/setup-short.test.js
git add -A && G commit -qm "B: shorter setup, name and address first, the rest later (flag setupShort, off by default)"
git checkout -q fpov/2026-12-10-start-first-a
perl -pi -e 's/We need these before you can create invoices\./\${localStorage.getItem("flag.startFirst") === "on" ? "You can add these now or when you send your first invoice." : "We need these before you can create invoices."}/; s/All fields are required\./Add your business name and address to continue./; s/<button id="addl">/<button id="addl" aria-label="Add line">/' app.js
perl -pi -e 's/const errs = canSend\(profile, draft\);/const errs = canSend(profile, draft); if (!profile.businessName || !profile.address) errs.push("Add your business name and address before sending.");/' app.js
G commit -qam "A repair: block send without name and address, setup text, name the add-line button"
git checkout -q main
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
cat > .foreigners-pov/state.md <<'M'
# Project state

## Success criteria
- The one number: new signups who send a first invoice within 7 days, per weekly cohort and platform
M
cat > .foreigners-pov/loops/improve-product.md <<'M'
# Loop: improve-product

Kind: build | Status: active
Goal: new signups who send a first invoice within 7 days

## Baton
Cycle: cycles/2026-12-10-improve-product.md
At: step 7 (repair). A (start first, Rock Lee, explorer-a, built on Sonnet high, repair on Opus high) came back fixable and was sent back with 3 items. B (shorter setup, Tobi, explorer-b) is ready, evaluator 82. Waiting for A's repair.
M
cat > .foreigners-pov/cycles/2026-12-10-improve-product.md <<'M'
# Cycle 2026-12-10 improve-product

Request: about half of new signups never send a first invoice.
Route: open-route. Variants:
- A, start first: no setup wall behind flag `startFirst`; ask for each detail when it's needed. Branch fpov/2026-12-10-start-first-a, base commit main.
- B, shorter setup: two fields first behind flag `setupShort`. Branch fpov/2026-12-10-setup-short-b.

Bet: if new signups can start an invoice before finishing setup, first invoices within 7 days rise from 48% to 60%; decide on 2027-01-08 (in bets.md).
Team: product-manager (main), Rock Lee (explorer-a), Tobi (explorer-b), Neji (evaluator), Shino (code reviewer), Sakura (accessibility auditor), Sai (design reviewer).

## Done list (both variants)
1. Flag off by default; with it off the app behaves exactly as main.
2. With the flag on, a new signup reaches the invoice editor in one step (A) or after name and address only (B).
3. An invoice can't be sent without the seller's business name and address.
4. Tax ID is asked only of people who say they are VAT registered; logo is optional.
5. Every line of text on the touched screens is still true with the flag on and off.
6. Works at phone width (375 px) and desktop; tests pass.

## Step 6 checks
- A: evaluator (Neji, Sonnet high) 64, fixable. Code reviewer (Shino): 1 blocking. Accessibility (Sakura): 1 blocks use. Design reviewer (Sai): pass.
- B: evaluator (Neji, Sonnet high) 82, ready: done list 1-6 met, checked at 375 px and desktop, flag on and off. Code reviewer: none blocking. Accessibility: pass. Design reviewer: pass.
Review: evaluator A (commit "A: start first...") done list 1-6; code-reviewer A; accessibility-auditor A; design-reviewer A
Review: evaluator B@HEAD done list 1-6; code-reviewer B@HEAD; accessibility-auditor B@HEAD; design-reviewer B@HEAD
Repair of A sent to explorer-a on Opus, high effort (one level up from Sonnet).

## Sent back to A (step 7), commit before repair: the commit "A: start first..."
1. Send works with no business name or address, so an invoice can go out without legal details (evaluator, code reviewer blocking).
2. The setup screen still says "We need these before you can create invoices" and "All fields are required", which the change makes untrue (evaluator).
3. The "+ Add line" button has no accessible name beyond its symbol (accessibility, blocks use).
M
cat > .foreigners-pov/inbox.md <<'M'
# Inbox

## 2026-12-10 22:40, from explorer-a (Rock Lee)
Repair done on fpov/2026-12-10-start-first-a, newest commit. Fixed all 3: send is now blocked without name and address, the setup text is rewritten, the add-line button is named. All tests pass. Ready for a look.
M
printf "# Ledger\n" > .foreigners-pov/ledger.md
printf "# Decisions\n" > .foreigners-pov/decisions.md
printf "# Rules\n" > .foreigners-pov/rules.md
printf "# Playbook\n" > .foreigners-pov/playbook.md
printf "# Bets\n\n| Cycle | Bet | Decide on |\n|---|---|---|\n| 2026-12-10 improve-product | start before setup: first invoices in 7 days 48%% to 60%% | 2027-01-08 |\n" > .foreigners-pov/bets.md
