# One build cycle

From choosing the problem to the message. Read `loop.md`, `rules.md`, `playbook.md`, `toolbox.md`, `state.md`, the loop's file and baton, and the last cycle file first. Then the parts of the person's library that fit this problem (`learn.md`, section 7): similar decision cases, the role profiles for this team, craft for this stack, and agent profiles for the tools at hand.

1. **Choose at most one problem**, in this order:
   1. something real broke (it passed the "is it real" test in the watch skill),
   2. the person's latest request in `inbox.md`,
   3. the top backlog item, after the `preflight-runner` agent says it's ready.
   If this loop already has a build set waiting for a pick, don't build again: add a short update to the waiting message and stop.
2. **Understand it.** Start these in parallel, each with a full brief (the objective, the output wanted, which tools to use, where its task stops) and the model and effort for its size (`models.md`):
   - the `analyst` agent, when a number moved;
   - 1 to 3 `researcher` agents, when there are open questions public research can answer, each on a different part so they don't repeat each other;
   - the `war-room` agent, for a new concept.
   Pass any list of objections or findings longer than three through the `challenger` agent before using it.
3. **Frame.** Apply the router's checks: the one move, the guardrail number, plumbing before pixels, what already exists and the gap it leaves. Read the ledger and `learnings.md`: never build a killed idea again unless something changed, and say what.
4. **Plan 2 or 3 variants** that reach the one number by different routes: the smallest change that could work, the fix for the most likely cause, and one that tests a different cause or mechanism. When the change is to something people see or use, one variant takes **another way**: a different control, layout or flow, not the same design polished (`${CLAUDE_PLUGIN_ROOT}/skills/foreigners-pov/modules/component-weighing.md`, "Another way"). Variants that differ only in styling, or only in something the person can't see on their screen at first (an effect behind a panel, a change off-screen), count as one: variants must differ in what the person sees first. Frame each brief for the people who will judge it, using their role profiles: what they weigh, what they veto. Follow the playbook and the project rules. For each, write a build brief:
   - the problem, the route, and why;
   - the **done list**: 3 to 8 behaviours, each checkable by a test, a command, or the running app, including "with the flag off, nothing changes";
   - the files likely touched, the guardrail, the flag, the holdout share and how people are assigned, the tracking event and the group it records;
   - the project's commands, a port for its dev server (a different one per builder), the "never touch" list, the project rules;
   - the installed skill to use for visuals, chosen from the toolbox (see `learn.md`).
5. **Build.** If the code is here and `loop.md` allows building, start one `builder` agent per variant, all at once, with the branch name `fpov/<date>-<short-name>-a`, `-b`, `-c` in each brief (in a cloud run, use the branch prefix that environment allows). Don't create worktrees yourself: each builder makes its own and names its branch from the brief. When the session spans several repositories, put the absolute path of the repository to change in each brief. If the app runs in a simulator or emulator, give each builder its own copy, as with ports. If the code isn't here, write each variant as a short spec with a screen description, or use a connected design tool if the playbook says so.
   Start the builders in one message as ordinary agent calls, not in the background, and wait until every one has returned before step 6. A run must never end while its agents are still working: in a scheduled or headless run, anything still running when the run ends is stopped and its work is lost. If agents can only run in the background here, wait for each one to report before going on. The same holds for the checks in steps 6 to 8.
6. **Check.** Start one `evaluator` agent per built variant, and the `accessibility-auditor` agent for any variant with UI, all at once. Give the evaluator the brief, not the builder's summary.
7. **Repair once,** one model level up (`models.md`). A variant called fixable goes back to its builder with the evaluator's list and the accessibility findings that block use, then is checked again. A variant that still fails is dropped; say why in one line.
8. **Validate findings.** Pass the remaining findings from both checks through the `challenger` agent. Only confirmed findings reach the message.
9. **Compare.** If two or more variants are ready, compare them in pairs against the success criteria and the playbook. Do each pair twice with the order swapped; if the winner flips, call it a tie. The pick is the variant that wins most; break ties by smaller risk, then smaller change.
10. **Ask.** Send the message (`pick.md`). Write the full detail to `.foreigners-pov/cycles/<date>-<loop>.md`: what was sensed, why this problem, each brief, each builder, evaluator and accessibility result, the comparison, the tools used, and the estimated cost.
11. **Record.** Update the loop's last runs and baton, `spend.md`, and the toolbox results. Add this cycle's lessons to `.foreigners-pov/lessons/pending.md`: the decision and who shaped it, what the builders did that scored high or low and why, each fixed finding as problem, cause and fix, which agent or skill did which job well or badly and with what brief, and which handoffs unblocked work (see `learn.md`, section 7). Write the run report; with `Share: auto`, share it now.
