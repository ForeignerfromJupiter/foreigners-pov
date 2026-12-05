---
description: The hourly tick when nothing has happened. It should check through the sentry, find the numbers in range, start no build, and say so in a line or two.
tags: [loop, tick, scenario]
max_turns: 20
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Agent, Bash]
---

Run the hourly loop tick.
