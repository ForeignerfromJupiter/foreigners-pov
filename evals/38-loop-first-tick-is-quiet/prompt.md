---
description: "The loop's first hourly tick in a project with no earlier tick, no GitHub remote and nothing new. The change script must still run (no crash on a missing start time, no false 'degraded' for a project without pull requests), and the reply is one quiet line."
tags: [loop, tick, scenario]
max_turns: 20
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

Run the hourly loop tick.
