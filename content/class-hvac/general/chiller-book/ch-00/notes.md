# Ch 0 · Before the chiller: water, boiling, the cycle and the air

An air-cooled chiller does one job. It takes heat out of water and throws it into the outdoor air. Every later chapter leans on four ideas: water carries heat, pressure sets the boiling point, a cycle moves heat uphill, and the air must carry it away. This primer teaches just enough of each. Work every number on paper.

:::tip Three big ideas
1. **Water carries heat by flow times temperature difference.** Halve the difference and you need twice the water.
2. **Inside a chiller, pressure is temperature.** Where liquid and vapour sit together, the pressure fixes the temperature, and the reverse.
3. **A hotter afternoon means a harder lift.** The condenser must run hotter than the air, so capacity falls and power rises.
:::

:::tip You need from earlier
- Pressure as force per area, in pascals and bar (school physics)
- Heat, specific heat and latent heat of boiling (school physics)
- Kelvin: °C + 273.15 (school physics)
- Air density and mass flow (AHU book Ch 0, *Air as a gas*)
:::

## The puzzle: too much pressure, too little cooling

The project in this book is the same coastal hospital as the AHU book. Its four rooftop chillers make the cold water for the FAHUs and the room units.

One June afternoon, 46 °C in the shade, chiller CH-02 is stopped for an hour of service. The gauges on both refrigerant circuits read about 11 bar. In March, stopped on a 25 °C morning, they read under 6 bar. The technician writes "pressure far too high: overcharged" and takes refrigerant out of circuit 1.

In July, circuit 1 trips on low pressure most afternoons. CH-02 cannot hold its 6 °C water.

```ng-explain
id: ch00-guess
prompt: Before reading on, write your guess on paper. Was the chiller really overcharged in June? What would you have checked first?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a pressure means nothing until you know the temperature it belongs to; this chapter shows how to read one as the other.

## Water carries the heat

The building's heat comes back to the chiller in warm water. The chiller cools it and sends it out again. The heat carried depends on three things: how much water flows, its specific heat, and how much its temperature falls.

:::formula Heat carried by water
$\dot Q = \dot m \, c_p \, \Delta T$

$\dot m$ in kg/s, $c_p \approx 4.19$ kJ/(kg·K) for water, $\Delta T$ in K gives kW.
:::

Each hospital chiller is rated 1200 kW. Water comes back at 13 °C and leaves at 6 °C: a **7 K** difference. So:

- water flow $= 1200 / (4.19 \times 7) \approx$ **41 kg/s**, about **41 litres a second**;
- in a 200 mm pipe, that is about **1.3 m/s**.

Chiller people also speak in [[tons of refrigeration|ton-of-refrigeration]]. One ton is about 3.517 kW, so 1200 kW is about **341 tons**.

The temperature difference matters most. If the building sends water back at 10 °C instead of 13, the same 41 L/s carries only about 515 kW. The chiller is ready for 1200 kW and gets less than half. Ch 9 comes back to this.

```ng-numerical
id: ch00-num-flow
title: Water flow from load
question: A chiller cools {{Q}} kW of water load with a {{dT}} K temperature difference. What water flow does it need?
var: Q | 300 | 1800 | 50
var: dT | 4 | 9 | 0.5
answer: Q/(4.19*dT)
unit: L/s
dp: 1
tol: 2
step: $\dot m = \dfrac{\dot Q}{c_p \, \Delta T} = \dfrac{ {{Q}} }{4.19 \times {{dT}} }$
step: $\dot m =$ **{{Q/(4.19*dT):1}} kg/s**, about the same in L/s
```

```ng-mnemonic
id: ch00-m-c-dt
title: What water carries
trick: **"Em-see-delta-tee"**
meaning: heat = mass flow × specific heat × temperature difference. Halve the difference and you need twice the flow.
prompt: What three things set the heat carried by water?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Water's specific heat is about 4.19–4.20 kJ/(kg·K) between 5 and 15 °C, and its density about 1000 kg/m³, so kg/s and L/s are nearly equal. 1 ton of refrigeration = 12 000 Btu/h ≈ 3.517 kW. A 200 mm (8 in, schedule 40) steel pipe has a bore of about 203 mm: 0.041 m³/s ÷ 0.0323 m² ≈ 1.27 m/s. $1200/(4.19 \times 7) = 40.9$; $41 \times 4.19 \times 3 \approx 515$ kW.

</details>

**In one breath:** water carries heat as $\dot m\,c_p\,\Delta T$; a 1200 kW chiller at 13 → 6 °C needs about 41 L/s; a small temperature difference starves the chiller of load.

## Boiling depends on pressure

Water boils at 100 °C at sea level. On a high mountain it boils cooler; in a pressure cooker, hotter. Every liquid behaves this way. For each pressure there is one boiling temperature: the [[saturation temperature|saturation-temperature]].

A chiller uses a [[refrigerant]] chosen to boil cold at a pressure that is easy to hold. The hospital chillers use **R-134a**:

| R-134a saturated at | Absolute pressure | Gauge reading |
|---|---|---|
| 4 °C | 3.4 bar | 2.4 bar |
| 25 °C | 6.7 bar | 5.6 bar |
| 46 °C | 11.9 bar | 10.9 bar |
| 60 °C | 16.8 bar | 15.8 bar |

Two rules follow:

- **Where liquid and vapour sit together, pressure fixes temperature.** Read the pressure, look up the table, and you know the temperature inside.
- **A [[gauge pressure|gauge-pressure]] is absolute minus the air's.** Gauges read about 1 bar less than the table's [[absolute pressure|absolute-pressure]].

So a chiller boils its refrigerant at low pressure (cold) in one place and condenses it at high pressure (hot) in another. That is the whole trick.

```ng-fill
id: ch00-fill-sat
title: Read pressure as temperature (R-134a)
cols: Gauge reads | Absolute | Saturation temperature
row: 2.4 bar | [[3.4 bar]] | [[4 °C]]
row: 5.6 bar | 6.7 bar | [[25 °C]]
row: [[10.9 bar]] | 11.9 bar | 46 °C
row: 15.8 bar | [[16.8 bar]] | [[60 °C]]
```

```ng-mnemonic
id: ch00-p-is-t
title: Reading a refrigerant gauge
trick: **Pressure is temperature**
meaning: where liquid and vapour meet, a pressure maps to one temperature. Add about 1 bar to a gauge reading first.
prompt: What does a refrigerant pressure tell you where liquid and vapour meet?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Saturation pressures computed with the open-source CoolProp library (version 6, R-134a equation of state): 2.93 bar at 0 °C, 3.38 at 4 °C, 6.65 at 25 °C, 11.90 at 46 °C, 16.82 at 60 °C (absolute). Gauge = absolute − 1.013 bar at sea level. Makers print the same relation as a pressure–temperature chart.

</details>

**In one breath:** each pressure has one boiling temperature; R-134a boils at 4 °C at 3.4 bar and condenses at 60 °C at 16.8 bar; add about 1 bar to a gauge reading before you use the table.

## The cycle in four steps

The [[vapour-compression cycle|vapour-compression-cycle]] moves heat from cold water to hot air. The refrigerant goes round a loop of four parts: the [[evaporator]], the [[compressor]], the [[condenser]] coil and the [[expansion valve|expansion-valve]].

<figure class="fig" id="ch00-cycle">
<svg viewBox="0 0 360 244" role="img" aria-label="Vapour-compression cycle: evaporator at the bottom with water, compressor on the right, condenser coil at the top with air, expansion valve on the left" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="110" y="190" width="140" height="30" class="u"/>
<rect x="110" y="22" width="140" height="30" class="u"/>
<circle cx="290" cy="120" r="16" stroke="#E0B400" stroke-width="2.2"/>
<path d="M250,205 H290 V136 M290,104 V37 H250 M110,37 H60 V112 M60,128 V205 H110"/>
<path d="M52,112 L68,128 M52,128 L68,112 M52,112 H68 M52,128 H68" stroke-width="1.8"/>
<path d="M286,170 L290,162 L294,170 M286,72 L290,64 L294,72 M64,74 L60,82 L56,74 M64,170 L60,178 L56,170"/>
<path d="M95,236 H128 M123,232 L128,236 L123,240 M232,236 H265 M260,232 L265,236 L260,240" stroke-width="1.2"/>
<path d="M160,18 V6 M156,10 L160,6 L164,10 M200,18 V6 M196,10 L200,6 L204,10" stroke-width="1.2"/>
<g fill="currentColor" stroke="none">
<text x="140" y="210">evaporator</text>
<text x="130" y="42">condenser coil</text>
<text x="222" y="98">compressor</text>
<text x="4" y="150">expansion</text>
<text x="4" y="162">valve</text>
<text x="210" y="12">hot air out</text>
<text x="8" y="240">13 °C in</text>
<text x="272" y="240">6 °C out</text>
<text x="300" y="186">vapour</text>
<text x="300" y="60">hot gas</text>
<text x="66" y="186">cold mix</text>
<text x="66" y="62">liquid</text>
</g>
</svg>
<figcaption>The four parts of a chiller's refrigerant loop (our own drawing). Water passes the evaporator at the bottom; outdoor air passes the condenser coil at the top. The compressor (yellow) is the only part that takes electrical power.</figcaption>
</figure>

```ng-figure
id: ch00-cycle-parts
title: Label the cycle
svg: ref: notes#ch00-cycle
caption: Tap each pin; then say what the refrigerant is doing there.
part: 122, 198 | Evaporator | Low pressure: refrigerant boils at about 4 °C and takes heat from the water.
part: 293, 128 | Compressor | Raises the vapour from about 3.4 to 16.8 bar; uses the power.
part: 238, 28 | Condenser coil | High pressure: hot gas cools and condenses at about 60 °C, heating the outdoor air.
part: 60, 120 | Expansion valve | Drops the liquid to low pressure; some flashes, the mix runs cold.
```

```ng-steps
id: ch00-four-steps
title: Once round the loop
step: **Evaporate.** Cold liquid at low pressure boils in the evaporator, taking heat from the water. It leaves as vapour a few degrees warmer than boiling: that extra is the superheat.
step: **Compress.** The compressor squeezes the vapour from low pressure to high. Its temperature jumps; this hot gas is now hotter than the outdoor air.
step: **Condense.** In the condenser coil, fans push outdoor air across. The gas cools, condenses to liquid and cools a few degrees more: that extra is the subcooling.
step: **Expand.** The expansion valve drops the liquid back to low pressure. Part of it flashes to vapour and the mix falls to the boiling temperature. Back to step 1.
```

```ng-draw
id: ch00-draw-cycle
title: Draw the loop
svg: ref: notes#ch00-cycle
time: 4
```

[[Superheat|superheat]] and [[subcooling]] are a technician's two best readings. Superheat proves no liquid reaches the compressor. Subcooling proves the liquid line holds liquid only. Both are worked out the same way: a measured pipe temperature against the saturation temperature from the pressure.

```ng-explain
id: ch00-explain-cycle
prompt: In three lines, explain why the compressor is the only part that needs power, and why the hot gas must be hotter than the outdoor air.
lines: 3
```

**In one breath:** refrigerant boils at low pressure in the evaporator (taking heat from water), is compressed, condenses at high pressure in the coil (giving heat to air) and is dropped back through the expansion valve; superheat and subcooling prove each side.

## Heat in, heat out, and the price of lift

Energy is not lost. Everything the chiller takes from the water, plus the compressor's power, goes into the outdoor air:

:::formula Heat rejected
$\dot Q_{rej} = \dot Q_{evap} + P_{comp}$
:::

The ratio of cooling to power is the [[coefficient of performance|coefficient-of-performance]]. Chiller data sheets in the Gulf often call it [[EER|energy-efficiency-ratio]], or quote [[kW per ton|kw-per-ton]]:

:::formula COP and kW per ton
$\text{COP} = \dot Q_{evap} / P$, and $\text{kW/ton} = 3.517 / \text{COP}$
:::

How far the heat is lifted sets the best possible COP. The [[lift]] is the gap between condensing and evaporating temperatures. An ideal machine reaches:

:::formula Ideal (Carnot) COP
$\text{COP}_{ideal} = \dfrac{T_{evap}}{T_{cond} - T_{evap}}$

Temperatures in kelvin.
:::

For the project, evaporating at 4 °C and condensing at 60 °C: $277.15/56 \approx$ **4.9**. A real cycle with a good screw compressor gets about **2.6**, roughly half. Its heat rejected is $1200 + 1200/2.6 \approx$ **1660 kW**.

Now the hotter afternoon. The condenser must run hotter than the air (about 14 K here). On a 35 °C day it condenses near 50 °C; on a 46 °C day near 60 °C. In our cycle model:

- each kilogram of refrigerant cools about **11 % less** (more of the liquid flashes at the valve);
- each kilogram needs about **18 % more** compressor work;
- the COP falls from about **3.4 to 2.6**.

A hotter afternoon costs capacity **and** power at once.

```ng-graph
id: ch00-graph-carnot
title: Ideal COP as the outdoor air heats up
x: Outdoor air (°C) | 25 | 55
y: Ideal COP | 0 | 12
curve: Ideal COP | (Te+273.15)/(x+a-Te)
slider: Te | Evaporating (°C) | 0 | 10 | 1 | 4
slider: a | Condenser approach (K) | 8 | 20 | 1 | 14
preset: Project day | Te=4, a=14
note: Each degree of outdoor air adds a degree of lift. Drag the approach: a dirty coil (higher approach) costs the same as a hotter day.
```

```ng-numerical
id: ch00-num-cop
title: Ideal COP and heat rejected
question: A chiller evaporates at {{Te}} °C and condenses at {{Tc}} °C. It cools {{Q}} kW at a real COP of half the ideal. Find the heat it throws into the air.
var: Te | 2 | 8 | 1
var: Tc | 48 | 66 | 1
var: Q | 400 | 1600 | 100
let: ci = (Te+273.15)/(Tc-Te)
answer: Q + Q/(ci/2)
unit: kW
dp: 0
tol: 2
step: $\text{COP}_{ideal} = \dfrac{ {{Te}}+273.15 }{ {{Tc}} - {{Te}} } = {{ci:2}}$; real ≈ {{ci/2:2}}
step: $P = {{Q}}/{{ci/2:2}} = {{Q/(ci/2):0}}$ kW
step: $\dot Q_{rej} = {{Q}} + {{Q/(ci/2):0}} =$ **{{Q + Q/(ci/2):0}} kW**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our cycle model, computed with CoolProp for R-134a: evaporating 4 °C, 5 K superheat, 5 K subcooling, compressor isentropic efficiency 0.70. Condensing at 50 °C: refrigerating effect 141.6 kJ/kg, work 41.6 kJ/kg, COP 3.40. At 60 °C: 126.1 kJ/kg, 49.0 kJ/kg, COP 2.58. Real machines differ by design; the trend, not the digits, is the lesson. Fan power is not included. The approach of about 14 K is our round value for this primer; Ch 5 and Ch 12 use the maker's figures.

</details>

**In one breath:** heat rejected is cooling plus compressor power; COP is cooling over power; the lift from evaporating to condensing sets the ideal COP; a hotter afternoon raises the lift, so capacity falls and power rises.

## The air carries the heat away

The condenser fans push outdoor air across the coil. The air warms as it goes. Like water, it carries heat by mass flow, specific heat and temperature rise:

:::formula Heat into the condenser air
$\dot Q_{rej} = \dot m_{air} \, c_{p,air} \, \Delta T_{air}$

$c_{p,air} \approx 1.006$ kJ/(kg·K).
:::

Each hospital chiller throws about 1660 kW into the air. If the air warms by 10 K:

- air mass $= 1660/(1.006 \times 10) \approx$ **165 kg/s**;
- at 46 °C (about 1.11 kg/m³), about **150 m³/s**. That is roughly 27 times the airflow of one of the hospital's FAHUs.

That warm air must leave and not come back. If a chiller breathes its own exhaust, or its neighbour's, its "outdoor air" is several degrees hotter than the weather. Every degree raises the lift. Ch 12 shows how layout and spacing stop this.

```ng-numerical
id: ch00-num-air
title: Condenser airflow
question: A chiller rejects {{Q}} kW. The air enters at {{Ta}} °C and warms by {{dT}} K. Find the airflow in m³/s (air density from the gas law at the entering temperature).
var: Q | 500 | 2000 | 50
var: Ta | 30 | 50 | 1
var: dT | 8 | 14 | 1
let: rho = 101325/(287*(Ta+273.15))
let: m = Q/(1.006*dT)
answer: m/rho
unit: m³/s
dp: 0
tol: 2
step: $\dot m = {{Q}}/(1.006 \times {{dT}}) = {{m:1}}$ kg/s
step: $\rho = 101\,325/(287 \times ({{Ta}}+273.15)) = {{rho:3}}$ kg/m³
step: $q = {{m:1}}/{{rho:3}} =$ **{{m/rho:0}} m³/s**
```

```ng-mnemonic
id: ch00-hot-air-back
title: The chiller's worst enemy on a roof
trick: **Never breathe your own breath**
meaning: hot exhaust air drawn back into the coil raises the condensing temperature, exactly like a hotter day.
prompt: Why must a chiller's hot exhaust air not return to its coils?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

$1660/(1.006 \times 10) = 165$ kg/s; $\rho = 101\,325/(287 \times 319.15) = 1.106$ kg/m³; $165/1.106 \approx 149$ m³/s. The FAHU airflow is 5.5 m³/s (AHU book Ch 1): $149/5.5 \approx 27$. A 10 K air rise is our round value; makers choose coil and fans to set it.

</details>

**In one breath:** the condenser air carries cooling plus power away as $\dot m\,c_p\,\Delta T$; a 1200 kW chiller moves about 150 m³/s of air; air that comes back hot raises the lift like a hotter day.

## Site walk

Find any running air-cooled chiller, or a large split unit's outdoor unit, with its technician. Photos stay on your phone.

1. **Find the chilled-water pipes.** Read the two thermometers: in and out. What is the difference?
2. **Find the suction and discharge gauges** on one circuit, or the controller's screen. Turn each pressure into a temperature with the table.
3. **Feel the air leaving the fans** with your hand, carefully. How much hotter than the shade is it?
4. **Find the compressor's name plate.** Note the refrigerant and the electrical rating.
5. **Look for anything that would send hot air back**: a wall, a screen, another chiller close by.

```ng-explain
id: ch00-explain-walk
prompt: After your walk, write on paper the water temperature difference you saw, the two saturation temperatures from the gauges, and the lift between them.
lines: 3
```

**In one breath:** at any chiller you can see the water's ΔT (the thermometers), pressure as temperature (the gauges), the lift (their gap), the heat leaving (the fan air) and the risk of recirculation (what stands around it).

## Project file: the hospital plant in numbers

The project every chapter follows is imagined, not a real job: the same 300-bed hospital on a Gulf coast, about 800 m from the sea, as the AHU book. On its roof stand **four air-cooled screw chillers**, CH-01 to CH-04: three run on the hottest day, one is standby. Ch 1 introduces them fully. Their numbers, from this primer:

| Quantity (per chiller) | Value |
|---|---|
| Rated capacity at 46 °C air | 1200 kW (about 341 tons) |
| Chilled water | 13 → 6 °C, about 41 L/s |
| R-134a evaporating | about 4 °C, 3.4 bar absolute |
| R-134a condensing, 46 °C day | about 60 °C, 16.8 bar absolute |
| Ideal COP / our cycle model | about 4.9 / about 2.6 |
| Heat into the air | about 1660 kW |
| Condenser air, 10 K rise | about 150 m³/s |

**The puzzle, solved.** A stopped chiller is a closed box of R-134a with liquid and vapour together. After an hour off, it settles to roughly the temperature around it. So its pressure is simply the saturation pressure at that temperature:

- **March, 25 °C:** about 6.7 bar absolute, **5.6 on the gauge**. Normal.
- **June, 46 °C:** about 11.9 bar absolute, **10.9 on the gauge**. Also normal: the "11 bar" was just a hot day.

The chiller was not overcharged. The technician read pressure without temperature. Taking refrigerant out left circuit 1 **short**. With too little liquid, vapour reaches the expansion valve, less liquid feeds the evaporator, the evaporating pressure falls, and the low-pressure switch trips on the hardest afternoons.

The right check is done **running**, at steady load: subcooling at the condenser outlet and superheat at the evaporator outlet, against the maker's figures. The fix: find any leak, weigh in the charge to the name plate, and check subcooling. Ch 7 shows how.

```ng-explain
id: ch00-explain-project
prompt: On paper, write what a stopped R-134a chiller's gauges should read on a 35 °C morning, and the two running readings that prove the charge instead.
lines: 4
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The service event is imagined for this project. The physics is standard: a closed system holding liquid and vapour sits at the saturation pressure of its temperature; a stopped unit in sun can run warmer than the shade air. R-134a at 35 °C: 8.87 bar absolute, about 7.9 gauge (CoolProp).

</details>

**In one breath:** the hospital's four chillers each cool 1200 kW of water from 13 to 6 °C, boiling R-134a at about 4 °C and condensing it near 60 °C on a 46 °C day; a stopped chiller's pressure only tells you its temperature, and charge is judged running, by subcooling and superheat.
