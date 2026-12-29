# AmpLab: Interactive Labs

Labs are **executable models**, not animations. What is drawn must come from a calculated quantity. `core.js` grew out of `vcs-anim.js` in the Atari VCS book.

| Layer | Where | Rule |
|---|---|---|
| Reference model | `tools/`, `simulations/` (Python, SPICE) | The authority. Chapters quote it |
| Model | `models/*.js` | The same calculation in JavaScript. No page code, so Node can test it |
| Test vectors | `tests/labs/` | Written by the Python model, checked against the JavaScript |
| Lab | `labs/*.js` | Controls, readouts, and drawing for one subject. No physics |
| Framework | `core.js` | Clock, controls, presets, links, units, themes, plots. Knows nothing about amplifiers |

What came from `vcs-anim.js`: the registry, the clock with scrubbing, theme colors read from the page, reduced motion, and no dependencies. What is new: a separate compute step that runs only when a control changes, readouts, presets, links that set up an experiment, waveform panels, pausing when off screen, and a description for screen readers.

## Adding a lab

1. **Start from a Python model.** If none fits, write and check that first.
2. **Port it** to `models/`, listing its assumptions at the top. An output stage provides `create({ vbias, re, load, rail })`, returning `{ iq, solve(vin) -> { out, iN, iP } }`. Any stage with that interface works with `signal.js`, so a better transistor model can replace `follower.js` without touching the lab.
3. **Add vectors** to `tests/labs/make_vectors.py`, and a test. Include checks that need no reference, such as current balance.
4. **Write the lab** with `AmpLab.register(...)`. The fields are listed at the top of `core.js`.
5. **Place it** with the `lab` shortcode. Its body must say what the model includes, what it leaves out, its range, and anything not drawn to scale.
6. **Check the step size.** A model that switches can chatter at its own time step and still look plausible. Results must not change when the step does; see `guard.test.js`.
7. **Suggest experiments** in the text, with links such as `#lab=push-pull&preset=none&level=-1`. A link starts from the defaults, then applies its settings. `phase=0.25` also pauses there.

## Labs that run live

Most labs calculate a whole result when a control changes. `labs/runaway.js` instead moves a model forward in time, so a fault can be added or repaired midway. Set `transport: false`, call `api.live(true)`, and step the model in `extra.advance(seconds)`. Step with a fixed interval, the same as in the Python model, so that the result does not depend on the speed of the display.

## Circuits that can be solved exactly

A linear circuit needs no time step. `models/loop.js` writes the closed loop as one ratio of polynomials, finds its roots, and adds up the terms. The roots also decide whether the loop oscillates. Do not use the phase margin for that: a few settings break its rule, and the tests list them.

A sequence that always ends can be worked out whole in `compute()`, even at 450,000 steps. `labs/power-on.js` does this, so its nine seconds can be scrubbed and its numbers are complete at once. Run live, as `labs/runaway.js` does, only when the reader has to change things along the way.

When two processes differ hugely in speed, draw the slow one whole and magnify a few places in it. `labs/class-d.js` divides the cycle into 12 parts. In each, the magnifier holds one place and plays it in slow motion. It never pretends to play both at true relative speed.

Fault-finding uses `models/faults.js`, a small nonlinear DC solver, and `models/jobs.js`, the list of faults. To add a job, add it to the list and run `tests/labs/make_fault_reference.py`, which needs ngspice. The tests fail if the new fault cannot be told from every other with the meter, or if its reported symptom does not fit the voltages.

## Sound

`models/shaper.js` runs sound through any stage without memory. The `lab` shortcode's `worklet="shaper"` joins it to `worklets/shaper.js`, so the page and the audio thread run the same code. `sound.js` holds the player, the built-in sounds, and the drawings that sound labs share; the shortcode adds it whenever `worklet` is set. A lab with sound must start only on a click, start quietly, limit its peak, and match loudness before any comparison.

The build machine has no sound session, so a real `AudioContext` freezes there. Test the worklet with an `OfflineAudioContext`, and listen on another computer.

## Testing

```sh
python3 tests/labs/make_vectors.py --check     # vectors still match the Python models
node --test tests/labs/*.test.js               # JavaScript matches the vectors
```

Both run before every deployment, and a failure stops it. If a Python model changes on purpose, run `make_vectors.py` and review the difference. Agreement proves that two programs calculate the same thing. It does not prove that either describes a real amplifier.
