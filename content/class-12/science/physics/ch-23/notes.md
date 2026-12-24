# Practical · I–V curve of a p–n junction diode

A resistor treats both directions alike. A [[diode]] does not: one way it is almost a wire, the other way almost a gap. This page covers Experiment 9 of Section B in the 2026–27 list, where you plot that difference: the I–V characteristic curve of a [[p–n junction|p-n-junction]] in [[forward bias|forward-bias]] and in [[reverse bias|reverse-bias]].

:::tip You need from earlier
- **[[Depletion layer|depletion-layer]] and [[barrier potential|barrier-potential]]:** what forms at a p–n junction (Ch 14).
- **Majority and minority carriers** (Ch 14).
- **Ammeter in series, voltmeter in parallel** (Class 10 Science).
- **Slope of a graph:** here $\Delta I/\Delta V=1/r$ (the V–I practical, Ch 15).
:::

## Forward bias: the circuit

**Aim.** To draw the I–V characteristic curve for a p–n junction diode in forward and reverse bias.

**Apparatus.** A p–n junction diode (for example 1N4007 silicon, or OA79 germanium), variable d.c. supply 0–12 V, a series resistor, voltmeter, milliammeter, microammeter, plug key, connecting wires, sandpaper.

In forward bias the **p side is joined to +** and the n side to −. The supply pushes against the barrier. While the voltage is small, few carriers can cross. Once it is close to the barrier potential, the current shoots up.

```ng-figure
id: diode-forward
title: Forward bias circuit
svg:
<svg viewBox="0 0 360 214" role="img" aria-label="Forward bias circuit: variable supply, key, resistor, milliammeter and diode in series, voltmeter in parallel" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,64L40,176L140,176"/><path d="M140,164L140,188"/><path stroke-width="3" d="M147,170L147,182"/><path d="M156,164L156,188"/><path stroke-width="3" d="M163,170L163,182"/><path d="M147,176L156,176"/><path d="M130,192L172,158"/><path fill="currentColor" stroke="none" d="M176.7,154.2L170.5,163.8L166,158.2Z"/><path d="M163,176L232,176"/><path d="M240,168A8,8 0 0 0 240,184ZM252,168A8,8 0 0 1 252,184Z"/><path d="M260,176L326,176L326,64"/><path d="M40,64L66,64"/><path stroke-width="1.8" d="M66,64L69.8,57L77.5,71L85.2,57L92.8,71L100.5,57L108.2,71L112,64"/><path d="M112,64L138,64"/><circle cx="152" cy="64" r="14"/><text x="152" y="68.5" text-anchor="middle" fill="currentColor" stroke="none">mA</text><path d="M166,64L241,64"/><path stroke="#E0B400" stroke-width="2.2" d="M241,55V73L259,64Z"/><path stroke="#E0B400" stroke-width="2.8" d="M259,54L259,74"/><path d="M259,64L326,64"/><path d="M200,64L200,116L236,116"/><circle cx="250" cy="116" r="14"/><text x="250" y="120.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M264,116L300,116L300,64"/><circle cx="200" cy="64" r="2.8" fill="currentColor" stroke="none"/><circle cx="300" cy="64" r="2.8" fill="currentColor" stroke="none"/><text x="89" y="48" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="228" y="48" text-anchor="middle" fill="currentColor" stroke="none">p</text><text x="272" y="48" text-anchor="middle" fill="currentColor" stroke="none">n</text><text x="126" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="176" y="170" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="152" y="208" text-anchor="middle" fill="currentColor" stroke="none">supply 0–12 V</text><text x="246" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text></svg>
caption: p side to +. The milliammeter is in series; the voltmeter is across the diode alone.
part: 250, 88 | Diode | The triangle points from p to n, the way the current flows.
part: 89, 88 | Series resistor R | Limits the current and saves the diode.
part: 152, 92 | Milliammeter | In series; forward current is in milliamperes.
part: 280, 132 | Voltmeter | Across the diode only.
part: 86, 176 | Variable supply | Raised slowly from zero.
```

```ng-draw
id: draw-diode-forward
title: Draw the forward bias circuit
svg: ref: notes#diode-forward
time: 4
```

:::tip Read the diode itself
The **ring** on the body of a diode marks the n side (the cathode). In forward bias the ring goes towards the − terminal.
:::

```ng-numerical
id: dv-series-resistor
title: What the resistor does
question: The supply gives {{E:1}} V, the diode takes {{V:2}} V and the series resistor is {{R}} Ω. Find the current in milliamperes.
var: E | 1.5 | 4 | 0.5
var: V | 0.68 | 0.76 | 0.02
var: R | 50 | 150 | 10
answer: (E-V)/R*1000
unit: mA
dp: 1
tol: 2
step: Voltage across the resistor $={{E:1}}-{{V:2}}={{E-V:2}}$ V
step: $I=\dfrac{ {{E-V:2}} }{ {{R}} }$ A $=$ **{{(E-V)/R*1000:1}} mA**
```

**In one breath:** p to +, n to −, a resistor to limit the current, the milliammeter in series and the voltmeter across the diode alone.

## Reverse bias: two changes

Turn the diode round, so that **p is joined to −**. The supply now pulls the carriers away from the junction and the depletion layer widens. Only the few [[minority carriers|minority-carrier]], set free by heat, get across. The current is so small that a milliammeter shows nothing, so change to a **microammeter**.

```ng-figure
id: diode-reverse
title: Reverse bias circuit
svg:
<svg viewBox="0 0 360 214" role="img" aria-label="Reverse bias circuit: variable supply, key, resistor, microammeter and diode in series, voltmeter in parallel" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,64L40,176L140,176"/><path stroke-width="3" d="M140,170L140,182"/><path d="M147,164L147,188"/><path stroke-width="3" d="M156,170L156,182"/><path d="M163,164L163,188"/><path d="M147,176L156,176"/><path d="M130,192L172,158"/><path fill="currentColor" stroke="none" d="M176.7,154.2L170.5,163.8L166,158.2Z"/><path d="M163,176L232,176"/><path d="M240,168A8,8 0 0 0 240,184ZM252,168A8,8 0 0 1 252,184Z"/><path d="M260,176L326,176L326,64"/><path d="M40,64L66,64"/><path stroke-width="1.8" d="M66,64L69.8,57L77.5,71L85.2,57L92.8,71L100.5,57L108.2,71L112,64"/><path d="M112,64L138,64"/><circle cx="152" cy="64" r="14"/><text x="152" y="68.5" text-anchor="middle" fill="currentColor" stroke="none">µA</text><path d="M166,64L241,64"/><path stroke="#E0B400" stroke-width="2.8" d="M241,54L241,74"/><path stroke="#E0B400" stroke-width="2.2" d="M259,55V73L241,64Z"/><path d="M259,64L326,64"/><path d="M124,64L124,116L198,116"/><circle cx="212" cy="116" r="14"/><text x="212" y="120.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M226,116L300,116L300,64"/><circle cx="124" cy="64" r="2.8" fill="currentColor" stroke="none"/><circle cx="300" cy="64" r="2.8" fill="currentColor" stroke="none"/><text x="89" y="48" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="228" y="48" text-anchor="middle" fill="currentColor" stroke="none">n</text><text x="272" y="48" text-anchor="middle" fill="currentColor" stroke="none">p</text><text x="126" y="170" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="176" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="152" y="208" text-anchor="middle" fill="currentColor" stroke="none">supply 0–12 V</text><text x="246" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text></svg>
caption: p side to −. The meter is now a microammeter, and the voltmeter stands across the diode and the microammeter together.
part: 250, 88 | Diode, turned round | The triangle points against the supply.
part: 152, 92 | Microammeter | Reads millionths of an ampere.
part: 236, 132 | Voltmeter | Outside the microammeter, so its own current is not counted.
```

**Why move the voltmeter?** A voltmeter draws a little current of its own, often more than the reverse current of the diode. If the microammeter carried both, its reading would be wrong. The small voltage across the microammeter does not matter against several volts. If your laboratory uses another connection, draw what you used.

```ng-fill
id: dv-two-circuits
title: What changes, what stays?
cols: In the circuit | Forward → reverse
row: p side joined to | [[+ → −]]
row: Current meter | [[mA → µA]]
row: Voltage steps | [[0.1 V or less → about 1 V]]
row: Series resistor | [[stays in both]]
```

**In one breath:** Reverse bias: p to −, microammeter instead of milliammeter, bigger voltage steps; only minority carriers cross.

## Procedure

```ng-steps
id: dv-procedure
title: The diode experiment, step by step
step: Clean the wire ends and the diode leads. Note the **range and least count** of each meter and the diode's **maximum current**.
step: Connect the **forward** circuit, supply at zero. Close the key.
step: Raise the voltage in steps of 0.1 V. Read V and I, even while I is still zero.
step: When the current starts to rise, use **smaller steps**, 0.02 V or as fine as you can.
step: **Stop** well below the maximum current. Bring the supply back to zero.
step: Turn the diode round, change to the **microammeter** and connect the voltmeter for reverse bias.
step: Raise the reverse voltage in steps of 1 to 2 V. **Never** go near the maximum reverse voltage of the diode.
```

```ng-explain
id: dv-small-steps
prompt: Why must the voltage steps be much smaller near the bend of the forward curve? Three lines.
lines: 3
answer: Beyond the bend the current grows many times over for a rise of a tenth of a volt. With large steps there would be almost no points on the steep part, and the current could jump past the safe limit and overheat the diode.
```

**In one breath:** Start from zero, small steps at the bend, stop below the safe current; then turn the diode round, change the meter and go in volts.

## Readings and graph

The numbers are **sample readings**, made up to show the working. They come from two diodes: silicon forward and germanium reverse, because the reverse current of silicon is too small for most school meters.

**Sample readings, forward (silicon)**

| V (volt) | I (mA) |
|---|---|
| 0 to 0.50 | 0 |
| 0.60 | 1 |
| 0.65 | 3 |
| 0.70 | 8 |
| 0.72 | 12 |
| 0.74 | 18 |
| 0.76 | 28 |
| 0.78 | 42 |
| 0.80 | 64 |

**Sample readings, reverse (germanium)**

| V (volt) | I (µA) |
|---|---|
| −1 | 4.0 |
| −2 | 5.0 |
| −4 | 6.0 |
| −6 | 6.5 |
| −8 | 7.0 |
| −10 | 7.0 |

```ng-figure
id: diode-iv
title: I–V characteristic curve (sample readings)
svg:
<svg viewBox="0 0 360 292" role="img" aria-label="Current voltage graph of a diode: almost no current until about 0.7 volt, then a steep rise; tiny constant reverse current" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,196L346,196"/><path fill="currentColor" stroke="none" d="M352,196L341.2,199.6L341.2,192.4Z"/><path d="M150,284L150,18"/><path fill="currentColor" stroke="none" d="M150,12L153.6,22.8L146.4,22.8Z"/><path d="M190,193L190,199"/><text x="190" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.2</text><path d="M230,193L230,199"/><text x="230" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.4</text><path d="M270,193L270,199"/><text x="270" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.6</text><path d="M310,193L310,199"/><text x="310" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.8</text><path d="M147,146L153,146"/><text x="142" y="150" text-anchor="end" fill="currentColor" stroke="none">20</text><path d="M147,96L153,96"/><text x="142" y="100" text-anchor="end" fill="currentColor" stroke="none">40</text><path d="M147,46L153,46"/><text x="142" y="50" text-anchor="end" fill="currentColor" stroke="none">60</text><path class="u" stroke-width="2.4" d="M150,196L250,195.4C274,193.5 286,186 294,166S307,81 310,36"/><circle cx="270" cy="193.5" r="2.8" fill="currentColor" stroke="none"/><circle cx="280" cy="188.5" r="2.8" fill="currentColor" stroke="none"/><circle cx="290" cy="176" r="2.8" fill="currentColor" stroke="none"/><circle cx="294" cy="166" r="2.8" fill="currentColor" stroke="none"/><circle cx="298" cy="151" r="2.8" fill="currentColor" stroke="none"/><circle cx="302" cy="126" r="2.8" fill="currentColor" stroke="none"/><circle cx="306" cy="91" r="2.8" fill="currentColor" stroke="none"/><circle cx="310" cy="36" r="2.8" fill="currentColor" stroke="none"/><path class="u" stroke-width="2.4" d="M150,196C146,214 142,224 128,226S84,236.2 40,238"/><circle cx="139" cy="220" r="2.8" fill="currentColor" stroke="none"/><circle cx="128" cy="226" r="2.8" fill="currentColor" stroke="none"/><circle cx="106" cy="232" r="2.8" fill="currentColor" stroke="none"/><circle cx="84" cy="235" r="2.8" fill="currentColor" stroke="none"/><circle cx="62" cy="238" r="2.8" fill="currentColor" stroke="none"/><circle cx="40" cy="238" r="2.8" fill="currentColor" stroke="none"/><path d="M95,193L95,199"/><text x="95" y="187" text-anchor="middle" fill="currentColor" stroke="none">−5</text><path d="M40,193L40,199"/><text x="40" y="187" text-anchor="middle" fill="currentColor" stroke="none">−10</text><path stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4" d="M296,196L309,46"/><text x="158" y="20" text-anchor="start" fill="currentColor" stroke="none">I forward (mA)</text><text x="340" y="230" text-anchor="end" fill="currentColor" stroke="none">V (volt)</text><text x="158" y="280" text-anchor="start" fill="currentColor" stroke="none">I reverse (µA)</text></svg>
caption: Right: forward current in milliamperes. Left: reverse current in microamperes. The scales on the two sides are different.
part: 240, 172 | Almost no current | The barrier is not yet overcome.
part: 288, 84 | Steep rise | A tiny rise in V gives a large rise in I.
part: 330, 170 | Knee | The steep part, run back, cuts the V-axis at about 0.73 V.
part: 76, 262 | Reverse current | Small and nearly constant.
```

```ng-draw
id: draw-diode-iv
title: Plot the I–V curve
svg: ref: notes#diode-iv
time: 8
```

:::tip Label both scales
Forward: volts in tenths, current in **mA**. Reverse: whole volts, current in **µA**. Write the unit on each half-axis, or the graph says the reverse current is as large as the forward one.
:::

**The knee.** The forward voltage at which the current starts to rise quickly is the [[knee voltage|knee-voltage]], also called threshold or cut-in voltage. Run the steep, nearly straight part back to the V-axis and read it there. It is about 0.7 V for silicon and 0.2 to 0.3 V for germanium.

```ng-graph
id: dv-living-curve
title: Silicon and germanium, forward
x: V (volt) | 0 | 1
y: I (mA) | 0 | 60
curve: I | min(200, k*(exp(x/0.048)-1)/1000000)
slider: k | leakage $I_0$ (nA) | 3 | 3000 | 1 | 4
preset: Silicon (small leakage) | k=4
preset: Leakier diode | k=300
note: The diode that leaks more in reverse opens earlier in forward. That is why germanium has the lower knee. (A simple model, not a measured curve.)
```

**In one breath:** Forward: flat, then steep after the knee near 0.7 V for silicon; reverse: a tiny, steady current; two different scales on one graph.

## Calculation and result

The curve is not a straight line, so a diode has no single resistance. At a chosen point the useful quantity is the [[dynamic resistance|dynamic-resistance]].

:::formula Dynamic resistance of a diode
$$r_d=\frac{\Delta V}{\Delta I}$$

Take a small step on the steep part. Change mA to A.
:::

:::skeleton Worked calculation (sample readings, forward)
**From the table:** V rises from 0.76 V to 0.78 V while I rises from 28 mA to 42 mA

$$\begin{aligned}r_d&=\frac{0.02}{14\times10^{-3}}\\&=\boxed{1.4\ \Omega}\end{aligned}$$

**Reverse, −2 V to −8 V:** $\Delta I=2.0\ \mu\text{A}$

$$\begin{aligned}r&=\frac{6}{2.0\times10^{-6}}\\&=\boxed{3\ \text{M}\Omega}\end{aligned}$$
:::

**Result.** The I–V curve of the diode is not a straight line, so a diode does not obey Ohm's law. The knee voltage of the silicon diode is about 0.7 V, and the reverse current of the germanium diode is about 7 µA *(sample readings)*.

```ng-numerical
id: dv-dynamic
title: Dynamic resistance from two points
question: On the steep part, a rise of {{v:2}} V raises the current from {{i}} mA to {{i+d}} mA. Find the dynamic resistance.
var: v | 0.02 | 0.05 | 0.01
var: i | 15 | 30 | 1
var: d | 8 | 24 | 2
answer: v/(d/1000)
unit: Ω
dp: 2
tol: 2
step: $\Delta I={{i+d}}-{{i}}={{d}}$ mA $={{d/1000:3}}$ A
step: $r_d=\dfrac{ {{v:2}} }{ {{d/1000:3}} }=$ **{{v/(d/1000):2}} Ω**
```

**In one breath:** Dynamic resistance is ΔV/ΔI at a point: about an ohm in forward bias, millions of ohms in reverse.

## Precautions and errors

1. Keep the **series resistor** in the circuit always.
2. Stay below the maximum forward current and the maximum reverse voltage of the diode.
3. Raise the voltage slowly, from zero, and take more readings near the knee.
4. Check the p side and the n side before closing the key.
5. Open the key between readings, so that the junction stays at room temperature.
6. Correct the zero error of each meter.

**Sources of error.** The junction warms up and its curve shifts; the voltmeter draws some current; loose or oxidised contacts add resistance.

<aside class="side-note"><b>Side note:</b> A diode feels heat. At a fixed small current, the forward voltage of a silicon junction falls by about 2 mV for each degree of warming. That is a nuisance here, but it also makes a thermometer: many electronic temperature sensors read a junction in this way.</aside>

```ng-numerical
id: dv-temperature
title: The junction as a thermometer
question: At a steady small current a silicon junction reads 0.650 V at 25 °C. Its voltage falls 2 mV for each °C. What is the temperature when it reads {{v:3}} V?
var: v | 0.610 | 0.640 | 0.002
answer: 25+(0.650-v)/0.002
unit: °C
dp: 0
tol: 1
step: Fall in voltage $=0.650-{{v:3}}={{0.650-v:3}}$ V $={{(0.650-v)*1000:0}}$ mV
step: Rise in temperature $=\dfrac{ {{(0.650-v)*1000:0}} }{2}={{(0.650-v)/0.002:0}}$ °C, so $T=$ **{{25+(0.650-v)/0.002:0}} °C**
```

```ng-mnemonic
id: dv-ppnn
title: Which way is forward?
trick: **P to Plus, N to Negative**
meaning: Forward bias: **p** side to **plus**, **n** side to **negative**. Anything else is reverse.
prompt: How is a diode connected to the supply in forward bias?
```

```ng-mnemonic
id: dv-milli-micro
title: Which meter?
trick: **Forward: Milli. Reverse: Micro.** (The bigger flow gets the bigger unit.)
meaning: Forward current is in mA; reverse current is about a thousand times smaller, in µA.
prompt: Which meter is used in forward bias and which in reverse bias of a diode?
```

**In one breath:** Resistor always in, slow steps, safe limits, p and n checked, key open between readings.
