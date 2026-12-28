#!/usr/bin/env python3
"""Calculations and figures for Protection Circuits.

    python3 -B protection_model.py            tables
    python3 -B protection_model.py --limits   limiter lines, loads, and safe area

Standard library only. Running example: +/-45 V rails, 40 V peak, 0.22 ohm
emitter resistors, two output pairs. Limiter: a transistor turning on at
0.65 V, fed from the emitter resistor through R1, with R2 to ground through a
diode, as drawn in the Carver. Safe area: 2SC3857 at 25 C case, points read by
eye in tools/devices. A real case is hotter, so real limits are lower.
Detector: one resistor and one capacitor. Not measured, no SPICE.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "devices"))
import device_model as dm  # noqa: E402

RAIL, PEAK, VBE, VD = 45.0, 40.0, 0.65, 0.65
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def limit(vout, re, r1, r2, n=1):
    """Limiting current, A, in the upper half, against output voltage."""
    k = r2 / (r1 + r2)
    if r2 > 1e8 or vout + VBE <= VD:      # no slope, or diode off
        return n * VBE / re
    return n * (VBE + (1 - k) * (vout - VD)) / k / re


def locus(z, deg, n=361):
    """(Vce, I) of the upper half for a full-power sine wave."""
    out = []
    for k in range(n):
        t = math.pi * k / (n - 1)
        out.append((RAIL - PEAK * math.sin(t + math.radians(deg)), PEAK / z * math.sin(t)))
    return out


R1, R2 = 270.0, 6800.0


def trip(rc, vth, v):
    return -rc * math.log(1 - vth / v)


def tables():
    print("Limiter, per device 0.22 ohm; two pairs total")
    for name, a in (("current only", (0.22, R1, 1e9)), (f"one slope, {R1:.0f}/{R2:.0f}", (0.22, R1, R2))):
        print(f"  {name}:", *(f"{v:+.0f} V {limit(v,*a,2):.1f} A" for v in (-40, 0, 20, 40)))
        i = limit(0, *a, 1)
        print(f"     into a short: {i*RAIL:.0f} W in each device, {2*i*RAIL:.0f} W in all")
    print("Carver left, 270/4700, 0.22 ohm, two devices:", *(f"{v} V {limit(v,.22,270,4700,2):.1f} A" for v in (0, 20, 40, 56.6)))
    print("Marantz, output at 0 V, 0.2 ohm, 100/150 divider, 0.6 V:", round(0.6 / (150 / 250) / 0.2, 1), "A")
    print("Safe area per device at 45 V: DC", round(dm.loglog(dm.SOA_DC, 45), 1), "A, 100 ms", round(dm.loglog(dm.SOA_100MS, 45), 1), "; at 85 V", round(dm.loglog(dm.SOA_DC, 85), 2), round(dm.loglog(dm.SOA_100MS, 85), 2))
    for z, d in ((8, 0), (4, 0), (8, 45), (8, 60), (4, 45), (4, 60)):
        m = min(limit(RAIL - v, 0.22, R1, R2, 2) - i for v, i in locus(z, d))
        c = min(limit(RAIL - v, 0.22, R1, 1e9, 2) - i for v, i in locus(z, d))
        print(f"  {z} ohm {d} deg: margin one slope {m:+.1f} A, current only {c:+.1f} A")
    print("\nDC detector, threshold 1 V")
    for rc in (0.03, 0.1, 0.3, 1, 3):
        f = PEAK / (2 * math.pi * rc * 1.0)
        print(f"  RC {rc} s: full-power bass trips below {f:.1f} Hz; 45 V fault {trip(rc,1,45)*1e3:.0f} ms, 5 V {trip(rc,1,5)*1e3:.0f} ms, 1.5 V {trip(rc,1,1.5):.2f} s")
    r = 6.0
    print("\n45 V into a 6 ohm coil:", round(45 / r, 1), "A,", round(45 * 45 / r), "W;", *(f"{t} ms {45*45/r*t/1e3:.0f} J" for t in (30, 100, 1000)))
    p = 1 / (1 / 22e3 + 1 / 22e3 + 1 / 6.8e3)
    print("Onkyo detector: time constant", round(p * 220e-6, 2), "s; share of one channel's DC", round((1 / 22e3) * p, 3))
    q = limit(0, .22, R1, R2, 2) * RAIL
    print("Short circuit, limiting on both halves:", round(q), "W; normal worst sine", round(2 * RAIL ** 2 / (math.pi ** 2 * 8)), "W; 200 J/C sink rises 60 C in", round(60 * 200 / q), "s")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def fig_limits():
    x0, y0, w, h = 55, 30, 520, 270
    X = lambda v: round(x0 + w * v / 90, 1)
    Y = lambda i: round(y0 + h * (1 - i / 14), 1)
    b = [text(x0, 18, "Current, both devices together, A")]
    for i in range(0, 15, 2):
        b += [f'<path d="M{x0} {Y(i)}H{x0+w}" opacity="0.2"/>', text(x0 - 6, Y(i) + 4, str(i), "end")]
    for v in range(0, 91, 15):
        b += [f'<path d="M{X(v)} {y0}V{y0+h}" opacity="0.2"/>', text(X(v), y0 + h + 18, f"{v} V", "middle")]
    b.append(text(x0 + w / 2, y0 + h + 36, "Voltage across the output transistor", "middle"))

    def line(pts, c, extra=""):
        pts = [(v, i) for v, i in pts if 0 <= v <= 90 and 0 <= i <= 14]
        b.append(f'<polyline points="{" ".join(f"{X(v)},{Y(i)}" for v, i in pts)}" stroke="{c}" stroke-width="2"{extra}/>')
    line([(v / 2, 2 * dm.loglog(dm.SOA_100MS, max(v / 2, 2))) for v in range(20, 181)], RED)
    line([(v / 2, 2 * dm.loglog(dm.SOA_DC, max(v / 2, 2))) for v in range(20, 181)], RED, ' stroke-dasharray="6 4"')
    line([(v / 2, limit(RAIL - v / 2, 0.22, R1, R2, 2)) for v in range(0, 181)], GREEN)
    line(locus(8, 0), "currentColor")
    line(locus(8, 60), BLUE)
    line(locus(4, 60), BLUE, ' stroke-dasharray="4 3"')
    for y, c, s, d in ((0, RED, "Safe area, 100 ms", ""), (1, RED, "Safe area, steady", "6 4"), (2, GREEN, "Limiter", ""), (3, "currentColor", "8 Ω resistor", ""), (4, BLUE, "8 Ω, 60° reactive", ""), (5, BLUE, "4 Ω, 60° reactive", "4 3")):
        yy = 46 + 17 * y
        b += [f'<path d="M415 {yy}H440" stroke="{c}" stroke-width="2"' + (f' stroke-dasharray="{d}"' if d else "") + "/>", text(447, yy + 4, s)]
    print('<svg viewBox="0 0 610 345" width="610" role="img" aria-label="Output current against transistor voltage: safe area curves, a sloping limiter line, and the paths of three loads" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


if __name__ == "__main__":
    {"--limits": fig_limits}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()
