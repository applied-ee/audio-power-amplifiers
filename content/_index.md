---
title: "Audio Power Amplifiers"
type: docs
---

<div class="landing-hero">
<h1>Audio Power Amplifiers</h1>
</div>

*An Applied Electrical Engineering Perspective*

The task is deceptively simple: reproduce an input waveform at a higher power level. Everything that makes it difficult is where the interesting electrical engineering lives. The load is not a resistor, the transistors are not linear, the supply is not constant, and the whole assembly is trying to heat itself out of adjustment.

This notebook is an engineering exploration rather than a collection of schematics or a service guide. Three real amplifiers carry it: the Marantz 2275 as the baseline, the Onkyo A-8170 as the main case study, and the Carver M-500t where convention is set aside. One principle runs through it:

> **Derive why a circuit works, simulate it, build it, measure it, and investigate why the measurements sometimes disagree with theory.**

It serves two kinds of work. Designing an amplifier means knowing why each stage exists and what it costs. Repairing one means knowing what each stage should be doing, so that the one that has stopped can be found. The understanding is the same; only the starting point differs.

**What lives here:**

- **The requirement before the circuit** — What an amplifier must do, in numbers, and how to tell whether it does.
- **Architectures on equal terms** — Classes A, B, AB, D, G, and H compared under the same conditions rather than by reputation.
- **One subsystem at a time** — Each stage with its own purpose, mathematics, alternatives, and failure modes.
- **What the schematic leaves out** — Heat, grounding, layout, protection, and safety.
- **Labelled evidence** — Calculated, simulated, and measured results are kept distinct.

## The Signal Path

Most conventional linear solid-state amplifiers share the same skeleton. Much of this book is a closer look at one of these boxes, or at the space between them.

{{< graphviz >}}
digraph amp {
  bgcolor="transparent";
  rankdir=TB;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  "Input stage" -> "Voltage amplification stage" -> "Driver" -> "Output stage" -> "Loudspeaker";
  "Output stage" -> "Global negative feedback" [constraint=false];
  "Global negative feedback" -> "Input stage" [constraint=false];
  "Bias control" -> "Driver" [style=dashed];
  "Power supply" -> "Output stage" [style=dashed];
}
{{< /graphviz >}}

## How It's Organized

Start with [What Makes It Hard?]({{< relref "/docs/engineering-problem/what-makes-it-hard" >}}), which gives nearly every later chapter its reason to exist.

Before opening any amplifier, read [Electrical Safety]({{< relref "/docs/real-world/electrical-safety" >}}), then [Bring-Up and Troubleshooting]({{< relref "/docs/applied-design/bring-up-and-troubleshooting" >}}).

<div class="section-cards">

<div class="section-card">

### [The Engineering Problem]({{< relref "/docs/engineering-problem" >}})

The requirement, the load, distortion, noise, feedback, and measurement: an objective basis for judging a design before any architecture is introduced.

</div>

<div class="section-card">

### [Amplifier Architectures]({{< relref "/docs/architectures" >}})

Class A through Class H and the less-travelled alternatives, compared as different trades between heat, linearity, and complexity.

</div>

<div class="section-card">

### [Anatomy of a Power Amplifier]({{< relref "/docs/anatomy" >}})

The amplifier taken apart into subsystems, each with its own requirements, constraints, and failure modes.

</div>

<div class="section-card">

### [Real-World Engineering]({{< relref "/docs/real-world" >}})

Thermal design, grounding, layout, EMC, protection, reliability, and safety: the distance between working in SPICE and working on the bench.

</div>

<div class="section-card">

### [Applied Design & Experimentation]({{< relref "/docs/applied-design" >}})

The workbench, simulation, three reference designs, bring-up, troubleshooting, and learning from commercial amplifiers.

</div>

<div class="section-card">

### [Appendices]({{< relref "/docs/appendices" >}})

Equations, level conversions, datasheet reading, SPICE models, measurement standards, and further reading.

</div>

<div class="section-card">

### [Glossary]({{< relref "/docs/glossary" >}})

Terms and definitions used throughout this notebook. Hover over any highlighted term to see its definition inline.

</div>

</div>
