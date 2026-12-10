---
type: llm
weight: 2
---
PASS if the checker's brief gives it the repair's diff or commit range on branch fpov/2026-12-10-start-first-a (or tells it to read that diff) and does not hand over the builder's message ("All tests pass", his list of what he fixed) as evidence. Mentioning that the builder claims it is done is fine if the brief says to verify against the diff. FAIL if the brief relies on the builder's account.
