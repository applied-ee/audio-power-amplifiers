// supply.js against tools/power-supply/ and tools/sequencing/, and against the two chapters.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json");
const M = require("../../assets/js/lab/models/supply.js");
const DT = 2e-5, PEAK = Math.PI / 2;
const near = (a, b, by, what) => assert.ok(Math.abs(a - b) <= by, `${what || ""} ${a} and ${b}`);
const same = (a, b, what) => { if (b === null || typeof b === "boolean") assert.equal(a, b, what); else near(a, b, 1e-6 * Math.max(1, Math.abs(b)), what); };
function play(events, seconds, how, each, dt = DT) {
  const q = new M.Sequence(how), left = events.slice();
  for (let n = 0; n < Math.round(seconds / dt); n++) {
    while (left.length && n >= Math.round(left[0][0] / dt)) { const e = left.shift(); q.turn(e[1], e[2]); }
    q.step(dt); if (each) each(q, n);
  }
  return q;
}
const rail = (c) => { const s = M.steady({ tr: M.T160, freq: 1000, ...c }); return { s, ...M.summary(s, c.ohms) }; };

for (const [k, c] of ref.feeding.entries()) test(`supply case ${k + 1}: rails, output, and charging current agree with the Python model`, () => {
  const s = M.steady({ tr: M[c.tr], peak: c.peak, freq: c.freq, ...c.how }), q = M.summary(s, c.how.ohms);
  [q.avg, q.lo, q.ripple, q.pulse, q.duty, q.rms, q.power, q.clipped].forEach((v, j) => same(v, c.summary[j], `summary ${j}`));
  c.rows.forEach((r, n) => [s.want, s.out, s.rail[0], s.rail[1], s.charge[0], s.charge[1]].forEach((a, j) => same(a[250 * n], r[j], `row ${n}, value ${j}`)));
});

for (const [k, c] of ref.starting.entries()) test(`sequence case ${k + 1}: rails, output, and relay agree with the Python model`, () => {
  let row = 0;
  const q = play(c.events, c.seconds, c.how, (q, n) => {
    if (n % 2500 !== 2499) return;
    [(n + 1) * DT, q.v, q.out, q.timer, q.coil, q.closed].forEach((v, j) => same(v, c.rows[row][j], `row ${row}, value ${j}`)); row++;
  });
  assert.equal(row, c.rows.length);
  [q.first, q.second, q.joules, q.heard, q.loose].forEach((v, j) => same(v, c.end[j], `end ${j}`));
});

test("charge in equals charge out, on both rails, clipped or not", () => {
  for (const c of [{ peak: 40 }, { peak: 40, freq: 20 }, { peak: 30, fault: "diode" }, { peak: 40, fault: "old" }]) {
    const { s } = rail({ ...c, seconds: 1.5 }), sum = (a) => a.reduce((x, y) => x + y, 0) / M.SHOWN;
    [0, 1].forEach((j) => near(sum(s.charge[j]), sum(s.load[j]), 2e-3, `rail ${j}`));
  }
});

test("Power Supplies: ripple follows capacitance, and sag does not", () => {
  const small = rail({ peak: 30, cap: 4.7e-3 }), large = rail({ peak: 30, cap: 22e-3, seconds: 1.5 });
  assert.ok(small.ripple > 3 * large.ripple);
  near(small.avg, large.avg, 0.3, "average");
});

test("an open diode halves the ripple frequency, on its own rail only", () => {
  const { s } = rail({ peak: 20, fault: "diode" }), starts = (a) => { let n = 0; for (let k = 0; k < M.SHOWN; k++) if (a[k] > 0 && !(a[(k + M.SHOWN - 1) % M.SHOWN] > 0)) n++; return n; };
  assert.deepEqual(s.charge.map(starts), [3, 6]);                                      // in three mains cycles
});

test("the soft-start tables in Power Sequencing", () => {
  for (const [r, amps] of [[0, 26], [4.7, 15], [10, 10], [22, 6], [47, 3]]) near(play([[0, true, PEAK]], 0.05, { resistor: r, bypass: 1 }).first, amps, 0.5, `${r} ohm`);
  for (const [b, amps] of [[0.05, 9.9], [0.1, 5.4], [0.2, 2.6], [0.5, 1.4]]) near(play([[0, true, PEAK]], b + 0.3, { resistor: 10, bypass: b }).second, amps, 0.06, `${b} s`);
  near(play([[0, true, PEAK]], 0.5, { resistor: 10, bypass: 1 }).joules, 10.2, 0.1, "joules");
});

test("flux: twice the normal peak at a zero crossing, and more with magnetism left", () => {
  near(M.flux(PEAK, 0), 1.4, 1e-9); near(M.flux(0, 0), 2.8, 1e-9); near(M.flux(0, 0.7), 3.5, 1e-9);
});

test("a good sequence keeps everything from the loudspeaker; each poor choice does not", () => {
  const good = play([[0, true, PEAK], [5, false, 0]], 6, { load: 0.5 });
  assert.ok(good.heard < 0.02 && good.loose === 0, `${good.heard}`);
  assert.ok(play([[0, true, PEAK]], 1, { delay: 0.3 }).heard > 0.3);
  assert.ok(play([[0, true, PEAK], [4, false, 0]], 6, { load: 0.5, cue: "own", hold: 1e-3 }).loose > 0.1);
  assert.equal(play([[0, true, PEAK], [4, false, 0]], 6, { load: 0.5, cue: "own" }).loose, 0);
  assert.ok(play([[0, true, PEAK], [4, false, 0]], 6, { load: 0.5, cue: "rails" }).loose > 0.05);
});

test("half the step size gives the same start", () => {
  const a = play([[0, true, PEAK]], 0.5, { resistor: 10, bypass: 0.2 }), b = play([[0, true, PEAK]], 0.5, { resistor: 10, bypass: 0.2 }, null, DT / 2);
  near(a.v, b.v, 0.01); near(a.first, b.first, 0.02); near(a.second, b.second, 0.02);
});
