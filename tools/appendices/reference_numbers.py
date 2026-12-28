#!/usr/bin/env python3
"""Numbers and figures for the appendices. Standard library only; everything printed is CALCULATED
from the running example or from the published onsemi MJL3281A/MJL1302A datasheet values below.

    python3 reference_numbers.py             print the tables
    python3 reference_numbers.py --sine      figure: one sine wave, four ways to name its size
    python3 reference_numbers.py --soa       figure: datasheet limits and two load lines
"""
import math
import sys

PI = math.pi
# published, MJL3281A/MJL1302A datasheet, revision 12
P25, RJC, DERATE, TJMAX, ICMAX, VCEO = 200.0, 0.625, 1.43, 150.0, 15.0, 260.0
SB = ((50.0, 4.0), (100.0, 1.0))
RAIL = 47.0


def db(r): return 20 * math.log10(r)


def a_weight(f):
    r = lambda f: 12194**2 * f**4 / ((f*f + 20.6**2) * math.sqrt((f*f + 107.7**2) * (f*f + 737.9**2)) * (f*f + 12194**2))
    return db(r(f) / r(1000))


def tables():
    print("levels into 8 ohm: W, RMS, peak, p-p, dBW, dBV, dBu, dB re 100 W")
    for w in (.001, .1, 1, 10, 50, 80, 100, 200):
        v = math.sqrt(w * 8)
        print(f"  {w:g}: {v:.3f} {v*2**.5:.3f} {2*v*2**.5:.2f} {10*math.log10(w):.1f} {db(v):.1f} {db(v/math.sqrt(.6)):.1f} {10*math.log10(w/100):.1f}")
    print("2.83 V into 8, 4 ohm:", 2.83**2/8, 2.83**2/4)
    print("0 dBu =", math.sqrt(.6), "V; 0 dBV =", db(1/math.sqrt(.6)), "dBu; -10 dBV =", 10**-.5, "V; +4 dBu =", math.sqrt(.6)*10**.2, "V")
    print("dB to ratios:", [(d, round(10**(d/20), 3), round(10**(d/10), 3)) for d in (.1, .5, 1, 3, 6, 10, 20, 40, 60, 80, 100)])
    print("percent to dB:", [(p, round(db(p/100), 1)) for p in (10, 1, .1, .01, .008, .001)])
    print("waveform: crest factor, average-responding meter error %")
    for n, rms, avg in (("sine", 2**-.5, 2/PI), ("square", 1, 1), ("triangle", 3**-.5, .5)):
        print("  ", n, round(1/rms, 3), round(db(1/rms), 2), round(100*(avg*PI/(2*2**.5)/rms - 1), 1))
    print("two equal levels, unrelated / in step:", 10*math.log10(2), db(2), "; 10 dB apart adds", 10*math.log10(1.1))
    print("A-weighting:", [(f, round(a_weight(f), 1)) for f in (20, 50, 60, 100, 120, 1000, 3000, 10000, 20000)])
    print("noise bandwidth 80k against 20k:", 10*math.log10(4))
    print("Transistor: max dissipation from Rjc", (TJMAX-25)/RJC, "; derating implied by Rjc", 1/RJC, "; left at 150 by the printed slope", P25-DERATE*125)
    for t in (25, 50, 70, 100):
        print("   case", t, ": by Rjc", (TJMAX-t)/RJC, "; by the printed slope", round(P25-DERATE*(t-25), 0))
    print("   watts at the second-breakdown points", [a*b for a, b in SB], "; slope", math.log(4)/math.log(2))
    print("   load lines, rails +-47: peak W", [(r, round(RAIL**2/4/r, 1), RAIL/2, round(RAIL/2/r, 2)) for r in (8, 4)])
    print("Running example: heat", 2*47*40/PI/8-100, "; max", 2*47**2/PI**2/8, "; base current at 5 A, gain 75", 5/75)
    print("corner 22k, 4.7u:", 1/(2*PI*22e3*4.7e-6), "; 10 kohm noise 20 kHz", math.sqrt(4*1.38e-23*300*1e4*2e4)*1e6, "uV")
    print("slew", 2*PI*20e3*40/1e6, "; ripple 1.59 A, 10 mF, 120 Hz", 1.59/120/.01, "; gain dB", db(28.28), "; efficiency at 40 of 47 V", PI/4*40/47)
    print("gm at 1 mA, 1 A:", .001/.026, 1/.026)


def svg(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body) + "\n</svg>")


def T(x, y, s, a="start", c="currentColor", w=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{c}" stroke="none"{w}>{s}</text>'


def sine():
    B, R, G = "#2563eb", "#dc2626", "#16a34a"
    X, Y = (lambda t: 60 + 300 * t), (lambda v: 130 - 2.4 * v)
    b = ['<g stroke="#64748b" stroke-width="0.8">', f'<path d="M60 {Y(0)}H360"/>', '</g>']
    b.append(f'<path stroke="{B}" stroke-width="2" d="M' + "L".join(f"{X(i/100):.1f} {Y(40*math.sin(4*PI*i/100)):.1f}" for i in range(101)) + '"/>')
    for v, c, s in ((40, R, "Peak: 40 V"), (28.28, G, "RMS: 28.28 V")):
        b += [f'<path stroke="{c}" stroke-dasharray="5 4" d="M60 {Y(v):.1f}H370"/>', T(376, Y(v) + 4, s, c=c)]
    b += [f'<path stroke="{R}" stroke-dasharray="5 4" d="M60 {Y(-40):.1f}H370"/>', f'<path d="M490 {Y(40):.1f}V{Y(-40):.1f}M485 {Y(40):.1f}h10M485 {Y(-40):.1f}h10"/>',
          T(500, Y(0) + 4, "Peak-to-peak:"), T(500, Y(0) + 20, "80 V"), T(376, Y(0) + 4, "Average: 0 V"), T(52, Y(0) + 4, "0", "end")]
    svg(600, 260, "A 100 W sine wave into 8 ohms has a peak of 40 V, an RMS value of 28.28 V, a peak-to-peak value of 80 V, and an average of zero", b)


def soa():
    B, R, O, K = "#2563eb", "#dc2626", "#16a34a", "#64748b"
    X = lambda v: 60 + 380 * math.log10(v / 5) / math.log10(60)
    Y = lambda i: 270 - 240 * math.log10(i / .2) / math.log10(100)
    line = lambda pts: "M" + "L".join(f"{X(v):.1f} {Y(i):.1f}" for v, i in pts)
    b = [f'<g stroke="{K}" stroke-opacity="0.35" stroke-width="0.8">']
    b += [f'<path d="M{X(v):.1f} 30V270"/>' for v in (5, 10, 20, 50, 100, 200)] + [f'<path d="M60 {Y(i):.1f}H440"/>' for i in (.2, .5, 1, 2, 5, 10, 20)] + ['</g>']
    b += [T(X(v), 287, str(v), "middle") for v in (5, 10, 20, 50, 100, 200)] + [T(53, Y(i) + 4, str(i), "end") for i in (.2, .5, 1, 2, 5, 10, 20)]
    b += [T(250, 306, "Voltage across the transistor (V)", "middle"), '<text transform="translate(18 150) rotate(-90)" text-anchor="middle" fill="currentColor" stroke="none">Collector current (A)</text>']
    p70 = (TJMAX - 70) / RJC
    cross = 50 * P25 / p70   # where 128 W meets the second-breakdown line I = 10000/V^2
    b.append(f'<path stroke="{R}" stroke-width="2.2" d="{line([(5, 15), (200/15, 15), (50, 4), (100, 1)])}"/>')
    b.append(f'<path stroke="{R}" stroke-width="2" stroke-dasharray="6 4" d="{line([(p70/15, 15), (cross, p70/cross)])}"/>')
    b += [f'<circle cx="{X(v):.1f}" cy="{Y(i):.1f}" r="4" fill="{R}" stroke="none"/>' for v, i in SB]
    for r, c in ((8, B), (4, O)):
        pts = [(v, (RAIL - v) / r) for v in [7 + .5 * k for k in range(79)] if (RAIL - v) / r >= .2]
        b.append(f'<path stroke="{c}" stroke-width="2" d="{line(pts)}"/>')
    for n, (c, d, s) in enumerate(((R, "", "Limit, case at 25 °C"), (R, ' stroke-dasharray="6 4"', "Power limit, case at 70 °C"), (O, "", "4 Ω load, 47 V rails"), (B, "", "8 Ω load, 47 V rails"))):
        b += [f'<path stroke="{c}" stroke-width="2"{d} d="M452 {60+n*24}h22"/>', T(480, 64 + n * 24, s)]
    b.append(T(X(100) + 8, Y(1) + 4, "100 V, 1 A"))
    svg(650, 315, "One output transistor: published limits at 25 degrees, the lower power limit at 70 degrees, and load lines for 8 and 4 ohms. The 4 ohm line crosses the 70 degree limit", b)


if __name__ == "__main__":
    sine() if "--sine" in sys.argv else soa() if "--soa" in sys.argv else tables()
