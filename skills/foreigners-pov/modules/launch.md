# Launch

**Purpose.** Ship without flying blind. Before release, make sure you can measure it, you won't be rejected, you can switch things off, it works on real devices, and someone is watching.

**Enters when.** The stage is launch: "launching", "release", "submitting to the store", "go live", a release branch or store listing exists.

**Stays quiet when.** It's an internal change behind a flag with no user-facing release.

**Exits when.** Every item below is done, or accepted as a risk in `decisions.md` with a reason.

## Size it first

Match the depth to how far the release reaches and how easily it can be undone. A small change that's easy to reverse (a web change behind a flag, a limited beta) gets a short check: items 1, 3, and 8, in a few lines. A wide release, or one that can't be pulled back, gets the full list. A store build can't be recalled: people keep the old version until they update, so a native release is the hard case by default. "We'd roll back" only counts as a plan if someone has tried it.

## The checklist

Adapt each line to this product; skip what doesn't apply and say why in one line.

1. **You can measure it.**
   - Every success criterion and the one number in `state.md` has an event.
   - Each event is verified firing on every platform (iOS, Android, web) and in bad conditions (slow network, offline, app killed mid-flow).
   - Provider steps log failures, not only success: code sent, delivered, failed, timed out; push sent and delivered; payment started, failed, succeeded.
   - Record the baseline and build the "is it working" view before launch, not after.
2. **You read the rules at the source.** Store review guidelines, API and data licences, attribution and credit lines, privacy disclosures, account deletion, subscription rules, notification permissions. Read the current documents, don't rely on memory. Give reviewers access they can actually use (a demo account if sign-in needs a code).
3. **You can switch things off.**
   - Risky or unfinished features behind a remote flag, off by default.
   - Staged rollout where the platform allows it. Google Play's staged rollout works for any release; Apple's phased release only applies to updates, so it does nothing for a first version.
   - For a native app's first version: remote switches for risky features and a minimum-version check that can ask old builds to update, because you can't take a shipped build back.
   - A rollback plan and a kill switch for each third-party provider.
4. **It works on real devices, not only in tests.** A green test suite is not a correct app. Someone drives the key flows on real phones, on a slow network, with large text and a screen reader on. Run the accessibility check on the built UI.
5. **Day-one operations are staffed.** Who answers support and where; who watches provider status pages; who moderates user content; who can roll back, and how fast.
6. **Parked items due at launch are raised.** Check `state.md` for anything parked "raise at launch" (pricing, harm checks, legal). Rerun the harm check.
7. **Known issues are listed honestly.** What ships unresolved, why, and what users will see. Better than a rushed fix that breaks something else.
8. **Checks are scheduled.**
   - Day 1: is it working (errors, provider delivery, sign-in completion by platform)?
   - Week 1: early signal against each success criterion.
   - A retro date (`retro.md`) about 30 days out.
   - For each check, agree before launch what result means keep going, what means adjust (and who does it), and what means pause or roll back, plus how much data you need before acting. Decided in advance, it can't be argued away later.

## How to report

Plan backwards from the launch date. Keep the reply under about 350 words, and keep it on what decides getting through review and the first week; leave positioning, channels, and growth for later unless asked:
1. **What can move the date.** Anything with lead time that has to start now: store testing windows, developer and payment agreements, tax and banking setup, in-app products that need their own review, sender or SMS registration, review queues, anything waiting on a third party. Check the calendar too: public holidays near the date slow store reviews and support (US Thanksgiving, late December), so read the store's current holiday notice and note who on the team is away. For each: how long it takes and what to do today.
2. **What gets it rejected at review,** specific to this product, each with the fix.
3. **The one question that decides the date,** if there is one (for example the developer account type), with your likely answer and what follows from each answer.
4. **Then one line each for the checks every store release needs:** events firing on every platform, including failure events for providers (codes, push, payments); remote switches and staged rollout; real devices on a slow network with large text and a screen reader; and the day-1 and week-1 checks with who handles support. Anything else only if this product needs it. Mark each line done, not done, waiting, or not checked when you know its state. Never mark something done that you only assumed. Offer the full checklist as a file (for example `docs/launch-checklist.md`) instead of writing it all in the reply.
5. **After it's live,** offer in one line to set up watching: the `watch` skill reads the one number and a guardrail from their analytics and brings back a check-in with fixes when something changes for real.

## What you can do yourself

Read the repo's tracking code and list which events exist and which success criteria have none. Draft reviewer notes, the known-issues list, and the day-1 and week-1 checks. For device and accessibility testing, hand off to an installed simulator, browser, or accessibility skill if there is one; otherwise say what needs a human.

## Writes to the brain

- `state.md`: stage to launch; parked items raised.
- `decisions.md`: accepted risks and flags left off.
- `learnings.md`: the retro date and the day-1 and week-1 checks.

## Example

A native rebuild of a places app shipped as a normal store update. Before release: store and transit-data licence terms were read at the source, which caught a missing data credit line before review did. Turn-by-turn guidance shipped behind a flag, off by default, pending a required risk notice. Two real-device-only bugs couldn't be fixed safely, so they shipped listed as known issues rather than as a worse fix. Someone drove the app on real devices, because tests passing hadn't caught several visible bugs.
