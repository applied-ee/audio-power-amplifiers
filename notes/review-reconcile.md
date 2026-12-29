# Review and Reconcile

Follow-ups for the whole book: decisions to make, claims to verify, and sources to read. This is a working list, not part of the published site.

**How to use it**

- Items are sorted by **what they need**: a decision, reading, simulation, or the bench. An item that needs two of these appears in both places, under the same name.
- **★** marks what to do first: it could change a conclusion or a recommendation, or later work depends on it.
- When an item is settled, tick it, add one line saying how, and move it to *Resolved*. Fix the page and the list in the same commit.
- New items go straight into the section that fits.
- Questions about one amplifier's circuit stay in its file under `references/`. They are linked below, not copied.

## 1. Decisions for the author

None open. All five were settled in December 2026; see *Resolved*.

## 2. Reading

### Sources to read

Cited from general knowledge, excerpts, or summaries, and marked so on the page. Read each one, then confirm or correct the claim.

**Free on the web:**

- [ ] **Vertical MOSFETs in linear use** — the hot-spot warning is now sourced (Infineon AP99007, Fairchild AN-4161). The counterfeit advice and the comparison table in *Semiconductor Devices* still need sources.
- [ ] **Protection relay leftovers** — find Toshiba's own TA7317P datasheet, and the DC rating of the Carver's relay, which has one plain contact on 74 V rails. Elliott's site refuses automated downloads, so the other Elliott pages below need a browser.
- [ ] **Rectifier snubbers** — *Electromagnetic Compatibility* gives Mark Johnson's and Rod Elliott's views from search summaries only. Read both articles.
- [ ] **Elliott's two supply articles** — *Power Supplies* cites them after only a partial read. Confirm the 1.8 current factor and the VA advice.
- [ ] **Elliott's soft-start project and inrush article** — further reading in *Power Sequencing*. Check the bypass time, and the advice on thermistors.
- [ ] **Elliott's counterfeit article** — further reading in *Reliability and Component Selection*. Also compare the LSK389 and 2SK389 datasheets.
- [ ] **Analog Devices MT-034** — current-feedback bandwidth and slew rate, in *Alternative Architectures*. The link did not respond when tried.
- [ ] **Oliver, *Hewlett-Packard Journal*, 1971** — the 26 mV bias rule in *Class AB*. Confirm the title and issue as well.
- [ ] **Benjamin, *JAES*, 1994, and Howard, *Stereophile*, 2007** — EPDR, in *Understanding the Load*. The Benjamin paper is probably sold.
- [ ] **AN-1071's 0.2% at 15 ns** — much lower than in proportion to its 2% at 40 ns. Effective dead time may explain it. The power level is not stated beside the figures.
- [ ] **MJL3281A derating** — the onsemi datasheet (revision 12) prints 1.43 W/°C, but its own 0.625 °C/W gives 1.6 W/°C. The book uses 0.625 °C/W. Check a later revision.
- [ ] **Carver and the one-third rule** — the rail switch at a little over 80 W sits just above the FTC's 67 W warm-up level. Whether that was intended is not known. Look for a Carver document or interview. Also find the M-500t's year from a primary source.

**Needs a book, a library, or a purchase:**

- [ ] **Self, *Audio Power Amplifier Design*, 6th edition** — the author owns this, and Self's preamplifier book. Done: the definition of Class B, and the causes of VAS distortion (Early effect at low frequency, C<sub>bc</sub> at high). Still useful: the advice on VAS types and input-pair degeneration. Several other pages list the book as unread.
- [ ] **Walker and Albinson, AES and *Wireless World*, 1975** — current dumping, in *Alternative Architectures*. The balance condition there was derived for this book; check it, and the claim that the dumpers have no bias, against the article.
- [ ] **Mills and Hawksford, *JAES*, 1989** — the case for current drive, in *Alternative Architectures*
- [ ] **Standards not read** — IEC 60268-3, AES17, ANSI/CTA-490-B, and IEC 61672-1 are cited by scope only in *Audio Measurement Standards and Methodology*. CTA dates its standard 2020; DIN Media lists 2023. Confirm the AES17 meaning of dBFS, and what "IHF-A" means in the Onkyo and Carver manuals.

### Claims that need a source

Written from general knowledge. Find a source, or label the claim on the page.

- [ ] **Input-stage repair advice** — reverse base-emitter damage and the 2SK389 counterfeits now have sources, but only as search extracts. Read the Analog Devices article (*Amplifier Input Protection… Friend or Foe?*, or MT-036) in full. The symptom table still needs a repair text.
- [ ] **Tube amplifiers** — damping, distortion, and no-load damage now have a KT88 datasheet and three makers' manuals. The fault table still needs a repair text. The claim that the MC275 uses unusually strong feedback is inferred.
- [ ] **Reservoir replacement advice and the switch-mode section** — in *Power Supplies*. The core comparison assumes 1.2 T and 0.2 T.
- [ ] **Current source fault tables and reference comparison** — in *Current Sources and Mirrors*, reasoned from the circuit or general knowledge. The shorted-tail estimate for the Onkyo is calculated, not observed.
- [ ] **VAS datasheets and advice** — the 2SA949 ratings in *Voltage Amplification Stage* come from distributor listings, not the maker's datasheet. The bootstrap section, fault tables, and capacitor advice are general knowledge.
- [ ] **Reliability figures** — the derating percentages in *Reliability and Component Selection* are common practice, not taken from a standard. Find a published derating guide. `tools/reliability/reliability_model.py` also applies Cornell Dubilier's life formula to other makers' parts.
- [ ] **PCB Design** — conductive capacitor glue, capacitor life doubling for each 10 °C, and the 10 mm decoupling distance
- [ ] **Where each class is used** — the closing sections of *Class B* and *Class G and H*
- [ ] **Feedback resistor heating** — *Feedback Networks* assumes 100 ppm/°C and 150 °C/W. Replace them with a datasheet's figures.
- [ ] **Class H converter losses** — *Class G and H* and *Comparing Architectures* count only the output stage, which flatters a tracking rail. Find or model a realistic converter efficiency.
- [ ] **Thermal model** — its fin formula comes from Bar-Cohen and Rohsenow (1984), which was not read directly.

## 3. Simulation

The anatomy chapters use small ideal models written in Python. The Class AB circuit in `simulations/class-ab/` now has real device models, so it can check many of them.

### With the existing Class AB circuit

- [ ] **Architecture figures in SPICE** — the Class AB bias table is done (`simulations/class-ab/bias_table.py`), and its conclusions hold. Still to do: the Class D dead-time result with real device models.
- [ ] **Output stage model** — `tools/output-stage/output_model.py` agrees with Self's SPICE table within about a factor of two. The doubled-device disagreement is explained (`run.py pairs`). Still to do: compare topologies with a real VAS and drivers.
- [ ] **Class AB reference design** — input-stage mismatch and one case of wiring inductance are done (`simulations/methods/`). Still to do: a supply that sags, mismatched output devices, and a protection board that senses limiting.
- [ ] **Compensation model** — `tools/compensation/compensation_model.py` assumes a 2 MHz output stage and the stray capacitances. Repeat, and check the Onkyo's 1.3 MHz crossover, which leaves out strays.
- [ ] **Input stage model** — steering, slew rate, distortion, and noise in *Input Stage* assume ideal devices, mirror, and VAS.
- [ ] **Current source model** — *Current Sources and Mirrors* assumes a gain of 200 and an Early voltage of 100 V. Repeat across temperature, and check the two-transistor source for oscillation.
- [ ] **Bias network model** — *Bias Networks* uses round-number thermal values and averaged heat (`tools/bias/bias_model.py`). Repeat with a thermal network.
- [ ] **Driver turn-off model** — *Driver Stage* uses a constant transition frequency and no junction capacitance (`tools/driver/driver_model.py`).
- [ ] **Output network model** — `tools/output-network/network_model.py` assumes 0.1 µH for the output stage's rising impedance. Repeat, including the Zobel's effect on a single follower.
- [ ] **Device curves** — values in *Semiconductor Devices* were read by eye from datasheet graphs. Repeat the drive, gain, and SOA figures.

### Needs a new circuit

- [ ] **Class D subsystems model** — leaves out device capacitance, diode drop, on-resistance, and finite edges, and the self-oscillating frequency formula is the ideal one. Pumping assumes a supply that absorbs nothing. Trace inductance, 20 pF drain-to-gate, and 0.5 mA driver current are assumed. Repeat dead time and gate drive; `simulations/class-d/edge.py` is a start.
- [ ] **Power supply model** — sag, ripple, clean output, and inrush in *Power Supplies* come from `tools/power-supply/supply_model.py`. Repeat with leakage inductance and real diodes.
- [ ] **Sequencing model** — `tools/sequencing/sequencing_model.py` leaves out leakage inductance, treats the core as an ideal integrator, and assumes its flux limits.
- [ ] **Purposes of the compensation parts** — *Frequency Compensation* infers why the Marantz and Carver have each network. Remove them one at a time.
- [ ] **Marantz 10 nF between the output bases** — *Driver Stage* infers that C720 helps turn-off, and that the 47 pF capacitors stabilize the compound pairs.
- [ ] **Onkyo bridging resistor** — *Output Stage* infers why R619 is there. Run with and without it.

## 4. The bench

In order of risk. Nothing here is started before *Electrical Safety* and *Bring-Up and Troubleshooting* have been read.

### Loose parts, on a low-voltage bench supply

- [ ] ★ **Characterization plan** — `measurements/template/class-ab-plan.csv` has simulated predictions and no readings. The bench limits in *Performance Characterization* are assumed. Replace them with the author's own meter and loopback figures, then try the plan on a known good amplifier.
- [ ] ★ **Output transistor models** — onsemi's MJL3281A and MJL1302A models give a gain of 57 to 61 at 5 A, below the datasheet minimum of 75. Results at full power are therefore pessimistic. Measure real parts, then decide on a correction.
- [ ] **Device curves** — base voltage, gain, and matching, as listed in *Semiconductor Devices*
- [ ] **Input stage model** — on a breadboard
- [ ] **Thermal model** — `tools/thermal/thermal_model.py` assumes a 1.0 °C/W heatsink, the heat capacities, and the split of junction-to-case resistance in time. Measure a heatsink with a known heat.
- [ ] **PCB model** — `tools/pcb/pcb_model.py` uses the IPC-2221 fit, simple strip inductance formulas, and an assumed 1 pF between neighbors. Measure drop and heating on a real trace.

### The real amplifiers, unplugged and discharged

The two starred items, and some of the others, are on a one-page sheet: [Bench Checklist](bench-checklist.md).

- [ ] ★ **Onkyo bias trimmer** — *Bias Networks* recommends replacing it on suspicion, because an open wiper raises the bias. Confirm how its unused end is wired on the board.
- [ ] ★ **Marantz redrawn schematic** — several chapters rely on a community redraw. Compare it with the author's unit, or with the original pages 38 and 39.
- [ ] **Output network details** — does the Carver really have no output coil, does the Onkyo have a resistor across L601, and is L601 0.8 µH? *Output Networks* relies on the manuals alone.
- [ ] **Bias parts to look at in the real amplifiers** — where the Marantz drivers sit, whether the Onkyo's bias diodes are on the board or the heatsink, and where the Carver's thermistor is. *Bias Networks* infers the last two. The Onkyo's exploded view shows only the sensor transistors on the heatsink, which supports the diodes being on the board.
- [ ] **Onkyo L301** — *Grounding and Signal Integrity* infers that it is a common-mode choke. Check the winding sense and inductance.
- [ ] **Reliability figures** — measure the reservoirs in all three amplifiers.
- [ ] **Grounding model** — trace the ground wiring of all three amplifiers.

### The Marantz and Onkyo, powered

- [ ] ★ **Marantz redrawn schematic** — measure the current in H703 and H704, whose marked voltages disagree.
- [ ] **Reliability figures** — measure the rails at today's mains voltage.
- [ ] **Power supply model** — compare sag and ripple with the Marantz.
- [ ] **Onkyo center-tap diodes** — their purpose, and the link to the 1.2 V rail difference, are inferred in *Power Supplies*.
- [ ] **Onkyo burst model** — *Reverse Engineering Commercial Amplifiers* reads the dynamic ratings as 48 V behind 1.2 Ω, which predicts about 109 W into 8 Ω for a burst. Two points only. Test with a tone burst.
- [ ] **Bias network model** — log idle current after a loud passage.
- [ ] **Thermal model** — log warm-up times.
- [ ] **Sequencing model** — record the output before the relay, and the relay's timing, at switch-on and switch-off.
- [ ] **Driver turn-off model** — sweep the supply current against frequency. This is hard on the output network's resistors, so keep the level low.
- [ ] **Grounding model** — `tools/grounding/ground_model.py` uses ideal half waves, straight wires, and charging pulses from the supply model. Measure the added distortion with a rail wire at a known distance.
- [ ] **EMC model** — `tools/emc/emc_model.py` assumes 50 µH, 300 pF, a 40 V step, 50 pF to the heatsink, and a bare junction. Measure real rectifier ringing, and compare the Onkyo's snubber with the Carver's plain capacitors.

### The Carver, powered

**On hold.** It waits for a safe first-power procedure, and for the precautions in `references/carver-m-500t.md`.

- [ ] **Carver rail-switch level** — *Class G and H* calculates about +36 V and −38 V at the output, a little over 80 W into 8 Ω, from schematic values and exact ±40 V rails. Not checked on the author's unit.

### New builds

- [ ] ★ **Class A reference design** — simulated only (`simulations/class-a/`). **The suggested first build**, at 60 mA, since it runs from a bench supply. Log standing current against heatsink temperature to check the 180 Ω resistor, and measure distortion at 75 mA, 500 mA, and 1 A to check the hump. The wall power is an estimate.
- [ ] **Class AB reference design** — simulated only (`simulations/class-ab/`). Needs a KiCad schematic, a build, and a log of idle current against heatsink temperature. The driver position depends on Q10's real base voltage.
- [ ] **Class D reference design** — simulated only (`simulations/class-d/`). First things to measure: overshoot at the switching node (the model's diode ends recovery too abruptly, so 216 V is a worst case), idle current against dead time, and distortion before and after the filter. Choose a real inductor and measure its inductance at 5 A. Core loss is not modeled. Recheck IRS2092S stock before ordering; Infineon lists it as active, distributors are short.
- [ ] **The Engineering Trade-offs** — planned around measured results, written from simulated ones (`tools/trade-offs/`). Revisit when any reference design has been built. Its table of confidence lists what to check first.

## 5. Conflicts with `ee-notebook`

The two volumes should agree. `ee-notebook` has not been reviewed as a whole; that is planned as separate work.

- [ ] **Trace resistance** — *Layout & Parasitics* there says a 0.25 mm trace in 1 oz copper is about 1 Ω per inch. It is about 0.05 Ω (*calculated*, `tools/pcb/pcb_model.py`). Its own *Thermal Considerations* page says 50 mΩ, which agrees. Left for the `ee-notebook` review session.

## 6. Open questions about the three amplifiers

- [Marantz 2275](../references/marantz-2275.md#open-questions) — includes the disagreement in H703 and H704
- [Onkyo A-8170](../references/onkyo-a-8170.md#open-questions) — includes the unexplained 1 dB gain difference in *Negative Feedback*
- [Carver M-500t](../references/carver-m-500t.md#open-questions) — includes a safe first-power procedure

## 7. Interactive labs

The aim is a textbook in which a reader can study the theory, run the model, look at a real amplifier, and compare it with the bench. Labs are executable models, tested against the Python references. The design and the rules are in [`assets/js/lab/README.md`](../assets/js/lab/README.md).

**Working:**

- [x] **Framework and tests** — `assets/js/lab/core.js`, `tests/labs/`, and a check before every deployment
- [x] **1. Push-pull handover** — in *Class AB*. Bias, input, emitter resistors, load, currents, distortion, harmonics, and heat
- [x] **2. Audible distortion** — in *Class AB*. Tones, plucked notes, or the reader's own file, matched in loudness, at 8 times oversampling. Checked in a browser with an offline audio context only, because the build machine has no sound session. The author has since heard it work. No bias was plainly audible as sound switching off and on; 10, 118, and 500 mA sounded the same, which fits distortion 35 to 87 dB below the notes. *Magnify the distortion* was extended because of this.
- [x] **9. Clipping and harmonics** — in *Understanding Distortion*. Input overload, clipping at the rails, one low rail, and no bias. The lesson: turning the volume down leaves the first the same, removes the second and third, and makes the last worse. The author first heard only *No bias* with the plucked notes, because they clip only briefly, so a held chord is now the default. Recordings failed the same way, because levels were set by the drum peaks, so the presets now push a recording harder. After that, the author still heard only *No bias* on Genesis, "Mama", but heard differences on "Axel F"
- [x] **3 and 4. Thermal tracking and runaway** — in *Bias Networks*. Runs live: the sensor, mounting, trimmer, music, and power can be changed at any moment. The multiplier's own circuit is not drawn. Found while building it: S = 0.72 for the untracked stage left out the drivers (1.13 with them), and S below 1 at the start does not guarantee safety, because S rises with the current
- [x] **5 and 6. Reactive loads, safe area, and limiters** — in *Protection Circuits*. Any impedance and angle, or the invented loudspeaker; three limiters, including the Marantz's. Found while building it: into a 4 Ω, 45° inductive load the simple limiter raises the hottest instant from 318 W to 536 W, because the coil throws the output past the opposite rail. *Calculated*, for an instant limiter. **Worth checking in SPICE** with the limiter's real speed
- [x] **10. Class G and H rails** — in *Class G and H*. One rail, two rails, or a following rail, with the Carver's voltages, a late rail, and two faults. The glitch at the changeover is not modeled

**Planned, in the suggested order.** Several ideas share one model, so they are grouped.

- [x] **7 and 8. Miller compensation and the Zobel network** — one lab, in *Frequency Compensation* and *Output Networks*. The closed loop is solved exactly, and its oscillations match a Newton search on the Python model. Found while building it: with 22 pF, the output coil hides a 28% overshoot from a probe at the loudspeaker terminals. Also, the numerical step response in `network_model.py` needs a finer grid when the loop is close to oscillation. Not modeled: slewing, clipping, and a follower oscillating alone. **Worth checking in SPICE:** the complete network with a real output stage, whose impedance is only assumed here
- [x] **12 and 13. Supply ripple and power-on sequence** — one model file, two labs, in *Power Supplies* and *Power Sequencing*. Found while building them: an open rectifier diode and a worn-out reservoir both raise ripple while 25 W stays clean, and the ripple frequency tells them apart; a relay that opens late can pass a silent test, because the rails outlast it; after one second off, a delay capacitor that drains slowly lets the full 2.7 V offset through. Not modeled: the core's own surge, only the flux it would need. **Worth checking in SPICE or on the bench:** the surge with a real core and leakage inductance, and the 15 V assumed for loss of control
- [x] **11. Class D** — one lab, in *Class D* and *Class D Subsystems*. One cycle of audio is drawn whole, and a magnifier plays two switching cycles from 12 places in it. Found while building it: faster switching makes dead-time distortion worse twice over, because the error comes more often and the ripple current that hides it shrinks; and in a stage without feedback, pumped rails add about 5% distortion at 20 Hz. Not modeled: feedback, self-oscillation, and the capacitance of the switches. **Worth checking in SPICE:** the cliff in distortion near 1.5 W, which real capacitance should soften

**Further ideas:**

- [x] **Find the fault** — in *Bring-Up and Troubleshooting*. Twenty jobs on the Class AB reference design. Every reading is solved from the netlist, which ngspice solves too (`tests/labs/make_fault_reference.py`). A test checks that each fault can be told from every other single fault with the meter. Found while building it: a diode test cannot say which of two parallel output transistors is shorted, but the emitter resistors can; and with the output stuck low, Q9 saturates and pulls the LED down to 1.1 V, which looks like a second fault. **Still to do:** the V-I limiter, and so a leaky limiter transistor; oscilloscope readings; and a check of a few jobs on a real amplifier
- [ ] **Feedback around the push-pull stage** — shows how feedback shrinks crossover distortion, and why the high harmonics are left. Needs a stage that varies with frequency.
- [ ] **Blind listening test** — the sound lab plays *A*, *B*, and an unknown *X*, and counts correct answers. It would show each reader how much distortion can be heard on their own equipment.
- [ ] **Compare with the bench** — boxes for the reader's own readings, or a CSV file from `measurements/`, drawn over the model. Always labelled *measured* and *calculated*.
- [ ] **Better transistors** — a stage with base current, falling gain, and temperature, checked against `simulations/class-ab/`.

**The three amplifiers.** None of them is the simple follower in lab 1, so their settings are not offered there. Each needs its own stage model:

- [ ] **Marantz 2275** — compound output pairs, and its limiter. `tools/output-stage/output_model.py` already has the compound pair.
- [ ] **Onkyo A-8170** — three followers in a row, with the resistor that bridges its emitter resistors
- [ ] **Carver M-500t** — rails that switch between levels

## Resolved

- [x] **Protection model** — warm case and the full Marantz limiter added. The Marantz limit falls as well as rises, through R729. The page had also understated where the example's limiter passes more than the steady safe area. Still assumed: a 0.6 V turn-on, and Sanken's safe area reduced in proportion to heat. The safe area of the Marantz's own transistors is unknown.
- [x] **Self's "Class B"** — the author supplied the definitions from the 6th edition. *Class B* now sets the two meanings side by side.
- [x] **Self's doubled output devices** — Self measured 1.9 times less distortion. The Class AB circuit gives 1.4 to 2.6 times, depending on frequency (`simulations/class-ab/run.py pairs`). *Output Stage* now shows both.
- [x] **VAS model against Self's measurements** — two causes were mixed. In SPICE (`simulations/class-ab/vas_test.py`) the Early effect is flat with frequency, and junction capacitance rises 6 dB per octave. Removing the first leaves Self's slope. *Voltage Amplification Stage* now explains this. Self's book gives the same two causes.
- [x] **Speaker relay advice** — Elliott's AN-017 and Project 33 read, as text supplied by the author. Both say that the released relay grounds the *loudspeaker*, as *Protection Circuits* draws it. One sentence in AN-017 puts the amplifier on the common terminal; Project 33 contradicts it.
- [x] **±45 V means the rail under load** — kept, by the author's decision. *Bring-Up and Troubleshooting* now gives about ±52 V at idle, and says why.
- [x] **Input impedance** — 22 kΩ throughout, by the author's decision. *The Ideal Amplifier* was recalculated.
- [x] **This book's measurement conditions** — accepted by the author. Review them after the first bench session.
- [x] **Class names follow conduction angle; G means switched rails, H means tracking or lifted rails** — both kept, by the author's decision.
- [x] **Limiter in *Protection Circuits*** — the Carver's C125 and C127 are in neither of the two positions compared before. They run from collector to base, which was steady in every simulated case. The cure in the Class AB design works only with the output coil. Both pages now say so.
- [x] **IRS2092 dead-time settings** — the datasheet says 25/40/65/105 ns, note AN-1138 prints 25/45/75/105. *Class D Subsystems* now gives both.
- [x] **`ee-notebook`: Class D dead time** — it said distortion is worst at low levels. *Class D Switching* and *Pulse-Based Encoding* now describe the clean region below the ripple current, and the worst case just above it. Basis: International Rectifier AN-1071, pages 9 and 10, and `tools/class-d/subsystems_model.py`.
- [x] **`ee-notebook`: emitter resistor drop** — it gave 50–200 mV at full current for 0.1–0.47 Ω. Corrected to 0.5–2.4 V at 5 A.
- [x] **`ee-notebook`: crossover distortion "gone" in Class AB** — now "greatly reduced", there and on four other pages.
- [x] **`ee-notebook`: JFET input linearity** — now limited to a comparison with a plain bipolar pair at the same tail current. Basis: this book's *Input Stage*, and Self.
- [x] **Carver DC offset control** — the schematic shows no trimmer or servo. The lower-arm capacitors keep the DC gain near 1. Recorded in the reference notes and *Feedback Networks*.
- [x] **Marantz bias wrongly called low** — *Class AB* judged its 10 mV by the 26 mV rule, which is for emitter followers. Corrected when *Output Stage* was written.
- [x] **The Marantz as "the simplest form"** — the preface, style guide, and *Case Studies* now call it the older design and the baseline.
- [x] **Marantz bleeders** — R002 and R003 are across the reservoirs, on the redrawn schematic.
- [x] **Marantz VAS** — H711 and H712 make the full swing, as inferred, and H703 is a first gain stage.
- [x] **Class AB heat at 100 W** — *Class AB* first gave 45 W because the model used the demanded output rather than the delivered one. Corrected to about 43 W and 70% efficiency.
- [x] **MOSFET temperature behavior** — *Class AB* said lateral types steady themselves above roughly 100 mA. The 2SK1058 and ECX10N20 datasheet curves cross near 0.1 A, and the IRFP240's above 10 A. Sources added.
