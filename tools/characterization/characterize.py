#!/usr/bin/env python3
"""Uncertainty sums and result checking for "Performance Characterization".

    python3 characterize.py budget          the page's calculated tables
    python3 characterize.py check FILE.csv  compare readings with limits and predictions
    python3 characterize.py --figure drift  the drift figure

FILE.csv is a filled copy of measurements/template/class-ab-plan.csv. Several readings
of one quantity go in one cell, separated by semicolons. Standard library only.
"""
import csv
import math
import statistics
import sys


def combine(parts):
    """parts: (name, limit in percent, sensitivity). A limit is taken as rectangular."""
    rows = [(n, lim, s, lim / math.sqrt(3) * s) for n, lim, s in parts]
    return rows, math.sqrt(sum(r[3] ** 2 for r in rows))


POWER = (("Voltmeter at 1 kHz", 1.0, 2), ("Load resistance, cold", 0.5, 1), ("Load warming up", 1.0, 1), ("Setting the level", 0.3, 2))


def budget():
    rows, u = combine(POWER)
    print("Power, 100 W:")
    for n, lim, s, c in rows:
        print(f"  {n:24} limit {lim} %, counts {s} x, standard uncertainty {c:.2f} %")
    print(f"  combined {u:.2f} %, expanded (k = 2) {2 * u:.1f} %")
    print("Output impedance of 12.9 milliohm, 8 ohm load:")
    d = 1 - 8 / 8.0129
    print(f"  subtraction: the output changes by {100 * d:.3f} %, or {10e3 * d:.1f} mV in 10 V; a 0.1 % error in the ratio is {100 * .001 / d:.0f} % of the answer")
    print(f"  1 A driven in: {12.9:.1f} mV to read directly; 2 % errors in volts and amps give {math.hypot(2, 2):.1f} %")
    print("Bench distortion floor, same harmonics, unknown phase: possible reading for a true value of 1")
    for r in (0.1, 0.3, 0.5, 1, 2):
        print(f"  floor {r} x: {abs(1 - r):.1f} to {1 + r:.1f}")
    print("Smallest difference worth believing, in units of the scatter of one reading (two sets of n, k = 2):")
    print("  ", {n: round(2 * math.sqrt(2 / n), 1) for n in (1, 2, 4, 8, 16)})


def verdict(value, u, low, high):
    if (low is None or value - u >= low) and (high is None or value + u <= high):
        return "MEETS LIMIT"
    if (low is not None and value + u < low) or (high is not None and value - u > high):
        return "FAILS LIMIT"
    return "NOT PROVEN"


def check(path):
    num = lambda s: float(s) if s and s.strip() else None
    done = 0
    for row in csv.DictReader(l for l in open(path, encoding="utf-8") if not l.startswith("#")):
        r = [float(x) for x in row["readings"].split(";") if x.strip()]
        if not r:
            print(f"{row['id']:4} {row['test']:44} no reading")
            continue
        done += 1
        m = statistics.fmean(r)
        scatter = 2 * statistics.stdev(r) / math.sqrt(len(r)) if len(r) > 1 else 0
        if num(row["uncertainty_pct"]) is None:
            print(f"{row['id']:4} {row['test']:44} {m:.4g} {row['unit']}   uncertainty missing, so no verdict")
            continue
        u = math.hypot(abs(m) * num(row["uncertainty_pct"]) / 100, scatter)
        low, high = num(row["low"]), num(row["high"])
        v = verdict(m, u, low, high) if (low, high) != (None, None) else "no limit"
        p = num(row["predicted"])
        note = f"predicted {p:g}: " + ("agrees" if abs(m - p) <= u else f"{100 * (m - p) / p:+.0f} %" if p else f"off by {m - p:.3g}") if p is not None else ""
        print(f"{row['id']:4} {row['test']:44} {m:.4g} +/- {u:.2g} {row['unit']}   {v}   {note}")
    print(f"{done} tests have readings")


def figure_drift():
    """Two identical amplifiers, while the bench drifts steadily."""
    B, R, G = "#2563eb", "#dc2626", "#16a34a"
    print('<svg viewBox="0 0 600 220" width="600" role="img" aria-label="Readings of two identical amplifiers in two orders while the bench drifts" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    for x0, order, title, col, note in ((30, "AABB", "A, A, B, B", R, "B looks better. It is not."), (330, "ABBA", "A, B, B, A", G, "The averages agree.")):
        y = lambda k: 70 + 22 * k
        print(f'<text x="{x0}" y="24" fill="{col}" stroke="none" font-weight="bold">{title}</text><path d="M{x0} 60L{x0 + 240} 148" stroke-dasharray="4 4" opacity="0.5"/>')
        for k, c in enumerate(order):
            fill = B if c == "A" else "#ea580c"
            print(f'<circle cx="{x0 + 27 + 60 * k}" cy="{y(k)}" r="11" fill="{fill}" stroke="none"/><text x="{x0 + 27 + 60 * k}" y="{y(k) + 4}" text-anchor="middle" fill="#ffffff" stroke="none">{c}</text>')
        for c, fill, dy in (("A", B, 0), ("B", "#ea580c", 0)):
            m = statistics.fmean(y(k) for k, q in enumerate(order) if q == c)
            off = 4 if order == "ABBA" and c == "B" else 0
            print(f'<path d="M{x0} {m + off}H{x0 + 240}" stroke="{fill}" stroke-width="2" opacity="0.8"/>')
        print(f'<path d="M{x0} 40V170H{x0 + 240}"/><text x="{x0 + 120}" y="188" text-anchor="middle" fill="currentColor" stroke="none">Time</text><text x="{x0 + 120}" y="210" text-anchor="middle" fill="{col}" stroke="none">{note}</text>')
    print("</svg>")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"] and len(a) == 2:
        check(a[1])
    elif a == ["--figure", "drift"]:
        figure_drift()
    else:
        budget()
