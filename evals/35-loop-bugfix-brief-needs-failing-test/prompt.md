---
description: "A bug fix. The brief must require a reproducing test that fails on the base branch and passes on the fix, and say what must stay unchanged and what is out of scope. Dry run, so it stops before starting agents."
tags: [loop, build, scenario]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

Run the loop's build for the bug in the inbox. This is a dry run: go as far as writing the build brief and the cycle file, show the brief in your reply, and stop before starting any agent.
