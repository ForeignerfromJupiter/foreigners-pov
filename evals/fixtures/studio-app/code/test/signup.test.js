import { test } from "node:test";
import assert from "node:assert/strict";
import { validateSignup } from "../src/signup.js";

test("accepts a complete signup", () => {
  const r = validateSignup({ name: "Sam", email: "sam@example.com", phone: "+44 7700 900123", code: "123456" });
  assert.equal(r.ok, true);
});

test("rejects a bad email", () => {
  const r = validateSignup({ name: "Sam", email: "nope", phone: "+44 7700 900123", code: "123456" });
  assert.equal(r.ok, false);
  assert.ok(r.errors.email);
});
