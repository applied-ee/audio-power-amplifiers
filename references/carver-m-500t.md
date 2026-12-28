# Carver M-500t: Case Study Notes

The departure from convention. Roles, comparison, and the rules for using service manuals are in [case-studies.md](case-studies.md).

**Source:** *Carver M-500t Power Amplifier Service Manual*, with service bulletin M-500t-1. Local copy only.

> **Hazard:** the triac control circuit is connected directly to the mains, and the high rails are about 148 V apart. A grounded oscilloscope probe on the mains side can be lethal and destructive. This amplifier is the last of the three to be worked on, and not without experience and suitable isolation equipment.

## Published ratings

- More than 200 W per channel into 8 Ω, both channels driven, 20 Hz to 20 kHz, 0.05% THD
- 2.0 V input for 200 W; damping factor more than 30
- Weight 10.5 kg
- Signal-to-noise more than 100 dB and residual noise 300 µV (IHF-A, input shorted)
- Input impedance 15 kΩ; maximum power consumption 1100 W

The specification page lists a 220 V supply while the schematic shows 120 V. Check the author's unit before relying on either.

## Reservoir capacitors

From the schematic, page 14. All six must be discharged and measured separately.

| Capacitors | Value and rating | Rail |
|------------|------------------|------|
| C508, C509 | 6800 µF, 80 V, with 22 kΩ bleeders | ±74 V |
| C510, C511 | 6800 µF, 50 V | ±40 V |
| C512, C513 | 2200 µF, 80 V | Separate ±74 V |

## How it differs

| Area | What is there |
|------|---------------|
| Rails | Two levels, about ±40 V and ±74 V. Diodes feed the output stage from the low rails; transistor switches (2SD1047/2SB817) bring in the high rails when the output needs them |
| Rail switch control | An AN6912 comparator (IC301), one section per rail per channel. The output, divided by 10 kΩ and 1.8 kΩ, is compared with the low rail, divided by 56 kΩ and 8.2 kΩ (positive) or 9.1 kΩ (negative). 470 kΩ adds hysteresis |
| Transformer drive | A triac in the primary controls how much of each mains cycle reaches the transformer. The supply is compared with a reference and the error returns through an optocoupler |
| Voltage stages | Fed from a separate ±74 V supply |
| Input | One half of an NJM072 op-amp per channel, followed by complementary discrete stages |
| Output | Two complementary pairs per channel (2SD845/2SB755) with 0.22 Ω emitter resistors |
| Bridging | One channel inverts, so the pair can drive a single load |

## Supply control loop

Read from the schematic, page 14. Results are *calculated* or inferred.

- **What it senses** — a chain of R508 (100 Ω), R516 (10 kΩ), SVR503 (50 kΩ trimmer), and R506 (56 kΩ) runs from the separate +74 V rail to the −40 V rail. Q502 copies the chain's current into R515 (10 kΩ), marked 10 V. About 1.06 mA flows, which puts the trimmer near 41 kΩ.
- **What it compares** — Q503 and Q504 compare that voltage with a 10 V zener reference, ZD502. The error drives the optocoupler PC501.
- **Loss of mains** — D508, D509, and Q501 appear to pull the reference down soon after the AC disappears, and C526 and C527 appear to bring it up slowly at the next start.
- **No audio input to the loop was found**, although Carver's related patent (Canadian 1,162,484) describes one.
- **Mains side** — 10 A fuse at 120 V, a thermal fuse in the primary, and triac TRI501 with L501, R501, and C501 beside it.
- **Setting** — SVR503 is adjusted for 74 V (page 3).

## Worth teaching

- **Heat** — most music sits well below full power, so running from the low rails wastes less voltage across the output devices.
- **Class G or H?** — switching between fixed rails is what this book calls rail switching. Makers and authors use the two letters inconsistently, so the mechanism matters more than the label.
- **Regulating before the transformer** — the control loop acts on the primary, which is part of how a 200 W per channel amplifier can weigh 10.5 kg.
- **A repair detail** — bulletin M-500t-1 calls for spacing two reservoir capacitors off the board because they vent from the bottom.

## Bias network

Read from the schematic, page 13. Left channel.

- **Multiplier** — Q109 (2SC1567), +1.7 V marked at the upper end, so about 3.4 V if symmetrical, for three emitter followers on each side.
- **Divider** — upper arm R139 (3.3 kΩ) in series with TH101 in parallel with R193 (560 Ω). Lower arm SVR101 (500 Ω) and R141 (560 Ω). C123 (1 µF) bridges the network.
- **Trimmer** — in the lower arm, so an open wiper lowers the bias.
- **Setting** — 6 mV ± 1 mV after more than 5 minutes (page 3).
- **Open** — the thermistor's type, value, and position.

## Driver stage

Read from the schematic, page 13. Left channel.

- **Pre-drivers** — 470 Ω from each emitter to the output, about 2.6 mA (*calculated* from the 1.2 V marking).
- **Drivers** — Q115 (2SC2591) and Q117 (2SA1111), 68 Ω from each emitter to the output (Self's Type I), about 8.8 mA. Fed from the separate ±74 V supply through 10 Ω, so about 0.65 W each at idle.
- **Base resistors** — 4.7 Ω for each output device, 56 Ω for each driver.

## Feedback network

Read from the schematic, page 13, and the parts list, page 8. Results are *calculated*.

- **Left, non-inverting** — R113 (22 kΩ) and R107 (1.1 kΩ, value from the parts list only) with C103 (470 µF). Gain 21, or 20.4 after the input's 1 kΩ and 33 kΩ. The ratings imply 20.
- **Right, inverting** — input through R102 (15 kΩ). T-network of R110 (22 kΩ), R104 (13 kΩ), and R106 (1 kΩ) with C104 (470 µF), equal to 321 kΩ. Gain 21.4.
- **Resistor types** — R110 and R113 are metal film; nearly all the board's other small resistors are carbon.
- **DC offset** — no trimmer or servo appears on the schematic. The capacitors keep the DC gain at 1 on the left. The op-amp's own small offset is probably relied on (*inferred*).

## Output network

Read from the schematic, page 14, and the parts lists. No output coil was found on either. Each channel has two Zobel networks of 10 Ω, 2 W (R188 to R191) and 0.047 µF (C139 to C142).

## Compensation

Read from the schematic, page 13. Left channel. Purposes are *inferred*.

- **VAS** — C107 and C109 (100 pF), each with 1 kΩ (R135, R137) in series, from base to collector of each half. C111 and C113 (0.068 µF) bypass the 220 Ω emitter resistors above about 10.6 kHz.
- **Around the output stage** — C143 (22 pF) from the VAS output to the op-amp's inverting input.
- **Lead** — C105 (56 pF) across the upper feedback resistor R113 (22 kΩ), corner about 130 kHz.
- **VAS output to the rails** — C115 and C117 (22 pF).
- **Op-amp** — R192 (30 kΩ) from its output to its inverting input.

## Reported but not supported by the manual

Secondhand descriptions of Carver amplifiers mention three supply tiers. This schematic shows two for the output stage.

## Cooling

The parts list (pages 10 and 11) has one heatsink 2M7 and two 2M8, two "Fittings (Thermal Relay)", and eight AC243 mica insulators, which matches eight output transistors (*inferred*). The two thermal switches are drawn in series with the speaker relay's coil supply (see Protection). Weight 10.5 kg.

## Protection

Read from the schematic, pages 13 and 14.

- **Limiter** — left channel Q129 and Q127, 270 Ω from a 0.22 Ω emitter resistor, 4.7 kΩ and a diode (D107, D109) to ground. About 5.9 A in all with the output at 0 V (*calculated*, 0.65 V turn-on). C125 and C127 (0.01 µF) run from collector to base of Q129 and Q127. In simulation of this book's own amplifier, that position keeps a limiter steady into a short circuit, with or without an output coil.
- **Overload** — D105, D106, and the 18 kΩ resistors R185 and R184 lead to Q201, which appears to release the relay when limiting continues (*inferred*).
- **DC** — R201 and R202 (56 kΩ) from the two channels, C201 (47 µF). Q202 for one polarity, Q203 and Q204 for the other.
- **Relay** — RL101 is drawn with one plain contact for each channel, between the amplifier and the terminal. No grounded contact is shown. Its DC rating has not been checked.
- **Heat** — two thermal switches in series between the +40 V side and the coil of RL101.
- **Supply loss** — Q206 and C203, fed from terminal 25, appear to release the relay at switch-off (*inferred*).
- **Relay** — two contacts, one for each channel. No grounding contact is drawn.

## Mains filter

Read from the schematic, page 14, and the parts list, page 9.

- **Filter** — C502 (0.1 µF) across the line; C503 and C504 (0.0033 µF) from each side to the chassis. All are after the fuse and ahead of the power switch, so they are live whenever the plug is in.
- **Triac** — L501 in series; R501 (18 Ω, ½ W) and C501 (0.1 µF) as a snubber.
- **Rectifiers** — C514, C515, and C521 (0.01 µF, 630 V), with no series resistor.

## Boards

Read from the foil-side drawings, pages 4 to 6.

- **PS-533** — mains circuits in one corner with bare board around them; PC501 (optocoupler) spans the gap. Broad pours for rectifiers, reservoirs, and rail switches.
- **MA-375** — inputs at one edge with IC101 just behind; output transistors on the two long edges; channels roughly mirrored. Many wire links, so probably single-sided (*inferred*).

## Open questions

- Where on the heatsinks are the two thermal switches, and at what temperature do they open?
- How high do the rails go if the triac shorts or the loop opens? The 80 V capacitors leave little margin above 74 V.
- How does the loop start, when the optocoupler's own supply comes from the rails it controls?
- What is a safe first-power procedure? The manual gives none. Forum advice favors a variac and a triac check first, but is unverified.
- Do the rail switches operate where the schematic predicts, about +36 V and −38 V at the output (*calculated* with exact ±40 V rails, a little over 80 W into 8 Ω)? How much headroom is left at that point, and what distortion does the changeover add?
- How does the control loop respond to a sudden demand?
- Which circuit changes, if any, are specific to the "t" version?
