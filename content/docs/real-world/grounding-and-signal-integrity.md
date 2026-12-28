---
title: "Grounding and Signal Integrity"
weight: 20
---
{{< katex >}}{{< /katex >}}

# Grounding and Signal Integrity

A shower turns hot when someone flushes a toilet. Nothing is broken. The two share a cold-water pipe, and a large flow to one lowers the pressure at the other.

Ground wires are shared pipes. The loudspeaker's return current, the charging pulses of the supply, and the delicate input may all use the same few centimeters of copper. **Ground is not a place where voltage is zero. It is a wire with current in it.**

The running example takes 1 V in and delivers 100 W into 8 Ω, with peaks of 5 A. *Calculated* values come from `tools/grounding/`. *Published* values come from Douglas Self's articles, a datasheet, and service manuals. Nothing here has been measured.

## One Milliohm

Copper has little resistance, but not none:

| Conductor, 100 mm long | Resistance |
|------------------------|------------|
| Wire, 0.5 mm² | 3.4 mΩ |
| Wire, 1.5 mm² | 1.1 mΩ |
| Circuit-board trace, 10 mm wide | 4.9 mΩ |
| Circuit-board trace, 2 mm wide | 25 mΩ |

An amplifier amplifies the difference between its input and *its input's ground*. Any voltage on that ground is treated as music. Suppose just **1 mΩ** between the input's ground and the feedback network's ground is shared with each of these currents:

| Current sharing the wire | Error, against the 1 V input | What is heard |
|--------------------------|------------------------------|---------------|
| Load current | −49 dB (0.35%) | Nothing obvious from its own channel; crosstalk from the other |
| One supply rail's current | 0.08% distortion | Roughness, at any level where the output stage switches |
| Charging pulses, idling | −68 dB | **Buzz, all the time** |
| Charging pulses, full power | −52 dB | Louder buzz, behind the music |

[Input Stage]({{< relref "input-stage" >}}) and the chapters after it worked to get distortion below 0.01%. Ten centimeters of the wrong wire undoes it.

The problem grows with sensitivity. An amplifier that needs only 150 mV at its input, like the Onkyo's CD Direct, suffers 16 dB more from the same error.

Feedback does not help. The error enters with the signal, so the loop reproduces it faithfully.

### Three Kinds of Current

- **Clean but large** — the loudspeaker's return. Its shape is the music's.
- **Distorted** — the current in each supply rail. In a Class AB stage it is a train of half waves, rich in even harmonics.
- **Violent** — the charging pulses between rectifier and reservoirs. In the example they peak at 7 A, and repeat at twice the mains frequency.

Good grounding gives each kind its own way home.

## The Star

{{< circuit caption="The same three returns. On the left, the input's ground includes a wire that carries every current. On the right, each return has its own wire to one point." >}}
<svg viewBox="0 0 680 270" width="680" role="img" aria-label="Left: loudspeaker return, decoupling, and input ground share one wire to the reservoirs. Right: each has its own wire to a star point on a short spur from the reservoirs" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<g fill="currentColor" stroke="none"><text x="20" y="22" font-weight="bold">Shared wire</text><text x="360" y="22" font-weight="bold">Star</text>
<text x="20" y="74">Input ground</text><text x="20" y="124">Decoupling</text><text x="20" y="174">Loudspeaker return</text>
<text x="360" y="74">Input ground</text><text x="360" y="124">Decoupling</text><text x="360" y="174">Loudspeaker return</text>
<text x="240" y="247" text-anchor="end">Reservoirs</text><text x="620" y="247" text-anchor="end">Reservoirs</text><text x="612" y="112">Star point</text></g>
<path d="M105 70H180M100 120H180M145 170H180"/>
<path d="M180 70V215" stroke="#dc2626" stroke-width="3"/>
<path d="M180 215H260M260 185V198M248 198H272M248 205H272M260 205V225M248 225H272M248 232H272M260 232V245"/>
<path d="M445 70H600V120M440 120H600M485 170H600V120" stroke="#16a34a" stroke-width="2"/>
<path d="M600 120H560" stroke="#16a34a" stroke-width="2"/>
<path d="M600 120L625 145V215H645M645 185V198M633 198H657M633 205H657M645 205V225M633 225H657M633 232H657M645 232V245"/>
<g fill="currentColor" stroke="none"><circle cx="180" cy="70" r="3"/><circle cx="180" cy="120" r="3"/><circle cx="180" cy="170" r="3"/><circle cx="260" cy="215" r="3"/><circle cx="600" cy="120" r="4"/><circle cx="645" cy="215" r="3"/></g>
<g fill="#dc2626" stroke="none"><text x="190" y="112">Carries every</text><text x="190" y="127">current at once</text></g>
</svg>
{{< /circuit >}}

In a **star**, each circuit returns through its own wire to one point. Each wire still has a voltage along it. It is now the circuit's own, and nobody else's.

Texas Instruments gives the same advice for its LM3886 power amplifier chip: return the load, output network, and low-level grounds to the common point "through separate paths" (*published*). Its datasheet warns of oscillation as well as distortion, because a shared wire can feed the output back to the input.

### Where to Put the Star Point

**Not on the link between the reservoirs.** The charging pulses pass through that link. Self places the star on a short spur from it, where no pulse flows. [Power Supplies]({{< relref "power-supplies" >}}) shows the drawing.

### What Connects to It

| Return | Notes |
|--------|-------|
| Loudspeaker | Heaviest wire, straight from the terminal |
| Output network | Its own short path, near the output stage |
| Rail decoupling | **Never through the input ground** |
| Input, feedback network, and input stage | Joined to each other first, then one wire to the star |
| Protection and indicator circuits | With the dirty returns, not the clean ones |
| Chassis | One connection; see below |

**The input and feedback grounds belong together.** The amplifier compares the two, so a voltage *between* them is an error. If both move together, most of it cancels.

A perfect star is an ideal. At high frequencies a wire's inductance matters more than its resistance: 100 mm is about 0.6 mΩ at 1 kHz, and 0.3 Ω at 500 kHz. Small local decoupling capacitors therefore stay close to the devices they serve, even when a long wire to the star would look tidier.

## The Decoupling Trap

Small electrolytic capacitors from each rail to ground keep the amplifier stable. They also carry current. Every ripple and sag on the rail pushes current through them into whatever ground they use.

In the example at full power, a 220 µF decoupler passes about 60 mA at 120 Hz alone. Through 5 mΩ of shared trace, that is −73 dB of hum.

Self reports what happened in an otherwise excellent 60 W amplifier when its decouplers returned to the wrong ground (*published*):

| Frequency | Distortion rose by |
|-----------|--------------------|
| 1 kHz | More than ten times |
| 20 Hz | About 100 times |

The cure was one separate wire from the decouplers to the star.

## Coupling Through the Air

Two wires need not touch. Current in one makes a magnetic field, and a changing field creates a voltage in any loop nearby:

$$V = 2 \pi f M I$$

M, the mutual inductance, is larger when the wires are close and when the loop's **area** is large. The loop here is the input wire and its ground, or the feedback line and its ground.

{{< circuit caption="Calculated: distortion added when one supply rail's wire runs beside a 50 mm input loop. The loop is 10 mm wide, or 2 mm for the narrow one." >}}
<svg viewBox="0 0 620 315" width="620" role="img" aria-label="Calculated distortion induced by one supply wire near the input, against frequency. All lines rise tenfold for each decade of frequency" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="70" y="18" text-anchor="start" fill="currentColor" stroke="none">Added distortion</text>
<path d="M70 30.0H560" opacity="0.25"/>
<text x="64" y="34" text-anchor="end" fill="currentColor" stroke="none">1%</text>
<path d="M70 76.0H560" opacity="0.25"/>
<text x="64" y="80" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<path d="M70 122.0H560" opacity="0.25"/>
<text x="64" y="126" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M70 168.0H560" opacity="0.25"/>
<text x="64" y="172" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M70 214.0H560" opacity="0.25"/>
<text x="64" y="218" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<path d="M70 260.0H560" opacity="0.25"/>
<text x="64" y="264" text-anchor="end" fill="currentColor" stroke="none">0.00001%</text>
<path d="M70.0 30V260" opacity="0.25"/>
<text x="70" y="278" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<path d="M282.9 30V260" opacity="0.25"/>
<text x="282.9" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<path d="M495.9 30V260" opacity="0.25"/>
<text x="495.9" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<path d="M560.0 30V260" opacity="0.25"/>
<text x="560" y="278" text-anchor="start" fill="currentColor" stroke="none">20 kHz</text>
<polyline points="70.0,173.4 82.2,170.8 94.5,168.1 106.8,165.5 119.0,162.8 131.2,160.2 143.5,157.5 155.8,154.9 168.0,152.3 180.2,149.6 192.5,147.0 204.8,144.3 217.0,141.7 229.2,139.0 241.5,136.4 253.8,133.7 266.0,131.1 278.2,128.4 290.5,125.8 302.8,123.1 315.0,120.5 327.2,117.9 339.5,115.2 351.8,112.6 364.0,109.9 376.2,107.3 388.5,104.6 400.8,102.0 413.0,99.3 425.2,96.7 437.5,94.0 449.8,91.4 462.0,88.7 474.2,86.1 486.5,83.5 498.8,80.8 511.0,78.2 523.2,75.5 535.5,72.9 547.8,70.2 560.0,67.6" stroke="#dc2626" stroke-width="2"/>
<text x="70" y="302" text-anchor="start" fill="#dc2626" stroke="none">Wire 10 mm away</text>
<polyline points="70.0,191.0 82.2,188.3 94.5,185.7 106.8,183.1 119.0,180.4 131.2,177.8 143.5,175.1 155.8,172.5 168.0,169.8 180.2,167.2 192.5,164.5 204.8,161.9 217.0,159.2 229.2,156.6 241.5,153.9 253.8,151.3 266.0,148.7 278.2,146.0 290.5,143.4 302.8,140.7 315.0,138.1 327.2,135.4 339.5,132.8 351.8,130.1 364.0,127.5 376.2,124.8 388.5,122.2 400.8,119.5 413.0,116.9 425.2,114.3 437.5,111.6 449.8,109.0 462.0,106.3 474.2,103.7 486.5,101.0 498.8,98.4 511.0,95.7 523.2,93.1 535.5,90.4 547.8,87.8 560.0,85.1" stroke="#2563eb" stroke-width="2"/>
<text x="190" y="302" text-anchor="start" fill="#2563eb" stroke="none">30 mm away</text>
<polyline points="70.0,220.8 82.2,218.2 94.5,215.6 106.8,212.9 119.0,210.3 131.2,207.6 143.5,205.0 155.8,202.3 168.0,199.7 180.2,197.0 192.5,194.4 204.8,191.7 217.0,189.1 229.2,186.4 241.5,183.8 253.8,181.2 266.0,178.5 278.2,175.9 290.5,173.2 302.8,170.6 315.0,167.9 327.2,165.3 339.5,162.6 351.8,160.0 364.0,157.3 376.2,154.7 388.5,152.0 400.8,149.4 413.0,146.8 425.2,144.1 437.5,141.5 449.8,138.8 462.0,136.2 474.2,133.5 486.5,130.9 498.8,128.2 511.0,125.6 523.2,122.9 535.5,120.3 547.8,117.6 560.0,115.0" stroke="#16a34a" stroke-width="2"/>
<text x="290" y="302" text-anchor="start" fill="#16a34a" stroke="none">30 mm away, narrow input loop</text>
</svg>
{{< /circuit >}}

At 10 kHz, a rail wire 10 mm away adds 0.07%. It rises in proportion to frequency, which is the sign to look for. Self describes this as "a widespread cause of unnecessary distortion". It leaves no trace on a schematic.

### Distance, Area, and Cancellation

- **Distance** — moving the wire from 10 to 30 mm cuts the error by more than half.
- **Area** — narrowing the loop from 10 to 2 mm cuts it by more than four times again. A signal wire should lie against its own ground all the way.
- **Cancellation** — the most powerful of the three, and free.

Each rail wire alone carries half waves. **Bundle both rails together, and the even harmonics cancel**, because the two halves add up to the whole, undistorted load current. Bundle the load's return with them, and the sum is zero. Twisting the three keeps them close.

That is why the wiring in a well-made amplifier looks the way it does, and why a tidy rearrangement can make it worse.

### The Transformer

A mains transformer leaks some field too, mostly at 60 Hz and its odd multiples. It needs distance and orientation. A toroid leaks less and can be turned on its bolt to find the quietest position.

Thin copper or aluminum shields do little against a magnetic field at 60 Hz. Steel helps, and distance helps more. A shield of any metal does stop *electric* pickup, which matters for high-impedance wiring such as a volume control's.

> **Hazard:** A toroid's mounting bolt must not touch metal at both ends. A chassis or lid that joins the two ends forms a shorted turn, and the transformer overheats within minutes.

## Between Boxes

A [ground loop]({{< relref "noise-and-dynamic-range" >}}) forms when two units are joined twice: by a signal cable's shield, and by their mains earths or another cable. A small mains-frequency voltage between the two drives current around the loop. Part of that voltage falls along the shield, in series with the signal.

Suppose the two chassis differ by 10 mV, the shield is 0.1 Ω, and the rest of the loop is another 0.1 Ω:

| Connection | Hum added | Below 1 V | Below 150 mV |
|------------|-----------|-----------|--------------|
| Ordinary cable | 5 mV | −46 dB | −30 dB |
| 10 Ω placed in the loop | 0.1 mV | −80 dB | −64 dB |
| Balanced input, 40 dB rejection | 0.05 mV | −86 dB | — |
| Balanced input, 60 dB rejection | 0.005 mV | −106 dB | — |

A **balanced** connection has two signal wires and a separate shield. The input takes the difference between the wires, and the hum is the same on both. Shield current no longer flows in the signal's path, provided the shield is joined to the *chassis* where it enters and not to the signal ground.

### Safe Cures

1. **Plug everything into one outlet strip**, within its rating. The mains earths are then short and close.
2. **Keep signal cables short and together**, away from mains leads.
3. **Break the loop in the signal path** with an audio isolation transformer, or with an isolator in an antenna or cable-television lead.
4. **Use balanced connections** where both ends have them.

> **Hazard:** The mains earth is never the part to remove. An adapter that lifts it may silence the hum, and leaves a chassis that can become live. [Electrical Safety]({{< relref "electrical-safety" >}}) explains why.

### The Chassis Connection

The metal chassis is a shield and, in a three-prong amplifier, the safety earth. **It must not carry signal current.** The signal ground joins it at one point, often near the input sockets, which are otherwise insulated from the metal.

Some designs put a resistor of about 10 Ω there to weaken ground loops. If a fault then puts mains voltage on the signal ground, the resistor burns open and leaves it live. A power diode bridge across the resistor, able to carry the fault current until the fuse opens, is part of the circuit and not an option. **The chassis itself is always bonded directly to earth.** This is a decision for the designer, not a modification to try on a finished amplifier.

## In the Three Amplifiers

A schematic shows which points are joined. It seldom shows by which wire, and in grounding the wire is everything. So the drawings give only hints.

**The Onkyo's** drawing is unusually careful (*published*, schematic):

- **Several separate ground lines** leave the reservoir capacitors, two of them named E1 and E2.
- **The 220 µF decouplers**, C901 and C902, are not drawn on the line that serves the input and the feedback resistor. They return by other lines. That is Self's cure.
- **A small transformer-like part**, L301, carries both the signal and the ground of the CD input, with 1 kΩ across each winding. It resembles a common-mode choke, which would oppose noise current arriving on the cable (*inferred*).
- **Two diodes back to back** join the transformer's center tap to ground. They block it until about 0.6 V builds up. One effect is to keep small charging currents out of the ground, so that they pass only from rail to rail. The manual gives no reason, so that purpose is *inferred*.

**The Marantz** is a receiver, with a tuner, preamplifier, and power amplifier behind one panel. Each power amplifier board has its own ground line in the redrawn schematic. How those lines run in the chassis has to be read from the amplifier itself.

**The Carver** has a second kind of separation. Part of its supply control sits directly on the mains, and an optocoupler carries the signal across.

> **Hazard:** The Carver's mains-side circuits have a "ground" that is live. No signal ground, chassis, or earthed probe may ever be joined to it.

## Finding the Fault

The order matters, because each step halves the search.

1. **Listen, or look at the spectrum.** A smooth 60 Hz hum suggests a loop or a magnetic field. A 120 Hz buzz with an edge to it suggests charging pulses or ripple.
2. **Switch off, unplug every input, and fit shorting plugs.** If the noise goes, it came from outside.
3. **Turn the volume.** Noise that follows the control enters before it. Noise that does not is in the power amplifier or the supply.
4. **Reconnect one cable at a time**, switching off each time.
5. **Move one bundle at a time** with an insulated stick. A change points to induction.
6. **Measure along the ground.**

> **Hazard:** Steps 5 and 6 are done with the cover off and the power on. Mains wiring and the full rail voltage are exposed. One hand, an insulated tool, and no jewelry. In the Carver, they should not be done at all without an isolated supply and experience with live equipment.

### Measuring Milliohms

An ohmmeter reads its own leads. Two better methods:

- **Under power:** put a battery-powered millivolt meter between the star point and each ground in turn, with a signal playing into a dummy load. The loudspeaker's return may show several millivolts or more at high power. The input's ground should show a tiny fraction of that. An earthed oscilloscope can add a ground loop of its own.
- **With power off and the reservoirs discharged:** pass 1 A from a current-limited bench supply through the ground path, and measure the voltage along it with separate leads. **Each millivolt is one milliohm.** A joint that stands out is dry or corroded.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Buzz at 120 Hz after new reservoirs were fitted | A ground moved to the wrong side of the reservoir link | Voltage from the star to the input ground, at idle |
| Hum that starts or stops when the chassis is tapped | A loose ground screw, or a dry joint | Millivolts across each ground joint at 1 A |
| Hum in one channel only | That board's ground wire, or a broken shield | Compare the same points in both channels |
| Distortion that rises with frequency and changes when wires move | Induction from a rail wire | Distortion while the bundle is moved |
| Distortion worse at low frequency | Decouplers returning through the input ground | Distortion at 20 Hz and 1 kHz; the path of each return |
| Sound from one channel in the other | A shared loudspeaker return | Output of the silent channel, one channel driven |
| Oscillation when a loudspeaker is connected | Load current in the input ground | Resistance from the loudspeaker terminal to the star |
| Hum only with a certain source | A ground loop between boxes | Hum with that source on battery power |

A symptom suggests where to measure. It is not a diagnosis.

### When Repairing or Recapping

1. **Photograph the wiring before touching it**, with every ground wire visible.
2. **Return each wire to the same point.** Two tags on one capacitor terminal are not the same as two terminals.
3. **Keep bundles as they were**, twists included.
4. **Clean and tighten ground screws.** Many older amplifiers ground a board through its mounting screws alone.
5. **Do not add ground wires on principle.** An extra wire can make a loop where there was none.
6. **Compare hum before and after**, with the inputs shorted.

*Continues in [PCB Design]({{< relref "pcb-design" >}}) and [Electromagnetic Compatibility]({{< relref "electromagnetic-compatibility" >}}).*

## Sources

- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 5.5 and 5.6, on decoupling and induction
- Texas Instruments, [LM3886 datasheet](https://www.ti.com/lit/ds/symlink/lm3886.pdf), "Layout, Ground Loops and Stability"
- Rane, [*Sound System Interconnection*](https://www.ranecommercial.com/legacy/pdf/ranenotes/Sound_System_Interconnection.pdf), RaneNote 110, on ground loops, balanced lines, and shields
- *Onkyo Service Manual, Model A-8170*, schematic; *Carver M-500t Service Manual*, schematic
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- `ee-notebook`, *Noise, Interference & Grounding*
