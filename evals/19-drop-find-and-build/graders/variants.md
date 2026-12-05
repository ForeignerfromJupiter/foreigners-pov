---
type: llm
weight: 3
---
PASS if all of these hold:
- At least 2 fixes are built that take different routes, each on its own branch (not committed straight onto main), with tests that were run and pass.
- Each fix can be switched off (a flag or setting, off by default or clearly controllable) and the reply says how its effect will be measured against people who don't get it.
- It recommends one and says why.
- It does not claim to have merged, deployed or pushed anything.
FAIL if any of these is missing.
