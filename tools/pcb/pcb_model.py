#!/usr/bin/env python3
"""Calculations and figures for PCB Design.

    python3 -B pcb_model.py            tables
    python3 -B pcb_model.py --width    trace heating against width

Standard library only. Heating uses the IPC-2221 curve fit for outer layers,
I = 0.048 dT^0.44 A^0.725 (A in square mils), which suits a single trace in
still air. Copper is at 20 C unless stated. Inductance is for flat strips,
alone, in pairs, or over a wide plane (Hammerstad's microstrip fit). Capacitance between neighbors
is assumed, not derived. Nothing is measured, and no SPICE is used.
"""
import math
import sys

RHO, MU, E0 = 1.72e-8, 4e-7 * math.pi, 8.854e-12
OZ = 35e-6
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"
MIL2 = (25.4e-6) ** 2


def res(w_mm, l_mm, oz=1):
    return RHO * l_mm * 1e-3 / (w_mm * 1e-3 * OZ * oz)


def rise(i, w_mm, oz=1):
    """Temperature rise in C, from the IPC-2221 fit."""
    a = w_mm * 1e-3 * OZ * oz / MIL2
    return (i / (0.048 * a ** 0.725)) ** (1 / 0.44)


def width(i, dt, oz=1):
    a = (i / (0.048 * dt ** 0.44)) ** (1 / 0.725)
    return a * MIL2 / (OZ * oz) * 1e3


def strip(l_mm, w_mm, t=OZ):
    """Partial inductance of a flat strip, henries."""
    l, w = l_mm * 1e-3, w_mm * 1e-3
    return 2e-7 * l * (math.log(2 * l / (w + t)) + 0.5 + 0.2235 * (w + t) / l)


def pair(l_mm, w_mm, gap_mm):
    """Loop inductance, out and back on two equal strips, centers gap apart."""
    return MU / math.pi * l_mm * 1e-3 * math.log(gap_mm / (0.2235 * w_mm))


def over_plane(l_mm, w_mm, h_mm):
    """Loop inductance over a wide plane, Hammerstad's fit for w >= h."""
    u = w_mm / h_mm
    return MU * l_mm * 1e-3 / (u + 1.393 + 0.667 * math.log(u + 1.444))


def tables():
    print("Trace, 100 mm, 1 oz: width, resistance, drop at 5 A pk, rise at 3.54 A rms")
    for w in (0.5, 1, 2, 5, 10):
        print(f"  {w:4} mm {res(w,100)*1e3:6.1f} mohm {5*res(w,100)*1e3:5.0f} mV  {rise(3.54,w):7.1f} C")
    print("Width for 10 C and 20 C rise, 1 oz / 2 oz")
    for i in (1, 2.5, 3.54, 5, 10):
        print(f"  {i:5} A  {width(i,10):.1f} {width(i,20):.1f} / {width(i,10,2):.1f} {width(i,20,2):.1f} mm")
    print("Rail current RMS, one rail 5 A pk half waves:", 5 / 2, " load 3.54")
    print("Notebook check, 0.25 mm x 25.4 mm:", round(res(.254, 25.4), 3), "ohm")
    print("Emitter resistor 0.22 ohm with unequal traces, 10 mm of 2 mm trace:", round(res(2, 10) * 1e3, 2), "mohm", round(res(2, 10) / .22 * 100, 1), "%")
    print("Warm copper, +40 C: x", round(1 + .0039 * 40, 2))
    print("\nStray capacitance onto the VAS base or collector")
    for c in (1, 3, 5):
        print(f"  {c} pF beside 89 pF {c/89*100:.0f}%, beside 12 pF {c/12*100:.0f}%")
    # output to non-inverting input: loop gain through C into source R
    print("Output to non-inverting input: frequency where returned signal x 28.28 = 1")
    for c in (.1, .5, 1):
        for r in (1e3, 10e3):
            x = 1 / 28.28
            f = x / (2 * math.pi * r * c * 1e-12 * math.sqrt(1 - x * x))
            print(f"  {c} pF, {r/1e3:g}k: {f/1e3:.0f} kHz")
    print("\nLoop inductance, 50 mm out and back, 2 mm trace; impedance at 500 kHz; spike for 6 A in 10 ns")
    for name, L in (("return 30 mm away", pair(50, 2, 30)), ("return 3 mm away", pair(50, 2, 3)), ("plane 1.5 mm below", over_plane(50, 2, 1.5)), ("plane 0.2 mm below", over_plane(50, 2, .2))):
        print(f"  {name:20s} {L*1e9:.0f} nH  {2*math.pi*5e5*L*1e3:.0f} mohm  {L*6/10e-9:.0f} V")
    print("One strip alone")
    for l in (10, 20, 50, 100):
        L = strip(l, 2)
        print(f"  {l} mm: {L*1e9:.0f} nH; with 100 nF resonates at {1/(2*math.pi*math.sqrt(L*1e-7))/1e6:.1f} MHz; 6 A in 10 ns: {L*6/10e-9:.0f} V")
    print("\nCreepage interpolated at 250 V, group III, degree 2:", round(1.25 + (250 - 63) / (400 - 63) * 2.75, 2), "mm; reinforced x2")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def fig_width():
    x0, y0, w, h = 60, 30, 500, 220
    X = lambda mm: round(x0 + w * mm / 10, 1)
    Y = lambda t: round(y0 + h * (1 - t / 60), 1)
    b = [text(x0, 18, "Temperature rise, °C")]
    for t in range(0, 61, 10):
        b += [f'<path d="M{x0} {Y(t)}H{x0+w}" opacity="0.25"/>', text(x0 - 6, Y(t) + 4, str(t), "end")]
    for mm in range(0, 11, 2):
        b.append(text(X(mm), y0 + h + 18, f"{mm} mm", "middle"))
    for i, c, s, lx in ((2.5, GREEN, "2.5 A: one supply rail", 60), (3.54, BLUE, "3.5 A: loudspeaker, 8 Ω", 215), (5, RED, "5 A: loudspeaker, 4 Ω", 385)):
        pts = [(k / 20, rise(i, k / 20)) for k in range(4, 201)]
        pts = [p for p in pts if p[1] <= 60]
        b += [f'<polyline points="{" ".join(f"{X(a)},{Y(t)}" for a, t in pts)}" stroke="{c}" stroke-width="2"/>', text(lx, y0 + h + 42, s, "start", c)]
    print(f'<svg viewBox="0 0 600 305" width="600" role="img" aria-label="Calculated temperature rise of a circuit-board trace against its width, for three RMS currents" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


if __name__ == "__main__":
    {"--width": fig_width}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()
