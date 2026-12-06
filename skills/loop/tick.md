# The tick

What every scheduled or triggered run does. Most ticks find nothing, so a tick must be cheap: read `.foreigners-pov/loop.md` and the last 5 lines of `spend.md`, start the sentry, and stop if nothing fired. Read nothing else until something fires, and then only the file named for it.

## 0. Once a day: stay current

If the last daily check in `spend.md` is over a day old:
- `git -C ~/.foreigners-pov/library pull --ff-only`, so rules and lessons from other computers and jobs arrive.
- If `loop.md` says `Updates: auto` and the plugin was installed from `~/.foreigners-pov/plugin`: `git -C ~/.foreigners-pov/plugin pull --ff-only`. If new commits came in, run `claude plugin marketplace update foreignerfromjupiter` and `claude plugin update foreigner@foreignerfromjupiter`, and add one inbox line with the new version and what changed, in plain words. If the pull isn't a clean fast-forward, don't update; say so in one line. Never update from another repository or branch.
- Write `daily check` on the spend line.

## 1. The sentry

Start the `sentry` agent on Haiku with: the time of the last tick, the mode from `loop.md`, whether `Sessions:` is on, and any alert payload. It returns only what fired.

## 2. Nothing fired

Append one line to `spend.md` and stop. If the person is in the session, say one line ("Quiet since <time>."); otherwise say nothing.

## 3. Something fired

Handle what fired in this order, reading only the file named:

| Fired | Do | Read |
|---|---|---|
| The person answered a message | The pick flow | `pick.md` |
| The person's sessions changed | Learn from them (below) | nothing more |
| A feature has new activity | Size it: small means one line under its "Last runs" and nothing else; worth a run means its jobs | `loops.md`, "Feature loops" |
| A meeting, promise or ticket | Brief, follow through, or remind | `context.md` |
| Live mode: a number, feedback, a shipped change, an experiment | Check it's real, then act | the watch skill |
| A loop is due | Run that loop | its section of `loops.md` |
| A build is worth doing | At most one build cycle per tick, inside the budget | `build.md`, `models.md` |

Read-only work can run in parallel: start the agents for it in one message. Query connected tools side by side, not one after another.

**Learning from the person's sessions.** The sentry says which of the person's own Claude Code sessions in this project changed and what kind of signal they hold. Open only those, and read only the person's messages and review results:
- a correction the person made is a candidate rule; the second time, add it to `rules.md`;
- an instruction the person repeated ("again: ...") is a rule now;
- a pick between versions is a case in `decisions.md` with the reason they gave, and a candidate in `playbook.md`. A pick is never a rule on its own: the reason is what's learned, with the condition it depended on;
- a review finding that came back twice is a rule, written as the check that would have caught it.
Write each lesson in your own general words; never copy session text. Sessions stay on this computer.

## 4. Send, or don't

Send only what changes what the person does today: a pick waiting, something broken, a blocker on a merge or release, a promise due tomorrow, a suggestion with evidence. At most one message a day unless it's urgent; everything else goes to `inbox.md` only. Never send the same news twice. How and where: `reach.md`.

## 5. Record

- Each loop that ran: one line under "Last runs", its next due time, and its baton (3 lines: in progress, try next, what failed and why).
- One line in `spend.md`: time, what ran, estimated cost (a quiet tick about $0.20; a read-only run $0.50 to $2; a build about $3 per variant; use a reported cost if there is one).
- A run that did work writes a run report (`learn.md`, section 7), and shares it if `Share: auto`.
- If the person isn't in the session and nothing needs them, the output is one line.

## 6. Once a week: tidy memory

On the first tick after 7 days since the last tidy (noted in `spend.md`), run the memory tidy in `memory.md` on Sonnet at low effort. It merges, retires and archives, so what's loaded every session stays short and true.
