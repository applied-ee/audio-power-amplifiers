#!/usr/bin/env python3
"""Bias spreader and thermal tracking, used by "Bias Networks".

Standard library only. The running example: +/-45 V, one output pair with 0.22 ohm
emitter resistors, 118 mA, drivers ahead of them, so the spreader covers four
junctions. Every junction falls 2 mV per degree. The thermal values are round
numbers for a medium heatsink, not data for a real amplifier. Heat is averaged,
so nothing here follows a single cycle. Not a measurement, not a SPICE run.

    python3 bias_model.py         print the chapter's numbers
    python3 bias_model.py --vas   current against VAS current
    python3 bias_model.py --heat  current through a loud passage
"""
import math
import sys

VT, TC, RE, IQ, RAIL = 0.02585, 2e-3, 0.22, 0.118, 45.0
VBE, BETA = 0.62, 200
IVAS = 5e-3
R2 = 1000.0
RATIO = (4 * VBE + 2 * IQ * RE) / VBE          # spreader voltage over one VBE
R1 = R2 * (RATIO - 1)
RJC, RCS, RSA = 1.0, 0.5, 1.0                  # junction-case, case-sink per device; sink to air, shared
CC, CS, CSENSE = 6.0, 500.0, 20.0              # J/K for case and sink; seconds for the sensor
PLOUD = 40.0                                   # signal heat, both devices


def solve(extra):
    """Output current when the spread is `extra` volts more than the junctions want at IQ."""
    lo, hi = 1e-9, 200.0
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if 2 * VT * math.log(mid / IQ) + 2 * RE * (mid - IQ) < extra:
            lo = mid
        else:
            hi = mid
    return lo


def spread(i, rc=0.0):
    v = VBE
    ic = i - VBE / R2
    for _ in range(30):
        v = VBE + VT * math.log(max(ic, 1e-9) / (IVAS - VBE / R2))
        ic = i - v / R2 - ic / BETA
    return v * RATIO + ic / BETA * R1 - i * rc


ROUT = (spread(IVAS + 1e-6) - spread(IVAS - 1e-6)) / 2e-6


class Stage:
    """The output stage, its heatsink, and its bias sensor, one step at a time.

    Temperatures are rises above the air. The trimmer was set to IQ with everything healthy
    and warmed up. Faults can be passed to step() and changed while it runs:
      music    signal heat, W, both devices      rcs    case to sink of each device, C/W
      contact  1 for a sensor that follows the metal it is on, 0 for one hanging in the air
      trim     V added by moving the trimmer     power  False when switched off
    """

    def __init__(self, kind="shared", rcs=RCS, cold=False):
        p0 = RAIL * IQ
        self.kind, self.rcs, self.t = kind, rcs, 0.0
        self.sink0 = self.sink = 2 * p0 * RSA
        self.case = self.sink0 + p0 * rcs
        self.junc0 = self.junc = self.sink0 + p0 * (rcs + RJC)
        self.sense0 = self.sense = self.case if kind == "device" else self.sink0
        self.i = IQ
        if cold:
            self.sink = self.case = self.junc = self.sense = 0.0
            self.i = solve(self.error())

    def error(self, trim=0.0):
        """Volts by which the spread exceeds what the junctions want at IQ."""
        want = 2 * TC * (self.junc - self.junc0)             # two output junctions
        if self.kind not in ("cool drivers", "half"):
            want += 2 * TC * (self.sink - self.sink0)        # two drivers on the same heatsink
        give = {"fixed": 0.0, "half": 2 * TC}.get(self.kind, 4 * TC) * (self.sense - self.sense0)
        return want - give + trim

    def step(self, dt, music=0.0, rcs=None, contact=1.0, trim=0.0, power=True):
        rcs = self.rcs if rcs is None else rcs
        # The idle share shrinks when the signal carries the current: to 0.35 at PLOUD, ASSUMED.
        p = music / 2 + RAIL * self.i * (1 - 0.65 * min(1.0, music / PLOUD)) if power else 0.0
        self.junc = self.case + p * RJC
        target = contact * (self.case if self.kind == "device" else self.sink)
        self.case += dt * (p - (self.case - self.sink) / rcs) / CC
        self.sink += dt * (2 * (self.case - self.sink) / rcs - self.sink / RSA) / CS
        self.sense += dt * (target - self.sense) / (5.0 if self.kind == "device" else CSENSE)
        self.i = self.i + (solve(self.error(trim)) - self.i) * 0.5 if power else 0.0
        self.t += dt

    def loop(self, music=0.0, rcs=None, contact=1.0):
        """S: the share of one extra degree that comes back around the whole loop, once settled."""
        rcs = self.rcs if rcs is None else rcs
        sink, case = 2 * RSA, 2 * RSA + rcs                  # rises per watt in each device
        volts = 2 * TC * (case + RJC) + (0 if self.kind in ("cool drivers", "half") else 2 * TC * sink)
        volts -= {"fixed": 0.0, "half": 2 * TC}.get(self.kind, 4 * TC) * contact * (case if self.kind == "device" else sink)
        return RAIL * (1 - 0.65 * min(1.0, music / PLOUD)) * volts / (2 * (RE + VT / max(self.i, 1e-9)))


def run(kind, minutes=40, dt=0.05, loud=(10, 20), rcs=RCS):
    """Start settled at idle, play loud, go quiet. Returns (minute, mA, sink rise, junction-sink)."""
    s, out = Stage(kind, rcs), []
    for n in range(int(minutes * 60 / dt)):
        m = n * dt / 60
        s.step(dt, PLOUD if loud[0] <= m < loud[1] else 0.0)
        if s.i > 20:
            out.append((m, 20e3, s.sink, s.junc - s.sink))
            break
        if n % int(3 / dt) == 0:
            out.append((m, s.i * 1e3, s.sink, s.junc - s.sink))
    return out


KINDS = ("fixed", "shared", "cool drivers", "half", "device")


def at(o, m):
    return min(o, key=lambda r: abs(r[0] - m))


def numbers():
    r = lambda x, n=2: round(x, n)
    print("spread V", r(RATIO * VBE, 3), "ratio", r(RATIO, 2), "R1", r(R1, 0), "| slope ohm", r(ROUT, 1), "| mA per mV", r(1 / (2 * (RE + VT / IQ)), 2))
    print("tempco mV/C", r(-TC * RATIO * 1e3, 1))
    for d in (-0.2, -0.1, 0.1, 0.2):
        print(" VAS", d, "plain mA", r(solve(spread(IVAS * (1 + d)) - spread(IVAS)) * 1e3, 0), "with Rc", r(solve(spread(IVAS * (1 + d), ROUT) - spread(IVAS, ROUT)) * 1e3, 0))
    for e in (10, 25, 50, 100, 200, 620):
        print(" spread error mV", e, "-> mA", r(solve(e / 1e3) * 1e3, 0), "and", r(solve(-e / 1e3) * 1e3, 1))
    re = VT / IQ
    for name, rth in (("no tracking", RJC + RCS + 2 * RSA), ("tracked", RJC + RCS), ("tracked, poor mounting 3 C/W", RJC + 3), ("tracked, dry", RJC + 5)):
        s = TC * RAIL * rth / (RE + re)
        print(" loop S", name, r(s))
    for k in KINDS:
        o = run(k)
        print(k.ljust(13), "idle", r(o[1][1], 0), "| 1 min loud", r(at(o, 11)[1], 0), "| end loud", r(at(o, 19.9)[1], 0), "sink", r(at(o, 19.9)[2], 0), "j-s", r(at(o, 19.9)[3], 0),
              "| 1 min after", r(at(o, 21)[1], 0), "| 5 after", r(at(o, 25)[1], 0), "| 20 after", r(o[-1][1], 0), "last min", r(o[-1][0], 1))
    print("Onkyo: base arm uA", r(.62 / 4.7e3 * 1e6, 0), "upper arm V", r(3.4 - .62), "resistance with 3 diode drops of 0.5 V, k", r((3.4 - .62 - 1.5) / (.62 / 4.7), 1), "range 6.2-10.9",
          "| transistor share mV/C", r(-2 * (1 + 9.7 / 4.7), 1), "| trimmer to full, V", r((10.9 - 9.7) * .62 / 4.7, 2))
    print("Carver: lower arm for 3.4 V with upper 3.3k + 280", r(.62 * 3580 / (3.4 - .62), 0), "range 560-1060 | thermistor share at most V", r(.62 / 798 * 560), "| 0-560 gives", r(.62 * (1 + 3300 / 798)), r(.62 * (1 + 3860 / 798)))
    print("  Carver trimmer ends V", r(.62 * (1 + 3580 / 1060)), r(.62 * (1 + 3580 / 560)))
    print("Marantz: spreader V 1.2, mW", r(1.2 * 23, 0), "| diode mA with 1k", r(.6, 1), "| halving R742 adds mV", r(VT * math.log(2) * 1e3, 0), "to", r(2 * VT * math.log(2) * 1e3, 0))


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


def vas():
    x, y = lambda i: 60 + 500 * (i - 3) / 4, lambda m: 240 - 200 * m / 250
    b = [grid(60, 560, 40, 240, [x(i) for i in range(3, 8)], [y(m) for m in range(0, 251, 50)])]
    for rc, c in ((0, RED), (ROUT, BLUE)):
        b.append(path([(x(i / 50), y(solve(spread(i / 50e3, rc) - spread(IVAS, rc)) * 1e3)) for i in range(150, 351, 4)], c))
    b += [text(x(i), 258, f"{i} mA", "middle") for i in range(3, 8)] + [text(52, y(m) + 4, f"{m} mA" if m else "0", "end") for m in range(0, 251, 50)]
    b += [text(60, 24, "Output-stage idle current"), text(560, 278, "Current from the VAS", "end"), text(70, 60, "Plain multiplier", fill=RED), text(70, 78, f"With {ROUT:.0f} Ω in the collector", fill=BLUE)]
    frame(600, 288, "Idle current against VAS current: rises steeply with a plain multiplier, nearly flat with a collector resistor", b)


def heat():
    x, y = lambda m: 60 + 500 * m / 40, lambda i: 240 - 200 * i / 300
    b = [f'<path d="M{x(10):.0f} 40H{x(20):.0f}V240H{x(10):.0f}Z" fill="currentColor" opacity="0.08" stroke="none"/>', grid(60, 560, 40, 240, [x(m) for m in range(0, 41, 10)], [y(i) for i in range(0, 301, 50)])]
    for k, c in (("shared", BLUE), ("cool drivers", RED), ("half", GREEN)):
        b.append(path([(x(m), y(min(i, 300))) for m, i, *_ in run(k)], c, ' stroke-dasharray="6 4"' if k == "half" else ""))
    b += [text(x(m), 258, f"{m} min", "middle") for m in range(0, 41, 10)] + [text(52, y(i) + 4, f"{i} mA" if i else "0", "end") for i in range(0, 301, 50)]
    b += [text(60, 24, "Idle current"), text(x(15), 228, "Loud", "middle"), text(60, 282, "Drivers on the heatsink", fill=BLUE), text(250, 282, "Drivers kept cool", fill=RED), text(410, 282, "Cool, corrected sensor", fill=GREEN)]
    frame(600, 292, "Idle current through ten loud minutes: rises with all sensors, and falls well below its setting afterward when the drivers stay cool", b)


if __name__ == "__main__":
    {"--vas": vas, "--heat": heat}.get((sys.argv + [""])[1], numbers)()
