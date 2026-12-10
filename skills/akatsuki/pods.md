# Pods: how the company grows

A **pod** is a loop with a team. It has a scope, a mission, a roster from `team.md`, a budget, and the conditions for when it's done and when it's killed. Everything in `loops.md` still holds: triggers, batons, budgets, on hold, circuit breakers. A pod file is a loop file with the team fields added (template in `templates.md`).

The goal is a company that grows itself: from 1 loop to 4, 8, 16, and on to about 100, as fast as the evidence allows. Loops make loops, weak loops end, and the rules improve from results. The person picks, merges and raises the budget; nothing ships without them.

## Scope: whatever the work needs

A pod's scope can be:
- a whole product (a project folder);
- one feature, one flow or one number inside a product;
- a craft area across a product (its design system, its speed, its accessibility, its store listing);
- a channel or audience (the store page, the landing page, existing users of a feature).

Several products run at once: each project keeps its own `.foreigners-pov/` and its own pods. `~/.foreigners-pov/portfolio.md` lists the projects with loops on this computer, how many pods each runs, and each one's share of the limits, because plan usage is shared across them all. Projects never read each other's brains. Only scrubbed lessons travel, through the library. Work and personal projects stay on their own computers.

## Pod types

| Type | Standing or mission | Default team (from `loop-staff.py`) | Starts without asking? |
|---|---|---|---|
| `watcher` | standing | none: a script checks; the model starts only when it fires | yes |
| `feedback` | standing | user researcher | yes |
| `release-health` | standing | release manager | yes |
| `tech-watch` | standing, monthly | researcher (what's new scan), then each role's 1 to 3 items | yes |
| `design-system` | standing or mission | visual designer, builder, accessibility auditor | yes |
| `quality` | mission | builder, code reviewer, evaluator (speed, crashes, accessibility debt, flaky tests) | yes |
| `fix` | mission | analyst, product designer, explorers or builder, evaluator | yes, inside the build yes in `loop.md` |
| `feature` | mission | the feature loop from `loops.md`, with its team | yes (read-only); builds as in `loops.md` |
| `discovery` | mission | user researcher, researcher, product designer, war room | ask |
| `explore` | mission | product designer, visual designer, explorers, evaluators | ask |
| `build` | mission | builder, designers on call, evaluator, code reviewer | ask |
| `launch` | mission | growth marketer, marketing designer, illustrator, release manager, analyst | ask |
| `growth-experiment` | mission | growth marketer, analyst, product designer, builder | ask |

The person can move types between the two lists with the `Pods:` line in `loop.md`.

**Standing pods** are small, cheap and always on, each on its own schedule. **Mission pods** exist for one problem and close when it's done or killed.

**From 0 to 1.** A new product or a big feature runs as three short pods in a row: `discovery` (a problem, reframes, competitors, the smallest version, and the person's yes), then `build` or `explore` (the smallest version behind a flag), then `launch` (tell people, roll out, measure). Speed comes from the smallest version first, parallel work where nothing depends on it, one message per decision, time boxes everywhere, and flags so going back is cheap.

## The board: what pods need from each other

`.foreigners-pov/board.md` holds what pods need from each other and the pods proposed but not started (template in `templates.md`).

- **A need:** what, which pod needs it, which pod or role owns it, whether it blocks, wanted by when, and its status (`open`, `done <date>`, `resumed <date>`).
- **When a pod is blocked,** it pauses only the blocked part and carries on with the rest. The blocked part goes on hold (`loops.md`) with "Resume when: board item <name> is done".
- `scripts/loop-changes.py` lists board items marked done but not yet resumed, so the waiting pod becomes due on the next tick for free.
- **No owner:** the product manager assigns the need to a pod, or proposes a new pod for it.
- **Deadlock** (two pods waiting on each other): the product manager decides the order. If the order changes the number, the scope, the brand, money or the timeline, it asks the person.

## Pods start pods

Any pod's product manager, a standing pod (the feedback pod finds a growing cluster), or the Akatsuki factory can propose a pod. A proposal on the board carries: the mission and why now, with evidence; the type and scope; the roster from `loop-staff.py`; the budget; done when and kill when; the parent pod.

- **Types the person auto-approves** in `loop.md` start on the next tick, if the budget fits. Say so in one line in the digest.
- **Other types** are asked about in one line: "The checkout pod wants a design-system pod for dark mode tokens (small, about $3). Start it?"
- **Caps:** the most mission pods running at once is the current growth step's number (below). A pod can start a child pod; a child can't start another one (depth 2). Each pod has its own share of the budget, and `Limits:` still stops everything.

**Results flow up.** When a child pod closes, its result and lessons go into the parent's notes and onto the board.

**One digest a day** goes to the person across all pods and products: what each pod did, what's waiting for them, ranked. Blocking asks go straight away, at most the `Asks a day` number in `loop.md`; the rest wait in the ranked list.

## Roles across pods

A role is a definition. Each pod runs its own instance of it, and every instance reads the same role profile from the library, so what the designer learned in one pod, the designer in the next pod knows.

- **Standing member:** a role listed under "Standing" in the pod file starts on every run of that pod (the user researcher in the feedback pod).
- **Moving work to another pod:** the new instance gets a **handover pack** of 10 to 20 lines from the old pod's notes: the decisions made, the open items, the files, and how the person likes it.

## Akatsuki factory: how loops make loops

The factory runs weekly, inside the portfolio review. Ideas for new pods come from:
- an important number in the number tree that nobody watches (it becomes a `watcher`);
- a feedback cluster that keeps growing;
- a pod that worked: try its pattern on a similar area (the checkout fix pattern, on onboarding);
- a gap the retro keeps finding;
- an item from the tech watch worth trying.

**Probation.** Every new pod starts on probation for 2 weeks with a small budget and a clear way to measure it. Then it either **graduates** (its scorecard is at or above the median of its type) or is **killed**, and the reason is recorded in the ledger so it doesn't come back without something new.

**Natural selection.** Each week, the bottom 10 to 20% of mission pods by scorecard are paused and their budget goes to the best ones. Watchers that haven't fired in 4 weeks retire.

**A pod's scorecard:** changes the person took, measured wins, cost per change taken, the share of its asks the person answered "yes", repair rounds, team health (`team.md`). A pod that only creates work for other pods, with no change the person takes, scores zero.

## Growing: the ladder

The company grows in steps. Each step roughly doubles the number of loops, and only after the step before passes its gate. If every gate passes, about 100 loops takes 3 to 4 months.

| Step | Loops (all kinds) | Mission pods at once | Target weeks | What's new at this step |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 to 2 | One pod with the full team and its rules |
| 2 | 4 | 1 | 3 to 4 | The standing pods: feedback, release health, the night watch |
| 3 | 8 | 2 | 5 to 6 | Pods start pods through the board; the factory starts, on a strict budget |
| 4 | 16 | 3 | 7 to 8 | Watchers that cost nothing when idle (`loop-wake.sh`) |
| 5 | 32 | 5 | 9 to 11 | The weekly portfolio review ranks pods and pauses the bottom ones |
| 6 | 64 | 8 | 12 to 14 | Batched decisions; delegated classes |
| 7 | about 100 | 10 to 20 | 15 to 16 | The population grows and shrinks by results |

Most of the 100 are watchers (one per important number, platform or feedback source, at about 50 to 60), then standing pods (20 to 25), then the mission pods actually building (10 to 20). Across several products, the 100 is shared.

**The gate, checked over the last 2 weeks:**
1. The share of Akatsuki's proposals the person takes is at least what it was at the step before.
2. Cost per change taken isn't rising.
3. Team health holds: no rise in role violations, repair rounds or disputes per run.
4. Asks to the person stay within `Asks a day`.
5. No safety incident: nothing changed outside its area, no keys or personal data where they shouldn't be.
6. The blind check still beats plain Claude, when one ran.

**Gate passed:** the next weekly digest says so, with the scorecard, and asks the person to move up a step (and, if the next step needs it, to raise `Limits:`). **Gate failed:** stay, and turn the cause into a miss for the improve run. **Failed twice:** step down one level and say why.

`loop.md` records the step: `Growth: step <n> | since <date> | gate: passed <date> | failed <date>: <why>`.

## Delegated classes

Kinds of change safe enough to go straight to a draft pull request on Akatsuki's branch, without asking first. The person still reviews and merges. Defaults, listed in `loop.md` (`Delegated:`):
- accessibility fixes from the auditor's blocking findings;
- copy typos and broken links;
- dependency patch updates that pass every check;
- repairs to Akatsuki's own failing tests and checks.
Only with `Draft pull requests: yes` in `loop.md`. Anything else follows the normal pick.

## Idle costs nothing

From step 4, quiet ticks shouldn't start Claude at all. `scripts/loop-wake.sh <project>` runs the change check; if it prints `NOTHING`, it exits without starting a session. Otherwise it starts the tick headless. Schedule it with the system scheduler (cron or launchd) instead of a scheduled Claude session (`docs/setup.md`). Until then, a quiet tick is a short Claude session, about $0.20.

## Running pods, plainly

Each pod run is a session where the product manager starts that pod's agents (`team.md`, "Starting the team"). The tick decides which pods are due: at most one build cycle per tick (`loops.md`), and read-only pods can run in parallel. Standing pods run on their own schedules. Pods start other pods through the board, never by starting agents inside agents.
