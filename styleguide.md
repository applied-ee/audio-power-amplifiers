# Content Style Guide

This document defines the structure, terminology, and intent of pages in *Audio Power Amplifiers*. Its purpose is consistency — not just in formatting, but in how readers develop **applied reasoning** about amplifiers, whether designing one or repairing one.

The goal is that after reading a handful of pages, a reader subconsciously knows:
- where to find why a circuit exists and how it works
- where to look for the tradeoffs and failure modes
- which numbers were calculated, which were simulated, and which were measured

---

## Page Levels

- **L0** — Parts of the book (e.g. *Anatomy of a Power Amplifier*). The directory's `_index.md`.
- **L1** — Chapters: individual concepts, architectures, or subsystems (e.g. *Bias Networks*). Leaf pages.

If a chapter outgrows a single page, it becomes a directory with its own `_index.md` and child pages.

---

## L0 Pages (Part Overviews)

**Purpose:** Orient the reader. Explain what question this part answers and why it sits where it does.

**Tone:** High-level, conceptual, motivating.

**Characteristics:**
- No equations and no step-by-step procedures
- At most one block diagram
- Ends with a list of chapters, each with a one-line description

---

## Chapter Pages — Subsystems (`anatomy/`)

Every chapter in *Anatomy of a Power Amplifier* uses the same nine `##` sections, in this order:

| Section | Question it answers |
|---------|---------------------|
| The Engineering Problem | Why does this subsystem exist? |
| Theory of Operation | What physical principles govern it? |
| Mathematical Model | How is its behavior quantified? |
| Circuit Topologies | What design alternatives exist? |
| Design Trade-offs | Why choose one over another? |
| Simulation | Can the expected behavior be reproduced? |
| Experimental Validation | Does the physical circuit behave as predicted? |
| Failure Modes | What happens when assumptions break down? |
| References | Where is there more to learn? |

A section with nothing to report yet says so plainly. It is not removed, and it is not filled with invented results.

---

## Chapter Pages — Everything Else

Pages outside `anatomy/` are organized by **their own subject, not a fixed template**. Use `##` sections that follow the natural arc of the topic. Simulation, measurement, and failure modes appear where they help.

- **Lead a bulleted point with a bold phrase** capturing its key idea, then the explanation: `- **Bold lead-in** — the rest.` Prefer flowing prose unless a list genuinely helps.
- **Keep a paragraph to one idea.**

---

## Repair Runs Throughout

Repair is not a separate part of the book. It lives in the failure modes of each subsystem. Each failure mode gives:

1. **The symptom** — what is seen, heard, or smelled
2. **The likely cause** — and why that cause produces that symptom
3. **What to measure** — where, under what conditions, and what a healthy reading looks like

*Bring-Up and Troubleshooting* gathers these into one diagnostic path. A symptom suggests where to measure; it is never presented as a diagnosis by itself.

---

## Safety

Any page involving mains voltage, reservoir capacitors, or measurement on live circuits states the hazard **next to the step it applies to**, not only at the top or bottom of the page. Use a blockquote with a bold lead-in:

```markdown
> **Hazard:** The reservoir capacitors can hold a dangerous charge after the power is disconnected. Discharge them through a suitable resistor and confirm with a meter.
```

---

## Evidence

Every number has a source, and the page says which kind:

- **Calculated** — show or link the derivation and state the idealizations
- **Simulated** — name the simulator and link the files in `simulations/`
- **Measured** — name the instrument, load, and conditions, and link the data in `measurements/`
- **Published** — cite the datasheet, paper, or book

Never present a simulated or expected result as a measurement. When theory and measurement disagree, keep both and investigate the difference.

---

## Narrative Voice

Use a neutral, observation-oriented voice. Avoid first-person and second-person phrasing (*I*, *we*, *you*, *your*) in body pages. The signed preface is the one deliberate exception.

**Preferred framing:**
- "In practice…"
- "This shows up as…"
- "A common approach is…"

**Avoid:**
- "When you see…"
- "We can tell that…"
- "I've found that…"

---

## Consistent Terminology

Use the same name for the same idea across pages, and prefer the term the glossary defines so that tooltip linking works. In particular: *voltage amplification stage (VAS)*, *quiescent current*, *VBE multiplier*, *output stage*.

Avoid audiophile adjectives (*warm*, *fast*, *musical*) unless the page is connecting one to something measurable.

---

## Examples and Numbers

> **If an example uses realistic values and teaches scale, keep it.
> If it only restates a definition, generalize it.**

Where it fits, reuse the book's running example so chapters build on each other: **1 V RMS in, 100 W into 8 Ω, ±45 V rails.**

---

## The Three Case Studies

Present the general principle first, then the real amplifiers in this order:

1. **Marantz 2275** — the baseline: the older design, and the starting point for comparison. Its circuit is not always the simplest
2. **Onkyo A-8170** — the main case study, showing the stage refined
3. **Carver M-500t** — only where it departs from convention

Leave out a comparison that teaches nothing.

The running example above stays as the round-number case for derivations. The three amplifiers are compared with it; keep each set of numbers separate.

Values from a service manual are *published* evidence and are cited as such. The rules for using the manuals are in `references/case-studies.md`.

---

## Final Principle

Derive why a circuit works, simulate it, build it, measure it, and investigate why the measurements sometimes disagree with theory. That is applied electrical engineering.
