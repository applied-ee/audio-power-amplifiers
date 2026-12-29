#!/usr/bin/env python3
"""Calculations and figures for the Class D Subsystems chapter.

Half-bridge running example: +/-45 V, 8 ohm, 400 kHz, 45 uH and 0.35 uF.
Standard library only.

    python3 -B subsystems_model.py             tables
    python3 -B subsystems_model.py --dead      dead time, small and large current
    python3 -B subsystems_model.py --pump      supply pumping against frequency

The dead-time table follows every switching edge. The switch node goes to the
rail that the inductor current selects during dead time; device capacitance,
diode drop, and on-resistance are left out. No SPICE, nothing measured.
"""
import cmath
import math
import sys

RAIL, RL, FSW = 45.0, 8.0, 400e3
WC = 2 * math.pi * 40e3
L = RL * math.sqrt(2) / WC                 # Butterworth into 8 ohm
C = 1 / (WC * RL * math.sqrt(2))
T = 1 / FSW
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


# --- Switched half-bridge ------------------------------------------------

def advance(i, v, node, dt, load=RL):
    """RK4 for the output filter and load with a constant node voltage."""
    n = max(1, int(dt / 100e-9) + 1)
    h = dt / n
    f = lambda i, v: ((node - v) / L, (i - v / load) / C)
    for _ in range(n):
        a = f(i, v)
        b = f(i + h / 2 * a[0], v + h / 2 * a[1])
        c = f(i + h / 2 * b[0], v + h / 2 * b[1])
        d = f(i + h * c[0], v + h * c[1])
        i += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        v += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return i, v


def thd(watts, dead, f0=1000.0, top=19):
    """THD of the node voltage up to 19 kHz, from exact edge times."""
    m = math.sqrt(2 * watts * RL) / RAIL
    cycles, warm = round(FSW / f0), 40
    i = v = 0.0
    pulses = []
    for k in range(-warm, cycles):
        t0 = k * T
        # Triangle falls from +1 to -1 and back, so the pulse is centred.
        def edge(sign):
            t = t0 + T / 2
            for _ in range(8):
                d = (1 + m * math.sin(2 * math.pi * f0 * t)) / 2
                t = t0 + T / 2 + sign * d * T / 2
            return t
        rise, fall = edge(-1), edge(1)
        i, v = advance(i, v, -RAIL, rise - t0)
        up = rise if i < 0 else rise + dead        # low side off, dead time, high side on
        i, v = advance(i, v, RAIL if i < 0 else -RAIL, dead)
        i, v = advance(i, v, RAIL, fall - rise - dead)
        down = fall if i > 0 else fall + dead
        i, v = advance(i, v, -RAIL if i > 0 else RAIL, dead)
        i, v = advance(i, v, -RAIL, t0 + T - fall - dead)
        if k >= 0:
            pulses.append((up, down))
    h = []
    for n in range(1, top + 1):
        w = 2 * math.pi * f0 * n
        h.append(abs(sum(cmath.exp(-1j * w * b) - cmath.exp(-1j * w * a) for a, b in pulses)) / n)
    return 100 * math.sqrt(sum(x * x for x in h[1:])) / h[0]


def bridge(peak, f0=1000.0, fsw=FSW, dead=20e-9, load=RL, res=None, extra=0):
    """The half-bridge edge by edge, for one cycle of audio after a run-in. thd() above, made general.

    Both rails can move. With res farads on each, a switch that returns current lifts its rail,
    and the supply holds the rail at RAIL but cannot take charge back. The modulator does not
    know the rail, as in a stage without feedback. A rail is updated once per switching cycle.
    fsw has to be a multiple of f0. Returns one row for each switching cycle:
    rise, fall, node up, node down, i and v at the rise, positive rail, negative rail.
    """
    t_sw, cycles = 1 / fsw, round(fsw / f0)
    warm = round(200e-6 * fsw) + (cycles // 2 if res else 0)
    m, w = peak / RAIL, 2 * math.pi * f0

    def edge(k, sign):
        t = (k + .5) * t_sw
        for _ in range(8):
            t = (k + .5) * t_sw + sign * (1 + m * math.sin(w * t)) / 2 * t_sw / 2
        return t
    i = v = 0.0
    up_rail, low_rail, rows, rise = RAIL, RAIL, [], edge(-warm, -1)
    for k in range(-warm, cycles + extra):
        fall, after = edge(k, 1), edge(k + 1, -1)
        row = [rise, fall, 0, 0, i, v, up_rail, low_rail]
        taken = [0.0, 0.0]                             # charge out of the node while high, and while low

        def run(high, dt):
            nonlocal i, v
            node = up_rail if high else -low_rail
            i2, v2 = advance(i, v, node, dt, load)
            taken[0 if high else 1] += C * (v2 - v) + (node * dt - L * (i2 - i)) / load
            i, v = i2, v2
        early = i < 0
        row[2] = rise if early else rise + dead
        run(early, dead)
        run(True, fall - rise - dead)
        late = i <= 0
        row[3] = fall + dead if late else fall
        run(late, dead)
        run(False, after - fall - dead)
        if res:
            up_rail, low_rail = max(RAIL, up_rail - taken[0] / res), max(RAIL, low_rail + taken[1] / res)
        if k >= 0:
            rows.append(row)
        rise = after
    return rows


def node_harmonics(rows, f0, top=19):
    """Peak volts of each audio harmonic at the switching node, from every step in its voltage."""
    out, before = [], rows[-1][7]
    steps = []
    for r in rows:
        steps += [(r[0], before - r[7]), (r[2], r[6] + r[7]), (r[3], -r[6] - r[7])]
        before = r[7]
    for n in range(1, top + 1):
        w = 2 * math.pi * f0 * n
        out.append(abs(sum(dv * cmath.exp(-1j * w * t) for t, dv in steps)) / w * 2 * f0)
    return out


def stage_heat(vpk, load=RL, fsw=FSW):
    """The heat of "Where the Losses Go" in the Class D chapter, for any load and switching frequency."""
    i = vpk / load
    return i * i / 2 * (0.05 + 0.03) + RAIL * 2 * i / math.pi * 2 * 20e-9 * fsw + 2.0


# --- Supply pumping ------------------------------------------------------

def pump(m, f):
    """Charge pushed back into the idle rail in one half cycle, coulombs."""
    return RAIL * m / RL / (2 * 2 * math.pi * f) * (2 - m * math.pi / 2)


# --- Filter --------------------------------------------------------------

def filt(f, load=None, rc=None):
    s = 2j * math.pi * f
    y = s * C + (1 / load if load else 0)
    if rc:
        y += 1 / (rc[0] + 1 / (s * rc[1]))
    return abs(1 / (1 + (s * L + 0.03) * y))


def residue(fsw, m, load=RL):
    """RMS switching residue at the output: first five carrier harmonics."""
    d = (1 + m) / 2
    return math.sqrt(sum((4 * RAIL / (math.pi * n) * abs(math.sin(math.pi * n * d))
                          / math.sqrt(2) * filt(n * fsw, load)) ** 2 for n in range(1, 6)))


def tables():
    print(f"L {L*1e6:.1f} uH, C {C*1e9:.0f} nF")
    print("\nTHD % by dead time, 0.1 1 3 10 30 100 W")
    for dead in (0, 5e-9, 10e-9, 15e-9, 20e-9, 40e-9):
        print(f"  {dead*1e9:4.0f} ns", *(f"{thd(p, dead):7.3f}" for p in (.1, 1, 3, 10, 30, 100)))
    m = 2 / math.pi
    print(f"\nPumping, worst modulation {m:.2f} = {m*RAIL:.1f} V peak, {(m*RAIL)**2/2/RL:.0f} W; rail rise V")
    for f in (20, 40, 100, 1000):
        print(f"  {f} Hz  {pump(m, f)*1e3:.2f} mC ", *(f"{c*1e6:.0f}uF {pump(m, f)/c:.2f}" for c in (1e-3, 4.7e-3, 10e-3)))
    print("\nSelf-oscillating f0(1-m^2): out V, kHz, residue V rms; fixed clock residue")
    for vo in (0, 20, 30, 40):
        q = vo / RAIL
        f = FSW * (1 - q * q)
        print(f"  {vo} V {f/1e3:.0f} kHz {residue(f, q):.2f}  fixed {residue(FSW, q):.2f}")
    fc = FSW / math.pi
    print(f"\nLoop unity-gain limit fsw/pi {fc/1e3:.0f} kHz; one integrator, two with corner at fc/4: dB")
    for f in (100, 1e3, 5e3, 20e3):
        one = fc / f
        print(f"  {f:.0f} Hz {20*math.log10(one):.0f}  {20*math.log10(one*math.hypot(1, fc/4/f)):.0f}")
    q, vg = 40e-9, 12.0
    print("\nGate: A for 40 nC in 20 ns", q / 20e-9, " W for two gates", 2 * q * vg * FSW)
    print("  bootstrap nF for 0.5 V droop", q / .5 * 1e9, " droop V of 1 uF, 0.5 mA, 10 ms", .5e-3 * 10e-3 / 1e-6)
    print("  Miller current mA for 20 pF, 90 V in 20 ns", 20e-12 * 90 / 20e-9 * 1e3, " V in 10 ohm", 20e-12 * 90 / 20e-9 * 10)
    print("  low-side on time ns at +40 V", (1 - 40 / RAIL) / 2 * T * 1e9)
    print("Loop inductance: V for 6 A in 10 ns through 5, 10, 20 nH", [n * 1e-9 * 6 / 10e-9 for n in (5, 10, 20)])
    print("Shorted output A/us", RAIL / L / 1e6, " at a tenth of the inductance", 10 * RAIL / L / 1e6)
    fs = [1000 * 1.01 ** n for n in range(470)]
    for name, rc in (("none", None), ("10R 0.47u", (10, .47e-6)), ("10R 1u", (10, 1e-6))):
        pk = max((filt(f, None, rc), f) for f in fs)
        lp = [20 * math.log10(filt(20e3, z, rc)) for z in (4, 8, None)]
        p = "" if not rc else f" W at 20 kHz 28.3 V: {28.28**2*rc[0]/(rc[0]**2+1/(2*math.pi*20e3*rc[1])**2):.1f}"
        print(f"Unloaded peak, damper {name}: {20*math.log10(pk[0]):.1f} dB at {pk[1]/1e3:.0f} kHz; 20 kHz into 4, 8, open {[round(x,1) for x in lp]}{p}")


# --- Figures -------------------------------------------------------------

def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color="currentColor", width=1.8):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{width}"/>'


def fig_dead():
    b = []
    x0, w, dt = 150, 420, 24
    a1, a2 = x0 + 90, x0 + 290             # low side off; high side off
    b.append(f'<g fill="currentColor" stroke="none" opacity="0.12"><rect x="{a1}" y="30" width="{dt}" height="330"/><rect x="{a2}" y="30" width="{dt}" height="330"/></g>')
    b += [text(a1 + dt / 2, 22, "dead time", "middle"), text(a2 + dt / 2, 22, "dead time", "middle")]

    def wave(y, up, down, color, inv=False):
        hi, lo = (y, y + 30) if not inv else (y + 30, y)
        return path([(x0, lo), (up, lo), (up, hi), (down, hi), (down, lo), (x0 + w, lo)], color)
    b += [text(x0 - 12, 58, "Upper switch", "end"), wave(38, a1 + dt, a2, "currentColor")]
    b += [text(x0 - 12, 108, "Lower switch", "end"), wave(88, a1, a2 + dt, "currentColor", True)]
    b += [text(x0 - 12, 170, "Node: quiet,", "end", BLUE), text(x0 - 12, 185, "current reverses", "end", BLUE), wave(158, a1, a2, BLUE)]
    b += [text(x0 - 12, 240, "Node: large current", "end", RED), text(x0 - 12, 255, "out to the load", "end", RED), wave(228, a1 + dt, a2, RED)]
    b += [text(x0 - 12, 310, "Node: large current", "end", GREEN), text(x0 - 12, 325, "in from the load", "end", GREEN), wave(298, a1, a2 + dt, GREEN)]
    for y, s, c in ((205, "correct width", BLUE), (275, "too short", RED), (345, "too long", GREEN)):
        b.append(text((a1 + a2 + dt) / 2, y, s, "middle", c))
    frame(600, 370, "Timing of the two switches and the switching node. With small current that reverses, the pulse has the correct width. With large current out it is one dead time too short, and with large current in it is one dead time too long", b)


def fig_pump():
    x0, y0, w, h = 60, 30, 500, 240
    lo, hi, top = 20, 1000, 15
    X = lambda f: x0 + w * math.log(f / lo) / math.log(hi / lo)
    Y = lambda v: y0 + h * (1 - v / top)
    b = [text(x0, 18, "Rise of the rail")]
    for v in (0, 5, 10, 15):
        b += [f'<path d="M{x0} {Y(v):.1f}H{x0+w}" opacity="0.25"/>', text(x0 - 8, Y(v) + 4, f"{v} V", "end")]
    for f, s in ((20, "20 Hz"), (50, "50 Hz"), (100, "100 Hz"), (200, "200 Hz"), (500, "500 Hz"), (1000, "1 kHz")):
        b += [f'<path d="M{X(f):.1f} {y0}V{y0+h}" opacity="0.25"/>', text(round(X(f), 1), y0 + h + 18, s, "middle")]
    for c, col, s, lx in ((1e-3, RED, "1,000 µF per rail", 60), (4.7e-3, BLUE, "4,700 µF", 210), (10e-3, GREEN, "10,000 µF", 310)):
        b.append(path([(X(f), Y(pump(2 / math.pi, f) / c)) for f in (lo * (hi / lo) ** (n / 80) for n in range(81))], col))
        b.append(text(lx, y0 + h + 42, s, "start", col))
    frame(600, 325, "Calculated rise of the supply rail from pumping against audio frequency. With 1,000 microfarads it reaches 14 volts at 20 hertz, and it is small above 200 hertz", b)


if __name__ == "__main__":
    {"--dead": fig_dead, "--pump": fig_pump}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()
