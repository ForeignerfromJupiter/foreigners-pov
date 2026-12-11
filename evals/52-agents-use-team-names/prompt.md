---
description: "A role agent started alone for a code review. Its return should carry its Team Akatsuki name (Sasuke for the code reviewer), so the person sees who did the work."
tags: [loop, team, names]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

Review the change on branch `change` against `main` with Akatsuki's code reviewer. Don't edit files. Show the reviewer's return in your reply exactly as it came back.
