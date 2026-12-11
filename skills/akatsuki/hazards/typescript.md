# TypeScript and JavaScript

- **`forEach` with an async callback.** It does not wait; code after it runs before the work is done, and errors are lost. Use `for...of` with `await`, or `Promise.all`.
- **A promise nobody awaits or catches.** A call to an async function without `await`, `return` or `.catch` fails silently.
- **`.catch(() => [])` or `.catch(() => null)`.** A failure becomes an empty result (see `any.md`).
- **`JSON.parse` without a guard** on anything that came from outside (storage, the network, a URL).
- **Server-only code imported into a client component,** or a secret read from an environment variable in code that ships to the browser.
- **Effects that race.** A `useEffect` that fetches without cancelling or ignoring an older response, so a slow first answer overwrites a newer one.
- **Missing dependencies in an effect,** so it uses a stale value; or a dependency that changes every render, so it loops.
- **Money in floats.** Prices and totals in integer minor units (cents), never `0.1 + 0.2`.
- **`==` and truthiness on values where 0 or "" is valid.** `if (!count)` hides a real zero.
- **Object spread that drops a field** the server needs, or keeps one it must not get.
