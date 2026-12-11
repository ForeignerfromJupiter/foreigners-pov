# Every language

- **A failure turned into "empty".** A catch, a fallback or a default that returns an empty list, zero, nil or a blank string when a call fails. The screen then says "nothing here" when the truth is "couldn't load". Each one needs a reason in a comment, or an error state the person sees.
- **An empty catch, or one that only logs.** The caller carries on as if it worked.
- **Two paths, different shapes.** Flag on and off, mock and real, cached and fresh, first launch and later: list the fields each path returns and check they match. A field added to one path only breaks the other in production.
- **A list kept by hand.** A reset, clear, migrate or export function that names every key one by one drifts when a new key is added. Derive the list, or test that it covers every key.
- **A fake that is kinder than the real thing.** A test double that always returns a value where the real service can return nothing, slowly, or an error. Check the fake against the real service's empty, slow and failing cases.
- **Time.** Local time used for a date that is stored or sent, a day boundary, a time zone, a clock change.
- **Retries without a limit or a pause.** A loop that hammers the server when it is already down.
- **Secrets and personal data in logs.** Tokens, emails, phone numbers, addresses printed for debugging.
