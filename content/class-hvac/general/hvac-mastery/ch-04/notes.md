# Ch 4 · Heat transfer for HVAC engineers

Every piece of HVAC equipment is a heat-transfer device with a motor attached. A cold-room wall keeps heat out; an evaporator coil lets it in fast; a condenser throws it away; insulation stops a suction line sweating. Ch 3 said heat moves only down a temperature difference. This chapter says **how fast**, and how to size the area that carries it. One equation, $Q = UA\,\Delta T$, sits behind every coil selection, panel thickness and "why is my head pressure high?" call.

:::tip You need from earlier
- $Q = \dot m c_p \Delta T$ and the steady-flow energy equation (Ch 1)
- Sensible and latent heat; boiling and condensing at constant temperature (Ch 2)
- Heat flows only from hot to cold; a finite ΔT costs COP (Ch 3)
- Logarithms, $e^x$ and simple integration (Class 11–12 Maths)
:::

## Three modes and Fourier's law

Heat travels in three ways. **Conduction** passes energy molecule to molecule inside a solid or still fluid: a wall, a tube, frost. **Convection** adds the bulk motion of a fluid that carries heat away: air over a coil, water in a tube. **Radiation** needs no medium: sun on a roof, a chilled ceiling cooling people.

Conduction follows **[[Fourier's law|fouriers-law]]**: heat flow is proportional to area and temperature gradient. For a flat layer of thickness L in steady state:

:::formula Fourier's law for a plane wall
$Q = kA\,\dfrac{T_1 - T_2}{L}$

Q in W, A in m², L in m, k in W/m K.
:::

The material property k is the **[[thermal conductivity|thermal-conductivity]]**. Metals conduct best, then non-metals and liquids, then gases and insulation (mostly trapped gas). Approximate W/m K: steel 50, ice 2.2, concrete 1.4, brick 0.7, water 0.6, glass wool 0.04. Trade unit: 1 BTU/h ft °F = 1.731 W/m K.

*Steady state* means temperatures do not change with time, so the same Q crosses every layer.

:::skeleton Worked example: a cold-room panel
**Given:** PUF panel, $L = 100$ mm, $k = 0.023$ W/m K, $A = 40$ m², faces at 32 °C and −20 °C.<br>
**To find:** heat gain through the panels.<br>
**Formula:** $Q = kA(T_1 - T_2)/L$ (1 mark)<br>
**Solution:** $Q = 0.023 \times 40 \times 52/0.1 = 478$ W (1 mark)<br>
**Answer:** $\boxed{Q \approx 478\ \text{W}}$, about 12 W per m² (1 mark)
:::

:::tip Frost is insulation
Ice conducts well, but frost is mostly air (about 0.1–0.5 W/m K). A frosted coil loses capacity fast; hence defrost cycles.
:::

```ng-fill
id: ch04-conductivities
title: Thermal conductivity worth knowing (approximate)
cols: Material | k (W/m K) | Where you meet it
row: Copper | [[about 390]] | refrigerant tubes
row: Aluminium | [[about 205]] | coil fins
row: PUF | [[about 0.023]] | [[cold-room panels]]
row: Still air | [[about 0.026]] | trapped inside every insulation
```

```ng-numerical
id: ch04-slab-conduction
title: Heat through a cold-room panel
question: A cold room has {{A}} m² of PUF panels ($k = 0.023$ W/m K), {{L}} mm thick. The outer faces are at {{to}} °C and the inner faces at {{ti}} °C. Find the heat gain.
var: A | 20 | 80 | 5
var: L | 60 | 200 | 20
var: to | 25 | 45 | 1
var: ti | -30 | 0 | 2
answer: 0.023*A*(to - ti)/(L/1000)
unit: W
dp: 0
step: $\Delta T = {{to}} - ({{ti}}) = {{to-ti}}$ K
step: $Q = \dfrac{kA\,\Delta T}{L} = \dfrac{0.023 \times {{A}} \times {{to-ti}}}{ {{L/1000:3}} } =$ **{{0.023*A*(to - ti)/(L/1000):0}} W**
```

**In one breath:** heat moves by conduction, convection and radiation. Fourier's law gives conduction through a flat layer, $Q = kA\,\Delta T/L$; metals conduct, trapped gas insulates.

## Thermal resistance and composite walls

Write Fourier's law as $Q = \Delta T/(L/kA)$ and it is Ohm's law: ΔT is the "voltage", Q the "current", $L/kA$ the **[[thermal resistance|thermal-resistance]]** in K/W. A fluid film at a surface has resistance $1/hA$ (h comes later).

:::formula Thermal resistances
Plane layer: $R = \dfrac{L}{kA}$

Surface film: $R = \dfrac{1}{hA}$

In series: $Q = \dfrac{T_o - T_i}{\sum R}$
:::

A cold-store wall is a chain: outdoor film, brick, insulation, indoor film. The same Q passes each, so the resistances add.

```ng-figure
id: ch04-composite-wall
title: A composite wall and its resistance chain
svg:
<svg viewBox="0 0 340 236" role="img" aria-label="Brick and insulation wall between hot outdoor air and a cold room; the temperature line falls a little across the air films and the brick and steeply across the insulation; below, four resistances in series" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="130" y="20" width="90" height="120" class="uf" opacity="0.18" stroke="none"/>
<rect x="70" y="20" width="60" height="120"/><rect x="130" y="20" width="90" height="120"/>
<path d="M70,50 L100,20 M70,80 L130,20 M70,110 L130,50 M70,140 L130,80 M100,140 L130,110" stroke-width="0.8"/>
<path d="M20,30 L70,34 L130,48 L220,120 L320,128" stroke="#E0B400" stroke-width="2.5"/>
<path d="M240,80 H294 M286,75 L294,80 L286,85"/>
<path d="M14,185 H40 M80,185 H105 M145,185 H175 M215,185 H245 M285,185 H326"/>
<rect x="40" y="178" width="40" height="14"/><rect x="105" y="178" width="40" height="14"/><rect x="175" y="178" width="40" height="14" class="u" stroke-width="2.5"/><rect x="245" y="178" width="40" height="14"/>
<circle cx="14" cy="185" r="3" fill="currentColor"/><circle cx="326" cy="185" r="3" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="22" y="22">40 °C</text><text x="282" y="148">−18 °C</text>
<text x="16" y="160">Outdoor</text><text x="86" y="160">Brick</text><text x="164" y="160">PUF</text><text x="236" y="162">Cold room</text>
<text x="300" y="84">Q</text>
<text x="8" y="174">T<tspan font-size="8" dy="3">o</tspan></text><text x="316" y="174">T<tspan font-size="8" dy="3">i</tspan></text>
<text x="60" y="216" text-anchor="middle">1/h<tspan font-size="8" dy="3">o</tspan><tspan dy="-3">A</tspan></text>
<text x="125" y="216" text-anchor="middle">L<tspan font-size="8" dy="3">1</tspan><tspan dy="-3">/k</tspan><tspan font-size="8" dy="3">1</tspan><tspan dy="-3">A</tspan></text>
<text x="195" y="216" text-anchor="middle">L<tspan font-size="8" dy="3">2</tspan><tspan dy="-3">/k</tspan><tspan font-size="8" dy="3">2</tspan><tspan dy="-3">A</tspan></text>
<text x="265" y="216" text-anchor="middle">1/h<tspan font-size="8" dy="3">i</tspan><tspan dy="-3">A</tspan></text>
</g>
</svg>
caption: Outdoor air film, brick, PUF and cold-room air film carry the same heat in series. The temperature drop across each layer is proportional to its resistance, so it falls steeply only across the insulation.
part: 100, 100 | Brick layer | $R = L_1/k_1A$: a small resistance, so a small temperature drop.
part: 175, 52 | Insulation (PUF) | The largest resistance; most of the 58 K difference is lost here.
part: 198, 102 | Temperature line | Its slope in each layer is $Q/kA$: steep where k is small.
part: 195, 185 | Resistance chain | Series resistances add: $\sum R = 1/h_oA + L_1/k_1A + L_2/k_2A + 1/h_iA$.
part: 252, 80 | Heat flow | The same Q crosses every layer in steady state.
```

```ng-draw
id: ch04-draw-composite-wall
title: Draw the composite wall with its temperature line and resistance chain
svg: ref: notes#ch04-composite-wall
time: 4
```

:::skeleton Worked example: a cold-store wall, per m²
**Given:** brick 230 mm ($k = 0.7$), PUF 75 mm ($k = 0.025$); $h_o = 20$, $h_i = 8$ W/m² K; outdoor 40 °C, store −18 °C; $A = 1$ m².<br>
**To find:** heat flux, U and the brick–PUF interface temperature.<br>
**Formula:** $q = \Delta T/\sum R$; $U = 1/\sum R$ (1 mark)<br>
**Solution:** $\sum R = 0.050 + 0.329 + 3.000 + 0.125 = 3.504$ m² K/W (1 mark)<br>
$q = 58/3.504 = 16.6$ W/m²; $U = 0.285$ W/m² K; interface $= 40 - 16.6(0.050 + 0.329) = 33.7$ °C (1 mark)<br>
**Answer:** $\boxed{q \approx 16.6\ \text{W/m}^2,\ U \approx 0.285\ \text{W/m}^2\text{K}}$
:::

The PUF carries 86 % of the resistance: doubling the brick hardly helps; 25 mm more PUF cuts the load by almost a third. Trade R-values: R-1 (ft² °F h/BTU) = 0.176 m² K/W, so this wall is about R-20.

```ng-numerical
id: ch04-composite-flux
title: Heat flux through a cold-store wall
question: A wall has 230 mm brick ($k = 0.7$) and {{x}} mm PUF ($k = 0.025$), with $h_o = 20$ and $h_i = 8$ W/m² K. Outdoor air is at {{to}} °C and the store at {{ti}} °C. Find the heat flux.
var: x | 50 | 150 | 25
var: to | 35 | 45 | 1
var: ti | -25 | -10 | 1
let: R = 0.05 + 0.23/0.7 + x/1000/0.025 + 0.125
answer: (to - ti)/R
unit: W/m²
dp: 1
step: $\sum R = 0.050 + 0.329 + {{x/1000/0.025:3}} + 0.125 = {{R:3}}$ m² K/W
step: $q = \dfrac{ {{to-ti}} }{ {{R:3}} } =$ **{{(to - ti)/R:1}} W/m²**
```

**In one breath:** treat each layer and each surface film as a resistance ($L/kA$ or $1/hA$); in series they add and $Q = \Delta T/\sum R$. The biggest resistance takes the biggest temperature drop.

## Cylinders: pipes and insulation

Pipes and tubes are cylinders. Heat flows radially through an area that grows with radius, so the resistance is not $L/kA$.

:::formula Conduction through a cylindrical wall
$Q = \dfrac{2\pi kL\,(T_1 - T_2)}{\ln(r_2/r_1)}$

$R_\text{cyl} = \dfrac{\ln(r_2/r_1)}{2\pi kL}$
:::

An insulated tube, fluid inside and air outside, is again a series chain.

```ng-figure
id: ch04-insulated-pipe
title: An insulated pipe and its resistance chain
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="Cross-section of a tube carrying fluid, wrapped in thick insulation, with radii r1, r2, r3 marked; on the right a vertical chain of four resistances from fluid to outside air" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="90" cy="100" r="72" class="uf" opacity="0.18" stroke="none"/><circle cx="90" cy="100" r="72"/>
<circle cx="90" cy="100" r="32" fill="currentColor" opacity="0.25" stroke="none"/><circle cx="90" cy="100" r="32"/>
<circle cx="90" cy="100" r="22" fill="#E0B400" opacity="0.4" stroke="none"/><circle cx="90" cy="100" r="22"/>
<circle cx="90" cy="100" r="50" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M90,100 H18 M68,96 V104 M58,96 V104 M18,96 V104"/>
<path d="M205,14 V24 M205,48 V66 M205,90 V108 M205,132 V150 M205,174 V186"/>
<rect x="198" y="24" width="14" height="24"/><rect x="198" y="66" width="14" height="24"/><rect x="198" y="108" width="14" height="24" class="u" stroke-width="2.5"/><rect x="198" y="150" width="14" height="24"/>
<circle cx="205" cy="14" r="3" fill="currentColor"/><circle cx="205" cy="186" r="3" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="68" y="120" text-anchor="middle">r<tspan font-size="8" dy="3">1</tspan></text>
<text x="56" y="90" text-anchor="middle">r<tspan font-size="8" dy="3">2</tspan></text>
<text x="26" y="120" text-anchor="middle">r<tspan font-size="8" dy="3">3</tspan></text>
<text x="183" y="18">T<tspan font-size="8" dy="3">i</tspan></text><text x="179" y="190">T<tspan font-size="8" dy="3">∞</tspan></text>
<text x="226" y="40">1/(h<tspan font-size="8" dy="3">i</tspan><tspan dy="-3">A</tspan><tspan font-size="8" dy="3">i</tspan><tspan dy="-3">)</tspan></text>
<text x="226" y="82">ln(r<tspan font-size="8" dy="3">2</tspan><tspan dy="-3">/r</tspan><tspan font-size="8" dy="3">1</tspan><tspan dy="-3">)/(2πk</tspan><tspan font-size="8" dy="3">1</tspan><tspan dy="-3">L)</tspan></text>
<text x="226" y="124">ln(r<tspan font-size="8" dy="3">3</tspan><tspan dy="-3">/r</tspan><tspan font-size="8" dy="3">2</tspan><tspan dy="-3">)/(2πk</tspan><tspan font-size="8" dy="3">2</tspan><tspan dy="-3">L)</tspan></text>
<text x="226" y="166">1/(h<tspan font-size="8" dy="3">o</tspan><tspan dy="-3">A</tspan><tspan font-size="8" dy="3">o</tspan><tspan dy="-3">)</tspan></text>
</g>
</svg>
caption: Fluid inside radius $r_1$, tube wall to $r_2$, insulation to $r_3$. The dashed circle is the thin shell used in the derivation. Inside film, tube wall, insulation and outside film are in series.
part: 104, 96 | Fluid at $T_i$ | Inside film resistance $1/h_iA_i$; usually small for a liquid or boiling refrigerant.
part: 112, 122 | Tube wall | $\ln(r_2/r_1)/2\pi k_1L$: tiny for copper, so it is often ignored.
part: 130, 60 | Insulation | The resistance that matters: $\ln(r_3/r_2)/2\pi k_2L$.
part: 168, 34 | Outside air at $T_\infty$ | Outside film $1/h_oA_o$, with $A_o = 2\pi r_3L$: it shrinks as the insulation gets thicker.
part: 205, 120 | Insulation in the chain | Same series rule as a flat wall: $Q = (T_\infty - T_i)/\sum R$.
```

:::skeleton Worked example: heat gain to a suction line
**Given:** tube OD 28 mm ($r_2 = 14$ mm); elastomeric insulation 19 mm, $k = 0.035$ W/m K, so $r_3 = 33$ mm; $h_o = 9$ W/m² K; refrigerant 5 °C, air 32 °C. Ignore the inside film and the copper.<br>
**To find:** heat gain per metre and the outer surface temperature.<br>
**Formula:** $Q/L = \Delta T\Big/\left[\dfrac{\ln(r_3/r_2)}{2\pi k} + \dfrac{1}{2\pi r_3 h_o}\right]$ (1 mark)<br>
**Solution:** $R_\text{ins} = \ln(33/14)/(2\pi \times 0.035) = 3.899$; $R_o = 1/(2\pi \times 0.033 \times 9) = 0.536$ K m/W (1 mark)<br>
$Q/L = 27/4.435 = 6.09$ W/m; surface $= 32 - 6.09 \times 0.536 = 28.7$ °C (1 mark)<br>
**Answer:** $\boxed{Q/L \approx 6.1\ \text{W/m},\ T_s \approx 28.7\ °\text{C}}$ (bare tube: about 21 W/m)
:::

:::tip On site
On cold lines the surface temperature, not the heat gain, usually sets the thickness. Below the room's dew point the insulation sweats and drips. At 28.7 °C this line is safe where the dew point is near 24 °C.
:::

```ng-derive
id: ch04-derive-cylinder
title: Derive radial conduction through a cylinder wall
prompt: A tube of length L has inner radius $r_1$ at $T_1$ and outer radius $r_2$ at $T_2$. Using Fourier's law on a thin shell at radius r, derive $Q = 2\pi kL(T_1 - T_2)/\ln(r_2/r_1)$ and write the thermal resistance.
time: 6
check: Thin shell at radius r, area $2\pi rL$ | 1
check: Fourier: $Q = -k(2\pi rL)\,\dfrac{dT}{dr}$, with Q the same at every r in steady state | 1
check: Separate: $Q\,\dfrac{dr}{r} = -2\pi kL\,dT$ | 1
check: Integrate $r_1 \to r_2$, $T_1 \to T_2$: $Q\ln(r_2/r_1) = 2\pi kL(T_1 - T_2)$ | 1
check: $Q = 2\pi kL(T_1 - T_2)/\ln(r_2/r_1)$; $R = \ln(r_2/r_1)/2\pi kL$ | 1
```

```ng-numerical
id: ch04-pipe-heat-gain
title: Heat gain to an insulated suction line
question: A 28 mm OD suction line carries refrigerant at {{tr}} °C through a plant room at {{ta}} °C. It has {{th}} mm of insulation ($k = 0.035$ W/m K) and $h_o = 9$ W/m² K. Ignoring the inside film and the tube wall, find the heat gain per metre.
var: th | 9 | 32 | 1
var: tr | 0 | 10 | 1
var: ta | 28 | 40 | 1
let: r3 = (14 + th)/1000
let: R = ln(r3/0.014)/(2*pi*0.035) + 1/(2*pi*r3*9)
answer: (ta - tr)/R
unit: W/m
dp: 2
step: $r_3 = {{14+th}}$ mm; $\sum R = \dfrac{\ln({{(14+th)/14:3}})}{2\pi(0.035)} + \dfrac{1}{2\pi({{r3:3}})(9)} = {{R:3}}$ K m/W
step: $Q/L = \dfrac{ {{ta-tr}} }{ {{R:3}} } =$ **{{(ta - tr)/R:2}} W/m**
```

**In one breath:** a cylindrical layer has $R = \ln(r_2/r_1)/2\pi kL$, found by integrating Fourier's law over thin shells. Pipe layers and films add in series; on cold lines the outer surface must stay above the dew point.

## The critical radius of insulation

Insulating a thin wire can *increase* its heat loss. Insulation raises conduction resistance but enlarges the outer surface, lowering the film resistance $1/(2\pi r h_o L)$. At small radii the second effect wins; total resistance is least, and heat flow greatest, at the **[[critical radius of insulation|critical-radius-of-insulation]]**.

:::formula Critical radius of insulation
Cylinder: $r_c = \dfrac{k}{h_o}$

Sphere: $r_c = \dfrac{2k}{h_o}$
:::

Easy use first. PVC on a cable, $k = 0.16$, still air $h_o = 10$: $r_c = 16$ mm, so a 3 mm cable loses more heat as insulation is added up to 16 mm. Foam on a refrigerant line, $k = 0.035$, $h_o = 9$: $r_c = 3.9$ mm, smaller than any tube, so insulation always helps.

```ng-mnemonic
id: ch04-k-over-h
title: Critical radius
trick: "**k over h for a pipe, twice that for a ball**"
meaning: Cylinder: $r_c = k/h_o$. Sphere: $r_c = 2k/h_o$.
meaning: Below $r_c$ insulation *raises* the heat flow; above it, insulation cuts it.
prompt: What is the critical radius of insulation for a cylinder?
```

```ng-graph
id: ch04-critical-radius-graph
title: Heat flow from an insulated wire against outer radius
x: outer radius of insulation (mm) | 5 | 40
y: heat flow (W per m length) | 0 | 50
curve: heat flow | 2*pi*50/(ln(x/rb)/k + 1000/(h*x))
slider: k | insulation $k$ (W/m K) | 0.03 | 0.3 | 0.01 | 0.16
slider: h | outside $h_o$ (W/m² K) | 5 | 20 | 1 | 10
slider: rb | bare radius (mm) | 2 | 5 | 0.5 | 3
preset: PVC on a cable | k=0.16, h=10, rb=3
preset: Foam on a tube | k=0.035, h=9, rb=5
note: Temperature difference fixed at 50 K. With PVC the curve peaks near $r = k/h = 16$ mm; with foam it only falls, because $r_c$ is below the bare radius.
```

```ng-derive
id: ch04-derive-critical-radius
title: Derive the critical radius for a cylinder
prompt: For a tube of outer radius $r_1$ covered with insulation of conductivity k to radius r, with outside coefficient $h_o$, show that the heat flow is greatest when $r = k/h_o$.
time: 5
check: $R_\text{total} = \dfrac{\ln(r/r_1)}{2\pi kL} + \dfrac{1}{2\pi rLh_o}$ | 1
check: $\dfrac{dR}{dr} = \dfrac{1}{2\pi kLr} - \dfrac{1}{2\pi r^2Lh_o} = 0$ | 1
check: Solve: $r_c = k/h_o$ | 1
check: $d^2R/dr^2 > 0$ there, so R is least and Q is greatest | 1
```

```ng-numerical
id: ch04-critical-radius
title: Critical radius for a given insulation
question: Insulation with $k = {{k}}$ W/m K is put on a tube in air with $h_o = {{h}}$ W/m² K. Find the critical radius in mm.
var: k | 0.03 | 0.25 | 0.01
var: h | 5 | 25 | 1
answer: 1000*k/h
unit: mm
dp: 1
step: $r_c = \dfrac{k}{h_o} = \dfrac{ {{k}} }{ {{h}} }$ m
step: $r_c =$ **{{1000*k/h:1}} mm**; a tube smaller than this loses *more* heat at first as insulation is added
```

**In one breath:** insulation on a small cylinder raises conduction resistance but enlarges the surface; the heat flow peaks at $r_c = k/h_o$. Refrigerant tubes are already bigger than $r_c$, so insulating them always helps.

## Convection and the film coefficient

When fluid flows past a surface, a thin slow layer at the wall, the **[[boundary layer|boundary-layer]]**, conducts heat across; beyond it the moving fluid sweeps it away. Newton bundled all of this into one number, the **[[heat transfer coefficient|heat-transfer-coefficient]]** h.

:::formula Newton's law of cooling
$Q = hA\,(T_s - T_\infty)$

h = film coefficient, W/m² K
:::

h is not a fluid property: it depends on velocity, viscosity, density, $c_p$, k, geometry, surface and whether flow is laminar or turbulent. Two families:

- **[[Natural convection|natural-convection]]**: warm fluid rises because it is lighter. Fridge condensers, gravity coils, chilled ceilings.
- **[[Forced convection|forced-convection]]**: a fan or pump drives the fluid. Fan-coils, air-cooled condensers, chiller tubes.

```ng-compare
id: ch04-natural-vs-forced
title: Natural vs forced convection
cols: Natural | Forced
row: Moved by | buoyancy | fan or pump
row: Air h (W/m² K) | 2–25 | 25–250
row: Example | fridge back condenser | fan-coil unit
row: Numbers | Gr, Pr | Re, Pr
```

On a coil the air side has by far the smallest h, so it controls the design.

:::tip Use the right ΔT
In $Q = hA\Delta T$, ΔT is surface minus fluid. Fluid-to-fluid across a wall needs U (two sections on).
:::

```ng-fill
id: ch04-h-ranges
title: Typical film coefficients (approximate)
cols: Situation | h (W/m² K)
row: Air, natural convection | [[2–25]]
row: Air, forced over a coil | [[25–250]]
row: Water, forced in a tube | [[500–10 000]]
row: Boiling or condensing refrigerant | [[1 000–10 000]]
```

```ng-numerical
id: ch04-newton-cooling
title: Convective cooling from a chilled ceiling
question: A chilled ceiling of {{A}} m² is held at {{ts}} °C in a room whose air is at {{ta}} °C. Taking $h = {{h}}$ W/m² K for natural convection, find the convective cooling.
var: A | 5 | 30 | 1
var: ts | 15 | 19 | 1
var: ta | 24 | 27 | 1
var: h | 5 | 10 | 0.5
answer: h*A*(ta - ts)
unit: W
dp: 0
step: $\Delta T = {{ta}} - {{ts}} = {{ta-ts}}$ K
step: $Q = hA\Delta T = {{h}} \times {{A}} \times {{ta-ts}} =$ **{{h*A*(ta - ts):0}} W**
```

**In one breath:** convection is $Q = hA(T_s - T_\infty)$; h depends on the flow, not just the fluid. Forced beats natural, liquids beat gases, and phase change beats both; the air side is almost always the weak link.

## Dimensionless numbers and the Dittus–Boelter correlation

Engineers group the variables into dimensionless numbers and fit one curve through experiments.

:::formula The four numbers
$Re = \dfrac{\rho VD}{\mu}$ (inertia ÷ viscous)

$Pr = \dfrac{\mu c_p}{k} = \dfrac{\nu}{\alpha}$ (momentum ÷ heat diffusion)

$Nu = \dfrac{hD}{k}$ (convection ÷ conduction)

$Gr = \dfrac{g\beta\,\Delta T\,L^3}{\nu^2}$ (buoyancy ÷ viscous)
:::

The **[[Reynolds number|reynolds-number]]** separates laminar (below about 2300 in a tube) from turbulent (above about 10 000). The **[[Prandtl number|prandtl-number]]** belongs to the fluid: about 0.7 for air, 5–7 for water. The **[[Nusselt number|nusselt-number]]** gives h, since $h = Nu\,k/D$. The **[[Grashof number|grashof-number]]** replaces Re in natural convection ($\beta = 1/T$ for a gas). Forced: $Nu = f(Re, Pr)$; natural: $Nu = f(Gr, Pr)$.

```ng-mnemonic
id: ch04-rush-gravity
title: Which number does what?
trick: "**Re** = Rush, **Gr** = Gravity, **Pr** = Property, **Nu** = the Number you need"
meaning: Re: how hard the fluid is pushed (forced). Gr: how hard buoyancy lifts it (natural).
meaning: Pr: fluid only. Nu: gives h, because $h = Nu\,k/D$.
prompt: Which dimensionless number replaces the Reynolds number in natural convection?
```

:::formula Dittus–Boelter (turbulent flow in tubes)
$Nu = 0.023\,Re^{0.8}\,Pr^{n}$

$n = 0.4$ if the fluid is heated, $0.3$ if cooled.

Valid for $Re > 10\,000$, $0.7 < Pr < 160$, $L/D > 10$.
:::

Laminar tube flow has $Nu = 3.66$ (constant wall temperature) or 4.36 (constant flux). Use properties at the **[[bulk temperature|bulk-temperature]]** ("mixing-cup" mean) inside tubes and at the **[[film temperature|film-temperature]]** $(T_s + T_\infty)/2$ over surfaces.

:::skeleton Worked example: water in a condenser tube
**Given:** water at about 30 °C ($\rho = 995.7$, $\mu = 7.98 \times 10^{-4}$ Pa s, $k = 0.615$ W/m K, $Pr = 5.42$), $V = 2$ m/s, $D = 16$ mm; water is heated.<br>
**To find:** h on the water side.<br>
**Formula:** $Re = \rho VD/\mu$; $Nu = 0.023Re^{0.8}Pr^{0.4}$; $h = Nu\,k/D$ (1 mark)<br>
**Solution:** $Re = 995.7 \times 2 \times 0.016/7.98 \times 10^{-4} = 39\,900$, turbulent; $Nu = 0.023 \times 4\,800 \times 1.966 = 217$ (1 mark)<br>
$h = 217 \times 0.615/0.016 = 8\,340$ W/m² K (1 mark)<br>
**Answer:** $\boxed{h \approx 8\,300\ \text{W/m}^2\text{K}}$
:::

As $h \propto V^{0.8}$, halving the water velocity cuts h by about 43 %; condensers are designed for 1.5–3 m/s.

```ng-numerical
id: ch04-dittus-boelter
title: Water-side coefficient in a tube
question: Water at about 30 °C ($\rho = 995.7$ kg/m³, $\mu = 7.98 \times 10^{-4}$ Pa s, $k = 0.615$ W/m K, $Pr = 5.42$) flows at {{V}} m/s in a tube of {{D}} mm bore and is being heated. Find h.
var: V | 1.0 | 3.0 | 0.25
var: D | 12 | 25 | 1
let: Re = 995.7*V*(D/1000)/0.000798
let: Nu = 0.023*Re^0.8*5.42^0.4
answer: Nu*0.615/(D/1000)
unit: W/m² K
dp: 0
tol: 3
step: $Re = \dfrac{995.7 \times {{V}} \times {{D/1000:3}}}{7.98\times10^{-4}} = {{Re:0}}$ (turbulent)
step: $Nu = 0.023({{Re:0}})^{0.8}(5.42)^{0.4} = {{Nu:1}}$
step: $h = \dfrac{Nu\,k}{D} =$ **{{Nu*0.615/(D/1000):0}} W/m² K**
```

**In one breath:** Re, Pr, Nu and Gr compress convection into one curve; $h = Nu\,k/D$. For turbulent tube flow use Dittus–Boelter, $Nu = 0.023Re^{0.8}Pr^{n}$, with bulk properties.

## The overall heat transfer coefficient and fouling

In a condenser tube, heat crosses several resistances in series from refrigerant to water. We fold them into the **[[overall heat transfer coefficient|overall-heat-transfer-coefficient]]** U, with $Q = UA\,\Delta T$ and ΔT between the two fluids.

```ng-steps
id: ch04-tube-heat-path
title: How heat crosses a condenser tube wall
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="Layers from condensing refrigerant vapour through a condensate film, copper wall, scale and water film to the bulk water, with the temperature falling across each" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="80" y="34" width="16" height="96"/><rect x="96" y="34" width="34" height="96"/><rect x="130" y="34" width="8" height="96"/><rect x="138" y="34" width="32" height="96"/>
<path d="M10,34 H330 M10,130 H330" stroke-width="0.8" stroke-dasharray="2 3"/>
<g fill="currentColor" stroke="none"><text x="12" y="24">vapour, 40 °C</text><text x="196" y="24">bulk water, 32 °C</text></g>
<g data-step="1"><rect x="80" y="34" width="16" height="96" class="uf" opacity="0.4" stroke="none"/><path d="M88,130 V140"/><text x="88" y="154" text-anchor="middle" fill="currentColor" stroke="none">1/h<tspan font-size="8" dy="3">o</tspan></text></g>
<g data-step="2"><rect x="96" y="34" width="34" height="96" fill="currentColor" opacity="0.2" stroke="none"/><path d="M113,130 V158"/><text x="113" y="172" text-anchor="middle" fill="currentColor" stroke="none">t/k</text></g>
<g data-step="3"><rect x="130" y="34" width="8" height="96" fill="currentColor" opacity="0.6" stroke="none"/><path d="M134,130 V140"/><text x="134" y="154" text-anchor="middle" fill="currentColor" stroke="none">R<tspan font-size="8" dy="3">f</tspan></text></g>
<g data-step="4"><rect x="138" y="34" width="32" height="96" class="uf" opacity="0.2" stroke="none"/><path d="M158,130 V158"/><text x="158" y="172" text-anchor="middle" fill="currentColor" stroke="none">1/h<tspan font-size="8" dy="3">i</tspan></text></g>
<g data-step="5"><path d="M10,44 H80 L96,74 L130,78 L138,86 L170,112 H330" stroke="#E0B400" stroke-width="2.5"/><text x="200" y="100" fill="currentColor" stroke="none">1/U = sum of all four</text></g>
</svg>
step: **Condensate film.** Vapour condenses on the cold tube and drains as a thin liquid film; its resistance is $1/h_o$.
step: **Copper wall.** Conduction through the tube, $t/k$: tiny, because copper conducts so well.
step: **Fouling.** Scale, silt or biofilm on the water side adds a resistance $R_f$ that grows with time.
step: **Water film.** Convection into the flowing water, $1/h_i$, set by velocity (Dittus–Boelter).
step: **All in series.** The temperature drops a little across each layer; $1/U$ is the sum, and the biggest term controls U.
```

For a thin wall the areas are nearly equal; for a thick tube, refer every term to one area, usually the outside.

:::formula Overall coefficient, thin wall
$\dfrac{1}{U} = \dfrac{1}{h_o} + R_{f} + \dfrac{t}{k} + \dfrac{1}{h_i}$
:::

:::formula Overall coefficient on the outside area of a tube
$\dfrac{1}{U_o} = \dfrac{r_o}{r_i h_i} + \dfrac{r_o R_{fi}}{r_i} + \dfrac{r_o\ln(r_o/r_i)}{k} + R_{fo} + \dfrac{1}{h_o}$
:::

The **[[fouling factor|fouling-factor]]** $R_f$ (m² K/W) is the resistance of deposits: scale, rust, silt, oil, biofilm. Designers add an allowance and clean tubes in service.

:::skeleton Worked example: U for a condenser tube
**Given:** $h_o = 2500$ (condensing refrigerant), $h_i = 8000$ (water) W/m² K; copper wall 0.9 mm, $k = 385$ W/m K; $R_f = 0.000044$ m² K/W on the water side. Treat the wall as thin.<br>
**To find:** U, fouled and clean.<br>
**Formula:** $1/U = 1/h_o + R_f + t/k + 1/h_i$ (1 mark)<br>
**Solution:** $1/U = 0.000400 + 0.000044 + 0.0000023 + 0.000125 = 0.000571$ m² K/W (1 mark)<br>
**Answer:** $\boxed{U \approx 1750\ \text{W/m}^2\text{K}}$; clean, $U = 1900$: the allowance costs about 8 % (1 mark)
:::

The refrigerant film is 70 % of the total, the copper under 0.5 %: to raise U, attack the largest resistance. Trade unit: 1 BTU/h ft² °F = 5.678 W/m² K.

:::tip On site
Chiller selection sheets state their fouling allowance, typically 0.0001 h ft² °F/BTU (about 0.000018 m² K/W) evaporator and 0.00025 (about 0.000044) condenser. A zero-fouling rating flatters the machine; compare offers at the standard allowance.
:::

```ng-numerical
id: ch04-overall-u
title: Overall coefficient of a thin tube
question: A thin copper tube (0.9 mm, $k = 385$ W/m K) has $h_o = {{ho}}$ W/m² K outside and $h_i = {{hi}}$ W/m² K inside, with a fouling allowance of 0.000044 m² K/W. Find U.
var: ho | 1500 | 4000 | 100
var: hi | 4000 | 12000 | 500
let: S = 1/ho + 0.000044 + 0.0009/385 + 1/hi
answer: 1/S
unit: W/m² K
dp: 0
step: $\dfrac{1}{U} = \dfrac{1}{ {{ho}} } + 0.000044 + 0.0000023 + \dfrac{1}{ {{hi}} } = {{S*1000000:1}}\times10^{-6}$
step: $U =$ **{{1/S:0}} W/m² K**
```

**In one breath:** U folds every film, wall and fouling resistance into one number, $1/U = \sum$ resistances, and $Q = UA\Delta T$. The largest resistance controls U, and fouling quietly grows it in service.

## Radiation

Every surface emits radiation. A perfect emitter, a **[[black body|black-body]]**, emits $\sigma T^4$ per m² ($\sigma = 5.67 \times 10^{-8}$ W/m² K⁴, T in kelvin). Real surfaces emit the fraction ε, their **[[emissivity|emissivity]]**: about 0.9 for paint, plaster, brick, glass; 0.03–0.1 for aluminium foil.

:::formula Stefan–Boltzmann law
Black body: $E_b = \sigma T^4$

Small grey surface in large surroundings:

$Q = \varepsilon\sigma A\,(T_s^4 - T_\text{sur}^4)$
:::

For small differences, linearise it into a coefficient that adds to h.

:::formula Radiation coefficient
$h_r \approx 4\varepsilon\sigma T_m^3$

$T_m$ = mean of the two temperatures, K
:::

Near room temperature $h_r \approx 5$ W/m² K, as big as natural convection: why a cold window chills you and chilled ceilings work.

:::skeleton Worked example: radiant cooling from a chilled ceiling
**Given:** ceiling panel at 16 °C, ε = 0.9; room surfaces at 26 °C; $A = 1$ m².<br>
**To find:** radiant heat exchange and $h_r$.<br>
**Formula:** $Q = \varepsilon\sigma A(T_\text{sur}^4 - T_s^4)$ (1 mark)<br>
**Solution:** $Q = 0.9 \times 5.67\times10^{-8}(299.15^4 - 289.15^4) = 52.0$ W (1 mark)<br>
**Answer:** $\boxed{Q \approx 52\ \text{W/m}^2}$; $h_r = 4(0.9)(5.67\times10^{-8})(294.15)^3 = 5.2$ W/m² K (1 mark)
:::

:::tip Kelvin to the fourth power
$T^4$ needs kelvin; $(26^4 - 16^4)$ in °C is about 30 times too small.
:::

Low-ε foil on duct wrap or under a roof cuts radiant gain about tenfold.

```ng-numerical
id: ch04-radiation-exchange
title: Radiant exchange with room surfaces
question: A 1 m² panel at {{ts}} °C with emissivity {{eps}} faces room surfaces at {{tr}} °C. Find the net radiant heat it absorbs.
var: eps | 0.80 | 0.95 | 0.05
var: ts | 14 | 20 | 1
var: tr | 24 | 30 | 1
answer: eps*5.67e-8*((tr + 273.15)^4 - (ts + 273.15)^4)
unit: W
dp: 1
step: $T_\text{sur} = {{tr+273.15:2}}$ K, $T_s = {{ts+273.15:2}}$ K
step: $Q = {{eps}} \times 5.67\times10^{-8}\,(T_\text{sur}^4 - T_s^4) =$ **{{eps*5.67e-8*((tr + 273.15)^4 - (ts + 273.15)^4):1}} W**
```

**In one breath:** radiation goes as $\varepsilon\sigma T^4$ with T in kelvin; a small surface exchanges $\varepsilon\sigma A(T_s^4 - T_\text{sur}^4)$. Near room temperature $h_r \approx 5$ W/m² K, so radiation matters as much as natural convection.

## Heat exchangers and the LMTD

Along an exchanger the fluid-to-fluid ΔT changes, so $Q = UA\,\Delta T$ needs the right average. In **parallel flow** both fluids enter at one end and converge; in **[[counterflow|counterflow]]** they enter at opposite ends and the gap stays more even.

```ng-figure
id: ch04-hx-profiles
title: Temperature along parallel-flow and counterflow exchangers
svg:
<svg viewBox="0 0 340 214" role="img" aria-label="Two graphs of temperature against length. Parallel flow: hot falls and cold rises, the gap closing towards the outlet. Counterflow: cold enters at the far end, the gap stays nearly even and cold can leave hotter than hot leaves" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,14 V180 H160"/><path d="M26,22 L30,14 L34,22"/><path d="M152,176 L160,180 L152,184"/>
<path d="M200,14 V180 H330"/><path d="M196,22 L200,14 L204,22"/><path d="M322,176 L330,180 L322,184"/>
<path d="M40,30 Q70,72 150,86" stroke="#E0B400" stroke-width="2.5"/><path d="M40,166 Q70,124 150,110" class="u" stroke-width="2.5"/>
<path d="M144,81 L150,86 L143,89" stroke="#E0B400" stroke-width="2"/><path d="M143,107 L150,110 L144,115" class="u" stroke-width="2"/>
<path d="M40,34 V162 M150,89 V107" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M210,30 Q262,62 320,98" stroke="#E0B400" stroke-width="2.5"/><path d="M320,166 Q262,128 210,78" class="u" stroke-width="2.5"/>
<path d="M313,92 L320,98 L312,100" stroke="#E0B400" stroke-width="2"/><path d="M216,79 L210,78 L214,85" class="u" stroke-width="2"/>
<path d="M210,33 V75 M320,101 V163" stroke-dasharray="3 3" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="12" y="22">T</text><text x="182" y="22">T</text>
<text x="44" y="104">ΔT<tspan font-size="8" dy="3">1</tspan></text><text x="124" y="102">ΔT<tspan font-size="8" dy="3">2</tspan></text>
<text x="214" y="58">ΔT<tspan font-size="8" dy="3">1</tspan></text><text x="294" y="138">ΔT<tspan font-size="8" dy="3">2</tspan></text>
<text x="154" y="76">hot</text><text x="154" y="128">cold</text>
<text x="104" y="196">length</text><text x="274" y="196">length</text>
<text x="40" y="211">Parallel flow</text><text x="220" y="211">Counterflow</text>
</g>
</svg>
caption: Hot stream (yellow) and cold stream (unit colour). ΔT₁ and ΔT₂ are the temperature differences at the two **ends** of the exchanger. In counterflow the cold fluid can leave hotter than the hot fluid leaves.
part: 84, 64 | Hot stream, parallel flow | Falls fast at first, then slowly as the gap closes.
part: 84, 140 | Cold stream, parallel flow | Can never leave hotter than the hot stream leaves.
part: 260, 58 | Hot stream, counterflow | Meets the cold fluid's outlet first, where the cold fluid is warmest.
part: 236, 106 | Cold outlet, counterflow | Leaves hotter than the hot outlet: a temperature cross, possible only in counterflow.
```

```ng-draw
id: ch04-draw-hx-profiles
title: Draw the parallel-flow and counterflow temperature profiles
svg: ref: notes#ch04-hx-profiles
time: 4
```

The right average is the **[[log mean temperature difference|log-mean-temperature-difference]]**.

:::formula Log mean temperature difference
$\Delta T_\text{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$

$Q = UA\,\Delta T_\text{lm}$
:::

```ng-mnemonic
id: ch04-log-of-the-ends
title: Which ΔTs go into the LMTD?
trick: "**Log of the ends**"
meaning: $\Delta T_1$ and $\Delta T_2$ are hot minus cold at **each end** of the exchanger, never one fluid's inlet minus its outlet.
meaning: The formula is the same for parallel and counterflow; only the ends change.
prompt: Which two temperature differences go into the LMTD?
```

Easy use first. Oil 80 → 50 °C, water 20 → 40 °C. Counterflow ends: 40 and 30 K, LMTD 34.8 K. Parallel ends: 60 and 10 K, LMTD 27.9 K. Counterflow needs 20 % less area.

When one fluid changes phase its temperature is fixed and direction no longer matters. In an evaporator, $\Delta T_\text{lm} = (T_{a1} - T_{a2})/\ln[(T_{a1} - T_e)/(T_{a2} - T_e)]$; the air cools most across the first row.

:::skeleton Worked example: area of a water-cooled condenser
**Given:** $Q = 100$ kW; refrigerant condenses at 40 °C; water 30 → 35 °C; $U = 1000$ W/m² K.<br>
**To find:** LMTD, area, and the error if the arithmetic mean is used.<br>
**Formula:** $\Delta T_\text{lm} = (\Delta T_1 - \Delta T_2)/\ln(\Delta T_1/\Delta T_2)$; $A = Q/U\Delta T_\text{lm}$ (1 mark)<br>
**Solution:** ends $40 - 30 = 10$ K and $40 - 35 = 5$ K; $\Delta T_\text{lm} = 5/\ln 2 = 7.21$ K (1 mark)<br>
$A = 100\,000/(1000 \times 7.21) = 13.9$ m²; arithmetic mean 7.5 K gives 13.3 m², 4 % too small (1 mark)<br>
**Answer:** $\boxed{A \approx 13.9\ \text{m}^2}$; water flow $= 100/(4.186 \times 5) = 4.78$ kg/s
:::

:::tip Arithmetic mean undersizes
The arithmetic mean $(\Delta T_1 + \Delta T_2)/2$ always exceeds the LMTD, so it undersizes; the two agree within 1 % only if $\Delta T_1/\Delta T_2 < 1.5$.
:::

```ng-derive
id: ch04-derive-lmtd
title: Derive the LMTD for a parallel-flow exchanger
prompt: For a parallel-flow exchanger with constant U and heat capacity rates $C_h$, $C_c$, derive $Q = UA\,\Delta T_\text{lm}$ with $\Delta T_\text{lm} = (\Delta T_1 - \Delta T_2)/\ln(\Delta T_1/\Delta T_2)$.
time: 8
check: Element dA: $dQ = U\,dA\,(T_h - T_c)$ and $dQ = -C_h\,dT_h = C_c\,dT_c$ | 1
check: $d(\Delta T) = dT_h - dT_c = -dQ\left(\dfrac{1}{C_h} + \dfrac{1}{C_c}\right)$ | 1
check: Combine: $\dfrac{d(\Delta T)}{\Delta T} = -U\left(\dfrac{1}{C_h} + \dfrac{1}{C_c}\right)dA$; integrate: $\ln\dfrac{\Delta T_2}{\Delta T_1} = -UA\left(\dfrac{1}{C_h} + \dfrac{1}{C_c}\right)$ | 1
check: Overall balance: $\dfrac{1}{C_h} + \dfrac{1}{C_c} = \dfrac{\Delta T_1 - \Delta T_2}{Q}$ | 1
check: Substitute: $Q = UA\,\dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$ | 1
```

```ng-compare
id: ch04-parallel-vs-counter
title: Parallel flow vs counterflow
cols: Parallel | Counterflow
row: Fluids enter | same end | opposite ends
row: ΔT along length | large, then small | fairly even
row: Cold out above hot out? | never | possible
row: Area for same duty | larger | smaller
```

```ng-numerical
id: ch04-condenser-area
title: Area of a water-cooled condenser
question: A condenser rejects {{Q}} kW. Refrigerant condenses at {{tc}} °C; cooling water enters at {{tw}} °C and warms by {{dt}} K. With $U = {{U}}$ W/m² K, find the area.
var: Q | 50 | 300 | 10
var: tc | 40 | 46 | 1
var: tw | 28 | 32 | 1
var: dt | 4 | 6 | 0.5
var: U | 800 | 1500 | 50
let: d1 = tc - tw
let: d2 = tc - tw - dt
let: L = (d1 - d2)/ln(d1/d2)
answer: Q*1000/(U*L)
unit: m²
dp: 2
step: Ends: $\Delta T_1 = {{d1}}$ K, $\Delta T_2 = {{d2}}$ K
step: $\Delta T_\text{lm} = \dfrac{ {{d1}} - {{d2}} }{\ln({{d1}}/{{d2}})} = {{L:3}}$ K
step: $A = \dfrac{Q}{U\Delta T_\text{lm}} = \dfrac{ {{Q*1000}} }{ {{U}} \times {{L:3}} } =$ **{{Q*1000/(U*L):2}} m²**
```

**In one breath:** in an exchanger use $Q = UA\,\Delta T_\text{lm}$, with the LMTD built from the temperature differences at the two ends. Counterflow gives the bigger LMTD and the smaller exchanger; with phase change, direction does not matter.

## The effectiveness–NTU method

LMTD is easy when all four temperatures are known (design). To find what a given coil will do (rating), the outlets are unknown and LMTD needs trial and error; ε–NTU does not.

Let $C = \dot m c_p$ (kW/K) for each stream. The most heat possible is $C_\text{min}$ times the largest available ΔT.

:::formula Effectiveness and NTU
$\varepsilon = \dfrac{Q}{Q_\text{max}}$, $Q_\text{max} = C_\text{min}(T_{h,\text{in}} - T_{c,\text{in}})$

$NTU = \dfrac{UA}{C_\text{min}}$, $C_r = \dfrac{C_\text{min}}{C_\text{max}}$
:::

The **[[effectiveness|heat-exchanger-effectiveness]]** ε depends on the **[[number of transfer units|number-of-transfer-units]]** (the exchanger's "thermal size"), $C_r$ and the arrangement.

:::formula ε–NTU relations
Phase change ($C_r = 0$), any arrangement:

$\varepsilon = 1 - e^{-NTU}$

Counterflow:

$\varepsilon = \dfrac{1 - e^{-NTU(1 - C_r)}}{1 - C_r\,e^{-NTU(1 - C_r)}}$
:::

In evaporators and condensers the refrigerant changes phase, so its C is effectively infinite and $C_r = 0$.

```ng-graph
id: ch04-coil-air-temperature
title: Air temperature through a DX cooling coil
x: depth through the coil (fraction) | 0 | 1
y: temperature (°C) | 0 | 36
curve: air | te + (ti - te)*exp(-N*x)
curve: refrigerant | te + 0*x
slider: ti | air in (°C) | 20 | 35 | 1 | 27
slider: te | refrigerant (°C) | 0 | 12 | 1 | 6
slider: N | coil NTU | 0.5 | 4 | 0.1 | 2
note: The air cools fastest in the first rows, where its difference from the refrigerant is largest. Doubling NTU (more rows) never brings the air all the way down to the refrigerant temperature.
```

:::skeleton Worked example: what a dry coil will do
**Given:** air 1.2 kg/s at 26 °C, $c_p = 1.006$ kJ/kg K; refrigerant at 6 °C; $UA = 2.4$ kW/K (dry coil).<br>
**To find:** leaving air temperature and capacity.<br>
**Formula:** $NTU = UA/C_\text{min}$; $\varepsilon = 1 - e^{-NTU}$ (1 mark)<br>
**Solution:** $C_\text{air} = 1.207$ kW/K; $NTU = 1.99$; $\varepsilon = 1 - e^{-1.99} = 0.863$ (1 mark)<br>
$T_\text{out} = 26 - 0.863 \times 20 = 8.7$ °C; $Q = 1.207 \times 20 \times 0.863 = 20.8$ kW (1 mark)<br>
**Answer:** $\boxed{T_\text{out} \approx 8.7\ °\text{C},\ Q \approx 20.8\ \text{kW} \approx 5.9\ \text{TR}}$
:::

$1 - \varepsilon = e^{-NTU} = 0.137$ is the air that acts as if it "missed" the coil: the bypass factor of Ch 25. Wet coils add latent load (Ch 25, 27).

```ng-compare
id: ch04-lmtd-vs-ntu
title: LMTD method vs ε–NTU method
cols: LMTD | ε–NTU
row: Best for | design (find area) | rating (find outlets)
row: Needs | all four temperatures | inlets, UA, both C
row: Unknown outlets | trial and error | direct
```

```ng-numerical
id: ch04-coil-ntu
title: Leaving air from a dry evaporator coil
question: Air at {{m}} kg/s and {{ti}} °C ($c_p = 1.006$ kJ/kg K) crosses a dry coil with refrigerant at {{te}} °C and $UA = {{UA}}$ kW/K. Find the leaving air temperature.
var: m | 0.5 | 3.0 | 0.25
var: UA | 1 | 6 | 0.5
var: ti | 24 | 30 | 1
var: te | 4 | 10 | 1
let: N = UA/(m*1.006)
let: ef = 1 - exp(-N)
answer: ti - ef*(ti - te)
unit: °C
dp: 2
step: $C = {{m}} \times 1.006 = {{m*1.006:3}}$ kW/K; $NTU = {{N:3}}$
step: $\varepsilon = 1 - e^{-NTU} = {{ef:3}}$
step: $T_\text{out} = {{ti}} - {{ef:3}}({{ti-te}}) =$ **{{ti - ef*(ti - te):2}} °C**
```

**In one breath:** $\varepsilon = Q/Q_\text{max}$ and $NTU = UA/C_\text{min}$; for an evaporator or condenser $\varepsilon = 1 - e^{-NTU}$ whatever the arrangement. Use ε–NTU to rate a given coil, LMTD to size a new one.

## Fins and extended surfaces

Air-side h is about 50 W/m² K, refrigerant-side several thousand. The cheap way to balance the $1/hA$ terms is more air-side area: thin aluminium plate fins on the tubes. Tube surface is primary area; fins are secondary area, typically 10–20 times larger.

```ng-figure
id: ch04-fin-coil
title: Front view of a plate-fin coil
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A rectangular aluminium fin plate pierced by two staggered rows of refrigerant tubes, air approaching from the left, with the fin half-length L marked between tubes" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="60" y="24" width="240" height="140" class="uf" opacity="0.12" stroke="none"/><rect x="60" y="24" width="240" height="140"/>
<g class="uf" opacity="0.55" stroke="none"><circle cx="90" cy="60" r="11"/><circle cx="150" cy="60" r="11"/><circle cx="210" cy="60" r="11"/><circle cx="270" cy="60" r="11"/><circle cx="120" cy="128" r="11"/><circle cx="180" cy="128" r="11"/><circle cx="240" cy="128" r="11"/></g>
<g stroke-width="1"><circle cx="90" cy="60" r="14"/><circle cx="150" cy="60" r="14"/><circle cx="210" cy="60" r="14"/><circle cx="270" cy="60" r="14"/><circle cx="120" cy="128" r="14"/><circle cx="180" cy="128" r="14"/><circle cx="240" cy="128" r="14"/></g>
<path d="M12,60 H50 M42,55 L50,60 L42,65 M12,94 H50 M42,89 L50,94 L42,99 M12,128 H50 M42,123 L50,128 L42,133"/>
<path d="M150,74 V94 M146,78 L150,74 L154,78 M146,90 L150,94 L154,90" stroke="#E0B400" stroke-width="1.5"/>
<g fill="currentColor" stroke="none"><text x="14" y="44">air</text><text x="136" y="90">L</text><text x="60" y="184">tubes: primary area</text><text x="196" y="184">fins: secondary area</text></g>
</svg>
caption: Refrigerant tubes (solid circles) with collars, pressed through a thin aluminium plate fin. Air crosses the fin; L is roughly half the distance between neighbouring tubes.
part: 210, 60 | Tube (primary area) | Refrigerant boils inside; the tube wall is at nearly the refrigerant temperature.
part: 270, 98 | Fin (secondary area) | Conducts heat from the air to the tube; 10–20 times the tube area.
part: 186, 96 | Fin far from the tubes | Warmest part of the fin: it works least hard, which is why fin efficiency is below 1.
part: 32, 94 | Air flow | Low h on this side, so this is where the extra area goes.
```

Heat must conduct along a fin, so its far parts are warmer and pass less heat. **[[Fin efficiency|fin-efficiency]]** = actual heat flow ÷ heat flow if the whole fin were at root temperature. For a thin straight fin (tip ignored):

:::formula Fin efficiency (thin straight fin)
$m = \sqrt{\dfrac{2h}{kt}}$

$\eta_f = \dfrac{\tanh(mL)}{mL}$
:::

:::formula Overall surface efficiency
$\eta_o = 1 - \dfrac{A_f}{A}\,(1 - \eta_f)$

$Q = \eta_o h A\,(T_\text{air} - T_\text{tube})$
:::

:::skeleton Worked example: an aluminium plate fin
**Given:** $t = 0.15$ mm, $k = 205$ W/m K, $h = 50$ W/m² K, $L = 10$ mm; fins are 92 % of the air-side area.<br>
**To find:** $\eta_f$ and $\eta_o$.<br>
**Formula:** $m = \sqrt{2h/kt}$; $\eta_f = \tanh(mL)/mL$ (1 mark)<br>
**Solution:** $m = \sqrt{100/(205 \times 0.00015)} = 57.0$ m⁻¹; $mL = 0.570$; $\eta_f = 0.515/0.570 = 0.904$ (1 mark)<br>
**Answer:** $\boxed{\eta_f \approx 0.90}$; $\eta_o = 1 - 0.92(0.096) = 0.91$ (1 mark)
:::

Longer, thinner or poorer-conducting fins have bigger mL and lower efficiency. Louvred and wavy fins (air side) and inner-grooved tubes (refrigerant side) raise h by disturbing the boundary layer: heat-transfer augmentation.

```ng-mnemonic
id: ch04-fins-where-h-thin
title: Which side gets the fins?
trick: "**Fins go where h is thin**"
meaning: Put extended surface on the side with the low coefficient: air, not water or refrigerant.
meaning: Fins on the high-h side add cost and pressure drop for almost no gain.
prompt: On which side of a coil should fins be added?
```

:::tip On site
Bent, dirty or corroded fins lose area and efficiency. A dusty condenser coil raises condensing temperature and the bill; clean it before blaming the charge.
:::

```ng-numerical
id: ch04-fin-efficiency
title: Efficiency of an aluminium plate fin
question: An aluminium fin ($k = 205$ W/m K) is {{t}} mm thick with an effective length of {{L}} mm. The air-side coefficient is {{h}} W/m² K. Find the fin efficiency.
var: t | 0.10 | 0.20 | 0.02
var: L | 6 | 14 | 1
var: h | 30 | 80 | 5
let: m = sqrt(2*h/(205*t/1000))
let: mL = m*L/1000
let: th = (exp(2*mL) - 1)/(exp(2*mL) + 1)
answer: th/mL
dp: 3
step: $m = \sqrt{\dfrac{2({{h}})}{205 \times {{t/1000:5}}}} = {{m:1}}$ m⁻¹; $mL = {{mL:3}}$
step: $\eta_f = \dfrac{\tanh({{mL:3}})}{ {{mL:3}} } = \dfrac{ {{th:3}} }{ {{mL:3}} } =$ **{{th/mL:3}}**
```

**In one breath:** fins add cheap area on the low-h air side; their efficiency $\eta_f = \tanh(mL)/mL$ falls as fins get longer or thinner. The whole surface works at $\eta_o = 1 - (A_f/A)(1 - \eta_f)$.

## Transient cooling and mass transfer

A product in a blast freezer or a sensor in a duct changes temperature over time. If the body is small or conducts well, its inside stays uniform and only the film matters. The test is the **[[Biot number|biot-number]]** $Bi = hL_c/k$, $L_c = V/A$: below 0.1, treat it as one lump.

:::formula Lumped capacity cooling
$\dfrac{T - T_\infty}{T_i - T_\infty} = e^{-t/\tau}$

$\tau = \dfrac{\rho c V}{hA}$, valid when $Bi < 0.1$
:::

After τ the body covers 63 % of the change; after 3τ, 95 %. A 3 mm metal sensor bead ($\rho c = 8000 \times 400$, $V/A = d/6$) in air with $h = 40$: $\tau = 8000 \times 400 \times 0.0005/40 = 40$ s.

:::tip On site
A sensor's time constant is a control lag: a slow pocketed sensor makes a valve hunt. Fix the sensor before retuning the controller (Ch 31).
:::

Evaporation from a wet surface is **mass transfer**, with the same pattern: flux = coefficient × concentration difference (Fick's law is Fourier's twin). For air and water vapour the Lewis number is close to 1, so heat and moisture move together; wet coils, air washers and cooling towers run on *enthalpy* difference (Ch 27).

```ng-numerical
id: ch04-sensor-time-constant
title: Time constant of a temperature sensor
question: A spherical metal sensor bead {{d}} mm across ($\rho = 8000$ kg/m³, $c = 400$ J/kg K) sits in duct air with $h = {{h}}$ W/m² K. Find its time constant.
var: d | 2 | 6 | 0.5
var: h | 20 | 80 | 5
let: Lc = d/1000/6
answer: 8000*400*Lc/h
unit: s
dp: 1
step: $L_c = V/A = d/6 = {{Lc*1000:3}}$ mm
step: $\tau = \dfrac{\rho c L_c}{h} = \dfrac{8000 \times 400 \times {{Lc:6}}}{ {{h}} } =$ **{{8000*400*Lc/h:1}} s**; 95 % of a step after about {{3*8000*400*Lc/h:0}} s
```

**In one breath:** a small, well-conducting body ($Bi < 0.1$) cools as $e^{-t/\tau}$ with $\tau = \rho cV/hA$. Mass transfer mirrors heat transfer, and for air and water vapour the two go together, so wet coils run on enthalpy difference.
