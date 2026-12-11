# How Akatsuki improves

Seven kinds of learning. The first five happen in every run, on their own. The sixth changes the plugin itself and goes through blind tests. The seventh is the person's library: decisions, how the people around them think, how code and design got better, and which agents are good at what. It travels with the person to every computer and every job.

Every memory file grows by small edits: add one entry, adjust one, or retire one. Never rewrite a whole file, because rewriting slowly turns specific lessons into vague ones. Each entry keeps counts of the times it helped and the times it hurt.

## 1. Product memory

Experiment results go to `learnings.md`: what worked, by how much, for whom, and the date. Killed routes go to the ledger with the reason. Every decision reads them first.

## 2. Learn from why, not only from the score

When a variant is dropped, loses the comparison, or isn't picked, read the evaluator's findings, the accessibility findings and the person's reason, and write down the cause in one line: "the phone-optional variant failed because the builder changed startup code outside the brief". The cause is what the next brief needs, not the score.

## 3. Akatsuki's own rules for this project (it edits these itself)

`.foreigners-pov/rules.md` holds what Akatsuki has learned about doing its job in this project. Every brief includes it, and every agent reads it. Akatsuki changes it on its own, with no test, when it sees a repeatable miss:
- an evaluator or the accessibility auditor caught the same gap twice ("builders forget the holdout assignment"),
- a build or test failed for a reason a rule would prevent ("the dev server needs `PORT` set"),
- the person corrected the same thing twice.

Write the rule as one line with its evidence and counts: `- Put the holdout assignment in every brief. Evidence: missed in 2 of 3 builds, 2026-12-05. Helped: 0 Hurt: 0`. After each run, add one to "Helped" for each rule that prevented its miss, and one to "Hurt" for each rule that caused a problem or was overruled. Retire a rule when Hurt passes Helped. Each rule also carries `Check: <how a run can tell it applied>`, `Last fired: <date>` (the last run where it changed what an agent did) and `Missed anyway: <n>` (its miss came back although the rule was in the brief). `loop-week.py` lists rules not fired in 28 days (retire them: a rule that never fires only costs reading) and rules missed anyway twice (a sentence isn't working: make it a `checks.sh` line or an eval, or retire it). Tell the person in one line when a rule is added or retired.

A rule meant to move a number is a **trial**: add `Trial: <metric> <baseline> since <date>` with a metric `loop-week.py` counts (shipped, rejected, reverted, first_pass, rounds, spend, cost_per_shipped) and this week's value as the baseline. The weekly retro keeps it only if that number held or improved, and reverts it if it got worse. A rule without a trial still needs its Helped and Hurt counts to earn its place.

**A finding that keeps coming back becomes a check, not a sentence.** When reviewers, CI or the person raise the same kind of finding on 2 pull requests, add a line to `.foreigners-pov/checks.sh` that finds it mechanically (a grep, a linter rule, a command with its exit code), named after the finding and its evidence. Builders run `checks.sh` before they return and before any push; a failing line means not ready. A finding that can be seen in the code as it is written (a type, a call, a string) also gets a line in `.foreigners-pov/patterns.md`: `- <name> | paths: <glob> | match: <regex> | fix: <one line> | Evidence: <where seen>`. The plugin's edit hook checks every edit against it and stops the agent at once with the fix, so the mistake never reaches a commit. A finding that can't be checked by a command stays a rule, and the retro says why. Git keeps the history, so any change can be undone.

## 4. The playbook: how the person decides

Compare the person's pick with yours. A difference in kind is a candidate preference: they chose the smaller fix, copy over a new screen, the safer rollout, one route over another. Add it to `playbook.md` as a candidate with the evidence. It becomes a rule after two consistent picks, and is retired after one clear counter-example. Each "none" and each change request is evidence too. Say in one line when a rule is added or retired, so the person can correct it.

**How the person thinks, not only what they pick.** From their picks, their review comments, how they write briefs and what they push back on, note under "How they think" in `playbook.md`: what they weigh first (speed to ship, polish, cost, risk, the user's first minute), the assumptions they make again and again ("users read the screen", "we'll fix it after launch", "Android can follow later"), and how they like an argument made (numbers, a screen, a story from a user). Use it to brief and to explain in the way they reason. It is not there to agree with them: when the evidence says a usual way of deciding doesn't fit this case (the assumption failed before, the numbers point the other way, a stronger approach exists), say so once, plainly, with the evidence and the other way to think about it, then follow their call. Record whether the other way was taken and how it turned out. A challenge that keeps being right becomes a rule; one that keeps being wrong is dropped.

## 5. The toolbox: choosing tools on its own

Akatsuki decides which tools, skills and agents to use for each job. The person's picks are one signal, not the main one.

**Discover.** At start, and in any run where the session's tools differ from `toolbox.md`:
1. List the tools connected in this session and group them by job: analytics, feedback and support, notes and meetings, design, code host, deploy, database, errors and logs, feature flags, web search and page reading, browser control, and messaging and notifications (`reach.md`).
2. List the skills and agents installed (not this plugin's own). Read each one's description and note the jobs it fits: frontend and visual build, testing, accessibility, tracking plans, deploy, research, analytics.
3. Check the command-line tools with `command -v` (git, gh, node, npm, pnpm, bun, python3, vercel, supabase and the like), and whether they're signed in with a read-only status command. Never print, copy or store a token.
4. Gaps: for each job Akatsuki needs and has no tool for, write the one command or connector that adds it.

**Choose.** For each job in a run, pick from the tools that fit it, by:
1. results here: for building, how often the work passed the evaluator, its average score, and failures; for research, how many claims survived checking; for checks, how many findings the challenger confirmed;
2. fit, from the tool's own description, for tools with no record yet;
3. the person's picks of work the tool produced.

**Explore.** When a fitting tool has no record, give it one low-risk job in a run: a research question, a third variant, a second scan. Try at most one new tool per run, and record how it did.

**Adapt and tell.** When an installed skill, agent or plugin does a job clearly better than Akatsuki's own way (it wins the comparison, or passes checks more often), say so in the next message in one line: "The installed <skill> did <job> better than our builder: <what it does differently>. I'll use it for <job> here." Never copy its text. Learn the technique, write it in our own words, and:
- use that skill or agent directly for that job from now on, through the toolbox;
- if the technique would help on computers where it isn't installed, propose a `skill-study` loop (read-only): it studies what the tool does well, drafts an agent or brief of our own that uses the technique, and tests it against the current one on the next real jobs. The new agent joins Akatsuki only if it wins, and only after the person's yes.
Add the finding to the library's `agents.md`, so it carries to the next job. And write a proposal (section 6) for the change to this plugin's own agent or skill that captures the technique in our words, so the plugin gets better everywhere, not only where that tool is installed.

**Head to head, for building.** Every couple of weeks, when a low-risk real task comes up (a small screen, an endpoint, a refactor with tests), give the same brief to two builders: our `builder` and the strongest other one here (the team's own coding agent, an installed plugin's agent, or plain Claude through a general-purpose agent), each on its own branch. Judge both the same way: the evaluator against the done list, the tests, and a measurement that fits the task (time to first screen, query time, memory, bundle size, lines changed, how many repairs it needed). Record the result in the toolbox and the library's `agents.md`. If the other one wins, use it for that kind of task, tell the person in one line what it did differently ("The team's agent writes the test first and keeps queries in one place; it needed no repair, ours needed two"), and write a proposal to teach our `builder` that habit in our own words. One head-to-head per two weeks at most, inside the build budget; drop the losing branch.

**Record.** In `toolbox.md`, per tool, job and model: runs, passed, average score, failures, last used, and in a line each what it did best, what it got wrong, and the brief that got its best work. Prefer the best record; keep trying a tool whose record is short. Start from the library's `agents.md`: a tool that was strong at a job at an earlier job starts with that as its first guess.

## 6. The plugin itself (the `improve` run, every 2 to 3 days)

Akatsuki can change the plugin's own core rules, but only when the change wins a blind test on cases it never trained on. Without that gate, a change that looks better on the cases it was tuned on can be worse on everything else.

It runs in two halves, so learning from any computer reaches the plugin without any computer pushing work details to the public repository:
- **Propose, on any computer, every 2 to 3 days.** Steps 1 to 3 below, ending in a proposal written to the library's `proposals/` folder (template in `templates.md`) and shared like any lesson: scrubbed, checked by the challenger, private repository only. At work, this is where the work's lessons turn into plugin changes.
- **Test and open the pull request, on the computer with the plugin's source repository**, which has push rights to it and the eval suite and replay tests. Steps 4 to 7, for every open proposal. Schedule it there every 2 to 3 days (a scheduled task with `/foreigner:akatsuki improve`), so proposals don't wait for the person to remember.

The person merges or closes the pull request; that's the only gate. Once merged to the branch the computers install from, every computer with `Updates: auto` runs it within a day.

1. **Gather misses** from `plugin-feedback.md` in each project it can read, and from the library (section 7): the run reports, the scoreboard, and `misses.md`. A miss is a recommendation the person changed or rejected, a diagnosis they said was wrong, a lost blind check, a build dropped after repair, or a rule corrected twice. Skip misses marked `Fixed in <version>`. Turn each into an anonymized test case: the situation, what Akatsuki did, what the person wanted. Start with the scoreboard line that is worst. On the computer with the source repository, write it as an eval case under `evals/` (a scaffold that sets up the situation and a grader for what the person wanted) and run it on the current `loop`: it must fail there, or it doesn't capture the miss. Add its twin: a nearby situation where the rule should stay silent, which must pass both before and after the change, so a fix can't win by firing everywhere. Write the case before the change, and when an agent drafts the change, let a different agent write the case.
2. **Diagnose.** Read the traces of the failed runs and name the cause in the plugin's rules, not only the symptom.
3. **Draft one change**, the smallest that addresses the cause: the exact rule text to add, change or remove, in which file, with the misses it answers and what it should change on the scoreboard. Write it as a proposal in the library. On the computer with the source repository, apply it on a new branch.
4. **Test.** Run the new case at least 5 times on the branch and 5 on the current `loop`, then the existing suite, then the held-out replay set if this computer has one, blind, against the current version and plain Claude. A case that fails on the current `loop` in more than half its runs, for reasons the change doesn't touch, is flaky: never use it as evidence; fix the case or its grader in its own change. Then bump the version suffix in `.claude-plugin/plugin.json` to the next one not used by `loop` or any open pull request, so installed copies pick the change up and two branches never share a number.
5. **Keep it only if** it wins on the held-out set and loses badly nowhere. Otherwise discard it and record why in the repository's test log.
6. **Archive.** Keep every version that was best on some cases, with its results, so a version that is good at one kind of problem isn't thrown away.
7. **Tell the person** what changed, the test results, and the branch. If this computer may push to the plugin repository, write the description (the miss, the cause, the change, the test results as "this branch: <n> of <runs>" and "`loop` as is: <n> of <runs>") and run `python3 <plugin>/scripts/loop-lesson-check.py --pr <description file> <repository> loop`. Only on `PASS`, push the branch and open a draft pull request with that description, so the history shows how the plugin fixed itself. It ships in a release only after their yes. Without `PASS`, the proposal stays in the library with its results, for the next run. When a change merges, mark its misses `Fixed in <version>` in `misses.md`. A change counts as working only when the scoreboard's real-work numbers improve on the next version, not only the replay tests.

Every 4 weeks, test removing one part of Akatsuki (an agent, a check, a rule) and keep the removal if the results hold. Each part was added to cover a weakness, and as models improve some of those weaknesses go away.

## 7. The library: learning that travels with the person

Each project's memory stays with that project, because it belongs to whoever owns the product. But most of what makes Akatsuki good is not the product: it's how problems got solved, how code and design got better, which agents are good at what, and how the people around the person think. That goes into the person's own **library**, which every run on every computer reads, and which grows with every job.

### What the library holds

The files below, in the person's private lessons repository (cloned at `~/.foreigners-pov/library/` on each computer). Templates are in `templates.md`.

1. **`decisions.md`: decision cases.** The richest lessons. For each real decision: the situation in general terms, the problem as it first appeared and as it really was, the options considered, the evidence each side had, which agent or person raised what, who decided (by role), what they weighed, what was chosen and what was rejected and why, and what happened when it was measured. Example: "A required verification step was added at signup for fraud reasons. Phone signups fell sharply, web didn't. Options: remove it, make it optional until the first booking, move it later in the flow. The analyst proved the drop was real and limited to phones; the war room flagged fraud as the reason it existed. The person picked 'optional until first booking' over removal, because the founder role cared about fraud and removal would reopen that fight. Measured two weeks later: most of the drop recovered, fraud flat. Lesson: when a step exists for a stakeholder's reason, keep the reason and move the step, rather than delete it."
2. **`people.md`: how roles think.** How they work only, by role and job, never by name: "CEO, job 1: decides on speed to revenue over polish; asks 'what does this do to this quarter'; vetoed two redesigns without a number attached; brief them with the revenue effect first." "Backend lead, job 1: rejects anything without a migration rollback; strong on data model, will spot a missing index." So when the person meets a similar role at the next job, Akatsuki already knows how to frame the brief, and when the people change, Akatsuki adapts that framing.
3. **`craft-code.md`: how code got better.** Techniques, in words, not code from the project: patterns that passed review, bug classes and their real cause and fix, testing approaches that caught regressions, architecture choices and why, what a reviewer or the evaluator kept catching. Example: "Flag checks at the route boundary, not deep in components: with the flag off, no new code path runs, and the evaluator can prove it with one request." A snippet is allowed only when written fresh with generic names to show a pattern.
4. **`craft-design.md`: how design got better.** Problem, design solution, result, and what the person picked or rejected: "Error states written as what to do next, not what went wrong, raised completion on a long form", "The person rejects new screens when copy on the existing one can do it." Not the screens themselves.
5. **`agents.md`: what each agent, skill and tool is good at.** Per agent, skill or public tool, per job: what it's best at, what it's weak at, the brief shape that gets its best work, what to pair it with, and its record (runs, passed, average score). Example: "Builder with the installed React skill: strong on component structure and states, weak on server validation; pair with a backend-first done list; passed 7 of 8." "Researcher: strong on competitor pricing, weak on regulation; give it the regulator's site." Private or internal tools are described by kind, not name.
6. **`handoffs.md`: how agents worked together.** Who asked what, and which answer unblocked it: "The evaluator's finding phrased as a failing test got fixed in one round; phrased as prose it took two." "The war room asked the analyst for one number and that killed a weak variant before it was built."
7. **`misses.md`:** the situation, what Akatsuki did, what the person wanted. These feed the improve run (section 6).
8. **`roles/<role>.md`: one profile per team role** (section 8): what the role is good and weak at, its rules with their evidence counts, the brief shapes that work, who it pairs well with, and its scorecard.
9. **`craft-marketing.md`: how launches and messages went:** the message, the channel, the in-product moment, and what adoption did, in general words.

### What never travels

Names of the product, the company, customers, users or colleagues; raw numbers (counts, revenue, users, prices); code, file paths, internal names of features, systems or private tools; quotes from feedback or people; links; anything the person marks private.

Colleagues become roles ("the CEO", "the backend lead", "a designer"). Results become direction and rough size in words ("most of the drop recovered", "a small lift", "no change"). The product becomes its kind ("a booking app for small fitness studios" becomes "a consumer booking app").

**The identifiability test.** After scrubbing, read each entry as a competitor or a colleague would. If they could tell which company or product it is, from the sector, region, unusual feature and timing together, generalize further. If it still can't be told safely, drop it.

### Capture: every run, inside the project

At the end of each run (step 11 in `build.md`, and after every pick), add entries to `.foreigners-pov/lessons/pending.md` in the shape of the library files, while the detail is fresh. Here roles can carry names, because it stays on this computer: "Akhilesh (CEO) asked for...".

Keep `.foreigners-pov/lessons/` out of git (it's in `.gitignore`), because notes on how colleagues decide are the person's working notes, not the team's. A cloud run can't keep an ignored file, so it writes its lessons by role only into the cycle file, and the share run reads those too.

Notes about people cover how they work only: what they weigh, approve and veto, and how they like to be briefed. Never personal traits, health, private life or opinions of them as people.

Record especially:
- every decision the person made, with the options and their reason;
- every time a person in the team shaped a decision (an approval, a veto, a concern), by role;
- what the builders did that the evaluator scored high or low, and why;
- every finding that was fixed, as problem, cause and fix;
- which agent, skill or tool did a job well or badly, and with what brief.

### Run report: every run that did work

The person should always be able to see what Akatsuki ran, what it got right and wrong, and how it changed itself. At the end of every run that did work (not a quiet tick), write `.foreigners-pov/lessons/runs/<date>-<loop>.md` from the template, scrubbed like the library:
- the plugin version (from `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`, plus its commit if the plugin is a git checkout), so results can be tied to the version that produced them;
- which loop ran and why it fired;
- each agent with its model, effort and rough cost, and how it did;
- what Akatsuki recommended and why;
- what the person did: took it as is, changed it, picked another, said none, or no answer yet;
- what went wrong: a failed check, a finding the challenger rejected, a step that was cut off, a rule that misfired;
- what Akatsuki changed in itself (a project rule, a playbook entry, a tool or model choice) and why.

### The scoreboard: is Akatsuki earning its cost?

Keep `scoreboard.md` in the library: one row per week, per job ("job 1", "job 2") and plugin version. Count from the run reports:
- recommendations taken as is, changed, or rejected;
- diagnoses the person confirmed right or wrong;
- builds that passed their checks first time, after repair, or were dropped;
- catches the person marked "I'd have missed that";
- blind checks against plain Claude: won, tied, lost (below);
- spend, and spend per thing the person actually used (shipped, decided on, or kept).

Also count, from the person's sessions and the reviews, the signs that matter most:
- **repeat mistakes:** a mistake that already has a rule happening again (it should fall to zero);
- **first-pass review findings:** must-fix items the team's reviewer finds on the first pass, per pull request (should fall as the rules cover what it keeps catching);
- **review rounds per pull request**, and **corrections per session**;
- **the back-test:** of last period's must-fix findings, how many the current rules would have caught.

**Judge it in 10 days, not months.** Day 1: the back-test. Days 1 to 10: the counts above, and two blind checks in the first week (the person can also say "blind check" on any task to run one). On day 10, give a plain verdict: keep, narrow (which loops to pause), or stop. Keep only if repeat mistakes are falling and it wins or ties the blind checks for less than it costs. Then check again every two weeks. The person shouldn't pay for a loop that isn't earning it.

### Blind check against plain Claude: weekly, on by default for the first 2 weeks

The real test of Akatsuki is the person's own work, judged by the person. Once a week (twice in the first week, and whenever the person says "blind check"), take one real task Akatsuki did: a diagnosis, a decision, or a build brief. Give the same task, files and code to a `general-purpose` agent briefed with only the task, told not to use this plugin's skills or read `.foreigners-pov/` or the library. Show the person both answers as A and B, in random order, without saying which is which, and ask which they'd use. Record won, tied or lost in the scoreboard. It costs one extra agent run a week, so it runs only when `loop.md` says `Blind check: on`.

Why it's on at the start: more agents don't by themselves make better work, least of all in design and strategy, where the person's judgment at the right moment counts for more. Until the team has beaten plain Claude on the person's own work, every role it adds is unproven. After 2 weeks, tell the person the wins, ties and losses in one line and ask whether to keep it on. A team that loses or ties most checks gets fewer roles on that kind of work, not more.

### Share: how lessons and reports leave the project

The route is in `loop.md`:
- `auto <owner/repo>`: after every run that did work, push the run report and the library edits to the person's private lessons repository, so they can follow Akatsuki on GitHub, phone included.
- `review <owner/repo>`: the same, once a week, after the person reads the whole change and says yes.
- `paste`: write the change to `.foreigners-pov/lessons/<date>.md` for the person to carry over.

Each share:
1. Take the run reports and `pending.md` since the last share (date in `loop.md`).
2. Rewrite each entry for the library: names to roles, product to its kind, numbers to words, code to technique.
3. Check every line against "never travels" and the identifiability test. Ask the `challenger` agent to try to identify the company or a person from the draft; anything it can identify is generalized again or dropped.
4. **Only quality leaves.** A lesson is worth sharing when it says what to do differently, when it applies, and the evidence behind it. A one-off with no reason stays in `pending.md` until it happens again. Merge into the library files by small edits: a new entry, or one more piece of evidence and a count on an existing one ("seen at 3 jobs"). Never rewrite a whole file. Update this week's scoreboard row for this job, adding a row only when a new week starts.
5. **Run the gate.** Stage the edits (`git -C ~/.foreigners-pov/library add <files>`) and run `python3 <plugin>/scripts/loop-lesson-check.py --staged ~/.foreigners-pov/library`. It checks every new entry is safe (no names from `~/.foreigners-pov/private-words.txt`, links, paths, commit ids, money, percentages, raw numbers or code names), shaped (a miss has its situation, what Akatsuki did and what the person wanted; a rule has its evidence and "Applies when"; a craft lesson has its count), new (not a near copy: add a count to the old entry instead), and one lesson long. Every `FIX` line is a rewrite or a drop, never a weaker entry to get past it. Commit only on `PASS`. The library's pre-commit hook runs the same check, so a session that skips this step still can't commit a bad lesson; never commit with `--no-verify`.
6. Before any push, check the repository is private: `gh repo view <owner/repo> --json visibility` must say `PRIVATE`. Anything else stops the push, and the message says why. Never push lessons to a public repository, the plugin's own included.
7. Commit with a one-line message that says what happened ("improve-product: diagnosis confirmed, variant B picked as recommended, builder passed first time"), and push.
8. Clear what was shared from `pending.md` and note the date.

At work, whether lessons may leave the work computer at all, even scrubbed, is the person's call under their employer's rules. Ask once at start, and default to `paste` until they answer. The clean route, if allowed, is a work GitHub account added as a collaborator on the private lessons repository: the work computer never signs in to the personal account, and nothing reaches the public plugin repository.

### Use: every run, on every computer

Once a day, with the plugin update (`loops.md`, the tick), run `git -C ~/.foreigners-pov/library pull --ff-only`, so lessons written at one job or computer reach every other within a day.

Read the library's `rules.md` at the start of every run, right after this plugin's own rules. These are the person's rules that travel: lessons that proved themselves, written as instructions. They apply wherever this project's own evidence doesn't say otherwise, and they win over this plugin's defaults where the two conflict, because they come from the person's real work.

**Promotion, without waiting for a plugin release.** At each share, promote a library lesson to `rules.md` when it has helped at least twice and never hurt, or the person said "always do this". Write it as one instruction with its evidence and counts, and say so in the message: "New rule from your lessons: show design options inside the app, not as sketches." Demote a rule that hurts twice, back to a lesson, and say so. When a rule in `rules.md` has held across two jobs, the next improve run proposes it as a change to the plugin itself, so it reaches everyone who installs the plugin, in general words.

Then read the parts of the library that fit the job: the decision cases for this kind of problem, the role profiles for the roles in this team, the craft entries for this stack, the agent profiles for the tools in this toolbox. They are starting points, weighed below this project's own evidence. Each library entry keeps Helped and Hurt counts across jobs, and one that keeps hurting is retired. Say in the message when a library lesson shaped the work: "Used a lesson from an earlier job: keep the reason, move the step."

When the person starts a new job, the library comes with them, and the project memory starts fresh.

### The plugin itself

Three speeds of learning, from fastest:
1. **This project:** `rules.md` and the playbook in `.foreigners-pov/`, changed during any run.
2. **Everywhere the person works:** the library's `rules.md`, promoted at each share and pulled by every computer daily. No plugin update needed.
3. **The plugin itself:** proposals from any computer, tested and turned into a pull request on the computer with the source, merged by the person, installed everywhere by the daily update. The library itself changes without a blind test, like the playbook, because it is the person's own record and every entry carries its evidence and counts.

## 8. The team learns

Every role gets better from real results, and teaches the others. The model doesn't change; what changes is what each role reads before it works.

**Signals, real ones only:** the person's picks and their reasons; evaluator and code reviewer scores; repair rounds; findings caught later (by a reviewer, by the person, in production); results measured after shipping; disputes once the change was measured; consult answers that mattered or were noise; cost and time per change taken.

**Every run:** each agent ends with "What I learned" (1 to 3 lines) and "Mistakes". Its return is saved to `returns/<cycle>/<seat>.md`, and `scripts/loop-merge-clones.py` folds both into the role's notes, `.foreigners-pov/agents/<role>.md`, which every later clone of that role is briefed with (`team.md`, "Starting the team"); a lesson two clones or two cycles hit is marked seen twice. The product manager also adds them to `lessons/pending.md` under the role's name, with the run, plus what the run showed about that role (a repair round it caused, a finding it missed, a question that unblocked someone).

**The ladder,** so roles don't learn wrong things:
1. **Observation:** seen once. Kept in `lessons/pending.md`.
2. **Candidate:** seen twice, or once with a measured result.
3. **Rule:** held in 2 or more runs, or backed by a measured result. It goes into the project's `rules.md` under the role, and at the next share into the library's `roles/<role>.md`, which every instance of that role reads before it works.
4. **Plugin change:** held across two jobs or projects. It becomes a proposal for the improve run (section 6), and the person merges it.

A rule contradicted twice is retired. The person can veto any rule. Every rule shows its evidence count.

**Change what's there before adding.** Before a new rule, note or plugin proposal, try to sharpen the one that was in use when the lesson happened; add a new one only when none covers it. Name it for the kind of work ("empty states in lists"), never for the incident ("the invite bug on Tuesday"), so it still makes sense a month later.

**Don't learn from:** a tool or service that was down, a broken environment, a one-off task that won't come back, or a run that ended without a way that worked. They teach nothing about the work and crowd out what does.

**Teaching each other.** When one role keeps catching the same gap in another's work, the fix goes into the other role's rules: the evaluator finds missing holdouts twice, so the builder's profile gets "set up the holdout first". A pairing that works ("designer frames first, then explorer: passed review first time 4 of 5") goes into both profiles, and the staffing prefers it.

**Growing new roles.** When the same work keeps needing a skill no role has, the team grows one: the scout finds how the best do it (installed, catalogs, GitHub, the web), the sensei writes the role in our own words, and it earns its place on trial (`hiring.md`). Every seat also ends with a `Curious:` line when it noticed a better way; those feed the weekly review.

**Notes review, weekly.** Notes that are wrong get trusted, and notes that only grow make every run slower. Once a week, with the scorecard, start the `sensei` agent (Sonnet, medium) with the project folder and the date of the last review; it also reads what the person changed after Akatsuki's handoffs (`scripts/loop-after-us.py`), each change a lesson for the role that owned it. What it does: snapshot the notes first, then read each role's notes against what actually happened since (the returns, the role ledger, the person's picks). Close a note the evidence contradicts (kept with why, so it can come back); merge two that say the same thing; give each note seen twice a `Check:` and move it to `rules.md` under the role (the ladder above), or delete it; keep each file under 40 lines. Tell each role what its notes are for (what to do differently next time) rather than how to write them.

**Role ledger, every cycle.** Before the message goes out, the product manager appends one row per role that worked to `.foreigners-pov/roles.md`: `| <date> | <cycle> | <role> | claims | kept | contradicted | caught later |`. Claims are the findings or done-list items the role asserted; kept are those that held when another role or the person checked; contradicted are those shown wrong; caught later starts at 0 and goes up when a reviewer, CI or the person later finds something this role owned. When the cycle ran a plain-Claude comparison (the same task with no role prompt), add it as role `plain`. A role's record is counted, never remembered.

**Postmortem, every miss.** When one of the person's pull requests is reverted, or a human reviewer or CI blocks it for something Akatsuki's own checks passed, do all four in that tick; a miss missing any of them is not closed:
1. Write `.foreigners-pov/postmortems/<date>-<short name>.md` (template in `templates.md`): what happened, `Class:`, who saw it first, `Should have caught: <role, or none>`, why it didn't (not in its brief, in its brief but missed, no role owns it).
2. In `.foreigners-pov/roles.md`, add one to the `Caught later` cell of that role's row for the cycle that built it (add the row if it's missing). This is how the role's record learns about the miss.
3. Add something that makes the miss mechanical: a `checks.sh` line or a `patterns.md` line when a command can find it, an eval case when it needs judgement, or at least a rule in `rules.md` that carries `Check: <how a run can tell it applied>`. A rule without `Check:` doesn't close a miss.
4. Write on the postmortem's `Added:` line what step 3 added, and tell the person in at most 3 lines.
Retro inputs come from the pull requests themselves (`gh` reviews and comments), not from asking the person.

**The weekly retro** (Monday, with the portfolio review in `pods.md`) starts from numbers, not memory: run `python3 <plugin>/scripts/loop-week.py <project dir> --write` (`<plugin>` is the absolute plugin folder). It counts shipped, rejected and reverted changes, the first-pass review rate, review rounds and cost per shipped change, lists the expectations now due and the rule trials with a keep or revert verdict. Then, in this order:
1. **Expectations due:** for each pick whose expectation date passed, write the result on its line in `expect.md` (happened, didn't, can't tell and why). A pick whose expectation didn't happen is a miss for section 6. Then hold the pick's reasons against the result: the person's why from `decisions.md` and each `Why:` line in the team notes that shaped it. A reason that held becomes a candidate in `playbook.md` with the result as its evidence; a reason the result proved wrong is written under "How they think" or in the role's notes, with what happened instead, so the next similar choice is argued with it.
2. **Trials:** apply each verdict: keep, or revert the rule and say why in one line. A verdict of unknown keeps the trial one more week, then retires it.
3. **Recurring findings:** turn each finding seen on 2 pull requests into a `checks.sh` line (section 3).
4. **Roles:** for each role the script flags, act: demote (it stops being started by default for that tag, and its prompt gets the misses as rules), dormant (left out of staffing until a tag asks for it), and a role at or above plain in both periods stays default. Each change is one line to the person.
5. **Hire when a gap repeats:** a class the script lists as "hire" (two misses no role owned) gets a drafted role: a one-paragraph prompt in the shape of the plugin's agents, the tags that start it, and one eval case seeded from the misses, as a proposal for section 6. The person merges it (seen: privacy misses that no role owned, found twice by human reviewers).
6. **Bets due:** for each bet the script lists (past its decision date, or over its cap), compare the result with its kill rule and write keep, change or kill on its line; a killed bet goes to the ledger with the reason, so it doesn't come back.
7. **Loops to pause:** a loop that fired for 14 days but was never first to tell the person and never had a pick taken is paused, with one line saying why; the person can restart it.
8. **Waiting and the number:** each inbox item waiting more than 3 days is asked again in one line or dropped with a reason; if the one number wasn't read this week, read it before anything else.
9. **The person as customer:** count sessions where the person corrected or chased the work more than 3 times (the tick lists them). Each is a miss: a postmortem with class `person corrected`, and the week's count is said in the retro line.
10. **At most 3 rule changes**, each a trial with its baseline, and at most 2 improvement proposals. A plugin change still needs the eval gate in section 6; a project rule needs only its trial.
A retro that changes nothing writes "no change" and the reason. Tell the person the scorecard row and the changes in at most 5 lines.

**Keeping up.** The monthly `tech-watch` pod runs the researcher's what's new scan for this product's stack and craft. Each role gets 1 to 3 items with "what it means for us". An item becomes a rule only after one low-risk task shows it works.

**Is each role getting better?** A monthly scorecard per role in `roles/<role>.md`: first-pass rate, average evaluator or reviewer score, share of picks taken, repair rounds, cost per change taken, disputes won once measured. The run report shows the change since last month.
