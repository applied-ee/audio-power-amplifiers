#!/usr/bin/env python3
"""Negative-feedback examples, used by "Negative Feedback".

Standard library only. The amplifier is an idealized loop with round-number
values. Onkyo figures are calculated from component values on its schematic.
Nothing here is a measurement.

    python3 feedback_model.py              print the chapter's numbers
    python3 feedback_model.py --loop       print the gain-against-frequency figure
    python3 feedback_model.py --harmonics  print the harmonics-against-feedback figure
    python3 feedback_model.py --step       print the step-response figure
"""
import cmath
import math
import sys

G = 28.28            # wanted closed-loop gain
A0 = 1e5             # open-loop gain at DC, 100 dB
FC = 500e3           # frequency where the loop gain reaches one
P1 = FC * G / A0     # dominant pole
P2 = 2e6             # combined later delays, treated as one pole
N = 1024


def db(x):
    return 20 * math.log10(x)


def loop(f, fc=FC, p2=P2):
    p1 = fc * G / A0
    return A0 / G / ((1 + 1j * f / p1) * (1 + 1j * f / p2))


def margin(fc, p2):
    lo, hi = 1e3, 1e9
    for _ in range(100):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if abs(loop(mid, fc, p2)) > 1 else (lo, mid)
    return lo, 180 + math.degrees(cmath.phase(loop(lo, fc, p2)))


def closed_wave(curve, t):
    """Solve y = curve(e) with e = (1 + t) * x - t * y, so the gain stays near one."""
    out = []
    for n in range(N):
        x = math.sin(2 * math.pi * n / N)
        lo, hi = -3.0, 3.0
        for _ in range(60):
            y = (lo + hi) / 2
            if curve((1 + t) * x - t * y) > y:
                lo = y
            else:
                hi = y
        out.append((lo + hi) / 2)
    return out


def harmonics(y, top):
    out = []
    for h in range(1, top + 1):
        a = sum(v * math.sin(2 * math.pi * h * n / N) for n, v in enumerate(y)) * 2 / N
        b = sum(v * math.cos(2 * math.pi * h * n / N) for n, v in enumerate(y)) * 2 / N
        out.append(math.hypot(a, b))
    return [v / out[0] for v in out]


def square_law(x):
    return x + 0.1 * x * x if x > -5 else -2.5


def dead(x, w=0.02):
    return math.copysign(max(0.0, abs(x) - w), x)


def thd(h):
    return 100 * math.sqrt(sum(v * v for v in h[1:]))


def step(zeta_fc, p2, t_end, steps=4000):
    """Closed-loop step of the two-pole loop, integrator approximation."""
    w1, w2 = 2 * math.pi * zeta_fc, 2 * math.pi * p2
    y = u = 0.0
    dt = t_end / steps
    out = []
    for _ in range(steps):
        u += dt * w1 * (1 - y)
        y += dt * w2 * (u - y)
        out.append(y)
    return out


STEPS = [("Settles cleanly", 500e3, 2e6), ("Rings", 500e3, 200e3), ("Close to oscillation", 500e3, 25e3)]


def tables():
    print("gain set by feedback: open-loop A -> closed")
    for a in (1000, 10000, 20000, 100000):
        print(a, round(a / G, 1), round(a / (1 + a / G), 2))
    print("\nP1", round(P1, 1), "Hz; loop gain by frequency")
    for f in (20, 1000, 5000, 10000, 20000, 100000, 500000):
        t = loop(f)
        print(f, round(abs(t)), round(db(abs(t)), 1), "error left 1/", round(abs(1 + t)))
    print("\nphase margins", [(n, round(margin(a, b)[0] / 1e3), round(margin(a, b)[1])) for n, a, b in STEPS],
          "overshoot %", [round(100 * (max(step(a, b, 60e-6)) - 1)) for _, a, b in STEPS])
    print("\nsquare-law curve: feedback factor 1+T dB, harmonics 2-5 dB")
    for d in (0, 6, 10, 20, 30, 40):
        h = harmonics(closed_wave(square_law, 10 ** (d / 20) - 1), 6)
        print(d, [round(db(v)) if v > 1e-7 else None for v in h[1:5]], "THD", round(thd(h), 4))
    print("\ndead zone 0.02: 1+T dB, THD, harmonics 3,5,9,15")
    for d in (0, 20, 40):
        h = harmonics(closed_wave(dead, 10 ** (d / 20) - 1), 40)
        print(d, round(thd(h), 3), [round(db(h[k - 1])) for k in (3, 5, 9, 15)])
    print("\nOnkyo")
    shunt = 1 / (1 / 360 + 1 / 68e3)
    f0 = 1 / (2 * math.pi * 18e3 * 11e-6)
    print("gain", round(1 + 68e3 / 360, 1), "with servo resistor", round(1 + 68e3 / shunt, 1), db(1 + 68e3 / 360))
    print("servo corner Hz", round(f0, 2), "response at 2 Hz dB", round(-10 * math.log10(1 + (f0 / 2) ** 2), 2),
          "at 20 Hz", round(-10 * math.log10(1 + (f0 / 20) ** 2), 3))
    print("offset: 5 mV input error x gain =", round(5 * 189.9), "mV; servo range at output +/-4 V")
    r = 1 / (1 / 0.94 + 1 / 0.75)
    print("idle current mA", round(15 / r, 1), "Marantz", 10 / 0.4)
    print("same open-loop gain, gain 169 instead of 28.28 costs dB", round(db(169 / G), 1))
    print("output impedance 0.5 ohm open loop, at 1k/20k:", [round(500 / abs(1 + loop(f)), 1) for f in (1e3, 2e4)], "mohm")
    print("R shunt open/shorted caps: 1k with 47u corner", round(1 / (2 * math.pi * 1e3 * 47e-6), 2), "4.7u", round(1 / (2 * math.pi * 1e3 * 4.7e-6), 1))


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">\n' + "\n".join(body) + "\n</svg>")


def text(x, y, s, a="middle", c="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{c}" stroke="none">{s}</text>'


def loop_figure():
    x = lambda f: 60 + 500 * math.log10(f / 10) / 6
    y = lambda d: 270 - 2.1 * d
    fs = [10 ** (1 + 6 * n / 240) for n in range(241)]
    op = [(f, db(abs(loop(f)) * G)) for f in fs]
    b = ['<path d="' + "".join(f"M{x(10**e):.0f} 40V270" for e in range(1, 8)) + "".join(f"M60 {y(d):.0f}H560" for d in range(0, 101, 20)) + '" stroke-width="0.6" opacity="0.3"/>']
    shade = [(f, d) for f, d in op if d > db(G)]
    b.append('<path d="M' + "L".join(f"{x(f):.1f} {y(d):.1f}" for f, d in shade) + f'L{x(shade[-1][0]):.1f} {y(db(G)):.1f}L{x(10):.1f} {y(db(G)):.1f}Z" fill="#2563eb" fill-opacity="0.12" stroke="none"/>')
    b.append('<path d="M' + "L".join(f"{x(f):.1f} {y(d):.1f}" for f, d in op if d >= 0) + '" stroke="#64748b" stroke-width="2"/>')
    cl = [(f, db(abs(G * loop(f) / (1 + loop(f))))) for f in fs]
    b.append('<path d="M' + "L".join(f"{x(f):.1f} {y(d):.1f}" for f, d in cl if d >= 0) + '" stroke="#2563eb" stroke-width="2.4"/>')
    b.append(f'<path d="M{x(2e4):.1f} 48V270" stroke="#dc2626" stroke-dasharray="4 4"/>')
    for e, s in enumerate(("10 Hz", "100 Hz", "1 kHz", "10 kHz", "100 kHz", "1 MHz", "10 MHz"), 1):
        b.append(text(x(10 ** e), 288, s))
    b += [text(52, y(d) + 4, f"{d} dB", "end") for d in range(0, 101, 20)]
    b += [text(x(2e4), 40, "20 kHz", c="#dc2626"), text(x(20), y(103), "Open-loop gain", "start"), text(x(20), y(17), "Gain with feedback", "start", "#2563eb"), text(x(400), y(48), "Loop gain", c="#2563eb")]
    frame(600, 300, "Open-loop gain falling with frequency towards the flat closed-loop gain; the shaded gap between them is the loop gain", b)


def harmonics_figure():
    x = lambda d: 70 + 11.5 * d
    y = lambda v: 40 - 1.6 * v
    b = ['<path d="' + "".join(f"M{x(d)} 40V{y(-140):.0f}" for d in range(0, 41, 10)) + "".join(f"M70 {y(v):.0f}H530" for v in range(0, -141, -20)) + '" stroke-width="0.6" opacity="0.3"/>']
    data = {d: harmonics(closed_wave(square_law, 10 ** (d / 20) - 1), 5) for d in [n * 1.0 for n in range(0, 41)]}
    for k, c, n in ((2, "#2563eb", "2nd"), (3, "#dc2626", "3rd"), (4, "#64748b", "4th")):
        pts = [(d, db(h[k - 1])) for d, h in data.items() if h[k - 1] > 1e-7]
        b.append('<path d="M' + "L".join(f"{x(d):.1f} {y(v):.1f}" for d, v in pts) + f'" stroke="{c}" stroke-width="2.2"/>')
        b.append(text(538, y(pts[-1][1]) + 4, n, "start", c))
    b += [text(62, y(v) + 4, f"{v} dB".replace("-", "−"), "end") for v in range(0, -141, -20)]
    b += [text(x(d), y(-140) + 18, f"{d} dB") for d in range(0, 41, 10)]
    b += [text(300, y(-140) + 38, "Amount of feedback"), text(70, 24, "Harmonic level, relative to the signal", "start")]
    frame(590, 315, "Second harmonic falling steadily with feedback while third and fourth harmonics first appear and rise, then fall", b)


def step_figure():
    b = []
    for n, (name, fc, p2) in enumerate(STEPS):
        x0 = 20 + 200 * n
        y = step(fc, p2, 24e-6, 2400)[::12]
        b.append(f'<path d="M{x0} 170H{x0+175}M{x0} 100H{x0+175}" stroke-width="0.7" opacity="0.4"/>')
        b.append(f'<path d="M{x0} 170H{x0+10}V100H{x0+175}" stroke-dasharray="4 4" opacity="0.6"/>')
        b.append(f'<path d="M{x0} 170H{x0+10}L' + "L".join(f"{x0+10+165*i/len(y):.1f} {170-70*v:.1f}" for i, v in enumerate(y)) + '" stroke="#2563eb" stroke-width="2"/>')
        b.append(text(x0 + 87, 200, name))
        b.append(text(x0 + 87, 218, f"Phase margin {margin(fc, p2)[1]:.0f}°"))
    frame(610, 230, "Three step responses: one settles cleanly, one rings, and one nearly oscillates as phase margin shrinks", b)


if __name__ == "__main__":
    {"--loop": loop_figure, "--harmonics": harmonics_figure, "--step": step_figure}.get(sys.argv[-1], tables)()
