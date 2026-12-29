// The Class AB reference design at DC, with one part broken, for "Bring-Up and Troubleshooting".
//
// A small circuit solver: every reading is worked out from the netlist below, and none is written by hand.
// Checked against ngspice with the same netlist and device equations: tests/labs/make_fault_reference.py.
// The netlist follows simulations/class-ab/amplifier.cir. No page code belongs here.
//
// ASSUMPTIONS: DC only, so capacitors are open. No load, except 47 k in the protection circuit. Each rail comes through 10 ohm, as in the
// chapter's idle test. Transistors follow the Ebers-Moll equations with an Early voltage, a fixed
// temperature, and a base-emitter junction that breaks down at about 7 V. Round, typical values.
// One part is broken, and nothing else has been damaged by it. The V-I limiter and the catch diodes
// are left out.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).faults = make();
})(globalThis, function () {
  "use strict";
  var VT = 0.0258649, GMIN = 1e-12, RAIL = 51.7, SERIES = 10, SHORT = 0.5, BREAK = 6.5, IZ = 1e-14, METER = 1e7;

  // Saturation current from a base voltage at a working current
  function kind(sign, volts, amps, beta, early) { return { sign: sign, is: amps / Math.exp(volts / VT), bf: beta, br: 1, va: early }; }
  var KINDS = {
    KSC1845: kind(1, 0.60, 1e-3, 400, 100), KSA992: kind(-1, 0.60, 1e-3, 300, 100), PZTA42: kind(1, 0.66, 5e-3, 100, 150), PZTA92: kind(-1, 0.66, 5e-3, 100, 150),
    MJE340: kind(1, 0.57, 4.6e-3, 80, 150), MJE15032: kind(1, 0.53, 11e-3, 120, 100), MJE15033: kind(-1, 0.53, 11e-3, 120, 100),
    MJL3281A: kind(1, 0.50, 0.118, 100, 100), MJL1302A: kind(-1, 0.50, 0.118, 100, 100),
  };
  // Resistors: name, two nodes, ohms. Transistors: name, collector, base, emitter, kind. "0" is ground.
  var R = [["R1", "a", "b1", 1e3], ["R2", "a", "0", 22e3], ["R3", "e1", "t", 100], ["R4", "e2", "t", 100], ["R5", "e3", "vn", 560], ["R6", "0", "led", 22e3],
    ["R8", "vpf", "e4", 68], ["R9", "vpf", "e5", 68], ["R10", "vp", "vpf", 22], ["R11", "vpf", "b7", 2200], ["R12", "vpf", "e7", 47], ["R13", "e9", "vn", 200],
    ["R14", "vas", "bb", 3300], ["R15", "bb", "vlo", 1421.4], ["R16", "vas", "bd1", 47], ["R17", "vlo", "bd2", 47], ["R18", "ed1", "ed2", 100],
    ["R19", "ed1", "bo1", 2.2], ["R20", "ed1", "bo2", 2.2], ["R21", "ed2", "bo3", 2.2], ["R22", "ed2", "bo4", 2.2],
    ["R23", "eo1", "out", 0.22], ["R24", "eo2", "out", 0.22], ["R25", "eo3", "out", 0.22], ["R26", "eo4", "out", 0.22], ["R31", "out", "fb", 22e3], ["R32", "fb", "g1", 806], ["Rs", "out", "0", 47e3]];
  var Q = [["Q1", "c1", "b1", "e1", "KSC1845"], ["Q2", "c2", "fb", "e2", "KSC1845"], ["Q3", "t", "led", "e3", "KSC1845"], ["Q4", "c2", "c2", "e4", "KSA992"], ["Q5", "c1", "c2", "e5", "KSA992"],
    ["Q6", "0", "c1", "b7", "KSA992"], ["Q7", "vas", "b7", "e7", "PZTA92"], ["Q8", "c1", "e7", "vpf", "KSA992"], ["Q9", "vlo", "led", "e9", "PZTA42"], ["Q10", "vas", "bb", "vlo", "MJE340"],
    ["Q11", "vp", "bd1", "ed1", "MJE15032"], ["Q12", "vn", "bd2", "ed2", "MJE15033"],
    ["Q13", "vp", "bo1", "eo1", "MJL3281A"], ["Q14", "vp", "bo2", "eo2", "MJL3281A"], ["Q15", "vn", "bo3", "eo3", "MJL1302A"], ["Q16", "vn", "bo4", "eo4", "MJL1302A"]];
  var LED = { is: 1e-19, n: 1.75 };

  // The circuit with one fault. fault: { part, how: "open", "short", or ohms }
  // power true: rails through 10 ohm. power false: rails off, with 22 k bleeders, for a diode test.
  // leads: two nodes with a meter of 10 M across them. It settles a node that a fault leaves floating.
  function build(fault, power, leads) {
    var c = { r: [], d: [], q: [], v: [] }, f = fault || {};
    function add(name, a, b, ohms) { c.r.push([name, a, b, ohms]); }
    R.forEach(function (x) {
      if (x[0] !== f.part) add(x[0], x[1], x[2], x[3]);
      else if (f.how !== "open") add(x[0], x[1], x[2], f.how === "short" ? SHORT : f.how);
    });
    Q.forEach(function (x) {
      var broken = x[0] === f.part, k = KINDS[x[4]];
      if (broken && f.how === "open") return;
      c.q.push([x[0], x[1], x[2], x[3], x[4]]);
      c.d.push(k.sign > 0 ? [x[0] + "z", x[3], x[2], IZ, 1, BREAK] : [x[0] + "z", x[2], x[3], IZ, 1, BREAK]);   // reverse breakdown of the base
      if (broken) add(x[0] + "s", x[1], x[3], SHORT);
    });
    if (f.part === "D1" && f.how === "short") add("D1s", "led", "vn", SHORT); else if (f.part !== "D1") c.d.push(["D1", "led", "vn", LED.is, LED.n, 0]);
    if (f.part === "C10") add("C10s", "g1", "0", SHORT); else add("C10leak", "g1", "0", 1e9);
    if (leads) add("Rmeter", leads[0], leads[1], METER);
    if (power) { c.v.push(["Vp", "pp", "0", RAIL], ["Vn", "nn", "0", -RAIL]); add("Rp", "pp", "vp", SERIES); add("Rn", "nn", "vn", SERIES); }
    else { add("Rp", "vp", "0", 22e3); add("Rn", "vn", "0", 22e3); }
    return c;
  }

  // --- Solver: Newton's method on the node equations -----------------------------------------
  function solve(c, start) {
    var names = {}, list = [];
    function node(n) { if (n === "0") return -1; if (!(n in names)) { names[n] = list.length; list.push(n); } return names[n]; }
    var res = c.r.map(function (x) { return [node(x[1]), node(x[2]), 1 / x[3]]; });
    var dio = c.d.map(function (x) { return { a: node(x[1]), b: node(x[2]), is: x[3], vt: x[4] * VT, off: x[5], v: 0 }; });
    var bjt = c.q.map(function (x) { return { c: node(x[1]), b: node(x[2]), e: node(x[3]), k: KINDS[x[4]], be: 0, bc: 0 }; });
    var src = c.v.map(function (x) { return [node(x[1]), node(x[2]), x[3]]; });
    var n = list.length, size = n + src.length, x = new Float64Array(size), A = [], b;
    if (start) list.forEach(function (name, k) { x[k] = start[name] || 0; });
    for (var k = 0; k < size; k++) A.push(new Float64Array(size + 1));
    var at = function (k) { return k < 0 ? 0 : x[k]; };
    if (start) { dio.forEach(function (d) { d.v = at(d.a) - at(d.b) - d.off; }); bjt.forEach(function (q) { q.be = q.k.sign * (at(q.b) - at(q.e)); q.bc = q.k.sign * (at(q.b) - at(q.c)); }); }
    // Large steps in a junction's voltage are taken in its current instead, as SPICE does.
    function limit(now, old, vt, is) {
      var top = vt * Math.log(vt / (Math.SQRT2 * is));
      if (now > top && Math.abs(now - old) > 2 * vt) {
        if (old > 0) { var g = 1 + (now - old) / vt; return g > 0 ? old + vt * Math.log(g) : top; }
        return vt * Math.log(now / vt);
      }
      return now;
    }
    function stampG(a, z, g) { if (a >= 0) { A[a][a] += g; if (z >= 0) { A[a][z] -= g; } } if (z >= 0) { A[z][z] += g; if (a >= 0) A[z][a] -= g; } }
    function push(k, i) { if (k >= 0) A[k][size] += i; }                   // current into a node
    function cell(r, col, g) { if (r >= 0 && col >= 0) A[r][col] += g; }

    function newton(gmin, scale, most) {
      for (var pass = 0; pass < most; pass++) {
        var settled = true;
        A.forEach(function (row) { row.fill(0); });
        for (k = 0; k < n; k++) A[k][k] += gmin;
        res.forEach(function (r) { stampG(r[0], r[1], r[2]); });
        dio.forEach(function (d) {
          var v = at(d.a) - at(d.b) - d.off, l = limit(v, d.v, d.vt, d.is);
          if (Math.abs(l - v) > 1e-9) settled = false;
          d.v = l;
          var e = Math.exp(Math.max(-80, l / d.vt)), g = d.is * e / d.vt + GMIN, i = d.is * (e - 1) + GMIN * l;
          stampG(d.a, d.b, g); push(d.a, -(i - g * (l + d.off))); push(d.b, i - g * (l + d.off));
        });
        bjt.forEach(function (q) {
          var s = q.k.sign, is = q.k.is, be = s * (at(q.b) - at(q.e)), bc = s * (at(q.b) - at(q.c)), l1 = limit(be, q.be, VT, is), l2 = limit(bc, q.bc, VT, is);
          if (Math.abs(l1 - be) + Math.abs(l2 - bc) > 1e-9) settled = false;
          q.be = l1; q.bc = l2;
          var ef = Math.exp(Math.max(-80, l1 / VT)), er = Math.exp(Math.max(-80, l2 / VT)), early = 1 - l2 / q.k.va;
          var gf = is * ef / VT, gr = is * er / VT, ibe = is / q.k.bf * (ef - 1) + GMIN * l1, ibc = is / q.k.br * (er - 1) + GMIN * l2;
          var gpi = gf / q.k.bf + GMIN, gmu = gr / q.k.br + GMIN, it = is * (ef - er) * early, gm = gf * early, go = -gr * early - is * (ef - er) / q.k.va;
          // ic = it - ibc, ib = ibe + ibc. Partial derivatives with respect to be and bc:
          var ic = s * (it - ibc), ib = s * (ibe + ibc), cbe = gm, cbc = go - gmu;
          cell(q.c, q.b, cbe + cbc); cell(q.c, q.e, -cbe); cell(q.c, q.c, -cbc);
          cell(q.b, q.b, gpi + gmu); cell(q.b, q.e, -gpi); cell(q.b, q.c, -gmu);
          cell(q.e, q.b, -(cbe + cbc + gpi + gmu)); cell(q.e, q.e, cbe + gpi); cell(q.e, q.c, cbc + gmu);
          var jc = ic - s * (cbe * l1 + cbc * l2), jb = ib - s * (gpi * l1 + gmu * l2);
          push(q.c, -jc); push(q.b, -jb); push(q.e, jc + jb);
        });
        src.forEach(function (v, j) { var m = n + j; cell(v[0], m, 1); cell(v[1], m, -1); cell(m, v[0], 1); cell(m, v[1], -1); A[m][size] = v[2] * scale; });
        b = gauss(A, size);
        if (!b) return false;
        for (k = 0; k < size; k++) { if (Math.abs(b[k] - x[k]) > 1e-9 + 1e-9 * Math.abs(b[k])) settled = false; x[k] = b[k]; }
        if (settled) return true;
      }
      return false;
    }
    var good = newton(GMIN, 1, start ? 200 : 60);
    if (!good) {                                       // turn the supply up slowly
      x.fill(0); dio.concat(bjt).forEach(function (d) { d.v = d.be = d.bc = 0; });
      for (var f = 0.02; f <= 1.0001; f += 0.02) good = newton(GMIN, Math.min(1, f), 300);
    }
    if (!good) { x.fill(0); for (var g = 1e-2; g > 1e-13; g /= 3) newton(Math.max(g, GMIN), 1, 200); good = newton(GMIN, 1, 500); }
    var out = { "0": 0 }; list.forEach(function (name, j) { out[name] = x[j]; });
    out.ok = good;
    return out;
  }
  function gauss(A, n) {
    for (var c = 0; c < n; c++) {
      for (var p = c, r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      if (Math.abs(A[p][c]) < 1e-30) return null;
      var t = A[p]; A[p] = A[c]; A[c] = t;
      for (r = c + 1; r < n; r++) if (A[r][c]) { var f = A[r][c] / t[c]; for (var k = c; k <= n; k++) if (t[k]) A[r][k] -= f * t[k]; }
    }
    var x = new Float64Array(n);
    for (r = n - 1; r >= 0; r--) { for (var s = A[r][n], j = r + 1; j < n; j++) s -= A[r][j] * x[j]; x[r] = s / A[r][r]; }
    return x;
  }

  // The meter's diode test: 3 V behind 3 k, about 1 mA into a short. Returns volts between its leads.
  function probe(fault, red, black) {
    var c = build(fault, false);
    c.r.push(["Rm", "meter", red, 3e3]); c.v.push(["Vm", "meter", black, 3]);
    return solve(c);
  }
  function test(fault, red, black) { if (red === black) return 0; var x = probe(fault, red, black); return x[red] - x[black]; }
  function run(fault) { return solve(build(fault, true)); }
  // The meter's volts range, with the power on.
  // start: run(fault), if it is at hand. It only saves time.
  function volts(fault, red, black, start) { if (red === black) return 0; var x = solve(build(fault, true, [red, black]), start); return x[red] - x[black]; }
  return { build: build, solve: solve, run: run, volts: volts, probe: probe, test: test, KINDS: KINDS, LED: LED, VT: VT, R: R, Q: Q, RAIL: RAIL, SERIES: SERIES };
});
