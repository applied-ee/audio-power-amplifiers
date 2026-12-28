#!/usr/bin/env python3
"""Calculations and figures for Grounding and Signal Integrity.

    python3 -B ground_model.py              tables
    python3 -B ground_model.py --induction  distortion induced by a rail wire

Standard library only. Running example: 100 W into 8 ohm, 5 A peak, 1 V RMS in,
gain 28.28. An error voltage in the input's ground is compared with the input
signal. Supply currents are ideal half sine waves (Class B). Charging pulses
come from tools/power-supply/supply_model.py. Wires are straight, thin, and
long for the induction figures. Nothing is measured, and no SPICE is used.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "power-supply"))
import supply_model as ps  # noqa: E402

IPK, VIN = 5.0, math.sqrt(2)          # A peak, input V peak
RHO, MU = 1.72e-8, 4e-7 * math.pi
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def half(n, ipk=IPK):
    """Peak amplitude of harmonic n in a half sine wave train."""
    if n == 1:
        return ipk / 2
    return 0.0 if n % 2 else 2 * ipk / (math.pi * (n * n - 1))


def rss(xs):
    return math.sqrt(sum(x * x for x in xs))


def db(x):
    return 20 * math.log10(x)


def mutual(near, wide, length):
    """Straight wire and a rectangular loop in the same plane, henries."""
    return MU * length / (2 * math.pi) * math.log((near + wide) / near)


def induced(f, m, top=80e3):
    """Harmonic distortion from one rail wire, as a fraction of the input."""
    n_max = max(2, int(top / f))
    return rss([2 * math.pi * n * f * m * half(n) for n in range(2, n_max + 1)]) / VIN


def charging(load):
    """Harmonics (peak A) of the charging current, multiples of 120 Hz."""
    ts, vs, ic = ps.run(ps.T160, load, seconds=0.6)
    k = round(0.1 / ps.DT)
    ts, ic, vs = ts[-k:], ic[-k:], vs[-k:]
    amp = lambda x, f: 2 * abs(sum(y * cmath.exp(-2j * math.pi * f * t) for t, y in zip(ts, x))) / k
    return max(ic), [amp(ic, 120 * n) for n in range(1, 9)], amp(vs, 120), max(vs) - min(vs)


def tables():
    print("Resistance, milliohm per 100 mm")
    for name, area in (("0.5 mm2 wire", .5), ("1.5 mm2 wire", 1.5), ("2.5 mm2 wire", 2.5), ("2 mm trace, 35 um", .07), ("10 mm trace, 35 um", .35)):
        print(f"  {name:20s} {RHO*.1/(area*1e-6)*1e3:.2f}")
    r = 1e-3
    print("\nError in 1 milliohm shared with the input ground, relative to the input")
    v = IPK * r / VIN
    print(f"  load current, own channel or the other: {IPK*r*1e3:.1f} mV, {v*100:.2f}%, {db(v):.0f} dB")
    h = rss([half(n) * r for n in range(2, 40)]) / VIN
    print(f"  one rail's half waves: harmonics {h*100:.3f}%  {db(h):.0f} dB  (2nd harmonic {half(2):.2f} A)")
    for name, load in (("idle 0.15 A", lambda t, v: .15), ("full power, average 1.6 A", lambda t, v: IPK / math.pi)):
        pk, a, rip, pp = charging(load)
        e = rss(a) * r / VIN
        print(f"  charging pulses, {name}: peak {pk:.1f} A, buzz {rss(a)*r*1e3:.2f} mV peak-equivalent, {db(e):.0f} dB; 120 Hz ripple {rip*1e3:.0f} mV, p-p {pp:.2f} V")
        i = 2 * math.pi * 120 * 220e-6 * rip
        print(f"     current through a 220 uF decoupler at 120 Hz {i*1e3:.0f} mA, in 5 milliohm {i*5e-3*1e6:.0f} uV, {db(i*5e-3/VIN):.0f} dB")
    print("\nInduction: loop 50 mm long, 10 mm wide; one rail wire")
    for name, near, wide in (("10 mm away", .01, .01), ("30 mm away", .03, .01), ("30 mm away, loop 2 mm wide", .03, .002)):
        m = mutual(near, wide, .05)
        print(f"  {name:28s} M {m*1e9:.2f} nH ", *(f"{f:g} Hz {induced(f, m)*100:.4f}%" for f in (1e3, 10e3, 20e3)))
    print("\nWires bundled: net harmonic current, A")
    print("  one rail 2nd:", round(half(2), 2), " both rails: even harmonics cancel, fundamental left:", IPK, " both rails and load return: 0")
    print("\nGround loop: 10 mV between two chassis, 0.1 ohm cable shield")
    for name, rs, other in (("solid joint, 0.1 ohm elsewhere", .1, .1), ("10 ohm in the loop", .1, 10)):
        e = 10e-3 * rs / (rs + other)
        print(f"  {name}: {e*1e6:.0f} uV, {db(e/1):.0f} dB re 1 V, {db(e/.15):.0f} dB re 150 mV")
    for c in (40, 60):
        print(f"  balanced, {c} dB rejection: {5e-3*10**(-c/20)*1e6:.0f} uV, {db(5e-3)-c:.0f} dB re 1 V")
    print("\nTransformer field in a 60 Hz loop of 10 cm2: uV per microtesla", round(2 * math.pi * 60 * 1e-6 * 1e-3 * 1e6, 2))
    print("Skin: wire inductance ~1 uH/m, 100 mm:", [f"{f:g} Hz {2*math.pi*f*1e-7*1e3:.2f} mohm" for f in (1e3, 20e3, 500e3)])


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def fig_induction():
    x0, y0, w, h = 70, 30, 490, 230
    X = lambda f: round(x0 + w * math.log10(f / 100) / math.log10(200), 1)
    Y = lambda p: round(y0 + h * (0 - math.log10(p / 1)) / 5, 1)       # 1% to 0.00001%
    b = [text(x0, 18, "Added distortion")]
    for p, s in ((1, "1%"), (.1, "0.1%"), (.01, "0.01%"), (.001, "0.001%"), (.0001, "0.0001%"), (.00001, "0.00001%")):
        b += [f'<path d="M{x0} {Y(p)}H{x0+w}" opacity="0.25"/>', text(x0 - 6, Y(p) + 4, s, "end")]
    for f, s in ((100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz"), (20000, "20 kHz")):
        b += [f'<path d="M{X(f)} {y0}V{y0+h}" opacity="0.25"/>', text(X(f), y0 + h + 18, s, "middle" if f < 15000 else "start")]
    for (near, wide), c, s, lx in (((.01, .01), RED, "Wire 10 mm away", 70), ((.03, .01), BLUE, "30 mm away", 190), ((.03, .002), GREEN, "30 mm away, narrow input loop", 290)):
        m = mutual(near, wide, .05)
        pts = [(X(f), Y(100 * induced(f, m, 1e9 if f < 0 else 40 * f))) for f in (100 * 200 ** (k / 40) for k in range(41))]
        b += [f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" stroke="{c}" stroke-width="2"/>', text(lx, y0 + h + 42, s, "start", c)]
    frame(620, 315, "Calculated distortion induced by one supply wire near the input, against frequency. All lines rise tenfold for each decade of frequency", b)


if __name__ == "__main__":
    {"--induction": fig_induction}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()
