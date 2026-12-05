# How the loop improves

Seven kinds of learning. The first five happen in every run, on their own. The sixth changes the plugin itself and goes through blind tests. The seventh carries general lessons from every computer the plugin runs on back to where the plugin improves, so it gets better at every job, not only where its source lives.

Every memory file grows by small edits: add one entry, adjust one, or retire one. Never rewrite a whole file, because rewriting slowly turns specific lessons into vague ones. Each entry keeps counts of the times it helped and the times it hurt.

## 1. Product memory

Experiment results go to `learnings.md`: what worked, by how much, for whom, and the date. Killed routes go to the ledger with the reason. Every decision reads them first.

## 2. Learn from why, not only from the score

When a variant is dropped, loses the comparison, or isn't picked, read the evaluator's findings, the accessibility findings and the person's reason, and write down the cause in one line: "the phone-optional variant failed because the builder changed startup code outside the brief". The cause is what the next brief needs, not the score.

## 3. The loop's own rules for this project (it edits these itself)

`.foreigners-pov/rules.md` holds what the loop has learned about doing its job in this project. Every brief includes it, and every agent reads it. The loop changes it on its own, with no test, when it sees a repeatable miss:
- an evaluator or the accessibility auditor caught the same gap twice ("builders forget the holdout assignment"),
- a build or test failed for a reason a rule would prevent ("the dev server needs `PORT` set"),
- the person corrected the same thing twice.

Write the rule as one line with its evidence and counts: `- Put the holdout assignment in every brief. Evidence: missed in 2 of 3 builds, 2026-12-05. Helped: 0 Hurt: 0`. After each run, add one to "Helped" for each rule that prevented its miss, and one to "Hurt" for each rule that caused a problem or was overruled. Retire a rule when Hurt passes Helped. Tell the person in one line when a rule is added or retired. Git keeps the history, so any change can be undone.

## 4. The playbook: how the person decides

Compare the person's pick with yours. A difference in kind is a candidate preference: they chose the smaller fix, copy over a new screen, the safer rollout, one route over another. Add it to `playbook.md` as a candidate with the evidence. It becomes a rule after two consistent picks, and is retired after one clear counter-example. Each "none" and each change request is evidence too. Say in one line when a rule is added or retired, so the person can correct it.

## 5. The toolbox: choosing tools on its own

The loop decides which tools, skills and agents to use for each job. The person's picks are one signal, not the main one.

**Discover.** At start, and in any run where the session's tools differ from `toolbox.md`:
1. List the tools connected in this session and group them by job: analytics, feedback and support, notes and meetings, design, code host, deploy, database, errors and logs, feature flags, web search and page reading, browser control.
2. List the skills and agents installed (not this plugin's own). Read each one's description and note the jobs it fits: frontend and visual build, testing, accessibility, tracking plans, deploy, research, analytics.
3. Check the command-line tools with `command -v` (git, gh, node, npm, pnpm, bun, python3, vercel, supabase and the like), and whether they're signed in with a read-only status command. Never print, copy or store a token.
4. Gaps: for each job the loop needs and has no tool for, write the one command or connector that adds it.

**Choose.** For each job in a run, pick from the tools that fit it, by:
1. results here: for building, how often the work passed the evaluator, its average score, and failures; for research, how many claims survived checking; for checks, how many findings the challenger confirmed;
2. fit, from the tool's own description, for tools with no record yet;
3. the person's picks of work the tool produced.

**Explore.** When a fitting tool has no record, give it one low-risk job in a run: a research question, a third variant, a second scan. Try at most one new tool per run, and record how it did.

**Record.** In `toolbox.md`, per tool and job: runs, passed, average score, failures, last used. Prefer the best record; keep trying a tool whose record is short.

## 6. The plugin itself (the `improve` run, weekly at most)

The loop can change the plugin's own core rules, but only when the change wins a blind test on cases it never trained on. Without that gate, a change that looks better on the cases it was tuned on can be worse on everything else.

This run needs the plugin's source repository with its eval suite and replay cases on this computer. On any other computer, write each miss to `plugin-feedback.md` and stop; section 7 carries it home. It uses whatever account that computer is signed in to.

1. **Gather misses** from `plugin-feedback.md` in each project it can read, and from the shared lessons (section 7): the person said "none", rewrote most of a variant, or corrected a rule twice. Turn each into an anonymized test case: the situation, what the loop did, what the person wanted.
2. **Diagnose.** Read the traces of the failed runs and name the cause in the plugin's rules, not only the symptom.
3. **Draft one change** on a new branch of the plugin repository, the smallest that addresses the cause.
4. **Test.** Run it on the new cases and the existing suite, then on the held-out replay set, blind, against the current version and plain Claude.
5. **Keep it only if** it wins on the held-out set and loses badly nowhere. Otherwise discard it and record why in the repository's test log.
6. **Archive.** Keep every version that was best on some cases, with its results, so a version that is good at one kind of problem isn't thrown away.
7. **Tell the person** what changed, the test results, and the branch. It ships in a release only after their yes.

Every 4 weeks, test removing one part of the loop (an agent, a check, a rule) and keep the removal if the results hold. Each part was added to cover a weakness, and as models improve some of those weaknesses go away.

## 7. Learning everywhere (the `share` run)

The plugin runs on several computers: a personal one with its source, a work one, the next job's. Each project's memory stays with that project, because it belongs to whoever owns the product. What travels is the general lesson about doing the job, never the product.

**What may travel:**
- loop rules from `rules.md` with Helped above Hurt, rewritten so they'd make sense in any product ("builders skip the holdout unless the brief names it");
- misses from `plugin-feedback.md`, as situation, what the loop did, what the person wanted;
- tool results by kind, not by name of a private tool ("the installed frontend skill passed the evaluator 4 of 5 times");
- playbook rules about how the person decides ("picks the smaller fix when two score close"), because the person takes those to every job.

**What never travels:** product, company, customer or people names, numbers from the product, code, file paths, feature names, quotes from feedback, links, or anything the person marks private. When in doubt, leave it out.

**Steps.** Weekly, after the improve check, or when asked:
1. Gather what may travel since the last share (the date is in `loop.md`).
2. Rewrite each item in general terms, then check every line against the "never travels" list. Drop the line if it fails, don't patch it.
3. Write `.foreigners-pov/lessons/<date>.md` (template in `templates.md`) and show it to the person in full.
4. Send it only after their yes, by the route in `loop.md`:
   - `issue <owner/repo>`: open an issue labelled `lesson` in the person's private lessons repository with `gh`, if this computer is signed in to an account that may post there;
   - `paste`: say the file path, for the person to paste into that repository themselves.
   Never post lessons to a public repository.
5. Note the date in `loop.md`.

**At home.** On the computer with the plugin's source, the improve run reads the open `lesson` issues as input (step 1 of section 6), and closes each with the outcome: became a test case, became a change that won, or dropped and why. A change ships in a release only after the blind test and the person's yes. Every computer then gets it with a plugin update.
