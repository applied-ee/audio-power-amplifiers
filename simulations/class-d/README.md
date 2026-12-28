# Class D reference design

One channel: 100 W into 8 Ω from 1 V, half bridge, self-oscillating, feedback before the filter. Used by *Designing a Class D Amplifier*. Not built, not measured.

- `audio.py` — follows every switching edge over whole audio cycles: frequency, distortion, pumping, ripple, filter, heat. Standard library only
- `edge.py` — one bridge in ngspice, nanosecond by nanosecond: dead time, shoot-through, ringing, switching loss
- `loss.json` — switching loss against current, written by `edge.py loss` and read by `audio.py heat`

```
python3 edge.py            # needs ngspice; set NGSPICE if it is not on the PATH
python3 audio.py           # every test, about a minute
python3 audio.py dead      # one test
```

**Simulator:** ngspice 47. **MOSFET models:** original, fitted to typical datasheet figures. `edge.py fit` prints the comparison.

**Limits:** the audio model has no noise, no limits in the error amplifier, no ringing, and no core loss. The diode model ends its recovery abruptly, so peak voltages are a worst case. On-resistance is taken as 1.6 times its 25 °C value when hot (assumed). Lead inductances are the datasheet's 4.5 and 7.5 nH.
