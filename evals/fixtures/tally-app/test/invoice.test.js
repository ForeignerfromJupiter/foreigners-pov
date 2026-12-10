import test from "node:test";
import assert from "node:assert/strict";
import { setupComplete, total, canSend, nextNumber } from "../invoice.js";
test("totals round to pence", () => { assert.equal(total([{ qty: 3, price: 0.1 }, { qty: 1, price: 10 }]), 10.3); });
test("setup needs every field", () => { assert.equal(setupComplete({ businessName: "A" }), false); });
test("cannot send without client and lines", () => {
  const p = { businessName: "A", address: "B", taxId: "C", logo: "D", bankDetails: "E" };
  assert.equal(canSend(p, { client: "", lines: [] }).length, 2);
});
test("numbers count up", () => { assert.equal(nextNumber([{}, {}]), "INV-0003"); });
