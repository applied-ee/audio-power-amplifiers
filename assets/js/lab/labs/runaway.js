// Lab: thermal tracking and thermal runaway, for "Bias Networks".
// It runs live. Conditions can change at any moment, as on a real amplifier.
(function () {
  "use strict";
  var M = window.AmpModels.thermal, eng = window.AmpLab.eng;
  var AIR = 25, LIMIT = 150, DEAD = 200, STEP = 0.05, EVERY = 3, WINDOW = 60;     // C, C, C, s, s, minutes
  var deg = function (rise) { return Math.round(rise + AIR) + " °C"; };
  function setup(c) { return Object.assign({ place: 0, contact: 100, rcs: M.RCS, trim: 0 }, c); }

  window.AmpLab.register("runaway", {
    transport: false,
    controls: [
      { id: "music", type: "select", label: "Music", value: 0, options: [[0, "Silence"], [20, "Moderate, 20 W of heat"], [40, "Loud, 40 W of heat"]] },
      { id: "place", type: "select", label: "Sensor sits on", value: 0, options: [[0, "The heatsink"], [1, "A transistor"]] },
      { id: "contact", type: "range", label: "Sensor contact", min: 0, max: 100, step: 5, value: 100, format: function (v) { return v + "%"; } },
      { id: "rcs", type: "range", label: "Transistor mounting", min: 0.3, max: 5, step: 0.1, value: M.RCS, format: function (v) { return v.toFixed(1) + " °C/W"; } },
      { id: "trim", type: "range", label: "Bias trimmer", min: -200, max: 100, step: 5, value: 0, format: function (v) { return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v) + " mV"; } },
      { id: "power", type: "check", label: "Power on", value: 1 },
      { id: "pace", type: "select", label: "One second shows", value: 60, options: [[10, "10 seconds"], [60, "1 minute"], [300, "5 minutes"]] },
    ],
    presets: [
      { id: "ok", label: "Healthy", set: setup() },
      { id: "half", label: "Sensor half loose", set: setup({ contact: 50 }) },
      { id: "off", label: "Sensor fallen off", set: setup({ contact: 0 }) },
      { id: "dry", label: "Transistors badly mounted", set: setup({ rcs: 3 }), pace: 10 },
      { id: "close", label: "Sensor on a transistor", set: setup({ place: 1 }) },
    ],
    readouts: [
      { id: "iq", label: "Idle current" }, { id: "junc", label: "Transistor junctions" },
      { id: "sink", label: "Heatsink" }, { id: "sense", label: "What the sensor feels" },
      { id: "loop", label: "S, warmth that comes back", hint: "The share of one extra degree that returns around the loop, if the present current stayed. Above 1, nothing settles." },
      { id: "time", label: "Time" },
    ],
    height: function (w) { return w < 560 ? 640 : 380; },
    compute: function () { return shared; },
    read: function (r, p) {
      var s = r.stage;
      if (!s) return {};
      var S = s.loop(use(p)), m = Math.floor(s.t / 60), off = !p.power || r.dead;
      return {
        iq: r.dead ? "destroyed" : eng(s.i, "A", 3, 1e-6), junc: deg(s.junc), sink: deg(s.sink), sense: deg(s.sense),
        loop: off ? "—" : S.toFixed(2) + (S < 1 ? "" : ", running away"),
        time: m + " min " + String(Math.floor(s.t - 60 * m)).padStart(2, "0") + " s",
      };
    },
    describe: function (r, p) { return "Output transistors and a bias sensor on a heatsink, beside graphs of idle current and temperature. Sensor contact " + p.contact + " percent."; },

    setup: function (api) {
      var p = api.params, r = shared, row = api.row(), go = api.button("Start", row), cold = api.button("Start from cold", row), running = false, kept = null;
      var warn = document.createElement("p");
      go.classList.add("lab-play");
      warn.className = "lab-warn"; warn.setAttribute("role", "status"); row.after(warn);

      function begin(fromCold) {
        r.stage = new M.Stage(p.place === 1, fromCold); r.dead = false; r.log = []; r.flow = r.out = r.owed = 0; warn.textContent = "";
        kept = p.place; note();
      }
      function note() { var s = r.stage; r.log.push({ t: s.t / 60, i: s.i, junc: s.junc + AIR, sink: s.sink + AIR, sense: s.sense + AIR, music: p.music }); r.next = s.t + EVERY; }
      function run(on) { running = on && !r.dead; go.textContent = running ? "Pause" : "Start"; api.live(running); }
      go.addEventListener("click", function () { if (r.dead) begin(false); run(!running); });
      cold.addEventListener("click", function () { begin(true); api.changed(); run(true); });
      begin(false);

      return {
        preset: function (s) {                     // applied to the amplifier as it is now, hot or cold
          if (r.dead) begin(false);
          if (s.pace || p.pace === 10) p.pace = s.pace || 60;
          run(true);
        },
        restart: function (linked) { begin(false); run(linked); },
        changed: function () { if (p.place !== kept) begin(false); },          // a sensor that is moved is set up again
        advance: function (seconds) {
          var f = use(p), s = r.stage;
          r.owed += seconds * p.pace;
          for (; r.owed >= STEP && !r.dead; r.owed -= STEP) {
            s.step(STEP, f);
            r.flow += s.p * STEP; r.out += s.sink * STEP;
            if (s.t >= r.next) note();
            if (s.junc + AIR >= DEAD) {
              r.dead = true; note(); run(false);
              warn.textContent = "After " + (s.t / 60).toFixed(1) + " minutes a junction reached " + DEAD + " °C, and the transistors are destroyed. The heatsink was at " + deg(s.sink) + ". Press Start for a repaired amplifier with the same settings, or Reset for a healthy one.";
            }
          }
          while (r.log.length && r.log[0].t < s.t / 60 - WINDOW - 1) r.log.shift();
        },
      };
    },

    draw: function (g, r, phase, p) {
      var narrow = g.w < 560, wide = narrow ? g.w : g.w * 0.42;
      picture(g, { x: 0, y: 0, w: wide, h: narrow ? 270 : g.h }, r, p);
      var x = narrow ? 0 : wide + 24, w = g.w - x, y = narrow ? 285 : 0, h = narrow ? 160 : 175, C = g.c;
      var last = r.log[r.log.length - 1], end = Math.max(20, Math.ceil(last.t / 10) * 10), from = Math.max(0, end - WINDOW);
      var most = r.log.reduce(function (m, q) { return Math.max(m, q.i); }, 0);
      var top = [0.2, 0.4, 0.8, 2, 4, 8, 20, 40, 80].filter(function (v) { return v > most * 1.05; })[0] || 200;
      var at = { from: from, end: end, log: r.log, dead: r.dead };
      chart(g, { x: x, y: y, w: w, h: h }, at, { title: "Idle current", hi: top, ticks: 4, unit: function (v) { return v ? eng(v, "A", 2) : "0"; }, lines: [{ id: "i", color: C.blue }] });
      chart(g, { x: x, y: y + h + 22, w: w, h: h }, at, { title: "Temperature", hi: 200, ticks: 4, unit: function (v) { return v + " °C"; }, limit: LIMIT,
        lines: [{ id: "junc", color: C.red, name: "junctions" }, { id: "sink", color: C.green, name: "heatsink" }, { id: "sense", color: C.muted, name: "sensor", dash: [4, 3] }] });
    },
  });

  // One amplifier per page: compute() hands the framework this, and advance() changes it.
  var shared = { stage: null, log: [], dead: false, flow: 0, out: 0, owed: 0 };
  function use(p) { return { music: p.music, rcs: p.rcs, contact: p.contact / 100, trim: p.trim / 1000, power: !!p.power }; }

  // --- Graphs against time ------------------------------------------------------------
  function chart(g, b, at, o) {
    var C = g.c, left = b.x + 44, w = b.w - 44, top = b.y + 24, h = b.h - 42;
    var X = function (t) { return left + w * (t - at.from) / (at.end - at.from); }, Y = function (v) { return top + h * (1 - Math.min(1, v / o.hi)); };
    var log = at.log.filter(function (q) { return q.t >= at.from; });
    g.text(o.title, b.x, b.y + 11, { bold: true });
    g.ctx.fillStyle = C.grid; g.ctx.globalAlpha = 0.45;                // shaded while music plays
    for (var k = 1, on = -1; k <= log.length; k++) {
      var plays = k < log.length && log[k].music > 0;
      if (plays && on < 0) on = k - 1;
      if (!plays && on >= 0) { g.ctx.fillRect(X(log[on].t), top, X(log[k - 1].t) - X(log[on].t), h); on = -1; }
    }
    g.ctx.globalAlpha = 1;
    for (k = 0; k <= o.ticks; k++) {
      var v = o.hi * k / o.ticks;
      g.line([[left, Y(v)], [left + w, Y(v)]], { color: C.grid, width: 1 });
      g.text(o.unit(v), left - 5, Y(v) + 4, { size: 10.5, align: "right", color: C.muted });
    }
    for (k = 0; k <= 4; k++) {
      var t = at.from + (at.end - at.from) * k / 4;
      g.text(Math.round(t) + (k === 4 ? " min" : ""), X(t), top + h + 13, { size: 10.5, align: k === 4 ? "right" : "center", color: C.muted });
    }
    if (o.limit) { g.line([[left, Y(o.limit)], [left + w, Y(o.limit)]], { color: C.red, width: 1, dash: [6, 4] }); g.text("usual rating", left + 4, Y(o.limit) - 4, { size: 10.5, color: C.red }); }
    var edge = b.x + b.w;
    o.lines.slice().reverse().forEach(function (l) {
      g.line(log.map(function (q) { return [X(q.t), Y(q[l.id])]; }), { color: l.color, width: 2, dash: l.dash });
      var q = log[log.length - 1];
      g.ctx.beginPath(); g.ctx.arc(X(q.t), Y(q[l.id]), 3, 0, 7); g.ctx.fillStyle = l.color; g.ctx.fill();
      if (l.name) { g.text(l.name, edge, b.y + 11, { size: 11, align: "right", color: l.color }); edge -= g.ctx.measureText(l.name).width + 10; }
    });
    if (at.dead) { var z = log[log.length - 1]; g.text("✕", X(z.t), Y(z[o.lines[0].id]) + 5, { bold: true, size: 16, align: "center", color: C.red }); }
  }

  // --- The heatsink, seen from the side ---------------------------------------------------
  // Color shows temperature. Every part also carries its number.
  function heat(t) {
    var s = [[25, 96, 125, 165], [60, 214, 168, 64], [110, 226, 98, 40], [200, 190, 18, 24]], k = 0;
    while (k < 2 && t > s[k + 1][0]) k++;
    var f = Math.min(1, Math.max(0, (t - s[k][0]) / (s[k + 1][0] - s[k][0])));
    return "rgb(" + [1, 2, 3].map(function (j) { return Math.round(s[k][j] + f * (s[k + 1][j] - s[k][j])); }).join(",") + ")";
  }
  function box(g, x, y, w, h, t) { var c = g.ctx; c.fillStyle = heat(t); c.fillRect(x, y, w, h); c.strokeStyle = g.c.ink; c.lineWidth = 1; c.strokeRect(x, y, w, h); }

  function picture(g, b, r, p) {
    var s = r.stage, C = g.c, mid = b.x + b.w / 2, base = b.y + b.h * (b.h > 300 ? 0.47 : 0.56), tw = b.w * 0.2, th = 34;
    var gap = Math.min(12, Math.max(0, (p.rcs - 0.5) * 3)), sink = s.sink + AIR, ends = [b.x + b.w * 0.2, b.x + b.w * 0.8];
    g.text("Heat", b.x, b.y + 11, { bold: true });
    g.text(p.power && !r.dead ? (2 * s.p).toFixed(0) + " W into the heatsink" : "no heat made", b.x + b.w, b.y + 11, { align: "right", size: 11, color: C.muted });
    // Heatsink and fins
    box(g, b.x + 4, base, b.w - 8, 22, sink);
    var n = 9, fw = (b.w - 8) / (2 * n - 1), fh = Math.min(90, b.h * 0.22);
    for (var k = 0; k < n; k++) box(g, b.x + 4 + 2 * k * fw, base + 22, fw, fh, sink);
    g.text("Heatsink " + deg(s.sink), mid, base + 15, { align: "center", bold: true, color: sink < 100 ? "#111" : "#fff" });
    for (k = 1; k < n; k += 2) g.flow([[b.x + 4 + (2 * k - 0.5) * fw, base + 26], [b.x + 4 + (2 * k - 0.5) * fw, base + 22 + fh + 26]], r.out / 60, { color: heat(sink), radius: 2.2 });
    g.text("to the air, " + AIR + " °C", mid, base + fh + 64, { align: "center", size: 11, color: C.muted });
    // Output transistors: case, and the junction inside
    ends.forEach(function (x, j) {
      var y = base - th - gap;
      if (gap) g.text("poor contact", x, base + 38 + fh + 26, { align: "center", size: 11, color: C.red });
      box(g, x - tw / 2, y, tw, th, s.case + AIR);
      box(g, x - tw * 0.22, y + th - 14, tw * 0.44, 9, s.junc + AIR);
      g.text(j ? "PNP" : "NPN", x, y - 36, { align: "center", bold: true });
      g.text(r.dead ? "destroyed" : "junction " + deg(s.junc), x, y - 21, { align: "center", size: 11, color: r.dead ? C.red : C.ink });
      g.text("case " + deg(s.case), x, y - 7, { align: "center", size: 11, color: C.muted });
      if (gap) g.line([[x - tw / 2, base - gap / 2], [x + tw / 2, base - gap / 2]], { color: C.red, dash: [2, 3], width: 1 });
    });
    // Bias sensor: lifts off as contact is lost
    var lift = (1 - p.contact / 100) * 34, onT = p.place === 1, sx = onT ? ends[0] + tw / 2 + 13 : mid, sy = base - 18 - lift - (onT ? gap + 8 : 0);
    box(g, sx - 11, sy, 22, 18, s.sense + AIR);
    if (onT) g.line([[ends[0] + tw / 2, sy + 9], [sx - 11, sy + 9]], { color: C.ink, width: 2, dash: lift ? [2, 3] : [] });
    else if (lift) g.line([[sx, sy + 18], [sx, base]], { color: C.muted, width: 1, dash: [2, 3] });
    g.text("Sensor", onT ? mid + 6 : sx, base - 92, { align: "center", bold: true });
    g.text("feels " + deg(s.sense), onT ? mid + 6 : sx, base - 77, { align: "center", size: 11, color: C.muted });
  }
})();
