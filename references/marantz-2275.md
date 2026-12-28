# Marantz 2275: Case Study Notes

The baseline amplifier. Roles, comparison, and the rules for using service manuals are in [case-studies.md](case-studies.md).

**Source:** *Marantz Service Manual, Model 2275 Stereophonic Receiver*. Local copy only.

**Schematic:** the manual's copy ends at page 37, so its schematics (pages 38 and 39) are missing. A redrawn schematic by Mrki, a member of Audiokarma, fills the gap: [Marantz 2275 Schematic HiRes ALL](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf), dated July 2018, with USA and EU versions. It is not a Marantz document, and its author gives no warranty. Every P700 resistor and capacitor value used below was compared with the manual's parts list and agrees. Personal use only: local copy, never committed.

## Published ratings

- 75 W per channel into 8 Ω or 4 Ω, 40 W into 16 Ω, all channels driven, 20 Hz to 20 kHz, 0.25% THD
- Damping factor 60
- 1 V at MAIN IN for rated output
- Signal-to-noise 82 dB at Aux, which includes the preamp; reference and weighting not stated

## Power amplifier

From the manual's circuit description (pages 5 and 6), its parts list (pages 26 and 27), and the redrawn schematic.

| Stage | What is there |
|-------|---------------|
| Input | Bipolar differential pair (2SC1327, grade T or U), coupled through a 1 µF film capacitor (C701); output from the collector of H702. Tail: R705 (15 kΩ) to −15 V. Load: R706 (3.9 kΩ) |
| First voltage gain | H703 (2SA721), loaded by current source H704 (2SC1327). Both run from ±15 V, set by zeners H715 and H716 |
| VAS | H711 and H712 (2SA794/2SC1567), a complementary push-pull pair with 100 Ω emitter resistors, on the main rails. Makes the full swing |
| Bias | H709 with varistor H710 and trimmer R742, connected between the collectors of H711 and H712, thermally coupled to the output heatsink |
| Driver and output | Compound (Sziklai) pairs: NPN driver H713 (2SD382) with PNP output SJ2518, and PNP driver H714 (2SB537) with NPN output SJ2517. Both output collectors join at the center point through R740 |
| DC offset | 2 kΩ trimmer (R741), adjusted for zero at the speaker terminals |
| Protection | Discrete limiter that removes drive to keep the output stage in its safe area; separate discrete circuit for the speaker relay, with a 3 to 5 second delay |
| Supply | ±48 V at the reservoirs and ±47 V at the output devices, no signal; 2 × 13,000 µF, 55 V rated, each with a 2.2 kΩ, 2 W bleeder (R003, R002); bridge H005; 5 A mains fuse; a regulated supply set to 35 V from a separate winding |

The idle setting agrees with the parts list: 10 mV across R740 (0.2 + 0.2 Ω) is 25 mA (*calculated*).

## Calculated from the redrawn schematic

- **Gain** — R723 (100 kΩ) and R711 (4.3 kΩ) set 24.3, against 24.5 implied by the ratings. C702 (47 µF) in the lower arm reduces the DC gain to about 1.4, with a corner of 0.8 Hz.
- **Output network** — L701 (2 µH, parts list page 26) with R738 (2.2 Ω, 2 W) across it. Zobel C710 (0.1 µF) and R739 (10 Ω, 2 W) before the coil, corner 160 kHz.
- **Offset trimmer** — R741 between R708 and R707 (10 kΩ each) from ±15 V gives about ±1.4 V at the wiper. Through R710 (220 kΩ) it moves the output about ±0.6 V.
- **Input bias** — R703 (100 kΩ) equals R723, so both bases see the same DC resistance.
- **Tail current** — about 0.95 mA. R706 has 0.7 V across it, so H702 carries only about 0.2 mA of it. The pair is unbalanced, roughly 80/20.
- **VAS current** — 2.3 V across 100 Ω is 23 mA in each of H711 and H712, about 1.1 W each.
- **Local feedback** — R724 (47 kΩ) with C709 (150 pF) runs from the center point to the drive point of H711 and H712, fed through R720 (300 Ω).
- **Compensation** — besides C709: C708 (5 pF) across R723, corner 320 kHz; C707 (220 pF) with R709 (1 kΩ) from H703's collector to the input pair's emitters; C706 (1 nF) with R704 (150 Ω) from H703's base to +15 V; C721 (500 pF) with R745 (560 Ω) from the VAS output to ground. C709 starts at the output, so that loop includes the output stage. Purposes are *inferred*.
- **Feedback takeoff** — at the center point, before output coil L701.
- **Bias** — ±0.6 V marked at the driver bases, so 1.2 V: one V<sub>BE</sub> plus the varistor diode H710. R742 is in the lower arm, so an open wiper lowers the bias. C719 (0.1 µF) bridges the network.
- **Idle setting** — 10 mV is right for a compound stage. The model in `tools/output-stage/` puts the flattest gain near 3 to 4 mV, and 25 mA is comfortably enough. The 26 mV rule for followers does not apply.
- **Drivers** — R734 and R735 (100 Ω) from each output base to its rail, 0.5 V marked, so 5 mA. C713 and C714 (47 pF) from base to collector. C720 (10 nF) joins the two output bases; purpose not explained.
- **Zener supplies** — about 21 mA through each of R716 and R717 (1.5 kΩ).

## Worth teaching

- **Close to the running example** — 1 V in and a gain of about 24.5 (*calculated*), against the book's 1 V, 100 W, and gain of about 28.
- **A clean dividing line** — PRE OUT and MAIN IN jacks separate the preamp from the power amplifier, so the power amplifier can be driven and measured alone.
- **Not the simplest circuit** — it has three voltage-gain stages, counting the input pair, and a complementary VAS. The Onkyo is closer to the textbook three-stage layout, though with better parts.
- **Failures cascade** — the manual warns that the stages are direct coupled, so one failed part can take others with it. Every neighbour is checked before power returns.

## Cooling

A finned heatsink runs along each side of the chassis (photograph, printed page 36), probably one per channel (*inferred*). No thermal cutout found. Worst sine wave into 8 Ω about 56 W of heat per channel (*calculated*, ideal Class B, 47 V).

## Protection

From the service manual, page 6, and the redrawn schematic.

- **Limiter** — H705 and H708 (upper), H706 and H707 (lower), sensing R740 (0.2 + 0.2 Ω) through 100 Ω and 150 Ω. About 5 A with the output at 0 V, 10 A at +34.6 V, and 1.1 A at −34.6 V, for the upper half (*calculated*, 0.6 V turn-on, and checked in ngspice). R730 and R731 with H717 and H718 raise the limit toward the half's own rail. R729 lowers it toward the other rail.
- **Relay** — H805 for positive DC, H806 and H807 for negative; L801. Delay 3 to 5 s from C809 (220 µF) and R813 (240 kΩ). The manual says it also acts on overdrive at 7 Hz or less.

## Boards

P700, one for each channel, is drawn in Figure 13 of the service manual. H701 and H702 are drawn back to back. The input connector J710 is at the lower left, and J703 to J706 are at the lower right.

## Open questions

- H703's emitter is marked 14.9 V, which gives 1.8 mA through R715 (56 Ω). H704, its load, should set about 6 mA. The two should agree. Measure both on the amplifier.
- Where are the drivers mounted? The manual couples the bias parts to the output heatsink, while a compound stage wants its sensor on the drivers.
- What are the S3016R varistor's forward voltage and temperature coefficient?
- Does the redrawn schematic match the author's unit? It warns that board values may differ.
- What modern devices suit the original output and bias parts? One search found no datasheet for the SJ2518 or SJ2517. Forum posts suggest the MJ21193 and MJ21194; unverified, so compare SOA and gain first. Their guaranteed f<sub>T</sub> is 4 MHz (*published*); the originals' speed is unknown. The polarity fits: on the redrawn schematic the SJ2518 is PNP and the SJ2517 is NPN, as are the MJ21193 and MJ21194.
