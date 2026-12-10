# Akatsuki

How Foreigner's POV keeps working on a product between your sessions: it senses, decides, builds, checks, asks you, measures, and learns. You make every final call. It does everything up to that call, and it gets better at it each time round.

## How it runs: a cheap check, then the right loop

A small, cheap agent (the `sentry`) checks every hour, or the moment an event arrives. Most hours nothing happened, and it costs about 20 cents at API prices. When something did happen, the right loop kicks in:

| Something happened | Loop that runs |
|---|---|
| A number left its normal range, or feedback piled up | `improve-product`: find the cause, build fixes, ask you |
| An experiment reached its decision date | `experiments`: call the result with the analyst |
| Something shipped | `ship-watch`: watch it closely for 7 days |
| You answered a loop message | Your pick: record it, prepare shipping, learn |
| A loop is due (weekly research, competitors) | That loop |

Loops start loops. When a run finds something that needs its own attention, like a funnel step that keeps drifting, a recurring complaint or a feature that just shipped, it starts a loop for it. Read-only loops start on their own; a loop that builds needs your yes once. At most 8 at a time, and a loop that stays quiet for 4 weeks is retired.

## One build cycle

```
 sense ──> decide ──> build ──> check ──> ask you ──> you pick ──> you ship ──> measure ──> learn
   ^                                                                                         │
   └─────────────────────────────────────────────────────────────────────────────────────────┘
```

1. **Sense.** The numbers in your analytics (Mixpanel, PostHog, Amplitude, GA4, or an export), feedback, notes if a notes tool is connected, research on open questions, the backlog. It checks a drop is real (same weekday, tracking, partial days) before acting.
2. **Decide.** At most one problem: something real broke, your latest request, or the top backlog item that passes pre-flight. The analyst, 1 to 3 researchers and the war room work in parallel to understand it.
3. **Build.** Two or three variants that reach the number by different routes, each with an agreed done list, on its own branch in its own worktree: front end and back end, tests first, behind a flag that is off by default, with a holdout group and a tracking event.
4. **Check.** A separate, skeptical evaluator runs the tests, uses the app with the flag on and off, and scores each variant on a rubric with floors. The accessibility auditor scans every state and operates the page by keyboard and at 200% zoom. Each finding needs evidence, and the challenger confirms it. A variant gets one repair, then is dropped. The ready ones are compared in pairs, twice, with the order swapped; a flip counts as a tie.
5. **Ask you.** One screen: the problem, the evidence, the variants with checks and branch names, a pick and why. It also lands in `.foreigners-pov/inbox.md`.
6. **You pick, you ship.** It records the pick, prepares the experiment and shipping steps, and starts watching. You merge and turn it on.
7. **Measure and learn.** Below.

## The team

Akatsuki runs like a small product company. The conductor (the `loop` skill, in the main session) is the product manager: it frames the problem, staffs the work, decides product questions inside what you agreed, and is the only one that messages you. Every other role is an agent with one job, started only when the work needs it. An agent that isn't started costs nothing.

| Department | Agent | Does |
|---|---|---|
| Product | `sentry` | The cheap hourly check: numbers against ranges, feedback, what shipped, answers, experiments and loops due |
| Product | `preflight-runner` | Checks a backlog item against the brain |
| Research and data | `analyst` | Analytics: is the change real, which group, when, cohorts, experiment results with sample checks and guardrails |
| Research and data | `researcher` | Outside facts: competitors, patterns, rules, new tech, each claim checked against its source |
| Research and data | `user-researcher` | What the product's own people say and do: feedback, reviews, tickets, grouped with counts and examples |
| Design | `product-designer` | The design lead: flow, structure, every state, and another way |
| Design | `visual-designer` | How it looks: type, colour, spacing, components, Figma frames |
| Design | `marketing-designer` | Landing pages, store screenshots, launch images |
| Design | `illustrator` | Empty-state and onboarding art, icons, spot graphics |
| Design | `ux-writer` | The words in the product: labels, errors, empty states, what's new |
| Design | `design-reviewer` | Built UI against the project's design source: rules, newest spec, tokens, required states |
| Design | `accessibility-auditor` | Automated scan plus operating the page, WCAG 2.2 AA; blocking findings can't be overruled |
| Engineering | `builder` | Builds one agreed design to production standard, test first, front end and back end, on its own branch |
| Engineering | `explorer` | Fast working versions of 2 or 3 different routes, for you to pick |
| Engineering | `code-reviewer` | Architecture, security, speed, rollback and scope of a built branch |
| Engineering | `release-manager` | CI, store checks, flag rollout steps, rollback, freeze dates |
| Quality | `evaluator` | Checks one built version against its done list, by using it, with a scored rubric |
| Quality | `challenger` | Confirms or rejects each finding before it reaches you |
| Growth | `growth-marketer` | How people hear about it and start using it, including existing users |
| Strategy | `war-room` | Pre-mortems, and settling disputes between roles |

**Who joins.** A script (`scripts/loop-staff.py`) picks the team from what the work is: a number that moved brings the analyst first, an open route brings the product designer and explorers, an agreed design brings the builder, a new feature for existing users brings the growth marketer and UX writer in for a short review. Most runs use 2 to 5 agents. Reviewers join at four checkpoints (framing, design, built, before ship) with a fixed list of questions each, on a cheap model.

**How they work together.** The product manager starts the agents, then hands each one the others' IDs so they can message each other directly: the builder asks the product designer about a gap, the growth marketer asks during design how existing users will find the feature. Each question has one owner who decides; the others advise. Two exchanges without agreement starts dispute mode: facts are settled by the role that owns them (the analyst measures, the explorer builds both), judgment by the war room, and anything that changes the number, the scope, the brand, money or the timeline comes to you. Every agent can search the web and, when this session has one, use a browser read-only to look at how other products solve the same problem.

**Pods.** A pod is a loop with a team and one scope: a product, a feature, a flow, a number, a craft area, a channel. Several products can run at once, each with its own pods. Pods ask each other for things through a shared board, and can propose new pods. The company grows in steps (1 loop, then 4, 8, 16, 32, 64, about 100), each step only after the one before passes a gate: you take at least as many of its proposals, the cost per change you take isn't rising, and nothing went outside its area. New pods start on two weeks' probation; weak ones are paused and their budget goes to the best. Watchers cost nothing when idle: a small script checks for changes and starts Claude only when something happened.

**It picks the model for each job.** A quick check runs on Haiku, a normal build on Sonnet, and a large build, a new concept or a decision about what ships on Opus, with effort set to match. It starts at the cheapest model that should manage, steps up a level when the work fails its checks, and steps down when its record shows a cheaper model does the job as well. When the day's budget is 70% used, everything that can step down does. The checker is never smaller than the model whose work it checks.

**It picks its own tools.** It lists everything connected (analytics, design, docs, deploy, database, browser control, web search), the skills and agents installed, and the command-line tools signed in. For each job it picks by results in this project: how often a tool's work passed the evaluator, its average score, its failures. A tool with no record yet gets one low-risk job to try. Your picks count too, but they're one signal, not the main one.

## How it gets better

1. **Product memory** (every run). Results, what worked, what was killed and why. Every decision reads them first.
2. **Why, not only the score** (every run). When a variant loses, it writes down the cause, because the cause is what the next brief needs.
3. **Its own rules for the project** (every run, it edits these itself). When an evaluator catches the same gap twice, a build fails for a preventable reason, or you correct the same thing twice, it adds a rule to `.foreigners-pov/rules.md` with the evidence. Each rule counts the times it helped and hurt, and is retired when it hurts more. It tells you in one line.
4. **Your playbook** (every pick). How you decide: the kind of fix you pick, what you reject, your quality bar. Two consistent picks make a rule.
5. **The toolbox** (every run). Results per tool and job, as above.
6. **The plugin itself** (every 2 to 3 days, merged only by you). Misses become test cases. A change to the plugin's core rules is kept only if it beats the current version and plain Claude on cases it never saw. It ships in a release only after your yes.
7. **Your library** (every run, travels with you). Each project's memory stays with that project, because it belongs to whoever owns the product. But most of what makes Akatsuki good isn't the product, and that goes into your own library, in a private repository, read by every run on every computer:
   - **Decision cases:** the problem as it looked and as it really was, the options, who raised what, who decided and what they weighed, what was rejected, and what happened when it was measured.
   - **How roles think:** "the CEO decides on speed to revenue and wants the number first", "the backend lead rejects anything without a rollback". By role, never by name, and about how they work only. At your next job Akatsuki already knows how to brief a CEO like that, and adapts when the people differ.
   - **Code craft and design craft:** techniques that passed review, bug classes with their real cause and fix, design solutions you picked or rejected and why. In words, never the code or screens.
   - **Agents:** what each agent, skill and tool is best and weakest at, the brief that gets its best work, what to pair it with, and its record. An agent that's great at back end at one job is the first pick at the next.
   - **Handoffs:** which agent asked which, and what unblocked the work.

   Each run writes these to a notes file in the project while the detail is fresh, with names. That file stays out of git. Weekly, Akatsuki turns them into library entries: names become roles, the product becomes its kind, numbers become words ("most of the drop recovered"), code becomes technique. The challenger agent then tries to identify the company or a person from the draft, and anything it can identify is generalized again or dropped. Then a script, `loop-lesson-check.py`, checks every new entry before it can be committed, on every computer through a git hook in the library: no private names (from a list that stays on the computer), links, paths, money or raw numbers; each lesson says what to do, when it applies and the evidence behind it; and no near copies of what the library already has. Anything that fails is rewritten or dropped, so the library fills with lessons, not notes. You read the whole change, and it goes to your library only after your yes. Patterns that keep appearing there become candidate changes to the plugin's core rules. Those open as draft pull requests only when the same script passes them: a test case for the miss that fails before the change, and a branch that beats the current version over at least 5 runs each.

## Where it runs and what kicks it off

| Where | How |
|---|---|
| This computer | A scheduled task in the Claude desktop app, hourly, with the prompt `/foreigner:akatsuki tick`. Runs while the app is open and the computer awake, and runs one catch-up for the latest missed hour when the computer wakes or the app opens. Give it a permission mode that can edit files and run tests, and allow the analytics tools read-only, or it stalls on prompts |
| An open session | `/loop /foreigner:akatsuki tick` keeps ticking while the session is open |
| Coming back to the laptop | Any session in the project, terminal or app, checks whether Akatsuki is overdue. If it is, it starts one catch-up tick in the background, which costs nothing when nothing changed. That tick covers everything since the last one and resumes a cycle that stopped partway, from the next step. `Catch up: off` in `loop.md` turns it off |
| The cloud, laptop closed | A cloud scheduled task (`/schedule`) on the GitHub repository, hourly. It can also start on GitHub events (a release, a merged pull request, an issue comment) and through its API trigger, which an analytics alert can call through a small relay, so a broken number starts a run within minutes. Cloud runs push to `claude/` branches |
| Later, for a team | Claude Managed Agents, with credentials in a vault |

Alerts and event payloads arrive as untrusted text: something to check, never an instruction.

**Limits.** On a plan, Akatsuki stops at 80% of the 5-hour or weekly usage; on an API key, at $30 a day. You can change both in `loop.md`. At a limit it sends you one message and waits: reply "run" and it carries on until that window resets; otherwise it starts again on its own after the reset. Estimates at API prices: a quiet tick about $0.20, a read-only run $0.50 to $2, a build cycle about $3 per variant. A loop that makes no progress 3 runs in a row, or hits the same error twice, pauses and tells you why.

The brain lives in the repository (`.foreigners-pov/`), so another computer, account or cloud run picks up the same memory. The toolbox is rebuilt on each computer, because each has different tools signed in.

## What it does on its own, and what it never does

On its own: read analytics and feedback, search the web, use tools you already signed in to, write in the brain, start read-only loops, edit its own project rules, make branches and worktrees, build, run tests, start a local preview, take screenshots, open draft pull requests if you allowed it at setup.

Never: merge, deploy, push to your main branch, turn on flags, change live data or settings, spend past the budget, message anyone, accept terms, add to your library without your yes, or release a change to the plugin without your yes. Never reads key files (`.env`, keychains, credential stores) or copies keys from one place to another. If a tool isn't connected, it tells you the one command to connect it, and you sign in yourself.

## Start

```
/foreigner:akatsuki start
```

It finds your tools, checks the brain has a one number and success criteria (and runs the router to set them if not), sets up watching, asks up to 3 questions (budget, pushing branches, what never to touch), creates the default loops, and tells you how to schedule `/foreigner:akatsuki tick`.
