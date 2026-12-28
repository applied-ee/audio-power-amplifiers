#!/usr/bin/env python3
"""Static model of complementary output stages, used by "Output Stage".

Standard library only. No feedback, driven by a perfect voltage source, 25 C
throughout, and both halves identical unless stated. Bipolar outputs follow a
2SC3857 (gain and VBE read by eye from its curves), drivers have 100 ohm to the
output base. MOSFETs are fitted to the 2SK1058 (lateral) and to a square law
through the IRFP240's transconductance (vertical). Nothing here knows about
speed or heat. Not a measurement, not a SPICE run.

    python3 output_model.py          print the chapter's numbers
    python3 output_model.py --wings  gain against output voltage, bipolar stages
    python3 output_model.py --fets   the same, with MOSFETs on a wider scale
"""
import bisect
import math
import sys

VT, PEAK, RD = 0.02585, 40.0, 100.0
HFE = [(0.001, 45), (0.02, 58), (0.1, 72), (0.5, 89), (1, 95), (2, 99), (3, 96), (5, 86), (10, 57), (15, 38), (30, 18)]
GRID = [10 ** (-6 + 7.5 * k / 3000) for k in range(3001)]      # amps, 1 uA to 31 A


def hfe(i):
    if i <= HFE[0][0]:
        return HFE[0][1]
    for (x0, y0), (x1, y1) in zip(HFE, HFE[1:]):
        if i <= x1:
            return y0 * (y1 / y0) ** (math.log(i / x0) / math.log(x1 / x0))
    return HFE[-1][1]


def vbe(i):
    return 0.62 + VT * math.log(i / 0.1) + 0.037 * i


def driver_vbe(i):
    return 0.60 + VT * math.log(i / 0.005) + 0.3 * i


def ef(i, re, n=1):
    """Input-to-output voltage of one half carrying i amps: driver, output device, resistor."""
    one = i / n
    d = i / hfe(one) + max(vbe(one), 0.0) / RD + 1e-9
    return driver_vbe(d) + vbe(one) + re * one


def cfp(i, re, n=1):
    one = i / n
    d = i / hfe(one) + max(vbe(one), 0.0) / RD * min(1, i / 1e-4) + 1e-9
    return driver_vbe(d) + re * one


def lateral(i, re, n=1):
    one = i / n
    return 0.2 + 1.09 * math.sqrt(one) + 0.71 * one + re * one


def vertical(i, re, n=1):
    one = i / n
    return 4.0 + math.sqrt(one / 2.75) + VT * math.log(1 + one / 1e-3) * 0.3 + re * one


class Half:
    def __init__(self, kind, re, n=1):
        self.v = [kind(i, re, n) for i in GRID]
        for k in range(1, len(self.v)):
            self.v[k] = max(self.v[k], self.v[k - 1] + 1e-12)

    def current(self, v):
        k = bisect.bisect_left(self.v, v)
        if k == 0:
            return 0.0
        if k >= len(GRID):
            return GRID[-1]
        a, b = self.v[k - 1], self.v[k]
        return GRID[k - 1] * (GRID[k] / GRID[k - 1]) ** ((v - a) / (b - a))

    def at(self, i):
        k = min(max(bisect.bisect_left(GRID, i), 1), len(GRID) - 1)
        f = math.log(i / GRID[k - 1]) / math.log(GRID[k] / GRID[k - 1])
        return self.v[k - 1] + f * (self.v[k] - self.v[k - 1])


def transfer(up, lo, iq, ohms):
    """Pairs of input and output volts. The bias holds each half at iq with no signal."""
    bu, bl = up.at(iq), lo.at(iq)
    out = []
    for k in range(-1400, 1401):
        d = math.copysign(8.0 * (abs(k) / 1400) ** 2.2, k)
        i = up.current(bu + d) - lo.current(bl - d)
        vo = i * ohms
        out.append((vo + d, vo))
    return out


def thd(up, lo, iq, ohms, peak=PEAK, n=512):
    t = transfer(up, lo, iq, ohms)
    xs, ys = [a for a, _ in t], [b for _, b in t]

    def f(x):
        k = min(max(bisect.bisect_left(xs, x), 1), len(xs) - 1)
        return ys[k - 1] + (ys[k] - ys[k - 1]) * (x - xs[k - 1]) / (xs[k] - xs[k - 1])
    a = peak
    for _ in range(12):
        a *= peak / f(a)
    w = [f(a * math.sin(2 * math.pi * (k + 0.5) / n)) for k in range(n)]
    h = []
    for m in range(1, 40):
        c = 2 / n * sum(v * math.cos(2 * math.pi * m * (k + 0.5) / n) for k, v in enumerate(w))
        s = 2 / n * sum(v * math.sin(2 * math.pi * m * (k + 0.5) / n) for k, v in enumerate(w))
        h.append(math.hypot(c, s))
    return 100 * math.sqrt(sum(v * v for v in h[1:])) / h[0], peak / a, [100 * v / h[0] for v in h[1:7]]


def wings(up, lo, iq, ohms, vmax=40):
    t = [p for p in transfer(up, lo, iq, ohms) if abs(p[1]) <= vmax * 1.05]
    pts, last = [], None
    for a, b in zip(t, t[1:]):
        if b[1] - a[1] > 1e-6:
            g = (b[1] - a[1]) / (b[0] - a[0])
            v = (a[1] + b[1]) / 2
            if last is None or abs(v - last) > 0.12:
                pts.append((v, g))
                last = v
    return pts


def best(up, lo, ohms=8.0, lo_iq=0.002, hi_iq=0.4):
    """Quiescent current that gives the flattest gain within 15 V of zero (Self's criterion)."""
    def ripple(q):
        g = [x for v, x in wings(up, lo, q, ohms, 15)]
        return max(g) - min(g)
    c = [lo_iq * (hi_iq / lo_iq) ** (k / 40) for k in range(41)]
    return min(c, key=ripple)


def numbers():
    r = lambda x, n=3: round(x, n)
    for name, k, re in (("EF", ef, .22), ("CFP", cfp, .22), ("lateral", lateral, 0.0), ("vertical", vertical, .22)):
        h = Half(k, re)
        q = best(h, h, hi_iq=0.4 if k in (ef, cfp) else 0.5)
        print(name, "best Iq mA", r(q * 1e3, 0), "Vq mV", r(2 * q * re * 1e3, 0), "bias V", r(2 * h.at(q), 2), "| volts lost at 5 A", r(h.at(5), 2))
        for iq in sorted({q, 0.025, 0.1}):
            print("   Iq", r(iq * 1e3, 0), {f"{o} ohm {p} V": [r(x, 3) for x in thd(h, h, iq, o, p)[:2]] for o, p in ((8, 40), (4, 40), (8, 4), (8, 1.26))})
    for name, k in (("EF", ef), ("CFP", cfp)):
        for n in (1, 2, 3):
            h = Half(k, .22, n)
            q = best(h, h, hi_iq=0.4)
            print(name, "pairs", n, "Iq total", r(q * 1e3, 0), "8", r(thd(h, h, q, 8)[0]), "4", r(thd(h, h, q, 4)[0]), "2", r(thd(h, h, q, 2)[0]))
        for re in (0.1, 0.22, 0.47):
            h = Half(k, re)
            q = best(h, h, hi_iq=0.5)
            print(name, "RE", re, "best mA", r(q * 1e3, 0), "Vq mV", r(2 * q * re * 1e3, 0), "8 ohm", r(thd(h, h, q, 8)[0]), "half bias", r(thd(h, h, q / 2, 8)[0]), "double", r(thd(h, h, q * 2, 8)[0]), "x4", r(thd(h, h, q * 4, 8)[0]))
    e, c = Half(ef, .22), Half(cfp, .22)
    q = best(e, c, hi_iq=0.4)
    print("quasi best", r(q * 1e3, 0), [r(x) for x in thd(e, c, q, 8)[2]], r(thd(e, c, q, 8)[0]), "1 W", r(thd(e, c, q, 8, 4)[0]))
    h = Half(cfp, .2)
    print("Marantz CFP 0.2 ohm at 25 mA: at 75 W", r(thd(h, h, .025, 8, 34.6)[0]), "best", r(best(h, h, hi_iq=.4) * 1e3, 0))
    for p, i in ((1, 1), (2, 1), (3, 1), (4, 1)):
        print("pairs", p, "heat per device W, worst 8 ohm sine, 45 V rails", r(2 * 45 ** 2 / math.pi ** 2 / 8 / 2 / p, 1), "4 ohm", r(2 * 45 ** 2 / math.pi ** 2 / 4 / 2 / p, 1))


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2"{extra}/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, y0, y1, xs, ys):
    d = "".join(f"M{x:.0f} {y0}V{y1}" for x in xs) + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys)
    return f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>'


def plot(curves, lo, hi, step, label, legend):
    x, y = lambda v: 310 + 6.25 * v, lambda g: 240 - 200 * (g - lo) / (hi - lo)
    ticks = [lo + step * k for k in range(int(round((hi - lo) / step)) + 1)]
    b = [grid(60, 560, 40, 240, [x(v) for v in range(-40, 41, 20)], [y(g) for g in ticks])]
    for h, iq, ohms, c, e in curves:
        b.append(path([(x(v), y(g)) for v, g in wings(h, h, iq, ohms, 38) if lo <= g <= hi], c, e))
    b += [text(x(v), 258, f"{v} V".replace("-", "−"), "middle") for v in range(-40, 41, 20)] + [text(52, y(g) + 4, f"{g:.2f}", "end") for g in ticks]
    b += [text(60, 24, "Gain of the output stage, without feedback"), text(560, 278, "Output voltage", "end")] + legend
    frame(600, 312, label, b)


def wingplot():
    e, c = Half(ef, .22), Half(cfp, .22)
    qe, qc = best(e, e, hi_iq=.4), best(c, c, hi_iq=.4)
    d = ' stroke-dasharray="6 4"'
    plot([(e, qe, 8, RED, ""), (e, qe, 4, RED, d), (c, qc, 8, BLUE, ""), (c, qc, 4, BLUE, d)], 0.90, 1.00, 0.02,
         "Gain against output voltage for an emitter follower and a compound pair at 8 and 4 ohms",
         [text(60, 300, "Emitter follower", fill=RED), text(180, 300, "Compound pair", fill=BLUE), text(300, 300, "Solid: 8 Ω. Dashed: 4 Ω")])


def fetplot():
    e, l, v = Half(ef, .22), Half(lateral, 0.0), Half(vertical, .22)
    plot([(e, best(e, e, hi_iq=.4), 8, RED, ""), (l, .1, 8, GREEN, ""), (v, .1, 8, "currentColor", "")], 0.75, 1.0, 0.05,
         "Gain against output voltage at 8 ohms for a bipolar follower, a lateral MOSFET and a vertical MOSFET",
         [text(60, 300, "Bipolar follower", fill=RED), text(180, 300, "Lateral MOSFET, 100 mA", fill=GREEN), text(350, 300, "Vertical MOSFET, 100 mA")])


if __name__ == "__main__":
    {"--wings": wingplot, "--fets": fetplot}.get((sys.argv + [""])[1], numbers)()
