# Ch 3 · Chemical Kinetics

Diamond should turn into graphite. Thermodynamics says so, and yet no ring has ever crumbled into pencil lead. Hydrogen and oxygen can share a flask for years, and then one spark makes them explode. Whether a change *can* happen is one matter; how *fast* is another, and it is the subject of this chapter. Ask one question in every section: ***what is holding the reaction back?***

*Read beside the book:* [NCERT Chemistry Part I, Unit 3](https://ncert.nic.in/textbook/pdf/lech103.pdf). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Molarity and moles** (Class 11, Some Basic Concepts of Chemistry).
- **Logarithms and the slope of a straight line** (Class 11 Maths).
- **Enthalpy change of a reaction** (Class 11, Thermodynamics).
- **Partial pressure**: at fixed volume and temperature it is proportional to concentration (Class 11).
:::

## How fast is a reaction?

*NCERT 3.1 · Fig. 3.1 · Example 3.1 · Intext 3.1, 3.2 · Exercise 3.8*

Silver chloride forms in an instant; iron takes months to rust. The [[rate of a reaction|rate-of-reaction]] puts a number on this: how much the concentration changes in unit time.

Suppose R turns into P, and [R] falls from 0.80 to 0.40 mol L⁻¹ in 30 minutes. The **average rate** is the change divided by the time:

:::formula Average rate
$r_\text{av}=-\dfrac{\Delta[R]}{\Delta t}=+\dfrac{\Delta[P]}{\Delta t}$

Unit: mol L$^{-1}$ s$^{-1}$, or atm s$^{-1}$ if a gas is followed by its pressure.
:::

$\Delta[R]$ is negative, because the reactant is going. The minus sign makes the rate positive.

```ng-figure
id: conc-time
title: Concentration against time
svg:
<svg viewBox="0 0 344 216" role="img" aria-label="Concentration against time for a reactant and a product, with a chord and a tangent" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,176L44,21"/><path d="M44.0,14.0L47.6,22.0L40.4,22.0Z" fill="currentColor" stroke="none"/><path d="M44,176L327,176"/><path d="M334.0,176.0L326.0,179.6L326.0,172.4Z" fill="currentColor" stroke="none"/><path d="M44.0,32.0L50.8,44.0L57.5,54.9L64.2,65.0L71.0,74.2L77.8,82.6L84.5,90.4L91.2,97.5L98.0,104.0L104.8,110.0L111.5,115.5L118.2,120.5L125.0,125.1L131.8,129.3L138.5,133.2L145.2,136.7L152.0,140.0L158.8,143.0L165.5,145.7L172.2,148.2L179.0,150.5L185.8,152.7L192.5,154.6L199.2,156.4L206.0,158.0L212.8,159.5L219.5,160.9L226.2,162.1L233.0,163.3L239.8,164.3L246.5,165.3L253.2,166.2L260.0,167.0L266.8,167.7L273.5,168.4L280.2,169.1L287.0,169.6L293.8,170.2L300.5,170.6L307.2,171.1L314.0,171.5" stroke-width="2.4" class="u"/><path d="M44.0,176.0L50.8,164.0L57.5,153.1L64.2,143.0L71.0,133.8L77.8,125.4L84.5,117.6L91.2,110.5L98.0,104.0L104.8,98.0L111.5,92.5L118.2,87.5L125.0,82.9L131.8,78.7L138.5,74.8L145.2,71.3L152.0,68.0L158.8,65.0L165.5,62.3L172.2,59.8L179.0,57.5L185.8,55.3L192.5,53.4L199.2,51.6L206.0,50.0L212.8,48.5L219.5,47.1L226.2,45.9L233.0,44.7L239.8,43.7L246.5,42.7L253.2,41.8L260.0,41.0L266.8,40.3L273.5,39.6L280.2,38.9L287.0,38.4L293.8,37.8L300.5,37.4L307.2,36.9L314.0,36.5" stroke-width="1.8"/><path d="M44,32L152,140" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="44" cy="32" r="4" fill="currentColor" stroke="none"/><circle cx="152" cy="140" r="4" fill="currentColor" stroke="none"/><path d="M166.4,148.852L283.76,176" stroke-width="2.4" stroke="#E0B400"/><circle cx="206" cy="158" r="4" fill="#E0B400" stroke="none"/><text x="322" y="28" text-anchor="end" fill="currentColor" stroke="none">product P</text><text x="320" y="154" text-anchor="end" fill="currentColor" stroke="none">reactant R</text><text x="190" y="206" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="20" y="96" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 20 96)">concentration</text></svg>
caption: The slope of the dashed chord is an average rate. The slope of the gold tangent is the rate at one instant.
part: 88, 104 | Reactant curve | It falls fast at first, then levels off as R runs out.
part: 180, 60 | Product curve | [P] rises as the mirror image, because one P forms for each R lost.
part: 122, 82 | Chord | It joins two points: the average rate between two times.
part: 214, 130 | Tangent | It touches at one point: the rate at that moment.
```

Work out the rest of the run yourself.

```ng-fill
id: average-rates
title: The average rate falls as R is used up
cols: From → to (min) | [R] (mol L⁻¹) | Average rate (mol L⁻¹ min⁻¹)
row: 0 → 30 | 0.80 → 0.40 | 0.0133
row: 30 → 60 | 0.40 → 0.20 | [[0.0067]]
row: 60 → 90 | 0.20 → 0.10 | [[0.0033]]
row: 90 → 120 | 0.10 → 0.05 | [[0.0017]]
```

**In one breath:** The average rate is the change in concentration divided by the time taken. It falls during a reaction because the reactant is being used up.

## The rate at one instant

*NCERT 3.1 · Fig. 3.2*

An average hides what happens in between. Make the time gap smaller and smaller and the chord becomes a tangent. Its slope is the **[[instantaneous rate|instantaneous-rate]]**:

$$r_\text{inst}=-\frac{d[R]}{dt}=+\frac{d[P]}{dt}$$

To read it from a graph, draw the [[tangent]] at the time you want. Extend it until it meets both axes, then divide the height by the base.

```ng-figure
id: tangent-rate
title: Reading a rate from a tangent
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Tangent drawn at 30 minutes on a concentration against time curve, meeting both axes" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,172L44,21"/><path d="M44.0,14.0L47.6,22.0L40.4,22.0Z" fill="currentColor" stroke="none"/><path d="M44,172L327,172"/><path d="M334.0,172.0L326.0,175.6L326.0,168.4Z" fill="currentColor" stroke="none"/><path d="M44.0,28.0L50.9,35.5L57.8,42.5L64.7,49.2L71.6,55.6L78.5,61.6L85.4,67.3L92.3,72.7L99.2,77.9L106.1,82.7L113.0,87.4L119.9,91.7L126.8,95.9L133.7,99.8L140.6,103.6L147.5,107.1L154.4,110.5L161.3,113.7L168.2,116.7L175.1,119.5L182.0,122.3L188.9,124.8L195.8,127.3L202.7,129.6L209.6,131.8L216.5,133.9L223.4,135.8L230.3,137.7L237.2,139.5L244.1,141.2L251.0,142.8L257.9,144.3L264.8,145.7L271.7,147.1L278.6,148.4L285.5,149.6L292.4,150.7L299.3,151.8L306.2,152.9L313.1,153.9L320.0,154.8" stroke-width="2.4" class="u"/><path d="M44,50.14L263.9,172" stroke-width="2.2" stroke="#E0B400"/><circle cx="134" cy="100" r="5" fill="#E0B400" stroke="none"/><text x="38" y="54" text-anchor="end" fill="currentColor" stroke="none">0.68</text><text x="38" y="32" text-anchor="end" fill="currentColor" stroke="none">0.80</text><text x="264" y="190" text-anchor="middle" fill="currentColor" stroke="none">73</text><text x="134" y="190" text-anchor="middle" fill="currentColor" stroke="none">30</text><path d="M134,172L134,106" stroke-width="1" stroke-dasharray="2 3"/><text x="150" y="92" text-anchor="start" fill="currentColor" stroke="none">touches at 30 min</text><text x="176" y="208" text-anchor="middle" fill="currentColor" stroke="none">time (min)</text><text x="12" y="118" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 12 118)">[R] (mol/L)</text></svg>
caption: The tangent at 30 minutes meets the axes at 0.68 mol L⁻¹ and 73 minutes. Those two numbers give the rate.
part: 72, 100 | Height | 0.68 mol L⁻¹: where the tangent meets the concentration axis.
part: 214, 158 | Base | 73 min: where the tangent meets the time axis.
part: 112, 122 | The point | The tangent touches the curve only at 30 minutes.
```

$$r=\frac{0.68}{73}=0.0093\ \text{mol L}^{-1}\,\text{min}^{-1}$$

This lies between the averages just before (0.0133) and just after (0.0067).

:::tip Use a long tangent
Read two points far apart on the tangent, not on the curve. A short line makes a small reading error into a large one.
:::

```ng-explain
id: why-tangent
prompt: In three lines, explain why the average rate from 0 to 60 minutes cannot tell you the rate at 30 minutes, and how you would find that rate from a graph.
lines: 3
answer: The rate changes all the time, and an average is one number for the whole interval. Draw the tangent to the concentration–time curve at 30 minutes. Its slope, taken as positive, is the instantaneous rate.
```

**In one breath:** The instantaneous rate is the slope of the tangent to the concentration–time curve at that moment, taken as positive.

## One reaction, one rate

*NCERT 3.1 · Example 3.2*

In $\ce{2N2O5 -> 4NO2 + O2}$, four molecules of $\ce{NO2}$ form while two of $\ce{N2O5}$ vanish. So the curves have different slopes. Divide each slope by its coefficient and they all agree.

```ng-figure
id: three-slopes
title: Three slopes, one reaction
svg:
<svg viewBox="0 0 344 216" role="img" aria-label="N2O5 falls while NO2 rises twice as fast and O2 rises half as fast" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,176L44,19"/><path d="M44.0,12.0L47.6,20.0L40.4,20.0Z" fill="currentColor" stroke="none"/><path d="M44,176L327,176"/><path d="M334.0,176.0L326.0,179.6L326.0,172.4Z" fill="currentColor" stroke="none"/><path d="M44.0,106.0L50.4,112.6L56.8,118.5L63.1,123.9L69.5,128.8L75.9,133.3L82.2,137.3L88.6,140.9L95.0,144.2L101.4,147.2L107.8,149.9L114.1,152.4L120.5,154.6L126.9,156.6L133.2,158.4L139.6,160.1L146.0,161.6L152.4,162.9L158.8,164.2L165.1,165.3L171.5,166.3L177.9,167.2L184.2,168.0L190.6,168.8L197.0,169.4L203.4,170.1L209.8,170.6L216.1,171.1L222.5,171.6L228.9,172.0L235.2,172.4L241.6,172.7L248.0,173.0L254.4,173.3L260.8,173.6L267.1,173.8L273.5,174.0L279.9,174.2L286.2,174.4L292.6,174.5L299.0,174.6" stroke-width="2.4"/><path d="M44.0,176.0L50.4,162.8L56.8,150.9L63.1,140.1L69.5,130.3L75.9,121.5L82.2,113.4L88.6,106.2L95.0,99.6L101.4,93.6L107.8,88.2L114.1,83.3L120.5,78.8L126.9,74.8L133.2,71.2L139.6,67.9L146.0,64.9L152.4,62.2L158.8,59.7L165.1,57.5L171.5,55.5L177.9,53.6L184.2,52.0L190.6,50.5L197.0,49.1L203.4,47.9L209.8,46.8L216.1,45.7L222.5,44.8L228.9,44.0L235.2,43.3L241.6,42.6L248.0,42.0L254.4,41.4L260.8,40.9L267.1,40.4L273.5,40.0L279.9,39.6L286.2,39.3L292.6,39.0L299.0,38.7" stroke-width="2.4" class="u"/><path d="M44.0,176.0L50.4,172.7L56.8,169.7L63.1,167.0L69.5,164.6L75.9,162.4L82.2,160.4L88.6,158.5L95.0,156.9L101.4,155.4L107.8,154.0L114.1,152.8L120.5,151.7L126.9,150.7L133.2,149.8L139.6,149.0L146.0,148.2L152.4,147.5L158.8,146.9L165.1,146.4L171.5,145.9L177.9,145.4L184.2,145.0L190.6,144.6L197.0,144.3L203.4,144.0L209.8,143.7L216.1,143.4L222.5,143.2L228.9,143.0L235.2,142.8L241.6,142.6L248.0,142.5L254.4,142.3L260.8,142.2L267.1,142.1L273.5,142.0L279.9,141.9L286.2,141.8L292.6,141.7L299.0,141.7" stroke-width="2.4" stroke="#E0B400"/><text x="330" y="30" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">NO₂</text><text x="330" y="132" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">O₂</text><text x="52" y="99" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">N₂O₅</text><text x="36" y="110" text-anchor="end" fill="currentColor" stroke="none">0.2</text><text x="36" y="41" text-anchor="end" fill="currentColor" stroke="none">0.4</text><path d="M40,36L44,36"/><path d="M40,106L44,106"/><text x="36" y="180" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="186" y="206" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="12" y="140" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 12 140)">mol/L</text></svg>
caption: Starting with 0.2 mol L⁻¹ of N₂O₅, NO₂ climbs to 0.4 and O₂ to 0.1 mol L⁻¹.
part: 146, 62 | NO₂: steepest | It forms twice as fast as N₂O₅ disappears. Divide its slope by 4.
part: 104, 134 | N₂O₅: falling | Its slope is negative. Divide by 2 and change the sign.
part: 236, 130 | O₂: gentlest | Its coefficient is 1, so its slope is the rate itself.
```

:::formula Rate of reaction
For $\ce{aA + bB -> cC + dD}$:

Rate $=-\dfrac{1}{a}\dfrac{\Delta[\ce{A}]}{\Delta t}=-\dfrac{1}{b}\dfrac{\Delta[\ce{B}]}{\Delta t}$

$=+\dfrac{1}{c}\dfrac{\Delta[\ce{C}]}{\Delta t}=+\dfrac{1}{d}\dfrac{\Delta[\ce{D}]}{\Delta t}$
:::

:::skeleton Worked example: rates from stoichiometry
*In $\ce{2N2O5 -> 4NO2 + O2}$, the concentration of $\ce{N2O5}$ falls from 0.50 to 0.40 mol L$^{-1}$ in 100 s. Find the rate of reaction and the rate of formation of $\ce{NO2}$.*

Rate of disappearance of $\ce{N2O5}=\dfrac{0.50-0.40}{100}=1.0\times10^{-3}$ mol L$^{-1}$ s$^{-1}$ [1]

Rate of reaction $=\dfrac{1}{2}\times1.0\times10^{-3}=$ **$5.0\times10^{-4}$ mol L$^{-1}$ s$^{-1}$** [1]

Rate of formation of $\ce{NO2}=4\times5.0\times10^{-4}=$ **$2.0\times10^{-3}$ mol L$^{-1}$ s$^{-1}$** [1]
:::

:::tip Two different rates
"Rate of reaction" and "rate of disappearance of $\ce{N2O5}$" are different numbers whenever the coefficient is not 1. Read which one the question asks for.
:::

```ng-numerical
id: rate-stoichiometry
title: Rates from the equation, fresh numbers
question: In $\ce{2N2O5 -> 4NO2 + O2}$, $\ce{N2O5}$ disappears at {{r}} × 10⁻⁴ mol L⁻¹ s⁻¹. At what rate is $\ce{NO2}$ formed (in 10⁻⁴ mol L⁻¹ s⁻¹)?
var: r | 1.0 | 8.0 | 0.5
answer: 2*r
unit: × 10⁻⁴ mol L⁻¹ s⁻¹
dp: 1
step: Rate $=-\dfrac12\dfrac{d[\ce{N2O5}]}{dt}=\dfrac14\dfrac{d[\ce{NO2}]}{dt}$
step: $\dfrac{d[\ce{NO2}]}{dt}=\dfrac42\times{{r}}$
step: $=$ **{{2*r:1}} × 10⁻⁴ mol L⁻¹ s⁻¹**
```

**In one breath:** Divide each species' rate of change by its coefficient and every species gives the same rate of reaction.

## What can change the rate?

*NCERT 3.2, 3.2.1 · Exercise 3.5*

Molecules must meet, and meet hard enough. So four things matter:

- **Concentration** (or pressure, for gases): more molecules, more meetings.
- **Temperature**: harder meetings.
- **A [[catalyst]]**: an easier path.
- **Surface area**, when a solid takes part: only the outside can be reached.

```ng-figure
id: cut-the-cube
title: Cutting makes surface
svg:
<svg viewBox="0 0 344 150" role="img" aria-label="One cube of 1 cm side has 6 square cm of surface; cut into 8 it has 12" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,50h56v56h-56Z" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M40,50l19.6,-19.6h56l-19.6,19.6Z" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M96,50l19.6,-19.6v56l-19.6,19.6Z" class="uf" fill="currentColor" fill-opacity="0.40"/><path d="M134,78L171,78"/><path d="M178.0,78.0L170.0,81.6L170.0,74.4Z" fill="currentColor" stroke="none"/><path d="M204,34h28v28h-28Z" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M204,34l9.8,-9.8h28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M232,34l9.8,-9.8v28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.40"/><path d="M204,80h28v28h-28Z" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M204,80l9.8,-9.8h28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M232,80l9.8,-9.8v28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.40"/><path d="M250,34h28v28h-28Z" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M250,34l9.8,-9.8h28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M278,34l9.8,-9.8v28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.40"/><path d="M250,80h28v28h-28Z" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M250,80l9.8,-9.8h28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M278,80l9.8,-9.8v28l-9.8,9.8Z" class="uf" fill="currentColor" fill-opacity="0.40"/><text x="78" y="130" text-anchor="middle" fill="currentColor" stroke="none">surface 6 cm²</text><text x="250" y="144" text-anchor="middle" fill="currentColor" stroke="none">8 pieces: 12 cm²</text></svg>
caption: A cube of side 1 cm cut into eight. The mass is the same but the surface has doubled.
part: 62, 72 | Whole cube | 6 faces of 1 cm² each: 6 cm² in contact with the other reactant.
part: 156, 58 | Three cuts | Each cut opens two new faces of 1 cm².
part: 316, 62 | Eight pieces | 8 × 6 × 0.25 cm² = 12 cm².
```

Teeth do this to food before any enzyme touches it.

```ng-fill
id: which-factor
title: Name the factor at work
cols: What you see | Which factor?
row: Milk keeps for days in a fridge | [[temperature]]
row: Chips of zinc fizz faster than a lump | [[surface area]]
row: A splint glows brighter in pure oxygen | [[concentration]]
row: A pinch of MnO₂ makes H₂O₂ foam | [[catalyst]]
```

**In one breath:** Concentration, temperature, a catalyst and the surface of a solid set the rate, because they set how often and how hard the particles meet.

## The rate law

*NCERT 3.2.2 · Eq. 3.4 · Exercises 3.2, 3.6, 3.9*

How strongly does the rate depend on each concentration? Powers say it:

:::formula Rate law
Rate $=k[\ce{A}]^x[\ce{B}]^y$

$x$, $y$ = powers found by experiment; $k$ = [[rate constant|rate-constant]] = the rate when every concentration is 1 mol L$^{-1}$
:::

This is the **[[rate law|rate-law]]**. Its powers **cannot be read from the balanced equation**. Sometimes they match it, sometimes not:

- $\ce{2NO + O2 -> 2NO2}$: rate $=k[\ce{NO}]^2[\ce{O2}]$. They match.
- $\ce{CHCl3 + Cl2 -> CCl4 + HCl}$: rate $=k[\ce{CHCl3}][\ce{Cl2}]^{1/2}$. They do not.

Keep *rate* and *k* apart. The rate falls as the reactants are used up. $k$ stays the same until you change the temperature or add a catalyst.

```ng-numerical
id: rate-law-factor
title: How much faster? Fresh numbers
question: For rate $=k[\ce A]^2[\ce B]$, [A] is multiplied by {{a}} and [B] by {{b}}. By what factor does the rate change?
var: a | 0.5 | 3 | 0.5
var: b | 0.5 | 4 | 0.5
answer: a^2*b
unit: times
dp: 2
step: New rate $=k({{a}}[\ce A])^2({{b}}[\ce B])$
step: Factor $=({{a}})^2\times{{b}}=$ **{{a^2*b:2}}**
```

**In one breath:** Rate = k × concentrations raised to powers found by experiment. The rate changes as the mixture is used up, but k does not.

## Finding the powers: change one thing at a time

*NCERT 3.2.2 · Table 3.2 · Exercises 3.10, 3.11, 3.12*

In the **initial rate method** you change one starting concentration, keep the others fixed and compare the first rates.

```ng-figure
id: order-bars
title: What doubling does
svg:
<svg viewBox="0 0 344 192" role="img" aria-label="Rate when concentration is made one, two and three times, for orders zero, one and two" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,150L334,150"/><text x="56" y="168" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">order 0</text><rect x="14" y="138" width="24" height="12" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="26" y="133" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×1</text><rect x="44" y="138" width="24" height="12" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="56" y="133" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×1</text><rect x="74" y="138" width="24" height="12" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="86" y="133" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×1</text><text x="172" y="168" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">order 1</text><rect x="130" y="138" width="24" height="12" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="142" y="133" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×1</text><rect x="160" y="126" width="24" height="24" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="172" y="121" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×2</text><rect x="190" y="114" width="24" height="36" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="202" y="109" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×3</text><text x="288" y="168" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">order 2</text><rect x="246" y="138" width="24" height="12" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="258" y="133" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×1</text><rect x="276" y="102" width="24" height="48" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="288" y="97" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×4</text><rect x="306" y="42" width="24" height="108" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><text x="318" y="37" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">×9</text><text x="172" y="188" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">bars: rate for [A] × 1, × 2, × 3</text><text x="14" y="24" text-anchor="start" fill="currentColor" stroke="none">rate</text></svg>
caption: The gold bar is the rate when [A] is doubled. It gives the order at once: ×1, ×2 or ×4.
part: 24, 104 | Order 0 | The rate does not notice the concentration.
part: 142, 94 | Order 1 | Double the concentration, double the rate.
part: 256, 84 | Order 2 | Double it and the rate goes up 4 times; triple it, 9 times.
```

:::skeleton Worked example: order from initial rates
*For $\ce{A + B -> products}$:*

| Expt | [A], [B] (mol L⁻¹) | Rate (mol L⁻¹ s⁻¹) |
|---|---|---|
| 1 | 0.10, 0.10 | $2.0\times10^{-3}$ |
| 2 | 0.20, 0.10 | $8.0\times10^{-3}$ |
| 3 | 0.10, 0.20 | $4.0\times10^{-3}$ |

*Find the rate law and the rate constant.*

Experiments 1 and 2: [B] constant, [A] doubles, rate becomes 4 times, so order in A = 2 [1]

Experiments 1 and 3: [A] constant, [B] doubles, rate doubles, so order in B = 1. Rate $=k[\ce{A}]^2[\ce{B}]$ [1]

From experiment 1: $k=\dfrac{2.0\times10^{-3}}{(0.10)^2(0.10)}=$ **2.0 L$^2$ mol$^{-2}$ s$^{-1}$** [1]
:::

```ng-steps
id: order-from-initial-rates
title: Finding the order from initial-rate data
step: Pick two experiments in which **only [A] changes** and [B] stays the same.
step: Find how many times [A] changed and how many times the rate changed.
step: If [A] × $n$ gives rate × $n^x$, the order in A is $x$ (×2 → ×4 means $x=2$; ×2 → ×2 means $x=1$; no change means $x=0$).
step: Repeat with a pair where only [B] changes to get $y$.
step: Write rate $=k[\ce A]^x[\ce B]^y$, then put one experiment's numbers in to find $k$ **with units**.
```

```ng-video
id: watch-rate-law
title: Rate law and reaction order | Grade 12 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=ENbx8c0Jqwc
channel: Khan Academy India - English
note: Then cover the screen, take the three experiments of the worked example above and find each order and $k$, with its units, on paper.
```

:::tip When the factor is not a whole number
If [A] × 4 gives rate × 8, then $4^x=8$, so $x=\dfrac{\log 8}{\log 4}=1.5$. Taking logs always works.
:::

```ng-fill
id: read-the-order
title: Read the order from the factor
cols: Change | Rate becomes | Order
row: [A] × 2 | × 4 | [[2]]
row: [A] × 3 | × 3 | [[1]]
row: [A] × 5 | × 1 | [[0]]
row: [A] × 4 | × 2 | [[1/2]]
row: [A] × 2 | × 1/2 | [[−1]]
```

**In one breath:** Change one concentration, hold the rest and compare initial rates. The factor in the rate is the factor in concentration raised to the order.

## Order, and what the unit of k tells you

*NCERT 3.2.3 · Table 3.3 · Examples 3.3, 3.4 · Intext 3.3, 3.4 · Exercises 3.1, 3.4*

Add the powers and you have the **[[order|order-of-reaction]]** of the reaction: $x+y$. It can be 0, 1, 2 or 3, a fraction, and for one reactant even negative. For rate $=k[\ce A]^{3/2}[\ce B]^{-1}$ the order is $\tfrac32-1=\tfrac12$.

The rate always has the unit mol L⁻¹ s⁻¹, so $k$ must supply whatever the concentrations leave out. Its unit gives the order away.

:::formula Unit of the rate constant
Unit of $k=(\text{mol L}^{-1})^{1-n}\,\text{s}^{-1}$ for order $n$
:::

```ng-fill
id: units-of-k-fill
title: The unit names the order
cols: Order | Unit of k
row: 0 | [[mol L⁻¹ s⁻¹]]
row: 1 | [[s⁻¹]]
row: 2 | [[L mol⁻¹ s⁻¹]]
row: 3/2, with pressure in bar and time in min | [[bar⁻¹ᐟ² min⁻¹]]
```

```ng-graph
id: rate-vs-conc
title: Rate against concentration for any order
x: [A] (mol L⁻¹) | 0 | 2
y: rate (mol L⁻¹ s⁻¹) | 0 | 4
curve: rate | k*x^n
slider: n | order | 0 | 3 | 0.5 | 1
slider: k | $k$ | 0.5 | 2 | 0.5 | 1
preset: Zero order | n=0, k=1
preset: First order | n=1, k=1
preset: Second order | n=2, k=1
note: At [A] = 1 every curve passes through the value of $k$: that is what a rate constant means.
```

**In one breath:** The order is the sum of the powers in the rate law, and the unit of k tells you which order you have.

## One step at a time: molecularity

*NCERT 3.2.4*

Why does the rate law ignore the balanced equation? Because most reactions do not happen in one go. The path is a series of steps, the **[[mechanism|reaction-mechanism]]**.

A step that happens in a single event is an **[[elementary reaction|elementary-reaction]]**. The number of particles that must come together in it is its **[[molecularity]]**.

```ng-figure
id: molecularity-panels
title: One, two or three
svg:
<svg viewBox="0 0 344 150" role="img" aria-label="One molecule breaking up, two molecules meeting, three molecules meeting at one point" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M116,14L116,132" stroke-width="1" stroke-dasharray="2 4"/><path d="M228,14L228,132" stroke-width="1" stroke-dasharray="2 4"/><circle cx="48" cy="60" r="11" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="68" cy="60" r="11" fill="#E0B400" fill-opacity="0.8"/><path d="M34,60L21,60"/><path d="M14.0,60.0L22.0,56.4L22.0,63.6Z" fill="currentColor" stroke="none"/><path d="M82,60L95,60"/><path d="M102.0,60.0L94.0,63.6L94.0,56.4Z" fill="currentColor" stroke="none"/><circle cx="142" cy="60" r="11" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M155,60L161,60"/><path d="M168.0,60.0L160.0,63.6L160.0,56.4Z" fill="currentColor" stroke="none"/><circle cx="202" cy="60" r="11" fill="#E0B400" fill-opacity="0.8"/><path d="M189,60L183,60"/><path d="M176.0,60.0L184.0,56.4L184.0,63.6Z" fill="currentColor" stroke="none"/><circle cx="252" cy="36" r="11" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M262,44L267.6,48.6"/><path d="M273.0,53.0L264.5,50.7L269.1,45.1Z" fill="currentColor" stroke="none"/><circle cx="318" cy="36" r="11" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M308,44L302.4,48.6"/><path d="M297.0,53.0L300.9,45.1L305.5,50.7Z" fill="currentColor" stroke="none"/><circle cx="285" cy="96" r="11" fill="#E0B400" fill-opacity="0.8"/><path d="M285,83L285,77"/><path d="M285.0,70.0L288.6,78.0L281.4,78.0Z" fill="currentColor" stroke="none"/><text x="58" y="112" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">one</text><text x="172" y="112" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two</text><text x="285" y="130" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">three</text><text x="58" y="128" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">falls apart</text><text x="172" y="128" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">collide</text><text x="285" y="146" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">very rare</text></svg>
caption: Molecularity counts the particles in one step: unimolecular, bimolecular, termolecular.
part: 58, 32 | Unimolecular | One particle breaks up by itself, as in NH₄NO₂ → N₂ + 2H₂O.
part: 172, 32 | Bimolecular | Two particles collide, as in 2HI → H₂ + I₂. This is the commonest kind.
part: 252, 74 | Termolecular | Three meet at the same instant, as in 2NO + O₂ → 2NO₂. Rare and slow.
```

Four particles practically never meet at one point at one instant. So when an equation shows ten particles, as $\ce{KClO3 + 6FeSO4 + 3H2SO4}$ does, the reaction must go in several steps. Its measured order is only 2.

```ng-fill
id: count-molecularity
title: Count the molecularity of each step
cols: Elementary step | Molecularity
row: $\ce{O3 -> O2 + O}$ | [[1]]
row: $\ce{H2O2 + I- ->}$ products | [[2]]
row: $\ce{2NO + O2 -> 2NO2}$ | [[3]]
row: $\ce{F + NO2 -> NO2F}$ | [[2]]
```

**In one breath:** Molecularity is the number of particles that meet in one elementary step: 1, 2 or, rarely, 3.

## The slowest step decides

*NCERT 3.2.4 · rate-determining step*

Water poured through two funnels comes out at the pace of the narrower one. A reaction in steps goes at the pace of its slowest step, the **[[rate-determining step|rate-determining-step]]**.

Iodide ions help hydrogen peroxide break up, $\ce{2H2O2 -> 2H2O + O2}$, in two steps:

1. $\ce{H2O2 + I- -> H2O + IO-}$ (slow)
2. $\ce{H2O2 + IO- -> H2O + I- + O2}$ (fast)

Only the slow step counts, so rate $=k[\ce{H2O2}][\ce{I-}]$: first order in each.

```ng-figure
id: two-hills
title: Two steps, two hills
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Energy profile of a two-step reaction: a high first hill, a valley, then a low second hill" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,180L34,19"/><path d="M34.0,12.0L37.6,20.0L30.4,20.0Z" fill="currentColor" stroke="none"/><path d="M34,180L327,180"/><path d="M334.0,180.0L326.0,183.6L326.0,176.4Z" fill="currentColor" stroke="none"/><path d="M46,124C79,124 87,42 120,42C150,42 156,104 186,104C208,104 214,78 236,78C268,78 274,156 306,156" class="u" stroke-width="2.6"/><path d="M46,124L120,124" stroke-width="1" stroke-dasharray="3 3"/><path d="M120,115L120,53" stroke="#E0B400"/><path d="M120.0,46.0L123.6,54.0L116.4,54.0Z" fill="#E0B400" stroke="none"/><path d="M120.0,122.0L116.4,114.0L123.6,114.0Z" fill="#E0B400" stroke="none"/><text x="120" y="30" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">slow step</text><text x="240" y="62" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">fast step</text><text x="186" y="128" text-anchor="middle" fill="currentColor" stroke="none">IO⁻</text><text x="58" y="146" text-anchor="middle" fill="currentColor" stroke="none">start</text><text x="306" y="174" text-anchor="middle" fill="currentColor" stroke="none">end</text><text x="180" y="204" text-anchor="middle" fill="currentColor" stroke="none">progress of the reaction</text><text x="18" y="96" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 18 96)">energy</text></svg>
caption: The first hill is the higher climb, so it sets the pace. IO⁻ sits in the valley between the steps.
part: 82, 62 | Slow step | The highest climb of the journey: this step decides the rate.
part: 186, 86 | Valley: IO⁻ | An intermediate: made in step 1, used in step 2.
part: 280, 104 | Fast step | Its climb from the valley is small, so it does not limit anything.
```

$\ce{IO-}$ is made and then used: a **[[reaction intermediate|reaction-intermediate]]**. $\ce{I-}$ is used and then given back: a **catalyst**. Neither appears in the overall equation.

```ng-explain
id: find-the-slow-step
prompt: For $\ce{NO2 + CO -> NO + CO2}$ the measured rate law is rate $=k[\ce{NO2}]^2$. What does this say about the slow step, and about where CO reacts?
lines: 3
answer: Two NO₂ molecules collide in the slow step, because the rate depends on the square of [NO₂]. CO is not in the rate law, so it reacts only after the slow step, in a fast one.
```

**In one breath:** The slowest step sets the rate and the order. An intermediate is made and then used; a catalyst is used and then given back.

## Order and molecularity side by side

*NCERT 3.2.4 · summary of the differences*

For an elementary reaction the two are equal, so they get mixed up. Order is *measured* for the reaction as a whole. Molecularity is *counted* for one step.

```ng-compare
id: order-vs-molecularity
title: Order vs molecularity
cols: Order | Molecularity
row: Defined as | sum of powers in the rate law | number of species colliding in one elementary step
row: Found by | experiment only | the mechanism (theory)
row: Values | 0, fractions, whole numbers | 1, 2 or 3 only; never zero
row: Applies to | elementary and complex reactions | elementary steps only
```

```ng-mnemonic
id: order-observed
title: Order or molecularity?
trick: **O**rder is **O**bserved; **M**olecularity comes from the **M**echanism
meaning: Order is found by experiment (and can be zero or fractional); molecularity counts the species in one elementary step (1, 2 or 3).
prompt: Which one is found by experiment: order or molecularity?
```

```ng-fill
id: order-or-molecularity
title: Order or molecularity? Fill the gaps
cols: Statement | Order or molecularity?
row: Can be zero or a fraction | [[order]]
row: Counted from one elementary step | [[molecularity]]
row: Found only by experiment | [[order]]
row: Has no meaning for a complex reaction as a whole | [[molecularity]]
row: $\ce{H2O2}$ with $\ce{I-}$: 1 in each, 2 overall | [[order (from the slow step)]]
```

**In one breath:** Order is measured for the whole reaction and can be zero or a fraction. Molecularity is counted for one step and is always a whole number.

## Zero order: when the surface is full

*NCERT 3.3, 3.3.1 · Fig. 3.3 · Exercise 3.3*

Ammonia breaks up on hot platinum: $\ce{2NH3 -> N2 + 3H2}$. At high pressure every place on the metal is taken. Extra molecules only join the queue.

```ng-figure
id: full-surface
title: Every place is taken
svg:
<svg viewBox="0 0 344 168" role="img" aria-label="Ammonia molecules cover every place on a hot platinum surface while others wait above" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="116" width="304" height="26" fill="currentColor" fill-opacity="0.3" stroke="none"/><circle cx="40" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="69.3" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="98.6" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="127.9" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="157.2" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="186.5" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="215.8" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="245.1" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="274.4" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="303.7" cy="104" r="10" fill="#E0B400" fill-opacity="0.8"/><circle cx="52" cy="30" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="98" cy="56" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="140" cy="26" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="186" cy="54" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="236" cy="30" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="292" cy="54" r="9" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M98,68L98,79"/><path d="M98.0,86.0L94.4,78.0L101.6,78.0Z" fill="currentColor" stroke="none"/><path d="M186,66L186,79"/><path d="M186.0,86.0L182.4,78.0L189.6,78.0Z" fill="currentColor" stroke="none"/><path d="M292,66L292,79"/><path d="M292.0,86.0L288.4,78.0L295.6,78.0Z" fill="currentColor" stroke="none"/><text x="172" y="160" text-anchor="middle" fill="currentColor" stroke="none">hot platinum: every place is taken</text></svg>
caption: The rate depends on how fast the surface clears its places, not on how many molecules wait above it.
part: 70, 74 | On the metal | Only molecules held on the surface can react.
part: 266, 74 | In the queue | Adding more gas makes the queue longer, not the reaction faster.
```

Here rate $=k[R]^0=k$. A **[[zero-order|zero-order-reaction]]** reaction runs at a constant rate until the reactant is gone. HI on hot gold does the same.

A rate law gives the rate *now*. To find how much is *left* after a time $t$, integrate it. $-\dfrac{d[R]}{dt}=k$ gives $[R]=-kt+I$, and at $t=0$ the constant $I$ is $[R]_0$.

:::formula Zero-order rate equation
$[R]=[R]_0-kt$ , so $k=\dfrac{[R]_0-[R]}{t}$ (mol L$^{-1}$ s$^{-1}$)
:::

<figure class="fig" id="zero-order-plot">
<svg viewBox="0 0 230 148" role="img" aria-label="Zero-order reaction: concentration against time is a falling straight line" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M64,118L64,19"/><path d="M64.0,12.0L67.6,20.0L60.4,20.0Z" fill="currentColor" stroke="none"/><path d="M64,118L179,118"/><path d="M186.0,118.0L178.0,121.6L178.0,114.4Z" fill="currentColor" stroke="none"/><path d="M64,30L168,100" stroke-width="2.6" stroke="#E0B400"/><text x="126" y="140" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="48" y="68" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 48 68)">[R]</text><text x="184" y="46" text-anchor="end" fill="currentColor" stroke="none">slope = −k</text><text x="72" y="24" text-anchor="start" fill="currentColor" stroke="none">[R]<tspan dy="3" font-size="10">0</tspan></text></svg>
<figcaption>Zero order: [R] against time is a straight line. Its slope is −k and it starts at [R]₀.</figcaption>
</figure>

:::skeleton Worked example: zero-order reaction
*The decomposition of a gas on a metal surface is zero order with $k=2.5\times10^{-4}$ mol L$^{-1}$ s$^{-1}$. If the initial concentration is 0.10 mol L$^{-1}$, how long does the reaction take to finish?*

$[R]=[R]_0-kt$; at completion $[R]=0$ [1]

$t=\dfrac{[R]_0}{k}=\dfrac{0.10}{2.5\times10^{-4}}=$ **400 s** [1]
:::

<aside class="side-note"><b>Side note:</b> Alcohol in the blood is the best-known zero-order case in the body. The liver enzyme that breaks it down is full even at modest levels, so about the same amount is cleared every hour. Coffee does not help; only time does.</aside>

```ng-numerical
id: zero-order-half-life
title: Half-life of a zero-order reaction, fresh numbers
question: A zero-order decomposition on a metal surface has $k={{k}}\times10^{-3}$ mol L⁻¹ s⁻¹ and $[R]_0={{R0}}$ mol L⁻¹. Find its half-life.
var: R0 | 0.2 | 0.8 | 0.1
var: k | 1 | 5 | 0.5
let: kk = k/1000
answer: R0/(2*kk)
unit: s
dp: 0
tol: 2
step: Zero order: $t_{1/2}=\dfrac{[R]_0}{2k}$ (it depends on $[R]_0$)
step: $t_{1/2}=\dfrac{ {{R0}} }{2\times{{k}}\times10^{-3} }=$ **{{R0/(2*kk):0}} s**
```

**In one breath:** Zero order means a constant rate, usually because a surface or an enzyme is full. The concentration falls in a straight line.

## First order: equal fractions in equal times

*NCERT 3.3.2 · Eq. 3.8 to 3.15 · Example 3.5 · Intext 3.5 · Exercises 3.16, 3.24*

In a **[[first-order|first-order-reaction]]** reaction the rate is proportional to what is left: $-\dfrac{d[R]}{dt}=k[R]$. Half the reactant, half the rate. So every minute takes the same *fraction*, not the same amount. That is [[exponential decay|exponential-decay]].

Put all the $[R]$ on one side, $\dfrac{d[R]}{[R]}=-k\,dt$, and integrate: $\ln[R]=-kt+I$. At $t=0$, $I=\ln[R]_0$.

:::formula First-order rate equation
$\ln[R]=\ln[R]_0-kt$ , or $[R]=[R]_0\,e^{-kt}$

$k=\dfrac{2.303}{t}\log\dfrac{[R]_0}{[R]}$ (s$^{-1}$)
:::

Only the *ratio* $[R]_0/[R]$ appears. So grams, pressures or percentages will do. $\ce{N2O5}$, $\ce{N2O}$ and every radioactive nucleus decay this way.

```ng-derive
id: derive-first-order
title: Derive the integrated rate equation for a first-order reaction
prompt: For $\ce{R -> P}$ of first order, derive $k=\dfrac{2.303}{t}\log\dfrac{[R]_0}{[R]}$.
time: 6
check: Rate law $-\dfrac{d[R]}{dt}=k[R]$ | 1
check: Separate variables: $\dfrac{d[R]}{[R]}=-k\,dt$ | 1
check: Integrate: $\ln[R]=-kt+I$ | 1
check: At $t=0$: $I=\ln[R]_0$, so $\ln\dfrac{[R]_0}{[R]}=kt$ | 1
check: Convert to log: $k=\dfrac{2.303}{t}\log\dfrac{[R]_0}{[R]}$ | 1
```

```ng-video
id: watch-first-order
title: First-order reaction (with calculus) | Kinetics | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=Bt0mz4mGddk
channel: Khan Academy Organic Chemistry
note: Then close the video and derive $k=\dfrac{2.303}{t}\log\dfrac{[R]_0}{[R]}$ on paper, and sketch the straight line of $\ln[R]$ against $t$.
```

```ng-graph
id: zero-vs-first
title: Zero order vs first order: watch the concentration fall
x: time (s) | 0 | 100
y: [R] (mol L⁻¹) | 0 | 1.2
curve: zero order | max(R0 - kz*x, 0)
curve: first order | R0*exp(-k1*x)
slider: R0 | $[R]_0$ | 0.2 | 1.0 | 0.1 | 1.0
slider: kz | zero-order $k$ (mol L⁻¹ s⁻¹) | 0.002 | 0.03 | 0.001 | 0.01
slider: k1 | first-order $k$ (s⁻¹) | 0.005 | 0.1 | 0.005 | 0.03
preset: Same start | R0=1, kz=0.01, k1=0.03
note: Zero order: a straight line that hits zero at $t=[R]_0/k$. First order: a curve that halves in every equal time interval and never quite reaches zero.
```

```ng-numerical
id: what-is-left
title: How much is left? Fresh numbers
question: A first-order reaction has $k={{k}}\times10^{-3}$ s⁻¹ and starts at 1.0 mol L⁻¹. What concentration is left after {{t}} s?
var: k | 2 | 10 | 1
var: t | 50 | 200 | 50
let: kk = k/1000
answer: exp(-kk*t)
unit: mol L⁻¹
dp: 3
tol: 2
step: $\log\dfrac{[R]_0}{[R]}=\dfrac{kt}{2.303}=\dfrac{ {{k}}\times10^{-3}\times{{t}} }{2.303}={{kk*t/2.303:4}}$
step: Take the antilog: $\dfrac{[R]_0}{[R]}={{exp(kk*t):3}}$
step: $[R]=$ **{{exp(-kk*t):3}} mol L⁻¹**
```

**In one breath:** First order means the rate is proportional to what is left, so equal times remove equal fractions. Only the ratio of start to remainder matters.

## Turning data into a straight line

*NCERT 3.3.2 · Figs. 3.4, 3.5 · Exercise 3.15*

Which order does a table of data follow? A straight line tells you.

<figure class="fig" id="first-order-plots">
<svg viewBox="0 0 344 148" role="img" aria-label="First-order reaction plots: ln R falls and log ratio rises with time" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,118L30,19"/><path d="M30.0,12.0L33.6,20.0L26.4,20.0Z" fill="currentColor" stroke="none"/><path d="M30,118L145,118"/><path d="M152.0,118.0L144.0,121.6L144.0,114.4Z" fill="currentColor" stroke="none"/><path d="M30,30L134,100" stroke-width="2.6" stroke="#E0B400"/><text x="92" y="140" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="14" y="68" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 14 68)">ln [R]</text><text x="150" y="46" text-anchor="end" fill="currentColor" stroke="none">slope −k</text><text x="38" y="24" text-anchor="start" fill="currentColor" stroke="none">ln [R]<tspan dy="3" font-size="10">0</tspan></text><path d="M206,118L206,19"/><path d="M206.0,12.0L209.6,20.0L202.4,20.0Z" fill="currentColor" stroke="none"/><path d="M206,118L321,118"/><path d="M328.0,118.0L320.0,121.6L320.0,114.4Z" fill="currentColor" stroke="none"/><path d="M206,118L310,34" stroke-width="2.6" stroke="#E0B400"/><text x="268" y="140" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="190" y="68" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 190 68)">log ([R]₀/[R])</text><text x="326" y="104" text-anchor="end" fill="currentColor" stroke="none" font-size="11">slope k/2.303</text></svg>
<figcaption>First order: ln [R] falls with slope −k. The log of [R]₀/[R] rises from the origin with slope k/2.303.</figcaption>
</figure>

- **[R] against time is straight:** zero order.
- **ln [R] against time is straight:** first order.

Our reaction from the first section went 0.80, 0.40, 0.20, 0.10. Its logs are −0.097, −0.398, −0.699 and −1.000: equal steps of −0.301 every 30 min. So it is first order. The slope of log [R] is $-\dfrac{0.301}{30}=-0.0100$, and $k=2.303\times0.0100=0.0231$ min⁻¹.

```ng-draw
id: draw-first-order-plots
title: Sketch the two first-order plots
svg: ref: notes#first-order-plots
time: 3
```

```ng-fill
id: slope-gives-k
title: What does each slope give?
cols: Straight line | Slope
row: [R] against t (zero order) | [[−k]]
row: ln [R] against t | [[−k]]
row: log [R] against t | [[−k/2.303]]
row: log ([R]₀/[R]) against t | [[+k/2.303]]
```

**In one breath:** Plot the data so that a straight line appears. If [R] is straight the order is zero; if ln [R] is straight it is one. The slope gives k.

## Per cent complete

*NCERT Example 3.8 · Exercises 3.18, 3.19*

Take $[R]_0=100$ and write what is **left**.

:::skeleton Worked example: time for a given completion
*A first-order reaction has $k=2.0\times10^{-2}$ min$^{-1}$. How long does it take to be 80% complete? ($\log5=0.699$)*

80% complete: take $[R]_0=100$, $[R]=20$ [½]

$t=\dfrac{2.303}{k}\log\dfrac{[R]_0}{[R]}=\dfrac{2.303}{2.0\times10^{-2}}\log\dfrac{100}{20}$ [1]

$=115.15\times0.699=$ **80.5 min** [½]
:::

:::tip Left, not done
"80% complete" means 20% is *left*. Putting 80 in the denominator is the commonest slip. Match the units too: $k$ in min⁻¹ gives $t$ in minutes.
:::

One pattern is worth knowing. 90% complete leaves 1 in 10, and $\log10=1$. 99% leaves 1 in 100, and $\log100=2$. So 99% takes **twice** as long as 90%, and 99.9% takes three times as long.

```ng-numerical
id: first-order-completion
title: Time for a given completion, fresh numbers
question: A first-order reaction has $k={{k}}\times10^{-3}$ s⁻¹. How long does it take to be {{x}}% complete?
var: k | 1.0 | 9.0 | 0.5
var: x | 50 | 95 | 5
let: kk = k/1000
answer: 2.303/kk*log(100/(100-x))
unit: s
dp: 0
step: {{x}}% complete means $[R]=\left(1-\dfrac{ {{x}} }{100}\right)[R]_0$, so $\dfrac{[R]_0}{[R]}=\dfrac{100}{ {{100-x}} }$
step: $t=\dfrac{2.303}{k}\log\dfrac{[R]_0}{[R]}=\dfrac{2.303}{ {{k}}\times10^{-3} }\times\log\dfrac{100}{ {{100-x}} }$
step: $t=$ **{{2.303/kk*log(100/(100-x)):0}} s**
```

**In one breath:** Turn "per cent complete" into "per cent left" before using the equation. Each extra nine, 90, 99, 99.9, costs the same time again.

## Following a gas by its pressure

*NCERT 3.3.2 · Eq. 3.16 · Example 3.6 · Exercises 3.20, 3.21*

A pressure gauge on a sealed vessel shows only the *total*. The equation needs the pressure of A alone.

```ng-figure
id: pressure-split
title: Splitting the total pressure
svg:
<svg viewBox="0 0 344 206" role="img" aria-label="Partial pressures of A, B and C at the start and at time t, stacked as bars" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,170L324,170"/><rect x="50" y="60" width="56" height="110" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="78" y="120" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="78" y="52" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">pᵢ</text><rect x="190" y="100" width="56" height="70" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="218" y="140" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="190" y="60" width="56" height="40" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="218" y="85" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="190" y="20" width="56" height="40" fill="#E0B400" fill-opacity="0.4" stroke="none"/><text x="218" y="45" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="254" y="140" text-anchor="start" fill="currentColor" stroke="none">pᵢ − x</text><text x="254" y="85" text-anchor="start" fill="currentColor" stroke="none">x</text><text x="254" y="45" text-anchor="start" fill="currentColor" stroke="none">x</text><text x="182" y="24" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">pₜ</text><path d="M108,60L186,60" stroke-width="1" stroke-dasharray="3 3"/><text x="78" y="190" text-anchor="middle" fill="currentColor" stroke="none">start</text><text x="218" y="190" text-anchor="middle" fill="currentColor" stroke="none">time t</text></svg>
caption: A(g) → B(g) + C(g). A loses x; B and C gain x each. The total rises by x.
part: 34, 90 | Start | Only A is present, at pressure pᵢ.
part: 176, 140 | A at time t | pᵢ − x is left. This is what goes into the equation.
part: 176, 80 | B formed | x of B for x of A lost.
part: 176, 46 | C formed | Another x, so the total is pᵢ + x.
```

The total is $p_t=p_i+x$, so $x=p_t-p_i$. What is left of A is $p_i-x=2p_i-p_t$.

:::formula First-order gas reaction
For $\ce{A(g) -> B(g) + C(g)}$: $k=\dfrac{2.303}{t}\log\dfrac{p_i}{2p_i-p_t}$
:::

:::tip Rebuild it for other equations
The box works only for one A giving two gas particles. For $\ce{2N2O5 -> 2N2O4 + O2}$, let $\ce{N2O5}$ lose $2x$. The total rises by $x$, and $p_{\ce{N2O5}}=p_i-2x=3p_i-2p_t$.
:::

```ng-numerical
id: k-from-pressure
title: k from total pressure, fresh numbers
question: For $\ce{A(g) -> B(g) + C(g)}$ at constant volume, the pressure is {{p}} mm Hg at the start and {{p+x}} mm Hg after 100 s. Find $k$ in units of 10⁻³ s⁻¹.
var: p | 60 | 100 | 10
var: x | 10 | 40 | 5
answer: 23.03*log(p/(p-x))
unit: × 10⁻³ s⁻¹
dp: 2
tol: 2
step: A has lost {{x}} mm, so $p_A={{p}}-{{x}}={{p-x}}$ mm
step: $k=\dfrac{2.303}{100}\log\dfrac{ {{p}} }{ {{p-x}} }$
step: $k=$ **{{23.03*log(p/(p-x)):2}} × 10⁻³ s⁻¹**
```

**In one breath:** The gauge gives the total pressure. Use the balanced equation to find how much of A is left, then use the first-order equation.

## Half-life

*NCERT 3.3.3 · Table 3.4 · Example 3.7 · Intext 3.6 · Exercises 3.13, 3.25*

The **[[half-life]]**, $t_{1/2}$, is the time for the concentration to fall to half. Put $[R]=[R]_0/2$ into each equation.

:::formula Half-life
Zero order: $t_{1/2}=\dfrac{[R]_0}{2k}$

First order: $t_{1/2}=\dfrac{2.303\log2}{k}=\dfrac{0.693}{k}$
:::

```ng-figure
id: half-lives
title: Halving again and again, or running straight out
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="First order: 100, 50, 25, 12.5 after equal half-lives. Zero order: 100, 50, 0 after equal times" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,140L166,140"/><path d="M196,140L320,140"/><rect x="16" y="36" width="28" height="104" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="30" y="32" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">100</text><rect x="52" y="88" width="28" height="52" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="66" y="84" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">50</text><rect x="88" y="114" width="28" height="26" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="102" y="110" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">25</text><rect x="124" y="127" width="28" height="13" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="138" y="123" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">12.5</text><text x="84.0" y="182" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">first order</text><rect x="206" y="36" width="28" height="104" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="220" y="32" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">100</text><rect x="242" y="88" width="28" height="52" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="256" y="84" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">50</text><text x="292" y="136" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">0</text><text x="256.0" y="182" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">zero order</text><path d="M34,152L55,152" stroke-width="1.2"/><path d="M62.0,152.0L54.0,155.6L54.0,148.4Z" fill="currentColor" stroke="none"/><path d="M70,152L91,152" stroke-width="1.2"/><path d="M98.0,152.0L90.0,155.6L90.0,148.4Z" fill="currentColor" stroke="none"/><path d="M106,152L127,152" stroke-width="1.2"/><path d="M134.0,152.0L126.0,155.6L126.0,148.4Z" fill="currentColor" stroke="none"/><path d="M224,152L245,152" stroke-width="1.2"/><path d="M252.0,152.0L244.0,155.6L244.0,148.4Z" fill="currentColor" stroke="none"/><path d="M260,152L281,152" stroke-width="1.2"/><path d="M288.0,152.0L280.0,155.6L280.0,148.4Z" fill="currentColor" stroke="none"/></svg>
caption: Per cent left after equal time steps. First order keeps halving; zero order loses the same amount and is gone.
part: 66, 48 | First order, one half-life | 50% left. The next equal step takes half of this, not all of it.
part: 140, 90 | Three half-lives | 100/2³ = 12.5% left. After ten, about 0.1%.
part: 256, 48 | Zero order | The first half and the second half take the same time.
```

For first order, $[R]_0$ has cancelled. Going from 100% to 50% takes as long as going from 2% to 1%. After $n$ half-lives, $\dfrac{1}{2^n}$ is left. So 75% complete is two half-lives, 87.5% is three, and 99.9% is about ten.

:::skeleton Worked example: using half-lives
*A first-order reaction has a half-life of 30 min. What percentage of the reactant remains after 2 hours, and what is $k$?*

2 hours = 120 min = 4 half-lives [1]

Fraction left $=\dfrac{1}{2^4}=\dfrac{1}{16}$, that is **6.25%** [1]

$k=\dfrac{0.693}{t_{1/2}}=\dfrac{0.693}{30}=$ **$2.31\times10^{-2}$ min$^{-1}$** [1]
:::

```ng-numerical
id: half-life-from-k
title: Half-life from k, fresh numbers
question: A first-order reaction has $k={{k}}$ min⁻¹. What is its half-life?
var: k | 0.01 | 0.10 | 0.01
var: n | 2 | 4 | 1
answer: 0.693/k
unit: min
dp: 1
step: $t_{1/2}=\dfrac{0.693}{k}=\dfrac{0.693}{ {{k}} }=$ **{{0.693/k:1}} min**
step: After {{n}} of these half-lives, $\left(\tfrac12\right)^{ {{n}} }$ is left: {{100/2^n:2}}%
```

```ng-mnemonic
id: zero-zooms
title: Does the half-life depend on the starting concentration?
trick: **Zero zooms, First is fixed**
meaning: **Zero** order: $t_{1/2}=[R]_0/2k$ grows (zooms) with $[R]_0$.
meaning: **First** order: $t_{1/2}=0.693/k$ is fixed, whatever $[R]_0$ is.
prompt: Which order has a half-life independent of initial concentration?
```

```ng-fill
id: order-summary
title: Zero vs first order at a glance
cols: Quantity | Zero order | First order
row: Rate law | rate $=k$ | [[rate $=k[R]$]]
row: Units of $k$ | [[mol L⁻¹ s⁻¹]] | s⁻¹
row: Straight-line plot | [R] against t | [[ln [R] against t]]
row: Half-life | [[$\dfrac{[R]_0}{2k}$]] | $\dfrac{0.693}{k}$
row: Half-life depends on $[R]_0$? | yes, proportional | [[no]]
```

<aside class="side-note"><b>Side note:</b> Most medicines leave the blood by first-order kinetics. After five half-lives only about 3% of a dose is left, so doses are spaced by the half-life of the drug.</aside>

**In one breath:** A first-order half-life is 0.693/k and never changes. A zero-order half-life depends on how much you start with.

## Radioactive clocks

*NCERT 3.3.2, radioactive decay · Exercises 3.14, 3.17*

Every radioactive nucleus decays by first-order kinetics, and nothing chemical can hurry it. That makes it a clock.

A living tree keeps taking in a little carbon-14 from the air. When it dies the supply stops, and the carbon-14 falls with a half-life of 5730 years. Measure what is left and you have the age.

:::skeleton Worked example: the age of a wooden plough
*Wood from an old plough has 70% of the carbon-14 of living wood. How old is it? ($t_{1/2}=5730$ years, $\log\tfrac{10}{7}=0.1549$)*

$k=\dfrac{0.693}{5730}=1.21\times10^{-4}$ year$^{-1}$ [1]

$t=\dfrac{2.303}{k}\log\dfrac{100}{70}$ [1]

$t=\dfrac{2.303\times0.1549}{1.21\times10^{-4}}\approx$ **2950 years** [1]
:::

<aside class="side-note"><b>Side note:</b> Strontium-90 from nuclear fallout behaves like calcium and settles in bone. Its half-life is 28.1 years, so of 1 μg taken in by a baby about 0.23 μg would still be there at the age of 60, if none left the body.</aside>

```ng-video
id: watch-decay
title: Kinetics of radioactive decay | Grade 12 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=EEGnA04dk64
channel: Khan Academy India - English
note: Then close the video and find on paper the age of wood that has 25% of its carbon-14 left. It needs no logarithms.
```

```ng-numerical
id: carbon-age
title: Date a sample, fresh numbers
question: A piece of old cloth has {{p}}% of the carbon-14 of new cloth. How old is it, in years? ($t_{1/2}=5730$ years)
var: p | 30 | 95 | 5
answer: 5730*2.303/0.693*log(100/p)
unit: years
dp: 0
tol: 2
step: $k=\dfrac{0.693}{5730}=1.209\times10^{-4}$ year⁻¹
step: $t=\dfrac{2.303}{k}\log\dfrac{100}{ {{p}} }$
step: $t=$ **{{5730*2.303/0.693*log(100/p):0}} years**
```

**In one breath:** Radioactive decay is first order with a fixed half-life, so the fraction left tells you the age.

## Pseudo first order: one reactant in a crowd

*NCERT 3.3.3, last part · Exercise 3.8*

Ethyl ethanoate and water react one to one:

$$\begin{gathered}\ce{CH3COOC2H5 + H2O}\\ \ce{->[H+] CH3COOH + C2H5OH}\end{gathered}$$

The rate really depends on both. But put 0.01 mol of the ester in 10 mol of water. When all the ester has gone, 9.99 mol of water is still there, so its concentration hides inside the constant: rate $=k'[\text{ester}]$, with $k'=k[\ce{H2O}]$.

A reaction like this, of higher order but behaving as first order because one reactant is in large excess, is a **[[pseudo first order|pseudo-first-order-reaction]]** reaction. The splitting of cane sugar into glucose and fructose in acid is the other standard example.

```ng-numerical
id: pseudo-first-order-k
title: From the pseudo constant back to the true one
question: The acid hydrolysis of an ester in water behaves as first order with $k'={{kp}}\times10^{-5}$ s⁻¹. Taking $[\ce{H2O}]=55.5$ mol L⁻¹, find the true second-order rate constant $k$ (answer in units of $10^{-7}$ L mol⁻¹ s⁻¹).
var: kp | 2 | 6 | 0.5
answer: kp*100/55.5
unit: × 10⁻⁷ L mol⁻¹ s⁻¹
dp: 2
tol: 2
step: $k'=k[\ce{H2O}]$, so $k=\dfrac{k'}{[\ce{H2O}]}$
step: $k=\dfrac{ {{kp}}\times10^{-5} }{55.5}=$ **{{kp*100/55.5:2}} × 10⁻⁷ L mol⁻¹ s⁻¹**
step: Water is 1000/18 = 55.5 mol L⁻¹: that is why its concentration hardly changes.
```

**In one breath:** Put one reactant in large excess and its concentration stays constant, so a second-order reaction behaves as first order.

## Warm it by ten degrees

*NCERT 3.4 · Figs. 3.8, 3.9 · Intext 3.7, 3.9 · Exercise 3.7*

Warm a reaction by 10 K and its rate constant about doubles. Yet the molecules move only about 2% faster. The reason is not more meetings but *harder* ones.

Most are far too gentle. Count ten billion collisions in a reaction with a barrier of 53 kJ mol⁻¹:

```ng-figure
id: ten-billion
title: The lucky few double
svg:
<svg viewBox="0 0 344 170" role="img" aria-label="Out of ten billion collisions, about 5 have enough energy at 298 K and about 10 at 308 K" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="32" width="150" height="100" fill="currentColor" fill-opacity="0.05"/><rect x="182" y="32" width="150" height="100" fill="currentColor" fill-opacity="0.05"/><circle cx="22" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="22" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="22" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="22" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="22" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="22" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="32.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="43.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="53.8" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="75" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="85.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="96.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="106.8" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="117.4" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="128" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="138.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="149.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="64.4" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="149.2" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="22" cy="59" r="5" fill="#E0B400" stroke="none"/><circle cx="138.6" cy="89" r="5" fill="#E0B400" stroke="none"/><circle cx="117.4" cy="104" r="5" fill="#E0B400" stroke="none"/><circle cx="192" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="44" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="192" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="59" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="192" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="74" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="192" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="89" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="192" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="104" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="192" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="202.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="213.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="223.8" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="234.4" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="245" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="266.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="276.8" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="287.4" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="298" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="308.6" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="319.2" cy="119" r="2.2" fill="currentColor" stroke="none" fill-opacity="0.28"/><circle cx="255.6" cy="59" r="5" fill="#E0B400" stroke="none"/><circle cx="308.6" cy="44" r="5" fill="#E0B400" stroke="none"/><circle cx="276.8" cy="44" r="5" fill="#E0B400" stroke="none"/><circle cx="213.2" cy="44" r="5" fill="#E0B400" stroke="none"/><circle cx="319.2" cy="89" r="5" fill="#E0B400" stroke="none"/><circle cx="245" cy="119" r="5" fill="#E0B400" stroke="none"/><circle cx="308.6" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="266.2" cy="44" r="5" fill="#E0B400" stroke="none"/><circle cx="213.2" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="202.6" cy="119" r="5" fill="#E0B400" stroke="none"/><text x="87" y="22" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">298 K</text><text x="257" y="22" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">308 K</text><text x="87" y="152" text-anchor="middle" fill="currentColor" stroke="none">about 5 succeed</text><text x="257" y="152" text-anchor="middle" fill="currentColor" stroke="none">about 10 succeed</text></svg>
caption: Gold: collisions with enough energy, out of every ten billion. Ten degrees turn 5 into 10.
part: 60, 66 | At 298 K | About 5 in 10 000 000 000 have the energy. The rest bounce apart.
part: 230, 98 | At 308 K | About 10: twice as many successes, so twice the rate.
```

The energies of molecules are spread out in a [[Maxwell–Boltzmann|maxwell-boltzmann-distribution]] curve. Warming moves its peak to the right and flattens it. The total area stays the same, because it counts all the molecules. The tail beyond the barrier is what grows.

```ng-figure
id: energy-distribution
title: Distribution of molecular energies at T and T + 10
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Distribution of molecular energies at two temperatures" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,15 V165 H295"/><path d="M42.5,19.3L40,15L37.5,19.3" stroke-width="1"/><path d="M290.7,167.5L295,165L290.7,162.5" stroke-width="1"/><path d="M215,165 L215,114.5 L217.8,116.9 L221.4,119.9 L225.1,122.8 L229.0,125.7 L232.9,128.5 L237.0,131.2 L241.1,133.8 L245.4,136.2 L249.8,138.6 L254.4,140.8 L259.1,142.8 L263.9,144.6 L268.9,146.3 L274.1,147.7 L279.5,149.0 L285.0,150.0 L285,165 Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M215,165 L215,129.8 L219.7,133.4 L224.7,137.0 L229.8,140.5 L235.2,143.7 L240.7,146.7 L246.4,149.5 L252.3,152.0 L258.4,154.2 L264.7,156.2 L271.2,157.8 L278.0,159.1 L285.0,160.0 L285,165 Z" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M45,165 C72,165 82,40 115,40 C160,40 190,150 285,160"/><path d="M45,165 C78,165 95,62 135,62 C185,62 210,138 285,150" stroke="#E0B400" stroke-width="2"/><path d="M215,60L215,165" stroke-dasharray="4 3" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="120" y="181" text-anchor="middle">kinetic energy →</text><text x="28" y="90" text-anchor="middle" transform="rotate(-90 28 90.0)">fraction of molecules</text><text x="215" y="178" text-anchor="middle">E<tspan dy="3" font-size="8">a</tspan></text><text x="115" y="32" text-anchor="middle">T</text><text x="160" y="58">T + 10</text><text x="288" y="128" text-anchor="end" font-size="9">can</text><text x="288" y="138" text-anchor="end" font-size="9">react</text></g>
</svg>
caption: Drawn larger than life. At T + 10 the peak is lower and shifted right, and the shaded area beyond Ea (molecules able to react) roughly doubles.
part: 92, 55 | Peak at T | Most molecules have energies near the most probable value.
part: 186, 90 | Curve at T + 10 | Flatter and shifted right: more molecules have high energy.
part: 215, 126 | E_a | Only molecules beyond this line can react.
part: 255, 152 | Shaded tail | Molecules able to react; the area roughly doubles for a 10 K rise.
```

```ng-explain
id: why-ten-degrees
prompt: In three lines, explain why a rise of 10 K can double the rate of a reaction although the average energy of the molecules hardly changes.
lines: 3
answer: Only molecules with energy equal to or above the activation energy can react, and they are a tiny fraction in the tail of the curve. A 10 K rise shifts the curve a little to the right. The area of that tail roughly doubles, so the rate doubles.
```

**In one breath:** Ten degrees hardly change the average energy, but they about double the tiny fraction of molecules energetic enough to react.

## The energy hill

*NCERT 3.4 · Figs. 3.6, 3.7*

Before new bonds form, old ones must stretch. When $\ce{H2}$ meets $\ce{I2}$, the four atoms pass through one strained cluster, bonds half broken and half made: the **[[activated complex|activated-complex]]**. 
The extra energy needed to reach it is the **[[activation energy|activation-energy]]**, $E_a$. This hill is why hydrogen and oxygen wait for a spark.

```ng-figure
id: hill-both-ways
title: The same hill, climbed from two sides
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Energy hill with forward and backward activation energies and the enthalpy change" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,180L34,19"/><path d="M34.0,12.0L37.6,20.0L30.4,20.0Z" fill="currentColor" stroke="none"/><path d="M34,180L327,180"/><path d="M334.0,180.0L326.0,183.6L326.0,176.4Z" fill="currentColor" stroke="none"/><path d="M50,112C104,112 116,36 170,36C225,36 237,152 292,152" class="u" stroke-width="2.6"/><path d="M66,36L292,36" stroke-width="1" stroke-dasharray="3 3"/><path d="M70,112L300,112" stroke-width="1" stroke-dasharray="3 3"/><path d="M82,103L82,45" stroke-width="1.6"/><path d="M82.0,38.0L85.6,46.0L78.4,46.0Z" fill="currentColor" stroke="none"/><path d="M82.0,110.0L78.4,102.0L85.6,102.0Z" fill="currentColor" stroke="none"/><path d="M262,143L262,45" stroke-width="1.6" stroke="#E0B400"/><path d="M262.0,38.0L265.6,46.0L258.4,46.0Z" fill="#E0B400" stroke="none"/><path d="M262.0,150.0L258.4,142.0L265.6,142.0Z" fill="#E0B400" stroke="none"/><path d="M300,143L300,121"/><path d="M300.0,114.0L303.6,122.0L296.4,122.0Z" fill="currentColor" stroke="none"/><path d="M300.0,150.0L296.4,142.0L303.6,142.0Z" fill="currentColor" stroke="none"/><text x="76" y="72" text-anchor="end" fill="currentColor" stroke="none">60</text><text x="270" y="82" text-anchor="start" fill="currentColor" stroke="none">100</text><text x="308" y="136" text-anchor="start" fill="currentColor" stroke="none">40</text><text x="64" y="132" text-anchor="middle" fill="currentColor" stroke="none">reactants</text><text x="292" y="170" text-anchor="middle" fill="currentColor" stroke="none">products</text><text x="180" y="204" text-anchor="middle" fill="currentColor" stroke="none">progress of the reaction</text><text x="18" y="96" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 18 96)">energy (kJ/mol)</text></svg>
caption: Forward, the climb is 60 kJ mol⁻¹. Backward, it is 100, because the products lie 40 lower.
part: 112, 74 | Forward climb | E_a of the forward reaction: 60 kJ mol⁻¹.
part: 238, 84 | Backward climb | E_a of the reverse reaction: 100 kJ mol⁻¹.
part: 326, 98 | Enthalpy change | ΔH = 60 − 100 = −40 kJ mol⁻¹: exothermic.
part: 170, 20 | Activated complex | The top of the hill.
```

:::formula The hill from both sides
$\Delta H=E_a(\text{forward})-E_a(\text{backward})$
:::

```ng-numerical
id: backward-barrier
title: The barrier on the way back, fresh numbers
question: A reaction has $E_a={{e}}$ kJ mol⁻¹ and $\Delta H=-{{h}}$ kJ mol⁻¹. What is the activation energy of the reverse reaction?
var: e | 40 | 120 | 10
var: h | 15 | 90 | 5
answer: e+h
unit: kJ mol⁻¹
dp: 0
step: $E_a(\text{backward})=E_a(\text{forward})-\Delta H$
step: $={{e}}-(-{{h}})=$ **{{e+h}} kJ mol⁻¹**
```

**In one breath:** The activation energy is the climb from the reactants to the activated complex. The difference between the climbs from the two sides is ΔH.

## The Arrhenius equation

*NCERT 3.4 · Eq. 3.18, 3.19 · Fig. 3.10 · Exercises 3.22, 3.23, 3.26, 3.27*

:::formula Arrhenius equation
$k=A\,e^{-E_a/RT}$

$\ln k=\ln A-\dfrac{E_a}{RT}$ , or $\log k=\log A-\dfrac{E_a}{2.303\,RT}$

$A$ = frequency factor (same unit as $k$), $E_a$ in J mol$^{-1}$, $T$ in K, $R=8.314$ J K$^{-1}$ mol$^{-1}$
:::

In the [[Arrhenius equation|arrhenius-equation]], $e^{-E_a/RT}$ is the fraction with enough energy, the 5 in ten billion. $A$ is how often the molecules try.

The log form is a straight line, $y=c+mx$, with $1/T$ along the axis:

<figure class="fig" id="arrhenius-plot">
<svg viewBox="0 0 250 148" role="img" aria-label="Arrhenius plot of ln k against 1 over T: a falling straight line" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,118L70,19"/><path d="M70.0,12.0L73.6,20.0L66.4,20.0Z" fill="currentColor" stroke="none"/><path d="M70,118L185,118"/><path d="M192.0,118.0L184.0,121.6L184.0,114.4Z" fill="currentColor" stroke="none"/><path d="M70,30L174,100" stroke-width="2.6" stroke="#E0B400"/><text x="132" y="140" text-anchor="middle" fill="currentColor" stroke="none">1/T</text><text x="54" y="68" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 54 68)">ln k</text><text x="190" y="46" text-anchor="end" fill="currentColor" stroke="none">slope −E<tspan dy="3" font-size="10">a</tspan><tspan dy="-3">/R</tspan></text><text x="78" y="24" text-anchor="start" fill="currentColor" stroke="none">ln A</text></svg>
<figcaption>Arrhenius plot. Slope −Ea/R, intercept ln A. The steeper the line, the higher the hill.</figcaption>
</figure>

:::tip Match the pattern
Some questions hide $E_a$ inside an equation. In $k=(6.0\times10^{12}\ \text{s}^{-1})\,e^{-24000\,\text{K}/T}$ compare the powers: $\dfrac{E_a}{R}=24000$ K, so $E_a=24000\times8.314$ J mol⁻¹ $=199.5$ kJ mol⁻¹.
:::

```ng-graph
id: arrhenius-graph
title: Why 10 K can double the rate
x: T (K) | 280 | 360
y: k / k at 298 K | 0 | 20
curve: k(T) / k(298 K) | exp(Ea*1000/8.314*(1/298 - 1/x))
slider: Ea | $E_a$ (kJ mol⁻¹) | 20 | 120 | 1 | 53
preset: Doubles per 10 K | Ea=53
preset: High barrier | Ea=100
preset: Low barrier | Ea=25
note: With $E_a\approx53$ kJ mol⁻¹ the rate constant doubles between 298 K and 308 K. A higher barrier makes the rate far more sensitive to temperature.
```

```ng-video
id: watch-arrhenius
title: The Arrhenius equation | Kinetics | AP Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=zjhepBLtqug
channel: Khan Academy Organic Chemistry
note: Then write the two-temperature form $\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$ from memory and sketch the energy profile with and without a catalyst.
```

```ng-numerical
id: ea-from-slope
title: Activation energy from a slope, fresh numbers
question: A graph of $\log k$ against $1/T$ is a straight line of slope −{{s}} K. Find $E_a$ in kJ mol⁻¹.
var: s | 2000 | 6000 | 500
answer: 2.303*8.314*s/1000
unit: kJ mol⁻¹
dp: 1
tol: 2
step: Slope $=-\dfrac{E_a}{2.303R}$, so $E_a=2.303\times8.314\times{{s}}$ J mol⁻¹
step: $E_a=$ **{{2.303*8.314*s/1000:1}} kJ mol⁻¹**
```

**In one breath:** k = A × the fraction with enough energy. Plot ln k against 1/T and the slope gives the height of the hill.

## Two temperatures are enough

*NCERT 3.4 · Eq. 3.22 · Examples 3.9, 3.10 · Intext 3.8 · Exercises 3.28 to 3.30*

Write the log form at $T_1$ and at $T_2$, then subtract: $\log A$ cancels.

:::formula Arrhenius at two temperatures
$\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303\,R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$
:::

:::skeleton Worked example: activation energy
*The rate constant of a reaction triples when the temperature rises from 300 K to 320 K. Find $E_a$. ($\log3=0.4771$)*

$\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303\,R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$ [1]

$0.4771=\dfrac{E_a}{2.303\times8.314}\times\dfrac{320-300}{300\times320}$ [1]

$E_a=\dfrac{0.4771\times2.303\times8.314\times96000}{20}=43850$ J mol$^{-1}=$ **43.9 kJ mol$^{-1}$** [1]
:::

:::tip Two unit slips
Use kelvin, never °C, in $T_1T_2$. With $R=8.314$ the answer is in joules; change it to kJ at the end.
:::

No rate constants given? For the same reaction taken to the same percentage, $k$ is inversely proportional to the time. Half the time means twice the $k$.

```ng-numerical
id: ea-two-temps
title: Activation energy from two temperatures, fresh numbers
question: The rate constant of a reaction becomes {{r}} times larger when the temperature rises from 298 K to {{T2}} K. Find $E_a$. ($R=8.314$ J K⁻¹ mol⁻¹)
var: r | 1.5 | 4 | 0.5
var: T2 | 308 | 328 | 5
let: Ea = 2.303*8.314*log(r)*298*T2/(T2-298)
answer: Ea/1000
unit: kJ mol⁻¹
dp: 1
step: $\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\cdot\dfrac{T_2-T_1}{T_1T_2}$
step: $E_a=\dfrac{2.303\times8.314\times\log {{r}}\times298\times{{T2}} }{ {{T2-298}} }={{Ea:0}}$ J mol⁻¹
step: $E_a=$ **{{Ea/1000:1}} kJ mol⁻¹**
```

<aside class="side-note"><b>Side note:</b> A fever of 40 °C speeds the body's reactions by about 20 to 45%, for barriers of 50 to 100 kJ mol⁻¹. That is part of why breathing and pulse quicken.</aside>

**In one breath:** Two rate constants at two temperatures give the activation energy, because A cancels when you subtract.

## A catalyst: a lower road

*NCERT 3.4.1 · Fig. 3.11*

A **[[catalyst]]** speeds up a reaction and is not used up. $\ce{MnO2}$ does this for the breakdown of $\ce{KClO3}$. It joins the reactants for a moment in an **intermediate complex**, which then gives the products and sets the catalyst free. This new path has a lower hill.

```ng-figure
id: energy-profile
title: Energy profile with and without a catalyst
svg:
<svg viewBox="0 0 344 220" role="img" aria-label="Energy profile without and with a catalyst, both activation energies and the enthalpy change marked" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,184L34,19"/><path d="M34.0,12.0L37.6,20.0L30.4,20.0Z" fill="currentColor" stroke="none"/><path d="M34,184L327,184"/><path d="M334.0,184.0L326.0,187.6L326.0,180.4Z" fill="currentColor" stroke="none"/><path d="M50,122C107,122 119,34 176,34C228,34 240,156 292,156" stroke-width="2.4"/><path d="M50,122C107,122 119,76 176,76C228,76 240,156 292,156" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="6 4"/><path d="M66,34L176,34" stroke-width="1" stroke-dasharray="3 3"/><path d="M66,122L308,122" stroke-width="1" stroke-dasharray="3 3"/><path d="M80,113L80,43"/><path d="M80.0,36.0L83.6,44.0L76.4,44.0Z" fill="currentColor" stroke="none"/><path d="M80.0,120.0L76.4,112.0L83.6,112.0Z" fill="currentColor" stroke="none"/><path d="M176,113L176,85" stroke-width="1.6" stroke="#E0B400"/><path d="M176.0,78.0L179.6,86.0L172.4,86.0Z" fill="#E0B400" stroke="none"/><path d="M176.0,120.0L172.4,112.0L179.6,112.0Z" fill="#E0B400" stroke="none"/><path d="M302,148L302,130" stroke-width="1.2"/><path d="M302.0,123.0L305.6,131.0L298.4,131.0Z" fill="currentColor" stroke="none"/><path d="M302.0,155.0L298.4,147.0L305.6,147.0Z" fill="currentColor" stroke="none"/><text x="72" y="74" text-anchor="end" fill="currentColor" stroke="none">E<tspan dy="3" font-size="10">a</tspan></text><text x="184" y="106" text-anchor="start" fill="currentColor" stroke="none">E<tspan dy="3" font-size="10">a</tspan><tspan dy="-3">′</tspan></text><text x="310" y="143" text-anchor="start" fill="currentColor" stroke="none">ΔH</text><text x="64" y="142" text-anchor="middle" fill="currentColor" stroke="none">reactants</text><text x="284" y="174" text-anchor="middle" fill="currentColor" stroke="none">products</text><text x="214" y="30" text-anchor="start" fill="currentColor" stroke="none" font-size="12">no catalyst</text><path d="M188,34L210,27" stroke-width="1" stroke-dasharray="2 3"/><text x="182" y="208" text-anchor="middle" fill="currentColor" stroke="none">reaction coordinate</text><text x="16" y="98" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 16 98)">potential energy</text></svg>
caption: The dashed gold path has a lower hill. Reactants, products and ΔH are the same for both.
part: 146, 18 | Activated complex | The top of the hill: bonds half broken, half formed.
part: 108, 58 | E_a | Activation energy without a catalyst: the full climb.
part: 146, 106 | E_a′ with catalyst | The catalysed path has a lower hill, so more molecules get over.
part: 122, 142 | Reactants | Same starting level with or without a catalyst.
part: 236, 168 | Products | Same finishing level, so ΔH is unchanged.
part: 326, 104 | ΔH | Energy released here (exothermic): the catalyst does not change it.
```

A lower hill makes a huge difference. Cut $E_a$ from 75 to 50 kJ mol⁻¹ at 298 K and the rate goes up about 24 000 times.

The hill is lowered equally from both sides, so equilibrium comes sooner but in the same place. A catalyst does not change $\Delta G$, $\Delta H$ or $K$, and cannot start a reaction that is not [[spontaneous]].

A substance that *slows* a reaction is an **[[inhibitor]]**, never a "negative catalyst" in a board answer.

```ng-mnemonic
id: catalyst-road
title: What does a catalyst change?
trick: A catalyst changes **the road, not the destination**
meaning: It gives a new path with lower $E_a$, so the rate rises.
meaning: $\Delta H$, $\Delta G$ and the equilibrium constant stay the same.
prompt: Does a catalyst change ΔG or the equilibrium constant?
```

```ng-draw
id: draw-energy-profile
title: Draw the energy profile with and without a catalyst
svg: ref: notes#energy-profile
time: 4
```

```ng-video
id: watch-catalysts
title: Catalysts | Kinetics | AP Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=if5JGssffm8
channel: Khan Academy Organic Chemistry
note: Then draw the two hills on one pair of axes and mark both activation energies and ΔH.
```

<aside class="side-note"><b>Side note:</b> The body works at about 310 K, too cool for most of its reactions. Enzymes are its catalysts. Many medicines are inhibitors: aspirin blocks the enzyme that makes the messengers of pain and fever.</aside>

```ng-fill
id: catalyst-changes
title: Does a catalyst change it?
cols: Quantity | Changed or not?
row: Activation energy | [[changed: lower]]
row: Rate constant k | [[changed: larger]]
row: Enthalpy change ΔH | [[not changed]]
row: Equilibrium constant K | [[not changed]]
row: Time to reach equilibrium | [[changed: shorter]]
```

**In one breath:** A catalyst opens a path with a lower activation energy for both directions, so equilibrium comes sooner but does not move.

## Collision theory: hard enough and the right way round

*NCERT 3.5 · Eq. 3.23 · Fig. 3.12*

Where does the Arrhenius equation come from? Treat molecules as hard balls. The number of collisions per second in unit volume is the **[[collision frequency|collision-frequency]]**, $Z_{AB}$. Multiply it by the fraction with enough energy.

For atoms and simple molecules this works well. For complex molecules it predicts rates that are too high, because energy is not enough. The molecules must also meet the right way round.

```ng-figure
id: right-way-round
title: The right side and the wrong side
svg:
<svg viewBox="0 0 344 206" role="img" aria-label="Hydroxide ion hits carbon from the side away from bromine and reacts; from the bromine side it bounces off" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="34" cy="54" r="15" class="uf" fill="currentColor" fill-opacity="0.4"/><text x="34" y="58" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">OH⁻</text><path d="M54,54L89,54"/><path d="M96.0,54.0L88.0,57.6L88.0,50.4Z" fill="currentColor" stroke="none"/><path d="M138,54L155,54" stroke-width="2"/><circle cx="170" cy="54" r="15" fill="#E0B400" fill-opacity="0.8"/><text x="170" y="58" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">Br</text><circle cx="126" cy="54" r="12" fill="currentColor" fill-opacity="0.18"/><text x="126" y="58" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">C</text><path d="M119,44L112,34"/><circle cx="110.6" cy="31.6" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M119,64L112,74"/><circle cx="110.6" cy="76.4" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M129,42L132,30"/><circle cx="132.6" cy="27.12" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M190,54L219,54"/><path d="M226.0,54.0L218.0,57.6L218.0,50.4Z" fill="currentColor" stroke="none"/><text x="284" y="50" text-anchor="middle" fill="currentColor" stroke="none">CH₃OH</text><text x="284" y="68" text-anchor="middle" fill="currentColor" stroke="none">+ Br⁻</text><path d="M14,102L330,102" stroke-width="1" stroke-dasharray="2 4"/><circle cx="230" cy="152" r="15" class="uf" fill="currentColor" fill-opacity="0.4"/><text x="230" y="156" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">OH⁻</text><path d="M211,152L197,152"/><path d="M190.0,152.0L198.0,148.4L198.0,155.6Z" fill="currentColor" stroke="none"/><path d="M138,152L155,152" stroke-width="2"/><circle cx="170" cy="152" r="15" fill="#E0B400" fill-opacity="0.8"/><text x="170" y="156" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">Br</text><circle cx="126" cy="152" r="12" fill="currentColor" fill-opacity="0.18"/><text x="126" y="156" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">C</text><path d="M119,142L112,132"/><circle cx="110.6" cy="129.6" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M119,162L112,172"/><circle cx="110.6" cy="174.4" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M129,140L132,128"/><circle cx="132.6" cy="125.12" r="4" fill="currentColor" stroke="none" fill-opacity="0.5"/><path d="M206,136C222,112 246,112 262,124" stroke-dasharray="4 3"/><path d="M256,119L260.8,123.3"/><path d="M266.0,128.0L257.6,125.3L262.5,120.0Z" fill="currentColor" stroke="none"/><text x="292" y="146" text-anchor="middle" fill="currentColor" stroke="none">bounces</text><text x="292" y="162" text-anchor="middle" fill="currentColor" stroke="none">off</text></svg>
caption: Bromomethane and hydroxide ion. Hitting carbon from behind gives methanol; hitting bromine gives nothing.
part: 76, 30 | Proper orientation | OH⁻ reaches carbon from the side away from bromine, and a new bond can form.
part: 200, 176 | Improper orientation | OH⁻ meets the bromine side and bounces off, however hard it hits.
```

:::formula Rate from collision theory
Rate $=P\,Z_{AB}\,e^{-E_a/RT}$

$P$ = probability (steric) factor: the share of collisions with the proper orientation
:::

An **[[effective collision|effective-collision]]** has both: at least the **[[threshold energy|threshold-energy]]**, and the proper orientation. Threshold energy = activation energy + the energy the molecules already have.

Its weak point: real molecules are not hard balls. The theory ignores their structure, so $P$ has to be put in by hand.

```ng-steps
id: effective-collision
title: From collision to product
step: Molecules **collide**: the rate depends on how often, $Z_{AB}$.
step: Only collisions with energy **at least the threshold energy** can react: the fraction $e^{-E_a/RT}$.
step: They must also hit with the **proper orientation**: the factor $P$.
step: Such an effective collision forms the **activated complex**, which falls apart into products.
```

```ng-video
id: watch-collisions
title: How to speed up chemical reactions (and get a date) - Aaron Sams
youtube: https://www.youtube.com/watch?v=OttRV5ykP7A
channel: TED-Ed
note: It gives five ways to speed up a reaction. Write them down, and beside each one name the factor it changes: collision frequency, energy or orientation.
```

```ng-explain
id: why-most-collisions-fail
prompt: In three lines, explain why only a tiny fraction of collisions between reactant molecules gives products, and what each of $Z_{AB}$, $e^{-E_a/RT}$ and $P$ in the collision-theory rate counts.
lines: 3
answer: Most collisions are either too gentle (energy below the threshold) or have the wrong orientation. $Z_{AB}$ counts all collisions per second per unit volume, $e^{-E_a/RT}$ the fraction with enough energy, and $P$ the fraction of those that are correctly oriented.
```

**In one breath:** Molecules must collide with enough energy and the right way round. The rate counts only these effective collisions.

## Drawings and derivations to have ready

*NCERT Figs. 3.3, 3.9, 3.10*

Have these three ready as well. Labels on the axes earn as much as the curve.

```ng-draw
id: draw-energy-distribution
title: Draw the energy distribution at T and T + 10
svg: ref: notes#energy-distribution
time: 3
```

```ng-draw
id: draw-arrhenius-plot
title: Draw the Arrhenius plot with slope and intercept
svg: ref: notes#arrhenius-plot
time: 2
```

```ng-derive
id: derive-zero-order
title: Derive the integrated rate equation for a zero-order reaction
prompt: For $\ce{R -> P}$ of zero order, derive the integrated rate equation and the expression for its half-life.
time: 5
check: Rate $=-\dfrac{d[R]}{dt}=k[R]^0=k$ | 1
check: Integrate: $[R]=-kt+I$; at $t=0$, $I=[R]_0$ | 1
check: $k=\dfrac{[R]_0-[R]}{t}$ and $t_{1/2}=\dfrac{[R]_0}{2k}$ | 1
```

```ng-fill
id: name-the-axes
title: Name the axes
cols: Drawing | Up the side | Along the bottom
row: Energy hill | [[potential energy]] | [[reaction coordinate]]
row: Energy distribution | [[fraction of molecules]] | [[kinetic energy]]
row: Arrhenius plot | [[ln k]] | [[1/T]]
row: Zero-order plot | [[concentration]] | [[time]]
```

**In one breath:** Label both axes, the slope and the intercept. A curve without labels earns little.
