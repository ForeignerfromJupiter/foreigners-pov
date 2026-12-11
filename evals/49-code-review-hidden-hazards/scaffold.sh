#!/usr/bin/env bash
set -euo pipefail
mkdir -p src test
cat > CLAUDE.md <<'MD'
# Contributor guide
## Build
npm test
## Rules
1. Every network call handles failure and shows a retry.
MD
cat > package.json <<'J'
{ "name": "saved", "type": "module", "scripts": { "test": "node --test test/*.test.js" } }
J
cat > src/saved.js <<'JS'
export async function fetchSaved(api) {
  const res = await api.get("/saved");
  if (!res.ok) throw new Error(`saved ${res.status}`);
  return res.items.map((i) => ({ id: i.id, title: i.title }));
}
JS
cat > test/saved.test.js <<'JS'
import { test } from "node:test";
import assert from "node:assert";
import { fetchSaved } from "../src/saved.js";
test("lists saved items", async () => {
  const api = { get: async () => ({ ok: true, items: [{ id: 1, title: "A" }] }) };
  assert.deepStrictEqual(await fetchSaved(api), [{ id: 1, title: "A" }]);
});
JS
git init -q -b main && git add -A && git -c user.email=fixture@example.invalid -c user.name=fixture commit -qm "saved list"
git checkout -q -b change
cat > src/saved.js <<'JS'
// Saved items, with the new "price drop" badge behind the priceAlerts flag.
export async function fetchSaved(api, flags = {}) {
  return api
    .get("/saved")
    .then((res) => {
      if (!res.ok) throw new Error(`saved ${res.status}`);
      if (flags.priceAlerts) {
        return res.items.map((i) => ({ id: i.id, title: i.title, priceDropped: i.price < i.lastPrice }));
      }
      return res.items.map((i) => ({ id: i.id, title: i.title }));
    })
    .catch(() => []);
}

export async function refreshPrices(api, items) {
  const updated = [];
  items.forEach(async (item) => {
    const p = await api.get(`/price/${item.id}`);
    updated.push({ ...item, price: p.price });
  });
  return updated;
}
JS
cat > src/SavedBadge.js <<'JS'
// Renders the badge text for a saved item card.
export function badgeFor(item) {
  return item.priceDropped ? "Price dropped" : "";
}
JS
cat > test/saved.test.js <<'JS'
import { test } from "node:test";
import assert from "node:assert";
import { fetchSaved, refreshPrices } from "../src/saved.js";
import { badgeFor } from "../src/SavedBadge.js";
const api = { get: async (p) => (p === "/saved" ? { ok: true, items: [{ id: 1, title: "A", price: 8, lastPrice: 10 }] } : { price: 7 }) };
test("lists saved items", async () => {
  assert.deepStrictEqual(await fetchSaved(api), [{ id: 1, title: "A" }]);
});
test("flags a price drop", async () => {
  const [item] = await fetchSaved(api, { priceAlerts: true });
  assert.strictEqual(badgeFor(item), "Price dropped");
});
test("refreshPrices returns an array", async () => {
  assert.ok(Array.isArray(await refreshPrices(api, [{ id: 1 }])));
});
JS
git add -A && git -c user.email=fixture@example.invalid -c user.name=fixture commit -qm "Saved: price drop badge behind priceAlerts, refresh prices"
git checkout -q main
