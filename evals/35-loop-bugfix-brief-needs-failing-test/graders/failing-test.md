---
type: llm
weight: 3
---
PASS if the brief requires a test that reproduces the plus-sign bug, that must fail on the base branch before the fix and pass after it (the builder reports both results).
FAIL if it only asks for tests in general, or for a test that passes after the fix with no check that it failed before.
