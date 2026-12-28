---
title: "Modeling and Simulation"
weight: 20
---

# Modeling and Simulation

A flight simulator can teach a pilot to land in fog. It can also be told that the airplane weighs nothing, and it will fly that airplane just as smoothly.

A circuit simulator is the same. It solves the circuit it is given, exactly as described, and never remarks that the description is wrong. This chapter is about getting useful answers from one, and about noticing the other kind.

Most examples use the 100 W amplifier from [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}). All results are *simulated*, with ngspice 47 and onsemi's device models. The experiments can be repeated with the script in `simulations/methods/`. Nothing here has been measured.

## What a Simulator Does

SPICE appeared at Berkeley in the early 1970s, and most circuit simulators descend from it. The circuit is a list of parts and the nodes they join, called a **netlist**:

```
* RC low-pass: 1 kHz corner
V1  in   0    dc 0 ac 1
R1  in   out  1k
C1  out  0    159.15n
.ac dec 20 10 100k
```

The simulator writes one current equation for each node, and adjusts the voltages until all the currents balance. It adds nothing of its own. Wire has no resistance, ground is perfect, and transistors never burn, unless someone says so.

## Three Questions, Three Analyses

| Analysis | Question | Good for | Blind to |
|----------|----------|----------|----------|
| **Operating point** (`.op`) | Where does everything rest? | Bias, offset, idle current | Anything that moves |
| **AC** (`.ac`) | How do tiny signals pass? | Gain, bandwidth, loop gain, noise | Clipping, slewing, distortion |
| **Transient** (`.tran`) | What happens over time? | Distortion, clipping, faults | Nothing in principle, but slow |

The order matters. AC analysis replaces every transistor with a straight line drawn at its operating point. **If the operating point is wrong, the AC result is wrong too, and still looks smooth.**

### AC Analysis Believes Anything

| Input | AC analysis says | Transient says |
|-------|------------------|----------------|
| 1 V RMS | 28 V RMS | 40 V peak, a clean sine |
| 100 V RMS | **2,829 V RMS** | 46 V peak, heavily clipped |

The rails are 47 V in the transient runs. The AC result is not a bug. It answers the question for a signal too small to notice the rails, and then multiplies.

## Start with a Known Answer

Before a simulator is asked something new, it is asked something old. The RC circuit above must give −3 dB and −45° at 1 kHz.

The same habit scales up. Each new test circuit gets one hand calculation, even a rough one:

- **Idle current** — a voltage across a resistor.
- **Crossover** — g<sub>m</sub> divided by 2πCG.
- **Clipping power** — the peak voltage squared, over twice the load.

If hand and simulator differ by more than about 20%, one of them has a mistake. **Finding which is the most useful hour of the project.**

## Operating Points

The operating point is found by guessing and improving, and sometimes the guessing goes wrong.

During the design of the Class AB amplifier, one run reported a comfortable solution with the output at **+49 V** and 3 A in each output pair. With stricter tolerances, the same circuit rested at −3 mV.

Three checks tell a false state from a real latch-up:

1. **Tighten the tolerances** and solve again.
2. **Run it in time** from the suspicious state. This one fell away from the rail within microseconds.
3. **Overdrive the circuit**, then remove the signal, and see that it recovers.

The third check matters most, because some real amplifiers do latch. It should pass before a real loudspeaker is connected.

> **Rule:** The output voltage, the idle current, and the voltage across each current-setting resistor are read *first*, in every run. The other results mean nothing until these are right.

## Loop Gain

*Frequency Compensation* explains why loop gain matters. Measuring it has a trap.

The loop seems easy to measure if it is cut open. But the loop also holds the output at 0 V. Cut it, and a few millivolts send the output to a rail:

| Method | Output at rest | Loop gain at 1 kHz |
|--------|----------------|--------------------|
| Cut, 0 mV at the feedback input | −49.0 V | −57 dB |
| Cut, −2 mV | −48.7 V | +28 dB |
| Cut, −5 mV | +48.7 V | −4 dB |
| **Closed, with a source inserted** | **0 V** | **+53 dB** |

The first three rows are nonsense, delivered with a straight face.

{{< circuit caption="The loop stays closed at DC, because the inserted source is 0 V. For AC it is 1 V, and the ratio of the voltages on its two sides is the loop gain." >}}
<svg viewBox="0 0 560 230" width="560" role="img" aria-label="Amplifier with a voltage source inserted between its output and the feedback resistor" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M170 30V130L270 80ZM110 55H170M110 55V70M100 70H120M104 74H116M108 78H112M170 105H140V190H190M220 190H290M270 80H480M390 80V118M390 152V190H290M480 80V95M480 125V145M470 145H490M474 149H486M478 153H482M140 190V200"/>
<rect x="190" y="185" width="30" height="10"/><rect x="475" y="95" width="10" height="30"/><rect x="135" y="200" width="10" height="16"/><path d="M130 220H150M134 224H146M140 216V220"/>
<circle cx="390" cy="135" r="17" stroke="#dc2626"/><path d="M381 135q4.500 -9 9 0t9 0" stroke="#dc2626"/>
<g fill="currentColor" stroke="none"><circle cx="390" cy="80" r="3"/><circle cx="140" cy="190" r="3"/><text x="178" y="60">+</text><text x="178" y="110">−</text><text x="205" y="178" text-anchor="middle">22 kΩ</text><text x="152" y="213">806 Ω</text><text x="494" y="114">8 Ω</text><text x="60" y="59">Input</text></g>
<g fill="#2563eb" stroke="none"><text x="390" y="68" text-anchor="middle">A: what comes back</text><text x="330" y="210" text-anchor="middle">B: what is sent in</text></g>
<text x="366" y="140" text-anchor="end" fill="#dc2626" stroke="none">0 V DC, 1 V AC</text>
</svg>
{{< /circuit >}}

The source goes where a low impedance drives a high one. Here that is between the output and the 22 kΩ feedback resistor. Elsewhere, the current must be tested as well as the voltage, and the two results combined. Middlebrook's method does this.

The same trick works on a bench, with a small transformer in place of the source.

## Distortion

Distortion is the hardest thing to simulate well. An amplifier at 0.0002% has harmonics two millionths of the signal, and the simulator has small errors of its own.

### The Simulator Has a Noise Floor

A distortion analyzer is checked with its generator connected straight to its input. A simulator deserves the same. A perfectly linear circuit is run in the same test, and whatever distortion appears belongs to the simulator:

{{< circuit caption="Simulated at 1 kHz. Below 200 steps in each cycle, both lines show mostly the simulator. Above 1000, the amplifier's own distortion remains." >}}
<svg viewBox="0 0 610 312" width="610" role="img" aria-label="Distortion reading against time steps in each cycle, for the amplifier and for a circuit with none" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M80 40H460" opacity="0.25"/><text x="72" y="44" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M80 95H460" opacity="0.25"/><text x="72" y="99" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M80 150H460" opacity="0.25"/><text x="72" y="154" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<path d="M80 205H460" opacity="0.25"/><text x="72" y="209" text-anchor="end" fill="currentColor" stroke="none">0.00001%</text>
<text x="80" y="284" text-anchor="middle" fill="currentColor" stroke="none">50</text>
<text x="137" y="284" text-anchor="middle" fill="currentColor" stroke="none">100</text>
<text x="194" y="284" text-anchor="middle" fill="currentColor" stroke="none">200</text>
<text x="270" y="284" text-anchor="middle" fill="currentColor" stroke="none">500</text>
<text x="327" y="284" text-anchor="middle" fill="currentColor" stroke="none">1000</text>
<text x="384" y="284" text-anchor="middle" fill="currentColor" stroke="none">2000</text>
<text x="460" y="284" text-anchor="middle" fill="currentColor" stroke="none">5000</text>
<text x="270" y="302" text-anchor="middle" fill="currentColor" stroke="none">Steps in each cycle</text>
<path d="M80.0 48.3L137.2 48.3L194.4 77.9L270.0 126.0L327.2 134.2L384.4 134.6L460.0 134.6" stroke="#2563eb" stroke-width="2.2"/>
<text x="468" y="139" text-anchor="start" fill="#2563eb" stroke="none">Amplifier, 1 W</text>
<circle cx="80" cy="48" r="3" fill="#2563eb" stroke="none"/>
<circle cx="137" cy="48" r="3" fill="#2563eb" stroke="none"/>
<circle cx="194" cy="78" r="3" fill="#2563eb" stroke="none"/>
<circle cx="270" cy="126" r="3" fill="#2563eb" stroke="none"/>
<circle cx="327" cy="134" r="3" fill="#2563eb" stroke="none"/>
<circle cx="384" cy="135" r="3" fill="#2563eb" stroke="none"/>
<circle cx="460" cy="135" r="3" fill="#2563eb" stroke="none"/>
<path d="M80.0 83.1L137.2 83.1L194.4 88.6L270.0 155.1L327.2 205.2L384.4 228.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="392" y="232" text-anchor="start" fill="#dc2626" stroke="none">No distortion at all</text>
<circle cx="80" cy="83" r="3" fill="#dc2626" stroke="none"/>
<circle cx="137" cy="83" r="3" fill="#dc2626" stroke="none"/>
<circle cx="194" cy="89" r="3" fill="#dc2626" stroke="none"/>
<circle cx="270" cy="155" r="3" fill="#dc2626" stroke="none"/>
<circle cx="327" cy="205" r="3" fill="#dc2626" stroke="none"/>
<circle cx="384" cy="228" r="3" fill="#dc2626" stroke="none"/>
<text x="80" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Distortion shown by the simulator</text>
</svg>
{{< /circuit >}}

With 100 steps in each cycle, the amplifier seems to have 0.007%. The true answer for this circuit is **0.0002%**. The first would not even look suspicious.

**Two rules follow:**

- The linear circuit should read at least ten times lower than the amplifier.
- Halving the time step should not change the answer. If it does, halve it again.

### Whole Cycles Only

The Fourier transform assumes that the waveform repeats forever. If the sample ends in the middle of a cycle, the join is a jump, and the jump has harmonics.

{{< circuit caption="All three come from the same simulated waveform. Only the green one shows the harmonics, from 95 dB below the signal." >}}
<svg viewBox="0 0 560 280" width="560" role="img" aria-label="Three spectra of one waveform, showing leakage from a broken cycle" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40H510" opacity="0.25"/><text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<path d="M70 110H510" opacity="0.25"/><text x="62" y="114" text-anchor="end" fill="currentColor" stroke="none">−40 dB</text>
<path d="M70 180H510" opacity="0.25"/><text x="62" y="184" text-anchor="end" fill="currentColor" stroke="none">−80 dB</text>
<path d="M70 250H510" opacity="0.25"/><text x="62" y="254" text-anchor="end" fill="currentColor" stroke="none">−120 dB</text>
<text x="114" y="270" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="202" y="270" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="290" y="270" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="378" y="270" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="510" y="270" text-anchor="middle" fill="currentColor" stroke="none">10</text>
<path d="M92.0 81.6L96.4 79.0L100.8 75.5L105.2 70.4L109.6 62.0L114.0 40.0L118.4 53.1L122.8 66.7L127.2 73.9L131.6 78.8L136.0 82.5L140.4 85.5L144.8 87.9L149.2 90.1L153.6 91.9L158.0 93.6L162.4 95.1L166.8 96.4L171.2 97.6L175.6 98.7L180.0 99.8L184.4 100.7L188.8 101.6L193.2 102.5L197.6 103.3L202.0 104.0L206.4 104.8L210.8 105.4L215.2 106.1L219.6 106.7L224.0 107.3L228.4 107.8L232.8 108.4L237.2 108.9L241.6 109.4L246.0 109.9L250.4 110.4L254.8 110.8L259.2 111.2L263.6 111.7L268.0 112.1L272.4 112.5L276.8 112.9L281.2 113.2L285.6 113.6L290.0 114.0L294.4 114.3L298.8 114.7L303.2 115.0L307.6 115.3L312.0 115.6L316.4 115.9L320.8 116.2L325.2 116.5L329.6 116.8L334.0 117.1L338.4 117.4L342.8 117.7L347.2 117.9L351.6 118.2L356.0 118.5L360.4 118.7L364.8 119.0L369.2 119.2L373.6 119.4L378.0 119.7L382.4 119.9L386.8 120.1L391.2 120.4L395.6 120.6L400.0 120.8L404.4 121.0L408.8 121.2L413.2 121.4L417.6 121.7L422.0 121.9L426.4 122.1L430.8 122.3L435.2 122.4L439.6 122.6L444.0 122.8L448.4 123.0L452.8 123.2L457.2 123.4L461.6 123.6L466.0 123.7L470.4 123.9L474.8 124.1L479.2 124.3L483.6 124.4L488.0 124.6L492.4 124.8L496.8 124.9L501.2 125.1L505.6 125.3L510.0 125.4" stroke="#dc2626" stroke-width="1.5"/>
<path d="M92.0 135.0L96.4 125.3L100.8 112.7L105.2 94.5L109.6 58.1L114.0 40.0L118.4 44.1L122.8 77.5L127.2 102.8L131.6 118.3L136.0 129.6L140.4 138.7L144.8 146.2L149.2 152.7L153.6 158.3L158.0 163.1L162.4 168.2L166.8 171.9L171.2 175.8L175.6 179.3L180.0 182.5L184.4 185.6L188.8 188.4L193.2 191.1L197.6 193.6L202.0 199.3L206.4 191.8L210.8 203.9L215.2 202.8L219.6 204.7L224.0 206.5L228.4 208.4L232.8 210.1L237.2 211.8L241.6 213.5L246.0 215.6L250.4 214.7L254.8 219.5L259.2 219.3L263.6 220.8L268.0 222.2L272.4 223.5L276.8 224.7L281.2 226.0L285.6 227.1L290.0 227.8L294.4 226.9L298.8 225.2L303.2 231.8L307.6 232.8L312.0 233.8L316.4 234.8L320.8 235.8L325.2 236.7L329.6 237.6L334.0 238.4L338.4 241.6L342.8 237.1L347.2 242.5L351.6 242.2L356.0 243.0L360.4 243.7L364.8 244.6L369.2 245.4L373.6 246.2L378.0 247.0L382.4 254.2L386.8 237.8L391.2 258.8L395.6 249.5L400.0 250.4L404.4 251.2L408.8 251.8L413.2 252.7L417.6 253.0L422.0 254.1L426.4 255.6L430.8 251.0L435.2 258.8L439.6 255.6L444.0 256.9L448.4 257.5L452.8 258.1L457.2 258.6L461.6 258.8L466.0 258.8L470.4 258.8L474.8 258.8L479.2 251.0L483.6 258.8L488.0 258.8L492.4 258.8L496.8 258.8L501.2 258.8L505.6 258.8L510.0 258.8" stroke="#2563eb" stroke-width="1.5"/>
<path d="M92.0 258.8L96.4 258.8L100.8 258.8L105.2 258.8L109.6 258.8L114.0 40.0L118.4 258.8L122.8 258.8L127.2 258.8L131.6 258.8L136.0 258.8L140.4 258.8L144.8 258.8L149.2 258.8L153.6 258.8L158.0 220.4L162.4 258.8L166.8 258.8L171.2 258.8L175.6 258.8L180.0 258.8L184.4 258.8L188.8 258.8L193.2 258.8L197.6 258.8L202.0 205.4L206.4 258.8L210.8 258.8L215.2 258.8L219.6 258.8L224.0 258.8L228.4 258.8L232.8 258.8L237.2 258.8L241.6 258.8L246.0 245.0L250.4 258.8L254.8 258.8L259.2 258.8L263.6 258.8L268.0 258.8L272.4 258.8L276.8 258.8L281.2 258.8L285.6 258.8L290.0 230.9L294.4 258.8L298.8 258.8L303.2 258.8L307.6 258.8L312.0 258.8L316.4 258.8L320.8 258.8L325.2 258.8L329.6 258.8L334.0 258.0L338.4 258.8L342.8 258.8L347.2 258.8L351.6 258.8L356.0 258.8L360.4 258.8L364.8 258.8L369.2 258.8L373.6 258.8L378.0 248.5L382.4 258.8L386.8 258.8L391.2 258.8L395.6 258.8L400.0 258.8L404.4 258.8L408.8 258.8L413.2 258.8L417.6 258.8L422.0 258.8L426.4 258.8L430.8 258.8L435.2 258.8L439.6 258.8L444.0 258.8L448.4 258.8L452.8 258.8L457.2 258.8L461.6 258.8L466.0 258.8L470.4 258.8L474.8 258.8L479.2 258.8L483.6 258.8L488.0 258.8L492.4 258.8L496.8 258.8L501.2 258.8L505.6 258.8L510.0 258.8" stroke="#16a34a" stroke-width="1.5"/>
<text x="330" y="100" text-anchor="start" fill="#dc2626" stroke="none">10.3 cycles</text>
<text x="330" y="60" text-anchor="start" fill="#2563eb" stroke="none">10.3 cycles, Hann window</text>
<text x="330" y="80" text-anchor="start" fill="#16a34a" stroke="none">10 whole cycles</text>
<text x="70" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">One simulated waveform, 100 W at 1 kHz</text>
</svg>
{{< /circuit >}}

A **window**, such as the Hann window, fades the ends of the sample to hide the join. It helps, but it widens the signal's own peak. A simulation controls its own signal, so whole cycles are always possible, and better.

### Let It Settle

Big capacitors take seconds to settle, and a simulation usually lasts milliseconds. A slow drift adds a small step at the end of each cycle, with harmonics that fall off smoothly. *Designing a Class AB Amplifier* tells how this turned 0.0002% into 0.002%.

At low frequencies the drift is no longer a straight line, and correcting for it fails. The only cure is a longer run. The 20 Hz results in this book ran for 1.2 s of circuit time.

## Models

A device model is a set of numbers, perhaps forty of them, fitted to someone's curves. Four things are worth checking before trust.

### 1. Does It Match the Datasheet?

Each model can be put on a small test bench of its own. For the output transistors, at 5 V and 25 °C:

| Collector current | Datasheet gain (*published*) | MJL3281A model | MJL1302A model |
|---------|-----------|------|------|
| 1 A | 75 to 150 | 84 | 107 |
| 3 A | 75 to 150 | **68** | 78 |
| 5 A | 75 to 150 | **57** | **60** |
| 8 A | 45 or more | 45 | 45 |

At 5 A, both models describe transistors that would fail the maker's own test. Real parts keep their gain better.

Does it matter? The knee was moved until both models stayed within the datasheet's range:

| Test | As used | Gain raised |
|------|---------|-------------|
| 100 W into 8 Ω, 1 kHz | 0.0021% | 0.0016% |
| 100 W into 8 Ω, 20 kHz | 0.0079% | 0.0053% |
| 1 W into 8 Ω, 20 kHz | 0.0029% | 0.0028% |

Here the error makes the amplifier look *worse* than it should, by up to a third at full power. That was luck. The next model may err the other way.

### 2. Does It Respond to Temperature?

Base-emitter voltage should fall by about 2 mV/°C at a steady current. The published models for this amplifier ranged from 0.2 to 3.3. A bias circuit simulated with those would teach the wrong lesson.

### 3. Does It Know How to Die?

Most transistor models have no breakdown voltage, no second breakdown, and no melting point. In the 100 V test above, real input transistors would have been destroyed. The simulated ones carried on.

**So the limits are checked by hand.** For each transistor, the simulator gives the largest voltage, current, and power, and those are compared with the [safe operating area]({{< relref "semiconductor-devices" >}}).

### 4. Are There Two?

Makers sometimes publish more than one model for a part. If both can be run, the difference is a rough guide to what is not known. For one transistor in the design, two published models gave 0.0020% and 0.0035%.

## Real Parts Are Not Typical

A model describes one typical device, and every copy is identical. Real parts vary. **Monte Carlo analysis** builds the circuit many times, with a random error in each part.

{{< circuit caption="Offset with assumed spreads in the input pair and mirror: 2 mV of base voltage, 15% of gain, and 0.33% of resistance, each one standard deviation." >}}
<svg viewBox="0 0 600 268" width="600" role="img" aria-label="Histogram of simulated output offset for 200 amplifiers with random parts" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<rect x="60" y="220" width="32" height="0" fill="#dc2626" stroke="none"/>
<rect x="94" y="210" width="32" height="10" fill="#dc2626" stroke="none"/>
<rect x="128" y="198" width="32" height="22" fill="#2563eb" stroke="none"/>
<rect x="162" y="201" width="32" height="19" fill="#2563eb" stroke="none"/>
<rect x="196" y="140" width="32" height="80" fill="#2563eb" stroke="none"/>
<rect x="230" y="98" width="32" height="122" fill="#2563eb" stroke="none"/>
<rect x="264" y="98" width="32" height="122" fill="#2563eb" stroke="none"/>
<rect x="298" y="89" width="32" height="131" fill="#2563eb" stroke="none"/>
<rect x="332" y="124" width="32" height="96" fill="#2563eb" stroke="none"/>
<rect x="366" y="191" width="32" height="29" fill="#2563eb" stroke="none"/>
<rect x="400" y="217" width="32" height="3" fill="#2563eb" stroke="none"/>
<rect x="434" y="214" width="32" height="6" fill="#2563eb" stroke="none"/>
<rect x="468" y="220" width="32" height="0" fill="#dc2626" stroke="none"/>
<rect x="502" y="220" width="32" height="0" fill="#dc2626" stroke="none"/>
<text x="110" y="204" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="144" y="192" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="178" y="195" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<text x="212" y="134" text-anchor="middle" fill="currentColor" stroke="none">25</text>
<text x="246" y="92" text-anchor="middle" fill="currentColor" stroke="none">38</text>
<text x="280" y="92" text-anchor="middle" fill="currentColor" stroke="none">38</text>
<text x="314" y="83" text-anchor="middle" fill="currentColor" stroke="none">41</text>
<text x="348" y="118" text-anchor="middle" fill="currentColor" stroke="none">30</text>
<text x="382" y="185" text-anchor="middle" fill="currentColor" stroke="none">9</text>
<text x="416" y="211" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="450" y="208" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<text x="94" y="238" text-anchor="middle" fill="currentColor" stroke="none">−24</text>
<text x="162" y="238" text-anchor="middle" fill="currentColor" stroke="none">−16</text>
<text x="230" y="238" text-anchor="middle" fill="currentColor" stroke="none">−8</text>
<text x="298" y="238" text-anchor="middle" fill="currentColor" stroke="none">0</text>
<text x="366" y="238" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<text x="434" y="238" text-anchor="middle" fill="currentColor" stroke="none">16</text>
<text x="502" y="238" text-anchor="middle" fill="currentColor" stroke="none">24</text>
<path d="M60 220H536"/>
<text x="298" y="258" text-anchor="middle" fill="currentColor" stroke="none">Offset at the output, mV</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">200 simulated amplifiers</text>
</svg>
{{< /circuit >}}

The single "typical" run gave 3 mV. The 200 runs spread from −23 to +18 mV, and three went beyond 20 mV. So a real build that reads 12 mV is healthy, and one that reads 60 mV has a fault. **The typical run could not have said that.**

The spreads are *assumed*. The result is only as good as they are.

Distortion at 100 W hardly changed in the 12 amplifiers tested, because the output stage makes most of it. Output devices were not varied here.

## The Circuit That Was Not Drawn

The largest errors come from parts that exist in the metal and not in the netlist. Wire is the best example.

One rail wire carries half of each cycle to the output transistors. Suppose its magnetic field reaches the ground lead of the feedback network, through a mutual inductance of a few nanohenries. A centimeter or so of careless wiring can do that:

| Shared inductance | 100 W, 1 kHz | 100 W, 20 kHz |
|-------------------|--------------|---------------|
| None | 0.002% | 0.008% |
| 1 nH | 0.002% | 0.021% |
| 5 nH | 0.005% | 0.099% |
| 10 nH | 0.010% | 0.20% |

Five nanohenries make the amplifier **twelve times worse** at 20 kHz, with every transistor unchanged. A hand calculation from the 2nd harmonic of the rail current gives 0.094%, which agrees.

This is why a simulated 0.008% is a promise about the *circuit*, and not about the *amplifier*. [PCB Design]({{< relref "pcb-design" >}}) decides the rest.

When a result matters, the missing parts can be drawn in:

- 10 nH for each centimeter of wire, roughly
- The series resistance of each large capacitor
- A supply that sags, in place of ideal rails
- A loudspeaker model, in place of 8 Ω

## Simulate the Faults

A sine wave into 8 Ω is the test that every design passes. The useful surprises are elsewhere:

| Test | What it can reveal |
|------|--------------------|
| Short circuit at the output | A limiter that oscillates |
| Overdrive, then silence | Latching, or slow recovery |
| Square wave into 100 nF and 2 µF | Poor stability |
| Each temperature from cold to hot | Bias that runs away |
| Bias sensor or trimmer open | Whether the failure is safe |
| Rails rising and falling slowly | A thump, or DC at the output |

These cost nothing in a simulator, and a set of output transistors each on the bench.

## How Far to Trust It

| Result | Trust | Why |
|--------|-------|-----|
| DC voltages and currents | Good | Set mostly by resistors |
| Closed-loop gain, bandwidth | Good | Set by feedback parts |
| Loop gain and phase margin | Fair | Strays and layout are missing |
| Comparing two versions of a circuit | Fair to good | Many errors cancel |
| Distortion as a number | Poor to fair | Models, wiring, and layout |
| Idle current over temperature | Poor, until the models are checked | Published models vary widely |
| Survival of a fault | Poor | Models do not break |

**Simulation is best at comparing and at surprising, and weakest at promising.** This ranking is a judgment from the work in this book, not a measurement.

## Keeping It Repeatable

A result that cannot be repeated is a rumor. Each simulation in this book records:

- The simulator and its version
- Where each model came from, and any change made to it
- Tolerances and time step
- The netlist and the script that ran it, in plain text

Device models usually belong to their makers, and many may not be redistributed. The book's scripts download them instead.

## Failure Modes of a Simulation

| Symptom | Likely cause, and why | What to check |
|---------|-----------------------|---------------|
| Harmonics fall smoothly, with no pattern | Drift, or a sample that is not whole cycles | First and last points of the cycle |
| Distortion changes with the time step | The simulator's own floor | The linear circuit |
| Loop gain far too low | Output at a rail | The operating point |
| "Time step too small" | A sudden switch with no capacitance, or a real oscillation | The last moments before it stopped |
| Oscillates only with a long time step | The solver, not the circuit | A shorter step, or the Gear method |
| Never oscillates, but the real one does | Strays and wiring left out | 10 to 100 nH in the long leads |
| Perfect at every temperature | All parts left at 27 °C | The temperature given to each device |

A symptom suggests where to look. It is not a diagnosis, and that holds for simulated amplifiers too.

*Continues in [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}) and [SPICE Models and Simulation Resources]({{< relref "spice-models-and-resources" >}}).*

## Sources

- [ngspice](https://ngspice.sourceforge.io/), version 47, and its [manual](https://ngspice.sourceforge.io/docs.html)
- onsemi, [MJL3281A and MJL1302A datasheet](https://www.onsemi.com/pdf/datasheet/mjl3281a-d.pdf), for the gain limits, and onsemi's SPICE models
- R. D. Middlebrook, "Measurement of Loop Gain in Feedback Systems," *International Journal of Electronics*, 1975. Further reading, not yet reviewed for this page
