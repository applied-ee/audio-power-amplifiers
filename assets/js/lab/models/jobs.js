// The repair jobs for the fault-finding lab. Data only: every reading comes from faults.js.
//
// part, how: the fault. symptom: what the owner or the first look reports.
// key: the reading that settles it: mode ("volts", power on, or "diode", power off), red lead, black lead.
// why: shown once the job is solved.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).jobs = make();
})(globalThis, function () {
  "use strict";
  var STUCK = "The loudspeaker relay never clicks. The lamp stays dim.", HOT = "The series lamp stays bright, and the 10 Ω rail resistors heat up at once.";
  function job(part, how, symptom, key, why) { return { part: part, how: how, symptom: symptom, key: key, why: why }; }
  var JOBS = [
    job("Q7", "open", STUCK, ["volts", "e7", "b7"], "The input stage and Q6 pull hard on Q7's base, which should turn it on. No junction can have tens of volts across it in that direction, so Q7's base-emitter junction is open."),
    job("Q10", "short", "It plays, but it sounds rough, and worst when quiet.", ["diode", "vas", "vlo"], "The bias spreader has no voltage across it, so the output stage has no idle current. Q10 is shorted from collector to emitter."),
    job("Q13", "short", HOT, ["volts", "eo1", "out"], "A diode test finds a short from the positive rail to the output, but Q13 and Q14 are in parallel, and it cannot say which is to blame. The emitter resistors can: all of the current flows in R23, and none in R24. The loop makes the lower transistors carry the same current, so the output stays at zero and gives no warning."),
    job("R24", "open", "It plays well. One output transistor stays cold.", ["volts", "eo2", "out"], "Q14's emitter has no path to the output. A healthy one has a few tens of millivolts across it. This one has hundreds, and carries nothing."),
    job("Q3", "open", STUCK, ["volts", "e3", "vn"], "The LED has its normal voltage, so Q3 is told to conduct, but no current flows in R5. Without its tail current, the input pair is off, and the feedback has nothing to work with."),
    job("R31", "open", STUCK, ["volts", "fb", "out"], "The output is at one rail and the feedback point has not followed it. The input stage is acting on a false report, because R31 is open."),
    job("R15", "open", "It plays, but it sounds rough, and worst when quiet.", ["volts", "vas", "bb"], "Q10's own base voltage is normal, but R14 has little voltage across it, so no current goes on through the trimmer. All of it enters Q10's base and turns it on harder, and the spreader collapses. This is the safe way for a trimmer to fail, and the reason that it sits in the lower arm."),
    job("D1", "short", "No sound at all. The relay clicks as usual.", ["volts", "led", "vn"], "The LED sets the voltage for both current sources. With it shorted, the tail and the voltage stage have no current, and the whole amplifier is asleep."),
    job("C10", "short", STUCK, ["diode", "g1", "0"], "At DC the feedback should reach the input stage whole. With C10 shorted, R32 divides it by 28, and the pair's small base currents are amplified by as much. That gives about 1 V of error, and not a stuck output."),
    job("R12", "open", STUCK, ["diode", "vpf", "e7"], "Q7 is healthy and is told to conduct, but its emitter has no path to the positive supply. With the power on, R12 shows only about 0.6 V, because Q8 is across it and conducts. With the power off, a 47 Ω resistor should read close to zero."),
    job("R18", "open", "It plays well, but the heatsink runs hotter than the other channel's.", ["diode", "ed1", "ed2"], "The drivers' own current should flow through R18. With it open, the drivers carry less and need less voltage. That leaves more for the output transistors, and their idle current almost doubles."),
    job("Q11", "open", "Gross distortion at any level. The relay clicks as usual.", ["volts", "bd1", "ed1"], "The base is far above the emitter, and nothing happens. Q11 is open, so the upper half of the output stage is never driven."),
    job("Q5", "short", STUCK, ["diode", "c1", "e5"], "One side of the current mirror is shorted, so it holds Q6 off whatever the input pair does."),
    job("Q9", "open", "Gross distortion at any level. The relay clicks as usual.", ["volts", "e9", "vn"], "The LED has its normal voltage, but no current flows in R13. Without Q9, nothing pulls the lower half of the output stage down."),
    job("R1", "open", STUCK, ["volts", "a", "b1"], "Q1's base has lost its path to ground. Both ends of R1 should be at almost the same voltage."),
    job("Q10", "open", HOT, ["volts", "bb", "vlo"], "Q10 is told to conduct by much more than one junction's voltage, and does not. Nothing holds the spreader's voltage down, so the output stage is fully on."),
    job("R5", "open", STUCK, ["diode", "e3", "vn"], "Q3 is healthy, but its emitter has no path to the negative rail. The LED and Q3's base are normal, and the tail current is zero."),
    job("Q4", "open", "It plays. There is a small thump when the relay closes.", ["volts", "e4", "c2"], "Q4 passes no current, although its junction has more voltage than a working one needs. The mirror has lost the side that sets it, and the input pair is out of balance."),
    job("D1", "open", HOT, ["volts", "led", "vn"], "The LED should hold this voltage at 1.7 V. Open, it lets both current sources run far too high. The heavy current and the wrong output voltage both follow from that."),
    job("Q6", "open", STUCK, ["volts", "b7", "c1"], "The input stage pulls Q6's base down, and its emitter does not follow. A follower that does not follow is open."),
  ];
  return { JOBS: JOBS };
});
