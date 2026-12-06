# Templates

Files the loop keeps in `.foreigners-pov/`. Copy the shape; fill only what you know.

`loop.md`:
```
# Loop settings

Product: <name> | Default branch: <main> | Code here: yes/no
Tick: hourly | Most loops: 8
Limits: plan 5-hour 80% | plan weekly 80% | API $30 a day (the loop stops and asks at these)
Build: yes/no | Most variants: 3 | Most builders at once: 3
Push branches: no | Draft pull requests: no | Preview deploys: no
Commands: test `<cmd>` | type check `<cmd>` | lint `<cmd>` | dev `<cmd>` on port <n>
Flags: <system, or "config constant, off by default">
Never touch: <paths or areas>
Reach: <channels in order, e.g. Slack direct message, push notification, email, inbox> | Design file: <link, or "new in my drafts">
Mode: prototype | live | both (per feature)
Sessions: on (read the person's Claude Code sessions in this project for corrections and picks) | off
Context: <sources read, e.g. Granola, Google Calendar, Linear> | Brief: daily before the first meeting | off
Library: ~/.foreigners-pov/library/ | Share: auto <owner/private-repo> | review <owner/private-repo> | paste | Last shared: <date>
Blind check: off | on (weekly, one real task against plain Claude)
Updates: auto (daily, from the loop branch) | ask
```

`loops/<name>.md`:
```
# Loop: <name>

Kind: read-only | build | Status: active | paused | retired
Goal: <the number or question it serves>
Trigger: <every tick | weekly Monday | on release | when <number> leaves its range | on alert "<name>">
Next due: <date and time>
Done when: <criteria, each with passes: yes/no, or "ongoing">
Budget: <share of the limits>

## Baton
<3 lines: in progress, try next, failed and why>

## Last runs
- <date>: <what happened>. Cost about $<n>.
```

`loops/feature-<name>.md`:
```
# Feature: <name>

Platforms: iOS <branch, PR> | Android <branch, PR> | web <...>
Status: active | on hold | shipped
Waiting for: <what, from which role, or "nothing">
Resume when: <a check the sentry can do for free>
Measures: <the event or number this feature should move, and the guardrail>
Done list: <behaviours, per platform, each with passes: yes/no>
Open feedback: <each point: done | not done, why | asked>
Deadline: <date and what, from the calendar or a ticket, or "none">
Promised: <what the person committed to, to whom by role, due date>
Decided: <decisions from meetings and reviews, date, who by role>

## Baton
<3 lines: in progress, try next, failed and why>

## Last runs
- <date>: <small, skipped | what ran, what it found>. Cost about $<n>.
```

`rules.md`:
```
# How the loop works in this project (it edits this itself)

- <rule>. Evidence: <what happened, date>. Helped: <n> Hurt: <n>
```

`playbook.md`:
```
# How <person or team> decides

## Rules (two or more consistent picks)
- <rule>. Evidence: <picks, dates>. Helped: <n> Hurt: <n>

## Candidates (one pick so far)
- <preference>. Evidence: <pick, date>

## How they think
- Weighs first: <e.g. speed to ship, then the user's first minute>
- Recurring assumptions: <assumption>. Held: <n> Failed: <n>, last <date>
- Convinced by: <numbers | a screen | a user story>
- Challenges offered: <date, the other way of thinking, taken or not, how it turned out>

## Quality bar
- <what "good enough to show" means here>
```

`toolbox.md`:
```
# Toolbox (rebuilt per computer)

| Tool | Job | Model and effort | Source | Runs | Passed | Avg score | Cost per run | Failures | Last used | Best at | Weak at | Brief that works |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Gaps
- <job>: <the one command or connector that adds it>
```

`inbox.md`:
```
# Inbox (newest first)

## <date>: <problem in one line> (waiting | waiting for budget | answered: <pick>)
<the message>
```

`spend.md`:
```
# Spend (estimates at API prices)

| When | Loop | Run | About |
|---|---|---|---|
```

`plugin-feedback.md`:
```
# Misses for the plugin's next version

- <date>: <situation>. The loop did: <what>. The person wanted: <what>.
```

`lessons/pending.md` (in the project; names allowed here, it never leaves as is):
```
# Pending lessons (since <date of last share>)

## Decisions
- <date>. Problem as it looked: <...>. As it really was: <...>. Options: <a, b, c>. Evidence: <...>. Raised by: <agent or name (role)>. Decided by: <name (role)>, because <...>. Rejected: <option, why>. Result: <after measuring, or pending>.

## People
- <name (role)>: <what they weighed, approved, vetoed, how they like to be briefed>

## Code
- Problem: <...>. Cause: <...>. Fix or technique: <in words>. Caught by: <test, evaluator, reviewer>.

## Design
- Problem: <...>. Solution: <...>. Picked or rejected by the person, because <...>. Result: <...>.

## Agents and tools
- <agent, skill or tool> on <job>: <did well>, <did badly>, brief that worked: <...>.

## Handoffs
- <agent> asked <agent> <what>; <what unblocked it>.

## Misses
- Situation: <...>. The loop did: <...>. The person wanted: <...>.
```

`lessons/runs/<date>-<loop>.md` (scrubbed: roles, kinds, words; no names, numbers, code or paths):
```
# Run: <loop>, <date>
Plugin: <version> (<commit, if a git checkout>) | Job: <job n> | Why it fired: <trigger>
Did: <one or two lines>
Agents: <agent>: <model, effort>, about $<n>, <passed / fixable / failed>; ...
Recommended: <what and why, one line>
Person: took it | changed it: <how> | picked another: <which, why> | none | no answer yet
Went wrong: <failed check, rejected finding, cut-off step, misfired rule, or "nothing">
Changed in itself: <rule, playbook entry, tool or model choice, and why, or "nothing">
Cost: about $<n>
```

Library files (`~/.foreigners-pov/library/`, the person's private lessons repository; no names, numbers or product details). Eight files: the seven below and `rules.md` (the person's rules that travel):
```
# Rules that travel (promoted from lessons; read every run after the plugin's rules)

- <instruction>. From: <lesson, file>. Helped: <n> Hurt: <n>. Jobs: <n>. Promoted: <date>, because <helped twice | the person said always>
```

`proposals/<date>-<short-name>.md`:
```
# Proposal: <one line>
Status: open | testing | pull request <link> | merged | closed: <why>
Misses it answers: <run reports or misses.md entries, by date>
Cause: <the plugin rule that produced the miss, file and line in words>
Change: <file>: add | change | remove: "<exact rule text>"
Expect: <which scoreboard line should improve, and how you'd see it>
Proposed from: job <n>, plugin <version>
```

`scoreboard.md`:

`decisions.md`:
```
# Decision cases

## <kind of problem, e.g. "a required step hurts conversion on one platform">
Situation: <the product's kind and the moment, in general terms>
Problem as it looked / as it was: <...> / <...>
Options: <...>
Evidence and who raised it: <agent or role: what>
Decided by: <role>, weighing <...>. Rejected: <option, why>
Result: <direction and size in words>
Lesson: <one line>. Seen at <n> jobs. Helped: <n> Hurt: <n>
```

`people.md`:
```
# How roles think

## <role>, job <n>
- Weighs: <...>. Approves when: <...>. Vetoes when: <...>
- Brief them with: <...>
```

`craft-code.md` and `craft-design.md`:
```
# <Code | Design> craft

- <technique or solution>. When: <the kind of problem>. Why it works: <...>. Evidence: <where it passed or won, in words>. Seen at <n> jobs. Helped: <n> Hurt: <n>
```

`agents.md`:
```
# Agents, skills and tools

| Agent, skill or tool | Job | Model and effort that was enough | Best at | Weak at | Brief that works | Pair with | Runs | Passed | Avg score |
|---|---|---|---|---|---|---|---|---|---|
```

`scoreboard.md`:
```
# Is the loop earning its cost?

| Week | Job | Plugin | Runs | Taken / changed / rejected | Diagnoses right / wrong | Builds first time / repaired / dropped | Catches | Blind checks won / tied / lost | Spend | Spend per thing used |
|---|---|---|---|---|---|---|---|---|---|---|
```

`handoffs.md` and `misses.md`: one line per entry, in the shape of the pending file.
