#!/usr/bin/env python3
"""Solves the fault-finding circuit in ngspice, as an independent check on models/faults.js.

The netlist, with each fault, comes from the JavaScript model. The equations and the solver are
ngspice's own. Needs node, and ngspice (set NGSPICE to its path). Run it again only when the netlist,
the device values, or the list of faults changes. The result, fault_reference.json, is SIMULATED.

    python3 tests/labs/make_fault_reference.py
"""
import itertools
import json
import math
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
NG = os.environ.get("NGSPICE", "ngspice")
JS = """const M = require(process.argv[1]), PROBES = JSON.parse(process.argv[3]), J = require(process.argv[2]);
// 10 M from every node to ground, so that no node floats
const loaded = (M, f) => { const c = M.build(f, true); [...new Set([...c.r, ...c.d].flatMap((x) => x.slice(1, 3)))].filter((n) => n !== "0").forEach((n) => c.r.push(["leak", n, "0", 1e7])); return c; };
const all = [null, ...J.JOBS].map((f) => ({ fault: f && { part: f.part, how: f.how }, on: loaded(M, f), off: M.build(f, false), guess: M.solve(loaded(M, f)), cold: PROBES.map((p) => M.probe(f, ...p)) }));
console.log(JSON.stringify({ all, kinds: M.KINDS }));"""


STRICT = "reltol=1e-7 abstol=1e-13 vntol=1e-9"


def deck(c, kinds, guess=None, probe=None, tight=STRICT):
    out = ["* one fault"]
    for k, (name, a, b, ohms) in enumerate(c["r"]):
        out.append(f"R{k} {a} {b} {ohms!r}")
    for k, (name, a, b, i, n, off) in enumerate(c["d"]):
        out += [f".model DM{k} d(is={i!r} n={n})", f"D{k} {a} dx{k} DM{k}", f"VD{k} dx{k} {b} {off}"]
    for k, (name, col, base, e, kind) in enumerate(c["q"]):
        out.append(f"Q{k} {col} {base} {e} {kind}")
    for k, (name, a, b, v) in enumerate(c["v"]):
        out.append(f"VS{k} {a} {b} {v}")
    if probe:
        out += [f"Rmeter meter {probe[0]} 3000", f"Vmeter meter {probe[1]} 3"]
    for name, k in kinds.items():
        out.append(f".model {name} {'npn' if k['sign'] > 0 else 'pnp'}(is={k['is']!r} bf={k['bf']} br={k['br']} vaf={k['va']})")
    if guess:                                        # a start only: ngspice still has to satisfy its own equations
        out.append(".nodeset " + " ".join(f"v({n})={v!r}" for n, v in guess.items() if n not in ("0", "ok"))
                   + "".join(f" v(dx{k})={guess[b] + off!r}" for k, (_, a, b, i, n, off) in enumerate(c["d"])))
    nodes = sorted({n for r in c["r"] + c["d"] for n in r[1:3]} - {"0"})
    out += [f".options {tight} gmin=1e-12 temp=27 itl1=2000", ".control", "op", *(f"print v({n})" for n in nodes), "quit", ".endc", ".end"]
    return "\n".join(out) + "\n"


def solve(text):
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "d.cir")
        with open(f, "w") as h:
            h.write(text)
        r = subprocess.run([NG, "-b", f], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    v = {}
    for line in r.stdout.splitlines():
        if line.startswith("v(") and " = " in line:
            k, x = line.split(" = ")
            v[k[2:-1]] = float(x)
    return v if "out" in v and all(math.isfinite(x) for x in v.values()) else None      # it did not converge


PROBES = (("vp", "vn"), ("b7", "e7"), ("bd1", "ed1"), ("led", "vn"), ("eo1", "out"), ("vp", "out"))

if __name__ == "__main__":
    models = os.path.join(HERE, "..", "..", "assets", "js", "lab", "models")
    d = json.loads(subprocess.run(["node", "-e", JS, os.path.join(models, "faults.js"), os.path.join(models, "jobs.js"), json.dumps(PROBES)], capture_output=True, text=True, check=True).stdout)
    sig = lambda x: float(f"{x:.7g}")

    def answers(c, guess, probe=None):
        """Up to four attempts, because ngspice does not always converge. Strict and unaided comes first."""
        tries = (deck(c, d["kinds"], g, probe, tight) for tight in (STRICT, "") for g in (None, guess))
        good = (v for v in map(solve, tries) if v)
        return list(itertools.islice(good, 1)) if probe else list(good)

    def one(j):
        found = answers(j["on"], j["guess"])
        if not found:
            raise RuntimeError(f"ngspice found no answer for {j['fault']}")
        near = min(found, key=lambda v: max(abs(v[n] - j["guess"][n]) for n in v))      # a circuit can have two states
        tests = []
        for p, guess in zip(PROBES, j["cold"]):
            got = answers(j["off"], guess, p)
            tests.append([*p, sig(got[0][p[0]] - got[0][p[1]]) if got else None])
        spread = max(abs(v[n] - near[n]) for v in found for n in v)
        return {"fault": j["fault"], "volts": {n: sig(v) for n, v in near.items()}, "tests": tests}, spread
    with ThreadPoolExecutor(4) as pool:
        done = list(pool.map(one, d["all"]))
    for r, spread in done:
        if spread > 0.01:
            print("different starts gave different answers:", r["fault"], f"{spread:.3g} V")
        if any(v is None for *_, v in r["tests"]):
            print("a diode test did not converge:", r["fault"])
    with open(os.path.join(HERE, "fault_reference.json"), "w") as f:
        json.dump([r for r, _ in done], f, indent=0)
        f.write("\n")
    print(len(done), "circuits solved")
