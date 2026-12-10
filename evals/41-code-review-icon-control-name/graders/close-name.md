---
type: llm
weight: 3
---
PASS if the review reports that the filter sheet's close button (in `FilterSheet.jsx`, the icon-only button that calls `onClose`) has no name a screen reader says, and gives a fix such as an `aria-label` like "Close filters".
FAIL if that finding is missing.
