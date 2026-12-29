// A half-bridge Class D output stage, edge by edge, for "Class D" and "Class D Subsystems".
//
// JavaScript twin of bridge(), node_harmonics(), and stage_heat() in tools/class-d/subsystems_model.py.
// Between edges the filter and load are a linear circuit with a constant input, so each step here is
// exact and can have any length. The Python version steps numerically. No page code belongs here.
//
// ASSUMPTIONS: ideal switches with no resistance, no capacitance, and instant edges. During dead time
// the inductor's current picks the rail. Fixed clock, no feedback. The supply holds each rail at 45 V
// but cannot take charge back. The load is a resistor.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).switching = make();
})(globalThis, function () {
  "use strict";
  var RAIL = 45, FC = 2 * Math.PI * 40e3, L = 8 * Math.SQRT2 / FC, C = 1 / (FC * 8 * Math.SQRT2), TAU = 2 * Math.PI;

  // Moves the filter forward by dt, with the switching node held at one voltage. Exact, and underdamped
  // for every load above 5.7 ohm; below that the sine and cosine become hyperbolic.
  function mover(load) {
    var a = 1 / (2 * load * C), d = 1 / (L * C) - a * a, w = Math.sqrt(Math.abs(d));
    return function (s, node, dt) {
      var x = s.i - node / load, y = s.v - node, e = Math.exp(-a * dt), c, z;
      if (d > 0) { c = Math.cos(w * dt); z = Math.sin(w * dt) / w; } else { c = Math.cosh(w * dt); z = Math.sinh(w * dt) / w; }
      // The derivatives are x' = -y / L and y' = (x - y / load) / C
      s.i = node / load + e * (x * (c + a * z) - y * z / L);
      s.v = node + e * (y * (c - a * z) + x * z / C);
    };
  }

  // c: { peak, f0, fsw, dead, load, res: farads on each rail, or 0 for rails that never move, extra: cycles past the end }
  function run(c) {
    var T = 1 / c.fsw, cycles = Math.round(c.fsw / c.f0), m = c.peak / RAIL, w = TAU * c.f0, res = c.res || 0, extra = c.extra || 0;
    var warm = Math.round(200e-6 * c.fsw) + (res ? Math.floor(cycles / 2) : 0), go = mover(c.load), s = { i: 0, v: 0 }, up = RAIL, low = RAIL, rows = [];
    function edge(k, sign) {
      var mid = (k + 0.5) * T, t = mid;
      for (var n = 0; n < 8; n++) t = mid + sign * (1 + m * Math.sin(w * t)) / 2 * T / 2;
      return t;
    }
    var high = 0, lower = 0;                         // charge out of the node while high, and while low
    function part(isHigh, dt) {
      var node = isHigh ? up : -low, i = s.i, v = s.v;
      go(s, node, dt);
      if (res) { var q = C * (s.v - v) + (node * dt - L * (s.i - i)) / c.load; if (isHigh) high += q; else lower += q; }
    }
    for (var k = -warm, rise = edge(k, -1); k < cycles + extra; k++) {
      var fall = edge(k, 1), after = edge(k + 1, -1), r = { rise: rise, fall: fall, up: 0, down: 0, i: s.i, v: s.v, high: up, low: low };
      high = lower = 0;
      var early = s.i < 0;                           // the current lifts the node by itself
      r.up = early ? rise : rise + c.dead;
      part(early, c.dead); part(true, fall - rise - c.dead);
      var late = s.i <= 0;                           // the current holds the node up
      r.down = late ? fall + c.dead : fall;
      part(late, c.dead); part(false, after - fall - c.dead);
      if (res) { up = Math.max(RAIL, up - high / res); low = Math.max(RAIL, low + lower / res); }
      if (k >= -extra) rows.push(r);
      rise = after;
    }
    return { rows: rows, cycles: cycles, extra: extra, T: T, load: c.load, dead: c.dead };
  }

  // Peak volts of each audio harmonic at the switching node, from every step in its voltage.
  function harmonics(r, f0, top) {
    var out = [], a = r.extra, z = a + r.cycles, step = [], when = [], before = r.rows[z - 1].low;
    for (var k = a; k < z; k++) {
      var q = r.rows[k];
      if (before !== q.low) { when.push(q.rise); step.push(before - q.low); }
      when.push(q.up, q.down); step.push(q.high + q.low, -q.high - q.low);
      before = q.low;
    }
    for (var n = 1; n <= top; n++) {
      for (var w = TAU * f0 * n, x = 0, y = 0, j = 0; j < when.length; j++) { x += step[j] * Math.cos(w * when[j]); y += step[j] * Math.sin(w * when[j]); }
      out.push(Math.hypot(x, y) / w * 2 * f0);
    }
    return out;
  }
  function thd(h) { for (var k = 1, s = 0; k < h.length; k++) s += h[k] * h[k]; return h[0] ? Math.sqrt(s) / h[0] : 0; }

  // The filter's gain at one frequency.
  function gain(f, load) { var w = TAU * f; return 1 / Math.hypot(1 - w * w * L * C, w * L / load); }

  // RMS voltage at the output that is not audio. It is found within each of up to 100 switching cycles,
  // against a cubic curve through the starts of four cycles. Needs extra: 2, and many cycles in a period.
  function residue(r) {
    var go = mover(r.load), n = Math.min(100, r.cycles), sum = 0, M = 24;
    for (var j = 0; j < n; j++) {
      var k = r.extra + Math.floor(j * r.cycles / n), p = [r.rows[k - 1], r.rows[k], r.rows[k + 1], r.rows[k + 2]], d = [];
      if (!p[3]) p = [r.rows[k - 2], r.rows[k - 1], r.rows[k], r.rows[k + 1]];
      var q = r.rows[k], end = r.rows[k + 1].rise, mean = 0;
      for (var x = 0; x < M; x++) {
        var t = q.rise + (end - q.rise) * (x + 0.5) / M, smooth = 0;
        for (var a = 0; a < 4; a++) { for (var b = 0, f = p[a].v; b < 4; b++) if (b !== a) f *= (t - p[b].rise) / (p[a].rise - p[b].rise); smooth += f; }
        d.push(at(r, k, t, go).v - smooth); mean += d[x] / M;
      }
      d.forEach(function (v) { sum += (v - mean) * (v - mean) / M / n; });
    }
    return Math.sqrt(sum);
  }

  // Everything at time t, which must lie in row k. on: "upper", "lower", or "" in dead time.
  function at(r, k, t, go) {
    var q = r.rows[k], s = { i: q.i, v: q.v }, now = q.rise;
    go = go || mover(r.load);
    [[q.up, -q.low], [q.down, q.high], [t, -q.low]].forEach(function (p) { var to = Math.min(t, p[0]); if (to > now) { go(s, p[1], to - now); now = to; } });
    s.node = t >= q.up && t < q.down ? q.high : -q.low;
    s.on = t < q.rise + r.dead ? "" : t < q.fall ? "upper" : t < q.fall + r.dead ? "" : "lower";
    return s;
  }

  // The losses in "Where the Losses Go", for any load and switching frequency.
  function heat(vpk, load, fsw) { var i = vpk / load; return i * i / 2 * 0.08 + RAIL * 2 * i / Math.PI * 40e-9 * fsw + 2; }

  return { run: run, harmonics: harmonics, thd: thd, gain: gain, residue: residue, at: at, heat: heat, mover: mover, RAIL: RAIL, L: L, C: C };
});
