# Practical · Metre bridge: resistance and its combinations

An ammeter and a voltmeter always disturb the circuit a little. The [[metre bridge|metre-bridge]] avoids the problem: at the moment you read it, **no current flows through the meter at all**. This page covers Experiments 2 and 3 of Section A in the 2026–27 list: the resistance of a wire, and the laws of series and parallel combination.

:::tip You need from earlier
- **[[Wheatstone bridge|wheatstone-bridge]]:** at balance $P/Q=R/S$ (Ch 3).
- **Uniform wire:** resistance is proportional to length (Ch 3).
- **Series and parallel:** $R_1+R_2$ and $R_1R_2/(R_1+R_2)$ (Class 10 Science).
- **Screw gauge and $\rho=\pi d^2S/4L$:** the V–I practical before this one.
:::

## The bridge on a board

**Aim 1.** To find the resistance of a given wire using a metre bridge (and from it the [[resistivity]] of its material).

A metre bridge is a Wheatstone bridge laid flat. One metre of uniform alloy wire AC is stretched along a scale. Thick metal strips leave two gaps: a [[resistance box|resistance-box]] $R$ goes in the left gap, the unknown $S$ in the right gap. The [[galvanometer]] joins B, between the gaps, to a sliding contact called the [[jockey]].

```ng-figure
id: metre-bridge
title: Metre bridge circuit
svg:
<svg viewBox="0 0 360 246" role="img" aria-label="Metre bridge: resistance box R in the left gap, unknown S in the right gap, galvanometer from B to the jockey on the wire AC" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="5" stroke-opacity="0.55" d="M30,150L30,60L80,60"/><path stroke-width="5" stroke-opacity="0.55" d="M140,60L220,60"/><path stroke-width="5" stroke-opacity="0.55" d="M280,60L330,60L330,150"/><path d="M82,60L88,60"/><rect x="88.0" y="49.0" width="44" height="22" rx="3"/><path d="M132,60L138,60"/><text x="110" y="64.5" text-anchor="middle" fill="currentColor" stroke="none">R</text><path d="M222,60L228,60"/><path stroke="#E0B400" stroke-width="2.4" d="M228,60L231.7,53L239.0,67L246.3,53L253.7,67L261.0,53L268.3,67L272,60"/><path d="M272,60L278,60"/><text x="250" y="42" text-anchor="middle" fill="currentColor" stroke="none">S (unknown)</text><text x="110" y="42" text-anchor="middle" fill="currentColor" stroke="none">R (box)</text><path class="u" stroke-width="2.4" d="M30,150L330,150"/><path d="M30,164L330,164"/><path d="M30.0,164L30.0,176"/><path d="M60.0,164L60.0,172"/><path d="M90.0,164L90.0,172"/><path d="M120.0,164L120.0,172"/><path d="M150.0,164L150.0,172"/><path d="M180.0,164L180.0,176"/><path d="M210.0,164L210.0,172"/><path d="M240.0,164L240.0,172"/><path d="M270.0,164L270.0,172"/><path d="M300.0,164L300.0,172"/><path d="M330.0,164L330.0,176"/><text x="40" y="190" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="180.0" y="190" text-anchor="middle" fill="currentColor" stroke="none">50</text><text x="314" y="190" text-anchor="middle" fill="currentColor" stroke="none">100</text><circle cx="180" cy="60" r="2.6" fill="currentColor" stroke="none"/><text x="180" y="48" text-anchor="middle" fill="currentColor" stroke="none">B</text><path d="M180,60L180,87"/><circle cx="180" cy="100" r="13"/><text x="180" y="104.5" text-anchor="middle" fill="currentColor" stroke="none">G</text><path d="M180,113L180,124"/><path d="M180,124L165,147"/><path d="M165,147L170.9,143.2L166.1,140.1Z" fill="currentColor" stroke="none"/><text x="186" y="134" text-anchor="start" fill="currentColor" stroke="none">J</text><circle cx="165" cy="150" r="2.6" fill="currentColor" stroke="none"/><text x="16" y="154" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="346" y="154" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="165" y="141" text-anchor="end" fill="currentColor" stroke="none"></text><text x="95" y="142" text-anchor="middle" fill="currentColor" stroke="none">l</text><text x="245" y="142" text-anchor="middle" fill="currentColor" stroke="none">100 − l</text><path d="M30,150L30,215L142,215"/><path d="M142,215L148,215"/><path d="M148,204L148,226"/><path stroke-width="2.8" d="M153,210L153,220"/><path d="M159,204L159,226"/><path stroke-width="2.8" d="M164,210L164,220"/><path d="M164,215L170,215"/><path d="M170,215L196,215"/><path d="M204,207A8,8 0 0 0 204,223ZM216,207A8,8 0 0 1 216,223Z"/><path d="M224,215L330,215L330,150"/><text x="156" y="238" text-anchor="middle" fill="currentColor" stroke="none">cell</text><text x="212" y="238" text-anchor="middle" fill="currentColor" stroke="none">key K</text><text x="152" y="162" text-anchor="end" fill="currentColor" stroke="none">D</text></svg>
caption: R in the left gap, S in the right gap. At the null point D the galvanometer reads zero.
part: 110, 90 | Resistance box R | Known resistance; plugs taken out put resistance in.
part: 250, 90 | Unknown S | The wire whose resistance is wanted.
part: 210, 100 | Galvanometer | Joined to B and to the jockey; zero at balance.
part: 146, 126 | Null point D | Length AD = l; length DC = 100 − l.
part: 308, 150 | Bridge wire AC | One metre of uniform alloy wire.
part: 118, 215 | Cell | Connected across the whole wire, A to C, through the key.
```

```ng-draw
id: draw-metre-bridge
title: Draw the metre bridge circuit
svg: ref: notes#metre-bridge
time: 5
```

Touch the wire at a point D. The two lengths of wire, $l$ and $100-l$, are the other two arms. When the galvanometer shows zero, B and D are at the same potential. D is the **[[null point|null-point]]**.

:::formula Metre bridge
$$\begin{aligned}\frac RS&=\frac{l}{100-l}\\[4pt]S&=\frac{R(100-l)}{l}\end{aligned}$$

$R$ in the left gap, $S$ in the right gap, $l$ in cm measured from the left end A.
:::

```ng-derive
id: derive-metre-bridge
title: From the Wheatstone bridge to S
prompt: Starting from the balance condition of a Wheatstone bridge, obtain $S$ in terms of $R$ and the balancing length $l$.
time: 4
check: Balance condition: $R/S$ = resistance of AD ÷ resistance of DC | 1
check: Uniform wire: resistance is $\sigma\times$ length, so the arms are $\sigma l$ and $\sigma(100-l)$ | 1
check: $\sigma$ cancels: $S=\dfrac{R(100-l)}{l}$ | 1
```

```ng-fill
id: mb-swap-gaps
title: Where will the null point go?
cols: The change | The null point
row: S is equal to R | [[at 50 cm]]
row: R made larger, S the same | [[moves right, towards C]]
row: R and S exchanged | [[from l to 100 − l]]
row: Cell and galvanometer exchanged | [[does not move]]
row: Cell replaced by a stronger one | [[does not move; it is only easier to find]]
```

**In one breath:** A metre bridge is a Wheatstone bridge whose two arms are lengths of one uniform wire; at the null point S = R(100 − l)/l.

## Finding the null point

```ng-steps
id: mb-procedure
title: Metre bridge, step by step
step: **Connect** R in the left gap and S in the right gap. Tighten every plug of the resistance box with a twist.
step: Take out a plug, say 5 Ω, and **close the key**.
step: **Test the circuit:** touch the jockey at A, then at C. The needle must swing to opposite sides.
step: Tap along the wire until the needle stays at **zero**. Read $l$ from the end A.
step: Change R so that the null point lies **between 30 cm and 70 cm**. Take five values of R.
step: **Exchange R and S** and repeat, with the same values of R. Open the key between readings.
step: For the resistivity, measure the wire's length and its diameter with a screw gauge.
```

:::tip One-sided deflection
If the needle swings the same way at A and at C, a connection is loose or R is far from S. Check the gaps before you change anything else.
:::

```ng-video
id: video-metre-bridge
title: Metre bridge-Resistance of a wire - MeitY OLabs
youtube: https://www.youtube.com/watch?v=JTvzP7HrMxU
channel: amritacreate
note: Watch the jockey: it is tapped, not dragged. Then write the first row of your own table with R, l and 100 − l.
```

```ng-fill
id: mb-fault-finder
title: Find the fault
cols: What you see | Likely fault
row: No deflection anywhere | [[key open, or the cell branch is broken]]
row: Same side at both ends | [[a loose gap, or R very different from S]]
row: Null point at 8 cm | [[R is too small; take out a larger plug]]
row: The null point slowly drifts | [[the wire is warming; open the key and wait]]
```

**In one breath:** Opposite swings at the two ends, then tap towards zero; keep the null point between 30 and 70 cm; five values of R, then exchange the gaps.

## Readings and calculation

The numbers are **sample readings**, made up to show the working. Use your own in the record.

**Sample readings** (wire of length 100.0 cm, corrected diameter 0.32 mm)

| R (Ω) | l, S on right (cm) | l′, S on left (cm) |
|---|---|---|
| 4 | 39.6 | 60.3 |
| 5 | 45.1 | 55.0 |
| 6 | 49.5 | 50.3 |
| 7 | 53.5 | 46.6 |
| 8 | 56.6 | 43.2 |

After the exchange, $S$ is in the left gap, so $S=\dfrac{Rl'}{100-l'}$.

:::skeleton Worked calculation (sample readings, row 2)
**S on the right:** $R=5\ \Omega$, $l=45.1$ cm

$$\begin{aligned}S_1&=\frac{5\times54.9}{45.1}\\&=6.09\ \Omega\end{aligned}$$

**S on the left:** $l'=55.0$ cm

$$\begin{aligned}S_2&=\frac{5\times55.0}{45.0}\\&=6.11\ \Omega\end{aligned}$$

**Mean of this row:** 6.10 Ω. **Mean of all five rows:** $\boxed{S=6.1\ \Omega}$

**Resistivity:** $A=8.04\times10^{-8}$ m², $L=1.000$ m

$$\begin{aligned}\rho&=\frac{SA}{L}\\&=\boxed{4.9\times10^{-7}\ \Omega\,\text{m}}\end{aligned}$$
:::

**Result.** The resistance of the wire is 6.1 Ω and the resistivity of its material is $4.9\times10^{-7}$ Ω m, which is close to constantan *(sample readings)*.

```ng-numerical
id: mb-unknown
title: Find S from the null point
question: With {{R}} Ω in the left gap the null point is {{l}} cm from the left end. Find the resistance in the right gap.
var: R | 2 | 12 | 1
var: l | 32 | 68 | 1
answer: R*(100-l)/l
unit: Ω
tol: 2
step: $100-l=100-{{l}}={{100-l}}$ cm
step: $S=\dfrac{ {{R}}\times{{100-l}} }{ {{l}} }=$ **{{R*(100-l)/l}} Ω**
```

**In one breath:** Work out S for each row, once for each position, and take the mean of all of them; then ρ = SA/L.

## Why the middle, and why exchange?

```ng-graph
id: mb-null-graph
title: Where the null point falls
x: R (Ω) | 0.1 | 30
y: l (cm) | 0 | 100
curve: l | 100*x/(x+S)
slider: S | $S$ (Ω) | 1 | 15 | 0.5 | 6
preset: Small S | S=2
preset: S = 6 Ω | S=6
preset: Large S | S=14
note: The curve is steepest when R is small and flattens towards the end C. When R = S the null point is always at 50 cm.
```

**The middle.** Suppose you misread the null point by 1 mm. The error in $l$ also makes an opposite error in $100-l$, so

$$\frac{\Delta S}{S}=\frac{\Delta l}{l}+\frac{\Delta l}{100-l}$$

At 50 cm this is 0.4 %. At 5 cm it is 2.1 %. The error is least in the middle.

**The exchange.** The strips and joints at the two ends have a small resistance of their own. It acts like a little extra wire at each end; allowing for it is the **[[end correction|end-correction]]**. Taking the mean after exchanging R and S cancels most of it.

```ng-numerical
id: mb-error
title: What 1 mm costs
question: The null point is read as {{l}} cm, with a possible slip of 0.1 cm. What percentage error does this put into S?
var: l | 5 | 50 | 5
answer: (0.1/l+0.1/(100-l))*100
unit: %
dp: 2
tol: 3
step: $\dfrac{\Delta S}{S}=\dfrac{0.1}{ {{l}} }+\dfrac{0.1}{ {{100-l}} }$
step: $\dfrac{\Delta S}{S}\times100=$ **{{(0.1/l+0.1/(100-l))*100:2}} %**
```

<aside class="side-note"><b>Side note:</b> Hospitals use the same idea. In many blood-pressure sensors four tiny strain gauges form a Wheatstone bridge. The pressure bends a thin plate, the resistances change by a fraction of a per cent, and the bridge goes out of balance by just that much.</aside>

```ng-explain
id: mb-why-better
prompt: In three lines, explain why a metre bridge gives a better value of resistance than an ammeter and a voltmeter.
lines: 3
answer: It is a null method. At the balance point no current flows through the galvanometer, so its resistance and its scale do not matter. The strength of the cell does not matter either; only one length has to be read.
```

**In one breath:** A slip in l costs least at the middle of the wire; exchanging R and S and taking the mean cancels the end resistances.

## Series and parallel on the bridge

**Aim 2.** To verify the laws of combination (series and parallel) of resistances using a metre bridge.

Put two known resistors in the **same gap**, first in series, then in parallel, and measure the combination as if it were one resistor.

```ng-figure
id: mb-combinations
title: Two resistors in one gap
svg:
<svg viewBox="0 0 360 122" role="img" aria-label="Two resistors placed in one gap of the metre bridge, first in series, then in parallel" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="5" stroke-opacity="0.55" d="M10,60L30,60"/><path stroke-width="5" stroke-opacity="0.55" d="M150,60L170,60"/><path d="M30,60L38,60"/><path stroke="#E0B400" stroke-width="2.4" d="M38,60L41.7,53L49.0,67L56.3,53L63.7,67L71.0,53L78.3,67L82,60"/><path d="M82,60L98,60"/><path stroke="#E0B400" stroke-width="2.4" d="M98,60L101.7,53L109.0,67L116.3,53L123.7,67L131.0,53L138.3,67L142,60"/><path d="M142,60L150,60"/><text x="60" y="42" text-anchor="middle" fill="currentColor" stroke="none">R₁</text><text x="120" y="42" text-anchor="middle" fill="currentColor" stroke="none">R₂</text><text x="90" y="112" text-anchor="middle" fill="currentColor" stroke="none">series: R₁ + R₂</text><path stroke-width="5" stroke-opacity="0.55" d="M200,60L220,60"/><path stroke-width="5" stroke-opacity="0.55" d="M330,60L350,60"/><path d="M220,60L235,60"/><path d="M235,36L235,84"/><path d="M315,36L315,84"/><path d="M315,60L330,60"/><path d="M235,36L250,36"/><path stroke="#E0B400" stroke-width="2.4" d="M250,36L254.2,29L262.5,43L270.8,29L279.2,43L287.5,29L295.8,43L300,36"/><path d="M300,36L315,36"/><path d="M235,84L250,84"/><path stroke="#E0B400" stroke-width="2.4" d="M250,84L254.2,77L262.5,91L270.8,77L279.2,91L287.5,77L295.8,91L300,84"/><path d="M300,84L315,84"/><text x="275" y="20" text-anchor="middle" fill="currentColor" stroke="none">R₁</text><text x="275" y="69" text-anchor="middle" fill="currentColor" stroke="none">R₂</text><text x="275" y="112" text-anchor="middle" fill="currentColor" stroke="none">parallel: smaller than either</text></svg>
caption: Both resistors go into the same gap; the bridge sees them as one.
part: 90, 84 | Series | One after the other: same current, values add.
part: 338, 86 | Parallel | Across the same two points: the total is smaller than either.
```

**Sample readings** ($R_1=4.0\ \Omega$, $R_2=6.0\ \Omega$, each measured first)

| Combination | R (Ω) | l (cm) |
|---|---|---|
| Series | 8 | 44.5 |
| Series | 10 | 50.1 |
| Series | 12 | 54.6 |
| Parallel | 2 | 45.3 |
| Parallel | 3 | 55.4 |
| Parallel | 4 | 62.4 |

```ng-fill
id: mb-combination-check
title: Theory against experiment
cols: Combination | Theory | Bridge (mean)
row: Series | [[10.0 Ω]] | [[9.97 Ω]]
row: Parallel | [[2.40 Ω]] | [[2.41 Ω]]
```

**Result.** Within the limits of experimental error, $R_s=R_1+R_2$ and $\dfrac1{R_p}=\dfrac1{R_1}+\dfrac1{R_2}$.

```ng-video
id: video-combination
title: MetreBridge-Law of Combination of resistors - MeitY OLabs
youtube: https://www.youtube.com/watch?v=4BUSkfhwLL8
channel: amritacreate
note: Before the result is shown, work out what the series and the parallel values should be.
```

```ng-numerical
id: mb-parallel-null
title: Predict the null point
question: Resistors of {{a}} Ω and {{b}} Ω are joined in parallel in the right gap. The left gap has {{R}} Ω. Where is the null point?
var: a | 3 | 9 | 1
var: b | 4 | 12 | 1
var: R | 2 | 5 | 1
let: p = a*b/(a+b)
answer: 100*R/(R+p)
unit: cm
dp: 1
tol: 1
step: $R_p=\dfrac{ {{a}}\times{{b}} }{ {{a+b}} }={{p:2}}$ Ω
step: $l=\dfrac{100R}{R+R_p}=\dfrac{100\times{{R}} }{ {{R}}+{{p:2}} }=$ **{{100*R/(R+p):1}} cm** from the left end
```

**In one breath:** Measure each resistor, then the two together in one gap: the series value is the sum, the parallel value is smaller than either.

## Precautions

1. **Tap** the jockey; never drag it. Dragging scrapes the wire and makes it uneven.
2. Touch the wire for a moment only, and open the key between readings.
3. Tighten all plugs of the box; a loose plug adds resistance.
4. Keep the null point between 30 cm and 70 cm.
5. For the length of S, do not count the parts held under the terminals.

**Sources of error.** The bridge wire may not be uniform; the end resistances are not fully cancelled; the scale zero may not sit exactly at A.

```ng-mnemonic
id: mb-tap
title: How to use the jockey
trick: **Tap, don't drag**
meaning: Dragging scrapes the wire; its thickness changes and resistance is no longer proportional to length.
prompt: Why should the jockey not be dragged along the metre bridge wire?
```

```ng-mnemonic
id: mb-left-over-right
title: Which way up is the ratio?
trick: **Left over right, twice**
meaning: Left gap ÷ right gap = left length ÷ right length: $\dfrac RS=\dfrac{l}{100-l}$.
prompt: State the metre bridge ratio in words, using left and right.
```

```ng-fill
id: mb-precaution-reason
title: Give the reason
cols: Precaution | Reason
row: Plugs tight | [[a loose plug adds its own resistance]]
row: Key open between readings | [[the wire must not warm up]]
row: Null point near the middle | [[the percentage error in l is least]]
row: R and S exchanged | [[end resistances cancel in the mean]]
```

**In one breath:** Tap, tight plugs, short contact, null point near the middle, gaps exchanged.
