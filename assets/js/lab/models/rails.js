// An output stage on one rail, on two switched rails, or on a rail that follows, for "Class G and H".
//
// JavaScript twin of musical, supply and supply_summary in tools/architectures/architecture_model.py.
// No page code belongs here.
//
// ASSUMPTIONS: ideal Class B, stiff supplies, a resistor as the load. The rail changes at once,
// `delay` seconds late. Whatever makes a following rail is taken as free of losses.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).rails = make();
})(globalThis, function () {
  "use strict";
  function sine(n) { return Float64Array.from({ length: n }, function (_, k) { return Math.sin(2 * Math.PI * k / n); }); }
  function musical(n) {                            // 0.1 s, repeating, with a peak of 1. Not a recording.
    var y = new Float64Array(n), top = 0;
    for (var j = 0; j < 22; j++) {
      var f = Math.round(4 * Math.pow(1.205, j)), a = Math.pow(1.205, -0.3 * j), q = 2 * Math.PI * (0.618034 * j * j % 1);
      for (var t = 0; t < n; t++) y[t] += a * Math.sin(2 * Math.PI * f * t / n + q);
    }
    y.forEach(function (v) { top = Math.max(top, Math.abs(v)); });
    return y.map(function (v) { return v / top; });
  }

  // c: { kind: "one", "two" or "tracking", low, high, margin, delay, fault: "none", "missing" or "stuck" }
  // Returns { out, up, down }: the output, the upper rail, and the lower rail as a positive number.
  function supply(wave, period, c) {
    var n = wave.length, back = c.delay * n / period, whole = Math.floor(back), part = back - whole;
    function rail(sign) {
      var y = new Float64Array(n);
      if (c.fault === "missing") return y.fill(c.low);
      if (c.kind === "one" || c.fault === "stuck") return y.fill(c.high);
      for (var k = 0; k < n; k++) {
        var a = ((k - whole) % n + n) % n, b = (a + n - 1) % n, seen = sign * (wave[a] * (1 - part) + wave[b] * part);
        y[k] = c.kind === "two" ? (seen < c.low - c.margin ? c.low : c.high) : Math.min(c.high, Math.max(c.low, seen + c.margin));
      }
      return y;
    }
    var up = rail(1), down = rail(-1);
    return { up: up, down: down, out: Float64Array.from(wave, function (v, k) { return v > 0 ? Math.min(v, up[k]) : Math.max(v, -down[k]); }) };
  }
  function heat(r, k, load) { var v = r.out[k]; return ((v > 0 ? r.up[k] : r.down[k]) - Math.abs(v)) * Math.abs(v) / load; }
  function summary(r, wave, load) {
    var n = wave.length, power = 0, hot = 0, xx = 0, xy = 0, left = 0, k;
    for (k = 0; k < n; k++) { power += r.out[k] * r.out[k]; hot += heat(r, k, load); xx += wave[k] * wave[k]; xy += wave[k] * r.out[k]; }
    var gain = xy / xx;
    for (k = 0; k < n; k++) { var e = r.out[k] - gain * wave[k]; left += e * e; }
    return { power: power / load / n, heat: hot / n, ratio: Math.sqrt(left / xx) / gain };
  }
  return { sine: sine, musical: musical, supply: supply, heat: heat, summary: summary };
});
