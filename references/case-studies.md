# Case Studies: Three Amplifiers

Planning notes for the three commercial amplifiers that carry this book. The author owns all three, so each can eventually supply measurements as well as published data.

## Roles

1. **[Marantz 2275](marantz-2275.md): the baseline.** The older design, and the starting point for each comparison. Its circuit is not always the simplest: it has three voltage-gain stages and a push-pull VAS.
2. **[Onkyo A-8170](onkyo-a-8170.md): the main case study.** The heart of the book. Closest to the textbook three-stage layout, with refined parts, at similar power.
3. **[Carver M-500t](carver-m-500t.md): the departure.** Appears only where it breaks the rules.

Theory still comes first: general principle, then the Marantz, then the Onkyo, then the Carver where it differs. A comparison that teaches nothing is left out. The endpoint is an original home-brew solid-state amplifier, not a copy of any of these.

## Comparison

Values are **published** (from each service manual) unless marked *calculated*.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Type | Receiver | Integrated amplifier | Power amplifier |
| Rated power, 8 Ω | 75 W | 80 W | 200 W |
| Rated THD | 0.25% | 0.008% | 0.05% |
| Damping factor | 60 | 50 | More than 30 |
| Input for rated power | 1 V (MAIN IN) | 150 mV (CD Direct) | 2.0 V |
| Implied voltage gain (*calculated*) | 24.5 (27.8 dB) | 169 (44.5 dB) | 20 (26 dB) |
| Input device | Bipolar differential pair | Dual JFET, cascoded | JFET-input op-amp (NJM072) |
| DC offset control | Trimmer | Op-amp servo | No trimmer or servo found; op-amp input with a DC gain near 1 |
| Output devices per channel | One complementary pair | One complementary pair | Two complementary pairs |
| Idle test voltage | 10 mV (25 mA) | 7.5 mV | 6 mV ± 1 mV |
| Protection | Discrete limiter and relay | TA7317P and relay | Discrete circuit and relay |
| Main rails | ±48 V | +52.9 / −51.7 V | ±40 V and ±74 V, switched |
| Transformer drive | Direct from mains | Direct from mains | Triac, with optically isolated feedback |

Idle voltages are measured across different resistances and are not directly comparable. Ratings were made under each maker's own conditions.

## Chapter map

| Chapters | Lead example |
|---|---|
| Input stage, VAS, driver, output stage, bias, feedback | Marantz, then Onkyo |
| Current sources and mirrors | Onkyo |
| Protection circuits | Marantz (discrete), then Onkyo (IC) |
| Power supplies | Marantz and Onkyo (conventional), then Carver |
| Class G and H | Carver |
| Bring-up and troubleshooting | Marantz, whose manual has a troubleshooting section |
| Class A, Class D | None of the three; other designs are needed |

## Bench order

Paper and simulation come first for all three. Practice on an inexpensive amplifier before opening any of them.

1. **Marantz** — the likely first subject: the best-explained manual, and jacks that let the power amplifier be tested alone.
2. **Onkyo** — in daily use, so it waits for experience.
3. **Carver** — last. See the hazards in its notes.

## Using the service manuals

Working rules for a public repository. They are cautious editorial practice, not legal advice. Out of print does not mean public domain.

**Fine to publish**

- Original explanation and analysis of how a circuit works
- Individual facts, such as component values, voltages, and part numbers, cited to the manual
- Original measurements, photographs of the author's units, calculations, and simulations
- Brand and model names used for identification, with nothing implying endorsement

**Keep out**

- The manuals themselves, in whole or part: PDFs, scans, screenshots, or photographs of their pages
- A manufacturer's full schematic, including a trace of it redrawn in KiCad
- Copied or closely paraphrased text, and adjustment procedures or parts lists reproduced wholesale

**Take care**

- **Circuit figures** — draw one stage at a time, simplified to what the explanation needs, in an original layout with the book's own reference designators.
- **Excerpts** — a small excerpt for commentary may be fair use, but that is judged case by case. Prefer an original figure.
- **SPICE files** — build them stage by stage for analysis, not as a netlist of an entire amplifier. Check the license of any third-party device model before committing it.
- **Git history** — a file committed by mistake stays in history after it is deleted. Local copies live in `references/manuals/`, which is ignored along with every PDF. Never force-add from it.
- **Selling the book** — get advice from an intellectual property attorney first.

Cite a manual by title and page or publication number.
