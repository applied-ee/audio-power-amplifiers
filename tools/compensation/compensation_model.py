#!/usr/bin/env python3
"""Loop gain, phase margin and step response, used by "Frequency Compensation".

Standard library only. Small-signal model of the running example: an input
stage (7.9 mS), a VAS solved as a two-node circuit (5 mA, gain 200, 20 k at the
collector, 300 pF at the base and 100 pF at the collector, the last two assumed),
and an output stage with one 2 MHz pole (assumed) and 0.29 ohm of resistance.
It ignores the input stage's own delay, base stoppers, wiring, and every change
that comes with signal level. Not a measurement, not a SPICE run.

    python3 compensation_model.py         print the chapter's numbers
    python3 compensation_model.py --loop  loop gain and phase, three ways
    python3 compensation_model.py --step  step response into capacitive loads
"""
import cmath
import math
import sys

G, GM1, GM2, R1, R2, C1, C2 = 28.28, 7.9e-3, 5e-3 / 0.02585, 200 / (5e-3 / 0.02585), 20e3, 300e-12, 100e-12
P_OUT, R_OUT, R_LOAD, RF = 2e6, 0.29, 8.0, 22e3


def network(s, cc=89e-12, rz=0.0, tee=None, shunt=0.0):
    """Admittances (at base, transfer, at collector) of the compensation parts."""
    if tee:
        ca, cb, r = tee
        ya, yb = s * ca, s * cb
        t = ya + yb + 1 / r
        return ya - ya * ya / t, ya * yb / t, yb - yb * yb / t
    y = 1 / (rz + 1 / (s * cc)) if cc else 0
    return y, y, y + s * shunt


def loop(f, p_out=P_OUT, cl=0.0, lead=0.0, gm2=GM2, gm1=GM1, **k):
    s = 2j * math.pi * f
    y11, y12, y22 = network(s, **k)
    a, b = 1 / R1 + s * C1 + y11, 1 / R2 + s * C2 + y22
    vas = gm1 * (gm2 - y12) / (a * b + y12 * (gm2 - y12))
    zl = 1 / (1 / R_LOAD + s * cl)
    out = zl / (zl + R_OUT) / (1 + 1j * f / p_out)
    rg = RF / (G - 1)
    zf = 1 / (1 / RF + s * lead)
    return vas * out * rg / (rg + zf)


def margin(**k):
    """Frequency where the loop gain is one, and phase margin with the phase unwrapped."""
    prev, phase, f = None, 0.0, 10.0
    while f < 1e9:
        t = loop(f, **k)
        if prev is not None:
            phase += math.degrees(cmath.phase(t / prev))
            if abs(t) < 1:
                return f, 180 + phase
        else:
            phase = math.degrees(cmath.phase(t))
        prev, f = t, f * 1.01
    return f, float("nan")


def closed(f, **k):
    t = loop(f, **k)
    return t / (1 + t)


def step(times, **k):
    """Unit step response, by numerical inversion. Valid only when the loop is stable."""
    n, lo, hi = 2400, 1e3, 1e8
    fs = [lo * (hi / lo) ** (j / n) for j in range(n + 1)]
    re = [closed(f, **k).real for f in fs]
    out = []
    for t in times:
        total = 2 / math.pi * 2 * math.pi * lo * t * re[0]
        for j in range(n):
            w0, w1 = 2 * math.pi * fs[j], 2 * math.pi * fs[j + 1]
            wm = (w0 + w1) / 2
            total += 2 / math.pi * (re[j] + re[j + 1]) / 2 * math.sin(wm * t) / wm * (w1 - w0)
        out.append(total)
    return out


TEE = (178e-12, 178e-12, 1 / (2 * math.pi * 356e-12 * 100e3))


def numbers():
    def show(name, **k):
        f, m = margin(**k)
        s = step([i * 0.05e-6 for i in range(1, 121)], **k) if m > 8 else None
        print(f"{name:34s} fc {f/1e3:8.0f} kHz  margin {m:6.1f}  loop x at 1k {abs(loop(1e3, **k)):7.0f}  20k {abs(loop(2e4, **k)):6.1f} ({20*math.log10(abs(loop(2e4, **k))):.0f} dB)"
              + (f"  overshoot {100*(max(s)-1):.0f}%" if s else "  UNSTABLE" if m < 0 else ""))
    show("no compensation", cc=0)
    for c in (22, 47, 89, 150, 220):
        show(f"Miller {c} pF", cc=c * 1e-12)
    for c in (1e-9, 17.8e-9, 100e-9):
        show(f"to ground {c*1e9:.0f} nF", cc=0, shunt=c)
    show("two-pole", tee=TEE)
    print("two-pole parts", TEE)
    for p in (0.5e6, 1e6, 2e6, 4e6):
        show(f"Miller 89 pF, output pole {p/1e6} MHz", p_out=p)
        show(f"  two-pole, output pole {p/1e6} MHz", p_out=p, tee=TEE)
    for c in (0.1, 0.22, 0.47, 1, 2):
        show(f"load capacitor {c} uF", cl=c * 1e-6)
    for c in (2, 5, 10):
        show(f"lead {c} pF with 1 MHz output", lead=c * 1e-12, p_out=1e6)
    g = 1 / (1 / GM2 + 100)
    print("VAS gm", round(GM2, 3), "zero MHz", GM2 / (2 * math.pi * 89e-12) / 1e6, "with 100 ohm degeneration", g, g / (2 * math.pi * 89e-12) / 1e6)
    show("degenerated VAS", gm2=g)
    show("  with 100 ohm in series", gm2=g, rz=100)
    print("poles before, kHz: base", 1 / (2 * math.pi * R1 * C1) / 1e3, "collector", 1 / (2 * math.pi * R2 * C2) / 1e3)
    d = C1 * C2 + 89e-12 * (C1 + C2)
    print("poles after: Hz", 1 / (2 * math.pi * GM2 * R2 * R1 * 89e-12), "MHz", GM2 * 89e-12 / d / 2 / math.pi / 1e6)
    print("slew: shunt 17.8 nF at 5 V/us needs mA", 17.8e-9 * 5e6 * 1e3)
    print("Onkyo: fc MHz", 18e-3 / (2 * math.pi * 12e-12 * 190) / 1e6, "slew 12 pF", 3.2e-3 / 12e-12 / 1e6, "with 94 pF", 3.2e-3 / 106e-12 / 1e6, "needed", 2 * math.pi * 2e4 * math.sqrt(2 * 80 * 8) / 1e6)
    c = lambda r, x: 1 / (2 * math.pi * r * x)
    print("Marantz kHz: C708", c(1e5, 5e-12) / 1e3, "C709", c(47e3, 150e-12) / 1e3, "C706 pole, zero", c(3.9e3, 1e-9) / 1e3, c(150, 1e-9) / 1e3, "C721", c(560, 500e-12) / 1e3, "C707", c(1e3, 220e-12) / 1e3)
    print("Carver kHz: C107", c(1e3, 100e-12) / 1e3, "C105", c(22e3, 56e-12) / 1e3, "C111", c(220, 68e-9) / 1e3, "C143 vs 22k", c(22e3, 22e-12) / 1e3)


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2"/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, y0, y1, xs, ys):
    d = "".join(f"M{x:.0f} {y0}V{y1}" for x in xs) + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys)
    return f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>'


def loopplot():
    x = lambda f: 60 + 100 * math.log10(f / 100)
    y = lambda d: 40 + (80 - d) * 2
    z = lambda p: 340 + (180 - p) * 0.75
    ticks = ((1e2, "100 Hz"), (1e3, "1 kHz"), (1e4, "10 kHz"), (1e5, "100 kHz"), (1e6, "1 MHz"), (1e7, "10 MHz"))
    b = [grid(60, 560, 40, 280, [x(f) for f, _ in ticks], [y(d) for d in range(-40, 81, 20)]),
         grid(60, 560, 340, 520, [x(f) for f, _ in ticks], [z(p) for p in (180, 120, 60, 0, -60)]),
         f'<path d="M60 {y(0)}H560M60 {z(0):.0f}H560" stroke-width="1.6"/>']
    for k, c in ((dict(cc=0), RED), (dict(cc=89e-12), BLUE), (dict(tee=TEE), GREEN)):
        mag, ph, prev, tot = [], [], None, 0
        for j in range(0, 501):
            f = 100 * 10 ** (j / 100)
            t = loop(f, **k)
            tot = math.degrees(cmath.phase(t)) if prev is None else tot + math.degrees(cmath.phase(t / prev))
            prev = t
            if j % 4 == 0:
                d = 20 * math.log10(abs(t))
                if d >= -40:
                    mag.append((x(f), y(d)))
                if 180 + tot >= -60:
                    ph.append((x(f), z(180 + tot)))
        fc, m = margin(**k)
        b += [path(mag, c), path(ph, c)]
        b.append(f'<circle cx="{x(fc):.1f}" cy="{y(0)}" r="4" fill="{c}" stroke="none"/>')
        if m > -60:
            b.append(f'<circle cx="{x(fc):.1f}" cy="{z(m):.1f}" r="4" fill="{c}" stroke="none"/>')
    b += [text(52, y(d) + 4, f"{d} dB".replace("-", "−"), "end") for d in range(-40, 81, 40)]
    b += [text(52, z(p) + 4, f"{p}°".replace("-", "−"), "end") for p in (180, 120, 60, 0, -60)]
    b += [text(x(f), 538, n, "middle") for f, n in ticks]
    b += [text(60, 24, "Loop gain"), text(60, 324, "Phase in hand before the feedback turns upside down"),
          text(60, 564, "No compensation", fill=RED), text(190, 564, "Miller, 89 pF", fill=BLUE), text(300, 564, "Two-pole", fill=GREEN), text(385, 564, "Dots: loop gain of one")]
    frame(600, 576, "Loop gain and remaining phase against frequency for no compensation, Miller compensation and two-pole compensation", b)


def stepplot():
    x, y = lambda t: 60 + 500 * t / 6, lambda v: 250 - 130 * v
    b = [grid(60, 560, 30, 250, [x(t) for t in range(7)], [y(v) for v in (0, 0.5, 1, 1.5)])]
    ts = [0.03 * k for k in range(1, 201)]
    for cl, c in ((0, BLUE), (0.22e-6, GREEN), (1e-6, RED)):
        b.append(path([(60, 250)] + [(x(t), y(v)) for t, v in zip(ts, step([t * 1e-6 for t in ts], cl=cl))], c))
    b += [text(x(t), 268, f"{t} µs", "middle") for t in range(7)] + [text(52, y(v) + 4, f"{100*v:.0f}%", "end") for v in (0, 0.5, 1, 1.5)]
    b += [text(60, 20, "Output after a small, sudden step"), text(60, 296, "8 Ω alone", fill=BLUE), text(150, 296, "8 Ω and 0.22 µF", fill=GREEN), text(280, 296, "8 Ω and 1 µF", fill=RED)]
    frame(600, 308, "Step response into 8 ohms alone, with 0.22 microfarads, and with 1 microfarad, which rings", b)


if __name__ == "__main__":
    {"--loop": loopplot, "--step": stepplot}.get((sys.argv + [""])[1], numbers)()
