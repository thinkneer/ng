# Practical · Galvanometer: resistance, figure of merit, conversion

A [[galvanometer]] is a delicate thing: a full swing needs less than a thousandth of an ampere. To turn it into a useful meter you must know two numbers about it, its **resistance** $G$ and its **[[figure of merit|figure-of-merit]]** $k$. This page covers Experiments 4 and 5 of Section A in the 2026–27 list: first measure $G$ and $k$, then use them to build an ammeter or a voltmeter.

:::tip You need from earlier
- **Moving coil galvanometer:** deflection is proportional to current (Ch 4).
- **[[Shunt|shunt]] and series resistance:** the conversion formulas (Ch 4).
- **Resistances in parallel share current** in the inverse ratio (Class 10 Science).
- **Emf of a cell:** its voltage when it gives no current (Ch 3).
:::

## Half deflection: the idea

**Aim 1.** To determine the resistance of a galvanometer by the half-deflection method and to find its figure of merit.

```ng-figure
id: half-deflection
title: Half-deflection circuit
svg:
<svg viewBox="0 0 340 216" role="img" aria-label="Half-deflection circuit: cell, key K1 and high resistance R in series with the galvanometer; shunt S and key K2 across the galvanometer" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,115L30,40L61,40"/><path d="M61,40L67,40"/><path d="M67,29L67,51"/><path stroke-width="2.8" d="M72,35L72,45"/><path d="M78,29L78,51"/><path stroke-width="2.8" d="M83,35L83,45"/><path d="M83,40L89,40"/><path d="M89,40L131,40"/><path d="M139,32A8,8 0 0 0 139,48ZM151,32A8,8 0 0 1 151,48Z"/><path d="M159,40L210,40"/><rect x="210.0" y="29.0" width="60" height="22" rx="3"/><text x="240" y="44.5" text-anchor="middle" fill="currentColor" stroke="none">R</text><path d="M270,40L310,40L310,115"/><path d="M30,115L157,115"/><circle cx="170" cy="115" r="13" stroke="#E0B400" stroke-width="2.4"/><text x="170" y="119.5" text-anchor="middle" fill="currentColor" stroke="none">G</text><path d="M183,115L310,115"/><circle cx="80" cy="115" r="2.6" fill="currentColor" stroke="none"/><circle cx="260" cy="115" r="2.6" fill="currentColor" stroke="none"/><path d="M80,115L80,180L105,180"/><rect x="105.0" y="169.0" width="50" height="22" rx="3"/><text x="130" y="184.5" text-anchor="middle" fill="currentColor" stroke="none">S</text><path d="M155,180L196,180"/><path d="M204,172A8,8 0 0 0 204,188ZM216,172A8,8 0 0 1 216,188Z"/><path d="M224,180L260,180L260,115"/><text x="75" y="20" text-anchor="middle" fill="currentColor" stroke="none">cell E</text><text x="145" y="20" text-anchor="middle" fill="currentColor" stroke="none">K₁</text><text x="240" y="20" text-anchor="middle" fill="currentColor" stroke="none">0–10 kΩ box</text><text x="170" y="93" text-anchor="middle" fill="currentColor" stroke="none">galvanometer</text><text x="130" y="208" text-anchor="middle" fill="currentColor" stroke="none">low box</text><text x="210" y="208" text-anchor="middle" fill="currentColor" stroke="none">K₂</text></svg>
caption: K₁ alone closed: deflection θ. Both keys closed, S adjusted: deflection θ/2.
part: 240, 72 | High resistance R | Taken out first; keeps the current small.
part: 208, 115 | Galvanometer G | Shows θ, then θ/2.
part: 130, 154 | Shunt S | Low-resistance box; adjusted to halve the deflection.
part: 210, 154 | Key K₂ | Open for θ, closed for θ/2.
part: 145, 66 | Key K₁ | Closed only after R has been taken out.
```

```ng-draw
id: draw-half-deflection
title: Draw the half-deflection circuit
svg: ref: notes#half-deflection
time: 5
```

First, $K_2$ is open. A large resistance $R$ keeps the current small and sets a deflection $\theta$. Now close $K_2$. The shunt $S$ takes part of the current, and you change $S$ until the deflection is exactly $\theta/2$.

If $R$ is very large, the total current hardly changes when $K_2$ is closed. Half of it goes through the galvanometer, so the other half goes through $S$. Equal currents in parallel means equal resistances: $G\approx S$. The exact formula corrects for the small change in total current.

:::formula Resistance by half deflection
$$G=\frac{RS}{R-S}$$

$R$ = high series resistance, $S$ = shunt that halves the deflection. If $R\gg S$, then $G\approx S$.
:::

```ng-derive
id: derive-half-deflection
title: Derive G = RS/(R − S)
prompt: A cell of emf $E$ and a high resistance $R$ give a deflection $\theta$ in a galvanometer of resistance $G$. A shunt $S$ makes it $\theta/2$. Show that $G=\dfrac{RS}{R-S}$.
time: 6
check: $K_2$ open: $I_g=\dfrac{E}{R+G}$ | 1
check: $K_2$ closed: total current $I=\dfrac{E}{R+\frac{GS}{G+S}}$, and the galvanometer gets $I\dfrac{S}{G+S}$ | 1
check: So $I_g'=\dfrac{ES}{R(G+S)+GS}$ | 1
check: Put $I_g'=I_g/2$: $R(G+S)+GS=2S(R+G)$ | 1
check: Simplify: $RG-GS=RS$, so $G=\dfrac{RS}{R-S}$ | 1
```

```ng-graph
id: half-deflection-graph
title: Watch the deflection fall to half
x: S (Ω) | 1 | 300
y: % of θ | 0 | 100
curve: with shunt | 100*x*(R+G)/(R*(G+x)+G*x)
curve: half | 50
slider: G | $G$ (Ω) | 40 | 150 | 10 | 80
slider: R | $R$ (Ω) | 200 | 6000 | 100 | 5000
preset: R very large | G=80, R=5000
preset: R too small | G=80, R=200
note: With a large R the curve meets the 50 % line very near S = G. With R only 200 Ω it meets it at a much smaller S, so "G = S" would be badly wrong.
```

```ng-explain
id: half-why-large-r
prompt: In three lines, explain why a high resistance R is used in the half-deflection method.
lines: 3
answer: It keeps the current small enough for the galvanometer. It also keeps the total current almost the same when the shunt is joined, so half the current goes through S and half through G. Then S is almost equal to G.
```

**In one breath:** With R large, the shunt that halves the deflection carries the other half of the current, so S is almost G; exactly, G = RS/(R − S).

## Figure of merit

The figure of merit $k$ is the current that moves the pointer by **one division**. With $K_2$ open the current is $E/(R+G)$ and the deflection is $\theta$ divisions.

:::formula Figure of merit
$$k=\frac{E}{(R+G)\,\theta}$$

Unit: ampere per division. The full-scale current is $I_g=kN$ for $N$ divisions on one side of zero.
:::

A **small** $k$ means a **sensitive** galvanometer. [[Current sensitivity|current-sensitivity]] is the other way up: divisions per ampere, $1/k$.

```ng-numerical
id: gm-figure-of-merit
title: Figure of merit and full-scale current
question: A cell of emf {{E}} V in series with {{R}} Ω and a galvanometer of {{G}} Ω gives {{t}} divisions. Find the figure of merit in µA per division.
var: E | 2 | 4 | 0.5
var: R | 4000 | 8000 | 500
var: G | 60 | 120 | 10
var: t | 16 | 30 | 2
answer: E/((R+G)*t)*1e6
unit: µA/div
dp: 1
tol: 2
step: $I=\dfrac{E}{R+G}=\dfrac{ {{E}} }{ {{R+G}} }={{E/(R+G)*1e6:0}}\times10^{-6}$ A
step: $k=\dfrac{I}{\theta}=\dfrac{ {{E/(R+G)*1e6:0}}\times10^{-6} }{ {{t}} }$
step: $k=$ **{{E/((R+G)*t)*1e6:1}} µA per division**
```

**In one breath:** k is the current for one division; k = E/(R + G)θ; small k means a sensitive meter; I_g = kN.

## Procedure and sample readings

```ng-steps
id: gm-procedure
title: Half deflection, step by step
step: **Connect** the circuit with both keys open. Measure the emf E of the cell with a voltmeter.
step: Take out a **high resistance first** (about 5 kΩ). Only then close $K_1$.
step: Adjust R until the deflection θ is **large and even**, for example 30 divisions. Note R and θ.
step: Close $K_2$. **Without touching R**, change S until the deflection is θ/2. Note S.
step: Open $K_2$. The pointer should go back to θ; this checks that nothing else changed.
step: Repeat for four or five values of θ. Open $K_1$ when you finish.
```

```ng-video
id: video-figure-of-merit
title: Figure of Merit of a Galvanometer - MeitY OLabs
youtube: https://www.youtube.com/watch?v=6Zcv3gbNxJM
channel: amritacreate
note: Note which key is open for the first reading and which is closed for the second. Then draw the circuit.
```

The numbers are **sample readings**, made up to show the working. E = 3.0 V, N = 30 divisions.

| R (Ω) | θ (div) | S (Ω) |
|---|---|---|
| 4900 | 30 | 79 |
| 5300 | 28 | 78 |
| 5700 | 26 | 79 |
| 6200 | 24 | 79 |

:::skeleton Worked calculation (sample readings, row 1)
**Resistance:** $R=4900\ \Omega$, $S=79\ \Omega$

$$\begin{aligned}G&=\frac{4900\times79}{4900-79}\\&=80.3\ \Omega\end{aligned}$$

**Figure of merit:** $E=3.0$ V, $\theta=30$

$$\begin{aligned}k&=\frac{3.0}{(4980.3)(30)}\\&=2.0\times10^{-5}\ \text{A/div}\end{aligned}$$

**Means of all rows:** $\boxed{G=80\ \Omega}$ and $\boxed{k=2.0\times10^{-5}\ \text{A/div}}$
:::

**Result.** The resistance of the galvanometer is 80 Ω and its figure of merit is $2.0\times10^{-5}$ ampere per division *(sample readings)*.

```ng-numerical
id: gm-resistance
title: G by half deflection
question: A series resistance of {{R}} Ω gives a certain deflection. A shunt of {{S}} Ω halves it. Find the resistance of the galvanometer.
var: R | 1000 | 6000 | 500
var: S | 40 | 120 | 5
answer: R*S/(R-S)
unit: Ω
dp: 1
tol: 1
step: $G=\dfrac{RS}{R-S}=\dfrac{ {{R}}\times{{S}} }{ {{R}}-{{S}} }$
step: $G=$ **{{R*S/(R-S):1}} Ω**, a little more than S
```

**In one breath:** High R first, then K₁; set an even θ; close K₂, change only S to get θ/2; G from R and S, k from E, R, G and θ.

## Turning it into an ammeter

**Aim 2.** To convert the galvanometer, of known $G$ and $k$, into an ammeter or a voltmeter of a chosen range, and to verify it.

Our sample galvanometer has $G=80\ \Omega$ and $I_g=kN=2.0\times10^{-5}\times30=6.0\times10^{-4}$ A. Say we want a range of 0–30 mA. All but 0.6 mA must go round the coil, through a small [[shunt]].

:::skeleton Shunt for a range of 0–30 mA
$$\begin{aligned}S&=\frac{I_gG}{I_0-I_g}\\&=\frac{6.0\times10^{-4}\times80}{0.0300-0.0006}\\&=\boxed{1.63\ \Omega}\end{aligned}$$

**Length of shunt wire** (constantan, $d=0.32$ mm, $\rho=4.9\times10^{-7}$ Ω m):

$$\begin{aligned}l&=\frac{SA}{\rho}\\&=\frac{1.63\times8.04\times10^{-8}}{4.9\times10^{-7}}\\&=0.27\ \text{m}\end{aligned}$$
:::

Cut the wire 3–4 cm longer than this, because some of it goes under the terminals. Then adjust it until the galvanometer and a **standard milliammeter** in series agree.

```ng-figure
id: gm-ammeter
title: Checking the new ammeter
svg:
<svg viewBox="0 0 345 218" role="img" aria-label="Verifying the converted ammeter: galvanometer with a small shunt in parallel, in series with a standard milliammeter, cell, key and rheostat" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,130L30,40L61,40"/><path d="M61,40L67,40"/><path d="M67,29L67,51"/><path stroke-width="2.8" d="M72,35L72,45"/><path d="M78,29L78,51"/><path stroke-width="2.8" d="M83,35L83,45"/><path d="M83,40L89,40"/><path d="M89,40L141,40"/><path d="M149,32A8,8 0 0 0 149,48ZM161,32A8,8 0 0 1 161,48Z"/><path d="M169,40L215,40"/><path d="M215,40L220.0,33L230.0,47L240.0,33L250.0,47L260.0,33L270.0,47L275,40"/><path d="M227,64L257,30"/><path d="M257,30L250.6,32.9L254.9,36.7Z" fill="currentColor" stroke="none"/><path d="M275,40L320,40L320,130"/><path d="M30,130L62,130"/><circle cx="78" cy="130" r="16"/><text x="78" y="134.5" text-anchor="middle" fill="currentColor" stroke="none">mA</text><path d="M94,130L150,130"/><path d="M150,130L150,112L207,112"/><circle cx="220" cy="112" r="13"/><text x="220" y="116.5" text-anchor="middle" fill="currentColor" stroke="none">G</text><path d="M233,112L290,112L290,130L320,130"/><path d="M150,130L150,160L190,160"/><path stroke="#E0B400" stroke-width="2.4" d="M190,160L195.0,153L205.0,167L215.0,153L225.0,167L235.0,153L245.0,167L250,160"/><path d="M250,160L290,160L290,130"/><circle cx="150" cy="130" r="2.6" fill="currentColor" stroke="none"/><circle cx="290" cy="130" r="2.6" fill="currentColor" stroke="none"/><rect x="138" y="90" width="164" height="102" rx="8" class="u" stroke-dasharray="5 4"/><text x="220" y="184" text-anchor="middle" fill="currentColor" stroke="none">S (shunt wire)</text><text x="220" y="210" text-anchor="middle" fill="currentColor" stroke="none">your new ammeter</text><text x="78" y="166" text-anchor="middle" fill="currentColor" stroke="none">standard</text><text x="75" y="20" text-anchor="middle" fill="currentColor" stroke="none">cell</text><text x="155" y="20" text-anchor="middle" fill="currentColor" stroke="none">key</text><text x="245" y="20" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text></svg>
caption: The dashed box is the new ammeter: galvanometer and shunt in parallel. It is in series with the standard milliammeter.
part: 256, 112 | Galvanometer | Carries only 0.6 mA at full scale.
part: 170, 160 | Shunt S | Carries the rest of the current, 29.4 mA.
part: 114, 130 | Standard milliammeter | In series, so both meters carry the same current.
part: 300, 40 | Rheostat | Brings the current to the full range.
```

```ng-numerical
id: gm-shunt-length
title: How long is the shunt wire?
question: A shunt of {{S:1}} Ω is to be cut from constantan wire of diameter {{d:1}} mm (ρ = 4.9 × 10⁻⁷ Ω m). What length is needed?
var: S | 0.5 | 3 | 0.5
var: d | 0.3 | 0.6 | 0.1
let: A = 3.14159*d*d/4
answer: S*A*1e-6/(4.9e-7)*100
unit: cm
dp: 1
tol: 2
step: $A=\dfrac{\pi d^2}{4}={{A:4}}\times10^{-6}$ m²
step: $l=\dfrac{SA}{\rho}=\dfrac{ {{S:1}}\times{{A:4}}\times10^{-6} }{4.9\times10^{-7}}$ m $=$ **{{S*A*1e-6/(4.9e-7)*100:1}} cm**
```

**In one breath:** Ammeter: a small shunt in parallel, S = I_gG/(I₀ − I_g); cut a wire of that resistance and check against a standard meter in series.

## Turning it into a voltmeter

Now say we want a range of 0–3 V. With 3 V across it, the meter must still carry only $I_g$, so a **large resistance goes in series**.

:::skeleton Series resistance for a range of 0–3 V
$$\begin{aligned}R&=\frac{V_0}{I_g}-G\\&=\frac{3.0}{6.0\times10^{-4}}-80\\&=5000-80\\&=\boxed{4920\ \Omega}\end{aligned}$$
:::

```ng-figure
id: gm-voltmeter
title: Checking the new voltmeter
svg:
<svg viewBox="0 0 340 246" role="img" aria-label="Verifying the converted voltmeter: galvanometer with a large series resistance, in parallel with a standard voltmeter, fed from a rheostat used as a potential divider" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,85L30,35L106,35"/><path d="M106,35L112,35"/><path d="M112,24L112,46"/><path stroke-width="2.8" d="M117,30L117,40"/><path d="M123,24L123,46"/><path stroke-width="2.8" d="M128,30L128,40"/><path d="M128,35L134,35"/><path d="M134,35L196,35"/><path d="M204,27A8,8 0 0 0 204,43ZM216,27A8,8 0 0 1 216,43Z"/><path d="M224,35L310,35L310,85L230,85"/><path d="M130,85L138.3,78L155.0,92L171.7,78L188.3,92L205.0,78L221.7,92L230,85"/><path d="M130,85L30,85"/><path d="M190,112L190,94"/><path d="M190,94L187.1,100.4L192.9,100.4Z" fill="currentColor" stroke="none"/><path d="M190,112L285,112L285,200"/><path d="M30,85L30,200"/><circle cx="30" cy="85" r="2.6" fill="currentColor" stroke="none"/><circle cx="30" cy="150" r="2.6" fill="currentColor" stroke="none"/><circle cx="285" cy="150" r="2.6" fill="currentColor" stroke="none"/><path d="M30,150L142,150"/><circle cx="155" cy="150" r="13"/><text x="155" y="154.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M168,150L285,150"/><path d="M30,200L82,200"/><circle cx="95" cy="200" r="13"/><text x="95" y="204.5" text-anchor="middle" fill="currentColor" stroke="none">G</text><path d="M108,200L160,200"/><rect x="160.0" y="189.0" width="60" height="22" rx="3" stroke="#E0B400" stroke-width="2.4"/><text x="190" y="204.5" text-anchor="middle" fill="currentColor" stroke="none">R</text><path d="M220,200L285,200"/><rect x="68" y="179" width="166" height="42" rx="8" class="u" stroke-dasharray="5 4"/><text x="150" y="238" text-anchor="middle" fill="currentColor" stroke="none">your new voltmeter</text><text x="155" y="132" text-anchor="middle" fill="currentColor" stroke="none">standard</text><text x="120" y="16" text-anchor="middle" fill="currentColor" stroke="none">battery</text><text x="210" y="16" text-anchor="middle" fill="currentColor" stroke="none">key</text><text x="180" y="66" text-anchor="middle" fill="currentColor" stroke="none">rheostat</text></svg>
caption: The dashed box is the new voltmeter: galvanometer and R in series. It is in parallel with the standard voltmeter.
part: 133, 200 | Galvanometer | Full scale at 0.6 mA.
part: 252, 200 | Series resistance R | 4920 Ω for a range of 0–3 V.
part: 196, 150 | Standard voltmeter | In parallel, so both meters have the same voltage.
part: 98, 85 | Rheostat as potential divider | The slider takes the voltage from 0 upwards.
```

The [[rheostat]] here has **three** connections. It works as a potential divider, so the voltage across the meters can be taken smoothly from 0 to its full value.

**Checking the new voltmeter.** Each division now stands for $3.0/30=0.1$ V. Sample readings:

| Divisions | New meter (V) | Standard (V) |
|---|---|---|
| 10 | 1.0 | 1.00 |
| 20 | 2.0 | 1.95 |
| 30 | 3.0 | 3.00 |

**Result.** The galvanometer is converted into a voltmeter of range 0–3 V by 4920 Ω in series; its readings agree with the standard voltmeter within 0.05 V *(sample readings)*.

```ng-numerical
id: gm-series-resistance
title: Series resistance for a voltmeter
question: A galvanometer of resistance {{G}} Ω gives full scale at {{i}} mA. What series resistance makes it a voltmeter of range 0–{{V}} V?
var: G | 50 | 120 | 10
var: i | 0.5 | 2 | 0.5
var: V | 2 | 10 | 1
answer: V/(i*1e-3)-G
unit: Ω
dp: 0
tol: 1
step: $\dfrac{V_0}{I_g}=\dfrac{ {{V}} }{ {{i}}\times10^{-3} }={{V/(i*1e-3):0}}$ Ω
step: $R={{V/(i*1e-3):0}}-{{G}}=$ **{{V/(i*1e-3)-G:0}} Ω**, in series
```

```ng-fill
id: gm-which-resistor
title: Small or large, parallel or series?
cols: You want | What you add
row: An ammeter of larger range | [[a smaller shunt, in parallel]]
row: A voltmeter of larger range | [[a larger resistance, in series]]
row: The lowest resistance of all | [[an ammeter]]
row: The highest resistance of all | [[a voltmeter]]
```

**In one breath:** Voltmeter: a large resistance in series, R = V₀/I_g − G; check it in parallel with a standard voltmeter, fed from a potential divider.

## Precautions

1. Take out a **high** resistance before you close $K_1$. With $R=0$ the coil can burn.
2. Do not change $R$ while you adjust $S$.
3. Choose an **even** $\theta$, so that $\theta/2$ is a whole division.
4. Use a cell of steady emf and tight plugs.
5. Never join a galvanometer straight across a cell.

<aside class="side-note"><b>Side note:</b> In 1901 Willem Einthoven built a galvanometer with a single silver-coated quartz thread in a strong magnetic field. It was light enough to follow the tiny currents of a beating heart, and it recorded clear electrocardiograms. He received the Nobel Prize in 1924.</aside>

```ng-mnemonic
id: gm-high-first
title: Save the coil
trick: **High before key**
meaning: Take out the **high** resistance before you close the **key** $K_1$.
prompt: What must you do before closing the main key in the half-deflection experiment?
```

```ng-mnemonic
id: gm-half-equal
title: Half means equal
trick: **Half the swing, equal the thing**
meaning: Half the deflection means equal currents in G and S, so $S\approx G$ (when R is large).
prompt: In the half-deflection method, why is the shunt nearly equal to G?
```

```ng-fill
id: gm-fault-finder
title: What went wrong?
cols: What the student did | The result
row: Closed $K_1$ with all plugs in | [[R = 0: very large current, the coil may burn]]
row: Changed R while adjusting S | [[the formula no longer holds]]
row: Started from θ = 25 | [[12.5 divisions is hard to read]]
row: Used a weak old cell | [[its emf falls, so θ drifts]]
```

**In one breath:** High resistance first, R fixed while S changes, an even deflection, a steady cell, tight plugs.
