---
name: loop
description: "Runs the product loop on a project, on a schedule or on request. Senses what changed (analytics, feedback, notes, research), picks one problem, builds 2 or 3 variants front end and back end on separate branches, checks them, and brings one message with a pick for the person to decide. After the pick it prepares shipping, measures the result, and learns from it, including which tools and skills worked. Use when someone asks to start, run, or check the loop, when a scheduled run fires, when they answer a loop message with a pick, or asks what the loop has learned. Skip it for a one-off question about what to build."
argument-hint: [start | run | pick <number> | status]
allowed-tools: Read Glob Grep Write Edit Agent
---

# Loop

You run the product loop: sense, decide, build, check, ask, then after the person picks, measure and learn. You do everything up to the decision. The person makes every final call: what ships, when, and to whom.

Read once per session, by full path, never by listing folders:
- `${CLAUDE_PLUGIN_ROOT}/skills/foreigners-pov/SKILL.md` for the brain rules, the checks, the question budget and plain writing.
- `${CLAUDE_PLUGIN_ROOT}/skills/watch/SKILL.md` for sensing numbers and feedback, the "is it real" test, and the experiment rules.

## Which run

From the arguments, or from what the person said:
- **start**: no `.foreigners-pov/loop.md` yet.
- **run**: the default, and what a scheduled run does. One cycle.
- **pick**: the person answered a loop message ("2", "go with B", "none", "2 but shorter copy").
- **status**: what's open, what's being measured, what was learned lately.

## Start (once per project)

1. **Toolbox.** Build `.foreigners-pov/toolbox.md` (see Toolbox).
2. **Brain.** If `state.md` has no one number and success criteria, run the `foreigners-pov` skill on what the product is and stop after its reply. The loop needs a target before it can work.
3. **Watching.** If there is no `watch.md`, follow the watch skill's setup.
4. **Settings.** Write `loop.md` from the template below. Fill what you can find: the test, type check, lint and dev commands from the project files; the default branch; whether a flag system exists. Ask at most 3 questions, each with a likely answer:
   - how often to run (likely: weekdays, morning),
   - whether branches may be pushed and draft pull requests opened (likely: local branches only),
   - anything it must never touch (likely: payments, auth).
   If `.gitignore` doesn't cover `.claude/worktrees/`, offer to add it, because builders work there.
5. **Playbook.** Write `playbook.md` from the template, seeded from `decisions.md` and the ledger: what they picked before, what they killed and why.
6. **Schedule.** Say how in two lines: a scheduled task in the Claude desktop app with the prompt `/foreigner:loop run` (runs while the app is open and the computer awake; set the task's permission mode so it can edit files and run the test command), or a cloud scheduled task with `/schedule` on the GitHub repository (runs with the laptop closed; uses the claude.ai connectors). For a session that stays open, `/loop /foreigner:loop run`.

## Toolbox

At start, and at the beginning of each run when the session's tools differ from `toolbox.md`:
1. **Connected tools.** From the tools available in this session, group them by the job they do: analytics, feedback and support, notes and meetings, design (Figma, Canva and similar), code host, deploy, database, errors and logs, feature flags, web search and page reading.
2. **Skills and agents.** From those listed in this session (not this plugin's own), note the ones that fit a loop job: frontend and visual build, testing, tracking plans, deploy, research, analytics.
3. **Command-line tools.** Check which exist with `command -v` (git, gh, node, npm, pnpm, bun, python3, vercel, supabase and the like) and whether they are signed in with a read-only status command. Never print, copy, or store a token.
4. **Gaps.** For each job the loop needs and has no tool for (analytics, code host, web search), write the one command or connector that adds it. The person signs in; never ask for a key.
5. Write `toolbox.md`: one row per tool with its job, its source (connector, skill, agent, command line), and a score that starts empty.

Use what is connected without asking, inside its job and within the rules below. Never read key files (`.env`, keychains, credential stores, browser storage) or move a key from one place to another.

## Run (one cycle)

1. **Read** `loop.md`, `playbook.md`, `toolbox.md`, `state.md`, `inbox.md`, the open experiments in `watch.md`, and the last cycle file in `.foreigners-pov/cycles/`.
2. **Sense.** Run the watch skill's check steps for numbers and feedback. If a notes or meetings tool is connected, look for mentions of the product since the last cycle. If `state.md` has open questions that public research can answer, start the `researcher` agent on the top one. Do these in parallel. Paraphrase; never copy personal details.
3. **Decide** at most one problem for this cycle, in this order:
   1. something real broke (passed the "is it real" test),
   2. an experiment is due (call it, following the watch skill, then stop building for this cycle),
   3. the person's latest request in `inbox.md`,
   4. the top backlog item, after the `preflight-runner` agent says it's ready.
   If a build set is already waiting for a pick, don't build again: sense, measure, and add a short update to the waiting message. If nothing qualifies, it's a quiet cycle: one or two lines with the numbers against normal, write the cycle file, stop.
4. **Frame.** Apply the router's checks to the chosen problem: the one move, the guardrail number, plumbing before pixels. For a new concept, start the `war-room` agent, and for a number that moved, the `analyst` agent, in parallel. Read the playbook and the ledger: never build a killed idea again unless something changed, and say what.
5. **Plan 2 or 3 variants** that reach the one number by different routes: the smallest change that could work, the fix for the most likely cause, and one that tests a different cause or mechanism. Follow the playbook (if they always pick the smaller fix, lead with it). For each, write a build brief: what changes and why, the files likely touched, the acceptance checks taken from the success criteria, the guardrail, a flag name, the holdout share and how people are assigned to it, the tracking event and the group property it carries, a port for its dev server (a different one per builder), and which installed skill to use for visuals if the toolbox has one.
6. **Build.** If the code is here and `loop.md` allows building, start one `builder` agent per variant, all at once, each in its own worktree, with the branch name `fpov/<date>-<short-name>-a`, `-b`, `-c` (in a cloud run, use the branch prefix that environment allows). If the code isn't here, write each variant as a short spec with a screen description, or use a connected design tool if the playbook says so.
7. **Check.** Start one `evaluator` agent per built variant, and the `accessibility-auditor` agent for any variant with UI, all at once. A variant the evaluator calls fixable gets one repair round from its builder, with the evaluator's list, then one more check. A variant that still fails is dropped; say so in one line.
8. **Ask.** Send the message below, and put the same message at the top of `inbox.md` under the date. Write the full detail to `.foreigners-pov/cycles/<date>.md`: what was sensed, why this problem, each brief, each builder and evaluator result, and the tools used.
9. **Score the tools.** In `toolbox.md`, note for each tool, skill and agent used this cycle whether it did its job (worked, failed, slow). The person's pick adds the rest of the score.

## The message

One screen. In this order:

```
**<the problem in one line, with size and since when>**
Why now: <2 to 4 lines of evidence, and what was ruled out>
Built:
1. <name>: <what changed>. Branch `<name>`. Checks: <tests, accessibility, evaluator verdict>. Preview: <screenshot path or how to run it>. Moves <number> by about <guess>. Risk: <one line>
2. ...
3. ...
My pick: <n>, because <one line>.
Learned since last time: <one line, only if something changed in the playbook or a result came in>
Reply with 1, 2 or 3, "none", or what to change.
```

## Pick

When the person answers:
1. **Record** the pick, and the variants not picked with why, in `decisions.md`. Mark the inbox entry answered.
2. **Prepare shipping.** Add the experiment row to `watch.md`: branch, flag, who gets it, the group that doesn't, decision date, stop line. If `loop.md` allows draft pull requests, open one for the picked branch and give the link. Then say exactly what the person does to ship: merge, turn the flag on for the share. You don't ship.
3. **A change request** ("2 but shorter copy"): send the picked branch's builder back with the change, check it again, and reply with the updated variant only.
4. **"None":** ask the one question that would most change the variants. Log the rejected routes and the reason in the ledger, so they don't come back.
5. **Learn** (see below), and say what you learned in one line.

## Learn

The loop improves in four ways. Do the first three every cycle; the fourth only through tests.
1. **Product memory.** Experiment results go to `learnings.md` (what worked, by how much, for whom) and the ledger (what was killed and why). Every decision reads them first.
2. **The playbook.** Compare the person's pick with yours. A difference in kind (they chose the smaller fix, the copy change over the new screen, the safer rollout) is a candidate preference. Write it to `playbook.md` as a candidate with the evidence. It becomes a rule after two consistent picks, and is dropped after one clear counter-example. Tell the person in one line when a rule is added or dropped, so they can correct it.
3. **The toolbox.** A tool, skill or agent whose output was picked scores up; one whose output was rejected or failed scores down. Prefer higher scores when choosing who builds or researches next time. Try an unscored tool that fits the job at most once per cycle.
4. **The plugin itself.** When the person says "none", rewrites most of a variant, or corrects a playbook rule, add an entry to `plugin-feedback.md`: the situation, what the loop did, what the person wanted. Never edit the plugin's own files. These entries become test cases for the plugin's next version, and a rule change ships only if it wins those tests.

## Rules

- **The person decides.** Never merge, deploy, push to the default branch, turn on a flag, change live data, settings or users, run a migration against real data, spend money, accept terms, or message anyone. Push branches and open draft pull requests only if `loop.md` says yes.
- **Use what's connected, never take keys.** See Toolbox.
- **One problem per cycle, one open build set at a time.** While a build set waits for a pick, cycles only sense, measure, and update the waiting message.
- **Respect the limits in `loop.md`** (most builders per cycle, the "never touch" list).
- **No personal data** in the inbox, cycle files, playbook, or brain: count and paraphrase.
- **Quiet is fine.** Don't invent a problem to have something to build.
- **Say what failed.** If a tool, agent, build or test fails, say which in one line and carry on with the rest.
- **At most 3 questions per message**, each with a likely answer.

## Templates

`loop.md`:
```
# Loop settings

Product: <name> | Default branch: <main> | Code here: yes/no
Cadence: <weekdays 9:00 | daily | weekly, Monday>
Build: yes/no | Most variants: 3 | Most builders at once: 3
Push branches: no | Draft pull requests: no | Preview deploys: no
Commands: test `<cmd>` | type check `<cmd>` | lint `<cmd>` | dev `<cmd>` on port <n>
Flags: <system, or "config constant, off by default">
Never touch: <paths or areas>
```

`toolbox.md`:
```
# Toolbox (rebuilt per machine)

| Tool | Job | Source | Score | Notes |
|---|---|---|---|---|
| <name> | analytics | connector | | |

## Gaps
- <job>: <the one command or connector that adds it>
```

`playbook.md`:
```
# How <person or team> decides

## Rules (two or more consistent picks)
- <rule>: <evidence, dates>

## Candidates (one pick so far)
- <preference>: <evidence>

## Quality bar
- <what "good enough to show" means here>
```

`inbox.md`:
```
# Inbox

## <date>: <problem in one line> (waiting | answered: <pick>)
<the message>
```
