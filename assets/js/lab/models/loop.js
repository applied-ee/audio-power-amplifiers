// The feedback loop of the running example, with its compensation, output network, and load.
// JavaScript twin of tools/compensation/compensation_model.py and tools/output-network/network_model.py.
// No page code belongs here.
// ASSUMPTIONS: small signals only, so nothing clips or slews. An input stage (7.9 mS), a two-node VAS, and an
// output stage with one pole and an impedance of 0.29 ohm plus 0.1 uH. The pole, that inductance, and the stray
// capacitances (300 pF, 100 pF) are assumed. The input stage's delay and local oscillation are left out.
// METHOD: the closed loop is one ratio of polynomials in s. Its roots give the step response exactly, with no
// time step, and they show whether the loop oscillates. s is in units of 1e6 per second.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).loop = make();
})(globalThis, function () {
  "use strict";
  var U = 1e6, G = 28.28, GM1 = 7.9e-3, GM2 = 5e-3 / 0.02585, R1 = 200 / GM2, R2 = 20e3, C1 = 300e-12, C2 = 100e-12, R0 = 0.29, L0 = 0.1e-6;
  var TEE_R = 1 / (2 * Math.PI * 356e-12 * 100e3);  // for two-pole compensation

  // --- Polynomials, lowest power first, and complex numbers as [re, im] ---
  function mul(a, b) { var r = new Array(a.length + b.length - 1).fill(0); a.forEach(function (x, i) { b.forEach(function (y, j) { r[i + j] += x * y; }); }); return r; }
  function add(a, b) { var r = []; for (var k = 0; k < Math.max(a.length, b.length); k++) r.push((a[k] || 0) + (b[k] || 0)); return r; }
  function scale(a, k) { return a.map(function (x) { return x * k; }); }
  function trim(a) { a = a.slice(); while (a.length > 1 && a[a.length - 1] === 0) a.pop(); return a; }
  function at(p, z) { var r = 0, i = 0; for (var k = p.length - 1; k >= 0; k--) { var t = r * z[0] - i * z[1] + p[k]; i = r * z[1] + i * z[0]; r = t; } return [r, i]; }
  function div(a, b) { var d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; }
  function times(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
  function slope(p) { return p.slice(1).map(function (x, k) { return x * (k + 1); }); }

  // All roots at once, by the Aberth method. The starting circles are spread over the sizes the roots can have.
  function roots(p) {
    p = trim(p);
    var n = p.length - 1, d = slope(p), z = [];
    for (var k = 0; k < n; k++) { var m = Math.max(1e-4, Math.min(1e6, Math.abs(p[k] / p[k + 1]) || 1)); z.push([m * Math.cos(2.4 * k + 0.7), m * Math.sin(2.4 * k + 0.7)]); }
    for (var pass = 0; pass < 300; pass++) {
      var most = 0;
      for (k = 0; k < n; k++) {
        var v = at(p, z[k]); if (!v[0] && !v[1]) continue;
        var step = div(v, at(d, z[k])), pull = [0, 0];
        for (var j = 0; j < n; j++) if (j !== k) { var q = div([1, 0], [z[k][0] - z[j][0], z[k][1] - z[j][1]]); pull[0] += q[0]; pull[1] += q[1]; }
        var t = times(step, pull); step = div(step, [1 - t[0], -t[1]]);
        z[k] = [z[k][0] - step[0], z[k][1] - step[1]];
        most = Math.max(most, Math.hypot(step[0], step[1]) / Math.hypot(z[k][0], z[k][1]));
      }
      if (most < 1e-13) break;
    }
    return z;
  }

  // o: { comp: "miller" | "two" | "none", cc, pole (Hz), coil, rd, zr, zc, after, r, c }. rd, zc, coil, and c can be 0 for "not fitted"; r = 0 is no resistor.
  function build(o) {
    var s = function (v) { return [0, v * U]; };                                      // a capacitor or inductor of value v
    var cc = o.comp === "none" ? 0 : o.cc, a = [1 / R1, C1 * U], b = [1 / R2, C2 * U], vn, vd;
    if (o.comp === "two") {
      var one = s(2 * cc), t = [1 / TEE_R, 4 * cc * U], side = mul(one, [1 / TEE_R, 2 * cc * U]), y = mul(one, one);
      var g = add(scale(t, GM2), scale(y, -1));
      vn = mul(g, t); vd = add(mul(add(mul(a, t), side), add(mul(b, t), side)), mul(y, g));
    } else {
      var m = s(cc); vn = add([GM2], scale(m, -1)); vd = add(mul(add(a, m), add(b, m)), mul(m, vn));
    }
    var coil = o.coil ? [0.01, o.coil * U] : [0], cn = o.coil && o.rd ? scale(coil, o.rd) : coil, cd = o.coil && o.rd ? add([o.rd], coil) : [1];
    var yl = [o.r ? 1 / o.r : 1e-6, (o.c || 0) * U], tau = [1, o.zc ? o.zr * o.zc * U : 0], yz = s(o.zc || 0), dn, nn;
    if (o.after) { var end = add(mul(yl, tau), yz); dn = add(mul(cn, end), mul(tau, cd)); nn = mul(cd, end); }
    else { var nb = add(mul(cn, yl), cd); dn = mul(tau, nb); nn = add(mul(yz, nb), mul(tau, mul(cd, yl))); }
    var stage = add(dn, mul([R0, L0 * U], nn)), forward = scale(vn, GM1 / G), lag = [1, U / (2 * Math.PI * o.pole)];
    var num = mul(forward, dn), den = mul(mul(vd, lag), stage);
    return { num: num, den: den, sum: trim(add(num, den)), load: mul(forward, mul(tau, cd)) };
  }

  function gain(m, f) { var z = [0, 2 * Math.PI * f / U]; return div(at(m.num, z), at(m.den, z)); }

  // Every frequency where the loop gain is one, and the smallest phase margin. The same 1% steps as the Python.
  function margin(m) {
    var prev = null, size = 0, phase = 0, worst = null, where = null, rad = 180 / Math.PI;
    for (var f = 1e3; f < 5e7; f *= 1.01) {
      var t = gain(m, f), now = Math.hypot(t[0], t[1]), q = prev ? div(t, prev) : t;
      phase += Math.atan2(q[1], q[0]) * rad;
      if (prev && (size - 1) * (now - 1) < 0 && (worst === null || 180 + phase < worst)) { worst = 180 + phase; where = f; }
      prev = t; size = now;
    }
    return { margin: worst, at: where };
  }

  // The closed loop as a sum of decaying (or growing) terms.
  function solve(m) {
    var z = roots(m.sum), d = slope(m.sum);
    var part = function (n) { return z.map(function (p) { return div(at(n, p), times(p, at(d, p))); }); };
    var top = z.reduce(function (a, p) { return p[0] > a[0] ? p : a; }, [-Infinity, 0]);
    return { poles: z, amp: part(m.num), load: part(m.load), rest: { amp: m.num[0] / m.sum[0], load: m.load[0] / m.sum[0] },
             growing: top[0] > 1e-9 ? { hz: Math.abs(top[1]) * U / 2 / Math.PI, rate: top[0] * U } : null };
  }
  // Response to a unit step at each time in microseconds: where = "amp", before the coil, or "load", after it.
  function step(sol, where, us) {
    return us.map(function (t) {
      var v = sol.rest[where];
      sol.poles.forEach(function (p, k) { var e = Math.exp(Math.min(p[0] * t, 60)), r = sol[where][k]; v += e * (r[0] * Math.cos(p[1] * t) - r[1] * Math.sin(p[1] * t)); });
      return v;
    });
  }

  var NETWORKS = {                                   // coil, resistor across it, Zobel resistor and capacitor
    none: {}, zobel: { zr: 10, zc: 0.1e-6 }, full: { coil: 2e-6, rd: 10, zr: 10, zc: 0.1e-6 }, bare: { coil: 2e-6, zr: 10, zc: 0.1e-6 },
    marantz: { coil: 2e-6, rd: 2.2, zr: 10, zc: 0.1e-6 }, onkyo: { coil: 0.8e-6, zr: 8, zc: 0.047e-6, after: true }, carver: { zr: 5, zc: 0.094e-6 },
  };
  return { build: build, gain: gain, margin: margin, roots: roots, solve: solve, step: step, NETWORKS: NETWORKS };
});
