// The sound path. follower.js is checked against Python; this checks that nothing audible is added.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const follower = require("../../assets/js/lab/models/follower.js");
const signal = require("../../assets/js/lab/models/signal.js");
const shaper = require("../../assets/js/lab/models/shaper.js");

const RATE = 48000, N = 48000;                   // one second, so each bin is 1 Hz
const stageFor = (iq) => follower.create({ vbias: follower.biasFor(iq, 0.22), re: 0.22, load: 8, rail: 45 });
const db = (x) => 20 * Math.log10(x);

function run(t, f, peak) {
  const x = new Float64Array(N + 2000), clean = new Float64Array(x.length), amp = new Float64Array(x.length);
  for (let n = 0; n < x.length; n++) x[n] = Math.sin(2 * Math.PI * f * n / RATE);
  const ch = new shaper.Channel();
  for (let n = 0; n < x.length; n += 128) ch.process(x.subarray(n, n + 128), peak, t, clean.subarray(n, n + 128), amp.subarray(n, n + 128));
  return { x, clean: clean.subarray(2000), amp: amp.subarray(2000) };
}
function bin(y, f) {
  let a = 0, b = 0;
  for (let n = 0; n < y.length; n++) { const w = 2 * Math.PI * ((f * n) % RATE) / RATE; a += y[n] * Math.sin(w); b += y[n] * Math.cos(w); }
  return Math.hypot(a, b) * 2 / y.length;
}

test("the table repeats the model", () => {
  for (const iq of [0, 0.01, 0.1175, 0.5]) {
    const s = stageFor(iq), t = shaper.table(s.solve, 44);
    let worst = 0;
    for (let k = -4000; k <= 4000; k++) { const v = 43 * (k / 4000) ** 3; worst = Math.max(worst, Math.abs(shaper.loss(t, v) - (v - s.solve(v).out))); }
    assert.ok(worst < 2e-5, `${1000 * iq} mA: worst error ${worst} V`);
  }
});

test("a perfect stage changes nothing except the time", () => {
  const t = shaper.table((v) => ({ out: v }), 44), r = run(t, 997, 10);
  for (let n = 0; n < N; n += 7) {
    assert.equal(r.amp[n], r.clean[n]);
    assert.ok(Math.abs(r.clean[n] - 10 * r.x[n + 2000 - shaper.DELAY]) < 1e-12, "delay");
  }
});

for (const [iq, peak] of [[0, 4], [0.01, 4], [0.025, 12.6], [0.1175, 4], [0.5, 12.6]]) {
  test(`${1000 * iq} mA at ${peak} V: harmonics are right, and false tones are inaudible`, () => {
    const f = 1777, s = stageFor(iq), r = run(shaper.table(s.solve, 44), f, peak);
    const want = signal.cycle(s, { peak, load: 8, rail: 45, points: 8192 }).harmonics;
    for (let h = 1; h * f < 20000; h++) {
      const got = bin(r.amp, h * f), ref = want[h - 1];
      if (db(ref / want[0]) < -110) continue;
      assert.ok(Math.abs(db(got / ref)) < 0.1, `harmonic ${h}: ${db(got / want[0]).toFixed(2)} dB, model ${db(ref / want[0]).toFixed(2)} dB`);
    }
    // Folded harmonics land at k*48000 - h*f. Look for the largest below 20 kHz.
    let worst = 0, where = 0;
    for (let h = 15; h <= 401; h += 2) {
      const a = Math.abs(((h * f + RATE / 2) % RATE) - RATE / 2);
      if (a > 20000 || h * f < RATE / 2) continue;
      const g = bin(r.amp, a); if (g > worst) { worst = g; where = a; }
    }
    assert.ok(db(worst / want[0]) < -90, `false tone at ${where} Hz: ${db(worst / want[0]).toFixed(1)} dB`);
    console.log(`    largest false tone ${db(worst / want[0]).toFixed(1)} dB`);
  });
}

test("level matching agrees with the distortion of a sine wave", () => {
  const s = stageFor(0.01), t = shaper.table(s.solve, 44), x = new Float64Array(20000);
  for (let n = 0; n < x.length; n++) x[n] = Math.sin(2 * Math.PI * 7 * n / x.length);
  const c = shaper.compare(x, 4, t), ref = signal.cycle(s, { peak: 4, load: 8, rail: 45 });
  assert.ok(Math.abs(c.gain - ref.harmonics[0] / 4) < 1e-5, "gain");
  assert.ok(Math.abs(100 * c.ratio / ref.thd - 1) < 0.01, `ratio ${100 * c.ratio}, THD ${ref.thd}`);
});

test("the spectrum reads a sine wave correctly", () => {
  const n = 4096, y = new Float64Array(n);
  for (let k = 0; k < n; k++) y[k] = 2 * Math.sin(2 * Math.PI * 200 * k / n) + 0.002 * Math.sin(2 * Math.PI * 600 * k / n);
  const s = shaper.spectrum(y, 2);
  assert.ok(Math.abs(s[200]) < 0.01 && Math.abs(s[600] + 60) < 0.05 && s[1200] < -90, `${s[200]} ${s[600]} ${s[1200]}`);
});

test("the loss lines up in time with the signal it is taken from", () => {
  const s = stageFor(0.01), r = run(shaper.table(s.solve, 44), 100, 4);
  let worst = 0;                                 // at 100 Hz almost nothing is filtered away
  for (let n = 0; n < 4800; n++) worst = Math.max(worst, Math.abs(r.amp[n] - s.solve(r.clean[n]).out));
  // One fast sample of error would move a 4 V, 100 Hz wave's loss by about 0.3 mV at the crossing.
  assert.ok(worst < 1e-4, `worst difference ${worst} V`);
});
