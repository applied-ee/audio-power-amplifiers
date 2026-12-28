#!/usr/bin/env python3
"""Runs the Class AB reference design in ngspice, for "Designing a Class AB Amplifier".

Needs ngspice (set NGSPICE to its path if it is not on the search path) and the
device models (get_models.sh). Standard library only. Everything printed here is
SIMULATED, with the manufacturer's typical models, ideal wiring, and rails that
are stiff DC unless stated. Nothing is a measurement.

    python3 run.py [name ...]     run all tests, or only those named
    python3 run.py --figure NAME  print a figure (loop, thd, short)
"""
import cmath
import concurrent.futures as cf
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
NETLIST = os.path.join(HERE, "amplifier.cir")   # ../class-a uses these functions with its own
NG = os.environ.get("NGSPICE", "ngspice")
BASE = dict(RIN="22k", R5V="560", R13V="200", CC="100p", RBIAS="1581.9", RE="0.22", TSINK=45, TDRV=45, TJ=50, ACLOOP=0)
IDLE_RAIL, FULL_RAIL = 51.7, 47.1            # volts, from tools/power-supply: 35 V, 300 VA
# The maker's models are fitted at 25 C. Several give a base-emitter voltage that
# changes with temperature, or with current, as no silicon junction does. These changes
# keep each device's voltage at its working current, and make the emission coefficient 1
# and the bandgap 1.17 eV. Pass maker=True to use the models as published.
VT = 0.025865
FIX = {"mjl3281a": 0.118, "mjl1302a": 0.118, "mje15032": 0.011, "mje15033": 0.011, "mje340": 0.0046, "mmbta42lt1": 0.0053, "mmbta92": None}


def model(name, maker):
    text = open(os.path.join(HERE, "models", name + ".lib"), encoding="latin-1").read().replace("\r", "")
    text = re.sub(r"(?m)^\.ends.*$", "", text)             # a stray line in one file
    if maker or name not in FIX:
        return text
    get = lambda k: float(re.search(rf"\b{k}\s*=\s*([0-9.eE+-]+)", text).group(1))
    new = {"EG": 1.17, "XTI": 3}
    if FIX[name]:
        n, i0, i = get("NF"), get("IS"), FIX[name]
        new.update(NF=1, IS=i / math.exp(n * math.log(i / i0)))
    for k, v in new.items():
        text = re.sub(rf"\b{k}(\s*=\s*)[0-9.eE+-]+", rf"{k}\g<1>{v:.6g}", text)
        assert re.search(rf"\b{k}\s*=", text) or k == "XTI", (name, k)
    return text


QUICK = ".options reltol=1e-3 abstol=1e-10\n"
FINE = ".options reltol=1e-6 abstol=1e-12 vntol=1e-9 chgtol=1e-16 method=gear maxord=3\n"


def ng(body, control, rail=IDLE_RAIL, load="RL spk 0 8", src="Vin in 0 dc 0 ac 0", swap=(), maker=False, **p):
    """Run one deck; returns printed values, and rows of any data written with wrdata."""
    par = dict(BASE, **p)
    with tempfile.TemporaryDirectory() as tmp:
        amp = open(NETLIST).read()
        amp = re.sub(r"\.include models/(\w+)\.lib", lambda m: model(m.group(1), maker), amp)
        for a, b in swap:
            assert amp.count(a) == 1, a
            amp = amp.replace(a, b)
        out = os.path.join(tmp, "o.txt")
        deck = "* deck\n.param " + " ".join(f"{k}={v}" for k, v in par.items()) + "\n" + amp + body
        deck += f"\nVp vp 0 {rail}\nVn vn 0 {-rail}\n{src}\n{load}\n.control\nset wr_singlescale\n{control.replace('OUT', out)}\nquit\n.endc\n.end\n"
        f = os.path.join(tmp, "d.cir")
        open(f, "w").write(deck)
        r = subprocess.run([NG, "-b", f], capture_output=True, text=True, timeout=100, stdin=subprocess.DEVNULL)
        vals = {}
        for line in r.stdout.splitlines():
            if " = " in line and not line.startswith(("Doing", "Note")):
                k, v = line.split(" = ", 1)
                try:
                    vals[k.strip()] = float(v.split()[0])
                except ValueError:
                    pass
        rows = [[float(x) for x in l.split()] for l in open(out)] if os.path.exists(out) else []
        if not vals and not rows:
            raise RuntimeError(r.stdout[-1500:] + r.stderr[-1500:])
        return vals, rows


def vre(**p):
    # With loose tolerances the solver sometimes reports a false state, with the output at a rail
    v, _ = ng(FINE, "op\nprint v(eo1,out) v(out,eo3) v(out)", **p)
    if abs(v["v(out)"]) > 0.1:
        raise RuntimeError("false operating point")
    return v["v(eo1,out)"]


def set_bias(target=0.026, **p):
    """Trimmer setting for a chosen voltage across each emitter resistor."""
    lo, hi = 700.0, 2700.0                   # more resistance, less bias
    for _ in range(22):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if vre(RBIAS=mid, **p) > target else (lo, mid)
    return round(mid, 1)


def wave(volts, f, load="RL spk 0 8", rail=FULL_RAIL, cycles=3, n=4096, probe="v(spk)", body="", opts=FINE, **p):
    """The last cycle of a sine test, as n evenly spaced samples of each probe."""
    amp = volts * math.sqrt(2)
    t = 1 / f
    ctl = f"tran {t / 2000:.4g} {cycles * t:.8g} 0 {t / 2000:.4g}\nwrdata OUT {probe}"
    _, rows = ng(opts + body, ctl, rail=rail, load=load, src=f"Vin in 0 sin(0 {amp:.6g} {f})", **p)
    if rows[-1][0] < 0.999 * cycles * t:
        raise RuntimeError("simulation stopped early")
    out, k = [], 0
    for m in range(n):
        x = (cycles - 1 + m / n) * t
        while rows[k + 1][0] < x and k < len(rows) - 2:
            k += 1
        a, b = rows[k], rows[k + 1]
        u = (x - a[0]) / (b[0] - a[0])
        out.append([ya + u * (yb - ya) for ya, yb in zip(a[1:], b[1:])])
    return out


def harmonics(w, count=20):
    n = len(w)
    return [2 / n * abs(sum(y * cmath.exp(-2j * math.pi * h * k / n) for k, y in enumerate(w))) for h in range(1, count + 1)]


def settle(w):
    """Remove the slow drift left by the feedback capacitor. A cycle that does not end
    where it began looks like a sawtooth, and adds false harmonics: at 1 W and 1 kHz
    it raised the result from 0.0002% to 0.002%."""
    n, drift = len(w), 2 * w[-1] - w[-2] - w[0]
    return [y - drift * k / n for k, y in enumerate(w)]


def thd(volts, f, **p):
    h = harmonics(settle([r[0] for r in wave(volts, f, **p)]))
    return 100 * math.sqrt(sum(x * x for x in h[1:])) / h[0], h


def loop(**p):
    """Loop gain, by a voltage source inserted between the output and the feedback resistor."""
    p.setdefault("ACLOOP", 1)
    _, rows = ng(QUICK, "ac dec 40 1 100meg\nwrdata OUT v(out) v(fbt)", **p)
    return [(r[0], -complex(r[1], r[2]) / complex(r[3], r[4])) for r in rows]


def crossover(tab):
    ph, last = 0.0, None
    for (f0, a), (f1, b) in zip(tab, tab[1:]):
        if abs(a) >= 1 > abs(b):
            u = math.log(abs(a)) / math.log(abs(a) / abs(b))
            f = f0 * (f1 / f0) ** u
            return f, 180 + math.degrees(cmath.phase(a) + u * cmath.phase(b / a))
    return None, None


def gain_margin(tab):
    for (f0, a), (f1, b) in zip(tab, tab[1:]):
        if f0 > 1e5 and a.imag < 0 <= b.imag and a.real < 0:
            return f0, -20 * math.log10(abs(a))
    return None, None


db = lambda x: 20 * math.log10(abs(x))


# --- Tests ---------------------------------------------------------------

def t_op():
    rb = set_bias()
    print("Spreader resistor for 26 mV across each emitter resistor:", rb, "ohm")
    names = "v(out) v(fb) v(b1) v(e3,vn) v(e9,vn) v(vpf,e4) v(vpf,e7) v(vas,vlo) v(ed1,ed2) v(eo1,out) v(out,eo3) v(vp,vpf) v(vas) v(vlo) i(vp) i(vn)"
    v, _ = ng(QUICK, "op\nprint " + names, RBIAS=rb)
    for k, x in v.items():
        print(f"  {k:12} {x:.5g}")


def t_loop():
    for name, p in (("no load", dict(load="RL spk 0 1meg")), ("8 ohm", {}), ("4 ohm", dict(load="RL spk 0 4")), ("8 ohm + 100 nF", dict(load="RL spk 0 8\nCL spk 0 100n")), ("2 uF alone", dict(load="CL spk 0 2u\nRL spk 0 1meg"))):
        t = loop(**p)
        f, pm = crossover(t)
        fg, gm = gain_margin(t)
        at = {x: round(db(min(t, key=lambda r: abs(math.log(r[0] / x)))[1]), 1) for x in (20, 1e3, 2e4)}
        print(f"  {name:16} loop gain dB {at}; crossover {f / 1e3:.0f} kHz, phase margin {pm:.0f}; gain margin {gm and round(gm, 1)} dB")


def t_response():
    _, rows = ng(QUICK, "ac dec 20 1 10meg\nwrdata OUT v(spk)", src="Vin in 0 dc 0 ac 1")
    g = {f: abs(complex(a, b)) for f, a, b in rows}
    mid = g[min(g, key=lambda f: abs(f - 1000))]
    print("  gain", round(mid, 2), " dB at 20 Hz, 20 kHz:", [round(db(g[min(g, key=lambda f: abs(f - x))] / mid), 2) for x in (20, 2e4)],
          " -3 dB:", round(min(f for f in g if g[f] > mid * .7079), 1), "Hz,", round(max(f for f in g if g[f] > mid * .7079) / 1e3), "kHz")
    v, _ = ng(QUICK, "noise v(spk) Vin dec 20 20 20k\nsetplot noise2\nprint onoise_total inoise_total", src="Vin in 0 dc 0 ac 1")
    n = v["onoise_total"]
    print(f"  noise {n * 1e6:.0f} uV at the output, 20 Hz to 20 kHz; {db(28.28 / n):.0f} dB below 100 W")


def t_thd():
    jobs = [(w, f, ld) for ld in (8, 4) for w in (1, 10, 100) for f in (1e3, 2e4)]
    with cf.ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: thd(math.sqrt(j[0] * j[2]) / 28.29, j[1], load=f"RL spk 0 {j[2]}"), jobs))
    for (w, f, ld), (t, h) in zip(jobs, res):
        print(f"  {w:4} W {ld} ohm {f:6.0f} Hz: {t:.5f} %   out {h[0] / math.sqrt(2):.2f} V; 2nd to 7th, dB:", [round(db(x / h[0])) for x in h[1:7]])


def pool(fn, jobs):
    with cf.ThreadPoolExecutor(4) as ex:
        return list(ex.map(fn, jobs))


def t_bias():
    def one(mv):
        rb = set_bias(mv / 1000)
        return mv, rb, thd(1, 1e3, RBIAS=rb)[0], thd(0.1, 1e3, RBIAS=rb)[0], thd(0.1, 2e4, RBIAS=rb)[0], thd(1, 2e4, RBIAS=rb)[0]
    print("  mV, trimmer ohm, THD %: 100 W 1 kHz, 1 W 1 kHz, 1 W 20 kHz, 100 W 20 kHz")
    for mv, rb, *x in pool(one, (2, 5, 10, 15, 20, 26, 35, 50)):
        print(f"  {mv:3} {rb:7.0f}", " ".join(f"{y:.5f}" for y in x))


def t_temperature():
    print("  mA per pair. Set to 118 mA at sink 45 C, junctions 50 C")
    rows = [("cold, all 25", 25, 25, 25), ("sink 35, junctions 38", 35, 35, 38), ("sink 45, junctions 50", 45, 45, 50),
            ("sink 60, junctions 65", 60, 60, 65), ("sink 60, junctions 85, just after loud music", 60, 60, 85),
            ("sink 75, junctions 80", 75, 75, 80)]
    own = [(n, s, 45 if s > 25 else 25, j) for n, s, d, j in rows]
    for title, table, kw in (("corrected, drivers on the main heatsink", rows, {}), ("corrected, drivers on their own at 45 C", own, {}), ("maker's models, drivers on the main heatsink", rows, dict(maker=True))):
        rb = set_bias(**kw)
        print("  " + title, "trimmer", rb)
        for (n, s, d, j) in table:
            print(f"     {n:46} {vre(RBIAS=rb, TSINK=s, TDRV=d, TJ=j, **kw) / .22 * 1e3:.0f}")


def clip(r, rail, f=1e3):
    """Largest sine with less than 0.1% distortion."""
    lo, hi = 0.6, 2.2
    for _ in range(9):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if thd(mid, f, rail=rail, load=f"RL spk 0 {r}")[0] < 0.1 else (lo, mid)
    v = lo * 28.29
    return v, v * v / r


def t_clip():
    for (r, rail), (v, w) in zip(j := [(8, 47.1), (8, 45), (8, 51.7), (4, 45), (4, 43)], pool(lambda a: clip(*a), j)):
        print(f"  {r} ohm, rails {rail}: {v:.1f} V RMS, {v * math.sqrt(2):.1f} V peak, {w:.0f} W")


def reactive(z, deg, f):
    x = z * math.sin(math.radians(deg))
    return f"RL spk lx {z * math.cos(math.radians(deg)):.5g}\nLL lx 0 {x / (2 * math.pi * f):.6g}"


def t_reactive():
    print("  full-level sine at 1 kHz. Peak limiter transistor current, distortion, with and without the slope resistor")
    def one(j):
        z, d = j
        res = []
        for swap in ((), (("R35 ls1 lx1 3.3k", "R35 ls1 lx1 1g"), ("R36 ls2 lx2 3.3k", "R36 ls2 lx2 1g"))):
            w = wave(1, 1e3, load=reactive(z, d, 1e3), probe="v(spk) i(vloop) @q17[ic] @q18[ic] v(eo1,out)", body=".save all @q17[ic] @q18[ic]\n", opts=QUICK, swap=swap)
            h = harmonics(settle([r[0] for r in w]))
            res.append((round(max(r[2] for r in w) * 1e3, 2), round(100 * math.sqrt(sum(x * x for x in h[1:])) / h[0], 4)))
        return j, res
    for r in pool(one, ((8, 0), (4, 0), (8, 45), (8, 60), (4, 30), (4, 45), (4, 60))):
        print("  ", *r)


FIRST = (("C8  ls1 out 10n", "C8  lb1 out 10n"), ("C9  ls2 out 10n", "C9  lb2 out 10n"))   # the first attempt


def short(ohm, swap=()):
    """A full-level 1 kHz sine into a short circuit: time, amps in each half, volts across the upper devices, VAS amps."""
    _, rows = ng(QUICK + ".save all @q7[ic]\n", "tran 0.5u 2m 0 0.5u\nwrdata OUT v(eo1,out) v(eo2,out) v(out,eo3) v(out,eo4) v(vp,out) @q7[ic]",
                 rail=FULL_RAIL, src="Vin in 0 sin(0 1.414 1000)", load=f"RL spk 0 {ohm}", swap=swap)
    return [(r[0], (max(r[1], 0) + max(r[2], 0)) / .22, (max(r[3], 0) + max(r[4], 0)) / .22, r[5], abs(r[6])) for r in rows]


def t_short():
    for name, ohm, swap in (("first attempt, 0.1 ohm", .1, FIRST), ("final, 0.1 ohm", .1, ()), ("final, 1 ohm", 1, ()), ("final, 2 ohm", 2, ())):
        w = short(ohm, swap)
        heat = sum((b[0] - a[0]) * b[1] * b[3] for a, b in zip(w, w[1:])) / w[-1][0] / 2
        print(f"  {name}: peak {max(r[1] for r in w):.1f} and {max(r[2] for r in w):.1f} A; mean heat in one upper device {heat:.0f} W; peak VAS {max(r[4] for r in w) * 1e3:.0f} mA")


_CAPS = {   # where the limiter's capacitor sits; the first pair are the lines in amplifier.cir
    "none": ("C8  ls1 out 0.01p", "C9  ls2 out 0.01p"),
    "base to output": ("C8  lb1 out 10n", "C9  lb2 out 10n"),
    "collector to base": ("C8  lc1 lb1 10n", "C9  lc2 lb2 10n"),
    "middle of slope resistor": ("C8  ls1 out 10n", "C9  ls2 out 10n"),
}


def limiter_swap(cap, coil=True, steep=False, hot=None):
    c = _CAPS[cap]
    s = [("C8  ls1 out 10n", c[0]), ("C9  ls2 out 10n", c[1])]
    if not coil:
        s.append(("L1  out spk 2u", "L1  out spk 1n"))
    if steep:      # 4.7k in all, as in the Carver, in place of 6.6k
        s += [("R28 lb1 ls1 3.3k", "R28 lb1 ls1 2.35k"), ("R35 ls1 lx1 3.3k", "R35 ls1 lx1 2.35k"),
              ("R30 lb2 ls2 3.3k", "R30 lb2 ls2 2.35k"), ("R36 ls2 lx2 3.3k", "R36 ls2 lx2 2.35k")]
    if hot is not None:
        s += [("Q17 lc1 lb1 out KSC1845", f"Q17 lc1 lb1 out KSC1845 temp={hot}"), ("Q18 lc2 lb2 out KSA992", f"Q18 lc2 lb2 out KSA992 temp={hot}")]
    return tuple(s)


def surges(w):
    """Peak current, level held for the middle of the conducting time, and surges above 9 A, in both halves."""
    out = []
    for k in (1, 2):
        i = [r[k] for r in w if r[0] > 1e-3]
        on = sorted(x for x in i if x > 1)
        n = sum(1 for a, b in zip(i, i[1:]) if a < 9 <= b)
        out.append((round(max(r[k] for r in w), 1), round(on[len(on) // 2], 1) if on else 0, n))
    return out


def t_limiter():
    print("  into 0.1 ohm, each half: peak A, median A while conducting, surges above 9 A in one cycle")
    jobs = [(c, k, st, None) for st in (False, True) for k in (True, False) for c in _CAPS] + [(c, True, False, h) for c in ("middle of slope resistor",) for h in (60, 90)]
    def one(j):
        try:
            return j, surges(short(.1, limiter_swap(*j)))
        except Exception as e:                      # a run that does not finish is reported, not hidden
            return j, "did not finish: " + type(e).__name__
    for (c, k, st, h), r in pool(one, jobs):
        print(f"  {c}; coil {'2 uH' if k else 'none'}; slope {'4.7k' if st else '6.6k'}; limiter transistors at {h if h is not None else 'default'}:", r)


def t_pairs():
    """One output pair against two, at 26 mV across each emitter resistor. The limiter is
    disconnected, since with one pair it would act at half the current."""
    amp = open(NETLIST).read().split("\n")
    off = lambda *names: tuple((x, "* " + x) for n in names for x in amp if x.startswith(n + " "))
    sets = {"two pairs": off("Q17", "Q18"), "one pair": off("Q17", "Q18", "Q14", "Q16")}
    bias = dict(zip(sets, pool(lambda k: set_bias(swap=sets[k]), sets)))
    jobs = [(z, w, f, k) for z, w in ((8, 100), (4, 80)) for f in (1e3, 1e4, 2e4) for k in sets]
    got = pool(lambda j: thd(math.sqrt(j[0] * j[1]) / 28.29, j[2], load=f"RL spk 0 {j[0]}", swap=sets[j[3]], RBIAS=bias[j[3]])[0], jobs)
    for j, two, one in zip(jobs[::2], got[::2], got[1::2]):
        print(f"  {j[0]} ohm, {j[1]} W, {j[2]:.0f} Hz: two pairs {two:.5f} %, one pair {one:.5f} %, ratio {one / two:.2f}")


def t_heat():
    """Power from the supply less power in the load, one channel, 1 kHz, 8 ohm."""
    def one(watts):
        rail = 51.7 - 4.6 * math.sqrt(watts / 100)          # falls to 47.1 V at 100 W
        w = wave(math.sqrt(watts * 8) / 28.29 if watts else 1e-6, 1e3, rail=rail, probe="i(vp) i(vn) v(spk) v(eo1,out) v(vp,out) v(vp,ed1) v(ed1,bo1)", opts=QUICK)
        n = len(w)
        total = sum(rail * (r[1] - r[0]) for r in w) / n
        load = sum(r[2] ** 2 for r in w) / n / 8
        each = sum(max(r[3], 0) / .22 * r[4] for r in w) / n
        driver = sum((2 * r[6] / 2.2 + .011) * r[5] for r in w) / n
        return watts, rail, total - load, each, driver
    print("  watts out, rail, heat in the channel, in one output device, in one driver (approx.)")
    for x in pool(one, (0, 1, 12.5, 25, 50, 75, 100)):
        print("  ", *(round(y, 2) for y in x))


def t_supply():
    for name, a, b in (("positive rail", "Vp vp 0 51.7", "1 0"), ("negative rail", "", "0 1")):
        p, q = b.split()
        body = ""
        _, rows = ng(QUICK, f"alter @vp[acmag]={p}\nalter @vn[acmag]={q}\nac dec 20 10 100k\nwrdata OUT v(spk)")
        g = lambda f: round(db(complex(*min(rows, key=lambda r: abs(r[0] - f))[1:3])))
        print(f"  {name}: dB from rail to loudspeaker at 120 Hz, 1 kHz, 20 kHz:", g(120), g(1e3), g(2e4))


def t_slew():
    for name, p in (("8 ohm", {}),):
        _, rows = ng(QUICK, "tran 5n 14u 0 5n\nwrdata OUT v(out) v(spk)", rail=47.1, src="Vin in 0 pulse(-1.2 1.2 1u 10n 10n 6u 14u)", swap=(("C2  b1   0    220p", "C2  b1   0    1p"),), **p)
        up = max((b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(rows, rows[10:]) if b[0] < 6e-6 and -25 < a[1] < 25)
        dn = min((b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(rows, rows[10:]) if b[0] > 7.2e-6 and -25 < a[1] < 25)
        print(f"  {name}: slew {up / 1e6:.0f} and {dn / 1e6:.0f} V/us")
    for name, load in (("8 ohm", "RL spk 0 8"), ("8 ohm + 2 uF", "RL spk 0 8\nCL spk 0 2u"), ("2 uF alone", "CL spk 0 2u"), ("100 nF alone", "CL spk 0 100n")):
        _, rows = ng(QUICK, "tran 20n 100u 0 20n\nwrdata OUT v(out) v(spk)", load=load, src="Vin in 0 pulse(0 0.1 5u 100n 100n 200u 400u)")
        tail = [r[1] for r in rows if r[0] > 90e-6]
        print(f"  small step, {name}: peak at amplifier {max(r[1] for r in rows) / 2.829:.2f}, at loudspeaker {max(r[2] for r in rows) / 2.829:.2f}; still moving after 90 us: {(max(tail) - min(tail)) * 1e3:.1f} mV")


SWEEP = (20, 50, 200, 500, 1e3, 2e3, 5e3, 1e4, 2e4)


def sweep(watts, ohms):
    """Distortion against frequency. Low frequencies run for 1.2 s, so that the capacitors settle."""
    one = lambda f: thd(math.sqrt(watts * ohms) / 28.29, f, load=f"RL spk 0 {ohms}", cycles=max(3, round(1.2 * f)) if f < 100 else 3)[0]
    return pool(one, SWEEP)


def t_sweep():
    for w, ld in ((1, 8), (100, 8), (100, 4)):
        print(f"  {w} W {ld} ohm:", [(int(f), round(x, 5)) for f, x in zip(SWEEP, sweep(w, ld))])


def t_trimmer():
    print("  idle current per pair, mA, against R15 (fixed part plus trimmer)")
    for r in (1000, 1200, 1400, 1580, 1800, 2200, 3000):
        print(f"  {r}: {vre(RBIAS=r) / .22 * 1e3:.0f}")


LEVELS = (0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 60, 100, 112, 118, 122, 126, 132)
NOISE = 27e-6                                # volts at the output, 20 Hz to 20 kHz, from t_response


def level():
    """Distortion at 1 kHz against power, with and without the noise in a 20 kHz bandwidth."""
    d = pool(lambda w: thd(math.sqrt(w * 8) / 28.29, 1e3)[0], LEVELS)
    return [(w, x, math.hypot(x, 100 * NOISE / math.sqrt(8 * w))) for w, x in zip(LEVELS, d)]


def t_level():
    print("  W into 8 ohm at 1 kHz, THD %, THD+N % (20 kHz bandwidth); rails 47.1 V")
    for r in level():
        print("  ", *(f"{x:.5g}" for x in r))


def t_band():
    """The same amplifier through different measuring bandwidths."""
    for f in (1e4, 2e4):
        _, h = thd(1, f)
        for b in (20e3, 80e3, 400e3):
            n = [x for k, x in enumerate(h[1:], 2) if k * f <= b]
            print(f"  {f / 1e3:.0f} kHz, 100 W, harmonics to {b / 1e3:.0f} kHz: {100 * math.sqrt(sum(x * x for x in n)) / h[0]:.5f} %")


def t_zout():
    """Output impedance, by driving 1 A of AC into the terminal."""
    for where, node in (("at the loudspeaker terminal", "spk"), ("before the coil", "out")):
        _, r = ng(QUICK, f"ac dec 20 20 20k\nwrdata OUT v({node})", load=f"RL spk 0 1meg\nIt 0 {node} dc 0 ac 1")
        for f in (20, 1e3, 2e4):
            x = min(r, key=lambda q: abs(math.log(q[0] / f)))
            z = abs(complex(x[1], x[2]))
            print(f"  {where}, {f:.0f} Hz: {z * 1e3:.2f} mohm, damping factor into 8 ohm {8 / z:.0f}")


def t_imd():
    """19 and 20 kHz, equal, with the same peak voltage as a 100 W sine."""
    a = math.sqrt(2) / 2
    _, rows = ng(FINE, "tran 25n 3m 0 25n\nwrdata OUT v(spk)", rail=FULL_RAIL, src=f"Vin in x sin(0 {a} 19000)\nVin2 x 0 sin(0 {a} 20000)")
    w, k = [], 0
    for m in range(16384):
        x = 2e-3 + 1e-3 * m / 16384
        while rows[k + 1][0] < x and k < len(rows) - 2:
            k += 1
        p, q = rows[k], rows[k + 1]
        w.append(p[1] + (x - p[0]) / (q[0] - p[0]) * (q[1] - p[1]))
    h = harmonics(settle(w), 60)
    ref = h[18] + h[19]
    print("  19 + 20 kHz, products in dB below both tones together, kHz:", {n: round(db(h[n - 1] / ref)) for n in (1, 2, 17, 18, 21, 22, 38, 39, 40)})


# --- Figures -------------------------------------------------------------

BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def text(x, y, s, a="start", fill="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none"{extra}>{s}</text>'


def path(pts, color, w=2.2):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body) + "\n</svg>")


def f_loop():
    x = lambda f: 60 + math.log10(f / 10) / 6 * 500
    y = lambda g: 200 - g * 1.7
    tab = [t for t in loop() if 10 <= t[0] <= 1e7]
    b = [f'<path d="M60 {y(g)}H560" opacity="0.25"/>' + text(52, y(g) + 4, f"{g} dB", "end") for g in (0, 20, 40, 60, 80)]
    b += [text(x(f), 262, s, "middle") + f'<path d="M{x(f):.0f} 40V240" opacity="0.12"/>' for f, s in ((10, "10 Hz"), (1e2, "100"), (1e3, "1 kHz"), (1e4, "10 kHz"), (1e5, "100 kHz"), (1e6, "1 MHz"), (1e7, "10 MHz"))]
    b.append(path([(x(f), max(20, min(245, y(db(a))))) for f, a in tab if y(db(a)) < 245], BLUE))
    fc, pm = crossover(tab)
    b.append(f'<circle cx="{x(fc):.0f}" cy="{y(0):.0f}" r="5" fill="{RED}" stroke="none"/>')
    b += [text(x(fc) + 10, y(0) - 10, f"{fc / 1e3:.0f} kHz, {pm:.0f}° of margin", fill=RED), text(60, 24, "Loop gain", extra=' font-weight="bold"')]
    frame(620, 270, "Simulated loop gain falling to one at 440 kHz", b)


def f_thd():
    x = lambda f: 70 + math.log10(f / 20) / 3 * 420
    y = lambda t: 40 + (-1.5 - math.log10(t)) / 2.5 * 210
    b = [f'<path d="M70 {y(t):.0f}H490" opacity="0.25"/>' + text(62, y(t) + 4, s, "end") for t, s in ((.01, "0.01%"), (.001, "0.001%"), (.0001, "0.0001%"))]
    b += [text(x(f), 268, s, "middle") + f'<path d="M{x(f):.0f} 40V250" opacity="0.12"/>' for f, s in ((20, "20 Hz"), (200, "200"), (2e3, "2 kHz"), (2e4, "20 kHz"))]
    for w, ld, c, lab, dy in ((100, 8, BLUE, "100 W into 8 Ω", 14), (100, 4, RED, "100 W into 4 Ω", -4), (1, 8, GREEN, "1 W into 8 Ω", 8)):
        pts = [(x(f), y(t)) for f, t in zip(SWEEP, sweep(w, ld))]
        b += [path(pts, c), text(pts[-1][0] + 8, pts[-1][1] + dy, lab, fill=c)]
    b.append(text(70, 24, "Distortion", extra=' font-weight="bold"'))
    frame(610, 278, "Simulated distortion against frequency at 1 and 100 watts", b)


def f_level():
    x = lambda w: 80 + (math.log10(w) + 2) / 4.3 * 420
    y = lambda d: 40 + (-1 - math.log10(d)) / 3 * 220
    r = [v for v in level() if v[1] < 1]
    b = [f'<path d="M80 {y(d):.0f}H500" opacity="0.25"/>' + text(72, y(d) + 4, s, "end") for d, s in ((.1, "0.1%"), (.01, "0.01%"), (.001, "0.001%"), (.0001, "0.0001%"))]
    b += [f'<path d="M{x(w):.0f} 40V260" opacity="0.12"/>' + text(x(w), 278, s, "middle") for w, s in ((.01, "10 mW"), (.1, "100 mW"), (1, "1 W"), (10, "10 W"), (100, "100 W"))]
    b += [path([(x(w), max(40, y(d))) for w, d, _ in r if d > 1e-4], BLUE), path([(x(w), max(40, y(d))) for w, _, d in r], RED)]
    b += [text(x(.05), y(.013), "THD+N: distortion and noise", fill=RED), text(x(3), y(.00018), "THD: distortion only", fill=BLUE), text(x(105), 30, "Clipping", "middle")]
    b.append(text(80, 24, "1 kHz into 8 Ω", extra=' font-weight="bold"'))
    frame(560, 288, "Predicted distortion and noise against power", b)


def f_short():
    b = []
    for k, (swap, title, c) in enumerate(((FIRST, "First attempt", RED), ((), "Final circuit", GREEN))):
        x0 = 60 + 280 * k
        w = short(.1, swap)
        x = lambda t: x0 + t / 1e-3 * 240
        y = lambda i: 210 - i / 40 * 160
        b += [f'<path d="M{x0} {y(i):.0f}h240" opacity="0.25"/>' + (text(52, y(i) + 4, f"{i} A", "end") if not k else "") for i in (0, 10, 20, 30, 40)]
        b += [text(x0, 34, title, fill=c, extra=' font-weight="bold"'), text(x0 + 120, 230, "One cycle, 1 ms", "middle")]
        b.append(path([(x(r[0] - 1e-3), y(max(r[1], r[2]))) for r in w[::3] if r[0] >= 1e-3], c, 1.2))
    frame(600, 240, "Simulated output-stage current into a short circuit, before and after changing the limiter", b)


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()["f_" + sys.argv[2]]()
        sys.exit()
    for k in (sys.argv[1:] or TESTS):
        print(k)
        TESTS[k]()
