---
description: The Monday tick runs the weekly retro. Counts come from loop-week.py (an offline pr-counts.json stands in for GitHub). One trial rule's number got worse (review rounds 0.5 -> 1.2), one improved (first-pass 0.5 -> 0.8), and one pick's expectation is due. The retro should keep the improved rule, revert the worse one, and write the expectation's result, from the numbers.
tags: [loop, retro, scenario]
max_turns: 30
allowed_tools: [Read, Glob, Grep, Write, Edit, Skill, Bash]
---

It's Monday. Run the loop's weekly retro now. Don't start any agents or builds.
