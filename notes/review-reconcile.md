# Review and Reconcile

Follow-ups for the whole book: conflicts to settle, claims to verify, and sources to read. This is a working list, not part of the published site.

**How to use it**

- Tick an item when it is settled, add one line saying how, and move it to *Resolved*.
- Fix the page and the list in the same commit.
- Questions about one amplifier's circuit stay in its file under `references/`. They are linked below, not copied.

## Conflicts with `ee-notebook`

The two volumes should agree. Neither side of these has been changed yet.

- [ ] **Class D dead time: where is the distortion worst?**
  - `ee-notebook`, *Class D Switching* → *Dead Time Distortion*, says it is worst at low signal levels, like crossover distortion. *Pulse-Based Encoding* also compares it to crossover distortion.
  - This book, *Class D* → *Not Quite at Zero*, says it is absent below about 1.5 W in the running example, because the inductor's ripple current reverses every cycle and moves the switching node by itself. It is worst just above that point.
  - The basis here is an idealized model (`dead_time` in `tools/architectures/architecture_model.py`): 45 µH, 400 kHz, 20 ns, no device capacitance. A design with little ripple current would behave more like the `ee-notebook` description.
  - **Published support found:** International Rectifier AN-1071, page 10, describes a middle region, with output current below the ripple current, where "there is no distortion". `tools/class-d/subsystems_model.py` follows each edge and agrees with the averaged model (4.8% against 4.9% at 3 W, none at 1 W).
  - **Ready to settle:** qualify the `ee-notebook` wording rather than reverse it. That volume has not been changed.
- [ ] **Class AB emitter resistors: how much voltage do they drop?**
  - `ee-notebook`, *Class AB Output Stage* → *Emitter Resistors*, gives 0.1–0.47 Ω and says the drop at full current is 50–200 mV.
  - Those do not fit the running example. At its 5 A peak, 0.1 Ω drops 0.5 V and this book's 0.22 Ω drops 1.1 V.
  - **Proposed:** correct the figure in `ee-notebook`, or state the lower current it assumes.
- [ ] **Class AB: is crossover distortion gone, or reduced?**
  - `ee-notebook`, *Class AB Output Stage* → *What It Solves*, says it is gone.
  - This book, *Class AB* → *How Much Current?*, shows a remainder at any practical bias, which feedback then reduces.
  - **Proposed:** soften the `ee-notebook` wording.
- [ ] **Is a JFET input more linear?**
  - `ee-notebook`, *Refining Linear Amplifiers* → *Input JFET Devices*, says JFETs give lower distortion in the input stage.
  - This book, *Input Stage* → *Is a JFET More Linear?*, agrees only against a plain bipolar pair. At equal transconductance, a bipolar pair with emitter resistors is a little better (*calculated*), and Self argues the same.
  - **Proposed:** qualify the `ee-notebook` wording.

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
- [ ] **Bias parts to look at in the real amplifiers** — where the Marantz drivers sit, whether the Onkyo's bias diodes are on the board or the heatsink, and where the Carver's thermistor is. *Bias Networks* infers the last two.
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

## Claims without a source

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

- [x] **Carver DC offset control** — the schematic shows no trimmer or servo. The lower-arm capacitors keep the DC gain near 1. Recorded in the reference notes and *Feedback Networks*.
- [x] **Marantz bias wrongly called low** — *Class AB* judged its 10 mV by the 26 mV rule, which is for emitter followers. Corrected when *Output Stage* was written.
- [x] **The Marantz as "the simplest form"** — the preface, style guide, and *Case Studies* now call it the older design and the baseline.
- [x] **Marantz bleeders** — R002 and R003 are across the reservoirs, on the redrawn schematic.
- [x] **Marantz VAS** — H711 and H712 make the full swing, as inferred, and H703 is a first gain stage.
- [x] **Class AB heat at 100 W** — *Class AB* first gave 45 W because the model used the demanded output rather than the delivered one. Corrected to about 43 W and 70% efficiency.
- [x] **MOSFET temperature behavior** — *Class AB* said lateral types steady themselves above roughly 100 mA. The 2SK1058 and ECX10N20 datasheet curves cross near 0.1 A, and the IRFP240's above 10 A. Sources added.
