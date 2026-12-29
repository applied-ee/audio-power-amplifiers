---
title: "Bring-Up and Troubleshooting"
weight: 60
---
{{< katex >}}{{< /katex >}}

# Bring-Up and Troubleshooting

First power for a new build and first power after a repair are the same procedure. In both cases the circuit is unproven, a mistake may be waiting in it, and a full-power supply is about to be connected.

The method has two rules. **Limit the energy** until the circuit has earned more, and **learn one thing at a time**.

> **Hazard:** Read [Electrical Safety]({{< relref "electrical-safety" >}}) first. Each time this page says *make it safe*, it means the full sequence given there: unplug, prove the meter, measure, discharge through a resistor, measure again, and prove the meter again.

Unless marked *published*, the values here are calculated or typical expectations. None are measurements.

## The Whole Path

{{< graphviz >}}
digraph bringup {
  bgcolor="transparent";
  rankdir=TB;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7, fontname="Helvetica,Arial,sans-serif", fontsize=11, fontcolor="#2563eb"];

  look [label="1. Look, smell, ask"];
  cold [label="2. Cold checks, power off"];
  lamp [label="3. First power, current limited\nno load, no signal"];
  dc [label="4. Rails, then output DC"];
  bias [label="5. Full mains: bias and offset"];
  signal [label="6. Small signal, then dummy load"];
  soak [label="7. Power and heat test"];
  speaker [label="8. Loudspeaker"];
  fault [label="Make it safe\nIsolate the fault", fillcolor="#fef2f2", color="#dc2626"];

  look -> cold -> lamp -> dc -> bias -> signal -> soak -> speaker;
  lamp -> fault [label=" lamp stays bright"];
  dc -> fault [label=" rail or output wrong"];
  bias -> fault [label=" current keeps rising"];
  fault -> cold;
}
{{< /graphviz >}}

The loudspeaker comes last. Until then a wrong result costs a resistor or a lamp's worth of light, not a driver.

## 1. Look, Smell, and Ask

Useful evidence disappears once parts start moving, so take photographs first.

- **Ask what happened** — "it died during a party" and "it hummed for a year" lead to different places. Ask also whether anyone has already been inside.
- **Look for damage** — burned resistors, bulging or leaking capacitors, cracked solder joints, darkened board, and loose hardware.
- **Look for earlier repairs** — mismatched transistors, different solder, and missing insulators. An earlier repair may have left the present fault.
- **Read the fuses** — a violently blackened glass fuse suggests a hard short. One that has quietly parted suggests a small overload or old age.

## 2. Cold Checks

> **Hazard:** Make it safe before touching anything. A meter on its resistance or diode range can also be damaged by a charged capacitor.

The aim is to find shorted parts before power finds them.

| Part | Test | Healthy | Suspicious |
|------|------|---------|------------|
| Output and driver transistors | Diode test, base to emitter and base to collector, both ways | About 0.5–0.7 V one way, open the other | Near 0 V in both directions, or open in both |
| Output transistors | Resistance, collector to emitter, both ways | High | A few ohms or less |
| Emitter resistors | Resistance, allowing for the meter leads | Their marked fraction of an ohm | Open |
| Bridge rectifier | Diode test, each of the four diodes | About 0.5–0.7 V one way | Near 0 V, or open both ways |
| Transistor to heatsink | Resistance, collector to heatsink | Open, if the design uses insulators | Any continuity |

In-circuit readings can mislead because other parts are connected in parallel. A Darlington device also shows two junctions, and often internal resistors, so its readings differ. An odd reading is a reason to lift the part and test it alone, or to compare it with the working channel.

A diode test passing does not prove a transistor good. Some fail only at full voltage. It does catch the common case, since power transistors usually fail short.

### Direct Coupling Spreads the Damage

In most solid-state amplifiers each stage connects directly to the next, with no capacitor between. When an output transistor shorts, it can pull the driver beyond its limits, which takes the bias parts and the emitter resistors with it.

The Marantz 2275 manual gives this warning explicitly: because the driver and output stages are direct coupled, one failure can damage several components, and the rest must be checked for shorts and opens before power is reapplied (*published*, page 6).

The failure pattern shows the consequence. A new output transistor fitted next to an undiscovered open bias part can fail within a second of power-up. **Finding the first dead part is the start of the search.**

When a dead output transistor is found, check at least these in the same channel:

- The opposite output transistor, and any in parallel
- Both drivers and pre-drivers
- Emitter and base resistors
- The bias transistor or diodes, and the bias trimmer
- The protection transistors
- The rail fuses and the output network

Replacement parts should come from a reliable distributor, since counterfeit power transistors are common. Insulators and thermal compound are renewed, and the collector-to-heatsink check is repeated.

## 3. First Power, Current Limited

### The Series Lamp

An incandescent lamp in series with the amplifier's hot mains conductor is a simple current limiter. A cold filament has low resistance and passes a small current easily. If the amplifier draws a large current, the filament heats, its resistance rises, and most of the mains voltage appears across the lamp.

A 100 W, 120 V lamp passes at most:

$$I = \frac{P}{V} = \frac{100}{120} = 0.83 \text{ A}$$

A shorted amplifier then lights a lamp, instead of drawing many amps until its fuse blows. A 100 W lamp is a common starting point for amplifiers of this size. It must be incandescent or halogen; LED and compact fluorescent lamps do not behave this way.

> **Hazard:** A lamp limiter carries mains voltage. It needs an enclosed, properly wired fixture with the earth connection passed straight through. It limits damage to the amplifier, not shock to a person: 0.83 A is far above a lethal current. `ee-notebook`'s *Dim Bulb Tester* page covers construction.

A variac raises the voltage gradually, but it does not limit the current into a short. The two work well together. Neither provides isolation.

### Powering Up

1. Make it safe. Disconnect the loudspeakers, the load, and every signal cable.
2. If any output, driver, or bias part was replaced, turn the bias trimmer to its **minimum-current** position. The direction differs between designs, so confirm it from the schematic or manual.
3. Clip a DC voltmeter from one supply rail to ground. Close or cover the mains section.
4. Set up so the switch can be reached without leaning over the chassis. Put on eye protection.
5. Switch on for a few seconds and watch the lamp.

| Lamp | Meaning | Next step |
|------|---------|-----------|
| Bright flash, then dim or dark | Capacitors charged, and the current fell | Continue to step 4 |
| Stays bright | Heavy current: a short, bias far too high, or a reversed part | Switch off, make it safe, return to cold checks |
| Fades, then slowly brightens | Something is warming up and drawing more | Switch off; suspect the bias circuit |
| Never lights at all | Possibly healthy with a small load, or no connection | Check for rail voltage, then fuse, switch, and cord |

With the lamp glowing, the rails are lower than normal, and a relay may refuse to close. That is not a fault. Bias set under these conditions is not a final setting.

> **Hazard:** The Carver M-500t regulates its supply with a triac on the mains side, and that circuit tries to correct for low voltage. A lamp or variac changes how it behaves, so the table above cannot be relied on. That amplifier needs its own procedure and an experienced hand. See [The Carver Needs a Different Bench]({{< relref "the-amplifier-workbench#the-carver-needs-a-different-bench" >}}).

### Limiting the Rails as Well

A more sensitive method puts a resistor in series with each supply rail to one channel, commonly 10–22 Ω at 10 W where the rail fuses normally fit. It also turns the resistor into a current meter. With 10 Ω, a drop of 0.25 V means 25 mA.

The two resistors should show similar drops. A large difference means current is leaving through some path other than the opposite rail, such as the output or ground. If a resistor heats quickly, the power goes off; into a hard short it will burn, which is still cheaper than an output stage. These resistors are for idle tests only, and are removed before any test into a load.

## 4. Rails First, Then the Output

Measure in this order, because each reading depends on the one before.

> **Hazard:** These readings are taken with power on. Attach insulated clips while the amplifier is safe, then power up and read. A probe that slips between two transistor pins can destroy the stage in an instant.

1. **Both main rails** — present, opposite in sign, and similar in size.
2. **Any low-voltage supplies** — for op-amps, protection, and relay.
3. **Ripple on each rail** — small at idle.
4. **DC at each channel's output** — measured before the speaker relay as well as at the terminals. An open relay hides a fault from the terminals.

For the running example at full mains voltage, a healthy channel at idle looks like this:

| Point | Expected |
|-------|----------|
| Positive and negative rails | About +52 V and −52 V |
| Output, before the relay | Within some tens of millivolts of zero |
| Each conducting base-emitter junction | About 0.55–0.7 V |
| Across the bias network | About 0.6 V for each junction it spans |
| Across each emitter resistor | A few millivolts to a few tens of millivolts |

An output stage with one driver and one output device per side has four junctions between the bias terminals, or about 2.4 V. The Onkyo's three emitter-follower stages have six, or about 3.6 V. Both are estimates at 0.6 V per junction.

**The rails read higher than ±45 V, and that is healthy.** The book's ±45 V is what remains under full load. A supply that holds it there starts near 52 V at idle, as [Power Supplies]({{< relref "power-supplies" >}}) explains. In a commercial amplifier, the service manual's own figure is the one to use.

If the output is far from zero, most of the other voltages in that channel will be wrong too. The feedback loop connects them all. [Fault Isolation](#fault-isolation) deals with that case.

## 5. Bias and Offset at Full Voltage

Remove the lamp only when the rails are balanced, the output is near zero, and nothing is warming unexpectedly. Then set the standing current. It is found from the voltage across an emitter resistor:

$$I_q = \frac{V_{RE}}{R_E}$$

For example, 10 mV across 0.47 Ω is about 21 mA. On rails of ±52 V at idle, that is about 2.2 W in the output pair.

A safe order for a rebuilt channel:

1. Start at minimum bias, with no load and no signal.
2. Check the output offset. Adjust it if there is a trimmer.
3. Raise the bias slowly to about half the target.
4. Wait for the heatsink to settle, then approach the target.
5. Check the offset again, then the bias again after a longer warm-up.

The three case studies show how much the instructions vary. These are *published* values.

| | Idle target | Offset |
|---|-------------|--------|
| Marantz 2275 | 10 mV between test points (25 mA) | Trimmer; set before the bias and checked again afterward |
| Onkyo A-8170 | 7.5 mV between test terminals, after about 5 minutes | Servo; no routine adjustment |
| Carver M-500t | 6 mV ± 1 mV | Not established |

The manual's target, test points, and warm-up time take priority over any general rule. More bias is not better: past the right value it adds heat and reduces the margin against thermal runaway.

**If the current keeps climbing and does not settle, switch off.** Likely causes are a bias transistor not touching the heatsink, the wrong device in the bias circuit, or a trimmer with a poor wiper contact. In many circuits an open wiper drives the bias to maximum, so an old, noisy trimmer deserves replacement.

## 6. Signal, Then Load

> **Hazard:** Before attaching an oscilloscope ground clip anywhere, confirm that the point is at ground. In a bridged amplifier, neither speaker terminal is.

1. **Small signal, no load** — a 1 kHz sine wave giving about 1 V RMS at the output. The trace should be clean and symmetrical.
2. **Add the dummy load** — 8 Ω, still at 1 V RMS. The level should barely change. [The Ideal Amplifier]({{< relref "the-ideal-amplifier" >}}) shows how to turn the difference into output impedance.
3. **Look near zero** — a small step or flat spot at the crossing is crossover distortion, which suggests low bias.
4. **Look for oscillation** — covered next.

### Oscillation

An amplifier can oscillate far above the audio band and make no sound at all.

- **What it looks like** — a thickened or fuzzy trace, sometimes only on part of the sine wave. Other signs are an unexplained hot heatsink at idle, bias that will not settle, or a scorched resistor in the output network.
- **How to look** — use a ×10 probe with a short ground lead and the oscilloscope's full bandwidth. Check with no signal, with signal, and with and without the load. A slow timebase shows only a blur, so follow it with a fast one.
- **Rule out the probe** — a long ground lead can create ringing, and probing a sensitive node can start or stop an oscillation. The amplifier's output is the safest place to look.
- **Likely causes** — an open output-network part, dried-out supply decoupling, a missing compensation capacitor, a replacement transistor much faster or slower than the original, or altered wiring.

Switch off promptly. High-frequency oscillation can overheat the output devices in seconds.

## 7. Power and Heat

> **Hazard:** A dummy load at full power gets hot enough to burn skin and scorch a bench. It needs a rating above the test power, a heatsink or airflow, and clear space.

Raise the level in steps, pausing at each. Watch the waveform, both rails, and the heatsink. The running example should reach 28.28 V RMS into 8 Ω and then clip evenly on both peaks. Uneven clipping points to one weak rail or one weak half of the output stage.

The heatsink's worst case is below full power. For the ideal Class B stage on ±45 V rails it comes at about 51 W, not 100 W, so a heat test only at maximum output misses it. Test one channel first, and then both, since they usually share a supply.

Afterward, remove the signal and check that the bias and offset return to their idle values. A final hour at idle with the covers on, followed by another check, is time well spent.

## 8. The Loudspeaker

Check the DC offset one last time. Use an inexpensive loudspeaker first, at low volume, and confirm that the protection relay behaves normally. The relay is never bypassed to make a faulty amplifier play, because it may be the only thing between a shorted transistor and the voice coil.

The final safety checks in [Electrical Safety]({{< relref "electrical-safety" >}}) come before the amplifier returns to use.

## Fault Isolation

The goal is to divide the amplifier into halves and discard the healthy one, repeatedly.

- **Supply or amplifier?** — make it safe, then disconnect the amplifier boards by their rail fuses or connectors if the design allows. If the supply is still wrong alone, the fault is in the supply. An unloaded supply can hold its charge for a long time.
- **One channel or both?** — a fault in both usually means something they share: supply, protection, or controls. A fault in one leaves the other as a voltage-by-voltage reference.
- **Power amplifier or earlier?** — the Marantz has PRE OUT and MAIN IN jacks, so the two sections can be separated and tested alone. Turning the volume to minimum gives a similar clue in an integrated amplifier: a fault that stays constant probably lies after the control.

### Output Stuck Near a Rail

This is the classic hard case, since the loop makes everything look wrong. The same loop also gives the best clue, because a healthy circuit will be *trying* to correct the error.

Suppose the output is stuck positive. The feedback network reports this to the input stage, which should be driven hard in the direction that would pull the output down.

1. **Does the input stage respond?** — Compare its two inputs and the balance of current between its two sides. If the inputs differ but the stage is not pushing the correct way, the fault is in the input stage or its current source.
2. **Does the VAS follow?** — If the input stage is pushing the correct way and the VAS ignores it, the fault is in the VAS or its load.
3. **Does the output stage follow?** — If the VAS is swinging the correct way and the output does not move, the fault is in the bias, driver, or output parts.
4. **Is the report itself false?** — An open feedback path tells the input stage nothing useful, so check the feedback resistors and any DC servo.

The fault lies at the first stage that is given the right instruction and fails to follow it.

Lower the risk by working with the lamp in place, no load connected, and short power-on times.

### Try It: Find the Fault

This is the voltage half and output half of [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}). In each job, one part has failed. The blue rings are test points. Tap one to move a meter lead there, or choose it from the lists. Then name the part. In the list of readings, the red lead comes first.

{{< lab name="fault" models="faults jobs" caption="Calculated live. Each reading is solved from the whole circuit with one part broken. No answer is stored as a reading." >}}
**Included:** 16 transistors, the LED, and the resistors, solved together at DC. The meter loads the circuit with 10 MΩ. Its diode test drives about 1 mA through whatever lies between the leads, including parts in parallel, so in-circuit readings mislead here as they do on a bench. The same circuits were solved in ngspice, and agree.

**Left out:**

- **Damage that spreads.** One part fails and the rest survive. In a real amplifier, a shorted output transistor often takes others with it.
- **Heat, sound, and signals.** The readings are DC only. Each reported symptom was written by hand.
- **The V-I limiter and the catch diodes.** Capacitors are open circuits, apart from C10 when it fails. The small base resistors of Q13 to Q16 are in the calculation, but not drawn.

**Assumed:** the rails come through 10 Ω each, as in [Limiting the Rails as Well](#limiting-the-rails-as-well), from ±51.7 V. The protection circuit loads the output with 47 kΩ. Transistors have round, typical values, all at one temperature.
{{< /lab >}}

**A guided start.** Job 1 is an output stuck near a rail, so the four questions above apply.

1. **[How wrong is the output?](#lab=fault&job=1&red=1&black=0)** It sits at −50.4 V. The loop should be pulling it up.
2. **[Does the input stage respond?](#lab=fault&job=1&red=9&black=11)** R3 has 285 mV across it, three times the normal value. Q1 has taken all of the tail current. That is the correct way to push.
3. **[Does Q6 follow?](#lab=fault&job=1&red=18&black=14)** Its base and emitter are 0.68 V apart, so it conducts. It has pulled Q7's base down to about zero volts.
4. **[Does Q7 follow?](#lab=fault&job=1&red=19&black=18)** There are 50.9 V from its emitter to its base. A working junction never allows more than about 0.7 V in that direction.

Q7 is the first stage that is given the right instruction and fails to follow it. Choose it, and press *Replace it*.

**A trap to try.** In [Job 3](#lab=fault&job=3&mode=1&red=2&black=28), the lamp stays bright, and a diode test finds a short from the positive rail to Q13's emitter. [Q14 reads the same](#lab=fault&job=3&mode=1&red=2&black=29), because the two are joined through less than half an ohm. The voltage across each emitter resistor, with the power on, tells them apart. Such a test on a real amplifier needs the 10 Ω rail resistors, and lasts a second or two.

The other jobs have no guide. *Another job* picks one at random.

> **Hazard:** The lab cannot shock anyone, and the amplifier can. On a real one, the leads are clipped in place with the power off, as described in step 4.

**The lesson:** a good reading divides the circuit. A list of parts replaced by guesswork does not.

## Symptoms and Starting Points

These gather the common failure modes in one place. A symptom suggests where to measure. It is not a diagnosis.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Fuse blows at once, or the lamp stays bright | A short lets current pass straight through: rectifier, output pair, or reservoir capacitor | Cold: bridge diodes, output collector to emitter, resistance of each rail to ground |
| Completely dead | The supply path is open | Cold: fuse, cord, and switch continuity, then the primary winding. Powered: rails |
| Relay never clicks | Protection has detected DC, or its own supply or timing circuit has failed | Output DC before the relay, then the protection circuit's supply |
| Relay closes, no sound | An open signal path or a dirty contact | Trace a small signal from input to output; compare channels |
| Hum at twice the mains frequency | Rail ripple is getting through, often from aged reservoir capacitors | Ripple on each rail under load; compare the two |
| Hum at the mains frequency | A ground loop, poor shielding, or one open rectifier diode | Whether it stops with the inputs shorted; then the ripple frequency on each rail |
| Hot at idle | Excess bias, or oscillation | Voltage across the emitter resistors; output on an oscilloscope |
| Rough sound, worst when quiet | Low bias leaves crossover distortion, which is a larger share of a small signal | Voltage across the emitter resistors; waveform near zero at low level |
| Clips early on one peak | One rail or one half of the output stage is weak | Both rails under load, then the driver and output parts on that side |
| Crackle, or a fault that comes and goes | A cracked joint, dirty control, or failing small transistor | Tap gently with an insulated tool; warm and cool one small area at a time |
| Loud thump at switch-on | The muting or relay delay has failed, or the output settles slowly | Output DC before the relay during the first few seconds |

The Marantz manual's own troubleshooting section divides power amplifier faults in much the same way: excessive line consumption, which leads to shorted parts, or none at all, which leads to open ones (*published*, page 6).

## When to Stop

Stop, make it safe, and reconsider when:

- The same part fails twice. The cause has not been found.
- The lamp behaves differently from last time for no known reason.
- Something smells hot and cannot be located.
- A reading makes no sense, or the next step is a guess.
- The work has reached the mains side of the supply without the training or equipment for it.

Notes are part of the method. Each entry needs the test conditions, the reading, and the change made since the last one. One change at a time keeps cause and effect together, and the record of a wrong turn is often what identifies the right one.

## Sources

- *Marantz Service Manual, Model 2275*, pages 6 and 9
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 4
- *Carver M-500t Power Amplifier Service Manual*
- Rod Elliott, *Troubleshooting & Repair Guide*, Elliott Sound Products, for the series lamp, rail resistors, and staged bias setting
- `ee-notebook`, *Dim Bulb Tester* and *Variac*
