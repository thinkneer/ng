# Ch 0 · Before the AHU: air, water vapour, heat and fans

Every later chapter leans on four ideas: air has mass, air carries water, heat flows through walls, and a fan pushes against resistance. This primer teaches just enough of each to read the rest of the book. Work every number on paper.

:::tip Three big ideas
1. **Mass does the work, not volume.** Air carries heat and water by the kilogram. A fan moves cubic metres; convert them.
2. **Dew point decides where water appears.** Any surface colder than the air's dew point gets wet, whatever the air temperature.
3. **A fan settles where its curve meets the system's.** Add resistance and the airflow falls, unless the fan works harder.
:::

:::tip You need from earlier
- Pressure as force per area, in pascals (school physics)
- Heat flowing from hot to cold, and specific heat (school physics)
- Squares and square roots on a calculator
:::

## The puzzle: wet at dawn, dry at noon

On the hospital roof, the steel frame line of FAHU-01's coil section is wet at 7 am. By 2 pm it is dry. Yet 2 pm is about 10 K hotter. At 7 am the air is 33 °C and sticky. At 2 pm it is 43 °C and dry.

Inside the coil section the air is 12 °C all day.

```ng-explain
id: ch00-guess
prompt: Before reading on, write your guess on paper. Why would a cold surface be wet in the cooler morning and dry in the hotter afternoon?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** whether a surface gets wet does not depend on how hot the air is; this chapter shows what it does depend on.

## Air as a gas

Air is a gas. Its **density** (kilograms per cubic metre) depends on its pressure and temperature. The gas law gives it:

:::formula Air density from the gas law
$\rho = p / (R T)$

$R$ = 287 J/(kg·K) for dry air; $T$ in kelvin (°C + 273.15); $p$ in Pa.
:::

At sea level (101 325 Pa):

- at 12 °C, air is about **1.24 kg/m³**;
- at 46 °C, about **1.11 kg/m³**.

Hot air is lighter. The same cubic metre carries less mass.

Why it matters: heat and water travel **with the mass** of air. A fan moves a **volume** per second. To get mass flow, multiply by density:

:::formula Mass flow from volume flow
$\dot m = \rho \, q$

$q$ in m³/s gives $\dot m$ in kg/s.
:::

The hospital's FAHUs each move 5.5 m³/s. At about 1.15 kg/m³ that is about **6.3 kg/s** of air.

```ng-numerical
id: ch00-num-density
title: Mass flow from volume flow
question: A fan moves {{q}} m³/s of air at {{T}} °C and 101 325 Pa. What mass flow is that?
var: q | 2.0 | 8.0 | 0.5
var: T | 10 | 46 | 2
let: rho = 101325/(287*(T+273.15))
answer: rho*q
unit: kg/s
dp: 2
tol: 2
step: $\rho = 101\,325/(287 \times ({{T}}+273.15)) = {{rho:3}}$ kg/m³
step: $\dot m = {{rho:3}} \times {{q}} =$ **{{rho*q:2}} kg/s**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

$R$ = 287 J/(kg·K) is the specific gas constant of dry air (8.314 J/(mol·K) ÷ 0.02897 kg/mol). Moist air is slightly lighter than dry air at the same temperature and pressure; the difference is about 1–2 % in Gulf summer air and is ignored in this primer.

</details>

**In one breath:** density is $p/(RT)$, so hot air is lighter; mass flow is density times volume flow; heat and water travel with the mass.

## Moist air

Outdoor air is dry air plus **water vapour**, an invisible gas. Four numbers describe how much water it holds.

- **[[Humidity ratio|humidity-ratio]]** $w$: kilograms of water per kilogram of dry air. Gulf summer air holds about 0.019 kg/kg on a hot day, 0.027 on a humid coastal night.
- **[[Relative humidity|relative-humidity]]** (RH): how close the air is to holding all the water it can, at its temperature. 100 % = saturated.
- **[[Dew point|dew-point]]**: the temperature at which this air would become saturated if cooled. **Any surface colder than the dew point gets wet.**
- **[[Enthalpy|enthalpy]]** $h$: the energy in the air, per kilogram of dry air, counting both its warmth and its water.

:::formula Enthalpy of moist air
$h = 1.006\,t + w\,(2501 + 1.86\,t)$

$t$ in °C, $w$ in kg/kg, $h$ in kJ/kg of dry air.
:::

The first term is the warmth of the dry air. The second is the water: 2501 kJ/kg is the heat locked in water vapour. That is why humid air holds so much energy.

| Air | w (kg/kg) | h (kJ/kg) |
|---|---|---|
| Hot day, 46 °C | 0.0188 | 95 |
| Humid night, 34 °C | 0.0271 | 104 |
| Off the coil, 12 °C | 0.0083 | 33 |

The humid night is cooler but holds **more** energy. Most of it is in the water.

<figure class="fig" id="ch00-chart">
<svg viewBox="0 0 340 230" role="img" aria-label="Simplified psychrometric chart: saturation curve with the hot day, humid night and off-coil points" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<path d="M30,200 H320 M30,200 V15"/>
<path d="M30,177 L36,176 L42,174 L47,172 L53,170 L59,168 L65,165 L71,163 L76,160 L82,157 L88,154 L94,151 L100,148 L105,144 L111,140 L117,136 L123,132 L129,127 L134,123 L140,117 L146,112 L152,106 L158,100 L163,94 L169,87 L175,80 L181,72 L187,64 L192,56 L198,47 L204,37 L210,27" class="u" stroke-width="2"/>
<path d="M169,87 H297" stroke-dasharray="4 3"/>
<circle cx="297" cy="87" r="5" fill="#E0B400" stroke="none"/>
<circle cx="227" cy="37" r="5" fill="currentColor" stroke="none"/>
<circle cx="100" cy="150" r="5" fill="currentColor" stroke="none"/>
<text x="250" y="110" fill="currentColor" stroke="none">hot day</text>
<text x="238" y="30" fill="currentColor" stroke="none">humid night</text>
<text x="40" y="128" fill="currentColor" stroke="none">off-coil</text>
<text x="120" y="72" fill="currentColor" stroke="none">saturation</text>
<text x="230" y="218" fill="currentColor" stroke="none">temperature →</text>
<text x="34" y="14" fill="currentColor" stroke="none">water w ↑</text>
</svg>
<figcaption>A simplified psychrometric chart (our own drawing, computed): temperature across, water content up. The curve is saturation. Move left from a point to the curve to find its dew point.</figcaption>
</figure>

```ng-figure
id: ch00-chart-parts
title: Reading the chart
svg: ref: notes#ch00-chart
caption: Tap each point.
part: 297, 95 | Hot day | 46 °C, w ≈ 0.019: dew point about 24 °C.
part: 214, 46 | Humid night | 34 °C, w ≈ 0.027: dew point about 30 °C.
part: 100, 162 | Off-coil | 12 °C, nearly saturated: w ≈ 0.008.
part: 150, 100 | Saturation curve | The most water air can hold at each temperature.
part: 200, 87 | Dew point line | Cool at constant w until you hit the curve.
```

```ng-numerical
id: ch00-num-enthalpy
title: Enthalpy of moist air
question: Air is at {{t}} °C with a humidity ratio of {{w}} kg/kg. What is its enthalpy?
var: t | 10 | 46 | 1
var: w | 0.006 | 0.028 | 0.001
answer: 1.006*t + w*(2501 + 1.86*t)
unit: kJ/kg
dp: 1
tol: 1
step: $h = 1.006 \times {{t}} + {{w}} \times (2501 + 1.86 \times {{t}})$
step: $h =$ **{{1.006*t + w*(2501 + 1.86*t):1}} kJ/kg**
```

```ng-mnemonic
id: ch00-dew-decides
title: Where water appears
trick: **Colder than dew, you'll get dew**
meaning: any surface below the air's dew point collects water, however hot the air feels.
prompt: When does a surface get wet from the air?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Values computed with standard ideal-gas moist-air relations: saturation pressure from the Magnus form $p_{ws} = 0.61094\,e^{17.625t/(t+243.04)}$ kPa (coefficients of Alduchov and Eskridge, 1996), $w = 0.622\,p_w/(p - p_w)$, and the enthalpy formula above (specific heats 1.006 and 1.86 kJ/kg·K, latent heat 2501 kJ/kg at 0 °C). The hot day (46 °C, dew point 24 °C) and humid night (34 °C, dew point 30 °C) are the project's design states from Ch 1.

</details>

**In one breath:** moist air is described by water content $w$, relative humidity, dew point and enthalpy $h = 1.006t + w(2501 + 1.86t)$; humid air holds most of its energy in its water; any surface below the dew point gets wet.

## What a coil does to air

A cooling coil is a bank of cold tubes. Air passing through cools. Where the fins are below the air's dew point, water condenses and drips off. So the coil takes out two things:

- **[[Sensible heat|sensible-heat]]:** the air's temperature falls.
- **[[Latent heat|latent-heat]]:** the air's water falls. The water leaves as condensate.

Both show in the enthalpy. The coil's load is the mass flow times the enthalpy drop:

:::formula Coil load
$\dot Q = \dot m \,(h_{on} - h_{off})$

$\dot m$ in kg/s, $h$ in kJ/kg gives kW.
:::

:::formula Condensate
$\dot m_w = \dot m \,(w_{on} - w_{off})$
:::

For the hospital FAHU with no heat recovery, on the hot day:

- load $= 6.3 \times (95 - 33) \approx$ **390 kW**;
- condensate $= 6.3 \times (0.0188 - 0.0083) \approx 0.066$ kg/s, about **240 litres an hour**.

On the humid night, the load is about **450 kW**: higher than the hot day. A FAHU is mainly a machine for taking water out of air.

```ng-numerical
id: ch00-num-coil
title: Coil load and condensate
question: A coil takes {{m}} kg/s of air from {{h1}} kJ/kg to 33 kJ/kg, and from {{w1}} kg/kg to 0.0083 kg/kg. What is the load?
var: m | 3.0 | 8.0 | 0.1
var: h1 | 60 | 104 | 2
var: w1 | 0.012 | 0.027 | 0.001
answer: m*(h1-33)
unit: kW
dp: 0
tol: 2
step: $\dot Q = {{m}} \times ({{h1}} - 33) =$ **{{m*(h1-33):0}} kW**
step: Condensate: ${{m}} \times ({{w1}} - 0.0083) \times 3600 = {{m*(w1-0.0083)*3600:0}}$ L/h
```

**In one breath:** a coil removes sensible heat (temperature) and latent heat (water); its load is $\dot m\,\Delta h$ and its condensate $\dot m\,\Delta w$; on a humid coast the night load beats the hot afternoon.

## Heat through a wall

Heat flows through a panel from the hot side to the cold side. Each layer resists it. Add the resistances; the [[U-value|u-value]] is one over the total:

:::formula U-value of a layered wall
$U = 1 / (R_{si} + \sum d/k + R_{so})$

$d$ = thickness (m), $k$ = [[thermal conductivity|thermal-conductivity]] (W/m·K), $R_{si}, R_{so}$ = surface film resistances.
:::

:::formula Heat flow and surface temperature
$q = U \, \Delta T$, and $T_{surface} = T_{out} - q\,R_{so}$
:::

Take a 50 mm foam panel ($k$ = 0.022) with films of 1/25 inside and 1/10 outside. Then $U \approx$ **0.41 W/m²·K**. On the humid night, with 12 °C inside and 34 °C outside, the heat flow is about 9 W/m². The outside skin is only about 1 K below the outdoor air: about **33 °C**. The dew point is 30 °C. **Dry.**

Now the steel frame, where there is almost no insulation. Its U is about 5 W/m²·K. The outside surface falls to about **22 °C**. That is below the 30 °C dew point. **Wet.**

This is a [[thermal bridge|thermal-bridge]]: a path where heat bypasses the insulation. Sweating follows bridges, not foam.

```ng-numerical
id: ch00-num-surface
title: Will the outside surface sweat?
question: A panel has U = {{U}} W/m²·K. Inside air is 12 °C, outside {{To}} °C. The outside film resistance is 0.1 m²·K/W. What is the outside surface temperature?
var: U | 0.3 | 6.0 | 0.1
var: To | 30 | 46 | 1
let: q = U*(To-12)
answer: To - q*0.1
unit: °C
dp: 1
tol: 2
step: $q = {{U}} \times ({{To}} - 12) = {{q:1}}$ W/m²
step: $T_s = {{To}} - {{q:1}} \times 0.1 =$ **{{To - q*0.1:1}} °C** (wet if below the dew point)
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

A one-dimensional estimate in our own numbers. Film resistances of about 0.04 m²·K/W (moving air inside) and 0.10 (outside, light wind) are typical round values; $k$ = 0.022 W/m·K is a typical polyurethane foam value (Ch 3 lists makers' figures). The frame's U of about 5 assumes steel with no thermal break; real frames vary, which is what EN 1886's thermal bridging classes measure (Ch 2).

</details>

**In one breath:** layers add their resistances and $U$ is one over the total; the outside surface sits below the outdoor air by $q\,R_{so}$; a well-insulated panel stays warm and dry, a bridge runs cold and sweats.

## What a fan does

A fan adds **pressure** to air so it can flow through filters, coils and ducts. Three pressures matter:

- **[[Static pressure|static-pressure]]:** pushes on the walls; what most gauges read.
- **[[Velocity pressure|velocity-pressure]]:** the pressure of the air's motion, $p_v = \tfrac12 \rho v^2$. At 10 m/s it is about 60 Pa.
- **[[Total pressure|total-pressure]]:** the sum.

Units: 1 mm of water ≈ 9.81 Pa, so 1000 Pa is about 102 mm of water.

**Resistance grows with the square of flow.** Double the airflow through a coil and its pressure drop rises about four times. The whole ducted system behaves like this. That is the [[system curve|system-curve]]:

:::formula System curve
$\Delta p = k \, q^2$
:::

A fan has its own **[[fan curve|fan-curve]]**: at each speed, the more air it moves, the less pressure it gives. The fan settles where the two curves cross: the **operating point**.

<figure class="fig" id="ch00-fan">
<svg viewBox="0 0 340 230" role="img" aria-label="Fan curve falling, two system curves rising, operating points where they cross" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<path d="M30,200 H325 M30,200 V20"/>
<path d="M30,41 L48,41 L66,42 L84,45 L102,48 L120,52 L138,56 L156,62 L174,69 L192,76 L210,84 L228,94 L246,104 L264,115 L282,127 L300,139 L318,153" class="u" stroke-width="2"/>
<path d="M30,200 L48,199 L66,196 L84,192 L102,186 L120,178 L138,168 L156,157 L174,144 L192,129 L210,112 L228,94 L246,74 L264,52 L282,28"/>
<path d="M30,200 L48,199 L66,196 L84,190 L102,183 L120,174 L138,162 L156,148 L174,132 L192,114 L210,94 L228,72 L246,48" stroke-dasharray="5 3"/>
<circle cx="228" cy="94" r="5" fill="#E0B400" stroke="none"/>
<circle cx="216" cy="87" r="4" fill="currentColor" stroke="none"/>
<text x="250" y="160" fill="currentColor" stroke="none">fan</text>
<text x="286" y="40" fill="currentColor" stroke="none">clean</text>
<text x="205" y="40" fill="currentColor" stroke="none">dirty</text>
<text x="230" y="218" fill="currentColor" stroke="none">airflow q →</text>
<text x="34" y="16" fill="currentColor" stroke="none">pressure Δp ↑</text>
</svg>
<figcaption>Fan curve and system curves (our own drawing, computed). Dirty filters make the system curve steeper; the operating point slides to less air.</figcaption>
</figure>

```ng-figure
id: ch00-fan-parts
title: Fan meets system
svg: ref: notes#ch00-fan
caption: Tap each part.
part: 120, 70 | Fan curve | More air, less pressure, at one speed.
part: 160, 175 | System curve, clean | Δp = k q²: the unit and ducts.
part: 190, 140 | System curve, dirty | Steeper: more resistance.
part: 250, 94 | Design point | 5.5 m³/s at 1000 Pa.
part: 196, 70 | Dirty point | About 5.2 m³/s: less air.
```

To keep the airflow when resistance rises, the fan must speed up. The **[[fan laws|fan-laws]]** say how:

:::formula Fan laws (same fan, same air)
$q \propto n, \quad \Delta p \propto n^2, \quad P \propto n^3$
:::

And the electrical power:

:::formula Fan power
$P = q \, \Delta p / \eta$
:::

The hospital FAHU: 5.5 m³/s × 1000 Pa ÷ 0.60 ≈ **9.2 kW**.

```ng-numerical
id: ch00-num-fanlaw
title: Speeding up to beat resistance
question: A fan runs at {{n}} rpm and uses {{P}} kW. It must give {{r}} % more pressure at the same system. What speed and power does it need?
var: n | 900 | 1800 | 50
var: P | 3 | 15 | 1
var: r | 5 | 30 | 5
let: s = sqrt(1 + r/100)
answer: P*s^3
unit: kW
dp: 1
tol: 2
step: Speed ratio $= \sqrt{1 + {{r}}/100} = {{s:3}}$, so $n = {{n*s:0}}$ rpm
step: $P = {{P}} \times {{s:3}}^3 =$ **{{P*s^3:1}} kW**
```

```ng-mnemonic
id: ch00-one-two-three
title: The fan laws in one line
trick: **Flow 1, pressure 2, power 3**
meaning: with speed, flow goes as the 1st power, pressure as the 2nd, power as the 3rd.
prompt: How do flow, pressure and power change with fan speed?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The curves are drawn from our own model: system $\Delta p = 33.1\,q^2$ (1000 Pa at 5.5 m³/s), dirty system 1205 Pa at 5.5 m³/s (the Ch 17 survey), fan $\Delta p = 1500 - 16.5\,q^2$. Real fan curves come from the maker's selection. The fan laws hold for the same fan in the same air density; 0.60 overall efficiency is the project value from Ch 11.

</details>

**In one breath:** a fan gives pressure; the system's resistance grows as $q^2$; the fan settles where its curve meets the system's; dirt steepens the system and cuts the air, and speeding up costs power as the cube of speed.

## Site walk

Find any running air handling unit or a large split unit's indoor coil. Photos stay on your phone.

1. **Find the outdoor air intake.** Feel the air: hot? sticky? Note the time of day.
2. **Find a cold pipe** (chilled water or refrigerant suction). Is it wet anywhere the insulation is missing?
3. **Find the condensate drain.** Is water running? That is the latent load leaving.
4. **Find a pressure gauge** across a filter. Read it in Pa or mm of water.
5. **Find the fan motor's name plate.** Note the kW and the speed.

```ng-explain
id: ch00-explain-walk
prompt: After your walk, write on paper which of the five things showed you latent heat, and which showed you the fan's pressure.
lines: 3
```

**In one breath:** around any unit you can see mass (the intake), dew point (a wet cold pipe), latent load (the drain), pressure (the gauge) and power (the name plate).

## Project file: the hospital in numbers

The project every chapter follows is imagined, not a real job. A 300-bed hospital on a Gulf coast, about 800 m from the sea. Four rooftop FAHUs, FAHU-01 to FAHU-04, each moving 5.5 m³/s of 100 % outdoor air. Ch 1 introduces it fully. Here are its numbers, from this primer:

| Quantity | Value |
|---|---|
| Mass flow per unit | about 6.3 kg/s |
| Hot day (46 °C) h | 95 kJ/kg |
| Humid night (34 °C) h | 104 kJ/kg |
| Off-coil (12 °C) h | 33 kJ/kg |
| Coil load, hot day, no recovery | about 390 kW |
| Coil load, humid night | about 450 kW |
| Fan power, 1000 Pa | about 9.2 kW |

**The puzzle, solved.** The frame line's outside surface runs well below the outdoor air because the steel frame is a thermal bridge. Using this chapter's estimate (U about 5, 12 °C inside):

- **7 am:** air 33 °C, dew point about 29 °C. Surface ≈ $33 - 5.3 \times 21 \times 0.1 \approx$ **22 °C**. Below 29 °C: **wet**.
- **2 pm:** air 43 °C, dew point about 18 °C. Surface ≈ $43 - 5.3 \times 31 \times 0.1 \approx$ **27 °C**. Above 18 °C: **dry**.

The hotter afternoon air is drier. The dew point, not the temperature, decides. Ch 2 and Ch 3 show how casings stop this.

```ng-explain
id: ch00-explain-project
prompt: On paper, work out whether the frame line sweats on the humid night (34 °C, dew point 30 °C), using the same estimate. Show the surface temperature.
lines: 4
```

**In one breath:** the hospital's FAHUs move 6.3 kg/s each; their coils work hardest on humid nights; and a cold frame line sweats whenever its surface falls below the dew point, which happens on sticky mornings, not hot afternoons.
