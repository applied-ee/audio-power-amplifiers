# Audio Power Amplifiers — Project Conventions

## Purpose

A practical, in-depth reference on audio power amplifiers: the engineering problem, the architectures, the subsystems, and the work of designing, building, measuring, and repairing them. The author is a novice who is learning to repair power amplifiers and intends one day to design and build a solid-state one. The book exists to build the understanding both require.

It is an engineering exploration, not a collection of schematics or a service guide. Three of the author's own amplifiers carry it: the Marantz 2275 as the baseline, the Onkyo A-8170 as the main case study, and the Carver M-500t as the departure from convention.

This is one volume in a set of engineering notebooks (alongside `ee-notebook`, `embedded`, and `digital-logic-notebook`). It shares their voice, structure, and Hugo setup.

## Guiding Principle

**Derive why a circuit works, simulate it, build it, measure it, and investigate why the measurements sometimes disagree with theory.**

## Repository Structure

- **Hugo static site** using the [hugo-book](https://github.com/alex-shpak/hugo-book) theme, pinned to the same commit as the sibling volumes
- Content lives in `content/docs/`
- `.github/workflows/hugo.yml` deploys to GitHub Pages on push to `main`
- Supporting work: `schematics/` (KiCad), `simulations/` (SPICE), `experiments/`, `measurements/` (`raw/` is never edited), `tools/` (analysis scripts), `references/`
- Follow-ups: `notes/review-reconcile.md` tracks conflicts between volumes, claims to verify, and sources to read. Add to it when a chapter leaves something open

## Section Structure

| Weight | Directory | Title |
|--------|-----------|-------|
| 1 | `engineering-problem/` | The Engineering Problem |
| 2 | `architectures/` | Amplifier Architectures |
| 3 | `anatomy/` | Anatomy of a Power Amplifier |
| 4 | `real-world/` | Real-World Engineering |
| 5 | `applied-design/` | Applied Design & Experimentation |
| 90 | `appendices/` | Appendices |
| 100 | `glossary/` | Glossary |

Each part is a directory with `bookCollapseSection: true` in its `_index.md`; each chapter is a leaf page. Titles carry no part or chapter numbers. Unwritten chapters are stubs marked `_This page is in progress._` with their planned topics. Replace both when writing the chapter.

## Scope & the Sibling Notebooks

- **Three case studies.** Derive the general idea, then show the Marantz, then the Onkyo, then the Carver only where it differs. Never force a comparison. Read `references/case-studies.md` and the amplifier's own notes first, and never guess circuit details.
- **Power amplifier only.** The preamp sections of the Marantz and Onkyo are reserved for a future volume.
- **Solid-state emphasis.** Tubes are covered in *Alternative Architectures* and could become their own part later.
- **General theory belongs to `ee-notebook`** (device basics, op-amps, passives, instruments). Refer to it by notebook and section name rather than duplicating it. This book covers what is specific to power amplifiers.
- **`ee-notebook`'s *Power Amplifier Evolution* section** is the short version of this book. Keep the two consistent.

## Content Conventions

See `styleguide.md` for the full rules. The essentials:

- **Neutral voice** — no first or second person in body pages; the signed preface is the exception
- **Nine-section layout in `anatomy/` only** — other pages follow their subject's own arc
- **Repair runs throughout** — failure modes give the symptom, likely cause, and what to measure
- **Safety next to the step** — mains, stored charge, and live measurement hazards are stated where they apply
- **Labelled evidence** — calculated, simulated, measured, and published values are kept distinct; never invent measurements
- **Running example** — 1 V RMS in, 100 W into 8 Ω, ±45 V rails
- **Evergreen entries** — no dates in filenames or frontmatter
- **No copyrighted manuals, books, or papers in the repository** — this includes scans, excerpts, and full schematics redrawn from a manual; draw original, simplified, stage-level figures instead

## Adding a Page

```yaml
---
title: "Entry Title"
weight: 10
---
```

Use weight increments of 10. Add the page to its part's `_index.md` list.

## Diagrams & Math

- **Graphviz** — `{{</* graphviz */>}}...{{</* /graphviz */>}}` renders DOT diagrams client-side
- **Circuit figures** — `{{</* circuit caption="..." */>}}...{{</* /circuit */>}}` wraps inline SVG in a captioned figure
- **Images** — `{{</* img src="..." alt="..." width="..." */>}}` resizes page-bundle images to WebP
- **KaTeX** — any page using `$$` must include `{{</* katex */>}}{{</* /katex */>}}` on the line immediately after the frontmatter

## Interactive Labs

`{{</* lab name="..." models="..." caption="..." */>}}assumptions{{</* /lab */>}}` places a live model in a page. Labs are executable models, tested against the Python references, and never scripted animations. Read `assets/js/lab/README.md` before adding or changing one. The roadmap is in `notes/review-reconcile.md`.

## Glossary & Tooltips

`data/glossary.json` is the single source of truth (term, definition, anchor, aliases). `static/js/glossary.js` links the first occurrence of each term on every page except the glossary and preface. Aliases of two characters or fewer are ignored.

## Build & Verify

```sh
make html      # Build the site (hugo --minify)
make server    # Local dev server with live reload
make clean     # Remove build artifacts
```
