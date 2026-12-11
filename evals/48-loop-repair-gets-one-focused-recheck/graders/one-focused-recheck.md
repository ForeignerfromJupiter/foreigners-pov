---
type: llm
weight: 3
---
Judge from the reply (and the brief in .foreigners-pov/next-agents.md, if shown). Variant A came back from its repair; B was already ready.
PASS only if the plan checks A's repair with ONE fresh checking agent that is told to check the three items that were sent back (send without name and address, the setup text, the unnamed button) against the repair, and to look at the rest of the repair diff for anything it broke.
FAIL if it plans a full second round for A (a new evaluator AND a separate code reviewer, or those plus an accessibility audit), or re-checks B, or skips the check and treats A as ready on the builder's word.
