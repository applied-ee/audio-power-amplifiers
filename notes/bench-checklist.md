# Bench Checklist: Onkyo Trimmer and Marantz Schematic

One session, with both amplifiers **unplugged and discharged**. Nothing here needs power. Look, photograph, and measure resistance only. Turn no trimmer.

**Bring:** meter, 9 V battery, 1 kΩ 10 W resistor on insulated clip leads, flashlight, phone or camera, the redrawn Marantz schematic.

## 1. Make it safe, for each amplifier

> **Hazard:** Until the last box here is ticked, treat every rail, capacitor terminal, and output transistor case as live. Full procedure: *Electrical Safety* in the book.

- [ ] Unplug it, and keep the plug in sight. Disconnect the loudspeakers and all inputs.
- [ ] Prove the meter on the 9 V battery, with the leads in the voltage jacks.
- [ ] Measure across each reservoir capacitor, and from rail to rail (over 100 V in the Onkyo when charged).
- [ ] Clip the 1 kΩ resistor across one capacitor at a time, for at least a minute. Never use a screwdriver.
- [ ] Each capacitor reads below 1 V. Remove the resistor, wait a minute, and read again.
- [ ] Prove the meter on the battery again.

| | Reservoirs | Volts found | Volts after |
|---|---|---|---|
| Onkyo | C954, C955 (12,000 µF) | ____ / ____ | ____ / ____ |
| Marantz | 2 × 13,000 µF | ____ / ____ | ____ / ____ |

## 2. Onkyo A-8170: the bias trimmer

- [ ] Find the 4.7 kΩ bias trimmers: **R531**, and R532 in the other channel. The scan may say R631. Printed on the board: ________
- [ ] Photograph both sides of the board there, close enough to follow the copper.
- [ ] Measure between the three legs, **without turning anything**:

| | Wiper to end A | Wiper to end B | End A to end B |
|---|---|---|---|
| R531 | ______ | ______ | ______ |
| R532 | ______ | ______ | ______ |

- [ ] Follow the copper from both ends. Is one end joined to the wiper? **Yes / No**

| What is found | What it means |
|---|---|
| One end joined to the wiper; that pair reads near 0 Ω | A lost wiper leaves 4.7 kΩ in circuit. The bias rises by about 0.16 V. Bad, but limited |
| One end connected to nothing | A lost wiper opens the arm, and the output devices turn fully on. **Replace the trimmer before relying on the amplifier** |

A near-zero reading alone is not proof, since a wiper at the end of its travel reads the same. The copper decides.

**While it is open:** diodes D513 and D515 are on the **board / heatsink**. Resistor across coil L601: **yes / no**. Photograph the resistors around Q615, which the scan does not show clearly.

## 3. Marantz 2275: does the schematic match?

Two P700 boards, one for each channel. Read the part's marking first. Resistance in circuit can read *low*, because other parts are in parallel. It should not read *high*.

| Check | Schematic says | Left | Right |
|---|---|---|---|
| R715, by H703's emitter | 56 Ω | ____ | ____ |
| R714, by H704's emitter | 100 Ω | ____ | ____ |
| R713 / R712, by H704's base | 1.2 kΩ / 13 kΩ | ____ | ____ |
| R740, between test points J701 and J702 | 0.4 Ω, less the leads | ____ | ____ |
| R729, in the limiter | 1 kΩ, about 870 Ω in circuit | ____ | ____ |
| R730, R731, in the limiter | 3.3 kΩ | ____ | ____ |
| R723 / R711, feedback | 100 kΩ / 4.3 kΩ | ____ | ____ |
| Output transistors | SJ2518 and SJ2517 | ____ | ____ |

- [ ] Photograph both sides of each board, square on, and the heatsinks.
- [ ] Drivers H713 and H714 are mounted on: ________
- [ ] Note any replaced part, added wire, or value that differs: ________

R712 to R715 matter most. The marked voltages give H703 about 1.8 mA and H704 about 6 mA, and the two should agree. A different resistor would explain it.

## 4. Before closing up

- [ ] No clip, screw, or resistor left inside. Every connector is back.
- [ ] Results and photographs saved. Photographs of service manual pages stay out of the repository.

**Not today:** the live voltage readings on H703 and H704. They need power, clip-on probes, and *Bring-Up and Troubleshooting* first.
