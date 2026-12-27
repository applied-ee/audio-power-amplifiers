---
title: "The Amplifier Workbench"
weight: 10
---

# The Amplifier Workbench

Amplifier work asks four things of a bench: limit the energy, supply a known signal, absorb the output, and measure what happened. A modest set of tools does all four well enough for a first repair. Better tools mostly add the ability to see smaller errors.

> **Hazard:** This page describes equipment, not a procedure. Read [Electrical Safety]({{< relref "electrical-safety" >}}) before opening an amplifier and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) before powering one.

> [!CAUTION]
> **Working on a Carver M-500t?** The usual setup on this page is not enough. Part of its supply is connected directly to the mains, and a lamp limiter does not give its usual clear answer. Go to [The Carver Needs a Different Bench](#the-carver-needs-a-different-bench) first.

Unless marked *published*, the values here are calculated or typical expectations. None are measurements.

## What to Get First

The list follows the order in which a repair needs things.

| Stage | Equipment | What it makes possible |
|-------|-----------|------------------------|
| Before opening a case | Meter with rated leads, insulated clip leads, discharge resistor, eye protection, GFCI or RCD outlet | Making it safe, cold checks |
| Before first power | Lamp limiter, switched outlet strip | A fault that lights a lamp instead of destroying parts |
| Before a signal | Signal source, two dummy loads, oscilloscope | Gain, clipping, oscillation, power, and heat |
| Useful later | Variac, bench supply, component tester, thermometer | Gentler starts and faster fault finding |
| For design work | Audio analyzer, or an audio interface with measuring software | Distortion and noise |

The first two rows cover a surprising share of repair. Many faults are found with the power off and a meter.

{{< graphviz >}}
digraph bench {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  outlet [label="GFCI / RCD\noutlet"];
  strip [label="Switched\nstrip"];
  lamp [label="Lamp\nlimiter"];
  amp [label="Amplifier\nunder test", fillcolor="#eff6ff"];
  gen [label="Signal\nsource"];
  load [label="Dummy\nload"];
  scope [label="Meter and\noscilloscope"];

  outlet -> strip -> lamp -> amp -> load;
  gen -> amp;
  load -> scope [style=dashed];
}
{{< /graphviz >}}

This is the arrangement for a conventional amplifier. The lamp is removed once the amplifier has passed its idle checks.

## Limiting the Energy

### Lamp Limiter

An incandescent lamp in series with the hot conductor is the most useful protection for the least money. Several wattages are helpful: a small one gives a gentle first test, and 100 W suits amplifiers of around 80–100 W per channel.

- **It reveals** — whether the amplifier draws a sensible current at idle.
- **It cannot reveal** — whether the amplifier works at full voltage, or into a load.

It must be built in an enclosure with proper mains wiring. `ee-notebook`'s *Dim Bulb Tester* page covers construction.

### Variac

A variac raises the mains voltage gradually. An ammeter in line makes it far more useful, because rising current is the warning. On its own it does not limit current, and it provides **no isolation**.

### Isolation Transformer

This breaks the path from the mains to earth. A conventional amplifier's own transformer already isolates its audio circuits, so the isolation transformer is needed mainly for measuring on the primary side. It is not a general safety upgrade: a GFCI upstream of it no longer detects a shock to earth on the isolated side.

### Bench Supply

A dual supply with an adjustable current limit is the safest way to try a new amplifier board, since it can be set to a fraction of an amp. Most bench supplies do not reach ±45 V, but many designs will bias up at reduced rails. Two outputs are needed, and they must be able to connect in series.

## The Multimeter

The meter does most of the work. Four abilities matter here.

- **Millivolt resolution** — the Onkyo's idle setting is 7.5 mV (*published*). A meter that resolves 0.1 mV can set that to about 1%. One that resolves only 1 mV has steps of 13%.
- **A diode test** — for the junction checks that start every repair.
- **Enough DC range** — above the full rail-to-rail voltage, which is 104.6 V on the Onkyo.
- **AC accuracy at the test frequency** — many meters are specified only to a few hundred hertz or 1 kHz. A gain measured at 20 kHz may describe the meter. The manual states the limit, and an oscilloscope can provide a cross-check.

It should be rated at least CAT II, 300 V, with leads to match. A second inexpensive meter earns its place quickly, because rails and bias can then be watched together.

Low resistances need care. The leads alone may read 0.2 Ω, which is a large error on a 0.47 Ω emitter resistor. Touch the probes together first and subtract that reading.

## The Oscilloscope

A meter gives one number. An oscilloscope shows the shape, and only the shape reveals clipping, oscillation, and crossover distortion.

Two channels and 50 MHz or more are comfortable. Audio stops at 20 kHz, but the oscillations worth catching are often in the megahertz range.

Use the ×10 probe setting for amplifier outputs. The running example swings 80 V peak to peak at full power, which is 8 V at the oscilloscope input after a ×10 probe. The ×1 setting has much lower bandwidth and can hide an oscillation entirely.

- **It reveals** — clipping, ripple, oscillation, and gross distortion.
- **It cannot reveal** — low distortion. An ideal 8-bit converter has a range of about 50 dB. The Onkyo's *published* 0.008% distortion is about 82 dB below the signal, far too small to see.

> **Hazard:** The probe's ground clip is a wire to earth. Confirm the point is at ground before attaching it, and never disconnect the oscilloscope's earth. In a bridged amplifier, neither speaker terminal is ground.

## The Signal Source

The source must supply a clean sine wave from 20 Hz to 20 kHz at an adjustable level. The three case studies need quite different levels for rated output (*published*):

| Amplifier | Input for rated output |
|-----------|------------------------|
| Onkyo A-8170, CD Direct | 150 mV |
| Marantz 2275, MAIN IN | 1 V |
| Carver M-500t | 2.0 V |

A phone or computer with test-tone files is enough for early repair work. A function generator is more convenient, but its sine wave often has more distortion than a good amplifier, so it is unsuitable for distortion measurements.

One trap catches many beginners. Many generators assume a 50 Ω load when they display their level. An amplifier input is thousands of ohms, so the real voltage is **twice** what the display says unless the generator is set to high impedance. Measure the level at the amplifier's input, and begin with it turned right down.

## The Dummy Load

A dummy load stands in for the loudspeaker. It is silent, repeatable, and cheaper to destroy.

Two are needed, one for each channel. They should be 8 Ω and rated well above the test power. For the running example that means more than 100 W each. Larger ratings can be built from smaller parts: four 8 Ω, 100 W resistors in series-parallel still make 8 Ω, and share up to 400 W.

- **Metal-cased resistors need a heatsink** — their rating assumes one. Bare on the bench they may handle only a fraction of it.
- **Wiring counts** — use heavy leads and firm terminals. Measure the voltage at the amplifier's terminals to leave the leads out of the result.
- **It reveals** — power, clipping, output impedance, and heating under steady conditions.
- **It cannot reveal** — how the amplifier behaves with a real loudspeaker's changing impedance and phase angle.

> **Hazard:** A dummy load gets hot enough to burn skin and scorch a bench. It needs clear space and airflow. A failed amplifier can also put a full rail across it: 45 V DC into 8 Ω is about 250 W.

## Measuring Distortion and Noise

A dedicated audio analyzer is the reference tool. A good audio interface with spectrum software is a practical alternative, and can reach far below what an oscilloscope can show. It has two requirements.

**It needs an attenuator.** An amplifier's output would destroy most line inputs. A divider with 19 kΩ above 1 kΩ reduces the running example's 28.28 V to about 1.4 V RMS. The interface's own input resistance loads the divider and changes the ratio, so calibrate it with a meter.

**It needs a loopback test.** Connect the interface's output to its own input and measure first. That result is the bench's own distortion and noise. An amplifier cannot be shown to be better than it.

> **Hazard:** An audio interface connects the amplifier's ground to the computer and usually to earth. Never connect a normal interface to a bridged amplifier's output. Start each session at the lowest level with the attenuator in place, and confirm there is no DC at the output.

*Continues in [Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}}) and [Performance Characterization]({{< relref "performance-characterization" >}}).*

## Smaller Tools That Matter

- **Insulated clip leads and test hooks** — they allow a connection to be made with the power off, which is the safest habit on the bench.
- **Discharge resistor** — 1 kΩ, 10 W, sleeved, with insulated clips. [Electrical Safety]({{< relref "electrical-safety" >}}) explains how to use it.
- **Component tester** — sorts transistors and measures capacitance and equivalent series resistance (ESR). It tests at low voltage, so it cannot prove that a power transistor survives its rails. Always discharge capacitors first.
- **Thermometer** — a thermocouple attached to the heatsink is dependable. Infrared types misread shiny metal; a patch of matte tape improves them.
- **Temperature-controlled soldering iron** — with enough power for ground planes and large terminals. Add desoldering braid or a pump, and ventilation.
- **Insulators and thermal compound** — needed every time a power transistor is moved.
- **Camera and notebook** — for the wiring before it is touched, and every reading afterward.

## The Carver Needs a Different Bench

> [!CAUTION]
> **Carver M-500t: do not start here.** The mains-side control circuit can kill, and the high rails are about 148 V apart. This amplifier is not a first, second, or practice repair. This section explains why the normal bench falls short. **It is not a power-up procedure.** That should come from someone experienced with this family of amplifiers.

A conventional amplifier has a clear boundary. The mains stops at the transformer, and everything after it is isolated. The Carver moves that boundary. A triac on the primary side controls how much of each mains cycle reaches the transformer, and an optocoupler carries the feedback across the barrier. Both sides are on one power supply board, so a probe can cross from isolated to lethal in a few millimeters.

### What Changes

The lamp and variac rows are inferred from how the schematic works. They have not been tested, and the manual does not discuss either tool.

| Usual tool | On a conventional amplifier | On the Carver |
|------------|-----------------------------|---------------|
| Lamp limiter | Bright means a fault, dim means probably healthy | The regulator responds to the low voltage and keeps asking for more, so the lamp's behavior is **not a verdict** |
| Variac | Rails rise in proportion to the dial | Rails depend on the regulator as well; there may be little output, then a rapid rise |
| Earthed oscilloscope | Safe on confirmed signal ground | **Never** on the primary side, where there is no safe place for the clip |
| GFCI or RCD | Helps with mains-to-earth shock | Still worth having, but blind once an isolation transformer is added |
| Ordinary AC meter | Reads the mains correctly | A chopped waveform needs a true-RMS meter |
| Discharge routine | One pair of main reservoirs | Three pairs, listed below |

A shorted triac is a special danger. The regulator can no longer hold the voltage back, and the rails may rise above their intended level. The high-rail capacitors are rated 80 V on rails set to 74 V (*published*), which leaves little margin. Checking the triac for a short with the power off is therefore an early step, before any power is applied.

### Three Pairs of Capacitors

The Onkyo has two main reservoir capacitors. The Carver's schematic shows six (*published* values, *calculated* energy):

| Capacitors | Value and rating | Rail | Energy, each |
|------------|------------------|------|--------------|
| C508, C509 | 6800 µF, 80 V | ±74 V | 18.6 J |
| C510, C511 | 6800 µF, 50 V | ±40 V | 5.4 J |
| C512, C513 | 2200 µF, 80 V | Separate ±74 V supply | 6.0 J |

That is about 60 J in total. **Discharging one pair does not discharge the others**, because diodes and switches separate the rails. Each of the six is measured, discharged, and measured again.

The schematic shows 22 kΩ bleeder resistors on the largest pair. By calculation they need nearly 11 minutes to bring 74 V below 1 V, and that assumes they are intact. Waiting is not a substitute for measuring.

### What It Needs in Addition

- **An isolation transformer** — for any powered measurement on the primary side. The *published* maximum consumption is 1100 W, so a small one suits idle work only. The triac also draws current in pulses, which is harder on a transformer than a smooth load.
- **A differential probe** — rated for mains voltage. It is used on the primary side even with isolation in place, so that an oscilloscope clip never brings earth back into the circuit.
- **A true-RMS meter and leads** — CAT II, 300 V or higher, with a DC range above 150 V.
- **Larger dummy loads** — 8 Ω and rated above 200 W for each channel. At rated power each output is 40 V RMS, or 113 V peak to peak, which is itself a hazardous voltage.
- **Both terminals treated as live** — in bridged mode, neither output terminal is ground.
- **Someone else in the room** — who knows how to cut the power.

### What Can Be Done Safely First

The Carver can still teach a great deal without being powered. The schematic can be studied, the rail switching can be simulated, and an isolated ±40 V and ±74 V model needs no mains connection at all. Those are the right first projects.

The manual's alignment table is brief: it sets the supply to 74 V, then the idle voltage to 6 mV ± 1 mV after more than 5 minutes of warm-up (*published*, page 3). It gives no fault-finding or first-power procedure. Owners' forums offer advice, often favoring a variac over a lamp and a triac check before power, but that advice is anecdotal and has not been verified for this book.

## Prove the Bench First

Before trusting a reading from an unknown amplifier, test the setup on something known.

1. **Meter** — read a fresh battery, and short the leads on the resistance range.
2. **Lamp limiter** — run a known good appliance with a simple load, such as an incandescent desk lamp. Both lamps should glow dimly.
3. **Probe** — connect it to the oscilloscope's calibration output, adjust its compensation, and confirm the ×10 setting on both the probe and the oscilloscope.
4. **Source** — measure its level and look at its waveform.
5. **Dummy load** — measure its resistance cold, and again when warm.
6. **Whole chain** — practice the full routine on an inexpensive working amplifier. Measure its offset, gain, and power, and write them down.

The last step does the most good. It teaches what healthy looks like, and every fault is found by comparison with that.

## Sources

- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, pages 2 and 4
- *Marantz Service Manual, Model 2275*, page 33
- *Carver M-500t Power Amplifier Service Manual*, pages 2, 3, and 14
- `ee-notebook`, *Dim Bulb Tester*, *Variac*, *Isolation Transformer*, and *Amplifier Dummy Load*
