// An illustrative two-way loudspeaker, for "Understanding the Load" and "Protection Circuits".
// JavaScript twin of loudspeaker() in tools/loudspeaker-load/load_model.py. No page code belongs here.
// ASSUMPTIONS: invented round part values for a nominal 8 ohm loudspeaker, not a real product.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).load = make();
})(globalThis, function () {
  "use strict";
  var add = function (a, b) { return [a[0] + b[0], a[1] + b[1]]; };
  var inv = function (a) { var d = a[0] * a[0] + a[1] * a[1]; return [a[0] / d, -a[1] / d]; };
  var par = function (a, b) { return inv(add(inv(a), inv(b))); };
  function driver(f, re, le, fs, qms, qes) {
    var m = inv([1, qms * (f / fs - fs / f)]), res = re * qms / qes;
    return [re + res * m[0], res * m[1] + 2 * Math.PI * f * le];
  }
  function loudspeaker(f) {                        // { ohms, phase in degrees, positive when inductive }
    var w = 2 * Math.PI * f;
    var low = add([0, w * 0.7e-3], par(driver(f, 5.8, 0.4e-3, 55, 4, 0.5), [0, -1 / (w * 8e-6)]));
    var high = add([0, -1 / (w * 6e-6)], par(driver(f, 5.8, 0.03e-3, 900, 2, 1.5), [0, w * 0.5e-3]));
    var z = par(low, high);
    return { ohms: Math.hypot(z[0], z[1]), phase: Math.atan2(z[1], z[0]) * 180 / Math.PI };
  }
  return { loudspeaker: loudspeaker };
});
