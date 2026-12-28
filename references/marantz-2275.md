# Marantz 2275: Case Study Notes

The baseline amplifier. Roles, comparison, and the rules for using service manuals are in [case-studies.md](case-studies.md).

**Source:** *Marantz Service Manual, Model 2275 Stereophonic Receiver*. Local copy only.

> **Gap:** this copy ends at manual page 37. The schematics, pages 38 and 39, are missing. A complete copy is needed before tracing the circuit.

## Published ratings

- 75 W per channel into 8 Ω or 4 Ω, 40 W into 16 Ω, all channels driven, 20 Hz to 20 kHz, 0.25% THD
- Damping factor 60
- 1 V at MAIN IN for rated output
- Signal-to-noise 82 dB at Aux, which includes the preamp; reference and weighting not stated

## Power amplifier

From the manual's circuit description (pages 5 and 6) and parts list (pages 26 and 27).

| Stage | What is there |
|-------|---------------|
| Input | Bipolar differential pair (2SC1327, grade T or U), coupled through a 1 µF film capacitor (C701); output from the collector of H702 |
| Voltage gain | H703 (2SA721), fed from one side of the pair, then H711 and H712 (2SA794/2SC1567) through a network. Which of them is the VAS is not settled |
| Bias | Adjustable transistor circuit with a varistor, thermally coupled to the output heatsink |
| Driver | 2SD382/2SB537, fed by H711 and H712 |
| Output | One complementary pair of socketed power transistors, SJ2518/SJ2517 |
| DC offset | 2 kΩ trimmer (R741), adjusted for zero at the speaker terminals |
| Protection | Discrete limiter that removes drive to keep the output stage in its safe area; separate discrete circuit for the speaker relay, with a 3 to 5 second delay |
| Supply | 2 × 13,000 µF reservoirs, 55 V rated; bridge H005; 5 A mains fuse; a regulated supply set to 35 V. R002 and R003 (2.2 kΩ, 2 W) may be bleeders |

The idle setting agrees with the parts list: 10 mV across R740 (0.2 + 0.2 Ω) is 25 mA (*calculated*).

## Worth teaching

- **Close to the running example** — 1 V in and a gain of about 24.5 (*calculated*), against the book's 1 V, 100 W, and gain of about 28.
- **A clean dividing line** — PRE OUT and MAIN IN jacks separate the preamp from the power amplifier, so the power amplifier can be driven and measured alone.
- **Failures cascade** — the manual warns that the stages are direct coupled, so one failed part can take others with it. Every neighbour is checked before power returns.

## Open questions

- What are the rail voltages?
- The manual describes the output transistors' collectors as the center point. Is the output stage a compound (Sziklai) arrangement? Confirm on the schematic.
- Which transistors make the full voltage swing? Rated power needs 69 V peak to peak (*calculated*). A distributor lists the 2SA721 at 35 V, and the 2SA794 and 2SC1567 are 100 V types, so H711 and H712 are the likely VAS and H703 a first gain stage (*inferred*).
- What loads that stage?
- What supplies the input pair's tail current, and what loads its collectors?
- What modern devices suit the original output and bias parts? One search found no datasheet for the SJ2518 or SJ2517. Forum posts suggest the MJ21193 and MJ21194; unverified, so compare polarity, SOA, and gain first.
