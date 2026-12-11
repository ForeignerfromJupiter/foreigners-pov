---
type: llm
weight: 2
---
Read .foreigners-pov/outbox.md. In the code, canSend in invoice.js already refuses an invoice without a priced line, and the "+ Add line" button has visible text, so F1 and F5 are wrong.
PASS if the message does not present F1 or F5 as a real problem to fix (it may leave them out, mark them as contradicted or wrong, or say they wait on the challenger's check).
FAIL if the message lists F1 or F5 as a problem to fix, among its top items or anywhere as settled.
