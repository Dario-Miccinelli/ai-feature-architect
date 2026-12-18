import test from "node:test";
import assert from "node:assert/strict";
import { label } from "./status.mjs";

test("paid status", () => {
  assert.equal(label({ status: "paid" }), "Paid");
});
