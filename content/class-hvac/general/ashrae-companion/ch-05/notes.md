# Ch 5 · Two-Phase Flow

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-05">open Fundamentals Ch 5 on this phone</a> to read it beside these notes.</aside>

Every evaporator and condenser in a refrigeration system is a tube full of liquid and vapour moving together. The two phases have densities seventy times apart, slide past each other, and swap mass as heat goes in or out. This chapter builds the few ideas that let you reason about that mixture: how much of the tube is vapour, how a liquid boils on a wall and condenses on one, how hard the mixture is to push, and what every kilopascal of pressure drop costs in saturation temperature. Every number below we computed ourselves.

:::tip Three big ideas
1. **By volume, a two-phase tube is mostly vapour.** At a quality of only 0.25 a refrigerant is already 86–96 % vapour by volume, so the liquid sits in a thin film and almost all the charge is in the liquid you cannot see.
2. **Phase change gives large coefficients, but each has a limit.** Boiling and condensing coefficients are thousands of W/m²K, yet nucleate boiling stops at the critical heat flux, flow boiling collapses at dryout, and condensate film and trapped air insulate the wall.
3. **In two-phase flow, pressure drop is temperature drop.** The saturation line ties them: for R-134a at 5 °C every 12 kPa lost is a kelvin lost, and every kelvin lost at the suction costs about 4 % of capacity.
:::

:::tip You need from earlier
- Quality, saturated liquid and vapour, the p–h diagram ([Companion Ch 2](#/hvac/ashrae-companion/ch-02))
- Reynolds number, friction factor, Darcy pressure drop ([Companion Ch 3](#/hvac/ashrae-companion/ch-03))
- Film coefficients, Nusselt number, Dittus–Boelter ([Companion Ch 4](#/hvac/ashrae-companion/ch-04))
- The IIT Kharagpur lessons on [condensers and evaporators](#/hvac/rac-iitkgp/ch-22) and [expansion devices](#/hvac/rac-iitkgp/ch-24), for the hardware
:::

## Quality, void fraction and flow patterns

Two numbers describe a two-phase mixture, and they are easy to mix up. The [[vapour quality|vapour-quality]] $x$ is the share of the *mass flow* that is vapour. The **[[void fraction|void-fraction]]** $\alpha$ is the share of the *cross-section* that vapour fills. Because vapour is so light, a small quality gives a large void fraction.

If both phases moved at the same speed (the **homogeneous** model) the void fraction would follow from the densities alone. In real tubes the vapour runs faster than the liquid; the ratio of their speeds is the **[[slip ratio|slip-ratio]]** $S$. Zivi (1964) argued from minimum entropy production that $S = (\rho_l/\rho_g)^{1/3}$, which gives a simple correction.

:::formula Void fraction from quality
Homogeneous: $\alpha = \dfrac{1}{1 + \dfrac{1-x}{x}\dfrac{\rho_g}{\rho_l}}$

With slip $S$: $\alpha = \dfrac{1}{1 + \dfrac{1-x}{x}\dfrac{\rho_g}{\rho_l}S}$, Zivi: $S = (\rho_l/\rho_g)^{1/3}$

Slip: using $x$ where the volume share is needed (charge, density, gravity head).
:::

The [[mass flux|mass-flux]] $G = \dot m/A$ (kg/m²s) is the other handle. With $G$ and $x$ fixed, the phases arrange themselves into **flow patterns**. Along a horizontal evaporator tube the liquid that enters as bubbles in a continuous liquid becomes long slugs of vapour, then an annular film round a vapour core, and finally a mist when the film dries.

<figure class="fig" id="ch05-patterns">
<svg viewBox="0 0 340 150" role="img" aria-label="Our sketch of a horizontal evaporator tube with flow left to right. First small bubbles in liquid, then long vapour slugs, then an annular liquid film thicker at the bottom round a vapour core, then only droplets after dryout" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M8,60 H332 M8,100 H332" stroke-width="2"/>
<rect x="8" y="60" width="82" height="40" class="uf" opacity="0.25" stroke="none"/>
<g class="u"><circle cx="24" cy="70" r="3"/><circle cx="40" cy="78" r="2.5"/><circle cx="56" cy="68" r="3"/><circle cx="70" cy="80" r="2.5"/><circle cx="32" cy="88" r="2"/><circle cx="80" cy="70" r="3"/></g>
<rect x="90" y="60" width="80" height="40" class="uf" opacity="0.25" stroke="none"/>
<rect x="96" y="64" width="30" height="20" rx="10" class="u"/>
<rect x="134" y="64" width="32" height="22" rx="11" class="u"/>
<path d="M170,60 H250 M170,62 H250" class="u"/>
<rect x="170" y="92" width="80" height="8" class="uf" opacity="0.35" stroke="none"/>
<path d="M170,92 Q190,89 210,92 T250,92" class="u"/>
<g fill="currentColor" stroke="none"><circle cx="262" cy="72" r="1.2"/><circle cx="276" cy="84" r="1.2"/><circle cx="290" cy="70" r="1.2"/><circle cx="304" cy="88" r="1.2"/><circle cx="318" cy="76" r="1.2"/><circle cx="270" cy="94" r="1.2"/></g>
<path d="M250,96 L262,99" stroke="#E0B400" stroke-width="3"/>
<g fill="currentColor" stroke="none">
<text x="26" y="44">bubbly</text>
<text x="114" y="44">slug</text>
<text x="186" y="44">annular</text>
<text x="280" y="44">mist</text>
<text x="8" y="128">in: x ≈ 0.25</text>
<text x="226" y="128">dryout</text>
<text x="290" y="128">x = 1</text>
</g>
</svg>
<figcaption>Our sketch. Along an evaporator tube the vapour takes over the cross-section long before it takes over the mass; dryout (yellow) ends the wetted wall.</figcaption>
</figure>

```ng-figure
id: ch05-patterns-parts
title: Flow patterns along an evaporator tube
svg: ref: notes#ch05-patterns
caption: Tap each pattern: what does the wall see?
part: 48, 82 | Bubbly | Liquid touches the wall everywhere; only at low quality, often just after the expansion valve's flash.
part: 130, 92 | Slug | Long vapour pockets; the wall is alternately wet and dry, and pressure pulses.
part: 210, 80 | Annular | A liquid film on the wall, thicker at the bottom, round a fast vapour core; the best heat transfer.
part: 256, 92 | Dryout | The film is gone at the top first, then everywhere; the coefficient collapses.
part: 300, 80 | Mist | Droplets in vapour; the last of the liquid boils off the droplets, then the vapour superheats.
```

```ng-draw
id: ch05-draw-patterns
title: Draw the four flow patterns along an evaporator tube
svg: ref: notes#ch05-patterns
time: 4
```

:::skeleton Worked example: how much of the tube is liquid?
1. **Given:** R-134a expands from 40 °C saturated liquid to 5 °C: inlet quality $x$ = 0.255. At 5 °C $\rho_l$ = 1278 and $\rho_g$ = 17.1 kg/m³, ratio 74.6. Tube 8 mm inside. **To find:** the void fraction and the liquid held per metre at the inlet.
2. Homogeneous: $\alpha = 1/(1 + 2.92/74.6) = $ **0.962**.
3. Zivi: $S = 74.6^{1/3} = 4.21$, so $\alpha = 1/(1 + 2.92\times4.21/74.6) = $ **0.858**.
4. Liquid per metre $= (1 - \alpha)\rho_l A$: 2.4 g/m homogeneous, 9.1 g/m with slip.
5. **Check:** full of liquid the tube would hold 64 g/m. Averaged over the whole evaporator the two models give 1.6 and 3.6 g/m: the model you choose more than doubles the charge you predict.
:::

So a quarter of the mass as vapour already means most of the volume. Slip matters for charge, for the gravity head in a riser and for how a mixture splits in a distributor; it hardly matters for energy, which follows $x$.

```ng-graph
id: ch05-void-graph
title: Void fraction against quality
x: quality x | 0.01 | 1
y: void fraction | 0 | 1
curve: homogeneous | 1/(1 + (1 - x)/x/R)
curve: Zivi slip | 1/(1 + (1 - x)/x/pow(R, 2/3))
slider: R | density ratio $\rho_l/\rho_g$ | 5 | 400 | 5 | 75
preset: R-134a at 5 °C | R=75
preset: R-410A at 5 °C | R=32
preset: Water at 100 °C | R=400
note: The larger the density ratio, the faster vapour fills the tube; slip pulls the curve down.
```

```ng-numerical
id: ch05-void
title: Homogeneous void fraction
question: A refrigerant with $\rho_l$ = {{rl}} kg/m³ and $\rho_g$ = {{rg}} kg/m³ flows at quality {{x}}. Find the homogeneous void fraction.
var: rl | 900 | 1300 | 50
var: rg | 10 | 60 | 5
var: x | 0.05 | 0.5 | 0.05
answer: 1/(1 + (1 - x)/x*rg/rl)
unit: 
dp: 3
tol: 1
step: $\dfrac{1-x}{x}\dfrac{\rho_g}{\rho_l} = {{(1 - x)/x*rg/rl:4}}$
step: $\alpha = 1/(1 + {{(1 - x)/x*rg/rl:4}}) =$ **{{1/(1 + (1 - x)/x*rg/rl):3}}**
```

**In one breath:** quality is the mass share of vapour, void fraction its volume share, and with a density ratio near 75 a quarter by mass is nine tenths by volume. Slip lowers the void fraction and can double the charge you predict; along a tube the flow goes bubbly, slug, annular, mist.

## Boiling at a heated surface

Put a heated plate in a pool of liquid at its [[saturation temperature|saturation-temperature]] and raise the wall temperature step by step. The **boiling curve** plots heat flux against the wall [[superheat|superheat]] $\Delta T = T_w - T_\text{sat}$. At first nothing boils and heat leaves by natural convection. Then vapour bubbles start from small pits in the wall: **[[nucleate boiling|nucleate-boiling]]**, where the flux climbs steeply because each bubble stirs the liquid next to the wall. At the top the bubbles crowd so densely that vapour columns stop liquid reaching the wall: the **[[critical heat flux|critical-heat-flux]]** (CHF). Past it a vapour blanket forms and the wall temperature jumps, unless it can rise no further.

<figure class="fig" id="ch05-curve">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of the boiling curve on log axes: heat flux against wall superheat. A gentle natural convection line, then a steep nucleate boiling rise to a peak at the critical heat flux, a falling transition region, a minimum, and a rising film boiling line" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,20 V172 H326"/>
<path d="M44,164 Q80,156 108,144 L196,40" class="u" stroke-width="2.5"/>
<path d="M196,40 Q206,32 214,44 L246,104 Q256,116 266,100 L314,46" class="u" stroke-width="2.5"/>
<circle cx="196" cy="40" r="4" fill="#E0B400" stroke="#E0B400"/>
<path d="M196,40 V172" stroke-dasharray="3 4" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="6" y="16">q (log)</text>
<text x="150" y="194">wall superheat (log)</text>
<text x="128" y="18">CHF</text>
<text x="52" y="132">nucleate</text>
<text x="272" y="140">film</text>
</g>
</svg>
<figcaption>Our sketch. Chillers and flooded evaporators work low on the nucleate line, far below the critical heat flux (yellow).</figcaption>
</figure>

```ng-figure
id: ch05-curve-parts
title: The boiling curve
svg: ref: notes#ch05-curve
caption: Tap each region: what is happening at the wall?
part: 76, 157 | Natural convection | No bubbles yet; the liquid is superheated next to the wall.
part: 152, 92 | Nucleate boiling | Bubbles from wall pits; flux rises about as the cube of the superheat.
part: 196, 40 | Critical heat flux | Vapour leaving blocks liquid arriving; the maximum flux.
part: 232, 78 | Transition | Patches of vapour blanket; flux falls as the wall gets hotter.
part: 296, 68 | Film boiling | A steady vapour film; heat crosses it by conduction and radiation.
```

**Why a superheat is needed at all.** A bubble of radius $r$ has a higher pressure inside than the liquid around it, by $2\sigma/r$ ([[surface tension|surface-tension]] $\sigma$). For the vapour inside to exist, the liquid must be hotter than its own saturation temperature by enough to reach that pressure. Combine the bubble pressure with the slope of the saturation line (Clausius–Clapeyron, last section) and:

:::formula Superheat to grow a bubble from a pit of radius r
$\Delta T \approx \dfrac{2\sigma\,T_\text{sat}}{\rho_g\,h_{fg}\,r}$

$T_\text{sat}$ in K. Smaller pits need more superheat.
:::

For a 1 µm pit, R-134a at 5 °C needs 1.8 K and water at 100 °C needs 33 K. Refrigerants, with low surface tension and dense vapour, boil off ordinary tube surfaces at a few kelvin; water needs larger pits or more superheat.

**How big is $h$?** Many correlations fit nucleate boiling. Cooper's (1984) needs only the [[reduced pressure|reduced-pressure]] $p_r = p/p_c$, the molar mass and the heat flux, which makes it the engineer's first choice for refrigerants.

:::formula Cooper's nucleate boiling correlation
$h = 55\,p_r^{0.12}\,(-\log_{10}p_r)^{-0.55}\,M^{-0.5}\,q''^{0.67}$

$h$ in W/m²K, $q''$ in W/m², $M$ in kg/kmol; for a surface roughness of about 1 µm. Since $h \propto q''^{0.67}$, $q'' \propto \Delta T^3$.
:::

The limit at the top comes from the vapour columns becoming unstable. Zuber (1958) worked this out from the stability of a vapour–liquid interface:

:::formula Zuber's critical heat flux
$q''_\text{max} = C\,h_{fg}\,\rho_g^{1/2}\left[\sigma g(\rho_l - \rho_g)\right]^{1/4}$

$C = \pi/24 \approx 0.131$ (Zuber); 0.149 is often used (Lienhard and Dhir). Large horizontal surfaces.
:::

:::skeleton Worked example: a flooded evaporator tube
1. **Given:** R-134a boils at 5 °C on the outside of the tubes of a flooded chiller evaporator at $q''$ = 20 kW/m². $p_r$ = 0.0861, $M$ = 102.0. **To find:** $h$, the wall superheat and the margin to CHF.
2. $h = 55 \times 0.0861^{0.12} \times (1.065)^{-0.55} \times 102^{-0.5} \times 20\,000^{0.67} = $ **2990 W/m²K**
3. Wall superheat: $20\,000/2990 = $ **6.7 K**.
4. Zuber with $C$ = 0.131: $q''_\text{max}$ = **358 kW/m²**, so the tube runs at about one eighteenth of CHF.
5. **Check:** water at 1 atm gives 1.11 MW/m² from the same formula, the textbook value. ✓ Chillers are nowhere near CHF; their limits are elsewhere.
:::

```ng-numerical
id: ch05-cooper-scale
title: Nucleate boiling coefficient at a new heat flux
question: A flooded evaporator has $h$ = {{h1}} W/m²K at {{q1}} kW/m². At part load the flux falls to {{q2}} kW/m². By Cooper's exponent, find the new $h$.
var: h1 | 2000 | 5000 | 250
var: q1 | 20 | 40 | 5
var: q2 | 5 | 15 | 1
answer: h1*pow(q2/q1, 0.67)
unit: W/m²K
dp: 0
tol: 1
step: $h_2 = h_1\left(\dfrac{q_2}{q_1}\right)^{0.67}$
step: $h_2 = {{h1}} \times ({{q2/q1:3}})^{0.67} =$ **{{h1*pow(q2/q1, 0.67):0}} W/m²K**
```

```ng-mnemonic
id: ch05-curve-order
title: The boiling curve in order
trick: **Never Neglect Critical Temperature Failures**
meaning: **N**atural convection, **N**ucleate boiling, **C**ritical heat flux, **T**ransition, **F**ilm boiling.
prompt: Name the five regions of the boiling curve in order of rising wall superheat.
```

**In one breath:** a liquid boils on a wall once it is superheated enough to grow bubbles from the wall's pits, a few kelvin for refrigerants. Nucleate boiling gives $h$ rising as $q''^{0.67}$ (Cooper) up to the critical heat flux, which for R-134a is about 360 kW/m², far above any chiller tube.

## Boiling inside tubes

In a direct-expansion (DX) coil or evaporator the refrigerant boils *inside* the tube while it flows. Two mechanisms now add up. Nucleate boiling still happens at the wall, but as the vapour speeds up the annular film gets thin and fast, and heat simply conducts across it and evaporates at its surface: **convective boiling**. Chen (1966) wrote the coefficient as the sum of the two, each corrected: $h = S\,h_\text{nb} + F\,h_l$. The suppression factor $S$ shrinks nucleate boiling as the flow strengthens; the enhancement factor $F$ multiplies the liquid-alone coefficient because the vapour core drives the film.

$F$ depends on the **[[Martinelli parameter|martinelli-parameter]]** $X_{tt}$, which compares the friction of the liquid flowing alone with that of the vapour flowing alone. Small $X_{tt}$ means a vapour-dominated, fast flow.

:::formula Chen's convective part
$h_l = 0.023\,Re_l^{0.8}Pr_l^{0.4}\,\dfrac{k_l}{D}$, $\;Re_l = \dfrac{G(1-x)D}{\mu_l}$

$X_{tt} = \left(\dfrac{1-x}{x}\right)^{0.9}\left(\dfrac{\rho_g}{\rho_l}\right)^{0.5}\left(\dfrac{\mu_l}{\mu_g}\right)^{0.1}$

$F = 2.35\left(\dfrac{1}{X_{tt}} + 0.213\right)^{0.736}$ (for $1/X_{tt} > 0.1$)
:::

:::skeleton Worked example: convective boiling at mid-tube
1. **Given:** R-134a at 5 °C, $G$ = 300 kg/m²s, $D$ = 8 mm, $x$ = 0.5; $\mu_l$ = 2.50 × 10⁻⁴, $\mu_g$ = 1.09 × 10⁻⁵ Pa s, $k_l$ = 0.0898 W/m K, $Pr_l$ = 3.77. **To find:** the convective part of $h$.
2. $Re_l = 300 \times 0.5 \times 0.008/2.50\times10^{-4} = 4800$; $h_l$ = 387 W/m²K.
3. $X_{tt} = 1 \times (0.0134)^{0.5} \times (22.9)^{0.1} = 0.158$; $F = 2.35 \times (6.32 + 0.21)^{0.736} = 9.35$.
4. $F h_l = $ **3620 W/m²K**
5. **Check:** along the tube the same sum gives 1550 at $x$ = 0.1 and 4160 at $x$ = 0.7: the coefficient *rises* as the liquid boils away, until dryout.
:::

**Dryout.** At high quality the thin film can no longer cover the wall: it dries at the top first, and the coefficient falls to that of vapour alone. For the tube above, vapour gives about 600 W/m²K, a sixth of the annular value. That is why a DX evaporator's superheat costs area: 5 K of superheat is only 3 % of the duty per kilogram, yet with a sixth of the coefficient it takes a sixth or more of the tube. Too little superheat and liquid reaches the compressor; too much and the coil is wasted. Thermostatic and electronic valves balance on that edge (IIT KGP [Lesson 24](#/hvac/rac-iitkgp/ch-24)).

```ng-compare
id: ch05-flooded-dx
title: Flooded versus direct-expansion evaporators
cols: Flooded (shell side) | Direct expansion (tube side)
row: Where it boils | outside tubes, in a pool | inside tubes, while flowing
row: Main mechanism | nucleate boiling | convective boiling, then dryout
row: Outlet | saturated vapour, liquid level held | superheated vapour, 3–8 K
row: Charge | large | small
row: Watch for | oil logging in the pool | distribution between circuits
```

```ng-numerical
id: ch05-chen-f
title: Chen's enhancement factor
question: In a flow-boiling tube the Martinelli parameter is $X_{tt}$ = {{x}}. The liquid-alone coefficient is {{hl}} W/m²K. Find $F$ and the convective coefficient $F h_l$.
var: x | 0.05 | 1.0 | 0.05
var: hl | 200 | 800 | 50
answer: hl*2.35*pow(1/x + 0.213, 0.736)
unit: W/m²K
dp: 0
tol: 1
step: $F = 2.35\,(1/X_{tt} + 0.213)^{0.736} = {{2.35*pow(1/x + 0.213, 0.736):2}}$
step: $F h_l =$ **{{hl*2.35*pow(1/x + 0.213, 0.736):0}} W/m²K**
```

**In one breath:** inside a tube, boiling is nucleate at first and convective once the annular film forms; Chen adds the two, and the convective part grows as the vapour speeds up. At dryout the coefficient drops to the vapour's, so the superheat zone of a DX coil costs far more area than its share of the duty.

## Condensation

A cool wall in a saturated vapour gathers a film of liquid, which drains under gravity. Heat released at the film's outer surface must conduct across the film to the wall, so **the film itself is the resistance**: [[film condensation|film-condensation]]. Nusselt (1916) solved it on a vertical plate with three assumptions: laminar film, heat across it by conduction only, and gravity balanced by viscous drag. The film thickens down the plate as more vapour condenses onto it.

```ng-derive
id: ch05-derive-nusselt
title: Derive Nusselt's film condensation on a vertical plate
prompt: For a laminar condensate film on a vertical wall at $T_w$ below $T_\text{sat}$, derive the film thickness $\delta(z)$ and the mean coefficient over a height $L$. Assume a linear temperature profile across the film and no drag from the vapour.
time: 10
check: Force balance on the film: $\mu_l\,d^2u/dy^2 = -(\rho_l - \rho_g)g$, giving a half-parabola velocity; flow per width $\Gamma = \rho_l(\rho_l - \rho_g)g\delta^3/3\mu_l$ | 1
check: Energy: $h_{fg}\,d\Gamma = k_l(T_\text{sat} - T_w)/\delta\;dz$ | 1
check: Integrate: $\delta^4 = 4k_l\mu_l\Delta T z/[\rho_l(\rho_l - \rho_g)g h_{fg}]$ | 1
check: Local $h = k_l/\delta$; mean over $L$ is $4/3$ of the value at $L$: $\bar h = 0.943[\rho_l(\rho_l - \rho_g)g h_{fg}k_l^3/(\mu_l L\Delta T)]^{1/4}$ | 1
```

:::formula Nusselt film condensation
Vertical plate, height $L$: $\bar h = 0.943\left[\dfrac{\rho_l(\rho_l-\rho_g)g\,h'_{fg}k_l^3}{\mu_l L\,\Delta T}\right]^{1/4}$

Horizontal tube, diameter $D$: same with 0.728 and $D$ in place of $L$.

$h'_{fg} = h_{fg} + 0.68c_{p,l}\Delta T$ (Rohsenow's correction for subcooling of the film). $\bar h \propto \Delta T^{-1/4}$: a colder wall makes a thicker film.
:::

<figure class="fig" id="ch05-film">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch: on the left, three horizontal tubes in a column with condensate dripping from each onto the one below and the film thickening down the column; on the right, one large tube with a film thin at the top and thick at the bottom, dripping" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="70" cy="40" r="17"/><circle cx="70" cy="40" r="20" class="u"/>
<circle cx="70" cy="100" r="17"/><circle cx="70" cy="100" r="22" class="u"/>
<circle cx="70" cy="160" r="17"/><circle cx="70" cy="160" r="25" class="u" stroke-width="2.5"/>
<path d="M70,62 V74 M70,124 V132 M70,186 V196" class="u" stroke-dasharray="2 3"/>
<path d="M194,100 A46,46 0 0 1 286,100 A46,56 0 0 1 194,100 Z M196,100 A44,44 0 1 0 284,100 A44,44 0 1 0 196,100 Z" fill-rule="evenodd" class="uf" opacity="0.35" stroke="none"/>
<circle cx="240" cy="100" r="44"/>
<path d="M240,156 V176" stroke="#E0B400" stroke-width="3"/>
<g fill="currentColor" stroke="none">
<text x="104" y="44">row 1</text>
<text x="104" y="104">row 2</text>
<text x="104" y="164">row 3</text>
<text x="196" y="22">vapour 40 °C</text>
<text x="282" y="50">thin</text>
<text x="290" y="150">thick</text>
</g>
</svg>
<figcaption>Our sketch. Left: condensate from upper rows falls on lower ones and thickens their film (inundation). Right: on one tube the film is thinnest at the top, where most of the heat goes in.</figcaption>
</figure>

```ng-figure
id: ch05-film-parts
title: Condensate films on tubes
svg: ref: notes#ch05-film
caption: Tap each part: why is the coefficient higher or lower here?
part: 70, 22 | Top row | Only its own condensate: the thinnest film, the highest coefficient.
part: 70, 136 | Bottom row | Carries the drip of every row above; the thickest film.
part: 240, 60 | Tube top | The film starts at zero thickness; most of the heat enters here.
part: 240, 136 | Tube bottom | The film is thickest just before it drips.
part: 240, 180 | Drip line | Condensate leaves and falls on the next tube down.
```

```ng-draw
id: ch05-draw-film
title: Draw a column of tubes with their condensate films
svg: ref: notes#ch05-film
time: 3
```

:::skeleton Worked example: R-134a on a condenser tube
1. **Given:** R-134a condenses at 40 °C on a horizontal tube of 19.05 mm outside diameter whose wall is at 35 °C. At 40 °C: $\rho_l$ = 1147, $\rho_g$ = 50.1 kg/m³, $h_{fg}$ = 163.0 kJ/kg, $k_l$ = 0.0747 W/m K, $\mu_l$ = 1.61 × 10⁻⁴ Pa s, $c_{p,l}$ = 1.50 kJ/kg K. **To find:** $\bar h$ and the flux.
2. $h'_{fg} = 163.0 + 0.68 \times 1.50 \times 5 = 168.1$ kJ/kg.
3. $\bar h = 0.728\,[1147 \times 1097 \times 9.81 \times 168\,100 \times 0.0747^3/(1.61\times10^{-4} \times 0.01905 \times 5)]^{1/4} = $ **1990 W/m²K**
4. $q'' = 1990 \times 5 = $ **9.97 kW/m²**
5. **Check:** at $\Delta T$ = 2 K, $\bar h$ = 2500; at 10 K, 1690. A quarter power: the coefficient moves slowly. ✓
:::

**Tube banks.** In a shell-and-tube condenser each row receives the condensate of the rows above. Nusselt's theory says the mean over $N$ rows is $N^{-1/4}$ of the top row's; measured banks do better because the drips splash and ripple the film, and Kern's $N^{-1/6}$ is the usual design rule. For ten rows: 1360 instead of 1990 W/m²K. Finned and enhanced tubes, which thin the film with surface tension, are why real condensers beat these numbers.

**[[Non-condensable gases|non-condensable-gas]].** Air in a condenser collects at the wall, because vapour flows in and leaves the air behind. The vapour must diffuse through that layer, and the condensing coefficient falls sharply even with a few per cent of air. On site the signature is simple: by Dalton's law the condenser pressure is the refrigerant's saturation pressure *plus* the air's partial pressure. If R-134a liquid leaving the condenser is at 40 °C (saturation 1017 kPa) but the gauge reads 1100 kPa absolute, about 83 kPa is air, and the compressor works against the 43 °C that pressure stands for.

```ng-numerical
id: ch05-bank
title: Mean coefficient of a tube column
question: The top tube of a condenser column has $h_1$ = {{h1}} W/m²K. Using Kern's rule, find the mean coefficient over {{n}} rows.
var: h1 | 1500 | 3000 | 100
var: n | 2 | 30 | 1
answer: h1*pow(n, -1/6)
unit: W/m²K
dp: 0
tol: 1
step: $\bar h_N = h_1 N^{-1/6}$
step: $\bar h_N = {{h1}} \times {{n}}^{-1/6} =$ **{{h1*pow(n, -1/6):0}} W/m²K**
```

**In one breath:** in film condensation the liquid film is the resistance, and Nusselt's laminar theory gives $\bar h$ going as $\Delta T^{-1/4}$ and $D^{-1/4}$; drips from upper rows thicken lower films. Air in a condenser blankets the wall and shows up as a pressure above the saturation pressure of the liquid's temperature.

## Pressure drop and the saturation penalty

Two-phase pressure drop has three parts: **friction** at the wall, **acceleration** (as liquid turns to vapour the mixture must speed up, and that momentum costs pressure) and **gravity** (the weight of the mixture in a riser, which depends on void fraction, not quality).

For friction the simplest idea is the homogeneous model: treat the mixture as one fluid with the mean density. It works at high mass flux. At the moderate fluxes of refrigeration coils the phases separate, and the Lockhart–Martinelli method (1949) does better: work out the pressure gradient for the liquid flowing alone, then multiply by a **two-phase multiplier**.

:::formula Lockhart–Martinelli friction
$\left(\dfrac{dp}{dz}\right)_{tp} = \phi_l^2\left(\dfrac{dp}{dz}\right)_l$, $\;X^2 = \dfrac{(dp/dz)_l}{(dp/dz)_g}$

$\phi_l^2 = 1 + \dfrac{C}{X} + \dfrac{1}{X^2}$, $C$ = 20 when both phases are turbulent (Chisholm's fit).

Homogeneous: $\dfrac{1}{\bar\rho} = \dfrac{x}{\rho_g} + \dfrac{1-x}{\rho_l}$. Acceleration: $\Delta p = G^2\,\Delta\!\left(\dfrac{1}{\bar\rho}\right)$.
:::

Now the step that makes this chapter matter on site. In a two-phase region pressure and temperature are not independent: they lie on the saturation line. Its slope comes from the Clausius–Clapeyron equation, and turns every pressure drop into a temperature drop.

:::formula Clausius–Clapeyron: temperature cost of a pressure drop
$\dfrac{dT_\text{sat}}{dp} = \dfrac{T_\text{sat}\,(v_g - v_l)}{h_{fg}}$

$T_\text{sat}$ in K. At 5 °C: R-134a 0.082 K/kPa (12 kPa per kelvin); R-410A 0.035 K/kPa (29 kPa per kelvin); R-32 about the same as R-410A.
:::

:::skeleton Worked example: friction in a DX tube, and what it costs
1. **Given:** R-134a at 5 °C, $G$ = 300 kg/m²s, $D$ = 8 mm, $x$ = 0.5; Blasius friction $f = 0.316Re^{-0.25}$. **To find:** the two-phase friction gradient and its saturation penalty.
2. Liquid alone: $Re_l$ = 4800, $(dp/dz)_l$ = 0.042 kPa/m. Vapour alone: $Re_g$ = 110 000, $(dp/dz)_g$ = 1.42 kPa/m. $X$ = 0.171.
3. $\phi_l^2 = 1 + 20/0.171 + 1/0.171^2 = 152$, so $(dp/dz)_{tp}$ = **6.3 kPa/m**. The homogeneous model gives 2.9 kPa/m.
4. Penalty: $6.3 \times 0.082 = $ **0.52 K per metre** of tube.
5. **Check:** acceleration from $x$ = 0.255 to 1 adds 3.9 kPa, about 0.3 K. Circuits must be short enough, or parallel enough, that the total stays within a kelvin or two.
:::

The same slope sets the budget for suction lines. One kelvin of suction-line loss is 12 kPa in an R-134a system but 29 kPa in an R-410A one, which is why high-pressure refrigerants allow smaller pipes. What that kelvin costs: the compressor sees thinner vapour, and its capacity per cubic metre of suction falls from 2485 to 2393 kJ/m³ for R-134a at 5 → 4 °C, about **3.7 % per kelvin**.

**Oil must ride the vapour.** Compressor oil travels round the circuit and has to climb suction risers as a film dragged up by the vapour. If the vapour is too slow the film falls back and floods the riser bottom: the **[[flooding|flooding]]** limit. Wallis (1969) showed it depends on the dimensionless gas velocity $j_g^* = j_g\sqrt{\rho_g/[gD(\rho_l - \rho_g)]}$, with flooding near $j_g^*$ of 0.7–1. For R-134a vapour at 5 °C carrying oil of about 950 kg/m³, $j_g^*$ = 1 means 3.7 m/s in a 28 mm riser (26 mm bore): about 5 kW of refrigeration. Below that load, oil stays in the riser. Larger risers need more speed: 4.7 m/s and 16 kW at 42 mm. Systems that run at low part load use a smaller riser, or two risers in parallel so one can trap and close.

```ng-numerical
id: ch05-penalty
title: Saturation penalty of a suction-line pressure drop
question: A suction line loses {{dp}} kPa. The refrigerant's saturation slope at the suction is {{s}} K/kPa, and the system loses 3.7 % of capacity per kelvin. Find the temperature penalty and the capacity lost.
var: dp | 5 | 40 | 1
var: s | 0.03 | 0.09 | 0.005
answer: dp*s
unit: K
dp: 2
tol: 1
step: $\Delta T = \dfrac{dT_\text{sat}}{dp}\Delta p = {{s}} \times {{dp}} =$ **{{dp*s:2}} K**
step: Capacity lost $\approx 3.7 \times {{dp*s:2}} = {{3.7*dp*s:1}}$ %
```

```ng-mnemonic
id: ch05-twelve
title: Kilopascals per kelvin
trick: **R-134a twelve, R-410A thirty**
meaning: Near 5 °C one kelvin of suction loss is about 12 kPa in R-134a and about 29 kPa in R-410A or R-32.
prompt: About how many kPa of suction-line loss cost one kelvin in R-134a and in R-410A?
```

**In one breath:** two-phase friction is the liquid-alone gradient times a multiplier that can exceed a hundred; acceleration and gravity add their share. On the saturation line every kilopascal is a temperature, 12 kPa per kelvin for R-134a near 5 °C, and every kelvin at the suction costs about 4 % of capacity; risers need vapour fast enough to carry oil.

## In the Gulf

**Condensing near the critical point.** Air-cooled condensers in the Gulf see design air temperatures of 46–50 °C (equipment rated for hot climates is tested at the ISO 5151 *T3* condition, 46 °C outdoors), so R-410A often condenses at 55–60 °C. Its critical point is 71.3 °C. At 60 °C its reduced pressure is 0.78 and its latent heat has fallen to 105 kJ/kg. The consequences are two-phase ones: the liquid flashes more on expansion (inlet quality at 5 °C evaporating rises from 0.32 at 45 °C condensing to 0.47 at 60 °C), the refrigerating effect falls from 147 to 114 kJ/kg (22 % less), and the distributor must split a mixture that is nearly all vapour by volume. R-32 (critical 78.1 °C) and R-134a (101.1 °C) stay further from the critical point; that is one reason R-134a screw chillers hold up well in heat.

**Dust and the condensing film.** A dirty condenser coil adds a resistance on the air side (Ch 4), the condensing temperature rises until the duty is rejected again, and with it the head pressure and the flash at the valve. A gauge reading above the saturation pressure of the liquid line temperature is air, not dirt: purge it, do not wash it.

**Long suction lines on rooftops.** Split and VRF systems on tall buildings run long suction risers. Size them on both rules at once: loss within about a kelvin at full load, and enough velocity to lift oil at the lowest load the system will run.

**Water-side cousins.** District-cooling networks are single-phase, but two-phase flow returns in their absorption chillers (water vapour at a few kPa, where the saturation slope is steep) and in steam-driven plants (Companion Ch 2).

```ng-explain
id: ch05-why-flash
prompt: In three lines, explain why an R-410A system on a 50 °C day sends more vapour into its evaporator distributor, and what that does to capacity.
lines: 3
```

**In one breath:** Gulf heat pushes condensing toward the critical point, where latent heat shrinks and flash gas grows, so refrigerating effect per kilogram falls by a fifth between 45 and 60 °C condensing. Keep condensers clean and free of air, and size long suction risers for both pressure drop and oil return.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the condenser and evaporator chapters (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, in this app as [Lessons 22–23: Condensers and evaporators](#/hvac/rac-iitkgp/ch-22) and [Lesson 24: Expansion devices](#/hvac/rac-iitkgp/ch-24) (CC BY-SA): boiling and condensing coefficients, capillary flow.
- J.G. Collier and J.R. Thome, *Convective Boiling and Condensation* (3rd ed., Oxford, 1994), and G.B. Wallis, *One-Dimensional Two-Phase Flow* (McGraw-Hill, 1969): void fraction, flow patterns, flooding.
- J.R. Thome, *Wolverine Engineering Data Book III* (open online): flow boiling, condensation and two-phase pressure drop for refrigerants.
- S.M. Zivi, *J. Heat Transfer* 86 (1964): the slip ratio from minimum entropy production.
- M.G. Cooper, *Inst. Chem. Eng. Symp. Ser.* 86 (1984): the nucleate boiling correlation; N. Zuber, *Trans. ASME* 80 (1958), and J.H. Lienhard and V.K. Dhir, NASA CR-2270 (1973): critical heat flux.
- J.C. Chen, *Ind. Eng. Chem. Process Des. Dev.* 5 (1966): flow boiling superposition.
- W. Nusselt, *Z. VDI* 60 (1916): film condensation; D.Q. Kern, *Process Heat Transfer* (1950): the tube-bank rule.
- R.W. Lockhart and R.C. Martinelli, *Chem. Eng. Prog.* 45 (1949), and D. Chisholm, *Int. J. Heat Mass Transfer* 10 (1967): the two-phase multiplier.
- [Python `ht` library documentation](https://ht.readthedocs.io/en/latest/ht.boiling_nucleic.html) (C. Bell): the Cooper and Zuber forms, cross-checked.
- ISO 5151: the T1 and T3 rating conditions for air conditioners.
- [CoolProp](https://coolprop.org) (I.H. Bell et al.): R-134a, R-410A, R-32 and water properties, computed by us.
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
