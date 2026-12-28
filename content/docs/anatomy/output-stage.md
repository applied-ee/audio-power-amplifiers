---
title: "Output Stage"
weight: 80
---
{{< katex >}}{{< /katex >}}

# Output Stage

Two lumberjacks work a long saw. Each one pulls, then eases off while the other pulls. Neither can push. The strokes themselves are easy. All the skill is in the handover, and a clumsy one jerks the blade at every change of direction.

An output stage works the same way. One half pulls the loudspeaker toward the positive rail, and the other toward the negative. This is where the music finally becomes power, and where most of an amplifier's heat and much of its character are made.

*Calculated* values come from `tools/output-stage/`, an idealized script. *Published* values come from datasheets, service manuals, and articles. Nothing here has been measured.

## The Engineering Problem

The voltage is already right when it arrives. The output stage adds nothing but current, and has to do that without changing the shape of the signal. In the running example it must:

- **Deliver 5 A peaks** into 8 Ω, and 10 A into 4 Ω
- **Hand over cleanly** from one half to the other, 40,000 times a second for a 20 kHz tone
- **Keep the same gain** at every voltage and every current
- **Give off up to about 50 W of heat** into 8 Ω, and twice that into 4 Ω
- **Survive loads that are not resistors**, including a brief short circuit

[Class AB]({{< relref "class-ab" >}}) covers the handover. [Semiconductor Devices]({{< relref "semiconductor-devices" >}}) covers the parts. This chapter is about how they are connected.

## Theory of Operation

### A Follower Corrects Itself

Nearly every output stage is a **follower**. The load hangs from the transistor's emitter, and the output voltage is subtracted from the drive. If the output sags, more voltage appears between base and emitter, and the transistor conducts harder until the sag is almost gone.

That is negative feedback with no extra parts. The gain comes out just below 1, and what remains is a small resistance in series with the load:

$$Gain = \frac{R_L}{R_L + r_{out}}$$

**All of the stage's distortion comes from r<sub>out</sub> changing during the cycle.** A constant 0.3 Ω would only make the music slightly quieter.

### Where the Change Comes From

- **Near zero**, one device is letting go and the other is taking hold. This is crossover distortion. It lies in a narrow band that every signal passes through, so quiet music suffers as well.
- **At large current**, the output device's gain falls and its driver has to work harder. Self calls this large-signal nonlinearity. It grows as the load impedance falls.
- **At high frequency**, a device that turns off late is still conducting when its partner starts. [Driver Stage]({{< relref "driver-stage" >}}) covers this one.

### Feedback Inside the Stage

A better stage is one that corrects itself more strongly. That can be done with a device of higher transconductance, or by adding gain *inside* the follower. The second is the compound pair.

## Circuit Topologies

{{< circuit caption="The upper half of three output stages. The lower half mirrors each one. Emitter resistors are in red." >}}
<svg viewBox="0 0 690 330" width="690" role="img" aria-label="Upper halves of three output stages: an emitter follower with an NPN driver and NPN output, a compound pair with an NPN driver and PNP output, and a MOSFET follower" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M20 40H215M15 120H52M68 40V100M68 140V212M68 248V280H215M68 180H132M148 40V160M148 200V215M148 251V280"/>
<circle cx="60" cy="120" r="22"/><path d="M52 106V134M52 114L68 100M52 126L68 140"/><path d="M68 140l-10 -3l5 -6z" fill="currentColor"/>
<circle cx="140" cy="180" r="22"/><path d="M132 166V194M132 174L148 160M132 186L148 200"/><path d="M148 200l-10 -3l5 -6z" fill="currentColor"/>
<path d="M62 212h12v36h-12z"/><path d="M142 215h12v36h-12z" stroke="#dc2626"/>
<path d="M255 40H450M250 160H287M303 40V48M303 74V140M303 180V205H383M303 85H367M383 40V65M383 105V215M383 251V280H450"/>
<circle cx="295" cy="160" r="22"/><path d="M287 146V174M287 154L303 140M287 166L303 180"/><path d="M303 180l-10 -3l5 -6z" fill="currentColor"/>
<circle cx="375" cy="85" r="22"/><path d="M367 71V99M367 79L383 65M367 91L383 105"/><path d="M368 78l10 -3l-6 -7z" fill="currentColor"/>
<path d="M297 48h12v26h-12z"/><path d="M377 215h12v36h-12z" stroke="#dc2626"/>
<path d="M490 40H685M485 150H505M541 150H584M584 132V168M591 128V138M591 145V155M591 162V172M591 133H610V40M591 167H610V215M591 150H610V167M610 251V280H685"/><path d="M593 150l9 -4v8z" fill="currentColor"/><circle cx="596" cy="150" r="28"/>
<path d="M505 144h36v12h-36z"/><path d="M604 215h12v36h-12z" stroke="#dc2626"/>
<g fill="currentColor" stroke="none"><circle cx="68" cy="180" r="3"/><circle cx="148" cy="280" r="3"/><circle cx="303" cy="85" r="3"/><circle cx="383" cy="205" r="3"/>
<text x="20" y="20" font-weight="bold">Emitter follower</text><text x="255" y="20" font-weight="bold">Compound pair</text><text x="490" y="20" font-weight="bold">MOSFET follower</text>
<text x="215" y="300" text-anchor="end">Output</text><text x="450" y="300" text-anchor="end">Output</text><text x="685" y="300" text-anchor="end">Output</text>
<text x="88" y="112">Driver</text><text x="168" y="174">Output</text><text x="168" y="189">device</text><text x="323" y="164">Driver</text><text x="403" y="80">Output</text><text x="403" y="95">device</text><text x="523" y="174" text-anchor="middle">Stopper</text><text x="630" y="146">Output</text><text x="630" y="161">device</text></g>
</svg>
{{< /circuit >}}

**Emitter follower.** Driver and output device are two followers in a row. Simple, stable, and tolerant. Two or three base-emitter junctions sit between input and output, and both of the hot ones affect the bias.

**Compound (Sziklai) pair.** The output device is the *opposite* type, turned upside down. The driver compares the output with the input, and the output device supplies whatever current is needed to make them match. Only the driver's junction stands between input and output. It is more accurate, and it is a small high-speed feedback loop that can oscillate.

**MOSFET follower.** One device, no steady drive current, and a small resistor at the gate to stop oscillation. Its low transconductance leaves a larger r<sub>out</sub>, which changes more over the cycle.

**Quasi-complementary.** An emitter follower above and a compound pair below, so that both output devices can be NPN. It dates from a time when good PNP power transistors were scarce or expensive. The two halves have different gains, and the mismatch makes even harmonics that feedback has to remove. It still turns up in older equipment and in many amplifier ICs.

### Emitter Resistors

They do four jobs at once: steady the bias, share current between parallel devices, give the protection circuit something to sense, and set part of r<sub>out</sub>. Typical values run from 0.1 to 0.47 Ω.

Self argues for 0.1 Ω. It wastes less voltage, and it halves the gain step if the bias is ever set too high. The price is a bias network that has to be more accurate.

### Devices in Parallel

A second pair is added for heat and safe operating area, and it also lowers distortion. Each device works at half the current, where its gain has not yet fallen. Self reports that doubling the devices cut distortion by about 1.9 times, and that into 4 Ω at 80 W it went from 0.009% to 0.0045% (*published*, measured on a complete amplifier).

[Semiconductor Devices]({{< relref "semiconductor-devices" >}}) shows how well two devices share with 0.22 Ω in each emitter.

## Mathematical Model

### Output Resistance

For one conducting bipolar device, r<sub>out</sub> is the emitter resistor, plus the junction's own 26 mV / I, plus the driver's effect divided by the output device's gain. Without any overall feedback, the model gives:

| Stage | r<sub>out</sub> at large signals | Damping factor before feedback |
|-------|-----------------------------------|-------------------------------|
| Emitter follower | 0.29 Ω | 28 |
| Compound pair | 0.24 Ω | 34 |
| Vertical MOSFET | 0.45 Ω | 18 |
| Lateral MOSFET | 1.1 Ω | 7 |

Overall feedback divides these by the loop gain. That is why finished amplifiers have damping factors in the hundreds at low frequency, and why the figure falls as frequency rises.

### Lost Voltage

No stage can bring the output all the way to the rail. At 5 A, the voltage between the stage's input and the loudspeaker is:

| Stage | Lost at 5 A |
|-------|-------------|
| Compound pair, 0.22 Ω | 1.8 V |
| Emitter follower, 0.22 Ω | 2.7 V |
| Lateral MOSFET | 6.2 V |
| Vertical MOSFET, 0.22 Ω | 6.5 V |

The VAS needs a volt or two of its own as well. From 45 V rails, 4 V more loss lowers the maximum power by about a fifth. Many MOSFET amplifiers give the earlier stages a higher supply to win it back.

### How Many Pairs?

At the worst level into a resistor, a Class B stage gives off:

$$P_{max} = \frac{2 V_{rail}^2}{\pi^2 R_L}$$

That is 51 W into 8 Ω from 45 V rails, and 103 W into 4 Ω. Heat alone would allow one pair of 150 W devices. Safe operating area does not. The percentages below are the highest share of a 2SC3857's DC limit used by each device, with its case at 25 °C:

| Load | One pair | Two pairs | Three pairs |
|------|----------|-----------|-------------|
| 8 Ω resistor | 42% | 21% | 14% |
| 4 Ω resistor | 84% | 42% | 28% |
| Model loudspeaker at 200 Hz | 97% | 49% | 32% |
| 8 Ω at 45° | 106% | 53% | 35% |
| 4 Ω at 45° | 213% | 107% | 71% |

With the case at 75 °C, the limit set by heat is 40% lower, so anything above about 60% is suspect. The DC limit is a strict judge for music, as *Semiconductor Devices* explains. Even so, **one pair is an 8 Ω design, and an amplifier meant for 4 Ω loudspeakers wants two or three.**

## In the Three Amplifiers

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Topology | Compound pair | Emitter follower, three stages | Emitter follower, three stages |
| Output pairs, each channel | 1 | 1 | 2 |
| Rated power, 8 Ω | 75 W | 80 W | 200 W |
| Emitter resistors | 0.2 Ω | 0.47 Ω, with 0.75 Ω bridging the two | 0.22 Ω for each device |
| Voltage across both, at idle | 10 mV | 15 mV | Not derived |
| Peak current, each device | 4.3 A | 4.5 A | 3.5 A |

Part numbers and resistor values are *published*; currents are *calculated*.

**The Marantz is biased correctly for what it is.** In an emitter follower, 10 mV would be far too low. In a compound pair the best setting is only a few millivolts, because the output device's own junction is inside the local loop. In the model, 25 mA is comfortably enough.

**The Onkyo's bridging resistor** is unusual. At idle, both 0.47 Ω resistors carry the standing current as usual. When one device conducts alone, its current can also take the path through 0.75 Ω and the other 0.47 Ω. The effective resistance is then about 0.34 Ω. Less voltage is lost on peaks than with 0.47 Ω alone, and the bias still gets much of the steadying effect. The manual does not explain it, so this purpose is *inferred*. The idle setting of 15 mV is low for a follower, and the high loop gain is left to clean up the rest.

**The Carver** has two pairs, but its output devices also have help that no graph above shows: [rail switching]({{< relref "class-g-and-h" >}}). Most of the time they work from ±40 V, not ±74 V.

## Design Trade-offs

| | Emitter follower | Compound pair | Lateral MOSFET | Vertical MOSFET |
|---|---|---|---|---|
| Distortion before feedback | Low | Lowest | Highest | High |
| Bias stability | Needs careful tracking | Easier: only the driver matters | Steadies itself | Needs careful tracking |
| Accuracy needed in the bias | Moderate | High: the best setting is narrow | Forgiving | Forgiving |
| Local stability | Good | Prone to oscillation | Good, with gate stoppers | Good, with gate stoppers |
| Turn-off | Best, in Type II form | Limited by its resistor | Fast, if the driver can supply the charge | The same |
| Lost voltage | Medium | Least | Large | Large |
| Safe operating area | Limited by second breakdown | The same | Limited by heat | Needs checking for linear use |

There is an old argument about which one sounds best. In a finished amplifier with ample feedback, the differences in this table shrink a great deal. Elliott, after comparing the first two in simulation, sees "no reason to believe that there will be any audible difference".

## Simulation

The gain of each stage as its output moves from one rail to the other. A perfect stage would be a horizontal line:

{{< circuit caption="Calculated, no feedback. Idle current is set for the flattest gain into 8 Ω: 106 mA for the follower and 8 mA for the compound pair." >}}
<svg viewBox="0 0 600 312" width="600" role="img" aria-label="Gain against output voltage for an emitter follower and a compound pair at 8 and 4 ohms" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M185 40V240M310 40V240M435 40V240M560 40V240M60 240H560M60 200H560M60 160H560M60 120H560M60 80H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M61.6 105.8L62.5 105.8L63.4 105.9L64.3 105.8L65.2 105.8L66.1 105.9L67.0 105.8L67.9 105.9L68.8 105.9L69.6 105.8L70.5 105.9L71.4 105.9L72.3 105.9L73.2 106.0L74.0 105.9L74.9 105.9L75.8 106.0L76.7 105.9L77.5 106.0L78.4 106.0L79.3 105.9L80.1 106.0L81.0 106.0L81.8 105.9L82.7 106.0L83.6 106.1L84.4 106.0L85.3 106.1L86.1 106.1L87.0 106.0L87.8 106.1L88.7 106.1L89.5 106.0L90.3 106.1L91.2 106.1L92.0 106.1L92.9 106.1L93.7 106.1L94.5 106.1L95.4 106.2L96.2 106.2L97.0 106.1L97.8 106.2L98.7 106.2L99.5 106.2L100.3 106.2L101.1 106.3L101.9 106.2L102.7 106.2L103.6 106.3L104.4 106.2L105.2 106.3L106.0 106.3L106.8 106.3L107.6 106.3L108.4 106.3L109.2 106.3L110.0 106.3L110.8 106.4L111.6 106.4L112.4 106.3L113.2 106.4L114.0 106.4L114.8 106.3L115.5 106.4L116.3 106.5L117.1 106.4L117.9 106.4L118.7 106.5L119.5 106.5L120.2 106.4L121.0 106.5L121.8 106.5L122.5 106.5L123.3 106.5L124.1 106.5L124.8 106.6L125.6 106.5L126.4 106.6L127.1 106.6L127.9 106.6L128.6 106.6L129.4 106.6L130.2 106.7L130.9 106.6L132.4 106.7L133.9 106.7L135.4 106.7L136.9 106.7L138.3 106.8L139.8 106.8L141.2 106.9L142.7 106.8L144.1 106.9L145.6 106.9L147.0 107.0L148.4 106.9L149.8 107.0L151.2 107.0L152.6 107.1L154.0 107.0L155.4 107.1L156.8 107.1L158.1 107.2L159.5 107.2L160.9 106.9L162.2 107.0L163.6 106.9L164.9 107.0L166.2 107.0L167.6 107.0L168.9 107.1L170.2 107.1L171.5 107.2L172.8 107.2L174.1 107.2L175.4 107.3L176.7 107.3L177.9 107.3L179.2 107.4L180.5 107.4L181.7 107.4L183.0 107.5L184.2 107.5L185.4 107.5L186.7 107.6L187.9 107.7L189.1 107.7L190.3 107.7L191.5 107.8L192.7 107.8L193.9 107.9L195.0 107.9L196.2 107.9L197.4 108.0L198.5 108.0L199.7 108.1L200.8 108.1L201.9 108.2L203.1 108.2L204.2 108.3L205.3 108.3L206.4 108.4L207.5 108.4L208.6 108.5L209.7 108.4L210.8 108.2L211.8 108.2L212.9 108.3L214.0 108.3L215.0 108.4L216.1 108.4L217.1 108.5L218.2 108.6L219.2 108.6L220.2 108.7L221.2 108.7L222.2 108.8L223.2 108.9L224.2 108.9L225.2 109.0L226.2 109.1L227.2 109.1L228.2 109.2L229.1 109.3L230.1 109.3L231.0 109.4L232.0 109.4L232.9 109.5L233.8 109.6L234.7 109.7L235.7 109.7L236.6 109.8L237.5 109.9L238.4 110.0L239.2 110.0L240.1 110.1L241.0 110.2L241.9 110.3L242.7 110.4L243.6 110.5L244.4 110.5L245.3 110.6L246.1 110.7L246.9 110.8L247.7 110.9L248.6 111.0L249.4 111.1L250.2 111.2L251.0 111.3L251.7 111.4L252.5 111.5L253.3 111.6L254.1 111.7L254.8 111.8L255.6 111.9L256.7 112.1L257.8 112.2L258.9 112.4L260.0 112.5L261.0 112.6L262.1 112.9L263.1 113.0L264.1 113.2L265.1 113.4L266.1 113.6L267.1 113.8L268.1 114.0L269.0 114.3L269.9 114.5L270.8 114.7L271.7 115.0L272.6 115.2L273.5 115.4L274.4 115.7L275.2 115.9L276.0 116.2L276.9 116.5L277.7 116.7L278.4 117.0L279.2 117.3L280.0 117.5L281.0 117.9L282.0 118.3L282.9 118.6L283.8 118.9L284.7 119.2L285.6 119.3L286.5 119.5L287.3 119.7L288.1 119.9L289.0 120.0L289.7 120.1L290.5 120.1L291.4 120.0L292.3 119.8L293.2 119.4L294.1 119.0L294.9 118.4L295.8 117.8L296.5 117.1L297.3 116.3L298.1 115.5L299.0 114.5L299.8 113.5L300.7 112.6L301.5 111.8L302.2 111.0L303.1 110.2L303.9 109.5L304.6 108.9L305.4 108.3L306.3 107.9L307.1 107.5L307.9 107.2L308.6 107.0L309.4 106.9L310.1 106.9L310.9 107.0L311.7 107.1L312.4 107.3L313.2 107.6L314.0 108.0L314.8 108.5L315.6 109.0L316.3 109.6L317.2 110.4L318.0 111.2L318.8 112.0L319.6 112.9L320.5 113.9L321.3 114.8L322.2 115.8L323.0 116.6L323.8 117.3L324.6 118.0L325.4 118.7L326.3 119.2L327.1 119.6L328.0 119.9L328.9 120.0L329.7 120.1L330.5 120.1L331.2 120.0L332.1 119.9L332.9 119.7L333.7 119.4L334.6 119.2L335.5 119.1L336.4 118.8L337.3 118.5L338.3 118.1L339.3 117.8L340.3 117.4L341.0 117.1L341.8 116.9L342.6 116.7L343.4 116.4L344.2 116.1L345.1 115.8L345.9 115.6L346.8 115.4L347.7 115.1L348.6 114.9L349.5 114.7L350.4 114.4L351.3 114.2L352.3 114.0L353.2 113.8L354.2 113.6L355.2 113.3L356.2 113.1L357.2 112.9L358.3 112.8L359.3 112.6L360.4 112.5L361.5 112.4L362.6 112.2L363.7 112.0L364.8 111.9L365.5 111.7L366.3 111.7L367.1 111.5L367.9 111.4L368.6 111.4L369.4 111.2L370.2 111.1L371.0 111.1L371.8 111.0L372.7 110.9L373.5 110.8L374.3 110.7L375.2 110.6L376.0 110.5L376.8 110.4L377.7 110.4L378.6 110.3L379.4 110.2L380.3 110.1L381.2 110.0L382.1 109.9L383.0 109.9L383.9 109.8L384.8 109.7L385.7 109.6L386.6 109.6L387.6 109.5L388.5 109.4L389.5 109.3L390.4 109.3L391.4 109.2L392.3 109.2L393.3 109.1L394.3 109.0L395.3 109.0L396.3 108.9L397.3 108.8L398.3 108.8L399.3 108.7L400.3 108.6L401.3 108.6L402.4 108.5L403.4 108.5L404.4 108.4L405.5 108.4L406.6 108.3L407.6 108.3L408.7 108.2L409.8 108.3L410.9 108.5L412.0 108.4L413.1 108.4L414.2 108.3L415.3 108.3L416.4 108.2L417.5 108.2L418.6 108.1L419.8 108.1L420.9 108.1L422.1 108.0L423.2 108.0L424.4 107.9L425.6 107.9L426.7 107.8L427.9 107.8L429.1 107.7L430.3 107.7L431.5 107.7L432.7 107.6L434.0 107.6L435.2 107.6L436.4 107.5L437.7 107.5L438.9 107.4L440.2 107.4L441.4 107.3L442.7 107.3L444.0 107.3L445.2 107.2L446.5 107.2L447.8 107.2L449.1 107.1L450.4 107.1L451.8 107.1L453.1 107.0L454.4 107.0L455.8 107.0L457.1 107.0L458.5 106.9L459.8 106.9L461.2 107.2L462.5 107.1L463.9 107.1L465.3 107.1L466.7 107.1L468.1 107.0L469.5 107.0L470.9 107.0L472.3 106.9L473.7 106.9L475.2 106.9L476.6 106.9L478.0 106.8L479.5 106.8L480.9 106.8L482.4 106.8L483.9 106.7L485.4 106.7L486.9 106.7L488.3 106.6L489.8 106.7L490.6 106.6L491.4 106.6L492.1 106.6L492.9 106.6L493.6 106.6L494.4 106.5L495.2 106.6L495.9 106.5L496.7 106.5L497.5 106.5L498.2 106.5L499.0 106.5L499.8 106.4L500.5 106.5L501.3 106.5L502.1 106.4L502.9 106.4L503.7 106.5L504.5 106.4L505.2 106.3L506.0 106.4L506.8 106.4L507.6 106.3L508.4 106.4L509.2 106.4L510.0 106.3L510.8 106.3L511.6 106.3L512.4 106.3L513.2 106.3L514.0 106.3L514.8 106.3L515.6 106.2L516.4 106.3L517.3 106.2L518.1 106.2L518.9 106.3L519.7 106.2L520.5 106.2L521.3 106.2L522.2 106.2L523.0 106.1L523.8 106.2L524.6 106.2L525.5 106.1L526.3 106.1L527.1 106.1L528.0 106.1L528.8 106.1L529.7 106.1L530.5 106.0L531.3 106.1L532.2 106.1L533.0 106.0L533.9 106.1L534.7 106.1L535.6 106.0L536.4 106.1L537.3 106.0L538.2 105.9L539.0 106.0L539.9 106.0L540.7 105.9L541.6 106.0L542.5 106.0L543.3 105.9L544.2 106.0L545.1 105.9L546.0 105.9L546.8 106.0L547.7 105.9L548.6 105.9L549.5 105.9L550.4 105.8L551.2 105.9L552.1 105.9L553.0 105.8L553.9 105.9L554.8 105.8L555.7 105.8L556.6 105.9L557.5 105.8L558.4 105.8" stroke="#dc2626" stroke-width="2"/>
<path d="M61.1 167.5L62.4 167.5L63.7 167.4L65.0 167.4L66.3 167.3L67.5 167.2L68.8 167.2L70.1 167.2L71.4 167.3L72.6 167.4L73.9 167.4L75.2 167.5L76.4 167.5L77.7 167.6L78.9 167.5L80.2 167.5L81.4 167.5L82.7 167.4L83.9 167.4L85.1 167.4L86.4 167.3L87.6 167.3L88.8 167.3L90.0 167.3L91.2 167.3L92.4 167.4L93.6 167.4L94.9 167.4L96.1 167.4L97.2 167.5L98.4 167.5L99.6 167.5L100.8 167.5L102.0 167.6L103.2 167.6L104.3 167.6L105.5 167.6L106.7 167.6L107.9 167.6L109.0 167.6L110.2 167.6L111.3 167.6L112.5 167.6L113.6 167.6L114.8 167.6L115.9 167.6L117.0 167.6L118.2 167.6L119.3 167.6L120.4 167.6L121.5 167.6L122.6 167.6L123.8 167.6L124.9 167.6L126.0 167.6L127.1 167.6L128.2 167.6L129.3 167.7L130.4 167.7L131.5 167.7L132.5 167.8L133.6 167.9L134.7 167.9L135.8 168.0L136.8 167.9L137.9 167.9L139.0 167.9L140.0 167.8L141.1 167.8L142.1 167.8L143.2 167.8L144.2 167.8L145.3 167.9L146.3 168.0L147.3 168.1L148.4 168.1L149.4 168.1L150.4 168.0L151.4 168.0L152.5 167.9L153.5 167.9L154.5 168.0L155.5 168.1L156.5 168.2L157.5 168.2L158.5 168.1L159.5 168.1L160.5 168.0L161.5 168.1L162.4 168.3L163.4 168.4L164.4 168.3L165.4 168.2L166.3 168.2L167.3 168.2L168.2 168.4L169.2 168.5L170.1 168.4L171.1 168.3L172.0 168.3L173.0 168.4L173.9 168.5L174.9 168.5L175.8 168.5L176.7 168.4L177.6 168.5L178.6 168.7L179.5 168.6L180.4 168.5L181.3 168.5L182.2 168.7L183.1 168.7L184.0 168.7L184.9 167.9L185.8 167.4L186.7 167.5L187.6 167.5L188.5 167.4L189.4 167.6L190.3 167.6L191.1 167.5L192.0 167.6L192.9 167.8L193.8 167.7L194.6 167.6L195.5 167.9L196.3 167.8L197.2 167.7L198.1 167.9L198.9 167.9L199.7 167.9L200.6 168.0L201.4 168.0L202.3 168.0L203.1 168.1L203.9 168.1L204.7 168.1L205.6 168.3L206.4 168.2L207.2 168.2L208.0 168.4L208.8 168.3L209.6 168.4L210.4 168.5L211.2 168.4L212.0 168.6L212.8 168.5L213.6 168.6L214.3 168.7L215.1 168.6L215.9 168.8L216.7 168.7L217.4 168.8L218.2 168.8L218.9 168.9L219.7 169.0L220.5 168.9L221.6 169.1L222.7 169.2L223.8 169.2L224.9 169.2L226.0 169.3L227.1 169.5L228.1 169.5L229.2 169.5L230.3 169.7L231.3 169.8L232.4 169.8L233.4 169.9L234.4 170.0L235.4 169.5L236.4 169.6L237.5 169.7L238.5 169.7L239.4 169.9L240.4 169.9L241.4 170.1L242.4 170.1L243.3 170.3L244.3 170.3L245.2 170.5L246.2 170.5L247.1 170.7L248.0 170.7L248.9 170.9L249.8 171.0L250.7 171.1L251.6 171.2L252.5 171.3L253.4 171.5L254.3 171.6L255.1 171.7L256.0 171.8L256.8 172.0L257.6 172.1L258.5 172.2L259.3 172.4L260.1 172.0L260.9 172.0L261.7 172.1L262.5 172.3L263.3 172.4L264.1 172.6L264.9 172.7L265.6 172.9L266.4 173.1L267.4 173.3L268.3 173.6L269.3 173.8L270.3 174.0L271.2 174.3L272.1 174.6L273.1 174.9L274.0 175.2L274.8 175.4L275.7 175.8L276.6 176.0L277.4 176.4L278.3 176.7L279.1 177.1L279.9 177.4L280.7 177.8L281.5 178.2L282.2 178.5L283.0 178.9L283.9 179.4L284.8 180.0L285.7 180.3L286.6 180.9L287.4 181.5L288.2 182.1L289.0 182.8L289.8 183.5L290.6 184.2L291.5 185.1L292.3 186.1L293.2 186.9L294.0 188.0L294.7 188.9L295.5 189.9L296.3 191.0L297.1 192.1L297.9 192.6L298.8 193.5L299.6 193.9L300.3 194.0L301.2 193.4L302.0 192.2L302.7 190.2L303.5 187.5L304.3 184.5L305.1 181.3L305.9 178.0L306.7 175.2L307.4 172.9L308.2 171.2L308.9 170.1L309.7 169.6L310.4 169.6L311.2 170.2L312.0 171.5L312.7 173.3L313.5 175.8L314.3 178.8L315.2 182.1L316.0 185.5L316.7 188.4L317.5 190.9L318.3 192.7L319.1 193.7L319.9 194.0L320.7 193.8L321.5 193.2L322.3 192.3L323.1 191.8L323.9 190.7L324.8 189.6L325.5 188.6L326.3 187.7L327.1 186.6L328.0 185.7L328.8 184.8L329.7 183.9L330.5 183.2L331.3 182.5L332.1 181.9L332.9 181.2L333.8 180.6L334.7 180.1L335.6 179.8L336.5 179.3L337.4 178.8L338.2 178.4L338.9 177.9L339.7 177.6L340.5 177.3L341.3 176.9L342.2 176.6L343.0 176.2L343.9 175.9L344.7 175.6L345.6 175.3L346.5 175.0L347.4 174.7L348.3 174.4L349.3 174.2L350.2 173.9L351.2 173.7L352.1 173.4L353.1 173.2L353.9 173.0L354.6 172.9L355.4 172.7L356.2 172.5L357.0 172.4L357.7 172.2L358.5 172.1L359.4 171.9L360.2 172.3L361.0 172.3L361.8 172.2L362.6 172.1L363.5 171.9L364.3 171.8L365.2 171.7L366.0 171.6L366.9 171.4L367.8 171.3L368.7 171.2L369.6 171.0L370.5 171.0L371.4 170.8L372.3 170.7L373.2 170.6L374.1 170.5L375.1 170.4L376.0 170.3L377.0 170.2L377.9 170.0L378.9 170.0L379.9 169.8L380.9 169.8L381.9 169.7L382.9 169.6L383.9 169.6L384.9 169.5L385.9 170.0L387.0 169.9L388.0 169.7L389.0 169.7L390.1 169.7L391.2 169.5L392.2 169.4L393.3 169.4L394.4 169.4L395.5 169.2L396.6 169.1L397.7 169.1L398.8 169.1L399.9 169.0L400.7 168.9L401.4 168.9L402.2 168.7L403.0 168.8L403.7 168.7L404.5 168.7L405.3 168.7L406.1 168.6L406.8 168.6L407.6 168.4L408.4 168.5L409.2 168.5L410.0 168.3L410.8 168.4L411.6 168.3L412.4 168.3L413.2 168.3L414.0 168.1L414.9 168.2L415.7 168.2L416.5 168.0L417.3 168.1L418.2 168.1L419.0 167.9L419.8 168.0L420.7 168.0L421.5 167.8L422.4 167.9L423.2 167.9L424.1 167.7L424.9 167.8L425.8 167.8L426.7 167.6L427.5 167.6L428.4 167.7L429.3 167.6L430.2 167.5L431.1 167.5L432.0 167.6L432.8 167.4L433.7 167.4L434.6 167.8L435.5 168.8L436.4 168.6L437.3 168.6L438.2 168.6L439.2 168.7L440.1 168.6L441.0 168.4L441.9 168.5L442.8 168.6L443.7 168.6L444.7 168.4L445.6 168.3L446.5 168.4L447.5 168.5L448.4 168.5L449.4 168.4L450.3 168.2L451.3 168.3L452.2 168.3L453.2 168.4L454.2 168.4L455.1 168.2L456.1 168.1L457.1 168.1L458.1 168.2L459.0 168.2L460.0 168.3L461.0 168.2L462.0 168.1L463.0 168.0L464.0 168.0L465.0 168.1L466.0 168.1L467.0 168.2L468.0 168.1L469.1 168.0L470.1 168.0L471.1 167.9L472.1 167.8L473.2 167.9L474.2 167.9L475.2 168.0L476.3 168.0L477.3 168.0L478.4 168.0L479.4 167.9L480.5 167.8L481.6 167.8L482.6 167.7L483.7 167.7L484.8 167.7L485.8 167.7L486.9 167.7L488.0 167.8L489.1 167.8L490.2 167.8L491.3 167.8L492.4 167.8L493.5 167.9L494.6 167.8L495.7 167.8L496.8 167.8L497.9 167.7L499.0 167.7L500.1 167.7L501.3 167.6L502.4 167.6L503.5 167.6L504.7 167.6L505.8 167.6L507.0 167.5L508.1 167.5L509.3 167.5L510.4 167.5L511.6 167.5L512.7 167.5L513.9 167.5L515.1 167.5L516.2 167.5L517.4 167.5L518.6 167.5L519.8 167.5L521.0 167.5L522.2 167.5L523.3 167.5L524.5 167.5L525.7 167.5L527.0 167.6L528.2 167.6L529.4 167.6L530.6 167.6L531.8 167.6L533.0 167.6L534.3 167.5L535.5 167.5L536.7 167.4L538.0 167.4L539.2 167.3L540.4 167.3L541.7 167.2L542.9 167.2L544.2 167.3L545.5 167.3L546.7 167.4L548.0 167.4L549.3 167.5L550.5 167.5L551.8 167.5L553.1 167.5L554.4 167.4L555.7 167.3L557.0 167.3L558.3 167.2" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4"/>
<path d="M61.2 95.9L62.1 95.9L63.1 95.9L64.0 95.9L65.0 95.9L65.9 95.9L66.9 95.9L67.8 95.9L68.8 96.0L69.7 95.9L70.7 95.9L71.6 96.0L72.5 95.9L73.5 95.9L74.4 96.0L75.3 95.9L76.3 95.9L77.2 96.0L78.1 96.0L79.0 95.9L80.0 96.0L80.9 96.0L81.8 95.9L82.7 96.0L83.6 96.0L84.5 95.9L85.4 96.0L86.3 96.0L87.3 96.0L88.2 96.0L89.1 96.0L90.0 96.0L90.8 96.0L91.7 96.0L92.6 96.1L93.5 96.0L94.4 96.0L95.3 96.1L96.2 96.1L97.1 96.0L97.9 96.1L98.8 96.1L99.7 96.0L100.6 96.0L101.4 96.1L102.3 96.1L103.2 96.0L104.1 96.1L104.9 96.1L105.8 96.1L106.6 96.1L107.5 96.1L108.4 96.1L109.2 96.1L110.1 96.1L110.9 96.1L111.8 96.2L112.6 96.1L113.5 96.1L114.3 96.2L115.1 96.2L116.0 96.1L116.8 96.1L117.6 96.2L118.5 96.2L119.3 96.2L120.1 96.2L121.0 96.2L121.8 96.2L122.6 96.2L123.4 96.2L124.2 96.2L125.1 96.2L125.9 96.2L126.7 96.2L127.5 96.2L128.3 96.2L129.1 96.3L129.9 96.2L130.7 96.2L131.5 96.3L132.3 96.3L133.1 96.3L133.9 96.2L134.7 96.3L135.5 96.3L136.3 96.3L137.1 96.3L137.9 96.3L138.6 96.3L139.4 96.3L140.2 96.4L141.0 96.3L141.7 96.3L142.5 96.3L143.3 96.4L144.1 96.4L144.8 96.3L145.6 96.3L146.4 96.4L147.1 96.4L147.9 96.4L148.6 96.4L149.4 96.4L150.1 96.4L150.9 96.4L152.4 96.4L153.9 96.4L155.4 96.5L156.8 96.5L158.3 96.5L159.8 96.4L161.2 96.2L162.7 96.2L164.1 96.2L165.5 96.2L167.0 96.2L168.4 96.2L169.8 96.3L171.2 96.3L172.6 96.3L174.0 96.3L175.4 96.3L176.7 96.4L178.1 96.4L179.5 96.4L180.8 96.4L182.1 96.4L183.5 96.4L184.8 96.4L186.1 96.4L187.4 96.5L188.7 96.5L190.0 96.5L191.3 96.5L192.6 96.5L193.9 96.6L195.1 96.6L196.4 96.6L197.6 96.6L198.9 96.6L200.1 96.7L201.3 96.7L202.6 96.7L203.8 96.7L205.0 96.7L206.2 96.8L207.4 96.8L208.5 96.8L209.7 96.7L210.9 96.4L212.0 96.5L213.2 96.5L214.3 96.5L215.5 96.5L216.6 96.6L217.8 96.6L218.9 96.6L220.0 96.6L221.1 96.6L222.2 96.7L223.3 96.7L224.4 96.7L225.4 96.7L226.5 96.8L227.6 96.8L228.6 96.8L229.7 96.8L230.7 96.9L231.7 96.9L232.7 96.9L233.8 96.9L234.8 97.0L235.8 97.0L236.8 97.0L237.7 97.1L238.7 97.1L239.7 97.1L240.6 97.2L241.6 97.2L242.6 97.2L243.5 97.2L244.4 97.3L245.3 97.3L246.3 97.3L247.2 97.4L248.1 97.4L249.0 97.4L249.9 97.5L250.7 97.5L251.6 97.5L252.5 97.5L253.4 97.6L254.2 97.6L255.0 97.7L255.9 97.7L256.7 97.7L257.5 97.8L258.4 97.8L259.2 97.9L260.0 97.8L260.8 97.8L261.6 97.8L262.3 97.9L263.1 97.9L263.9 98.0L264.6 98.0L265.4 98.0L266.5 98.1L267.6 98.2L268.7 98.3L269.8 98.3L270.8 98.4L271.9 98.5L272.9 98.5L273.9 98.6L274.9 98.7L275.9 98.8L276.8 98.9L277.8 99.0L278.7 99.1L279.6 99.1L280.5 99.2L281.4 99.3L282.3 99.4L283.1 99.5L284.0 99.6L284.8 99.7L285.6 99.6L286.4 99.7L287.2 99.8L287.9 99.9L288.7 100.0L289.7 100.2L290.6 100.4L291.5 100.5L292.4 100.7L293.3 100.9L294.2 101.1L295.0 101.3L295.8 101.5L296.6 101.7L297.5 102.1L298.4 102.4L299.2 102.7L300.1 103.0L300.8 103.4L301.7 103.9L302.6 104.4L303.3 104.9L304.2 105.7L305.0 106.5L305.8 107.5L306.6 108.9L307.3 110.9L308.1 114.1L308.8 114.0L309.6 99.8L310.4 99.5L311.2 114.0L311.9 114.1L312.7 110.9L313.4 108.9L314.2 107.5L315.0 106.5L315.8 105.7L316.7 104.9L317.4 104.4L318.3 103.9L319.2 103.4L319.9 103.0L320.8 102.7L321.6 102.4L322.5 102.1L323.4 101.7L324.2 101.5L325.0 101.3L325.8 101.1L326.7 100.9L327.6 100.7L328.5 100.5L329.4 100.4L330.3 100.2L331.3 100.0L332.1 99.9L332.8 99.8L333.6 99.7L334.4 99.6L335.2 99.7L336.0 99.6L336.9 99.5L337.7 99.4L338.6 99.3L339.5 99.2L340.4 99.1L341.3 99.1L342.2 99.0L343.2 98.9L344.1 98.8L345.1 98.7L346.1 98.6L347.1 98.5L348.1 98.5L349.2 98.4L350.2 98.3L351.3 98.3L352.4 98.2L353.5 98.1L354.6 98.0L355.4 98.0L356.1 98.0L356.9 97.9L357.7 97.9L358.4 97.8L359.2 97.8L360.0 97.8L360.8 97.9L361.6 97.8L362.5 97.8L363.3 97.7L364.1 97.7L365.0 97.7L365.8 97.6L366.6 97.6L367.5 97.5L368.4 97.5L369.3 97.5L370.1 97.5L371.0 97.4L371.9 97.4L372.8 97.4L373.7 97.3L374.7 97.3L375.6 97.3L376.5 97.2L377.4 97.2L378.4 97.2L379.4 97.2L380.3 97.1L381.3 97.1L382.3 97.1L383.2 97.0L384.2 97.0L385.2 97.0L386.2 96.9L387.3 96.9L388.3 96.9L389.3 96.9L390.3 96.8L391.4 96.8L392.4 96.8L393.5 96.8L394.6 96.7L395.6 96.7L396.7 96.7L397.8 96.7L398.9 96.6L400.0 96.6L401.1 96.6L402.2 96.6L403.4 96.6L404.5 96.5L405.7 96.5L406.8 96.5L408.0 96.5L409.1 96.4L410.3 96.7L411.5 96.8L412.6 96.8L413.8 96.8L415.0 96.7L416.2 96.7L417.4 96.7L418.7 96.7L419.9 96.7L421.1 96.6L422.4 96.6L423.6 96.6L424.9 96.6L426.1 96.6L427.4 96.5L428.7 96.5L430.0 96.5L431.3 96.5L432.6 96.5L433.9 96.4L435.2 96.4L436.5 96.4L437.9 96.4L439.2 96.4L440.5 96.4L441.9 96.4L443.3 96.4L444.6 96.3L446.0 96.3L447.4 96.3L448.8 96.3L450.2 96.3L451.6 96.2L453.0 96.2L454.5 96.2L455.9 96.2L457.3 96.2L458.8 96.2L460.2 96.4L461.7 96.5L463.2 96.5L464.6 96.5L466.1 96.4L467.6 96.4L469.1 96.4L469.9 96.4L470.6 96.4L471.4 96.4L472.1 96.4L472.9 96.4L473.6 96.4L474.4 96.3L475.2 96.3L475.9 96.4L476.7 96.4L477.5 96.3L478.3 96.3L479.0 96.3L479.8 96.4L480.6 96.3L481.4 96.3L482.1 96.3L482.9 96.3L483.7 96.3L484.5 96.3L485.3 96.3L486.1 96.2L486.9 96.3L487.7 96.3L488.5 96.3L489.3 96.2L490.1 96.2L490.9 96.3L491.7 96.2L492.5 96.2L493.3 96.2L494.1 96.2L494.9 96.2L495.8 96.2L496.6 96.2L497.4 96.2L498.2 96.2L499.0 96.2L499.9 96.2L500.7 96.2L501.5 96.2L502.4 96.2L503.2 96.1L504.0 96.1L504.9 96.2L505.7 96.2L506.5 96.1L507.4 96.1L508.2 96.2L509.1 96.1L509.9 96.1L510.8 96.1L511.6 96.1L512.5 96.1L513.4 96.1L514.2 96.1L515.1 96.1L515.9 96.1L516.8 96.0L517.7 96.1L518.6 96.1L519.4 96.0L520.3 96.0L521.2 96.1L522.1 96.1L522.9 96.0L523.8 96.1L524.7 96.1L525.6 96.0L526.5 96.0L527.4 96.1L528.3 96.0L529.2 96.0L530.0 96.0L530.9 96.0L531.8 96.0L532.7 96.0L533.7 96.0L534.6 96.0L535.5 95.9L536.4 96.0L537.3 96.0L538.2 95.9L539.1 96.0L540.0 96.0L541.0 95.9L541.9 96.0L542.8 96.0L543.7 95.9L544.7 95.9L545.6 96.0L546.5 95.9L547.5 95.9L548.4 96.0L549.3 95.9L550.3 95.9L551.2 96.0L552.2 95.9L553.1 95.9L554.1 95.9L555.0 95.9L556.0 95.9L556.9 95.9L557.9 95.9L558.8 95.9" stroke="#2563eb" stroke-width="2"/>
<path d="M61.1 150.0L62.5 150.0L63.9 150.0L65.2 149.9L66.6 149.9L68.0 149.9L69.3 149.9L70.7 149.9L72.0 149.9L73.4 149.8L74.7 149.8L76.1 149.8L77.4 149.8L78.7 149.8L80.1 149.8L81.4 149.8L82.7 149.8L84.0 149.8L85.3 149.8L86.6 149.8L87.9 149.8L89.2 149.8L90.5 149.8L91.8 149.9L93.1 149.9L94.4 149.9L95.6 149.9L96.9 149.9L98.2 149.9L99.4 149.9L100.7 149.8L102.0 149.8L103.2 149.8L104.5 149.8L105.7 149.7L106.9 149.7L108.2 149.7L109.4 149.6L110.6 149.7L111.9 149.7L113.1 149.7L114.3 149.8L115.5 149.8L116.7 149.9L117.9 149.9L119.1 149.8L120.3 149.8L121.5 149.8L122.7 149.7L123.9 149.7L125.0 149.7L126.2 149.8L127.4 149.8L128.6 149.9L129.7 149.9L130.9 149.8L132.0 149.8L133.2 149.7L134.3 149.7L135.5 149.8L136.6 149.8L137.7 149.9L138.9 149.9L140.0 149.8L141.1 149.7L142.2 149.7L143.4 149.8L144.5 149.9L145.6 149.9L146.7 149.9L147.8 149.8L148.9 149.7L150.0 149.8L151.0 149.9L152.1 149.9L153.2 149.8L154.3 149.8L155.3 149.8L156.4 150.0L157.5 149.9L158.5 149.9L159.6 149.8L160.6 149.9L161.7 150.0L162.7 149.9L163.8 149.9L164.8 149.8L165.8 150.0L166.8 150.0L167.9 149.9L168.9 149.9L169.9 150.0L170.9 150.0L171.9 149.9L172.9 149.9L173.9 150.1L174.9 150.0L175.9 149.9L176.9 150.0L177.9 150.1L178.8 150.0L179.8 149.9L180.8 150.1L181.8 150.1L182.7 150.0L183.7 150.1L184.6 149.8L185.6 148.8L186.5 148.8L187.5 148.8L188.4 148.7L189.4 148.9L190.3 148.8L191.3 148.7L192.2 148.9L193.1 148.8L194.1 148.9L195.0 148.9L195.9 148.8L196.8 149.0L197.7 148.9L198.6 148.9L199.5 149.0L200.4 148.9L201.3 149.1L202.2 149.0L203.1 149.1L204.0 149.0L204.9 149.0L205.7 149.1L206.6 149.0L207.5 149.2L208.3 149.1L209.2 149.2L210.0 149.1L210.9 149.3L211.7 149.2L212.6 149.3L213.4 149.2L214.2 149.3L215.1 149.3L215.9 149.4L216.7 149.3L217.5 149.4L218.3 149.3L219.2 149.4L220.0 149.4L220.8 149.4L221.6 149.5L222.4 149.5L223.1 149.6L223.9 149.5L224.7 149.6L225.5 149.5L226.3 149.6L227.0 149.7L227.8 149.6L228.6 149.7L229.3 149.7L230.1 149.7L230.8 149.8L231.9 149.7L233.0 149.8L234.1 149.8L235.2 149.4L236.3 149.3L237.4 149.4L238.5 149.4L239.5 149.4L240.6 149.5L241.6 149.5L242.7 149.6L243.7 149.6L244.7 149.6L245.7 149.7L246.7 149.8L247.7 149.8L248.7 149.8L249.7 149.9L250.7 149.9L251.6 150.0L252.6 150.1L253.5 150.1L254.4 150.1L255.4 150.2L256.3 150.3L257.2 150.3L258.1 150.4L259.0 150.4L259.9 150.3L260.7 149.8L261.6 149.9L262.5 149.9L263.3 150.0L264.2 150.0L265.0 150.1L265.8 150.2L266.6 150.3L267.4 150.3L268.2 150.4L269.0 150.5L269.8 150.5L270.6 150.6L271.4 150.7L272.1 150.8L272.9 150.9L273.9 151.0L274.8 151.0L275.8 151.1L276.7 151.3L277.7 151.4L278.6 151.6L279.5 151.7L280.4 151.8L281.2 151.9L282.1 152.0L282.9 152.2L283.8 152.3L284.6 152.5L285.4 152.3L286.2 152.5L286.9 152.7L287.7 152.8L288.6 153.1L289.5 153.2L290.4 153.5L291.3 153.8L292.1 154.0L292.9 154.2L293.7 154.5L294.5 154.8L295.3 155.0L296.1 155.4L297.0 155.8L297.8 155.7L298.6 156.1L299.3 156.6L300.2 157.1L301.0 157.7L301.8 158.3L302.6 159.1L303.4 159.9L304.2 160.9L304.9 162.1L305.7 163.5L306.5 165.3L307.3 167.8L308.0 171.5L308.8 178.8L309.6 174.7L310.3 163.9L311.1 180.7L311.8 172.4L312.6 168.2L313.4 165.6L314.2 163.6L315.0 162.2L315.8 160.9L316.6 159.9L317.4 159.1L318.2 158.3L319.0 157.7L319.8 157.1L320.7 156.6L321.4 156.1L322.2 155.7L323.0 155.8L323.9 155.4L324.7 155.0L325.5 154.8L326.3 154.5L327.1 154.2L327.9 154.0L328.7 153.8L329.6 153.5L330.5 153.2L331.4 153.1L332.3 152.8L333.1 152.7L333.8 152.5L334.6 152.3L335.4 152.5L336.2 152.3L337.1 152.2L337.9 152.0L338.8 151.9L339.6 151.8L340.5 151.7L341.4 151.6L342.3 151.4L343.3 151.3L344.2 151.1L345.2 151.0L346.1 151.0L347.1 150.9L347.9 150.8L348.6 150.7L349.4 150.6L350.2 150.5L351.0 150.5L351.8 150.4L352.6 150.3L353.4 150.3L354.2 150.2L355.0 150.1L355.8 150.0L356.7 150.0L357.5 149.9L358.4 149.9L359.3 149.8L360.1 150.3L361.0 150.4L361.9 150.4L362.8 150.3L363.7 150.3L364.6 150.2L365.6 150.1L366.5 150.1L367.4 150.1L368.4 150.0L369.3 149.9L370.3 149.9L371.3 149.8L372.3 149.8L373.3 149.8L374.3 149.7L375.3 149.6L376.3 149.6L377.3 149.6L378.4 149.5L379.4 149.5L380.5 149.4L381.5 149.4L382.6 149.4L383.7 149.3L384.8 149.4L385.9 149.8L387.0 149.8L388.1 149.7L389.2 149.8L389.9 149.7L390.7 149.7L391.4 149.7L392.2 149.6L393.0 149.7L393.7 149.6L394.5 149.5L395.3 149.6L396.1 149.5L396.9 149.6L397.6 149.5L398.4 149.5L399.2 149.4L400.0 149.4L400.8 149.4L401.7 149.3L402.5 149.4L403.3 149.3L404.1 149.4L404.9 149.3L405.8 149.3L406.6 149.2L407.4 149.3L408.3 149.2L409.1 149.3L410.0 149.1L410.8 149.2L411.7 149.1L412.5 149.2L413.4 149.0L414.3 149.1L415.1 149.0L416.0 149.0L416.9 149.1L417.8 149.0L418.7 149.1L419.6 148.9L420.5 149.0L421.4 148.9L422.3 148.9L423.2 149.0L424.1 148.8L425.0 148.9L425.9 148.9L426.9 148.8L427.8 148.9L428.7 148.7L429.7 148.8L430.6 148.9L431.6 148.7L432.5 148.8L433.5 148.8L434.4 148.8L435.4 149.8L436.3 150.1L437.3 150.0L438.2 150.1L439.2 150.1L440.2 149.9L441.2 150.0L442.1 150.1L443.1 150.0L444.1 149.9L445.1 150.0L446.1 150.1L447.1 149.9L448.1 149.9L449.1 150.0L450.1 150.0L451.1 149.9L452.1 149.9L453.2 150.0L454.2 150.0L455.2 149.8L456.2 149.9L457.3 149.9L458.3 150.0L459.4 149.9L460.4 149.8L461.5 149.9L462.5 149.9L463.6 150.0L464.7 149.8L465.7 149.8L466.8 149.8L467.9 149.9L469.0 149.9L470.0 149.8L471.1 149.7L472.2 149.8L473.3 149.9L474.4 149.9L475.5 149.9L476.6 149.8L477.8 149.7L478.9 149.7L480.0 149.8L481.1 149.9L482.3 149.9L483.4 149.8L484.5 149.8L485.7 149.7L486.8 149.7L488.0 149.8L489.1 149.8L490.3 149.9L491.4 149.9L492.6 149.8L493.8 149.8L495.0 149.7L496.1 149.7L497.3 149.7L498.5 149.8L499.7 149.8L500.9 149.8L502.1 149.9L503.3 149.9L504.5 149.8L505.7 149.8L506.9 149.7L508.1 149.7L509.4 149.7L510.6 149.6L511.8 149.7L513.1 149.7L514.3 149.7L515.5 149.8L516.8 149.8L518.0 149.8L519.3 149.8L520.6 149.9L521.8 149.9L523.1 149.9L524.4 149.9L525.6 149.9L526.9 149.9L528.2 149.9L529.5 149.8L530.8 149.8L532.1 149.8L533.4 149.8L534.7 149.8L536.0 149.8L537.3 149.8L538.6 149.8L539.9 149.8L541.3 149.8L542.6 149.8L543.9 149.8L545.3 149.8L546.6 149.8L548.0 149.9L549.3 149.9L550.7 149.9L552.0 149.9L553.4 149.9L554.8 149.9L556.1 150.0L557.5 150.0L558.9 150.0" stroke="#2563eb" stroke-width="2" stroke-dasharray="6 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">−40 V</text>
<text x="185" y="258" text-anchor="middle" fill="currentColor" stroke="none">−20 V</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 V</text>
<text x="435" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 V</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">40 V</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0.90</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0.92</text>
<text x="52" y="164" text-anchor="end" fill="currentColor" stroke="none">0.94</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">0.96</text>
<text x="52" y="84" text-anchor="end" fill="currentColor" stroke="none">0.98</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">1.00</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Gain of the output stage, without feedback</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Output voltage</text>
<text x="60" y="300" text-anchor="start" fill="#dc2626" stroke="none">Emitter follower</text>
<text x="180" y="300" text-anchor="start" fill="#2563eb" stroke="none">Compound pair</text>
<text x="300" y="300" text-anchor="start" fill="currentColor" stroke="none">Solid: 8 Ω. Dashed: 4 Ω</text>
</svg>
{{< /circuit >}}

Self calls these "wingspread" diagrams. The dip on each side of zero is the handover. The follower's covers several volts; the compound pair's is squeezed into about one. MOSFETs need a wider scale:

{{< circuit caption="Calculated into 8 Ω, no feedback. The lateral MOSFETs have no source resistors, as is usual." >}}
<svg viewBox="0 0 600 312" width="600" role="img" aria-label="Gain against output voltage at 8 ohms for a bipolar follower, a lateral MOSFET and a vertical MOSFET" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M185 40V240M310 40V240M435 40V240M560 40V240M60 240H560M60 200H560M60 160H560M60 120H560M60 80H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M61.6 66.3L62.5 66.3L63.4 66.3L64.3 66.3L65.2 66.3L66.1 66.4L67.0 66.3L67.9 66.3L68.8 66.4L69.6 66.3L70.5 66.4L71.4 66.4L72.3 66.3L73.2 66.4L74.0 66.4L74.9 66.4L75.8 66.4L76.7 66.4L77.5 66.4L78.4 66.4L79.3 66.4L80.1 66.4L81.0 66.4L81.8 66.4L82.7 66.4L83.6 66.4L84.4 66.4L85.3 66.4L86.1 66.4L87.0 66.4L87.8 66.4L88.7 66.4L89.5 66.4L90.3 66.4L91.2 66.4L92.0 66.4L92.9 66.5L93.7 66.5L94.5 66.4L95.4 66.5L96.2 66.5L97.0 66.5L97.8 66.5L98.7 66.5L99.5 66.5L100.3 66.5L101.1 66.5L101.9 66.5L102.7 66.5L103.6 66.5L104.4 66.5L105.2 66.5L106.0 66.5L106.8 66.5L107.6 66.5L108.4 66.5L109.2 66.5L110.0 66.5L110.8 66.5L111.6 66.6L112.4 66.5L113.2 66.6L114.0 66.6L114.8 66.5L115.5 66.6L116.3 66.6L117.1 66.6L117.9 66.6L118.7 66.6L119.5 66.6L120.2 66.6L121.0 66.6L121.8 66.6L122.5 66.6L123.3 66.6L124.1 66.6L124.8 66.6L125.6 66.6L126.4 66.6L127.1 66.6L127.9 66.6L128.6 66.6L129.4 66.7L130.2 66.7L130.9 66.6L132.4 66.7L133.9 66.7L135.4 66.7L136.9 66.7L138.3 66.7L139.8 66.7L141.2 66.7L142.7 66.7L144.1 66.8L145.6 66.8L147.0 66.8L148.4 66.8L149.8 66.8L151.2 66.8L152.6 66.8L154.0 66.8L155.4 66.8L156.8 66.8L158.1 66.9L159.5 66.9L160.9 66.8L162.2 66.8L163.6 66.8L164.9 66.8L166.2 66.8L167.6 66.8L168.9 66.8L170.2 66.8L171.5 66.9L172.8 66.9L174.1 66.9L175.4 66.9L176.7 66.9L177.9 66.9L179.2 67.0L180.5 67.0L181.7 67.0L183.0 67.0L184.2 67.0L185.4 67.0L186.7 67.0L187.9 67.1L189.1 67.1L190.3 67.1L191.5 67.1L192.7 67.1L193.9 67.2L195.0 67.2L196.2 67.2L197.4 67.2L198.5 67.2L199.7 67.2L200.8 67.2L201.9 67.3L203.1 67.3L204.2 67.3L205.3 67.3L206.4 67.3L207.5 67.4L208.6 67.4L209.7 67.4L210.8 67.3L211.8 67.3L212.9 67.3L214.0 67.3L215.0 67.4L216.1 67.4L217.1 67.4L218.2 67.4L219.2 67.4L220.2 67.5L221.2 67.5L222.2 67.5L223.2 67.5L224.2 67.6L225.2 67.6L226.2 67.6L227.2 67.6L228.2 67.7L229.1 67.7L230.1 67.7L231.0 67.8L232.0 67.8L232.9 67.8L233.8 67.8L234.7 67.9L235.7 67.9L236.6 67.9L237.5 68.0L238.4 68.0L239.2 68.0L240.1 68.1L241.0 68.1L241.9 68.1L242.7 68.2L243.6 68.2L244.4 68.2L245.3 68.3L246.1 68.3L246.9 68.3L247.7 68.4L248.6 68.4L249.4 68.4L250.2 68.5L251.0 68.5L251.7 68.6L252.5 68.6L253.3 68.6L254.1 68.7L254.8 68.7L255.6 68.8L256.7 68.8L257.8 68.9L258.9 69.0L260.0 69.0L261.0 69.0L262.1 69.1L263.1 69.2L264.1 69.3L265.1 69.4L266.1 69.4L267.1 69.5L268.1 69.6L269.0 69.7L269.9 69.8L270.8 69.9L271.7 70.0L272.6 70.1L273.5 70.2L274.4 70.3L275.2 70.4L276.0 70.5L276.9 70.6L277.7 70.7L278.4 70.8L279.2 70.9L280.0 71.0L281.0 71.2L282.0 71.3L282.9 71.4L283.8 71.6L284.7 71.7L285.6 71.7L286.5 71.8L287.3 71.9L288.1 72.0L289.0 72.0L289.7 72.0L290.5 72.0L291.4 72.0L292.3 71.9L293.2 71.8L294.1 71.6L294.9 71.4L295.8 71.1L296.5 70.8L297.3 70.5L298.1 70.2L299.0 69.8L299.8 69.4L300.7 69.0L301.5 68.7L302.2 68.4L303.1 68.1L303.9 67.8L304.6 67.6L305.4 67.3L306.3 67.2L307.1 67.0L307.9 66.9L308.6 66.8L309.4 66.8L310.1 66.8L310.9 66.8L311.7 66.8L312.4 66.9L313.2 67.1L314.0 67.2L314.8 67.4L315.6 67.6L316.3 67.9L317.2 68.2L318.0 68.5L318.8 68.8L319.6 69.2L320.5 69.5L321.3 69.9L322.2 70.3L323.0 70.6L323.8 70.9L324.6 71.2L325.4 71.5L326.3 71.7L327.1 71.8L328.0 71.9L328.9 72.0L329.7 72.0L330.5 72.0L331.2 72.0L332.1 72.0L332.9 71.9L333.7 71.8L334.6 71.7L335.5 71.6L336.4 71.5L337.3 71.4L338.3 71.2L339.3 71.1L340.3 71.0L341.0 70.9L341.8 70.8L342.6 70.7L343.4 70.5L344.2 70.4L345.1 70.3L345.9 70.2L346.8 70.2L347.7 70.1L348.6 70.0L349.5 69.9L350.4 69.8L351.3 69.7L352.3 69.6L353.2 69.5L354.2 69.4L355.2 69.3L356.2 69.2L357.2 69.2L358.3 69.1L359.3 69.0L360.4 69.0L361.5 68.9L362.6 68.9L363.7 68.8L364.8 68.7L365.5 68.7L366.3 68.7L367.1 68.6L367.9 68.6L368.6 68.5L369.4 68.5L370.2 68.5L371.0 68.4L371.8 68.4L372.7 68.3L373.5 68.3L374.3 68.3L375.2 68.2L376.0 68.2L376.8 68.2L377.7 68.1L378.6 68.1L379.4 68.1L380.3 68.0L381.2 68.0L382.1 68.0L383.0 67.9L383.9 67.9L384.8 67.9L385.7 67.9L386.6 67.8L387.6 67.8L388.5 67.8L389.5 67.7L390.4 67.7L391.4 67.7L392.3 67.7L393.3 67.6L394.3 67.6L395.3 67.6L396.3 67.6L397.3 67.5L398.3 67.5L399.3 67.5L400.3 67.5L401.3 67.4L402.4 67.4L403.4 67.4L404.4 67.4L405.5 67.3L406.6 67.3L407.6 67.3L408.7 67.3L409.8 67.3L410.9 67.4L412.0 67.4L413.1 67.4L414.2 67.3L415.3 67.3L416.4 67.3L417.5 67.3L418.6 67.3L419.8 67.2L420.9 67.2L422.1 67.2L423.2 67.2L424.4 67.2L425.6 67.1L426.7 67.1L427.9 67.1L429.1 67.1L430.3 67.1L431.5 67.1L432.7 67.1L434.0 67.0L435.2 67.0L436.4 67.0L437.7 67.0L438.9 67.0L440.2 67.0L441.4 66.9L442.7 66.9L444.0 66.9L445.2 66.9L446.5 66.9L447.8 66.9L449.1 66.9L450.4 66.9L451.8 66.8L453.1 66.8L454.4 66.8L455.8 66.8L457.1 66.8L458.5 66.8L459.8 66.8L461.2 66.9L462.5 66.8L463.9 66.9L465.3 66.8L466.7 66.8L468.1 66.8L469.5 66.8L470.9 66.8L472.3 66.8L473.7 66.8L475.2 66.7L476.6 66.7L478.0 66.7L479.5 66.7L480.9 66.7L482.4 66.7L483.9 66.7L485.4 66.7L486.9 66.7L488.3 66.7L489.8 66.7L490.6 66.7L491.4 66.6L492.1 66.6L492.9 66.6L493.6 66.6L494.4 66.6L495.2 66.6L495.9 66.6L496.7 66.6L497.5 66.6L498.2 66.6L499.0 66.6L499.8 66.6L500.5 66.6L501.3 66.6L502.1 66.6L502.9 66.6L503.7 66.6L504.5 66.6L505.2 66.5L506.0 66.6L506.8 66.6L507.6 66.5L508.4 66.6L509.2 66.5L510.0 66.5L510.8 66.5L511.6 66.5L512.4 66.5L513.2 66.5L514.0 66.5L514.8 66.5L515.6 66.5L516.4 66.5L517.3 66.5L518.1 66.5L518.9 66.5L519.7 66.5L520.5 66.5L521.3 66.5L522.2 66.5L523.0 66.5L523.8 66.5L524.6 66.5L525.5 66.4L526.3 66.5L527.1 66.5L528.0 66.4L528.8 66.4L529.7 66.4L530.5 66.4L531.3 66.4L532.2 66.4L533.0 66.4L533.9 66.4L534.7 66.4L535.6 66.4L536.4 66.4L537.3 66.4L538.2 66.4L539.0 66.4L539.9 66.4L540.7 66.4L541.6 66.4L542.5 66.4L543.3 66.4L544.2 66.4L545.1 66.4L546.0 66.4L546.8 66.4L547.7 66.3L548.6 66.4L549.5 66.4L550.4 66.3L551.2 66.4L552.1 66.3L553.0 66.3L553.9 66.4L554.8 66.3L555.7 66.3L556.6 66.3L557.5 66.3L558.4 66.3" stroke="#dc2626" stroke-width="2"/>
<path d="M61.2 125.2L62.3 125.3L63.4 125.4L64.4 125.4L65.5 125.3L66.6 125.5L67.6 125.6L68.7 125.6L69.7 125.5L70.8 125.6L71.9 125.8L72.9 125.8L73.9 125.7L75.0 125.7L76.0 125.9L77.1 126.0L78.1 125.9L79.1 125.9L80.2 126.0L81.2 126.2L82.2 126.2L83.2 126.1L84.3 126.1L85.3 126.3L86.3 126.4L87.3 126.4L88.3 126.3L89.3 126.4L90.3 126.6L91.3 126.6L92.3 126.6L93.3 126.6L94.3 126.7L95.3 126.8L96.3 126.9L97.3 126.8L98.3 126.8L99.2 126.9L100.2 127.1L101.2 127.1L102.2 127.1L103.1 127.1L104.1 127.1L105.0 127.3L106.0 127.4L107.0 127.4L107.9 127.3L108.9 127.3L109.8 127.5L110.8 127.6L111.7 127.7L112.6 127.6L113.6 127.6L114.5 127.7L115.4 127.8L116.4 128.0L117.3 128.0L118.2 128.0L119.2 127.9L120.1 128.0L121.0 128.1L121.9 128.3L122.8 128.3L123.7 128.3L124.6 128.3L125.5 128.3L126.4 128.4L127.3 128.5L128.2 128.7L129.1 128.7L130.0 128.7L130.9 128.7L131.8 128.7L132.7 128.8L133.5 128.9L134.4 129.1L135.3 129.1L136.2 129.1L137.0 129.1L137.9 129.1L138.7 129.2L139.6 129.3L140.5 129.4L141.3 129.5L142.2 129.5L143.0 129.5L143.9 129.6L144.7 129.6L145.6 129.6L146.4 129.7L147.2 129.9L148.1 130.0L148.9 130.1L149.7 130.1L150.5 130.1L151.4 130.1L152.2 130.1L153.0 130.2L153.8 130.3L154.6 130.4L155.4 130.5L156.3 130.6L157.1 130.7L157.9 130.7L158.7 130.8L159.5 130.8L160.3 130.8L161.0 130.9L161.8 130.9L162.6 131.0L163.4 131.1L164.2 131.2L165.0 131.3L165.7 131.3L166.5 131.4L167.3 131.5L168.1 131.6L168.8 131.7L169.6 131.7L170.3 131.8L171.1 131.8L171.9 131.9L172.6 131.9L173.4 132.0L174.5 132.2L175.6 132.1L176.7 132.4L177.8 132.4L178.9 132.6L180.0 132.7L181.1 132.8L182.2 132.9L183.2 133.0L184.3 133.2L185.4 133.2L186.4 133.4L187.5 133.4L188.5 133.7L189.6 133.6L190.6 133.9L191.6 133.9L192.7 134.1L193.7 134.1L194.7 134.3L195.7 134.4L196.7 134.6L197.7 134.6L198.7 134.8L199.7 134.9L200.7 135.0L201.6 135.2L202.6 135.2L203.6 135.5L204.5 135.5L205.5 135.7L206.4 135.8L207.4 135.9L208.3 136.1L209.2 136.1L210.1 136.4L211.1 136.5L212.0 136.6L212.9 136.8L213.8 136.8L214.7 137.1L215.6 137.2L216.5 137.3L217.3 137.6L218.2 137.6L219.1 137.8L219.9 138.0L220.8 138.1L221.7 138.2L222.5 138.5L223.3 138.5L224.2 138.7L225.0 138.9L225.8 139.0L226.7 139.1L227.5 139.4L228.3 139.6L229.1 139.6L229.9 139.8L230.7 140.0L231.5 140.2L232.3 140.3L233.0 140.5L233.8 140.7L234.6 140.9L235.3 141.0L236.1 141.1L236.9 141.4L237.9 141.5L238.8 141.9L239.8 142.0L240.8 142.3L241.7 142.6L242.7 142.8L243.6 143.1L244.6 143.2L245.5 143.6L246.4 143.8L247.3 144.2L248.2 144.3L249.1 144.7L250.0 144.8L250.8 145.2L251.7 145.4L252.6 145.8L253.4 146.0L254.2 146.3L255.1 146.7L255.9 146.8L256.7 147.2L257.5 147.5L258.3 147.8L259.1 148.2L259.8 148.4L260.6 148.7L261.4 149.1L262.1 149.4L263.0 149.8L264.0 150.1L264.9 150.7L265.8 151.0L266.6 151.5L267.5 151.9L268.3 152.4L269.2 152.8L270.0 153.3L270.8 153.7L271.6 154.2L272.4 154.7L273.2 155.1L273.9 155.7L274.7 156.1L275.6 156.8L276.4 157.3L277.3 158.0L278.1 158.6L278.9 159.3L279.7 159.9L280.5 160.6L281.3 161.2L282.0 162.0L282.9 162.8L283.7 163.6L284.6 164.4L285.4 165.4L286.1 166.2L286.9 167.1L287.7 168.1L288.5 169.3L289.3 170.3L290.1 171.5L290.9 172.7L291.7 174.0L292.4 175.4L293.3 176.9L294.0 178.4L294.9 175.1L295.6 170.2L296.4 166.1L297.1 162.7L297.9 160.0L298.7 157.4L299.5 155.4L300.3 153.7L301.1 152.2L301.9 150.9L302.6 149.9L303.4 148.9L304.2 148.1L305.0 147.5L305.8 146.9L306.6 146.5L307.3 146.1L308.1 145.9L308.8 145.7L309.6 145.5L310.4 145.6L311.1 145.7L311.9 145.8L312.6 146.1L313.4 146.5L314.2 146.9L314.9 147.4L315.8 148.1L316.6 148.9L317.4 149.9L318.1 150.9L318.9 152.2L319.7 153.7L320.5 155.4L321.3 157.4L322.1 160.0L322.9 162.7L323.6 166.1L324.4 170.2L325.1 175.1L326.0 178.4L326.7 176.9L327.6 175.4L328.3 174.0L329.1 172.7L329.9 171.5L330.7 170.3L331.5 169.3L332.3 168.1L333.1 167.1L333.9 166.2L334.6 165.4L335.4 164.4L336.3 163.6L337.1 162.8L338.0 162.0L338.7 161.2L339.5 160.6L340.3 159.9L341.1 159.3L341.9 158.6L342.7 158.0L343.6 157.3L344.4 156.8L345.3 156.1L346.1 155.7L346.8 155.1L347.6 154.7L348.4 154.2L349.2 153.7L350.0 153.3L350.8 152.8L351.7 152.4L352.5 151.9L353.4 151.5L354.2 151.0L355.1 150.7L356.0 150.1L357.0 149.8L357.9 149.4L358.6 149.1L359.4 148.7L360.2 148.4L360.9 148.2L361.7 147.8L362.5 147.5L363.3 147.2L364.1 146.8L364.9 146.7L365.8 146.3L366.6 146.0L367.4 145.8L368.3 145.4L369.2 145.2L370.0 144.8L370.9 144.7L371.8 144.3L372.7 144.2L373.6 143.8L374.5 143.6L375.4 143.2L376.4 143.1L377.3 142.8L378.3 142.6L379.2 142.3L380.2 142.0L381.2 141.9L382.1 141.5L383.1 141.4L383.9 141.1L384.7 141.0L385.4 140.9L386.2 140.7L387.0 140.5L387.7 140.3L388.5 140.2L389.3 140.0L390.1 139.8L390.9 139.6L391.7 139.6L392.5 139.4L393.3 139.1L394.2 139.0L395.0 138.9L395.8 138.7L396.7 138.5L397.5 138.5L398.3 138.2L399.2 138.1L400.1 138.0L400.9 137.8L401.8 137.6L402.7 137.6L403.5 137.3L404.4 137.2L405.3 137.1L406.2 136.8L407.1 136.8L408.0 136.6L408.9 136.5L409.9 136.4L410.8 136.1L411.7 136.1L412.6 135.9L413.6 135.8L414.5 135.7L415.5 135.5L416.4 135.5L417.4 135.2L418.4 135.2L419.3 135.0L420.3 134.9L421.3 134.8L422.3 134.6L423.3 134.6L424.3 134.4L425.3 134.3L426.3 134.1L427.3 134.1L428.4 133.9L429.4 133.9L430.4 133.6L431.5 133.7L432.5 133.4L433.6 133.4L434.6 133.2L435.7 133.2L436.8 133.0L437.8 132.9L438.9 132.8L440.0 132.7L441.1 132.6L442.2 132.4L443.3 132.4L444.4 132.1L445.5 132.2L446.6 132.0L447.4 131.9L448.1 131.9L448.9 131.8L449.7 131.8L450.4 131.7L451.2 131.7L451.9 131.6L452.7 131.5L453.5 131.4L454.3 131.3L455.0 131.3L455.8 131.2L456.6 131.1L457.4 131.0L458.2 130.9L459.0 130.9L459.7 130.8L460.5 130.8L461.3 130.8L462.1 130.7L462.9 130.7L463.7 130.6L464.6 130.5L465.4 130.4L466.2 130.3L467.0 130.2L467.8 130.1L468.6 130.1L469.5 130.1L470.3 130.1L471.1 130.1L471.9 130.0L472.8 129.9L473.6 129.7L474.4 129.6L475.3 129.6L476.1 129.6L477.0 129.5L477.8 129.5L478.7 129.5L479.5 129.4L480.4 129.3L481.3 129.2L482.1 129.1L483.0 129.1L483.8 129.1L484.7 129.1L485.6 129.1L486.5 128.9L487.3 128.8L488.2 128.7L489.1 128.7L490.0 128.7L490.9 128.7L491.8 128.7L492.7 128.5L493.6 128.4L494.5 128.3L495.4 128.3L496.3 128.3L497.2 128.3L498.1 128.3L499.0 128.1L499.9 128.0L500.8 127.9L501.8 128.0L502.7 128.0L503.6 128.0L504.6 127.8L505.5 127.7L506.4 127.6L507.4 127.6L508.3 127.7L509.2 127.6L510.2 127.5L511.1 127.3L512.1 127.3L513.0 127.4L514.0 127.4L515.0 127.3L515.9 127.1L516.9 127.1L517.8 127.1L518.8 127.1L519.8 127.1L520.8 126.9L521.7 126.8L522.7 126.8L523.7 126.9L524.7 126.8L525.7 126.7L526.7 126.6L527.7 126.6L528.7 126.6L529.7 126.6L530.7 126.4L531.7 126.3L532.7 126.4L533.7 126.4L534.7 126.3L535.7 126.1L536.8 126.1L537.8 126.2L538.8 126.2L539.8 126.0L540.9 125.9L541.9 125.9L542.9 126.0L544.0 125.9L545.0 125.7L546.1 125.7L547.1 125.8L548.1 125.8L549.2 125.6L550.3 125.5L551.3 125.6L552.4 125.6L553.4 125.5L554.5 125.3L555.6 125.4L556.6 125.4L557.7 125.3L558.8 125.2" stroke="#16a34a" stroke-width="2"/>
<path d="M61.4 74.1L62.3 74.2L63.1 74.2L64.0 74.2L64.9 74.3L65.8 74.3L66.6 74.3L67.5 74.3L68.4 74.3L69.3 74.4L70.1 74.4L71.0 74.4L71.8 74.4L72.7 74.4L73.6 74.5L74.4 74.5L75.3 74.5L76.1 74.5L77.0 74.6L77.8 74.6L78.7 74.6L79.5 74.6L80.3 74.7L81.2 74.7L82.0 74.7L82.9 74.7L83.7 74.8L84.5 74.8L85.4 74.8L86.2 74.9L87.0 74.8L87.8 74.9L88.7 74.9L89.5 74.9L90.3 75.0L91.1 75.0L91.9 75.0L92.7 75.1L93.5 75.1L94.4 75.1L95.2 75.1L96.0 75.1L96.8 75.2L97.6 75.2L98.4 75.2L99.2 75.2L100.0 75.3L100.8 75.3L101.6 75.3L102.3 75.4L103.1 75.3L103.9 75.4L104.7 75.4L105.5 75.4L106.3 75.5L107.0 75.5L107.8 75.5L108.6 75.6L109.4 75.6L110.1 75.6L110.9 75.6L111.7 75.7L112.4 75.7L113.2 75.7L114.0 75.8L114.7 75.8L115.5 75.8L116.2 75.9L117.0 75.8L117.7 75.9L118.5 75.9L120.0 76.0L121.5 76.0L123.0 76.1L124.4 76.1L125.9 76.2L127.4 76.3L128.8 76.3L130.2 76.4L131.7 76.4L133.1 76.5L134.5 76.6L135.9 76.6L137.3 76.7L138.7 76.7L140.1 76.8L141.5 76.9L142.9 76.9L144.3 77.0L145.6 77.0L147.0 77.1L148.3 77.2L149.7 77.3L151.0 77.3L152.3 77.4L153.7 77.5L155.0 77.5L156.3 77.6L157.6 77.6L158.9 77.7L160.1 77.8L161.4 77.9L162.7 77.9L163.9 78.0L165.2 78.1L166.4 78.2L167.7 78.2L168.9 78.3L170.1 78.4L171.4 78.5L172.6 78.5L173.8 78.6L175.0 78.7L176.2 78.7L177.4 78.8L178.5 78.9L179.7 79.0L180.9 79.0L182.0 79.1L183.2 79.2L184.3 79.3L185.5 79.4L186.6 79.5L187.7 79.6L188.8 79.6L189.9 79.7L191.0 79.8L192.1 79.9L193.2 80.0L194.3 80.0L195.4 80.1L196.4 80.2L197.5 80.3L198.5 80.4L199.6 80.5L200.6 80.6L201.7 80.7L202.7 80.7L203.7 80.8L204.7 81.0L205.7 81.0L206.7 81.1L207.7 81.2L208.7 81.3L209.7 81.4L210.7 81.5L211.6 81.6L212.6 81.7L213.6 81.8L214.5 81.9L215.5 82.0L216.4 82.1L217.3 82.2L218.2 82.3L219.2 82.4L220.1 82.5L221.0 82.6L221.9 82.7L222.8 82.8L223.7 83.0L224.5 83.1L225.4 83.2L226.3 83.3L227.1 83.4L228.0 83.5L228.8 83.6L229.7 83.7L230.5 83.8L231.3 84.0L232.2 84.1L233.0 84.2L233.8 84.3L234.6 84.5L235.4 84.6L236.2 84.7L237.0 84.8L237.7 84.9L238.5 85.1L239.3 85.2L240.1 85.3L240.8 85.5L241.6 85.6L242.7 85.8L243.8 86.0L244.9 86.2L245.9 86.4L247.0 86.6L248.1 86.8L249.1 87.0L250.1 87.2L251.1 87.5L252.1 87.7L253.1 87.9L254.1 88.1L255.0 88.4L256.0 88.6L256.9 88.8L257.9 89.1L258.8 89.3L259.7 89.5L260.6 89.8L261.4 90.1L262.3 90.3L263.1 90.6L264.0 90.8L264.8 91.1L265.6 91.4L266.4 91.6L267.2 91.9L268.0 92.2L268.8 92.5L269.5 92.8L270.5 93.1L271.5 93.5L272.5 93.9L273.4 94.4L274.3 94.8L275.2 95.2L276.1 95.6L277.0 96.1L277.8 96.5L278.7 97.0L279.5 97.4L280.3 97.9L281.0 98.4L281.8 98.9L282.7 99.5L283.6 100.1L284.5 100.7L285.3 101.4L286.1 102.0L286.9 102.7L287.7 103.4L288.6 104.3L289.5 105.1L290.3 106.0L291.1 107.0L291.9 106.5L292.6 106.2L293.5 105.7L294.4 105.2L295.2 104.6L296.0 103.9L296.8 103.3L297.6 102.7L298.3 102.1L299.2 101.5L300.0 101.0L300.8 100.5L301.5 100.1L302.3 99.7L303.1 99.4L303.9 99.1L304.6 98.8L305.4 98.6L306.2 98.4L307.0 98.2L307.8 98.1L308.6 98.0L309.3 98.0L310.1 98.0L310.8 98.0L311.6 98.1L312.4 98.2L313.2 98.3L313.9 98.4L314.7 98.6L315.5 98.9L316.3 99.1L317.1 99.5L317.9 99.8L318.7 100.2L319.4 100.6L320.2 101.1L321.1 101.7L321.9 102.3L322.7 102.9L323.4 103.5L324.2 104.1L325.1 104.7L325.9 105.3L326.7 105.9L327.6 106.3L328.4 106.7L329.2 106.6L330.0 105.8L330.8 104.9L331.7 104.0L332.4 103.3L333.2 102.6L334.0 101.9L334.8 101.3L335.7 100.6L336.6 100.0L337.5 99.3L338.4 98.7L339.2 98.2L339.9 97.8L340.7 97.3L341.5 96.8L342.4 96.4L343.2 95.9L344.1 95.5L345.0 95.1L345.9 94.7L346.8 94.2L347.8 93.8L348.7 93.4L349.7 93.0L350.7 92.7L351.5 92.4L352.2 92.1L353.0 91.8L353.8 91.5L354.6 91.3L355.5 91.0L356.3 90.7L357.1 90.5L358.0 90.2L358.9 90.0L359.7 89.7L360.6 89.5L361.5 89.2L362.4 89.0L363.4 88.7L364.3 88.5L365.3 88.3L366.2 88.0L367.2 87.8L368.2 87.6L369.2 87.4L370.2 87.2L371.3 86.9L372.3 86.7L373.3 86.5L374.4 86.3L375.5 86.1L376.6 85.9L377.7 85.7L378.8 85.5L379.6 85.4L380.3 85.3L381.1 85.1L381.9 85.0L382.6 84.9L383.4 84.8L384.2 84.6L385.0 84.5L385.8 84.4L386.6 84.3L387.4 84.1L388.3 84.0L389.1 83.9L389.9 83.8L390.7 83.7L391.6 83.6L392.4 83.5L393.3 83.3L394.2 83.2L395.0 83.1L395.9 83.0L396.8 82.9L397.7 82.8L398.6 82.7L399.5 82.6L400.4 82.5L401.3 82.4L402.2 82.3L403.1 82.2L404.1 82.1L405.0 82.0L406.0 81.9L406.9 81.8L407.9 81.6L408.8 81.6L409.8 81.5L410.8 81.4L411.8 81.3L412.8 81.2L413.8 81.1L414.8 81.0L415.8 80.9L416.8 80.8L417.8 80.7L418.8 80.6L419.9 80.5L420.9 80.5L422.0 80.4L423.0 80.3L424.1 80.2L425.2 80.1L426.2 80.0L427.3 79.9L428.4 79.8L429.5 79.8L430.6 79.7L431.7 79.6L432.9 79.5L434.0 79.4L435.1 79.4L436.3 79.3L437.4 79.2L438.6 79.1L439.7 79.0L440.9 78.9L442.1 78.8L443.2 78.8L444.4 78.7L445.6 78.6L446.8 78.6L448.0 78.5L449.2 78.4L450.5 78.3L451.7 78.3L452.9 78.2L454.2 78.1L455.4 78.1L456.7 78.0L458.0 77.9L459.2 77.8L460.5 77.8L461.8 77.7L463.1 77.6L464.4 77.6L465.7 77.5L467.0 77.4L468.3 77.4L469.7 77.3L471.0 77.2L472.3 77.1L473.7 77.1L475.0 77.0L476.4 77.0L477.8 76.9L479.2 76.8L480.6 76.8L482.0 76.7L483.4 76.7L484.8 76.6L486.2 76.5L487.6 76.5L489.0 76.4L490.5 76.4L491.9 76.3L493.4 76.2L494.8 76.2L496.3 76.1L497.8 76.1L499.3 76.0L500.8 75.9L502.3 75.9L503.0 75.8L503.8 75.9L504.5 75.8L505.3 75.8L506.0 75.8L506.8 75.7L507.6 75.7L508.3 75.7L509.1 75.6L509.9 75.6L510.6 75.6L511.4 75.6L512.2 75.5L513.0 75.5L513.7 75.5L514.5 75.4L515.3 75.4L516.1 75.4L516.9 75.3L517.7 75.4L518.4 75.3L519.2 75.3L520.0 75.3L520.8 75.2L521.6 75.2L522.4 75.2L523.2 75.2L524.0 75.1L524.8 75.1L525.6 75.1L526.5 75.1L527.3 75.1L528.1 75.0L528.9 75.0L529.7 75.0L530.5 74.9L531.3 74.9L532.2 74.9L533.0 74.8L533.8 74.9L534.6 74.8L535.5 74.8L536.3 74.8L537.1 74.7L538.0 74.7L538.8 74.7L539.7 74.7L540.5 74.6L541.3 74.6L542.2 74.6L543.0 74.6L543.9 74.5L544.7 74.5L545.6 74.5L546.4 74.5L547.3 74.4L548.2 74.4L549.0 74.4L549.9 74.4L550.7 74.4L551.6 74.3L552.5 74.3L553.4 74.3L554.2 74.3L555.1 74.3L556.0 74.2L556.9 74.2L557.7 74.2L558.6 74.1" stroke="currentColor" stroke-width="2"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">−40 V</text>
<text x="185" y="258" text-anchor="middle" fill="currentColor" stroke="none">−20 V</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 V</text>
<text x="435" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 V</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">40 V</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0.75</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0.80</text>
<text x="52" y="164" text-anchor="end" fill="currentColor" stroke="none">0.85</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">0.90</text>
<text x="52" y="84" text-anchor="end" fill="currentColor" stroke="none">0.95</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">1.00</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Gain of the output stage, without feedback</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Output voltage</text>
<text x="60" y="300" text-anchor="start" fill="#dc2626" stroke="none">Bipolar follower</text>
<text x="180" y="300" text-anchor="start" fill="#16a34a" stroke="none">Lateral MOSFET, 100 mA</text>
<text x="350" y="300" text-anchor="start" fill="currentColor" stroke="none">Vertical MOSFET, 100 mA</text>
</svg>
{{< /circuit >}}

Total harmonic distortion at the output, before any feedback:

| Stage, idle current | 100 W, 8 Ω | Same voltage, 4 Ω | 1 W, 8 Ω |
|---------------------|------------|--------------------|----------|
| Emitter follower, 100 mA | 0.055% | 0.076% | 0.071% |
| Emitter follower, 25 mA | 0.14% | 0.16% | 0.37% |
| Compound pair, 25 mA | 0.018% | 0.019% | 0.043% |
| Quasi-complementary, 100 mA | 0.14% | 0.23% | 0.39% |
| Vertical MOSFET, 100 mA | 0.34% | 0.56% | 0.12% |
| Lateral MOSFET, 100 mA | 0.50% | 0.80% | 0.49% |

### Is the Model Right?

Self published SPICE results for the first three topologies with a ±40 V input. The two agree on the ranking, and to within about a factor of two on most values:

| | This model, 8 Ω | Self, 8 Ω | This model, 4 Ω | Self, 4 Ω |
|---|---|---|---|---|
| Emitter follower | 0.050% | 0.031% | 0.071% | 0.042% |
| Compound pair | 0.027% | 0.014% | 0.028% | 0.030% |
| Simple MOSFET | 0.34–0.50% | 0.47% | 0.56–0.80% | 0.84% |
| Best bias voltage, follower | 2.5 V | 2.86 V | | |
| Best bias voltage, compound | 1.21 V | 1.30 V | | |

The first two rows use the flattest-gain bias, as Self did.

One result does **not** agree. Self measured about 1.9 times less distortion with doubled output devices, and the model shows much less improvement. It drives the stage from a perfect voltage source, so it misses the strain that falling gain puts on the stages before it.

A complete amplifier should show that strain. The [Class AB design]({{< relref "designing-a-class-ab-amplifier" >}}) was simulated with one output pair and with two:

| Distortion with one pair, divided by distortion with two | 1 kHz | 10 kHz | 20 kHz |
|---|---|---|---|
| 100 W into 8 Ω | 1.5 | 2.1 | 2.6 |
| 80 W into 4 Ω | 1.4 | 2.3 | 2.3 |

*Simulated*, with feedback, and 26 mV across every emitter resistor. **Self's measured 1.9 falls in the middle of these.** The benefit is real, and it comes mostly from the driver and VAS having less to do.

### What the Model Teaches

- **A follower that is short of bias is worst when it is quiet.** At 25 mA, distortion at 1 W is almost three times that at 100 W.
- **A compound pair needs little bias, but needs it accurately.** At 100 mA its 1 W distortion rises from 0.04% to 0.19%. More is not safer.
- **MOSFETs want current.** At 250 mA the vertical type falls to 0.17% at 100 W and 0.04% at 1 W, at the cost of 23 W of idle heat per channel.

Self reports a point against the compound pair. At high frequency and around 1 W, the *measured* distortion of the emitter follower is a good deal lower. The model hints at the same thing: at 10 mW and 100 mA, the follower gives 0.002% and the compound pair 0.13%. A wide, gentle handover makes low harmonics that feedback removes easily. A narrow, sharp one makes high harmonics that it does not.

## Experimental Validation

Nothing has been measured yet. On a working amplifier, into a dummy load:

1. **Distortion against level** at 1 kHz and at 10 kHz, from 10 mW to rated power. Crossover trouble shows as a figure that rises toward low power faster than noise explains.
2. **The residual**, viewed on an oscilloscope beside the sine wave. Spikes at the zero crossings mean crossover; a smooth third-harmonic curve means falling gain at high current.
3. **8 Ω against 4 Ω** at the same voltage, for large-signal nonlinearity.
4. **Bias steps**, in both directions around the published setting. This is the quickest way to see how sharp the best setting is. It returns to the published value afterward.

> **Hazard:** The output stage carries lethal and destructive energy at the same time. Neither side of an emitter resistor is ground, so an oscilloscope's ground clip never goes there. [Electrical Safety]({{< relref "electrical-safety" >}}) and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) give the full procedure.

## Failure Modes

### How an Output Stage Dies

The usual sequence takes a fraction of a second:

1. One device passes its limit, through heat, a shorted load, or second breakdown, and fails **short**.
2. The output jumps to that rail, and feedback orders the opposite half to pull it back.
3. The opposite device now has the full supply across it and all the current its driver can cause. It fails as well.
4. The emitter resistors open, the fuse blows, and fault current goes back through the drivers.

That is why a repair rarely involves just one transistor, and why the first dead part found is seldom the only one.

### Finding the Shorted Part

Power off and capacitors discharged:

| Reading | Meaning |
|---------|---------|
| Near 0 Ω from output to one rail | A shorted output or driver device on that side |
| Near 0 Ω from output to both rails | Both sides shorted, the usual result of the sequence above |
| Several devices in parallel all read short | Only one may be shorted. Lift one leg of each emitter resistor to separate them |
| An emitter resistor reads open | It acted as a fuse. The device beside it is suspect |
| Everything reads normal, yet it fails with power on | A fault that appears only at voltage or when hot, or a cause outside the output stage |

### Symptoms

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Fuse blows at once | Shorted output device, or a shorted rectifier | The table above; then the supply |
| DC at the output, relay will not close | A shorted device, or a fault further back | Output to each rail, cold; then the stages in front |
| Rough at low level, clean when loud | Bias too low, or one device not conducting at idle | Voltage across both emitter resistors |
| One of several parallel devices stays cool | Open device, or open emitter resistor | Each resistor, and the voltage across each at idle |
| One runs hotter than the others | Poor mounting, or a mismatched replacement | The same, and case temperatures |
| Hot at idle, with normal DC readings | Oscillation, often far above hearing | Output on an oscilloscope, with and without a load |
| Works on the bench, fails with loudspeakers | Safe operating area exceeded with a real load, or a protection fault | Load impedance; protection circuit; number and type of devices |

A symptom suggests where to measure. It is not a diagnosis.

### Replacing Parts

1. **Find the cause before fitting new devices.** Check the drivers, the bias network, the VAS, every emitter resistor, and the output network.
2. **Replace in complementary pairs**, and in complete sets where devices are in parallel. Use the same type and gain grade.
3. **Know which polarity belongs where.** In a compound stage the device on the *positive* side is PNP. In the Marantz, that is the SJ2518. Fitting an NPN there because "NPN goes on top" destroys it.
4. **Renew insulators and thermal compound**, and check from case to heatsink for an open circuit.
5. **Use non-inductive or metal-plate emitter resistors** of the original value.
6. **Keep the wiring where it was.** Rail currents in a Class AB stage are half-waves. A rail wire moved close to the input or the feedback line can add distortion that no part change will cure.
7. **First power through a limiter, no load, minimum bias**, then set the bias, then the offset.

*Continues in [Frequency Compensation]({{< relref "frequency-compensation" >}}), [Output Networks]({{< relref "output-networks" >}}), and [Protection Circuits]({{< relref "protection-circuits" >}}).*

## References

- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 5.3 to 5.3.2 and Table 4, on output topologies, gain plots, and doubled devices
- Rod Elliott, [*Compound Pair vs. Darlington Pairs*](https://sound-au.com/articles/cmpd-vs-darl.htm), 2011
- Sanken, [2SC3857 and 2SA1493 datasheets](https://www.ame.cz/2SC3857-2SA1493-Sanken-par-pro-NF-vykonove-zesilovace-a42650712.pdf); Renesas, [2SK1058 datasheet](https://www.renesas.com/en/document/dst/2sk1056-2sk1057-2sk1058-datasheet); Intersil, [IRFP240 datasheet](https://cdn.shopify.com/s/files/1/2132/9029/files/datasheet_1_240.pdf)
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, pages 6 and 9; *Onkyo Service Manual, Model A-8170*, schematic; *Carver M-500t Service Manual*, page 13
- `ee-notebook`, *Class AB Output Stage*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, on output stages and MOSFETs
