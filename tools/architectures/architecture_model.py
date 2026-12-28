#!/usr/bin/env python3
"""Output-stage comparison, used by the chapters in "Amplifier Architectures".

Standard library only. Every class is worked at the book's running example:
100 W into 8 ohms (40 V peak) from +/-45 V rails, resistive load. Devices are
idealized as stated beside each function. Carver figures are calculated from
component values on its schematic. Nothing here is a measurement or a SPICE run.

    python3 architecture_model.py                  print the chapters' numbers
    python3 architecture_model.py --currents-a     device currents, Class A
    python3 architecture_model.py --currents-b     device currents, Class B
    python3 architecture_model.py --currents-ab    device currents, Class AB
    python3 architecture_model.py --gain           gain through the crossover region
    python3 architecture_model.py --pwm            pulse-width modulation
    python3 architecture_model.py --filter         Class D filter into several loads
    python3 architecture_model.py --rails          wasted voltage, Class B, G, and H
    python3 architecture_model.py --compare        print the comparison chapter's numbers
    python3 architecture_model.py --compare-heat   heat of every class on one graph
    python3 architecture_model.py --heat-a | --heat-b | --heat-ab | --heat-d | --heat-g
"""
import math
import sys
from bisect import bisect_left

RL, RAIL, VPK = 8.0, 45.0, 40.0
VT = 0.02585                              # kT/q at 27 C
IS = 0.1 * math.exp(-0.6 / VT)            # assumed: 0.6 V at 100 mA
RE = 0.22                                 # emitter resistor
N = 2048
SIN = [math.sin(2 * math.pi * n / N) for n in range(N)]
COS = [math.cos(2 * math.pi * n / N) for n in range(N)]


# --- Complementary emitter follower: exponential devices, infinite beta,
#     perfect drive, constant temperature ---------------------------------

def device(w, re=RE):
    """Current of one device with w volts across its junction plus re."""
    lo, hi = -80.0, 3.0                   # natural log of the current
    for _ in range(60):
        mid = (lo + hi) / 2
        if VT * (mid - math.log(IS)) + re * math.exp(mid) > w:
            hi = mid
        else:
            lo = mid
    return math.exp(lo)


def half_bias(iq, re=RE):
    return VT * math.log(iq / IS) + re * iq if iq else 0.0


class Follower:
    def __init__(self, iq, points=1500, re=RE, load=RL, top=2.6):
        hb = half_bias(iq, re)
        self.vin, self.u, self.i_n, self.i_p = [], [], [], []
        for k in range(-points, points + 1):
            u = top * k / points
            a, b = device(hb + u, re), device(hb - u, re)
            self.vin.append((a - b) * load + u)
            self.u.append(u)
            self.i_n.append(a)
            self.i_p.append(b)

    def at(self, v, table):
        k = min(max(bisect_left(self.vin, v), 1), len(self.vin) - 1)
        f = (v - self.vin[k - 1]) / (self.vin[k] - self.vin[k - 1])
        return table[k - 1] + f * (table[k] - table[k - 1])

    def out(self, v):
        return v - self.at(v, self.u)

    def drawn(self, v):
        """Total device current when the delivered output is v."""
        x = v
        for _ in range(8):                # drive needed to deliver v
            x = v + self.at(x, self.u)
        return self.at(x, self.i_n) + self.at(x, self.i_p)

    def heat(self, peak):
        """Heat for a delivered sine wave of the given peak."""
        return sum(RAIL * self.drawn(peak * s) - (peak * s) ** 2 / RL for s in SIN) / N


def thd(curve, peak, top=40):
    y = [curve(peak * s) for s in SIN]
    amp = []
    for h in range(1, top + 1):
        a = sum(v * SIN[h * n % N] for n, v in enumerate(y)) * 2 / N
        b = sum(v * COS[h * n % N] for n, v in enumerate(y)) * 2 / N
        amp.append(math.hypot(a, b))
    return 100 * math.sqrt(sum(v * v for v in amp[1:])) / amp[0] if amp[0] > 1e-9 else float("nan")


# --- Heat, both output devices, one channel ------------------------------

def peak(watts):
    return math.sqrt(2 * watts * RL)


def heat_a_single(w):                     # current source load, 5 A standing
    return 2 * RAIL * VPK / RL - w


def heat_a_pushpull(w):                   # 2.5 A standing
    return RAIL * VPK / RL - w


def heat_rails(w, rail_for):              # ideal Class B on whatever rail applies
    p = peak(w)
    return sum((rail_for(abs(p * s)) - abs(p * s)) * abs(p * s) / RL for s in SIN) / N


def fixed(v):
    return RAIL


def two_level(low, high, headroom=0.0):
    return lambda v: low if v < low - headroom else high


def tracking(headroom, floor):
    return lambda v: max(floor, v + headroom)


def musical(n=4096):
    """A repeating 0.1 s stand-in for music: 22 tones, 40 Hz to 2 kHz, with a peak of 1. Not a recording."""
    tones = [(round(4 * 1.205 ** j), 1.205 ** (-0.3 * j), 2 * math.pi * (0.618034 * j * j % 1)) for j in range(22)]
    y = [sum(a * math.sin(2 * math.pi * k * t / n + q) for k, a, q in tones) for t in range(n)]
    top = max(map(abs, y))
    return [v / top for v in y]


def supply(wave, period, kind, low=22.5, high=45.0, margin=2.5, delay=0.0, fault="none"):
    """One repeating wave, volts, through an ideal Class B stage on a rail that moves.

    kind: one (the high rail alone), two (switched `margin` below the low rail), or tracking
    (`margin` above the output, never below `low` nor above `high`). The rail answers `delay`
    seconds late, both rising and falling, and the output cannot pass it. fault: none, missing
    (the high rail never arrives), or stuck (it never leaves). Each half has its own rail. Crossings are
    placed between samples. Returns rows of (output, upper rail, lower rail as a positive number).
    """
    n, dt = len(wave), period / len(wave)

    def rail(v):
        if fault == "missing":
            return [low] * n
        if kind == "one" or fault == "stuck":
            return [high] * n
        back = delay / dt
        whole, part = int(math.floor(back)), back - math.floor(back)
        seen = [v[(k - whole) % n] * (1 - part) + v[(k - whole - 1) % n] * part for k in range(n)]
        if kind == "two":
            return [low if s < low - margin else high for s in seen]
        return [min(high, max(low, s + margin)) for s in seen]

    up, down = rail(wave), rail([-v for v in wave])
    return [(min(v, a) if v > 0 else max(v, -b), a, b) for v, a, b in zip(wave, up, down)]


def supply_summary(rows, wave, load=RL):
    """Power out, W; heat, W; and what is not a copy of the wave, compared with the copy."""
    n = len(rows)
    out = sum(v * v for v, _, _ in rows) / load / n
    heat = sum(((a if v > 0 else b) - abs(v)) * abs(v) / load for v, a, b in rows) / n
    xx, xy = sum(w * w for w in wave), sum(w * r[0] for w, r in zip(wave, rows))
    gain = xy / xx
    left = sum((r[0] - gain * w) ** 2 for w, r in zip(wave, rows))
    return out, heat, math.sqrt(left / xx) / gain


RDS, FSW, TSW, FIXED_D, LW = 0.05, 400e3, 20e-9, 2.0, 0.03


def heat_d(w):
    """On-resistance, winding resistance, switching overlap, and a fixed 2 W."""
    p = peak(w)
    i_rms, i_avg = p / RL / math.sqrt(2), 2 * p / RL / math.pi
    return i_rms ** 2 * (RDS + LW) + 0.5 * 2 * RAIL * i_avg * 2 * TSW * FSW + FIXED_D


def music(heat_at, rms):
    """Average of heat over a Gaussian signal, limited at 40 V."""
    total = weight = 0.0
    for k in range(-400, 401):
        x = k / 100
        g = math.exp(-x * x / 2)
        total += g * heat_at(min(VPK, abs(x * rms)))
        weight += g
    return total / weight


# --- Class D -------------------------------------------------------------

FC = 40e3
Z0 = RL * math.sqrt(2)                    # Butterworth into 8 ohms
L = Z0 / (2 * math.pi * FC)
C = 1 / (2 * math.pi * FC * Z0)
DEAD = 20e-9


def lc(f, load):
    s = 2j * math.pi * f
    y = s * C + (1 / load if load else 0)
    return abs(1 / (1 + (s * L + LW) * y))      # includes the winding resistance


def ripple(v):
    d = (1 + v / RAIL) / 2
    return 2 * RAIL * d * (1 - d) / (FSW * L)


def dead_time(v):
    """Average output error is one dead-time slice once current stops reversing."""
    if abs(v) / RL <= ripple(v) / 2:
        return v
    return v - math.copysign(2 * RAIL * DEAD * FSW, v)


def tables():
    r = lambda x, n=2: round(x, n)
    print("Class A: idle heat single, push-pull", heat_a_single(0), heat_a_pushpull(0), "eff at 100 W", r(100 / 450), r(100 / 225))
    print("\nHeat W: power, A single, A push-pull, B, AB(118 mA), D, G 22.5/45, H +5 V")
    f = Follower(VT / RE)
    for w in (0, 0.1, 1, 5, 10, 25, 50, 75, 100):
        print(w, heat_a_single(w), heat_a_pushpull(w), r(heat_rails(w, fixed)), r(f.heat(peak(w))), r(heat_d(w)),
              r(heat_rails(w, two_level(22.5, 45, 2.5))), r(heat_rails(w, tracking(5, 10))))
    print("Class B worst: W out", r((2 * RAIL / math.pi) ** 2 / 2 / RL), "heat", r(2 * RAIL ** 2 / math.pi ** 2 / RL),
          "efficiency at 100 W", r(100 * math.pi / 4 * VPK / RAIL, 1))
    print("G worst:", max((heat_rails(w, two_level(22.5, 45, 2.5)), w) for w in range(1, 101)))
    print("H worst:", max((heat_rails(w, tracking(5, 10)), w) for w in range(1, 101)))
    print("\nMusic-like Gaussian, 10 V RMS and 3.16 V RMS: heat")
    for rms in (10, 3.16):
        cls = lambda rail: music(lambda v: (rail(v) - v) * v / RL, rms)
        print(rms, "out", r(music(lambda v: v * v / RL, rms)), "A-pp", r(music(lambda v: 225 - v * v / RL, rms)), "B", r(cls(fixed)),
              "G", r(cls(two_level(22.5, 45, 2.5))), "H", r(cls(tracking(5, 10))),
              "D", r(music(lambda v: (v / RL) ** 2 * (RDS + LW) + 2 * RAIL * v / RL * TSW * FSW + FIXED_D, rms)),
              "time above 20 V %", r(100 * math.erfc(20 / rms / math.sqrt(2)), 2))
    print("\nTHD % open loop, RE 0.22: demanded W 0.01 0.1 1 10 100")
    for iq in (0, 0.001, 0.01, 0.025, 0.05, VT / RE, 0.25, 0.5, 1.0):
        g = Follower(iq)
        print(r(iq * 1000, 1), "mA, across one RE", r(iq * RE * 1000, 1), "mV:", [r(thd(g.out, peak(w)), 3) for w in (.01, .1, 1, 10, 100)],
              "idle W", r(2 * RAIL * iq, 1), "A region to W", r((2 * iq) ** 2 * RL / 2, 3))
    print("\nBias current after warming 0/10/20/30 K at fixed bias voltage (2 mV/K), then with none across RE")
    for re in (RE, 0.001):
        base = VT * math.log(0.1 / IS) + re * 0.1
        print(re, [r(1000 * device(base + 0.002 * t, re)) for t in (0, 10, 20, 30)])
    s = 0.002 * RAIL / (RE + VT / (VT / RE))
    print("thermal loop gain per K/W at 118 mA", r(s, 3), "limit K/W", r(1 / s, 2), "without RE", r(0.22 / 0.09, 2))
    print("\nClass D: L uH", r(L * 1e6, 1), "C nF", r(C * 1e9), "duty at +40 V %", r(100 * (1 + VPK / RAIL) / 2, 1))
    print("filter dB at 20 kHz for 4, 8, 16, open", [r(20 * math.log10(lc(20e3, z)), 2) for z in (4, 8, 16, None)],
          "16 ohm peak:", r(max(20 * math.log10(lc(k * 100, 16)) for k in range(1, 800)), 2))
    print("400 kHz dB", r(20 * math.log10(lc(FSW, 8)), 1), "residue mV RMS at idle", r(1000 * 4 / math.pi * RAIL / math.sqrt(2) * lc(FSW, 8)))
    print("ripple A p-p at idle", r(ripple(0)), "current no longer reverses above W", r((ripple(4.8) / 2) ** 2 * RL / 2))
    print("dead-time slice V", r(2 * RAIL * DEAD * FSW, 3), "THD at .1 1 3 10 50 100 W", [r(thd(dead_time, peak(w))) for w in (.1, 1, 3, 10, 50, 100)])
    print("losses at 100 W: Rds, winding, overlap, fixed", 12.5 * RDS, 12.5 * LW, r(2 * RAIL * 2 * 5 / math.pi * TSW * FSW), FIXED_D)
    print("\nCarver: sine at 8 ohms, heat on 74 V only, and on 40/74 switched at 36.5 V")
    for w in (1, 10, 50, 80, 100, 150, 200):
        print(w, r(peak(w), 1), r(heat_rails(w, lambda v: 74), 1), r(heat_rails(w, lambda v: 40 if v < 36.5 else 74), 1))
    print("\nLate rails: sine at full output, delay us, distortion %")
    for name, pk, kw in (("two 22.5/45", 40, {}), ("Carver 40/74", 56.6, dict(low=40, high=74, margin=3.5)), ("tracking +5, floor 10", 40, dict(low=10, margin=5))):
        for f in (1e3, 20e3):
            wave = [pk * s for s in SIN]
            print(" ", name, f"{f/1e3:.0f} kHz", [(d, r(100 * supply_summary(supply(wave, 1 / f, "tracking" if "track" in name else "two", delay=d * 1e-6, **kw), wave)[2], 3)) for d in (0, 0.5, 1, 2, 5)])
    m = musical()
    print("music stand-in: average below peak, dB", r(-20 * math.log10(math.sqrt(sum(v * v for v in m) / len(m))), 1), "| 40 V peak, heat one/two/tracking:",
          [r(supply_summary(supply([40 * v for v in m], 0.1, k, **kw), [40 * v for v in m])[1], 1) for k, kw in (("one", {}), ("two", {}), ("tracking", dict(low=10, margin=5)))])
    k = 1.8 / 11.8
    rs = 10e3 + 10e3 * 1.8e3 / 11.8e3
    pos, neg = 40 * 8.2 / 64.2, 40 * 9.1 / 65.1
    share = 480e3 / (480e3 + rs)          # + side feedback: 470k + 10k pull-up
    print("reference + / -", r(pos), r(neg), "simple threshold", r(pos / k, 1), r(neg / k, 1))
    share_p = 470e3 / (470e3 + rs)
    print("turn-on + (output idles at -11.8 V)", r((pos + 11.8 * (1 - share_p)) / share_p / k, 1),
          " - (output idles at 0 V)", r(neg / share_p / k, 1), "sine W for 36.5 V", r(36.5 ** 2 / 16, 1))


# --- Side by side: every biased linear stage gets the same 118 mA ---------

def compare_set():
    """Heat at one instant as a function of output voltage, for each class."""
    f = Follower(VT / RE)
    def biased(rail):
        return lambda v: rail(v) * f.drawn(v) - v * v / RL
    return [
        ("Class A, single-ended", lambda v: 450 - v * v / RL),
        ("Class A, push-pull", lambda v: 225 - v * v / RL),
        ("Class AB", biased(fixed)),
        ("Class G", biased(two_level(22.5, 45, 2.5))),
        ("Class H", biased(tracking(5, 10))),
        ("Class D", lambda v: (v / RL) ** 2 * (RDS + LW) + 2 * RAIL * v / RL * TSW * FSW + FIXED_D),
    ]


def sine_mean(at, w):
    return sum(at(abs(peak(w) * s)) for s in SIN) / N


def compare():
    r = lambda x, n=1: round(x, n)
    print("class: idle, 1 W, 10 W, 100 W, worst (at W), music 1.25 W, music 12.5 W, efficiency % at 1/12.5 music/100 W, heatsink C/W for 40 C")
    for name, at in compare_set():
        worst = max((sine_mean(at, w), w) for w in [0] + list(range(1, 101)))
        m1, m2, full = music(at, 3.16), music(at, 10), sine_mean(at, 100)
        print(f"{name:22s}", r(at(0)), r(sine_mean(at, 1)), r(sine_mean(at, 10)), r(full), (r(worst[0]), worst[1]), r(m1), r(m2),
              "eff", r(100 / (1 + sine_mean(at, 1))), r(1249 / (12.49 + m2)), r(1e4 / (100 + full)), "Rth", r(40 / worst[0], 2),
              "kWh/yr stereo, 3 h/day at 1.25 W", r(2 * (m1 + 1.25) * 3 * 365 / 1000))
    print("open-loop THD %, push-pull Class A (2.5 A) at .01 .1 1 10 100 W", [r(thd(Follower(2.5).out, peak(w)), 4) for w in (.01, .1, 1, 10, 100)])
    print("open-loop THD %, Class AB (118 mA)", [r(thd(Follower(VT / RE).out, peak(w)), 4) for w in (.01, .1, 1, 10, 100)])


# --- Figures -------------------------------------------------------------

BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def text(x, y, s, a="start", fill="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none"{extra}>{s}</text>'


def line(pts, color, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2.2"{extra}/>'


def current_panel(y0, title, fn, scale=20, note=""):
    """Upper and lower device current over one cycle; lower drawn downward."""
    xs = [60 + 500 * k / 200 for k in range(201)]
    up = [fn(math.sin(2 * math.pi * k / 200))[0] for k in range(201)]
    dn = [fn(math.sin(2 * math.pi * k / 200))[1] for k in range(201)]
    b = [text(60, y0 - 112, title, extra=' font-weight="bold"')]
    b.append(f'<path d="M60 {y0}H560M60 {y0-5*scale}H560M60 {y0+5*scale}H560" stroke-width="0.8" opacity="0.35"/>')
    b.append(line([(x, y0 - scale * i) for x, i in zip(xs, up)], BLUE))
    b.append(line([(x, y0 + scale * i) for x, i in zip(xs, dn)], RED))
    b += [text(52, y0 - 5 * scale + 4, "5 A", "end"), text(52, y0 + 4, "0", "end"), text(52, y0 + 5 * scale + 4, "5 A", "end")]
    if note:
        b.append(text(560, y0 - 112, note, "end", GREY))
    return b


def currents(kind):
    if kind == "a":
        b = current_panel(135, "Single-ended", lambda s: (5 + 5 * s, 5), 10, "5 A standing current")
        b += current_panel(325, "Push-pull", lambda s: (2.5 + 2.5 * s, 2.5 - 2.5 * s), 16, "2.5 A standing current")
        b += [text(60, 425, "Upper device", fill=BLUE), text(150, 425, "Lower device (drawn downward)", fill=RED), text(560, 425, "One cycle", "end")]
        frame(600, 440, "Class A device currents over one cycle: neither the single-ended nor the push-pull devices ever reach zero before the peak", b)
    elif kind == "b":
        b = current_panel(135, "Class B, 100 W into 8 Ω", lambda s: (max(0, 5 * s), max(0, -5 * s)), 20, "No standing current")
        b += [text(60, 260, "Upper device", fill=BLUE), text(150, 260, "Lower device (drawn downward)", fill=RED), text(560, 260, "One cycle", "end")]
        frame(600, 275, "Class B device currents over one cycle: each device carries one half and is off for the other", b)
    else:
        f = Follower(VT / RE)
        g = lambda pk: (lambda s: (f.at(pk * s, f.i_n), f.at(pk * s, f.i_p)))
        b = current_panel(135, "Large signal: 100 W into 8 Ω", g(41.1), 20, "118 mA standing current")
        p = g(0.4)
        small = current_panel(395, "Small signal: 10 mW into 8 Ω", lambda s: tuple(25 * i for i in p(s)), 20)
        small = [t.replace("5 A</text>", "0.2 A</text>") for t in small]
        b += small + [text(60, 520, "Upper device", fill=BLUE), text(150, 520, "Lower device (drawn downward)", fill=RED), text(560, 520, "One cycle", "end")]
        frame(600, 535, "Class AB device currents: at 100 watts each device handles one half, but at 10 milliwatts both conduct throughout", b)


def gain():
    x = lambda i: 310 + 80 * i
    y = lambda g: 40 + (0.985 - g) * 220 / 0.05
    b = ['<path d="' + "".join(f"M{x(i)} 40V260" for i in range(-3, 4)) + "".join(f"M70 {y(g):.0f}H550" for g in (.985, .975, .965, .955, .945, .935)) + '" stroke-width="0.6" opacity="0.3"/>']
    for iq, c, name in ((0.01, RED, "10 mA: too little"), (VT / RE, BLUE, "118 mA"), (0.5, GREEN, "500 mA: too much")):
        hb, pts = half_bias(iq), []
        for k in range(-600, 601):
            u = k / 600 * 0.95
            a, d = device(hb + u), device(hb - u)
            i = a - d
            if abs(i) <= 3:
                g = 1 / (RE + VT / a) + 1 / (RE + VT / d)
                if not pts or abs(x(i) - pts[-1][0]) > 1.5 or abs(y(RL / (RL + 1 / g)) - pts[-1][1]) > 1.5:
                    pts.append((x(i), min(260, y(RL / (RL + 1 / g)))))
        b.append(line(pts, c))
    b += [text(x(i), 278, f"{i}".replace("-", "−")) .replace('"start"', '"middle"') for i in range(-3, 4)]
    b += [text(62, y(g) + 4, f"{g:.3f}", "end") for g in (.985, .975, .965, .955, .945, .935)]
    b += [text(70, 26, "Gain of the output stage"), text(310, 300, "Output current, A", "middle")]
    b += [text(70, 325, "10 mA: too little", fill=RED), text(250, 325, "118 mA: best balance", fill=BLUE), text(550, 325, "500 mA: too much", "end", GREEN)]
    frame(600, 340, "Output stage gain against output current: a dip near zero with too little bias, nearly flat at 118 milliamps, a raised plateau with too much", b)


def pwm():
    b, x = [], lambda t: 40 + 540 * t
    n = 18
    aud = lambda t: 0.85 * math.sin(2 * math.pi * t)
    tri = lambda t: 1 - 4 * abs((t * n) % 1 - 0.5)
    b.append(text(40, 20, "Audio and triangle, at the comparator", extra=' font-weight="bold"'))
    b.append('<path d="M' + "L".join(f"{x(k/(2*n)):.1f} {80-45*(-1 if k%2==0 else 1)}" for k in range(2 * n + 1)) + f'" stroke="{GREY}" stroke-width="1.2"/>')
    b.append(line([(x(k / 120), 80 - 45 * aud(k / 120)) for k in range(121)], BLUE))
    pts, state, steps = [], None, 18000
    for k in range(steps + 1):
        s = aud(k / steps) > tri(k / steps)
        if s != state:
            if state is not None:
                pts.append((x(k / steps), 205 - 40 * (1 if state else -1)))
            pts.append((x(k / steps), 205 - 40 * (1 if s else -1)))
            state = s
    pts.append((x(1), 205 - 40 * (1 if state else -1)))
    b.append(text(40, 150, "Switching node: only ever at one rail or the other", extra=' font-weight="bold"'))
    b.append(line(pts, "currentColor").replace("2.2", "1.4"))
    b += [text(34, 169, "+45", "end"), text(34, 249, "−45", "end")]
    b.append(text(40, 280, "After the filter", extra=' font-weight="bold"'))
    b.append('<path d="M40 330H580" stroke-width="0.8" opacity="0.35"/>')
    b.append(line([(x(k / 120), 330 - 40 * aud(k / 120)) for k in range(121)], BLUE))
    frame(600, 380, "Audio compared with a triangle wave gives pulses whose width follows the audio, and a filter recovers it", b)


def log_x(f, lo, hi):
    return 70 + 490 * math.log(f / lo) / math.log(hi / lo)


def filt():
    y = lambda d: 40 + (15 - d) * 4
    fs = [1e3 * 10 ** (k / 100 * math.log10(500)) for k in range(101)]
    b = ['<path d="' + "".join(f"M{log_x(f,1e3,5e5):.0f} 40V280" for f in (1e3, 1e4, 1e5)) + "".join(f"M70 {y(d)}H560" for d in (15, 0, -15, -30, -45)) + '" stroke-width="0.6" opacity="0.3"/>']
    b.append(f'<path d="M{log_x(2e4,1e3,5e5):.0f} 40V280M{log_x(4e5,1e3,5e5):.0f} 40V280" stroke-dasharray="3 4" stroke-width="1" opacity="0.7"/>')
    for z, c in ((4, GREEN), (8, BLUE), (None, RED)):
        fine = sorted(fs + [30e3 + 500 * k for k in range(41)]) if z is None else fs
        b.append(line([(log_x(f, 1e3, 5e5), max(40, y(20 * math.log10(max(lc(f, z), 1e-6))))) for f in fine], c))
    b += [text(62, y(d) + 4, f"{d} dB".replace("-", "−"), "end") for d in (15, 0, -15, -30, -45)]
    b += [text(log_x(f, 1e3, 5e5), 298, s, "middle") for f, s in ((1e3, "1 kHz"), (1e4, "10"), (2e4, "20"), (1e5, "100"), (4e5, "400"))]
    b += [text(80, 215, "4 Ω", fill=GREEN), text(80, 235, "8 Ω, as designed", fill=BLUE), text(80, 255, "No load", fill=RED), text(70, 26, "Filter output")]
    frame(600, 315, "Class D output filter response into 4 ohms, 8 ohms, and no load, which gives a very large peak near 40 kilohertz", b)


def rails():
    b = []
    for r, (title, rule) in enumerate((("Class B: one rail", fixed), ("Class G: two rails", two_level(22.5, 45, 2.5)), ("Class H: rail follows the output", tracking(5, 10)))):
        y0 = 160 + 170 * r
        pts = [(60 + 500 * k / 400, abs(VPK * math.sin(math.pi * k / 400))) for k in range(401)]
        top = [(x, y0 - 2.6 * rule(v)) for x, v in pts]
        out = [(x, y0 - 2.6 * v) for x, v in pts]
        b.append(text(60, y0 - 128, title, extra=' font-weight="bold"'))
        b.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in top + out[::-1]) + f'Z" fill="{RED}" fill-opacity="0.16" stroke="none"/>')
        b += [line(top, RED), line(out, BLUE), f'<path d="M60 {y0}H560" stroke-width="0.8" opacity="0.4"/>']
        b += [text(52, y0 - 113, "45 V", "end"), text(52, y0 + 4, "0", "end")]
    b += [text(60, 525, "Supply rail", fill=RED), text(140, 525, "Output", fill=BLUE), text(560, 525, "Shaded: voltage across the output stage", "end")]
    frame(600, 540, "Positive half cycle at 100 watts under a fixed rail, two switched rails, and a tracking rail, with the voltage wasted shaded", b)


def heat(kind):
    ab = Follower(VT / RE) if kind == "ab" else None
    b_curve = ("Class B", GREY, lambda w: heat_rails(w, fixed))
    sets = {
        "a": (500, 100, [("Single-ended Class A", RED, heat_a_single), ("Push-pull Class A", BLUE, heat_a_pushpull), b_curve]),
        "b": (60, 15, [("Class B", BLUE, b_curve[2])]),
        "ab": (60, 15, [("Class AB, 118 mA", BLUE, lambda w: ab.heat(peak(w))), b_curve]),
        "d": (60, 15, [("Class D", BLUE, heat_d), b_curve]),
        "g": (60, 15, [("Class G, 22.5 V and 45 V", BLUE, lambda w: heat_rails(w, two_level(22.5, 45, 2.5))),
                       ("Class H, tracking", GREEN, lambda w: heat_rails(w, tracking(5, 10))), b_curve]),
    }
    top, tick, curves = sets[kind]
    y = lambda h: 280 - 240 * h / top
    x = lambda w: log_x(w, 0.1, 100)
    b = ['<path d="' + "".join(f"M{x(w):.0f} 40V280" for w in (.1, 1, 10, 100)) + "".join(f"M70 {y(h):.0f}H560" for h in range(0, top + 1, tick)) + '" stroke-width="0.6" opacity="0.3"/>']
    for name, c, fn in curves:
        ws = [10 ** (-1 + 3 * k / 150) for k in range(151)]
        b.append(line([(x(w), y(fn(w))) for w in ws], c, ' stroke-dasharray="6 4"' if c == GREY else ""))
    b += [text(62, y(h) + 4, f"{h} W", "end") for h in range(0, top + 1, tick)]
    b += [text(x(w), 298, f"{w:g} W", "middle") for w in (.1, 1, 10, 100)]
    b += [text(70, 26, "Heat in the output stage"), text(315, 320, "Output power into 8 Ω", "middle")]
    px = 70
    for name, c, _ in curves:
        b.append(text(px, 345, name, fill=c))
        px += 60 + 6.2 * len(name)
    frame(600, 360, "Heat against output power: " + ", ".join(n for n, _, _ in curves), b)


def compare_heat():
    x = lambda w: 70 + 370 * (math.log10(w) + 2) / 4
    y = lambda h: 300 - 260 * math.log10(max(h, 1)) / math.log10(500)
    colors = (RED, "#ea580c", BLUE, "#9333ea", GREEN, GREY)
    b = ['<path d="' + "".join(f"M{x(w):.0f} 40V300" for w in (.01, .1, 1, 10, 100)) + "".join(f"M70 {y(h):.0f}H440" for h in (1, 3, 10, 30, 100, 300)) + '" stroke-width="0.6" opacity="0.3"/>']
    shift = {"Class AB": 0, "Class G": 5}
    for (name, at), c in zip(compare_set(), colors):
        ws = [10 ** (-2 + 4 * k / 100) for k in range(101)]
        hs = [sine_mean(at, w) for w in ws]
        b.append(line([(x(w), y(h)) for w, h in zip(ws, hs)], c))
        b.append(text(448, y(hs[-1]) + 4 + shift.get(name, 0), name, fill=c))
    b += [text(62, y(h) + 4, f"{h} W", "end") for h in (1, 3, 10, 30, 100, 300)]
    b += [text(x(w), 318, s, "middle") for w, s in ((.01, "10 mW"), (.1, "0.1 W"), (1, "1 W"), (10, "10 W"), (100, "100 W"))]
    b += [text(70, 26, "Heat in the output stage"), text(255, 340, "Output power into 8 Ω, sine wave", "middle")]
    frame(600, 355, "Heat against output power for six output stages on a logarithmic scale: Class A highest and flat, Class D lowest, the others between and rising with power", b)


if __name__ == "__main__":
    arg = sys.argv[-1]
    if arg.startswith("--currents-"):
        currents(arg[11:])
    elif arg.startswith("--heat-"):
        heat(arg[7:])
    else:
        {"--gain": gain, "--pwm": pwm, "--filter": filt, "--rails": rails, "--compare": compare, "--compare-heat": compare_heat}.get(arg, tables)()
