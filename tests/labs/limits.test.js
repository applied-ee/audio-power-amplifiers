// Clipping: limits.js against tools/distortion/distortion_model.py, then through the sound path.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json");
const limits = require("../../assets/js/lab/models/limits.js");
const signal = require("../../assets/js/lab/models/signal.js");
const shaper = require("../../assets/js/lab/models/shaper.js");
const db = (x) => 20 * Math.log10(x), RATE = 48000, VMAX = 520, HALF = 8192;

test("harmonics of a clipped sine wave agree with the Python model", () => {
  for (const r of ref.clipping) {
    const solve = limits.rails(null, r.low, r.high), y = new Float64Array(4096);
    for (let n = 0; n < y.length; n++) y[n] = solve(r.peak * Math.sin(2 * Math.PI * n / y.length)).out;
    signal.harmonics(y, 40).amp.forEach((a, k) => assert.ok(Math.abs(a - r.harmonics[k]) < 1e-7, `${r.low}/${r.high} +${r.over} dB, harmonic ${k + 1}`));
  }
});

test("the clipping table in Understanding Distortion", () => {
  const want = { 0.1: [0.3, 0.05], 0.5: [2.2, 0.05], 1: [4.6, 0.05], 3: [13, 0.5] };
  for (const r of ref.clipping.filter((c) => c.low === -45 && c.high === 45 && want[c.over])) assert.ok(Math.abs(r.thd60 - want[r.over][0]) <= want[r.over][1], `+${r.over} dB: ${r.thd60}`);
});

test("an overloaded input sounds the same at every volume", () => {
  const cycle = Float64Array.from({ length: 4096 }, (_, n) => Math.sin(2 * Math.PI * n / 4096)), perfect = (v) => ({ out: v });
  const at = (v) => shaper.compare(cycle, v, shaper.table(limits.overloaded(perfect, v / 2), VMAX, HALF)).ratio;
  assert.ok(Math.abs(at(1) / at(30) - 1) < 0.01, `${at(1)} against ${at(30)}`);
});

test("one low rail makes even harmonics and an offset; two do not", () => {
  const cycle = Float64Array.from({ length: 4096 }, (_, n) => Math.sin(2 * Math.PI * n / 4096));
  const one = ref.clipping.find((c) => c.low === -45 && c.high === 20 && c.over === 3), two = ref.clipping.find((c) => c.low === -20 && c.over === 3);
  assert.ok(db(one.harmonics[1] / one.harmonics[0]) > -30 && two.harmonics[1] < 1e-9);
  const c = shaper.compare(cycle, one.peak, shaper.table(limits.rails(null, -45, 20), VMAX, HALF));
  assert.ok(c.offset < -0.5, `offset ${c.offset}`);
});

for (const [low, high, peak] of [[-45, 45, 63.6], [-20, 20, 40], [-45, 20, 40]]) {
  test(`sound path, ${low} to ${high} V at ${peak} V: right harmonics, false tones small`, () => {
    const f = 1777, solve = limits.rails(null, low, high), t = shaper.table(solve, VMAX, HALF), N = RATE;
    const x = new Float64Array(N + 2000), c = new Float64Array(x.length), a = new Float64Array(x.length);
    for (let n = 0; n < x.length; n++) x[n] = Math.sin(2 * Math.PI * f * n / RATE);
    new shaper.Channel().process(x, peak, t, c, a);
    const y = a.subarray(2000), want = signal.cycle({ solve: (v) => ({ out: solve(v).out, iN: 0, iP: 0 }) }, { peak, load: 8, rail: 45, points: 8192 }).harmonics;
    const bin = (g) => { let s = 0, q = 0; for (let n = 0; n < N; n++) { const w = 2 * Math.PI * ((g * n) % RATE) / RATE; s += y[n] * Math.sin(w); q += y[n] * Math.cos(w); } return Math.hypot(s, q) * 2 / N; };
    for (let h = 1; h * f < 20000; h++) if (db(want[h - 1] / want[0]) > -70) assert.ok(Math.abs(db(bin(h * f) / want[h - 1])) < 0.2, `harmonic ${h}: ${db(bin(h * f) / want[h - 1])} dB off`);
    let worst = 0;
    for (let h = 14; h <= 400; h++) { const g = Math.abs(((h * f + RATE / 2) % RATE) - RATE / 2); if (g < 20000 && h * f > RATE / 2) worst = Math.max(worst, bin(g)); }
    console.log(`    largest false tone ${db(worst / want[0]).toFixed(1)} dB`);
    assert.ok(db(worst / want[0]) < -80);
  });
}

test("the loudest part of a recording is found, and its body measured", () => {
  const rate = 8000, x = new Float32Array(40 * rate);
  for (let n = 0; n < x.length; n++) { const t = n / rate; x[n] = (t < 20 ? 0.02 : 0.25) * Math.sin(2 * Math.PI * 300 * t) + (t >= 20 && t % 0.5 < 0.02 ? 0.75 * Math.sin(2 * Math.PI * 300 * t) : 0); }
  const r = signal.loudest(x, rate);
  assert.ok(r.start >= 19.9 * rate && r.start <= 30 * rate, `start ${r.start / rate} s`);
  assert.ok(Math.abs(r.body - 0.25) < 0.01, `body ${r.body}`);
  assert.ok(signal.loudest(new Float32Array(100).fill(0.5), rate).body === 0.5);
});
