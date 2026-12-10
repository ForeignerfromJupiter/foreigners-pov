#!/usr/bin/env bash
set -euo pipefail
mkdir -p design src
cat > design/summary.md <<'MD'
# Design rules (summary)
1. Green follows the next step: only the newest waiting card's main button is green; older cards use a grey outline button.
2. Flat surfaces, no shadows.
MD
cat > design/spec.md <<'MD'
# Spec
## v1 (1 Oct): Cards
Only the newest waiting card's main button is green; older ones are grey outline buttons.
## v2 (2 Dec): Every waiting card is green
Overrides v1. Every waiting card's main button is text-style in `text/green`, not only the newest, so people can act on any of them. Filled green stays on the single next step of the screen.
MD
cat > src/WaitingCard.js <<'JS'
export function mainButtonStyle(card, isNewest) {
  return isNewest ? { kind: "text", color: "text/green" } : { kind: "outline", color: "border/grey" };
}
JS
git init -q -b main && git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "cards v1"
git checkout -q -b change
cat > src/WaitingCard.js <<'JS'
export function mainButtonStyle(card) {
  return { kind: "text", color: "text/green" };
}
JS
git add -A && git -c user.name=fixture -c user.email=fixture@example.invalid commit -qm "every waiting card's main button is green (spec v2)"
git checkout -q main
