// Runs sound through any output-stage model that has no memory, sample by sample.
//
// A sharp corner makes harmonics without limit. Sampled at 48 kHz, those above 24 kHz would
// fold back into the audible range as false tones. So the signal is raised to 8 times the
// rate, bent there, and filtered before it returns.
//
// Only the LOSS (input minus output) is bent and filtered. The signal itself passes with a
// plain delay, so with a perfect stage the output equals the input exactly.
// No page code belongs here: this file also runs inside an audio worklet.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).shaper = make();
})(globalThis, function () {
  "use strict";
  var OVER = 8, TAPS = 48;                       // taps for each of the 8 phases
  var DELAY = TAPS;                              // whole path, in samples at the normal rate

  // --- The stage as a table ------------------------------------------------------
  // Points are spaced by the square root of voltage, so most of them lie near zero.
  function table(solve, vmax, half) {
    half = half || 2048;
    var y = new Float64Array(2 * half + 1);
    for (var k = -half; k <= half; k++) {
      var s = k / half, v = vmax * s * Math.abs(s);
      y[k + half] = v - solve(v).out;
    }
    return { y: y, half: half, vmax: vmax };
  }
  function loss(t, v) {                          // cubic interpolation
    var s = Math.sqrt(Math.abs(v) / t.vmax);
    var x = Math.min(2 * t.half - 1.000001, Math.max(1, t.half * (1 + (v < 0 ? -s : s))));
    var k = Math.floor(x), f = x - k, y = t.y, a = y[k - 1], b = y[k], c = y[k + 1], d = y[k + 2 > 2 * t.half ? 2 * t.half : k + 2];
    return b + 0.5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)));
  }

  // --- Low-pass filter: Kaiser window, 8 * TAPS + 1 points, center at half the normal rate ---
  function bessel(x) { var s = 1, t = 1; for (var k = 1; k < 40; k++) { t *= (x / 2 / k) * (x / 2 / k); s += t; } return s; }
  var FIR = (function () {
    var n = OVER * TAPS, h = new Float64Array(n + 1), beta = 9, sum = 0;
    for (var k = 0; k <= n; k++) {
      var t = (k - n / 2) / OVER, w = 2 * k / n - 1;
      h[k] = (t === 0 ? 1 : Math.sin(Math.PI * t) / (Math.PI * t)) * bessel(beta * Math.sqrt(Math.max(0, 1 - w * w))) / bessel(beta);
      sum += h[k];
    }
    for (k = 0; k <= n; k++) h[k] /= sum;
    return h;
  })();

  // One channel.
  function Channel() {
    this.x = new Float64Array(2 * (TAPS + 1)); this.ix = 0;                 // input history, stored twice
    this.z = new Float64Array(2 * (OVER * TAPS + 1)); this.iz = 0;          // loss history, at the high rate
  }
  // input: samples. scale: volts for a sample of 1. clean and amp receive volts, aligned in time.
  Channel.prototype.process = function (input, scale, t, clean, amp) {
    var nx = TAPS + 1, nz = OVER * TAPS + 1, x = this.x, z = this.z;
    for (var n = 0; n < input.length; n++) {
      this.ix = (this.ix + nx - 1) % nx;
      x[this.ix] = x[this.ix + nx] = input[n] * scale;                      // x[ix + k] is k samples ago
      for (var p = 0; p < OVER; p++) {
        var v = 0;
        for (var k = 0, h = p; h <= OVER * TAPS; k++, h += OVER) v += FIR[h] * x[this.ix + k];
        this.iz = (this.iz + nz - 1) % nz;
        z[this.iz] = z[this.iz + nz] = loss(t, v * OVER);
      }
      // The filters together delay by OVER * TAPS fast samples. The newest fast sample is
      // OVER - 1 late, so start that far back; the filter's end point there is almost zero.
      var y = 0, j = this.iz + OVER - 1;
      for (k = 0; k < nz - OVER + 1; k++) y += FIR[k] * z[j + k];
      clean[n] = x[this.ix + DELAY];
      amp[n] = clean[n] - y;
    }
  };

  // What a level-matched comparison needs, from samples spread over a whole recording:
  // the best-fitting plain gain, and what is left after it, relative to the signal.
  function compare(samples, scale, t) {
    // A least-squares line, y = offset + gain * x. The offset is DC, which is not sound.
    var n = samples.length, sx = 0, sy = 0, sxx = 0, sxy = 0, k, x, y;
    for (k = 0; k < n; k++) { x = samples[k] * scale; y = x - loss(t, x); sx += x; sy += y; sxx += x * x; sxy += x * y; }
    var vx = sxx - sx * sx / n, gain = vx > 0 ? (sxy - sx * sy / n) / vx : 1, offset = (sy - gain * sx) / n, rr = 0;
    for (k = 0; k < n; k++) { x = samples[k] * scale; var e = x - loss(t, x) - gain * x - offset; rr += e * e; }
    return { gain: gain, offset: offset, ratio: gain > 0 && vx > 0 ? Math.sqrt(rr / vx) / gain : NaN };
  }

  // Power spectrum in dB, where 0 dB is a sine wave with a peak of ref. Length: a power of 2.
  function spectrum(y, ref) {
    var n = y.length, re = new Float64Array(n), im = new Float64Array(n), k, sum = 0;
    for (k = 0; k < n; k++) {                    // Blackman-Harris window
      var a = 2 * Math.PI * k / n, w = 0.35875 - 0.48829 * Math.cos(a) + 0.14128 * Math.cos(2 * a) - 0.01168 * Math.cos(3 * a);
      sum += w; re[k] = y[k] * w;
    }
    for (var i = 1, j = 0; i < n; i++) {
      for (var bit = n >> 1; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) { var s = re[i]; re[i] = re[j]; re[j] = s; }
    }
    for (var len = 2; len <= n; len <<= 1) {
      var ang = -2 * Math.PI / len, half = len / 2;
      for (var q = 0; q < half; q++) {
        var c = Math.cos(ang * q), d = Math.sin(ang * q);
        for (i = q; i < n; i += len) {
          var r2 = re[i + half] * c - im[i + half] * d, i2 = re[i + half] * d + im[i + half] * c;
          re[i + half] = re[i] - r2; im[i + half] = im[i] - i2; re[i] += r2; im[i] += i2;
        }
      }
    }
    var out = new Float64Array(n / 2);
    for (k = 0; k < n / 2; k++) out[k] = 10 * Math.log10((re[k] * re[k] + im[k] * im[k]) * 4 / (sum * sum * ref * ref) + 1e-20);
    return out;
  }

  return { OVER: OVER, DELAY: DELAY, table: table, loss: loss, Channel: Channel, compare: compare, spectrum: spectrum };
});
