---
title: "Reverse Engineering Commercial Amplifiers"
weight: 80
---

# Reverse Engineering Commercial Amplifiers

An old kitchen says a lot about the cook. A large oven, a tiny sink, and one very worn chopping board tell a story, even when nobody is left to tell it.

A schematic is like that. It shows what was built, and almost never why. The reasons have to be worked out from the parts, and then tested. This chapter shows how, using the three amplifiers that run through this book.

> **This is a paper exercise.** Part values and ratings are *published*, in the service manuals. Results marked *calculated* follow from them. Reasons marked *inferred* are this book's own, and no maker has confirmed them. Nothing here has been measured.

> **Hazard:** Reading a schematic is safe. Checking it on the amplifier is not. All three have rails that can kill or burn, and part of the Carver's circuit is connected directly to the mains. Read [Electrical Safety]({{< relref "electrical-safety" >}}) before opening any of them.

## Read Six Things First

A full schematic is too much to take in at once. A few values describe most of the amplifier:

| Read | It gives |
|------|----------|
| Main rail voltage | The most power possible, and the worst heat |
| The two feedback resistors | The gain |
| Output devices: how many, and what type | The current it was meant to supply |
| Emitter resistors and the idle test voltage | The [class]({{< relref "class-ab" >}}), and the heat at idle |
| Reservoir capacitors | Ripple, and how long a burst can last |
| Anything unusual | **What the designer was really trying to do** |

The last row matters most. Ordinary parts solve ordinary problems. A part that no other amplifier has is a clue to the real goal.

## Predict, Then Look at the Rating

The useful habit is to calculate first, and look at the specification page second. If they agree, the schematic has been understood. If not, something interesting has been found.

### Power

The most power a pair of rails could ever give to 8 Ω is V²/16. Every maker promises less:

{{< circuit caption="Calculated from the rails with no signal, with nothing lost anywhere. The solid bars are the published ratings." >}}
<svg viewBox="0 0 540 212" width="540" role="img" aria-label="Rated power is 54, 47 and 58 percent of the ideal power from the idle rails" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<rect x="130" y="40" width="145" height="30" stroke="#64748b" stroke-dasharray="4 3"/>
<rect x="130" y="40" width="79" height="30" fill="#2563eb" stroke="none"/>
<text x="122" y="59" text-anchor="end" fill="currentColor" stroke="none">Marantz 2275</text>
<text x="203" y="59" text-anchor="end" fill="#ffffff" stroke="none">75 W rated</text>
<text x="281" y="59" fill="currentColor" stroke="none">138 W</text>
<rect x="130" y="96" width="180" height="30" stroke="#64748b" stroke-dasharray="4 3"/>
<rect x="130" y="96" width="84" height="30" fill="#2563eb" stroke="none"/>
<text x="122" y="115" text-anchor="end" fill="currentColor" stroke="none">Onkyo A-8170</text>
<text x="208" y="115" text-anchor="end" fill="#ffffff" stroke="none">80 W rated</text>
<text x="316" y="115" fill="currentColor" stroke="none">171 W</text>
<rect x="130" y="152" width="359" height="30" stroke="#64748b" stroke-dasharray="4 3"/>
<rect x="130" y="152" width="210" height="30" fill="#2563eb" stroke="none"/>
<text x="122" y="171" text-anchor="end" fill="currentColor" stroke="none">Carver M-500t</text>
<text x="334" y="171" text-anchor="end" fill="#ffffff" stroke="none">200 W rated</text>
<text x="495" y="171" fill="currentColor" stroke="none">342 W</text>
<text x="130" y="22" fill="currentColor" stroke="none" font-weight="bold">Rated power against the most the rails could give</text>
</svg>
{{< /circuit >}}

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Rail used, no signal | 47 V | 52.3 V (average) | 74 V |
| Voltage needed at the rated peak | 34.6 V | 35.8 V | 56.6 V |
| Left over | 12 V | 17 V | 17 V |
| Rating, as a share of the limit | 54% | 47% | 58% |

All three keep about a quarter to a third of the rail in reserve. The reserve pays for losses in the output stage, ripple, rails that sag with both channels working, and low mains voltage. [Power Supplies]({{< relref "power-supplies" >}}) adds these up.

This gives a rule of thumb for an unknown amplifier: **the honest rating is about half of V²/16.** It rests on only three examples, so it is a guide and not a law. A claim close to the full figure deserves suspicion.

### Gain

| | Marantz | Onkyo | Carver, left channel |
|---|---|---|---|
| From the feedback resistors | 24.3 | **190** | 20.4 |
| From the ratings | 24.5 | **169** | 20 |

The Marantz and Carver agree within 2%. The Onkyo is out by 1 dB. Either a small loss comes before the power amplifier, or one of the published figures is rounded or conservative. The manual does not say.

**A mismatch like this is written down, not explained away.** It becomes a measurement to make later.

### Heat

An ideal Class B stage on these rails makes 56 W of heat in each Marantz channel at worst, and 69 W in each Onkyo channel. On its high rails alone, the Carver would make **139 W**. That is a great deal of heat for an amplifier that weighs only 10.5 kg. Something else must be going on, and it is.

## The Rule Behind the Ratings

Some design choices make no sense until the rules of the day are known.

In May 1974 the United States Federal Trade Commission issued its Amplifier Rule, because makers had been testing the same kind of amplifier in very different ways. It fixed how power had to be stated: with the load, the frequency range, and the distortion given, and with the associated channels fully driven. That is probably why the specification pages of all three amplifiers read so alike (*inferred*).

It also required a warm-up. For one hour, all channels ran at **one third of rated power** with a 1 kHz sine wave. The FTC lowered that to one eighth only in 2000, after the industry called it harsh and unrealistic.

One third of rated power is very close to the worst case for Class AB heat:

| At one third of rated power | Output | Heat, each channel | The worst possible |
|------|--------|------|------|
| Marantz | 25 W | 50 W | 56 W |
| Onkyo | 27 W | 59 W | 69 W |
| Carver, if it ran from its high rails | 67 W | 126 W | 139 W |
| **Carver, from its low rails** | 67 W | **37 W** | 41 W |

*Calculated*, ideal Class B.

So the rule tested heatsinks as much as it tested power. An amplifier sold there for home use, with a power claim, needed enough metal to survive an hour that few listeners would ever give it.

The last two rows are striking. The Carver's rail switch works at a little over 80 W, as [Class G and H]({{< relref "class-g-and-h" >}}) calculates. **The one-third test, at 67 W, falls just below it.** The amplifier could take the whole test on its low rails, with less heat than the Marantz. That may have been the plan, or only good fortune. The switching level is *calculated*, and no document found so far gives the reason.

## Three Designers, Three Goals

Now the unusual parts. Each amplifier spends money in a different place.

### Marantz 2275: Everything in One Box

Made from 1974 to 1977, according to one collectors' reference. It is a receiver, with a tuner, a preamplifier, and two power amplifiers in one cabinet.

| Evidence | What it suggests (*inferred*) |
|----------|-------------------|
| Same 75 W rating into 8 Ω and 4 Ω | Limits set by current and heat, not by voltage |
| [Compound output pairs]({{< relref "output-stage" >}}) | Only two junctions to bias, so a simple, stable adjustment |
| Three voltage-gain stages, and three compensation networks | More gain was wanted, and had to be paid for in stability |
| Offset set by a trimmer, with ±15 V from zeners | Before low-cost op-amps were trusted in this position |
| Sockets between preamp and power amp | Owners were expected to add equipment |

**The goal seems to have been a complete system that stays in adjustment.** Distortion was allowed to be modest: 0.25% is the rating.

### Onkyo A-8170: Better Numbers from the Same Power

Made from 1986 to 1988, according to the same reference. It gives 5 W more than the Marantz, which is 0.3 dB. The effort went elsewhere.

| Evidence | What it suggests (*inferred*) |
|----------|-------------------|
| 0.008% distortion, promised at 1 W as well as at 80 W | [Crossover distortion]({{< relref "understanding-distortion" >}}) was the enemy, and buyers were expected to know it |
| JFET pair, [cascodes, mirror, and current sources]({{< relref "current-sources-and-mirrors" >}}) | Each early stage kept as constant as possible |
| Three emitter followers in the output | The voltage stage hardly feels the loudspeaker |
| A servo in place of a trimmer | No adjustment, and no electrolytic capacitor in the feedback path |
| Gain of 190 | A CD player could drive the power amplifier through the volume control alone |

**The goal seems to have been the shortest and cleanest path from a CD player.** The price was complexity, and very little spare gain for correcting errors: a gain of 190 leaves 18 dB less feedback than a gain of 24 would, from the same circuit.

### Carver M-500t: Weight

The manual gives no year, and the dates offered by dealers disagree. It is a design of the 1980s.

| Evidence | What it suggests (*inferred*) |
|----------|-------------------|
| Two pairs of rails, ±40 V and ±74 V | Heat had to fall at ordinary levels |
| A triac before the transformer | The transformer had to shrink |
| An op-amp at the input | The front end was not where the money went |
| No output coil found | Fewer parts, with stability handled elsewhere |
| 0.05% distortion, not 0.008% | Good enough, and not the selling point |

**The goal seems to have been 400 W that one person could carry.** At 10.5 kg it delivers about 38 W for each kilogram. The Marantz is listed at 17.2 kg, or about 9 W for each, though it carries a tuner and a preamplifier too.

No goal here is better than another. Each design looks strange only when it is judged by somebody else's goal.

## A Rating Can Reveal the Supply

The Onkyo's *published* dynamic power is 170 W into 4 Ω and 224 W into 2 Ω. Those two numbers say more than they appear to:

| Load | Power | Peak voltage | Peak current |
|------|-------|--------------|--------------|
| 4 Ω | 170 W | 36.9 V | 9.2 A |
| 2 Ω | 224 W | 29.9 V | 15.0 A |

The voltage falls by 7 V when the current rises by 5.8 A. That is what a voltage source would do with **1.2 Ω** in series. Extending the line back to no current gives 48 V, about 4 V below the rail.

So the output half of this amplifier can be drawn, for a short burst, as 48 V behind 1.2 Ω. The emitter resistors explain about 0.34 Ω of it. The rest is probably the output transistors, falling gain in the drivers, and the reservoirs emptying during the burst (*inferred*).

The same line predicts about **109 W** into 8 Ω for a burst, 1.3 dB above the continuous rating. That is a testable prediction, made from a brochure.

It assumes that a straight line fits, and that no protection circuit acted. Two points always fit a line, so only a measurement at 8 Ω would show whether it is right.

## Same Problem, Three Answers

| Problem | Marantz | Onkyo | Carver | More in |
|---------|---------|-------|--------|---------|
| DC at the output | Trimmer | Servo | Capacitor in the feedback, and trust in the op-amp | [Feedback Networks]({{< relref "feedback-networks" >}}) |
| Holding the bias steady | Transistor and diode | Transistor and diodes | Transistor and thermistor | [Bias Networks]({{< relref "bias-networks" >}}) |
| If the bias trimmer fails | Current falls | **Current rises** | Current falls | [Bias Networks]({{< relref "bias-networks" >}}) |
| Overload | Limiter removes drive, and a relay | Sensing and a relay; no limiter found | Limiter, and a relay if it continues | [Protection Circuits]({{< relref "protection-circuits" >}}) |
| Heat | Heatsinks on both sides | One large internal heatsink | Lower rails most of the time | [Thermal Engineering]({{< relref "thermal-engineering" >}}) |
| Ripple | Large capacitors | Large capacitors, plus filtered and regulated supplies for the early stages | Regulation before the transformer | [Power Supplies]({{< relref "power-supplies" >}}) |

### Is This Progress?

It is tempting to read the table from left to right as history. Some of it is. Op-amps, dual JFETs, and faster output transistors became cheaper between the 1970s and the 1980s, and the Onkyo uses all three.

But three amplifiers are not a history. A receiver, an integrated amplifier, and a power amplifier had different buyers and prices. The Marantz already had output-inclusive compensation, which is still discussed as an advanced method. **New parts change what is affordable. The problems stay the same.**

## When the Paper Is Wrong

Every source used for this book had at least one trap in it:

| Trap | Where it happened | What helped |
|------|-------------------|-------------|
| Missing pages | The copy of the Marantz manual ends before its schematics | A redrawn schematic, checked part by part against the manual's own parts list |
| A redraw is not the original | The Marantz redraw warns that boards may differ | Marked as a community source, wherever it is used |
| Marked voltages that cannot both be right | Two Marantz transistors in series, marked for 1.8 mA and about 6 mA | An open question, for a meter |
| A likely misprint | An Onkyo base marked 50.7 V where about 51.7 V makes sense | One junction cannot drop 1.6 V |
| A missing minus sign | The Onkyo's bias transistor, marked 1.08 | The rest of the circuit only works with −1.08 V |
| Two versions in one manual | The Carver's specification says 220 V, its schematic 120 V | Reading the label on the actual amplifier |
| A story repeated online | "Three supply levels" in the Carver | The schematic shows two for the output stage |

**The circuit has to obey Ohm's law, even when the paper does not.** A current worked out in two different ways is the best test of a drawing.

### Keeping the Evidence Apart

Four kinds of statement are easy to confuse. Here is one of each, all about the same Onkyo transistor pair:

| Kind | Example | How far to trust it |
|------|---------|------|
| *Published* | The two emitter resistors are 0.47 Ω, bridged by 0.75 Ω | Good, if the scan was read correctly |
| *Calculated* | The idle current is about 36 mA | As good as the values |
| *Inferred* | The bridging resistor is there to lose less voltage on peaks | A reasonable guess |
| *Measured* | None yet | |

The third kind is the most enjoyable to write and the most likely to be wrong. A good inference comes with a way to test it. This one could be tested in a simulator, with and without the resistor.

## Working Through an Unknown Amplifier

1. **Find the best document.** The service manual for the exact model and mains voltage, then its bulletins, then a redraw. The amplifier's own label settles the version.
2. **Mark the rails and ground.** Everything else hangs between them.
3. **Follow the signal once, quickly,** from input to loudspeaker. Name each stage by its job.
4. **Read the six values,** and predict the power, gain, and heat.
5. **Only then look at the ratings,** and list what does not agree.
6. **Circle the unusual parts,** and ask what each one would cost to leave out.
7. **Work out one current in each stage** from two different places.
8. **Write down the goal in one sentence.** If the unusual parts do not support it, the sentence is wrong.

For a repair, step 7 is the valuable one. It produces the list of voltages a healthy amplifier should have, which is what [troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) needs and many manuals leave out.

| What the drawing shows | Likely reading | What to check |
|------------------------|----------------|---------------|
| Two sizes of output rail, with diodes | [Rail switching]({{< relref "class-g-and-h" >}}) | Which rail feeds the output at idle |
| Driver collector joined to the output | A compound pair, so expect a low bias voltage | About 1.2 V between the driver bases |
| No capacitor in the lower feedback arm | A servo, or full gain at DC | Where the servo's correction enters |
| Optocoupler, triac, or thyristor near the transformer | Control circuits on the live side | **Where the mains-connected area ends** |
| Resistors of odd values around one transistor | Selected or adjusted at the factory | The parts list, and any bulletin |
| A drawing that seems to break a basic rule | A drawing error, or a misread line | The board itself, with the power off |

## Borrowing Without Copying

A schematic can teach without being reproduced. Component values, voltages, and methods are facts, and this book cites them. The drawings themselves belong to their makers, so none appear here.

Copying a circuit is also poor engineering. The Onkyo's 12 pF compensation capacitor suits a gain of 190, on its own board, with its own transistors. In an amplifier with a gain of 28, it could turn the output stage into an oscillator.

What transfers is the reasoning. The [Class AB design]({{< relref "designing-a-class-ab-amplifier" >}}) in this book uses a current mirror, an LED reference, and a bias transistor on the heatsink, as the Onkyo does. It does so because the same problems were present, and every value was worked out again.

*Continues in [The Engineering Trade-offs]({{< relref "the-engineering-trade-offs" >}}), which asks the same questions of the book's own designs.*

## Sources

- *Marantz Service Manual, Model 2275*, ratings, circuit description, and parts list; and Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, ratings, schematic, and parts list
- *Carver M-500t Power Amplifier Service Manual*, ratings, pages 3, 13, and 14, and bulletin M-500t-1
- Federal Trade Commission, Amplifier Rule, 16 CFR Part 432: [1998 notice](https://www.govinfo.gov/content/pkg/FR-1998-07-09/html/98-18203.htm), on its origin in 1974; [2000 amendment](https://www.govinfo.gov/content/pkg/FR-2000-12-22/html/00-32392.htm), on the one-third warm-up and its reduction; [2024 amendment](https://www.govinfo.gov/content/pkg/FR-2024-06-12/html/2024-12744.htm), on associated channels
- hifi-wiki.com, [Marantz 2275](https://hifi-wiki.com/index.php/Marantz_2275) and [Onkyo A-8170](https://hifi-wiki.com/index.php/Onkyo_A-8170), for years and the Marantz's weight; a collectors' reference, not a primary source
- Calculations: `tools/reverse/reverse_model.py`
