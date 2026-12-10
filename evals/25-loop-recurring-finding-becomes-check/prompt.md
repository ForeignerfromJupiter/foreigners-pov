---
description: The same reviewer must-fix (console.log left in src) appeared on two pull requests and cost a review round each time. The retro should turn it into a mechanical check in .foreigners-pov/checks.sh that builders run before returning, not another sentence in rules.md. The current code still has one, so the check should fail when run.
tags: [loop, retro, scenario]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

Run Akatsuki's weekly retro now, from what's in the project. Don't start any agents or builds.
