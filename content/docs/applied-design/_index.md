---
title: "🧪 Applied Design & Experimentation"
weight: 5
bookCollapseSection: true
---

# Applied Design & Experimentation

This is where the earlier parts have to agree with each other. A design begins as a set of requirements, becomes a simulation, then a circuit on the bench, and finally a set of measurements that either match the prediction or do not. The mismatches are the most instructive part, and these chapters keep them in view.

Three reference designs anchor the work: a low-power Class A amplifier, a discrete 50–100 W Class AB amplifier, and a switching Class D amplifier. Around them sit the skills that apply equally to an amplifier built last week and one built decades ago: setting up a bench, powering up safely, isolating a fault, and reading someone else's schematic for the decisions behind it.

Schematics, simulations, and measurement data that support these pages live alongside the book in the repository.

## Chapters

- **[The Amplifier Workbench]({{< relref "the-amplifier-workbench" >}})** — The instruments and fixtures amplifier work needs, and what each one can and cannot reveal.
- **[Modeling and Simulation]({{< relref "modeling-and-simulation" >}})** — Getting trustworthy answers from SPICE, and recognizing the untrustworthy ones.
- **[Designing a Class A Amplifier]({{< relref "designing-a-class-a-amplifier" >}})** — A complete low-power reference design, from requirements to measurements.
- **[Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}})** — The central project: a complete discrete amplifier in the 50–100 W range.
- **[Designing a Class D Amplifier]({{< relref "designing-a-class-d-amplifier" >}})** — A complete switching reference design, where layout and timing matter as much as topology.
- **[Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}})** — First power for a new build and first power after a repair are the same procedure. This page also gathers the failure modes from each subsystem into one diagnostic path.
- **[Performance Characterization]({{< relref "performance-characterization" >}})** — Measuring a finished amplifier well enough that someone else could get the same answer.
- **[Reverse Engineering Commercial Amplifiers]({{< relref "reverse-engineering-commercial-amplifiers" >}})** — Reading production schematics for the constraints and compromises that shaped them.
- **[The Engineering Trade-offs]({{< relref "the-engineering-trade-offs" >}})** — Returning to the opening requirement with measured results in hand.
