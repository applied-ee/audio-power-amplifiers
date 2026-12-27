#!/usr/bin/env python3
"""Illustrative two-way loudspeaker load, used by "Understanding the Load".

Standard library only. The part values are invented round numbers for a
nominal 8-ohm loudspeaker. They do not describe a real product and nothing
here is a measurement.

    python3 load_model.py         print the tables used in the chapter
    python3 load_model.py --svg   print the impedance and phase figure
"""
import cmath
import math
import sys

RAIL = 45.0        # V, the book's running example
PEAK = 40.0        # V, 100 W into 8 ohms


def driver(f, re, le, fs, qms, qes):
    """Voice coil in series with the parallel-resonant motional impedance."""
    res = re * qms / qes
    motional = res / (1 + 1j * qms * (f / fs - fs / f))
    return re + 2j * math.pi * f * le + motional


def loudspeaker(f):
    """Woofer behind a low-pass, tweeter behind a high-pass, in parallel."""
    s = 2j * math.pi * f
    woofer = driver(f, 5.8, 0.4e-3, 55, 4.0, 0.5)
    tweeter = driver(f, 5.8, 0.03e-3, 900, 2.0, 1.5)
    shunt_c, series_l = 1 / (s * 8e-6), s * 0.7e-3
    series_c, shunt_l = 1 / (s * 6e-6), s * 0.5e-3
    low = series_l + woofer * shunt_c / (woofer + shunt_c)
    high = series_c + tweeter * shunt_l / (tweeter + shunt_l)
    return low * high / (low + high)


def dissipation(mag, phase, peak=PEAK, steps=20000):
    """Ideal Class B: (average for both devices, peak for one device), in W."""
    ipk = peak / mag
    average = 2 * RAIL * ipk / math.pi - peak * ipk * math.cos(phase) / 2
    worst = 0.0
    for n in range(steps):
        t = 2 * math.pi * n / steps
        i = ipk * math.sin(t - phase)
        if i > 0:
            worst = max(worst, (RAIL - peak * math.sin(t)) * i)
    return average, worst


def sweep(points=600):
    return [20 * 1000 ** (n / points) for n in range(points + 1)]


def tables():
    zs = [(f, loudspeaker(f)) for f in sweep()]
    print("freq     |Z|   phase  Ipk@40V  avgW  peakW")
    for f in (20, 40, 55, 80, 100, 200, 300, 500, 1000, 2000, 3000, 5000, 10000, 20000):
        z = loudspeaker(f)
        a, p = dissipation(abs(z), cmath.phase(z), steps=4000)
        print(f"{f:6d} {abs(z):6.1f} {math.degrees(cmath.phase(z)):6.0f} "
              f"{PEAK/abs(z):7.1f} {a:6.0f} {p:6.0f}")
    lo = min(zs, key=lambda x: abs(x[1]))
    hi = max(zs, key=lambda x: abs(x[1]))
    print("minimum", lo[0], abs(lo[1]), " maximum", hi[0], abs(hi[1]))
    for name, fn in (("most capacitive", min), ("most inductive", max)):
        f, z = fn(zs, key=lambda x: cmath.phase(x[1]))
        print(name, f, abs(z), math.degrees(cmath.phase(z)))
    print("\nideal Class B, 8 ohm magnitude, 40 V peak: angle, real W, avg W, peak W, equal-peak R")
    for deg in (0, 30, 45, 60, 90):
        a, p = dissipation(8, math.radians(deg))
        print(deg, round(100 * math.cos(math.radians(deg)), 1), round(a, 1),
              round(p, 1), round(RAIL ** 2 / (4 * p), 2))
    for mag, deg in ((4, 0), (4, 45), (5, 40)):
        a, p = dissipation(mag, math.radians(deg))
        print(mag, deg, round(a, 1), round(p, 1), round(RAIL ** 2 / (4 * p), 2))
    print("\nresponse variation from output impedance (dB, 20 Hz-20 kHz)")
    for r in (0.13, 0.16, 0.27, 1, 2, 4):
        g = [20 * math.log10(abs(z / (z + r))) for _, z in zs]
        print(r, round(max(g) - min(g), 2))


def svg():
    left, right, w = 60, 580, 520
    x = lambda f: left + w * math.log10(f / 20) / 3
    ymag = lambda m: 250 - 210 * m / 60
    yph = lambda d: 370 - 70 * d / 90
    fs = sweep(260)
    mag = "M" + "L".join(f"{x(f):.1f} {ymag(abs(loudspeaker(f))):.1f}" for f in fs)
    ph = "M" + "L".join(f"{x(f):.1f} {yph(math.degrees(cmath.phase(loudspeaker(f)))):.1f}" for f in fs)
    grid = "".join(f"M{left} {ymag(m):.0f}H{right}" for m in range(0, 61, 10))
    grid += "".join(f"M{left} {yph(d):.0f}H{right}" for d in (-90, -45, 0, 45, 90))
    grid += "".join(f"M{x(f):.0f} 40V250M{x(f):.0f} 300V440" for f in (20, 100, 1000, 10000, 20000))
    t = []
    for m in range(0, 61, 20):
        t.append(f'<text x="52" y="{ymag(m)+4:.0f}" text-anchor="end">{m} Ω</text>')
    for d in (-90, 0, 90):
        t.append(f'<text x="52" y="{yph(d)+4:.0f}" text-anchor="end">{str(d).replace("-", "−")}°</text>')
    for f, n in ((20, "20 Hz"), (100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")):
        t.append(f'<text x="{x(f):.0f}" y="460" text-anchor="middle">{n}</text>')
    print(f'''<svg viewBox="0 0 620 470" width="620" role="img" aria-label="Impedance magnitude and phase of a modeled two-way loudspeaker from 20 hertz to 20 kilohertz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
  <path d="{grid}" stroke-width="0.6" opacity="0.3"/>
  <path d="M{left} {ymag(8):.0f}H{right}" stroke-dasharray="6 4" stroke-width="1.2"/>
  <path d="{mag}" stroke="#2563eb" stroke-width="2.2"/>
  <path d="{ph}" stroke="#dc2626" stroke-width="2.2"/>
  <g fill="currentColor" stroke="none">
    <text x="{left}" y="28">Impedance magnitude (dashed: 8 Ω)</text>
    <text x="{left}" y="290">Phase angle (positive: inductive)</text>
    {"".join(t)}
  </g>
</svg>''')


if __name__ == "__main__":
    svg() if "--svg" in sys.argv else tables()
