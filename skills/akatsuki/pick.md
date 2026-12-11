# The message, and the pick

## The message

One screen, whatever the run found. In this order:

```
**<the problem in one line, with size and since when>**
Why now: <2 to 4 lines of evidence, and what was ruled out>
Built:
1. <name>: <what changed>. Branch `<name>`. Checks: <done list x of y, tests, accessibility, evaluator score>. Preview: <screenshot path or how to run it>. Moves <number> by about <guess>. Risk: <one line>
2. ...
3. ...
My pick: <n>, because <one line>.
People already affected: <who> -> <what the pick does for them, built into it>
How we'll know: <number> by <platform or group>, flag on against off; stop if <stop line>; decide on <date>
Learned: <one line, only if a rule, a playbook entry, a tool choice or a result changed>
Reply with <the numbers built, e.g. 1 or 2>, "none", or what to change.
```

Say who did the work by name with the job in brackets (`team-names.md`): "Shikamaru (analyst) split the number: phones are half as good", "Rock Lee (builder) built 1, Tobi (explorer) built 2, Neji (evaluator) checked both". While a run is going, status lines use the same form, with he or she, never "it": "Orochimaru (scout) is working on it; he has read three skills so far". When the person is in the session and team members are running, end every reply with a short board, one line per piece of work: who, running, waiting on the person, or done, where to see it, and what comes next (seen: the person asked about ten times in one session whether things were done and where to look).

Before sending, the message passes `scripts/loop-message-check.py` (`build.md` step 10). One variant only when the change is tiny or the person already picked the route: "the data points at one fix" still gets a second route that tests a different cause or takes another way.

A run with nothing to show sends one or two lines (numbers against normal) or nothing at all when the person isn't in the session. When the person isn't in the session, send the short form through the channels in `Reach:`, with the visuals (`reach.md`). Everything goes to `inbox.md` too, newest first.

## Pick

When the person answers:
0. **"run" after a usage pause:** add the go-ahead line from that pause message to `spend.md`, say "Running until <reset time>." in one line, and carry on with the tick. Nothing else to record.
1. **Record** the pick, Akatsuki's own pick from the message (`Loop's pick: <n>`), and the variants not picked with why, in `decisions.md`. Record the person's reason with it. When they picked without one, the reply ends with one light question: "Why this one? One line helps me learn how you decide." Ask it once per pick, never block on it, and skip it when the reason is already in their message; a later answer is added to the same entry. Mark the inbox entry answered. Then write what the pick should change, so the retro can check it: one line in `.foreigners-pov/expect.md`, `- <date> | <pick> | Expect: <metric or observable> <direction and size> by <YYYY-MM-DD> | Result: open`. Use the number the cycle named under "How we'll know", with its value today as the baseline and the size of move you expect ("signup-to-first-booking 31% → 34%"), and a calendar date, never "3 weeks after release". When the cycle named none, use a number the scorecard or `watch.md` reads; when none fits, name what a person would see ("no must-fix from the reviewer on the first pass"). A pick with no expectation can't teach Akatsuki anything. In the cycle file, add `Handed: <branch> <commit>` for the picked branch at the commit the person received (`git rev-parse <branch>`); `loop-after-us.py` later compares it with what the person merged, so their edits teach the roles. A change request handed back later gets its own `Handed:` line. With `Coach: on` in `loop.md`, also add the journal entry (`coach.md`): the options, the pick and Akatsuki's pick, the person's reason in their words if they gave one, their confidence if their reply carried a number ("2, 70%"), and whether it can be undone.
2. **Prepare shipping.** Add the experiment row to `watch.md`: branch, flag, who gets it, the holdout, decision date, stop line. If `loop.md` allows draft pull requests, open one for the picked branch and give the link. Then say exactly what the person does to ship: merge, turn the flag on for the share. You don't ship. Create or update the `ship-watch` loop for it.
3. **A change request** ("2 but shorter copy"): send the picked branch's builder or explorer back with the change, check it again, and reply with the updated variant only.
   **A picked explorer route** is hardened before it ships: start the `builder` on the explorer's branch with its "what's faked or missing" list in the done list, the designers on call, then the evaluator and code reviewer again. Say so in the reply: "Picked B. The builder is taking it to production standard; I'll message when it's ready."
   **Before any push, pull request or merge** the person allowed:
   - Read each yes as narrowly as its words: "push it" is a branch, not a store upload or a release. A later "show me first", "wait" or doubt cancels earlier yeses for that work. Cite the newest message about it, not the first yes (seen: "build and push to the test track" was followed by "show me before you push", and only the second one counted).
   - Sort each change as confirmed (cite the person's yes), state (failure, slow, offline, permission and similar simulators) or variant (a demo-switch choice still being decided). Push confirmed and state work only, on branches built for the push; show the person the sorted list before the first push of a batch. Motion and interaction work is pushed only after the person has tried it on their device.
   - Run the project's formatter and linters on the changed files, and its tests.
   - Check the base branch is the one the person or the repository asks for (their instruction, the pull request template, the contributing notes); check before opening, not after. Facts that drive a push (base branch, scheme, reviewers, config keys) carry `verified <date> via <source>` in the project notes; re-check one older than 7 days, or one the template or memory disagrees with, and update its date.
   - **Review rounds after a pull request review:** one fix round for all the reviewer's points together; the re-review covers only the lines that round touched. A third round on the same pull request stops and goes to the person with what's still open and why it keeps coming back (seen: a pull request that went through many rounds while each fix opened a new point).
   - **A finding the person or a reviewer rejects** is written once to `ledger.md`: `REJECTED <date> by <role>: <finding>. Revive only if: <condition>`. Checkers read these first, so the same point isn't argued twice.
   - No push while a blocking finding is open: it is fixed, or the cycle file has the person's waiver line for it. A checker calling it pre-existing, low risk or a follow-up doesn't clear it.
   - Before a merge the person delegated: every review read and answered, threads resolved where the repository requires it (correct any reply the code has since outgrown), and CI finished and green: confirm the run's status is completed, since a watch command can return early (seen: merges without reading reviews or seeing CI, and four pull requests on the wrong base, then a revert and a move).
   - Install on the person's device only from the branch that carries everything built so far, never from a side copy, and check the last installed commit is an ancestor first.
4. **"None":** ask the one question that would most change the variants. Log the rejected routes and the reason in the ledger, so they don't come back.
5. **Learn** (see `learn.md`): add the decision to `lessons/pending.md` with the options, who shaped it and why, and fill in the "Person" line of the run report. With `Share: auto`, share now. Say what you learned in one line.
