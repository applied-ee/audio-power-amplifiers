---
title: "Electromagnetic Compatibility"
weight: 40
---
{{< katex >}}{{< /katex >}}

# Electromagnetic Compatibility

A good neighbor does two things: plays no loud music at midnight, and does not complain about every passing car. Electronics are asked for the same manners. **Emission** is the noise an amplifier makes. **Immunity** is how well it ignores the noise of others.

The noise here is at radio frequencies, far above hearing. An amplifier cannot reproduce it. It can still turn it into sound.

Values marked *calculated* come from `tools/emc/`. *Published* values come from regulations, application notes, and service manuals. Nothing here has been measured.

## Why an Amplifier Hears Radio

A crystal radio needs only an antenna, a diode, and an earpiece. An amplifier has all three: a loudspeaker cable, the base-emitter junction of its first transistor, and a loudspeaker.

A junction conducts more on the positive half of a radio wave than it loses on the negative half. The average shifts, and the shift follows the strength of the signal. If the signal is an AM broadcast, that *is* the program. If it is a mobile phone sending bursts, it is the familiar buzz.

Texas Instruments calls this *rectification*. It is worst for signals "outside the band", where there is no feedback left to correct the error (*published*).

For one bare junction, against a 1 V input:

| Radio signal at the base | Shift it causes | Below the input |
|--------------------------|-----------------|-----------------|
| 1 mV peak | 10 µV | −103 dB |
| 3 mV | 87 µV | −84 dB |
| 10 mV | 1 mV | **−63 dB** |
| 30 mV | 8 mV | −45 dB |

These are *calculated*, and a worst case. A balanced pair with emitter resistors does much better.

**The table has good news in it.** Three times less radio gives about ten times less noise. Every 10 dB of filtering buys about 20 dB of silence, so even a modest filter works well.

## Getting In

Cables are the antennas. They work best when their length is about a quarter of a wavelength:

| Signal | Quarter wavelength | What fits |
|--------|--------------------|-----------|
| AM broadcast, 1 MHz | 75 m | House wiring |
| CB radio, 27 MHz | 2.8 m | A loudspeaker cable |
| FM broadcast, 100 MHz | 0.75 m | A signal cable |
| Mobile phone, 900 MHz | 0.08 m | A wire inside the amplifier |

There are three doors.

### The Input

A resistor in series and a small capacitor to ground close it. The resistor sits before the first transistor, and the capacitor right at it.

| 1 kΩ with | Loss at 20 kHz | At 1 MHz | At 27 MHz |
|-----------|----------------|----------|-----------|
| 68 pF | 0.00 dB | 0.7 dB | 21 dB |
| 220 pF | 0.00 dB | 4.6 dB | 31 dB |
| 1 nF | 0.07 dB | 16 dB | 45 dB |

These figures assume a perfect capacitor. With just 10 nH in its leads, about 10 mm of wire, all three give only 25 dB at 900 MHz. **At high frequency, the shortness of the leads matters more than the value.**

The resistor adds a little [noise]({{< relref "input-stage" >}}), which is why it is not larger.

A cable's shield is part of the door too. If it enters the box and travels to a circuit board before it is grounded, it carries the radio current inside. **The shield belongs on the chassis where it enters.** Some designs join signal ground to chassis there through a small capacitor, which connects them for radio and not for hum.

### The Output

This door surprises people. The output's impedance is low at audio frequencies because feedback makes it so. At radio frequencies there is no feedback. A signal on the loudspeaker cable walks in, and follows the feedback network straight to the input stage.

The [output coil and Zobel network]({{< relref "output-networks" >}}) stand in the way. A second Zobel at the terminals helps, because it stops the signal before it enters the box.

### The Mains

Switching power supplies, motors, and lamp dimmers all put noise on the mains. A transformer passes some of it through the capacitance between its windings. A grounded screen between them, or a filter at the socket, reduces it.

## Getting Out

A Class A or AB amplifier has no intentional radio signal. It has three accidental ones.

### Rectifier Ringing

When a rectifier diode turns off, it interrupts current in the transformer's leakage inductance. With the stray capacitance of the winding, that makes a resonant circuit, struck like a bell 120 times a second.

{{< circuit caption="Calculated: one diode turn-off, assuming 50 µH of leakage inductance, 300 pF of stray capacitance, and a 40 V step. Real values vary widely. The shapes are the lesson." >}}
<svg viewBox="0 0 610 315" width="610" role="img" aria-label="Calculated voltage on a transformer winding after a rectifier turns off. It rings with nothing added, rings more slowly with a bare capacitor, and settles with a resistor and capacitor" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">Winding voltage, V</text>
<path d="M60 250.0H570" opacity="0.25"/>
<text x="54" y="254" text-anchor="end" fill="currentColor" stroke="none">0</text>
<path d="M60 201.1H570" opacity="0.25"/>
<text x="54" y="205.1" text-anchor="end" fill="currentColor" stroke="none">20</text>
<path d="M60 152.2H570" opacity="0.25"/>
<text x="54" y="156.2" text-anchor="end" fill="currentColor" stroke="none">40</text>
<path d="M60 103.3H570" opacity="0.25"/>
<text x="54" y="107.3" text-anchor="end" fill="currentColor" stroke="none">60</text>
<path d="M60 54.4H570" opacity="0.25"/>
<text x="54" y="58.4" text-anchor="end" fill="currentColor" stroke="none">80</text>
<text x="60" y="268" text-anchor="middle" fill="currentColor" stroke="none">0 µs</text>
<text x="187.5" y="268" text-anchor="middle" fill="currentColor" stroke="none">5 µs</text>
<text x="315" y="268" text-anchor="middle" fill="currentColor" stroke="none">10 µs</text>
<text x="442.5" y="268" text-anchor="middle" fill="currentColor" stroke="none">15 µs</text>
<text x="570" y="268" text-anchor="middle" fill="currentColor" stroke="none">20 µs</text>
<polyline points="60.0,250.0 61.0,244.4 62.0,229.1 63.1,205.7 64.1,176.7 65.1,145.1 66.1,114.3 67.1,87.5 68.2,67.5 69.2,56.6 70.2,55.7 71.2,65.1 72.2,83.6 73.3,109.4 74.3,139.7 75.3,171.3 76.3,200.9 77.3,225.2 78.4,241.9 79.4,249.0 80.4,246.0 81.4,233.0 82.4,211.5 83.5,183.7 84.5,152.7 85.5,121.6 86.5,93.8 87.5,72.1 88.6,59.0 89.6,55.7 90.6,62.7 91.6,79.0 92.6,103.1 93.7,132.4 94.7,163.8 95.7,193.9 96.7,219.5 97.7,238.1 98.8,247.5 99.8,246.9 100.8,236.3 101.8,216.8 102.8,190.5 103.9,160.1 104.9,129.0 105.9,100.3 106.9,77.2 107.9,62.0 109.0,56.3 110.0,60.8 111.0,75.0 112.0,97.3 113.0,125.3 114.1,156.3 115.1,186.7 116.1,213.5 117.1,233.8 118.1,245.4 119.2,247.2 120.2,239.0 121.2,221.6 122.2,196.8 123.2,167.4 124.3,136.4 125.3,107.1 126.3,82.6 127.3,65.4 128.3,57.5 129.4,59.5 130.4,71.4 131.4,91.8 132.4,118.5 133.4,148.8 134.5,179.5 135.5,207.2 136.5,229.1 137.5,242.8 138.5,247.0 139.6,241.1 140.6,225.9 141.6,202.9 142.6,174.5 143.6,143.8 144.7,114.1 145.7,88.3 146.7,69.4 147.7,59.2 148.7,58.9 149.8,68.4 150.8,86.8 151.8,112.0 152.8,141.6 153.8,172.2 154.9,200.6 155.9,224.0 156.9,239.7 157.9,246.2 158.9,242.7 160.0,229.7 161.0,208.5 162.0,181.4 163.0,151.2 164.0,121.1 165.1,94.4 166.1,73.8 167.1,61.5 168.1,58.8 169.1,65.9 170.2,82.2 171.2,105.9 172.2,134.4 173.2,164.8 174.2,193.9 175.3,218.5 176.3,236.1 177.3,244.8 178.3,243.7 179.3,233.0 180.4,213.7 181.4,188.0 182.4,158.4 183.4,128.3 184.4,100.7 185.5,78.6 186.5,64.2 187.5,59.2 188.5,64.0 189.5,78.2 190.6,100.1 191.6,127.5 192.6,157.6 193.6,187.0 194.6,212.7 195.7,232.1 196.7,242.9 197.7,244.2 198.7,235.7 199.7,218.5 200.8,194.2 201.8,165.5 202.8,135.5 203.8,107.2 204.8,83.7 205.9,67.5 206.9,60.2 207.9,62.7 208.9,74.6 209.9,94.7 211.0,120.9 212.0,150.4 213.0,180.0 214.0,206.7 215.0,227.6 216.1,240.5 217.1,244.1 218.1,237.9 219.1,222.8 220.1,200.1 221.2,172.5 222.2,142.7 223.2,113.9 224.2,89.2 225.2,71.2 226.3,61.8 227.3,61.9 228.3,71.6 229.3,89.8 230.3,114.6 231.4,143.3 232.4,172.9 233.4,200.4 234.4,222.7 235.4,237.6 236.5,243.4 237.5,239.6 238.5,226.6 239.5,205.7 240.5,179.1 241.6,149.8 242.6,120.7 243.6,95.0 244.6,75.4 245.6,63.9 246.7,61.7 247.7,69.1 248.7,85.3 249.7,108.5 250.7,136.4 251.8,165.9 252.8,193.9 253.8,217.5 254.8,234.2 255.8,242.2 256.9,240.7 257.9,229.8 258.9,210.8 259.9,185.6 260.9,156.9 262.0,127.7 263.0,101.1 264.0,79.9 265.0,66.5 266.0,62.0 267.1,67.2 268.1,81.3 269.1,102.9 270.1,129.6 271.1,158.8 272.2,187.2 273.2,212.0 274.2,230.3 275.2,240.4 276.2,241.2 277.3,232.6 278.3,215.5 279.3,191.7 280.3,163.8 281.3,134.6 282.4,107.4 283.4,84.9 284.4,69.5 285.4,62.9 286.4,65.8 287.5,77.7 288.5,97.6 289.5,123.2 290.5,151.8 291.5,180.5 292.6,206.1 293.6,226.1 294.6,238.2 295.6,241.2 296.6,234.8 297.7,219.7 298.7,197.5 299.7,170.5 300.7,141.6 301.7,113.8 302.8,90.1 303.8,73.0 304.8,64.3 305.8,64.9 306.8,74.7 307.9,92.7 308.9,117.0 309.9,144.9 310.9,173.7 311.9,200.1 313.0,221.4 314.0,235.5 315.0,240.7 316.0,236.5 317.0,223.5 318.1,202.9 319.1,177.0 320.1,148.5 321.1,120.4 322.1,95.7 323.2,77.0 324.2,66.2 325.2,64.6 326.2,72.2 327.2,88.2 328.3,111.1 329.3,138.2 330.3,166.8 331.3,193.8 332.3,216.5 333.4,232.3 334.4,239.6 335.4,237.7 336.4,226.8 337.4,208.0 338.5,183.3 339.5,155.4 340.5,127.1 341.5,101.5 342.5,81.3 343.6,68.6 344.6,64.8 345.6,70.2 346.6,84.3 347.6,105.5 348.7,131.6 349.7,160.0 350.7,187.4 351.7,211.1 352.7,228.6 353.8,238.0 354.8,238.3 355.8,229.6 356.8,212.6 357.8,189.3 358.9,162.1 359.9,133.8 360.9,107.6 361.9,86.0 362.9,71.5 364.0,65.5 365.0,68.7 366.0,80.7 367.0,100.3 368.0,125.3 369.1,153.2 370.1,180.9 371.1,205.6 372.1,224.6 373.1,235.9 374.2,238.4 375.2,231.8 376.2,216.8 377.2,195.0 378.2,168.6 379.3,140.6 380.3,113.8 381.3,91.1 382.3,74.8 383.3,66.8 384.4,67.8 385.4,77.7 386.4,95.5 387.4,119.3 388.4,146.5 389.5,174.3 390.5,199.7 391.5,220.2 392.5,233.4 393.5,238.0 394.6,233.6 395.6,220.5 396.6,200.3 397.6,175.0 398.6,147.3 399.7,120.1 400.7,96.4 401.7,78.6 402.7,68.6 403.7,67.4 404.8,75.2 405.8,91.1 406.8,113.5 407.8,139.9 408.8,167.7 409.9,193.7 410.9,215.4 411.9,230.4 412.9,237.1 413.9,234.8 415.0,223.8 416.0,205.3 417.0,181.1 418.0,153.9 419.0,126.6 420.1,102.0 421.1,82.7 422.1,70.8 423.1,67.5 424.1,73.2 425.2,87.2 426.2,108.0 427.2,133.6 428.2,161.0 429.2,187.6 430.3,210.3 431.3,226.9 432.3,235.6 433.3,235.5 434.3,226.6 435.4,209.8 436.4,187.0 437.4,160.5 438.4,133.1 439.4,107.8 440.5,87.2 441.5,73.5 442.5,68.1 443.5,71.6 444.5,83.7 445.6,102.9 446.6,127.4 447.6,154.4 448.6,181.3 449.6,205.0 450.7,223.1 451.7,233.7 452.7,235.7 453.7,228.9 454.7,214.0 455.8,192.5 456.8,166.9 457.8,139.6 458.8,113.8 459.8,92.0 460.9,76.6 461.9,69.2 462.9,70.6 463.9,80.6 464.9,98.2 466.0,121.5 467.0,147.9 468.0,174.9 469.0,199.4 470.0,218.9 471.1,231.3 472.1,235.4 473.1,230.7 474.1,217.7 475.1,197.8 476.2,173.1 477.2,146.2 478.2,119.9 479.2,97.1 480.2,80.2 481.3,70.8 482.3,70.1 483.3,78.1 484.3,93.9 485.3,115.8 486.4,141.6 487.4,168.4 488.4,193.6 489.4,214.3 490.4,228.5 491.5,234.6 492.5,232.0 493.5,220.9 494.5,202.6 495.5,179.0 496.6,152.6 497.6,126.2 498.6,102.5 499.6,84.1 500.6,72.9 501.7,70.1 502.7,76.0 503.7,90.0 504.7,110.5 505.7,135.4 506.8,162.0 507.8,187.6 508.8,209.5 509.8,225.3 510.8,233.3 511.9,232.8 512.9,223.7 513.9,207.1 514.9,184.8 515.9,159.0 517.0,132.5 518.0,108.1 519.0,88.4 520.0,75.4 521.0,70.6 522.1,74.4 523.1,86.5 524.1,105.4 525.1,129.3 526.1,155.6 527.2,181.6 528.2,204.3 529.2,221.6 530.2,231.5 531.2,233.1 532.3,226.0 533.3,211.2 534.3,190.2 535.3,165.2 536.3,138.8 537.4,113.8 538.4,93.0 539.4,78.4 540.4,71.6 541.4,73.4 542.5,83.5 543.5,100.8 544.5,123.6 545.5,149.3 546.5,175.4 547.6,199.0 548.6,217.6 549.6,229.3 550.6,232.9 551.6,227.9 552.7,214.9 553.7,195.3 554.7,171.2 555.7,145.1 556.7,119.8 557.8,97.9 558.8,81.8 559.8,73.1 560.8,72.8 561.8,80.9 562.9,96.5 563.9,118.0 564.9,143.1 565.9,169.2 566.9,193.4 568.0,213.3 569.0,226.7" stroke="#dc2626" stroke-width="1.2"/>
<text x="80" y="292" text-anchor="start" fill="#dc2626" stroke="none">Nothing</text>
<polyline points="60.0,250.0 61.0,249.8 62.0,249.4 63.1,248.6 64.1,247.5 65.1,246.2 66.1,244.5 67.1,242.6 68.2,240.4 69.2,237.9 70.2,235.1 71.2,232.1 72.2,228.9 73.3,225.4 74.3,221.7 75.3,217.7 76.3,213.6 77.3,209.3 78.4,204.8 79.4,200.2 80.4,195.4 81.4,190.5 82.4,185.4 83.5,180.3 84.5,175.1 85.5,169.8 86.5,164.5 87.5,159.1 88.6,153.7 89.6,148.3 90.6,142.9 91.6,137.6 92.6,132.3 93.7,127.1 94.7,122.0 95.7,116.9 96.7,112.0 97.7,107.2 98.8,102.5 99.8,98.0 100.8,93.7 101.8,89.6 102.8,85.6 103.9,81.9 104.9,78.4 105.9,75.1 106.9,72.1 107.9,69.3 109.0,66.8 110.0,64.5 111.0,62.5 112.0,60.8 113.0,59.4 114.1,58.3 115.1,57.4 116.1,56.9 117.1,56.6 118.1,56.7 119.2,57.0 120.2,57.7 121.2,58.6 122.2,59.8 123.2,61.4 124.3,63.2 125.3,65.2 126.3,67.6 127.3,70.2 128.3,73.0 129.4,76.1 130.4,79.4 131.4,83.0 132.4,86.7 133.4,90.7 134.5,94.9 135.5,99.2 136.5,103.7 137.5,108.3 138.5,113.1 139.6,118.0 140.6,122.9 141.6,128.0 142.6,133.2 143.6,138.4 144.7,143.6 145.7,148.9 146.7,154.1 147.7,159.4 148.7,164.6 149.8,169.8 150.8,174.9 151.8,180.0 152.8,185.0 153.8,189.8 154.9,194.6 155.9,199.2 156.9,203.6 157.9,207.9 158.9,212.0 160.0,216.0 161.0,219.7 162.0,223.2 163.0,226.5 164.0,229.5 165.1,232.3 166.1,234.9 167.1,237.2 168.1,239.3 169.1,241.0 170.2,242.5 171.2,243.7 172.2,244.6 173.2,245.3 174.2,245.6 175.3,245.7 176.3,245.4 177.3,244.9 178.3,244.1 179.3,243.0 180.4,241.6 181.4,240.0 182.4,238.1 183.4,235.9 184.4,233.4 185.5,230.7 186.5,227.8 187.5,224.6 188.5,221.2 189.5,217.6 190.6,213.8 191.6,209.8 192.6,205.6 193.6,201.3 194.6,196.8 195.7,192.2 196.7,187.5 197.7,182.6 198.7,177.7 199.7,172.7 200.8,167.6 201.8,162.5 202.8,157.4 203.8,152.2 204.8,147.1 205.9,142.0 206.9,136.9 207.9,131.8 208.9,126.9 209.9,122.0 211.0,117.2 212.0,112.5 213.0,107.9 214.0,103.5 215.0,99.3 216.1,95.2 217.1,91.3 218.1,87.6 219.1,84.1 220.1,80.8 221.2,77.7 222.2,74.9 223.2,72.3 224.2,69.9 225.2,67.8 226.3,66.0 227.3,64.4 228.3,63.2 229.3,62.2 230.3,61.4 231.4,61.0 232.4,60.8 233.4,61.0 234.4,61.4 235.4,62.1 236.5,63.0 237.5,64.3 238.5,65.8 239.5,67.6 240.5,69.6 241.6,71.9 242.6,74.5 243.6,77.3 244.6,80.3 245.6,83.5 246.7,87.0 247.7,90.6 248.7,94.5 249.7,98.5 250.7,102.7 251.8,107.0 252.8,111.5 253.8,116.1 254.8,120.8 255.8,125.5 256.9,130.4 257.9,135.3 258.9,140.3 259.9,145.3 260.9,150.4 262.0,155.4 263.0,160.4 264.0,165.4 265.0,170.4 266.0,175.3 267.1,180.1 268.1,184.8 269.1,189.4 270.1,193.9 271.1,198.3 272.2,202.5 273.2,206.5 274.2,210.4 275.2,214.1 276.2,217.6 277.3,220.9 278.3,224.0 279.3,226.9 280.3,229.5 281.3,231.9 282.4,234.0 283.4,235.9 284.4,237.5 285.4,238.9 286.4,239.9 287.5,240.8 288.5,241.3 289.5,241.5 290.5,241.5 291.5,241.2 292.6,240.6 293.6,239.8 294.6,238.7 295.6,237.3 296.6,235.6 297.7,233.7 298.7,231.6 299.7,229.2 300.7,226.5 301.7,223.6 302.8,220.6 303.8,217.3 304.8,213.8 305.8,210.1 306.8,206.2 307.9,202.2 308.9,198.0 309.9,193.7 310.9,189.2 311.9,184.7 313.0,180.0 314.0,175.3 315.0,170.5 316.0,165.6 317.0,160.7 318.1,155.8 319.1,150.9 320.1,146.0 321.1,141.1 322.1,136.2 323.2,131.4 324.2,126.7 325.2,122.0 326.2,117.5 327.2,113.1 328.3,108.7 329.3,104.6 330.3,100.5 331.3,96.7 332.3,93.0 333.4,89.5 334.4,86.2 335.4,83.1 336.4,80.2 337.4,77.6 338.5,75.2 339.5,73.0 340.5,71.0 341.5,69.4 342.5,68.0 343.6,66.8 344.6,65.9 345.6,65.3 346.6,65.0 347.6,64.9 348.7,65.1 349.7,65.5 350.7,66.3 351.7,67.3 352.7,68.5 353.8,70.1 354.8,71.8 355.8,73.9 356.8,76.1 357.8,78.6 358.9,81.3 359.9,84.3 360.9,87.4 361.9,90.8 362.9,94.3 364.0,98.0 365.0,101.9 366.0,106.0 367.0,110.1 368.0,114.4 369.1,118.9 370.1,123.4 371.1,128.0 372.1,132.7 373.1,137.4 374.2,142.2 375.2,147.0 376.2,151.8 377.2,156.6 378.2,161.4 379.3,166.1 380.3,170.9 381.3,175.5 382.3,180.1 383.3,184.6 384.4,188.9 385.4,193.2 386.4,197.3 387.4,201.3 388.4,205.2 389.5,208.8 390.5,212.3 391.5,215.6 392.5,218.7 393.5,221.6 394.6,224.3 395.6,226.7 396.6,229.0 397.6,230.9 398.6,232.7 399.7,234.1 400.7,235.4 401.7,236.3 402.7,237.0 403.7,237.5 404.8,237.6 405.8,237.5 406.8,237.2 407.8,236.6 408.8,235.7 409.9,234.5 410.9,233.1 411.9,231.5 412.9,229.6 413.9,227.5 415.0,225.1 416.0,222.5 417.0,219.7 418.0,216.7 419.0,213.5 420.1,210.1 421.1,206.5 422.1,202.8 423.1,198.9 424.1,194.9 425.2,190.7 426.2,186.4 427.2,182.0 428.2,177.6 429.2,173.0 430.3,168.4 431.3,163.8 432.3,159.1 433.3,154.4 434.3,149.7 435.4,145.0 436.4,140.3 437.4,135.7 438.4,131.1 439.4,126.6 440.5,122.2 441.5,117.9 442.5,113.6 443.5,109.6 444.5,105.6 445.6,101.8 446.6,98.2 447.6,94.7 448.6,91.4 449.6,88.3 450.7,85.4 451.7,82.7 452.7,80.2 453.7,78.0 454.7,75.9 455.8,74.2 456.8,72.6 457.8,71.3 458.8,70.3 459.8,69.5 460.9,69.0 461.9,68.8 462.9,68.8 463.9,69.0 464.9,69.5 466.0,70.3 467.0,71.3 468.0,72.6 469.0,74.1 470.0,75.9 471.1,77.9 472.1,80.1 473.1,82.6 474.1,85.2 475.1,88.1 476.2,91.2 477.2,94.4 478.2,97.8 479.2,101.4 480.2,105.2 481.3,109.1 482.3,113.1 483.3,117.2 484.3,121.5 485.3,125.8 486.4,130.3 487.4,134.7 488.4,139.3 489.4,143.8 490.4,148.4 491.5,153.0 492.5,157.6 493.5,162.2 494.5,166.8 495.5,171.2 496.6,175.7 497.6,180.0 498.6,184.3 499.6,188.4 500.6,192.5 501.7,196.4 502.7,200.2 503.7,203.8 504.7,207.3 505.7,210.6 506.8,213.7 507.8,216.6 508.8,219.3 509.8,221.8 510.8,224.1 511.9,226.1 512.9,227.9 513.9,229.5 514.9,230.9 515.9,232.0 517.0,232.8 518.0,233.4 519.0,233.8 520.0,233.9 521.0,233.7 522.1,233.3 523.1,232.6 524.1,231.7 525.1,230.6 526.1,229.2 527.2,227.5 528.2,225.7 529.2,223.6 530.2,221.2 531.2,218.7 532.3,216.0 533.3,213.0 534.3,209.9 535.3,206.6 536.3,203.2 537.4,199.6 538.4,195.8 539.4,191.9 540.4,187.9 541.4,183.8 542.5,179.6 543.5,175.3 544.5,170.9 545.5,166.5 546.5,162.0 547.6,157.6 548.6,153.1 549.6,148.6 550.6,144.1 551.6,139.6 552.7,135.2 553.7,130.9 554.7,126.6 555.7,122.4 556.7,118.3 557.8,114.3 558.8,110.4 559.8,106.7 560.8,103.1 561.8,99.6 562.9,96.3 563.9,93.2 564.9,90.3 565.9,87.6 566.9,85.1 568.0,82.8 569.0,80.7" stroke="#2563eb" stroke-width="2"/>
<text x="210" y="292" text-anchor="start" fill="#2563eb" stroke="none">10 nF alone</text>
<polyline points="60.0,250.0 61.0,247.3 62.0,243.5 63.1,239.7 64.1,236.1 65.1,232.6 66.1,229.2 67.1,226.0 68.2,222.8 69.2,219.7 70.2,216.8 71.2,214.0 72.2,211.2 73.3,208.6 74.3,206.0 75.3,203.5 76.3,201.1 77.3,198.8 78.4,196.6 79.4,194.4 80.4,192.4 81.4,190.4 82.4,188.4 83.5,186.6 84.5,184.8 85.5,183.0 86.5,181.4 87.5,179.8 88.6,178.2 89.6,176.7 90.6,175.3 91.6,173.9 92.6,172.5 93.7,171.2 94.7,170.0 95.7,168.8 96.7,167.6 97.7,166.5 98.8,165.4 99.8,164.4 100.8,163.4 101.8,162.5 102.8,161.5 103.9,160.6 104.9,159.8 105.9,159.0 106.9,158.2 107.9,157.4 109.0,156.7 110.0,156.0 111.0,155.3 112.0,154.7 113.0,154.1 114.1,153.5 115.1,152.9 116.1,152.3 117.1,151.8 118.1,151.3 119.2,150.8 120.2,150.4 121.2,149.9 122.2,149.5 123.2,149.1 124.3,148.7 125.3,148.3 126.3,148.0 127.3,147.7 128.3,147.3 129.4,147.0 130.4,146.7 131.4,146.5 132.4,146.2 133.4,145.9 134.5,145.7 135.5,145.5 136.5,145.2 137.5,145.0 138.5,144.8 139.6,144.7 140.6,144.5 141.6,144.3 142.6,144.2 143.6,144.0 144.7,143.9 145.7,143.7 146.7,143.6 147.7,143.5 148.7,143.4 149.8,143.3 150.8,143.2 151.8,143.1 152.8,143.0 153.8,143.0 154.9,142.9 155.9,142.8 156.9,142.8 157.9,142.7 158.9,142.7 160.0,142.6 161.0,142.6 162.0,142.6 163.0,142.5 164.0,142.5 165.1,142.5 166.1,142.5 167.1,142.5 168.1,142.5 169.1,142.5 170.2,142.5 171.2,142.5 172.2,142.5 173.2,142.5 174.2,142.5 175.3,142.5 176.3,142.5 177.3,142.5 178.3,142.6 179.3,142.6 180.4,142.6 181.4,142.6 182.4,142.7 183.4,142.7 184.4,142.7 185.5,142.8 186.5,142.8 187.5,142.8 188.5,142.9 189.5,142.9 190.6,143.0 191.6,143.0 192.6,143.0 193.6,143.1 194.6,143.1 195.7,143.2 196.7,143.2 197.7,143.3 198.7,143.3 199.7,143.4 200.8,143.4 201.8,143.5 202.8,143.5 203.8,143.6 204.8,143.6 205.9,143.7 206.9,143.7 207.9,143.8 208.9,143.9 209.9,143.9 211.0,144.0 212.0,144.0 213.0,144.1 214.0,144.1 215.0,144.2 216.1,144.2 217.1,144.3 218.1,144.4 219.1,144.4 220.1,144.5 221.2,144.5 222.2,144.6 223.2,144.7 224.2,144.7 225.2,144.8 226.3,144.8 227.3,144.9 228.3,144.9 229.3,145.0 230.3,145.1 231.4,145.1 232.4,145.2 233.4,145.2 234.4,145.3 235.4,145.3 236.5,145.4 237.5,145.5 238.5,145.5 239.5,145.6 240.5,145.6 241.6,145.7 242.6,145.7 243.6,145.8 244.6,145.9 245.6,145.9 246.7,146.0 247.7,146.0 248.7,146.1 249.7,146.1 250.7,146.2 251.8,146.2 252.8,146.3 253.8,146.3 254.8,146.4 255.8,146.4 256.9,146.5 257.9,146.5 258.9,146.6 259.9,146.6 260.9,146.7 262.0,146.7 263.0,146.8 264.0,146.8 265.0,146.9 266.0,146.9 267.1,147.0 268.1,147.0 269.1,147.1 270.1,147.1 271.1,147.2 272.2,147.2 273.2,147.3 274.2,147.3 275.2,147.4 276.2,147.4 277.3,147.5 278.3,147.5 279.3,147.6 280.3,147.6 281.3,147.6 282.4,147.7 283.4,147.7 284.4,147.8 285.4,147.8 286.4,147.9 287.5,147.9 288.5,147.9 289.5,148.0 290.5,148.0 291.5,148.1 292.6,148.1 293.6,148.1 294.6,148.2 295.6,148.2 296.6,148.3 297.7,148.3 298.7,148.3 299.7,148.4 300.7,148.4 301.7,148.4 302.8,148.5 303.8,148.5 304.8,148.6 305.8,148.6 306.8,148.6 307.9,148.7 308.9,148.7 309.9,148.7 310.9,148.8 311.9,148.8 313.0,148.8 314.0,148.9 315.0,148.9 316.0,148.9 317.0,149.0 318.1,149.0 319.1,149.0 320.1,149.1 321.1,149.1 322.1,149.1 323.2,149.1 324.2,149.2 325.2,149.2 326.2,149.2 327.2,149.3 328.3,149.3 329.3,149.3 330.3,149.4 331.3,149.4 332.3,149.4 333.4,149.4 334.4,149.5 335.4,149.5 336.4,149.5 337.4,149.5 338.5,149.6 339.5,149.6 340.5,149.6 341.5,149.7 342.5,149.7 343.6,149.7 344.6,149.7 345.6,149.8 346.6,149.8 347.6,149.8 348.7,149.8 349.7,149.9 350.7,149.9 351.7,149.9 352.7,149.9 353.8,149.9 354.8,150.0 355.8,150.0 356.8,150.0 357.8,150.0 358.9,150.1 359.9,150.1 360.9,150.1 361.9,150.1 362.9,150.1 364.0,150.2 365.0,150.2 366.0,150.2 367.0,150.2 368.0,150.2 369.1,150.3 370.1,150.3 371.1,150.3 372.1,150.3 373.1,150.3 374.2,150.4 375.2,150.4 376.2,150.4 377.2,150.4 378.2,150.4 379.3,150.5 380.3,150.5 381.3,150.5 382.3,150.5 383.3,150.5 384.4,150.5 385.4,150.6 386.4,150.6 387.4,150.6 388.4,150.6 389.5,150.6 390.5,150.6 391.5,150.7 392.5,150.7 393.5,150.7 394.6,150.7 395.6,150.7 396.6,150.7 397.6,150.7 398.6,150.8 399.7,150.8 400.7,150.8 401.7,150.8 402.7,150.8 403.7,150.8 404.8,150.8 405.8,150.9 406.8,150.9 407.8,150.9 408.8,150.9 409.9,150.9 410.9,150.9 411.9,150.9 412.9,151.0 413.9,151.0 415.0,151.0 416.0,151.0 417.0,151.0 418.0,151.0 419.0,151.0 420.1,151.0 421.1,151.1 422.1,151.1 423.1,151.1 424.1,151.1 425.2,151.1 426.2,151.1 427.2,151.1 428.2,151.1 429.2,151.1 430.3,151.2 431.3,151.2 432.3,151.2 433.3,151.2 434.3,151.2 435.4,151.2 436.4,151.2 437.4,151.2 438.4,151.2 439.4,151.2 440.5,151.3 441.5,151.3 442.5,151.3 443.5,151.3 444.5,151.3 445.6,151.3 446.6,151.3 447.6,151.3 448.6,151.3 449.6,151.3 450.7,151.4 451.7,151.4 452.7,151.4 453.7,151.4 454.7,151.4 455.8,151.4 456.8,151.4 457.8,151.4 458.8,151.4 459.8,151.4 460.9,151.4 461.9,151.4 462.9,151.5 463.9,151.5 464.9,151.5 466.0,151.5 467.0,151.5 468.0,151.5 469.0,151.5 470.0,151.5 471.1,151.5 472.1,151.5 473.1,151.5 474.1,151.5 475.1,151.5 476.2,151.5 477.2,151.6 478.2,151.6 479.2,151.6 480.2,151.6 481.3,151.6 482.3,151.6 483.3,151.6 484.3,151.6 485.3,151.6 486.4,151.6 487.4,151.6 488.4,151.6 489.4,151.6 490.4,151.6 491.5,151.6 492.5,151.6 493.5,151.7 494.5,151.7 495.5,151.7 496.6,151.7 497.6,151.7 498.6,151.7 499.6,151.7 500.6,151.7 501.7,151.7 502.7,151.7 503.7,151.7 504.7,151.7 505.7,151.7 506.8,151.7 507.8,151.7 508.8,151.7 509.8,151.7 510.8,151.7 511.9,151.7 512.9,151.8 513.9,151.8 514.9,151.8 515.9,151.8 517.0,151.8 518.0,151.8 519.0,151.8 520.0,151.8 521.0,151.8 522.1,151.8 523.1,151.8 524.1,151.8 525.1,151.8 526.1,151.8 527.2,151.8 528.2,151.8 529.2,151.8 530.2,151.8 531.2,151.8 532.3,151.8 533.3,151.8 534.3,151.8 535.3,151.8 536.3,151.9 537.4,151.9 538.4,151.9 539.4,151.9 540.4,151.9 541.4,151.9 542.5,151.9 543.5,151.9 544.5,151.9 545.5,151.9 546.5,151.9 547.6,151.9 548.6,151.9 549.6,151.9 550.6,151.9 551.6,151.9 552.7,151.9 553.7,151.9 554.7,151.9 555.7,151.9 556.7,151.9 557.8,151.9 558.8,151.9 559.8,151.9 560.8,151.9 561.8,151.9 562.9,151.9 563.9,151.9 564.9,151.9 565.9,151.9 566.9,151.9 568.0,152.0 569.0,152.0" stroke="#16a34a" stroke-width="2"/>
<text x="370" y="292" text-anchor="start" fill="#16a34a" stroke="none">51 Ω with 0.1 µF</text>
</svg>
{{< /circuit >}}

- **Nothing added** — it rings at 1.3 MHz, in the middle of the AM band.
- **A bare capacitor** — it rings more slowly, at 220 kHz, and for just as long. Slower is easier to contain. It is not cured.
- **A resistor in series with a capacitor** — a **snubber**. The resistor absorbs the energy, and the ringing is over at once.

**Does it matter?** Opinions differ. Mark Johnson, in *Linear Audio*, measured ringing with 48 kinds of diode and offers a procedure for choosing a snubber. Rod Elliott holds that such ringing does not usually need fixing. Both positions are taken here from summaries, not from the full articles. A snubber costs little, and the case for one is stronger in a receiver, where an AM tuner sits beside the rectifier.

### Oscillation

An amplifier with too little [phase margin]({{< relref "frequency-compensation" >}}) is a transmitter. If a nearby radio is disturbed by a linear amplifier, oscillation is the first suspect. It also burns power and Zobel resistors.

### Relays, Switches, and Triacs

Any contact that opens an inductive circuit makes a spark, and a spark covers every frequency. A resistor and capacitor across the contact absorb it. A triac does the same in silicon each time it fires.

## Class D

Here the radio signal is on purpose. The switching node of the running example is a 90 V square wave at 400 kHz, with harmonics far into the FM band.

{{< circuit caption="Calculated: the outline of the harmonics of a 90 V, 400 kHz switching node, for three edge times." >}}
<svg viewBox="0 0 610 315" width="610" role="img" aria-label="Calculated upper outline of the harmonics of a 90 volt, 400 kilohertz switching node for three edge times. Slower edges have weaker harmonics at high frequency" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="70" y="18" text-anchor="start" fill="currentColor" stroke="none">Harmonics at the switching node</text>
<path d="M70 30.0H570" opacity="0.25"/>
<text x="64" y="34" text-anchor="end" fill="currentColor" stroke="none">100 V</text>
<path d="M70 66.7H570" opacity="0.25"/>
<text x="64" y="70.7" text-anchor="end" fill="currentColor" stroke="none">10 V</text>
<path d="M70 103.3H570" opacity="0.25"/>
<text x="64" y="107.3" text-anchor="end" fill="currentColor" stroke="none">1 V</text>
<path d="M70 140.0H570" opacity="0.25"/>
<text x="64" y="144" text-anchor="end" fill="currentColor" stroke="none">100 mV</text>
<path d="M70 176.7H570" opacity="0.25"/>
<text x="64" y="180.7" text-anchor="end" fill="currentColor" stroke="none">10 mV</text>
<path d="M70 213.3H570" opacity="0.25"/>
<text x="64" y="217.3" text-anchor="end" fill="currentColor" stroke="none">1 mV</text>
<path d="M70 250.0H570" opacity="0.25"/>
<text x="64" y="254" text-anchor="end" fill="currentColor" stroke="none">0.1 mV</text>
<path d="M139.2 30V250" opacity="0.25"/>
<text x="139.2" y="268" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text>
<path d="M313.1 30V250" opacity="0.25"/>
<text x="313.1" y="268" text-anchor="middle" fill="currentColor" stroke="none">10 MHz</text>
<path d="M487.0 30V250" opacity="0.25"/>
<text x="487" y="268" text-anchor="middle" fill="currentColor" stroke="none">100 MHz</text>
<polyline points="70.0,38.9 452.9,119.6 570.0,169.0" stroke="#dc2626" stroke-width="2"/>
<text x="90" y="292" text-anchor="start" fill="#dc2626" stroke="none">5 ns edges</text>
<polyline points="70.0,38.9 348.2,97.5 570.0,191.0" stroke="#2563eb" stroke-width="2"/>
<text x="240" y="292" text-anchor="start" fill="#2563eb" stroke="none">20 ns edges</text>
<polyline points="70.0,38.9 226.7,71.9 570.0,216.7" stroke="#16a34a" stroke-width="2"/>
<text x="400" y="292" text-anchor="start" fill="#16a34a" stroke="none">100 ns edges</text>
</svg>
{{< /circuit >}}

**The edges set the high frequencies, not the clock.** At 100 MHz, a 100 ns edge leaves 7 mV where a 5 ns edge leaves about 150 mV. The price of the slower edge is switching heat. The choice is one of the main compromises in [Class D]({{< relref "class-d-subsystems" >}}).

### Two Ways Out

**Along the wires, as a pair.** The output filter deals with this. The 400 kHz ripple goes out on one loudspeaker wire and back on the other, and their fields mostly cancel.

**On both wires at once.** This is **common-mode** current, and it is the difficult one. The switching node has capacitance to the heatsink. Through 50 pF (*assumed*), 90 V in 20 ns pushes **0.2 A**. That current finds its way home through the chassis, the mains cord, and the loudspeaker cable, all of them antennas.

It takes very little:

| Quantity | Value |
|----------|-------|
| United States limit for home equipment, 30 to 88 MHz | 100 µV/m at 3 m (*published*) |
| Radiated power that reaches it | About **3 nW** |
| Common-mode current in 1 m of cable at 50 MHz that reaches it | About **5 µA** |

An amplifier delivering 100 W to a loudspeaker can fail a test because of a few billionths of a watt.

### The Remedies, in Order

1. **Small loops** — see [PCB Design]({{< relref "pcb-design" >}}). Nothing later makes up for a bad layout.
2. **Edges no faster than needed.**
3. **A grounded shield, or a path back to the supply,** between the switch and the heatsink, so that the current stays local.
4. **The output filter close to the switches.**
5. **A common-mode choke** on the output or mains leads. Both wires pass through one core, so the music's fields cancel, and only the unwanted current meets the inductance.
6. **Spread-spectrum clocking** — the frequency wanders, by ±10% in one Texas Instruments part (*published*). The energy is the same. It is spread out, so no single frequency stands high.

A **ferrite bead** is a resistor that appears only at radio frequencies. On a signal lead it is nearly free. In a power lead it saturates with current, and in series with a loudspeaker it can add distortion.

## The Mains Filter

The Carver contains a complete example, drawn here in simplified form from its schematic:

{{< circuit caption="A mains filter with the Carver's values (published). X capacitor across the line, Y capacitors to the chassis." >}}
<svg viewBox="0 0 640 230" width="640" role="img" aria-label="Mains filter: from the plug and fuse, an X capacitor of 0.1 microfarad across the line and two Y capacitors of 3.3 nanofarads from each side to the chassis, then a choke and triac in series with the transformer, with an 18 ohm resistor and 0.1 microfarad capacitor across them" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M50 50H90M125 50H560V70M50 190H345M560 130V190H525"/><rect x="90" y="42" width="35" height="16"/>
<path d="M190 50V112M176 112H204M176 120H204M190 120V190" stroke="#2563eb"/>
<path d="M280 50V80M266 80H294M266 88H294M280 88V152M266 152H294M266 160H294M280 160V190M280 120H315V130M303 130H327M307 135H323M311 140H319" stroke="#dc2626"/>
<path d="M345 190q8 -14 16 0q8 -14 16 0q8 -14 16 0H440"/>
<rect x="440" y="176" width="85" height="28"/>
<path d="M345 190V150H385M425 150H455M455 140V160M462 140V160M462 150H540V190" stroke="#16a34a"/><rect x="385" y="143" width="40" height="14" stroke="#16a34a"/>
<rect x="530" y="70" width="60" height="60"/>
<g fill="currentColor" stroke="none"><circle cx="190" cy="50" r="3"/><circle cx="190" cy="190" r="3"/><circle cx="280" cy="50" r="3"/><circle cx="280" cy="190" r="3"/><circle cx="280" cy="120" r="3"/><circle cx="345" cy="190" r="3"/><circle cx="540" cy="190" r="3"/>
<text x="8" y="124">120 V</text><text x="8" y="54">Plug</text><text x="107" y="36" text-anchor="middle">Fuse</text><text x="482" y="194" text-anchor="middle">Triac</text><text x="369" y="212" text-anchor="middle">Choke</text><text x="560" y="97" text-anchor="middle">Trans-</text><text x="560" y="112" text-anchor="middle">former</text></g>
<g fill="#2563eb" stroke="none"><text x="168" y="104" text-anchor="end">X</text><text x="168" y="134" text-anchor="end">0.1 µF</text></g><g fill="#dc2626" stroke="none"><text x="260" y="88" text-anchor="end">Y 3.3 nF</text><text x="260" y="160" text-anchor="end">Y 3.3 nF</text><text x="333" y="138">Chassis</text></g><g fill="#16a34a" stroke="none"><text x="405" y="136" text-anchor="middle">18 Ω</text><text x="475" y="136">0.1 µF</text></g>
</svg>
{{< /circuit >}}

- **The X capacitor** shorts out noise between the two mains wires.
- **The Y capacitors** return common-mode noise to the chassis.
- **The choke** slows the triac's edge.
- **The resistor and capacitor** in series are a snubber.

Y capacitors have a side effect. They let a little 60 Hz current reach the chassis, about 0.15 mA here (*calculated*). In an amplifier with a two-prong plug, an unearthed chassis may read about 60 V on a sensitive meter, and can give a faint tingle. That can be normal. It can also be a real insulation fault, and only a proper leakage test tells them apart.

> **Hazard:** X and Y capacitors must be replaced with safety-rated types of the same class and value. A Y capacitor that shorts connects the chassis to the mains. In the Carver, these parts are drawn ahead of the power switch, so **they are live whenever the plug is in, even with the amplifier off.** An X capacitor can also hold a charge after unplugging.

## In the Other Two

**The Onkyo** (*published*, schematic; purposes *inferred*):

- **Input** — 1 kΩ and 68 pF. The corner is 2.3 MHz. It is a light filter, helped by the choke in the CD input.
- **Rectifier** — 51 Ω in series with 0.1 µF across the transformer winding. That is the green curve above.
- **Power switch** — 0.01 µF across its contacts.
- **Output** — the Zobel network sits after the coil, on the terminal side, where it also meets signals arriving on the cable.

**The Marantz** has the hardest task, with sensitive AM and FM tuners in the same box as the rectifiers. It uses 0.01 µF across the winding that feeds its low-voltage supply. The board drawings in its manual show large areas of copper on the tuner boards.

**The Carver's** low-voltage rectifiers have plain 0.01 µF capacitors, like the blue curve.

## Shielding

A metal box works well at radio frequencies, provided the holes are small. **The length of a gap matters, not its area.** A narrow slot leaks as much as a wide one of the same length. Many screws along a seam are therefore better than a few, and paint under a joint defeats it.

Any wire that passes through the wall undoes the shield unless it is filtered *at* the wall.

## What the Rules Ask

In the United States, home equipment that generates radio frequencies must meet two limits (*published*, 47 CFR 15.107 and 15.109):

| Path | Frequencies | Limit |
|------|-------------|-------|
| Conducted, on the mains lead | 0.15 to 30 MHz | Average as low as 46 dBµV, or 0.2 mV |
| Radiated, at 3 m | 30 to 88 MHz | 100 µV/m |
| | 88 to 216 MHz | 150 µV/m |
| | 216 to 960 MHz | 200 µV/m |

Which rules cover a given product is a question for a test laboratory. Many other countries also test immunity. For a one-off amplifier, a simple aim is more useful: a radio on the same shelf should work.

## Finding the Source

**Noise getting in:**

1. **Identify the sound.** Speech or music is a broadcast. A rhythmic buzz is a phone. A tick is a switch or thermostat.
2. **Unplug the inputs**, with the power off, and fit shorting plugs. If it stops, the input cable is the antenna.
3. **Unplug the loudspeaker cable** and use short leads to a small loudspeaker. If it stops, the output was the door.
4. **Clip a ferrite core** over one cable at a time. Several turns through it work much better than one.

**Noise getting out:**

1. **Carry a battery AM radio** around the amplifier, tuned between stations. It is a fine detector, and costs nothing.
2. **Switch the amplifier off** to confirm the source.
3. **Compare idle with playing.** Oscillation often changes with the signal.
4. **Look at the output on an oscilloscope** at its full bandwidth.

A small loop on the end of a scope lead makes a near-field probe, which finds the loudest part of a board without touching it.

> **Hazard:** The loop must be insulated. Near an open amplifier, a bare loop is a wire looking for a short circuit.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Radio station heard at any volume setting | Pickup at the output or power amplifier input | Repeat with the loudspeaker cable removed |
| Radio heard, and it follows the volume control | Pickup at the source or its cable | Repeat with inputs shorted |
| Began after a repair | Input capacitor left out, or a shield ground moved | Compare with the good channel |
| Began after years of use | A corroded joint acts as a diode, or a dry ground | Resistance of sockets and chassis joints |
| Buzz on AM radio, 120 Hz | Rectifier ringing | Winding voltage, with an isolated or differential probe |
| Hash on radio from a linear amplifier | Oscillation | Output at full bandwidth, with and without load |
| Click when a refrigerator switches | A mains spike entering | Whether a mains filter changes it |

A symptom suggests where to measure. It is not a diagnosis.

*Continues in [Protection Circuits]({{< relref "protection-circuits" >}}).*

## Sources

- Texas Instruments, [*EMI Rejection Ratio of Operational Amplifiers*](https://www.ti.com/lit/an/sboa128a/sboa128a.pdf), SBOA128A, and [*A Specification for EMI Hardened Operational Amplifiers*](https://www.ti.com/lit/an/snoa497b/snoa497b.pdf), SNOA497B, on rectification
- Texas Instruments, [*TPA3140D2 Design Considerations for EMC*](https://www.ti.com/lit/an/sloa216/sloa216.pdf), SLOA216, on Class D, ferrite beads, and spread spectrum
- Rane, [*Sound System Interconnection*](https://www.ranecommercial.com/legacy/pdf/ranenotes/Sound_System_Interconnection.pdf), RaneNote 110, on shields
- United States, [47 CFR 15.107](https://www.ecfr.gov/current/title-47/section-15.107) and [15.109](https://www.ecfr.gov/current/title-47/section-15.109), read December 2026
- *Carver M-500t Service Manual*, pages 9 and 14; *Onkyo Service Manual, Model A-8170*, schematic
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document
- Further reading, not yet reviewed for this page: Mark Johnson, [article in *Linear Audio*](https://linearaudio.net/node/516) on rectifier ringing; Rod Elliott, [*Power Supply Snubbers*](https://sound-au.com/articles/psu-snubber.htm); Henry Ott, *Electromagnetic Compatibility Engineering*
