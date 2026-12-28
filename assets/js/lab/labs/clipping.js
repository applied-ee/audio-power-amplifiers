// Lab: clipping at two places, and crossover distortion, for "Understanding Distortion".
// The question it answers: what happens to each fault when the volume is turned down?
(function () {
  "use strict";
  var M = window.AmpModels, eng = window.AmpLab.eng, Sound = window.AmpLab.sound;
  var RAIL = 45, VMAX = 520, HALF = 8192;          // fine steps, because a clipped corner is sharp
  var volts = function (s) { return 40 * Math.pow(10, s); }, at = function (v) { return Math.log10(v / 40); };
  var unbiased = M.follower.create({ vbias: 0, re: 0.22, load: 8, rail: RAIL });
  var rail = function (v) { return v.toFixed(0) + " V"; };
  // Every preset sets everything, so that one fault is shown at a time. A recording is pushed
  // harder, by Sound.push(), so that the fault reaches the music and not only the drum peaks.
  var more = function (p) { return Math.pow(10, Sound.push(p.source) / 20); };
  function fault(level, change) { return Object.assign({ level: at(level), over: 0, high: RAIL, low: RAIL, bias: 1 }, change); }

  window.AmpLab.register("clipping", {
    transport: false,
    controls: [
      { id: "level", type: "range", label: "Volume control: peak asked for", min: at(0.4), max: at(510), step: 0.001, value: at(28.28), format: function (s) { return eng(volts(s), "V"); } },
      { id: "over", type: "range", label: "Input overload", min: 0, max: 30, step: 0.5, value: 0, format: function (v) { return v ? v.toFixed(1) + " dB" : "none"; } },
      { id: "high", type: "range", label: "Positive rail", min: 2, max: RAIL, step: 1, value: RAIL, format: rail },
      { id: "low", type: "range", label: "Negative rail", min: 2, max: RAIL, step: 1, value: RAIL, format: function (v) { return "−" + rail(v); } },
      { id: "bias", type: "select", label: "Output stage bias", value: 1, options: [[1, "Healthy"], [0, "None"]] },
    ].concat(Sound.controls({ source: 4 })),
    presets: [
      { id: "clean", label: "Healthy", set: function () { return fault(28.28); } },
      { id: "input", label: "Too much input gain", set: function (p) { return fault(28.28, { over: 12 + Sound.push(p.source) }); } },
      { id: "loud", label: "Turned up too far", set: function (p) { return fault(90 * more(p)); } },
      { id: "rail", label: "One low rail", set: function (p) { return fault(40, { high: Math.round(20 / more(p)) }); } },
      { id: "bias", label: "No bias", set: function (p) { return fault(4 * more(p), { bias: 0 }); } },
    ],
    readouts: [
      { id: "power", label: "Power asked for", hint: "A sine wave of that peak, into 8 ohms" },
      { id: "past", label: "Beyond the nearer rail" },
      { id: "time", label: "Time spent clipped", hint: "Share of the whole sound, at the input or at the rails" },
      { id: "dist", label: "Distortion in this sound", hint: "Everything except the signal, compared with the signal, over the whole sound" },
    ],
    height: Sound.height,

    compute: function (p) {
      var peak = volts(p.level), limit = p.over > 0 ? peak * Math.pow(10, -p.over / 20) : Infinity;
      var stage = M.limits.rails(p.bias ? null : unbiased.solve, -p.low, p.high);
      var r = Sound.compare(M.limits.overloaded(stage, limit), peak, p.source, VMAX, HALF), cut = 0;
      r.src.spread.forEach(function (x) { var v = x * peak; if (Math.abs(v) > limit || v > p.high || v < -p.low) cut++; });
      r.time = cut / r.src.spread.length; r.actual = true;
      r.past = 20 * Math.log10(Math.min(peak, limit) / Math.min(p.high, p.low));
      return r;
    },
    read: function (r) {
      return {
        power: eng(r.volts * r.volts / 16, "W", 3),
        past: r.past > 0.005 ? r.past.toFixed(1) + " dB" : "no, " + (-r.past).toFixed(1) + " dB to spare",
        time: r.time ? (100 * r.time).toPrecision(2) + "%" : "none", dist: Sound.distortion(r),
      };
    },
    describe: function (r) { return "Waveform and spectrum of the sound, with a peak of " + eng(r.volts, "V") + " asked for and " + Sound.distortion(r) + " of distortion."; },
    setup: Sound.setup, draw: Sound.draw,
  });
})();
