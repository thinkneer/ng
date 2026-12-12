# Ch 37 · Chillers for 50 °C: air- and water-cooled, screw, centrifugal and magnetic-bearing

The chiller is the most expensive single machine in most Gulf buildings and the biggest electricity user. A technical engineer is asked about it every week: why this unit trips on head pressure at 3 pm, whether a magnetic-bearing machine is worth its price, what a selection at 46 °C means when the brochure says 35 °C, which refrigerant will still be serviceable in fifteen years. This chapter builds the answers from Units A to C (the cycle, the compressor, the condenser) and turns them into product knowledge: how to read a chiller data sheet, how each compressor type behaves, what the Gulf does to each, and what to check before you sign a selection. Ch 38 then puts chillers into a plant, and Ch 39 into a district cooling network.

:::tip You need from earlier
- The vapour compression cycle on the p–h chart and its COP (Ch 8–9)
- Carnot COP $T_e/(T_c - T_e)$ and why lift costs energy (Ch 3)
- Compressor types and volumetric efficiency (Ch 13)
- Condensers and cooling towers: approach and range (Ch 14, Ch 27)
:::

## What a chiller data sheet is telling you

A **[[chiller]]** is a packaged vapour-compression (or absorption) machine that cools water, or glycol, for a building's coils. Its data sheet answers four questions: how much cooling, at what power, at which conditions, and how it behaves at part load.

**Capacity** is in kW or TR at stated water temperatures and flows. **Power input** is the compressor (plus fans for an air-cooled unit). From those come **kW/TR** and **COP** (Ch 36). The conditions matter as much as the numbers. The American rating standard, **[[AHRI 550/590|ahri-550-590]]**, rates water-cooled chillers at 44 °F (6.7 °C) leaving chilled water with 2.4 gpm per ton and 85 °F (29.4 °C) entering condenser water with 3.0 gpm per ton, and air-cooled chillers at 95 °F (35 °C) ambient. European ratings use 12/7 °C chilled water and 30/35 °C condenser water. Check the edition the specification calls up.

The flow rule hides a temperature rise. One ton is 3.517 kW; with water at about 4.19 kJ/kg K, 2.4 gpm (0.151 kg/s) per ton gives

$$\Delta T = \frac{3.517}{0.151 \times 4.19} = 5.56\ \text{K} \;(10\ ^\circ\text{F})$$

so the standard chiller makes 6.7 °C water from 12.2 °C return.

:::formula Chilled-water flow from load and ΔT
$\dot m = \dfrac{\dot Q}{c_p\, \Delta T}$

$\dot Q$ kW, $c_p$ = 4.19 kJ/kg K, $\dot m$ kg/s (≈ L/s). Slip: a smaller ΔT means more flow, more pump power and, in district cooling, a penalty.
:::

**Part load** is described by the **[[integrated part load value]]** (IPLV, or NPLV at non-standard conditions): efficiencies at 100, 75, 50 and 25 % load, weighted 1 %, 42 %, 45 % and 12 %, with the condenser relieved at lower loads (for water-cooled: 85, 75, 65 and 65 °F entering condenser water). The weights say what Ch 36 said: plants live at part load.

:::formula IPLV from part-load points
$\text{IPLV}_\text{COP} = 0.01A + 0.42B + 0.45C + 0.12D$

$\text{IPLV}_\text{kW/TR} = \dfrac{1}{\dfrac{0.01}{A} + \dfrac{0.42}{B} + \dfrac{0.45}{C} + \dfrac{0.12}{D}}$

A, B, C, D: efficiency at 100, 75, 50, 25 % load. Slip: averaging kW/TR arithmetically.
:::

A machine at 0.60, 0.52, 0.45 and 0.48 kW/TR has an IPLV of 0.482 kW/TR (COP 7.30), much better than its full-load figure. Gulf plants rarely enjoy 65 °F condenser water, so ask for NPLV at the project's real condenser conditions too.

```ng-numerical
id: ch37-iplv
title: IPLV from four part-load points
question: A chiller's data sheet gives {{A}}, {{B}}, {{C}} and {{D}} kW/TR at 100, 75, 50 and 25 % load. Find its IPLV in kW/TR.
var: A | 0.55 | 0.70 | 0.01
var: B | 0.45 | 0.60 | 0.01
var: C | 0.38 | 0.52 | 0.01
var: D | 0.40 | 0.60 | 0.01
let: S = 0.01/A + 0.42/B + 0.45/C + 0.12/D
answer: 1/S
unit: kW/TR
dp: 3
tol: 1
step: $\dfrac{0.01}{ {{A}} } + \dfrac{0.42}{ {{B}} } + \dfrac{0.45}{ {{C}} } + \dfrac{0.12}{ {{D}} } = {{S:3}}$
step: $\text{IPLV} = 1/{{S:3}} =$ **{{1/S:3}} kW/TR**, COP {{3.517*S:2}}
```

**In one breath:** a data sheet gives capacity and power at stated conditions (AHRI: 6.7 °C chilled water, 29.4 °C condenser water, 35 °C air) and part-load points weighted 1/42/45/12 % into IPLV. Standard flow, 2.4 gpm per ton, means a 5.56 K chilled-water ΔT.

## Lift: the number that rules every chiller

Ch 3 showed that the ideal COP depends only on the evaporating and condensing temperatures: $\text{COP}_\text{Carnot} = T_e/(T_c - T_e)$. The difference $T_c - T_e$ is the **[[lift]]**. Everything a chiller designer does, and everything the Gulf does to a chiller, shows up as a change of lift.

Take an evaporator at 4 °C making 6.7 °C water. An **air-cooled** condenser must be warmer than the air it rejects into, by roughly 14 K for a typical coil: at 46 °C ambient it condenses near 60 °C. A **water-cooled** condenser rejects into tower water, and a tower can cool water only towards the wet-bulb: with a 29 °C design wet-bulb, 32 °C water from the tower and 37 °C back, the refrigerant condenses near 38 °C.

<figure class="fig" id="ch37-lift">
<svg viewBox="0 0 340 220" role="img" aria-label="Temperature ladder comparing an air-cooled chiller lifting from 4 to 60 degrees and a water-cooled chiller lifting from 4 to 38 degrees" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M80,190 V52 M74,58 L80,50 L86,58" class="u" stroke-width="3"/>
<path d="M230,190 V107 M224,113 L230,105 L236,113" class="u" stroke-width="3"/>
<path d="M68,50 H92 M68,85 H92 M68,190 H92 M218,105 H242 M218,120 H242 M218,127.5 H242 M218,190 H242"/>
<path d="M68,85 H92" stroke="#E0B400" stroke-width="2.5"/>
<path d="M218,127.5 H242" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none">
<text x="40" y="18" font-weight="600">Air-cooled</text>
<text x="190" y="18" font-weight="600">Water-cooled</text>
<text x="96" y="46">Condensing 60 °C</text>
<text x="96" y="82">Air 46 °C</text>
<text x="96" y="208">Evap 4 °C</text>
<text x="248" y="98">Cond 38 °C</text>
<text x="248" y="118">CW 32 °C</text>
<text x="248" y="142">WB 29 °C</text>
<text x="248" y="208">Evap 4 °C</text>
</g>
</svg>
<figcaption>The same 4 °C evaporator lifts to about 60 °C with air at 46 °C but only to about 38 °C with tower water at a 29 °C wet-bulb. Illustrative temperatures.</figcaption>
</figure>

```ng-figure
id: ch37-lift-figure
title: Why water-cooled chillers win on efficiency
svg: ref: notes#ch37-lift
caption: Tap the two lifts and the two heat sinks.
part: 80, 140 | Air-cooled lift | About 56 K from 4 °C to 60 °C: Carnot COP about 4.9.
part: 230, 160 | Water-cooled lift | About 34 K from 4 °C to 38 °C: Carnot COP about 8.2.
part: 60, 85 | Ambient dry-bulb | The air-cooled condenser's heat sink; every degree up adds lift.
part: 210, 128 | Wet-bulb | The tower's limit; in the Gulf it is high, but still far below the dry-bulb.
```

The Carnot figures, $277/56 = 4.9$ against $277/34 = 8.2$, are ideals, but real machines keep roughly the same ratio. That is the whole case for water-cooled plants and district cooling in the Gulf. It also shows what a hot afternoon does: from 35 °C to 46 °C ambient the air-cooled ideal COP falls from about 6.2 to 4.9, a fifth, while the capacity of the same compressor also falls because the denser high-pressure gas takes more work per kilogram.

```ng-graph
id: ch37-carnot-lift
title: Ideal COP against condensing temperature
x: Condensing temperature (°C) | 30 | 70
y: Carnot COP | 2 | 12
curve: Carnot COP | (Te + 273.15)/(x - Te)
slider: Te | Evaporating temperature (°C) | 0 | 10 | 1 | 4
preset: Chilled water 6.7 °C | Te=4
preset: Warmer water 10 °C | Te=7
note: Lower lift, higher COP. Raising the evaporating temperature helps as much as lowering the condensing one.
```

:::tip On site: never compare 35 °C ratings
An air-cooled chiller rated at 35 °C is not a Gulf selection. Ask for capacity and kW at the project's design ambient (often 46 °C or more), and for the maximum ambient at which it still runs without tripping.
:::

**In one breath:** lift is condensing minus evaporating temperature, and COP falls as it grows. Air-cooled machines condense about 14 K above the air (near 60 °C on a 46 °C day); water-cooled ones condense a few degrees above tower water that follows the wet-bulb, so they lift far less.

## Air-cooled or water-cooled in the Gulf

Both are everywhere in the GCC, for good reasons on each side.

```ng-compare
id: ch37-air-vs-water
title: Air-cooled vs water-cooled chillers
cols: Air-cooled | Water-cooled
row: Heat sink | dry-bulb, 46 °C+ | tower water, near wet-bulb
row: kW/TR at peak | about 1.0–1.3 (unit) | about 0.55–0.65 (chiller)
row: Water | none | evaporation and blowdown
row: Extras | none | plant room, towers, pumps, treatment
row: Gulf risks | recirculation, sand, salt | Legionella, scale, water cost
row: Typical use | villas, low-rise | towers, malls, district
```

The efficiency figures in that table are typical ranges, not rules; always use the selection. The water-cooled advantage has a water price. A tower cools by evaporating part of the water it circulates, so make-up is unavoidable:

:::formula Cooling-tower make-up water
$E = \dfrac{\dot Q_\text{rej}}{h_{fg}}$, $B = \dfrac{E}{\text{CoC} - 1}$, make-up $M = E + B$ (+ drift)

$\dot Q_\text{rej} = \dot Q_\text{evap}(1 + 1/\text{COP})$, $h_{fg}$ ≈ 2400 kJ/kg. CoC = cycles of concentration.
:::

For 1000 TR at COP 6, heat rejected is $3517 \times (1 + 1/6) = 4103$ kW; evaporation is $4103/2400 = 1.71$ kg/s, about 6.2 m³/h. At 4 [[cycles of concentration]] the [[blowdown]] is $1.71/3 = 0.57$ kg/s and make-up about 8.2 m³/h, nearly 200 m³ a day at full load. That is why Gulf district cooling turns to treated sewage effluent (**[[TSE|treated-sewage-effluent]]**) and reverse osmosis: Empower reported that recycled water reached 9.22 % of its use in 2025, from 8.3 % the year before ([Technical Review Middle East, 24 Mar 2026](https://technicalreviewmiddleeast.com/water-a-environment/empower-boosts-recycled-water-use-in-cooling-operations)).

```ng-numerical
id: ch37-makeup
title: Cooling-tower make-up for a water-cooled plant
question: A water-cooled plant delivers {{TR}} TR at a COP of {{cop}}. Taking $h_{fg}$ = 2400 kJ/kg and {{coc}} cycles of concentration, find the make-up water in m³/h (ignore drift).
var: TR | 500 | 5000 | 250
var: cop | 5.0 | 7.0 | 0.5
var: coc | 3 | 7 | 1
let: R = TR*3.517*(1 + 1/cop)
let: E = R/2400
let: M = E*coc/(coc - 1)
answer: M*3.6
unit: m³/h
dp: 1
tol: 2
step: $\dot Q_\text{rej} = {{TR}} \times 3.517 \times (1 + 1/{{cop}}) = {{R:0}}$ kW
step: $E = {{R:0}}/2400 = {{E:3}}$ kg/s
step: $M = E\,\dfrac{\text{CoC}}{\text{CoC}-1} = {{M:3}}$ kg/s $=$ **{{M*3.6:1}} m³/h**
```

```ng-derive
id: ch37-derive-makeup
title: Derive the make-up water equation
prompt: Using a water balance and a dissolved-solids balance on a cooling tower, show that make-up $M = E\,\text{CoC}/(\text{CoC} - 1)$ when drift is neglected.
time: 6
check: Water balance: $M = E + B$ | 1
check: Solids enter only with make-up and leave only with blowdown: $M c_M = B c_B$ | 1
check: Define $\text{CoC} = c_B/c_M = M/B$ | 1
check: Eliminate B: $M = E + M/\text{CoC}$, so $M = E\,\text{CoC}/(\text{CoC}-1)$ | 1
```

**In one breath:** water-cooled chillers lift less and use far less power, but towers evaporate about 1.7 kg/s per 1000 TR and need blowdown, so TSE and recycled water matter. Air-cooled units need no water but suffer most from heat, sand and salt.

## The compressors: scroll, screw, centrifugal

The compressor decides the chiller's size range, its part-load behaviour and its faults. Ranges below are typical; makers overlap.

**Scroll** chillers (tens of tons per compressor, built up modularly to about 200 TR) are positive-displacement, simple and robust; capacity steps by switching compressors on and off, and inverter scrolls smooth it.

**Screw** chillers (roughly 70 to 500 TR) use two meshing rotors. They tolerate high lift well, which is why many air-cooled Gulf chillers are screws. Capacity is controlled by a slide valve or, better at part load, a variable-speed drive. Oil is injected to seal and cool the rotors and must be separated and returned.

**Centrifugal** chillers (about 200 to 3000+ TR per machine) raise pressure by spinning gas outward in an impeller; the pressure rise depends on the square of the **tip speed**. That makes them very efficient at their design point and at low lift, but limits how much lift one stage can make. If lift rises (dirty condenser tubes, hot tower water) or the load falls too far at high lift, the flow through the impeller becomes unstable and reverses for an instant: **[[surge]]**. It sounds like a heavy knocking, stresses the bearings and makes the controls unload or trip.

<figure class="fig" id="ch37-surge-map">
<svg viewBox="0 0 320 210" role="img" aria-label="Centrifugal compressor map: head against flow, with speed lines, a surge line on the left and an operating point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,185 H305 M30,185 V15"/>
<path d="M55,170 C70,120 90,80 125,40" stroke="#E0B400" stroke-width="2.5"/>
<path d="M80,130 C140,115 200,125 260,160" />
<path d="M100,95 C160,80 220,92 280,135" />
<path d="M120,60 C180,45 240,58 295,105" class="u"/>
<circle cx="200" cy="85" r="5" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="58" y="30">Surge line</text>
<text x="212" y="205">Flow →</text>
<text x="4" y="12">Lift ↑</text>
<text x="230" y="38">Full speed</text>
<text x="190" y="180">Lower speeds</text>
</g>
</svg>
<figcaption>Our sketch of a centrifugal map. Operate to the right of the surge line; lowering speed (VSD) at low lift keeps the machine efficient without surging.</figcaption>
</figure>

```ng-figure
id: ch37-surge-figure
title: Reading a centrifugal compressor map
svg: ref: notes#ch37-surge-map
caption: Tap the surge line, a speed line and the operating point.
part: 90, 90 | Surge line | Left of it the flow reverses: knocking, unloading, trips.
part: 200, 85 | Operating point | Design flow and lift, close to the best efficiency.
part: 270, 135 | Speed line | Each speed gives one curve; a VSD moves between them.
```

A **[[variable-speed drive]]** lets a centrifugal slow down when lift falls (cooler tower water at night, in winter or at part load), which is where its big part-load savings come from. In a Gulf summer, tower water stays warm and lift stays high, so VSD savings are smaller than in mild climates; credit them carefully in an energy model.

```ng-mnemonic
id: ch37-surge-causes
title: What pushes a centrifugal into surge
trick: **HOT L**ift
meaning: **H**igh condenser water temperature (tower or fouling); **O**ver-throttled (very low load at high lift); **T**ubes fouled; **L**ow chilled-water setpoint raising lift.
prompt: Name four causes of surge in a centrifugal chiller.
```

```ng-explain
id: ch37-explain-surge
prompt: In three lines, explain why a fouled condenser can make a centrifugal chiller surge at part load.
lines: 3
```

**In one breath:** scrolls are small and modular, screws tolerate high lift (common in air-cooled Gulf units), centrifugals are the most efficient large machines but surge when lift is high and flow low. A VSD saves most where lift falls, which in the Gulf summer it often does not.

## Magnetic-bearing, oil-free centrifugals

A **[[magnetic-bearing chiller]]** uses a small, very fast centrifugal compressor whose shaft floats in magnetic fields instead of oil-lubricated bearings, with a built-in variable-speed drive. With no oil there is no oil film on the heat-exchanger tubes, no oil heaters, pumps or separators to maintain, and no oil-return problem at low load. Friction is tiny, so part-load efficiency is excellent, and the machines are light and quiet enough to fit roofs and retrofits.

Three Gulf cautions. First, **lift**: these compressors make the most of low lift. Water-cooled at normal tower conditions they work well; air-cooled at 50 °C ambient, check the maker's lift envelope and the high-ambient rating carefully. Second, **power quality**: the drive draws [[harmonic|harmonics]] currents; DEWA and other utilities set harmonic limits at the connection, so specify the drive's harmonic performance or filters. Third, **power loss**: the bearings need power to levitate; the design stores energy (in the drive's capacitors) to bring the shaft down safely, so ask how the unit behaves in a blackout and how fast it restarts.

```ng-compare
id: ch37-compressor-compare
title: Oil-lubricated vs magnetic-bearing centrifugal
cols: Centrifugal (oil) | Magnetic-bearing
row: Size per machine | 200–3000+ TR | about 60–1500 TR
row: High lift | surge risk | check the envelope
row: Part load | vanes or VSD | built-in VSD
row: Oil system | sump, pump, heater | none
row: Gulf watch | warm tower water | harmonics, power loss
```

**In one breath:** magnetic-bearing chillers are oil-free, variable-speed centrifugals with excellent part-load efficiency and low maintenance. In the Gulf check their lift envelope at high ambient, their harmonics against the utility's limits, and how they ride through a power cut.

## Refrigerants: what a chiller will run on for twenty years

Chillers last twenty years or more, so the refrigerant is a long-term decision. Older Gulf plants used HCFC-123 in low-pressure centrifugals (Burj Khalifa's plant did; Ch 36) and HFC-134a almost everywhere else. HCFCs are being phased out under the **[[Montreal Protocol|montreal-protocol]]**; HFCs are being phased down under the **[[Kigali Amendment|kigali-amendment]]**, with the hot-climate group of countries on a later schedule. New chillers therefore use lower-GWP refrigerants:

```ng-fill
id: ch37-refrigerants
title: Chiller refrigerants worth knowing
cols: Refrigerant | Class | GWP (approx.)
row: R-134a (HFC) | A1 | [[1300–1430]]
row: R-513A (blend) | [[A1]] | about 600
row: R-1234ze(E) (HFO) | [[A2L]] | below 1
row: R-1233zd(E) (low pressure) | A1 | [[about 1]]
row: R-514A (low pressure) | [[B1]] | about 2
row: R-123 (HCFC, old) | B1 | [[about 80]]
```

[[Safety class|refrigerant-safety-class]] matters on site: A2L means mild flammability, so plant-room ventilation, leak detection and electrical rules follow the applicable safety standard; B means higher toxicity, so refrigerant monitors and alarms in the plant room are essential. GWP values differ between IPCC reports, so quote the report your rule uses.

:::tip On site: the refrigerant is part of the warranty
Ask the supplier to confirm refrigerant availability and service support for the life of the machine, and whether the selection is drop-in or needs a different compressor. A cheap 134a chiller can be expensive to recharge late in its life.
:::

```ng-mnemonic
id: ch37-safety-class
title: Reading a safety class
trick: **Letter for lungs, number for fire**
meaning: A = lower toxicity, B = higher toxicity; 1 = no flame spread, 2L = mildly flammable, 2 = flammable, 3 = highly flammable.
prompt: What do the letter and the number of a refrigerant safety class mean?
```

**In one breath:** HCFC-123 is being phased out and HFC-134a phased down, so new chillers use R-513A, R-1234ze(E), R-1233zd(E) or R-514A. Read the safety class: A2L brings flammability rules, B brings toxicity monitoring.

## Selecting a chiller for a Gulf project

A selection is a set of choices you can defend clause by clause in a submittal (Ch 45). A senior engineer works through it in this order.

```ng-steps
id: ch37-selection
title: Selecting a chiller, step by step
step: **Load and diversity:** the block load from the load calculation, not the sum of zone peaks; number of chillers and standby (often N+1).
step: **Water temperatures and ΔT:** chilled-water supply and return (or the district cooling interface); a larger ΔT means smaller pumps and pipes.
step: **Heat sink at design:** the project's design ambient for air-cooled (and maximum running ambient), or design wet-bulb, approach and tower range for water-cooled.
step: **Fouling and water quality:** fouling factors as specified; higher condenser fouling allowance where TSE or hard water is used.
step: **Efficiency:** full-load kW/TR at design, NPLV at site conditions, and the minimums in the adopted ASHRAE 90.1 edition.
step: **Refrigerant and safety:** GWP path, safety class, plant-room requirements.
step: **Site realities:** coil coatings for salt, spacing against hot-air recirculation, sound at the boundary, harmonics, power-loss behaviour, service access.
```

:::tip On site: hot-air recirculation
Air-cooled chillers packed close together or against walls breathe their own discharge air. The coil then sees several degrees above ambient, head pressure climbs and the unit trips on the hottest afternoon. Follow the maker's clearances, and model the roof if units sit in a well.
:::

```ng-numerical
id: ch37-flow-dt
title: Chilled-water flow and the ΔT penalty
question: A building needs {{TR}} TR. Find the chilled-water flow in L/s at a ΔT of {{dt}} K, and say how much more flow is needed than at 5.5 K.
var: TR | 200 | 3000 | 100
var: dt | 3.0 | 5.0 | 0.5
let: Q = TR*3.517
let: m = Q/(4.19*dt)
let: m0 = Q/(4.19*5.5)
answer: m
unit: L/s
dp: 1
tol: 2
step: $\dot Q = {{TR}} \times 3.517 = {{Q:0}}$ kW
step: $\dot m = \dfrac{ {{Q:0}} }{4.19 \times {{dt}} } =$ **{{m:1}} L/s**
step: At 5.5 K: {{m0:1}} L/s, so {{(m/m0 - 1)*100:0}} % more flow
```

**In one breath:** select from block load with standby, set ΔT and the real heat sink, allow for fouling, check full-load and site part-load efficiency against ASHRAE 90.1, choose a refrigerant with a future, then deal with salt, recirculation, sound, harmonics and power loss.

## Faults you will meet in a Gulf summer

Most chiller calls on a hot afternoon fall into a few families. Knowing the physics behind each lets you ask the right first question.

**High head pressure trips** (air-cooled): dirty or sand-packed condenser coils, failed condenser fans, hot-air recirculation, overcharge or non-condensables. First look: [[condenser approach]] (condensing temperature minus air-on temperature) against the selection.

**Surge or unloading** (centrifugal): warm or low-flow condenser water, fouled tubes, tower fans off. First look: entering condenser water temperature and condenser approach.

**Low-flow and freeze trips:** a closed valve, air in the system, a stuck pump or a flow switch out of adjustment. First look: evaporator pressure drop against the selection's design flow.

**Capacity short of the selection:** fouling, low refrigerant charge, wrong water flow, or a selection that was only ever true at 35 °C. First look: compare the chiller's measured kW, flow and ΔT with the submittal at today's conditions.

**Low ΔT:** the chiller is fine, the building is not: three-way valves, bypasses, dirty or oversized coils (Ch 38).

```ng-steps
id: ch37-head-pressure
title: Diagnosing a high head-pressure trip
step: **Read the alarm history:** time of day, ambient, load and which circuit tripped.
step: **Check condenser approach:** condensing temperature minus air-on (or water-on) temperature against the selection.
step: **Look and listen at the condenser:** fans all running, coils clean, no hot discharge air re-entering.
step: **Check the refrigerant side:** subcooling and superheat for charge; non-condensables if approach is high but coils are clean.
step: **Fix, then trend:** clean, repair or re-space; trend head pressure through the next hot afternoon before closing the call.
```

```ng-explain
id: ch37-explain-trip
prompt: In three lines, explain why a dirty condenser coil both cuts capacity and raises the power of an air-cooled chiller.
lines: 3
```

**In one breath:** high head pressure (coils, fans, recirculation, charge), surge (warm or fouled condenser), low-flow trips, capacity shortfall and low ΔT cover most Gulf chiller calls. Start every diagnosis from the condenser approach and the selection sheet.
