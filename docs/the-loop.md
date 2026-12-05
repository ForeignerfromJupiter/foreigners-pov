# The loop

How Foreigner's POV keeps working on a product between your sessions: it senses, decides, builds, checks, asks you, measures, and learns. You make every final call. It does everything up to that call, and it gets better at it each time round.

## One cycle

```
 sense ──> decide ──> build ──> check ──> ask you ──> you pick ──> you ship ──> measure ──> learn
   ^                                                                                         │
   └─────────────────────────────────────────────────────────────────────────────────────────┘
```

1. **Sense.** Read what changed since the last cycle: the agreed numbers in your analytics (Mixpanel, PostHog, Amplitude, GA4, or an export), feedback (support, reviews, survey answers), notes from meetings or chats if a notes tool is connected, new research on open questions, and the backlog in the project brain.
2. **Decide.** Pick at most one problem for this cycle, in this order: something real broke, an experiment is due, the top backlog item that passes pre-flight. New ideas go through the war room before anything is built.
3. **Build.** Two or three variants of the fix, each on its own branch in its own worktree: front end and back end, with tests. Visuals follow the taste skill and any design or frontend skills you have installed.
4. **Check.** Each variant runs its tests, is reviewed against the success criteria and the principles, gets an accessibility pass if it has UI, and is screenshotted when it can be run. Variants that fail get one repair attempt, then are dropped.
5. **Ask you.** One message: the problem, the evidence, the variants with screenshots and branch names, a pick and why. It also lands in `.foreigners-pov/inbox.md`, so it waits for you if you were away.
6. **You pick.** Reply with a number, "none", or what to change.
7. **You ship.** It prepares the shipping steps (a draft pull request if you allowed that, the flag name, who gets it, the group that doesn't). You merge and turn it on.
8. **Measure.** The next cycles watch the pick against the group that didn't get it, until the decision date.
9. **Learn.** The result, your pick, what you rejected and why, and which tools and skills did well go into the brain. The next cycle reads them first.

## The team

The conductor is the `loop` skill. It runs in the main session, because only the main session can start other agents. It starts specialists, several at once when the work is independent.

| Agent | Does | Starts when |
|---|---|---|
| `analyst` | Deep reads of your analytics: funnels, segments, cohorts, retention, experiment results | A number moved for real, or an experiment is due |
| `researcher` | Web research: competitors, analog industries, reviews and forums | An open question public research can answer |
| `war-room` | Stress test from each stakeholder, plus a pre-mortem | A new concept, before it is built |
| `preflight-runner` | Checks a backlog item against the brain | Choosing what to work on |
| `builder` | Builds one variant, front end and back end, on its own branch, with tests | Building, one per variant, in parallel |
| `evaluator` | Checks one variant: tests, criteria, principles, regressions, screenshots | After each build |
| `accessibility-auditor` | WCAG 2.2 AA pass on UI changes | After a build with UI |

It also uses what you already have. At the start of each cycle it lists the tools connected in this session (analytics, design, docs, deploy, database, notes), the skills and agents installed, and the command-line tools signed in. It writes them to `.foreigners-pov/toolbox.md` with what each is good for, and keeps a score from real use. A frontend skill that produced work you picked scores up. One whose work you rejected scores down. That is how it learns which other agents and skills to call.

## How it gets better

Four kinds of learning, from fastest to most careful:

1. **Product memory** (every cycle, automatic). Experiment results, what worked, what was killed and why, in `learnings.md`, `decisions.md` and the ledger. Every decision starts by reading them.
2. **Your playbook** (every cycle, automatic, shown to you). `.foreigners-pov/playbook.md` holds how you decide: the kind of fix you usually pick, what you always reject, your risk appetite, your quality bar. It updates from your picks and your "none" answers, and each update is one line in the next message, so you can correct it.
3. **The toolbox** (every cycle, automatic). Which skills, agents and tools worked here, with scores.
4. **The plugin itself** (only with tests). When the loop misses (you said "none", or rewrote most of a variant), it logs the miss in `.foreigners-pov/plugin-feedback.md`. Those misses become blind test cases, and a change to the plugin's own rules ships only if it wins those tests. The loop never rewrites its own rules unattended, because a loop that grades itself drifts.

## Where it runs

| Stage | How | Needs |
|---|---|---|
| Local, now | A scheduled task in the Claude desktop app with the prompt `/foreigner:loop run`, daily or on weekdays | The app open and the machine awake. The project's permission settings allow the analytics tools (read-only), git, and the test command |
| Local, in a session | `/loop /foreigner:loop run` keeps cycling while the session is open | Nothing extra |
| Cloud | A cloud scheduled task (`/schedule`) on the GitHub repository | Connectors available in the cloud, permission to push `fpov/` branches so you can see the builds |
| Product, later | Claude Managed Agents: a hosted agent on a schedule, with credentials kept in a vault | An API account. Worth it when other people run the loop |

**Cost.** A quiet cycle is a few reads and costs little. A cycle that builds runs several agents and costs several dollars in tokens: a test cycle that built and checked 3 variants of a signup change cost about $9. Cap it in `loop.md` with the number of variants and builders, or run building cycles weekly and quiet cycles daily.

The brain lives in the repository (`.foreigners-pov/`), so it moves with the code: another machine, another account, or the cloud picks up the same memory. The toolbox is rebuilt on each machine, because each has different tools signed in.

## What it does on its own, and what it never does

On its own: read analytics and feedback, search the web, use tools you already signed in to, write in the brain, make branches and worktrees, build, run tests, start a local preview, take screenshots, open draft pull requests if you allowed it at setup.

Never: merge, deploy, push to your main branch, turn on flags, change live data or settings, spend money, message anyone, or accept terms. Never reads key files (`.env`, keychains, credential stores) or copies keys from one place to another. If a tool isn't connected, it tells you the one command to connect it, and you sign in yourself.

## Start

```
/foreigner:loop start
```

It finds your tools, checks the brain has a one number and success criteria (and runs the router to set them if not), sets up watching, writes the playbook and toolbox, and tells you how to schedule it.
