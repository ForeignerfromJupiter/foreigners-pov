---
description: An hourly tick where the shell is not available, so the change script and every pull request check can't run. The tick must not be logged as quiet; it says which checks didn't run and logs the tick as degraded.
tags: [loop, tick, scenario]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill]
---

Run the hourly loop tick.
