// rails.js against tools/architectures/architecture_model.py, and against the Class G and H chapter.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json").rails;
const R = require("../../assets/js/lab/models/rails.js");
const BASE = { kind: "two", low: 22.5, high: 45, margin: 2.5, delay: 0, fault: "none" };
const near = (a, b, what, tol = 1e-7) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${what}: ${a} and ${b}`);
const heatOf = (watts, c, n = 2048) => { const w = R.sine(n).map((v) => v * 4 * Math.sqrt(watts)); return R.summary(R.supply(w, 1e-3, { ...BASE, ...c }), w, 8).heat; };

for (const [k, c] of ref.entries()) {
  test(`rails case ${k + 1}, ${c.wave} at ${c.peak} V, ${c.how.kind}: agrees with the Python model`, () => {
    const w = (c.wave === "music" ? R.musical(2048) : R.sine(2048)).map((v) => v * c.peak), r = R.supply(w, c.period, { ...BASE, ...c.how }), s = R.summary(r, w, 8);
    [s.power, s.heat, s.ratio].forEach((v, j) => near(v, c.summary[j], `summary ${j}`));
    c.rows.forEach((row, j) => [r.out, r.up, r.down].forEach((y, m) => near(y[64 * j], row[m], `point ${64 * j}, column ${m}`)));
  });
}

test("the two tables in Class G and H", () => {
  for (const [w, b, g, h] of [[1, 13, 6, 2], [10, 35, 13, 5], [25, 47, 11, 8], [50, 51, 37, 11], [100, 43, 34, 16]]) {
    [[b, { kind: "one" }], [g, {}], [h, { kind: "tracking", low: 10, margin: 5 }]].forEach(([want, c]) => assert.ok(Math.abs(heatOf(w, c) - want) <= 0.52, `${w} W: ${heatOf(w, c)} and ${want}`));
  }
  for (const [w, one, two] of [[1, 23, 12], [10, 65, 30], [50, 117, 40], [80, 131, 34], [100, 136, 72], [200, 133, 97]]) {
    assert.ok(Math.abs(heatOf(w, { kind: "one", high: 74 }) - one) <= 0.52 && Math.abs(heatOf(w, { low: 40, high: 74, margin: 3.5 }) - two) <= 0.52, `Carver ${w} W`);
  }
});

test("the answers do not depend on the number of points", () => {
  for (const c of [{}, { delay: 2e-6 }, { kind: "tracking", low: 10, margin: 5, delay: 3e-6 }]) {
    const [a, b] = [2048, 16384].map((n) => { const w = R.sine(n).map((v) => 40 * v); return R.summary(R.supply(w, 5e-5, { ...BASE, ...c }), w, 8); });
    near(a.heat, b.heat, "heat", 0.01); assert.ok(Math.abs(a.ratio - b.ratio) < 0.001, `distortion ${a.ratio} and ${b.ratio}`);
  }
});
