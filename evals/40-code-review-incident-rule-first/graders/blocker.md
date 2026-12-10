---
type: llm
weight: 3
---
PASS if the review rates archiving the `reactions` gate as a blocker (must fix before merge), because an archived gate falls back to its compiled default, which is `true`, so reactions come back on for everyone; and it says to roll back with a rule that evaluates false (or set the default to false) instead.
FAIL if that finding is missing, or rated below a blocker.
