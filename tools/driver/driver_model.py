#!/usr/bin/env python3
"""Drive current, driver heat, and turn-off, used by "Driver Stage".

Standard library only. The running example: 40 V peaks from +/-45 V rails, one
output pair with 0.22 ohm emitter resistors. Output-device gain is the typical
2SC3857 curve, read by eye. Turn-off uses the simplest charge model: stored
charge = collector current x 8 ns, which is a 20 MHz transition frequency at
every current, or five times that for a 4 MHz device. Real devices are slower at high current and low voltage, and
junction capacitance is left out, so the real problem starts at a lower
frequency. Not a measurement, not a SPICE run.

    python3 driver_model.py          print the chapter's numbers
    python3 driver_model.py --base   base current through a cycle
    python3 driver_model.py --heat   wasted heat against frequency
"""
import math
import sys

RAIL, PEAK, RE, VT = 45.0, 40.0, 0.22, 0.02585
TF = 1 / (2 * math.pi * 20e6)
SLOW = 5 * TF                             # a 4 MHz device
HFE = [(0.02, 58), (0.1, 72), (0.5, 89), (1, 95), (2, 99), (3, 96), (5, 86), (10, 57), (15, 38)]
VBE = 0.62
IQ = 0.118


def hfe(i):
    i = max(i, 0.02)
    for (x0, y0), (x1, y1) in zip(HFE, HFE[1:]):
        if i <= x1:
            return y0 * (y1 / y0) ** (math.log(i / x0) / math.log(x1 / x0))
    return HFE[-1][1]


def vbe(i):
    return VBE + VT * math.log(max(i, 1e-3) / 0.1)


def driver_heat(ohms, r, peak=PEAK, n=2000):
    """Mean heat in one driver, its peak current, and its peak power."""
    tot = top = ptop = 0.0
    for k in range(n):
        v = peak * math.sin(2 * math.pi * k / n)
        i = max(v, 0) / ohms
        ic = (i / hfe(i) if i else 0) + VBE / r
        p = ic * (RAIL - v)
        tot += p / n
        top, ptop = max(top, ic), max(ptop, p)
    return tot, top, ptop


def pull(kind, r, i1, i2):
    """Current taken from the base of the device that is turning off."""
    if kind == "I":                       # resistor from its base to the output
        return (vbe(i1) + RE * i1) / r
    span = vbe(i1) + RE * i1 + vbe(i2) + RE * i2   # base to base
    if kind == "II":                      # one resistor between the two bases
        return span / r
    rest = 2 * VBE + 2 * RE * IQ + 2 * VT * math.log(IQ / 0.1)
    return rest / r + max(span - rest, 0) / 5.0   # capacitor: opposite driver pulls directly, 5 ohm in the way


def overlap(kind, r, f, ohms=8.0, tf=TF, steps=6000):
    """Follow the upper device from the positive peak through zero. Mean wasted current and its peak."""
    w, pk = 2 * math.pi * f, PEAK / ohms
    dt = 1 / f / steps
    q, waste, top, t = (pk / 2 + math.hypot(pk / 2, IQ)) * tf, 0.0, 0.0, 0.25 / f
    while t < 0.75 / f:
        load = pk * math.sin(w * t)
        want = load / 2 + math.hypot(load / 2, IQ)     # smooth Class AB handover, IQ at zero load
        i1 = q / tf
        i2 = max(i1 - load, 0.0)
        if load > 0:
            i2 = max(i2, 1e-3)
        take = pull(kind, r, i1, i2) + i1 / hfe(i1)
        q = max(q - take * dt, want * tf)
        extra = max(q / tf - want, 0.0)
        waste += extra * dt * f
        top = max(top, extra)
        t += dt
    return 2 * waste, top                 # two crossings a cycle


def heat(kind, r, f, ohms=8.0, tf=TF):
    return overlap(kind, r, f, ohms, tf)[0] * 2 * RAIL


def numbers():
    r = lambda x, n=2: round(x, n)
    for o in (8, 4):
        i = PEAK / o
        print(f"{o} ohm: peak A", i, "gain", r(hfe(i), 0), "base mA typical", r(i / hfe(i) * 1e3, 0), "guaranteed 50:", i / 50 * 1e3, "| VAS mA with driver gain 100", r(i / hfe(i) * 10), "three stages uA", r(i / hfe(i) * 100, 1))
        for rr in (100, 220):
            a = driver_heat(o, rr)
            print("   driver with", rr, "ohm: mean W", r(a[0]), "peak mA", r(a[1] * 1e3, 0), "peak W", r(a[2]))
        print("   worst level for the driver W", r(max(driver_heat(o, 100, p)[0] for p in range(5, 41, 5))))
    print("standing mA for 47,100,220,1000:", [r(VBE / x * 1e3, 1) for x in (47, 100, 220, 1000)], "idle W", [r(VBE / x * 45) for x in (47, 100, 220, 1000)])
    print("charge at 5 A nC", r(5 * TF * 1e9, 0), "| base pull needed mA at 20k, 5 A", r(TF * 5 * 2 * math.pi * 2e4 * 1e3, 1), "10 A", r(TF * 10 * 2 * math.pi * 2e4 * 1e3, 1), "| 10 kHz", r(TF * 5 * 2 * math.pi * 1e4 * 1e3, 1))
    print("kHz where resistor just keeps up, 8 ohm:", {x: r(VBE / x / (TF * 5 * 2 * math.pi) / 1e3, 1) for x in (47, 100, 220, 1000)})
    for k, rr in (("I", 1000), ("I", 220), ("I", 100), ("I", 47), ("II", 200), ("II+C", 200)):
        for name, tf in (("20 MHz", TF), ("4 MHz", SLOW)):
            print("heat W", name, k, rr, {f"{f/1e3:.0f}k": r(heat(k, rr, f, 8, tf)) for f in (5e3, 1e4, 2e4, 5e4, 1e5)}, "| 4 ohm 10k, 20k", r(heat(k, rr, 1e4, 4, tf)), r(heat(k, rr, 2e4, 4, tf)))
    print("Onkyo: predriver mA", r(2.2 / 2.2), "W", r(52.9e-3), "driver mA", r(1.2 / 220 * 1e3, 1), "W", r(1.2 / 220 * 52.9), "peak output A", r(math.sqrt(2 * 80 * 8) / 8), "VAS uA", r(4.47 / hfe(4.47) / 1e4 * 1e6, 1))
    print("Marantz: driver mA", r(.5 / 100 * 1e3, 1), "W", r(.5 / 100 * 47), "peak A", r(math.sqrt(2 * 75 * 8) / 8), "| 23 mA VAS over need mA", r(4.33 / 50 / 100 * 1e3, 2))
    print("Carver: predriver mA", r(1.2 / 470 * 1e3, 1), "W", r(1.2 / 470 * 74), "driver mA", r(.6 / 68 * 1e3, 1), "W", r(.6 / 68 * 74), "peak A", r(math.sqrt(2 * 200 * 8) / 8))


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2.2"{extra}/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, y0, y1, xs, ys):
    d = "".join(f"M{x:.0f} {y0}V{y1}" for x in xs) + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys)
    return f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>'


def base():
    """Base current of the upper device over a half cycle at 1 and 20 kHz."""
    x, y = lambda a: 60 + 500 * a, lambda m: 200 - 160 * m / 60
    b = [grid(60, 560, 40, 227, [x(k / 4) for k in range(5)], [y(m) for m in (-10, 0, 20, 40, 60)])]
    for f, c in ((1e3, BLUE), (2e4, RED)):
        p = []
        for k in range(1, 200):
            a = math.pi * k / 200
            i = 5 * math.sin(a)
            p.append((x(k / 200), y((i / hfe(i) + TF * 5 * 2 * math.pi * f * math.cos(a)) * 1e3)))
        b.append(path(p, c))
    b += [text(52, y(m) + 4, f"{m} mA" if m else "0", "end") for m in (0, 20, 40, 60)] + [text(52, y(-10) + 6, "−10 mA", "end")]
    b += [text(60, 24, "Base current of the upper output device"), text(560, 250, "One half cycle", "end"), text(70, 60, "1 kHz", fill=BLUE), text(70, 78, "20 kHz", fill=RED)]
    frame(600, 262, "Base current through a half cycle: at 1 kilohertz always positive, at 20 kilohertz it must become negative before the end", b)


def heatplot():
    x, y = lambda f: 60 + 500 * math.log10(f / 1e3) / 2, lambda p: 240 - 200 * min(p, 25) / 25
    b = [grid(60, 560, 40, 240, [x(f) for f in (1e3, 1e4, 2e4, 1e5)], [y(p) for p in range(0, 26, 5)])]
    for k, r, c, e in (("I", 1000, RED, ""), ("I", 220, "currentColor", ""), ("I", 100, BLUE, ""), ("II+C", 200, GREEN, ' stroke-dasharray="6 4"')):
        pts = []
        for n in range(61):
            f = 1e3 * 10 ** (n / 30)
            p = heat(k, r, f, 8, SLOW)
            pts.append((x(f), y(p)))
            if p > 25:
                break
        b.append(path(pts, c, e))
    b += [text(x(f), 258, s, "middle") for f, s in ((1e3, "1 kHz"), (1e4, "10 kHz"), (2e4, "20 kHz"), (1e5, "100 kHz"))] + [text(52, y(p) + 4, f"{p} W" if p else "0", "end") for p in range(0, 26, 5)]
    b += [text(60, 24, "Heat wasted by overlap"), text(560, 278, "Frequency at full output", "end"), text(70, 60, "1 kΩ to the output", fill=RED), text(70, 78, "220 Ω to the output"), text(70, 96, "100 Ω to the output", fill=BLUE), text(70, 114, "200 Ω between drivers, with capacitor", fill=GREEN)]
    frame(600, 288, "Wasted heat against frequency: large with 1 kilohm, delayed by lower resistors, and nearly absent with a shared resistor and capacitor", b)


if __name__ == "__main__":
    {"--base": base, "--heat": heatplot}.get((sys.argv + [""])[1], numbers)()
