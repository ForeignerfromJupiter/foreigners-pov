<img src=".claude-plugin/icon.svg" alt="Foreigner's POV icon: Jupiter rising over the horizon" width="96" align="left">

# Foreigner's POV

*An outsider's point of view on your product: question the brief, check what already exists, and ask "why not just use the giant?" before anything gets built.*

<br clear="left">

A plugin for Claude Code, and a skill for Codex, GitHub Copilot, Cursor, Gemini CLI, and 40+ other agents, that turns your AI into a designer-founder partner, taking you from a vague idea or stakeholder ask to a shipped product and what you learn after launch. It applies the right thinking at the right stage, instead of every framework at once, and remembers what was decided, killed, and why.

## Why it's different

- **It encodes one designer's real rules and cases**, not generic principles. Eight rules, each with a concrete trigger, and a case library that shows the reasoning chain behind real decisions.
- **It's stage-aware.** It reads the stage (idea to post-launch) and the problem size (a label, a flow, a product) before acting. A switch-vs-checkbox question never gets a viability check. Just in time, not just in case.
- **It learns within a project.** A project brain in `.foreigners-pov/` keeps decisions, killed ideas with the condition that would revive them, parked items, and retros. Suggest something you killed last month and it tells you what happened last time.

## Install

### Claude Code plugin (recommended)

In Claude Code, send these as two separate messages. `/plugin` takes one command at a time, so pasting both lines together fails.

1. Add the marketplace:

```
/plugin marketplace add ForeignerfromJupiter/foreigners-pov
```

2. Install the plugin:

```
/plugin install foreigner@foreignerfromjupiter
```

If Claude Code says a setting isn't configured, you can ignore it: routing design prompts to the plugin is on by default.

Or from your shell:

```bash
claude plugin marketplace add ForeignerfromJupiter/foreigners-pov
```

```bash
claude plugin install foreigner@foreignerfromjupiter
```

Start a new session (or run `/reload-plugins`) and describe a product problem. You get the router skill, the taste skill, twelve commands, twenty-six subagents, and two small hooks (see [What it runs](#what-it-runs)).

**Updates itself** when the plugin is kept as a git checkout at `~/.foreigners-pov/plugin`: at most every 6 hours a session checks for a newer version in the background, moves forward only, never over local changes, and the next session tells you in one line which version it now runs. To turn it off, `touch ~/.foreigners-pov/no-auto-update`.

### Codex, GitHub Copilot, Cursor, Gemini CLI, and 40+ other agents

Foreigner's POV uses the open [Agent Skills](https://agentskills.io) format, so any agent that reads `SKILL.md` files can run it. Install it with the [skills CLI](https://github.com/vercel-labs/skills) (needs Node.js):

```bash
npx skills add ForeignerfromJupiter/foreigners-pov
```

It asks which agents to install for. To choose up front, add `-a` once per agent, for example `-a codex -a github-copilot -a cursor`. Add `-g` to install for every project instead of the current one.

You get the router skill, the taste skill, and the ten commands, named `foreigner-frame`, `foreigner-launch`, and so on. Call a command by name, for example `$foreigner-frame` in Codex or `/foreigner-frame` in agents that list skills under `/`, or just ask in plain words. The commands only run when you call them.

Recommended: add this line to your project's `AGENTS.md` (or `CLAUDE.md`, `GEMINI.md`, or whatever instructions file your agent reads). Without a routing hook, agents often answer design questions themselves instead of opening the skill. In our tests the line took the skill from triggering on 1 of 3 design prompts to 3 of 3.

```
For product or design decisions (what to build, UI choices, launches, a metric that dropped), use the foreigners-pov skill before answering or writing code.
```

The hooks and the subagents are Claude Code features. Other agents read the project brain when the skill starts and do the subagent work inline.

### Claude.ai, or the skill alone in Claude Code

The router skill works on its own, without the commands, agents, or hooks.

- **Claude.ai:** download [`foreigners-pov.zip`](https://github.com/ForeignerfromJupiter/foreigners-pov/releases/latest/download/foreigners-pov.zip) from the latest release, then upload it under Skills in Claude.ai's settings. Without a file system, Claude keeps the project brain in the conversation and offers the files when you want to save them.
- **Claude Code, skill only:**

```bash
git clone --depth 1 https://github.com/ForeignerfromJupiter/foreigners-pov.git /tmp/foreigners-pov && mkdir -p ~/.claude/skills && cp -R /tmp/foreigners-pov/skills/foreigners-pov ~/.claude/skills/
```

This copies the skill to `~/.claude/skills/foreigners-pov`. Don't install both the plugin and the standalone skill: the plugin already includes it. To update, delete that folder and run the command again.

## See it work

A simulation: a second Claude played a first-time founder building a food discovery app from zero in 2008 India. Three moments from that 10-turn session, condensed from the transcript:

**Turn 2. The founder says most people there don't have smartphones.**
> Then don't build an app yet. Build one menu database people can reach two ways: a simple website and SMS. People already order by phoning the restaurant, so every result ends with its phone number. That's the whole ordering system for v1.

**Turn 4. The founder wants a public leaderboard of top reviewers with "Biryani Expert" badges.**
> An "expert" badge gives people power over restaurant owners: someone can hint at a bad review unless they eat free. And reviews are parked until someone owns moderation. People there love a ranking, so rank dishes, not people.

**Turn 10. Three months after launch, menu page views drop 40%.**
> Don't redesign the menu pages yet. Calls held flat while views fell, which fits people calling straight from search results. Check first: a partial week, where the number came from, and one gap that's my own mistake: pages the installed app serves offline never reach the server.

Same plugin, three stages: reframe and find the loophole, catch the harm and link it to a parked decision, then plumbing before pixels.

### And it remembers

A project whose ledger already has gamified badges killed. Condensed from a real run:

> **You:** Add a leaderboard to the app.
>
> **Claude:** I haven't written any code yet. A leaderboard is very close to an idea you already dropped, so I need your call first.
>
> On 2026-08-02 you killed **gamified badges**: two testers said they'd visit places just to collect badges. Your note says it could come back only "if rewards are tied to impact, not volume."
>
> A leaderboard rewards the same behavior with more pressure, so it also breaks your "not a fame game" principle. Your current goal is people opening the app in their home city. Options that fit your principles:
>
> - **A personal detour log:** you compare yourself only to your past self.
> - **A ranking tied to impact:** visits rated worth the detour, not total visits. That meets the revive condition.
> - **A daily nudge to one place near home:** goes at the home-city goal without any scoring.
>
> 1. **What should the leaderboard get people to do?** My guess: come back more often in their home city.
> 2. ...

Other things to try in your first two minutes:

- "Should this setting be a switch or a checkbox?" (a direct answer, nothing else)
- "Our onboarding conversion dropped from 70% to 40% last week." (plumbing before pixels)
- "I want to build an app for freelancers to manage proposals and invoices." (the idea-stage flow, one checkpoint at a time)

## Commands

Each command is also something you can just ask for in plain words. In Claude Code, commands are prefixed with the plugin name; the short form (for example `/frame`) works when no other command uses that name. In other agents, the same commands are named `foreigner-stage`, `foreigner-frame`, and so on.

| Command | What it does |
|---|---|
| `/foreigner:stage` | Current stage, size, success criteria, parked items due now, next checkpoint |
| `/foreigner:frame` | Reframe the problem, then dissect it by motive |
| `/foreigner:warroom` | Stakeholder war room and a pre-mortem on a concept |
| `/foreigner:converge` | Score directions against success criteria, pick one, log what we're not building |
| `/foreigner:preflight` | Pre-flight backlog items in parallel: ready, needs answers, or conflicts |
| `/foreigner:ledger` | Show or search shipped, killed, parked, and testing ideas |
| `/foreigner:retro` | Compare a launch to its success criteria and update the ledger |
| `/foreigner:directions` | Write a directions brief and get 2 or 3 genuinely different visual directions |
| `/foreigner:research` | Plan interviews to test an assumption (who, questions, what would change your mind), or synthesize notes |
| `/foreigner:launch` | Pre-launch checklist: measurement on every platform, store rules, remote switches, real devices, day-1 and week-1 checks |
| `/foreigner:akatsuki` | Keeps working on the product on its own, on a schedule: senses your analytics, feedback and research, picks one problem, builds 2 or 3 variants on branches, checks them, and brings one message with a pick. `start` once, then `tick` hourly. See [Akatsuki](docs/akatsuki.md) |
| `/foreigner:watch` | After launch: check the agreed numbers in your analytics, and when something changed for real, bring the problem and 2 or 3 fixes with a pick in one message. `setup` the first time, `check` on a schedule |
| `/foreigner:taste` | Visual craft for building a page, screen, UI code, or a Figma or Canva design. Also kicks in on its own whenever visuals get built |

## Akatsuki

Most product work stops at launch. Akatsuki, the always-on mission system behind `/foreigner:akatsuki`, keeps going while you're away, and you make every final call:

1. **Sense.** Your analytics (Mixpanel, PostHog, Amplitude, GA4, or an export), feedback, meeting notes if a notes tool is connected, and web research on open questions.
2. **Decide.** At most one problem a cycle: something that broke for real, an experiment that's due, your latest request, or the top backlog item. New ideas go through the war room first.
3. **Build.** 2 or 3 variants by different routes, front end and back end, each on its own branch and worktree, behind a flag, with tests and screenshots. Visuals use the taste skill and any design skill you have installed.
4. **Check.** A separate evaluator agent uses each variant with the flag on and off and scores it on a rubric; UI gets an accessibility scan plus a keyboard and zoom pass. Every finding needs evidence. Weak variants get one repair round or are dropped, and the rest are compared in pairs.
5. **Ask.** One message with the problem, the variants and a pick. It also waits in `.foreigners-pov/inbox.md`.
6. **You pick and ship.** Reply with a number. It never merges, deploys, pushes to your main branch, or turns on flags.
7. **Measure and learn.** It watches the pick against a group that didn't get it and records the result. It learns how you decide (`playbook.md`), which tools and skills work here (`toolbox.md`, chosen by results, not by habit), and its own rules for the project (`rules.md`, which it edits itself and retires when they hurt). Loops start loops for areas that need their own attention.
8. **Gets better with you, everywhere.** Your own library, in a private repository, travels to every computer and every job: decision cases (the problem, the options, who decided and why, what happened), how roles like a CEO or a backend lead decide, code and design craft, and which agents are best at what. Names become roles and nothing about the product or the company leaves; you read every addition first. Changes to the plugin's own core rules ship only after they win a blind test and you say yes.

**It works as a team.** Akatsuki runs like a small product company: the main session is the product manager, and each other role is its own agent with one job: analyst, researcher, user researcher, product designer, visual designer, marketing designer, illustrator, UX writer, accessibility auditor, builder, explorer, code reviewer, release manager, evaluator, challenger, growth marketer and the war room. A market analyst sizes the market with sourced ranges. On projects you choose, startup mode adds marketing and company seats (social, content and search, lifecycle email, paid ads, support, community, pricing, legal and privacy checks, partnerships) that draft by default; posting on your own accounts happens only if you set that project to `auto`, money and sensitive messages always ask (`skills/akatsuki/startup.md`). The team learns as it works: every seat starts from what earlier seats of its role learned, a weekly review keeps those notes short and true, and when work keeps needing a skill nobody has, the team searches online for how the best do it and grows a new role in its own words, on trial until it proves itself (`skills/akatsuki/hiring.md`). Installing anything from outside still needs your yes. A script picks who joins from what the work is, so most runs use 2 to 5 agents. They message each other directly, each question has one owner, and disagreements go to a dispute mode that ends with you only when it changes the number, the scope, the brand, money or the timeline. Every agent can search the web and, when a browser tool is connected, look at how other products solve the same problem, read-only.

**It grows in pods.** A pod is a loop with a team and one scope: a whole product, a feature, a flow, a number, a design system, a launch. Several products can run at once. Pods ask each other for things through a shared board and propose new pods; you approve the kinds you haven't pre-approved. The company grows from 1 loop to 4, 8 and on to about 100, one step at a time, each step only after the last one passed a gate on what you took, what it cost and whether anything went outside its area. Weak pods are paused and their budget goes to the best ones. The long-run target: 100 missions running at once, all 100 succeeding. Every agent has the product's goal, its own goal and the mission's done list, asks a teammate for a suggestion when unsure, returns with how confident it is, and climbs levels from Academy to Hokage on evidence others checked.

It picks the model and effort for each job (Haiku for quick checks, Sonnet for most work, Opus for big builds and decisions), learns which is enough from its own record, and steps down as the day's budget runs low. It uses the tools you've already connected in Claude, and tells you the one command to add a missing one. It never asks for or copies keys. To connect Mixpanel in Claude Code:

```bash
claude mcp add --transport http mixpanel https://mcp.mixpanel.com/mcp
```

Run `/foreigner:akatsuki start` once, then schedule `/foreigner:akatsuki tick` hourly. A cheap check runs each hour and the right loop kicks in only when something happened. Schedule it with a scheduled task in the Claude desktop app (runs while the app is open and the computer awake), or `/schedule` for a cloud run with the laptop closed. For numbers only, without building, use `/foreigner:watch`. The full design is in [docs/akatsuki.md](docs/akatsuki.md). On a new computer, tell Claude Code to follow [docs/setup.md](docs/setup.md) and it installs the `akatsuki` branch, connects your private lessons library and starts Akatsuki.

## The rules

In the order they're applied:

1. **Reframe before you solve.** Is the stated problem the real one? Sometimes changing what the product is makes the problem disappear.
2. **Dissect by human motive, not feature.** Break the problem down by why people act, tag evidence vs assumption, rank, and find the atomic unit that connects the big case and the small one.
3. **Every problem is already solved somewhere.** Competitors first, then the same problem in another industry.
4. **Find the loophole.** If the ideal tech doesn't exist, ship a workaround today. Don't invent a habit; give an existing one a better home.
5. **Run "why not just use the giant?" on your own idea first.**
6. **Turn a constraint into a feature.**
7. **Suspect the plumbing before the pixels.** When a metric breaks, check providers, latency, delivery, and data before redesigning a screen. Missing tracking is itself a finding.
8. **Structure follows maturity.** Don't build systems, including design systems, before the product earns them.

It also covers three weak spots on purpose: converging instead of endlessly expanding, the operational "how" (cold start, supply, moderation), and naming tensions between your own ideas.

## How it decides what to show

Before acting, the router reads the **stage** (idea, discovery, definition, solution, design, build, launch, post-launch) and the **size** (small, medium, large). Each of its 18 modules has a trigger and a condition for staying quiet: a war room needs a concrete concept, viability needs real running cost, harm checks need location, money, health, minors, user content, or gamification.

- **At most 3 questions per turn**, each with a likely answer, so you can reply "yes" or "yes, except 2".
- **Three checkpoints:** after framing, after defining success, and before committing to build.
- **A parking lot:** anything that matters later is parked with the stage it belongs to and raised then.
- **Silent checks:** accessibility, edge cases, and harm run on every design output and speak only when they find something.

## Works with your design skills

Foreigner's POV owns the thinking: framing, stage, success criteria, and the directions brief.

- **Look before we design.** Before any new page, screen, or brand look, it points you to real work first, with a specific search for each: Godly ([recent.design](https://recent.design)), [Land-book](https://land-book.com), and [Awwwards](https://www.awwwards.com) for websites, [Mobbin](https://mobbin.com) for app screens and flows. Send 2 or 3 screenshots or links you like and it builds the brief from them. It never blocks: skip it and it carries on.
- **Hands off the visuals.** When you have a design or frontend skill installed, it hands that skill the brief, then checks what comes back for divergence, generic-AI patterns, and accessibility. It only builds visuals itself when no design skill is installed.
- **Taste, when visuals get built.** A separate `taste` skill kicks in only when a visual is actually being created: a page, a screen, UI code, or a design in Figma or Canva. It reads what kind of screen it is, names the look every page in that category falls into, and draws the palette and type from the business itself before setting the system. It uses only real content, then renders the result (or screenshots the Figma or Canva frames), looks at it, and fixes the worst problems before showing you. When another design skill builds instead, it checks what comes back. In a small blind test (8 judgements), building with these rules ranked first in 7 of 8.
- **Hands off other specialist work too,** such as accessibility audits, Figma, analytics, or decks, to a skill you have installed. If none is installed and one would clearly do better, it suggests one: on claude.ai and in the desktop app as an install card, elsewhere by name. It never waits on an install.

## The project brain

On the first medium or large problem in a project, it creates `.foreigners-pov/`:

| File | Holds |
|---|---|
| `state.md` | Stage, size, framed problem, success criteria, the one number, principles, parked items, visual executor |
| `decisions.md` | Each meaningful decision: the question, the choice, why, alternatives, revisit if |
| `ledger.md` | Every idea with status (shipped, killed, parked, testing), evidence, why, and a revive condition |
| `backlog.md` | Queued items with pre-flight status |
| `learnings.md` | Retros and patterns that worked |
| `watch.md` | What `/foreigner:watch` checks: numbers, their normal range, feedback sources, running experiments |
| `check-ins/` | One file per check-in: queries run, what was ruled out, fixes, the pick |

A session-start hook loads the stage, parked items, and a one-line index of killed ideas, so every session starts knowing where you are. Commit `.foreigners-pov/` with your project; it's the project's memory.

Claude Code doesn't run between sessions on its own. "Background" work means subagents running in parallel during a session, the checks at session start, or a run you schedule with `/foreigner:akatsuki` or `/foreigner:watch`.

## Case library

Worked examples that show the reasoning chain: the surface ask, the hidden sub-problems, the questions that cracked it, where the answer was found, and the decision.

- [The multi-step rule engine](skills/foreigners-pov/cases/rule-engine.md): every rule builder assumed one A-or-B branch; real audit logic needed each answer to open the next question.
- [The onboarding drop-off that wasn't a UI problem](skills/foreigners-pov/cases/onboarding-dropoff.md): two of three OTP failure modes were invisible to tracking.
- [A Reason To Stop](skills/foreigners-pov/cases/a-reason-to-stop.md): from an offline travel app to daily discovery, with the loophole and the trust layer.

The cases come from the work of Ashik ([foreignerfromjupiter.com](https://www.foreignerfromjupiter.com/)), anonymized, with no metrics.

## What it runs

Everything runs locally. The plugin sends nothing anywhere on its own; the one thing it fetches is its own newer version from GitHub (below). The hooks and the researcher agent below are Claude Code features; in other agents only the skills run.

- **Session-start hook** (`scripts/session-start.sh`): if the project has `.foreigners-pov/`, prints the stage, parked items, and killed-idea index into Claude's context. Otherwise prints nothing.
- **Self-update** (`scripts/self-update.sh`, started by the session-start hook): when the plugin is a git checkout at `~/.foreigners-pov/plugin`, at most every 6 hours it runs `git fetch` for its own branch, fast-forwards if a newer version is there and nothing was changed locally, and updates the installed plugin. It sends nothing. Off with `touch ~/.foreigners-pov/no-auto-update`.
- **Prompt hook** (`scripts/prompt-router.sh`): checks each prompt you send for product and design phrasing (for example "landing page", "switch or checkbox", "onboarding", "launch", "rule builder") and, only on a match, adds one line asking Claude to use the foreigners-pov skill. Nothing is stored or sent. It exists because smaller models with many skills installed often skip skills; with it, Haiku uses the router reliably. To turn it off, switch off **Route design prompts to Foreigner's POV** in `/config`.
- **Desk** (Akatsuki, only when the person sets it up): every few hours it reads, read-only, what came in for them on tools they've already connected (messages that mention them, email to them, meetings and their notes, assigned tickets, design comments), sorts it into one queue in `~/.foreigners-pov/desk/` on their computer, and hands the work to each project. It never sends, replies or marks anything read; replies are drafts the person sends.
- **Researcher agent**: uses web search and fetch, only when you say yes to research, or on an open question during a loop run you set up.
- **Builder, explorer, evaluator and analyst agents** (loop only): the builder and explorers edit code on their own branches in separate worktrees and run your test and dev commands; designers write only to the design tool or `.foreigners-pov/`; reviewers (code reviewer, release manager, user researcher, accessibility auditor) only read; every role can search the web and browse read-only; the evaluator runs tests and reads the diff; the analyst runs read-only analytics queries. None of them push, merge, deploy, or read key files. The sentry agent runs the cheap hourly check and only reads.
- **Library** (loop only): each run keeps working notes in `.foreigners-pov/lessons/`, kept out of git. Weekly, it rewrites them without names of people, the product, the company or customers, numbers, or code, shows you the result in full, and adds it to your private library only after your yes.
- **Analytics**: if you've connected an analytics or data tool (PostHog, Mixpanel, Amplitude, a warehouse), the metric-drop and retro flows read from it, read-only, and say which query they ran. It never changes tracking or data.
- **Skills** read and write files in `.foreigners-pov/` in your project.

The copy in Anthropic's plugin directory comes from the `directory` branch, which leaves out the two hooks and the dev scripts, because the directory only accepts those from verified organizations. Everything else is the same. To get the hooks, install from this repo's marketplace as shown above.

## How it's tested

The repo ships a 13-case eval suite in `evals/` (run with `claude plugin eval . --scaffold --allow-tools Write Edit`; three cases set up a project brain or data file and need `--scaffold`). Each case is a real prompt, from a switch-vs-checkbox question to a pre-launch checklist, graded on whether the right thinking showed up at the right stage and nothing extra did. Changes to triggers or modules are checked against it before release.

## Contributing

Cases are the most valuable contribution. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format and the rules on anonymizing.

## Troubleshooting

- **Claude asks permission to read files in the plugin folder.** The router loads its module files on demand. The first skill turn pre-approves reads; later turns may ask once. Allow reads from the plugin folder to stop the prompts.
- **It didn't kick in.** Type `/foreigner:foreigners-pov` followed by your request, or name a command. If you have many design skills installed, say "use Foreigner's POV" once in the session.
- **Upgrading from `design-founder`:** the plugin was renamed. Existing installs move to `foreigner@foreignerfromjupiter` automatically; if Claude Code says it isn't cached, run `/plugin install foreigner@foreignerfromjupiter` once. Your `.designfounder/` project brain keeps working.
- **Check your install:** `claude plugin list` should show `foreigner@foreignerfromjupiter` as enabled.

## Privacy

The author collects nothing. The plugin keeps its project brain in your own project folder and only sends data out for web research you agree to or analytics tools you connected. Details in [PRIVACY.md](PRIVACY.md).

## License

MIT
