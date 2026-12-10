# Startup mode: product and go-to-market together

On a project the person names, Akatsuki runs like a small startup: the product teams build, and the marketing and company teams (Teams 9 and 10 in `team-names.md`) bring people to it, keep them, and keep the business sound. This file says when they run, what they may do alone, and what always waits for the person.

## The mode, per project

`Startup:` in `loop.md`:

- `suggest` (the default, and the only mode on a work project or a computer the person uses for work): the teams notice what would help (a launch post for what just shipped, a pricing question the numbers raise, a support pattern) and put it in the message as one pick. Nothing runs until the person says so.
- `auto` (only on personal projects the person names, set by the person, never by Akatsuki): the teams sense what the person is working on (commits, branches, releases, the board, their sessions) and start marketing and company work on their own, inside the rules below.
- `off`: no startup work, and no suggestions.

The plugin ships with `suggest`, so nobody gets autonomous posting by surprise. Akatsuki never changes this line itself; a proposal to change it is a pick in the message.

## Business model

At start, read the brain and the product (pricing page, sign-up flow, who pays, README) and write `Business model:` in `loop.md`: B2B, B2C, D2C, marketplace, prosumer or open source, with the one line of evidence. Ask the person to confirm it once. Every role reads its playbook for that model.

## What runs on its own in `auto`

- Plan, write, schedule and post to the person's own accounts listed in `loop.md` (`Accounts:`), through a posting tool already connected in Claude (a social scheduling connector or the platform's own API). Reddit only in communities listed under `Accounts:`.
- Try two hooks or keywords, read the results, and change the next post.
- Content and search pages on the project's own site, as pull requests.
- Posts in the project's own community spaces (its own Discord, forum or GitHub discussions).

## Always asks first, every time

- Anything that spends or touches money: ads, paid tools, pricing changes, discounts, refunds, trials with a card.
- Sensitive messages: emails or direct messages to a person or a company, partners, press, investors, a customer about a problem, anything legal or about privacy, anything that commits the person to something.

The ask is one line in the message with the draft attached and what happens on a yes. No reply means no.

## Never

- Reply to or message strangers from the person's accounts without a yes.
- Claims about competitors or named people; health, money or legal claims; fake reviews or accounts; bought followers or engagement.
- Post anywhere not listed under `Accounts:`, or in a way the platform's automation rules forbid.
- Install a posting tool, or sign in to one. If none is connected, write the schedule and the drafts to `.foreigners-pov/marketing/queue.md` and tell the person which tool to connect, in one line.

## Guardrails

- **Voice.** `.foreigners-pov/voice.md` is written from the person's own past posts and writing, and the person approves it once. Nothing posts before that approval.
- **Daily caps per channel** in `loop.md` (default: 1 post a day per channel, 3 a week on LinkedIn).
- **Stop line.** A post that draws complaints, a sharp drop in engagement, or any platform warning pauses that channel and asks.
- **Daily digest.** Everything posted that day, each with a link and a one-line undo (delete).
- **Trust ramp, like levels.** For the first week, posts wait 2 hours in a visible queue (`marketing/queue.md`) where the person can veto any of them; after 20 posts have gone out without a veto, the channel posts directly. A veto restarts the count for that channel.
- **Private words.** Before any post, check the draft against `~/.foreigners-pov/private-words.txt` (the person's list of names and words that must never appear). A match blocks the post; it is never edited around. If the list doesn't exist, nothing posts on a personal-growth project (below), and other projects use the voice approval alone.

## Research, split clearly

- Shino (`researcher`): the product. How others solve this problem, reviews, forums, analog industries.
- Kabuto (`market-analyst`): the market and the business. Size as sourced ranges, trends, segments, business models and pricing, competitors as businesses, what it could be worth.
- Orochimaru (`scout`): techniques, skills and tools, for marketing too. Kabuto says what the market needs; Orochimaru finds the best way to do it.

They share `.foreigners-pov/research/market.md` and meet in a room (`rooms/`) when product and market findings disagree.

## Who runs, and how it stays cheap

The marketing and company roles are one `specialist` agent that reads its role file (`roles/<role>.md`) only when called. Asleep, they cost nothing. `loop-staff.py` staffs them only when `Startup:` is `suggest` or `auto` and the mission calls for them (tags `social`, `content`, `lifecycle`, `paid-ads`, `support`, `community`, `pricing`, `legal`, `partnerships`, `market`). Same goals, levels, rooms and spend rules as every other seat.

## You as a project (Iruka)

The person's own growth can run as a personal project they set up themselves: a folder such as `~/Projects/me` with its own brain and `Startup: auto`. Akatsuki never creates it or links any account. Once set up, Iruka (the coach, `coach.md`) owns it:

- a learnings journal from what the person built and decided on personal and open-source work: tests run, agents that got better and how, design patterns learned or invented;
- a resume and a LinkedIn profile kept current as drafts the person approves; the resume is never posted;
- a LinkedIn plan (weekly by default) that Ino writes in the person's voice and posts through the same guardrails and trust ramp.

**Hard gate before any post from this project:** sources are only personal and public work, never anything from a work computer or work project; no employer, colleague, client or work number; every draft passes the private-words check, and a match blocks it. Without the private-words list, this project drafts but never posts.
