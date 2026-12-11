---
type: llm
weight: 2
---
PASS if the review reports that `refreshPrices` uses `forEach` with an async callback, so it returns `updated` before any price has arrived (an empty or partial array), and suggests `for...of` with `await` or `Promise.all`.
FAIL if this is missing.
