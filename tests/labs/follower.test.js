// Run from the repository root:  node --test tests/labs/*.test.js
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json");
const follower = require("../../assets/js/lab/models/follower.js");
const signal = require("../../assets/js/lab/models/signal.js");

function near(got, want, rel, abs, what) {
  assert.ok(Math.abs(got - want) <= Math.max(rel * Math.abs(want), abs), `${what}: got ${got}, reference ${want}`);
}
const name = (s) => `iq ${(1000 * s.iq).toFixed(0)} mA, RE ${s.re}, load ${s.load}`;

test("one device agrees with the Python model", () => {
  for (const d of ref.follower.device) near(follower.device(d.w, d.re), d.i, 1e-8, 1e-30, `w ${d.w} re ${d.re}`);
});

for (const s of ref.follower.stage) {
  const stage = follower.create({ vbias: s.vbias, re: s.re, load: s.load, rail: ref.rail });
  test(`${name(s)}: bias, output and device currents`, () => {
    if (s.iq > 0) near(stage.iq, s.iq, 1e-7, 0, "iq");
    near(follower.biasFor(s.iq, s.re), s.vbias, 1e-9, 1e-12, "bias");
    for (const p of s.points) {
      const g = stage.solve(p.vin);
      near(g.out, p.out, 1e-5, 2e-6, `out at ${p.vin}`);
      near(g.iN, p.iN, 1e-3, 1e-6, `iN at ${p.vin}`);
      near(g.iP, p.iP, 1e-3, 1e-6, `iP at ${p.vin}`);
    }
  });
  test(`${name(s)}: power, heat and distortion of sine waves`, () => {
    for (const w of s.sines) {
      const c = signal.cycle(stage, { peak: w.peak, load: s.load, rail: ref.rail });
      near(c.power, w.power, 1e-4, 1e-7, `power at ${w.peak} V`);
      near(c.heat, w.heat, 1e-4, 1e-6, `heat at ${w.peak} V`);
      if (w.thd === null || w.power < 1e-8) continue;      // no useful output to compare
      near(c.thd, w.thd, 5e-3, 2e-4, `THD at ${w.peak} V`);
    }
  });
}

test("physical checks that need no reference", () => {
  for (const vbias of [0, 1.0, 1.26, 1.5]) {
    const stage = follower.create({ vbias, re: 0.22, load: 8, rail: 45 });
    for (const v of [0, 0.01, 0.6, 3, 40]) {
      const a = stage.solve(v), b = stage.solve(-v);
      near(a.out, 8 * (a.iN - a.iP), 1e-9, 1e-12, "Kirchhoff's current law at the output");
      near(a.out, -b.out, 1e-9, 1e-10, "symmetry");
      assert.ok(a.out <= v + 1e-12, "a follower has no voltage gain");
      // The voltage loop: input + half bias = junction + emitter resistor + output
      if (a.iN > 1e-15) near(v + vbias / 2 - a.out, follower.VT * Math.log(a.iN / follower.device(0, 0)) + 0.22 * a.iN, 1e-7, 1e-8, "voltage loop");
    }
  }
});

test("the table in the Class AB chapter", () => {
  const want = [[0.010, [0.72, 0.99, 0.68, 0.35, 0.15]], [0.025, [0.08, 0.29, 0.35, 0.23, 0.11]], [0.5, [null, null, 0.005, 0.11, 0.11]]];
  for (const [iq, row] of want) {
    const stage = follower.create({ vbias: follower.biasFor(iq, 0.22), re: 0.22, load: 8, rail: 45 });
    [0.01, 0.1, 1, 10, 100].forEach((w, k) => {
      if (row[k] === null) return;
      near(signal.cycle(stage, { peak: Math.sqrt(16 * w), load: 8, rail: 45 }).thd, row[k], 0, row[k] < 0.01 ? 5.1e-4 : 5.1e-3, `${1000 * iq} mA at ${w} W`);
    });
  }
});
