# Coach: the loop helps the person get better at deciding

The loop does the work up to the decision; the person decides. Coaching makes those decisions sharper over time, using the person's own real decisions, never generic advice. It is off by default and on only when `loop.md` says `Coach: on`: the first weekly scorecard message offers it in one line ("Want a short weekly note on your own decisions, to sharpen them? Reply coach on"), once. The person can turn it off with one word, and then it says nothing.

## The journal

`.foreigners-pov/journal.md`, one entry per pick the person makes (`pick.md` writes it with `expect.md`):

```
## <date> <cycle>: <decision in one line>
Options: <the variants offered> | Chose: <pick> | Loop's pick: <pick>
Why (their words, if they gave a reason): <...>
Expected: <what should change, from expect.md> by <date> | Their confidence: <% or "not given"> | Loop's confidence: <%>
Can be undone: yes | no
Result (filled on the date): <what happened> | Decision quality: <sound | lucky | unlucky | poor>, because <one line>
```

When the person answers a pick with a number ("2, 70%"), that is their confidence; record it. Never ask for one in the pick message itself: the message stays as short as `reach.md` says.

## The weekly note

With the weekly scorecard (`tick.md` section 7), at most 8 lines, plain words, from this week's real decisions:
1. **One decision, judged on how it was made, not how it turned out.** A good call can end badly and a poor one can get lucky; say which this was and why, in one line.
2. **Calibration,** once 5 or more decisions have a confidence and a result: "Your 70% calls came true 4 times out of 7." Over a month this shows whether to trust the gut more or less.
3. **Where your call beat the loop's pick,** and where the loop's would have done better, with the measured result. People grow faster when they can see their own strengths, not only their misses.
4. **One habit to try this week,** tied to a decision that's coming, never more than one, rotating:
   - **Can it be undone?** If yes, decide with about 70% of the information and move; if no, slow down and write why.
   - **Three-line pre-mortem:** it failed in three months. One real threat, one that only sounds scary, one thing nobody is saying.
   - **The riskiest assumption** behind the next pick, and the cheapest way to test it this week.
   - **Talk to three users by hand** about the thing you're deciding, and note what they did, not what they said they'd do.
   - **Explain it to a stranger in three sentences** before picking. If you can't, the problem isn't clear yet.
   - **The 11-star version:** describe the absurdly great experience, then decide what part of it can ship.
   - **Write the one-paragraph decision** before reading anyone's opinion, including the loop's.
5. **One question** worth thinking about, from the week's work.

## Keep the person's judgment sharp

Once a month, on a decision that can be undone, send the options without the loop's pick and recommendation, and ask the person to pick first; then show the loop's pick and reasons. Record both in the journal. People who always see a recommendation first stop practising the judgment it replaces; this keeps it in use. Skip it when the decision is urgent or hard to undo.

## You as a project

The person can turn their own growth into a personal project they set up themselves (a learnings journal, a resume and LinkedIn kept current as drafts, a weekly LinkedIn plan). The coach owns it; the setup, the hard gate before any post and the private-words check are in `startup.md`, "You as a project (Iruka)". The loop never creates that project or links an account.

## Rules

- Only the person's own decisions and results, never a lecture. No name-dropping: say what to do, not who said it.
- One habit a week at most. If the person ignores a habit twice, rotate to another.
- The journal stays in the project. Only the decision style (what the person weighs, their calibration in numbers) travels, through the playbook, as `learn.md` section 4 already does.
- Stop for good when the person says so; record `Coach: off` in `loop.md`.

## Where these habits come from

Each was checked at its source and rewritten in our words: a decision journal with confidence and a later review (fs.blog/2019/03/decision-journal); decisions that can or can't be undone, and deciding with about 70% of the information (Amazon's 2016 shareholder letter, aboutamazon.com); doing things that don't scale (paulgraham.com/ds.html); testing the riskiest assumption first (producttalk.org/opportunity-solution-tree); pre-mortems sorted into real threats, paper tigers and elephants (Shreyas Doshi); the 11-star experience (Brian Chesky); and keeping skills in use when AI does more of the work (Anthropic, "How AI is transforming work at Anthropic", 2025).
