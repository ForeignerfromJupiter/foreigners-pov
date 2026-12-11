# Memory: what to keep, where, and what to let go

Memory is only useful if the right thing is in front of the person's session at the right moment. More memory isn't better memory: a long list gets skimmed, and a stale rule misleads. Akatsuki keeps memory in three levels, and tidies it every week.

## The conversation is not memory

Scheduled runs start fresh, and long sessions get compacted by Claude Code on its own. So anything that matters goes into a file when it happens, not at the end: a decision into `decisions.md`, a rule into `rules.md`, progress into the mission's baton after each step of a long run. A run that is cut off, or a session that is compacted, then loses nothing.

Agents get a brief, not the history: the task, the done list, the rules that apply, the file paths, and where their task stops. Never the conversation.

## Three levels

**1. Always in front of every session (keep it short).** The plugin's start-of-session hook prints these into every session in the project, including after a compaction:
- `rules.md`: at most 15 rules. Each one specific, one line, something a session can act on ("Run the iPhone 16 Pro simulator, never the 15"), with its evidence and counts.
- `playbook.md`: the confirmed rules only (two or more consistent picks), not the candidates.
- `state.md`: the one number, the success criteria, what's parked; and the index of killed ideas.
- the library's `rules.md`: at most 15, the ones that held across jobs.
When a 16th rule arrives, merge it with a close one or retire the weakest (fewest helped, oldest last use).

**2. Looked up when needed.** `decisions.md`, `learnings.md`, `ledger.md` details, `toolbox.md`, playbook candidates, loop files, cycle files, `lessons/pending.md`, and the library's other files. Find the entries that fit by searching (the feature's name, the screen, the kind of problem), and read those entries, never the whole file.

**The map.** `README.md` in `.foreigners-pov/` lists every file there and what it's for, then the newest 5 lessons and what waits for the person (`templates.md`). Whenever any run writes a lesson, a rule or a decision, put it on top of the map's "Learned lately" with its date and file; whenever a file is added or removed, fix the list. No map yet: write it then.

**3. Archived.** `.foreigners-pov/archive/`, with `archive/index.md` holding one line per archived item. Nothing is deleted: git and the archive keep it, but no run reads it unless asked.

## What to keep, and what to let go

**Only what's grounded.** A fact or preference is saved only when it points to something the person said or a result Akatsuki saw; never a guess about the person. A one-off request ("shorter this time") stays one-off unless they said "always" or "from now on". Each lesson lives in one file, the one that governs that kind of work, never copied into two.


Keep for good:
- decisions with their options and reasons, and what happened when measured;
- killed ideas with the reason and what would revive them, so they don't come back;
- measured results;
- rules that have helped, and every safety rule ("never touch payments").

Let go (archive):
- cycle files and run reports older than 4 weeks, each leaving a one-line summary in the index;
- spend lines older than 2 weeks, rolled up to one line per week;
- inbox entries answered more than 7 days ago;
- playbook candidates with no second pick in 3 weeks;
- toolbox records for tools no longer installed;
- a rule whose Hurt count passed its Helped count, or whose subject is gone from the code (a removed screen, a replaced library). A rule that has simply not fired isn't wrong: a "never" rule may be working by preventing the mistake, so it stays.

## The weekly tidy

Small edits only; never rewrite a whole file, because rewriting turns specific lessons into vague ones.
1. **Merge duplicates** into the more specific entry, adding their counts and evidence.
2. **Sharpen** a vague rule when the evidence allows ("check the build" becomes "run the type check before opening a pull request").
3. **Promote and retire:** a candidate seen twice becomes a rule; a rule that hurt more than it helped goes back to a candidate, with the reason.
4. **Archive** what the list above lets go.
5. **Check the always-loaded level fits:** at most 15 rules in each list.
6. Add one inbox line: "Memory: merged <n>, sharpened <n>, retired <n>, archived <n>." Nothing changed, no line.
