---
title: "Output Networks"
weight: 110
---
{{< katex >}}{{< /katex >}}

# Output Networks

A trailer is joined to a car by a hitch with a little give in it. On a smooth road the hitch does nothing that anyone notices. But without that give, every jolt of the trailer would go straight into the steering.

The output network is an amplifier's hitch. It is a coil, a resistor or two, and a capacitor, just before the terminals. At audio frequencies it does almost nothing. At high frequencies it keeps the load from reaching back into the feedback loop.

*Calculated* values come from `tools/output-network/`, which adds these parts to the loop from [Frequency Compensation]({{< relref "frequency-compensation" >}}). The rise of the output stage's impedance is assumed. *Published* values come from service manuals and datasheets. Nothing here has been measured.

## The Engineering Problem

An amplifier is designed on a bench, with an 8 Ω resistor. Then it is sold, and connected to anything:

- A loudspeaker whose impedance rises, falls, and changes phase
- Cable with capacitance and inductance of its own
- A crossover that looks like a capacitor at some frequency
- Nothing at all

The feedback loop runs out of gain at a few hundred kilohertz. What the load does *there* decides whether the amplifier is stable, and no loudspeaker maker specifies it.

## Theory of Operation

### Why a Capacitor Is the Difficult Load

The output stage has some impedance of its own before feedback acts. A capacitor across the output forms a low-pass filter with it, inside the loop. That is one more delay, just where the loop can least afford it.

It gets worse. The output stage's impedance rises with frequency, because its transistors lose current gain. An impedance that rises with frequency behaves like an inductor. An inductor and a capacitor resonate, and a resonance uses up phase very suddenly.

### Three Parts, Three Jobs

- **The coil** has almost no impedance at 20 kHz and several ohms at 500 kHz. It separates the load from the loop at the frequencies where separation matters.
- **The resistor across the coil** stops the coil from resonating with the load.
- **The Zobel network**, a resistor and capacitor to ground, does the opposite of the coil. It is nothing at audio frequencies and about 10 Ω at high ones. It makes sure that the output stage always has *some* resistive load, even with a loudspeaker whose impedance is climbing or with nothing connected.

The coil deals with loads that are too low at high frequency. The Zobel deals with loads that are too high.

## Mathematical Model

### The Coil

$$|Z_L| = 2 \pi f L$$

| Coil | At 20 kHz | At 500 kHz | Loss at 20 kHz into 8 Ω | Into 2 Ω |
|------|-----------|------------|--------------------------|----------|
| 0.8 µH | 0.10 Ω | 2.5 Ω | Under 0.01 dB | 0.02 dB |
| 2 µH | 0.25 Ω | 6.3 Ω | 0.01 dB | 0.10 dB |
| 5 µH | 0.63 Ω | 16 Ω | 0.07 dB | 0.57 dB |

The loss is negligible with ordinary values. The damping factor shows the coil more clearly, because feedback cannot correct what comes after it. With 2 µH, it cannot be better than about 32 at 20 kHz, however good the amplifier. That sounds alarming and matters little: damping is a bass quality, and at 100 Hz the same coil is about a thousandth of an ohm.

### The Zobel Corner

$$f = \frac{1}{2 \pi R C}$$

With 10 Ω and 0.1 µF that is 160 kHz. Above it, the network is mostly a 10 Ω resistor.

### Power in the Zobel Resistor

| Signal at the output | Power in 10 Ω, with 0.1 µF |
|----------------------|----------------------------|
| 100 W into 8 Ω at 1 kHz | Almost none |
| The same voltage at 20 kHz | 1.2 W |
| The same voltage at 50 kHz | 7 W |
| The same voltage at 100 kHz | 23 W |
| Oscillation, 10 V at 500 kHz | 9 W |

Music has little energy at 20 kHz, so a 1 or 2 W part is normally enough. The table also explains two familiar events: a Zobel resistor that burned during a careless high-frequency test, and one that burned because the amplifier was oscillating. **A scorched Zobel resistor is evidence. It is rarely the fault.**

## Circuit Topologies

{{< circuit caption="The usual arrangement. Feedback is taken first, then the Zobel network, then the coil with its resistor, then the relay." >}}
<svg viewBox="0 0 680 230" width="680" role="img" aria-label="Output path: output stage, feedback takeoff, Zobel resistor and capacitor to ground, coil with parallel resistor, relay contact, and loudspeaker" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M30 55V125L90 90ZM90 90H320M420 90H490M490 90L520 76M524 90H610V110M610 170V200"/>
<path d="M140 90V40H60"/><path d="M60 40l10 -4v8z" fill="currentColor" stroke="none"/>
<path d="M230 90V108M224 108H236V140H224ZM230 140V160M218 160H242M218 168H242M230 168V200" stroke="#2563eb"/>
<path d="M320 90H335a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0H420" stroke="#dc2626"/>
<path d="M325 90V130H350M390 130H415V90M350 124H390V136H350Z" stroke="#dc2626"/>
<path d="M600 110H620V170H600ZM600 125L585 110V170L600 155"/>
<path d="M220 200H240M224 205H236M228 210H232M600 200H620M604 205H616M608 210H612"/>
<g fill="currentColor" stroke="none"><circle cx="140" cy="90" r="3"/><circle cx="230" cy="90" r="3"/><circle cx="325" cy="90" r="3"/><circle cx="415" cy="90" r="3"/><circle cx="490" cy="90" r="3"/><circle cx="524" cy="90" r="3"/>
<text x="26" y="150">Output stage</text><text x="150" y="44">Feedback</text><text x="248" y="128" fill="#2563eb">10 Ω</text><text x="248" y="169" fill="#2563eb">0.1 µF</text><text x="230" y="226" text-anchor="middle" fill="#2563eb">Zobel network</text>
<text x="367" y="72" text-anchor="middle" fill="#dc2626">2 µH</text><text x="370" y="154" text-anchor="middle" fill="#dc2626">10 Ω</text><text x="507" y="66" text-anchor="middle">Relay</text><text x="630" y="144">Load</text></g>
</svg>
{{< /circuit >}}

**Zobel before the coil.** The output stage has its resistive load right beside it, through the shortest path. This is the common choice.

**Zobel after the coil.** It then damps the coil and load together. In the model the difference is small.

**Zobel at both places.** The second one, at the terminals, also blocks radio signals that arrive on the loudspeaker cable.

**No coil.** The amplifier relies on its own margin and on whatever the cable adds. Some designs use a few tenths of an ohm in series instead. That wastes power and reduces damping at all frequencies.

### Making the Coil

- **Air core only.** An iron or ferrite core saturates at high current, and its inductance changes with the music. The coil is outside the feedback loop, so that distortion is never corrected.
- **Thick wire**, because its resistance is also outside the loop. About 20 turns of 1.5 mm wire, 13.5 mm across, make 2 µH with only 8 mΩ (*calculated*).
- **Away from the input**, and turned at a right angle to other coils. It is a small transformer waiting for a partner.
- **Often wound on its own damping resistor**, which saves space. The resistor should not be a wirewound type.

## In the Three Amplifiers

Component values are *published* unless noted.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Coil | 2 µH | Marked "S-0.8E", probably 0.8 µH (*inferred*) | None found |
| Resistor across it | 2.2 Ω, 2 W | None found | — |
| Zobel resistor | 10 Ω, 2 W | Two of 16 Ω, 1 W, which appear to be in parallel | Two of 10 Ω, 2 W |
| Zobel capacitor | 0.1 µF | 0.047 µF | Two of 0.047 µF |
| Zobel position | Before the coil | After the coil | At the output |
| Zobel corner (*calculated*) | 160 kHz | 420 kHz | 340 kHz |
| Damping factor | 60 | 50 | More than 30 |

**The Marantz** has every part, in the textbook order. Its 2.2 Ω is lower than the usual 10 Ω. It isolates less at very high frequency, and damps ringing much better, as the graph below shows.

**The Onkyo** puts its Zobel on the loudspeaker side of the coil. No resistor across the coil appears on the schematic or in the parts list. The Zobel does part of that job there. Its small coil suits its fast loop, which was estimated to cross at 1.3 MHz.

**The Carver** seems to have no output coil. Neither its schematic nor its parts list shows one, although each channel has two complete Zobel networks. *Frequency Compensation* found an unusual number of other measures in this amplifier, and those may be what makes a coil unnecessary (*inferred*). It is a reason for care with very high-capacitance cable, and for not adding a coil on a whim.

## Design Trade-offs

| Choice | In favor | Against |
|--------|----------|---------|
| Larger coil | Better isolation | Treble loss into low impedances; larger and more resistive |
| Smaller coil | Less loss | Less protection from small capacitances |
| Low resistor across the coil | Good damping | Less isolation |
| High resistor across the coil | Good isolation | More ringing at the loudspeaker |
| Larger Zobel capacitor | Acts at a lower frequency | More heat in its resistor, more current at 20 kHz |
| Feedback after the coil | Corrects the coil's loss | Puts the load back in the loop, which defeats the coil |

Texas Instruments gives a compact example for the LM3886, a power amplifier on one chip. Connected directly to a capacitor, it rings with more than about **0.2 µF**. The suggested remedy is **0.7 µH in parallel with 10 Ω** (*published*).

## Simulation

{{< circuit caption="Calculated for the running example. Below zero, the amplifier oscillates." >}}
<svg viewBox="0 0 600 336" width="600" role="img" aria-label="Phase margin against load capacitance: without a network it collapses, with the coil it stays high" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V260M185 40V260M310 40V260M435 40V260M560 40V260M60 40H560M60 100H560M60 160H560M60 220H560M60 260H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60 220H560" stroke-width="1.6"/>
<path d="M60.0 71.8L66.2 71.9L72.5 71.9L78.8 71.9L85.0 71.9L91.2 71.9L97.5 71.9L103.8 72.0L110.0 72.0L116.2 72.0L122.5 72.1L128.8 72.1L135.0 72.1L141.2 72.2L147.5 72.2L153.8 72.3L160.0 72.4L166.2 72.4L172.5 72.5L178.8 72.6L185.0 72.7L191.2 72.9L197.5 73.0L203.8 73.5L210.0 73.6L216.2 73.8L222.5 74.1L228.8 74.3L235.0 74.6L241.2 75.2L247.5 75.6L253.8 76.0L260.0 76.8L266.2 77.4L272.5 78.3L278.8 79.0L285.0 80.2L291.2 81.1L297.5 82.5L303.8 84.2L310.0 86.0L316.2 88.6L322.5 91.0L328.8 94.4L335.0 99.1L341.2 104.6L347.5 112.2L353.8 124.0L360.0 150.4L366.2 197.9L372.5 218.0L378.8 227.9L385.0 233.8L391.2 239.4L397.5 241.1L403.8 242.5L410.0 243.8L416.2 245.0L422.5 246.0L428.8 246.8L435.0 244.7L441.2 245.4L447.5 245.9L453.8 244.0L460.0 244.4L466.2 242.6L472.5 242.9L478.8 241.2L485.0 239.7L491.2 239.9L497.5 238.4L503.8 237.1L510.0 237.2L516.2 235.9L522.5 234.8L528.8 234.9L535.0 233.8L541.2 232.7L547.5 231.8L553.8 231.8L560.0 231.0" stroke="#dc2626" stroke-width="2"/>
<path d="M60.0 74.9L66.2 74.9L72.5 75.0L78.8 75.0L85.0 75.0L91.2 75.0L97.5 75.0L103.8 75.1L110.0 75.1L116.2 75.1L122.5 75.1L128.8 75.2L135.0 75.2L141.2 75.3L147.5 75.3L153.8 75.4L160.0 75.5L166.2 75.5L172.5 75.6L178.8 75.7L185.0 76.2L191.2 76.3L197.5 76.4L203.8 76.6L210.0 76.7L216.2 76.9L222.5 77.1L228.8 77.4L235.0 78.0L241.2 78.3L247.5 78.7L253.8 79.1L260.0 79.9L266.2 80.5L272.5 81.0L278.8 82.1L285.0 83.3L291.2 84.2L297.5 85.6L303.8 87.3L310.0 89.1L316.2 91.2L322.5 93.5L328.8 96.8L335.0 100.7L341.2 105.2L347.5 111.3L353.8 119.8L360.0 131.7L366.2 149.0L372.5 175.0L378.8 195.4L385.0 209.5L391.2 217.9L397.5 223.0L403.8 228.0L410.0 232.7L416.2 234.1L422.5 235.4L428.8 236.6L435.0 237.7L441.2 238.6L447.5 239.4L453.8 240.1L460.0 238.6L466.2 239.1L472.5 237.7L478.8 238.1L485.0 236.8L491.2 237.1L497.5 235.9L503.8 236.2L510.0 235.0L516.2 233.9L522.5 234.1L528.8 233.0L535.0 232.1L541.2 232.2L547.5 231.3L553.8 230.5L560.0 230.6" stroke="#16a34a" stroke-width="2"/>
<path d="M60.0 72.5L66.2 72.5L72.5 72.5L78.8 72.5L85.0 72.5L91.2 72.5L97.5 72.6L103.8 72.6L110.0 72.6L116.2 72.6L122.5 72.6L128.8 72.7L135.0 72.7L141.2 72.7L147.5 72.8L153.8 72.8L160.0 72.9L166.2 72.9L172.5 73.0L178.8 73.0L185.0 73.1L191.2 73.2L197.5 73.3L203.8 73.4L210.0 73.5L216.2 73.7L222.5 73.8L228.8 74.0L235.0 74.2L241.2 74.4L247.5 74.7L253.8 74.6L260.0 74.9L266.2 75.2L272.5 75.1L278.8 75.3L285.0 75.2L291.2 75.3L297.5 74.9L303.8 74.4L310.0 73.9L316.2 73.0L322.5 72.2L328.8 71.1L335.0 70.3L341.2 69.5L347.5 68.9L353.8 68.6L360.0 68.2L366.2 67.8L372.5 67.6L378.8 67.7L385.0 67.5L391.2 67.4L397.5 67.3L403.8 67.2L410.0 67.1L416.2 67.0L422.5 67.0L428.8 67.3L435.0 67.3L441.2 67.2L447.5 67.2L453.8 67.2L460.0 67.2L466.2 67.2L472.5 67.2L478.8 67.2L485.0 67.1L491.2 67.1L497.5 67.1L503.8 67.1L510.0 67.1L516.2 67.1L522.5 67.1L528.8 67.1L535.0 67.1L541.2 67.1L547.5 67.1L553.8 67.1L560.0 67.1" stroke="#2563eb" stroke-width="2"/>
<text x="60" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 nF</text>
<text x="185" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 nF</text>
<text x="310" y="278" text-anchor="middle" fill="currentColor" stroke="none">0.1 µF</text>
<text x="435" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 µF</text>
<text x="560" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 µF</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">90°</text>
<text x="52" y="104" text-anchor="end" fill="currentColor" stroke="none">60°</text>
<text x="52" y="164" text-anchor="end" fill="currentColor" stroke="none">30°</text>
<text x="52" y="224" text-anchor="end" fill="currentColor" stroke="none">0°</text>
<text x="52" y="264" text-anchor="end" fill="currentColor" stroke="none">−20°</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Phase margin</text>
<text x="560" y="298" text-anchor="end" fill="currentColor" stroke="none">Capacitance in parallel with 8 Ω</text>
<text x="60" y="324" text-anchor="start" fill="#dc2626" stroke="none">No network</text>
<text x="160" y="324" text-anchor="start" fill="#16a34a" stroke="none">Zobel only</text>
<text x="250" y="324" text-anchor="start" fill="#2563eb" stroke="none">Zobel, coil and resistor</text>
</svg>
{{< /circuit >}}

| Load | No network | Coil without its resistor | Complete network |
|------|-----------|---------------------------|------------------|
| 8 Ω | 74° | 74° | 74° |
| 8 Ω and 0.1 µF | 67° | 78° | 73° |
| 8 Ω and 0.47 µF | **−10°** | 78° | 76° |
| 8 Ω and 2 µF | **−11°** | 78° | 76° |
| 0.1 µF alone | 68° | **−8°** | 71° |
| Model loudspeaker and 0.1 µF | 68° | **−5°** | 70° |

Three things stand out:

- **The limit is sudden.** With no network, the margin is healthy at 0.1 µF and gone before 0.4 µF. The LM3886's published limit of 0.2 µF, for a different amplifier, falls in the same region. *Frequency Compensation* gave a gentler result, 44° at 1 µF, because its output stage was a plain resistance. Letting that impedance rise with frequency, as a real one does, turns ringing into oscillation.
- **The complete network makes the load almost irrelevant.** The margin hardly moves from 1 nF to 10 µF.
- **A coil without its resistor can be worse than no coil.** With an ordinary loudspeaker and a little capacitance, coil and capacitor resonate, and the loop oscillates. The Onkyo's arrangement escapes this in the model. Its margin with the same load is 51°, because its coil is smaller and its Zobel is on the far side.

The model gives the Zobel network itself little credit. It changes these numbers by only a few degrees at most loads, and does not prevent the collapse. Its real work is at higher frequencies, inside the output stage, where a follower without a resistive load can oscillate alone. This simple model does not include that, so the graph should not be read as permission to leave it out.

### Ringing That Is Not Instability

{{< circuit caption="Calculated: a small step into 8 Ω and 2 µF, a severe load. The loop is stable in all three cases." >}}
<svg viewBox="0 0 600 308" width="600" role="img" aria-label="Step response at the terminals into 8 ohms and 2 microfarads: the bare coil rings longest, and a 2.2 ohm resistor settles it best" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 30V250M143 30V250M227 30V250M310 30V250M393 30V250M477 30V250M560 30V250M60 250H560M60 200H560M60 150H560M60 100H560M60 50H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 250.0L62.5 250.0L65.0 249.9L67.5 249.5L70.0 248.7L72.5 247.4L75.0 245.7L77.5 243.5L80.0 240.8L82.5 237.6L85.0 234.1L87.5 230.1L90.0 225.7L92.5 220.9L95.0 215.9L97.5 210.5L100.0 204.8L102.5 199.0L105.0 192.9L107.5 186.6L110.0 180.2L112.5 173.7L115.0 167.2L117.5 160.6L120.0 154.1L122.5 147.5L125.0 141.1L127.5 134.8L130.0 128.6L132.5 122.6L135.0 116.8L137.5 111.2L140.0 105.9L142.5 100.9L145.0 96.2L147.5 91.8L150.0 87.8L152.5 84.2L155.0 80.9L157.5 78.1L160.0 75.7L162.5 73.7L165.0 72.1L167.5 71.0L170.0 70.2L172.5 70.0L175.0 70.1L177.5 70.7L180.0 71.7L182.5 73.1L185.0 75.0L187.5 77.2L190.0 79.7L192.5 82.6L195.0 85.9L197.5 89.5L200.0 93.3L202.5 97.4L205.0 101.8L207.5 106.4L210.0 111.1L212.5 116.1L215.0 121.1L217.5 126.3L220.0 131.6L222.5 136.8L225.0 142.2L227.5 147.5L230.0 152.7L232.5 157.9L235.0 163.0L237.5 168.0L240.0 172.9L242.5 177.5L245.0 182.0L247.5 186.3L250.0 190.3L252.5 194.1L255.0 197.6L257.5 200.8L260.0 203.7L262.5 206.3L265.0 208.6L267.5 210.5L270.0 212.1L272.5 213.4L275.0 214.3L277.5 214.8L280.0 215.0L282.5 214.9L285.0 214.4L287.5 213.6L290.0 212.4L292.5 210.9L295.0 209.1L297.5 207.0L300.0 204.6L302.5 202.0L305.0 199.1L307.5 196.0L310.0 192.6L312.5 189.1L315.0 185.4L317.5 181.5L320.0 177.5L322.5 173.4L325.0 169.3L327.5 165.0L330.0 160.7L332.5 156.4L335.0 152.2L337.5 147.9L340.0 143.7L342.5 139.6L345.0 135.6L347.5 131.7L350.0 127.9L352.5 124.3L355.0 120.9L357.5 117.6L360.0 114.6L362.5 111.8L365.0 109.2L367.5 106.8L370.0 104.8L372.5 102.9L375.0 101.4L377.5 100.1L380.0 99.1L382.5 98.4L385.0 98.0L387.5 97.9L390.0 98.0L392.5 98.4L395.0 99.1L397.5 100.1L400.0 101.3L402.5 102.8L405.0 104.5L407.5 106.4L410.0 108.5L412.5 110.9L415.0 113.4L417.5 116.1L420.0 119.0L422.5 122.0L425.0 125.1L427.5 128.4L430.0 131.7L432.5 135.1L435.0 138.5L437.5 141.9L440.0 145.4L442.5 148.9L445.0 152.3L447.5 155.7L450.0 159.0L452.5 162.2L455.0 165.4L457.5 168.4L460.0 171.3L462.5 174.1L465.0 176.7L467.5 179.2L470.0 181.4L472.5 183.5L475.0 185.4L477.5 187.0L480.0 188.5L482.5 189.7L485.0 190.7L487.5 191.5L490.0 192.1L492.5 192.4L495.0 192.5L497.5 192.4L500.0 192.0L502.5 191.5L505.0 190.7L507.5 189.7L510.0 188.5L512.5 187.1L515.0 185.5L517.5 183.8L520.0 181.8L522.5 179.8L525.0 177.6L527.5 175.3L530.0 172.8L532.5 170.3L535.0 167.7L537.5 165.0L540.0 162.3L542.5 159.5L545.0 156.7L547.5 153.9L550.0 151.1L552.5 148.4L555.0 145.6L557.5 142.9L560.0 140.3" stroke="#dc2626" stroke-width="2"/>
<path d="M60.0 250.0L62.5 249.9L65.0 249.6L67.5 248.8L70.0 247.4L72.5 245.6L75.0 243.3L77.5 240.5L80.0 237.3L82.5 233.7L85.0 229.7L87.5 225.3L90.0 220.6L92.5 215.6L95.0 210.3L97.5 204.8L100.0 199.1L102.5 193.3L105.0 187.3L107.5 181.2L110.0 175.0L112.5 168.8L115.0 162.6L117.5 156.5L120.0 150.4L122.5 144.4L125.0 138.5L127.5 132.9L130.0 127.4L132.5 122.1L135.0 117.0L137.5 112.2L140.0 107.7L142.5 103.5L145.0 99.6L147.5 96.1L150.0 92.9L152.5 90.0L155.0 87.5L157.5 85.4L160.0 83.7L162.5 82.4L165.0 81.4L167.5 80.9L170.0 80.7L172.5 80.9L175.0 81.4L177.5 82.3L180.0 83.6L182.5 85.2L185.0 87.1L187.5 89.3L190.0 91.8L192.5 94.6L195.0 97.6L197.5 100.9L200.0 104.4L202.5 108.0L205.0 111.9L207.5 115.8L210.0 119.9L212.5 124.1L215.0 128.3L217.5 132.6L220.0 136.9L222.5 141.2L225.0 145.5L227.5 149.8L230.0 153.9L232.5 158.0L235.0 162.0L237.5 165.8L240.0 169.5L242.5 173.1L245.0 176.4L247.5 179.6L250.0 182.5L252.5 185.3L255.0 187.7L257.5 190.0L260.0 192.0L262.5 193.7L265.0 195.2L267.5 196.4L270.0 197.4L272.5 198.1L275.0 198.5L277.5 198.6L280.0 198.5L282.5 198.2L285.0 197.6L287.5 196.7L290.0 195.6L292.5 194.3L295.0 192.8L297.5 191.0L300.0 189.1L302.5 187.0L305.0 184.7L307.5 182.3L310.0 179.8L312.5 177.2L315.0 174.4L317.5 171.6L320.0 168.7L322.5 165.7L325.0 162.7L327.5 159.7L330.0 156.7L332.5 153.7L335.0 150.8L337.5 147.9L340.0 145.0L342.5 142.2L345.0 139.6L347.5 137.0L350.0 134.5L352.5 132.2L355.0 129.9L357.5 127.9L360.0 126.0L362.5 124.2L365.0 122.6L367.5 121.2L370.0 120.0L372.5 118.9L375.0 118.1L377.5 117.4L380.0 116.9L382.5 116.6L385.0 116.5L387.5 116.6L390.0 116.8L392.5 117.2L395.0 117.8L397.5 118.5L400.0 119.4L402.5 120.5L405.0 121.7L407.5 123.0L410.0 124.5L412.5 126.0L415.0 127.7L417.5 129.5L420.0 131.3L422.5 133.2L425.0 135.2L427.5 137.2L430.0 139.3L432.5 141.3L435.0 143.4L437.5 145.5L440.0 147.6L442.5 149.7L445.0 151.7L447.5 153.7L450.0 155.6L452.5 157.5L455.0 159.3L457.5 161.0L460.0 162.7L462.5 164.2L465.0 165.7L467.5 167.0L470.0 168.2L472.5 169.3L475.0 170.3L477.5 171.2L480.0 171.9L482.5 172.5L485.0 173.0L487.5 173.4L490.0 173.6L492.5 173.7L495.0 173.7L497.5 173.5L500.0 173.2L502.5 172.8L505.0 172.3L507.5 171.7L510.0 171.0L512.5 170.1L515.0 169.2L517.5 168.2L520.0 167.1L522.5 166.0L525.0 164.8L527.5 163.5L530.0 162.2L532.5 160.8L535.0 159.4L537.5 158.0L540.0 156.5L542.5 155.1L545.0 153.6L547.5 152.2L550.0 150.7L552.5 149.3L555.0 147.9L557.5 146.6L560.0 145.2" stroke="#2563eb" stroke-width="2"/>
<path d="M60.0 250.0L62.5 249.9L65.0 248.9L67.5 246.8L70.0 243.8L72.5 240.1L75.0 235.9L77.5 231.3L80.0 226.4L82.5 221.3L85.0 216.1L87.5 210.7L90.0 205.2L92.5 199.6L95.0 194.0L97.5 188.4L100.0 182.8L102.5 177.3L105.0 171.8L107.5 166.5L110.0 161.3L112.5 156.2L115.0 151.3L117.5 146.6L120.0 142.1L122.5 137.9L125.0 133.9L127.5 130.1L130.0 126.6L132.5 123.3L135.0 120.4L137.5 117.7L140.0 115.3L142.5 113.1L145.0 111.3L147.5 109.8L150.0 108.5L152.5 107.5L155.0 106.7L157.5 106.3L160.0 106.1L162.5 106.1L165.0 106.4L167.5 106.9L170.0 107.6L172.5 108.5L175.0 109.5L177.5 110.8L180.0 112.2L182.5 113.8L185.0 115.5L187.5 117.3L190.0 119.2L192.5 121.2L195.0 123.3L197.5 125.4L200.0 127.6L202.5 129.8L205.0 132.1L207.5 134.3L210.0 136.5L212.5 138.7L215.0 140.9L217.5 143.1L220.0 145.2L222.5 147.2L225.0 149.2L227.5 151.1L230.0 152.9L232.5 154.6L235.0 156.3L237.5 157.8L240.0 159.3L242.5 160.6L245.0 161.8L247.5 162.9L250.0 163.9L252.5 164.8L255.0 165.5L257.5 166.2L260.0 166.7L262.5 167.2L265.0 167.5L267.5 167.7L270.0 167.8L272.5 167.8L275.0 167.8L277.5 167.6L280.0 167.3L282.5 167.0L285.0 166.6L287.5 166.1L290.0 165.6L292.5 165.0L295.0 164.3L297.5 163.6L300.0 162.8L302.5 162.0L305.0 161.2L307.5 160.4L310.0 159.5L312.5 158.6L315.0 157.7L317.5 156.8L320.0 155.9L322.5 155.1L325.0 154.2L327.5 153.3L330.0 152.5L332.5 151.6L335.0 150.9L337.5 150.1L340.0 149.3L342.5 148.6L345.0 148.0L347.5 147.4L350.0 146.8L352.5 146.2L355.0 145.7L357.5 145.3L360.0 144.9L362.5 144.5L365.0 144.2L367.5 143.9L370.0 143.7L372.5 143.5L375.0 143.4L377.5 143.3L380.0 143.2L382.5 143.2L385.0 143.2L387.5 143.3L390.0 143.3L392.5 143.5L395.0 143.6L397.5 143.8L400.0 144.0L402.5 144.3L405.0 144.5L407.5 144.8L410.0 145.1L412.5 145.4L415.0 145.7L417.5 146.1L420.0 146.4L422.5 146.8L425.0 147.1L427.5 147.5L430.0 147.8L432.5 148.2L435.0 148.5L437.5 148.9L440.0 149.2L442.5 149.5L445.0 149.9L447.5 150.2L450.0 150.5L452.5 150.8L455.0 151.0L457.5 151.3L460.0 151.5L462.5 151.7L465.0 151.9L467.5 152.1L470.0 152.3L472.5 152.5L475.0 152.6L477.5 152.7L480.0 152.8L482.5 152.9L485.0 152.9L487.5 153.0L490.0 153.0L492.5 153.0L495.0 153.0L497.5 153.0L500.0 153.0L502.5 152.9L505.0 152.9L507.5 152.8L510.0 152.7L512.5 152.6L515.0 152.5L517.5 152.4L520.0 152.3L522.5 152.2L525.0 152.0L527.5 151.9L530.0 151.8L532.5 151.6L535.0 151.5L537.5 151.4L540.0 151.2L542.5 151.1L545.0 150.9L547.5 150.8L550.0 150.7L552.5 150.5L555.0 150.4L557.5 150.3L560.0 150.1" stroke="#16a34a" stroke-width="2"/>
<text x="60" y="268" text-anchor="middle" fill="currentColor" stroke="none">0 µs</text>
<text x="143" y="268" text-anchor="middle" fill="currentColor" stroke="none">5 µs</text>
<text x="227" y="268" text-anchor="middle" fill="currentColor" stroke="none">10 µs</text>
<text x="310" y="268" text-anchor="middle" fill="currentColor" stroke="none">15 µs</text>
<text x="393" y="268" text-anchor="middle" fill="currentColor" stroke="none">20 µs</text>
<text x="477" y="268" text-anchor="middle" fill="currentColor" stroke="none">25 µs</text>
<text x="560" y="268" text-anchor="middle" fill="currentColor" stroke="none">30 µs</text>
<text x="52" y="254" text-anchor="end" fill="currentColor" stroke="none">0%</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">50%</text>
<text x="52" y="154" text-anchor="end" fill="currentColor" stroke="none">100%</text>
<text x="52" y="104" text-anchor="end" fill="currentColor" stroke="none">150%</text>
<text x="52" y="54" text-anchor="end" fill="currentColor" stroke="none">200%</text>
<text x="60" y="20" text-anchor="start" fill="currentColor" stroke="none">Voltage at the loudspeaker terminals</text>
<text x="60" y="296" text-anchor="start" fill="#dc2626" stroke="none">Coil alone</text>
<text x="150" y="296" text-anchor="start" fill="#2563eb" stroke="none">Coil with 10 Ω across it</text>
<text x="330" y="296" text-anchor="start" fill="#16a34a" stroke="none">Coil with 2.2 Ω across it</text>
</svg>
{{< /circuit >}}

The voltage *at the loudspeaker* swings far past its target, although the loop keeps a margin of more than 70°. This is the coil and the load ringing together, outside the feedback loop, near 77 kHz. Music has nothing there to excite it. On an oscilloscope it looks like a sick amplifier.

A probe on the amplifier side of the coil settles the question. **If the waveform there is clean, the loop is stable.**

### Try It: Keep the Load Out of the Loop

This is the lab from [Frequency Compensation]({{< relref "frequency-compensation#try-it-choose-the-capacitor" >}}), now used for awkward loads. The thick bar under the dot is the phase margin. If it points down, the loop oscillates.

{{< lab name="loop" models="loop" caption="Calculated live, for the running example. Small signals only." >}}
**Included:** the feedback loop with its compensation, the output network, and a resistor and capacitor as the load. The result is exact for this circuit. There is no time step.

**Left out:**

- **Clipping and slewing.** The model is linear, so an oscillation grows forever. In a real amplifier it grows until the rails or the slew rate stop it, or something burns.
- **A follower oscillating alone.** This is the Zobel network's most important job, so the lab makes the Zobel look less useful than it is.
- **A real loudspeaker**, and the inductance of its cable.

**The Marantz's, Onkyo's, and Carver's parts** are their output networks on *this* amplifier. Their own loops are different, so the results say nothing about whether those amplifiers are stable. The Onkyo's 0.8 µH is inferred.

**Assumed:** the output stage's speed, its 0.1 µH, and the stray capacitances.
{{< /lab >}}

1. **[No network, no capacitor](#lab=loop&net=0&span=30).** All is well. Move *Load capacitor* slowly up. The step begins to ring, and at about 0.33 µF the loop starts to oscillate.
2. **[Look at the oscillation](#lab=loop&preset=cable).** At 0.47 µF the margin is −10°, and the output turns at 670 kHz.
3. **[Fit the complete network](#lab=loop&preset=saved).** The same capacitor, and the margin is back to 76°. Sweep the capacitor over its whole range. The margin hardly moves.
4. **[Fit the Zobel alone](#lab=loop&net=1&c=-6.33&span=30).** It is barely enough at 0.47 µF, and not enough at 1 µF. In this model, the coil does the isolating.
5. **[Forget the resistor across the coil](#lab=loop&net=2&r=0&c=-7&span=60).** The load is 0.1 µF and nothing else, as with a long cable and no loudspeaker. The coil and the capacitor resonate, and the loop oscillates at 350 kHz. It grows so slowly, doubling every 150 µs, that the start looks like harmless ringing. With no coil at all, this load is stable.
6. **[Ringing outside the loop](#lab=loop&net=3&c=-5.7&span=30).** With 2 µF, the loudspeaker side overshoots by 69%, while the amplifier side overshoots by only 3%. The loop is healthy. Now choose *The Marantz's parts*. Its 2.2 Ω resistor cuts the 69% to 44%.

**The lesson:** the network does not make the loop better. It stops the load from making it worse.

## Experimental Validation

Nothing has been measured yet. On a working amplifier:

1. **Coil and resistances**, power off: the coil reads close to 0 Ω, the same as shorted leads. That also hides the resistor across it, which must be lifted to be measured.
2. **Small square wave**, 10 kHz and about 1 V, into 8 Ω, then with 0.1, 0.47, and 2 µF added. Compare both sides of the coil.
3. **The same capacitors without the 8 Ω.** This is the harder test.
4. **Frequency response** at 20 kHz into 8 Ω and 4 Ω, to show the coil's small loss.

> **Hazard:** Capacitive-load tests can set off full-power oscillation. Use a current-limited supply or lamp limiter, a small signal, and film capacitors rated above the rail voltage. Watch the supply current, and switch off if it jumps. Keep fingers away from the Zobel resistor, which can burn skin within seconds.

This test is for an amplifier with a complete, healthy network. It is a poor idea on the Carver, which seems to have no coil, and on any amplifier that cannot be replaced.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Zobel resistor burned | Oscillation, or a test at high frequency and high power | Compensation parts, output devices, decoupling; the resistor last |
| Burned again soon after replacement | The oscillation is still there | Output on an oscilloscope before the coil |
| Amplifier runs hot or oscillates with no loudspeaker | Zobel open: a cracked resistor or dry joint | Zobel resistor, one leg lifted |
| Fault only with certain cables or loudspeakers | Coil resistor open, or a coil missing after a repair | That resistor, lifted; compare with the good channel |
| No output, with a good signal before the coil | Broken coil joint or relay contact | Signal on each side of the coil and relay |
| Intermittent output, worse with heat | Cracked joint at the coil, which is heavy and vibrates | Joints under magnification |
| Discolored board around the coil | A poor joint heated by load current | The joint, then the copper around it |
| Output shorted to ground | Zobel capacitor and resistor both failed, rarely | Zobel, one leg lifted |

A symptom suggests where to measure. It is not a diagnosis.

### Replacing Parts

1. **Ask why the Zobel burned** before replacing it. First power goes through a limiter, with an oscilloscope on the output.
2. **Use a non-inductive resistor** of the original value: carbon composition, metal oxide, or film. A wirewound part has inductance of its own.
3. **Use a film capacitor** rated above the full rail voltage with margin, and 100 V or more in amplifiers of this size. The capacitor sees the whole output swing.
4. **Copy the coil exactly**: turns, diameter, and wire. Do not substitute a small ferrite-core choke of the same value.
5. **Do not leave the coil out**, and do not bypass it with a wire for a "more direct" sound.
6. **Reheat the coil's joints** during any service. It is one of the heaviest parts on the board.

*Continues in [Protection Circuits]({{< relref "protection-circuits" >}}) and [Class D Subsystems]({{< relref "class-d-subsystems" >}}), where the output filter is a very different thing.*

## References

- Texas Instruments, [LM3886 datasheet](https://www.ti.com/lit/ds/symlink/lm3886.pdf), "Reactive Loading" and "Lead Inductance"
- Kent H. Lundberg, [*Internal and External Op-Amp Compensation: A Control-Centric Tutorial*](https://skoge.folk.ntnu.no/prost/proceedings/acc04/Papers/0926_FrP01.1.pdf), American Control Conference, 2004, on capacitive loads
- *Marantz Service Manual, Model 2275*, parts list, page 26; *Onkyo Service Manual, Model A-8170*, schematic and page 10; *Carver M-500t Service Manual*, pages 7 to 14
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- Further reading, not yet reviewed for this page: Douglas Self, *Audio Power Amplifier Design*, on output networks, and Bob Cordell, *Designing Audio Power Amplifiers*
