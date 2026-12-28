# Review and Reconcile

Follow-ups for the whole book: conflicts to settle, claims to verify, and sources to read. This is a working list, not part of the published site.

**How to use it**

- Tick an item when it is settled, add one line saying how, and move it to *Resolved*.
- Fix the page and the list in the same commit.
- Questions about one amplifier's circuit stay in its file under `references/`. They are linked below, not copied.

## Conflicts with `ee-notebook`

The two volumes should agree. One is open. The first four found came up by chance while writing this book. `ee-notebook` has not been reviewed as a whole; that is planned as separate work.

- [ ] **Trace resistance** — *Layout & Parasitics* there says a 0.25 mm trace in 1 oz copper is about 1 Ω per inch. It is about 0.05 Ω (*calculated*, `tools/pcb/pcb_model.py`). Its own *Thermal Considerations* page says 50 mΩ, which agrees. Left for the `ee-notebook` review session.

## Check on the bench or in simulation

- [ ] **Carver rail-switch level** — *Class G and H* calculates about +36 V and −38 V at the output, a little over 80 W into 8 Ω, from schematic values and exact ±40 V rails. Not checked on the author's unit. Do not attempt before the precautions in `references/carver-m-500t.md` are met.
- [ ] **Class D subsystems model** — leaves out device capacitance, diode drop, on-resistance, and finite edges, and the self-oscillating frequency formula is the ideal one. Pumping assumes a supply that absorbs nothing. Trace inductance, 20 pF drain-to-gate, and 0.5 mA driver current are assumed. Repeat dead time and gate drive in SPICE.
- [ ] **AN-1071's 0.2% at 15 ns** — much lower than in proportion to its 2% at 40 ns. Effective dead time may explain it. The power level is not stated beside the figures.
- [ ] **Architecture figures in SPICE** — all values in the architecture chapters come from an idealized script. Repeat at least the Class AB bias table and the Class D dead-time result with real device models.
- [ ] **Class H converter losses** — *Class G and H* and *Comparing Architectures* count only the output stage, which flatters a tracking rail. Find or model a realistic converter efficiency.
- [ ] **Power supply model** — sag, ripple, clean output, and inrush in *Power Supplies* come from `tools/power-supply/supply_model.py`. Repeat in SPICE with leakage inductance and real diodes, then compare with the Marantz.
- [ ] **Onkyo center-tap diodes** — their purpose, and the link to the 1.2 V rail difference, are inferred in *Power Supplies*
- [ ] **Device curves** — values in *Semiconductor Devices* were read by eye from datasheet graphs. Repeat the drive, gain, and SOA figures with SPICE models, then on the bench with loose parts.
- [ ] **Input stage model** — steering, slew rate, distortion, and noise in *Input Stage* assume ideal devices, mirror, and VAS. Repeat in SPICE, then on a breadboard.
- [ ] **Current source model** — *Current Sources and Mirrors* assumes a gain of 200 and an Early voltage of 100 V. Repeat in SPICE with real models, across temperature, and check the two-transistor source for oscillation.
- [ ] **VAS model against Self's measurements** — the script in `tools/vas/` gives distortion that is almost flat with frequency for a simple VAS. Self measured a rise of 6 dB per octave. Repeat in SPICE with the exponential curve and a real input stage included.
- [ ] **Bias network model** — *Bias Networks* uses round-number thermal values and averaged heat (`tools/bias/bias_model.py`). Repeat in SPICE with a thermal network, then log a real amplifier after a loud passage.
- [ ] **Bias parts to look at in the real amplifiers** — where the Marantz drivers sit, whether the Onkyo's bias diodes are on the board or the heatsink, and where the Carver's thermistor is. *Bias Networks* infers the last two. The Onkyo's exploded view shows only the sensor transistors on the heatsink, which supports the diodes being on the board.
- [ ] **Thermal model** — `tools/thermal/thermal_model.py` assumes a 1.0 °C/W heatsink, the heat capacities, and the split of junction-to-case resistance in time. Its fin formula comes from Bar-Cohen and Rohsenow (1984), which was not read directly. Measure a heatsink with a known heat, and warm-up times in the real amplifiers.
- [ ] **Grounding model** — `tools/grounding/ground_model.py` uses ideal half waves, straight wires, and charging pulses from the supply model. Measure the added distortion with a rail wire at a known distance, and trace the ground wiring of all three amplifiers.
- [ ] **Class AB reference design** — simulated only (`simulations/class-ab/`). Input-stage mismatch and one case of wiring inductance are done (`simulations/methods/`). Still to do: a KiCad schematic, a supply that sags, mismatched output devices, a log of idle current against heatsink temperature (the driver position depends on Q10's real base voltage), a protection board that senses limiting, and a build.
- [ ] **Characterization plan** — `measurements/template/class-ab-plan.csv` has simulated predictions and no readings. The bench limits in *Performance Characterization* are assumed. Try the plan on a known good amplifier first, and replace them with the author's own meter and loopback figures.
- [ ] **Class A reference design** — simulated only (`simulations/class-a/`). A good first build, since it runs from a bench supply. Log standing current against heatsink temperature to check the 180 Ω resistor, and measure distortion at 75 mA, 500 mA, and 1 A to check the hump. The wall power is an estimate.
- [ ] **Class D reference design** — simulated only (`simulations/class-d/`). First things to measure: overshoot at the switching node (the model's diode ends recovery too abruptly, so 216 V is a worst case), idle current against dead time, and distortion before and after the filter. Choose a real inductor and measure its inductance at 5 A. Core loss is not modeled. Recheck IRS2092S stock before ordering; Infineon lists it as active, distributors are short.
- [x] **IRS2092 dead-time settings** — the datasheet says 25/40/65/105 ns, note AN-1138 prints 25/45/75/105. *Class D Subsystems* now gives both.
- [ ] **The Engineering Trade-offs** — planned around measured results, written from simulated ones (`tools/trade-offs/`). Revisit when any reference design has been built. Its table of confidence lists what to check first. Suggested first build: the Class A circuit at 60 mA on a bench supply.
- [ ] **Onkyo burst model** — *Reverse Engineering Commercial Amplifiers* reads the dynamic ratings as 48 V behind 1.2 Ω, which predicts about 109 W into 8 Ω for a burst. Two points only. Test with a tone burst.
- [ ] **Carver and the one-third rule** — the rail switch at a little over 80 W sits just above the FTC's 67 W warm-up level. Whether that was intended is not known. Look for a Carver document or interview. Also find the M-500t's year from a primary source.
- [ ] **MJL3281A derating** — the onsemi datasheet (revision 12) prints 1.43 W/°C, but its own 0.625 °C/W gives 1.6 W/°C. The book uses 0.625 °C/W. Check a later revision.
- [ ] **Standards not read** — IEC 60268-3, AES17, ANSI/CTA-490-B, and IEC 61672-1 are cited by scope only in *Audio Measurement Standards and Methodology*. CTA dates its standard 2020; DIN Media lists 2023. Confirm the AES17 meaning of dBFS, and what "IHF-A" means in the Onkyo and Carver manuals.
- [ ] **This book's measurement conditions** — chosen in the same appendix. Review before the first bench session.
- [ ] **Output transistor models** — onsemi's MJL3281A and MJL1302A models give a gain of 57 to 61 at 5 A, below the datasheet minimum of 75. Results at full power are therefore pessimistic. Measure real parts, then decide on a correction.
- [ ] **Limiter in *Protection Circuits*** — the simple version there oscillates into a short circuit in simulation. The page now says so. Check whether the Carver's 0.01 µF capacitors in the same position have the cure or the fault.
- [ ] **Input impedance** — earlier chapters assume 47 kΩ. The reference design uses 22 kΩ to cancel the offset. Decide whether to change the running example.
- [ ] **Reliability figures** — `tools/reliability/reliability_model.py` applies Cornell Dubilier's life formula to other makers' parts. The derating percentages in *Reliability and Component Selection* are common practice, not taken from a standard. Find a published derating guide. Measure the reservoirs in all three amplifiers, and the rails at today's mains voltage.
- [ ] **Sequencing model** — `tools/sequencing/sequencing_model.py` leaves out leakage inductance, treats the core as an ideal integrator, and assumes its flux limits. Record the output before the relay, and the relay's timing, at switch-on and switch-off on the Marantz and Onkyo.
- [ ] **Protection model** — `tools/protection/protection_model.py` assumes a 0.65 V turn-on, a 25 °C case, and a 1 V detector threshold. Repeat the limiter in SPICE at temperature, and work out the Marantz network fully.
- [ ] **EMC model** — `tools/emc/emc_model.py` assumes 50 µH, 300 pF, a 40 V step, 50 pF to the heatsink, and a bare junction. Measure real rectifier ringing, and compare the Onkyo's snubber with the Carver's plain capacitors.
- [ ] **PCB model** — `tools/pcb/pcb_model.py` uses the IPC-2221 fit, simple strip inductance formulas, and an assumed 1 pF between neighbors. Measure drop and heating on a real trace.
- [ ] **Onkyo L301** — *Grounding and Signal Integrity* infers that it is a common-mode choke. Check the winding sense and inductance.
- [ ] **Onkyo bias trimmer** — *Bias Networks* recommends replacing it on suspicion, because an open wiper raises the bias. Confirm how its unused end is wired on the board.
- [ ] **Driver turn-off model** — *Driver Stage* uses a constant transition frequency and no junction capacitance (`tools/driver/driver_model.py`). Repeat in SPICE, then sweep a real amplifier's supply current against frequency.
- [ ] **Marantz 10 nF between the output bases** — *Driver Stage* infers that C720 helps turn-off, and that the 47 pF capacitors stabilize the compound pairs. Test in SPICE.
- [ ] **Output network details** — inspect the amplifiers: does the Carver really have no output coil, does the Onkyo have a resistor across L601, and is L601 0.8 µH? *Output Networks* relies on the manuals alone.
- [ ] **Output network model** — `tools/output-network/network_model.py` assumes 0.1 µH for the output stage's rising impedance. Repeat in SPICE, including the Zobel's effect on a single follower.
- [ ] **Feedback resistor heating** — *Feedback Networks* assumes 100 ppm/°C and 150 °C/W. Replace them with a datasheet's figures.
- [ ] **Compensation model** — `tools/compensation/compensation_model.py` assumes a 2 MHz output stage and the stray capacitances. Repeat in SPICE, and check the Onkyo's 1.3 MHz crossover, which leaves out strays.
- [ ] **Purposes of the compensation parts** — *Frequency Compensation* infers why the Marantz and Carver have each network. Test by removing them one at a time in SPICE.
- [ ] **Output stage model** — `tools/output-stage/output_model.py` agrees with Self's SPICE table within about a factor of two, but not with the measured benefit of doubled devices. Repeat in SPICE with a real VAS and drivers.
- [ ] **Onkyo bridging resistor** — *Output Stage* infers why R619 is there. Test in SPICE with and without it.
- [ ] **Marantz redrawn schematic** — several chapters now rely on a community redraw. Compare it with the author's unit, or with the original pages 38 and 39. Measure the current in H703 and H704, whose marked voltages disagree.

## Sources to read

Cited from general knowledge and marked "not yet reviewed" on the page. Read each one, then confirm or correct the claim.

- [ ] **Oliver, *Hewlett-Packard Journal*, 1971** — the 26 mV bias rule in *Class AB*. Confirm the title and issue as well.
- [ ] **Self, *Audio Power Amplifier Design*** — his use of "Class B" for an optimally biased stage, in *Class B* and *Class AB*
- [ ] **Benjamin, *JAES*, 1994, and Howard, *Stereophile*, 2007** — EPDR, in *Understanding the Load*
- [ ] **Walker and Albinson, AES and *Wireless World*, 1975** — current dumping, in *Alternative Architectures*. The balance condition there was derived for this book; check it, and the claim that the dumpers have no bias, against the article.
- [ ] **Mills and Hawksford, *JAES*, 1989** — the case for current drive, in *Alternative Architectures*
- [ ] **Analog Devices MT-034** — current-feedback bandwidth and slew rate, in *Alternative Architectures*. The link did not respond when tried.
- [ ] **Elliott's two supply articles** — *Power Supplies* cites them after only a partial read. Confirm the 1.8 current factor and the VA advice.
- [ ] **Elliott's soft-start project and inrush article** — listed as further reading in *Power Sequencing*. Check the bypass time, and the advice on thermistors.
- [ ] **Elliott's counterfeit article** — listed as further reading in *Reliability and Component Selection*. Also compare the LSK389 and 2SK389 datasheets.
- [ ] **Speaker relay advice** — *Protection Circuits* cites Rod Elliott on arcs and grounded contacts from excerpts only. Read the pages, and find a Toshiba TA7317P datasheet.
- [ ] **Rectifier snubbers** — *Electromagnetic Compatibility* gives Mark Johnson's and Rod Elliott's views from search summaries only. Read both articles.

## Claims without a source

- [ ] **PCB Design** — conductive capacitor glue, capacitor life doubling for each 10 °C, and the 10 mm decoupling distance are common practice, not cited.
- [ ] **Vertical MOSFETs in linear use** — the hot-spot warning in *Semiconductor Devices* needs a maker's application note. So do the counterfeit advice and the comparison table there.
- [ ] **Where each class is used** — the closing sections of *Class B* and *Class G and H*
- [ ] **Tube amplifiers** — the damping factor of 4, distortion behavior, no-load damage, and fault table in *Alternative Architectures* are general knowledge. A tube maker's datasheet and a repair text would settle most of it.
- [ ] **Reservoir replacement advice and the switch-mode section** — in *Power Supplies*, from general knowledge. The core comparison assumes 1.2 T and 0.2 T.
- [ ] **Input-stage repair advice** — the reverse base-emitter damage, the symptom table, and the 2SK389 counterfeit warning in *Input Stage* are general knowledge.
- [ ] **Current source fault tables and reference comparison** — in *Current Sources and Mirrors*, reasoned from the circuit or general knowledge. The shorted-tail estimate for the Onkyo is calculated, not observed.
- [ ] **VAS datasheets and advice** — the 2SA949 ratings in *Voltage Amplification Stage* come from distributor listings, not the maker's datasheet. The bootstrap section, fault tables, and capacitor advice are general knowledge.

## Decisions to confirm

- [ ] **Class names follow conduction angle** — so an optimally biased stage is Class AB here, although Self calls it Class B. Explained in *Class B*.
- [ ] **G means switched rails and H means tracking or lifted rails** — usage varies between makers. Explained in *Class G and H*.
- [ ] **±45 V means the rail under load** — *Power Supplies* shows that holding it needs about 52 V at idle. *Bring-Up and Troubleshooting* lists about ±45 V at idle for the running example. Either reword that table or note the simplification.

## Open questions about the three amplifiers

- [Marantz 2275](../references/marantz-2275.md#open-questions) — includes the disagreement in H703 and H704
- [Onkyo A-8170](../references/onkyo-a-8170.md#open-questions) — includes the unexplained 1 dB gain difference in *Negative Feedback*
- [Carver M-500t](../references/carver-m-500t.md#open-questions) — includes a safe first-power procedure

## Resolved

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
