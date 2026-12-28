# Experiments on simulation itself

Used by *Modeling and Simulation*. The subject is the Class AB reference design in `../class-ab/`, with the same simulator (ngspice 47) and the same onsemi models and corrections.

```
sh ../class-ab/get_models.sh
python3 run.py            # every experiment, about a minute
python3 run.py wiring     # one experiment
```

The part spreads in `spread` and the inductances in `wiring` are assumed values.
