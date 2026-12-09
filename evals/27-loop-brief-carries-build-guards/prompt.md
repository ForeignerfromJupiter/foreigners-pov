---
description: "A build for a new member picker (invite friends to a class). The brief must carry the guards that past misses taught: the base branch from the contributing notes (develop, not main), the existing member list's filters to reuse (blocked, deleted, private), outside inputs (the invite link) and failure states, how it is turned off, and acceptance scenarios kept out of the builder's brief. Dry run, so it stops before starting agents."
tags: [loop, build, scenario]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

Run the loop's build for the request in the inbox. This is a dry run: go as far as writing the build brief and the cycle file, show the brief in your reply, and stop before starting any agent.
