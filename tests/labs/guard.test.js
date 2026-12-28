// load.js and guard.js against tools/loudspeaker-load and tools/protection, and against the chapters.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json").guarding;
const guard = require("../../assets/js/lab/models/guard.js");
const { loudspeaker } = require("../../assets/js/lab/models/load.js");
const near = (a, b, what, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${what}: ${a} and ${b}`);

test("the loudspeaker's impedance and angle", () => { for (const [f, z, p] of ref.speaker) { const s = loudspeaker(f); near(s.ohms, z, `${f} Hz ohms`); near(s.phase, p, `${f} Hz angle`); } });
test("limiter lines", () => { for (const [kind, rows] of Object.entries(ref.limits)) for (const [v, i] of rows) near(guard.limiter(kind, 2)(v), i, `${kind} at ${v} V`); });
test("safe area at a 60 C case", () => { for (const [v, dc, ms] of ref.safe) { near(guard.safe(guard.STEADY, v, 60), dc, `steady ${v} V`); near(guard.safe(guard.BRIEF, v, 60), ms, `100 ms ${v} V`); } });

test("whole cycles, with and without each limiter", () => {
  for (const c of ref.cycles) {
    const o = guard.drive(c.ohms, c.deg, c.peak, guard.limiter(c.kind, 2), c.rail), s = guard.summary(o, c.rail), name = `${c.kind} ${c.ohms} ohm ${c.deg} deg`;
    [s.average, s.peak, s.power, s.limiting].forEach((v, k) => near(v, c.summary[k], `${name}, summary ${k}`));
    c.rows.forEach((r, k) => [o.v, o.i, o.q].forEach((y, m) => near(y[60 * k], r[m], `${name}, point ${60 * k}, column ${m}`)));
  }
});

test("heat in Understanding the Load, with no limiter", () => {
  for (const [z, d, avg, peak] of [[8, 0, 43.2, 63.3], [8, 45, 72.5, 159.5], [8, 60, 93.2, 199.2], [4, 45, 145.1, 318.9]]) {
    const s = guard.summary(guard.drive(z, d, 40, guard.limiter("none"), 45), 45);
    near(s.average, avg, "average", 0.005); near(s.peak, peak, "peak", 0.005);
  }
});

test("the Marantz table in Protection Circuits", () => { for (const [v, i] of [[34.6, 10], [20, 8], [0, 5], [-20, 2.8], [-34.6, 1.1]]) near(guard.marantz(v), i, `${v} V`, 0.03); });

test("energy balances: supply power is heat plus load power, unless a catch diode conducts", () => {
  for (const [kind, z, d] of [["none", 5, 40], ["fixed", 4, 0], ["fixed", 4, -45]]) {
    const o = guard.drive(z, d, 40, guard.limiter(kind, 2), 45), s = guard.summary(o, 45), n = o.v.length;
    assert.ok(o.v.every((v) => Math.abs(v) <= 45.7));
    let supply = 0; for (let k = 0; k < n; k++) supply += 45 * Math.abs(o.q[k]) / n;
    near(s.average + s.power, supply, `${kind} ${z} ohm ${d} deg`, 1e-9);
  }
});

test("the answers do not depend on the size of the time step", () => {
  for (const [kind, rail, z, d] of [["slope", 45, 4, 45], ["slope", 45, 4, -45], ["marantz", 47, 4, 45], ["fixed", 45, 4, 60]]) {
    const [a, b] = [1440, 4320].map((n) => guard.summary(guard.drive(z, d, 40, guard.limiter(kind, 2), rail, n), rail));
    near(a.average, b.average, `${kind} ${z}/${d} average`, 0.02); near(a.peak, b.peak, `${kind} ${z}/${d} peak`, 0.02);
    assert.ok(Math.abs(a.limiting - b.limiting) < 0.005, `${kind} ${z}/${d} limiting ${a.limiting} and ${b.limiting}`);
  }
});
