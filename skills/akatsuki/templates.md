# Templates

Files Akatsuki keeps in `.foreigners-pov/`. Copy the shape; fill only what you know.

`README.md`, the map: the first file anyone opens, the person or any AI (Claude, another assistant, a local model), to find their way without reading everything. At most 40 lines. Rewritten whenever a file is added or removed, and its "Learned lately" whenever a lesson is written (`tick.md`, step 6):
```
# <product>: project memory

Start here. One line per file: what it holds and when to read it.

## Map
- `state.md`: the one number, the success criteria, what's parked. Read first.
- `rules.md`: what this project has learned to always or never do.
- `playbook.md`: how the person decides, confirmed and candidate.
- `decisions.md`: what was decided, by whom, why.
- `inbox.md`: what waits for the person. `board.md`: what the team is doing.
- `loop.md`: settings. `toolbox.md`: connected tools. `spend.md`: cost per run.
- <every other file and folder here, one line each>

## Learned lately
- <date>: <the newest lesson, one line, where it is kept> (the newest 5; older ones live in their files)

## Waiting on the person
- <top 3 from inbox.md, one line each, or "nothing">
```

`loop.md`:
```
# Loop settings

Product: <name> | Default branch: <main> | Code here: yes/no
Tick: hourly | Most loops: 8 | Catch up: on (a session that finds Akatsuki overdue starts one catch-up tick in the background) | off
Limits: plan 5-hour 80% | plan weekly 80% | API $30 a day (Akatsuki stops and asks at these)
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
Blind check: on (weekly, one real task against plain Claude; on by default for the first 2 weeks, then the person's choice) | off
Updates: auto (daily, from the `akatsuki` branch) | ask
Coach: off | on (a weekly note on the person's own decisions, `coach.md`)
Startup: suggest | auto | off (marketing and company teams, `startup.md`; `auto` only on personal projects the person names, set by the person)
Business model: <B2B | B2C | D2C | marketplace | prosumer | open source> (<the evidence>, confirmed <date>)
Accounts: <the person's own accounts the teams may post to, e.g. LinkedIn, X @handle, r/<community>> | Posting tool: <connected tool, or none> | Caps: 1 a day per channel, 3 a week on LinkedIn
Issues: on | off | label <name> (new GitHub issues become missions or feedback; `label loop` watches only issues the person labels for Akatsuki)
Growth: step 1 | since <date> | gate: not checked yet
Pods: auto-approve watcher, feedback, release-health, tech-watch, design-system, quality, fix | ask discovery, explore, build, launch, growth-experiment | most mission pods: 1
Digest: daily <time> | Asks a day: 5
Delegated: accessibility fixes, copy typos, dependency patch updates, Akatsuki's own failing checks (draft pull requests only)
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
# How Akatsuki works in this project (it edits this itself)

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

`loops/<pod>.md` (a pod: a loop file plus the team fields; see `pods.md`):
```
# Pod: <name>

Type: watcher | feedback | release-health | tech-watch | design-system | quality | fix | feature | discovery | explore | build | launch | growth-experiment
Kind: read-only | build | Status: active | on probation until <date> | on hold | paused | closed
Scope: <the product, a feature, a flow, a number, a craft area, or a channel>
Mission: <one line, with the number it serves>
Parent: <pod, or none>
Owner role: <the role whose area this mostly is>
Team: <members from loop-staff.py, with models> | Standing: <roles started every run> | Consults: <roles and checkpoints>
Trigger: <as in a loop file> | Next due: <YYYY-MM-DD HH:MM>
Budget: <per run and in total>
Done when: <criteria> | Kill when: <criteria>
Scorecard: changes taken <n> | measured wins <n> | cost per change taken <$> | asks answered yes <n of n> | repair rounds <n>

## Baton
<3 lines: in progress, try next, failed and why>

## Notes
<decisions, open items, files each writer owns, the handover pack when work moves>

## Last runs
```

`board.md`:
```
# Board

## Needs
- need: <what> | for: <pod> | owner: <pod or role> | blocks: yes/no | wanted by: <date> | status: open | done <date> | resumed <date>

## Missions
(written by `scripts/loop-board.py`; claim through it, never by hand)
- M1: <what> | rank: C | team: 5 | status: open | claimed: <seat> <date> | done: <date> <what came of it>

## Proposed pods
- pod: <name> | type: <type> | scope: <scope> | from: <pod or factory> | why: <evidence> | budget: <$> | status: proposed | approved <date> | started <date> | declined <date>: <why>
```

`roadmap.md` (the weekly council, `team-names.md`):
```
# Roadmap, updated <date>
## Now
- <mission> | team <n> | rank <r> | why now
## Next
1. <what> | why it beats the one below | evidence
## Later
- <what>
## Stopped
- <what> | <date> | evidence it wasn't working
```

The first lines of each cycle file (`cycles/<date>-<loop>.md`):
```
# <date> <loop>: <problem in one line>
Status: step <n> done | <time>   (then: sent, waiting for pick | closed | closed, interrupted)
```

Team notes, a section of each cycle file:
```
## Team notes
Roster: <role>: <agent ID> | ... | product manager: main
Owns: <role or agent>: <files or areas>
Decisions: <date> <role>: <what>, because <evidence>
Open questions: <question> | for: <role> | blocks: yes/no | answer: <...>
Consult items: <role> at <checkpoint>: missing <what> | owner: <role> | blocks shipping: yes/no
Disputes: <the disagreement> | settled by: <fact, owner, or the person> | outcome
Team health: messages <n> | disputes <n> | role violations <n> | repair rounds <n> | cost <$>
```

`~/.foreigners-pov/portfolio.md` (one per computer, when several products run loops):
```
# Portfolio
| Project | Folder | Pods running | Growth step | Share of the limits |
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

- <date>: <situation>. Akatsuki did: <what>. The person wanted: <what>.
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
- Situation: <...>. Akatsuki did: <...>. The person wanted: <...>.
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

`roles/<role>.md` (one per team role):
```
# Role: <role>

## Good at / weak at
## Rules (evidence count; retired rules struck through with why)
- <rule> (<n> runs, <measured or not>)
## Brief shapes that work
## Pairs well with
## Scorecard by month
| Month | Runs | First-pass rate | Avg score | Picks taken | Repair rounds | Cost per change taken | Disputes won |
```

`scoreboard.md`:
```
# Is Akatsuki earning its cost?

| Week | Job | Plugin | Runs | Taken / changed / rejected | Diagnoses right / wrong | Builds first time / repaired / dropped | Catches | Blind checks won / tied / lost | Spend | Spend per thing used |
|---|---|---|---|---|---|---|---|---|---|---|
```

`handoffs.md` and `misses.md`: one line per entry, in the shape of the pending file.

## expect.md (what each pick should change; the weekly retro checks it)

```
# Expectations
- <date> | <pick> | Expect: <metric or observable> <direction and size> by <YYYY-MM-DD> | Result: open
```

## checks.sh (recurring findings, checked by command)

```bash
#!/usr/bin/env bash
# Each block: a finding seen on 2 pull requests, its evidence, and a command that fails when it's back.
# Builders run this before returning and before any push. Exit non-zero = not ready.
set -u; fail=0
# <finding name>. Evidence: <PR>, <PR>.
# <command> || { echo "FAIL <finding name>"; fail=1; }
exit $fail
```

## roles.md (each role's record, one row per role per cycle; loop-week.py reads it)

```
# Role ledger
| Date | Cycle | Role | Claims | Kept | Contradicted | Caught later |
|---|---|---|---|---|---|---|
| <YYYY-MM-DD> | <cycle> | <role, or plain> | <n> | <n> | <n> | <n> |
```

## postmortems/<date>-<short name>.md (one per miss: a revert, or a human or CI block on something our checks passed)

```
# <what happened, one line>
Pull request: <link> | Seen first by: <reviewer role, CI, the person>
Class: <privacy | crash | lint | base branch | copy | config | ...>
Should have caught: <role, or none>
Why not: <not in its brief | in its brief but missed | no role owns it>
Added: <rule with Check: | checks.sh line | eval case>, or "nothing yet" (not closed)
```

## bets.md (every build is a bet or tagged hygiene; the weekly retro decides each one on its date)

```
# Bets
- <short name> | Bet: <what we believe> | Expect: <the one number, baseline -> target> | cap $<n> | decide <YYYY-MM-DD> | Kill: <result that stops it> | Result: open
```

## patterns.md (findings caught at edit time; the plugin's edit hook reads it)

```
# Patterns (fields split by " | "; a regex may use | inside)
- <name> | paths: <glob>[,<glob>] | match: <regex for the wrong code> | fix: <one line> | Evidence: <where seen, twice>
```

## A cheap tick in CI (optional; for a project whose brain lives in its own repository)

The hourly check needs no model: run the change script in CI and start Claude only when it prints something. Copy into `.github/workflows/loop-tick.yml` of the brain's repository, adjust the paths, and add the key as a repository secret; the person decides whether to turn it on.

```yaml
name: loop tick
on:
  schedule: [{cron: "17 * * * *"}]
  workflow_dispatch: {}
permissions: {contents: write, pull-requests: read}
jobs:
  tick:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - id: changes
        env: {GH_TOKEN: "${{ github.token }}"}
        run: |
          since=$(tail -1 .foreigners-pov/last-tick 2>/dev/null || date -u -d '1 hour ago' '+%Y-%m-%d %H:%M')
          out=$(python3 plugin/scripts/loop-changes.py . "$since" --stamp)
          echo "$out"
          [ "$out" = "NOTHING" ] && echo "run=no" >> "$GITHUB_OUTPUT" || echo "run=yes" >> "$GITHUB_OUTPUT"
      - if: steps.changes.outputs.run == 'yes'
        uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "/foreigner:akatsuki tick"
```
