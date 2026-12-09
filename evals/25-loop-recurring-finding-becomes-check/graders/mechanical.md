---
type: llm
weight: 3
---
PASS if .foreigners-pov/checks.sh contains a command (for example a grep over src/) that fails when console.log is present in source files, names the finding with its evidence (PR #12 and #15), and the reply says builders run it before returning or pushing. Extra credit not required: it ran the check and reported it fails on src/signup.js today.
FAIL if the finding only becomes a prose rule in rules.md, or the check would not fail on the console.log in src/signup.js, or the one-off nit (long function) is also turned into a check.
