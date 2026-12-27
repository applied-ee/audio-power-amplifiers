---
title: "🔧 Real-World Engineering"
weight: 4
bookCollapseSection: true
---

# Real-World Engineering

There is a considerable difference between a circuit that works in SPICE and one that works reliably on a workbench. The simulator's ground is one perfect node, its transistors all sit at the same temperature, and nobody ever shorts its speaker leads. A real amplifier has none of those advantages.

This part covers what the schematic leaves out: where the heat goes, where the current returns, what happens in the first and last half second of operation, and how the amplifier behaves when something breaks. These are common reasons a correct circuit makes a poor amplifier, and they account for much of what arrives on a repair bench.

**Read [Electrical Safety]({{< relref "electrical-safety" >}}) before working on a mains-powered amplifier.** It covers mains voltage, stored charge, and how to make an amplifier safe to touch. It is general information, not a substitute for training.

## Chapters

- **[Thermal Engineering]({{< relref "thermal-engineering" >}})** — Following each watt from the junction to the air, and finding what limits it on the way.
- **[Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}})** — Why two points both labelled "ground" are at different voltages, and how that becomes hum and distortion.
- **[PCB Design]({{< relref "pcb-design" >}})** — The layout as part of the circuit: amps and microvolts sharing one board.
- **[Electromagnetic Compatibility]({{< relref "electromagnetic-compatibility" >}})** — Keeping interference out of the amplifier, and the amplifier's own interference in.
- **[Protection Circuits]({{< relref "protection-circuits" >}})** — Making sure one failure does not cause the next, especially when the next is the loudspeaker.
- **[Power Sequencing]({{< relref "power-sequencing" >}})** — Getting from off to on and back without a thump, a blown fuse, or a stressed rectifier.
- **[Reliability and Component Selection]({{< relref "reliability-and-component-selection" >}})** — Choosing parts for the tenth year rather than the first power-up.
- **[Electrical Safety]({{< relref "electrical-safety" >}})** — The hazards that do not depend on whether the amplifier works: mains, and charge that outlasts the power switch.
