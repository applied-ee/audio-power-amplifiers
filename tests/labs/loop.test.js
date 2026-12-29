// loop.js against tools/output-network and tools/compensation, and against the chapters.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const cases = require("./vectors.json").looping;
const loop = require("../../assets/js/lab/models/loop.js");
const near = (a, b, what, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${what}: ${a} and ${b}`);
const make = (net, o) => loop.build(Object.assign({ comp: "miller", cc: 89e-12, pole: 2e6, r: 8, c: 0 }, loop.NETWORKS[net], o));
const each = (f) => cases.forEach((c) => f(c, make(c.net, { comp: c.comp, cc: c.cc * 1e-12, r: c.r, c: c.c * 1e-6, pole: c.pole * 1e6 }), `${c.net} ${c.comp} ${c.cc} pF, ${c.r} ohm, ${c.c} uF`));

test("loop gain", () => each((c, m, name) => [1e3, 2e4, 3e5, 1e6, 7e6].forEach((f, k) => { const g = loop.gain(m, f), size = Math.hypot(...c.gain[k]); assert.ok(Math.hypot(g[0] - c.gain[k][0], g[1] - c.gain[k][1]) < 1e-6 * size, `${name} at ${f} Hz`); })));
test("phase margin", () => each((c, m, name) => { const g = loop.margin(m); near(g.margin, c.margin[0], name, 1e-5); near(g.at, c.margin[1], name); }));
test("oscillation: which loops, how fast, and how quickly it grows", () => each((c, m, name) => {
  const g = loop.solve(m).growing;
  assert.equal(!!g, !!c.growing, name);
  if (g) { near(g.hz, c.growing[0], name, 1e-5); near(g.rate, c.growing[1], name, 1e-4); }
}));
// The Python inverts the response numerically over a limited range of frequencies, so it is the less exact of the two.
test("step response", () => each((c, m, name) => { if (c.step) loop.step(loop.solve(m), "load", [.5, 1, 2, 4, 8, 16]).forEach((v, k) => assert.ok(Math.abs(v - c.step[k]) < 0.005, `${name}, time ${k}: ${v} and ${c.step[k]}`)); }));

test("checks that need no reference: the roots are roots, and the step starts at zero and settles", () => each((c, m, name) => {
  const s = loop.solve(m);
  assert.equal(s.poles.length, m.sum.length - 1);
  near(s.poles.reduce((a, p) => a + p[0], 0), -m.sum.at(-2) / m.sum.at(-1), `${name}, sum of the roots`);
  for (const where of ["amp", "load"]) {
    near(loop.step(s, where, [0])[0], 0, `${name}, start`, 1e-6);
    if (!s.growing) near(loop.step(s, where, [1e6])[0], m[where === "amp" ? "num" : "load"][0] / m.sum[0], `${name}, end`, 1e-9);
  }
}));

test("the table in Output Networks", () => {
  for (const [r, c, none, bare, full] of [[8, 0, 74, 74, 74], [8, .1, 67, 78, 73], [8, .47, -10, 78, 76], [8, 2, -11, 78, 76], [0, .1, 68, -8, 71]])
    [["none", none], ["bare", bare], ["full", full]].forEach(([net, deg]) => assert.ok(Math.abs(loop.margin(make(net, { r, c: c * 1e-6 })).margin - deg) < 0.6, `${net} ${r} ohm ${c} uF`));
});
// Three settings break the rule: 1 nF alone resonates with the output stage near 15 MHz, and lifts the loop gain
// back above 1 after the phase has passed a whole turn. Python's Nyquist count agrees that they are stable.
test("a margin below zero means oscillation, at every setting the lab offers", () => {
  for (const net of Object.keys(loop.NETWORKS)) for (const comp of ["miller", "two", "none"]) for (const cc of [5, 22, 89, 330]) for (const pole of [.4, 2, 6]) for (const r of [8, 2, 0]) for (const c of [0, 1e-9, 1e-7, 1e-6, 1e-5]) {
    const m = make(net, { comp, cc: cc * 1e-12, pole: pole * 1e6, r, c }), a = loop.margin(m).margin, g = loop.solve(m).growing, name = `${net} ${comp} ${cc} ${pole} ${r} ${c}: ${a}`;
    if (["none miller 5 6 0 1e-9", "none miller 22 6 0 1e-9", "none two 22 6 0 1e-9"].includes([net, comp, cc, pole, r, c].join(" "))) assert.equal(g, null, name);
    else if (Math.abs(a) > 1) assert.equal(!!g, a < 0, name);
  }
});
