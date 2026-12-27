---
title: "Electrical Safety"
weight: 80
---
{{< katex >}}{{< /katex >}}

# Electrical Safety

A power amplifier can injure someone while it is working, while it is broken, and after it has been unplugged. This page covers those hazards and the habits that control them. It comes before any procedure in this book that involves removing a cover.

> **Limits of this page:** It is general information, not training, and it does not replace local electrical regulations or a manufacturer's service instructions. Where a step is unclear or the equipment does not match the description, the right move is to stop and get qualified help. A first repair is best done on an inexpensive amplifier, with someone experienced present.

## Four Hazards in One Box

| Hazard | Where it is | Does unplugging remove it? |
|--------|-------------|----------------------------|
| Mains voltage | Cord, fuse, switch, transformer primary, rear outlets | Yes, once the plug is out of the wall |
| Stored charge | Reservoir capacitors and everything wired to the rails | **No** |
| Supply rails and output | Output devices, their metal cases, driver boards, speaker terminals | Only after the capacitors are discharged |
| Heat | Heatsinks, power resistors, dummy loads, lamps | Only after they cool |

Switching off is weaker than unplugging. With the power switch off, the cord, the fuse, and one side of the switch can all still be live.

## What a Shock Does

Current through the body does the harm. The table is *published* by OSHA for a one-second, 60 Hz shock from hand to foot. The boundaries are approximate and vary from person to person.

| Current | Probable effect |
|---------|-----------------|
| 1 mA | Slight tingle |
| 5 mA | Disturbing; an involuntary jerk can cause its own injury |
| 6–16 mA | Painful, with loss of muscular control beginning; the "let-go" range |
| 17–99 mA | Unable to let go, breathing may stop, death is possible |
| 100–2000 mA | Ventricular fibrillation, death is likely |

Skin resistance varies too much to count on. Assuming 1500 Ω for illustration, 120 V drives 80 mA (*calculated*), well inside the range where letting go is impossible. Damp skin, a cut, or a firm grip can lower the resistance further.

### A Fuse Protects the Wiring, Not the Person

The Onkyo's 120 V model has a 6 A primary fuse (*published*, service manual page 4). That is 60 times the 100 mA at which fibrillation becomes likely. A lethal shock would not blow it.

A ground-fault device (GFCI in North America, RCD elsewhere) is far more useful. It trips when a few milliamps to a few tens of milliamps go missing between the two supply conductors, usually because the current is returning through earth. The bench outlet should have one. It still does not help when:

- **The body is connected between hot and neutral** — the current goes out and returns normally, so nothing appears to be missing.
- **The contact is on the secondary side** — the amplifier's transformer separates the rails from the mains, so a shock from the rails is invisible to it.
- **An isolation transformer sits between it and the amplifier** — for the same reason.

### The Rails Count Too

Test-equipment safety standards commonly treat anything above about 30 V RMS AC or 60 V DC as hazardous. Each rail alone may be below that, but the two together are not.

| | Rails | Rail to rail |
|---|-------|--------------|
| Running example | ±45 V | 90 V |
| Onkyo A-8170 (*published*) | +52.9 V, −51.7 V | 104.6 V |
| Carver M-500t, high rails (*published*) | About ±74 V | About 148 V |

The speaker terminals can cross the line as well. The Carver's rated 200 W into 8 Ω is 40 V RMS (*calculated*).

## Protective Earth

An amplifier with a three-prong plug has its metal chassis connected to protective earth. If a live wire comes loose and touches the chassis, a large current flows to earth and the fuse or breaker opens. Without that connection the chassis simply becomes live and waits.

- **Never defeat the earth to cure hum** — a "ground lift" adapter removes the protection and leaves the grounding error in place. The correct fixes are in [Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}}).
- **Two-prong equipment relies on insulation instead** — much vintage HiFi was built this way. Cracked cord insulation, a chafed primary wire, or a missing cover matters more, because there is no second line of defense.
- **Converting two prongs to three is a design change** — an added earth can create a loop, or a hazard if it is connected poorly. It is not a casual cord swap.

Parts connected across the mains, or from the mains to the chassis, must be safety-rated types (class X and class Y capacitors respectively). An ordinary capacitor of the same value can fail short and make the chassis live. Any part the manual marks as safety-critical is replaced with one that meets the original's specification.

## Fuses

- **Use the same type and rating** — voltage, current, and speed all matter. A larger fuse turns an electrical fault into a fire.
- **A blown fuse is a symptom** — sometimes it is only age. Usually something drew too much current, and a new fuse at full mains voltage repeats the damage. The next step is the cold checks in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).
- **Unplug before touching a fuse holder** — one end is live whenever the plug is in.

Before connecting any amplifier with a voltage selector, confirm the setting matches the local supply.

## Stored Energy

The energy in a capacitor is:

$$E = \frac{1}{2} C V^2$$

| Capacitor | Voltage | Energy (*calculated*) |
|-----------|---------|-----------------------|
| 10,000 µF, running example | 45 V | 10 J each |
| 12,000 µF, Onkyo | 52.9 V and 51.7 V | 17 J and 16 J |

A few tens of joules released through a short can pit a screwdriver, overheat a ring, or throw off bits of molten metal. The charge can also reach the output devices, turning a slip into a second repair.

How long the charge lasts is unpredictable. A working amplifier may drain its capacitors in seconds or minutes. A faulty one may not drain them at all: a blown rail fuse, a disconnected board, or a failed bleeder resistor leaves nothing to discharge through. **The broken amplifier is the one most likely to stay charged.**

### Making It Safe to Touch

This sequence applies every time the hands go in, including the tenth time that day.

> **Hazard:** Until step 6 is complete, treat every rail, output transistor case, and capacitor terminal as live. Use insulated clips and probes, keep fingers behind the guards, and do not reach across the chassis.

1. **Unplug it** — pull the plug from the wall and keep it in sight. The power switch is not enough.
2. **Prove the meter** — read a known DC source, such as a 9 V battery. Check that the leads are in the voltage jacks and not the current jacks, which are nearly a short circuit.
3. **Measure each reservoir capacitor** — directly across its terminals, on a DC range above the full rail-to-rail voltage. Also measure from one rail to the other.
4. **Discharge through a resistor** — connect it across one capacitor at a time using insulated clip leads, and leave it in place. Never use a screwdriver or a bare wire.
5. **Measure again** — continue until each capacitor reads below about 1 V. Then remove the resistor, wait a minute, and check once more, because large capacitors can recover some voltage on their own.
6. **Prove the meter again** — on the same known source. A meter that failed in between would have shown a convincing zero.

A 1 kΩ, 10 W resistor suits supplies like these. Its behavior is easy to calculate:

$$\tau = RC \qquad I = \frac{V}{R} \qquad P = \frac{V^2}{R}$$

For 12,000 µF at 52.9 V, the time constant is 12 seconds, the starting current is 53 mA, and the starting power is 2.8 W. The voltage falls below 1 V in about 48 seconds. The Carver's higher rails would start at about 5.5 W for each capacitor charged to 74 V.

The resistor should be sleeved and permanently fitted with insulated leads. A discharge tool that is ready to use gets used.

## Connecting an Oscilloscope

The ground clip of a mains-powered oscilloscope is connected to protective earth. It is a wire to earth, not a neutral measuring point. Attaching it to anything that is not at earth potential creates a short circuit through the probe.

- **Clip to signal ground only** — first confirm with a meter that there is no significant AC or DC voltage between that point and earth.
- **Never clip to a speaker terminal without checking** — in a bridged amplifier both terminals are driven.
- **Measure between two live points with two probes** — subtract one channel from the other, or use a differential probe rated for the voltage.
- **Never remove the oscilloscope's earth** — a "floating" oscilloscope has a metal case at whatever voltage the clip touches.

A handheld, battery-powered multimeter avoids most of these problems. It needs a voltage and category rating suited to the job: CAT II at 300 V or more is a sensible minimum for equipment that plugs into an outlet. The leads need the same rating as the meter.

### What an Isolation Transformer Does

An isolation transformer breaks the connection between the mains and earth, so one contact with a live primary conductor no longer completes a circuit through earth. It does not make the equipment safe to touch. Full mains voltage still exists between the two output conductors, and connecting an earthed oscilloscope brings the earth reference back.

A conventional amplifier already isolates its rails with its own power transformer, so an extra one adds little when only the secondary side is probed. It matters when circuits on the primary side must be measured.

A variac is **not** an isolation transformer. It adjusts the voltage, but its output stays connected to the mains.

> **Hazard:** The Carver M-500t has control circuitry connected directly to the mains. An earthed oscilloscope clip on that side can be lethal and destructive. It needs isolation equipment, suitable differential probes, and experience, and it is not a beginner's amplifier. See [The Carver Needs a Different Bench]({{< relref "the-amplifier-workbench#the-carver-needs-a-different-bench" >}}).

## Working Habits

Measure with the power off whenever a measurement allows it. When the power has to be on:

- **Connect first, then power** — attach the meter with insulated clips while the amplifier is unplugged and discharged. Then power up, read, and power down. This removes most of the reasons to reach inside.
- **Cover the mains parts** — insulate exposed fuse, switch, and transformer terminals before working elsewhere in the chassis.
- **Keep one hand out** — this lowers the chance of a path across the chest. It does not prevent a shock through one hand or between two points on the same hand.
- **Remove metal** — rings, watches, bracelets, and necklaces.
- **Keep the area dry, clear, and lit** — with a nonconductive surface and nothing loose above an open chassis.
- **Wear eye protection** — at first power, and whenever capacitors have been replaced. An electrolytic fitted backwards can burst.
- **Have a switch within reach, and out of the way of the fault** — a switched outlet strip that can be turned off without reaching over the amplifier.
- **Do not work alone, tired, or hurried** — another person should know where the switch is.

### If Something Goes Wrong

- **Shock** — switch off the power before touching the person. Call emergency services and start CPR if they are not breathing normally. Anyone who has had more than a trivial shock needs medical assessment, even if they feel well, because heart rhythm problems and internal burns may not be obvious.
- **Smoke or fire** — cut the power at the outlet or breaker if it can be done safely. Never use water on energized equipment. Use an extinguisher rated for electrical fires, or leave and call the fire service.

## Hazards That Are Easy to Forget

- **Burns** — heatsinks, emitter resistors, and dummy loads can stay hot long after power is removed. An 8 Ω load absorbing 100 W is a small heater.
- **Transistor cases** — the metal case of a power transistor is usually its collector, and so often at rail voltage. The heatsink may be live too if the insulators are missing or the design intends it.
- **Ceramic insulators** — some older power devices and insulators contain beryllium oxide, whose dust is toxic. Unidentified white ceramic parts should not be broken, filed, or sanded.
- **Weight** — a power transformer makes a chassis heavy on one side. It should be supported securely before the underside is opened.

## Before It Goes Back Into Use

A repair is finished when the amplifier is safe, not when it plays.

- Every cover, insulator, strain relief, and earth connection is back in place, and no tools, screws, or solder scraps are left inside.
- The fuses are the specified type and rating.
- The cord is sound and firmly held.
- On earthed equipment, the resistance from the plug's earth pin to bare chassis metal is a small fraction of an ohm.
- The insulation between the mains conductors and accessible metal has been tested as the manual specifies. The Onkyo's U.S. model calls for more than 10 MΩ at 500 V, measured from the plug to the rear GND terminal (*published*, page 4).

> **Hazard:** An insulation tester applies a high voltage. The test is done with the amplifier unplugged and nobody touching it. An ordinary ohmmeter is not a substitute, since it tests at only a few volts. Without the right tester, this step belongs to a service shop.

*Continues in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).*

## Sources

- OSHA Construction eTool, *Electrical Incidents: How Electrical Current Affects the Human Body*
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 4 and schematic
- *Carver M-500t Power Amplifier Service Manual*, schematic
- `ee-notebook`, *Isolation Transformer*, *Variac*, and *Safety & High Energy*
