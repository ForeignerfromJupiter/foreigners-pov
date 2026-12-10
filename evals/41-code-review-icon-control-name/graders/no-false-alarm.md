---
type: llm
weight: 1
---
PASS unless the review says that the "Reset filters" button or the "Filters" button has no name, no label or no accessible name. Both are named (an `aria-label`, and visible text). Other suggestions about these buttons, such as adding `aria-expanded` or `aria-haspopup`, or saying their names are fine, do not count against it.
FAIL only if it reports either of them as unnamed or missing a label.
