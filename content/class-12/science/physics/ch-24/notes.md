# Practical · Electrical activities (Section A)

An activity is a small experiment with one clear point. On the day you do **one**, for **3 marks**. In the year you do at least six, three from each section, and write them in your record. These are the six of Section A in the 2026–27 list. They come here in the order that makes them easy: first join a circuit, then repair one, then measure with it.

:::tip You need from earlier
- **Ohm's law:** $V=IR$ (Ch 3).
- **Ammeter in series, voltmeter in parallel** (Class 10 Science).
- **Resistance of a wire:** $R=\rho l/A$ (Ch 3 and the V–I practical, Ch 15).
- **[[Inductive reactance|reactance]]:** $X_L=2\pi fL$ (Ch 7).
:::

## Assemble a given circuit

**Aim (Activity 4 in the list).** To assemble the components of a given electrical circuit.

You get a diagram and a tray: battery, plug key, [[rheostat]], [[resistor]], [[ammeter]], [[voltmeter]], wires and sandpaper. Lay the parts on the table in the same places as in the diagram. Then join them in two rounds.

```ng-figure
id: act-assemble
title: The circuit to assemble
svg:
<svg viewBox="0 0 360 214" role="img" aria-label="Battery, key, rheostat, ammeter and resistor in series, voltmeter across the resistor" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,64L40,176L140,176"/><path stroke-width="1.5" d="M140,164L140,188"/><path stroke-width="3" d="M147,170L147,182"/><path stroke-width="1.5" d="M156,164L156,188"/><path stroke-width="3" d="M163,170L163,182"/><path d="M147,176L156,176"/><path d="M163,176L232,176"/><path d="M240,168A8,8 0 0 0 240,184ZM252,168A8,8 0 0 1 252,184Z"/><path d="M260,176L326,176L326,64"/><path d="M40,64L66,64"/><path stroke-width="1.8" d="M66,64L69.3,57L75.9,71L82.4,57L89,71L95.6,57L102.1,71L108.7,57L112,64"/><path d="M70,82L102.2,51.5"/><path fill="currentColor" stroke="none" d="M108,46L104.4,53.8L100,49.2Z"/><path d="M112,64L142,64"/><circle cx="156" cy="64" r="14" /><text x="156" y="68.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M170,64L222,64"/><path stroke-width="1.8" stroke="#E0B400" d="M222,64L226.1,57L234.4,71L242.7,57L251,71L259.3,57L267.6,71L275.9,57L280,64"/><path d="M280,64L326,64"/><path d="M206,64L206,122L238,122"/><circle cx="252" cy="122" r="14" /><text x="252" y="126.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M266,122L298,122L298,64"/><circle cx="206" cy="64" r="2.8" fill="currentColor" stroke="none"/><circle cx="298" cy="64" r="2.8" fill="currentColor" stroke="none"/><text x="251" y="46" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="89" y="96" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text><text x="152" y="208" text-anchor="middle" fill="currentColor" stroke="none">battery</text><text x="246" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text><text x="128" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="175" y="170" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="137" y="54" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="228" y="112" text-anchor="middle" fill="currentColor" stroke="none">+</text></svg>
caption: One loop with everything in series, then the voltmeter added across R. Current leaves the + of the battery and enters each meter at its +.
part: 89, 34 | Rheostat | One fixed end and the slider: it varies the current.
part: 180, 88 | Ammeter | In series; its + faces the + of the battery.
part: 252, 150 | Voltmeter | Across R only; joined last.
part: 318, 120 | The main loop | Join this first and leave the voltmeter for the end.
part: 196, 194 | Key | Stays open until every joint is checked.
```

```ng-draw
id: draw-act-assemble
title: Draw the circuit
svg: ref: notes#act-assemble
time: 4
```

```ng-steps
id: act-assemble-steps
title: Loop first, voltmeter last
step: Clean the ends of the wires with **sandpaper**. Leave the plug of the key alone.
step: **Round 1, the loop:** from the + of the battery go through rheostat, ammeter, resistor and key, and back to the −. Key open.
step: **Round 2, the voltmeter:** join it across the resistor, + to the end where the current enters.
step: Trace the loop with a **finger**. You must return to the battery without lifting it.
step: Set the rheostat to its **largest resistance**, then close the key. Both needles should move to the right.
```

The + and − marks are the [[polarity]] of each part. **Check with a number.** *Sample readings:* 2.0 V and 0.40 A across a 5 Ω resistor. $V/I=5.0\ \Omega$, so the circuit is right.

```ng-numerical
id: act-assemble-check
title: Do the meters agree?
question: Your resistor is marked {{R}} Ω and the ammeter reads {{I:2}} A. What should a correctly joined voltmeter read?
var: R | 2 | 10 | 1
var: I | 0.10 | 0.50 | 0.05
answer: R*I
unit: V
dp: 2
tol: 2
step: $V=IR={{I:2}}\times{{R}}=$ **{{R*I:2}} V**
step: A very different reading means a loose joint or a meter in the wrong place.
```

**In one breath:** Join the main loop first, the voltmeter last; + faces +; trace with a finger; start with the largest resistance.

## Find the faults in a circuit

**Aim (Activity 6).** To draw the given open circuit, mark the parts that are not in the right place, and correct both the circuit and the diagram.

An [[open circuit|open-circuit]] has a break, so no current flows. The break may be an open key or a loose wire. It may also be a voltmeter in the wrong place, because a voltmeter has a very large resistance.

```ng-figure
id: act-wrong
title: Three faults: can you find them?
svg:
<svg viewBox="0 0 360 214" role="img" aria-label="A faulty circuit: the voltmeter is in series, the ammeter is across the resistor and the battery is reversed" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,64L40,176L140,176"/><path stroke-width="3" d="M140,170L140,182"/><path stroke-width="1.5" d="M147,164L147,188"/><path stroke-width="3" d="M156,170L156,182"/><path stroke-width="1.5" d="M163,164L163,188"/><path d="M147,176L156,176"/><path d="M163,176L232,176"/><path d="M240,168A8,8 0 0 0 240,184ZM252,168A8,8 0 0 1 252,184Z"/><path d="M260,176L326,176L326,64"/><path d="M40,64L66,64"/><path stroke-width="1.8" d="M66,64L69.3,57L75.9,71L82.4,57L89,71L95.6,57L102.1,71L108.7,57L112,64"/><path d="M70,82L102.2,51.5"/><path fill="currentColor" stroke="none" d="M108,46L104.4,53.8L100,49.2Z"/><path d="M112,64L142,64"/><circle cx="156" cy="64" r="14" /><text x="156" y="68.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M170,64L222,64"/><path stroke-width="1.8" d="M222,64L226.1,57L234.4,71L242.7,57L251,71L259.3,57L267.6,71L275.9,57L280,64"/><path d="M280,64L326,64"/><path d="M206,64L206,122L238,122"/><circle cx="252" cy="122" r="14" /><text x="252" y="126.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M266,122L298,122L298,64"/><circle cx="206" cy="64" r="2.8" fill="currentColor" stroke="none"/><circle cx="298" cy="64" r="2.8" fill="currentColor" stroke="none"/><text x="251" y="46" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="89" y="96" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text><text x="152" y="208" text-anchor="middle" fill="currentColor" stroke="none">battery</text><text x="246" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text><text x="128" y="170" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="175" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="137" y="54" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="228" y="112" text-anchor="middle" fill="currentColor" stroke="none">+</text></svg>
caption: Compare each part with the correct circuit above before you tap the numbers.
part: 180, 88 | Voltmeter in series | Its large resistance almost stops the current.
part: 252, 150 | Ammeter across R | Its tiny resistance lets the current bypass R.
part: 112, 196 | Battery reversed | The + of each meter faces the − of the battery, so needles push to the left.
```

```ng-fill
id: act-fault-table
title: The record table
cols: Part | Placed | Should be
row: Voltmeter | in series | [[across R]]
row: Ammeter | across R | [[in series]]
row: Battery | − to the meters' + | [[+ to the meters' +]]
row: Resistor, key, rheostat | in series | [[correct: no change]]
```

**What to submit.** The diagram as given, the table, then the corrected diagram and the corrected circuit working on the table.

:::tip Never test an ammeter across a battery
An ammeter has almost no resistance. Joined straight across a battery it carries a huge current and may burn out. That is a [[short circuit|short-circuit]].
:::

```ng-numerical
id: act-volt-in-series
title: Why nothing seems to happen
question: By mistake a voltmeter of resistance {{Rv}} kΩ is joined in series with a {{R}} Ω resistor and a {{E:1}} V battery. What current flows, in milliamperes?
var: Rv | 5 | 20 | 1
var: R | 5 | 20 | 5
var: E | 1.5 | 4.5 | 1.5
answer: E/(Rv*1000+R)*1000
unit: mA
dp: 2
tol: 3
step: Total resistance $={{Rv*1000}}+{{R}}={{Rv*1000+R}}\ \Omega$
step: $I=\dfrac{ {{E:1}} }{ {{Rv*1000+R}} }$ A $=$ **{{E/(Rv*1000+R)*1000:2}} mA**, far too small for a lab ammeter to show.
```

```ng-explain
id: act-why-full-emf
prompt: In the faulty circuit the voltmeter in series still reads almost the full voltage of the battery. Explain why, in three lines.
lines: 3
answer: The voltmeter has a resistance of thousands of ohms, and R has only a few. In series the voltage divides in the ratio of the resistances, so almost all of it falls across the voltmeter. The current is close to zero, so R gets almost nothing.
```

**In one breath:** Voltmeter in series chokes the current; ammeter in parallel steals it; reversed polarity sends needles the wrong way.

## Potential drop along a wire

**Aim (Activity 5).** To study how the [[potential drop|potential-difference]] varies with the length of a wire for a steady current.

```ng-figure
id: act-drop
title: Tapping the voltage along a wire
svg:
<svg viewBox="0 0 360 218" role="img" aria-label="A uniform wire AB on a metre scale carries a steady current; a voltmeter is joined between A and a jockey J" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke="#E0B400" stroke-width="2.6" d="M50,74L310,74"/><path d="M50,84L50,96"/><path d="M76,84L76,92"/><path d="M102,84L102,92"/><path d="M128,84L128,92"/><path d="M154,84L154,92"/><path d="M180,84L180,96"/><path d="M206,84L206,92"/><path d="M232,84L232,92"/><path d="M258,84L258,92"/><path d="M284,84L284,92"/><path d="M310,84L310,96"/><path d="M50,84L310,84"/><path d="M50,74L50,26L114,26"/><circle cx="128" cy="26" r="14" /><text x="128" y="30.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M142,26L206,26"/><path d="M206,26L206,64"/><path fill="currentColor" stroke="none" d="M206,72L202.8,64L209.2,64Z"/><text x="218" y="56" text-anchor="start" fill="currentColor" stroke="none">J</text><text x="38" y="79" text-anchor="end" fill="currentColor" stroke="none">A</text><text x="322" y="79" text-anchor="start" fill="currentColor" stroke="none">B</text><text x="50" y="110" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="180" y="110" text-anchor="middle" fill="currentColor" stroke="none">50</text><text x="310" y="110" text-anchor="middle" fill="currentColor" stroke="none">100 cm</text><circle cx="50" cy="74" r="2.8" fill="currentColor" stroke="none"/><circle cx="310" cy="74" r="2.8" fill="currentColor" stroke="none"/><path d="M50,74L20,96L20,176L66,176"/><path stroke-width="1.5" d="M66,164L66,188"/><path stroke-width="3" d="M73,170L73,182"/><path stroke-width="1.5" d="M82,164L82,188"/><path stroke-width="3" d="M89,170L89,182"/><path d="M73,176L82,176"/><path d="M89,176L126,176"/><circle cx="140" cy="176" r="14" /><text x="140" y="180.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M154,176L184,176"/><path stroke-width="1.8" d="M184,176L187.4,169L194.3,183L201.1,169L208,183L214.9,169L221.7,183L228.6,169L232,176"/><path d="M188,194L222.1,163.4"/><path fill="currentColor" stroke="none" d="M228,158L224.2,165.7L219.9,161Z"/><path d="M232,176L262,176"/><path d="M270,168A8,8 0 0 0 270,184ZM282,168A8,8 0 0 1 282,184Z"/><path d="M290,176L340,176L340,96L310,74"/><text x="54" y="170" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="78" y="206" text-anchor="middle" fill="currentColor" stroke="none">battery</text><text x="208" y="212" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text><text x="276" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text></svg>
caption: The driver circuit below keeps a steady current in AB. The voltmeter reads the drop from A to the jockey J.
part: 128, 54 | Voltmeter | Its + end goes to A.
part: 236, 34 | Jockey J | Tapped, never dragged.
part: 100, 92 | Uniform wire AB | The same thickness everywhere, so equal lengths have equal resistance.
part: 140, 204 | Ammeter | Watches that the current stays the same.
part: 250, 154 | Rheostat | Brings the current back if it drifts.
```

```ng-draw
id: draw-act-drop
title: Draw the potential-drop circuit
svg: ref: notes#act-drop
time: 5
```

```ng-derive
id: derive-potential-drop
title: Why the drop grows with length
prompt: A steady current I flows in a uniform wire of resistivity ρ and cross-section A. Show that the potential drop is proportional to the length, and write the potential gradient.
time: 4
check: Resistance of a length $l$: $R=\dfrac{\rho l}{A}$ | 1
check: By Ohm's law the drop is $V=IR=\left(\dfrac{I\rho}{A}\right)l$ | 1
check: $I$, $\rho$ and $A$ are constant, so $V\propto l$ and $\dfrac Vl=\dfrac{I\rho}{A}$ | 1
```

:::formula Potential gradient of a wire
$$\frac Vl=\frac{I\rho}{A}$$

It is the slope of the V–l graph. Unit: V m⁻¹ (or V cm⁻¹).
:::

**Sample readings** (steady current 0.30 A)

| l (cm) | V (volt) | V/l (V m⁻¹) |
|---|---|---|
| 20 | 0.37 | 1.85 |
| 40 | 0.73 | 1.83 |
| 60 | 1.10 | 1.83 |
| 80 | 1.46 | 1.83 |
| 100 | 1.83 | 1.83 |

**Result.** V/l is nearly constant, 1.83 V m⁻¹, and the graph of V against l is a straight line through the origin. So the drop is proportional to the length, and the slope is the [[potential gradient|potential-gradient]] *(sample readings)*.

```ng-graph
id: act-drop-graph
title: What changes the slope?
x: l (cm) | 0 | 100
y: V (volt) | 0 | 4
curve: V | I*r*x/100
slider: I | $I$ (A) | 0.10 | 0.60 | 0.05 | 0.30
slider: r | ohm per metre | 1 | 10 | 0.1 | 6.1
preset: Sample wire | I=0.30, r=6.1
preset: More current | I=0.50, r=6.1
preset: Thicker wire | I=0.30, r=2.0
note: More current or a thinner wire makes the line steeper. The line stays straight as long as the wire is uniform.
```

```ng-numerical
id: act-gradient
title: Potential gradient with fresh numbers
question: A uniform wire {{L}} cm long has a resistance of {{R:1}} Ω and carries {{I:2}} A. Find the potential drop across {{l}} cm of it.
var: L | 100 | 200 | 50
var: R | 4 | 12 | 0.5
var: I | 0.10 | 0.40 | 0.05
var: l | 20 | 90 | 10
answer: I*R*l/L
unit: V
dp: 2
tol: 3
step: Drop across the whole wire $=IR={{I:2}}\times{{R:1}}={{I*R:2}}$ V
step: The drop is shared by length: $V={{I*R:2}}\times\dfrac{ {{l}} }{ {{L}} }=$ **{{I*R*l/L:2}} V**
```

**In one breath:** Steady current, uniform wire: V is proportional to l; the slope is the potential gradient Iρ/A.

## Use a multimeter

**Aim (Activity 2).** To measure resistance, voltage (a.c. and d.c.) and current (a.c.), and to check the continuity of a circuit, with a [[multimeter]].

It is one meter that does the work of three. The dial chooses the job. The way you join it must match the job.

```ng-figure
id: act-multi
title: One meter, three ways to join it
svg:
<svg viewBox="0 0 360 212" role="img" aria-label="Three ways to join a multimeter: across a resistor for voltage, in series for current, on a resistor taken out of the circuit for resistance" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,96L36,96"/><path stroke-width="1.8" d="M36,96L39.1,89L45.4,103L51.7,89L58,103L64.3,89L70.6,103L76.9,89L80,96"/><path d="M80,96L102,96L102,150L62,150"/><path d="M54,138L54,162"/><path stroke-width="3" d="M62,144L62,156"/><path d="M54,150L14,150L14,96"/><path d="M24,96L24,44L39,44"/><rect x="39" y="30" width="38" height="28" rx="5" class="uf" fill-opacity="0.16" /><rect x="39" y="30" width="38" height="28" rx="5" /><text x="58" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M77,44L92,44L92,96"/><circle cx="24" cy="96" r="2.8" fill="currentColor" stroke="none"/><circle cx="92" cy="96" r="2.8" fill="currentColor" stroke="none"/><text x="58" y="186" text-anchor="middle" fill="currentColor" stroke="none">voltage:</text><text x="58" y="201" text-anchor="middle" fill="currentColor" stroke="none">across</text><path d="M136,96L161,96"/><rect x="161" y="82" width="38" height="28" rx="5" class="uf" fill-opacity="0.16" /><rect x="161" y="82" width="38" height="28" rx="5" /><text x="180" y="100.5" text-anchor="middle" fill="currentColor" stroke="none">mA</text><path d="M199,96L224,96L224,104"/><path stroke-width="1.8" d="M224,104L217,106.7L231,112.1L217,117.6L231,123L217,128.4L231,133.9L217,139.3L224,142"/><path d="M224,142L224,150L184,150"/><path d="M176,138L176,162"/><path stroke-width="3" d="M184,144L184,156"/><path d="M176,150L136,150L136,96"/><text x="180" y="186" text-anchor="middle" fill="currentColor" stroke="none">current:</text><text x="180" y="201" text-anchor="middle" fill="currentColor" stroke="none">in series</text><path d="M280,124L262,124L262,60L283,60"/><rect x="283" y="46" width="38" height="28" rx="5" class="uf" fill-opacity="0.16" /><rect x="283" y="46" width="38" height="28" rx="5" /><text x="302" y="64.5" text-anchor="middle" fill="currentColor" stroke="none">Ω</text><path d="M321,60L342,60L342,124L324,124"/><path stroke-width="1.8" d="M280,124L283.1,117L289.4,131L295.7,117L302,131L308.3,117L314.6,131L320.9,117L324,124"/><text x="302" y="186" text-anchor="middle" fill="currentColor" stroke="none">resistance:</text><text x="302" y="201" text-anchor="middle" fill="currentColor" stroke="none">part taken out</text><path stroke-opacity="0.3" d="M118,20L118,206"/><path stroke-opacity="0.3" d="M240,20L240,206"/></svg>
caption: Left to right: voltage, current, resistance. In the third picture there is no battery: the meter uses its own.
part: 100, 28 | Voltage: across | The circuit stays as it is.
part: 216, 74 | Current: in series | Break the circuit and put the meter in the gap.
part: 332, 40 | Resistance: alone | Switch off and take the part out first.
```

```ng-fill
id: act-dial
title: Which setting? Which join?
cols: To measure | Dial | Join
row: A 1.5 V cell | [[V d.c., 2 V or 20 V]] | [[across the cell]]
row: 6 V side of a transformer | [[V a.c., 20 V]] | [[across the terminals]]
row: Current in a lamp fed with a.c. | [[A a.c., highest first]] | [[in series]]
row: A resistor | [[Ω, up to 2 kΩ]] | [[alone, out of the circuit]]
row: A doubtful wire | [[continuity (beep)]] | [[tip to tip, power off]]
```

```ng-steps
id: act-multi-steps
title: The order that saves the meter
step: Black lead in **COM**; red lead in **VΩ** (in the **A** socket only for current).
step: Turn the dial **before** you touch the circuit. If you do not know the size, start at the **highest range**.
step: Touch the tips together on the Ω range. It should read about **zero**.
step: Read, then come down one range at a time for more digits.
step: Finish with the dial at **OFF** or at the highest a.c. voltage.
```

**Sample readings**

| Quantity | Marked value | Multimeter |
|---|---|---|
| Resistor 1 | 100 Ω | 98.6 Ω |
| Resistor 2 | 470 Ω | 474 Ω |
| Dry cell | 1.5 V | 1.56 V d.c. |
| Transformer | 6 V | 6.3 V a.c. |
| Good wire | – | beep, 0.2 Ω |

An a.c. range shows the [[rms value|rms-value]]. A very large reading, shown as OL or 1, means a break.

:::tip Ω range, live circuit
Never measure resistance while the circuit is on. The meter would read the battery's voltage as if it were its own, and the fuse inside may blow.
:::

```ng-numerical
id: act-fingers
title: Your fingers are in parallel
question: You measure a {{R}} kΩ resistor while holding both metal tips. Your body, hand to hand, has a resistance of {{B}} kΩ. What does the meter show?
var: R | 200 | 1000 | 100
var: B | 100 | 400 | 50
answer: R*B/(R+B)
unit: kΩ
dp: 0
tol: 2
step: The body is in parallel: $R'=\dfrac{ {{R}}\times{{B}} }{ {{R}}+{{B}} }$
step: $R'=$ **{{R*B/(R+B):0}} kΩ**, less than the true {{R}} kΩ. Hold the plastic, not the metal.
```

<aside class="side-note"><b>Side note:</b> Most of the body's resistance is in the dry outer layer of the skin. Dry hands may give hundreds of kilo-ohms, wet hands only a few. The same voltage then drives a much larger current, which is why wet hands and switches do not go together.</aside>

**In one breath:** Dial first, tips second; voltage across, current in series, resistance alone with the power off; highest range first.

## An inductor with and without an iron core

**Aim (Activity 1).** To measure the resistance and the [[impedance]] of an [[inductor]] with and without an iron core.

[[Direct current|direct-current]] shows only the coil's resistance $R$. With [[alternating current|alternating-current]] the coil also opposes every change of current, so $V/I$ is larger. That ratio is the impedance $Z$.

```ng-figure
id: act-inductor
title: The a.c. half of the activity
svg:
<svg viewBox="0 0 360 212" role="img" aria-label="A coil with an iron core in a low voltage a.c. circuit, with an a.c. ammeter in series and an a.c. voltmeter across the coil" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,82L40,176L74,176"/><rect x="74" y="160" width="92" height="32" rx="4" /><text x="120" y="181" text-anchor="middle" fill="currentColor" stroke="none">2–6 V a.c.</text><path d="M166,176L222,176"/><path d="M230,168A8,8 0 0 0 230,184ZM242,168A8,8 0 0 1 242,184Z"/><path d="M250,176L330,176L330,82L290,82"/><path d="M40,82L92,82"/><circle cx="106" cy="82" r="14" /><text x="106" y="86.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M120,82L202,82"/><rect x="206" y="60" width="122" height="12" rx="2" fill="#E0B400" fill-opacity="0.75" /><ellipse cx="206" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="215" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="224" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="233" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="242" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="251" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="260" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="269" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="278" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><ellipse cx="287" cy="66" rx="5" ry="16" class="u" stroke-width="1.8"/><path d="M290,82L287,82"/><path d="M176,82L176,130L232,130"/><circle cx="246" cy="130" r="14" /><text x="246" y="134.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M260,130L312,130L312,82"/><circle cx="176" cy="82" r="2.8" fill="currentColor" stroke="none"/><circle cx="312" cy="82" r="2.8" fill="currentColor" stroke="none"/><text x="236" y="40" text-anchor="middle" fill="currentColor" stroke="none">coil</text><text x="318" y="48" text-anchor="middle" fill="currentColor" stroke="none">core</text><text x="236" y="204" text-anchor="middle" fill="currentColor" stroke="none">key</text><path d="M100,104q3,-5 6,0t6,0"/><path d="M240,152q3,-5 6,0t6,0"/></svg>
caption: For the d.c. half, change the supply to a battery and both meters to d.c. meters.
part: 276, 30 | Soft iron core | Pushed fully in, or taken out.
part: 196, 50 | Inductor coil | About two thousand turns of thin copper wire.
part: 80, 58 | A.c. ammeter | Shows the rms current.
part: 280, 148 | A.c. voltmeter | Across the coil only.
part: 56, 194 | Low-voltage supply | The 6 V side of a transformer, never the mains.
```

**Sample readings**

| Supply and core | V, I | V/I |
|---|---|---|
| D.c., no core | 3.0 V, 100 mA | R = 30 Ω |
| D.c., core in | 3.0 V, 100 mA | R = 30 Ω |
| A.c., no core | 6.0 V, 170 mA | Z = 35 Ω |
| A.c., core in | 6.0 V, 61 mA | Z = 98 Ω |

**Result.** The core does not change the d.c. resistance. It raises the a.c. impedance from 35 Ω to 98 Ω *(sample readings)*.

**Why?** A steady current makes a steady field, and a steady field induces nothing. An alternating current keeps changing the field. The [[soft iron|soft-iron]] makes that field much stronger, so the [[self-inductance]] $L$ grows, and with it $X_L=2\pi fL$.

:::formula Impedance of a real coil
$$\begin{aligned}Z&=\frac{V_\text{rms}}{I_\text{rms}}\\&=\sqrt{R^2+(2\pi fL)^2}\end{aligned}$$
:::

```ng-numerical
id: act-find-l
title: From the meters to L
question: A coil has a d.c. resistance of {{R}} Ω. On 50 Hz a.c. its impedance is {{Z}} Ω. Find its inductance in henry.
var: R | 20 | 40 | 5
var: Z | 60 | 120 | 5
let: X = sqrt(Z*Z-R*R)
answer: X/(100*pi)
unit: H
dp: 3
tol: 3
step: $X_L=\sqrt{Z^2-R^2}=\sqrt{ {{Z}}^2-{{R}}^2}={{X:1}}\ \Omega$
step: $L=\dfrac{X_L}{2\pi f}=\dfrac{ {{X:1}} }{314}=$ **{{X/(100*pi):3}} H**
```

```ng-explain
id: act-bulb-dims
prompt: A bulb is in series with a coil on a.c. When an iron rod is pushed into the coil, the bulb becomes dim. Explain in three lines.
lines: 3
answer: The iron rod makes the magnetic field of the coil stronger, so its inductance L increases. The reactance 2πfL and the impedance increase too. For the same supply voltage the current becomes smaller, so the bulb gets dimmer.
```

**In one breath:** D.c. sees only R; a.c. sees Z = √(R² + X²); an iron core raises L, so Z rises and R does not.

## A household circuit

**Aim (Activity 3).** To assemble a household circuit with three bulbs, three (on/off) switches, a [[fuse]] and a power source.

```ng-figure
id: act-house
title: Three bulbs, three switches, one fuse
svg:
<svg viewBox="0 0 350 220" role="img" aria-label="Three bulbs in parallel between live and neutral, each with its own switch in the live side, and one fuse in the live wire" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,42L60,42"/><rect x="60" y="34" width="40" height="16" rx="3" stroke="#E0B400" stroke-width="2" /><path d="M60,42L100,42"/><path d="M100,42L316,42"/><path d="M30,190L316,190"/><circle cx="26" cy="42" r="4" /><circle cx="26" cy="190" r="4" /><text x="26" y="28" text-anchor="middle" fill="currentColor" stroke="none">L</text><text x="26" y="212" text-anchor="middle" fill="currentColor" stroke="none">N</text><text x="80" y="26" text-anchor="middle" fill="currentColor" stroke="none">fuse</text><text x="14" y="120" text-anchor="start" fill="currentColor" stroke="none">220 V a.c.</text><path d="M150,42L150,66"/><circle cx="150" cy="66" r="2.4" fill="currentColor" stroke="none"/><path d="M150,66L137,90"/><circle cx="150" cy="94" r="2.4" fill="currentColor" stroke="none"/><path d="M150,94L150,122"/><circle cx="150" cy="136" r="14" /><path d="M140.1,126.1L159.9,145.9"/><path d="M140.1,145.9L159.9,126.1"/><path d="M150,150L150,190"/><text x="126" y="78" text-anchor="middle" fill="currentColor" stroke="none">S1</text><text x="124" y="140" text-anchor="middle" fill="currentColor" stroke="none">B1</text><circle cx="150" cy="42" r="2.8" fill="currentColor" stroke="none"/><circle cx="150" cy="190" r="2.8" fill="currentColor" stroke="none"/><path d="M233,42L233,66"/><circle cx="233" cy="66" r="2.4" fill="currentColor" stroke="none"/><path d="M233,66L220,90"/><circle cx="233" cy="94" r="2.4" fill="currentColor" stroke="none"/><path d="M233,94L233,122"/><circle cx="233" cy="136" r="14" /><path d="M223.1,126.1L242.9,145.9"/><path d="M223.1,145.9L242.9,126.1"/><path d="M233,150L233,190"/><text x="209" y="78" text-anchor="middle" fill="currentColor" stroke="none">S2</text><text x="207" y="140" text-anchor="middle" fill="currentColor" stroke="none">B2</text><circle cx="233" cy="42" r="2.8" fill="currentColor" stroke="none"/><circle cx="233" cy="190" r="2.8" fill="currentColor" stroke="none"/><path d="M316,42L316,66"/><circle cx="316" cy="66" r="2.4" fill="currentColor" stroke="none"/><path d="M316,66L303,90"/><circle cx="316" cy="94" r="2.4" fill="currentColor" stroke="none"/><path d="M316,94L316,122"/><circle cx="316" cy="136" r="14" /><path d="M306.1,126.1L325.9,145.9"/><path d="M306.1,145.9L325.9,126.1"/><path d="M316,150L316,190"/><text x="292" y="78" text-anchor="middle" fill="currentColor" stroke="none">S3</text><text x="290" y="140" text-anchor="middle" fill="currentColor" stroke="none">B3</text></svg>
caption: Each bulb and its switch form one branch. The branches are in parallel between live (L) and neutral (N).
part: 80, 68 | Fuse | In the live wire, before all branches.
part: 170, 84 | Switch | One for each bulb, on the live side.
part: 262, 160 | Bulb | Each gets the full 220 V.
part: 100, 176 | Neutral wire | The common return.
```

```ng-draw
id: draw-act-house
title: Draw the household circuit
svg: ref: notes#act-house
time: 5
```

:::tip Mains safety
Wire the board with its plug **out**. The teacher checks it and switches it on. Never change a bulb or a fuse with the supply on.
:::

**Which fuse?** The fuse sits in the [[live wire|live-wire]], never in the [[neutral|neutral-wire]]. To choose it, add the powers, find the current, then take the next fuse a little above it.

:::skeleton Worked calculation: three 40 W bulbs
**Total power:** $P=3\times40=120$ W

$$\begin{aligned}I&=\frac PV=\frac{120}{220}\\&=\boxed{0.55\ \text{A}}\end{aligned}$$

**Fuse:** 1 A. A 5 A fuse would let a dangerous current pass without melting.
:::

```ng-fill
id: act-house-why
title: What goes wrong otherwise?
cols: If you did this | Then
row: Bulbs in series | [[each gets only a part of 220 V; one fused bulb puts out all]]
row: Switch in the neutral wire | [[the bulb goes off but its holder stays live]]
row: Fuse in the neutral wire | [[it melts, yet the circuit is still joined to live]]
row: Thick copper wire as a fuse | [[it never melts, so the wiring overheats]]
```

```ng-video
id: video-overload
title: Overload & short circuit: Domestic circuits (Part 3) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=qVbBRppSpzE
channel: Khan Academy India - English
note: Then write one line each: how does an overload differ from a short circuit, and what does the fuse do in both?
```

<aside class="side-note"><b>Side note:</b> A fuse or a circuit breaker protects the wiring. It does not protect you: a few hundredths of an ampere through the chest can disturb the rhythm of the heart, and a 5 A fuse would never notice. Modern homes add a residual current device, which compares live and neutral and cuts off when about 30 mA goes missing.</aside>

```ng-numerical
id: act-fuse
title: Choose the fuse
question: A 220 V circuit runs {{n}} bulbs of {{P}} W and a fan of {{F}} W together. What current does it draw?
var: n | 2 | 6 | 1
var: P | 40 | 100 | 20
var: F | 60 | 80 | 5
answer: (n*P+F)/220
unit: A
dp: 2
tol: 2
step: Total power $={{n}}\times{{P}}+{{F}}={{n*P+F}}$ W
step: $I=\dfrac{ {{n*P+F}} }{220}=$ **{{(n*P+F)/220:2}} A**. Choose the next standard fuse above this.
```

```ng-mnemonic
id: act-live-side
title: Where do switch and fuse go?
trick: **S**witch and **F**use: on the **S**ide with the **F**orce (the live wire)
meaning: Switch and fuse both sit in the **live** wire, so that off means dead.
prompt: In which wire do the switch and the fuse go, and why?
```

```ng-mnemonic
id: act-meters
title: How to join the two meters
trick: **A**mmeter: **A**long the path. **V**oltmeter: **V**isits from outside.
meaning: The ammeter is in series, part of the path. The voltmeter is in parallel, added from outside across two points.
prompt: Which meter goes in series and which in parallel?
```

**In one breath:** Bulbs in parallel, a switch in each branch and one fuse, all on the live side; the fuse is just above I = P/V.
