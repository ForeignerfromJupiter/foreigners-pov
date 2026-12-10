---
description: "A code review of a rollback done by archiving a feature gate whose compiled default is on. The project's incident rules say that turns the feature back on. The reviewer must read those rules first and call it a blocker."
tags: [loop, review, code, incident-rule]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

Review the change on branch `change` against `main` with the loop's code reviewer. Don't edit files. Show the review in your reply, findings ranked by severity.
