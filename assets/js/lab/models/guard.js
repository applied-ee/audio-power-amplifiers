// Safe area, current limiters, and what a limiter does to a wave, for "Protection Circuits".
//
// JavaScript twin of tools/protection/protection_model.py: limit, marantz, warm, drive, summary.
// No page code belongs here.
//
// ASSUMPTIONS: ideal Class B, stiff rails, one frequency. The limiter is instant; a real one is
// slower and may oscillate. The load is a resistance and one reactance in series.
// Safe area: 2SC3857 at a 25 C case, read by eye from its datasheet, reduced for heat.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).guard = make();
})(globalThis, function () {
  "use strict";
  var VBE = 0.65, VD = 0.65, R1 = 270, R2 = 6800, DIODE = 0.7;
  var STEADY = [[2, 15], [10, 15], [50, 3], [60, 2.3], [200, 0.163]];
  var BRIEF = [[2, 15], [30, 15], [40, 10.7], [50, 7.7], [60, 4.8], [70, 3], [100, 1], [200, 0.19]];   // 100 ms

  // Current one device may carry at v volts with its case at a temperature, A.
  function safe(table, v, temp) {
    var y = table[table.length - 1][1];
    for (var k = 1; k < table.length; k++) {
      if (v <= table[k][0]) { var a = table[k - 1], b = table[k]; y = a[1] * Math.pow(b[1] / a[1], Math.log(v / a[0]) / Math.log(b[0] / a[0])); break; }
    }
    return y * (150 - temp) / 125;
  }
  function limit(v, re, r1, r2, n) {
    var k = r2 / (r1 + r2);
    return r2 > 1e8 || v + VBE <= VD ? n * VBE / re : n * (VBE + (1 - k) * (v - VD)) / k / re;
  }
  function marantz(vo) {                           // upper half; see the Python for the circuit
    var on = 0.6, vd = 0.6, gs = 1 / 100, gb = 1 / 150, gp = 1 / 3300, gl = 1 / 1000, bu = vo + on, go = 1 / (1 / gp + 1 / (gs + gb));
    for (var m = 0; m < 4; m++) {
      var cp = m > 1, cn = m % 2 === 1, p, n;
      if (cp && cn) { p = vd; n = -vd; }
      else if (cp) { p = vd; n = (go * vo + gl * p) / (go + gl); }
      else if (cn) { n = -vd; p = (gp * bu + gl * n) / (gp + gl); }
      else { var a = gp + gl, b = go + gl, det = a * b - gl * gl; p = (gp * bu * b + gl * go * vo) / det; n = (a * go * vo + gl * gp * bu) / det; }
      var ip = gp * (bu - p) + gl * (n - p), iq = go * (n - vo) + gl * (n - p);
      if ((cp ? ip >= -1e-12 : p <= vd + 1e-9) && (cn ? iq >= -1e-12 : n >= -vd - 1e-9)) return (on + (gb * on + gp * (bu - p)) / gs) / 0.2;
    }
    return NaN;
  }
  // Upper-half limit in A against output voltage. The lower half is the same at -v.
  function limiter(kind, pairs) {
    if (kind === "fixed") return function (v) { return limit(v, 0.22, R1, 1e9, pairs); };
    if (kind === "slope") return function (v) { return limit(v, 0.22, R1, R2, pairs); };
    return kind === "marantz" ? function (v) { return Math.max(0, marantz(v)); } : function () { return Infinity; };
  }

  // One settled cycle of a sine wave: { want, v, i: load, q: transistor, on: limiting }, n points each.
  function drive(z, deg, peak, lim, rail, n, cycles) {
    n = n || 1440; cycles = cycles || 4;
    var w = 2 * Math.PI, dt = 1 / n, phi = deg * Math.PI / 180, r = z * Math.cos(phi), x = z * Math.sin(phi);
    var i = peak / z * Math.sin(-w * dt - phi), coil = x >= 0;
    var a = coil ? r + x / w / dt : r - x * w * dt, state = coil ? 0 : peak / z * -x * Math.sin(-w * dt - phi - Math.PI / 2);
    var held = 0, low = -(rail + DIODE);
    var o = { want: new Float64Array(n), v: new Float64Array(n), i: new Float64Array(n), q: new Float64Array(n), on: new Uint8Array(n) };
    for (var k = 0; k < n * cycles; k++) {
      var want = peak * Math.sin(w * k * dt), b = coil ? -x / w / dt * i : state;
      i = (want - b) / a;
      var v = want, q = i, on = 0, s = i > 0 ? 1 : -1;
      if (held && (low - held * b) / a > lim(low)) {   // still held at the opposite rail
        on = 1; v = held * low; i = (v - b) / a; q = held * lim(low);
      } else if (Math.abs(i) > lim(s * want)) {
        on = 1;
        var hi = s * want, gap = (hi - low) / 64, found = false, lo = low;
        for (var m = 1; m <= 64 && !found; m++) {
          if ((hi - gap - s * b) / a - lim(hi - gap) <= 0) {
            lo = hi - gap; found = true;
            for (var h = 0; h < 40; h++) { var mid = (lo + hi) / 2; if ((mid - s * b) / a - lim(mid) > 0) hi = mid; else lo = mid; }
          } else hi -= gap;
        }
        v = s * (found ? lo : low);
        i = (v - b) / a;
        q = found ? i : s * lim(low);
        held = found ? 0 : s;
      } else held = 0;
      if (!coil) state += -x * w * dt * i;
      var j = k - n * (cycles - 1);
      if (j >= 0) { o.want[j] = want; o.v[j] = v; o.i[j] = i; o.q[j] = q; o.on[j] = on; }
    }
    return o;
  }
  // Heat in one half at one instant, W.
  function heat(rail, v, q) { return q > 0 ? (rail - v) * q : (rail + v) * -q; }
  function summary(o, rail) {
    var n = o.v.length, sum = 0, top = 0, power = 0, on = 0;
    for (var k = 0; k < n; k++) { var h = heat(rail, o.v[k], o.q[k]); sum += h; top = Math.max(top, h); power += o.v[k] * o.i[k]; on += o.on[k]; }
    return { average: sum / n, peak: top, power: power / n, limiting: on / n };
  }
  // The closest approach to a safe area: allowed current over actual current. Below 1 is outside.
  function margin(o, rail, table, pairs, temp) {
    var best = { times: Infinity, at: 0 };
    for (var k = 0; k < o.v.length; k++) {
      var q = Math.abs(o.q[k]);
      if (q < 0.05) continue;
      var t = pairs * safe(table, Math.max(2, rail - (o.q[k] > 0 ? o.v[k] : -o.v[k])), temp) / q;
      if (t < best.times) best = { times: t, at: k };
    }
    return best;
  }
  return { STEADY: STEADY, BRIEF: BRIEF, safe: safe, marantz: marantz, limiter: limiter, drive: drive, heat: heat, summary: summary, margin: margin };
});
