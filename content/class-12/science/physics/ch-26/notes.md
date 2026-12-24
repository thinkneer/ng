# Practical · Project, record and exam day

Physics practicals carry 30 marks. The practical record (5) and the [[investigatory project|investigatory-project]] (3) are finished **before** the day, and much of the [[viva]] (5) is about them. The rest is two experiments (7 + 7) and one activity (3). The practical window is 1 January to 13 February 2027; your school fixes the date.

:::tip You need from earlier
- **[[EMF|emf]] and [[internal resistance|internal-resistance]]:** $V=E-Ir$ (Ch 3).
- **Slope and intercept of a straight line** (earlier Maths).
- **[[Least count|least-count]]** and percentage error (Class 11 Physics).
- **Your own experiments:** the pages of Ch 15 to Ch 25.
:::

## Choosing a project

A good project asks **one question that a graph can answer**. The 2026–27 list suggests eight. Here is each with its graph; the [[tangent galvanometer|tangent-galvanometer]] is the only new instrument.

```ng-fill
id: pj-list
title: Eight suggested projects, eight graphs
cols: Project | What to plot or compare
row: Internal resistance and EMF of a cell | [[V against I: a line with slope −r]]
row: Current in an LDR, lamp's power and distance | [[current against distance; current against power]]
row: Refractive index of water and oil with a lens and plane mirror | [[needle height with and without the liquid]]
row: A transformer you wind yourself | [[voltage ratio against turns ratio]]
row: Hollow prism with different liquids | [[deviation against angle of incidence, one curve for each liquid]]
row: Charge on two pith balls | [[the angle they open to, then Coulomb's law]]
row: Self-inductance of a coil | [[impedance with core and turns changed]]
row: The Earth's field with a tangent galvanometer | [[tan θ against current: a line]]
```

**Short of time?** The cell, the [[LDR|light-dependent-resistor]] and the [[transformer]] need the fewest parts, and each gives a clear graph in an afternoon or two (our estimate). Get your teacher's approval first, and use only low voltages.

```ng-mnemonic
id: pj-one-graph
title: The project test
trick: **O**ne **Q**uestion, **O**ne **C**hange, **O**ne **G**raph
meaning: One question; change one thing at a time; let one graph answer it.
prompt: What three "ones" make a good Physics project?
```

```ng-fill
id: pj-sharpen
title: From a topic to a question
cols: Topic | A question you can answer
row: Cells | [[Does the internal resistance of a dry cell rise as it is used?]]
row: LDR | [[How does its current fall when the lamp moves away?]]
row: Transformer | [[How close is the voltage ratio to the turns ratio?]]
```

**In one breath:** One question, one change, one graph; choose what you can build, repeat and explain.

## One project from start to end

**Question.** Does the internal resistance of a dry cell rise as the cell is used?

**Idea.** The [[terminal voltage|terminal-voltage]] is $V=E-Ir$. Compare it with $y=c+mx$. A graph of $V$ against $I$ is a straight line. It cuts the V-axis at $E$ and its slope is $-r$.

```ng-figure
id: pj-cell
title: Measuring E and r of a cell
svg:
<svg viewBox="0 0 360 222" role="img" aria-label="A cell with internal resistance r drives a current through an ammeter and a rheostat, with a voltmeter across the cell" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="92" y="150" width="122" height="48" rx="6" stroke-dasharray="5 4" /><path d="M40,64L40,176L106,176"/><path d="M106,164L106,188"/><path stroke-width="3" d="M114,170L114,182"/><path d="M114,176L142,176"/><path stroke-width="1.8" d="M142,176L145.4,169L152.3,183L159.1,169L166,183L172.9,169L179.7,183L186.6,169L190,176"/><path d="M190,176L326,176L326,64"/><text x="110" y="157" text-anchor="middle" fill="currentColor" stroke="none"></text><text x="98" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="166" y="166" text-anchor="middle" fill="currentColor" stroke="none">r</text><text x="124" y="214" text-anchor="middle" fill="currentColor" stroke="none">the cell: E and r</text><path d="M40,64L82,64"/><circle cx="96" cy="64" r="14" /><text x="96" y="68.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M110,64L160,64"/><path stroke-width="1.8" d="M160,64L163.7,57L171.1,71L178.6,57L186,71L193.4,57L200.9,71L208.3,57L212,64"/><path d="M164,82L201.8,51.1"/><path fill="currentColor" stroke="none" d="M208,46L203.8,53.5L199.8,48.6Z"/><path d="M212,64L262,64"/><path d="M270,56A8,8 0 0 0 270,72ZM282,56A8,8 0 0 1 282,72Z"/><path d="M290,64L326,64"/><path d="M64,176L64,118L139,118"/><circle cx="153" cy="118" r="14" /><text x="153" y="122.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M167,118L240,118L240,176"/><circle cx="64" cy="176" r="2.8" fill="currentColor" stroke="none"/><circle cx="240" cy="176" r="2.8" fill="currentColor" stroke="none"/><text x="186" y="100" text-anchor="middle" fill="currentColor" stroke="none">load</text><text x="276" y="44" text-anchor="middle" fill="currentColor" stroke="none">key</text></svg>
caption: The dashed box is the real cell. You can never put a meter inside it, so r must come from a graph.
part: 128, 42 | Ammeter | The current drawn from the cell.
part: 186, 32 | Rheostat | Changes the current: the one thing you vary.
part: 120, 96 | Voltmeter | Across the terminals of the cell.
part: 204, 204 | Internal resistance r | Inside the cell.
```

```ng-draw
id: draw-pj-cell
title: Draw the circuit of the project
svg: ref: notes#pj-cell
time: 4
```

**Sample readings, fresh cell**

| I (A) | V (volt) |
|---|---|
| 0.10 | 1.42 |
| 0.20 | 1.34 |
| 0.30 | 1.25 |
| 0.40 | 1.18 |
| 0.50 | 1.10 |

```ng-figure
id: pj-graph
title: V against I (sample readings)
svg:
<svg viewBox="0 0 360 256" role="img" aria-label="Terminal voltage falls in a straight line from 1.5 volt as the current rises" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56,214L346,214"/><path d="M56,214L56,16"/><path d="M102,211L102,217"/><text x="102" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.1</text><path d="M148,211L148,217"/><text x="148" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.2</text><path d="M194,211L194,217"/><text x="194" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.3</text><path d="M240,211L240,217"/><text x="240" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.4</text><path d="M286,211L286,217"/><text x="286" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.5</text><path d="M332,211L332,217"/><text x="332" y="231" text-anchor="middle" fill="currentColor" stroke="none">0.6</text><path d="M53,214L59,214"/><text x="48" y="218.5" text-anchor="end" fill="currentColor" stroke="none">1.0</text><path d="M53,183.3L59,183.3"/><text x="48" y="187.8" text-anchor="end" fill="currentColor" stroke="none">1.1</text><path d="M53,152.7L59,152.7"/><text x="48" y="157.2" text-anchor="end" fill="currentColor" stroke="none">1.2</text><path d="M53,122L59,122"/><text x="48" y="126.5" text-anchor="end" fill="currentColor" stroke="none">1.3</text><path d="M53,91.3L59,91.3"/><text x="48" y="95.8" text-anchor="end" fill="currentColor" stroke="none">1.4</text><path d="M53,60.7L59,60.7"/><text x="48" y="65.2" text-anchor="end" fill="currentColor" stroke="none">1.5</text><path d="M53,30L59,30"/><text x="48" y="34.5" text-anchor="end" fill="currentColor" stroke="none">1.6</text><path class="u" stroke-width="2.2" d="M56,60.7L318.2,200.5"/><path stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4" d="M102,85.2L286,85.2L286,183.3"/><circle cx="102" cy="85.2" r="3.4" fill="currentColor" stroke="none"/><circle cx="148" cy="109.7" r="3.4" fill="currentColor" stroke="none"/><circle cx="194" cy="137.3" r="3.4" fill="currentColor" stroke="none"/><circle cx="240" cy="158.8" r="3.4" fill="currentColor" stroke="none"/><circle cx="286" cy="183.3" r="3.4" fill="currentColor" stroke="none"/><text x="200" y="248" text-anchor="middle" fill="currentColor" stroke="none">I (A)</text><text x="66" y="22" text-anchor="start" fill="currentColor" stroke="none">V (volt)</text><text x="208" y="76.2" text-anchor="middle" fill="currentColor" stroke="none">ΔI</text><text x="296" y="138.3" text-anchor="start" fill="currentColor" stroke="none">ΔV</text></svg>
caption: The line leaves the V-axis at E. The V-axis starts at 1.0 V, so say so on your graph.
part: 86, 46 | Intercept | V when I = 0: this is E = 1.50 V.
part: 130, 104 | Best line | As many points above it as below, not from dot to dot.
part: 304, 58 | Slope triangle | Use points far apart on the line.
```

```ng-draw
id: draw-pj-graph
title: Plot the graph
svg: ref: notes#pj-graph
time: 8
```

:::skeleton Worked calculation (sample readings, fresh cell)
**From the line:** $I=0.10$ A gives 1.42 V; $I=0.50$ A gives 1.10 V

$$\begin{aligned}r&=-\frac{\Delta V}{\Delta I}\\&=\frac{1.42-1.10}{0.50-0.10}\\&=\boxed{0.80\ \Omega}\end{aligned}$$

**EMF:** the intercept, $E=\boxed{1.50\ \text{V}}$
:::

Repeat after the same cell has lit a torch bulb for some hours.

| Hours of use | EMF (V) | Internal resistance (Ω) |
|---|---|---|
| 0 | 1.50 | 0.80 |
| 2 | 1.41 | 1.3 |
| 5 | 1.32 | 2.4 |

**Conclusion.** The EMF fell by 12 %, but the internal resistance became three times as large. A used cell fails mostly because it can no longer push a large current *(sample readings)*.

```ng-derive
id: derive-pj-line
title: Why the graph gives E and r
prompt: A cell of EMF E and internal resistance r sends a current I through a rheostat R. Show that the graph of terminal voltage V against I is a straight line, and say what its slope and intercept give.
time: 4
check: The EMF drives the current through both resistances: $E=IR+Ir$ | 1
check: Terminal voltage is $V=IR$, so $V=E-Ir$ | 1
check: This is $y=c+mx$: slope $-r$, intercept on the V-axis $E$ | 1
```

```ng-numerical
id: pj-find-r
title: Internal resistance from two readings
question: A cell gives {{V1:2}} V at {{I1:2}} A and {{V2:2}} V at {{I2:2}} A. Find its internal resistance.
var: V1 | 1.40 | 1.48 | 0.02
var: V2 | 1.00 | 1.20 | 0.02
var: I1 | 0.05 | 0.15 | 0.05
var: I2 | 0.40 | 0.60 | 0.05
answer: (V1-V2)/(I2-I1)
unit: Ω
dp: 2
tol: 3
step: $E=V_1+I_1r=V_2+I_2r$
step: $r=\dfrac{ {{V1:2}}-{{V2:2}} }{ {{I2:2}}-{{I1:2}} }=$ **{{(V1-V2)/(I2-I1):2}} Ω**
```

```ng-graph
id: pj-cell-ageing
title: A cell grows old
x: I (A) | 0 | 1
y: V (volt) | 0 | 1.6
curve: V | max(0, E-x*r)
slider: E | $E$ (V) | 1.2 | 1.6 | 0.01 | 1.5
slider: r | $r$ (Ω) | 0.2 | 4 | 0.1 | 0.8
preset: Fresh | E=1.5, r=0.8
preset: After 2 hours | E=1.41, r=1.3
preset: After 5 hours | E=1.32, r=2.4
note: The start of the line hardly moves, but the slope changes a lot. That is why a weak cell can still show a good voltage when nothing is joined to it.
```

```ng-video
id: video-emf-r
title: Cells, EMF, terminal voltage & internal resistance | Electric current | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=gwSbQBo55QI
channel: Khan Academy India - English
note: Then explain on paper, in two lines, why the terminal voltage falls when the current grows.
```

:::tip Keep the readings short
Close the key only while you read. A cell that runs all the time warms and weakens during the experiment, and the points curve down.
:::

**In one breath:** V = E − Ir is a line: intercept E, slope −r; draw it for a fresh cell and a used one, and the graph answers the question.

## Errors: say them well

Every record ends with sources of error, and the viva goes there quickly. Name each one: a [[zero error|zero-error]], [[parallax]], a warm wire. There are two kinds: [[random|random-error]] and [[systematic|systematic-error]].

```ng-compare
id: pj-errors
title: Two kinds of error
cols: Random | Systematic
row: Looks like | readings scatter both ways | all shifted one way
row: Example | judging a sharp image | zero error of a meter
row: Cure | repeat, take the mean | find it and correct it
```

:::formula Percentage error
$$\%\ \text{error}=\frac{|\text{measured}-\text{true}|}{\text{true}}\times100$$

The [[percentage error|percentage-error]] is a size, so it has no sign. If you do not know the true value, use least count ÷ reading for each quantity.
:::

Errors of quantities that are multiplied or divided add up. A square counts twice: a 3 % error in the diameter puts 6 % into the area.

```ng-numerical
id: pj-max-error
title: Largest error in R = V/I
question: A voltmeter reads {{V:1}} V (least count 0.1 V) and an ammeter reads {{I:2}} A (least count 0.02 A). Find the largest percentage error in R = V/I.
var: V | 1.5 | 4 | 0.5
var: I | 0.20 | 0.80 | 0.10
answer: 100*(0.1/V+0.02/I)
unit: %
dp: 1
tol: 3
step: In V: $\dfrac{0.1}{ {{V:1}} }\times100={{10/V:1}}$ %
step: In I: $\dfrac{0.02}{ {{I:2}} }\times100={{2/I:1}}$ %
step: They add: **{{100*(0.1/V+0.02/I):1}} %**
```

```ng-fill
id: pj-better-words
title: Vague words, exam words
cols: Do not write | Write
row: "Human error" | [[parallax in reading the needle]]
row: "The instrument was faulty" | [[zero error of +0.02 mm, subtracted]]
row: "The wire got hot" | [[the resistance rose, so the current was kept small]]
row: "Readings were not accurate" | [[least count 0.1 V in 1.5 V: about 7 %]]
```

**In one breath:** Random errors scatter and shrink with repeats; systematic errors shift and must be corrected; name the cause and give its size.

## The record and the project file

The record must hold at least **8 experiments** (4 + 4), **6 activities** (3 + 3) and the **project report**. Follow your school's format. This order fits most of them.

```ng-steps
id: pj-record-order
title: One experiment in the record
step: **Aim**, then **apparatus** with ranges and least counts.
step: **Diagram** in pencil on the plain page: circuit or ray diagram, labelled, arrows on the rays.
step: **Theory**: the formula, with every symbol named.
step: **Procedure** in a few short steps.
step: **Observations**: zero error, table with units in the headings, at least five rows.
step: **Calculation** of one row in full, then the **graph** with scale and slope triangle.
step: **Result** with unit, **precautions**, **sources of error**. Then the teacher's signature.
```

```ng-fill
id: pj-graph-check
title: Is the graph complete?
cols: Look for | Right
row: Axes | [[quantity and unit on both]]
row: Scale | [[written in the corner; the plot fills over half the page]]
row: Points | [[small crosses or ringed dots]]
row: Line | [[one thin best line or smooth curve]]
row: Slope | [[a large triangle on the line, not on two data points]]
```

**The project file:** title page and certificate, index, aim, theory, apparatus, method, readings, graph, result, errors, books and sites used (the [[bibliography]]). Write it in your own words. Ten honest pages beat thirty copied ones, because the viva will ask about every line.

**In one breath:** Aim, apparatus, diagram, theory, steps, table, calculation, graph, result, errors, signature: done the same week, not in the last one.

## Viva bank

Cover the right side. Answer aloud in **one sentence**, then tap. Each page from Ch 15 to Ch 25 has more in its Quick lines.

```ng-fill
id: pj-viva-electric
title: Electricity
cols: The examiner asks | One-sentence answer
row: Why is an ammeter in series? | [[so that the same current passes through it]]
row: Why does an ideal voltmeter have infinite resistance? | [[so that it draws no current from the circuit]]
row: Metre bridge: why keep the null point near the middle? | [[the percentage error in l and in 100 − l is then least]]
row: What does a galvanometer's figure of merit mean? | [[current needed for one division of deflection]]
row: How do you make it an ammeter? | [[a small resistance, a shunt, in parallel]]
row: And a voltmeter? | [[a large resistance in series]]
row: AC sonometer: why f = n/2? | [[the electromagnet pulls the wire twice in each cycle]]
row: Why does an iron core dim the bulb on a.c.? | [[L grows, so the impedance grows and the current falls]]
```

```ng-fill
id: pj-viva-light
title: Light
cols: The examiner asks | One-sentence answer
row: What is parallax? | [[the apparent shift of one object against another when the eye moves]]
row: How do you know the image is real? | [[it is inverted and can be caught on a screen]]
row: Why a helper lens for a convex mirror? | [[the mirror gives no real image of a real object]]
row: What is special at minimum deviation? | [[the ray passes symmetrically, so i = e]]
row: Why is a bottom seen through glass raised? | [[rays bend away from the normal as they leave]]
row: Why is the central band of a slit the widest? | [[it lies between the first dark bands on both sides]]
```

```ng-fill
id: pj-viva-device
title: Devices
cols: The examiner asks | One-sentence answer
row: Why a resistor in series with a diode? | [[to limit the current and save the diode]]
row: Knee voltage of silicon? | [[about 0.7 V]]
row: Who carries the reverse current? | [[minority carriers, set free by heat]]
row: Why does an LED glow? | [[electrons and holes recombine and give out light]]
row: Why does an LDR's resistance fall in light? | [[light frees more carriers]]
```

:::tip When you do not know
Say what you do know, and stop. "I am not sure, but I would check it with a multimeter" is a better answer than a guess.
:::

```ng-explain
id: pj-two-minutes
prompt: The examiner says, "Tell me about your project." Write the opening you will say, for the dry-cell project, in five lines.
lines: 5
answer: I asked whether a dry cell's internal resistance rises as it is used. I changed the current with a rheostat and measured the terminal voltage. The graph of V against I was a straight line; its slope gave r and its intercept gave E. After five hours of use r had risen from 0.8 ohm to 2.4 ohm, while E fell only from 1.50 to 1.32 volt. The main error was that the cell weakened during the readings, so I closed the key only while reading.
```

**In one breath:** One sentence for each answer, a formula or a number where you can, and an honest "I would check" when you cannot.

## The day itself

You have **3 hours**. This plan is ours, not a rule. Change it to suit your slip.

| Job | Minutes |
|---|---|
| Read the slip; write both aims, formulas and empty tables | 15 |
| Experiment 1: set up, check, readings | 45 |
| Experiment 2: set up, check, readings | 45 |
| The activity | 20 |
| Calculations and graphs | 35 |
| Results, errors and a last check | 20 |

The viva fits in whenever you are called.

```ng-steps
id: pj-day-steps
title: At the table
step: Read the **whole slip**. Start with the experiment you know better.
step: Rule the **table first**, units in the headings.
step: Write the **least count** and the **zero error** of every instrument.
step: Let the teacher **check the circuit** before you close the key.
step: Take one **trial reading** and work it out roughly. Is the answer sensible? Then take the rest.
step: Write readings straight into the answer sheet, in ink. **Never change a reading** to make it fit; cross it out and repeat it.
step: Finish both results before you make either graph pretty.
```

```ng-mnemonic
id: pj-carry
title: What to carry
trick: **R**eal **P**hysicists **S**till **P**ack **C**arefully
meaning: **R**ecord, **P**roject file, **S**cale and set squares, **P**encils and pens with an eraser, **C**ompass box and admit card.
prompt: What do you carry to the Physics practical?
```

```ng-explain
id: pj-bad-point
prompt: One of your six points lies far from the line. What do you do, and what do you write? Three lines.
lines: 3
answer: I repeat that reading at once, while the circuit is still set up. If the new value fits, I cross out the old one neatly and write the new one. If it does not, I keep the point on the graph, draw the best line through the others, and mention it under sources of error.
```

:::tip Sensible or not?
Know the size of the answer: a school wire about 5 Ω, a lens 10 to 25 cm, glass 1.5, water 1.33, mains 50 Hz, silicon knee 0.7 V. If your value is ten times off, look for a unit first.
:::

**In one breath:** Slip, tables, least counts, circuit check, trial reading, honest data, both results, then the graphs; signed record and project in the bag.
