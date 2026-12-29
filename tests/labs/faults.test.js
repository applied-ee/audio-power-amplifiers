// faults.js and jobs.js: against ngspice, and against the promises that the lab makes.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./fault_reference.json");
const M = require("../../assets/js/lab/models/faults.js");
const { JOBS } = require("../../assets/js/lab/models/jobs.js");
const label = (f) => (f ? `${f.part} ${f.how}` : "healthy");
const reading = (f, [mode, red, black]) => (mode === "volts" ? M.volts(f, red, black) : M.test(f, red, black));

test("ngspice has solved every job in the list, in order", () => {
  assert.deepEqual(ref.map((r) => label(r.fault)), [null, ...JOBS].map(label));
});

for (const r of ref) test(`${label(r.fault)}: every node agrees with ngspice`, () => {
  const c = M.build(r.fault, true);                     // 10 M from every node to ground, as in the reference
  [...new Set([...c.r, ...c.d].flatMap((x) => x.slice(1, 3)))].filter((n) => n !== "0").forEach((n) => c.r.push(["leak", n, "0", 1e7]));
  const x = M.solve(c); assert.ok(x.ok);
  for (const [n, v] of Object.entries(r.volts)) assert.ok(Math.abs(x[n] - v) < 2e-3, `${n}: ${x[n]} and ${v}`);
  for (const [red, black, v] of r.tests) if (v !== null) { const got = M.test(r.fault, red, black); assert.ok(Math.abs(got - v) < 1e-3, `diode test ${red} ${black}: ${got} and ${v}`); }
});

test("the healthy channel is the design in the book", () => {
  const x = M.run();
  assert.ok(Math.abs(x.eo1 - x.out - 0.026) < 1e-4 && Math.abs(x.out) < 0.01);
  assert.ok(Math.abs(x.vas - x.vlo - 2.1) < 0.05);                                    // spreader
  assert.ok(Math.abs((x.e9 - x.vn) / 200 - 5.3e-3) < 1e-4 && Math.abs((x.e3 - x.vn) / 560 - 2e-3) < 1e-4);
});

// Kirchhoff: the current that arrives from both rails must leave through the parts tied to ground.
test("currents add up, whatever is broken", () => {
  for (const f of [null, ...JOBS]) {
    const x = M.run(f), gone = (n) => f && f.part === n && f.how === "open";
    const rails = (M.RAIL - x.vp) / M.SERIES + (-M.RAIL - x.vn) / M.SERIES;
    let ground = x.a / 22e3 + x.led / 22e3 + x.out / 47e3 + (f && f.part === "C10" ? x.g1 / 0.5 : x.g1 / 1e9);
    if (!gone("Q6")) { const k = M.KINDS.KSA992, be = Math.exp((x.b7 - x.c1) / M.VT), bc = Math.exp(-x.c1 / M.VT); ground += k.is * (be - bc) * (1 + x.c1 / k.va) - k.is / k.br * (bc - 1); }
    assert.ok(Math.abs(rails - ground) < 2e-6, `${label(f)}: ${rails} and ${ground}`);
  }
});

test("each reported symptom fits the voltages", () => {
  for (const j of JOBS) {
    const x = M.run(j), amps = Math.max(M.RAIL - x.vp, M.RAIL + x.vn) / M.SERIES, idle = (x.eo1 - x.out + x.eo2 - x.out) / 2, s = j.symptom;
    assert.equal(/lamp stays bright/.test(s), amps > 1, label(j));
    if (/never clicks/.test(s)) assert.ok(Math.abs(x.out) > 0.6 && amps < 1, label(j));
    if (/clicks as usual|It plays/.test(s)) assert.ok(Math.abs(x.out) < 0.6, label(j));
    if (/rough/.test(s)) assert.ok(idle < 1e-3, label(j));
    if (/hotter/.test(s)) assert.ok(idle > 0.04 && amps < 1, label(j));
    if (/plays well/.test(s)) assert.ok(idle > 0.02, label(j));
  }
});

test("the key reading of each job is far from a healthy one", () => {
  for (const j of JOBS) { const a = reading(j, j.key), b = reading(null, j.key); assert.ok(Math.abs(a - b) > 0.1 + 0.05 * Math.abs(b), `${label(j)}: ${a} and ${b}`); }
});

// Every job against every other single fault. A pair counts as different if some reading differs by 20 mV and 6%.
test("every job can be told from every other single fault with the meter", () => {
  const all = [];
  M.R.forEach((r) => { if (r[0] !== "Rs") all.push({ part: r[0], how: "open" }); });
  M.Q.forEach((q) => all.push({ part: q[0], how: "open" }, { part: q[0], how: "short" }));
  all.push({ part: "D1", how: "open" }, { part: "D1", how: "short" }, { part: "C10", how: "short" });
  const nodes = [...new Set(M.Q.flatMap((q) => q.slice(1, 4)))].filter((n) => n !== "0" && !/^bo/.test(n));
  const pairs = [...nodes.map((n) => [n, "0"]), ...M.R.map((r) => [r[1], r[2]]), ...M.Q.flatMap((q) => [[q[2], q[3]], [q[1], q[3]]])].filter((p) => !/^bo/.test(p[0]) && !/^bo/.test(p[1]));
  const solved = all.map((f) => ({ f, x: M.run(f) })), cold = [["vas", "vlo"], ["eo2", "out"], ["eo1", "out"], ["ed1", "ed2"], ["vpf", "e7"], ["vpf", "b7"]];
  const differ = (a, b) => Math.abs(a - b) > 0.02 + 0.06 * Math.max(Math.abs(a), Math.abs(b));
  for (const j of JOBS) {
    const x = M.run(j);
    for (const o of solved) {
      if (o.f.part === j.part) continue;
      const on = pairs.some(([a, b]) => differ(x[a] - x[b], o.x[a] - o.x[b]));
      assert.ok(on || cold.some(([a, b]) => differ(M.test(j, a, b), M.test(o.f, a, b))), `${label(j)} looks like ${label(o.f)}`);
    }
  }
});
