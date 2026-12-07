# Ch 2 · Pure substances, property tables and the p–h chart

A refrigerant earns its living by changing phase. It boils in the evaporator at a low temperature, soaking up heat, and condenses in the condenser at a high temperature, giving that heat away. To design or service any refrigeration system you must be able to say, for any point in the loop, whether the refrigerant is liquid, vapour or a mixture of both, and read its pressure, temperature, enthalpy and entropy. That is what this chapter teaches: how a pure substance behaves as it is heated, how its properties are tabulated, and how to read the one chart every refrigeration engineer carries in their head, the pressure–enthalpy chart.

:::tip You need from earlier
- Specific properties v, u, h and absolute pressure (Ch 1)
- The steady-flow energy equation and $h_4 = h_3$ across a valve (Ch 1)
- Latent heat and $Q = mc\Delta T$ (Class 11 Physics, Thermal Properties of Matter)
- Critical temperature and the liquefaction of gases (Class 11 Chemistry, States of Matter)
:::

## Pure substances and the two-property rule

A **[[pure substance|pure-substance]]** has the same chemical make-up all through, even while it changes phase. Water is one: ice, liquid and steam are all H₂O. Every single-component refrigerant (R-134a, R-32, ammonia, CO₂, propane) is one too. A mixture of liquid water and steam is still a pure substance, because both phases have the same composition. Air is usually treated as one as long as it stays a gas.

How many properties must you know to fix the state? For a simple pure substance in equilibrium the answer is **two independent [[intensive properties|intensive-property]]**. Give pressure and temperature of a superheated vapour, and its volume, enthalpy and entropy are all fixed; that is what a superheated table does.

The catch is the word *independent*. While a liquid is boiling, its temperature is tied to its pressure: water at 1 atm boils at 100 °C and at no other temperature. Pressure and temperature then say the same thing, so they count as only one property. To fix the state of a boiling mixture you need one of them plus something else, such as how much of it has turned to vapour.

:::tip Two properties, but not p and T inside the dome
For a liquid–vapour mixture, p and T are not independent. Pair one of them with quality, v, h or s.
:::

```ng-explain
id: ch02-two-property-rule
prompt: In three lines, explain why pressure and temperature fix the state of a superheated vapour but not of a boiling liquid–vapour mixture.
lines: 3
```

**In one breath:** a pure substance has one fixed chemical composition in every phase. Two independent intensive properties fix its state, but inside the boiling region p and T count as one.

## Heating at constant pressure: five states

Put 1 kg of liquid refrigerant in a cylinder under a free piston, so the pressure stays constant, and add heat slowly. Watch the thermometer.

```ng-steps
id: ch02-heating-steps
title: Heating a liquid at constant pressure
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Temperature against heat added: liquid warms, boils at constant temperature, then the vapour warms" fill="none" stroke="currentColor" stroke-width="1.5" font-size="10">
<path d="M40,12 V180 H310"/><path d="M36,20 L40,12 L44,20"/><path d="M302,176 L310,180 L302,184"/>
<path d="M40,100 H220" stroke-dasharray="4 3"/>
<g fill="currentColor" stroke="none"><text x="22" y="20" font-size="11">T</text><text x="246" y="196">heat added</text><text x="6" y="104">t sat</text></g>
<g data-step="1"><path d="M50,165 L100,100" class="u" stroke-width="2.5"/><text x="96" y="160" fill="currentColor" stroke="none">liquid warms</text></g>
<g data-step="2"><circle cx="100" cy="100" r="4" fill="currentColor"/><text x="56" y="86" fill="currentColor" stroke="none">saturated liquid</text></g>
<g data-step="3"><path d="M100,100 H220" stroke="#E0B400" stroke-width="3"/><text x="112" y="120" fill="currentColor" stroke="none">boiling: T constant</text></g>
<g data-step="4"><circle cx="220" cy="100" r="4" fill="currentColor"/><text x="226" y="118" fill="currentColor" stroke="none">saturated vapour</text></g>
<g data-step="5"><path d="M220,100 L290,35" class="u" stroke-width="2.5"/><text x="150" y="40" fill="currentColor" stroke="none">vapour warms</text></g>
</svg>
step: **Subcooled liquid.** The temperature rises steadily; the heat added is sensible heat, $Q = mc\Delta T$.
step: **Saturated liquid.** The liquid reaches its boiling point at this pressure and is about to boil.
step: **Wet mixture.** Heat now turns liquid into vapour at constant temperature; this is latent heat.
step: **Saturated vapour.** The last drop has boiled; the vapour is on the edge of condensing.
step: **Superheated vapour.** Further heat raises the vapour temperature again.
```

The boiling temperature at a given pressure is the **[[saturation temperature|saturation-temperature]]**. A liquid colder than that is **[[subcooled|subcooled-liquid]]** (also called compressed liquid). A liquid exactly at it is a **[[saturated liquid|saturated-liquid]]**; a vapour exactly at it is a saturated (dry) vapour. Between them lies the wet mixture, and a vapour hotter than the saturation temperature is **[[superheated|superheated-vapour]]**. Heat that changes the temperature is **[[sensible heat|sensible-heat]]**; heat that changes the phase at constant temperature is **[[latent heat|latent-heat]]**.

Most of the heat goes into the boiling: warming 1 kg of water from 25 °C to 100 °C takes about 314 kJ, boiling it about 2257 kJ. That is why refrigerants work by boiling: a little mass carries a lot of heat.

:::skeleton Worked example: water to steam
**Given:** 1.5 kg of water at 20 °C, heated at 1 atm to dry saturated steam; $c = 4.19$ kJ/kg K, $h_{fg} = 2257$ kJ/kg at 100 °C.<br>
**To find:** the total heat added.<br>
**Formula:** $Q = mc(t_\text{sat} - t_1) + m\,h_{fg}$ (1 mark)<br>
**Solution:** sensible $= 1.5 \times 4.19 \times 80 = 502.8$ kJ; latent $= 1.5 \times 2257 = 3385.5$ kJ (1 mark)<br>
**Answer:** $\boxed{Q \approx 3888\ \text{kJ}}$, of which 87 % is latent. (1 mark)
:::

Water has two oddities that normal refrigerants do not: it expands when it freezes, and liquid water is densest at about 4 °C. Refrigerants simply expand as they warm, in every phase.

```ng-numerical
id: ch02-sensible-latent
title: Sensible plus latent heat
question: A steam humidifier takes in {{m}} kg/h of water at {{t1}} °C and boils it at 1 atm into dry saturated steam. Take $c = 4.19$ kJ/kg K and $h_{fg} = 2257$ kJ/kg. Find the heat needed per hour.
var: m | 2 | 20 | 2
var: t1 | 10 | 40 | 5
answer: m*4.19*(100-t1) + m*2257
unit: kJ/h
dp: 0
step: Sensible: $m c (100 - t_1) = {{m}} \times 4.19 \times {{100-t1}} = {{m*4.19*(100-t1):0}}$ kJ/h
step: Latent: $m\,h_{fg} = {{m}} \times 2257 = {{m*2257:0}}$ kJ/h
step: Total $=$ **{{m*4.19*(100-t1) + m*2257:0}} kJ/h**
```

**In one breath:** heated at constant pressure, a liquid warms (sensible heat), boils at the saturation temperature (latent heat), then the vapour warms again. The five states are subcooled liquid, saturated liquid, wet mixture, saturated vapour and superheated vapour.

## Saturation: pressure fixes the boiling point

Raise the pressure and the liquid boils hotter; lower it and it boils colder. Every pure substance has a fixed **saturation curve** linking the two. Water boils at 100 °C at 101.3 kPa but at about 46 °C in a vacuum of 10 kPa. R-134a boils at −10 °C at 200.6 kPa and at 40 °C at 1017 kPa.

This one fact is the whole trick of mechanical refrigeration. To make the refrigerant boil at −10 °C inside the evaporator, keep the evaporator at about 200 kPa. To make it condense at 40 °C so outdoor air at 35 °C can carry the heat away, raise it to about 1017 kPa. The compressor's job is to lift the refrigerant from the first pressure to the second.

The curve rises steeply. Over a modest range it is close to a straight line when $\ln p$ is plotted against $1/T$, so engineers fit it with a simple two-constant form (an Antoine-type equation):

:::formula Saturation pressure curve (two-constant fit)
$\ln p_\text{sat} = A - \dfrac{B}{T_\text{sat}}$

$T$ in kelvin; A and B are fitted for each fluid.
:::

For R-134a, fitting the −20 °C and 40 °C table points (p in kPa) gives $A \approx 15.51$ and $B \approx 2690$ K. At 10 °C it predicts $\ln p = 15.51 - 2690/283.15 = 6.01$, so $p \approx 409$ kPa; the table says 414.6 kPa, about 1.3 % higher. Good for checks, but use the table for design.

```ng-graph
id: ch02-psat-curve
title: How steeply saturation pressure climbs
x: t (°C) | -40 | 60
y: p (kPa) | 0 | 3500
curve: saturation pressure | exp(A - B/(x + 273.15))
slider: A | constant $A$ | 14 | 17 | 0.01 | 15.51
slider: B | constant $B$ (K) | 2000 | 3000 | 10 | 2690
preset: R-134a | A=15.51, B=2690
preset: R-32 | A=15.45, B=2391
preset: Ammonia R-717 | A=16.22, B=2777
note: Same temperature, very different pressures: an R-32 system runs at nearly three times the pressure of an R-134a one, which is why its pipes and gauges are rated higher.
```

:::tip On site
A technician never needs a full table to know the evaporating temperature. The manifold gauge (or a pressure–temperature card or app) shows the saturation temperature for the refrigerant beside each pressure reading. Choose the right refrigerant on the gauge before you read it.
:::

```ng-numerical
id: ch02-antoine-predict
title: Saturation pressure from the fitted curve
question: For R-134a, $\ln p = 15.51 - 2690/T$ with p in kPa and T in K. Estimate the saturation pressure at {{t}} °C.
var: t | -25 | 45 | 5
answer: exp(15.51 - 2690/(t + 273.15))
unit: kPa
dp: 0
tol: 2
step: $T = {{t}} + 273.15 = {{t+273.15:2}}$ K
step: $\ln p = 15.51 - 2690/{{t+273.15:2}} = {{15.51 - 2690/(t+273.15):3}}$
step: $p =$ **{{exp(15.51 - 2690/(t + 273.15)):0}} kPa**
```

**In one breath:** for a pure substance the boiling temperature is fixed by the pressure. Refrigeration works by holding the evaporator at a low pressure (cold boiling) and the condenser at a high one (warm condensing).

## The T–v diagram: the dome, the critical point and the triple point

Plot the heating experiment on temperature against specific volume and repeat it at several pressures. Each run gives one **isobar** (constant-pressure line): a steep liquid part, a flat boiling part, and a rising vapour part. Join all the points where boiling starts and you get the **saturated liquid line**; join the points where it ends and you get the **saturated vapour line**. Together they form the **saturation dome**.

```ng-figure
id: ch02-tv-dome
title: T–v diagram with two isobars
svg:
<svg viewBox="0 0 340 230" role="img" aria-label="Temperature against specific volume: saturation dome with critical point and two constant-pressure lines" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,12 V205 H330"/><path d="M36,20 L40,12 L44,20"/><path d="M322,201 L330,205 L322,209"/>
<path d="M60,195 C70,120 100,55 130,40 C175,55 250,120 300,195" class="u" stroke-width="2.5"/>
<path d="M58,190 L68.6,150 H266.1 C285,135 305,120 330,110"/>
<path d="M75,125 L87.5,95 H213.1 C240,80 280,60 330,45" stroke="#E0B400" stroke-width="2"/>
<path d="M70,100 C100,50 120,40 130,40 C140,40 190,35 330,12" stroke-dasharray="4 3"/>
<circle cx="130" cy="40" r="3.5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="22" y="20">T</text><text x="318" y="222">v</text>
<text x="145" y="22">critical point</text>
<text x="120" y="178">liquid + vapour</text>
<text x="250" y="108">superheated</text><text x="250" y="121">vapour</text>
<text x="316" y="134" font-size="10">p₁</text><text x="312" y="66" font-size="10">p₂</text>
</g>
</svg>
caption: The saturation dome on T–v. Each isobar is flat while the fluid boils; the flat part shrinks as pressure rises and vanishes at the critical point.
part: 130, 40 | Critical point | Saturated liquid and vapour become identical; no boiling above this pressure.
part: 64, 170 | Saturated liquid line | Boiling starts here (quality 0).
part: 282, 170 | Saturated vapour line | Boiling ends here (quality 1).
part: 170, 135 | Wet region | Liquid and vapour together, at one temperature for each pressure.
part: 230, 150 | Boiling at constant pressure | The flat part of an isobar; its length is $v_g - v_f$.
part: 318, 178 | Superheated vapour | Right of the dome: hotter than the saturation temperature.
```

Two points on the diagram matter most. As the pressure rises, the flat boiling part gets shorter, because liquid and vapour become more alike. At the **[[critical point|critical-point]]** it shrinks to nothing: above the critical pressure there is no boiling, just a smooth change from a dense fluid to a light one, and no latent heat. For water the critical point is about 374 °C and 22.06 MPa; for R-134a about 101 °C and 4.06 MPa; for CO₂ (R-744) only about 31 °C and 7.38 MPa. A condenser cannot condense anything above the critical temperature, which is why a CO₂ system on a hot day rejects heat in a "gas cooler" instead of a condenser.

At the other end, the **[[triple point|triple-point]]** is the one state where solid, liquid and vapour sit together in equilibrium: for water 0.01 °C and 0.612 kPa. Below the triple-point pressure a solid does not melt; it turns straight into vapour (sublimation), as dry ice does at room pressure. The pressure–temperature phase diagram shows all three boundaries at once.

```ng-figure
id: ch02-pt-phase
title: Phase diagram on p–T
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="Pressure against temperature: sublimation, fusion and vaporisation curves meeting at the triple point, vaporisation curve ending at the critical point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,10 V195 H310"/><path d="M36,18 L40,10 L44,18"/><path d="M302,191 L310,195 L302,199"/>
<path d="M50,190 C80,175 100,160 120,140" class="u" stroke-width="2"/>
<path d="M120,140 C170,120 220,80 260,40" stroke="#E0B400" stroke-width="2.5"/>
<path d="M120,140 L140,15" class="u" stroke-width="2"/>
<circle cx="120" cy="140" r="3.5" fill="currentColor"/><circle cx="260" cy="40" r="3.5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="22" y="18">p</text><text x="298" y="208">T</text>
<text x="58" y="80">solid</text><text x="166" y="58">liquid</text><text x="204" y="165">vapour</text>
<text x="128" y="175" font-size="10">triple point</text>
<text x="270" y="70" font-size="10">critical</text><text x="270" y="83" font-size="10">point</text>
</g>
</svg>
caption: Three phase boundaries meet at the triple point; the liquid–vapour boundary (the saturation curve) ends at the critical point. Drawn for a normal substance; water's melting line leans slightly the other way.
part: 120, 140 | Triple point | Solid, liquid and vapour in equilibrium together.
part: 260, 40 | Critical point | End of the saturation curve; no distinct boiling beyond it.
part: 194, 98 | Vaporisation curve | The saturation curve: boiling and condensing happen on this line.
part: 89, 167 | Sublimation curve | Solid turns straight to vapour below the triple-point pressure.
part: 130, 78 | Fusion curve | Melting and freezing.
```

```ng-draw
id: ch02-draw-tv-dome
title: Draw the T–v dome with two isobars
svg: ref: notes#ch02-tv-dome
time: 4
```

```ng-compare
id: ch02-triple-vs-critical
title: Triple point vs critical point
cols: Triple point | Critical point
row: What happens there | Solid, liquid and vapour coexist | Liquid and vapour become identical
row: Latent heat $h_{fg}$ | Largest | Zero
row: Water | 0.01 °C, 0.612 kPa | about 374 °C, 22.06 MPa
row: Why HVAC cares | Dry ice: CO₂ sublimes below 518 kPa | Condensing must stay below it
```

```ng-fill
id: ch02-critical-data
title: Critical points worth knowing (approximate)
cols: Fluid | Critical T | Critical p
row: Water | [[374 °C]] | 22.06 MPa
row: R-134a | 101 °C | [[4.06 MPa]]
row: CO₂ (R-744) | [[31 °C]] | 7.38 MPa
row: Ammonia (R-717) | 132 °C | 11.3 MPa
```

**In one breath:** the saturated liquid and vapour lines form a dome whose flat isobars shrink to nothing at the critical point. The triple point is where solid, liquid and vapour coexist; below its pressure solids sublime.

## Wet vapour: quality and mixture properties

Inside the dome we need a second property, and the natural one is the **[[quality|vapour-quality]]** (dryness fraction): the share of the mass that is vapour.

:::formula Quality (dryness fraction)
$x = \dfrac{m_\text{vapour}}{m_\text{liquid} + m_\text{vapour}}$

$x = 0$ saturated liquid; $x = 1$ saturated vapour.
:::

Tables list only the two ends of the flat line: subscript f for saturated liquid, g for saturated vapour, and fg for the difference ($h_{fg} = h_g - h_f$ is the latent heat). Any specific property of the mixture lies between the two ends in proportion to x, a straight-line blend often called the lever rule.

:::formula Properties of a wet mixture
$v = v_f + x\,v_{fg}$

$h = h_f + x\,h_{fg}$

$s = s_f + x\,s_{fg}$
:::

```ng-mnemonic
id: ch02-floor-gap
title: Property of a wet mixture
trick: "**Floor plus x of the gap**"
meaning: Start at the **f**loor ($h_f$) and climb a fraction **x** of the gap ($h_{fg}$) to the vapour end.
meaning: The same line works for v, u, h and s: $y = y_f + x\,y_{fg}$.
prompt: How do you get the enthalpy of a wet mixture from table values?
```

Easy use first. R-134a at −10 °C has $h_f = 186.7$ and $h_{fg} = 206.0$ kJ/kg. With quality 0.25, $h = 186.7 + 0.25 \times 206.0 = 238.2$ kJ/kg.

The more useful direction is backwards. Liquid that leaves a condenser saturated at 40 °C has $h = 256.4$ kJ/kg. It passes through the expansion valve, where $h$ stays constant (Ch 1), and enters an evaporator at −10 °C. Its quality there is $x = (256.4 - 186.7)/206.0 = 0.34$: a third of the refrigerant has already flashed to vapour before it does any cooling. That "flash gas" is why every real cycle falls short of the ideal one.

```ng-derive
id: ch02-derive-mixture
title: Derive the wet-mixture relation
prompt: A mass $m$ of wet vapour of quality $x$ occupies volume $V$. Show that $v = v_f + x\,v_{fg}$, and hence that $x = (v - v_f)/v_{fg}$.
time: 5
check: Split the volume: $V = m_f v_f + m_g v_g$ | 1
check: Divide by $m$ and use $m_g/m = x$, $m_f/m = 1 - x$ | 1
check: $v = (1 - x)v_f + x\,v_g = v_f + x(v_g - v_f)$ | 2
check: Rearrange: $x = (v - v_f)/v_{fg}$, valid only for $0 \le x \le 1$ | 1
```

:::skeleton Worked example: flash gas after the valve
**Given:** R-134a saturated liquid at 40 °C ($h_3 = 256.4$ kJ/kg) throttled to −10 °C ($h_f = 186.7$, $h_{fg} = 206.0$, $v_f = 0.000754$, $v_g = 0.0996$ m³/kg).<br>
**To find:** quality and specific volume after the valve.<br>
**Formula:** $h_4 = h_3$; $x = (h - h_f)/h_{fg}$; $v = v_f + x\,v_{fg}$ (1 mark)<br>
**Solution:** $x_4 = (256.4 - 186.7)/206.0 = 0.338$ (1 mark)<br>
$v_4 = 0.000754 + 0.338(0.0996 - 0.000754) = 0.0342$ m³/kg (1 mark)<br>
**Answer:** $\boxed{x_4 \approx 0.34,\ v_4 \approx 0.034\ \text{m}^3/\text{kg}}$
:::

:::tip Quality outside the dome
If your calculation gives $x > 1$ or $x < 0$, the fluid is not wet: it is superheated vapour or subcooled liquid. Go to the superheated table or use the liquid approximation instead.
:::

```ng-numerical
id: ch02-quality-from-h
title: Quality entering the evaporator
question: Liquid R-134a with $h = {{h}}$ kJ/kg is throttled into an evaporator at −10 °C ($h_f = 186.7$, $h_{fg} = 206.0$ kJ/kg). Find the quality at the evaporator inlet.
var: h | 215 | 270 | 5
answer: (h - 186.7)/206.0
dp: 3
step: Valve: $h_4 = h_3 = {{h}}$ kJ/kg
step: $x_4 = \dfrac{h_4 - h_f}{h_{fg}} = \dfrac{ {{h}} - 186.7}{206.0}$
step: $x_4 =$ **{{(h-186.7)/206.0:3}}**
```

```ng-numerical
id: ch02-h-from-x
title: Enthalpy of a wet mixture
question: R-134a at 0 °C ($h_f = 200.0$, $h_{fg} = 198.6$ kJ/kg) has quality {{x}}. Find its enthalpy.
var: x | 0.1 | 0.9 | 0.05
answer: 200.0 + x*198.6
unit: kJ/kg
dp: 1
step: $h = h_f + x\,h_{fg} = 200.0 + {{x}} \times 198.6$
step: $h =$ **{{200.0 + x*198.6:1}} kJ/kg**
```

**In one breath:** quality x is the vapour share of a wet mixture. Any property is floor plus x of the gap, $y = y_f + x\,y_{fg}$; after a valve, $x = (h - h_f)/h_{fg}$ tells you how much flash gas formed.

## Reading property tables

Refrigerant data come in three kinds of table, and part of every exam answer is choosing the right one.

1. **Saturation table** (by temperature or by pressure): $p_\text{sat}$, $v_f$, $v_g$, $h_f$, $h_g$ (or $h_{fg}$), $s_f$, $s_g$. Use it for anything on the dome or inside it.
2. **Superheated vapour table:** for each pressure, v, h and s at a list of temperatures above saturation.
3. **Subcooled liquid:** rarely tabulated, because a liquid barely notices pressure. Take the saturated-liquid values *at the same temperature*: $h \approx h_f(T)$.

Here are rounded R-134a values (standard data, approximate) that the examples and questions in this chapter use.

| t °C | p kPa | $v_g$ m³/kg |
|---|---|---|
| −20 | 132.7 | 0.1474 |
| −10 | 200.6 | 0.0996 |
| 0 | 292.8 | 0.0693 |
| 10 | 414.6 | 0.0494 |
| 20 | 571.7 | 0.0360 |
| 30 | 770.2 | 0.0266 |
| 40 | 1016.6 | 0.0200 |

| t °C | $h_f$ | $h_g$ |
|---|---|---|
| −20 | 173.6 | 386.6 |
| −10 | 186.7 | 392.7 |
| 0 | 200.0 | 398.6 |
| 10 | 213.6 | 404.3 |
| 20 | 227.5 | 409.8 |
| 30 | 241.7 | 414.8 |
| 40 | 256.4 | 419.4 |

| t °C | $s_f$ | $s_g$ |
|---|---|---|
| −20 | 0.9002 | 1.7413 |
| −10 | 0.9506 | 1.7334 |
| 0 | 1.0000 | 1.7271 |
| 10 | 1.0485 | 1.7221 |
| 40 | 1.1905 | 1.7111 |

Enthalpy in kJ/kg, entropy in kJ/kg K. Superheated R-134a at 1.0 MPa ($t_\text{sat} = 39.4$ °C): at 50 °C $h = 430.9$, $s = 1.7482$; at 60 °C $h = 441.5$, $s = 1.7806$.

**[[Entropy|entropy]]** (s) appears in every table. Its full meaning comes with the second law (Ch 3); for now, know that a reversible adiabatic process keeps s constant, so an ideal compressor follows a line of constant entropy, an **[[isentropic|isentropic]]** line.

When the value you need falls between two rows, use **[[linear interpolation|interpolation]]**: assume a straight line between the neighbours.

:::formula Linear interpolation
$y = y_1 + \dfrac{x - x_1}{x_2 - x_1}\,(y_2 - y_1)$

x is the known property (T, p or s); y the one you want.
:::

:::skeleton Worked example: interpolating in the superheated table
**Given:** R-134a at 1.0 MPa and 57 °C; at 50 °C $h = 430.88$, at 60 °C $h = 441.53$ kJ/kg.<br>
**To find:** h.<br>
**Formula:** $h = h_1 + \dfrac{t - t_1}{t_2 - t_1}(h_2 - h_1)$ (1 mark)<br>
**Solution:** $h = 430.88 + \dfrac{7}{10}(441.53 - 430.88) = 430.88 + 7.46$ (1 mark)<br>
**Answer:** $\boxed{h \approx 438.3\ \text{kJ/kg}}$ (1 mark)
:::

Enthalpy varies almost linearly, so $h_g$ at −5 °C from the −10 and 0 rows comes out spot on (395.65 kJ/kg). Pressure curves upward, so the same trick gives 246.7 kPa against the true 243.3 kPa. Interpolate between close rows, and be wary of pressure.

:::tip Reference states differ
Enthalpy and entropy have no absolute zero; each table picks a reference. The common refrigerant reference sets $h = 200$ kJ/kg and $s = 1.00$ kJ/kg K for saturated liquid at 0 °C; others use 0 at −40 °C. Differences are the same in any table, but never mix values from two different tables in one calculation.
:::

```ng-numerical
id: ch02-interpolate-h
title: Interpolate in the superheated table
question: R-134a vapour at 1.0 MPa is at {{t}} °C. At 50 °C $h = 430.88$ kJ/kg and at 60 °C $h = 441.53$ kJ/kg. Find h by linear interpolation.
var: t | 51 | 59 | 1
answer: 430.88 + (t - 50)/10*(441.53 - 430.88)
unit: kJ/kg
dp: 2
step: $h = 430.88 + \dfrac{ {{t}} - 50}{10}(441.53 - 430.88)$
step: $h = 430.88 + {{(t-50)/10*10.65:2}} =$ **{{430.88 + (t - 50)/10*(441.53 - 430.88):2}} kJ/kg**
```

**In one breath:** saturation tables for the dome, superheated tables for vapour, and $h \approx h_f(T)$ for subcooled liquid. Interpolate in straight lines between close rows, and never mix tables with different reference states.

## Superheat and subcooling

**[[Superheat|superheat]]** is how far a vapour is above its saturation temperature at its own pressure. **[[Subcooling|subcooling]]** is how far a liquid is below its saturation temperature.

:::formula Superheat and subcooling
$\text{SH} = t_\text{vapour} - t_\text{sat}(p)$

$\text{SC} = t_\text{sat}(p) - t_\text{liquid}$

Both in K (same number as °C difference).
:::

```ng-mnemonic
id: ch02-super-above-sub-below
title: Superheat or subcooling?
trick: "**SUPER is above, SUB is below**"
meaning: **Superheat**: the vapour is above its boiling point (suction line, after the evaporator).
meaning: **Subcooling**: the liquid is below its boiling point (liquid line, after the condenser).
prompt: Which one is measured on the liquid line, superheat or subcooling?
```

Why care? Some superheat at the compressor inlet proves that no liquid droplets are arriving (liquid can wreck a compressor), and the expansion valve is set to hold it, often around 5–8 K. Some subcooling at the valve inlet proves that pure liquid, with no vapour bubbles, is reaching the valve. Too little or too much of either is the first clue to a wrong charge or a faulty valve.

To find the enthalpy of a slightly superheated vapour without the superheated table, add the vapour's specific heat times the superheat: $h \approx h_g + c_{p,v}\,\text{SH}$. For R-134a vapour near −10 °C, $c_{p,v} \approx 0.85$ kJ/kg K, so 10 K of superheat gives $h \approx 392.7 + 8.5 = 401.2$ kJ/kg, which matches the true value.

:::skeleton Worked example: reading a running system
**Given:** an R-134a system; suction gauge 99 kPa, suction-line thermometer 2 °C; liquid-line gauge 915 kPa, liquid-line thermometer 34 °C; atmosphere 101.3 kPa.<br>
**To find:** superheat, subcooling and the liquid enthalpy.<br>
**Solution:** suction $p = 99 + 101.3 = 200.3$ kPa, so $t_\text{sat} \approx -10$ °C; $\text{SH} = 2 - (-10) = 12$ K (1 mark)<br>
liquid $p = 915 + 101.3 = 1016.3$ kPa, so $t_\text{sat} \approx 40$ °C; $\text{SC} = 40 - 34 = 6$ K (1 mark)<br>
$h \approx h_f(34\ ^\circ\text{C}) = 241.7 + 0.4(256.4 - 241.7) = 247.6$ kJ/kg (1 mark)<br>
**Answer:** $\boxed{\text{SH} = 12\ \text{K}}$, $\boxed{\text{SC} = 6\ \text{K}}$, $\boxed{h \approx 247.6\ \text{kJ/kg}}$
:::

:::tip Subcooled liquid: use the temperature
For subcooled liquid, look up $h_f$ at the liquid's own temperature (34 °C), not at the condensing pressure's saturation temperature (40 °C).
:::

:::tip On site
Charge a TXV system by subcooling and a fixed-orifice (capillary) system by superheat, following the maker's chart. Measure the pipe temperature with an insulated clamp probe right beside the pressure port.
:::

```ng-numerical
id: ch02-superheat-reading
title: Superheat from a gauge reading
question: The suction gauge on an R-134a system reads a saturation temperature of −{{a}} °C. A clamp thermometer on the suction line beside it reads {{b}} °C. Find the superheat.
var: a | 2 | 12 | 2
var: b | 0 | 10 | 1
answer: b + a
unit: K
dp: 0
step: $\text{SH} = t_\text{line} - t_\text{sat} = {{b}} - (-{{a}})$
step: $\text{SH} =$ **{{b+a}} K**
```

**In one breath:** superheat is how far the suction vapour sits above its saturation temperature; subcooling is how far the liquid sits below. Gauge pressure plus atmosphere gives the saturation temperature; a clamp thermometer gives the rest.

## Property charts: T–s, p–h and friends

Four charts carry the dome: p–v, T–s, h–s and p–h. On each, the constant-pressure line tells the same story on different axes.

On the **T–s diagram** the boiling line is flat (constant T as well as p), and the area under any reversible process line is the heat transferred. So the area under the flat boiling line is the latent heat, $h_{fg} = T\,s_{fg}$.

```ng-figure
id: ch02-ts-dome
title: T–s diagram with one constant-pressure line
svg:
<svg viewBox="0 0 320 228" role="img" aria-label="Temperature against entropy: dome with a constant-pressure line and the area under the boiling part shaded" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,12 V205 H310"/><path d="M36,20 L40,12 L44,20"/><path d="M302,201 L310,205 L302,209"/>
<rect x="96" y="120" width="138" height="85" fill="#E0B400" opacity="0.2" stroke="none"/>
<path d="M70,195 C85,130 120,60 165,40 C210,60 245,130 260,195" class="u" stroke-width="2.5"/>
<path d="M72,190 L96,120 H234 C255,95 275,70 300,45" stroke="#E0B400" stroke-width="2"/>
<circle cx="165" cy="40" r="3.5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="22" y="20">T</text><text x="298" y="220">s</text>
<text x="180" y="22">critical point</text>
<text x="110" y="112" font-size="10">p = const</text>
<text x="128" y="190" font-size="10">area = h_fg</text>
</g>
</svg>
caption: On T–s the boiling line is flat and the shaded area under it equals the latent heat; in the vapour region the constant-pressure line climbs steeply.
part: 165, 40 | Critical point | Top of the dome.
part: 200, 120 | Boiling at constant p and T | Area underneath = $T s_{fg} = h_{fg}$.
part: 266, 83 | Superheating | Constant-pressure line rising in the vapour region.
part: 253, 170 | Saturated vapour line | Quality 1.
```

The chart refrigeration engineers use most, though, is the **pressure–enthalpy (p–h) chart**, with pressure on a logarithmic vertical axis. It suits a refrigeration cycle perfectly: evaporating and condensing happen at constant pressure (horizontal lines), throttling happens at constant enthalpy (a vertical line), and the ideal compression follows a line of constant entropy. Better still, every heat and work quantity in the cycle is a *horizontal distance*, $\Delta h$, which the first law turns straight into kW.

```ng-figure
id: ch02-ph-chart
title: The p–h chart skeleton
svg:
<svg viewBox="0 0 340 240" role="img" aria-label="Pressure (log scale) against enthalpy: saturation dome, subcooled, wet and superheated regions, an isotherm, a constant-quality line and an isentrope" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,12 V215 H330"/><path d="M36,20 L40,12 L44,20"/><path d="M322,211 L330,215 L322,219"/>
<path d="M95,215 C105,150 135,75 180,45 C225,65 250,140 262,215" class="u" stroke-width="2.5"/>
<path d="M128,22 L122.9,120 H237.8 C262,150 280,185 300,215" stroke="#E0B400" stroke-width="2"/>
<path d="M178.5,215 L178.6,190 L179.4,150 L180.4,120 L181.6,80 L180,45" stroke-dasharray="2 3"/>
<path d="M259.4,200 L310,25" stroke-dasharray="6 3"/>
<circle cx="180" cy="45" r="3.5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="10" y="20">p</text><text x="320" y="232">h</text>
<text x="150" y="22">critical point</text>
<text x="48" y="70">subcooled</text><text x="48" y="84">liquid</text>
<text x="188" y="185">wet</text><text x="188" y="199">mixture</text>
<text x="232" y="30" font-size="10">superheated</text><text x="232" y="44" font-size="10">vapour</text>
<text x="130" y="113" font-size="10">T = const</text>
<text x="184" y="155" font-size="10">x = 0.5</text>
<text x="238" y="62" font-size="10">s = const</text>
</g>
</svg>
caption: Left of the dome: subcooled liquid. Inside: wet mixture. Right: superheated vapour. An isotherm (yellow) is nearly vertical in the liquid, flat inside the dome and falls steeply in the vapour; isentropes (dashed) climb steeply to the right.
part: 180, 45 | Critical point | Where the two saturation lines meet.
part: 105, 170 | Saturated liquid line | Quality 0; the condenser outlet sits on or left of it.
part: 253, 170 | Saturated vapour line | Quality 1; the evaporator outlet sits on or right of it.
part: 70, 150 | Subcooled liquid region | Isotherms nearly vertical: h depends almost only on T.
part: 150, 160 | Wet region | Isotherms and isobars are the same horizontal lines.
part: 316, 125 | Superheated region | Read h from the isotherm and isobar that cross here.
part: 210, 120 | Isotherm across the dome | Flat inside the dome, because T is fixed by p while boiling.
part: 291, 90 | Isentrope | Path of ideal compression; constant entropy.
```

```ng-mnemonic
id: ch02-ph-lines
title: How the lines run on a p–h chart
trick: "**Pressure lies flat, enthalpy stands up, entropy climbs steep**"
meaning: Constant **p**: horizontal lines. Constant **h**: vertical lines (the valve).
meaning: Constant **s**: steep lines up to the right (the compressor). Isotherms: flat only inside the dome.
prompt: On a p–h chart, which way do lines of constant enthalpy run?
```

Here is the cycle you will meet in Ch 8, sketched now so the chart makes sense: point 1 on the saturated vapour line at evaporating pressure; compress along an isentrope to 2 at condensing pressure; cool and condense horizontally to 3 on the saturated liquid line; drop vertically through the valve to 4 inside the dome; boil horizontally back to 1. The horizontal length $h_1 - h_4$ is the cooling per kilogram and $h_2 - h_1$ the compressor work per kilogram.

To find point 2 without a chart, interpolate on entropy in the superheated table. Saturated vapour at −10 °C has $s_1 = 1.7334$; at 1.0 MPa that entropy lies between the 40 °C row ($s = 1.7135$, $h = 419.9$) and the 50 °C row ($s = 1.7482$, $h = 430.9$), so $t_2 \approx 45.7$ °C and $h_2 \approx 426.2$ kJ/kg.

```ng-draw
id: ch02-draw-ph-chart
title: Draw the p–h chart skeleton from memory
svg: ref: notes#ch02-ph-chart
time: 5
```

```ng-compare
id: ch02-ts-vs-ph
title: T–s chart vs p–h chart
cols: T–s | p–h
row: Boiling, condensing | Flat inside the dome | Horizontal lines
row: Throttling | Hard-to-draw curve | Vertical line
row: Ideal compression | Vertical line | Steep line to the right
row: Read directly | Heat as an area | Heat and work as $\Delta h$
row: Best for | Comparing with Carnot | Real cycle numbers
```

```ng-fill
id: ch02-ph-line-shapes
title: Line shapes on the p–h chart
cols: Line | Inside the dome | In the superheated region
row: Constant pressure | [[horizontal]] | horizontal
row: Constant temperature | [[horizontal]] | [[falls steeply to the right]]
row: Constant enthalpy | vertical | [[vertical]]
row: Constant entropy | (not used) | [[climbs steeply to the right]]
```

**In one breath:** on T–s the area under a reversible line is heat; on p–h, heat and work are horizontal lengths. On p–h, pressure is flat, enthalpy vertical and entropy climbs steeply, so the whole refrigeration cycle is a simple four-sided figure.

## Real gases, the Clapeyron equation and blends

Near the dome a vapour is far from ideal, which is why we need tables and not just $pv = RT$. The **[[compressibility factor|compressibility-factor]]** measures the gap:

:::formula Compressibility factor
$z = \dfrac{pv}{RT}$

$z = 1$ ideal gas; $z < 1$ near saturation.
:::

For R-134a, $R = 8.314/102.03 = 0.0815$ kJ/kg K. Saturated vapour at 40 °C has $z = 1016.6 \times 0.01997/(0.0815 \times 313.15) \approx 0.80$, so the ideal-gas law would overstate its volume by about a quarter. At −10 °C, $z \approx 0.93$. That is why property tables are built from real equations of state (Redlich–Kwong, Peng–Robinson and longer empirical fits), which software solves for us.

The tables are also tied together by one elegant relation. The **[[Clapeyron equation|clapeyron-equation]]** links the slope of the saturation curve to the latent heat:

:::formula Clapeyron equation
$\left(\dfrac{dp}{dT}\right)_\text{sat} = \dfrac{h_{fg}}{T\,v_{fg}}$

So $h_{fg} = T\,v_{fg}\,(dp/dT)_\text{sat}$; use T in K.
:::

Check it with the table. For R-134a around 0 °C, the slope from the −5 °C (243.3 kPa) and 5 °C (349.7 kPa) rows is $106.4/10 = 10.64$ kPa/K, and $v_{fg} = 0.0693 - 0.00077 = 0.0685$ m³/kg. Then $h_{fg} = 273.15 \times 0.0685 \times 10.64 = 199$ kJ/kg, against 198.6 in the table.

```ng-numerical
id: ch02-clapeyron
title: Latent heat from the slope of the saturation curve
question: For a refrigerant at {{t}} °C, the saturation pressure rises by {{s}} kPa per K and $v_{fg} = 0.0685$ m³/kg. Estimate $h_{fg}$.
var: t | -10 | 10 | 5
var: s | 8 | 14 | 0.5
answer: (t + 273.15)*0.0685*s
unit: kJ/kg
dp: 1
step: $T = {{t+273.15:2}}$ K
step: $h_{fg} = T\,v_{fg}\,(dp/dT) = {{t+273.15:2}} \times 0.0685 \times {{s}}$
step: $h_{fg} =$ **{{(t + 273.15)*0.0685*s:1}} kJ/kg**
```

Finally, many modern refrigerants are not single substances but **blends** of two or three. In an **[[azeotropic|azeotrope]]** blend the liquid and vapour keep the same composition, so it boils at one temperature like a pure fluid (R-507A; R-410A is near-azeotropic, with a glide of about 0.1 K). In a **[[zeotropic blend|zeotropic-blend]]** the more volatile component boils off first, so at constant pressure the boiling temperature rises from the **[[bubble point|bubble-point]]** (first bubble) to the **[[dew point|dew-point]]** (last drop). The difference is the **[[temperature glide|temperature-glide]]**: about 6 K for R-407C at evaporator pressures.

```ng-mnemonic
id: ch02-dew-bubble
title: Dew or bubble for a blend?
trick: "**Dry Dew, Bottom Bubble**"
meaning: Superheat (dry, vapour side): measure from the **dew** point.
meaning: Subcooling (liquid side): measure from the **bubble** point.
prompt: For a zeotropic blend, which saturation temperature do you use for superheat?
```

```ng-compare
id: ch02-azeotropic-vs-zeotropic
title: Azeotropic vs zeotropic blend
cols: Azeotrope | Zeotrope
row: Boiling at fixed p | One temperature | Bubble to dew
row: Glide | About 0 (R-410A 0.1 K) | R-407C about 6 K
row: After a leak | Mix unchanged | Mix shifts; charge liquid
row: SH and SC from | One saturation temperature | Dew (SH), bubble (SC)
```

:::tip Charge blends as liquid
Charging a zeotropic blend from the vapour space of the cylinder sends in too much of the volatile component. Take liquid from the cylinder and meter it slowly into the suction side.
:::

```ng-explain
id: ch02-why-glide
prompt: In three lines, explain why a zeotropic blend boils over a range of temperature at constant pressure, and what that changes when you measure superheat.
lines: 3
```

**In one breath:** real vapours near the dome are not ideal ($z < 1$), so we use tables built from real equations of state, tied together by the Clapeyron equation. Zeotropic blends glide from bubble to dew point: superheat from the dew point, subcooling from the bubble point.
