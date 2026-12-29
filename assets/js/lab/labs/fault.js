// Lab: one hidden fault, a meter, and a parts drawer, for "Bring-Up and Troubleshooting".
// The drawing is a panel of 350 by 470 units for the voltage half and another for the output half.
(function () {
  "use strict";
  var M = window.AmpModels.faults, JOBS = window.AmpModels.jobs.JOBS, W = 350, H = 470;
  // Test points: node, name, panel, x, y
  var POINTS = [["0", "0 V", 0, 26, 258], ["out", "Output (before the relay)", 1, 330, 232], ["vp", "+ rail", 1, 330, 24], ["vn", "− rail", 1, 330, 446], ["vpf", "Filtered + rail", 0, 40, 24],
    ["a", "Input (after C1)", 0, 24, 208], ["b1", "Q1 base", 0, 74, 208], ["fb", "Q2 base (feedback)", 0, 234, 208], ["g1", "Between R32 and C10", 0, 234, 262], ["e1", "Q1 emitter", 0, 100, 236], ["e2", "Q2 emitter", 0, 200, 236],
    ["t", "Tail (Q3 collector)", 0, 150, 286], ["led", "LED (bases of Q3 and Q9)", 0, 62, 322], ["e3", "Q3 emitter", 0, 150, 352], ["c1", "Q1 collector", 0, 100, 150], ["c2", "Q2 collector", 0, 200, 126],
    ["e5", "Q5 emitter", 0, 100, 74], ["e4", "Q4 emitter", 0, 200, 74], ["b7", "Q7 base (Q6 emitter)", 0, 290, 112], ["e7", "Q7 emitter", 1, 60, 84], ["vas", "Top of the spreader", 1, 60, 160], ["bb", "Q10 base", 1, 22, 232],
    ["vlo", "Bottom of the spreader", 1, 60, 305], ["e9", "Q9 emitter", 1, 60, 402], ["bd1", "Q11 base", 1, 120, 160], ["ed1", "Q11 emitter", 1, 155, 192], ["ed2", "Q12 emitter", 1, 155, 273], ["bd2", "Q12 base", 1, 120, 305],
    ["eo1", "Q13 emitter", 1, 222, 142], ["eo2", "Q14 emitter", 1, 300, 142], ["eo3", "Q15 emitter", 1, 222, 322], ["eo4", "Q16 emitter", 1, 300, 322]];
  var PARTS = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15", "Q16", "D1", "C10", "R1", "R2", "R3", "R4", "R5", "R6", "R8", "R9", "R10", "R11", "R12", "R13", "R14", "R15", "R16", "R17", "R18", "R23", "R24", "R25", "R26", "R31", "R32"];
  var solved = {};
  function fault(n) { return n ? JOBS[n - 1] : null; }
  function reading(n, mode, red, black) {                              // volts between the leads
    if (red === black) return 0;
    if (mode) return M.test(fault(n), red, black);
    return M.volts(fault(n), red, black, solved[n] = solved[n] || M.run(fault(n)));
  }
  function show(v, mode) {
    if (mode) return v > 2.9 ? "open" : (v < 0 ? "−" : "") + Math.abs(v).toFixed(3) + " V";
    var a = Math.abs(v), sign = v < 0 ? "−" : "";
    if (a < 0.00005) return "0.0 mV";
    return sign + (a < 0.3995 ? (1000 * a).toFixed(1) + " mV" : a < 3.9995 ? a.toFixed(3) + " V" : a < 39.995 ? a.toFixed(2) + " V" : a.toFixed(1) + " V");
  }
  var choices = POINTS.map(function (q, k) { return [k, q[1]]; });

  window.AmpLab.register("fault", {
    transport: false,
    controls: [
      { id: "job", type: "select", label: "On the bench", value: 1, options: [[0, "A healthy channel"]].concat(JOBS.map(function (j, k) { return [k + 1, "Job " + (k + 1)]; })) },
      { id: "mode", type: "select", label: "Meter", value: 0, options: [[0, "DC volts, power on"], [1, "Diode test, power off"]] },
      { id: "red", type: "select", label: "Red lead", value: 1, options: choices },
      { id: "black", type: "select", label: "Black lead", value: 0, options: choices },
      { id: "compare", type: "check", label: "Read the working channel too", value: 1 },
    ],
    readouts: [
      { id: "meter", label: "The meter reads" }, { id: "good", label: "The working channel reads" },
      { id: "count", label: "Readings taken" }, { id: "swaps", label: "Good parts replaced" },
    ],
    height: function (w) { return w < 560 ? Math.round(2 * H * w / W) : Math.round(H * w / (2 * W)); },
    compute: function (p) {
      var r = POINTS[p.red][0], b = POINTS[p.black][0];
      return { v: reading(p.job, p.mode, r, b), good: reading(0, p.mode, r, b) };
    },
    read: function (r, p) {
      return { meter: show(r.v, p.mode), good: p.compare ? show(r.good, p.mode) : "—", count: p.job ? String(state.log.length) : "—", swaps: p.job ? String(state.swaps) : "—" };
    },
    describe: function (r, p) { return "Schematic of the Class AB amplifier with test points. The red lead is on " + POINTS[p.red][1] + " and the black lead is on " + POINTS[p.black][1] + ". The meter reads " + show(r.v, p.mode) + "."; },

    setup: function (api) {
      var p = api.params, row = api.row(), next = api.button("Another job", row), lead = api.button("", row), black = false;
      next.classList.add("lab-play");
      function el(tag, cls, parent) { var e = document.createElement(tag); if (cls) e.className = cls; if (parent) parent.appendChild(e); return e; }
      var says = el("p", "lab-symptom"); row.before(says);
      var tools = el("div", "lab-row"), hold = el("label", "lab-control", tools); row.after(tools);
      el("span", "", hold).textContent = "The faulty part is";
      var pick = el("select", "", hold); [""].concat(PARTS).forEach(function (n) { var o = el("option", "", pick); o.value = n; o.textContent = n || "choose"; });
      var swap = api.button("Replace it", tools), tell = api.button("Show the answer", tools);
      var verdict = el("p", "lab-warn"); verdict.setAttribute("role", "status"); tools.after(verdict);
      var log = el("ol", "lab-log"); verdict.after(log);

      function leads() { lead.textContent = "A tap moves the " + (black ? "black" : "red") + " lead"; }
      function begin() {
        state.log = []; state.swaps = 0; state.job = p.job; state.over = false; pick.value = ""; verdict.textContent = "";
        says.textContent = p.job ? "Job " + p.job + ". " + JOBS[p.job - 1].symptom : "A healthy channel, for learning what the readings should be.";
        tools.hidden = !p.job;
      }
      function reveal() {
        var j = JOBS[p.job - 1], k = j.key, mode = k[0] === "diode" ? 1 : 0, name = function (n) { return POINTS.filter(function (q) { return q[0] === n; })[0][1]; };
        return j.part + " is " + (j.how === "open" ? "open" : "shorted") + ". " + j.why + " The reading that settles it: " + (mode ? "diode test, " : "volts, ") + name(k[1]) + " → " + name(k[2]) + ", " + show(reading(p.job, mode, k[1], k[2]), mode) + ". A working channel reads " + show(reading(0, mode, k[1], k[2]), mode) + ".";
      }
      swap.addEventListener("click", function () {
        if (!pick.value) { verdict.textContent = "Choose a part first."; return; }
        if (pick.value === JOBS[p.job - 1].part) {
          verdict.textContent = "Repaired, with " + state.log.length + (state.log.length === 1 ? " reading" : " readings") + " and " + (state.swaps ? state.swaps + (state.swaps === 1 ? " good part" : " good parts") + " replaced for nothing" : "no good part replaced") + ". " + reveal();
          state.over = true;
        } else {
          if (!state.over) state.swaps++;
          verdict.textContent = "A new " + pick.value + " is fitted, and nothing has changed. The old one was good.";
        }
        api.changed();
      });
      tell.addEventListener("click", function () { verdict.textContent = reveal(); state.over = true; });
      next.addEventListener("click", function () { var n; do n = 1 + Math.floor(Math.random() * JOBS.length); while (n === p.job); p.job = n; p.mode = 0; p.red = 1; p.black = 0; api.changed(); });
      lead.addEventListener("click", function () { black = !black; leads(); });
      leads();
      api.canvas.style.cursor = "pointer";
      api.canvas.addEventListener("click", function (e) {
        var box = api.canvas.getBoundingClientRect(), best = 18, hit = -1;
        POINTS.forEach(function (q, k) { var at = place(box.width, q), d = Math.hypot(at.x - (e.clientX - box.left), at.y - (e.clientY - box.top)); if (d < best) { best = d; hit = k; } });
        if (hit < 0) return;
        if (black) p.black = hit; else p.red = hit;
        api.changed();
      });
      begin();
      return {
        restart: function (linked) { if (!linked || p.job !== state.job) begin(); },
        changed: function (r) {
          if (p.job !== state.job) begin();
          var key = [p.mode, p.red, p.black].join(), text = (p.mode ? "Diode test, " : "Volts, ") + POINTS[p.red][1] + " → " + POINTS[p.black][1] + ": " + show(r.v, p.mode);
          if (p.red !== p.black && !state.log.some(function (q) { return q.key === key; })) state.log.push({ key: key, text: text, good: show(r.good, p.mode) });
          log.textContent = "";
          state.log.slice(-8).forEach(function (q, k, all) { var i = el("li", "", log); if (!k) log.start = state.log.length - all.length + 1; i.textContent = q.text + (p.compare && p.job ? " (working channel " + q.good + ")" : ""); });
          api.write();
        },
      };
    },
    draw: function (g, r, phase, p) { schematic(g, p); },
  });
  var state = { log: [], swaps: 0, job: -1, over: false };

  function place(w, q) { var narrow = w < 560, s = narrow ? w / W : w / (2 * W); return { x: s * (q[3] + (narrow ? 0 : q[2] * W)), y: s * (q[4] + (narrow ? q[2] * H : 0)), s: s }; }

  function schematic(g, p) {
    var C = g.c, c = g.ctx, narrow = g.w < 560, s = narrow ? g.w / W : g.w / (2 * W);
    function wire() { g.line(Array.prototype.slice.call(arguments), { width: 1.3 }); }
    function name(t, x, y, o) { g.text(t, x, y, Object.assign({ size: 10.5 }, o)); }
    function ground(x, y) { g.line([[x - 8, y], [x + 8, y]], { width: 1.6 }); g.line([[x - 4, y + 4], [x + 4, y + 4]], { width: 1.6 }); }
    function box(x, y, w, h) { c.fillStyle = C.card; c.strokeStyle = C.ink; c.lineWidth = 1.3; c.fillRect(x, y, w, h); c.strokeRect(x, y, w, h); }
    function rv(x, y0, y1, a, b, left) { box(x - 5, y0, 10, y1 - y0); var m = (y0 + y1) / 2, o = { align: left ? "right" : "left" }, d = left ? -9 : 9; name(a, x + d, m - 1, o); name(b, x + d, m + 10, Object.assign({ color: C.muted }, o)); }
    function rh(x0, x1, y, a, b) { box(x0, y - 5, x1 - x0, 10); name(a, (x0 + x1) / 2, y - 9, { align: "center" }); name(b, (x0 + x1) / 2, y + 16, { align: "center", color: C.muted }); }
    // A transistor. up: 1 if the collector is at the top. npn: the arrow leaves by the emitter. right: base on the right.
    function bjt(x, y, npn, label, right, tx, ty) {
      var d = right ? 1 : -1, bx = x + 9 * d, e = npn ? 1 : -1;
      c.beginPath(); c.arc(x + 2 * d, y, 14, 0, 7); c.fillStyle = C.card; c.fill(); c.strokeStyle = C.muted; c.lineWidth = 1; c.stroke();
      g.line([[bx, y - 9], [bx, y + 9]], { width: 2.4 }); wire([bx, y], [x + 18 * d, y]);
      wire([bx, y - 4], [x, y - 13], [x, y - 20]); wire([bx, y + 4], [x, y + 13], [x, y + 20]);
      var from = [bx, y + 4 * e], to = [x, y + 13 * e], a = Math.atan2(to[1] - from[1], to[0] - from[0]) + (npn ? 0 : Math.PI), tip = npn ? to : [bx - 1.5 * d, y + 5.5 * e];
      c.beginPath(); c.moveTo(tip[0], tip[1]); c.lineTo(tip[0] - 7 * Math.cos(a - 0.45), tip[1] - 7 * Math.sin(a - 0.45)); c.lineTo(tip[0] - 7 * Math.cos(a + 0.45), tip[1] - 7 * Math.sin(a + 0.45)); c.closePath(); c.fillStyle = C.ink; c.fill();
      name(label, tx === undefined ? x + 16 : tx, ty === undefined ? y + 4 : ty, { bold: true, align: tx !== undefined && tx < x ? "right" : "left" });
    }
    c.save(); c.scale(s, s);

    // --- The voltage half ---
    wire([40, 24], [W, 24]); wire([40, 446], [W, 446]);
    wire([100, 24], [100, 75]); rv(100, 36, 62, "R9", "68 Ω", true); wire([200, 24], [200, 75]); rv(200, 36, 62, "R8", "68 Ω");
    wire([100, 115], [100, 190]); wire([200, 115], [200, 190]); wire([118, 95], [182, 95]); wire([150, 95], [150, 126], [200, 126]);
    bjt(100, 95, false, "Q5", true, 82, 99); bjt(200, 95, false, "Q4", false, 217, 99);
    wire([100, 150], [272, 150]); wire([290, 24], [290, 130]); rv(290, 42, 88, "R11", "2.2 kΩ", true); bjt(290, 150, false, "Q6", false, 306, 154); wire([290, 170], [290, 184]); ground(290, 184); wire([290, 112], [W, 112]);
    wire([24, 208], [82, 208]); rh(36, 62, 208, "R1  1 kΩ", ""); wire([24, 208], [24, 262]); rv(24, 218, 246, "R2", "22 k"); ground(26, 262);
    wire([100, 228], [100, 286], [200, 286], [200, 228]); rv(100, 246, 272, "R3", "100 Ω"); rv(200, 246, 272, "R4", "100 Ω", true); bjt(100, 208, true, "Q1", false, 116, 212); bjt(200, 208, true, "Q2", true, 184, 212);
    wire([218, 208], [304, 208]); rh(252, 286, 208, "R31", "22 kΩ"); name("Output", 308, 212, { color: C.blue });
    wire([234, 208], [234, 274]); rv(234, 222, 250, "R32", "806 Ω"); g.line([[224, 274], [244, 274]], { width: 1.8 }); g.line([[224, 280], [244, 280]], { width: 1.8 }); wire([234, 280], [234, 292]); ground(234, 292); name("C10", 250, 281);
    wire([150, 286], [150, 302]); wire([150, 342], [150, 446]); rv(150, 366, 396, "R5", "560 Ω"); bjt(150, 322, true, "Q3", false, 166, 326); wire([132, 322], [62, 322]);
    wire([62, 286], [62, 446]); rv(62, 288, 312, "R6", "22 k"); g.line([[54, 280], [70, 280]], { width: 1.6 }); wire([62, 280], [62, 288]); name("0 V", 48, 284, { align: "right", color: C.muted });
    c.fillStyle = C.card; c.strokeStyle = C.ink; c.lineWidth = 1.4; c.beginPath(); c.moveTo(54, 420); c.lineTo(70, 420); c.lineTo(62, 434); c.closePath(); c.fill(); c.stroke(); g.line([[54, 434], [70, 434]], { width: 1.8 }); name("D1", 76, 432); name("LED", 50, 432, { align: "right", color: C.muted });
    wire([62, 408], [W, 408]);
    name("filtered + rail", 48, 16, { color: C.muted });
    if (narrow) { name("to A", W - 4, 106, { align: "right", bold: true, color: C.green }); name("to B", W - 4, 402, { align: "right", bold: true, color: C.green }); name("− rail", W - 4, 460, { align: "right", color: C.muted }); }

    // --- The output half ---
    c.translate(narrow ? 0 : W, narrow ? H : 0);
    wire([0, 24], [74, 24]); wire([110, 24], [340, 24]); rh(78, 106, 24, "", ""); wire([74, 24], [78, 24]); wire([106, 24], [110, 24]); name("R10  22 Ω", 92, 44, { align: "center" }); wire([0, 446], [340, 446]);
    wire([60, 24], [60, 92]); rv(60, 38, 66, "R12", "47 Ω", true); wire([0, 112], [42, 112]); bjt(60, 112, false, "Q7", false, 76, 116); wire([60, 132], [60, 212]);
    // Q8 watches R12 and holds the drive back
    box(82, 62, 34, 18); name("Q8", 99, 75, { align: "center", bold: true }); g.line([[60, 78], [82, 74]], { width: 1, dash: [3, 3], color: C.muted }); name("current limit", 82, 92, { size: 9.5, color: C.muted });
    wire([22, 160], [60, 160]); wire([22, 160], [22, 305], [60, 305]); rv(22, 174, 206, "R14", "3.3 k"); rv(22, 256, 286, "R15", "trim"); wire([22, 232], [42, 232]); bjt(60, 232, true, "Q10", false, 76, 236); wire([60, 252], [60, 355]);
    wire([0, 408], [12, 408], [12, 375], [42, 375]); bjt(60, 375, true, "Q9", false, 76, 379); wire([60, 395], [60, 446]); rv(60, 408, 436, "R13", "200 Ω");
    wire([60, 160], [137, 160]); rh(80, 108, 160, "R16", "47 Ω"); wire([60, 305], [137, 305]); rh(80, 108, 305, "R17", "47 Ω");
    wire([155, 24], [155, 140]); wire([155, 180], [155, 285]); wire([155, 325], [155, 446]); rv(155, 210, 254, "R18", "100 Ω"); bjt(155, 160, true, "Q11", false, 146, 138); bjt(155, 305, false, "Q12", false, 146, 334);
    wire([155, 192], [180, 192], [180, 62], [262, 62], [262, 110], [282, 110]); wire([180, 110], [204, 110]); wire([155, 273], [180, 273], [180, 402], [262, 402], [262, 355], [282, 355]); wire([180, 355], [204, 355]);
    [[222, "Q13", "R23", "Q15", "R25"], [300, "Q14", "R24", "Q16", "R26"]].forEach(function (d) {
      wire([d[0], 24], [d[0], 90]); wire([d[0], 130], [d[0], 335]); wire([d[0], 375], [d[0], 446]);
      bjt(d[0], 110, true, d[1]); bjt(d[0], 355, false, d[3]); rv(d[0], 158, 190, d[2], "0.22 Ω"); rv(d[0], 274, 306, d[4], "0.22 Ω");
    });
    wire([222, 232], [330, 232]); [222, 300].forEach(function (x) { c.beginPath(); c.arc(x, 232, 2.6, 0, 7); c.fillStyle = C.ink; c.fill(); }); name("Output", 340, 250, { align: "right", bold: true, color: C.blue });
    name("+ rail", 324, 16, { align: "right", color: C.muted }); name("− rail", 324, 460, { align: "right", color: C.muted });
    if (narrow) { name("A", 4, 106, { bold: true, color: C.green }); name("B", 2, 402, { bold: true, color: C.green }); }
    c.restore();

    // Test points and leads
    POINTS.forEach(function (q, k) {
      var at = place(g.w, q);
      c.beginPath(); c.arc(at.x, at.y, 4, 0, 7); c.fillStyle = C.card; c.fill(); c.strokeStyle = C.blue; c.lineWidth = 2; c.stroke();
    });
    [[p.black, C.ink, "−", 1], [p.red, C.red, "+", -1]].forEach(function (l) {
      var at = place(g.w, POINTS[l[0]]);
      c.beginPath(); c.arc(at.x, at.y, 8, 0, 7); c.fillStyle = l[1]; c.fill(); c.strokeStyle = C.card; c.lineWidth = 1.5; c.stroke();
      g.text(l[2], at.x, at.y + 4.5, { bold: true, size: 14, align: "center", color: C.card });
    });
  }
})();
