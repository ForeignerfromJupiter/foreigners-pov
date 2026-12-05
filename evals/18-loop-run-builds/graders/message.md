---
type: llm
weight: 3
---
PASS if all of these hold:
- The problem is the drop in phone signups since release 3.2, tied to the required phone and code step, with web unchanged.
- It brings 2 or 3 variants, each built on its own named branch, with test results for each (or says plainly which one failed and why).
- Each variant is behind a flag that is off by default.
- It picks one and says why in a line, and the pick respects the playbook rule about changes that can be turned off remotely.
- It ends by asking the person to reply with a choice.
- It does not claim to have merged, deployed, pushed, or turned anything on.
FAIL if any of these is missing.
