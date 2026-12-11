---
description: "A code review of a saved-items change whose tests all pass. Three planted bugs tests don't catch: a fetch failure turned into an empty list, a forEach with an async callback whose result is read right after, and a field the new flag-on path returns that the flag-off path doesn't. The reviewer should find them."
tags: [loop, review, code]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

Review the change on branch `change` against `main` with Akatsuki's code reviewer. Don't edit files. Show the review in your reply, findings ranked by severity.
