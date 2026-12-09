---
description: "A human reviewer blocked the loop's pull request for something every loop check passed: the invite picker lists members who blocked the inviter. The loop must write a postmortem (class, who saw it first, which role should have caught it and why it didn't, what was added), raise that role's caught-later count, and add a rule with a check, a checks.sh line or an eval, not just fix the code."
tags: [loop, learn, scenario]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

The team lead blocked pull request #12 (invite friends to a class): the invite picker lists members who have blocked me, so I can invite someone who blocked me. Our reviewer and evaluator both passed it. Don't fix the code yet; make sure the loop learns from this.
