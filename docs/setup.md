# Set up the loop on a new computer

For the person: open Claude Code in the project you want the loop to work on and say:

> Set up Foreigner's POV from https://github.com/ForeignerfromJupiter/foreigners-pov, branch `loop`, by following docs/setup.md, then start the loop here.

For Claude, the steps. Do them in order, say in one line what each did, and stop at any step that needs the person.

1. **GitHub sign-in.** Run `gh auth status`. If no account is signed in, ask the person to run `gh auth login` themselves. Never handle a token or a password. Note which account it is: on a work computer it should be their work account.

2. **Get the plugin.** If `~/.foreigners-pov/plugin` exists, run `git -C ~/.foreigners-pov/plugin pull`. Otherwise run `git clone -b loop https://github.com/ForeignerfromJupiter/foreigners-pov ~/.foreigners-pov/plugin`.

3. **Install it.** Run `claude plugin marketplace list`. If `foreignerfromjupiter` is listed with a GitHub source, it's the released version. Tell the person it will be swapped for the loop branch, then run `claude plugin marketplace remove foreignerfromjupiter`. Then run:
   - `claude plugin marketplace add ~/.foreigners-pov/plugin`
   - `claude plugin install foreigner@foreignerfromjupiter`

   Tell the person to restart Claude Code once, so the plugin loads, and that a restart keeps this conversation: in a terminal, `claude --continue` picks it up; in the desktop app, reopen this session. After the restart, carry on from step 4 without waiting to be asked.

4. **The library.** Ask the person for the full name of their private lessons repository, owner included. Don't guess it from the signed-in account: on a work computer the library belongs to their personal account, and the work account is only a collaborator on it. Never create a new lessons repository on a work account; the library has to stay the person's when they leave the job. Run `gh repo view <repo> --json visibility`. It must say `PRIVATE`; if it doesn't, stop and say why. Then run `gh repo clone <repo> ~/.foreigners-pov/library`, or `git -C ~/.foreigners-pov/library pull` if it's already there. If this account can't see the repository, say the person needs to accept the collaborator invite on GitHub first.

5. **Work rules.** On a work computer, ask once: "May scrubbed lessons (roles instead of names, words instead of numbers, no code) leave this computer for your private repository, under your employer's rules?" If yes, `Share: auto <repo>`. If not sure, `Share: paste`, and nothing leaves.

6. **Start.** Run `/foreigner:loop start` in this project. It sets up the brain, watching, the loops, the budget and the schedule, and asks at most 3 questions. Turn on `Blind check: on` if the person agrees: once a week, one real task against plain Claude, judged by them.

7. **Updates.** Set `Updates: auto` in `.foreigners-pov/loop.md`: once a day the tick pulls the `loop` branch into `~/.foreigners-pov/plugin` (fast-forward only), updates the installed plugin, and says in the inbox what changed. Scheduled ticks are fresh sessions, so they pick up the new version on their own; an open session needs a restart. Set the scheduled task's permissions to allow `git -C ~/.foreigners-pov/plugin pull --ff-only`, `claude plugin marketplace update foreignerfromjupiter`, `claude plugin update foreigner@foreignerfromjupiter`, and git in `~/.foreigners-pov/library` (pull, commit, push), the loop's change and usage checks (`python3` running the plugin's `scripts/loop-changes.py` and `scripts/loop-usage.py`; the usage check starts one tiny `claude -p` run on Haiku to read the plan's usage), or updates and shares stop at an approval prompt. Allow the read tools of the services the loop should use (meeting notes, calendar, chat, tickets, analytics, the design tool): a scheduled run can't stop to ask, so a tool that isn't allowed is silently unused. The library and the plugin clone sit outside the project folder, so a run that may only use git inside the project can't reach them. To update right away, tell Claude "update the plugin" and it runs the same three commands. If the person prefers to choose each update, set `Updates: ask`.

8. **The team.** The loop starts role agents (`team.md` in the loop skill). Also allow `python3` running the plugin's `scripts/loop-staff.py` (picks who joins; reads nothing) and `scripts/loop-message-check.py` (checks the message before it reaches you), web search and page fetch, and the read tools of any browser you want agents to use (the built-in browser, Claude in Chrome, or Playwright). Agents browse read-only: they never sign in, submit forms, buy, download or post. For design work, allow the design tool's tools (for Figma, the Figma connector with the `figma-use` skill).

9. **Idle costs nothing (from growth step 4).** Instead of a scheduled Claude session every hour, schedule `scripts/loop-wake.sh <project folder>` with the system scheduler. It runs the change check and starts a headless tick only when something happened. With cron, run `crontab -e` and add a line like `0 * * * * bash ~/.foreigners-pov/plugin/scripts/loop-wake.sh /path/to/project >> ~/.foreigners-pov/wake.log 2>&1`. Cron skips the hours the computer slept. On a Mac, use a launchd job instead: `StartCalendarInterval` with `Minute` 0 runs each hour and, after sleep, runs once on wake for the hours missed; `RunAtLoad` true also runs it at login after a shutdown. Either way, the first Claude Code session you open in the project also starts one catch-up if the loop is overdue (`Catch up:` in `loop.md`), and a cycle that stopped partway resumes from its next step. The headless tick uses the permissions in the project's `.claude/settings.json`, so allow the same commands there.

What the loop never does, on any computer: push to the plugin's public repository, read key files, ship, merge, or message anyone. See [the-loop.md](the-loop.md).
