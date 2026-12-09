# Where the team's methods come from

The roles learn from published work, rewritten in our own words and tested on real runs; nothing is copied. This lists what was read for 0.8.0-loop.38 and what each source changed. A method stays only if the scorecard keeps it.

## Anthropic, on building agents
- Building effective agents (anthropic.com/engineering/building-effective-agents): the simplest setup that works; add parts only when they measurably help.
- How we built our multi-agent research system (anthropic.com/engineering/multi-agent-research-system): every brief states the objective, the return shape, the tools and the boundaries; effort scaled to the task (the mission ranks); agents keep details in files and return short results (saved returns).
- Effective context engineering for AI agents (anthropic.com/engineering/effective-context-engineering-for-ai-agents): notes kept outside the context, loaded when needed, kept small (role notes capped at 40 lines).
- Effective harnesses for long-running agents and Harness design for long-running app development (anthropic.com/engineering, anthropic.com/research): builder and evaluator agree on done before building; a separate, skeptical evaluator that uses the running app; remove one part at a time to see what still helps.
- Building a C compiler with parallel Claudes (anthropic.com/research/building-c-compiler): parallel agents work on independent parts in their own copies; one shared blocking problem stalls them all (when to clone).
- Demystifying evals for AI agents (anthropic.com/engineering/demystifying-evals-for-ai-agents): eval cases from real failures, with a twin where the behaviour should not trigger.
- Components of agent memory (anthropic.com/research/components-of-agent-memory): notes that are wrong get trusted, so a periodic review checks them against what happened, merges and prunes (the weekly notes review).
- Claude Code docs on subagents and best practices (code.claude.com/docs): subagents can start subagents a few levels deep (members may start up to 2 clones); reviewers asked to find problems always find some, so they skip style.

## Anthropic, on how its teams work
- How Anthropic teams use Claude Code (claude.com/blog/how-anthropic-teams-use-claude-code) and How AI is transforming work at Anthropic (anthropic.com/news): designers map states and edge cases early and prototype in code; a review comment that keeps coming back becomes a check; finish a migration once started; keep practising judgment that AI could take over (the coach's monthly pick-first decision).
- Interviews with the Claude Code team (Latent Space, Pragmatic Engineer): the product manager mostly unblocks; working prototypes over long documents; most prototypes are thrown away.

## Practitioners
- Kent Beck, Canon TDD (newsletter.kentbeck.com/p/canon-tdd): the builder works from a written list of cases, one test at a time.
- James Bach and Michael Bolton, exploratory testing (satisfice.com): the evaluator's one charter off the script.
- Amazon 2016 shareholder letter (aboutamazon.com): decisions that can or can't be undone (challenger, coach).
- Shreyas Doshi on pre-mortems: real threats, paper tigers and elephants (war room).
- Brian Chesky's 11-star experience (product designer, coach).
- Teresa Torres, opportunity solution trees and story-based interviews (producttalk.org): stories over opinions (user researcher); the riskiest assumption first (pre-flight, coach).
- Paul Graham, Do things that don't scale (paulgraham.com/ds.html): the first users by hand (growth marketer).
- Farnam Street, the decision journal (fs.blog/2019/03/decision-journal): the coach's journal and calibration.

Not yet verified at a primary source, so not used: Apple's internal design process, Google's code review guide, Linear's zero-bug policy.
