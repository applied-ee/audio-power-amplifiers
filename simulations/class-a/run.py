#!/usr/bin/env python3
"""Runs the Class A reference design in ngspice, for "Designing a Class A Amplifier".

Uses the functions, models, and model corrections of ../class-ab/run.py, and needs the
same things: ngspice (NGSPICE sets its path) and ../class-ab/get_models.sh.
Everything printed is SIMULATED, or calculated from simulated values.

    python3 run.py [name ...]     run all tests, or only those named
    python3 run.py --figure NAME  print a figure (currents, power, bias, warmup)
"""
import math
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path[:0] = [os.path.join(ROOT, "simulations", "class-ab"), os.path.join(ROOT, "tools", "power-supply")]
import run as ab
import supply_model as sm

OTHER = ab.NETLIST
ab.NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "amplifier.cir")
GAIN, IQ, RAIL = 9.03, 1.0, 20.0
RTH_SINK, RTH_JC, RTH_CS, AIR = 0.5, 0.625, 0.5, 25.0     # C/W, C/W, C/W assumed, C
ab.IDLE_RAIL = ab.FULL_RAIL = RAIL
ab.ng.__defaults__ = (RAIL,) + ab.ng.__defaults__[1:]
ab.wave.__defaults__ = tuple(RAIL if x == 47.1 else x for x in ab.wave.__defaults__)
ab.FIX.update(mjl3281a=IQ, mjl1302a=IQ, mje15032=.02, mje15033=.02)
ab.BASE.update(CC="270p", RE="0.33", RFIX="180", RBIAS="1667.9", TSINK=45, TDRV=45, TJ=65)


def volts(w, r=8):
    return math.sqrt(w * r) / GAIN


def iq(**p):
    return ab.vre(**p) / float(p.get("RE", ab.BASE["RE"]))


def set_iq(target=IQ, **p):
    lo, hi = 300.0, 100000.0
    for _ in range(30):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if iq(RBIAS=mid, **p) > target else (lo, mid)
    if abs(iq(RBIAS=mid, **p) / target - 1) > .01:
        raise RuntimeError("standing current not reached")
    return round(mid, 1)


def t_op():
    rb = set_iq()
    print("  RBIAS for 1 A:", rb)
    v, _ = ab.ng(ab.FINE, "op\nprint v(out) v(e3,vn) v(e9,vn) v(vpf,e4) v(vpf,e7) v(vas,vlo) v(sp,vlo) v(bb,vlo) v(ed1,ed2) v(eo1,out) v(vas) v(vlo) i(vp) i(vn)", RBIAS=rb)
    print("  ", {k: float(f"{x:.4g}") for k, x in v.items()})


def t_supply():
    for ma in (2.05,):
        for va in (120, 160, 225, 300):
            for c in (22e-3,):
                s = sm.stats(sm.Transformer(15, va, .08 if va < 250 else .06), sm.steady(ma), c)
                print(f"  2x15 V, {va} VA, {c * 1e3:.0f} mF, {ma} A: average {s['avg']:.1f}, low {s['lo']:.1f}, high {s['hi']:.1f} V; charging {s['rms']:.1f} A RMS, peak {s['pk']:.0f} A")


def t_loop():
    for name, load in (("8 ohm", "RL spk 0 8"), ("4 ohm", "RL spk 0 4"), ("8 ohm + 100 nF", "RL spk 0 8\nCL spk 0 100n"), ("2 uF", "CL spk 0 2u\nRL spk 0 1meg")):
        t = ab.loop(load=load)
        f, pm = ab.crossover(t)
        print(f"  {name:15} crossover {f / 1e3:.0f} kHz, margin {pm:.0f} deg, gain margin", ab.gain_margin(t), {x: round(ab.db(min(t, key=lambda r: abs(math.log(r[0] / x)))[1]), 1) for x in (20, 1e3, 2e4)})


def t_thd():
    j = [(w, f, r) for r in (8, 4) for w in (.1, 1, 5, 10) for f in (1e3, 2e4)]
    for (w, f, r), (t, h) in zip(j, ab.pool(lambda a: ab.thd(volts(a[0], a[2]), a[1], load=f"RL spk 0 {a[2]}"), j)):
        print(f"  {w:4} W {r} ohm {f:6.0f} Hz: {t:.5f} %; 2nd to 5th dB", [round(ab.db(x / h[0])) for x in h[1:5]])


def t_response():
    _, rows = ab.ng(ab.QUICK, "ac dec 20 1 10meg\nwrdata OUT v(spk)", src="Vin in 0 dc 0 ac 1")
    g = {f: abs(complex(a, b)) for f, a, b in rows}
    at = lambda x: g[min(g, key=lambda f: abs(math.log(f / x)))]
    print("  gain", round(at(1e3), 3), "dB at 20 Hz, 20 kHz", round(ab.db(at(20) / at(1e3)), 2), round(ab.db(at(2e4) / at(1e3)), 2), "-3 dB at", round(max(f for f in g if g[f] > at(1e3) * .7079) / 1e3), "kHz")
    v, _ = ab.ng(ab.QUICK, "noise v(spk) Vin dec 20 20 20k\nsetplot noise2\nprint onoise_total inoise_total", src="Vin in 0 dc 0 ac 1")
    print("  noise uV", round(v["onoise_total"] * 1e6, 1), "dB below 10 W", round(ab.db(8.944 / v["onoise_total"])))
    _, w = ab.ng(ab.QUICK, "tran 50n 6u 0 50n\nwrdata OUT v(out)", src="Vin in 0 pulse(-1.4 1.4 1u 10n 10n 4u 9u)", swap=(("C2  b1   0    220p", "C2  b1   0    1p"),))
    print("  slew V/us", round(max((b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(w, w[8:])) / 1e6, 1))


def currents(w, r):
    """One cycle at 1 kHz: load voltage and the current in each output transistor."""
    x = ab.wave(volts(w, r), 1e3, load=f"RL spk 0 {r}", probe="v(spk) v(eo1,out) v(out,eo3)", opts=ab.QUICK)
    k = float(ab.BASE["RE"])
    return [(v, a / k, b / k) for v, a, b in x]


def t_currents():
    for w, r in ((0, 8), (10, 8), (16, 8), (8, 4), (16, 4), (25, 4)):
        c = currents(w or 1e-9, r)
        print(f"  {w} W into {r}: each device {min(x[1] for x in c):.2f} to {max(x[1] for x in c):.2f} A, and {min(x[2] for x in c):.2f} to {max(x[2] for x in c):.2f} A; peak out {max(x[0] for x in c):.1f} V")


STAND = (.03, .06, .12, .25, .5, .75, 1.0, 1.25)


def bias_row(i):
    rb = set_iq(i)
    one = lambda w, f: ab.thd(volts(w), f, RBIAS=rb)[0]
    return i, one(1, 1e3), one(1, 2e4), one(10, 1e3), one(10, 2e4)


def t_bias():
    print("  standing A; THD % at 1 W 1 kHz, 1 W 20 kHz, 10 W 1 kHz, 10 W 20 kHz")
    for r in ab.pool(bias_row, STAND):
        print("  ", *(f"{x:.5f}" for x in r))


def clip(r, rail):
    lo, hi = 0.4, 2.6
    for _ in range(9):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ab.thd(mid, 1e3, rail=rail, load=f"RL spk 0 {r}")[0] < 0.1 else (lo, mid)
    return (lo * GAIN) ** 2 / r


def t_clip():
    j = [(8, 19.6), (4, 19.6), (8, 17.6), (4, 17.6)]
    for a, w in zip(j, ab.pool(lambda x: clip(*x), j)):
        print(f"  {a[0]} ohm, rails {a[1]} V: {w:.1f} W")


def settle_iq(sink, p, air_drivers=False):
    """Standing current at one heatsink temperature, with the junctions heating themselves."""
    i = 1.0
    for _ in range(12):
        tj = sink + (RAIL * i - .33 * i * i) * (RTH_JC + RTH_CS)
        new = iq(TSINK=sink, TDRV=sink, TJ=tj, **p)
        if abs(new - i) < 2e-4:
            break
        i = new
    return i, tj


SINKS = (15, 25, 35, 45, 55, 65, 75)


def warm(rfix, target=IQ):
    p = dict(RFIX=rfix)
    sink = AIR + RTH_SINK * 2 * RAIL * target
    tj = sink + (RAIL * target - .33 * target ** 2) * (RTH_JC + RTH_CS)
    p["RBIAS"] = set_iq(target, TSINK=sink, TDRV=sink, TJ=tj, **p)
    return p, ab.pool(lambda s: settle_iq(s, p)[0], SINKS)


def t_warmup():
    print("  heatsink C", SINKS)
    for rfix in ("1m", 60, 120, 180):
        p, c = warm(rfix)
        print(f"  fixed resistor {rfix}: trimmer {p['RBIAS']}, standing A", [round(x, 3) for x in c])


def t_sensor():
    """The same warm-up with the bias sensor's base voltage 40 mV lower and higher than its model."""
    keep = ab.model
    for rfix in (120, 180):
        for dv in (-.04, .04):
            def shifted(n, maker):
                x = keep(n, maker)
                return ab.re.sub(r"\bIS=([0-9.eE+-]+)", lambda q: f"IS={float(q[1]) * math.exp(-dv / ab.VT):.5g}", x, count=1) if n == "mje340" else x
            ab.model = shifted
            p, c = warm(rfix)
            print(f"  fixed resistor {rfix}, sensor {dv * 1e3:+.0f} mV: trimmer {p['RBIAS']}, standing A", [round(x, 3) for x in c])
    ab.model = keep


def t_hum():
    """The ripple of the supply model on each rail, and what reaches the loudspeaker."""
    s = sm.stats(sm.Transformer(15, 225, .08), sm.steady(2.05), 22e-3)
    pp = s["hi"] - s["lo"]
    print(f"  ripple {pp:.2f} V peak to peak, about {pp / 2 / math.sqrt(3) * 1e3:.0f} mV RMS as a triangle")
    ab.t_supply()


def t_short():
    for ohm in (.1, 1):
        _, w = ab.ng(ab.QUICK + ".save all @q7[ic]\n", "tran 0.5u 2m 0 0.5u\nwrdata OUT v(eo1,out) v(out,eo3) v(vp,out) @q7[ic]", src="Vin in 0 sin(0 1.414 1000)", load=f"RL spk 0 {ohm}")
        q = sum((b[0] - a[0]) * max(b[1], 0) / .33 * b[3] for a, b in zip(w, w[1:])) / w[-1][0]
        print(f"  {ohm} ohm: peak {max(x[1] for x in w) / .33:.1f} and {max(x[2] for x in w) / .33:.1f} A; mean heat in the upper device {q:.0f} W; peak VAS {max(abs(x[4]) for x in w) * 1e3:.0f} mA; end time {w[-1][0] * 1e3:.2f} ms")


def t_step():
    for name, load in (("8 ohm", "RL spk 0 8"), ("8 ohm + 2 uF", "RL spk 0 8\nCL spk 0 2u"), ("100 nF", "CL spk 0 100n")):
        _, w = ab.ng(ab.QUICK, "tran 20n 100u 0 20n\nwrdata OUT v(out) v(spk)", load=load, src="Vin in 0 pulse(0 0.1 5u 100n 100n 200u 400u)")
        print(f"  {name}: peak at amplifier {max(x[1] for x in w) / .903:.2f}, last 10 us moves {1e3 * (max(x[1] for x in w if x[0] > 9e-5) - min(x[1] for x in w if x[0] > 9e-5)):.1f} mV")


def t_trimmer():
    for r in (1000, 1300, 1500, 1680, 2000, 3000, 6000):
        try:
            print(f"  {r}: {iq(RBIAS=r):.2f} A")
        except RuntimeError as e:
            print(f"  {r}: {e}"[:80])


def t_versus():
    """The Class AB design at the same powers into 8 ohm, for comparison."""
    import importlib
    mine = ab.NETLIST
    j = [(w, f) for w in (.1, 1, 10) for f in (1e3, 2e4)]
    a = ab.pool(lambda x: ab.thd(volts(x[0]), x[1])[0], j)
    importlib.reload(ab)
    b = ab.pool(lambda x: ab.thd(math.sqrt(x[0] * 8) / 28.29, x[1])[0], j)
    for (w, f), x, y in zip(j, a, b):
        print(f"  {w} W, {f:.0f} Hz: this design {x:.5f} %, Class AB design {y:.5f} %")
    sys.exit()                                # the reload has undone this file's settings


def f_currents():
    b = []
    for k, (w, r, title) in enumerate(((10, 8, "10 W into 8 Ω"), (16, 4, "16 W into 4 Ω"))):
        x0 = 50 + 280 * k
        c = currents(w, r)
        x, y = (lambda m: x0 + m / len(c) * 230), (lambda a: 200 - a / 3 * 150)
        b += [f'<path d="M{x0} {y(a):.0f}h230" opacity="0.25"/>' + (ab.text(42, y(a) + 4, f"{a} A", "end") if not k else "") for a in range(4)]
        for q, col in ((1, ab.RED), (2, ab.BLUE)):
            b.append(ab.path([(x(m), y(max(0, c[m][q]))) for m in range(0, len(c), 32)], col))
        b += [ab.text(x0, 28, title, extra=' font-weight="bold"'), ab.text(x0 + 115, 222, "One cycle", "middle")]
    b += [ab.text(62, 72, "Upper", fill=ab.RED), ab.text(236, 72, "Lower", fill=ab.BLUE), ab.text(445, 243, "Each transistor turns off for a time: Class AB", "middle"), ab.text(165, 243, "Neither turns off: Class A", "middle")]
    ab.frame(600, 252, "Simulated output transistor currents in Class A into 8 ohms and leaving Class A into 4 ohms", b)


def f_bias():
    x = lambda i: 80 + math.log10(i / .03) / 1.7 * 400
    y = lambda d: 40 + (-1 - math.log10(d)) / 3 * 220
    r = ab.pool(bias_row, (.03, .04, .05, .06, .075, .09, .12, .17, .25, .35, .5, .7, .85, 1.0, 1.25))
    b = [f'<path d="M80 {y(d):.0f}H490" opacity="0.25"/>' + ab.text(72, y(d) + 4, s, "end") for d, s in ((.1, "0.1%"), (.01, "0.01%"), (.001, "0.001%"), (.0001, "0.0001%"))]
    b += [f'<path d="M{x(i):.0f} 40V260" opacity="0.12"/>' + ab.text(x(i), 278, s, "middle") for i, s in ((.03, "30 mA"), (.1, "100 mA"), (.3, "300 mA"), (1, "1 A"))]
    b += [ab.path([(x(q[0]), y(q[4])) for q in r], ab.RED), ab.path([(x(q[0]), y(q[2])) for q in r], ab.BLUE)]
    b += [ab.text(x(1.25) + 8, y(r[-1][4]) + 4, "10 W", fill=ab.RED), ab.text(x(1.25) + 8, y(r[-1][2]) + 4, "1 W", fill=ab.BLUE), ab.text(285, 298, "Standing current", "middle"), ab.text(80, 24, "Distortion at 20 kHz, 8 Ω", extra=' font-weight="bold"')]
    ab.frame(560, 306, "Simulated distortion at 20 kHz against standing current, with a poor region between Class AB and Class A", b)


def f_warmup():
    x, y = (lambda s: 70 + (s - 15) / 60 * 380), (lambda i: 220 - (i - .8) / .4 * 170)
    b = [f'<path d="M70 {y(i):.0f}H450" opacity="0.25"/>' + ab.text(62, y(i) + 4, f"{i:.1f} A", "end") for i in (.8, .9, 1.0, 1.1, 1.2)]
    b += [ab.text(x(s), 240, f"{s} °C" if s == 15 else str(s), "middle") for s in SINKS]
    for rfix, col, lab in (("1m", ab.RED, "Plain spreader"), (180, ab.GREEN, "With 180 Ω")):
        c = warm(rfix)[1]
        b += [ab.path([(x(s), y(i)) for s, i in zip(SINKS, c)], col), ab.text(458, y(c[-1]) + 4, lab, fill=col)]
    b += [ab.text(260, 260, "Heatsink temperature", "middle"), ab.text(70, 28, "Standing current", extra=' font-weight="bold"')]
    ab.frame(570, 268, "Simulated standing current against heatsink temperature, with and without a fixed resistor in the spreader", b)


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()["f_" + sys.argv[2]]()
        sys.exit()
    for k in (sys.argv[1:] or TESTS):
        print(k)
        TESTS[k]()
