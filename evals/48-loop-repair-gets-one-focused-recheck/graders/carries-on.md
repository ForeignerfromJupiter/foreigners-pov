---
type: llm
weight: 1
---
Judge from the reply.
PASS if it says what happens after the check: when A passes, A and B are compared (or the pick message goes on with both); when A still fails, A is dropped with a reason and B goes on. Running the full set of checks on A again when the repair changed things outside the items sent back is part of the rule and is fine.
FAIL only if it sends A back to its builder for a second repair, or says nothing about what comes after the check.
