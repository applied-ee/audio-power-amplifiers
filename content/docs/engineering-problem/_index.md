---
title: "🎯 The Engineering Problem"
weight: 1
bookCollapseSection: true
---

# The Engineering Problem

An audio power amplifier has a one-line specification: make the output look like the input, only bigger. Judging whether a design meets it takes considerably more than one line. "Bigger" has to be stated in volts, amps, and watts into a load that is not a resistor. "Looks like" has to be stated as distortion, noise, and bandwidth.

This part comes before any circuit on purpose. An architecture can only be called good or bad against a stated requirement, and most long-running amplifier arguments turn out to be about requirements nobody wrote down. The chapters here build the yardstick that the rest of the book measures with.

## Chapters

- **[What Makes It Hard?]({{< relref "what-makes-it-hard" >}})** — A one-sentence requirement, worked through to volts and amps, then complicated by reality.
- **[The Ideal Amplifier]({{< relref "the-ideal-amplifier" >}})** — The reference every real design is compared against: pure gain, infinite input impedance, zero output impedance.
- **[Understanding the Load]({{< relref "understanding-the-load" >}})** — What a loudspeaker actually presents to the amplifier, and why "8 Ω" is a label rather than a value.
- **[Understanding Distortion]({{< relref "understanding-distortion" >}})** — How a curved transfer function creates frequencies that were never in the input, and how each kind of curve leaves its own signature.
- **[Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}})** — What sets the quiet end of the amplifier's range, and which noise is physics and which is wiring.
- **[Negative Feedback]({{< relref "negative-feedback" >}})** — Trading surplus gain for accuracy, and the stability obligation that comes with the trade.
- **[Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}})** — Turning "sounds fine" into numbers that can be repeated and compared.
