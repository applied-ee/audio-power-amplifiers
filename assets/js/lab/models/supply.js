// The running example's supply over two time scales, for "Power Supplies" and "Power Sequencing".
//
// JavaScript twin of window() in tools/power-supply/supply_model.py (three mains cycles, steady state)
// and of class Sequence in tools/sequencing/sequencing_model.py (from switch-on to switch-off).
// No page code belongs here.
//
// ASSUMPTIONS: a stiff 60 Hz mains; winding resistance only, with no leakage inductance; 0.8 V for a
// diode; an output stage that needs 2 V. The core's flux is worked out apart from the currents, so a
// saturated core adds no current here. The output's behavior below 15 V rails is not modeled.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).supply = make();
})(globalThis, function () {
  "use strict";
  var F = 60, DIODE = 0.8, ESR = 0.02, DROPOUT = 2, MAINS = 120, RAIL = 45, IDLE = 0.118;
  var SHOWN = 5000, DT = 1e-5, W = 2 * Math.PI * F;                    // 50 ms: three mains cycles

  function transformer(volts, va, reg) {
    var rated = va / (2 * volts);
    return { volts: volts, va: va, rated: rated, r: volts * reg / rated, peak: volts * (1 + reg) * Math.SQRT2 };
  }
  var T160 = transformer(30, 160, 0.08), T300 = transformer(30, 300, 0.06), T300HI = transformer(35, 300, 0.06);

  // --- Three mains cycles in steady state -------------------------------------------------
  // c: { tr, peak, freq (a multiple of 20 Hz), ohms, channels, cap, mains: 1, fault: null, "diode" or "old", seconds }
  // Both faults are on the positive rail.
  function steady(c) {
    var tr = c.tr, ohms = c.ohms || 8, ch = c.channels || 1, cap = c.cap || 0.01, mains = c.mains || 1, old = c.fault === "old", open = c.fault === "diode";
    var caps = [cap * (old ? 0.1 : 1), cap], esr = [old ? 0.3 : ESR, ESR], v = [tr.peak * mains - DIODE, tr.peak * mains - DIODE], rail = v.slice();
    var steps = Math.round((c.seconds || 0.6) / DT), a = function () { return new Float64Array(SHOWN); };
    var s = { want: a(), out: a(), rail: [a(), a()], charge: [a(), a()], load: [a(), a()], src: [a(), a()] };
    var sin = a(), want = s.want;
    for (var k = 0; k < SHOWN; k++) { sin[k] = Math.sin(W * k * DT); want[k] = c.peak * Math.sin(2 * Math.PI * c.freq * k * DT); }
    for (var n = 0; n < steps; n++) {
      k = n % SHOWN;
      var out = Math.max(-Math.max(0, rail[1] - DROPOUT), Math.min(Math.max(0, rail[0] - DROPOUT), want[k]));
      s.out[k] = out;                                  // each lap overwrites the last, so the final one stays
      for (var j = 0; j < 2; j++) {
        var il = Math.max(0, j ? -out : out) * ch / ohms;
        var src = tr.peak * mains * (j === 0 && open ? Math.max(0, sin[k]) : Math.abs(sin[k])) - DIODE;
        var ic = Math.max(0, (src - v[j] + esr[j] * il) / (tr.r + esr[j]));
        v[j] += (ic - il) * DT / caps[j];
        rail[j] = v[j] + esr[j] * (ic - il);
        s.rail[j][k] = rail[j]; s.charge[j][k] = ic; s.load[j][k] = il; s.src[j][k] = Math.max(0, src);
      }
    }
    return s;
  }
  // The positive rail, then one winding, then the load.
  function summary(s, ohms) {
    var up = s.rail[0], ic = s.charge[0], q = { avg: 0, lo: Infinity, hi: 0, pulse: 0, duty: 0, rms: 0, power: 0, clipped: 0 };
    for (var k = 0; k < SHOWN; k++) {
      q.avg += up[k] / SHOWN; q.lo = Math.min(q.lo, up[k]); q.hi = Math.max(q.hi, up[k]);
      q.pulse = Math.max(q.pulse, ic[k]); if (ic[k] > 0) q.duty += 1 / SHOWN;
      q.rms += (ic[k] * ic[k] + s.charge[1][k] * s.charge[1][k]) / 2 / SHOWN;
      q.power += s.out[k] * s.out[k] / (ohms || 8) / SHOWN;
      if (Math.abs(s.want[k] - s.out[k]) > 1e-9) q.clipped += 1 / SHOWN;
    }
    q.rms = Math.sqrt(q.rms); q.ripple = q.hi - q.lo;
    return q;
  }

  // --- From switch-on to switch-off ---------------------------------------------------------
  var WAKE = 15, LEFT = 0.1, RF = 22e3, RG = 22e3 / 27.28, COIL = 24, COIL_AMPS = 0.02, RELEASE = 6, SENSE = 0.02, RESET = 0.05;
  var USUAL = { resistor: 0, bypass: 0.2, stuck: false, cap: 0.01, load: IDLE, feedback: 220e-6, delay: 3, quick: true, cue: "ac", hold: 47e-6 };

  function Sequence(k, tr) {
    this.tr = tr || T160; this.ratio = this.tr.peak / Math.SQRT2 / MAINS; this.k = Object.assign({}, USUAL, k);
    this.v = this.error = this.timer = this.coil = this.amps = this.first = this.second = this.joules = this.heard = this.loose = 0;
    this.angle = this.since = 0; this.on = this.awake = this.closed = false; this.out = null;
  }
  Sequence.prototype.turn = function (on, angle) {
    this.on = on; this.angle = angle === undefined ? Math.PI / 2 : angle; this.since = 0;
    if (on) this.first = this.second = this.joules = 0;
  };
  Sequence.prototype.step = function (dt) {
    var k = this.k, i = 0, rp = 0, limited = k.resistor > 0 && (k.stuck || this.since < k.bypass);
    if (this.on) {
      rp = limited ? k.resistor : 0;
      i = Math.max(0, (this.tr.peak * Math.abs(Math.sin(W * this.since + this.angle)) - DIODE - this.v) / (this.tr.r + ESR + 2 * this.ratio * this.ratio * rp));
    }
    this.v = Math.max(0, this.v + (i - (this.v > 5 ? k.load : 0)) * dt / k.cap);
    this.amps = 2 * this.ratio * i;
    this.joules += this.amps * this.amps * rp * dt;
    if (limited || k.resistor === 0) this.first = Math.max(this.first, this.amps); else this.second = Math.max(this.second, this.amps);
    // The amplifier: a leftover error on the feedback capacitor, multiplied and fading
    if (this.v < WAKE) this.awake = false; else if (!this.awake) { this.awake = true; this.error = LEFT; }
    this.error *= Math.exp(-dt / (RG * k.feedback));
    this.out = this.awake ? this.error * RF / RG : null;
    // The loudspeaker relay: allowed to close at half charge, then held until its coil lets go
    var tau = k.delay / Math.LN2;
    this.timer += this.on ? (1 - this.timer) * dt / tau : -this.timer * dt / (k.quick ? RESET : tau);
    if (k.cue === "rails") this.coil = COIL * this.v / RAIL;
    else if (this.on) this.coil = COIL;
    else if (k.cue === "own") this.coil = Math.max(0, this.coil - COIL_AMPS / k.hold * dt);
    else if (this.since >= SENSE) this.coil = 0;
    this.closed = this.coil > RELEASE && (this.closed || this.timer >= 0.5);
    if (this.closed && this.awake) this.heard = Math.max(this.heard, this.out);
    else if (this.closed) this.loose += dt;
    this.since += dt;
  };

  // The peak flux an ideal core would need, in tesla, when the mains is switched on at this angle.
  function flux(angle, remain) {
    for (var x = 0, most = 0; x <= 360; x++) most = Math.max(most, Math.abs(remain + 1.4 * (Math.cos(angle) - Math.cos(angle + x * Math.PI / 180))));
    return most;
  }
  return { steady: steady, summary: summary, Sequence: Sequence, flux: flux, transformer: transformer, T160: T160, T300: T300, T300HI: T300HI, SHOWN: SHOWN, WAKE: WAKE, IDLE: IDLE, SATURATES: 1.8, REMAINS: 0.7 };
});
