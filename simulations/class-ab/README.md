# Class AB reference design

One channel: 100 W into 8 Ω, gain 28.3. Used by *Designing a Class AB Amplifier*. Not built, not measured.

- `amplifier.cir` — the complete circuit, and the authority for part values
- `run.py` — sets the bias and runs every test; also draws the plots
- `get_models.sh` — downloads the device models from onsemi. They are copyrighted, so they are not kept here

```
sh get_models.sh
python3 run.py            # everything, about a minute
python3 run.py short      # one test
```

`run.py limiter` compares four positions for the limiter's capacitor. `bias_table.py` repeats the bias table in *Class AB* with real device models. `vas_test.py` measures the voltage stage alone, with each cause of distortion removed in turn.

**Simulator:** ngspice 47. Set `NGSPICE` to its path if needed.

**Models:** onsemi, downloaded December 2026. Seven are corrected by `run.py`, because the base-emitter voltage of several does not change with temperature or current as silicon does. The changes are in `FIX` and `model()`. The PZTA42 and PZTA92 use the MMBTA42 and MMBTA92 models. The diodes and the LED are rough approximations written for this file.

**False states:** with loose tolerances, ngspice sometimes reports an operating point with the output stuck at a rail. It is not a latch: it vanishes in a time run, and with strict tolerances.

**Limits:** typical devices, perfect matching, ideal wiring, stiff rails.
