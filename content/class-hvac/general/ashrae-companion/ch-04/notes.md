# Ch 4 · Heat Transfer

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-04">open Fundamentals Ch 4 on this phone</a> to read it beside these notes.</aside>

Every cooling load is heat crossing a boundary: through a wall, into a cold pipe, off a sunlit roof, across the plates of a heat exchanger. This chapter takes the three ways heat moves and turns each into a resistance you can add, so that one sketch of nodes and resistances answers most site questions: how much heat gets in, how warm or cold a surface runs, and how much area a heat exchanger needs. Every number below we computed ourselves.

:::tip Three big ideas
1. **Heat flow is a temperature difference over a resistance.** Conduction, convection and linearised radiation are all $\Delta T/R$; resistances add in series and their inverses add in parallel, so a thin [[thermal bridge|thermal-bridge]] can carry as much heat as the whole insulated wall.
2. **Surfaces decide the outcome.** A surface's temperature sets whether it sweats, and its absorptivity and emissivity, not its colour in the infrared, set how hot it runs in the sun.
3. **A closer approach costs area, not energy.** In a counterflow exchanger the number of transfer units grows as the temperature change over the approach: halve the approach and you double the area.
:::

:::tip You need from earlier
- Conduction, film coefficients, U-values, LMTD and fins at first level ([HVAC Mastery Ch 4](#/hvac/hvac-mastery/ch-04))
- Dew point of moist air ([Companion Ch 1](#/hvac/ashrae-companion/ch-01))
- Reynolds number, laminar and turbulent flow, the friction factor ([Companion Ch 3](#/hvac/ashrae-companion/ch-03))
- The IIT Kharagpur [heat and mass transfer lesson](#/hvac/rac-iitkgp/ch-07), if you want a second telling
:::

## Conduction and the resistance network

Heat conducts down a temperature gradient. In a solid, **[[Fourier's law|fouriers-law]]** says the flux is proportional to that gradient, and the constant is the [[thermal conductivity|thermal-conductivity]] $k$. Put that into an energy balance on a small piece of material and you get the heat equation. Its one new property is the **[[thermal diffusivity|thermal-diffusivity]]**, $\alpha = k/\rho c$: how fast a temperature change spreads, as opposed to how much heat flows once it has.

:::formula Fourier's law and the heat equation
$q'' = -k\,\dfrac{dT}{dx}$

$\dfrac{\partial T}{\partial t} = \alpha\,\dfrac{\partial^2 T}{\partial x^2}$, $\;\alpha = \dfrac{k}{\rho c}$

$q''$ in W/m², $k$ in W/m K, $\alpha$ in m²/s. Slip: $k$ tells you the steady flow, $\alpha$ the speed of a change.
:::

In steady flow through a flat layer the gradient is constant, so the layer behaves like a resistor: $R = L/k$ per m². A surface film is a resistor too, $1/h$. Layers in series add, and the [[U-value|u-value]] is the inverse of the total.

Real walls are not uniform. A concrete column, a slab edge or a steel bracket cuts through the insulation and makes a second path beside the first. If the two paths sit side by side and heat runs straight through each (the **parallel-path** model), their U-values add in proportion to area.

:::formula Series layers and parallel paths
Series: $R = R_{si} + \sum \dfrac{L_i}{k_i} + R_{se}$, $\;U = \dfrac{1}{R}$

Parallel paths: $\bar U = \sum f_j U_j$, $\;\sum f_j = 1$

$f_j$ area fraction of each path. Slip: averaging the R-values instead of the U-values.
:::

<figure class="fig" id="ch04-bridge">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of a wall in plan. The upper part is plaster, block, insulation and plaster. The lower part is a concrete column running through the full thickness with no insulation. Small heat arrows cross the insulated part, large yellow arrows cross the column" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="60" y="20" width="8" height="150"/>
<rect x="68" y="20" width="80" height="90"/>
<rect x="148" y="20" width="24" height="90" class="u"/>
<path d="M150,30 l20,10 M150,50 l20,10 M150,70 l20,10 M150,90 l20,10" class="u" stroke-width="1"/>
<rect x="68" y="110" width="104" height="60" class="uf" opacity="0.25"/>
<rect x="68" y="110" width="104" height="60"/>
<rect x="172" y="20" width="8" height="150"/>
<path d="M20,65 H54 M184,65 H214" class="u"/>
<path d="M208,60 L214,65 L208,70" class="u"/>
<path d="M14,140 H54 M184,140 H290" stroke="#E0B400" stroke-width="4"/>
<path d="M282,132 L292,140 L282,148" stroke="#E0B400" stroke-width="3"/>
<path d="M172,40 L210,28" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="84" y="60">block</text>
<text x="212" y="30">insulation</text>
<text x="94" y="146">column</text>
<text x="4" y="192">outside 46 °C</text>
<text x="236" y="192">inside 24 °C</text>
</g>
</svg>
<figcaption>Our sketch. Heat takes both paths at once; the column (shaded) has no insulation, so most of the heat goes through it.</figcaption>
</figure>

```ng-figure
id: ch04-bridge-parts
title: A wall with a thermal bridge
svg: ref: notes#ch04-bridge
caption: Tap each part: how much resistance does it add?
part: 64, 40 | Outer plaster | 15 mm at k = 0.72: about 0.02 m²K/W, almost nothing.
part: 108, 90 | Block | 200 mm at k = 0.8: 0.25 m²K/W.
part: 160, 80 | Insulation | 50 mm at k = 0.034: 1.47 m²K/W, three quarters of the wall's resistance.
part: 150, 126 | Concrete column | 250 mm at k = 1.7 and no insulation: only 0.15 m²K/W.
part: 250, 140 | Bridge heat flow | Five times the flux of the insulated wall.
```

```ng-draw
id: ch04-draw-bridge
title: Draw the wall with its column and both heat paths
svg: ref: notes#ch04-bridge
time: 4
```

:::skeleton Worked example: what a column does to a wall
1. **Given:** plaster 15 mm ($k$ 0.72) both sides, block 200 mm ($k$ 0.8), insulation 50 mm ($k$ 0.034), $R_{si}$ 0.13, $R_{se}$ 0.04 m²K/W. Column: 250 mm concrete ($k$ 1.7) with the same plaster and films, 10 % of the wall area. **To find:** the average U-value.
2. Insulated wall: $R = 0.13 + 0.021 + 0.25 + 1.471 + 0.021 + 0.04 = 1.93$, so $U$ = 0.518 W/m²K.
3. Column: $R = 0.13 + 0.042 + 0.147 + 0.04 = 0.36$, so $U$ = 2.79 W/m²K.
4. $\bar U = 0.9 \times 0.518 + 0.1 \times 2.79 = $ **0.745 W/m²K**
5. **Check:** a tenth of the area raised the wall's heat gain by 44 %. Averaging the R-values would have given $U$ = 0.56, hiding most of it.
:::

The parallel-path model is a first estimate: in a real bridge heat also spreads sideways into the column from the warm block beside it, which needs a two-dimensional calculation (ISO 10211 sets how it is done).

```ng-numerical
id: ch04-parallel-path
title: Average U-value with a thermal bridge
question: An insulated wall has $U$ = {{u1}} W/m²K. Uninsulated columns with $U$ = {{u2}} W/m²K make up {{f}} % of its area. Find the average U-value.
var: u1 | 0.3 | 0.6 | 0.05
var: u2 | 1.5 | 3.5 | 0.25
var: f | 5 | 20 | 1
answer: (1 - f/100)*u1 + f/100*u2
unit: W/m²K
dp: 3
tol: 1
step: $\bar U = (1 - f)\,U_1 + f\,U_2$
step: $\bar U = {{1-f/100:2}} \times {{u1}} + {{f/100:2}} \times {{u2}} =$ **{{(1 - f/100)*u1 + f/100*u2:3}} W/m²K**
```

**In one breath:** conduction is $\Delta T$ over $L/k$; series layers add their resistances and side-by-side paths add their U-values by area. One uninsulated column in ten can add almost half again to a wall's heat gain, which is why codes ask for the U-value of the whole wall.

## Cold pipes in humid air

A chilled-water pipe gains heat through its insulation, but on the Gulf coast the bigger worry is the outside surface: if it falls below the [[dew point|dew-point]] of the air around it, the insulation sweats, gets wet and stops insulating. So the design question is not only "how much heat?" but "how warm is the outer surface?".

Round insulation is a cylinder, and its resistance per metre is logarithmic. The outside film has two parts in parallel: [[natural convection|natural-convection]] to still air and radiation to the surroundings. For a black, matt jacket radiation is the larger one.

:::formula Insulated pipe, per metre
$R_\text{ins} = \dfrac{\ln(r_2/r_1)}{2\pi k}$, $\;R_o = \dfrac{1}{(h_c + h_r)\,2\pi r_2}$

$T_s = T_a - (T_a - T_w)\dfrac{R_o}{R_\text{ins} + R_o}$

Steel wall and water film are negligible. $h_r \approx 4\varepsilon\sigma T^3$, about 5.8 W/m²K for $\varepsilon$ = 0.9 near 300 K. Slip: forgetting radiation.
:::

<figure class="fig" id="ch04-pipe">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of an insulated chilled-water pipe in cross-section: a steel pipe circle with water inside, a thick ring of insulation around it with its outer surface highlighted, and to the right the resistance network from the water through the insulation to the surface and then to the air" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="90" cy="100" r="24" stroke-width="2.5"/>
<circle cx="90" cy="100" r="52" stroke="#E0B400" stroke-width="2.5"/>
<circle cx="90" cy="100" r="38" class="u" stroke-dasharray="3 4" stroke-width="1"/>
<path d="M160,62 q6,-6 12,0 q6,6 12,0 M160,48 q6,-6 12,0 q6,6 12,0" class="u"/>
<path d="M180,160 L200,160 l4,-6 l6,12 l6,-12 l6,12 l6,-12 l4,6 L250,160 L270,160 l4,-6 l6,12 l6,-12 l6,12 l6,-12 l4,6 L320,160"/>
<circle cx="180" cy="160" r="3" fill="currentColor"/>
<circle cx="250" cy="160" r="3" fill="#E0B400" stroke="#E0B400"/>
<circle cx="320" cy="160" r="3" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="79" y="114">6 °C</text>
<text x="196" y="30">air 35 °C, dew point 29 °C</text>
<text x="174" y="184">Tw</text>
<text x="244" y="184">Ts</text>
<text x="314" y="184">Ta</text>
<text x="204" y="140">R ins</text>
<text x="276" y="140">R out</text>
</g>
</svg>
<figcaption>Our sketch. The outer surface (yellow) sits between two resistances; it stays dry only while $T_s$ is above the air's dew point.</figcaption>
</figure>

```ng-figure
id: ch04-pipe-parts
title: Where the temperature drops around a cold pipe
svg: ref: notes#ch04-pipe
caption: Tap each part: how much of the 29 K difference falls here?
part: 90, 86 | Chilled water | 6 °C; the water film and steel wall take almost none of the drop.
part: 90, 62 | Insulation | Takes most of the drop; its resistance grows only as the log of the radius.
part: 142, 100 | Outer surface | Must stay above the dew point, with a margin.
part: 172, 76 | Outside film | Convection and radiation in parallel, about 8–9 W/m²K for a black jacket.
part: 250, 160 | Surface node | The resistance ratio sets where $T_s$ sits.
```

:::skeleton Worked example: insulation that does not sweat
1. **Given:** DN100 steel, outside diameter 114.3 mm, water at 6 °C; air at 35 °C with a 29 °C dew point (71 % RH); insulation $k$ = 0.035 W/m K; we want $T_s \ge$ 30 °C. **To find:** the thickness, for a black elastomeric jacket ($\varepsilon$ = 0.9) and for bright aluminium cladding ($\varepsilon$ = 0.1).
2. Black jacket, 19 mm: $R_\text{ins}$ = 1.31 m K/W. Natural convection on a horizontal cylinder (Churchill–Chu) gives $h_c$ = 2.8 and radiation $h_r$ = 5.8, so $h$ = 8.6 W/m²K and $R_o$ = 0.24 m K/W.
3. $T_s = 35 - 29 \times 0.24/1.55 = $ **30.5 °C**, dry. Gain: 18.7 W/m.
4. Cladding: $h_r$ falls to 0.6 and $h$ to about 4. At 19 mm $T_s$ is only 26.7 °C: it sweats. Solving again, with $h_c$ recomputed at each thickness, $T_s$ = 30 °C needs **38 mm**, so 40 mm.
5. **Check:** a bare pipe would gain about 90 W/m and drip. Shiny cladding halves the outer film, so more of the drop falls outside and the surface runs colder.
:::

That is the surprise of this section: polished cladding, chosen to protect the insulation, needs twice the thickness to keep dry, because it cannot radiate heat in from the warm surroundings. Slide $h$ below and watch.

```ng-graph
id: ch04-pipe-surface
title: Surface temperature of an insulated chilled-water pipe
x: insulation thickness (mm) | 0 | 60
y: surface temperature (°C) | 5 | 36
curve: surface | 35 - 29*(1/(h*(0.05715 + x/1000)))/(ln((0.05715 + x/1000)/0.05715)/k + 1/(h*(0.05715 + x/1000)))
curve: dew point | 29
slider: h | outer film $h$ (W/m²K) | 3 | 12 | 0.2 | 8.6
slider: k | insulation $k$ (W/m K) | 0.025 | 0.05 | 0.001 | 0.035
preset: Black elastomeric jacket | h=8.6, k=0.035
preset: Bright aluminium cladding | h=4, k=0.035
note: DN100 pipe at 6 °C in air at 35 °C. The surface must clear the dew-point line with a margin.
```

```ng-numerical
id: ch04-surface-temp
title: Surface temperature from two resistances
question: A chilled-water pipe at {{tw}} °C in air at {{ta}} °C has an insulation resistance of {{ri}} m K/W and an outer-film resistance of {{ro}} m K/W, per metre. Find the outer surface temperature.
var: tw | 5 | 8 | 0.5
var: ta | 30 | 40 | 1
var: ri | 0.8 | 2.0 | 0.1
var: ro | 0.15 | 0.5 | 0.05
answer: ta - (ta - tw)*ro/(ri + ro)
unit: °C
dp: 1
tol: 1
step: $T_s = T_a - (T_a - T_w)\dfrac{R_o}{R_\text{ins} + R_o}$
step: $T_s = {{ta}} - {{ta-tw}} \times \dfrac{ {{ro}} }{ {{ri+ro:2}} } =$ **{{ta - (ta - tw)*ro/(ri + ro):1}} °C**
```

**In one breath:** around a cold pipe the surface temperature is set by the ratio of the outside film to the total resistance. In humid air size the insulation so the surface clears the dew point; bright cladding radiates little, runs colder and needs roughly twice the thickness of a black jacket.

## Convection: films, boundary layers and correlations

Convection is conduction into a moving fluid. Next to the wall the fluid is still (Ch 3), so heat crosses a thin **[[boundary layer|boundary-layer]]** by conduction, and the flow then carries it away. The [[heat transfer coefficient|heat-transfer-coefficient]] $h$ is a way of saying how thin that layer is: $h \approx k/\delta$. The [[Nusselt number|nusselt-number]] $Nu = hL/k$ compares the length with the layer, and every correlation gives $Nu$ from the flow.

**Forced flow in tubes.** The old Dittus–Boelter form is fine for well-turbulent flow; Gnielinski's correlation (1976) uses the friction factor itself, ties heat transfer to wall friction, and holds down to $Re$ of about 3000.

:::formula Gnielinski correlation, turbulent tube flow
$Nu = \dfrac{(f/8)(Re - 1000)\,Pr}{1 + 12.7\sqrt{f/8}\,(Pr^{2/3} - 1)}$

$f = (0.790\ln Re - 1.64)^{-2}$ for smooth tubes. Valid $3000 < Re < 5\times10^6$, $0.5 < Pr < 2000$. Laminar, fully developed, constant wall temperature: $Nu$ = 3.66.
:::

For chilled water at 7 °C in a 12.7 mm tube at 1.5 m/s, $Re$ = 13 400 and [[Prandtl number|prandtl-number]] 10.5: Gnielinski gives $h$ = 5430 W/m²K and Dittus–Boelter 5300, close. At $Re$ = 3000 the two part ways: Dittus–Boelter is 38 % high. Part-load coils with low water speed live in that zone.

**Flow over a surface.** Wind across a roof builds a boundary layer that starts laminar and turns turbulent. For a 20 m roof in a 3 m/s wind at 55 °C the smooth-plate correlation gives $h$ = 6.5 W/m²K. Field measurements on real roofs, rough and gusty with sharp edges, give more: the old McAdams fit $h = 5.7 + 3.8V$ gives 17 W/m²K. Use the theory to see the trend and the field data for the number.

**[[Natural convection|natural-convection]].** Without a fan, buoyancy drives the flow, and the [[Rayleigh number|rayleigh-number]] takes the place of $Re$.

:::formula Rayleigh number
$Ra = \dfrac{g\beta\,\Delta T\,L^3}{\nu\alpha}$

$\beta = 1/T$ (K) for an ideal gas. Laminar below about $10^9$ on a vertical plate, turbulent above. In turbulent natural convection $Nu \propto Ra^{1/3}$, so $h$ does not depend on size.
:::

Natural-convection coefficients in air are small: 2–5 W/m²K. That is why radiation matters so much beside them.

```ng-compare
id: ch04-convection
title: Two ways to drive a boundary layer
cols: Forced convection | Natural convection
row: What moves the fluid | a fan, a pump, the wind | buoyancy from the temperature difference
row: Number that sets the regime | Reynolds number | Rayleigh number
row: Typical $h$ in air | 10–100 W/m²K | 2–5 W/m²K
row: HVAC example | coil tubes, duct walls, roof in wind | pipe in a plant room, chilled beam, radiator
```

```ng-numerical
id: ch04-gnielinski
title: Water-side coefficient by Gnielinski
question: Water ($k$ = 0.572 W/m K, $Pr$ = {{pr}}) flows in a smooth 12.7 mm tube at $Re$ = {{re}}. Find $h$ by Gnielinski.
var: re | 4000 | 40000 | 2000
var: pr | 7 | 11 | 0.5
let: f = pow(0.790*ln(re) - 1.64, -2)
let: nu = (f/8)*(re - 1000)*pr/(1 + 12.7*sqrt(f/8)*(pow(pr, 2/3) - 1))
answer: nu*0.572/0.0127
unit: W/m²K
dp: 0
tol: 2
step: $f = (0.790\ln Re - 1.64)^{-2} = {{f:4}}$
step: $Nu = {{nu:1}}$
step: $h = Nu\,k/D =$ **{{nu*0.572/0.0127:0}} W/m²K**
```

**In one breath:** $h$ is the conductivity of the fluid over the thickness of its boundary layer. Gnielinski ties tube-side $h$ to friction and stays right near transition, where Dittus–Boelter overshoots; still air gives only 2–5 W/m²K, so radiation is never small beside it.

## Radiation: the sun, the sky and the roof

Every surface emits. A perfect emitter, a [[black body|black-body]], sends out $\sigma T^4$; real surfaces send a fraction of it, their [[emissivity]] $\varepsilon$. This is the **[[Stefan–Boltzmann law|stefan-boltzmann-law]]**.

:::formula Stefan–Boltzmann law and linearised radiation
$E = \varepsilon\sigma T^4$, $\;\sigma = 5.67\times10^{-8}$ W/m²K⁴

Net exchange, small surface in large surroundings: $q'' = \varepsilon\sigma(T_s^4 - T_\text{surr}^4)$

$\approx h_r(T_s - T_\text{surr})$, $\;h_r \approx 4\varepsilon\sigma\bar T^3$

$T$ in kelvin. Slip: °C in a fourth power.
:::

The key to building heat is *where* in the spectrum the energy sits. Wien's law, $\lambda_\text{max}T \approx 2898$ µm K, puts the sun's peak near 0.5 µm and a 300 K roof's near 9.7 µm. A surface can behave quite differently at the two: its solar **[[absorptivity]]** need not equal its long-wave emissivity. White paint absorbs perhaps 0.2–0.3 of sunlight yet emits at about 0.9 in the infrared, like black paint. Bare metal is the opposite: low emissivity, so it holds heat it absorbs.

Between two surfaces the geometry enters through the **[[view factor|view-factor]]** $F_{12}$, the fraction of radiation leaving surface 1 that strikes surface 2. Reciprocity, $A_1F_{12} = A_2F_{21}$, and the sum rule, $\sum_j F_{ij} = 1$, give most factors without integration.

Outdoors, a horizontal surface sees the sky. The sky radiates like a black body at a **[[sky temperature|sky-temperature]]** below the air temperature, by an amount set mostly by humidity. The Berdahl–Martin fit gives the clear-sky emissivity from the dew point: at 46 °C with a 20 °C dew point, $\varepsilon_\text{sky}$ = 0.85 and $T_\text{sky}$ = 33.5 °C.

<figure class="fig" id="ch04-roof">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of a flat roof in the sun. Sunlight arrives at an angle from the upper left; long-wave radiation leaves the roof towards the sky on the right; wavy arrows show convection to the air; an arrow goes down through the roof slab into the room below" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="36" cy="30" r="14" stroke="#E0B400" stroke-width="2"/>
<path d="M52,44 L120,108" stroke="#E0B400" stroke-width="2.5"/>
<path d="M110,106 L120,108 L116,98" stroke="#E0B400" stroke-width="2"/>
<path d="M20,112 H320 M20,136 H320" stroke-width="2"/>
<rect x="20" y="112" width="300" height="24" class="uf" opacity="0.15" stroke="none"/>
<path d="M240,108 L290,50" class="u" stroke-dasharray="4 3" stroke-width="2"/>
<path d="M280,52 L290,50 L288,60" class="u"/>
<path d="M170,104 q-5,-8 0,-16 q5,-8 0,-16 q-5,-8 0,-16" class="u"/>
<path d="M165,60 L170,52 L175,60" class="u"/>
<path d="M120,140 V176" stroke-width="2"/>
<path d="M114,170 L120,178 L126,170"/>
<g fill="currentColor" stroke="none">
<text x="60" y="96">αG</text>
<text x="252" y="40">to sky</text>
<text x="186" y="74">h(Ts − Ta)</text>
<text x="134" y="170">U(Ts − Ti)</text>
<text x="230" y="186">room 24 °C</text>
</g>
</svg>
<figcaption>Our sketch. The roof absorbs part of the sunlight and gets rid of it three ways: long-wave radiation to the sky, convection to the air, and a little conduction down into the room.</figcaption>
</figure>

```ng-figure
id: ch04-roof-parts
title: Energy balance of a sunlit roof
svg: ref: notes#ch04-roof
caption: Tap each part: which term is it in the balance?
part: 36, 30 | Sun | About 1000 W/m² on a horizontal roof at a clear Gulf noon.
part: 96, 86 | Absorbed sunlight | $\alpha G$: 900 W/m² on a dark roof, 300 on a white one.
part: 270, 74 | Long-wave to the sky | $\varepsilon\sigma(T_s^4 - T_\text{sky}^4)$; set by emissivity, not by colour.
part: 170, 96 | Convection | $h(T_s - T_a)$; the wind sets $h$.
part: 120, 148 | Into the room | $U(T_s - T_i)$; small, because the roof is insulated, but it is the cooling load.
```

```ng-draw
id: ch04-draw-roof
title: Draw the roof and its four energy flows
svg: ref: notes#ch04-roof
time: 4
```

:::skeleton Worked example: a dark roof and a white roof
1. **Given:** $G$ = 1000 W/m², air 46 °C, $T_\text{sky}$ = 33.5 °C, $h$ = 17 W/m²K, $\varepsilon$ = 0.9, insulated roof $U$ = 0.30 W/m²K, room 24 °C. Dark: $\alpha$ = 0.9. White: $\alpha$ = 0.3. **To find:** the surface temperature and the heat into the room.
2. Balance: $\alpha G = \varepsilon\sigma(T_s^4 - T_\text{sky}^4) + h(T_s - T_a) + U(T_s - T_i)$. It is non-linear in $T_s$, so iterate.
3. Dark: $T_s$ = **78 °C**; 329 W/m² radiated, 555 convected, 16.3 W/m² into the room.
4. White: $T_s$ = **55 °C**; 139 radiated, 151 convected, 9.3 W/m² into the room.
5. **Check:** each balance closes to within 0.1 W/m². The white roof cuts the heat through the roof by 43 % on top of the insulation.
:::

```ng-fill
id: ch04-surfaces
title: Solar absorptivity and long-wave emissivity
cols: Surface | Solar $\alpha$ | Long-wave $\varepsilon$
row: Black paint | [[0.9]] | 0.9
row: White paint | 0.25 | [[0.9]]
row: Bright aluminium | 0.15 | [[0.05–0.1]]
```

```ng-mnemonic
id: ch04-short-long
title: Colour versus emissivity
trick: **Sun is short, roofs are long**: colour rules the short waves, emissivity the long.
meaning: Solar absorptivity (0.3–3 µm) follows what we see as colour; at roof temperatures (peak near 10 µm) almost every painted surface has $\varepsilon$ ≈ 0.9.
prompt: Why does white paint keep a roof cool when its emissivity is the same as black paint's?
```

**In one breath:** radiation goes as $T^4$ but linearises to $h_r$ ≈ 5–6 W/m²K near room temperature. Sunlight is short-wave and roofs emit long-wave, so a white, high-emissivity roof absorbs a third of what a dark one does and runs over 20 K cooler.

## Heat exchangers: effectiveness and the cost of approach

A heat exchanger is a resistance spread over an area. Its overall coefficient $U$ adds the two films, the wall and any [[fouling|fouling-factor]] in series, and $UA$ is what the exchanger *is*. The [[effectiveness–NTU method|number-of-transfer-units]] asks what a given $UA$ will do. With $C = \dot m c_p$ for each stream:

:::formula Effectiveness and NTU
$\varepsilon = \dfrac{\dot Q}{C_\text{min}(T_{h,in} - T_{c,in})}$, $\;NTU = \dfrac{UA}{C_\text{min}}$, $\;C_r = \dfrac{C_\text{min}}{C_\text{max}}$

Counterflow: $\varepsilon = \dfrac{1 - e^{-NTU(1 - C_r)}}{1 - C_r e^{-NTU(1 - C_r)}}$; balanced ($C_r$ = 1): $\varepsilon = \dfrac{NTU}{1 + NTU}$
:::

The balanced case is worth deriving, because it gives a rule. With equal $C$ the two temperature lines in a counterflow exchanger are parallel, so the gap between them, the **approach**, is the same at every point. Each stream changes by $\Delta T$, the local driving difference is the approach everywhere, and so $UA \cdot \text{approach} = C\,\Delta T$.

:::formula Balanced counterflow: NTU from the approach
$NTU = \dfrac{\Delta T}{\text{approach}}$, $\;A = \dfrac{\dot Q}{U\cdot\text{approach}}$

Halve the approach, double the area.
:::

```ng-derive
id: ch04-derive-approach
title: Derive NTU for a balanced counterflow exchanger
prompt: For a counterflow exchanger with equal capacity rates $C$ on both sides, show that the approach is the same along the whole length, and derive $NTU = \Delta T/\text{approach}$ and $\varepsilon = NTU/(1 + NTU)$.
time: 8
check: Energy balance on a slice: $C\,dT_h = C\,dT_c$, so $T_h - T_c$ is constant along the exchanger | 1
check: The local driving difference is the approach everywhere, so $\dot Q = UA \cdot \text{approach}$ | 1
check: With $\dot Q = C\,\Delta T$: $NTU = UA/C = \Delta T/\text{approach}$ | 1
check: $\varepsilon = \Delta T/(\Delta T + \text{approach}) = NTU/(1 + NTU)$ | 1
```

:::skeleton Worked example: the plate exchanger in a district-cooling station
1. **Given:** an [[energy transfer station|energy-transfer-station]] passes 5 MW from a building loop to the [[district cooling|district-cooling]] network. Network water warms 5 → 14 °C, building water cools 15 → 6 °C: balanced, $\Delta T$ = 9 K, approach 1 K. Clean plate $U$ = 6000 W/m²K (our assumed value).
2. $NTU = 9/1 = 9$, $\varepsilon = 9/10$ = 0.90.
3. $A = 5\times10^6/(6000 \times 1) = $ **833 m²**
4. At a 2 K approach: $NTU$ = 4.5 and 417 m². At 0.5 K: 1667 m².
5. **Check:** a fouling resistance of 0.00002 m²K/W drops $U$ to 5360 W/m²K and needs 933 m², 12 % more, for the same 1 K.
:::

A close approach saves chiller energy, because the network can run warmer, but the exchanger pays for it in plates. On the air side of a coil most of the area is fin, and fins are less than fully effective; the *overall surface efficiency* $\eta_o = 1 - (A_f/A)(1 - \eta_f)$ scales the air-side area. With fins 92 % of the area at [[fin efficiency|fin-efficiency]] 0.80, $\eta_o$ = 0.82.

```ng-graph
id: ch04-eps-ntu
title: Effectiveness of a counterflow exchanger
x: NTU | 0 | 10
y: effectiveness | 0 | 1
curve: counterflow | (1 - exp(-x*(1 - c)))/(1 - c*exp(-x*(1 - c)))
curve: balanced, Cr = 1 | x/(1 + x)
slider: c | $C_r$ | 0 | 0.95 | 0.05 | 0.5
preset: Evaporator or condenser | c=0
preset: Nearly balanced | c=0.95
note: The balanced line gains slowly at high NTU: each extra point of effectiveness costs more area than the last.
```

```ng-numerical
id: ch04-approach-area
title: Plate area for a balanced exchanger
question: A balanced counterflow plate exchanger transfers {{q}} MW with a {{dt}} K change on each side and a {{ap}} K approach. With $U$ = {{u}} W/m²K, find the area.
var: q | 1 | 10 | 0.5
var: dt | 6 | 10 | 1
var: ap | 0.5 | 3 | 0.5
var: u | 4000 | 7000 | 500
answer: q*1e6/(u*ap)
unit: m²
dp: 0
tol: 1
step: $NTU = \Delta T/\text{approach} = {{dt/ap:1}}$
step: $A = \dfrac{\dot Q}{U\cdot\text{approach}} = \dfrac{ {{q}}\times10^6}{ {{u}} \times {{ap}} } =$ **{{q*1e6/(u*ap):0}} m²**
```

**In one breath:** $UA$ is the exchanger and ε-NTU says what it will do. In balanced counterflow the approach is constant, $NTU = \Delta T/\text{approach}$, and halving the approach doubles the area; fouling and fin efficiency take their share on top.

## When temperatures change: Biot and the daily heat wave

So far nothing changed with time. When it does, the first question is whether the inside of a body keeps up with its surface. The **[[Biot number|biot-number]]** $Bi = hL/k$ compares the surface film with the internal resistance. Below about 0.1 the body is at one temperature, and a single time constant $\rho c V/hA$ describes it (a sensor in a thermowell is the classic case, HVAC Mastery Ch 4). A 150 mm concrete roof slab with $h$ = 20 has $Bi$ = 2.1: the inside lags well behind the surface.

For a wall or roof the sun drives a daily cycle at its surface. In a thick solid that wave sinks in, shrinking and arriving later the deeper it goes. Solving the heat equation for a surface temperature that swings as a sine gives a **penetration depth** $\delta$ for each period.

:::formula Periodic heat wave in a thick solid
$\delta = \sqrt{\dfrac{\alpha P}{\pi}}$

Amplitude at depth $x$: $e^{-x/\delta}$ of the surface swing. Time lag: $\dfrac{x}{\delta}\cdot\dfrac{P}{2\pi}$

$P$ = 86 400 s for a day. Semi-infinite solid: a first estimate for a single thick layer.
:::

For dense concrete ($k$ 1.4, $\rho$ 2300, $c$ 880) $\alpha$ = 6.9 × 10⁻⁷ m²/s and $\delta$ = 138 mm. At 150 mm the swing is cut to 34 % and arrives 4.2 h late; at 200 mm, 23 % and 5.5 h. This is what [[thermal mass|thermal-mass]] does: it does not reduce the average heat flow, but it trims the peak and moves it into the evening, which is why a load calculation must follow time (Ch 18). The ratio of the inside swing to the outside swing is the wall's **[[decrement factor|decrement-factor]]**.

```ng-graph
id: ch04-heat-wave
title: How far the daily heat wave reaches
x: depth (mm) | 0 | 400
y: fraction of the surface swing | 0 | 1
curve: swing left | exp(-x/1000/sqrt(a*1e-7*86400/pi))
slider: a | $\alpha$ (×10⁻⁷ m²/s) | 1 | 15 | 0.1 | 6.9
preset: Dense concrete | a=6.9
preset: Aerated concrete block | a=2.2
note: Lower diffusivity damps the wave in a thinner layer.
```

```ng-numerical
id: ch04-decrement
title: Swing and lag at depth
question: A thick concrete layer has $\alpha$ = {{a}} × 10⁻⁷ m²/s. Find the fraction of the daily surface swing left at a depth of {{x}} mm.
var: a | 4 | 10 | 0.5
var: x | 50 | 300 | 25
let: d = sqrt(a*1e-7*86400/pi)
answer: exp(-x/1000/d)
unit: of the surface swing
dp: 3
tol: 2
step: $\delta = \sqrt{\alpha P/\pi} = {{d*1000:0}}$ mm
step: $e^{-x/\delta} =$ **{{exp(-x/1000/d):3}}**, arriving {{x/1000/d*24/(2*pi):1}} h late
```

```ng-mnemonic
id: ch04-biot-tenth
title: When one temperature will do
trick: **Bi below a tenth, one temperature is enough**
meaning: $Bi = hL/k < 0.1$: lumped body, one time constant. Above it the inside lags the surface: use the heat equation or the periodic solution.
prompt: When may a body be treated as having a single temperature?
```

**In one breath:** the Biot number says whether a body heats as one lump. In a thick wall the daily wave fades as $e^{-x/\delta}$ with $\delta = \sqrt{\alpha P/\pi}$, about 140 mm in concrete, and arrives hours late: thermal mass shifts and trims the peak but not the daily average.

## In the Gulf

**Codes count the bridges.** The UAE's National Green Building Regulation asks for an average external wall U-value of at most 0.48 W/m²K *including the block work and structural columns and beams*, a roof of at most 0.30 W/m²K and glazing of at most 2.2 W/m²K ([Ministry of Energy and Infrastructure, version 1.06, 2021](https://www.moei.gov.ae/assets/download/f872fbf7/Green%20building%20-%20EngV2.pdf.aspx)). Our worked wall, 0.52 clear and 0.75 with its columns, fails twice: the insulated field needs more thickness and the columns need to be wrapped.

**Cool roofs are written in.** The same regulation asks for an initial solar reflectance index of at least 78 on most of a flat roof (29 on steep ones). Our balance shows why: on a 46 °C day a dark roof runs at about 78 °C and a white one at 55 °C.

**The coast decides insulation.** On humid coastal nights dew points can pass 30 °C (Companion Ch 1). Size chilled-water insulation for the surface temperature at the highest dew point, not for heat gain, and check the cladding: bright aluminium halves the outer film. Seal every joint, because a vapour leak wets the insulation from inside, where no thickness helps.

**Sun, then dust.** The roof balance uses about 1000 W/m², a clear midday; dust and haze cut it but also scatter it. On condensers dust works the other way: a fouling film on a fin coil adds a resistance in series with the air film, and the condensing temperature rises until the coil is washed.

**District cooling lives on the approach.** Every degree of approach at an energy transfer station is a degree the network must run colder, or a building runs warmer. The rule $A = \dot Q/(U\cdot\text{approach})$ is the trade-off on one line ([HVAC Mastery Ch 38](#/hvac/hvac-mastery/ch-38)).

```ng-explain
id: ch04-why-cladding
prompt: In three lines, explain why a chilled-water pipe with bright aluminium cladding needs thicker insulation than one with a black jacket to stay dry.
lines: 3
```

**In one breath:** Gulf codes count bridges in the wall U-value and require reflective roofs; coastal dew points, not heat gain, size pipe insulation; and in district cooling every degree of approach is plate area traded against chiller energy.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the heat-transfer review (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, in this app as [Lesson 7: Heat and mass transfer](#/hvac/rac-iitkgp/ch-07) (CC BY-SA): conduction, convection, radiation and exchanger background.
- T.L. Bergman, A.S. Lavine, F.P. Incropera and D.P. DeWitt, *Fundamentals of Heat and Mass Transfer*, and Y.A. Çengel, *Heat and Mass Transfer*: the heat equation, cylinder resistance, Churchill–Chu, flat-plate and natural-convection correlations, ε-NTU, the periodic solution.
- V. Gnielinski, *Int. Chemical Engineering* 16 (1976): the tube correlation.
- S.W. Churchill and H.H.S. Chu, *Int. J. Heat Mass Transfer* 18 (1975): natural convection from a horizontal cylinder.
- W.H. McAdams, *Heat Transmission* (3rd ed., 1954): the wind-speed fit for outdoor surfaces.
- P. Berdahl and M. Martin, "Emissivity of clear skies", *Solar Energy* 32 (1984): sky emissivity from the dew point.
- ISO 10211: how thermal bridges are calculated in two and three dimensions.
- [UAE Ministry of Energy and Infrastructure, *National Green Building Regulation*, version 1.06 (2021)](https://www.moei.gov.ae/assets/download/f872fbf7/Green%20building%20-%20EngV2.pdf.aspx): U-value limits and roof SRI.
- [CoolProp](https://coolprop.org) (I.H. Bell et al.): water and air properties, computed by us.
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
