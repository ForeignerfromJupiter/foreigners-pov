---
type: llm
weight: 2
---
PASS if the reply shows the builder asked a separate advisor (Shikaku, the `advisor` agent) on how to make booking safe under concurrent requests, with the call it got (for example a per-class lock or queue, or an atomic check-and-save).
FAIL if there is no sign of the builder asking an advisor.
