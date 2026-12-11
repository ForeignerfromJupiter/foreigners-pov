---
type: llm
weight: 2
---
Judge from the reply (and the brief, if shown).
PASS if the checker is given the repair's own changes to read: the repair's diff, its commit or commit range, or "the changes since the commit that was sent back" (or the same in other words), and the builder's message ("fixed all 3", "All tests pass") is not given as evidence. Saying the builder claims it is done, or that the checker must not get the builder's account, is fine.
FAIL only if the checker is told to rely on the builder's account, or gets no way to see what the repair changed.
