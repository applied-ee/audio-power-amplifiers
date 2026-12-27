#!/usr/bin/env python3
"""Calculated distortion examples, used by "Understanding Distortion".

Standard library only. The transfer curves are idealized shapes, not models of
a particular amplifier, and nothing here is a measurement.

    python3 distortion_model.py            print the chapter's numbers
    python3 distortion_model.py --shapes   print the waveform/harmonic figure
    python3 distortion_model.py --level    print the THD-against-power figure
"""
import math
import sys

N = 4096
LOAD = 8.0
RAIL = 45.0
SIN = [math.sin(2 * math.pi * n / N) for n in range(N)]
COS = [math.cos(2 * math.pi * n / N) for n in range(N)]


def harmonics(curve, peak, top=60):
    """Amplitudes of harmonics 1..top for a sine of the given peak."""
    y = [curve(peak * s) for s in SIN]
    out = []
    for h in range(1, top + 1):
        a = sum(v * SIN[h * n % N] for n, v in enumerate(y)) * 2 / N
        b = sum(v * COS[h * n % N] for n, v in enumerate(y)) * 2 / N
        out.append(math.hypot(a, b))
    return out


def thd(curve, peak, top=60):
    h = harmonics(curve, peak, top)
    return math.sqrt(sum(v * v for v in h[1:])) / h[0]


def clip(limit):
    return lambda x: max(-limit, min(limit, x))


def dead(width):
    return lambda x: math.copysign(max(0.0, abs(x) - width), x)


# Exaggerated shapes for the figure, unit peak input.
SHAPES = [
    ("One-sided curve", lambda x: x + 0.2 * x * x),
    ("Symmetrical curve", lambda x: x - 0.2 * x ** 3),
    ("Clipping", clip(0.75)),
    ("Crossover", dead(0.12)),
]


def amplifier(x):
    """Illustrative amplifier: 5 mV dead zone, slight cubic curve, 45 V rails."""
    y = dead(0.005)(x)
    return clip(RAIL)(y - 2.5e-7 * y ** 3)


def db(x):
    return 20 * math.log10(x) if x > 0 else -999


def tables():
    print("shape: THD %, then harmonics 2-9 in dB below fundamental")
    for name, c in SHAPES:
        h = harmonics(c, 1.0)
        print(f"{name:18s} {100*thd(c, 1.0):6.2f}", [round(db(v / h[0])) if v / h[0] > 1e-6 else None for v in h[1:9]])
    print("\nlevel dependence: THD % at peak 1, 0.5, 0.1")
    for name, c in (("square", lambda x: x + .02 * x * x), ("cube", lambda x: x - .02 * x ** 3), ("dead", dead(.01))):
        print(name, [round(100 * thd(c, p), 4) for p in (1, .5, .1)])
    print("\noverdrive past 45 V: demanded peak, dB over, THD %")
    for over in (0.1, 0.5, 1, 3, 6):
        p = RAIL * 10 ** (over / 20)
        print(round(p, 1), over, round(100 * thd(clip(RAIL), p), 2))
    print("\nillustrative amplifier: W, V RMS, THD %")
    for w in (0.001, 0.01, 0.1, 1, 10, 50, 100, 126, 130, 150):
        v = math.sqrt(w * LOAD)
        print(w, round(v, 3), round(100 * thd(amplifier, v * math.sqrt(2)), 4))
    print("\nequal THD 0.1 %, harmonics 3,5,7,9 in dB")
    for name, make, lo, hi in (("cube", lambda k: (lambda x: x - k * x ** 3), 1e-6, .1), ("dead", dead, 1e-7, .1)):
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if thd(make(mid), 1) < 1e-3 else (lo, mid)
        h = harmonics(make(lo), 1.0)
        print(name, lo, [round(db(h[k - 1] / h[0]), 1) if h[k-1] > 1e-9 else None for k in (3, 5, 7, 9, 15, 21)])
    print("\ntwin tone 19+20 kHz, x + .02x^2 - .02x^3, each 0.5 peak: dB below one tone")
    tone = {}
    y = []
    for n in range(N):
        x = .5 * SIN[19 * n % N] + .5 * SIN[20 * n % N]
        y.append(x + .02 * x * x - .02 * x ** 3)
    for k in (1, 18, 19, 20, 21, 38, 39, 40, 57, 58, 59, 60):
        a = sum(v * SIN[k * n % N] for n, v in enumerate(y)) * 2 / N
        b = sum(v * COS[k * n % N] for n, v in enumerate(y)) * 2 / N
        tone[k] = math.hypot(a, b)
    print({k: round(db(v / tone[19]), 1) for k, v in tone.items()})
    print("\nratings: residual volts")
    for name, w, t in (("Marantz", 75, .25), ("Onkyo", 80, .008), ("Carver", 200, .05)):
        v = math.sqrt(w * LOAD)
        print(name, round(v, 2), "V ->", round(1000 * v * t / 100, 2), "mV", round(db(t / 100), 1), "dB")


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">\n{body}\n</svg>')


def shapes():
    b = []
    for r, (name, c) in enumerate(SHAPES):
        y0 = 80 + r * 130
        path = lambda f: "M" + "L".join(f"{20+240*n/120:.0f} {y0-42*f(math.sin(2*math.pi*n/120)):.1f}" for n in range(121))
        h = harmonics(c, 1.0)
        b.append(f'<path d="M20 {y0}H260M330 {y0+45}H600" stroke-width="0.8" opacity="0.4"/>')
        b.append(f'<path d="{path(lambda x: x)}" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6"/>')
        b.append(f'<path d="{path(c)}" stroke="#2563eb" stroke-width="2.2"/>')
        b.append(f'<text x="20" y="{y0-56}" fill="currentColor" stroke="none" font-weight="bold">{name}</text>')
        for k in range(1, 10):
            level = db(h[k - 1] / h[0]) if h[k - 1] > 1e-6 else -99
            x = 345 + (k - 1) * 30
            if level > -60:
                height = 90 * (level + 60) / 60
                b.append(f'<path d="M{x} {y0+45}v-{height:.1f}" stroke="{"#64748b" if k == 1 else "#dc2626"}" stroke-width="12"/>')
            b.append(f'<text x="{x}" y="{y0+59}" text-anchor="middle" fill="currentColor" stroke="none">{k}</text>')
    b.append('<text x="330" y="24" fill="currentColor" stroke="none">Harmonic number (bars span 60 dB)</text>')
    frame(620, 550, "Four distorted sine waves beside their harmonics: one-sided curve, symmetrical curve, clipping, and crossover", "\n".join(b))


def level():
    x = lambda w: 70 + 500 * (math.log10(w) + 3) / 5.3
    y = lambda t: 40 + 240 * (1 - math.log10(t)) / 5
    pts = [10 ** (-3 + 5.3 * n / 160) for n in range(161)]
    line = []
    for w in pts:
        t = 100 * thd(amplifier, math.sqrt(2 * w * LOAD), 40)
        line.append(f"{x(w):.1f} {y(max(1e-4, min(10, t))):.1f}")
    b = ['<path d="' + "".join(f"M{x(10**e):.0f} 40V280" for e in range(-3, 3)) + "".join(f"M70 {y(10**e):.0f}H570" for e in range(-4, 2)) + '" stroke-width="0.6" opacity="0.3"/>']
    b.append('<path d="M' + "L".join(line) + '" stroke="#2563eb" stroke-width="2.4"/>')
    t = lambda px, py, s, a="middle": f'<text x="{px:.0f}" y="{py:.0f}" text-anchor="{a}" fill="currentColor" stroke="none">{s}</text>'
    for e, s in ((-3, "1 mW"), (-2, "10 mW"), (-1, "0.1 W"), (0, "1 W"), (1, "10 W"), (2, "100 W")):
        b.append(t(x(10 ** e), 298, s))
    for e, s in ((1, "10%"), (0, "1%"), (-1, "0.1%"), (-2, "0.01%"), (-3, "0.001%"), (-4, "0.0001%")):
        b.append(t(62, y(10 ** e) + 4, s, "end"))
    b += [t(70, 26, "Total harmonic distortion", "start"), t(320, 322, "Output power into 8 Ω (demanded)")]
    frame(620, 335, "Distortion against output power: high at one milliwatt, falling to a minimum, then rising steeply when the output clips", "\n".join(b))


if __name__ == "__main__":
    {"--shapes": shapes, "--level": level}.get(sys.argv[-1], tables)()
