---
title: "SPICE Models and Simulation Resources"
weight: 40
---

# SPICE Models and Simulation Resources

A flight simulator is only as good as its airplane. The controls may feel perfect, and still teach the wrong lesson.

In a circuit simulator, the airplanes are **device models**. [Modeling and Simulation]({{< relref "modeling-and-simulation" >}}) explains how to run a simulation. This page covers where models come from, what is inside them, and how to test one in ten minutes.

## Simulators

| Program | Notes |
|---------|-------|
| [ngspice](https://ngspice.sourceforge.io/) | Open source, and driven by text files. **Used for this book**, version 47 |
| [KiCad](https://www.kicad.org/discover/spice/) | Draws the schematic, and runs ngspice inside |
| LTspice | Free from Analog Devices, and widely used by audio builders. Many shared circuits are in its format |
| [PSpice for TI](https://www.ti.com/tool/PSPICE-FOR-TI) | Free of charge from Texas Instruments, with its own parts included |

They share a common ancestor, so simple models work in all of them. Complex ones often do not. ngspice has compatibility modes for LTspice and PSpice models, described in its manual.

**The choice matters less than the models.** The simulator that a friend can help with is a good one.

## Where Models Come From

| Source | Strength | Weakness |
|--------|----------|----------|
| The device maker | Correct part, and traceable | Quality varies, and audio behavior is rarely the aim |
| Audio authors who improve models, such as [Bob Cordell](https://www.cordellaudio.com/book/spice_models.shtml) | Made for audio, and adjusted to match datasheets better | Fewer parts |
| Libraries inside a simulator | Convenient | Often old, and seldom documented |
| Forums | Rare and discontinued parts | Unknown origin, and copies of copies |
| Fitted from a datasheet or measurements | Its limits are known | Takes an evening |

A model without a known source can still be used, if it passes the tests below. **The source is recorded either way.**

Most makers' models are copyrighted, and many forbid passing them on. This book's repository does not contain them. A script, `simulations/class-ab/get_models.sh`, downloads them from onsemi.

## Inside a Transistor Model

A bipolar model is one line with a few dozen numbers. These matter most for an amplifier:

| Parameter | Controls | Seen in |
|-----------|----------|---------|
| IS, NF | Base-emitter voltage at a given current | Bias |
| BF | Current gain in the middle | Loading of the stage before |
| IKF | Where the gain begins to fall at high current | Distortion into low impedances |
| ISE, NE | Fall of the gain at low current | Input stage |
| VAF | Early effect | Gain of the voltage stage |
| CJC, CJE | Capacitances | Stability, and distortion at 20 kHz |
| TF | Transit time, and so f<sub>T</sub> | Phase margin |
| EG, XTI, XTB | Change with temperature | **Bias and thermal runaway** |
| RB, RC, RE | Resistance inside the part | High-current voltage and noise |

A parameter that is missing takes a **default**, and the default is often perfect: endless Early voltage, no capacitance, no resistance. A model with five numbers is a very flattering one.

### MOSFETs

| Type | Good for | Limit |
|------|----------|-------|
| Level 1 | Rough work | No conduction below threshold, so it gives a false crossover region |
| VDMOS | Power MOSFETs, in LTspice and ngspice | Needs its subthreshold setting for Class AB work |
| Maker's subcircuit | Switching | Many nodes, slow, and often will not converge at first |

## Test a Model First

Two short files in `simulations/model-check/` do the most useful checks. Each holds a **made-up transistor**, so it runs as it stands. The `.model` line is replaced with the one under test.

### Test 1: Temperature

A steady 1 mA flows through a transistor with its base and collector joined, at four temperatures:

```
.model QT NPN(IS=1e-14 BF=200 VAF=100 IKF=0.1 ...)
I1 0 c dc 1m
Q1 c c 0 QT
.control
foreach t 25 50 75 100
  set temp=$t
  op
  print v(c)
end
```

| Temperature | 25 °C | 50 °C | 75 °C | 100 °C |
|---|---|---|---|---|
| Base-emitter voltage, *simulated* | 659 mV | 614 mV | 569 mV | 524 mV |

That is −1.8 mV/°C, which is healthy. About **−2** is expected. Among the models gathered for the Class AB design, the figure ran from 0.2 to 3.3.

### Test 2: Gain Against Current

| Collector current | 0.1 mA | 1 mA | 10 mA | 100 mA |
|---|---|---|---|---|
| Gain, *simulated* | 200 | 203 | 189 | 107 |

The gain falls near the value of IKF, here 0.1 A. The result is compared with the datasheet's **table**, and then with its graph. For a power transistor, the currents go up to the largest the design will use.

### The Rest

| Test | Compare with | Matters for |
|------|--------------|-------------|
| f<sub>T</sub> at the working current | Datasheet graph | Stability |
| Output capacitance against voltage | Datasheet graph | 20 kHz distortion |
| Gate charge, for a MOSFET | Datasheet curve | Switching loss |
| On-resistance, cold and hot | Datasheet table | Class D heat |
| Reverse recovery of a diode | Datasheet table | Class D edges. Many models are poor here |

## What Models Leave Out

| Missing | So the simulator will not show |
|---------|--------------------------------|
| Second breakdown and melting | Destruction |
| Heating of the part by its own power | Thermal runaway, unless it is added |
| Spread between parts | Offset, and bad luck |
| Coupling between leads | Hum, and distortion from wiring |
| Excess noise in resistors, and most op-amp noise detail | A realistic noise floor |

An op-amp model deserves extra suspicion. Many describe gain and bandwidth well, and show almost no distortion.

## Bringing a Model into a Project

1. Save the original file, untouched, with its address and the date.
2. Check the pin order. Bipolar parts use collector, base, emitter. A subcircuit may use *any* order.
3. Run the two tests.
4. Make changes in a copy, with a comment that says why.
5. Record the simulator's version beside the results.

| Symptom | Likely cause | What to check |
|---------|--------------|---------------|
| "Unknown parameter" or a syntax error | Written for another simulator | Compatibility mode |
| Absurd operating point | Pin order | The first lines of the subcircuit |
| No convergence | Steps or ideal switches in the model | A small resistance or capacitance added outside it |
| Distortion too good to be true | Defaults, with no VAF or capacitance | Number of parameters given |
| Bias does not move with heat | Missing or wrong EG and XTI | Test 1 |
| Two simulators disagree | Different defaults or tolerances | The operating points first |

## This Book's Simulations

| Folder | Contents |
|--------|----------|
| `simulations/class-ab/` | The 100 W amplifier, and the script that fetches its models |
| `simulations/class-a/` | The 20 W amplifier |
| `simulations/class-d/` | An audio model in Python, and a switching edge in SPICE |
| `simulations/methods/` | The experiments in *Modeling and Simulation* |
| `simulations/model-check/` | The two tests above |

*Continues in [Modeling and Simulation]({{< relref "modeling-and-simulation" >}}) and [Reading Semiconductor Datasheets]({{< relref "reading-semiconductor-datasheets" >}}).*

## Sources

- [ngspice](https://ngspice.sourceforge.io/), its [page on models](https://ngspice.sourceforge.io/modelparams.html), and its [manual](https://ngspice.sourceforge.io/docs.html)
- KiCad, [SPICE Simulation](https://www.kicad.org/discover/spice/)
- Texas Instruments, [PSpice for TI](https://www.ti.com/tool/PSPICE-FOR-TI)
- Bob Cordell, [SPICE models](https://www.cordellaudio.com/book/spice_models.shtml). The models have not been tested for this page
- Test results: ngspice 47, `simulations/model-check/`
