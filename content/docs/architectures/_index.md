---
title: "🏛️ Amplifier Architectures"
weight: 2
bookCollapseSection: true
---

# Amplifier Architectures

The amplifier classes are often presented as a ranking. They are better understood as different answers to one question: **how much heat is acceptable in exchange for how much linearity?** Class A pays in heat to keep its devices conducting all the time. Class B saves the heat and pays at the crossover. Class AB splits the difference, Classes G and H attack the supply voltage instead, and Class D stops operating its output devices linearly at all.

To keep the comparison fair, these chapters use the same kinds of diagram, the same equations, and the same calculated conditions for each architecture: 100 W into 8 Ω from ±45 V rails. Differences between pages should then be differences between the amplifiers, not between the ways they were described.

The *EE Notebook* section *Audio & Signal Processing → Power Amplifier Evolution* tells the short version of this story. This part goes deeper into each stop.

## Chapters

- **[Class A]({{< relref "class-a" >}})** — Output devices that never turn off: the simplest route to linearity, and the most expensive in heat.
- **[Class B]({{< relref "class-b" >}})** — Two devices, half the waveform each, and the gap where they hand over.
- **[Class AB]({{< relref "class-ab" >}})** — A small standing current that hides the handover, and has to be held steady as everything warms up.
- **[Class D]({{< relref "class-d" >}})** — Output devices used as switches, with the audio carried in the timing and recovered by a filter.
- **[Class G and H]({{< relref "class-g-and-h" >}})** — Keeping a linear output stage but wasting less voltage across it.
- **[Alternative Architectures]({{< relref "alternative-architectures" >}})** — Approaches outside the solid-state mainstream, and what each one was trying to fix.
- **[Comparing Architectures]({{< relref "comparing-architectures" >}})** — The classes side by side, judged against stated requirements rather than reputation.
