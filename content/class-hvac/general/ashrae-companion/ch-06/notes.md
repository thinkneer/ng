# Ch 6 · Mass Transfer

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-06">open Fundamentals Ch 6 on this phone</a> to read it beside these notes.</aside>

Air conditioning moves water as well as heat. A cooling coil pulls water out of the air, a cooling tower throws water into it, a pool loses it, and a drain trap slowly dries. Each of these is **mass transfer**: water vapour moving from where its concentration is high to where it is low. This chapter builds the few laws behind all of them, shows why heat and mass travel together at a wet surface, and turns that into the enthalpy rule that sizes towers, pads and coils. Every number below we computed ourselves.

:::tip Three big ideas
1. **Vapour moves down its own concentration gradient, and slowly.** Diffusion through still air is so slow that a still drain trap would take more than a year to dry; anything faster means the air is moving.
2. **Heat and mass ride the same boundary layer.** For water vapour in air the Lewis number is close to 1, so a heat coefficient gives the mass coefficient almost for free.
3. **At a wet surface, enthalpy is the driving force.** Sensible and latent heat add into one potential, the enthalpy difference, which sizes cooling towers, evaporative pads and wet coils alike.
:::

:::tip You need from earlier
- Humidity ratio, wet bulb, moist-air enthalpy ([Companion Ch 1](#/hvac/ashrae-companion/ch-01))
- Film coefficients, Prandtl number, effectiveness and NTU ([Companion Ch 4](#/hvac/ashrae-companion/ch-04))
- Reynolds number and boundary layers ([Companion Ch 3](#/hvac/ashrae-companion/ch-03))
- The IIT Kharagpur lesson on [heat and mass transfer](#/hvac/rac-iitkgp/ch-07) and on [evaporative air conditioning](#/hvac/rac-iitkgp/ch-31)
:::

## Diffusion: how vapour moves through still air

Put a wet surface under still air and the air just above it saturates. Further up the air is drier. Molecules wander at random in both directions, but more go up than come down, simply because there are more of them below. The net flow is **[[Fick's law|ficks-law]]**: the molar flux is proportional to the gradient of concentration, and the constant is the **[[mass diffusivity|mass-diffusivity]]** $D$.

:::formula Fick's law (dilute)
$N = -cD\dfrac{dx_v}{dz}$

$N$ mol/m²s, $c = p/(R_uT)$ the molar density of the air, $x_v$ the vapour mole fraction.

Slip: using relative humidity as the concentration; use mole fraction, partial pressure or vapour density.
:::

For water vapour in air a widely used fit (Bolz and Tuve) is $D = 1.87\times10^{-10}\,T^{2.072}/p$ with $T$ in kelvin and $p$ in atm. At 25 °C it gives $2.5\times10^{-5}$ m²/s, almost the same as the thermal diffusivity of air ($2.2\times10^{-5}$ m²/s). Keep that near-equality in mind; it is the whole of the next section.

One correction matters when the surface is warm. The air cannot pass through the water, so as vapour leaves, the air must stand still overall while the vapour moves: a small bulk flow carries the vapour along. Stefan's solution for a column of length $L$ is:

:::formula Stefan's law for evaporation through a still column
$N = \dfrac{cD}{L}\ln\dfrac{1 - x_L}{1 - x_0}$

$x_0$ at the water surface (saturated), $x_L$ at the top. At room temperature it is within about 2 % of Fick's form; at 40 °C about 5 %.
:::

<figure class="fig" id="ch06-trap">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of a floor drain trap as a vertical pipe with water at the bottom and still air above, and beside it a graph of vapour mole fraction falling in a straight line from the water surface to the room at the top" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M110,30 V176 H170 V30" stroke-width="2"/>
<rect x="110" y="140" width="60" height="36" class="uf" opacity="0.3" stroke="none"/>
<path d="M110,140 H170" stroke="#E0B400" stroke-width="3"/>
<path d="M90,30 V140 M86,30 H94 M86,140 H94"/>
<g class="u"><path d="M140,128 V100 M136,106 L140,100 L144,106"/><path d="M140,82 V54 M136,60 L140,54 L144,60"/></g>
<path d="M220,30 V176 M220,176 H330"/>
<path d="M310,140 L250,30" class="u" stroke-width="2.5"/>
<path d="M220,140 H310" stroke-dasharray="3 4" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="74" y="90">L</text>
<text x="112" y="20">room air</text>
<text x="118" y="194">water seal</text>
<text x="226" y="194">vapour fraction</text>
<text x="262" y="24">x_L</text>
<text x="300" y="156">x_0</text>
</g>
</svg>
<figcaption>Our sketch. A drain trap is a Stefan column: saturated vapour at the water (yellow), room air at the top, a straight fall in between.</figcaption>
</figure>

```ng-figure
id: ch06-trap-parts
title: A drain trap as a diffusion column
svg: ref: notes#ch06-trap
caption: Tap each part: what sets the evaporation rate?
part: 140, 158 | Water seal | Its surface air is saturated at the water temperature: that sets x_0.
part: 150, 90 | Still air column | Vapour diffuses up; the longer the column, the slower the loss.
part: 280, 86 | Concentration profile | A straight line in still air; its slope times cD is the flux.
part: 140, 46 | Room air | Its humidity sets x_L; drier rooms dry the trap faster.
```

```ng-draw
id: ch06-draw-trap
title: Draw the diffusion column and its concentration profile
svg: ref: notes#ch06-trap
time: 3
```

:::skeleton Worked example: how long does a still drain trap last?
1. **Given:** a [[P-trap|p-trap]] with its water 0.30 m below the opening; water and room at 24 °C, room 40 % RH, 1 atm. **To find:** the evaporation rate and the days to lose a 50 mm seal.
2. $x_0 = p_\text{sat}/p = 2.985/101.3 = 0.0295$; $x_L = 0.4\times0.0295 = 0.0118$.
3. $c = 41.0$ mol/m³ and $D = 2.49\times10^{-5}$ m²/s, so $cD/L = 3.40\times10^{-3}$ mol/m²s.
4. $N = 3.40\times10^{-3}\ln(0.9882/0.9705) = 6.1\times10^{-5}$ mol/m²s $= 1.1\times10^{-6}$ kg/m²s.
5. That is 0.096 mm of water a day: **about 520 days** for 50 mm.
6. **Check:** in a 40 °C plant room at 25 % RH the same trap loses 0.32 mm a day, about 155 days.
:::

Traps on site dry in weeks, not years. The difference is not diffusion but air movement: a draught across the opening, or a fan coil or AHU drain under suction pulling air through the trap. When a calculation by pure diffusion and a field observation disagree by a factor of ten, look for the flow.

The same law runs through solids. Water vapour diffuses through a wall, an insulation layer or a duct lining with a *permeance* in place of $cD/L$; Ch 25 builds that into vapour-retarder design.

```ng-numerical
id: ch06-stefan
title: Evaporation from a still column
question: Water at 24 °C ($x_0$ = 0.0295) sits {{L}} m below the top of a still tube. The room air has a vapour mole fraction of {{xl}}. Take $cD$ = $1.02\times10^{-3}$ mol/(m·s). Find the evaporation rate in g/(m²·day).
var: L | 0.1 | 0.5 | 0.05
var: xl | 0.006 | 0.018 | 0.002
let: N = 1.02e-3/L*ln((1 - xl)/(1 - 0.0295))
answer: N*0.018015*86400*1000
unit: g/(m²·day)
dp: 1
tol: 2
step: $N = \dfrac{cD}{L}\ln\dfrac{1-x_L}{1-x_0} = {{N*1e5:3}}\times10^{-5}$ mol/m²s
step: $\times 18.0$ g/mol $\times 86\,400$ s $=$ **{{N*0.018015*86400*1000:1}} g/(m²·day)**
```

**In one breath:** vapour diffuses down its mole-fraction gradient with $D$ about $2.5\times10^{-5}$ m²/s in air, and Stefan's log form adds the small bulk flow. Pure diffusion is slow: a still trap would last over a year, so fast drying always means moving air.

## Convection and the heat–mass analogy

Most mass transfer in buildings happens with the air moving. Near a wet surface the flow forms a boundary layer, and the vapour must cross it just as heat must. So the mass flux is written like Newton's law of cooling, with a **mass transfer coefficient** $h_m$ (m/s) times a difference in vapour density.

:::formula Convective mass transfer
$\dot m'' = h_m(\rho_{v,s} - \rho_{v,\infty})$

$\rho_v$ = vapour density, kg/m³; with dry-air density $\rho$: $\dot m'' \approx \rho h_m(W_s - W_\infty)$.
:::

The dimensionless groups mirror the heat-transfer ones. The **[[Schmidt number|schmidt-number]]** $Sc = \nu/D$ plays the part of the Prandtl number; the **[[Sherwood number|sherwood-number]]** $Sh = h_mL/D$ plays the part of the Nusselt number. Because the same equations govern both layers, any heat-transfer correlation $Nu = f(Re)\,Pr^{1/3}$ becomes $Sh = f(Re)\,Sc^{1/3}$ with the same $f$. Divide one by the other and you get the Chilton–Colburn analogy.

:::formula Chilton–Colburn analogy
$\dfrac{h}{h_m} = \rho c_p\,Le^{2/3}$, $\quad Le = \dfrac{\alpha}{D} = \dfrac{Sc}{Pr}$
:::

For water vapour in air at 25 °C, $Sc$ = 0.62, $Pr$ = 0.71, so the **[[Lewis number|lewis-number]]** is 0.88 and $Le^{2/3}$ = 0.92. That near-unity is a lucky accident of nature with large consequences. It is why a ventilated wet-bulb thermometer reads almost exactly the adiabatic saturation temperature of Ch 1: the wick's heat-in and vapour-out balance the same way the saturator's did.

```ng-compare
id: ch06-heat-vs-mass
title: Heat transfer and its mass-transfer twin
cols: Heat | Mass
row: Driving difference | temperature, K | vapour density, kg/m³
row: Diffusivity | $\alpha$, m²/s | $D$, m²/s
row: Coefficient | $h$, W/m²K | $h_m$, m/s
row: Fluid group | $Pr = \nu/\alpha$ | $Sc = \nu/D$
row: Wall group | $Nu = hL/k$ | $Sh = h_mL/D$
```

:::skeleton Worked example: water lost from a hotel's indoor pool
1. **Given:** pool 250 m², water at 28 °C; hall air 30 °C, 55 % RH; take $h$ = 5 W/m²K for slow air over the water. **To find:** the evaporation and its latent load.
2. $h_m = h/(\rho c_p Le^{2/3}) = 5/(1.165\times1006\times0.916) = 4.66$ mm/s.
3. $\rho_{v,s}$ at 28 °C saturated = 27.2 g/m³; hall air $\rho_v$ = 16.7 g/m³.
4. $\dot m'' = 0.00466\times0.0105 = 4.9\times10^{-5}$ kg/m²s, so **44 kg/h** over the pool.
5. Latent load $= \dot m\,h_{fg} = 0.0123\times2435 = $ **30 kW**.
6. **Check:** drop the hall to 26 °C, 60 % RH to "feel cooler" and evaporation rises to 53 kg/h. Keep a pool hall warmer than the water.
:::

```ng-numerical
id: ch06-pool
title: Evaporation by the analogy
question: Air flows over a water surface of {{A}} m² with $h$ = {{h}} W/m²K. The surface vapour density exceeds the air's by {{dr}} g/m³. Take $\rho c_p Le^{2/3}$ = 1073 J/(m³K). Find the evaporation in kg/h.
var: A | 50 | 400 | 50
var: h | 3 | 10 | 1
var: dr | 4 | 14 | 1
let: hm = h/1073
answer: hm*dr/1000*A*3600
unit: kg/h
dp: 1
tol: 2
step: $h_m = {{h}}/1073 = {{hm*1000:2}}$ mm/s
step: $\dot m = h_m\,\Delta\rho_v\,A \times 3600 =$ **{{hm*dr/1000*A*3600:1}} kg/h**
```

**In one breath:** convective mass transfer is $h_m$ times a vapour-density difference, and every heat correlation turns into a mass correlation by swapping $Pr$ for $Sc$. For air and water $Le^{2/3}$ is about 0.92, so $h_m \approx h/(\rho c_p)$: that is why the wet bulb is nearly the adiabatic saturation temperature.

## Wet surfaces: enthalpy is the driving force

At a wet surface two fluxes leave together: sensible heat by the temperature difference and latent heat with the evaporating (or condensing) vapour. Write both with the analogy and set $Le \approx 1$, and they add into one difference, the difference in moist-air enthalpy. This is the **Lewis relation**, and it is the key to everything wet in HVAC.

:::formula Enthalpy potential at a wet surface
$q'' = \dfrac{h}{c_{p,m}}(h_{a} - h_{s})$

$h_a$ = enthalpy of the air, $h_s$ = saturated-air enthalpy at the surface temperature, both kJ/kg dry air; $c_{p,m} \approx 1.006 + 1.86W$.
:::

The **[[enthalpy potential|enthalpy-potential]]** explains a fact every coil engineer knows: a wet coil moves far more heat than a dry one with the same air-side coefficient.

:::skeleton Worked example: how much harder does a wet fin work?
1. **Given:** a fin patch at 12 °C, wet; air-side $h$ = 60 W/m²K. **To find:** total flux against sensible flux for two airs.
2. Return air 26 °C, 55 % RH ($h_a$ = 55.8 kJ/kg; $h_s$ at 12 °C = 34.2 kJ/kg). Sensible: $60\times14 = 840$ W/m². Total: $(60/1.028)(55.8 - 34.2) = 1260$ W/m², **1.5 times**.
3. Coastal outdoor air 35 °C, dew point 30 °C ($h_a$ = 105.3 kJ/kg). Sensible: $60\times23 = 1380$ W/m². Total: $(60/1.057)(105.3 - 34.2) = 4040$ W/m², **2.9 times**.
4. **Check:** the multiplier is the ratio of enthalpy difference to $c_p\Delta T$; humid air gives a large one because most of its enthalpy is latent.
:::

The same law sizes a wetted evaporative pad. Water recirculates over the pad, so its surface sits near the air's wet bulb, and the air's enthalpy barely changes while its temperature falls toward that wet bulb. Integrate the sensible flux along the pad, exactly like a heat exchanger with one constant-temperature side (Ch 4), and you get the pad's effectiveness.

:::formula Evaporative pad (direct) effectiveness
$\varepsilon = \dfrac{T_1 - T_2}{T_1 - T_{wb}} = 1 - e^{-NTU}$, $\quad NTU = \dfrac{h\,a\,d}{\rho V c_p}$

$a$ = wetted area per pad volume, m²/m³; $d$ = depth, m; $V$ = face velocity, m/s.
:::

Take a pad with 440 m²/m³ of wetted area, an illustrative $h$ of 40 W/m²K and 2 m/s across its face. At 100 mm deep $NTU$ = 0.77 and $\varepsilon$ = 0.54; at 200 mm, 1.54 and 0.79; at 300 mm, 2.31 and 0.90. Each extra 100 mm buys less. Faster air does the opposite: at 3 m/s the 200 mm pad falls to 0.64.

```ng-graph
id: ch06-pad-graph
title: Pad effectiveness against depth
x: pad depth (m) | 0.02 | 0.5
y: effectiveness | 0 | 1
curve: effectiveness | 1 - exp(-h*440*x/(1.12*V*1020))
slider: h | $h$ (W/m²K) | 20 | 60 | 5 | 40
slider: V | face velocity (m/s) | 1 | 3.5 | 0.25 | 2
preset: Slow face | h=40, V=1.5
preset: Fast face | h=40, V=3
note: The curve flattens: the air approaches the wet bulb exponentially, and the last few kelvin cost the most pad.
```

```ng-numerical
id: ch06-pad
title: Pad effectiveness from NTU
question: A pad {{d}} m deep has 440 m²/m³ of wetted area and $h$ = 40 W/m²K. Air ($\rho c_p$ = 1142 J/m³K) crosses it at {{v}} m/s. Find the effectiveness.
var: d | 0.1 | 0.3 | 0.05
var: v | 1.5 | 3 | 0.25
let: n = 40*440*d/(1142*v)
answer: 1 - exp(-n)
unit: 
dp: 2
tol: 2
step: $NTU = \dfrac{40\times440\times{{d}}}{1142\times{{v}}} = {{n:2}}$
step: $\varepsilon = 1 - e^{-{{n:2}}} =$ **{{1 - exp(-n):2}}**
```

**In one breath:** with $Le \approx 1$ the sensible and latent fluxes at a wet surface add into $(h/c_p)$ times an enthalpy difference. A wet fin in humid air moves two to three times its sensible heat, and a pad's effectiveness is $1 - e^{-NTU}$, so depth pays less and less.

## Cooling towers

A **[[cooling tower|cooling-tower]]** puts the enthalpy rule to work on a large scale. Warm condenser water is sprayed over a fill that spreads it into thin films; air is drawn through, and the water cools mainly by evaporating a little of itself. The water leaves warmer than the entering air's wet bulb by the **[[approach|cooling-tower-approach]]**; the fall in water temperature is the **[[range|cooling-tower-range]]**.

<figure class="fig" id="ch06-tower">
<svg viewBox="0 0 340 230" role="img" aria-label="Our sketch of a counterflow cooling tower: fan at the top, drift eliminators, hot water sprayed over a block of fill, air entering through louvres near the bottom and rising, cold water collecting in the basin with makeup water in and blowdown out" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M80,44 V190 H260 V44 Z"/>
<path d="M130,44 V22 H210 V44"/>
<path d="M140,30 H200" class="u" stroke-width="3"/>
<path d="M170,18 V4 M164,10 L170,4 L176,10" class="u"/>
<path d="M80,54 H260 M80,60 H260" stroke-dasharray="4 3"/>
<path d="M90,72 H260 M300,72 H260" stroke-width="2"/>
<g class="u"><path d="M110,76 V82 M150,76 V82 M190,76 V82 M230,76 V82"/></g>
<rect x="82" y="88" width="176" height="52" class="uf" opacity="0.25" stroke="none"/>
<path d="M82,88 H258 V140 H82 Z M100,88 L120,140 M130,88 L150,140 M160,88 L180,140 M190,88 L210,140 M220,88 L240,140"/>
<path d="M80,148 V176 M260,148 V176" stroke-width="3" stroke-dasharray="3 3"/>
<g class="u"><path d="M40,162 H74 M68,156 L74,162 L68,168"/><path d="M300,162 H266 M272,156 L266,162 L272,168"/></g>
<rect x="82" y="176" width="176" height="14" fill="#E0B400" opacity="0.5" stroke="none"/>
<path d="M260,184 H300 M120,190 V212 M300,200 H262"/>
<g fill="currentColor" stroke="none">
<text x="186" y="14">warm moist air</text>
<text x="270" y="66">hot water</text>
<text x="10" y="150">air in</text>
<text x="270" y="150">air in</text>
<text x="128" y="224">cold water out</text>
<text x="264" y="214">makeup</text>
<text x="10" y="58">eliminator</text>
<text x="40" y="118">fill</text>
</g>
</svg>
<figcaption>Our sketch of a counterflow tower. Air rises against falling water; the basin (yellow) leaves at the approach above the wet bulb.</figcaption>
</figure>

```ng-figure
id: ch06-tower-parts
title: Inside a counterflow cooling tower
svg: ref: notes#ch06-tower
caption: Tap each part: what does it do to the water or the air?
part: 170, 120 | Fill | Spreads water into thin films so the air-water area is large; this is where the NTU lives.
part: 200, 72 | Spray distribution | Hot condenser water enters and is spread evenly over the fill.
part: 120, 57 | Drift eliminator | Catches droplets so the air carries vapour out, not water.
part: 170, 183 | Basin | Cold water collects here; makeup replaces evaporation, drift and blowdown.
part: 56, 182 | Air inlet | Ambient air enters at its wet bulb, the floor under the cold-water temperature.
part: 170, 30 | Fan | Draws air up; its flow sets the L/G ratio.
```

```ng-draw
id: ch06-draw-tower
title: Draw a counterflow cooling tower with water and air paths
svg: ref: notes#ch06-tower
time: 4
```

Merkel (1925) applied the enthalpy rule to a slice of fill. The water's heat loss equals the air's enthalpy gain, and both equal the enthalpy potential between saturated air at the water temperature and the bulk air. Integrating over the fill gives the **[[Merkel equation|merkel-equation]]**:

:::formula Merkel equation
$\dfrac{KaV}{L} = \displaystyle\int_{T_\text{out}}^{T_\text{in}} \frac{c_{p,w}\,dT}{h_s(T) - h_a}$

$h_a = h_{a,\text{in}} + \dfrac{L}{G}c_{p,w}(T - T_\text{out})$ (the air's operating line).

Chebyshev four-point rule: $\dfrac{c_{p,w}\,\Delta T}{4}\sum \dfrac{1}{h_s - h_a}$ at 0.1, 0.4, 0.6, 0.9 of the range.
:::

The left side, the tower's NTU, depends on the fill and the airflow; the right side is what the duty demands. Picture it on an enthalpy–temperature chart: the curved saturation line above, the straight air line below, and the gap between them is the driving force.

<figure class="fig" id="ch06-merkel">
<svg viewBox="0 0 340 210" role="img" aria-label="Our sketch of enthalpy against water temperature: a curved saturated-air enthalpy line rising steeply, a straight air operating line below it from the cold-water end to the hot-water end, the gap between them narrowest at the cold end" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M50,14 V190 H326"/>
<polyline points="50,141 66,135 82,128 99,122 115,115 131,108 148,100 164,93 180,86 196,78 212,70 229,62 245,53 261,45 278,36 294,27 310,18" class="u" stroke-width="2.5"/>
<path d="M115,154 L278,103" stroke-width="2.5"/>
<path d="M115,154 V115" stroke="#E0B400" stroke-width="3"/>
<path d="M278,103 V36" stroke-dasharray="3 3"/>
<path d="M115,154 V190 M278,103 V190" stroke-dasharray="2 4" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="54" y="12">enthalpy</text>
<text x="150" y="206">water temperature</text>
<text x="160" y="58">saturated air h_s</text>
<text x="184" y="160">air h_a</text>
<text x="96" y="204">T_out</text>
<text x="264" y="204">T_in</text>
</g>
</svg>
<figcaption>Our sketch of Merkel's chart for 37 → 32 °C water at a 29 °C wet bulb and L/G = 1. The gap (yellow) is smallest at the cold end: that is where the fill works hardest.</figcaption>
</figure>

:::skeleton Worked example: tower NTU and the cost of one kelvin of wet bulb
1. **Given:** water 37 → 32 °C (range 5 K), entering wet bulb 29 °C (approach 3 K), $L/G$ = 1.0. **To find:** $KaV/L$.
2. Entering air enthalpy ≈ saturated at 29 °C: 94.9 kJ/kg; leaving air $94.9 + 1.0\times4.18\times5 = 115.8$ kJ/kg (saturated at 32.8 °C).
3. At 32.5, 34, 35, 36.5 °C the gaps are 16.9, 19.8, 22.0, 26.0 kJ/kg. Chebyshev: $(4.18\times5/4)(0.0591 + 0.0506 + 0.0454 + 0.0384) = $ **1.01**.
4. Same tower duty with a 30 °C wet bulb (approach 2 K): **1.36**, a third more fill or air.
5. **Check:** a 1 K approach (35 → 30 °C at 29 °C) needs 2.56. The NTU grows without limit as the approach closes.
:::

Every kilogram evaporated carries away about 2420 kJ, so a tower evaporates roughly 1 % of its flow for each 6 K of range, or about 1.5 m³/h for every 1000 kW rejected. Dissolved salts stay behind, so some water is bled off as **[[blowdown|blowdown]]**; the ratio of salts in the basin to salts in the makeup is the **[[cycles of concentration|cycles-of-concentration]]** $C$. A little water also leaves as droplets, the **[[drift|drift-loss]]**. The water fed in to replace all three is the **[[makeup water|makeup-water]]**.

:::formula Tower water balance
$E \approx \dfrac{\dot Q_\text{rej}}{h_{fg}}$, $\quad B = \dfrac{E}{C - 1}$ (drift folded in), $\quad M = E + B = E\dfrac{C}{C - 1}$
:::

```ng-numerical
id: ch06-makeup
title: Tower makeup water
question: A tower rejects {{q}} kW and runs at {{c}} cycles of concentration. Take $h_{fg}$ = 2420 kJ/kg and assume all the heat leaves by evaporation. Find the makeup water in m³/h.
var: q | 500 | 8000 | 500
var: c | 3 | 8 | 1
let: e = q/2420*3.6
answer: e*c/(c - 1)
unit: m³/h
dp: 2
tol: 2
step: $E = {{q}}/2420 \times 3.6 = {{e:2}}$ m³/h
step: $M = E\,\dfrac{C}{C-1} =$ **{{e*c/(c - 1):2}} m³/h**
```

**In one breath:** a tower cools water by evaporation, driven by the gap between saturated-air enthalpy at the water temperature and the air's enthalpy. Merkel's integral gives the NTU the fill must supply, which climbs steeply as the approach shrinks, and the tower drinks about 1.5 m³/h per MW plus blowdown.

## Dehumidifying coils as mass exchangers

A cooling coil below the air's [[dew point|dew-point]] is a cooling tower run backwards: vapour condenses on the fins and the enthalpy potential points from the air to the wet surface. With the surface near a constant temperature, the air's enthalpy approaches the surface's saturated enthalpy exponentially along the coil, exactly as the pad air approached its wet bulb.

:::formula Wet coil, constant surface temperature
$\dfrac{h_{a,\text{out}} - h_s}{h_{a,\text{in}} - h_s} = e^{-NTU_\text{wet}}$, $\quad NTU_\text{wet} = \dfrac{hA}{\dot m\,c_{p,m}}$

$e^{-NTU}$ is the coil's [[bypass factor|bypass-factor]]; $h_s$ is saturated enthalpy at the [[apparatus dew point|apparatus-dew-point]].
:::

:::skeleton Worked example: how many rows does fresh air need?
1. **Given:** 1 kg/s of coastal outdoor air at 35 °C with a 30 °C dew point ($h$ = 105.3 kJ/kg, $W$ = 27.3 g/kg); mean wet surface at 10 °C ($h_s$ = 29.4 kJ/kg); air leaves at about 95 % RH. **To find:** duty and leaving state for $NTU$ = 1.5, 2.5, 3.5.
2. $NTU$ 1.5: bypass 0.22, $h_\text{out}$ = 46.3 kJ/kg, 17.0 °C, 11.6 g/kg; duty 59 kW, 57 L/h of condensate.
3. $NTU$ 2.5: bypass 0.08, $h_\text{out}$ = 35.6 kJ/kg, 13.0 °C, 8.9 g/kg; duty 70 kW, 66 L/h.
4. $NTU$ 3.5: bypass 0.03, 11.4 °C, 8.0 g/kg; duty 74 kW, 70 L/h.
5. **Check:** the [[sensible heat ratio|sensible-heat-ratio]] is only 0.32–0.34: two thirds of the duty is latent.
:::

The step from 1.5 to 2.5 adds 18 % duty; the next step adds 6 %. Yet the shallow coil fails its job: air leaving at 11.6 g/kg cannot dry a room held at 24 °C and 50 % RH (9.3 g/kg). For fresh-air units the leaving humidity ratio, not the duty, sets the coil depth.

```ng-fill
id: ch06-coil-fill
title: A deeper wet coil, row by row
cols: NTU | Bypass factor | Duty (kW)
row: 1.5 | [[0.22]] | 59
row: 2.5 | 0.08 | [[70]]
row: 3.5 | [[0.03]] | [[74]]
```

**In one breath:** a wet coil is a reversed tower: enthalpy decays toward the surface's saturated enthalpy as $e^{-NTU}$. Extra rows add little duty but lower the leaving humidity ratio, and for fresh air that is what the room needs.

## In the Gulf

**Towers and the coastal wet bulb.** On the Gulf coast the dew point can pass 30 °C in summer (Ch 1), so wet bulbs near 30 °C are routine. The worked tower shows the cost: one kelvin more wet bulb at the same water temperatures needs a third more transfer units. Specify towers on the local wet bulb with a margin for the warm plume that a crowded roof recirculates.

**Water is the price of evaporation.** At roughly 6 litres evaporated per refrigeration-ton-hour (water-cooled, plant COP 5.5, all heat leaving as vapour), a 10 000 RT district-cooling plant at full load evaporates about 62 m³/h, and at 5 cycles of concentration needs about 77 m³/h of makeup. Dubai's district-cooling providers have been directed to use sea water, grey water or treated sewage effluent instead of fresh water; Empower reported switching plants such as Dubai Healthcare City to TSE and saving about 735 000 m³ of fresh water in 2014 ([IIR news, 2015](https://iifiir.org/en/news/treated-water-for-district-cooling); [Cooling Post, 2015](https://www.coolingpost.com/world-news/district-cooling-using-treated-water/)). TSE limits the cycles you can run, so the water treatment and blowdown control set the true water bill.

**Fresh-air coils carry the latent load.** The coil example's air is a normal coastal afternoon. Two thirds of the load is moisture, so size the coil depth on leaving humidity ratio, keep face velocities low enough that condensate does not blow off the fins, and pipe condensate to reuse (Ch 1 gives an example).

**Inland, pads work; on the coast, they mostly add moisture.** Ch 1 showed the two endpoints; this chapter's $1 - e^{-NTU}$ says a deeper pad cannot beat the wet bulb, only approach it.

```ng-explain
id: ch06-why-tower-coast
prompt: In three lines, explain why the same cooling tower that gives 32 °C water inland may not reach it on a humid coastal day, using the enthalpy potential.
lines: 3
```

**In one breath:** high coastal wet bulbs shrink the enthalpy gap that drives towers, so towers grow; evaporation costs about 6 litres per ton-hour, which is why Dubai pushes district cooling to treated effluent. Wet coils on fresh air are sized by the moisture they remove.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the psychrometry and cooling-tower chapters (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, in this app as [Lesson 7: Heat and mass transfer](#/hvac/rac-iitkgp/ch-07) and [Lesson 31: Evaporative air conditioning](#/hvac/rac-iitkgp/ch-31) (CC BY-SA): Fick's law, the analogy, the wet surface.
- Y.A. Çengel and A.J. Ghajar, *Heat and Mass Transfer* (McGraw-Hill), the mass-transfer chapter: Fick, Stefan flow, the Bolz–Tuve fit for $D$, Chilton–Colburn.
- F. Merkel, *VDI Forschungsarbeiten* 275 (1925): the cooling-tower integral; the Chebyshev four-point rule as used in the Cooling Technology Institute's acceptance-test practice.
- W.K. Lewis, *Mech. Eng.* 44 (1922): the Lewis relation; T.H. Chilton and A.P. Colburn, *Ind. Eng. Chem.* 26 (1934): the analogy.
- J.L. Threlkeld, *Thermal Environmental Engineering* (Prentice-Hall, 1970): wet coils and the enthalpy potential.
- [IIR news, 4 Sep 2015](https://iifiir.org/en/news/treated-water-for-district-cooling) and [Cooling Post, 10 Jun 2015](https://www.coolingpost.com/world-news/district-cooling-using-treated-water/): Dubai's treated-water directive and Empower's switch.
- [CoolProp](https://coolprop.org) (I.H. Bell et al.): air, water and humid-air properties, computed by us.
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
