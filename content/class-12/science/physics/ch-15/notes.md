# Practical · Resistivity of a wire from a V–I graph

How do you measure something you cannot see, the material's own opposition to current? You take a wire you can measure (its length and its thickness), find its resistance from the slope of a graph, and work back to the [[resistivity]]. This is Experiment 1 of Section A in the 2026–27 list, and you do it for **two or three wires**.

:::tip You need from earlier
- **[[Ohm's law|ohms-law]]:** $V=IR$ while the temperature stays the same (Ch 3).
- **Resistance of a wire:** $R=\rho L/A$ (Ch 3).
- **Screw gauge:** pitch, [[least count|least-count]], [[zero error|zero-error]] (Class 11 practicals).
- **Slope of a straight line:** rise ÷ run (Class 9 Maths).
:::

:::tip How the 30 marks are split
Two experiments, one from each section, 7 + 7 · practical record 5 · one activity 3 · investigatory project 3 · viva 5. The record needs at least 8 experiments (4 from each section), 6 activities (3 from each) and the project report. Follow your own school's record format.
:::

## Aim, idea and circuit

**Aim.** To determine the resistivity of two or three wires by plotting a graph of [[potential difference|potential-difference]] against current.

**Idea.** Change the current through the wire in steps and read the potential difference each time. For a metal wire at a steady temperature the points lie on a straight line through the origin. With $V$ on the y-axis, the slope is the resistance $R$. Then the wire's length $L$ and diameter $d$ give the resistivity.

:::formula Resistivity from the graph
$$\begin{aligned}R&=\frac{\Delta V}{\Delta I}\\[4pt]\rho&=\frac{RA}{L}=\frac{\pi d^2R}{4L}\end{aligned}$$

SI unit: Ω m. $d$ and $L$ must be in metres.
:::

```ng-figure
id: vi-circuit
title: Circuit for the V–I graph
svg:
<svg viewBox="0 0 340 212" role="img" aria-label="Circuit for the V–I graph: cell, key, rheostat, ammeter and test wire in series, voltmeter across the wire" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,130L30,40L66,40"/><path d="M66,40L72,40"/><path d="M72,29L72,51"/><path stroke-width="2.8" d="M77,35L77,45"/><path d="M83,29L83,51"/><path stroke-width="2.8" d="M88,35L88,45"/><path d="M88,40L94,40"/><path d="M94,40L146,40"/><path d="M154,32A8,8 0 0 0 154,48ZM166,32A8,8 0 0 1 166,48Z"/><path d="M174,40L220,40"/><path d="M220,40L225.0,33L235.0,47L245.0,33L255.0,47L265.0,33L275.0,47L280,40"/><path d="M232,64L262,30"/><path d="M262,30L255.6,32.9L259.9,36.7Z" fill="currentColor" stroke="none"/><path d="M280,40L310,40L310,130"/><path d="M30,130L77,130"/><circle cx="90" cy="130" r="13"/><text x="90" y="134.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M103,130L170,130"/><path stroke="#E0B400" stroke-width="2.4" d="M170,130L176.7,123L190.0,137L203.3,123L216.7,137L230.0,123L243.3,137L250,130"/><path d="M250,130L310,130"/><circle cx="160" cy="130" r="2.6" fill="currentColor" stroke="none"/><circle cx="260" cy="130" r="2.6" fill="currentColor" stroke="none"/><path d="M160,130L160,185L197,185"/><circle cx="210" cy="185" r="13"/><text x="210" y="189.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M223,185L260,185L260,130"/><text x="80" y="20" text-anchor="middle" fill="currentColor" stroke="none">cell</text><text x="160" y="20" text-anchor="middle" fill="currentColor" stroke="none">key K</text><text x="250" y="20" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text><text x="210" y="112" text-anchor="middle" fill="currentColor" stroke="none">test wire</text><text x="70" y="115" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="110" y="115" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="188" y="178" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="232" y="178" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="62" y="32" text-anchor="middle" fill="currentColor" stroke="none">+</text></svg>
caption: Cell, key, rheostat, ammeter and test wire in one loop; the voltmeter sits across the test wire alone.
part: 44, 130 | Ammeter | In series: the whole current passes through it.
part: 260, 162 | Voltmeter | In parallel with the test wire only.
part: 297, 40 | Rheostat | Its slider changes the current in steps.
part: 210, 152 | Test wire | Its length L is measured between the voltmeter contacts.
part: 160, 64 | Key | Closed only while taking a reading.
```

```ng-draw
id: draw-vi-circuit
title: Draw the V–I circuit
svg: ref: notes#vi-circuit
time: 4
```

The **[[rheostat]]** changes the current. The **[[ammeter]]** is in series, so the whole current passes through it. The **[[voltmeter]]** is in parallel with the test wire only. In both meters the current must enter at the terminal marked +.

```ng-fill
id: vi-wrong-connection
title: Connected wrongly: what would you see?
cols: The mistake | What happens
row: Voltmeter in series with the wire | [[almost no current: its resistance is very large]]
row: Ammeter in parallel with the wire | [[a very large current through the ammeter; it can burn out]]
row: + and − of a meter exchanged | [[the pointer pushes back below zero]]
row: Rheostat connected at its two fixed ends only | [[moving the slider changes nothing]]
```

**In one breath:** Pass a changing current through the wire, read V and I, plot V against I; the slope is R. Ammeter in series, voltmeter in parallel, rheostat to vary the current.

## The diameter comes first

Resistivity depends on $d^2$, so the diameter is the reading that matters most. Use a [[screw gauge|screw-gauge]] with a least count of 0.01 mm.

1. Close the jaws gently with the ratchet and note the **zero error**, with its sign.
2. Hold the bare wire between the jaws. Read the main scale, then the circular scale.
3. Read again at right angles at the same place, because a wire is rarely perfectly round.
4. Repeat at three places along the wire and take the mean.

:::formula Screw gauge reading
$$\begin{aligned}&\text{reading}=\text{main scale}\\&\quad+\,n\times\text{least count}\\&\text{diameter}=\text{reading}\\&\quad-\,\text{zero error (with sign)}\end{aligned}$$
:::

```ng-numerical
id: vi-screw-gauge
title: Read the screw gauge
question: The main scale shows 0 mm, division {{n}} of the circular scale is on the line, and the least count is 0.01 mm. With the jaws closed the gauge reads +{{z/100:2}} mm. Find the true diameter.
var: n | 25 | 48 | 1
var: z | 1 | 4 | 1
answer: n*0.01-z*0.01
unit: mm
dp: 2
tol: 1
step: Observed reading $=0+{{n}}\times0.01={{n*0.01:2}}$ mm.
step: Zero error is positive, so subtract it: $d={{n*0.01:2}}-{{z*0.01:2}}=$ **{{n*0.01-z*0.01:2}} mm**.
```

**In one breath:** Measure the diameter with a screw gauge, in two directions at right angles, at several places; subtract the zero error with its sign.

## Procedure

```ng-steps
id: vi-procedure
title: The V–I experiment, step by step
step: **Clean** the ends of the connecting wires with sandpaper and stretch the test wire straight, without kinks.
step: **Connect** the circuit from your diagram with the key open. Note the least count and any zero error of both meters.
step: Set the rheostat for the **smallest current**, then close the key.
step: Read **V and I**. Open the key at once, so that the wire does not warm up.
step: Move the slider a little and repeat for **at least five** pairs of readings.
step: Measure the **length L** between the two points where the voltmeter is connected, not the whole wire.
step: Repeat everything with the **second wire**.
```

```ng-video
id: video-ohms-law
title: Ohm's Law - MeitY OLabs
youtube: https://www.youtube.com/watch?v=OU-VWe8kErM
channel: amritacreate
note: Watch where each meter is connected. Then draw the circuit from memory and mark the + terminals.
```

```ng-explain
id: vi-why-open-key
prompt: The examiner asks: "Why did you open the key after every reading?" Answer in three lines.
lines: 3
answer: The current heats the wire. The resistance of a metal rises with temperature, so later points would lie above the line and the slope would no longer be one resistance. Opening the key keeps the wire near room temperature, which Ohm's law needs.
```

**In one breath:** Smallest current first, read V and I, open the key, change the rheostat, five times or more; measure L only between the voltmeter's contacts.

## Observations and graph

Rule this table on paper before you touch the circuit. The numbers are **sample readings**, made up to show the working. Never copy them into your record.

**Sample readings, wire 1 (nichrome):** L = 50.0 cm, corrected d = 0.32 mm

| No. | V (volt) | I (ampere) |
|---|---|---|
| 1 | 0.70 | 0.10 |
| 2 | 1.05 | 0.15 |
| 3 | 1.35 | 0.20 |
| 4 | 1.75 | 0.25 |
| 5 | 2.05 | 0.30 |

**Sample readings, wire 2 ([[constantan]]):** L = 100.0 cm, corrected d = 0.38 mm

| No. | V (volt) | I (ampere) |
|---|---|---|
| 1 | 0.45 | 0.10 |
| 2 | 0.85 | 0.20 |
| 3 | 1.30 | 0.30 |
| 4 | 1.75 | 0.40 |
| 5 | 2.15 | 0.50 |

```ng-figure
id: vi-graph
title: V–I graph of the two sample wires
svg:
<svg viewBox="0 0 345 236" role="img" aria-label="Graph of potential difference against current: two straight lines through the origin, the nichrome line steeper than the constantan line" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50,195L325,195"/><path d="M325,195L318.6,192.1L318.6,197.9Z" fill="currentColor" stroke="none"/><path d="M50,195L50,18"/><path d="M50,18L47.1,24.4L52.9,24.4Z" fill="currentColor" stroke="none"/><path d="M100.0,195L100.0,199"/><text x="100.0" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.1</text><path d="M150.0,195L150.0,199"/><text x="150.0" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.2</text><path d="M200.0,195L200.0,199"/><text x="200.0" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.3</text><path d="M250.0,195L250.0,199"/><text x="250.0" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.4</text><path d="M300.0,195L300.0,199"/><text x="300.0" y="213" text-anchor="middle" fill="currentColor" stroke="none">0.5</text><path d="M46,157.5L50,157.5"/><text x="42" y="161.5" text-anchor="end" fill="currentColor" stroke="none">0.5</text><path d="M46,120L50,120"/><text x="42" y="124" text-anchor="end" fill="currentColor" stroke="none">1.0</text><path d="M46,82.5L50,82.5"/><text x="42" y="86.5" text-anchor="end" fill="currentColor" stroke="none">1.5</text><path d="M46,45L50,45"/><text x="42" y="49" text-anchor="end" fill="currentColor" stroke="none">2.0</text><path stroke="#E0B400" stroke-width="2.4" d="M50,195L208,32.0"/><path class="u" stroke-width="2.2" d="M50,195L315,24.1"/><circle cx="100" cy="142.5" r="3" fill="currentColor" stroke="none"/><circle cx="125" cy="116.2" r="3" fill="currentColor" stroke="none"/><circle cx="150" cy="93.8" r="3" fill="currentColor" stroke="none"/><circle cx="175" cy="63.8" r="3" fill="currentColor" stroke="none"/><circle cx="200" cy="41.2" r="3" fill="currentColor" stroke="none"/><circle cx="100" cy="161.2" r="3" class="uf" stroke="none"/><circle cx="150" cy="131.2" r="3" class="uf" stroke="none"/><circle cx="200" cy="97.5" r="3" class="uf" stroke="none"/><circle cx="250" cy="63.8" r="3" class="uf" stroke="none"/><circle cx="300" cy="33.8" r="3" class="uf" stroke="none"/><path stroke-dasharray="4 4" d="M250.0,130.5L250.0,66.0"/><path stroke-dasharray="4 4" d="M150.0,130.5L250.0,130.5"/><text x="200" y="148" text-anchor="middle" fill="currentColor" stroke="none">ΔI</text><text x="256" y="108" text-anchor="start" fill="currentColor" stroke="none">ΔV</text><text x="66" y="16" text-anchor="start" fill="currentColor" stroke="none">V (volt)</text><text x="332" y="230" text-anchor="end" fill="currentColor" stroke="none">I (ampere)</text><text x="150" y="44" text-anchor="end" fill="currentColor" stroke="none">nichrome</text><text x="322" y="72" text-anchor="end" fill="currentColor" stroke="none">constantan</text></svg>
caption: Both lines pass through the origin; the steeper line belongs to the wire with the larger resistance.
part: 170, 71 | Nichrome line | Slope 6.9 Ω: this piece has the larger resistance.
part: 280, 47 | Constantan line | Slope 4.3 Ω.
part: 225, 131 | Slope triangle | Two far-apart points on the line, never two readings.
```

```ng-draw
id: draw-vi-graph
title: Plot both lines
svg: ref: notes#vi-graph
time: 6
```

Draw **one straight line** that passes as close as possible to all the points: the [[best-fit line|best-fit-line]]. Do not join dot to dot. Take the slope from two points **on the line**, far apart, and show the triangle on the graph.

:::tip Which way up is your graph?
With $V$ on the y-axis the slope is $R$. If you put $I$ on the y-axis, the slope is $1/R$. Write the axes before you write "slope = R".
:::

```ng-graph
id: vi-living-graph
title: What tilts the line?
x: I (A) | 0 | 0.5
y: V (V) | 0 | 4
curve: V | x*r*0.01*L*0.01/(3.1416*d*d/4)
slider: r | $\rho$ ($10^{-8}$ Ω m) | 40 | 120 | 5 | 110
slider: L | $L$ (cm) | 20 | 100 | 10 | 50
slider: d | $d$ (mm) | 0.3 | 0.6 | 0.02 | 0.4
preset: Constantan | r=50, L=50, d=0.4
preset: Nichrome | r=110, L=50, d=0.4
preset: Thin wire | r=50, L=50, d=0.3
note: Longer wire: steeper. Thicker wire: flatter, and by the square of $d$. The material changes $\rho$; the slope changes with all three.
```

**In one breath:** Five pairs of readings, V on the y-axis, one best-fit line through the origin, and the slope from a large triangle on the line.

## Calculation and result

:::skeleton Worked calculation (sample readings, nichrome)
**From the graph:** $\Delta V=2.07$ V for $\Delta I=0.30$ A

$$\begin{aligned}R&=\frac{2.07}{0.30}\\&=6.9\ \Omega\end{aligned}$$

**Area:** $d=0.32\times10^{-3}$ m

$$\begin{aligned}A&=\frac{\pi d^2}{4}\\&=8.04\times10^{-8}\ \text{m}^2\end{aligned}$$

**Resistivity:** $L=0.500$ m

$$\begin{aligned}\rho&=\frac{RA}{L}\\&=\frac{6.9\times8.04\times10^{-8}}{0.500}\\&=\boxed{1.1\times10^{-6}\ \Omega\,\text{m}}\end{aligned}$$
:::

For the constantan wire the slope is 4.3 Ω and the same steps give $\rho=4.9\times10^{-7}$ Ω m.

**Result.** The V–I graph of each wire is a straight line through the origin. The resistivity of nichrome is $1.1\times10^{-6}$ Ω m and of constantan $4.9\times10^{-7}$ Ω m *(sample readings)*. Write your own values, your teacher's standard value and the percentage difference.

```ng-numerical
id: vi-resistivity
title: Resistivity with fresh numbers
question: A wire {{L}} cm long and {{d:2}} mm in diameter gives a V–I line of slope {{R}} Ω. Find its resistivity in units of 10⁻⁷ Ω m.
var: L | 40 | 100 | 10
var: d | 0.30 | 0.50 | 0.02
var: R | 2 | 6 | 0.5
let: A = 3.14159*d*d/4
answer: R*A/(L*0.01)*10
unit: × 10⁻⁷ Ω m
tol: 2
step: $A=\dfrac{\pi d^2}{4}={{A:4}}$ mm² $={{A:4}}\times10^{-6}$ m²
step: $\rho=\dfrac{RA}{L}=\dfrac{ {{R}}\times{{A:4}}\times10^{-6} }{ {{L/100:2}} }$
step: $\rho=$ **{{R*A/(L*0.01)*10}} × 10⁻⁷ Ω m**
```

**In one breath:** R is the slope; A comes from d; ρ = RA/L. State the result for each wire with its unit, Ω m.

## Errors and precautions

The formula tells you where to be careful:

:::formula Largest possible error in ρ
$$\begin{aligned}\frac{\Delta\rho}{\rho}=&\ \frac{\Delta V}{V}+\frac{\Delta I}{I}\\&+\frac{2\Delta d}{d}+\frac{\Delta L}{L}\end{aligned}$$
:::

The diameter counts **twice**, and it is tiny. A slip of 0.01 mm in 0.32 mm is 3 %, so it puts 6 % into ρ. A slip of 1 mm in 50 cm puts in only 0.2 %.

```ng-numerical
id: vi-diameter-error
title: What a small slip in d costs
question: A diameter of {{d:2}} mm is measured with a screw gauge of least count 0.01 mm. What percentage error can this alone put into the resistivity?
var: d | 0.20 | 0.80 | 0.05
answer: 2*0.01/d*100
unit: %
dp: 1
tol: 2
step: $\dfrac{\Delta d}{d}=\dfrac{0.01}{ {{d:2}} }$, and $\rho\propto d^2$ doubles it.
step: $2\times\dfrac{0.01}{ {{d:2}} }\times100=$ **{{2*0.01/d*100:1}} %**
```

**Precautions**
1. Keep the connections clean and tight.
2. Keep the current small and open the key between readings.
3. Correct the zero error of both meters and of the screw gauge.
4. Read each pointer from straight above, to avoid [[parallax]].

**Sources of error.** The wire may not be equally thick everywhere; the connecting wires and contacts add a little resistance; the wire warms slightly.

<aside class="side-note"><b>Side note:</b> Length and width decide flow in the body too. A longer blood vessel resists blood more, and a narrower one resists far more: for blood the resistance goes as 1/r⁴, even steeper than the 1/r² of a wire.</aside>

```ng-mnemonic
id: vi-diameter-double
title: Which reading needs the most care?
trick: **D for Diameter, D for Double**
meaning: $\rho\propto d^2$, so the percentage error in the diameter counts **twice**.
prompt: Which measurement affects the resistivity most in the V–I experiment, and why?
```

```ng-mnemonic
id: vi-a-series
title: Ammeter and voltmeter
trick: **A**mmeter **A**long the wire, **V**oltmeter o**V**er the wire
meaning: Ammeter in series (along the path); voltmeter in parallel (across the two ends).
prompt: How are the ammeter and the voltmeter connected in the V–I circuit?
```

**In one breath:** The diameter counts twice in the error, so measure it best. Small current, key open between readings, zero errors corrected, eye straight above the pointer.
