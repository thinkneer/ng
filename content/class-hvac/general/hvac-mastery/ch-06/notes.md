# Ch 6 · Methods of refrigeration

Before you meet the vapour compression cycle that runs almost every air conditioner, it pays to see the whole toolbox. Ice in an insulated box, a clay pot on a windowsill, a cylinder of liquid nitrogen in a truck, a steam ejector in a process plant, a Peltier chip in a car cooler, a vortex tube cooling a cutting tool: each pulls heat out of a space by a different trick. Knowing the tricks tells you which one fits a job, and why the vapour cycle usually wins.

:::tip You need from earlier
- Latent heat, saturation temperature and the triple point (Ch 2)
- COP of a refrigerator and the reversed Carnot cycle (Ch 3)
- Throttling: $h_1 = h_2$ in the steady-flow energy equation (Ch 1)
- Isentropic relation for an ideal gas, $T_2/T_1 = (p_2/p_1)^{(\gamma-1)/\gamma}$ (Ch 1)
:::

## What refrigeration is and where it is used

**[[Refrigeration|refrigeration]]** is removing heat from a closed space to bring it below the temperature of its surroundings, and holding it there. Because heat flows only downhill (Ch 3), something must pay for pushing it uphill: melting ice, evaporating water, a compressor, a jet of steam or an electric current.

Capacity is quoted in kW or in the **[[ton of refrigeration|ton-of-refrigeration]]**: 1 TR = 3.517 kW = 12 000 BTU/h, the rate at which about 907 kg (one US ton) of ice at 0 °C melts in 24 hours.

Refrigeration does far more than comfort cooling. Chillers make water at 5–7 °C for large buildings; dairies cool milk straight after pasteurising; cold stores hold fruit, vegetables and fish at their own best temperature and humidity; textile mills, printing presses and tool rooms need controlled humidity; and cryogenic plants liquefy air below 100 K to make oxygen, nitrogen and argon for steel, hospitals and welding.

```ng-fill
id: ch06-storage-temps
title: Typical storage temperatures (approximate)
cols: Product | Store at
row: Milk after pasteurising | [[about 4 °C]]
row: Fresh fish, on ice | [[about 0 to 2 °C]]
row: Bananas (ripening) | [[about 14 °C; colder damages them]]
row: Frozen food and ice cream | [[about −18 to −25 °C]]
```

**In one breath:** refrigeration pulls heat out of a space and keeps it below the surroundings, and something must pay for that uphill push. Capacity is in kW or TR (3.517 kW); uses run from milk cooling to air separation.

## Three families of methods

Every method falls into one of three families.

- **Non-cyclic**: the cooling substance is used once and thrown away (ice, evaporating water, dry ice, liquid nitrogen). Each is an **[[expendable refrigerant|expendable-refrigerant]]**.
- **Cyclic**: a working fluid goes round a closed loop again and again: the air cycle (Ch 7), the vapour compression cycle (Ch 8–9) and the vapour absorption cycle (Ch 12).
- **Other methods**: steam-jet, thermoelectric, vortex tube, magnetic and solar-driven systems, each useful in a niche.

The non-cyclic methods are simple and silent, but they must be replenished, and the temperature is fixed by the substance, not by a thermostat. Cyclic systems recover their working fluid and can be controlled; that is why they dominate.

```ng-explain
id: ch06-explain-families
prompt: In three lines, say what separates a non-cyclic method from a cyclic one, with one example of each.
lines: 3
```

**In one breath:** non-cyclic methods use up ice, water, dry ice or liquid nitrogen; cyclic methods (air, vapour compression, absorption) reuse a working fluid; a third group (steam-jet, thermoelectric, vortex, magnetic, solar) fills niches.

## Ice refrigeration

Melting ice absorbs its **[[latent heat|latent-heat]]** of fusion, about 334 kJ/kg, while staying at 0 °C. An old-style ice box puts the ice in a tray near the top of an insulated cabinet: air touching the cold tray becomes denser and sinks past the food, warmer air rises to the ice, and a gentle convection loop runs until the ice is gone. Bigger systems circulate ice-cold water through coils in a store.

:::formula Cooling from melting ice
$Q = m_\text{ice}\,h_{sf}$, $h_{sf} \approx 334$ kJ/kg

Rate: $\dot Q = \dot m_\text{ice}\,h_{sf}$
:::

Easy use first. 1 TR needs $3.517/334 = 0.0105$ kg/s of ice, about 910 kg a day: exactly how the ton got its name.

:::skeleton Worked example: ice for a fish box
**Given:** heat leaks into an insulated fish box at 200 W for a 10-hour journey; $h_{sf} = 334$ kJ/kg.<br>
**To find:** the ice needed.<br>
**Formula:** $m = \dot Q\,t/h_{sf}$ (1 mark)<br>
**Solution:** $Q = 0.2 \times 36\,000 = 7200$ kJ; $m = 7200/334$ (1 mark)<br>
**Answer:** $\boxed{m \approx 21.6\ \text{kg of ice}}$ (1 mark)
:::

Its limits are the limits of every non-cyclic method: the temperature cannot go below 0 °C (salt mixtures reach about −18 °C), it cannot be set precisely, and the ice must be replaced.

```ng-numerical
id: ch06-ice-mass
title: Ice needed for a cooling job
question: Heat leaks into an insulated box at {{q}} W for {{t}} hours. How much ice at 0 °C must melt to absorb it? ($h_{sf} = 334$ kJ/kg)
var: q | 50 | 500 | 10
var: t | 2 | 24 | 1
answer: q*t*3600/1000/334
unit: kg
dp: 2
step: $Q = {{q}} \times {{t}} \times 3600 = {{q*t*3.6:0}}$ kJ
step: $m = \dfrac{Q}{h_{sf}} = \dfrac{ {{q*t*3.6:0}} }{334} =$ **{{q*t*3.6/334:2}} kg**
```

**In one breath:** melting ice absorbs about 334 kJ/kg at 0 °C, and 1 TR melts about 910 kg a day. Ice is simple but cannot go below 0 °C, cannot be controlled and must be replaced.

## Evaporative cooling

Water that evaporates takes its latent heat, about 2450 kJ/kg, from whatever it touches. A clay *matka* seeps water through its walls; the water evaporates into the passing air and the pot stays several degrees below room temperature. Sweat cools us the same way, and a lake breeze feels cool for the same reason.

The lowest temperature evaporation can reach is the **[[wet-bulb temperature|wet-bulb-temperature]]** of the air: the reading of a thermometer with a wet wick in moving air. Dry air (big gap between dry and wet bulb) cools well; humid air hardly at all. That is why a desert cooler works wonders in a dry May afternoon in Rajasthan and does little in a Mumbai monsoon. **[[Evaporative cooling|evaporative-cooling]]** of this kind is also what makes cooling towers and evaporative condensers work (Ch 14, 27).

```ng-steps
id: ch06-desert-cooler
title: How a desert cooler cools air
svg:
<svg viewBox="0 0 320 170" role="img" aria-label="A cooler box with wet pads on the left, a pump lifting water from a tank to the pads, and a fan on the right blowing cool air out" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="60" y="30" width="200" height="110"/>
<rect x="60" y="30" width="18" height="110" class="uf" opacity="0.25" stroke="none"/>
<path d="M60,40 L78,52 M60,60 L78,72 M60,80 L78,92 M60,100 L78,112 M60,120 L78,132" stroke-width="0.8"/>
<rect x="60" y="140" width="200" height="16"/>
<circle cx="230" cy="85" r="22"/><path d="M230,63 V107 M208,85 H252"/>
<g fill="currentColor" stroke="none"><text x="8" y="22">hot, dry air</text><text x="96" y="24">water</text><text x="186" y="168">tank</text><text x="262" y="22">cool, humid</text></g>
<g data-step="1"><path d="M8,85 H52 M44,80 L52,85 L44,90" stroke="#E0B400" stroke-width="2.5"/></g>
<g data-step="2"><path d="M120,148 V36 H82" class="u" stroke-width="2"/><rect x="112" y="120" width="16" height="16" class="u"/></g>
<g data-step="3"><path d="M84,70 Q110,62 140,74 M84,100 Q110,92 140,104" class="flow u" stroke-width="2"/></g>
<g data-step="4"><path d="M254,85 H312 M304,80 L312,85 L304,90" class="u" stroke-width="2.5"/></g>
</svg>
step: **Hot, dry air** at, say, 40 °C is drawn through the pads by the fan.
step: **A small pump** lifts water from the tank and trickles it over the pads to keep them wet.
step: **Water evaporates** into the air and takes its latent heat from the air itself, so the air cools and gains moisture.
step: **Cool, humid air** leaves the fan, a few degrees above the air's wet-bulb temperature.
```

:::formula Evaporative cooler effectiveness
$\varepsilon = \dfrac{T_{1} - T_{2}}{T_{1} - T_{wb}}$

$T_1$ dry bulb in, $T_2$ out, $T_{wb}$ wet bulb. Good pads: 0.7–0.9.
:::

:::skeleton Worked example: a desert cooler
**Given:** outdoor air 40 °C dry bulb, 24 °C wet bulb; pad effectiveness 0.8.<br>
**To find:** supply air temperature.<br>
**Formula:** $T_2 = T_1 - \varepsilon(T_1 - T_{wb})$ (1 mark)<br>
**Solution:** $T_2 = 40 - 0.8 \times 16$ (1 mark)<br>
**Answer:** $\boxed{T_2 = 27.2\ °\text{C}}$ (1 mark)
:::

```ng-numerical
id: ch06-cooler-outlet
title: Air leaving an evaporative cooler
question: Air at {{t1}} °C dry bulb and {{twb}} °C wet bulb passes through a cooler pad of effectiveness {{eff}}. Find the leaving air temperature.
var: t1 | 32 | 46 | 1
var: twb | 16 | 28 | 1
var: eff | 0.6 | 0.9 | 0.05
answer: t1 - eff*(t1 - twb)
unit: °C
dp: 1
step: Depression available $= {{t1}} - {{twb}} = {{t1-twb}}$ K
step: $T_2 = {{t1}} - {{eff}} \times {{t1-twb}} =$ **{{t1 - eff*(t1 - twb):1}} °C**
```

**In one breath:** evaporating water takes about 2450 kJ/kg from the air, which can be cooled towards, never below, its wet-bulb temperature. It works best in dry climates; humid air leaves little room.

## Dry ice and liquid nitrogen

Carbon dioxide cannot exist as a liquid at 1 atm (its triple point is at 5.2 bar), so solid CO₂ at atmospheric pressure turns straight to gas at −78.5 °C. This **[[sublimation|sublimation]]** absorbs about 571 kJ/kg, and no messy water is left behind: hence **[[dry ice|dry-ice]]**. It is made by compressing CO₂, condensing it and expanding the liquid to atmospheric pressure, when part of it freezes into snow that is pressed into blocks.

Liquid nitrogen boils at 77 K (−196 °C) and absorbs about 199 kJ/kg as it boils. It is a **[[cryogen|cryogen]]**: cheap because air-separation plants make it in bulk, and inert, so the vapour can simply be vented. Trucks carrying ice cream and frozen food spray it or run it through coils, with a valve controlled by a temperature sensor. The cold nitrogen gas can absorb a lot more heat as it warms up before it is vented.

:::formula Cooling from an expendable refrigerant
$Q = m\,[h_{fg} + c_{p,g}(T_\text{out} - T_\text{sat})]$

$h_{fg}$: liquid nitrogen ≈ 199 kJ/kg; dry ice (sublimation) ≈ 571 kJ/kg
:::

:::skeleton Worked example: liquid nitrogen for a delivery truck
**Given:** heat gain 1.5 kW for 8 h; $h_{fg} = 199$ kJ/kg at 77 K; gas vented at −20 °C (253 K); $c_p = 1.04$ kJ/kg K.<br>
**To find:** liquid nitrogen used.<br>
**Formula:** $m = Q/[h_{fg} + c_p(T_\text{out} - 77)]$ (1 mark)<br>
**Solution:** $Q = 1.5 \times 28\,800 = 43\,200$ kJ; per kg $= 199 + 1.04 \times 176 = 382$ kJ (1 mark)<br>
**Answer:** $\boxed{m \approx 113\ \text{kg}}$; boiling alone would need 217 kg (1 mark)
:::

:::tip On site
Nitrogen and CO₂ are not poisonous, but they push out oxygen. Any room or truck cooled by them needs ventilation and an oxygen alarm before anyone walks in.
:::

```ng-numerical
id: ch06-dry-ice-hours
title: How long a block of dry ice lasts
question: A cold box gains {{q}} W. It holds {{m}} kg of dry ice (sublimation $\approx 571$ kJ/kg). Ignoring the warming of the gas, how many hours does the dry ice last?
var: q | 50 | 400 | 10
var: m | 5 | 50 | 1
answer: m*571/(q/1000)/3600
unit: h
dp: 1
step: $Q = {{m}} \times 571 = {{m*571}}$ kJ
step: $t = \dfrac{ {{m*571}} }{ {{q/1000:3}} \times 3600} =$ **{{m*571/(q/1000)/3600:1}} h**
```

**In one breath:** dry ice sublimes at −78.5 °C absorbing about 571 kJ/kg; liquid nitrogen boils at 77 K absorbing about 199 kJ/kg, plus more as the cold gas warms. Both are expendable and both need ventilation.

## Cooling by expanding a gas

A gas can be cooled by letting its pressure fall, in two very different ways.

**Throttling** through a valve or porous plug does no work: enthalpy stays constant (Ch 1). For an ideal gas, constant enthalpy means constant temperature, so any cooling comes only from real-gas behaviour. This is the **[[Joule–Thomson effect|joule-thomson-effect]]**, measured by the Joule–Thomson coefficient:

:::formula Joule–Thomson coefficient
$\mu_{JT} = \left(\dfrac{\partial T}{\partial p}\right)_h$, so $\Delta T \approx \mu_{JT}\,\Delta p$

$\mu_{JT} > 0$: cools on throttling. Air near room temperature ≈ 0.2 K/bar.
:::

Whether a gas cools depends on where it starts. On a T–p chart the lines of constant enthalpy rise, peak and fall; joining their peaks gives the **[[inversion curve|inversion-temperature]]**. Inside it, throttling cools; outside it, throttling warms. Nitrogen and air start inside at room temperature; hydrogen and helium start outside and must be pre-cooled before throttling cools them (Ch 35).

```ng-figure
id: ch06-inversion
title: Inversion curve and lines of constant enthalpy
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Temperature against pressure: a nose-shaped inversion curve and two humped lines of constant enthalpy whose peaks lie on it; throttling inside the curve cools the gas" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,20 V190 H320" stroke-width="1"/>
<path d="M40,175 C230,175 300,110 250,70 C210,40 120,32 40,32" class="u" stroke-width="2.5"/>
<path d="M40,120 Q170,60 320,150 M40,150 Q180,110 320,185"/>
<path d="M124,136 Q100,138 58,146 M68,141 L58,146 L69,150" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none">
<text x="26" y="24">T</text><text x="306" y="206">p</text>
<text x="150" y="22">inversion curve</text>
<text x="60" y="70">cools on throttling</text>
<text x="225" y="182">warms</text>
</g>
</svg>
caption: Each thin line is a line of constant enthalpy. Left of its peak (inside the inversion curve) a pressure drop lowers the temperature; right of its peak it raises it.
part: 263, 110 | Inversion curve | Joins the peaks of the constant-enthalpy lines, where $\mu_{JT} = 0$.
part: 90, 141 | Throttling inside the curve | Pressure falls along a constant-enthalpy line and the temperature falls with it.
part: 290, 150 | Outside the curve | Here $\mu_{JT} < 0$: throttling warms the gas.
```

```ng-draw
id: ch06-draw-inversion
title: Draw the inversion curve with two constant-enthalpy lines
svg: ref: notes#ch06-inversion
time: 3
```

**Work-producing expansion** through a turbine or piston is quite different: the gas pushes out work, so its enthalpy and temperature fall sharply even for an ideal gas. This is the expansion the air cycle uses (Ch 7).

:::formula Isentropic expansion of an ideal gas
$\dfrac{T_2}{T_1} = \left(\dfrac{p_2}{p_1}\right)^{(\gamma - 1)/\gamma}$

Real expander: $T_2 = T_1 - \eta_e (T_1 - T_{2s})$
:::

:::skeleton Worked example: air through an expander
**Given:** air at 5 bar, 25 °C expands to 1 bar; $\gamma = 1.4$; expander efficiency 0.8.<br>
**To find:** the outlet temperature, ideal and real.<br>
**Formula:** $T_{2s} = T_1(p_2/p_1)^{0.286}$; $T_2 = T_1 - \eta_e(T_1 - T_{2s})$ (1 mark)<br>
**Solution:** $T_{2s} = 298.15 \times 0.2^{0.286} = 188.2$ K $= -84.9$ °C (1 mark)<br>
$T_2 = 298.15 - 0.8 \times 109.9 = 210.2$ K<br>
**Answer:** $\boxed{T_2 \approx -62.9\ °\text{C}}$ (1 mark)
:::

Compare: throttling the same air from 5 bar to 1 bar cools it by only about $0.2 \times 4 \approx 1$ K.

```ng-mnemonic
id: ch06-throttle-vs-turbine
title: Throttle or turbine?
trick: "**Throttle trickles, turbine tumbles**"
meaning: Throttling (no work): a small drop, $\mu_{JT}\Delta p$, and only for a real gas inside the inversion curve.
meaning: Expansion through a turbine (work out): a big drop, $T_1(p_2/p_1)^{(\gamma-1)/\gamma}$, even for an ideal gas.
prompt: Which gives the bigger temperature drop, throttling or expansion through a turbine?
```

```ng-numerical
id: ch06-isentropic-expansion
title: Air cooled by an expander
question: Air at {{p1}} bar and {{t1}} °C expands isentropically to 1 bar ($\gamma = 1.4$). Find the outlet temperature in °C.
var: p1 | 2 | 8 | 0.5
var: t1 | 15 | 45 | 1
let: T2 = (t1 + 273.15)*(1/p1)^(0.4/1.4)
answer: T2 - 273.15
unit: °C
dp: 1
step: $T_2 = ({{t1+273.15}})\left(\dfrac{1}{ {{p1}} }\right)^{0.286} = {{T2:1}}$ K
step: $T_2 =$ **{{T2 - 273.15:1}} °C**
```

**In one breath:** throttling keeps enthalpy constant and cools a real gas only by $\mu_{JT}\Delta p$, and only inside the inversion curve. An expander that does work cools any gas strongly, by the isentropic relation.

## Steam-jet refrigeration

Water boils at whatever temperature matches its pressure: 100 °C at 1 atm, but only 10 °C at about 1.23 kPa. Hold water under that vacuum and some of it boils; the boiling takes its latent heat from the rest, which chills. That is **[[steam-jet refrigeration|steam-jet-refrigeration]]**, with water as the refrigerant.

The vacuum comes from an **[[ejector|ejector]]**: high-pressure steam from a boiler rushes through a nozzle, and the fast jet drags the vapour out of the flash chamber, then slows in a diffuser and is condensed. Warm water returning from the air-conditioning coils is sprayed into the chamber; chilled water is pumped out.

```ng-figure
id: ch06-steam-jet
title: Steam-jet refrigeration system
svg:
<svg viewBox="0 0 340 230" role="img" aria-label="Steam enters an ejector whose suction draws vapour from a flash chamber of water below; the mixture goes to a condenser; warm water enters the chamber and chilled water leaves its bottom" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,80 H100" stroke="#E0B400" stroke-width="2.5"/>
<path d="M100,60 H170 L200,72 L250,62 H270 M100,100 H170 L200,88 L250,98 H270"/>
<path d="M100,72 L130,78 L130,82 L100,88" stroke-width="1"/>
<rect x="270" y="50" width="60" height="60"/>
<path d="M280,65 H320 M280,80 H320 M280,95 H320" class="u" stroke-width="1"/>
<rect x="60" y="120" width="110" height="80"/>
<rect x="60" y="160" width="110" height="40" class="uf" opacity="0.3" stroke="none"/>
<path d="M115,120 V100"/>
<path d="M10,135 H90 M82,130 L90,135 L82,140"/>
<path d="M115,200 V215 H10"/>
<path d="M300,110 V200"/>
<g fill="currentColor" stroke="none">
<text x="12" y="72">steam</text><text x="158" y="52">ejector</text><text x="272" y="42">condenser</text>
<text x="2" y="114">warm water in</text><text x="12" y="226">chilled water out</text><text x="226" y="214">condensate to boiler</text>
</g>
</svg>
caption: The steam jet keeps the flash chamber under a deep vacuum; a little of the water boils off and chills the rest.
part: 115, 80 | Steam nozzle | High-pressure steam leaves at high velocity and entrains the vapour.
part: 220, 80 | Ejector diffuser | The mixture slows and its pressure rises to condenser pressure.
part: 115, 180 | Flash chamber | Under about 1 kPa, part of the water boils and the rest is chilled.
part: 300, 80 | Condenser | Condenses steam and flash vapour; the condensate returns to the boiler.
```

:::formula Water flashed in a chamber
$m_v\,h_{fg} = (M - m_v)\,c\,\Delta T$

so $m_v = \dfrac{M c\,\Delta T}{h_{fg} + c\,\Delta T}$
:::

:::skeleton Worked example: chilling a charge of water
**Given:** 500 kg of water chilled from 15 °C to 8 °C by flashing; $c = 4.186$ kJ/kg K; $h_{fg} \approx 2477$ kJ/kg at 8 °C.<br>
**To find:** water evaporated.<br>
**Formula:** $m_v = Mc\Delta T/(h_{fg} + c\Delta T)$ (1 mark)<br>
**Solution:** $m_v = 500 \times 4.186 \times 7/(2477 + 29.3)$ (1 mark)<br>
**Answer:** $\boxed{m_v \approx 5.85\ \text{kg}}$, barely 1.2 % of the water (1 mark)
:::

Steam-jet plants have no moving parts in the cold circuit and use a harmless refrigerant, but they need a steam supply, a big condenser and cannot go below about 4 °C before the water freezes. They suit plants that already have waste steam.

```ng-numerical
id: ch06-flash-mass
title: Water flashed to chill a tank
question: {{M}} kg of water is chilled from {{t1}} °C to {{t2}} °C by flash evaporation under vacuum ($c = 4.186$ kJ/kg K, $h_{fg} \approx 2480$ kJ/kg). Find the mass of water evaporated.
var: M | 100 | 2000 | 100
var: t1 | 12 | 20 | 1
var: t2 | 5 | 10 | 1
let: dT = t1 - t2
answer: M*4.186*dT/(2480 + 4.186*dT)
unit: kg
dp: 2
step: $\Delta T = {{dT}}$ K; $Mc\Delta T = {{M*4.186*dT:0}}$ kJ
step: $m_v = \dfrac{ {{M*4.186*dT:0}} }{2480 + {{4.186*dT:1}} } =$ **{{M*4.186*dT/(2480 + 4.186*dT):2}} kg**
```

**In one breath:** under a deep vacuum water boils at chilled-water temperatures, and the little that flashes chills the rest. A steam ejector keeps the vacuum; it suits plants with spare steam.

## Thermoelectric refrigeration

Join two different conductors in a loop and heat one junction: a voltage appears. That is the **[[Seebeck effect|seebeck-effect]]** behind every thermocouple. Run it backwards, pushing a current through the junctions from a battery, and one junction gets cold while the other gets hot: the **[[Peltier effect|peltier-effect]]**. Reverse the current and the hot and cold sides swap.

Practical modules use many couples of n-type and p-type bismuth telluride between two ceramic plates. Each couple pumps heat $\alpha I T_c$ from the cold plate, where α is the Seebeck coefficient, but two losses fight it: half the Joule heat $I^2R$ ends up at the cold side, and heat conducts back from hot to cold through the legs.

```ng-figure
id: ch06-peltier
title: A thermoelectric (Peltier) couple
svg:
<svg viewBox="0 0 340 230" role="img" aria-label="An n-type leg and a p-type leg joined at the top by a cold copper strap; their bottom ends sit on a hot plate and connect through wires to a battery" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="90" y="55" width="160" height="15" class="u" stroke-width="2"/>
<rect x="90" y="70" width="40" height="80"/><rect x="210" y="70" width="40" height="80"/>
<rect x="70" y="150" width="60" height="15"/><rect x="210" y="150" width="60" height="15"/>
<rect x="60" y="165" width="220" height="12" fill="currentColor" opacity="0.25" stroke="none"/>
<path d="M70,158 H40 V205 H150 M150,193 V217 M160,199 V211 M160,205 H300 V158 H270"/>
<path d="M170,14 V46 M164,38 L170,46 L176,38" class="u" stroke-width="2"/>
<path d="M310,170 V200 M304,192 L310,200 L316,192" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none">
<text x="104" y="114">n</text><text x="224" y="114">p</text>
<text x="180" y="30">Q<tspan font-size="8" dy="3">c</tspan></text>
<text x="96" y="46">cold side</text>
<text x="290" y="216">Q<tspan font-size="8" dy="3">h</tspan></text>
<text x="190" y="196">hot side</text>
<text x="132" y="228">+</text><text x="166" y="228">−</text>
</g>
</svg>
caption: Current flows through the n-type and p-type legs in series; heat is pumped from the top strap (cold side) to the bottom plate (hot side).
part: 170, 62 | Cold junction | Absorbs heat $Q_c$ from the space; becomes hot if the current is reversed.
part: 110, 135 | n-type leg | Carries heat with its electrons in the direction of electron flow.
part: 230, 135 | p-type leg | Carries heat with its holes; the two legs pump heat the same way.
part: 120, 171 | Hot side | Rejects $Q_h = Q_c + P$ to a heat sink with a fan.
```

```ng-draw
id: ch06-draw-peltier
title: Draw a Peltier couple and mark the heat flows
svg: ref: notes#ch06-peltier
time: 3
```

:::formula Thermoelectric cooler
$Q_c = \alpha I T_c - \tfrac{1}{2}I^2R - K\,\Delta T$

$P = \alpha I\,\Delta T + I^2R$, $\text{COP} = Q_c/P$
:::

```ng-graph
id: ch06-peltier-graph
title: Cooling of a Peltier module against current
x: current I (A) | 0 | 12
y: cooling Q_c (W) | -20 | 60
curve: Q_c | 0.05*x*Tc - 0.5*x^2*2 - 0.5*dT
slider: Tc | cold side T_c (K) | 250 | 300 | 5 | 275
slider: dT | hot minus cold ΔT (K) | 0 | 60 | 5 | 30
preset: Small ΔT | Tc=290, dT=10
preset: Large ΔT | Tc=260, dT=50
note: Module with $\alpha = 0.05$ V/K, $R = 2\ \Omega$, $K = 0.5$ W/K. Cooling peaks at $I = \alpha T_c/R$; beyond it Joule heating wins.
```

:::skeleton Worked example: a Peltier module
**Given:** $\alpha = 0.05$ V/K, $R = 2\ \Omega$, $K = 0.5$ W/K; $T_c = 275$ K, $T_h = 305$ K; $I = 4$ A.<br>
**To find:** $Q_c$, P and COP.<br>
**Formula:** $Q_c = \alpha IT_c - \tfrac12 I^2R - K\Delta T$; $P = \alpha I\Delta T + I^2R$ (1 mark)<br>
**Solution:** $Q_c = 55 - 16 - 15 = 24$ W; $P = 6 + 32 = 38$ W (1 mark)<br>
**Answer:** $\boxed{\text{COP} = 24/38 \approx 0.63}$ (1 mark)
:::

```ng-derive
id: ch06-derive-peltier
title: Derive the net cooling and COP of a thermoelectric couple
prompt: For a couple with Seebeck coefficient α, resistance R and thermal conductance K working between $T_c$ and $T_h$ with current I, derive the net cooling $Q_c$, the power P, the COP, and the current for maximum cooling.
time: 8
check: Peltier heat absorbed at the cold junction: $\alpha I T_c$ | 1
check: Half the Joule heat reaches the cold side: $-\tfrac12 I^2R$; conduction back: $-K(T_h - T_c)$ | 1
check: Power: $P = \alpha I(T_h - T_c) + I^2R$ (energy balance $Q_h = Q_c + P$) | 1
check: $\text{COP} = Q_c/P$ | 1
check: $dQ_c/dI = \alpha T_c - IR = 0$, so $I_\text{opt} = \alpha T_c/R$ | 1
```

The materials are judged by the **[[figure of merit|figure-of-merit]]** $Z = \alpha^2/(RK)$, usually quoted as ZT, about 1 for today's best. Even so, COP is well below a vapour cycle's, so Peltier coolers appear where silence, small size, no refrigerant and exact control matter more than efficiency: picnic boxes, laser diodes, laboratory instruments and electronics cabinets.

**In one breath:** a current through a junction of n- and p-type legs pumps heat $\alpha IT_c$ from the cold side; Joule heating and back-conduction subtract from it. Small, silent and exact, but with a low COP.

## The vortex tube

The **[[vortex tube|vortex-tube]]** splits compressed air into a hot stream and a cold stream with no moving parts. Air enters tangentially through a nozzle and spins along the tube wall towards a cone valve at the far end. Part of it escapes there as hot air; the rest is turned back along the core, gives energy to the outer swirl, and leaves through a small hole in a diaphragm at the inlet end as cold air.

```ng-figure
id: ch06-vortex
title: The vortex tube
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A long tube: compressed air enters tangentially near the left end, spirals along the wall to a cone valve at the right where hot air leaves, while a reversed core flow leaves through a diaphragm at the left as cold air" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,60 H300 M60,100 H300" stroke-width="2"/>
<path d="M60,60 V74 M60,86 V100" stroke-width="3"/>
<path d="M10,72 H60 M10,88 H60"/>
<path d="M300,60 L315,80 L300,100"/>
<path d="M80,140 V102 M74,110 L80,102 L86,110"/>
<path d="M90,64 Q120,98 150,64 Q180,98 210,64 Q240,98 270,64" class="u" stroke-width="2"/>
<path d="M285,80 H20 M28,75 L20,80 L28,85" stroke="#E0B400" stroke-width="2.5" stroke-dasharray="6 3"/>
<path d="M308,62 L322,44 M308,98 L322,116" class="u" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="90" y="152">compressed air</text>
<text x="6" y="60">cold air</text>
<text x="4" y="146">diaphragm</text>
<text x="284" y="36">hot air</text>
<text x="292" y="132">valve</text>
</g>
</svg>
caption: The outer swirl (blue) heats up and leaves past the cone valve; the reversed core flow (yellow) leaves cold through the diaphragm hole.
part: 80, 118 | Tangential nozzle | Compressed air enters at high speed and starts the swirl.
part: 60, 80 | Diaphragm | Small central hole: only the cold core flow can leave this end.
part: 160, 80 | Reversed core flow | Gives energy to the outer swirl and cools down.
part: 308, 80 | Cone valve | Sets how much air leaves hot, and so the cold fraction.
```

```ng-draw
id: ch06-draw-vortex
title: Draw the vortex tube with its two streams
svg: ref: notes#ch06-vortex
time: 3
```

With no work or heat crossing the tube, the inlet enthalpy is shared between the two outlets. The **[[cold fraction|cold-fraction]]** y (cold mass over inlet mass), set by the valve, trades cold-air temperature against cold-air quantity.

:::formula Vortex tube energy balance
$T_\text{in} = y\,T_c + (1 - y)\,T_h$

Cooling: $\dot Q = y\,\dot m\,c_p(T_\text{in} - T_c)$
:::

:::skeleton Worked example: a vortex tube for a cutting tool
**Given:** air in at 25 °C, 0.01 kg/s; cold fraction 0.3; cold air at −10 °C; $c_p = 1.005$ kJ/kg K.<br>
**To find:** hot-air temperature and cooling capacity.<br>
**Formula:** $T_h = (T_\text{in} - yT_c)/(1 - y)$; $\dot Q = y\dot m c_p(T_\text{in} - T_c)$ (1 mark)<br>
**Solution:** $T_h = (25 + 3)/0.7 = 40$ °C (1 mark)<br>
**Answer:** $\boxed{\dot Q = 0.003 \times 1005 \times 35 \approx 106\ \text{W}}$ (1 mark)
:::

Advantages: no refrigerant, no moving parts, instant start, light and cheap, run from the factory air line. Disadvantage: a very low COP, because compressed air is expensive. It is used for spot cooling of tools, electronic panels and workers' suits.

```ng-numerical
id: ch06-vortex-hot
title: Hot outlet of a vortex tube
question: Air enters a vortex tube at {{tin}} °C. A cold fraction of {{y}} leaves at {{tc}} °C. Find the hot-air temperature.
var: tin | 20 | 35 | 1
var: y | 0.2 | 0.7 | 0.05
var: tc | -30 | 0 | 2
answer: (tin - y*tc)/(1 - y)
unit: °C
dp: 1
step: $T_h = \dfrac{T_\text{in} - yT_c}{1 - y} = \dfrac{ {{tin}} - {{y}}({{tc}}) }{ {{1-y:2}} }$
step: $T_h =$ **{{(tin - y*tc)/(1 - y):1}} °C**
```

**In one breath:** a vortex tube splits compressed air into hot and cold streams with no moving parts; the cold fraction trades temperature against quantity. Simple and instant, but costly in compressed air.

## Magnetic refrigeration

Some materials, gadolinium and its alloys above all, warm up when a magnetic field is applied and cool when it is removed: the **[[magnetocaloric effect|magnetocaloric-effect]]**. The field lines up the material's magnetic dipoles, lowering their disorder; with no heat exchanged, the lattice must take up that entropy and warms. Remove the field and the reverse happens.

```ng-steps
id: ch06-magnetic-cycle
title: The magnetic refrigeration cycle
step: **Adiabatic magnetisation.** Apply the field with the material insulated: the dipoles line up and the material warms.
step: **Heat rejection at constant field.** Hold the field and let a fluid carry the extra heat away to the surroundings.
step: **Adiabatic demagnetisation.** Insulate again and remove the field: the dipoles scramble and the material cools below the space.
step: **Heat absorption at zero field.** The cold material takes heat from the refrigerated space; then the cycle repeats.
```

The steps mirror the vapour cycle: magnetising is the compression, removing the field the expansion. Adiabatic demagnetisation of paramagnetic salts is how laboratories reach well below 1 K; room-temperature magnetic fridges are in development, attractive because they need no refrigerant gas.

```ng-fill
id: ch06-magnetic-vs-vapour
title: Magnetic cycle against the vapour cycle
cols: Magnetic step | Vapour-cycle twin
row: Adiabatic magnetisation | [[compression]]
row: Heat rejection at constant field | [[condensation]]
row: Adiabatic demagnetisation | [[expansion]]
row: Heat absorption at zero field | [[evaporation]]
```

**In one breath:** a magnetocaloric material warms when magnetised and cools when the field is removed; a four-step cycle copies the vapour cycle. It reaches below 1 K in labs and needs no refrigerant gas.

## Solar refrigeration

Sunlight can drive refrigeration three ways. **[[Photovoltaic|photovoltaic]]** panels make DC electricity for a DC compressor: simple, the usual choice for vaccine fridges off the grid. A solar collector can boil a fluid for a small Rankine engine whose expander drives an ordinary compressor. Or the collector's hot water (about 80–130 °C) can drive an absorption chiller directly (Ch 12), replacing the compressor with heat.

:::formula Overall solar COP
$\text{COP}_\text{solar} = \dfrac{\text{cooling}}{\text{solar energy in}} = \eta_\text{collector or panel} \times \text{COP}_\text{machine}$
:::

:::skeleton Worked example: panels for a PV fridge
**Given:** cooling 1 kW with a vapour-cycle COP of 2.5; sunshine 1000 W/m²; panel efficiency 18 %.<br>
**To find:** panel area at peak sun.<br>
**Formula:** $P = \dot Q/\text{COP}$; $A = P/(G\eta)$ (1 mark)<br>
**Solution:** $P = 1000/2.5 = 400$ W (1 mark)<br>
**Answer:** $\boxed{A = 400/180 \approx 2.2\ \text{m}^2}$ (1 mark)
:::

```ng-numerical
id: ch06-solar-absorption-area
title: Collector area for a solar absorption chiller
question: A solar absorption chiller must give {{q}} kW of cooling. Collector efficiency is {{ec}}, chiller COP is {{cop}} and the sunshine is {{G}} W/m². Find the collector area.
var: q | 5 | 50 | 5
var: ec | 0.4 | 0.6 | 0.05
var: cop | 0.6 | 1.2 | 0.1
var: G | 600 | 1000 | 50
answer: q*1000/(ec*cop*G)
unit: m²
dp: 1
step: Overall COP $= {{ec}} \times {{cop}} = {{ec*cop:3}}$
step: $A = \dfrac{ {{q*1000}} }{ {{ec*cop:3}} \times {{G}} } =$ **{{q*1000/(ec*cop*G):1}} m²**
```

**In one breath:** sunlight drives refrigeration by PV panels and a DC compressor, by a solar Rankine engine, or by hot water feeding an absorption chiller. The overall COP is the collector or panel efficiency times the machine's COP.

## The cyclic systems ahead

The **air cycle** runs a gas (air) round a loop of compressor, cooler, expander and cold-space heat exchanger. Its ideal is the reversed Carnot cycle, COP $= T_1/(T_2 - T_1)$, but with air the heat exchange happens at changing temperature, so real air cycles (Bell–Coleman, Ch 7) have low COPs; they win in aircraft, where light weight and fresh air matter most.

The **vapour compression cycle** uses a liquid that boils in the evaporator and condenses in the condenser. From the compressor outlet through the condenser and receiver to the expansion valve is the *high-pressure side*; from the valve through the evaporator back to the compressor is the *low-pressure side*. Because boiling and condensing happen at nearly constant temperature, this cycle comes closest to Carnot, which is why it rules (Ch 8).

The **vapour absorption cycle** replaces the compressor with an absorber, pump and generator driven by heat (Ch 12).

:::tip On site
When a client asks for "eco cooling" with no refrigerant, check the numbers first: a Peltier cabinet or a vortex tube can use five to twenty times the electricity of a small vapour-cycle unit for the same cooling. They earn their place only where size, silence or the absence of refrigerant really matters.
:::

```ng-compare
id: ch06-methods-compare
title: Methods of refrigeration at a glance
cols: Paid by | Use
row: Ice | melting | fish boxes
row: Evaporative | evaporation | coolers, towers
row: Dry ice, LN₂ | sublimation, boiling | food transport
row: Steam-jet | flashing water | spare-steam plants
row: Peltier | current | small boxes
row: Vortex tube | compressed air | spot cooling
row: Magnetic | magnetic field | below 1 K
row: Vapour cycle | compressor work | almost all AC
```

```ng-mnemonic
id: ch06-seebeck-peltier
title: Seebeck or Peltier?
trick: "**Seebeck Sees heat, gives volts; Peltier Pushes current, gives cold**"
meaning: Seebeck: a temperature difference between junctions makes an emf (thermocouple).
meaning: Peltier: a current through the junctions makes one cold and one hot (thermoelectric cooler).
prompt: Which effect makes a thermoelectric cooler work?
```

```ng-numerical
id: ch06-carnot-air
title: Reversed Carnot COP between two temperatures
question: A reversed Carnot cycle absorbs heat at {{tl}} °C and rejects it at {{th}} °C. Find its COP.
var: tl | -30 | 5 | 1
var: th | 25 | 50 | 1
answer: (tl + 273.15)/(th - tl)
unit: (no unit)
dp: 2
step: $T_L = {{tl+273.15}}$ K; $T_H - T_L = {{th-tl}}$ K
step: $\text{COP} = \dfrac{T_L}{T_H - T_L} =$ **{{(tl + 273.15)/(th - tl):2}}**
```

**In one breath:** the air cycle, the vapour compression cycle and the absorption cycle reuse their working fluid. Vapour compression comes closest to Carnot because it boils and condenses at nearly constant temperature, so it runs almost every system.
