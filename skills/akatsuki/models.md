# Choosing the model for each job

Every agent Akatsuki starts gets a model and an effort level chosen for that job. The goal is the cheapest model that does the job as well as a bigger one would, so the person's plan lasts. Pass `model` and `effort` on each Agent call; they take precedence over an agent's default. If this Claude Code doesn't accept `effort` on Agent calls, pass the model only.

## Size the job first

- **Small:** a check, a lookup, a list, a summary of known facts, bookkeeping, a copy or style change, a change in one file under about 50 lines, a fix with a known cause.
- **Medium:** a normal feature or fix across a few files, a research question with a clear scope, a routine numbers read, checking one variant against its done list.
- **Large:** a change across front end, back end and data, a new data model or migration, a cause nobody has found yet, a new concept, an experiment call that decides what ships, comparing variants, diagnosing why Akatsuki itself missed.

Then raise one level if a mistake would be costly or hard to undo: money, auth, personal data, a migration, something the person will decide on. Lower one level if it's easy to redo and nothing ships from it.

## Starting points

| Job | Small | Medium | Large |
|---|---|---|---|
| `sentry` tick | Haiku | Haiku | Haiku |
| Toolbox discovery, inbox, spend, baton, file bookkeeping | Haiku | Haiku | Sonnet, medium |
| `researcher` | Sonnet, medium | Sonnet, high | Opus, medium |
| `analyst` | Sonnet, medium | Sonnet, high | Opus, high (an experiment call or a real drop) |
| `preflight-runner` | Haiku | Sonnet, medium | Sonnet, high |
| `war-room` | Sonnet, medium | Opus, medium | Opus, high |
| `builder` | Sonnet, high | Sonnet, high | Sonnet, high, with Shikaku (`advisor`) on the hard steps |
| `advisor` (Shikaku) | Opus, high | Opus, high | Opus, high |
| `explorer` | Sonnet, medium | Sonnet, high | Sonnet, high |
| `product-designer` | Sonnet, high | Opus, medium | Opus, high |
| `visual-designer` | Sonnet, high | Sonnet, high | Opus, medium |
| `ux-writer`, `illustrator` | Sonnet, medium | Sonnet, medium | Sonnet, high |
| `marketing-designer`, `growth-marketer` | Sonnet, medium | Sonnet, high | Opus, medium |
| `user-researcher` | Sonnet, medium | Sonnet, high | Sonnet, high |
| `market-analyst` | Sonnet, medium | Sonnet, high | Opus, medium (a pricing or fundraise question) |
| `specialist` (startup roles) | Sonnet, medium | Sonnet, medium | Sonnet, high |
| `code-reviewer` | Sonnet, high | Sonnet, high | Opus, medium |
| `release-manager` | Sonnet, medium | Sonnet, medium | Sonnet, high |
| A consult (one role's standing questions) | Haiku | Haiku, or Sonnet medium when it must read a design or diff | Sonnet, medium |
| `evaluator` | Sonnet, high | Sonnet, high | Opus, high (also any comparison of variants) |
| `accessibility-auditor` | Sonnet, medium | Sonnet, high | Sonnet, high |
| `design-reviewer` | Sonnet, medium | Sonnet, medium | Sonnet, high |
| `challenger` | Sonnet, medium | Sonnet, high | Opus, medium |
| Library scrub and identifiability check | Sonnet, high | Sonnet, high | Opus, medium |
| Framing, the pick, the improve run's diagnosis | Opus, high | Opus, high | Opus, high |

**Strong model on the hard step only.** Large builds run on Sonnet and ask Shikaku (`advisor`, Opus) only on the step where a wrong turn is expensive; say "large" in their brief. Small and medium builds ask him only when a bug survived two fixes, because on easy work an ask costs more than it saves (seen: on a small concurrency fix, Sonnet chose the same safe fix with or without him, and the ask added a fifth to the cost). This way most turns are paid at the cheaper rate and the hard call still gets the strongest model. This replaced Opus for large builds on 2026-12-11 as a bet: the sensei compares evaluator send-backs and fix rounds on large builds over the next four weeks, and puts Opus back for large builds if either rose. A builder whose job is mostly hard steps (a data migration, a concurrency or payment core) runs on Opus from the start instead. On the Anthropic API, Claude Code's own `/advisor` setting does the same inside one session; it is experimental and not used by default.

The staffing script (`team.md`) prints these per role. Two floors that don't move: the evaluator never runs below Sonnet at high effort, and nothing that decides what ships (framing, the final comparison, an experiment call) runs on Haiku. A model that checks work is never smaller than the model that did it.

Other models in the session (Fable, for example, or a newer release) start with no record. Give one a low-risk job in a run, as with any new tool (`learn.md`, Toolbox), and let its record decide.

## Step up, step down

- **Step up** one level (Haiku to Sonnet, Sonnet to Opus, medium to high effort) when the work comes back fixable or failed, or the challenger rejects most of its findings. The repair round always runs one level above the first try.
- **Step down** for a job when the cheaper model's record matches: over at least 5 runs of that job here, it passed the evaluator as often and scored within half a point of the bigger model. Try it on one run in three until the record is long enough.
- **Budget.** Past 70% of the API limit in `loop.md`, or within 10 points of a plan limit, step down one level for every job except the floors above, and say so in one line. At a limit, Akatsuki stops and asks (`tick.md`, step 3).

## Record

In `toolbox.md`, record the model and effort with each agent's runs: runs, passed, average score, and rough cost per run, per job and per model. Add what you learn to the library's `agents.md` ("Sonnet at high effort matched Opus on medium front end builds, 9 of 10"), so the next job starts with the right guess.

## The person's own session

The conductor runs on whatever model the person's session or scheduled task uses. Suggest Sonnet for the scheduled `tick` task: most ticks are quiet, and when a build cycle fires, the jobs that need Opus get it through their Agent calls. Suggest Opus for the session where they answer loop messages and pick.
