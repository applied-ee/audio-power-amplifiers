// switching.js against tools/class-d/subsystems_model.py, and against the two Class D chapters.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json");
const M = require("../../assets/js/lab/models/switching.js");
const near = (a, b, by, what) => assert.ok(Math.abs(a - b) <= by, `${what || ""} ${a} and ${b}`);
const USUAL = { peak: 20, f0: 1000, fsw: 400e3, dead: 20e-9, load: 8 };
const run = (c) => M.run({ ...USUAL, ...c });
const watts = (p, c) => M.thd(M.harmonics(run({ peak: Math.sqrt(16 * p), ...c }), 1000, 19)) * 100;

for (const [n, c] of ref.switching.entries()) test(`switching case ${n + 1}: edges, currents, rails, and harmonics agree with the Python model`, () => {
  const how = { ...USUAL, ...c.how, peak: c.peak, f0: c.f0 }, r = M.run(how), every = Math.max(1, Math.floor(r.rows.length / 25));
  c.rows.forEach((row, k) => { const q = r.rows[k * every]; [q.rise, q.fall, q.up, q.down].forEach((v, j) => near(v, row[j], 1e-12, `row ${k} time ${j}`)); [q.i, q.v, q.high, q.low].forEach((v, j) => near(v, row[4 + j], 1e-5, `row ${k} value ${j}`)); });
  M.harmonics(r, c.f0, c.harmonics.length).forEach((v, k) => near(v, c.harmonics[k], 1e-5, `harmonic ${k + 1}`));
  near(M.heat(c.peak, how.load, how.fsw), c.heat, 1e-6);
});

test("the exact step does not depend on its length", () => {
  for (const load of [4, 8, 16]) {
    const go = M.mover(load), a = { i: 1, v: -3 }, b = { ...a };
    go(a, 45, 2e-6); for (let k = 0; k < 50; k++) go(b, 45, 4e-8);
    near(a.i, b.i, 1e-10); near(a.v, b.v, 1e-10);
  }
});

test("the dead-time table in Class D Subsystems", () => {
  for (const [ns, row] of [[5, [0, 1.1, 0.4, 0.2]], [10, [0, 2.3, 0.9, 0.4]], [20, [0, 4.8, 1.8, 0.9]], [40, [0, 9.9, 3.7, 1.7]]])
    [1, 3, 10, 100].forEach((p, k) => near(watts(p, { dead: ns * 1e-9 }), row[k], 0.06, `${ns} ns, ${p} W`));
  assert.ok(watts(100, { dead: 0 }) < 0.001);
});

test("without dead time the output is the audio, whatever the clock", () => {
  for (const fsw of [200e3, 400e3, 800e3]) near(M.harmonics(run({ dead: 0, fsw }), 1000, 1)[0], 20, 0.01);
});

test("residue in silence, and the filter's level at 20 kHz, are the chapters' values", () => {
  near(M.residue(run({ peak: 0, extra: 2 })), 0.41, 0.01);
  for (const [load, db] of [[4, -4.1], [8, -0.3], [16, 1.6]]) near(20 * Math.log10(M.gain(20e3, load)), db, 0.08, `${load} ohm`);
});

test("pumping: one rail rises about as the chapter's formula says, and a stiff supply does not move", () => {
  const top = (r) => Math.max(...r.rows.map((q) => q.low)) - 45, m = 2 / Math.PI;
  const want = 45 * m / 8 / (4 * Math.PI * 20) * (2 - m * Math.PI / 2) / 0.01;
  near(top(run({ peak: 45 * m, f0: 20, dead: 0, res: 0.01 })), want, 0.1 * want, "20 Hz");
  assert.equal(top(run({ f0: 100 })), 0);
});

test("chapter heat: 5.3 W at 100 W", () => near(M.heat(40, 8, 400e3), 5.3, 0.05));
