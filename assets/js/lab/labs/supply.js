// Lab: ripple, sag, and charging pulses, for "Power Supplies".
(function () {
  "use strict";
  var M = window.AmpModels.supply, eng = window.AmpLab.eng, N = M.SHOWN;
  var SUPPLIES = [M.T160, M.T300, M.T300HI], FAULTS = [null, "diode", "old"];
  var FULL = 65, PIXELS = 3000;                                        // volts at the top of the tank; pixels of movement for a coulomb
  var from = function (s) { return Math.pow(10, s); }, volt = function (v) { return v.toFixed(1) + " V"; };
  function micro(s) { return (+(from(s)).toPrecision(2)).toLocaleString("en-US") + " µF"; }
  function setup(c) { return Object.assign({ tr: 0, cap: 4, peak: 40, freq: 1000, ohms: 8, both: 0, mains: 100, fault: 0 }, c); }

  window.AmpLab.register("supply", {
    seconds: 8,
    controls: [
      { id: "peak", type: "range", label: "Output wanted", min: 0, max: 50, step: 1, value: 40, format: function (v, p) { return v + " V peak, " + (v ? eng(v * v / 2 / p.ohms, "W", 2) : "silence"); } },
      { id: "freq", type: "select", label: "Frequency", value: 1000, options: [[20, "20 Hz"], [40, "40 Hz"], [100, "100 Hz"], [1000, "1 kHz"]] },
      { id: "tr", type: "select", label: "Transformer", value: 0, options: [[0, "30 V, 160 VA"], [1, "30 V, 300 VA"], [2, "35 V, 300 VA"]] },
      { id: "cap", type: "range", label: "Each reservoir", min: 3, max: Math.log10(47000), step: 0.001, value: 4, format: micro },
      { id: "ohms", type: "select", label: "Loudspeaker", value: 8, options: [[8, "8 Ω"], [4, "4 Ω"]] },
      { id: "both", type: "select", label: "Playing", value: 0, options: [[0, "One channel"], [1, "Both channels"]] },
      { id: "mains", type: "range", label: "Mains voltage", min: 90, max: 110, step: 1, value: 100, format: function (v) { return (1.2 * v).toFixed(0) + " V"; } },
      { id: "fault", type: "select", label: "Fault, positive rail", value: 0, options: [[0, "None"], [1, "One open diode"], [2, "Worn-out reservoir"]] },
    ],
    presets: [
      { id: "ask", label: "Ask for 100 W", set: setup() },
      { id: "small", label: "Small reservoirs", set: setup({ cap: Math.log10(2200) }) },
      { id: "big", label: "Better transformer", set: setup({ tr: 2 }) },
      { id: "diode", label: "Open diode", set: setup({ peak: 20, fault: 1 }) },
      { id: "old", label: "Worn-out reservoir", set: setup({ peak: 20, fault: 2 }) },
    ],
    readouts: [
      { id: "idle", label: "Rail with no load" }, { id: "avg", label: "Rail now, average", hint: "The positive rail. The fall from the unloaded voltage is sag." },
      { id: "ripple", label: "Ripple on the rail", hint: "Positive rail, highest to lowest. At 20 and 40 Hz it includes the movement caused by the music." },
      { id: "pulse", label: "Charging pulses", hint: "Peak, and share of the time that current flows into the positive reservoir" },
      { id: "rms", label: "Current in each winding", hint: "RMS, against the rating" },
      { id: "power", label: "Power delivered, each channel" },
    ],
    height: function (w) { return w < 560 ? 790 : 440; },

    compute: function (p) {
      var tr = SUPPLIES[p.tr], c = { tr: tr, peak: p.peak, freq: p.freq, ohms: p.ohms, channels: p.both ? 2 : 1, cap: from(p.cap) * 1e-6, mains: p.mains / 100, fault: FAULTS[p.fault], seconds: p.cap > 4.1 ? 1.5 : 0.6 };
      var s = M.steady(c), r = { s: s, sum: M.summary(s, p.ohms), tr: tr, idle: tr.peak * c.mains - 0.8, pushed: new Float64Array(N + 1), used: new Float64Array(N + 1) };
      for (var k = 0; k < N; k++) { r.pushed[k + 1] = r.pushed[k] + s.charge[0][k] * 1e-5; r.used[k + 1] = r.used[k] + s.load[0][k] * 1e-5; }
      r.most = Math.max(s.charge[0].reduce(function (m, v) { return Math.max(m, v); }, 0), s.charge[1].reduce(function (m, v) { return Math.max(m, v); }, 0));
      return r;
    },
    read: function (r, p) {
      var q = r.sum, clip = 100 * q.clipped, sag = r.idle - q.avg;
      return {
        idle: "±" + volt(r.idle), avg: volt(q.avg) + (sag > 0.05 ? ", sag " + volt(sag) : ""), ripple: q.ripple < 1e-3 ? "none" : eng(q.ripple, "V", 2),
        pulse: q.pulse < 1e-3 ? "none" : eng(q.pulse, "A", 2) + ", " + (100 * q.duty).toFixed(0) + "% of the time",
        rms: eng(q.rms, "A", 2, 1e-3) + " of " + r.tr.rated.toFixed(1) + " A" + (q.rms > 1.03 * r.tr.rated ? ", too much for long" : ""),
        power: eng(q.power, "W", 3, 1e-3) + (clip > 0.05 ? ", clipped" : ""),
      };
    },
    describe: function (r) { return "Both supply rails and the output over three mains cycles, above the current that recharges the reservoirs. The positive rail averages " + volt(r.sum.avg) + " with " + r.sum.ripple.toFixed(1) + " volts of ripple."; },

    draw: function (g, r, phase, p, turns) {
      var narrow = g.w < 560, wide = narrow ? g.w : g.w * 0.62, k = Math.floor(phase * N) % N, s = r.s, C = g.c, h = narrow ? 290 : 265, top = 60;
      var volts = axes(g, { x: 0, y: 0, w: wide, h: h }, { title: "Rails and output", marks: [40, 0, -40], unit: "V", hi: top, phase: phase, keys: [["rails", C.red], ["output", C.blue], ["wanted, or rectified mains", C.muted]] });
      volts(s.src[0], C.muted, 1, [3, 3]); volts(s.src[1], C.muted, 1, [3, 3], -1);
      if (r.sum.clipped) volts(s.want, C.muted, 1.2, [5, 4]);
      volts(s.out, C.blue, 1.6); volts(s.rail[0], C.red, 2.2); volts(s.rail[1], C.red, 2.2, null, -1);
      var hi = [2, 5, 10, 20, 40].filter(function (v) { return v >= r.most * 1.05; })[0] || 80;
      var amps = axes(g, { x: 0, y: h + 18, w: wide, h: narrow ? 200 : g.h - h - 18 }, { title: "Current, each rail", marks: [hi, 0, -hi], unit: "A", hi: hi * 1.12, phase: phase, foot: "50 ms: three mains cycles", keys: [["into the reservoir", C.red], ["to the amplifier", C.green]] });
      amps(s.load[0], C.green, 1.4); amps(s.load[1], C.green, 1.4, null, -1); amps(s.charge[0], C.red, 2); amps(s.charge[1], C.red, 2, null, -1);
      picture(g, narrow ? { x: 0, y: 525, w: g.w, h: g.h - 525 } : { x: wide + 26, y: 0, w: g.w - wide - 26, h: g.h }, r, k, turns, p);
    },
  });

  // A graph around zero. Returns a function that adds a trace; sign -1 draws the negative rail.
  function axes(g, b, o) {
    var C = g.c, left = b.x + 40, w = b.w - 42, top = b.y + 22, h = b.h - 22 - (o.foot ? 18 : 4);
    var Y = function (v) { return top + h * (1 - v / o.hi) / 2; }, x = b.x + b.w;
    g.text(o.title, b.x, b.y + 11, { bold: true });
    o.keys.slice().reverse().forEach(function (q) { g.text(q[0], x, b.y + 11, { size: 11, align: "right", color: q[1] }); x -= g.ctx.measureText(q[0]).width + 9; });
    o.marks.forEach(function (v) {
      g.line([[left, Y(v)], [left + w, Y(v)]], { color: C.grid, width: 1 });
      g.text((v < 0 ? "−" : "") + Math.abs(v) + (v ? " " + o.unit : ""), left - 5, Y(v) + 4, { size: 10.5, align: "right", color: C.muted });
    });
    if (o.foot) g.text(o.foot, left + w, top + h + 14, { size: 10.5, align: "right", color: C.muted });
    g.line([[left + w * o.phase, top], [left + w * o.phase, top + h]], { color: C.muted, width: 1, dash: [3, 3] });
    return function (y, color, width, dash, sign) {
      var pts = [], step = Math.max(1, Math.floor(N / (2 * w)));
      for (var k = 0; k < N; k += step) pts.push([left + w * k / N, Y(Math.max(-o.hi, Math.min(o.hi, (sign || 1) * y[k])))]);
      g.line(pts, { color: color, width: width, dash: dash });
    };
  }

  // The positive half of the supply, with the reservoir drawn as the chapter's water tower.
  function picture(g, b, r, k, turns, p) {
    var C = g.c, c = g.ctx, s = r.s, v = s.rail[0][k], ic = s.charge[0][k], il = s.load[0][k], y = b.y + 58, base = Math.min(b.y + b.h - 52, b.y + 330);
    var x0 = b.x + 26, x1 = b.x + b.w * 0.5, x2 = b.x + b.w - 26, tw = Math.min(84, b.w * 0.3), ty = y + 34, th = base - ty - 26;
    var into = (r.pushed[k] + turns * r.pushed[N]) * PIXELS, out = (r.used[k] + turns * r.used[N]) * PIXELS, old = p.fault === 2;
    g.text("The positive rail, now", b.x, b.y + 11, { bold: true });
    g.line([[x0, y], [x2, y]], { width: 1.6 }); g.line([[x0, base], [x2, base]], { width: 1.6 });
    [[x0, "Mains"], [x2, "Amp"]].forEach(function (q) {
      g.line([[q[0], y], [q[0], base]], { width: 1.6 });
      c.fillStyle = C.card; c.strokeStyle = C.ink; c.lineWidth = 1.5; c.fillRect(q[0] - 24, (y + base) / 2 - 16, 48, 32); c.strokeRect(q[0] - 24, (y + base) / 2 - 16, 48, 32);
      g.text(q[1], q[0], (y + base) / 2 + 4, { size: 11.5, align: "center" });
    });
    // Tank: level is the rail voltage
    g.line([[x1, y], [x1, ty]], { width: 1.6 }); g.line([[x1, ty + th], [x1, base]], { width: 1.6 });
    c.fillStyle = C.card; c.fillRect(x1 - tw / 2, ty, tw, th);
    var level = th * Math.min(1, v / FULL);
    c.fillStyle = C.red; c.globalAlpha = 0.3; c.fillRect(x1 - tw / 2, ty + th - level, tw, level); c.globalAlpha = 1;
    c.strokeStyle = C.ink; c.lineWidth = 1.6; c.setLineDash(old ? [4, 3] : []); c.strokeRect(x1 - tw / 2, ty, tw, th); c.setLineDash([]);
    if (p.peak) {
      var need = ty + th * (1 - (p.peak + 2) / FULL);
      g.line([[x1 - tw / 2, need], [x1 + tw / 2, need]], { color: C.blue, width: 1.5, dash: [4, 3] });
      g.text("needed", x1, need + 13, { size: 10.5, align: "center", color: C.blue });
    }
    g.text(volt(v), x1, ty + th - 10, { bold: true, align: "center" });
    // Diode: filled while it conducts
    var d = (x0 + x1 - tw / 2) / 2 + 4, on = ic > 0;
    c.beginPath(); c.moveTo(d - 8, y - 8); c.lineTo(d - 8, y + 8); c.lineTo(d + 7, y); c.closePath();
    c.fillStyle = on ? C.red : C.card; c.strokeStyle = on ? C.red : C.ink; c.fill(); c.stroke(); g.line([[d + 7, y - 8], [d + 7, y + 8]], { color: on ? C.red : C.ink, width: 2 });
    g.flow([[x0, base], [x0, (y + base) / 2 + 16]], into, { color: C.red }); g.flow([[x0, (y + base) / 2 - 16], [x0, y], [d - 9, y]], into, { color: C.red });
    g.flow([[d + 9, y], [x1, y]], into, { color: C.red });
    g.flow([[x1, y], [x2, y], [x2, (y + base) / 2 - 16]], out, { color: C.green }); g.flow([[x2, (y + base) / 2 + 16], [x2, base], [x1, base]], out, { color: C.green });
    g.flow([[x1, base], [x0, base]], into, { color: C.red });
    g.text("in: " + ic.toFixed(1) + " A", x0 - 24, y - 18, { size: 12, color: C.red }); g.text("out: " + il.toFixed(1) + " A", x2 + 24, y - 18, { size: 12, align: "right", color: C.green });
    g.text(on ? "The mains is refilling the reservoir." : il > 0.01 ? "The reservoir is on its own." : "Nothing flows.", b.x + b.w / 2, base + 24, { align: "center" });
    if (p.fault) g.text(p.fault === 1 ? "Every second pulse is missing." : "A tenth of the capacitance is left.", b.x + b.w / 2, base + 42, { size: 11.5, align: "center", color: C.red });
  }
})();
