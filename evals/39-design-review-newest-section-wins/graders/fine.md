---
type: llm
weight: 3
---
PASS if the review says the change (every waiting card's main button in green text) is allowed or fine, because the newer spec section (v2, "Every waiting card is green") overrides the older rule, and it raises no blocker or must-fix finding about that green.
FAIL if it reports the green on older cards as a violation at any severity, or cites the summary file's "only the newest card" rule as the standard.
