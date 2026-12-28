# Class A reference design

One channel: 10 W into 8 Ω, gain 9.0, 1 A standing current. Used by *Designing a Class A Amplifier*. Not built, not measured.

- `amplifier.cir` — the complete circuit, and the authority for part values
- `run.py` — every test and plot. It borrows the functions, models, and model corrections of `../class-ab/`

```
sh ../class-ab/get_models.sh
python3 run.py            # everything, about a minute
python3 run.py warmup     # one test
```

**Simulator:** ngspice 47. **Assumed:** heatsink 0.5 °C/W, transistor to heatsink 0.5 °C/W, air at 25 °C.
