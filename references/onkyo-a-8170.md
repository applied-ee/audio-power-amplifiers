# Onkyo A-8170: Case Study Notes

The main case study. Roles, comparison, and the rules for using service manuals are in [case-studies.md](case-studies.md).

**Source:** *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, Serial No. 3272. Local copy only.

## Published ratings

- 80 W per channel into 8 Ω, both channels driven, 20 Hz to 20 kHz, 0.008% THD
- Signal-to-noise 107 dB (IHF-A) at CD Direct. The reference is not stated; the noise arithmetic only works if it is rated power
- Input 150 mV into 50 kΩ at CD Direct
- 0.008% THD at 1 W output as well as at rated power
- Dynamic power 170 W into 4 Ω and 224 W into 2 Ω
- Damping factor 50; IM distortion 0.005% at rated power

## Power amplifier

Read from the 120 V schematic. Stage names are this book's.

| Stage | What is there |
|-------|---------------|
| Input | Dual JFET pair (2SK389), cascoded by 2SC1845, with a PNP mirror load (2SA995) and a transistor tail current source |
| VAS | 2SA1015 cascoded by 2SA949, loaded by a 2SC2229 current source; LEDs serve as references |
| Bias | VBE multiplier (2SC3419) mounted on the heatsink, set by a trimmer |
| Output | Three emitter-follower stages ending in one 2SC3857/2SA1493 pair, with 0.47 Ω emitter resistors |
| DC offset | Servo using an NJM4558 dual op-amp per channel |
| Protection | Output current sensing and a TA7317P driving the speaker relay, which closes after about 5 seconds |
| Supply | One bridge and 2 × 12,000 µF shared by both channels; +52.9 V and −51.7 V marked on the schematic |

## Feedback, servo, and idle current

Component values are read from the schematic; results are *calculated*.

- **DC-coupled feedback** — R507 (360 Ω) goes straight to ground with no series capacitor, so the full gain applies to DC and the servo is essential.
- **Servo** — one op-amp half integrates the output (R539 18 kΩ, C513 and C515 22 µF in series), the other inverts, and R511 (68 kΩ) feeds the result into the feedback node. Corner about 0.80 Hz, which predicts −0.65 dB at 2 Hz and agrees with the published 2 Hz limit. The schematic marks a servo output range of −4 to +4 V.
- **Feedback takeoff** — before output coil L601, so the coil, relay, and speaker switch are outside the loop.
- **Idle current** — the 7.5 mV test voltage is across R615 (0.47 Ω), and R619 (0.75 Ω) bridges both emitter resistors. Together they imply about 36 mA in the output pair.

## Bias network

Read from the schematic, page 8 of the PDF, and page 4. Results are *calculated*.

- **Voltage** — ±1.7 V marked at the first followers' bases, 3.4 V in all, for six junctions.
- **Divider** — lower arm R553 (4.7 kΩ). Upper arm R529 (6.2 kΩ), a 4.7 kΩ trimmer, D513 (1SS133), and D515 (VD1222, drawn as more than one junction). C509 (0.022 µF) bridges the network.
- **Trimmer number** — page 4 calls it R531 (R532 in the other channel). The schematic scan looks like R631.
- **Diode share** — about 1.5 V across the diodes would put the trimmer near mid-travel (*inferred*).
- **Trimmer hazard** — it is in the upper arm, so an open wiper raises the bias.
- **Base voltage** — Q517's base is marked 1.08, which must be −1.08 V.

## Driver stage

Read from the schematic and the parts list, page 10. Results are *calculated*.

- **Pre-drivers** — Q601 (2SC2229) and Q603 (2SA949), joined by R601 (2.2 kΩ), 1.0 mA. 47 pF from base to collector on each.
- **Drivers** — Q605 (2SC2238) and Q607 (2SA968), joined by R603 (220 Ω), 5.5 mA, about 0.29 W each. C607 (0.1 µF) is the speed-up capacitor. The resistor has no connection to the output (Self's Type II).
- **Base resistors** — 2.2 Ω for each output device.

## Output network

L601 is marked S-0.8E, probably 0.8 µH (*inferred*). No resistor across it was found. Zobel after the coil: C609 (0.047 µF) with R645 and R647 (16 Ω, 1 W each), which appear to be in parallel, corner about 420 kHz (*calculated*).

## Compensation

C507 (12 pF) from the VAS cascode's output to the VAS base. Crossover about 1.3 MHz (*calculated*, with 18 mS and a gain of 190). C601 and C603 (47 pF each) also load the VAS output, so its 3.2 mA gives about 30 V/µs in one direction, not the 270 V/µs that 12 pF alone suggests. No lead capacitor across R509 was found.

## Emitter resistors

R619 (0.75 Ω) bridges the two 0.47 Ω resistors. A device conducting alone sees 0.47 Ω in parallel with 1.22 Ω, about 0.34 Ω (*calculated*). Less voltage is lost on peaks. That purpose is *inferred*.

## Input stage

Read from the schematic, page 8 of the PDF. Results are *calculated*.

- **Tail** — Q509 with 430 Ω, about 4.2 mA. About 0.28 mA of it biases the cascodes through R517 (56 kΩ) and R515 (22 kΩ), leaving nearly 2 mA for each JFET.
- **Cascodes** — Q503 and Q505 hold the drains at 5.8 V. Their bias follows the JFET sources. The 2SK389 is rated 50 V and the rail is marked 52.3 V.
- **Reference string** — D505 (LED) and D507, R527 (47 kΩ), then D509 and D511 (LED), about 2.1 mA between the rails. The upper end sets the VAS cascode base (49.9 V); the lower end (−48.8 V) sets both Q509 and the VAS load Q515 (560 Ω, about 3.2 mA). The LEDs are LTZ-R15.
- **Mirror** — 2SA995 with 10 Ω emitter resistors, about 20 mV each.
- **Input** — R501 (1 kΩ) and C501 (68 pF), with R503 (1 MΩ) to ground.
- **Servo range** — ±4 V through R511, equal to R509, moves the output by ±4 V, or 21 mV at the input. The 2SK389's largest mismatch is 20 mV (*published*).

## Power supply

Read from the 120 V schematic and the parts list, page 11.

- **Center tap through diodes** — D955 and D956 (1N5402F) are connected back to back between the transformer's center tap and ground. The manual does not say why. A drop of about 0.6 V there would explain the marked rails, which are centered on +0.6 V (*inferred*).
- **Rectifier** — four separate HER303F diodes, D951 to D954, with small capacitors and resistors across the secondary.
- **Filtered supply** — R901 and R902 (30 Ω) with C901 and C902 (220 µF) feed the earlier stages. Corner 24 Hz (*calculated*).
- **Regulated supply** — Q901 and Q902 with 22 V zeners, marked +22.3 V and −22.5 V.
- **Reservoirs** — C954 and C955, 12,000 µF, 63 V (parts list, page 11), so 83% of their rating at 52.3 V.
- **Mains side** — 6 A fuse, and a thermal fuse drawn inside the transformer's primary.

## Output devices

From Sanken's 2SC3857 and 2SA1493 datasheets (*published*): 200 V, 15 A, 150 W with the case at 25 °C, MT-200 package. Gain at least 50 at 5 A, in grades O, P, and Y. Typical f<sub>T</sub> 20 MHz for the NPN. Output capacitance 250 pF (NPN) and 400 pF (PNP). The DC safe-area limit at 90 V is about 0.9 A, read from the graph.

## Worth teaching

- **"All discrete"** — the main audio path through the power amplifier is discrete. The DC servo and phono stage use op-amps, and protection uses an IC.
- **Very high gain** — in CD Direct only the volume control comes before the power amplifier, so it supplies all the gain: about 169 (*calculated* from 150 mV and 80 W). The feedback resistors set about 190 (R509 68 kΩ and R507 360 Ω, *calculated*). The 1 dB difference is unexplained.
- **Refinement at similar power** — compared with the Marantz: a JFET input, cascodes, an active load, a third output stage, and a servo in place of a trimmer.

## Split with the preamp volume

This volume covers everything from the volume control's output to the speaker terminals, plus the main supply and protection. The phono stage, input selection, tone, and volume controls wait for a future preamp volume, which is a plan only.

## Protection

Read from the schematic and page 4.

- **DC** — R701 and R702 (22 kΩ) from the two channels, C701 (220 µF), R703 (6.8 kΩ) into Q701 pin 2. Time constant 0.92 s (*calculated*).
- **Overcurrent** — Q615 and Q617, through R631 (47 kΩ), into pin 3. Threshold not worked out; the resistor readings near Q615 need a better scan. No limiter that removes drive was found.
- **Test** — page 4: with no load, ±200 mV DC at the CD input must release the relay.

## Interference suppression

Read from the schematic. Purposes are *inferred*.

- **Rectifier** — R951 (51 Ω) and C951 (0.1 µF) in series across the main secondary. C952 and C953 (0.1 µF), each with 0.22 Ω, from each end to the center tap.
- **Power switch** — C991 (0.01 µF) across the contacts.

## Grounding

Read from the schematic; which wire takes which path in the chassis has not been checked.

- **Supply** — several separate ground lines leave the reservoir junction on NAPS-2988, two of them named E1 and E2.
- **Decouplers** — C901 and C902 (220 µF) are not drawn on the line that serves C501, R503, and R507. They return by other lines.
- **CD input** — L301 (NCH-1119) has one winding in the signal and one in the ground, each with 1 kΩ across it (R347, R345). Probably a common-mode choke (*inferred*).

## Cooling

One heatsink (A12) with vertical fins is inside the case and carries both channels: Q609 to Q612 in a row, with a bias sensor (Q517, Q518) between each pair (exploded view, page 6). Page 4 asks for a 15 mm gap underneath, no breeze, and about 5 minutes before setting the bias. Worst sine wave into 8 Ω about 69 W of heat per channel (*calculated*, ideal Class B, 52 V).

## Open questions

- What are the two center-tap diodes for? One possibility is keeping small charging currents out of the ground, so that they pass only from rail to rail (*inferred*). Measure the DC between the center tap and ground, at idle and with uneven load on the rails.
- Why is the gain from the feedback resistors 1 dB above the gain implied by the ratings?
- Q511's base is marked 50.7 V with its emitter at 52.3 V, which is too much for one junction, while the mirror's other side is marked 51.5 V. Is 50.7 V a misprint for 51.7 V? Measure it on a working channel.
- What is the forward voltage of an LTZ-R15 at 2 mA? The marked voltages imply about 1.7 V. No datasheet has been looked for.
- What is the loop gain, and which parts besides the 12 pF VAS capacitor shape it?
