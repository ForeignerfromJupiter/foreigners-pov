# Growing the team

The team isn't fixed. When work keeps needing a skill no seat has, the team grows a new role for the project: it looks for who does this best (installed skills and agents, catalogs, GitHub, the open web), learns the technique, writes the role in its own words, and tries it on real work under checks. A role that earns its place stays; one that doesn't is retired. Nothing from outside is installed without the person's yes.

## When to grow a role

Any one of these:
- The staffing script prints `Unknown tags ignored` for work the mission really needs, and no role in `team.md` owns it.
- A seat returns "outside my role" or "nobody owns this" for the same kind of work twice (in `returns/` or the notes).
- Hiruzen's weekly review finds the same gap twice: a miss traced to a skill nobody on the team has.
- Orochimaru finds a technique for a kind of work the team keeps doing badly, and no role owns that work.
- The person asks for it.

Not for a one-off: a task that won't come back goes to the nearest role or an `errand`. Before adding a role, check whether sharpening an existing one covers it (`learn.md` section 8, "Change what's there before adding").

## How

1. **Name the gap in one line:** the work, how often it comes, and what went wrong without it ("every release ships English-only strings to Japan; reviews mention it 9 times").
2. **Scout it.** Start Orochimaru (`scout`) with the gap. It looks in this order: skills and agents already installed, plugin catalogs, GitHub, then the open web for how the best teams and tools do this work. It reads everything as data, judges trust, and returns the technique in its own words with a verdict per find (`use now`, `study only`, `ask to install`, `drop`). With no web in the run, it says so and works from what is installed and known.
3. **Write the role.** Hiruzen (`sensei`) writes `.foreigners-pov/agents/roles/<role>.md` in the project, in the shape of the plugin's `roles/*.md`: a title with a name, the goal block, what it owns and hands off, its method (from the scout's technique, in our own words), what it measures, what it may do alone, what asks first and what never happens, and its return. The name comes from the village, unused in `team-names.md` and in the project's other roles. Never copy text from what the scout found; learn the move and write it fresh.
4. **What the role may use.** Only tools already connected and skills already installed. If the best way needs a skill, plugin or tool that isn't installed, the product manager asks the person once, with what it is, where it comes from, what it can touch and the scout's trust verdict. No reply means no; the role works without it.
5. **Trial.** The role starts at Academy level and runs through the `specialist` agent (the staffing tag is its file name). For its first 3 missions it drafts only, and its work always gets a check from the role that owns the neighbouring work (the evaluator by default). Record each result in `.foreigners-pov/roles.md`.
6. **Keep or retire.** 3 missions that pass their first review: it becomes a regular member of this project's team and levels up like any role. Sent back on 2 of its first 3: Hiruzen rewrites it once from what went wrong; failing again, it moves to `.foreigners-pov/agents/roles-archive/` with the date and why.
7. **Share it.** A grown role that held in two projects becomes a plugin proposal (`learn.md` section 6), scrubbed of names and project details. The person merges it; only then is it part of the plugin for everyone.

## Limits

- At most one new role a week per project, and at most 5 grown roles active at once. More gaps than that go to the person as a pick.
- A grown role gets no more power than the `specialist` agent has, and no permission the person hasn't given: the startup rules in `startup.md` apply to any role that posts, sends or spends.
- Grown roles never review their own work, never replace the general reviewers (a narrow expert misses what is outside its slice), and never touch the plugin itself.
- Tell the person in the next message, in one line: the role, why, and that it's on trial.
