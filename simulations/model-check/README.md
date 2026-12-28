# Model checks

Two quick tests for a bipolar transistor model, used in *SPICE Models and Simulation Resources*.

    ngspice -b vbe.cir     base-emitter voltage at 1 mA, 25 to 100 °C (expect about -2 mV/°C)
    ngspice -b gain.cir    current gain at 0.1, 1, 10, and 100 mA, 5 V, 25 °C

The transistor in both files is made up for the example and stands for no real part. Replace the `.model` line with the model under test. Run with ngspice 47.
