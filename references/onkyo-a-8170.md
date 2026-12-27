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

## Worth teaching

- **"All discrete"** — the main audio path through the power amplifier is discrete. The DC servo and phono stage use op-amps, and protection uses an IC.
- **Very high gain** — in CD Direct only the volume control comes before the power amplifier, so it supplies all the gain: about 169 (*calculated* from 150 mV and 80 W). The feedback resistors appear to set about 190 (68 kΩ and 360 Ω, *calculated*).
- **Refinement at similar power** — compared with the Marantz: a JFET input, cascodes, an active load, a third output stage, and a servo in place of a trimmer.

## Split with the preamp volume

This volume covers everything from the volume control's output to the speaker terminals, plus the main supply and protection. The phono stage, input selection, tone, and volume controls wait for a future preamp volume, which is a plan only.

## Open questions

- Which resistance is the 7.5 mV idle voltage measured across? One 0.47 Ω resistor would imply about 16 mA.
- How does the servo couple into the feedback network, and what is its corner frequency?
- What is the loop gain, and which parts besides the 12 pF VAS capacitor shape it?
