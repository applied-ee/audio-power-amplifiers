#!/usr/bin/env python3
"""Power-device behavior, used by "Semiconductor Devices".

Standard library only. The tables below were read by eye from typical curves in
the makers' datasheets, so expect errors of 5-10%. Everything else is
calculated from them, at the running example: 40 V peaks from +/-45 V rails.
Nothing here is a measurement or a SPICE run.

    python3 device_model.py            print the chapter's numbers
    python3 device_model.py --drive    current against drive voltage
    python3 device_model.py --gain     current gain and the base current it implies
    python3 device_model.py --soa      load curves on a safe operating area
"""
import math
import sys

VT, RAIL, PEAK = 0.02585, 45.0, 40.0

# Sanken 2SC3857, 25 C typical: collector current, current gain at 4 V
HFE = [(0.02, 58), (0.1, 72), (0.5, 89), (1, 95), (2, 99), (3, 96), (5, 86), (10, 57), (15, 38)]
# Sanken 2SC3857, safe operating area: collector-emitter volts, amps
SOA_DC = [(2, 15), (10, 15), (50, 3.0), (60, 2.3), (200, 0.163)]
SOA_100MS = [(2, 15), (30, 15), (40, 10.7), (50, 7.7), (60, 4.8), (70, 3.0), (100, 1.0), (200, 0.19)]
# Renesas 2SK1058 (lateral) and Intersil IRFP240 (vertical), 25 C: gate volts, amps
LATERAL = [(0.2, 0.005), (0.6, 0.1), (1.2, 0.48), (2, 1.0), (3, 1.9), (4, 2.9), (5, 3.8), (6, 4.8), (7, 5.9), (8, 6.9)]
VERTICAL = [(3.9, 0.1), (4.5, 1.0), (5, 2.4), (6, 11.0)]


def loglog(table, x):
    """Interpolate on log axes, as the datasheet curves are drawn."""
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if x <= x1:
            return y0 * (y1 / y0) ** (math.log(x / x0) / math.log(x1 / x0))
    return table[-1][1]


def linear(table, y):
    """Voltage needed for a given current."""
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if y <= y1:
            return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
    return table[-1][0]


def vbe(i):
    """Fitted to the 2SC3857 curve at 25 C: about 0.62 V at 100 mA, 1.03 V at 8 A."""
    return 0.62 + VT * math.log(i / 0.1) + 0.037 * i


def locus(z, degrees, steps=720):
    """Voltage across and current through the upper device while it conducts."""
    out = []
    for n in range(steps):
        a = 2 * math.pi * n / steps
        i = PEAK / z * math.sin(a - math.radians(degrees))
        if i > 0:
            out.append((RAIL - PEAK * math.sin(a), i))
    return out


def share(dv, total, re):
    """Two parallel bipolar devices whose junction voltages differ by dv."""
    lo, hi = total / 2, total
    for _ in range(60):
        a = (lo + hi) / 2
        b = total - a
        if b <= 0 or VT * math.log(a / b) + re * (a - b) > dv:
            hi = a
        else:
            lo = a
    return a, total - a


def numbers():
    r = lambda x, n=2: round(x, n)
    print("transconductance S: bipolar at 0.1 A, 1 A (junction only):", r(0.1 / VT), r(1 / VT, 1))
    k = 11 ** 2 / (4 * 11)
    print("  vertical, square law through 11 S at 11 A: at 0.1 A", r(2 * math.sqrt(k * 0.1)), "| lateral slope near 0.1 A", r((0.125 - 0.08) / 0.1))
    print("drive volts for 5 A: bipolar", r(vbe(5)), "lateral", r(linear(LATERAL, 5)), "vertical", r(linear(VERTICAL, 5)))
    for i in (0.1, 1, 5, 10):
        print("  hFE and base mA at", i, "A:", r(loglog(HFE, i), 0), r(1000 * i / loglog(HFE, i), 1), "| at the guaranteed 50:", r(1000 * i / 50, 0))
    print("stored base charge at 5 A, fT 20 MHz, nC", r(5 / (2 * math.pi * 20e6) * 1e9, 0), "| beta corner kHz", 20e6 / 100 / 1e3, "| gain left at 1 MHz", 20)
    sr = 2 * math.pi * 20e3 * PEAK
    print("slew of 40 V at 20 kHz, V/us", r(sr / 1e6, 1), "| 250 pF mA", r(250e-12 * sr * 1e3), "| 10 pF mA", r(10e-12 * sr * 1e3, 3))
    print("junction to case C/W", r(125 / 150), "| allowed W at case 25, 75, 100 C:", [r((150 - t) / (125 / 150), 0) for t in (25, 75, 100)])
    print("SOA, 2SC3857: V, DC A, W, 100 ms A:", [(v, r(loglog(SOA_DC, v)), r(v * loglog(SOA_DC, v), 0), r(loglog(SOA_100MS, v), 1)) for v in (20, 45, 60, 85, 90, 100)])
    print("loads: largest W, at V and A; worst ratio to DC limit (at V), to 100 ms limit (at V)")
    for z, d in ((8, 0), (4, 0), (8, 45), (6.0, -24), (4, 45), (4, 60)):
        pts = locus(z, d)
        w = max((v * i, v, i) for v, i in pts)
        dc = max((i / loglog(SOA_DC, max(v, 2)), v) for v, i in pts)
        ms = max((i / loglog(SOA_100MS, max(v, 2)), v) for v, i in pts)
        print("  ", z, d, [r(x, 1) for x in w], "DC", [r(x) for x in dc], "100 ms", [r(x) for x in ms])
    print("parallel pair, 200 mA total, 10 mV mismatch: no resistor", [r(1000 * x, 0) for x in share(0.01, 0.2, 1e-6)],
          "0.22 ohm", [r(1000 * x, 0) for x in share(0.01, 0.2, 0.22)])
    print("  at 5 A total: no resistor", [r(x) for x in share(0.01, 5, 1e-6)], "0.22 ohm", [r(x) for x in share(0.01, 5, 0.22)])
    print("  20 C hotter junction, 40 mV, 5 A total: no resistor", [r(x) for x in share(0.04, 5, 1e-6)], "0.22 ohm", [r(x) for x in share(0.04, 5, 0.22)])


BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def text(x, y, s, a="start", fill="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none"{extra}>{s}</text>'


def path(pts, color, w=2.2, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"{extra}/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, y0, y1, xs, ys):
    d = "".join(f"M{x:.0f} {y0}V{y1}" for x in xs) + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys)
    return f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>'


def drive():
    x, y = lambda v: 60 + 500 * v / 8, lambda i: 290 - 42 * i
    b = [grid(60, 560, 38, 290, [x(v) for v in range(0, 9, 2)], [y(i) for i in range(0, 7, 2)])]
    b.append(path([(x(vbe(i / 20)), y(i / 20)) for i in range(1, 120)], BLUE))
    b.append(path([(x(v), y(i)) for v, i in LATERAL if i < 6], GREEN))
    b.append(path([(x(v), y(i)) for v, i in VERTICAL if i < 2.5] + [(x(5.42), y(6))], RED))
    b += [text(x(v), 308, f"{v} V", "middle") for v in range(0, 9, 2)] + [text(52, y(i) + 4, f"{i} A", "end") for i in range(0, 7, 2)]
    b += [text(60, 24, "Output current"), text(560, 328, "Voltage at the base or gate", "end"),
          text(x(1.0), 60, "Bipolar", fill=BLUE), text(x(3.2), y(3), "Lateral MOSFET", "end", GREEN), text(x(5.4), y(1.4), "Vertical MOSFET", fill=RED)]
    frame(600, 340, "Output current against drive voltage: a bipolar device needs under 1 volt for 5 amps, a lateral MOSFET about 6 and a vertical MOSFET about 5", b)


def gain():
    x, y = lambda i: 60 + 500 * math.log10(i / 0.02) / math.log10(750), lambda h: 200 - 1.5 * h
    ticks = (0.02, 0.1, 0.5, 1, 5, 10, 15)
    b = [grid(60, 560, 38, 200, [x(i) for i in ticks], [y(h) for h in (0, 50, 100)])]
    pts = [0.02 * 750 ** (k / 120) for k in range(121)]
    b.append(path([(x(i), y(loglog(HFE, min(i, 15)))) for i in pts], BLUE))
    b.append(f'<path d="M60 {y(50):.0f}H560" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    b += [text(x(i), 218, f"{i:g}", "middle") for i in ticks if i != 15] + [text(52, y(h) + 4, str(h), "end") for h in (0, 50, 100)]
    b += [text(60, 24, "Current gain"), text(560, 238, "Collector current, A", "end"), text(x(0.1), y(82), "Typical", fill=BLUE), text(x(0.05), y(40), "Guaranteed at 5 A", fill=RED)]
    frame(600, 250, "Current gain of a 2SC3857: it peaks near 2 amps and falls by almost half at 10 amps", b)


def soa():
    x = lambda v: 60 + 500 * math.log10(v / 5) / math.log10(40)
    y = lambda i: 40 + 280 * math.log10(20 / i) / 2
    vt, it = (5, 10, 20, 50, 100, 200), (0.2, 0.5, 1, 2, 5, 10, 20)
    b = [grid(60, 560, 40, 320, [x(v) for v in vt], [y(i) for i in it])]
    for table, dash in ((SOA_DC, ""), (SOA_100MS, ' stroke-dasharray="6 4"')):
        vs = [v for v in (5 * 40 ** (k / 200) for k in range(201)) if loglog(table, v) >= 0.2]
        b.append(path([(x(v), y(loglog(table, v))) for v in vs], "currentColor", 2.4, dash))
    for z, d, c in ((8, 0, GREEN), (8, 45, BLUE), (4, 45, RED)):
        pts = [(v, i) for v, i in locus(z, d, 1440) if i > 0.2 and v >= 5]
        # start the path at the first point after the device turns on
        cut = next((k for k in range(1, len(pts)) if abs(pts[k][0] - pts[k - 1][0]) > 2), 0)
        b.append(path([(x(v), y(i)) for v, i in pts[cut:] + pts[:cut]], c))
    b += [text(x(v), 338, f"{v} V", "middle") for v in vt] + [text(52, y(i) + 4, f"{i:g} A", "end") for i in it]
    b += [text(60, 24, "Collector current"), text(560, 358, "Voltage across the device", "end"),
          text(x(5.2), y(16.3), "DC limit"), text(x(34), y(16), "100 ms limit"),
          text(x(20), y(1.2), "8 Ω resistor", fill=GREEN), text(x(47), y(0.4), "8 Ω, 45°", fill=BLUE), text(x(18), y(11.3), "4 Ω, 45°", fill=RED)]
    frame(600, 370, "Safe operating area of a 2SC3857 with the paths of three loads: the 8 ohm resistor stays inside, 8 ohms at 45 degrees touches the DC limit, and 4 ohms at 45 degrees crosses it", b)


if __name__ == "__main__":
    {"--drive": drive, "--gain": gain, "--soa": soa}.get(sys.argv[1] if len(sys.argv) > 1 else "", numbers)()
