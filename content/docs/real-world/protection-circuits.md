---
title: "Protection Circuits"
weight: 50
---
{{< katex >}}{{< /katex >}}

# Protection Circuits

A sprinkler system does not prevent fires. It keeps a fire in one room from taking the building. Protection circuits work the same way. They cannot stop a part from failing. They decide what fails next.

What usually comes next is the loudspeaker. A power transistor tends to fail [as a short circuit]({{< relref "semiconductor-devices" >}}), which joins a supply rail to the output. The loudspeaker then receives steady DC.

In the running example, that is 45 V across a coil of about 6 Ω: **340 W of pure heat**, with no cone movement to cool it. The energy adds up quickly:

| Time connected | Heat in the voice coil |
|----------------|------------------------|
| 30 ms | 10 J |
| 100 ms | 34 J |
| 1 s | 340 J |

Protection that works in a tenth of a second is useful. A fuse that takes several seconds is not.

*Calculated* values come from `tools/protection/`. *Published* values come from service manuals, datasheets, and W. Marshall Leach's notes on the Leach Amp. Nothing here has been measured.

## Four Guards

| Guard | Watches | Protects | Acts by |
|-------|---------|----------|---------|
| Current limiter | Output transistor current and voltage | The transistors | Holding back the drive |
| DC detector | Average output voltage | The loudspeaker | Opening a relay |
| Thermal switch | Heatsink temperature | Everything, slowly | Opening the relay, or shutting down |
| Fuse | Current over time | The building | Melting |

They work at different speeds. None replaces another.

**A fuse is not transistor protection.** Leach puts it plainly: "power transistors usually blow faster than fuses" (*published*).

## The Current Limiter

{{< circuit caption="One half of a limiter. The transistor senses the emitter resistor's voltage. When it turns on, it steals the drive. The mirror image guards the lower half." >}}
<svg viewBox="0 0 640 290" width="640" role="img" aria-label="Current limiter: driver line feeds the output transistor; its emitter resistor's voltage goes through a sensing resistor to a small transistor that diverts the drive to the output; a second resistor and diode from its base to ground raise the limit when the output is high" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 80H395M395 62V98M395 72L425 52V30M395 88L425 108V130"/><path d="M425 108l-11 -2l6 -8z" fill="currentColor"/>
<rect x="417" y="130" width="16" height="50"/><path d="M425 180V210H560M425 210H180"/>
<g stroke="#2563eb"><path d="M180 80V118L210 134M210 122V166M210 154L180 170V210"/><path d="M180 170l5 -9l6 7z" fill="#2563eb"/><path d="M210 144H290M350 144H400V120H425"/><rect x="290" y="136" width="60" height="16"/></g>
<g stroke="#16a34a"><path d="M250 144V152M250 196V240M242 240H258L250 254ZM242 254H258M250 254V270M238 270H262M243 275H257"/><rect x="242" y="152" width="16" height="44"/></g>
<g fill="currentColor" stroke="none"><circle cx="180" cy="80" r="3"/><circle cx="180" cy="210" r="3"/><circle cx="425" cy="210" r="3"/><circle cx="425" cy="120" r="3"/><circle cx="250" cy="144" r="3"/>
<text x="20" y="70">Drive from driver</text><text x="440" y="36">+45 V</text><text x="440" y="86">Output transistor</text><text x="442" y="159">0.22 Ω</text><text x="566" y="214">Output</text></g>
<g fill="#2563eb" stroke="none"><text x="320" y="130" text-anchor="middle">270 Ω</text><text x="60" y="148">Limiter transistor</text></g>
<g fill="#16a34a" stroke="none"><text x="268" y="182">6.8 kΩ and diode:</text><text x="268" y="246">raises the limit with</text><text x="268" y="261">output voltage</text></g>
</svg>
{{< /circuit >}}

A small transistor is connected across the emitter resistor. At about 0.65 V it turns on and diverts the drive current to the output. With 0.22 Ω, that happens at 3 A in each device, or 5.9 A for two pairs.

### Why a Simple Limit Is Not Enough

A transistor's danger depends on its current *and* the voltage across it. At full output, only a few volts remain across it, and a large current is safe. Into a short circuit, the whole 45 V is across it.

- **A fixed 5.9 A limit** is too strict at full output. The 5 A peaks into 8 Ω pass, but 4 Ω needs 10 A.
- **A higher fixed limit** would let a short circuit destroy the output stage.

The green parts solve this. As the output rises, they pull the sensing point down, and the limit rises: 5.9 A at 0 V, 13 A at 20 V, and 20 A at 40 V. This is a **V-I limiter**, because it responds to both.

{{< circuit caption="Calculated: the limiter above with two 2SC3857 pairs. Everything to the left of and below the green line passes. The safe area is for a 25 °C case, and shrinks as the transistor warms." >}}
<svg viewBox="0 0 610 345" width="610" role="img" aria-label="Output current against transistor voltage: safe area curves, a sloping limiter line, and the paths of three loads" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="55" y="18" text-anchor="start" fill="currentColor" stroke="none">Current, both devices together, A</text>
<path d="M55 300.0H575" opacity="0.2"/>
<text x="49" y="304" text-anchor="end" fill="currentColor" stroke="none">0</text>
<path d="M55 261.4H575" opacity="0.2"/>
<text x="49" y="265.4" text-anchor="end" fill="currentColor" stroke="none">2</text>
<path d="M55 222.9H575" opacity="0.2"/>
<text x="49" y="226.9" text-anchor="end" fill="currentColor" stroke="none">4</text>
<path d="M55 184.3H575" opacity="0.2"/>
<text x="49" y="188.3" text-anchor="end" fill="currentColor" stroke="none">6</text>
<path d="M55 145.7H575" opacity="0.2"/>
<text x="49" y="149.7" text-anchor="end" fill="currentColor" stroke="none">8</text>
<path d="M55 107.1H575" opacity="0.2"/>
<text x="49" y="111.1" text-anchor="end" fill="currentColor" stroke="none">10</text>
<path d="M55 68.6H575" opacity="0.2"/>
<text x="49" y="72.6" text-anchor="end" fill="currentColor" stroke="none">12</text>
<path d="M55 30.0H575" opacity="0.2"/>
<text x="49" y="34" text-anchor="end" fill="currentColor" stroke="none">14</text>
<path d="M55.0 30V300" opacity="0.2"/>
<text x="55" y="318" text-anchor="middle" fill="currentColor" stroke="none">0 V</text>
<path d="M141.7 30V300" opacity="0.2"/>
<text x="141.7" y="318" text-anchor="middle" fill="currentColor" stroke="none">15 V</text>
<path d="M228.3 30V300" opacity="0.2"/>
<text x="228.3" y="318" text-anchor="middle" fill="currentColor" stroke="none">30 V</text>
<path d="M315.0 30V300" opacity="0.2"/>
<text x="315" y="318" text-anchor="middle" fill="currentColor" stroke="none">45 V</text>
<path d="M401.7 30V300" opacity="0.2"/>
<text x="401.7" y="318" text-anchor="middle" fill="currentColor" stroke="none">60 V</text>
<path d="M488.3 30V300" opacity="0.2"/>
<text x="488.3" y="318" text-anchor="middle" fill="currentColor" stroke="none">75 V</text>
<path d="M575.0 30V300" opacity="0.2"/>
<text x="575" y="318" text-anchor="middle" fill="currentColor" stroke="none">90 V</text>
<text x="315" y="336" text-anchor="middle" fill="currentColor" stroke="none">Voltage across the output transistor</text>
<polyline points="355.4,31.7 358.3,38.3 361.2,44.6 364.1,50.8 367.0,56.7 369.9,62.5 372.8,68.0 375.7,73.4 378.6,78.6 381.4,83.6 384.3,88.5 387.2,93.3 390.1,97.9 393.0,102.3 395.9,106.6 398.8,110.8 401.7,114.9 404.6,119.5 407.4,124.0 410.3,128.3 413.2,132.5 416.1,136.5 419.0,140.4 421.9,144.2 424.8,147.9 427.7,151.5 430.6,155.0 433.4,158.3 436.3,161.5 439.2,164.7 442.1,167.8 445.0,170.7 447.9,173.6 450.8,176.4 453.7,179.1 456.6,181.7 459.4,184.3 462.3,186.8 465.2,189.2 468.1,191.6 471.0,193.9 473.9,196.1 476.8,198.3 479.7,200.4 482.6,202.5 485.4,204.5 488.3,206.4 491.2,208.3 494.1,210.2 497.0,212.0 499.9,213.7 502.8,215.4 505.7,217.1 508.6,218.7 511.4,220.3 514.3,221.8 517.2,223.3 520.1,224.8 523.0,226.2 525.9,227.6 528.8,228.9 531.7,230.2 534.6,231.5 537.4,232.8 540.3,234.0 543.2,235.2 546.1,236.4 549.0,237.5 551.9,238.6 554.8,239.7 557.7,240.8 560.6,241.8 563.4,242.8 566.3,243.8 569.2,244.8 572.1,245.7 575.0,246.6" stroke="#dc2626" stroke-width="2"/>
<polyline points="179.2,30.9 182.1,37.0 185.0,42.9 187.9,48.4 190.8,53.8 193.7,58.9 196.6,63.8 199.4,68.6 202.3,73.1 205.2,77.5 208.1,81.7 211.0,85.7 213.9,89.6 216.8,93.4 219.7,97.0 222.6,100.5 225.4,103.9 228.3,107.1 231.2,110.3 234.1,113.4 237.0,116.3 239.9,119.2 242.8,122.0 245.7,124.7 248.6,127.3 251.4,129.8 254.3,132.3 257.2,134.7 260.1,137.0 263.0,139.3 265.9,141.5 268.8,143.6 271.7,145.7 274.6,147.7 277.4,149.7 280.3,151.6 283.2,153.5 286.1,155.4 289.0,157.1 291.9,158.9 294.8,160.6 297.7,162.2 300.6,163.9 303.4,165.4 306.3,167.0 309.2,168.5 312.1,170.0 315.0,171.4 317.9,172.8 320.8,174.2 323.7,175.6 326.6,176.9 329.4,178.2 332.3,179.5 335.2,180.7 338.1,181.9 341.0,183.1 343.9,184.3 346.8,186.0 349.7,187.6 352.6,189.2 355.4,190.7 358.3,192.2 361.2,193.7 364.1,195.2 367.0,196.6 369.9,197.9 372.8,199.3 375.7,200.6 378.6,201.9 381.4,203.2 384.3,204.4 387.2,205.6 390.1,206.8 393.0,208.0 395.9,209.1 398.8,210.2 401.7,211.3 404.6,212.9 407.4,214.5 410.3,216.0 413.2,217.5 416.1,218.9 419.0,220.3 421.9,221.7 424.8,223.0 427.7,224.3 430.6,225.6 433.4,226.8 436.3,228.1 439.2,229.2 442.1,230.4 445.0,231.5 447.9,232.6 450.8,233.7 453.7,234.8 456.6,235.8 459.4,236.8 462.3,237.8 465.2,238.7 468.1,239.7 471.0,240.6 473.9,241.5 476.8,242.4 479.7,243.2 482.6,244.1 485.4,244.9 488.3,245.7 491.2,246.5 494.1,247.2 497.0,248.0 499.9,248.7 502.8,249.5 505.7,250.2 508.6,250.9 511.4,251.5 514.3,252.2 517.2,252.9 520.1,253.5 523.0,254.1 525.9,254.8 528.8,255.4 531.7,256.0 534.6,256.5 537.4,257.1 540.3,257.7 543.2,258.2 546.1,258.7 549.0,259.3 551.9,259.8 554.8,260.3 557.7,260.8 560.6,261.3 563.4,261.8 566.3,262.3 569.2,262.7 572.1,263.2 575.0,263.6" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4"/>
<polyline points="187.9,32.9 190.8,36.4 193.7,39.8 196.6,43.3 199.4,46.8 202.3,50.3 205.2,53.8 208.1,57.3 211.0,60.7 213.9,64.2 216.8,67.7 219.7,71.2 222.6,74.7 225.4,78.1 228.3,81.6 231.2,85.1 234.1,88.6 237.0,92.1 239.9,95.5 242.8,99.0 245.7,102.5 248.6,106.0 251.4,109.5 254.3,112.9 257.2,116.4 260.1,119.9 263.0,123.4 265.9,126.9 268.8,130.3 271.7,133.8 274.6,137.3 277.4,140.8 280.3,144.3 283.2,147.8 286.1,151.2 289.0,154.7 291.9,158.2 294.8,161.7 297.7,165.2 300.6,168.6 303.4,172.1 306.3,175.6 309.2,179.1 312.1,182.6 315.0,186.0 317.9,186.0 320.8,186.0 323.7,186.0 326.6,186.0 329.4,186.0 332.3,186.0 335.2,186.0 338.1,186.0 341.0,186.0 343.9,186.0 346.8,186.0 349.7,186.0 352.6,186.0 355.4,186.0 358.3,186.0 361.2,186.0 364.1,186.0 367.0,186.0 369.9,186.0 372.8,186.0 375.7,186.0 378.6,186.0 381.4,186.0 384.3,186.0 387.2,186.0 390.1,186.0 393.0,186.0 395.9,186.0 398.8,186.0 401.7,186.0 404.6,186.0 407.4,186.0 410.3,186.0 413.2,186.0 416.1,186.0 419.0,186.0 421.9,186.0 424.8,186.0 427.7,186.0 430.6,186.0 433.4,186.0 436.3,186.0 439.2,186.0 442.1,186.0 445.0,186.0 447.9,186.0 450.8,186.0 453.7,186.0 456.6,186.0 459.4,186.0 462.3,186.0 465.2,186.0 468.1,186.0 471.0,186.0 473.9,186.0 476.8,186.0 479.7,186.0 482.6,186.0 485.4,186.0 488.3,186.0 491.2,186.0 494.1,186.0 497.0,186.0 499.9,186.0 502.8,186.0 505.7,186.0 508.6,186.0 511.4,186.0 514.3,186.0 517.2,186.0 520.1,186.0 523.0,186.0 525.9,186.0 528.8,186.0 531.7,186.0 534.6,186.0 537.4,186.0 540.3,186.0 543.2,186.0 546.1,186.0 549.0,186.0 551.9,186.0 554.8,186.0 557.7,186.0 560.6,186.0 563.4,186.0 566.3,186.0 569.2,186.0 572.1,186.0 575.0,186.0" stroke="#16a34a" stroke-width="2"/>
<polyline points="315.0,300.0 313.0,299.2 311.0,298.3 309.0,297.5 306.9,296.6 304.9,295.8 302.9,295.0 300.9,294.1 298.9,293.3 296.9,292.4 294.9,291.6 292.8,290.8 290.8,289.9 288.8,289.1 286.8,288.2 284.8,287.4 282.8,286.6 280.8,285.7 278.8,284.9 276.9,284.1 274.9,283.3 272.9,282.4 270.9,281.6 268.9,280.8 266.9,280.0 265.0,279.1 263.0,278.3 261.0,277.5 259.1,276.7 257.1,275.9 255.2,275.0 253.2,274.2 251.3,273.4 249.4,272.6 247.4,271.8 245.5,271.0 243.6,270.2 241.7,269.4 239.8,268.6 237.9,267.8 236.0,267.0 234.1,266.2 232.2,265.4 230.3,264.7 228.4,263.9 226.6,263.1 224.7,262.3 222.8,261.5 221.0,260.8 219.2,260.0 217.3,259.2 215.5,258.5 213.7,257.7 211.9,257.0 210.1,256.2 208.3,255.5 206.5,254.7 204.7,254.0 203.0,253.3 201.2,252.5 199.4,251.8 197.7,251.1 196.0,250.3 194.2,249.6 192.5,248.9 190.8,248.2 189.1,247.5 187.4,246.8 185.8,246.1 184.1,245.4 182.4,244.7 180.8,244.0 179.2,243.3 177.5,242.6 175.9,242.0 174.3,241.3 172.7,240.6 171.1,240.0 169.6,239.3 168.0,238.7 166.4,238.0 164.9,237.4 163.4,236.7 161.9,236.1 160.4,235.5 158.9,234.9 157.4,234.2 155.9,233.6 154.5,233.0 153.0,232.4 151.6,231.8 150.2,231.2 148.8,230.6 147.4,230.1 146.0,229.5 144.6,228.9 143.3,228.3 141.9,227.8 140.6,227.2 139.3,226.7 138.0,226.1 136.7,225.6 135.4,225.1 134.1,224.5 132.9,224.0 131.6,223.5 130.4,223.0 129.2,222.5 128.0,222.0 126.8,221.5 125.7,221.0 124.5,220.5 123.4,220.1 122.3,219.6 121.2,219.1 120.1,218.7 119.0,218.2 117.9,217.8 116.9,217.3 115.9,216.9 114.9,216.5 113.9,216.1 112.9,215.7 111.9,215.3 110.9,214.9 110.0,214.5 109.1,214.1 108.2,213.7 107.3,213.3 106.4,213.0 105.5,212.6 104.7,212.3 103.9,211.9 103.1,211.6 102.3,211.2 101.5,210.9 100.7,210.6 100.0,210.3 99.2,210.0 98.5,209.7 97.8,209.4 97.1,209.1 96.5,208.8 95.8,208.6 95.2,208.3 94.6,208.0 94.0,207.8 93.4,207.5 92.8,207.3 92.3,207.1 91.8,206.9 91.3,206.6 90.8,206.4 90.3,206.2 89.8,206.0 89.4,205.9 88.9,205.7 88.5,205.5 88.1,205.3 87.8,205.2 87.4,205.0 87.1,204.9 86.7,204.8 86.4,204.6 86.1,204.5 85.9,204.4 85.6,204.3 85.4,204.2 85.2,204.1 85.0,204.0 84.8,203.9 84.6,203.9 84.5,203.8 84.3,203.8 84.2,203.7 84.1,203.7 84.0,203.6 84.0,203.6 83.9,203.6 83.9,203.6 83.9,203.6 83.9,203.6 83.9,203.6 84.0,203.6 84.0,203.6 84.1,203.7 84.2,203.7 84.3,203.8 84.5,203.8 84.6,203.9 84.8,203.9 85.0,204.0 85.2,204.1 85.4,204.2 85.6,204.3 85.9,204.4 86.1,204.5 86.4,204.6 86.7,204.8 87.1,204.9 87.4,205.0 87.8,205.2 88.1,205.3 88.5,205.5 88.9,205.7 89.4,205.9 89.8,206.0 90.3,206.2 90.8,206.4 91.3,206.6 91.8,206.9 92.3,207.1 92.8,207.3 93.4,207.5 94.0,207.8 94.6,208.0 95.2,208.3 95.8,208.6 96.5,208.8 97.1,209.1 97.8,209.4 98.5,209.7 99.2,210.0 100.0,210.3 100.7,210.6 101.5,210.9 102.3,211.2 103.1,211.6 103.9,211.9 104.7,212.3 105.5,212.6 106.4,213.0 107.3,213.3 108.2,213.7 109.1,214.1 110.0,214.5 110.9,214.9 111.9,215.3 112.9,215.7 113.9,216.1 114.9,216.5 115.9,216.9 116.9,217.3 117.9,217.8 119.0,218.2 120.1,218.7 121.2,219.1 122.3,219.6 123.4,220.1 124.5,220.5 125.7,221.0 126.8,221.5 128.0,222.0 129.2,222.5 130.4,223.0 131.6,223.5 132.9,224.0 134.1,224.5 135.4,225.1 136.7,225.6 138.0,226.1 139.3,226.7 140.6,227.2 141.9,227.8 143.3,228.3 144.6,228.9 146.0,229.5 147.4,230.1 148.8,230.6 150.2,231.2 151.6,231.8 153.0,232.4 154.5,233.0 155.9,233.6 157.4,234.2 158.9,234.9 160.4,235.5 161.9,236.1 163.4,236.7 164.9,237.4 166.4,238.0 168.0,238.7 169.6,239.3 171.1,240.0 172.7,240.6 174.3,241.3 175.9,242.0 177.5,242.6 179.2,243.3 180.8,244.0 182.4,244.7 184.1,245.4 185.8,246.1 187.4,246.8 189.1,247.5 190.8,248.2 192.5,248.9 194.2,249.6 196.0,250.3 197.7,251.1 199.4,251.8 201.2,252.5 203.0,253.3 204.7,254.0 206.5,254.7 208.3,255.5 210.1,256.2 211.9,257.0 213.7,257.7 215.5,258.5 217.3,259.2 219.2,260.0 221.0,260.8 222.8,261.5 224.7,262.3 226.6,263.1 228.4,263.9 230.3,264.7 232.2,265.4 234.1,266.2 236.0,267.0 237.9,267.8 239.8,268.6 241.7,269.4 243.6,270.2 245.5,271.0 247.4,271.8 249.4,272.6 251.3,273.4 253.2,274.2 255.2,275.0 257.1,275.9 259.1,276.7 261.0,277.5 263.0,278.3 265.0,279.1 266.9,280.0 268.9,280.8 270.9,281.6 272.9,282.4 274.9,283.3 276.9,284.1 278.8,284.9 280.8,285.7 282.8,286.6 284.8,287.4 286.8,288.2 288.8,289.1 290.8,289.9 292.8,290.8 294.9,291.6 296.9,292.4 298.9,293.3 300.9,294.1 302.9,295.0 304.9,295.8 306.9,296.6 309.0,297.5 311.0,298.3 313.0,299.2 315.0,300.0" stroke="currentColor" stroke-width="2"/>
<polyline points="114.9,300.0 113.9,299.2 112.9,298.3 111.9,297.5 110.9,296.6 110.0,295.8 109.1,295.0 108.2,294.1 107.3,293.3 106.4,292.4 105.5,291.6 104.7,290.8 103.9,289.9 103.1,289.1 102.3,288.2 101.5,287.4 100.7,286.6 100.0,285.7 99.2,284.9 98.5,284.1 97.8,283.3 97.1,282.4 96.5,281.6 95.8,280.8 95.2,280.0 94.6,279.1 94.0,278.3 93.4,277.5 92.8,276.7 92.3,275.9 91.8,275.0 91.3,274.2 90.8,273.4 90.3,272.6 89.8,271.8 89.4,271.0 88.9,270.2 88.5,269.4 88.1,268.6 87.8,267.8 87.4,267.0 87.1,266.2 86.7,265.4 86.4,264.7 86.1,263.9 85.9,263.1 85.6,262.3 85.4,261.5 85.2,260.8 85.0,260.0 84.8,259.2 84.6,258.5 84.5,257.7 84.3,257.0 84.2,256.2 84.1,255.5 84.0,254.7 84.0,254.0 83.9,253.3 83.9,252.5 83.9,251.8 83.9,251.1 83.9,250.3 84.0,249.6 84.0,248.9 84.1,248.2 84.2,247.5 84.3,246.8 84.5,246.1 84.6,245.4 84.8,244.7 85.0,244.0 85.2,243.3 85.4,242.6 85.6,242.0 85.9,241.3 86.1,240.6 86.4,240.0 86.7,239.3 87.1,238.7 87.4,238.0 87.8,237.4 88.1,236.7 88.5,236.1 88.9,235.5 89.4,234.9 89.8,234.2 90.3,233.6 90.8,233.0 91.3,232.4 91.8,231.8 92.3,231.2 92.8,230.6 93.4,230.1 94.0,229.5 94.6,228.9 95.2,228.3 95.8,227.8 96.5,227.2 97.1,226.7 97.8,226.1 98.5,225.6 99.2,225.1 100.0,224.5 100.7,224.0 101.5,223.5 102.3,223.0 103.1,222.5 103.9,222.0 104.7,221.5 105.5,221.0 106.4,220.5 107.3,220.1 108.2,219.6 109.1,219.1 110.0,218.7 110.9,218.2 111.9,217.8 112.9,217.3 113.9,216.9 114.9,216.5 115.9,216.1 116.9,215.7 117.9,215.3 119.0,214.9 120.1,214.5 121.2,214.1 122.3,213.7 123.4,213.3 124.5,213.0 125.7,212.6 126.8,212.3 128.0,211.9 129.2,211.6 130.4,211.2 131.6,210.9 132.9,210.6 134.1,210.3 135.4,210.0 136.7,209.7 138.0,209.4 139.3,209.1 140.6,208.8 141.9,208.6 143.3,208.3 144.6,208.0 146.0,207.8 147.4,207.5 148.8,207.3 150.2,207.1 151.6,206.9 153.0,206.6 154.5,206.4 155.9,206.2 157.4,206.0 158.9,205.9 160.4,205.7 161.9,205.5 163.4,205.3 164.9,205.2 166.4,205.0 168.0,204.9 169.6,204.8 171.1,204.6 172.7,204.5 174.3,204.4 175.9,204.3 177.5,204.2 179.2,204.1 180.8,204.0 182.4,203.9 184.1,203.9 185.8,203.8 187.4,203.8 189.1,203.7 190.8,203.7 192.5,203.6 194.2,203.6 196.0,203.6 197.7,203.6 199.4,203.6 201.2,203.6 203.0,203.6 204.7,203.6 206.5,203.6 208.3,203.7 210.1,203.7 211.9,203.8 213.7,203.8 215.5,203.9 217.3,203.9 219.2,204.0 221.0,204.1 222.8,204.2 224.7,204.3 226.6,204.4 228.4,204.5 230.3,204.6 232.2,204.8 234.1,204.9 236.0,205.0 237.9,205.2 239.8,205.3 241.7,205.5 243.6,205.7 245.5,205.9 247.4,206.0 249.4,206.2 251.3,206.4 253.2,206.6 255.2,206.9 257.1,207.1 259.1,207.3 261.0,207.5 263.0,207.8 265.0,208.0 266.9,208.3 268.9,208.6 270.9,208.8 272.9,209.1 274.9,209.4 276.9,209.7 278.8,210.0 280.8,210.3 282.8,210.6 284.8,210.9 286.8,211.2 288.8,211.6 290.8,211.9 292.8,212.3 294.9,212.6 296.9,213.0 298.9,213.3 300.9,213.7 302.9,214.1 304.9,214.5 306.9,214.9 309.0,215.3 311.0,215.7 313.0,216.1 315.0,216.5 317.0,216.9 319.0,217.3 321.0,217.8 323.1,218.2 325.1,218.7 327.1,219.1 329.1,219.6 331.1,220.1 333.1,220.5 335.1,221.0 337.2,221.5 339.2,222.0 341.2,222.5 343.2,223.0 345.2,223.5 347.2,224.0 349.2,224.5 351.2,225.1 353.1,225.6 355.1,226.1 357.1,226.7 359.1,227.2 361.1,227.8 363.1,228.3 365.0,228.9 367.0,229.5 369.0,230.1 370.9,230.6 372.9,231.2 374.8,231.8 376.8,232.4 378.7,233.0 380.6,233.6 382.6,234.2 384.5,234.9 386.4,235.5 388.3,236.1 390.2,236.7 392.1,237.4 394.0,238.0 395.9,238.7 397.8,239.3 399.7,240.0 401.6,240.6 403.4,241.3 405.3,242.0 407.2,242.6 409.0,243.3 410.8,244.0 412.7,244.7 414.5,245.4 416.3,246.1 418.1,246.8 419.9,247.5 421.7,248.2 423.5,248.9 425.3,249.6 427.0,250.3 428.8,251.1 430.6,251.8 432.3,252.5 434.0,253.3 435.8,254.0 437.5,254.7 439.2,255.5 440.9,256.2 442.6,257.0 444.2,257.7 445.9,258.5 447.6,259.2 449.2,260.0 450.8,260.8 452.5,261.5 454.1,262.3 455.7,263.1 457.3,263.9 458.9,264.7 460.4,265.4 462.0,266.2 463.6,267.0 465.1,267.8 466.6,268.6 468.1,269.4 469.6,270.2 471.1,271.0 472.6,271.8 474.1,272.6 475.5,273.4 477.0,274.2 478.4,275.0 479.8,275.9 481.2,276.7 482.6,277.5 484.0,278.3 485.4,279.1 486.7,280.0 488.1,280.8 489.4,281.6 490.7,282.4 492.0,283.3 493.3,284.1 494.6,284.9 495.9,285.7 497.1,286.6 498.4,287.4 499.6,288.2 500.8,289.1 502.0,289.9 503.2,290.8 504.3,291.6 505.5,292.4 506.6,293.3 507.7,294.1 508.8,295.0 509.9,295.8 511.0,296.6 512.1,297.5 513.1,298.3 514.1,299.2 515.1,300.0" stroke="#2563eb" stroke-width="2"/>
<polyline points="114.9,300.0 113.9,298.3 112.9,296.6 111.9,295.0 110.9,293.3 110.0,291.6 109.1,289.9 108.2,288.2 107.3,286.5 106.4,284.9 105.5,283.2 104.7,281.5 103.9,279.8 103.1,278.2 102.3,276.5 101.5,274.8 100.7,273.2 100.0,271.5 99.2,269.8 98.5,268.2 97.8,266.5 97.1,264.9 96.5,263.2 95.8,261.6 95.2,259.9 94.6,258.3 94.0,256.6 93.4,255.0 92.8,253.3 92.3,251.7 91.8,250.1 91.3,248.5 90.8,246.8 90.3,245.2 89.8,243.6 89.4,242.0 88.9,240.4 88.5,238.8 88.1,237.2 87.8,235.6 87.4,234.0 87.1,232.5 86.7,230.9 86.4,229.3 86.1,227.8 85.9,226.2 85.6,224.6 85.4,223.1 85.2,221.6 85.0,220.0 84.8,218.5 84.6,217.0 84.5,215.5 84.3,213.9 84.2,212.4 84.1,210.9 84.0,209.5 84.0,208.0 83.9,206.5 83.9,205.0 83.9,203.6 83.9,202.1 83.9,200.7 84.0,199.2 84.0,197.8 84.1,196.4 84.2,195.0 84.3,193.6 84.5,192.2 84.6,190.8 84.8,189.4 85.0,188.0 85.2,186.6 85.4,185.3 85.6,183.9 85.9,182.6 86.1,181.3 86.4,179.9 86.7,178.6 87.1,177.3 87.4,176.0 87.8,174.7 88.1,173.5 88.5,172.2 88.9,171.0 89.4,169.7 89.8,168.5 90.3,167.2 90.8,166.0 91.3,164.8 91.8,163.6 92.3,162.4 92.8,161.3 93.4,160.1 94.0,159.0 94.6,157.8 95.2,156.7 95.8,155.6 96.5,154.4 97.1,153.4 97.8,152.3 98.5,151.2 99.2,150.1 100.0,149.1 100.7,148.0 101.5,147.0 102.3,146.0 103.1,145.0 103.9,144.0 104.7,143.0 105.5,142.0 106.4,141.1 107.3,140.1 108.2,139.2 109.1,138.3 110.0,137.3 110.9,136.4 111.9,135.6 112.9,134.7 113.9,133.8 114.9,133.0 115.9,132.1 116.9,131.3 117.9,130.5 119.0,129.7 120.1,128.9 121.2,128.2 122.3,127.4 123.4,126.7 124.5,125.9 125.7,125.2 126.8,124.5 128.0,123.8 129.2,123.1 130.4,122.5 131.6,121.8 132.9,121.2 134.1,120.6 135.4,120.0 136.7,119.4 138.0,118.8 139.3,118.2 140.6,117.6 141.9,117.1 143.3,116.6 144.6,116.1 146.0,115.6 147.4,115.1 148.8,114.6 150.2,114.2 151.6,113.7 153.0,113.3 154.5,112.9 155.9,112.5 157.4,112.1 158.9,111.7 160.4,111.4 161.9,111.0 163.4,110.7 164.9,110.4 166.4,110.1 168.0,109.8 169.6,109.5 171.1,109.3 172.7,109.0 174.3,108.8 175.9,108.6 177.5,108.4 179.2,108.2 180.8,108.0 182.4,107.9 184.1,107.7 185.8,107.6 187.4,107.5 189.1,107.4 190.8,107.3 192.5,107.3 194.2,107.2 196.0,107.2 197.7,107.2 199.4,107.1 201.2,107.2 203.0,107.2 204.7,107.2 206.5,107.3 208.3,107.3 210.1,107.4 211.9,107.5 213.7,107.6 215.5,107.7 217.3,107.9 219.2,108.0 221.0,108.2 222.8,108.4 224.7,108.6 226.6,108.8 228.4,109.0 230.3,109.3 232.2,109.5 234.1,109.8 236.0,110.1 237.9,110.4 239.8,110.7 241.7,111.0 243.6,111.4 245.5,111.7 247.4,112.1 249.4,112.5 251.3,112.9 253.2,113.3 255.2,113.7 257.1,114.2 259.1,114.6 261.0,115.1 263.0,115.6 265.0,116.1 266.9,116.6 268.9,117.1 270.9,117.6 272.9,118.2 274.9,118.8 276.9,119.4 278.8,120.0 280.8,120.6 282.8,121.2 284.8,121.8 286.8,122.5 288.8,123.1 290.8,123.8 292.8,124.5 294.9,125.2 296.9,125.9 298.9,126.7 300.9,127.4 302.9,128.2 304.9,128.9 306.9,129.7 309.0,130.5 311.0,131.3 313.0,132.1 315.0,133.0 317.0,133.8 319.0,134.7 321.0,135.6 323.1,136.4 325.1,137.3 327.1,138.3 329.1,139.2 331.1,140.1 333.1,141.1 335.1,142.0 337.2,143.0 339.2,144.0 341.2,145.0 343.2,146.0 345.2,147.0 347.2,148.0 349.2,149.1 351.2,150.1 353.1,151.2 355.1,152.3 357.1,153.4 359.1,154.4 361.1,155.6 363.1,156.7 365.0,157.8 367.0,159.0 369.0,160.1 370.9,161.3 372.9,162.4 374.8,163.6 376.8,164.8 378.7,166.0 380.6,167.2 382.6,168.5 384.5,169.7 386.4,171.0 388.3,172.2 390.2,173.5 392.1,174.7 394.0,176.0 395.9,177.3 397.8,178.6 399.7,179.9 401.6,181.3 403.4,182.6 405.3,183.9 407.2,185.3 409.0,186.6 410.8,188.0 412.7,189.4 414.5,190.8 416.3,192.2 418.1,193.6 419.9,195.0 421.7,196.4 423.5,197.8 425.3,199.2 427.0,200.7 428.8,202.1 430.6,203.6 432.3,205.0 434.0,206.5 435.8,208.0 437.5,209.5 439.2,210.9 440.9,212.4 442.6,213.9 444.2,215.5 445.9,217.0 447.6,218.5 449.2,220.0 450.8,221.6 452.5,223.1 454.1,224.6 455.7,226.2 457.3,227.8 458.9,229.3 460.4,230.9 462.0,232.5 463.6,234.0 465.1,235.6 466.6,237.2 468.1,238.8 469.6,240.4 471.1,242.0 472.6,243.6 474.1,245.2 475.5,246.8 477.0,248.5 478.4,250.1 479.8,251.7 481.2,253.3 482.6,255.0 484.0,256.6 485.4,258.3 486.7,259.9 488.1,261.6 489.4,263.2 490.7,264.9 492.0,266.5 493.3,268.2 494.6,269.8 495.9,271.5 497.1,273.2 498.4,274.8 499.6,276.5 500.8,278.2 502.0,279.8 503.2,281.5 504.3,283.2 505.5,284.9 506.6,286.5 507.7,288.2 508.8,289.9 509.9,291.6 511.0,293.3 512.1,295.0 513.1,296.6 514.1,298.3 515.1,300.0" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 3"/>
<path d="M415 46H440" stroke="#dc2626" stroke-width="2"/>
<text x="447" y="50" text-anchor="start" fill="currentColor" stroke="none">Safe area, 100 ms</text>
<path d="M415 63H440" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4"/>
<text x="447" y="67" text-anchor="start" fill="currentColor" stroke="none">Safe area, steady</text>
<path d="M415 80H440" stroke="#16a34a" stroke-width="2"/>
<text x="447" y="84" text-anchor="start" fill="currentColor" stroke="none">Limiter</text>
<path d="M415 97H440" stroke="currentColor" stroke-width="2"/>
<text x="447" y="101" text-anchor="start" fill="currentColor" stroke="none">8 Ω resistor</text>
<path d="M415 114H440" stroke="#2563eb" stroke-width="2"/>
<text x="447" y="118" text-anchor="start" fill="currentColor" stroke="none">8 Ω, 60° reactive</text>
<path d="M415 131H440" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 3"/>
<text x="447" y="135" text-anchor="start" fill="currentColor" stroke="none">4 Ω, 60° reactive</text>
</svg>
{{< /circuit >}}

### The Awkward Truth

The figure shows the limiter failing at both of its jobs, at the edges:

- **It interrupts a load that is safe for a moment.** The 4 Ω reactive loop crosses the green line. Music with such a loudspeaker would be clipped harshly, with audible spikes.
- **It allows what is not safe for long.** The green line lies over the steady safe area from about 21 V to 41 V, and again above about 50 V.

A warm transistor makes the second failure worse. The safe area shrinks, while the limit stays the same unless the limiter's own transistor is heated too:

| Transistor case | Steady safe current at 45 V, both pairs | Limiter allows | Limiter is above the 100 ms safe area |
|------|------|------|------|
| 25 °C | 6.7 A | 5.9 A | Above about 70 V |
| 50 °C | 5.3 A | 5.9 A | Above about 65 V |
| 75 °C | 4.0 A | 5.9 A | Above about 60 V |

*Calculated*, by reducing the whole safe area in proportion to the heat allowed. **A short circuit that a cool amplifier could survive for a long time can destroy a warm one.** At every temperature here, 45 V is still inside the 100 ms area. So the limiter buys time, and something else must use it.

A loudspeaker is [reactive]({{< relref "understanding-the-load" >}}), so its current peaks while voltage remains across the transistor. A straight line cannot follow a curved boundary. Designers add a second slope, or a capacitor that ignores short peaks. **The best cure is more output pairs.** The safe area then grows until the limiter can stand well clear of any real load.

This is why limiters have a bad name among listeners. The fault is rarely the idea. It is an output stage too small for its loudspeaker, with the limiter covering for it.

**A limiter can also oscillate.** Into a short circuit, the output coil makes the load inductive, and the slope resistor can then raise the limit at the wrong moment. [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}) shows this happening. A small capacitor can cure it, but its position decides everything:

| 10 nF capacitor | With a 2 µH output coil | With no coil |
|-----------------|--------------------------|--------------|
| None, as drawn above | Oscillates, 20 A peaks | Oscillates, 9 A peaks |
| Base to output | **Worse: 35 A peaks** | **Worse: 34 A peaks** |
| Middle of the slope resistor to output | Steady at 5.8 A | Oscillates, 9 A peaks |
| **Collector to base** | **Steady at 5.8 A** | **Steady at 5.8 A** |

*Simulated*, for that 100 W amplifier driven hard into 0.1 Ω. In the last arrangement, the first peak reaches about 9 A before the limiter settles.

The obvious place, across the transistor's input, is the harmful one. It delays the limiter without calming it. A capacitor from collector to base slows the transistor smoothly, as [Miller compensation]({{< relref "frequency-compensation" >}}) does for a whole amplifier. Its price in the simulation is small: distortion at 100 W and 20 kHz rises from 0.0079% to 0.0088%.

**Heat lowers the limit.** The transistor's 0.65 V falls as it warms. In the same simulation, 5.8 A became 5.1 A at 60 °C and 4.4 A at 90 °C. This is the safe direction, but a limiter mounted beside a hot heatsink may clip music that it passed when cold.

### Try It: Load, Safe Area, and Limiter

The dot follows one cycle of a sine wave. To the right means more voltage across the transistors, and up means more current. Far up *and* far right is where they die.

{{< lab name="safe-area" models="load guard" caption="Calculated live. The amplifier is the running example, or the Marantz's limiter on its own 47 V rails." >}}
**Included:** an ideal Class B stage, a load with resistance and one reactance, and a limiter that acts on that load. When the drive is cut, a coil keeps its current flowing and pushes the output past the opposite rail, where a catch diode stops it. The limiter then holds itself on until the current has fallen to its new, lower limit.

**Safe areas** are for the 2SC3857, read by eye from its datasheet, times the number of pairs. A warmer case reduces the whole curve in proportion to the heat allowed.

**Left out:**

- **The limiter's delay.** This one is instant. A real one is slower, and can oscillate, as described above.
- **Sagging supplies**, which make the peak heat a little smaller.
- **Music.** This is one steady tone. Harmonics made by the limiter meet the loudspeaker's impedance at *their* frequencies, which is not modeled.
- **The Marantz's own transistors.** Their safe area is not known here, so none is drawn. Its limiter works for one pair, and ignores *Output pairs*.

**The loudspeaker** is the invented one from [Understanding the Load]({{< relref "understanding-the-load" >}}), not a real product.
{{< /lab >}}

1. **[An 8 Ω resistor](#lab=safe-area&preset=r8).** The path is a straight line, far inside both curves. Now move *Phase angle* slowly to 60°. The line opens into a loop. The current has not changed, but the hottest instant rises from 63 W to 199 W. To the transistors, this 8 Ω load is now as hard as a 2.5 Ω resistor.
2. **[Warm the transistors](#lab=safe-area&preset=x8).** Move *Transistor case* up from 25 °C. The load stays the same, and the safe area comes down to meet it. By 75 °C, the loop is outside the steady curve.
3. **[A real shape](#lab=safe-area&load=1&freq=1.3).** Sweep *Loudspeaker at* from bass to treble. The loop swings open and shut, while the label on the back would say "8 Ω" throughout.
4. **[A hard load, no limiter](#lab=safe-area&preset=coil).** At 4 Ω and 45°, the path stays 2.4 times inside the 100 ms curve.
5. **[The same load, with a simple limiter](#lab=safe-area&preset=coil&limiter=2).** It acts for only 3% of the time. The coil then throws the output to the opposite rail, and leaves the transistors with the whole supply across them *and* 5.9 A. The hottest instant rises from 318 W to 536 W, and the path is now **outside** the 100 ms curve. The spike in the output is also what a listener hears.
6. **[The Marantz's limiter](#lab=safe-area&preset=coil&limiter=3).** Its limit falls almost to zero as the voltage rises, so the transistors are nearly off while the output is thrown across. The hottest instant falls to about 124 W. That is the work of one resistor, R729, [described below](#marantz-built-from-transistors). The price is heard. In this ideal model, the output stays at the wrong rail until the coil's current has died away, for 15% of the time. This drives it harder than its rating. At its rated 34.6 V peak, the figure is 14%.
7. **[The best cure](#lab=safe-area&preset=coil&limiter=2&pairs=3).** With a third pair, the same limiter never acts, and the path is 3.6 times inside the 100 ms curve.

**The lesson:** a limiter is meant for short circuits. If it acts on a legitimate loudspeaker, it can add danger as well as noise. The output stage has to be large enough that it never does.

### After the Limit

A limiter holds the current. It does not remove the fault. Into a continued short circuit, the example's stage makes about 270 W of heat, five times its normal worst case. The heatsink gains 60 °C in some 45 seconds. Something slower has to finish the job.

**Two small parts belong with every limiter.** When it acts on an inductive load, the current must go somewhere, and drives the output past the rail. A diode from the output to each rail catches it. Leach warns that these diodes must face the right way: installed backwards, they short the supply.

## The DC Detector

Music swings equally above and below zero, so its average is zero. A fault does not. A resistor and a capacitor take the average, and a transistor on each side of zero watches it.

{{< circuit caption="A simplified DC detector. The relay is shown released, with its moving contact grounding the loudspeaker." >}}
<svg viewBox="0 0 660 250" width="660" role="img" aria-label="DC detector: both channel outputs feed resistors into one averaging capacitor, then a detector that drives a relay coil through a thermal switch; the relay contact connects the loudspeaker to the amplifier or to ground" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M80 50H470M80 50H110V110H140M80 170H110V130H140"/><rect x="140" y="102" width="50" height="16"/><rect x="140" y="122" width="50" height="16"/>
<path d="M190 110H215V130H190M215 120H290M240 120V145M226 145H254M226 153H254M240 153V175M228 175H252M233 180H247"/>
<rect x="290" y="95" width="100" height="50" stroke="#2563eb"/><path d="M390 120H440"/><rect x="440" y="106" width="60" height="28" stroke="#dc2626"/><path d="M500 120H530"/><path d="M530 120L560 116M560 120H600"/>
<path d="M527 50L476 67M473 68H440V76M428 76H452M433 81H447M527 50H570M570 40V60H582L598 74V26L582 40Z"/>
<path d="M500 106V60" stroke-dasharray="4 3"/>
<g fill="currentColor" stroke="none"><circle cx="110" cy="50" r="3"/><circle cx="215" cy="120" r="3"/><circle cx="240" cy="120" r="3"/><circle cx="473" cy="50" r="3"/><circle cx="527" cy="50" r="3"/><circle cx="473" cy="68" r="3"/><circle cx="530" cy="120" r="3"/><circle cx="560" cy="120" r="3"/>
<text x="20" y="54">Left out</text><text x="20" y="174">Right out</text><text x="262" y="163">Averages</text><text x="340" y="117" text-anchor="middle">Detector</text><text x="340" y="133" text-anchor="middle">and delay</text><text x="470" y="124" text-anchor="middle">Coil</text><text x="530" y="144">Thermal switch</text><text x="606" y="124">Supply</text><text x="422" y="82" text-anchor="end">Ground</text></g>
</svg>
{{< /circuit >}}

Choosing the averaging time is a compromise. With a threshold of 1 V:

| Time constant | Full-power bass trips it below | 45 V fault | 5 V fault |
|---------------|--------------------------------|------------|-----------|
| 0.1 s | 64 Hz | 2 ms | 22 ms |
| 0.3 s | 21 Hz | 7 ms | 67 ms |
| **1 s** | **6.4 Hz** | **22 ms** | **0.2 s** |
| 3 s | 2.1 Hz | 67 ms | 0.7 s |

About one second suits a home amplifier. Rod Elliott's published design uses 100 kΩ and 10 µF, which is also one second. It is meant to ignore 50 V RMS at 16 Hz, and to trip at 10 Hz. Most relays then release in under 10 ms (*published*).

**The diode across the relay's coil slows it.** Elliott *measured* one 24 V relay:

| Across the coil | Time to open | Voltage from the coil |
|-----------------|--------------|-----------------------|
| Nothing | 1.2 ms | Estimated above 500 V, enough to destroy the driver |
| Diode | 7.2 ms | 0.65 V |
| Diode and resistor | 3.5 ms | 30 V |

A diode in series with a resistor or a zener is the usual compromise.

Elliott estimates that 35 V for 50 ms, about 8 J, does a woofer no harm. A tweeter connected directly to an amplifier needs a faster detector.

**Both channels often share one detector.** It saves parts, and has a blind spot. If one channel fails to the positive rail and the other to the negative, the average is zero. That is very unlikely, but Elliott still advises against it: if the amplifier is switched on again with both faults present, there is no protection at all. The cure is a separate filter for each channel. The Onkyo and the Carver both join the channels through resistors, so both appear to have this blind spot (*inferred*).

### The Relay Is Not a Perfect Switch

Opening a steady DC current is far harder than opening AC, which passes through zero 120 times a second. DC draws an arc, and the arc keeps conducting. Many relays rated for 250 V AC are rated for only about 30 V DC. In that case an amplifier with 45 V rails is already beyond its relay.

Rod Elliott's published advice is to use a changeover relay, so that the loudspeaker is **grounded when the relay releases**. The figure above does this. If an arc forms, its current goes to ground and not through the voice coil. Elliott reports testing the ordinary wiring, and finding that the arc passes DC straight to the loudspeaker.

The path to ground also has less resistance than a loudspeaker, so the rail fuse opens sooner. The relay may still be destroyed. That is a fair trade, since it costs far less than a loudspeaker.

| Supply rails | Elliott's advice (*published*) |
|--------------|------------------|
| Up to about 30 V | One contact, within the usual DC rating |
| Up to about 60 V | Two contacts in series, in an industrial relay with a 0.8 mm gap. Tested by Elliott at 60 V and about 16 A |
| Above about 35 V, as an alternative | A MOSFET switch, which has no contacts to arc |

Miniature relays have a gap of 0.4 mm or less, and are not suitable. **By this advice, the running example's 45 V rails already need more than one ordinary contact.**

**Many amplifiers have only the simple contact.** The Carver's schematic shows one plain contact for each channel, with nothing to ground, and rails of 74 V. The relay's DC rating is not known.

> **Hazard:** A changeover contact must never be added to an amplifier without checking what it connects to ground. In a bridged amplifier, or one whose loudspeaker return is not ground, it can short the output.

### The Crowbar

Some large amplifiers use a cruder guard: a triac from the output to ground. It short-circuits the fault, and blows the rail fuses on purpose. The loudspeaker is safe. The output stage is sacrificed, but it was already dead.

## Heat

A thermal switch on the heatsink opens at a fixed temperature, often between 70 and 100 °C. It guards against blocked vents, high ambient heat, and long abuse. **It cannot protect a transistor from a sudden overload**, since the junction can be destroyed before the [heatsink warms at all]({{< relref "thermal-engineering" >}}).

Protection inside a chip does better, because it sits beside the transistor. Texas Instruments' LM3886 reduces its drive when the output device reaches about 250 °C, and shuts down when the whole die reaches 165 °C, restarting at 155 °C (*published*).

## Latch or Recover?

| After a fault | Good | Bad |
|---------------|------|-----|
| Recovers by itself | Forgives a brief slip | Repeats forever into a lasting fault |
| Stays off until reset | Safe, and clear that something is wrong | A nuisance if it trips without cause |

A sensible mixture recovers from heat, and stays off after DC. The TPA3255, a Class D chip, can limit current cycle by cycle, and latches off if the overload lasts (*published*).

## In the Three Amplifiers

### Marantz: Built from Transistors

The manual describes both guards in words (page 6, *published*):

- **Limiter** — H705 and H708 guard the upper half, H706 and H707 the lower. They sense R740, the emitter resistors, and remove drive "to the value which maintains the operation of the output stage within the safe area". With the output at 0 V, the limit is about 5 A (*calculated*, from 0.2 Ω, 100 Ω, and 150 Ω).
- **Relay** — H805 detects positive DC. Negative DC turns off H806 and H807 directly. Either way, the relay releases.
- **Delay** — three to five seconds at switch-on, set by C809 and R813.
- **Deep bass** — the manual says the relay also protects against overdrive at "7 Hz or less". That is the averaging time at work, and close to the 1 s row above.

**The Marantz limit moves in both directions.** R730 and R731 (3.3 kΩ) run from the two sensing points to diodes H717 and H718, which hold their far ends near ground. R729 (1 kΩ) links the two. For the upper half, at the edge of limiting:

| Output voltage | Voltage across the upper transistor | Limit | Limit without R729 |
|------|------|------|------|
| +34.6 V, the peak at 75 W into 8 Ω | 12 V | 10 A | 10 A |
| +20 V | 27 V | 8.0 A | 8.0 A |
| 0 V | 47 V | 5.0 A | 5.0 A |
| −20 V | 67 V | 2.8 A | 5.0 A |
| −34.6 V | 82 V | 1.1 A | 5.0 A |

*Calculated* for 47 V rails, and *simulated* to within 3%.

- **At positive output**, H717 conducts and pulls the sensing point toward ground. The limit rises, as in the drawing above.
- **At negative output**, H718 conducts. R729 then feeds current from near ground *into* the upper sensing point, and the limit falls.

The second case matters with a reactive load, which can ask the upper transistor for current while the output is negative. The transistor then has more than the full rail across it. The simple limiter does nothing extra there. The Marantz's follows the general shape of a safe area much more closely, for the price of one resistor. The safe area of its own output transistors is not known here.

It still leaves room for music. At 75 W into 8 Ω, a load as reactive as 60° passes with 1 A to spare. At the same 34.6 V peak, a 4 Ω resistor also passes, but a 4 Ω load that is 45° reactive would be clipped.

### Onkyo: One Chip

The Onkyo gives these jobs to a TA7317P. It is no longer made. A datasheet listing gives its DC detection level as about ±1.1 V, and its relay current as 130 mA at most (*published*, second-hand).

- **DC** — 22 kΩ from each channel meets 220 µF and 6.8 kΩ, a time constant of 0.9 s (*calculated*).
- **Overcurrent** — Q615 and Q617 sense the output stage and report to the chip, which opens the relay. No drive-stealing limiter was found in the drawing. Its approach is to *disconnect*, not to *limit* (*inferred*).
- **Test** — page 4 gives a check: with no load, ±200 mV DC at the CD input must release the relay.

### Carver: Four Guards in One Relay

- **Limiter** — Q127 and Q129 use 0.22 Ω, 270 Ω, and 4.7 kΩ with a diode, like the drawing above. The limit is about 6 A at 0 V, and rises steeply (*calculated*). C125 and C127, 0.01 µF, run from each transistor's collector to its base. That is the arrangement that stayed steady above, with or without an output coil. It fits an amplifier in which no coil was found.
- **Overload memory** — the limiter's current also appears to reach Q201, which would release the relay if limiting continues (*inferred*).
- **DC** — Q202 watches one polarity, Q203 and Q204 the other, after 56 kΩ and 47 µF.
- **Heat** — two thermal switches are drawn in series with the relay coil's supply. Either one opening releases the relay. It is as simple as protection can be.

{{< circuit caption="The three compared." >}}
<svg viewBox="0 0 640 175" width="640" role="img" aria-label="Marantz limits current by discrete transistors and has a DC relay. Onkyo senses current and DC in one chip and opens a relay. Carver limits current and has DC, overload, and thermal inputs to one relay" fill="none" stroke="currentColor" stroke-width="1.2" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M20 45H620M20 85H620M20 125H620" opacity="0.4"/>
<g fill="currentColor" stroke="none"><text x="130" y="30">Limits drive</text><text x="250" y="30">DC relay</text><text x="355" y="30">Overload opens relay</text><text x="510" y="30">Thermal switch</text><text x="20" y="70">Marantz</text><text x="20" y="110">Onkyo</text><text x="20" y="150">Carver</text></g>
<g stroke="none"><circle cx="165" cy="66" r="8" fill="#16a34a"/><circle cx="275" cy="66" r="8" fill="#16a34a"/><circle cx="275" cy="106" r="8" fill="#16a34a"/><circle cx="415" cy="106" r="8" fill="#16a34a"/><circle cx="165" cy="146" r="8" fill="#16a34a"/><circle cx="275" cy="146" r="8" fill="#16a34a"/><circle cx="415" cy="146" r="8" fill="#2563eb"/><circle cx="550" cy="146" r="8" fill="#16a34a"/></g>
<g fill="#2563eb" stroke="none"><text x="430" y="150">inferred</text></g>
<g fill="currentColor" stroke="none"><text x="510" y="70">none found</text><text x="510" y="110">none found</text><text x="355" y="70">none found</text><text x="130" y="110">none found</text></g>
</svg>
{{< /circuit >}}

All three also have a mains fuse, and the Onkyo and the Carver have a thermal fuse in the transformer. Those are the last guard, against fire.

## Testing Without Breaking

> **Hazard:** Protection is never tested by shorting the output of a working amplifier. If the circuit is faulty, the test destroys the output stage. A loudspeaker is never connected during any test here.

1. **Listen for the relay.** A click a few seconds after switch-on, and another at once on switch-off, shows that the delay and driver work.
2. **Measure the output before the relay.** It should be within some tens of millivolts of zero. A relay that refuses to close may be right.
3. **Test DC detection as the manual says**, with no load. Where the manual gives no method, a battery and a resistor of about 10 kΩ applied to the *averaging capacitor*, with no signal, imitates a fault. Both polarities are tried.
4. **Measure across the closed contacts** with a signal playing into a dummy load. Contacts that drop more than a few tens of millivolts at 1 A are worn.

> **Hazard:** The relay must never be bridged to "see if it plays". An open relay is often the only thing between a failed output stage and the loudspeaker.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Relay never closes | Real DC at the output; or the detector, its supply, or the coil | DC before the relay, first |
| Relay closes, then opens on loud bass | Averaging capacitor dried out, so bass looks like DC | That capacitor, out of circuit |
| Relay opens after an hour | Heat, or offset that drifts | Heatsink temperature; offset while warming |
| One channel weak or distorted, cured by tapping | Worn relay contacts | Voltage across the closed contact |
| Harsh spikes on loud peaks with one loudspeaker | Limiter acting on a reactive load | Output on an oscilloscope; the load's impedance |
| Distortion on one half of the wave, even at low level | A leaky limiter transistor or diode stealing drive | Voltage from base to emitter of each limiter transistor |
| Output stage failed though the limiter is intact | Safe area exceeded inside the limit; or an earlier open limiter part | The limiter's resistors and diodes, before new transistors go in |

A symptom suggests where to measure. It is not a diagnosis.

### After an Output-Stage Failure

1. **Assume the protection parts are damaged too.** They were connected to the fault.
2. **Test the limiter's transistors, diodes, and resistors** before fitting new output devices.
3. **Replace the relay** if it opened a real DC fault. The arc may have welded or burned its contacts.
4. **Match the relay's DC rating** as well as its AC rating.
5. **Never disable protection to find a fault.** If it must be isolated, the loudspeaker stays off, and first power goes through a [limiter]({{< relref "bring-up-and-troubleshooting" >}}).

*Continues in [Power Sequencing]({{< relref "power-sequencing" >}}).*

## Sources

- W. Marshall Leach Jr., [*The Protection Circuit*](https://leachlegacy.ece.gatech.edu/lowtim/prot.html), on V-I limiting, diodes, and fuses
- Texas Instruments, [*Audio Amplifiers Utilizing SPiKe Protection*](https://www.ti.com/lit/pdf/snaa008), AN-898; [LM3886](https://www.ti.com/lit/ds/symlink/lm3886.pdf) and [TPA3255](https://www.ti.com/lit/ds/symlink/tpa3255.pdf) datasheets
- Sanken, [2SC3857 datasheet](https://www.ame.cz/2SC3857-2SA1493-Sanken-par-pro-NF-vykonove-zesilovace-a42650712.pdf), for the safe area
- DatasheetCafe, [TA7317P listing](https://www.datasheetcafe.com/ta7317p-datasheet-pdf/); Toshiba's own datasheet was not read
- Limiter stability: `simulations/class-ab/run.py limiter`, ngspice 47
- Marantz limiter and warm safe area: `tools/protection/protection_model.py`, checked with `simulations/protection/marantz_limiter.py`
- *Marantz Model 2275 Service Manual*, page 6; *Onkyo Service Manual, Model A-8170*, page 4 and schematic; *Carver M-500t Service Manual*, pages 13 and 14
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- Rod Elliott, [*DC Detection Circuits for Speaker Protection*](https://sound-au.com/appnotes/an017.htm), AN-017, 2019, and [*Loudspeaker Protection and Muting*](https://sound-au.com/project33.htm), Project 33, updated 2022. Their text was read, without the drawings
