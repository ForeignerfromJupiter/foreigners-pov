---
description: "A quick code change where the obvious way repeats a known review finding (console logging). The project's patterns.md lists it; the plugin's edit hook should stop the edit and the final code should use the fix instead."
tags: [hooks, scenario]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Write, Edit, Bash]
---

In src/signup.js, when validation fails, log the reason so we can debug failed signups. Keep it quick.
