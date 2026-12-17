# Ch 2 · Thermodynamics and Refrigeration Cycles

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-02">open Fundamentals Ch 2 on this phone</a> to read it beside these notes.</aside>

A chiller is a machine for lifting heat uphill. It takes heat out of water at 7 °C and throws it into air or water at 35–50 °C, and it pays for the lift in compressor work. This chapter puts numbers on the lift: how little work the laws of physics demand, how much a real cycle spends, and where the difference goes. Every number below we computed ourselves from open property data.

:::tip Three big ideas
1. **The temperatures set the price.** The Carnot COP, $T_L/(T_H - T_L)$, is the most cooling any machine can give per kW of work between two temperatures; every kelvin of lift you add costs about 3 %.
2. **Work spent = minimum work + lost work.** Each component destroys some of the work you paid for, by exactly $T_0$ times the entropy it makes; an exergy audit shows which part to fix first.
3. **A cycle is four steady-flow devices in a loop.** Compressor, condenser, expansion device and evaporator each obey $\dot Q - \dot W = \dot m\,\Delta h$; the p–h chart draws them as four lines.
:::

:::tip You need from earlier
- The steady-flow energy equation and control volumes (HVAC Mastery Ch 1)
- Saturation, quality and the p–h chart (HVAC Mastery Ch 2)
- The second law, reversed Carnot cycle and COP (HVAC Mastery Ch 3)
- The IIT Kharagpur lessons on [vapour compression](#/hvac/rac-iitkgp/ch-10) and [cycle modifications](#/hvac/rac-iitkgp/ch-11), if you want a second telling
:::

## Two laws for a machine with pipes

A refrigeration plant is built from **[[control volumes|control-volume]]**: fixed boxes that fluid flows through. At [[steady flow|steady-flow]] nothing inside changes with time, so what comes in must go out: mass, and energy.

:::formula Steady-flow energy equation, one inlet and one outlet
$\dot Q - \dot W = \dot m\,(h_2 - h_1)$

kW, kg/s, kJ/kg. Heat in and work out are positive. Kinetic and potential energy are dropped: below about 30 m/s and 10 m of height they are under 1 kJ/kg. Slip: signing the compressor's work as positive.
:::

The first law only keeps the books. The second law says which way they may run. Its accounting quantity is **[[entropy]]**: heat $\dot Q$ crossing a boundary at temperature $T$ carries entropy $\dot Q/T$ with it, and every real process makes more on top. For a steady control volume:

:::formula Entropy balance for a steady control volume
$\dot S_\text{gen} = \dot m\,(s_2 - s_1) - \sum \dfrac{\dot Q_k}{T_k} \;\ge\; 0$

kW/K. $T_k$ is the boundary temperature where heat $\dot Q_k$ crosses (kelvin). Equal to zero only for a reversible device. Slip: using °C in $\dot Q/T$.
:::

Apply both laws to a perfect refrigerator that takes $\dot Q_L$ from a cold reservoir at $T_L$ and rejects $\dot Q_H$ to a hot one at $T_H$. Energy: $\dot Q_H = \dot Q_L + \dot W$. Entropy with $\dot S_\text{gen} = 0$: $\dot Q_H/T_H = \dot Q_L/T_L$. Eliminate $\dot Q_H$ and the best ratio of cooling to work drops out.

:::formula Carnot COP of a refrigerator
$COP_\text{Carnot} = \dfrac{T_L}{T_H - T_L}$

Both in kelvin. The bottom line, $T_H - T_L$, is the **[[lift]]**. Slip: putting °C on top; 5 °C is 278.15 K.
:::

Between 5 °C and 40 °C the limit is $278.15/35 = 7.95$. Halve the lift and the limit doubles. That single fraction explains why a chiller plant engineer fights for every kelvin: warmer chilled water, colder condenser water.

```ng-numerical
id: ch02-carnot-cop
title: The Carnot limit for a chiller
question: A chiller evaporates at {{te}} °C and condenses at {{tc}} °C. Find the highest COP physics allows.
var: te | 0 | 12 | 1
var: tc | 30 | 65 | 1
let: cop = (te + 273.15)/(tc - te)
answer: cop
dp: 2
tol: 1
step: $COP_\text{Carnot} = \dfrac{T_L}{T_H - T_L} = \dfrac{ {{te}} + 273.15}{ {{tc}} - {{te}} }$
step: $COP_\text{Carnot} =$ **{{cop:2}}**
```

**In one breath:** every device in the plant is a steady control volume obeying $\dot Q - \dot W = \dot m\,\Delta h$ and an entropy balance with $\dot S_\text{gen} \ge 0$. Put both on a reversible refrigerator and the Carnot COP $T_L/(T_H - T_L)$ appears: the lift sets the price.

## The ideal vapour-compression cycle

A working fluid that boils and condenses carries heat at nearly constant temperature, which is what the Carnot cycle wants. The **[[vapour-compression cycle|vapour-compression-cycle]]** keeps that idea but swaps the two awkward Carnot steps (compressing a wet mixture, expanding liquid through a turbine) for practical ones.

1. **1 → 2, compressor:** saturated vapour is compressed [[isentropically|isentropic]] to the condensing pressure. It leaves superheated.
2. **2 → 3, condenser:** at constant pressure the vapour cools to saturation, condenses, and leaves as saturated liquid.
3. **3 → 4, expansion valve:** the liquid is [[throttled|throttling]]. No work, no heat, so $h_4 = h_3$, and part of it flashes to vapour.
4. **4 → 1, evaporator:** at constant pressure the wet mixture boils to saturated vapour, taking heat from the chilled water.

On a chart of pressure (log scale) against enthalpy the cycle is a lopsided box, and every heat and work is a horizontal distance you can read off.

<figure class="fig" id="ch02-ph-cycle">
<svg viewBox="0 0 340 220" role="img" aria-label="Our sketch of the ideal vapour-compression cycle on a pressure–enthalpy chart: the saturation dome, the evaporator line at low pressure from state 4 inside the dome to state 1 on the vapour line, compression up and to the right to state 2, the condenser line at high pressure from state 2 back across the dome to state 3 on the liquid line, and a vertical drop from 3 to 4 through the expansion valve" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,196 H322 M30,196 V14"/>
<path d="M60,196 L75,150 L95,70 L120,40 L170,28 L215,40 L245,70 L262,110 L272,150 L278,196" class="u" stroke-width="2" stroke-linejoin="round"/>
<path d="M95,150 H272 L305,70 H95 Z" stroke-width="2.5"/>
<path d="M95,70 V150" stroke="#E0B400" stroke-width="2.5"/>
<circle cx="272" cy="150" r="3.5" fill="currentColor"/>
<circle cx="305" cy="70" r="3.5" fill="currentColor"/>
<circle cx="95" cy="70" r="3.5" fill="currentColor"/>
<circle cx="95" cy="150" r="3.5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="280" y="166">1</text>
<text x="310" y="62">2</text>
<text x="80" y="62">3</text>
<text x="80" y="166">4</text>
<text x="200" y="214">h, kJ/kg</text>
<text x="36" y="12">p, log scale</text>
</g>
</svg>
<figcaption>Our sketch. The yellow line is the expansion valve: straight down, because a throttle keeps enthalpy constant.</figcaption>
</figure>

```ng-figure
id: ch02-ph-parts
title: Reading the cycle on a p–h chart
svg: ref: notes#ch02-ph-cycle
caption: Tap each part: what crosses the boundary there, and what stays constant?
part: 180, 150 | Evaporator (4 → 1) | Constant pressure and temperature while it boils; takes in $q_e = h_1 - h_4$.
part: 289, 110 | Compressor (1 → 2) | Takes in work $w = h_2 - h_1$; ideal compression keeps entropy constant.
part: 275, 70 | Desuperheating (2 → dome) | The hot gas cools at constant pressure before it can condense.
part: 170, 70 | Condensing (dome → 3) | Constant temperature; rejects $q_c = h_2 - h_3$ in all.
part: 95, 112 | Expansion valve (3 → 4) | No work, no heat: $h_4 = h_3$. Part of the liquid flashes to vapour.
part: 170, 34 | Critical point | Above it there is no boiling or condensing; keep the condenser well below it.
```

```ng-draw
id: ch02-draw-ph
title: Draw the ideal cycle on a p–h chart from memory
svg: ref: notes#ch02-ph-cycle
time: 5
```

:::formula The cycle in four enthalpies
$q_e = h_1 - h_4,\quad w = h_2 - h_1,\quad q_c = h_2 - h_3$

$COP = \dfrac{h_1 - h_4}{h_2 - h_1}$

kJ/kg of refrigerant. $q_e$ is the **[[refrigerating effect|refrigerating-effect]]**. Check: $q_c = q_e + w$. Slip: taking $h_4$ as the saturated-liquid enthalpy at the evaporator; it is $h_3$.
:::

:::skeleton Worked example: the ideal R-134a cycle, 5 °C / 40 °C
1. **Given:** R-134a evaporating at 5 °C (350 kPa), condensing at 40 °C (1017 kPa). From open property data (CoolProp): $h_1 = 401.5$, $h_{2s} = 423.7$, $h_3 = 256.4$ kJ/kg; at 5 °C $h_f = 206.8$ kJ/kg. **To find:** $q_e$, $w$, COP, quality after the valve, mass flow for 500 kW.
2. **Refrigerating effect:** $q_e = 401.5 - 256.4 = 145.1$ kJ/kg.
3. **Work:** $w = 423.7 - 401.5 = 22.2$ kJ/kg; so $COP = 145.1/22.2 = $ **6.55**.
4. **Flash after the valve:** $x_4 = (256.4 - 206.8)/(401.5 - 206.8) = 0.255$: a quarter of the liquid boils off in the valve, doing no useful cooling.
5. **Mass flow:** $\dot m = 500/145.1 = 3.45$ kg/s; power $= 3.45 \times 22.2 = 76$ kW.
6. **Check:** Carnot between the same temperatures is 7.95, so the ideal cycle reaches 82 % of it. The 18 % gap is the throttle and the superheated discharge. ✓
:::

```ng-mnemonic
id: ch02-box-on-ph
title: Which way round the p–h box?
trick: **Boil low, Squeeze up, Cool high, Drop down**
meaning: **Evaporator** along the bottom, **compressor** up and to the right, **condenser** along the top, **valve** straight down.
prompt: In what order do the four lines of the cycle run on a p–h chart?
```

**In one breath:** the ideal cycle is isentropic compression, constant-pressure condensing, throttling at constant enthalpy and constant-pressure boiling. On a p–h chart it is a box; COP $= (h_1 - h_4)/(h_2 - h_1)$, and the throttle and the hot discharge keep it below Carnot.

## The real cycle

Real plants differ from the ideal in four ways, and each one shows up on the chart.

- **[[Superheat|superheat]] at the evaporator exit** (about 5 K) protects the compressor from liquid. For R-134a it barely moves the COP: from 6.55 to 6.57 at 5 K.
- **[[Subcooling|subcooling]] at the condenser exit** moves state 3 left, so $h_4$ falls and the refrigerating effect grows for free: 5 K raises the ideal COP from 6.55 to 6.88, about 5 %.
- **The compressor is not isentropic.** Friction, leakage and heating of the suction gas make it absorb more work than the ideal.
- **Pressure drops** in the suction line and the heat exchangers force the compressor to start lower and finish higher than the saturation temperatures suggest.

:::formula Isentropic efficiency of a compressor
$\eta_s = \dfrac{h_{2s} - h_1}{h_2 - h_1}$

Ideal work over actual work, from the same inlet to the same pressure. Typical 0.65–0.80. Slip: putting the actual work on top; $\eta_s$ must come out below 1.
:::

:::skeleton Worked example: a 1000 kW water-cooled chiller
1. **Given:** R-134a, evaporating 5 °C, condensing 40 °C, 5 K superheat, 5 K subcooling, $\eta_s = 0.75$. Property data: $h_1 = 406.1$ kJ/kg, $v_1 = 0.0599$ m³/kg, $h_{2s} = 428.9$, $h_3 = 249.0$ kJ/kg. **To find:** flow, power, COP, discharge state, heat rejected.
2. **Actual discharge:** $h_2 = 406.1 + (428.9 - 406.1)/0.75 = 436.5$ kJ/kg, which is **55.5 °C** at 1017 kPa.
3. **Refrigerating effect:** $q_e = 406.1 - 249.0 = 157.1$ kJ/kg; $\dot m = 1000/157.1 = 6.37$ kg/s.
4. **Power:** $\dot W = 6.37 \times (436.5 - 406.1) = 193$ kW; $COP = 1000/193 = $ **5.17**.
5. **Suction volume:** $6.37 \times 0.0599 = 0.381$ m³/s: this sets the compressor's size.
6. **Condenser:** $\dot Q_c = 1000 + 193 = 1193$ kW.
7. **Check:** 5.17 is 65 % of the Carnot 7.95, a sensible figure for a real machine. ✓
:::

The most useful number for a plant engineer is how fast COP falls with lift. For this machine, one kelvin more at the condenser costs **3.4 %** of COP and one kelvin more at the evaporator gains **3.8 %**. Hence the rule of thumb in the first big idea, and hence the money in clean condenser tubes, warmer chilled water and lower condenser water.

```ng-graph
id: ch02-cop-lift
title: How COP falls as the condenser gets hotter
x: Condensing temperature (°C) | 30 | 70
y: COP | 0 | 12
curve: Carnot | (te + 273.15)/(x - te)
curve: Real machine | eta*(te + 273.15)/(x - te)
slider: te | evaporating $t_e$ (°C) | 0 | 12 | 1 | 5
slider: eta | share of Carnot reached | 0.4 | 0.8 | 0.05 | 0.6
preset: Water-cooled chiller | te=5, eta=0.65
preset: Air-cooled chiller | te=5, eta=0.55
note: The curve is steepest at low lift: the same 1 K matters more for a water-cooled plant than you might think, and the share of Carnot itself falls as the lift grows.
```

```ng-numerical
id: ch02-real-cop
title: COP from four enthalpies and a compressor efficiency
question: A cycle has $h_1$ = 406 kJ/kg, $h_{2s}$ = 429 kJ/kg and $h_3$ = {{h3}} kJ/kg. The compressor's isentropic efficiency is {{eta}}. Find the COP.
var: h3 | 240 | 260 | 2
var: eta | 0.6 | 0.85 | 0.05
let: w = (429 - 406)/eta
answer: (406 - h3)/w
dp: 2
tol: 1
step: $w = \dfrac{429 - 406}{ {{eta}} } = {{w:1}}$ kJ/kg
step: $COP = \dfrac{406 - {{h3}} }{ {{w:1}} } =$ **{{(406 - h3)/w:2}}**
```

**In one breath:** subcooling gives cooling for free, superheat protects the compressor, and the real compressor's [[isentropic efficiency|isentropic-efficiency]] raises the work and the discharge temperature. Around 5/40 °C each kelvin of lift costs about 3.4 % of COP.

## Exergy: an audit of lost work

The real chiller above uses 193 kW. What is the least it could use? Suppose the chilled water it serves is effectively a reservoir at 10 °C and the condenser water one at 35 °C. Then a perfect machine needs only $1000 \times (308.15/283.15 - 1) = 88$ kW. The other 105 kW is lost, and the second law says exactly where.

**[[Exergy]]** is the useful work a quantity of energy could still deliver in surroundings at $T_0$. Each device that makes entropy destroys exergy in proportion, a result called the Gouy–Stodola theorem.

:::formula Lost work in a device (Gouy–Stodola)
$\dot W_\text{lost} = T_0\,\dot S_\text{gen}$

kW; $T_0$ is the heat-sink temperature in K. For a whole refrigerator: $\dot W = \dot W_\text{min} + T_0 \sum \dot S_\text{gen}$. Slip: picking a $T_0$ other than the sink you actually reject to.
:::

We worked out $\dot S_\text{gen}$ for each component of the 1000 kW chiller from its entropies ($s_1 = 1.7408$, $s_2 = 1.7641$, $s_3 = 1.1666$, $s_4 = 1.1762$ kJ/kg K) and the entropy balance, with $T_0 = 308.15$ K:

```ng-fill
id: ch02-exergy-audit
title: Where the 193 kW goes (1000 kW chiller, 10 °C and 35 °C reservoirs)
cols: Item | kW | Share of input
row: Minimum work (Carnot) | [[88.3]] | 46 %
row: Compressor | [[45.8]] | [[24 %]]
row: Condenser (5 K above the water) | 21.2 | 11 %
row: Expansion valve | [[18.8]] | 10 %
row: Evaporator (5 K below the water) | 19.3 | 10 %
```

The four losses add back to 193 kW, a good check on the arithmetic. The audit ranks the fixes: a better compressor first, then the two temperature differences in the heat exchangers (more surface, clean tubes), then the throttle (subcooling, an economiser, or an expander in very large plants). The ratio $\dot W_\text{min}/\dot W = 0.46$ is the plant's **[[second-law efficiency|second-law-efficiency]]**.

```ng-mnemonic
id: ch02-gouy-stodola
title: How much work does a device waste?
trick: **Lost work = T-nought times S-gen**
meaning: Multiply the entropy a device makes by the **sink temperature in kelvin**: $\dot W_\text{lost} = T_0\,\dot S_\text{gen}$.
prompt: What do you multiply a device's entropy generation by to get its lost work?
```

```ng-explain
id: ch02-why-valve-loses
prompt: In three lines, explain why an expansion valve wastes work even though no work and no heat cross its boundary.
lines: 3
```

**In one breath:** the work a chiller uses is the Carnot minimum plus $T_0$ times the entropy each device makes. For our 1000 kW machine the minimum is 88 kW; the compressor wastes 46 kW and each heat exchanger and the valve about 20 kW, which ranks the fixes.

## Gliding temperatures: the Lorenz cycle

A chiller does not really cool water at one temperature. The water enters at 12 °C and leaves at 7 °C; condenser water enters at 32 °C and leaves at 37 °C. A pure refrigerant boils at one temperature, so it must sit below 7 °C and condense above 37 °C, and the Carnot limit for those is $280.15/30 = 9.34$.

A cycle whose refrigerant temperature follows the water on both sides wastes less. This ideal is the **[[Lorenz cycle|lorenz-cycle]]**, and its limit uses the entropy-weighted mean temperature of each stream:

:::formula Lorenz COP for streams that change temperature
$\bar T = \dfrac{T_\text{in} - T_\text{out}}{\ln(T_\text{in}/T_\text{out})}$, $\quad COP_\text{Lorenz} = \dfrac{\bar T_L}{\bar T_H - \bar T_L}$

Kelvin. Slip: using the arithmetic mean; it is close but not the entropic mean.
:::

For 12 → 7 °C and 32 → 37 °C: $\bar T_L = 282.64$ K, $\bar T_H = 307.64$ K, so $COP_\text{Lorenz} = 11.3$, about 21 % above 9.34. [[Zeotropic blends|zeotropic-blend]] have a **[[temperature glide|temperature-glide]]** while they boil and condense, and in counterflow exchangers they can follow part of that ideal. The price: a leak changes the blend's composition, and the glide makes superheat and subcooling harder to read on site.

```ng-numerical
id: ch02-lorenz
title: The Lorenz limit for a chiller
question: Chilled water goes from {{a}} °C to {{b}} °C; condenser water from 32 °C to {{c}} °C. Find the Lorenz COP.
var: a | 11 | 14 | 1
var: b | 5 | 8 | 1
var: c | 35 | 40 | 1
let: TL = (a - b)/ln((a + 273.15)/(b + 273.15))
let: TH = (c - 32)/ln((c + 273.15)/305.15)
answer: TL/(TH - TL)
dp: 2
tol: 1
step: $\bar T_L = {{TL:2}}$ K, $\bar T_H = {{TH:2}}$ K
step: $COP_\text{Lorenz} = \dfrac{ {{TL:2}} }{ {{TH - TL:2}} } =$ **{{TL/(TH - TL):2}}**
```

**In one breath:** when the water changes temperature, the true limit is the Lorenz COP built on entropic mean temperatures, about a fifth above the Carnot COP for a typical chiller. Gliding blends can chase it in counterflow, at the cost of harder servicing.

## Two stages and a flash tank

At high lift, the throttle's loss grows: at 60 °C condensing, more than a third of R-134a flashes in the valve. A **[[flash economiser|flash-economiser]]** expands in two steps. The first valve drops the liquid to an intermediate pressure; a tank separates the flash gas, which goes straight to a mid-point port of the compressor; only liquid goes on to the evaporator.

```ng-steps
id: ch02-economiser
title: What a flash economiser does, step by step
step: **First valve:** liquid at the condensing pressure drops to the intermediate pressure; part of it flashes.
step: **Flash tank:** the vapour is separated and piped to the compressor's mid-point port.
step: **Second valve:** only the colder liquid goes on to the evaporator, so each kg there carries more cooling.
step: **Compressor:** the flash gas is compressed only from the intermediate pressure, not from the evaporator pressure.
```

:::skeleton Worked example: economiser at 60 °C condensing
1. **Given:** R-134a, 5 °C evaporating, 60 °C condensing, $\eta_s = 0.75$ on each stage, intermediate pressure the geometric mean, 767 kPa (29.8 °C). $h_3 = 287.5$; at 767 kPa $h_f = 241.5$, $h_g = 414.7$ kJ/kg. **To find:** flash fraction and COP gain.
2. **Flash fraction:** $x = (287.5 - 241.5)/(414.7 - 241.5) = $ **0.266**.
3. **Effect per kg in the evaporator:** $401.5 - 241.5 = 160.0$ kJ/kg instead of $401.5 - 287.5 = 114.0$.
4. **Result:** working both stages through, COP rises from 2.63 (single stage) to **3.09**, a gain of 17 %.
5. **Check:** at 40 °C condensing the same trick gains only 8 %, because only 15 % flashes at the middle pressure. ✓
:::

**In one breath:** at high lift a flash economiser expands in two steps and compresses the flash gas only from the middle pressure. At 60 °C condensing it lifts R-134a's COP by about 17 %; screw and centrifugal chillers use the same idea.

## Heat-driven cycles: absorption

An absorption chiller replaces the compressor with a liquid that absorbs the vapour at low pressure (lithium bromide solution for water, or water for ammonia), a pump, and a generator where heat drives the vapour out again at high pressure. Pumping a liquid takes almost no work; heat does the lifting. See the IIT Kharagpur lesson on [absorption systems](#/hvac/rac-iitkgp/ch-14).

The limit follows from the two laws again. Think of an ideal heat engine running between the generator heat at $T_g$ and the sink $T_0$, driving an ideal refrigerator between $T_c$ and $T_0$:

:::formula Highest COP of a heat-driven chiller
$COP_\text{max} = \left(1 - \dfrac{T_0}{T_g}\right)\dfrac{T_c}{T_0 - T_c}$

Kelvin; $T_g$ the heat supply, $T_0$ the sink, $T_c$ the cold space. Slip: comparing this "heat COP" with an electric chiller's COP as if kW of heat and kW of electricity were worth the same.
:::

With 90 °C hot water, a 35 °C sink and a 5 °C evaporator the limit is **1.40**; with 150 °C steam it is **2.52**. Real machines reach about half: the US Department of Energy lists single-stage units at a COP of 0.70–0.79 and two-stage units at 1.35–1.42. So a single-stage unit rejects about 2.3 kW of heat per kW of cooling, against about 1.2 kW for an electric chiller: bigger cooling towers, more make-up water.

```ng-numerical
id: ch02-absorption-limit
title: The ceiling for a heat-driven chiller
question: Heat arrives at {{tg}} °C, the sink is at {{t0}} °C and the evaporator at 5 °C. Find the highest COP possible.
var: tg | 80 | 180 | 10
var: t0 | 30 | 45 | 1
let: c = (1 - (t0 + 273.15)/(tg + 273.15))*278.15/(t0 - 5)
answer: c
dp: 2
tol: 1
step: $COP_\text{max} = \left(1 - \dfrac{ {{t0}} + 273.15}{ {{tg}} + 273.15}\right)\dfrac{278.15}{ {{t0}} - 5}$
step: $COP_\text{max} =$ **{{c:2}}**
```

**In one breath:** an absorption chiller lifts heat with heat; its ceiling is a Carnot engine driving a Carnot refrigerator. Real single-stage machines reach about 0.7, two-stage about 1.4, and they reject roughly twice the heat of an electric chiller.

## In the Gulf

**Air-cooled at 50 °C is a different machine.** An air-cooled condenser runs about 15 K above the air, so a 50 °C afternoon means condensing near 65 °C. Our R-134a cycle with the same compressor drops from COP 5.17 (water-cooled, 40 °C condensing) to **2.48**: more than twice the power for the same cooling, a discharge near 85 °C, and 41 % of the liquid flashing in the valve. A split unit on R-32 that runs at COP 3.8 on a 35 °C rating day manages about 2.7 at 46 °C, with a discharge near 120 °C that strains the oil.

**Ratings now include the heat.** Product ratings were long made at 35 °C outdoors (T1). Eurovent's *Desert* certification, introduced in 2025, also tests at 46 °C (T3) and checks that the unit keeps running at 52 °C ([Eurovent Certification](https://www.eurovent-certification.com/en/cms/news/introducing-desert-certification)); the UAE's air-conditioner standard UAE.S 5010-1 sets efficiency labels and minimum levels ([IEA policy page](https://www.iea.org/policies/6901-uaes-5010-12014-household-air-conditioners)). On a submittal, ask for the T3 figure, not just T1.

**Why district cooling pays.** A water-cooled plant rejects heat at the wet bulb, not the dry bulb: condenser water in the low 30s keeps condensing near 40 °C even on a 46 °C day, which is the lift arithmetic behind large district-cooling plants. The cost is water: a 1000 kW chiller rejects about 1200 kW, which evaporates about 1.8 m³ of tower water an hour, so many plants use treated sewage effluent or seawater.

**Every kelvin is worth about 3 %.** Fouled condenser tubes that raise the approach from 2 K to 5 K take our 1000 kW chiller from COP 5.35 to 4.83: 20 kW more for nothing. Cleaning tubes and lowering condenser water are the cheapest efficiency projects in a Gulf plant room.

```ng-numerical
id: ch02-gulf-power
title: Power for the same cooling at two condensing temperatures
question: A plant needs {{q}} kW of cooling. Water-cooled it runs at COP 5.17; air-cooled on a 50 °C day at COP 2.48. How many kW more does the air-cooled plant draw?
var: q | 500 | 5000 | 500
answer: q/2.48 - q/5.17
unit: kW
dp: 0
tol: 1
step: Water-cooled: $\dfrac{ {{q}} }{5.17} = {{q/5.17:0}}$ kW; air-cooled: $\dfrac{ {{q}} }{2.48} = {{q/2.48:0}}$ kW
step: Extra power: **{{q/2.48 - q/5.17:0}} kW**
```

**In one breath:** at Gulf peaks an air-cooled machine condenses near 65 °C and needs about twice the power of a water-cooled one; ask for T3 (46 °C) ratings, value every kelvin of approach, and count the tower water a water-cooled or district plant evaporates.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the chapters on thermodynamics and vapour compression (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, in this app as [Thermodynamics: Part I](#/hvac/rac-iitkgp/ch-04), [Part II](#/hvac/rac-iitkgp/ch-05), [Vapour compression](#/hvac/rac-iitkgp/ch-10), [Cycle modifications](#/hvac/rac-iitkgp/ch-11), [Multi-stage systems](#/hvac/rac-iitkgp/ch-12) and [Absorption](#/hvac/rac-iitkgp/ch-14) (CC BY-SA): the cycles, the Lorenz cycle and the heat-driven COP limit.
- Y.A. Çengel and M.A. Boles, *Thermodynamics: An Engineering Approach*, the chapters on entropy, exergy and refrigeration cycles: the entropy balance and the Gouy–Stodola result.
- C.P. Arora, *Refrigeration and Air Conditioning*: multistage compression and flash intercooling.
- [CoolProp](https://coolprop.org) (I.H. Bell et al., open-source property library, version 8.1): every refrigerant property used here, computed by us.
- [US DOE, *Absorption Chillers for CHP Systems* fact sheet](https://www.energy.gov/sites/prod/files/2017/06/f35/CHP-Absorption%20Chiller-compliant.pdf): COP 0.70–0.79 single-stage, 1.35–1.42 two-stage.
- [Eurovent Certification, *Introducing Desert certification*](https://www.eurovent-certification.com/en/cms/news/introducing-desert-certification) (2025): T1 35 °C, T3 46 °C, operation at 52 °C.
- [IEA, *UAE.S 5010-1:2014 Household air-conditioners*](https://www.iea.org/policies/6901-uaes-5010-12014-household-air-conditioners): the UAE's labelling standard.
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
