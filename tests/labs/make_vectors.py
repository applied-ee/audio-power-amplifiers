#!/usr/bin/env python3
"""Reference values for the interactive labs, from the book's own Python models.

    python3 make_vectors.py            write vectors.json
    python3 make_vectors.py --check    fail if vectors.json no longer matches the models

The reference is CALCULATED, from the models in tools/. Agreement shows
that the JavaScript repeats the Python. It does not show that either is a real amplifier.
"""
import cmath
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for folder in ("architectures", "bias", "class-d", "distortion", "loudspeaker-load", "output-network", "power-supply", "protection", "sequencing"):
    sys.path.insert(0, os.path.join(HERE, "..", "..", "tools", folder))
import architecture_model as am         # noqa: E402
import bias_model as bm                 # noqa: E402
import distortion_model as dm           # noqa: E402
import load_model as lm                 # noqa: E402
import network_model as nm             # noqa: E402
import protection_model as pm           # noqa: E402
import sequencing_model as qm           # noqa: E402
import subsystems_model as cd           # noqa: E402
import supply_model as sm               # noqa: E402

POINTS = 12000                          # finer than the chapters use, so table error is small
STAGES = [(iq, 0.22, 8.0) for iq in (0, 0.01, 0.025, am.VT / 0.22, 0.5)] + [(0.1, 0.1, 4.0), (am.VT / 0.47, 0.47, 8.0)]


def sig(x, n=10):
    return float(f"{x:.{n}g}")


def follower():
    out = {"device": [], "stage": []}
    for re in (0.1, 0.22, 0.47):
        for w in (-1, 0, 0.3, 0.55, 0.6, 0.65, 0.8, 1.5, 2.5):
            out["device"].append({"w": w, "re": re, "i": sig(am.device(w, re))})
    for iq, re, load in STAGES:
        f = am.Follower(iq, POINTS, re, load, 2 + 40 / load * re)
        row = {"iq": sig(iq), "re": re, "load": load, "vbias": sig(2 * am.half_bias(iq, re), 14), "points": [], "sines": []}
        for v in (-40, -5, -0.7, -0.1, 0.02, 0.5, 1, 12, 39):
            row["points"].append({"vin": v, "out": sig(f.out(v)), "iN": sig(f.at(v, f.i_n)), "iP": sig(f.at(v, f.i_p))})
        for peak in (0.4, 1.264911064, 4, 12.64911064, 40):
            y = [f.out(peak * s) for s in am.SIN]
            power = sum(v * v for v in y) / load / am.N
            drawn = sum(f.at(peak * s, f.i_n) + f.at(peak * s, f.i_p) for s in am.SIN) * am.RAIL / am.N
            t = am.thd(f.out, peak)
            row["sines"].append({"peak": peak, "power": sig(power), "heat": sig(drawn - power), "thd": None if math.isnan(t) else sig(t)})
        out["stage"].append(row)
    return out


def clipping():
    """Harmonics 1 to 40 of a clipped sine wave: equal rails, then one low rail."""
    out = []
    for low, high in ((-45, 45), (-20, 20), (-45, 20)):
        curve = lambda x: max(low, min(high, dm.clip(45)(x)))
        for over in (0.1, 0.5, 1, 3, 6):
            peak = high * 10 ** (over / 20)
            h = dm.harmonics(curve, peak, 40)
            out.append({"low": low, "high": high, "over": over, "peak": sig(peak), "harmonics": [sig(v) for v in h], "thd60": sig(100 * dm.thd(curve, peak))})
    return out


def warming():
    """The output stage over minutes: each case is a list of (seconds, conditions)."""
    loud, ok = {"music": 40}, {}
    cases = [("shared", False, [(300, loud), (300, ok)]), ("shared", True, [(300, ok)]), ("device", False, [(180, loud), (120, ok)]),
             ("shared", False, [(120, ok), (400, {"contact": 0.0})]), ("shared", False, [(70, {"rcs": 3.0})]),
             ("shared", False, [(200, {"contact": 0.2, "music": 20}), (100, {"contact": 0.2, "trim": -0.1}), (60, {"power": False})])]
    out = []
    for kind, cold, parts in cases:
        s, rows = bm.Stage(kind, cold=cold), []
        for seconds, f in parts:
            for n in range(int(seconds / 0.05)):
                s.step(0.05, **f)
                if n % 200 == 199:
                    rows.append([sig(v) for v in (s.i, s.junc, s.case, s.sink, s.sense, s.loop(**{k: v for k, v in f.items() if k in ("music", "rcs", "contact")}))])
        out.append({"kind": kind, "cold": cold, "parts": [list(q) for q in parts], "rows": rows})
    return out


def guarding():
    """Loudspeaker impedance, limiter lines, safe area, and whole cycles under each limiter."""
    volts = [-45, -34.6, -20, -5, -0.3, 0, 0.3, 5, 20, 34.6, 44]
    out = {"speaker": [], "limits": {}, "safe": [], "cycles": []}
    for f in (20, 37, 55, 76, 200, 900, 2000, 11777, 20000):
        z = lm.loudspeaker(f)
        out["speaker"].append([f, sig(abs(z)), sig(math.degrees(cmath.phase(z)))])
    for kind in ("fixed", "slope", "marantz"):
        out["limits"][kind] = [[v, sig(pm.limiter(kind)(v))] for v in volts]
    for v in (3, 12, 35, 45, 58, 66, 91):
        out["safe"].append([v, sig(pm.warm(pm.dm.SOA_DC, v, 60)), sig(pm.warm(pm.dm.SOA_100MS, v, 60))])
    for kind, rail, peak in (("none", 45.0, 40), ("fixed", 45.0, 40), ("slope", 45.0, 40), ("marantz", 47.0, 34.6)):
        for z, d in ((8, 0), (4, 0), (4, 45), (4, 60), (4, -45), (6, -24), (3, 75)):
            rows = pm.drive(z, d, peak, pm.limiter(kind), rail)
            out["cycles"].append({"kind": kind, "rail": rail, "peak": peak, "ohms": z, "deg": d, "summary": [sig(v) for v in pm.summary(rows, rail)],
                                  "rows": [[sig(v) for v in r[1:4]] for r in rows[::60]]})
    return out


def rails():
    """Class B, G, and H: each case is a wave, a supply, and what comes out."""
    out = []
    one, two, follow, carver = {"kind": "one"}, {"kind": "two"}, {"kind": "tracking", "low": 10, "margin": 5}, {"kind": "two", "low": 40, "high": 74, "margin": 3.5}
    for wave, period, peak, how in (("sine", 1e-3, 4, one), ("sine", 1e-3, 28.3, two), ("sine", 1e-3, 40, follow), ("sine", 1e-3, 56.6, carver), ("sine", 5e-5, 56.6, dict(carver, delay=2e-6)),
                                    ("sine", 5e-5, 40, dict(follow, delay=3.3e-6)), ("sine", 1e-3, 50, dict(two, fault="missing")), ("sine", 1e-3, 30, dict(carver, fault="stuck")),
                                    ("music", 0.1, 40, two), ("music", 0.1, 40, follow), ("music", 0.1, 56.6, dict(carver, delay=2e-5))):
        w = [peak * v for v in (am.musical(2048) if wave == "music" else am.SIN)]
        rows = am.supply(w, period, **how)
        out.append({"wave": wave, "period": period, "peak": peak, "how": how, "summary": [sig(v) for v in am.supply_summary(rows, w)], "rows": [[sig(v) for v in r] for r in rows[::64]]})
    return out


def feeding():
    """The supply in steady state: a summary, and all rows at a few instants."""
    trs, out = {"T160": sm.T160, "T300": sm.T300, "T300HI": sm.T300HI}, []
    for tr, peak, freq, how in (("T160", 40, 1000, {}), ("T160", 40, 20, dict(cap=2.2e-3)), ("T300", 40, 100, dict(ohms=4)), ("T300HI", 40, 1000, dict(channels=2, mains=.9)),
                                ("T300HI", 0, 1000, dict(mains=1.1)), ("T160", 20, 1000, dict(fault="diode")), ("T160", 40, 40, dict(fault="old"))):
        rows = sm.window(trs[tr], peak, freq, **how)
        out.append({"tr": tr, "peak": peak, "freq": freq, "how": how, "summary": [sig(v) for v in sm.window_summary(rows, trs[tr], how.get("ohms", 8))], "rows": [[sig(v) for v in r] for r in rows[::250]]})
    return out


def starting():
    """Switch-on, switch-off, and off and on again."""
    peak, zero, out = math.pi / 2, 0.0, []
    for events, seconds, how in (([(0, True, peak), (1.2, False, zero)], 2.4, dict(delay=.5, load=.5)), ([(0, True, zero)], .8, dict(resistor=10, bypass=.1, cap=22e-3)),
                                 ([(0, True, peak)], .8, dict(resistor=47, stuck=True, load=1.59, feedback=1e-3)),
                                 ([(0, True, peak), (1, False, zero)], 2.4, dict(delay=.3, cue="own", hold=1e-3, load=1)), ([(0, True, 1.0), (.8, False, zero)], 2.6, dict(delay=.3, cue="rails", load=.3)),
                                 ([(0, True, peak), (1, False, zero), (1.7, True, peak)], 2.4, dict(delay=.5, quick=False, load=1))):
        q, rows = qm.play(events, seconds, **how)
        out.append({"events": events, "seconds": seconds, "how": how, "end": [sig(v) for v in (q.first, q.second, q.joules, q.heard, q.loose)], "rows": [[v if v is None or isinstance(v, bool) else sig(v) for v in r] for r in rows]})
    return out


def looping():
    """The feedback loop: gain at a few frequencies, the margin, the step response if stable, and the oscillation if not."""
    nets = {"none": dict(coil=0, zob=None), "zobel": dict(coil=0), "full": {}, "bare": dict(rd=None), "marantz": dict(rd=2.2),
            "onkyo": dict(coil=.8e-6, rd=None, zob=(8, .047e-6), after=True), "carver": dict(coil=0, zob=(5, .094e-6))}
    out = []
    for net, c, r, cl, pole in (("none", 89, 8, 0, 2), ("none", 5, 8, 0, 2), ("none", 0, 8, 0, 2), ("none", 89, 8, .47, 2), ("zobel", 89, 8, .47, 2), ("zobel", 89, 0, 1, 2), ("full", 22, 8, 0, 2), ("full", 89, 8, 2, 1),
                                ("full", "two", 8, 0, 2), ("full", "two", 4, .1, .5), ("bare", 89, 0, .1, 2), ("bare", 89, 8, 2, 2), ("marantz", 89, 8, .47, 2), ("onkyo", 89, 0, .1, 2), ("carver", 89, 8, .1, 2)):
        k = dict(nets[net], r=r, c=cl * 1e-6, p_out=pole * 1e6, comp=dict(tee=nm.cm.TEE) if c == "two" else dict(cc=c * 1e-12))
        gains, grow = [nm.loop(f, **k) for f in (1e3, 2e4, 3e5, 1e6, 7e6)], nm.growing(**k)
        out.append({"net": net, "comp": "two" if c == "two" else "miller" if c else "none", "cc": 89 if c == "two" else c, "r": r, "c": cl, "pole": pole,
                    "gain": [[sig(g.real), sig(g.imag)] for g in gains], "margin": [sig(v) for v in nm.margin(**k)],
                    "growing": [sig(v, 8) for v in grow] if grow else None, "step": None if grow else [sig(v) for v in nm.step([t * 1e-6 for t in (.5, 1, 2, 4, 8, 16)], n=12000, **k)]})
    return out


def switching():
    """The Class D stage: every switching edge, a few of them kept, and the harmonics at the switching node."""
    out = []
    for peak, f0, how in ((20, 1000, {}), (40, 1000, dict(dead=0)), (12, 1000, dict(dead=40e-9, fsw=200e3, load=4)), (30, 20e3, dict(fsw=200e3)), (40, 10e3, dict(fsw=800e3, dead=40e-9, load=16)),
                          (28.6, 200, dict(res=1e-4)), (0, 1000, {})):
        rows, top = cd.bridge(peak, f0, **how), min(19, int(20e3 / f0))
        out.append({"peak": peak, "f0": f0, "how": how, "heat": sig(cd.stage_heat(peak, how.get("load", 8), how.get("fsw", 400e3))),
                    "harmonics": [sig(v) for v in cd.node_harmonics(rows, f0, top)], "rows": [[sig(v) for v in r] for r in rows[::max(1, len(rows) // 25)]]})
    return out


def close(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(map(close, a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=1e-7, abs_tol=1e-9)
    return a == b


if __name__ == "__main__":
    path = os.path.join(HERE, "vectors.json")
    data = {"rail": am.RAIL, "follower": follower(), "clipping": clipping(), "warming": warming(), "guarding": guarding(), "rails": rails(), "looping": looping(), "feeding": feeding(), "starting": json.loads(json.dumps(starting())), "switching": switching()}
    if "--check" in sys.argv:
        if not close(data, json.load(open(path))):
            sys.exit("vectors.json is out of date: the Python model changed. Run make_vectors.py and review the difference.")
        print("vectors.json matches the Python models")
    else:
        with open(path, "w") as f:
            json.dump(data, f, indent=1)
            f.write("\n")
