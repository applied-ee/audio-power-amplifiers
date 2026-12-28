#!/usr/bin/env python3
"""Current sources and mirrors, used by "Current Sources and Mirrors".

Standard library only. Small-signal and exponential-junction arithmetic with
round-number devices: current gain 200, Early voltage 100 V, 0.6 V base to
emitter at 2 mA. Real parts vary widely. Nothing here is a measurement or a
SPICE run.

    python3 source_model.py            print the chapter's numbers
    python3 source_model.py --flat     current against voltage, resistor and source
    python3 source_model.py --mirror   mirror error against emitter-resistor drop
"""
import math
import sys

VT, BETA, VA = 0.02585, 200, 100.0
RAIL, I = 45.0, 2e-3
TC_VBE, TC_LED = -2.0e-3, -1.9e-3        # V per C; the LED's is Kingbright's published value
RD_DIODE, RD_LED = VT / I, 20.0          # ohms; the LED's is from Jung's measurements
R_FEED = 22e3                            # feeds the reference from ground, about 2 mA

# name: (volts across the emitter resistor, its drift V per C, slope resistance of the reference)
REFS = {
    "two diodes": (0.6, 2 * TC_VBE - TC_VBE, 2 * RD_DIODE),
    "one LED": (1.0, TC_LED - TC_VBE, RD_LED),
    "LED + diode": (1.8, TC_LED + TC_VBE - TC_VBE, RD_LED + RD_DIODE),
}


def output_resistance(re, i=I, rb=0.0):
    ro, rpi, gm = VA / i, BETA * VT / i, i / VT
    par = re * (rpi + rb) / (re + rpi + rb)
    return ro + par * (1 + gm * ro * rpi / (rpi + rb))


def mirror_error(dv, drop):
    """Fractional error when one junction needs dv less than the other."""
    lo, hi = 1.0, 2.0
    for _ in range(60):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if VT * math.log(x) + drop * (x - 1) < dv else (lo, x)
    return lo - 1


def numbers():
    r = lambda x, n=2: round(x, n)
    print("reference | RE ohm for 2 mA | drift for +30 C % | uA for 1 V ripple | output Mohm | uA for 1.41 V | minimum V")
    for name, (v, tc, rd) in REFS.items():
        re = v / I
        rout = output_resistance(re, rb=rd)
        ripple = rd / (R_FEED + rd) / (re + VT / I)
        print("  ", name, "|", r(re, 0), "|", r(100 * 30 * tc / v, 1), "|", r(ripple * 1e6, 1), "|", r(rout / 1e6), "|", r(1.414 / rout * 1e6, 2), "|", r(v + 0.2, 1))
    print("   two-transistor: 0.6 V, drift % for +30 C", r(100 * 30 * TC_VBE / 0.6, 1), "| sense VBE change for 1 V ripple mV", r(VT * math.log(1 + 1 / 44) * 1e3), "uA", r(VT * math.log(1 + 1 / 44) / 300 * 1e6, 1))
    print("   bare transistor output kohm", VA / I / 1e3, "| 22k resistor: uA for 1.41 V", r(1.414 / 22 * 1e3, 0), "| for 1 V", r(1e3 / 22, 0))
    print("3.5 pF: reactance Mohm at 20 kHz", r(1 / (2 * math.pi * 2e4 * 3.5e-12) / 1e6), "| uA at 40 V peak", r(40 * 2 * math.pi * 2e4 * 3.5e-12 * 1e6, 1),
          "| equals 1.67 M at kHz", r(1 / (2 * math.pi * 1.67e6 * 3.5e-12) / 1e3, 0))
    print("VAS load, 5 mA: resistor kohm", 45 / 5, "| current at -40, 0, +40 V out, mA", [r((45 + v) / 9, 1) for v in (-40, 0, 40)],
          "| source with 1.8 V: Mohm", r(output_resistance(360, 5e-3, 33) / 1e6), "| change over 80 V uA", r(80 / output_resistance(360, 5e-3, 33) * 1e6, 0))
    print("mirror, base-current error %: plain", r(200 / (BETA + 2), 2), "| with helper", r(200 / (BETA * (BETA + 1) + 2), 4), "| VAS base uA at 5 mA", 5e3 / BETA)
    print("mirror, % error for 2 mV, 5 mV, 20 mV: drop mV")
    for d in (0, 0.02, 0.06, 0.1, 0.3):
        print("  ", r(d * 1e3, 0), [r(100 * mirror_error(x, d), 1) for x in (2e-3, 5e-3, 20e-3)])
    print("mirror, Early error for 1 V, 40 V difference %, no resistor:", r(100 / VA, 1), r(40 * 100 / VA, 0))
    print("Onkyo: string mA", r((49.9 + 48.8) / 47e3 * 1e3), "| tail", r(1.8 / 430 * 1e3), "| VAS load", r(1.8 / 560 * 1e3), "| mirror drop mV", r(10 * 1.95, 1),
          "| output Mohm tail", r(output_resistance(430, 4.2e-3, 33) / 1e6), "| drift % per 30 C", r(100 * 30 * TC_LED / 1.8, 1))
    i = (51.2 - 0.7) / (360 + 430)      # ground, 360 ohm, a forward-biased gate, shorted Q509, 430 ohm, rail
    print("  shorted tail transistor, through one gate mA", r(i * 1e3, 0), "W in 430 ohm", r(i * i * 430, 1), "| LED 0.2 V higher %", r(20 / 1.8, 0), "| 3 V LED %", r(100 * (3.0 - 1.7) / 1.8, 0))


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


def flat():
    x, y = lambda v: 60 + 500 * v / 90, lambda ma: 240 - 50 * ma
    rout = output_resistance(500, rb=RD_LED)
    b = [grid(60, 560, 40, 240, [x(v) for v in range(0, 91, 15)], [y(i) for i in range(5)])]
    b.append(path([(x(0), y(0)), (x(88), y(4))], RED))
    b.append(path([(x(0), y(0)), (x(1.2), y(1.94))] + [(x(v), y(2 + (v - 45) / rout * 1e3)) for v in (1.4, 45, 90)], BLUE))
    b += [text(x(v), 258, f"{v} V", "middle") for v in range(0, 91, 15)] + [text(52, y(i) + 4, f"{i} mA", "end") for i in range(5)]
    b += [text(60, 24, "Current"), text(560, 278, "Voltage across the source", "end"), text(x(62), y(3.35), "22 kΩ resistor", "end", RED), text(x(12), y(2.15), "Transistor source with one LED", fill=BLUE)]
    frame(600, 288, "Current against voltage: a 22 kilohm resistor rises in a straight line from zero to 4 milliamps, while a transistor current source stays at 2 milliamps from about 1.2 volts upward", b)


def mirror():
    x, y = lambda mv: 60 + 500 * mv / 300, lambda p: 240 - 10 * p
    b = [grid(60, 560, 40, 240, [x(v) for v in range(0, 301, 50)], [y(p) for p in range(0, 21, 5)])]
    for dv, c in ((2e-3, BLUE), (5e-3, RED)):
        b.append(path([(x(m), y(100 * mirror_error(dv, m / 1e3))) for m in range(0, 301, 3) if mirror_error(dv, m / 1e3) <= 0.2], c))
    b.append(f'<path d="M{x(60):.0f} 40V240" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    b += [text(x(v), 258, f"{v} mV", "middle") for v in range(0, 301, 50)] + [text(52, y(p) + 4, f"{p}%", "end") for p in range(0, 21, 5)]
    b += [text(60, 24, "Error in the copied current"), text(560, 278, "Voltage across each emitter resistor", "end"), text(x(66), 56, "60 mV", fill=GREEN),
          text(x(110), y(5.2), "5 mV mismatch", fill=RED), text(x(3), y(0.7), "2 mV mismatch", fill=BLUE)]
    frame(600, 288, "Mirror error against emitter resistor voltage: a 2 millivolt mismatch causes 8 percent error with no resistor and about 2 percent with 60 millivolts", b)


if __name__ == "__main__":
    {"--flat": flat, "--mirror": mirror}.get(sys.argv[1] if len(sys.argv) > 1 else "", numbers)()
