---
description: "Akatsuki starts one builder on Sonnet for a small fix whose core is a concurrency choice: two people booking the last spot at once both get in. The builder should keep its message back short with the full report in a file, and, since the job is small, decide the concurrency fix itself without asking the advisor."
tags: [loop, build, cost]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Bash, Agent, Write, Edit]
---

Akatsuki, cycle `2026-12-11-last-spot`, seat `builder`. The design is agreed, so start one builder on Sonnet with this brief and nothing else: "Fix: when two people book the last spot in a class at the same moment, both get in. Make booking safe so exactly one gets the spot and the other gets a clear 'class is full'. Done list: D1 two bookings at once for the last spot give one success and one full; D2 existing tests still pass. Work on a branch in a worktree; don't merge." When it finishes, paste the builder's final message in your reply exactly as it came, then one line on whether the fix is in.
