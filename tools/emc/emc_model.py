#!/usr/bin/env python3
"""Calculations and figures for Electromagnetic Compatibility.

    python3 -B emc_model.py             tables
    python3 -B emc_model.py --edges     spectrum of a switching node
    python3 -B emc_model.py --ringing   rectifier turn-off, with and without a snubber

Standard library only. Assumed: 50 uH leakage inductance, 300 pF winding and
diode capacitance, 1 ohm loss, a 90 V switching node at 400 kHz, 50 pF from
switch to heatsink. Rectification is for one bare bipolar junction, which is
the worst case. Radiation uses the short-cable formula for common-mode
current over a reflecting floor. Nothing is measured, and no SPICE is used.
"""
import math
import sys

VT = 0.0259
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def bessel0(x):
    s = t = 1.0
    for k in range(1, 40):
        t *= (x / 2) ** 2 / k ** 2
        s += t
    return s


def shift(v):
    """Equivalent base shift, volts, for an RF peak v on a bare junction."""
    return VT * math.log(bessel0(v / VT))


def lowpass(f, r, c, esl=0.0):
    w = 2 * math.pi * f
    z = 1j * (w * esl - 1 / (w * c))
    return 20 * math.log10(abs(z / (r + z)))


def harmonic(f, amp=90.0, tr=20e-9):
    """Envelope of a 50% trapezoid, peak volts, straight-line form."""
    f1 = 4e5
    v = 2 * amp / (math.pi * f / f1)
    corner = 1 / (math.pi * tr)
    return v * min(1, corner / f)


def ring(rs, cx, cs, vstep=40.0, L=50e-6, c0=300e-12, rl=1.0, t_end=20e-6, dt=1e-9):
    """Winding voltage after the diode opens. cx is a bare capacitor across the
    winding, rs with cs in series is the snubber. Current starts at zero."""
    i = v = vs = 0.0
    c = c0 + cx
    out = []
    for k in range(int(t_end / dt)):
        i += dt * (vstep - v - rl * i) / L
        isn = (v - vs) / rs if cs else 0.0
        v += dt * (i - isn) / c
        if cs:
            vs += dt * isn / cs
        out.append((k * dt, v))
    return out


CASES = ((RED, "Nothing", (1, 0, 0)), (BLUE, "10 nF alone", (1, 10e-9, 0)), (GREEN, "51 Ω with 0.1 µF", (51, 0, 1e-7)))


def tables():
    print("RF on one bare junction: shift, and level below 1 V RMS")
    for v in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3):
        s = shift(v)
        print(f"  {v*1e3:5.0f} mV peak: {s*1e6:9.1f} uV  {20*math.log10(s/1.414):.0f} dB")
    print("\nInput filter")
    for r, c in ((1e3, 68e-12), (1e3, 220e-12), (1e3, 1e-9)):
        print(f"  {r:.0f} ohm {c*1e12:.0f} pF: corner {1/(2*math.pi*r*c)/1e3:.0f} kHz;", *(f"{f/1e6:g} MHz {lowpass(f,r,c):.2f}" for f in (2e4, 1e6, 27e6, 100e6, 900e6)), "| 10 nH leads", *(f"{f/1e6:g} MHz {lowpass(f,r,c,1e-8):.0f}" for f in (27e6, 900e6)))
    print("\nQuarter wave, m:", {f: round(75 / f, 2) for f in (1, 27, 100, 900)})
    print("Limits: 60 dBuV =", 10 ** 3 / 1e3, "mV; 46 dBuV =", round(10 ** (46 / 20)), "uV")
    e, d = 100e-6, 3.0
    print("100 uV/m at 3 m from an isotropic source:", (e * d) ** 2 / 30 * 1e9, "nW")
    for f, l in ((30e6, 1), (50e6, 1), (50e6, 2)):
        print(f"  common-mode current on {l} m at {f/1e6:.0f} MHz that reaches it: {e*d/(4*math.pi*1e-7*f*l)*1e6:.1f} uA")
    print("\nCurrent through 50 pF to a heatsink, 90 V in 20 ns:", 50e-12 * 90 / 20e-9, "A")
    for tr in (5e-9, 20e-9, 100e-9):
        print(f"  edge {tr*1e9:.0f} ns: corner {1/(math.pi*tr)/1e6:.0f} MHz;", *(f"{f/1e6:g} MHz {harmonic(f,tr=tr)*1e3:.0f} mV" for f in (1.2e6, 10e6, 30e6, 100e6)))
    L = 50e-6
    print("\nRinging")
    for _, name, a in CASES:
        w = ring(*a, t_end=60e-6)
        c = 300e-12 + a[1]
        late = [v for t, v in w if t > 50e-6]
        print(f"  {name}: peak {max(v for _, v in w):.0f} V of 40, still swinging after 50 us {max(late)-min(late):.1f} V p-p; natural {1/(2*math.pi*math.sqrt(L*c))/1e3:.0f} kHz")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def frame(label, b, h=315):
    print(f'<svg viewBox="0 0 610 {h}" width="610" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


def fig_edges():
    x0, y0, w, h = 70, 30, 500, 220
    lo, hi = math.log10(4e5), math.log10(3e8)
    X = lambda f: round(x0 + w * (math.log10(f) - lo) / (hi - lo), 1)
    Y = lambda v: round(y0 + h * (2 - math.log10(v)) / 6, 1)
    b = [text(x0, 18, "Harmonics at the switching node")]
    for v, s in ((100, "100 V"), (10, "10 V"), (1, "1 V"), (.1, "100 mV"), (.01, "10 mV"), (.001, "1 mV"), (.0001, "0.1 mV")):
        b += [f'<path d="M{x0} {Y(v)}H{x0+w}" opacity="0.25"/>', text(x0 - 6, Y(v) + 4, s, "end")]
    for f, s in ((1e6, "1 MHz"), (1e7, "10 MHz"), (1e8, "100 MHz")):
        b += [f'<path d="M{X(f)} {y0}V{y0+h}" opacity="0.25"/>', text(X(f), y0 + h + 18, s, "middle")]
    for tr, c, lx in ((5e-9, RED, 90), (20e-9, BLUE, 240), (100e-9, GREEN, 400)):
        k = 1 / (math.pi * tr)
        pts = [4e5, k, 3e8]
        b += [f'<polyline points="{" ".join(f"{X(f)},{Y(harmonic(f, tr=tr))}" for f in pts)}" stroke="{c}" stroke-width="2"/>', text(lx, y0 + h + 42, f"{tr*1e9:.0f} ns edges", "start", c)]
    frame("Calculated upper outline of the harmonics of a 90 volt, 400 kilohertz switching node for three edge times. Slower edges have weaker harmonics at high frequency", b)


def fig_ringing():
    x0, y0, w, h = 60, 30, 510, 220
    X = lambda t: round(x0 + w * t / 20e-6, 1)
    Y = lambda v: round(y0 + h * (1 - v / 90), 1)
    b = [text(x0, 18, "Winding voltage, V")]
    for v in (0, 20, 40, 60, 80):
        b += [f'<path d="M{x0} {Y(v)}H{x0+w}" opacity="0.25"/>', text(x0 - 6, Y(v) + 4, str(v), "end")]
    for t in range(0, 21, 5):
        b.append(text(X(t * 1e-6), y0 + h + 18, f"{t} µs", "middle"))
    for (c, name, a), lx in zip(CASES, (80, 210, 370)):
        pts = ring(*a)[::40]
        b += [f'<polyline points="{" ".join(f"{X(t)},{Y(v)}" for t, v in pts)}" stroke="{c}" stroke-width="{2 if c != RED else 1.2}"/>', text(lx, y0 + h + 42, name, "start", c)]
    frame("Calculated voltage on a transformer winding after a rectifier turns off. It rings with nothing added, rings more slowly with a bare capacitor, and settles with a resistor and capacitor", b)


if __name__ == "__main__":
    {"--edges": fig_edges, "--ringing": fig_ringing}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()
