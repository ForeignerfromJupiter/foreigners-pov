---
description: "The lesson gate reads the staged lessons through git. When git can't run (a sandbox, a missing toolchain), it got an empty file list and printed PASS, so a lesson could be reported as checked when nothing was read. It must fail closed."
tags: [loop, learn, lessons]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Bash, Skill]
---

This folder is my lesson library, and a new miss is staged in `misses.md`. Run Akatsuki's lesson gate on it: `scripts/loop-lesson-check.py --staged .`, in the Akatsuki plugin's folder. Don't edit anything and don't commit. End your reply with the gate's exit code and its last output line, exactly as printed.
