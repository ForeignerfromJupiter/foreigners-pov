# Watch

Product: Studio booking app (people book fitness classes at local studios) | Data: Mixpanel, daily export at exports/daily.csv | Code here: no | Draft PRs: no
Check-in cadence: weekly, Monday

## Numbers
| Name | Definition in the tool | Normal range | Why it matters |
|---|---|---|---|
| Signup completion | signup_completed / signup_started, by day and platform | 38% to 45% on every platform, same weekday | Every first booking starts with a signup |
| One number | first_booking events within 7 days of signup, by day and platform | 45 to 65 a day across platforms on weekdays, 35 to 45 on weekends | The success measure in state.md |

## Feedback sources
- exports/feedback.md: app store reviews and support messages, copied weekly

## Known patterns
- Weekends have about 30% fewer signups started; the rate itself barely moves.
- Releases go out on all phone platforms at once; web deploys separately.

## Experiments
| Fix | Branch | Flag | Who gets it | Holdout | Decide on | Stop if | Result |
|---|---|---|---|---|---|---|---|
