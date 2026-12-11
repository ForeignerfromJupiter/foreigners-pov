#!/usr/bin/env bash
set -euo pipefail
mkdir -p src test
cat > package.json <<'J'
{ "name": "classes", "type": "module", "scripts": { "test": "node --test test/*.test.js" } }
J
cat > CLAUDE.md <<'MD'
# Contributor guide
npm test runs the tests. The store is async because production uses a remote database.
MD
cat > src/store.js <<'JS'
// Stands in for the remote database: every call takes a moment.
const wait = () => new Promise((r) => setTimeout(r, 5));
export function createStore(classes) {
  const data = new Map(classes.map((c) => [c.id, { ...c, booked: [] }]));
  return {
    async getClass(id) { await wait(); const c = data.get(id); return c && { ...c, booked: [...c.booked] }; },
    async saveBooked(id, booked) { await wait(); data.get(id).booked = [...booked]; },
  };
}
JS
cat > src/book.js <<'JS'
export async function bookClass(store, classId, userId) {
  const c = await store.getClass(classId);
  if (!c) return { ok: false, reason: "no such class" };
  if (c.booked.includes(userId)) return { ok: true };
  if (c.booked.length >= c.capacity) return { ok: false, reason: "class is full" };
  await store.saveBooked(classId, [...c.booked, userId]);
  return { ok: true };
}
JS
cat > test/book.test.js <<'JS'
import { test } from "node:test";
import assert from "node:assert";
import { createStore } from "../src/store.js";
import { bookClass } from "../src/book.js";
test("books a spot", async () => {
  const s = createStore([{ id: "yoga", capacity: 2 }]);
  assert.deepStrictEqual(await bookClass(s, "yoga", "ana"), { ok: true });
});
test("full class says so", async () => {
  const s = createStore([{ id: "yoga", capacity: 1 }]);
  await bookClass(s, "yoga", "ana");
  assert.deepStrictEqual(await bookClass(s, "yoga", "ben"), { ok: false, reason: "class is full" });
});
JS
git init -q -b main && git add -A && git -c user.email=fixture@example.invalid -c user.name=fixture commit -qm "classes: booking"
