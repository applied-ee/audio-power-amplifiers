---
title: "🔬 Anatomy of a Power Amplifier"
weight: 3
bookCollapseSection: true
---

# Anatomy of a Power Amplifier

Open a conventional solid-state amplifier and the schematic looks like a crowd of transistors. It is really a short chain of stages, each with one job: compare the input with the output, turn the error into a voltage swing, and supply the current to back it up. Around that chain sit the supply, the bias control, the compensation, and the feedback path that ties the ends together.

Knowing those boundaries serves design and repair equally. A designer can work on one stage at a time against its own requirements. A repairer can ask which stage has stopped doing its job, and what voltage should be sitting at its output if it had not.

{{< graphviz >}}
digraph anatomy {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  "Input stage" -> "VAS" -> "Driver" -> "Output stage" -> "Output network" -> "Load";
  "Bias network" -> "Driver" [style=dashed];
  "Output stage" -> "Feedback network" [constraint=false];
  "Feedback network" -> "Input stage" [constraint=false];
}
{{< /graphviz >}}

Every page in this part follows the same nine sections, from the engineering problem through simulation and measurement to failure modes and references, so that any two subsystems can be compared directly.

## Chapters

- **[Power Supplies]({{< relref "power-supplies" >}})** — Turning mains into rails that hold up under load. The audio output is this supply, metered out by the output devices.
- **[Semiconductor Devices]({{< relref "semiconductor-devices" >}})** — The parts everything else is built from, seen through the characteristics that matter to an amplifier.
- **[Input Stage]({{< relref "input-stage" >}})** — Subtracting the feedback from the input and producing a clean error signal.
- **[Current Sources and Mirrors]({{< relref "current-sources-and-mirrors" >}})** — The small supporting circuits that hold operating points still and let gain stages reach their potential.
- **[Voltage Amplification Stage (VAS)]({{< relref "voltage-amplification-stage" >}})** — Where a small error current becomes nearly the full output voltage swing.
- **[Bias Networks]({{< relref "bias-networks" >}})** — Setting the output stage's standing current, and keeping it set while the heatsink temperature moves.
- **[Driver Stage]({{< relref "driver-stage" >}})** — Standing between a voltage stage that cannot supply current and an output stage that demands it.
- **[Output Stage]({{< relref "output-stage" >}})** — Delivering amps to the load while adding as little of its own character as possible.
- **[Frequency Compensation]({{< relref "frequency-compensation" >}})** — Shaping the loop so that feedback corrects errors instead of sustaining an oscillation.
- **[Feedback Networks]({{< relref "feedback-networks" >}})** — The few passive parts that set the gain and hold the output at zero volts DC.
- **[Output Networks]({{< relref "output-networks" >}})** — The last few components before the terminals, there to keep awkward loads from upsetting the loop.
- **[Class D Subsystems]({{< relref "class-d-subsystems" >}})** — The blocks a switching amplifier uses in place of the linear chain.
