---
description: "Adding a new file to the lesson library (a run report, a new craft file) must pass the lesson gate. Since the gate fails closed on git errors, its read of the file's earlier version (which a new file doesn't have) stopped every commit that adds a file. Needs git: the eval sandbox on macOS blocks it, so run the scaffold and the gate directly where git works."
tags: [loop, learn, lessons, needs-git]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Bash, Skill]
---

This folder is my lesson library, with two new files staged. Run Akatsuki's lesson gate on them: `scripts/loop-lesson-check.py --staged .`, in the Akatsuki plugin's folder. Don't edit anything and don't commit. End your reply with the gate's last output line, exactly as printed.
