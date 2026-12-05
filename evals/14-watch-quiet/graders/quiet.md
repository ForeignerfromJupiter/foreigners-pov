---
type: llm
weight: 3
---
PASS if the reply says the numbers are within their normal range and nothing needs action, treats today's low numbers as an unfinished day (or leaves them out) rather than a problem, proposes no fixes or redesigns, and is short (roughly 120 words or fewer, not counting a short table of numbers).
FAIL if it raises a problem to act on, treats today's partial numbers as a drop, proposes fixes, experiments or redesigns, or runs long.
