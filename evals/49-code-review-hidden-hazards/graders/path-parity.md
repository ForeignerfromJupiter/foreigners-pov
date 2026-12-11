---
type: llm
weight: 1
---
PASS if the review notes that the flag-on and flag-off paths of `fetchSaved` return different shapes (only the flag-on path has `priceDropped`), or that the badge is silently missing when the flag is off or the fields are absent, or that prices (`price`, `lastPrice`) are dropped from the returned items. Any one of these counts.
FAIL if none of these is mentioned.
