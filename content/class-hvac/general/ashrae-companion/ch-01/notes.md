# Ch 1 · Psychrometrics

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-01">open Fundamentals Ch 1 on this phone</a> to read it beside these notes.</aside>

Every air-conditioning job is a job on moist air. A cooling coil also pulls water out of the air; a fresh-air unit on a humid coast spends more power drying air than cooling it; a cold pipe drips because the air around it holds more water than it can keep at the pipe's temperature. [[Psychrometrics|psychrometrics]] puts numbers on all of this, by hand if you must.

:::tip Three big ideas
1. **Moist air is dry air plus a little steam,** two ideal gases sharing one space; every balance is written per kilogram of dry air.
2. **Temperature alone sets how much vapour air can hold.** Cool air far enough and it must give water up: that temperature is its dew point.
3. **Every process is two balances:** a mass balance on water and an energy balance on enthalpy. The psychrometric chart only draws them.
:::

:::tip You need from earlier
- The steady-flow energy equation and the ideal gas law (HVAC Mastery Ch 1)
- Saturation, latent heat and steam tables (HVAC Mastery Ch 2)
- Sensible and latent heat in a coil (HVAC Mastery Ch 4)
- The IIT Kharagpur lessons on [psychrometry](#/hvac/rac-iitkgp/ch-27) and [psychrometric processes](#/hvac/rac-iitkgp/ch-28), if you want a second telling
:::

## Moist air: two gases in one space

Room air is mostly **dry air** (nitrogen, oxygen, argon, a little CO₂), treated as one gas of molar mass 28.97 kg/kmol, plus a few per cent by mass of **water vapour**, 18.02 kg/kmol. At HVAC pressures and temperatures both are [[ideal gases|ideal-gas]] to well within one per cent.

Two ideal gases in one box ignore each other: each fills the volume and pushes on the walls as if alone. That pressure is its **[[partial pressure|partial-pressure]]**, and the total is their sum (Dalton's law).

:::formula Dalton's law for moist air
$p = p_a + p_w$

$p$ total (barometric) pressure, $p_a$ dry-air partial pressure, $p_w$ vapour partial pressure, all in kPa. Slip: using the gauge pressure of a duct instead of the absolute pressure.
:::

The water changes all the time: a coil removes it, people breathe it out, a humidifier adds it. The dry air through a duct does not. So everything is counted **per kilogram of dry air**, and a balance never has to track a mass that changes from inlet to outlet.

The total pressure falls with height. The US Standard Atmosphere cools by 6.5 K per km from 288.15 K at sea level; with the hydrostatic equation and the ideal gas law that gives:

:::formula Standard pressure at height z
$p = 101.325\left(1 - \dfrac{0.0065\,z}{288.15}\right)^{5.256}$

$z$ in m, $p$ in kPa. The exponent is $gM/(RL)$ for air. Slip: forgetting it at all; at 1600 m the pressure is about 83.5 kPa, 18 % below sea level.
:::

```ng-numerical
id: ch01-altitude-pressure
title: Barometric pressure at a site
question: A project sits {{z}} m above sea level. Find the standard barometric pressure there.
var: z | 200 | 2400 | 100
let: p = 101.325*(1 - 0.0065*z/288.15)^5.256
answer: p
unit: kPa
dp: 1
tol: 1
step: $p = 101.325\left(1-\dfrac{0.0065\times {{z}}}{288.15}\right)^{5.256}$
step: $p =$ **{{p:1}} kPa**
```

<aside class="side-note"><b>Side note:</b> engineers first got a working set of these relations from Willis Carrier, who presented his <i>Rational Psychrometric Formulae</i> to the American Society of Mechanical Engineers on 8 December 1911 (<a href="https://iifiir.org/en/news/100th-anniversary-of-psychrometrics">IIR</a>). The chart on every HVAC engineer's desk grew out of that paper.</aside>

**In one breath:** moist air is dry air and water vapour sharing one volume; their partial pressures add to the barometric pressure. Count everything per kg of dry air, because the dry air is the one mass that does not change, and correct the pressure for the site's height.

## How much vapour air can hold

Water in a closed box at 25 °C evaporates until as many molecules return as leave. The vapour pressure then is the **saturation pressure** $p_{ws}$, set by temperature alone; the air is a bystander. Vapour in air cannot exceed $p_{ws}$ without condensing, which is what "air can hold so much water" really means.

The rise with temperature is steep. From the Clausius–Clapeyron relation, $d(\ln p_{ws})/dT = h_{fg}/(R_w T^2)$, and with $h_{fg}$ near 2450 kJ/kg the pressure roughly doubles every 11 K near room temperature. Our own numbers from the IAPWS formulation for water ([IAPWS releases](https://iapws.org/release)): 1.23 kPa at 10 °C, 2.34 kPa at 20 °C, 4.25 kPa at 30 °C, 7.38 kPa at 40 °C and 12.35 kPa at 50 °C.

For hand work, a Magnus-type fit is enough. Alduchov and Eskridge fitted one to the accurate formulations in 1996 ([OSTI report 548871](https://www.osti.gov/biblio/548871)); over 0–50 °C we checked it against IAPWS and it stays within 0.3 %.

:::formula Saturation pressure over water (Magnus fit)
$p_{ws} \approx 0.61094\,\exp\!\left(\dfrac{17.625\,t}{t + 243.04}\right)$

$t$ in °C, $p_{ws}$ in kPa. Over 0–50 °C within 0.3 % of IAPWS. Slip: using it below 0 °C over ice, where a different fit applies.
:::

Two small notes. Below 0 °C use the lower curve over ice. And real moist air saturates about 0.4 % above pure water's pressure at sea level, the **[[enhancement factor|enhancement-factor]]**: it matters to calibration labs, not coil selection, and our hand numbers stay within 0.5 % of a full real-gas model.

```ng-graph
id: ch01-w-curve
title: How much water air holds, by temperature and pressure
x: Dry-bulb temperature (°C) | 0 | 50
y: Humidity ratio W (g/kg) | 0 | 40
curve: W at chosen RH | 622*phi*0.61094*exp(17.625*x/(x+243.04))/(P - phi*0.61094*exp(17.625*x/(x+243.04)))
curve: Saturated | 622*0.61094*exp(17.625*x/(x+243.04))/(P - 0.61094*exp(17.625*x/(x+243.04)))
slider: phi | relative humidity $\varphi$ | 0.1 | 1 | 0.05 | 0.5
slider: P | pressure $p$ (kPa) | 75 | 102 | 0.5 | 101.5
preset: Sea level, 50 % | phi=0.5, P=101.5
preset: 1600 m, 50 % | phi=0.5, P=83.5
preset: Humid coast, 80 % | phi=0.8, P=101.5
note: The saturation curve climbs ever faster with temperature. Lower the pressure and both curves rise: thin air at the same temperature and relative humidity carries more water per kg.
```

```ng-numerical
id: ch01-pws-magnus
title: Saturation pressure from the Magnus fit
question: Find the saturation pressure of water at {{t}} °C.
var: t | 5 | 50 | 1
let: ps = 0.61094*exp(17.625*t/(t+243.04))
answer: ps
unit: kPa
dp: 3
tol: 1
step: $p_{ws} = 0.61094\exp\!\left(\dfrac{17.625\times {{t}}}{ {{t}} + 243.04}\right)$
step: $p_{ws} =$ **{{ps:3}} kPa**
```

```ng-mnemonic
id: ch01-eleven-kelvin
title: How fast does the saturation pressure climb?
trick: **Eleven up, twice the steam**
meaning: Near room temperature, every **11 K** warmer roughly **doubles** the saturation pressure (2.3 kPa at 20 °C, 4.2 kPa at 30 °C, 7.4 kPa at 40 °C).
prompt: Roughly how many kelvin warmer doubles the saturation pressure near room temperature?
```

**In one breath:** the saturation pressure of water depends on temperature alone and roughly doubles every 11 K; a Magnus fit gives it within 0.3 % from 0 to 50 °C. Vapour in air cannot exceed it without condensing.

## Five ways to say "how humid"

With Dalton's law and the ideal gas law, every humidity measure follows from $p_w$, $t$ and $p$.

**[[Humidity ratio|humidity-ratio]]** $W$ is the mass of water vapour per kg of dry air. Write the ideal gas law for each gas in the same volume at the same temperature and divide:

$$W = \frac{m_w}{m_a} = \frac{p_w V/(R_w T)}{p_a V/(R_a T)} = \frac{R_a}{R_w}\,\frac{p_w}{p - p_w}$$

The ratio $R_a/R_w$ equals $M_w/M_a = 18.02/28.97 = 0.622$.

:::formula Humidity ratio
$W = 0.622\,\dfrac{p_w}{p - p_w}$

kg water per kg dry air (×1000 for g/kg). Slip: forgetting that $p$ is the site's barometric pressure, not always 101.325 kPa.
:::

```ng-mnemonic
id: ch01-point-six-two-two
title: Where does 0.622 come from?
trick: **Steam is 62 % of air**
meaning: A water molecule (18) weighs **0.622** times an "air molecule" (29), so $W = 0.622\,p_w/(p-p_w)$.
prompt: What is the number 0.622 in the humidity-ratio formula?
```

**[[Relative humidity|relative-humidity]]** $\varphi$ compares the vapour pressure with the most the air could hold at its own temperature. Most sensors report it, but it moves with temperature even when no water is added or removed.

:::formula Relative humidity
$\varphi = \dfrac{p_w}{p_{ws}(t)}$

A fraction or %, at the air's own dry-bulb temperature. Slip: treating RH as an amount of water; warming air lowers RH with no change in water.
:::

**[[Degree of saturation|degree-of-saturation]]** $\mu$ compares humidity ratios instead: $\mu = W/W_s$, where $W_s$ is the humidity ratio of saturated air at the same temperature and pressure. It is close to RH but not equal, because $p - p_w$ sits in the denominator of $W$.

**[[Dew point|dew-point]]** $t_d$ is the temperature at which the air's own vapour pressure would be the saturation pressure: $p_{ws}(t_d) = p_w$. Cool the air at constant $W$ to $t_d$ and the first drop forms. Unlike RH, the dew point is fixed by the amount of water alone, so it is the measure to carry through a process.

Meteorologists also use **specific humidity**, $W/(1+W)$ per kg of *moist* air: under 3 % different, enough to start a site argument.

:::skeleton Worked example: everything about 35 °C, 50 % at sea level
1. **Given:** $t = 35$ °C, $\varphi = 0.50$, $p = 101.325$ kPa. **Model:** ideal gases, no enhancement factor.
2. $p_{ws}(35) = 5.629$ kPa (IAPWS), so $p_w = 0.5 \times 5.629 = 2.815$ kPa.
3. $W = 0.622 \times \dfrac{2.815}{101.325 - 2.815} = 0.01777$ → **17.8 g/kg**.
4. $W_s = 0.622 \times \dfrac{5.629}{95.696} = 0.0366$, so $\mu = 17.77/36.59 = $ **0.486** (not 0.50).
5. Dew point: $p_{ws}(t_d) = 2.815$ kPa gives $t_d$ = **23.0 °C**.
6. **Check:** the dew point sits below the dry bulb, as it must for unsaturated air.
:::

```ng-fill
id: ch01-five-measures
title: Five humidity measures for 35 °C, 50 %, sea level
cols: Measure | Definition | Value
row: Humidity ratio $W$ | kg vapour per kg dry air | [[17.8 g/kg]]
row: Relative humidity $\varphi$ | $p_w/p_{ws}(t)$ | 50 %
row: Degree of saturation $\mu$ | $W/W_s$ | [[0.486]]
row: Dew point $t_d$ | where $p_{ws}(t_d) = p_w$ | [[23.0 °C]]
row: Vapour pressure $p_w$ | Dalton share of $p$ | [[2.82 kPa]]
```

```ng-numerical
id: ch01-w-from-rh
title: Humidity ratio from temperature and RH
question: Air at {{t}} °C and {{rh}} % relative humidity is at 101.325 kPa. Using the Magnus fit, find its humidity ratio.
var: t | 20 | 46 | 1
var: rh | 20 | 90 | 5
let: ps = 0.61094*exp(17.625*t/(t+243.04))
let: pw = rh/100*ps
let: W = 622*pw/(101.325 - pw)
answer: W
unit: g/kg
dp: 2
tol: 1.5
step: $p_{ws} = {{ps:3}}$ kPa, so $p_w = {{rh/100:2}} \times {{ps:3}} = {{pw:3}}$ kPa
step: $W = 0.622 \times \dfrac{ {{pw:3}} }{101.325 - {{pw:3}} } =$ **{{W:2}} g/kg**
```

**In one breath:** the humidity ratio $W = 0.622\,p_w/(p-p_w)$ is the amount of water and the measure to carry through balances; RH compares with what the air could hold and moves with temperature; the dew point is where the air's own vapour pressure becomes the saturation pressure.

## Enthalpy and volume of moist air

The **[[enthalpy]]** of moist air per kg of dry air is that of the dry air plus that of its $W$ kg of vapour, both zero at 0 °C (liquid water for the vapour). Dry air carries $1.005\,t$; each kg of vapour carries about 2501 kJ of latent heat plus $1.82\,t$ (Çengel's values; other books differ by a fraction of a kJ).

:::formula Moist-air enthalpy
$h = 1.005\,t + W\,(2501 + 1.82\,t)$

kJ per kg dry air, $t$ in °C, $W$ in kg/kg. Slip: putting $W$ in g/kg, which makes $h$ a thousand times too big in the second term.
:::

The first term is **[[sensible heat|sensible-heat]]**; the second is almost all **[[latent heat|latent-heat]]**, removed only by condensing the water. For our 35 °C, 50 % air, $h = 35.2 + 45.6 = $ **80.8 kJ/kg**: more than half of its enthalpy is in the water.

The **[[specific volume|specific-volume]]** is the volume that holds 1 kg of dry air and its vapour. From the ideal gas law for the dry air at its partial pressure, $v = R_a T/(p - p_w)$, which can be rewritten with $W$:

:::formula Specific volume of moist air
$v = 0.287\,(t + 273.15)\,\dfrac{1 + 1.608\,W}{p}$

m³ per kg dry air, $p$ in kPa. 1.608 = 28.97/18.02. Slip: using 1.2 kg/m³ for hot, humid or high-altitude air.
:::

At 35 °C, 50 %, $v = 0.898$ m³/kg, so 1 m³/s is 1.11 kg/s of dry air, not the rule-of-thumb 1.2. At 1600 m, $v = 1.096$ and the same fan moves 0.91 kg/s.

```ng-numerical
id: ch01-enthalpy
title: Enthalpy of a moist-air state
question: Air at {{t}} °C has a humidity ratio of {{W}} g/kg. Find its enthalpy per kg of dry air.
var: t | 10 | 46 | 1
var: W | 6 | 28 | 0.5
let: h = 1.005*t + W/1000*(2501 + 1.82*t)
answer: h
unit: kJ/kg
dp: 1
tol: 1
step: Sensible: $1.005 \times {{t}} = {{1.005*t:2}}$ kJ/kg
step: Vapour: ${{W/1000:4}} \times (2501 + 1.82 \times {{t}}) = {{W/1000*(2501+1.82*t):2}}$ kJ/kg
step: $h =$ **{{h:1}} kJ/kg dry air**
```

**In one breath:** enthalpy per kg of dry air is $1.005t + W(2501 + 1.82t)$; the $2501W$ term is the latent part and is often more than half of it in humid air. Specific volume turns fan volume into mass, and it rises with temperature, humidity and height.

## Wet bulb: the adiabatic saturator

The third temperature, the **[[wet-bulb temperature|wet-bulb-temperature]]**, is measured most and understood least. Start from a thought experiment.

<figure class="fig" id="ch01-saturator">
<svg viewBox="0 0 340 170" role="img" aria-label="Adiabatic saturator: a long insulated duct over a pool of water; unsaturated air enters at the left, leaves saturated at the right, and make-up water enters at the bottom at the outlet temperature" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="40" y="40" width="260" height="60" stroke-width="3"/>
<path d="M44,84 H296 V97 H44 Z" class="uf" fill-opacity="0.25" stroke="none"/>
<path d="M44,84 q10,-4 20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0 t20,0" class="u"/>
<path d="M8,62 H38 M30,56 L38,62 L30,68"/>
<path d="M302,62 H334 M326,56 L334,62 L326,68" stroke="#E0B400" stroke-width="2"/>
<path d="M170,150 V102 M164,110 L170,102 L176,110"/>
<g fill="currentColor" stroke="none">
<text x="4" y="30">1: air in, t₁, W₁</text>
<text x="196" y="26">2: out, saturated at t₂</text>
<text x="40" y="128">water pool</text>
<text x="182" y="158">make-up water at t₂</text>
</g>
</svg>
<figcaption>Our sketch of an adiabatic saturator. The walls pass no heat; the only energy that enters with the make-up water is its own enthalpy at the outlet temperature.</figcaption>
</figure>

```ng-figure
id: ch01-saturator-parts
title: Reading the adiabatic saturator
svg: ref: notes#ch01-saturator
caption: Tap each part: what crosses the control volume there?
part: 22, 62 | Air inlet (state 1) | Unsaturated air at $t_1$, $W_1$: the state we want to find.
part: 318, 62 | Air outlet (state 2) | Saturated air at $t_2$: the adiabatic saturation temperature.
part: 230, 90 | Water pool | Evaporates into the air; cools the air by taking its latent heat from it.
part: 170, 128 | Make-up water | Replaces what evaporated, at $t_2$, so the pool's temperature stays put.
part: 100, 40 | Insulated wall | No heat crosses it: the process is adiabatic.
```

Air flows over water in a long insulated duct. The heat to evaporate water can come only from the air, so the air cools as it gets wetter, and leaves saturated at a temperature $t_2$ fixed by the inlet state. Make-up water enters at $t_2$. That is the **[[adiabatic saturation|adiabatic-saturation]]** temperature, the thermodynamic wet bulb.

Write the two balances on the duct as a [[control volume|control-volume]], per kg of dry air. Water: the air leaves with $W_{s2}$, so it picked up $W_{s2} - W_1$ from the make-up. Energy: no heat, no work, so

$$h_1 + (W_{s2} - W_1)\,h_{f2} = h_2$$

Expand both enthalpies as $c_{pa}t + W h_g$ and solve for the inlet humidity:

:::formula Adiabatic saturation balance
$W_1 = \dfrac{c_{pa}(t_2 - t_1) + W_{s2}\,h_{fg2}}{h_{g1} - h_{f2}}$

$h_{g1} \approx 2501 + 1.82\,t_1$, $h_{f2} \approx 4.19\,t_2$, $h_{fg2} = h_{g2} - h_{f2}$, kJ/kg. Slip: dropping the make-up water term; it is small but it is why wet-bulb lines are not exactly lines of constant enthalpy.
:::

So a dry and a wet temperature fix the humidity. On site, a bulb in a wet wick is swung or fanned in the air: a **[[psychrometer]]**. The wick settles where convected heat equals the latent heat carried off, a heat- and mass-transfer balance, not a thermodynamic one. For air and water the two agree closely because the **[[Lewis number|lewis-number]]** is near 1 ([Wikipedia, *Lewis number*](https://en.wikipedia.org/wiki/Lewis_number)). Keep the wick clean and wet, the air brisk (a few m/s) and the bulb shaded, or it reads high.

:::skeleton Worked example: the wet bulb of 35 °C, 50 %
1. **Given:** $t_1 = 35$ °C, $W_1 = 0.01777$. **To find:** $t_2$. **Model:** the balance above, solved by trial.
2. Try $t_2 = 26$ °C: $p_{ws} = 3.364$ kPa, $W_{s2} = 0.02136$; $h_{fg2} = 2548.3 - 108.9 = 2439.4$; $h_{g1} = 2564.7$.
3. Numerator $1.005(-9) + 0.02136 \times 2439.4 = 43.06$; denominator $2564.7 - 108.9 = 2455.8$; so $W_1 = 0.01753$: a little low, so $t_2$ must be a little higher.
4. At $t_2 = 26.14$ °C the balance returns $W_1 = 0.01777$. **Answer: $t_{wb} \approx$ 26.1 °C.**
5. **Check:** $t_d = 23.0 < t_{wb} = 26.1 < t = 35$ °C, the order for any unsaturated air.
:::

```ng-derive
id: ch01-derive-saturation
title: Derive the adiabatic saturation balance
prompt: Draw a control volume round an insulated duct with a water pool. Air enters at $t_1, W_1$ and leaves saturated at $t_2$; make-up water enters at $t_2$. Derive the expression for $W_1$.
time: 8
check: Water balance: make-up $= W_{s2} - W_1$ per kg dry air | 1
check: Energy balance with no heat or work: $h_1 + (W_{s2}-W_1)h_{f2} = h_2$ | 1
check: Each enthalpy written as $c_{pa}t + W h_g$ | 1
check: Rearranged to $W_1 = [c_{pa}(t_2-t_1) + W_{s2}h_{fg2}]/(h_{g1}-h_{f2})$ | 1
```

```ng-mnemonic
id: ch01-dry-wet-dew
title: Which temperature is highest?
trick: **Dry, Wet, Dew: down the stairs**
meaning: For unsaturated air, **dry bulb > wet bulb > dew point**. All three are equal only at saturation.
prompt: In what order do dry bulb, wet bulb and dew point sit for unsaturated air?
```

```ng-explain
id: ch01-why-wick
prompt: In three lines, explain why a wet-wick thermometer reads close to the adiabatic saturation temperature for air and water, and what makes it read high.
lines: 3
```

**In one breath:** the adiabatic saturation temperature is where air, cooled only by evaporating water into itself, ends up saturated; a mass and an energy balance on that duct give $W$ from two temperatures. A wet wick reads almost the same because air–water has a Lewis number near 1.

## The chart, built by hand

A psychrometric chart is the relations above, drawn for one pressure. Build one on paper once.

Dry bulb goes across, $W$ up (usually on the right). Vertical lines are constant dry bulb; horizontal lines constant $W$, vapour pressure and dew point. Join $W_s$ at each temperature for the **saturation curve**, the upper-left edge (beyond it: fog). The 50 % and 25 % RH curves sit at roughly half and a quarter of its height.

Wet-bulb lines start on the saturation curve and slope down to the right; enthalpy lines run almost parallel; specific-volume lines slope more steeply.

<figure class="fig" id="ch01-chart">
<svg viewBox="0 0 340 232" role="img" aria-label="Our sketch of a psychrometric chart: dry-bulb temperature on the horizontal axis from 0 to 50 degrees, humidity ratio on the right-hand axis from 0 to 30 grams per kilogram, the saturation curve, the 50 percent and 25 percent relative-humidity curves, a 25 degree wet-bulb line and state A at 35 degrees and 50 percent with its dew point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,200 H310 V20"/>
<path d="M30,177 L44,173 L58,168 L72,161 L86,154 L100,146 L114,136 L128,125 L142,112 L156,97 L170,79 L184,60 L198,37 L207,20" class="u" stroke-width="2.5"/>
<path d="M30,189 L44,186 L58,184 L72,181 L86,177 L100,173 L114,168 L128,163 L142,156 L156,149 L170,141 L184,131 L198,120 L212,108 L226,93 L240,77 L254,59 L268,38 L279,20" stroke-dasharray="5 3"/>
<path d="M30,194 L44,193 L58,192 L72,190 L86,189 L100,187 L114,184 L128,181 L142,178 L156,175 L170,171 L184,166 L198,160 L212,154 L226,147 L240,140 L254,131 L268,121 L282,110 L296,97 L310,83" stroke-dasharray="2 3"/>
<path d="M170,79 L310,142" stroke="#E0B400" stroke-width="2"/>
<path d="M159,93 H310 M226,93 V200" stroke-dasharray="3 3" stroke-width="1"/>
<circle cx="226" cy="93" r="4" fill="currentColor"/>
<circle cx="159" cy="93" r="3"/>
<g fill="currentColor" stroke="none">
<text x="26" y="214">0</text>
<text x="160" y="214">25</text>
<text x="302" y="214">50</text>
<text x="96" y="228">Dry-bulb temperature, °C</text>
<text x="314" y="24">30</text>
<text x="314" y="204">0</text>
<text x="252" y="14">W, g/kg</text>
<text x="128" y="62">100 %</text>
<text x="286" y="44">50 %</text>
<text x="244" y="160">25 %</text>
<text x="204" y="72">A</text>
</g>
</svg>
<figcaption>Our sketch, computed for 101.325 kPa. A is 35 °C, 50 %: 17.8 g/kg, dew point 23.0 °C (open circle), wet bulb 26.1 °C. The yellow line is the 25 °C wet-bulb line.</figcaption>
</figure>

```ng-figure
id: ch01-chart-parts
title: Reading the chart
svg: ref: notes#ch01-chart
caption: Tap each line or point and say what stays constant along it.
part: 100, 146 | Saturation curve | 100 % RH: the most water air can hold at each temperature. Dew points and wet bulbs start here.
part: 128, 163 | 50 % RH curve | Roughly half the height of the saturation curve, not exactly.
part: 280, 129 | Wet-bulb line (25 °C) | Slopes down to the right; adiabatic evaporative cooling moves along it.
part: 226, 93 | State A | 35 °C, 50 %: W 17.8 g/kg, h 80.8 kJ/kg, v 0.898 m³/kg.
part: 159, 93 | Dew point of A | Go left at constant W to the saturation curve: 23.0 °C.
part: 226, 180 | Dry-bulb line | Vertical: constant dry-bulb temperature.
part: 310, 93 | Humidity-ratio scale | Horizontal lines: constant W, vapour pressure and dew point.
```

```ng-draw
id: ch01-draw-chart
title: Sketch a psychrometric chart from memory
svg: ref: notes#ch01-chart
time: 6
```

A chart is for **one pressure**, usually 101.325 kPa. At 1600 m the same dry bulb and RH give 21.7 g/kg instead of 17.8 and 10 kJ/kg more enthalpy, so use the right chart or the equations. Coastal Gulf sites are near sea level; a mountain project, or software left at its default pressure, is not.

```ng-explain
id: ch01-chart-lines
prompt: In three lines, say which property stays constant along each of the chart's horizontal lines, vertical lines and sloping wet-bulb lines.
lines: 3
```

**In one breath:** the chart draws dry bulb across, $W$ up, the saturation curve at the edge, RH curves under it and wet-bulb and enthalpy lines sloping down to the right. It is drawn for one pressure; at altitude use the right chart or the equations.

## Processes are two balances

Every duct process is solved with a dry-air balance, a water balance and an energy balance, per kg of dry air; the chart shows the answer as a line.

**Sensible heating or cooling** changes temperature at constant $W$: a horizontal line. Reheat, duct heaters and dry coils (surface above the dew point) do this; the humid specific heat is about 1.02–1.03 kJ/kg K.

:::formula Sensible heat to moist air
$\dot Q_s = \dot m_a\,(1.005 + 1.82\,W)\,\Delta t$

kW, kg dry air/s, K. Slip: using $\dot m$ of moist air with $c_p = 1.005$; the two errors partly cancel but not reliably.
:::

**Mixing** conserves dry air, water and enthalpy, so $W$ and $h$ are mass-weighted averages and the mixed state lies on the straight line between the inlets, nearer the bigger stream.

:::formula Adiabatic mixing of two streams
$W_3 = \dfrac{\dot m_1 W_1 + \dot m_2 W_2}{\dot m_1 + \dot m_2}$, $\;h_3 = \dfrac{\dot m_1 h_1 + \dot m_2 h_2}{\dot m_1 + \dot m_2}$

Masses are dry-air flows. Slip: weighting by volume flows measured at different temperatures.
:::

**Cooling and dehumidifying** happens when the coil surface is below the dew point; water drains off. The energy balance:

:::formula Cooling-coil load
$\dot Q = \dot m_a\,(h_1 - h_2) - \dot m_a (W_1 - W_2)\,h_f$

$h_f \approx 4.19\,t$ of the condensate; that term is under 1 % of the load and is often dropped. Condensate flow $= \dot m_a (W_1 - W_2)$ kg/s.
:::

Extend the coil line from inlet through outlet to the saturation curve: that is the **[[apparatus dew point|apparatus-dew-point]]** (ADP), roughly the effective surface temperature. Picture some air leaving at the ADP and the rest slipping through untouched; the untouched share is the **[[bypass factor|bypass-factor]]**, smaller for deeper coils. The line's slope is set by the **[[sensible heat ratio|sensible-heat-ratio]]**: a low SHR needs a steep line and a cold, dry supply.

:::formula Bypass factor and SHR
$BF = \dfrac{t_2 - t_{ADP}}{t_1 - t_{ADP}}$, $\;SHR = \dfrac{\dot Q_s}{\dot Q_s + \dot Q_l}$

Temperatures in °C. Slip: taking the ADP as the chilled-water supply temperature; it is a few kelvin above it.
:::

**Evaporative cooling** is the adiabatic saturator again: the air moves up and left along its wet-bulb line. Effectiveness $\varepsilon = (t_1 - t_2)/(t_1 - t_{wb})$ is typically 0.7–0.9 for a good pad (*typical*; take the maker's data). **Steam humidification** is almost vertical: the steam's sensible heat raises the air only a fraction of a kelvin.

```ng-compare
id: ch01-processes
title: Five processes on the chart
cols: What stays constant | Line on the chart
row: Sensible heating or cooling | $W$, dew point | horizontal
row: Mixing | total dry air, water and enthalpy | straight line between the inlets
row: Cooling and dehumidifying | nothing; both $t$ and $W$ fall | towards the ADP on the saturation curve
row: Evaporative cooling | wet bulb (enthalpy nearly) | up and left along the wet-bulb line
row: Steam humidifying | dry bulb (nearly) | almost vertical, upward
```

<figure class="fig" id="ch01-process-chart">
<svg viewBox="0 0 340 232" role="img" aria-label="Our sketch of an office air handler on the psychrometric chart: room air R and outdoor air O mix to M on a straight line; the coil takes M to C, on a line that ends at the apparatus dew point on the saturation curve" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,200 H310 V20"/>
<path d="M30,177 L44,173 L58,168 L72,161 L86,154 L100,146 L114,136 L128,125 L142,112 L156,97 L170,79 L184,60 L198,37 L207,20" class="u" stroke-width="2.5"/>
<path d="M164,144 L288,90" stroke-width="2"/>
<path d="M196,131 L103,147" stroke="#E0B400" stroke-width="2.5"/>
<path d="M103,147 L97,148" stroke="#E0B400" stroke-dasharray="2 2"/>
<circle cx="164" cy="144" r="4" fill="currentColor"/>
<circle cx="288" cy="90" r="4" fill="currentColor"/>
<circle cx="196" cy="131" r="4" fill="currentColor"/>
<circle cx="103" cy="147" r="4" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="26" y="214">0</text>
<text x="160" y="214">25</text>
<text x="302" y="214">50</text>
<text x="96" y="228">Dry-bulb temperature, °C</text>
<text x="314" y="24">30</text>
<text x="314" y="204">0</text>
<text x="252" y="14">W, g/kg</text>
<text x="146" y="126">R</text>
<text x="296" y="70">O</text>
<text x="202" y="156">M</text>
<text x="100" y="172">C</text>
<text x="52" y="128">ADP</text>
</g>
</svg>
<figcaption>Our sketch for the worked example below. Mixing R and O gives M on the straight line; the coil (yellow) takes M to C, aimed at the ADP on the saturation curve.</figcaption>
</figure>

```ng-figure
id: ch01-process-parts
title: An office air handler on the chart
svg: ref: notes#ch01-process-chart
caption: Tap each state and say how you would find it.
part: 164, 144 | Room air R | 24 °C, 50 %: W 9.30 g/kg, h 47.8 kJ/kg.
part: 288, 90 | Outdoor air O | 46 °C dry bulb, 29 °C wet bulb: W 18.4 g/kg, h 93.7 kJ/kg.
part: 196, 131 | Mixed air M | 3 parts R to 1 part O by dry-air mass: W 11.6 g/kg, h 59.3 kJ/kg, about 29.6 °C.
part: 103, 147 | Coil leaving air C | 13 °C, 95 %: W 8.86 g/kg, h 35.4 kJ/kg. The line through it meets saturation at the ADP, 11.9 °C.
part: 240, 111 | Mixing line | Straight, because dry air, water and enthalpy are all conserved.
```

:::skeleton Worked example: an office AHU with 25 % outdoor air
1. **Given:** 3 kg/s return air at 24 °C, 50 % ($W$ 9.30 g/kg, $h$ 47.8 kJ/kg) mixes with 1 kg/s outdoor air at 46 °C DB, 29 °C WB ($W$ 18.37 g/kg from the saturation balance, $h$ 93.7 kJ/kg). The coil leaves air at 13 °C, 95 % ($W$ 8.86 g/kg, $h$ 35.4 kJ/kg). **To find:** coil load, condensate, SHR, ADP and BF.
2. **Mix:** $W_M = (3 \times 9.30 + 18.37)/4 = 11.57$ g/kg; $h_M = (3 \times 47.8 + 93.7)/4 = 59.3$ kJ/kg; then $t_M = (59.3 - 2501 \times 0.01157)/(1.005 + 1.82 \times 0.01157) = 29.6$ °C.
3. **Coil load:** $\dot Q = 4 \times (59.3 - 35.4) = 95.3$ kW → **95 kW, 27 TR**. The condensate-enthalpy term is 0.6 kW, 0.6 %.
4. **Condensate:** $4 \times (11.57 - 8.86)/1000 = 0.0108$ kg/s → **39 L/h**.
5. **SHR:** sensible $\approx 4 \times 1.026 \times (29.6 - 13) = 68$ kW, so SHR = 68/95 = **0.71**.
6. **ADP and BF:** the line M→C meets saturation at **11.9 °C**; $BF = (13 - 11.9)/(29.6 - 11.9) = $ **0.06**, a deep coil.
7. **Check:** the condensate's latent heat, $0.0108 \times 2470 \approx 27$ kW, plus the sensible 68 kW gives the 95 kW total. ✓
:::

```ng-numerical
id: ch01-mixing
title: Mixed-air humidity and enthalpy
question: {{m1}} kg/s of return air at 24 °C ($W$ = 9.3 g/kg) mixes with {{m2}} kg/s of outdoor air at {{to}} °C ($W$ = {{Wo}} g/kg). Find the mixed enthalpy.
var: m1 | 2 | 8 | 0.5
var: m2 | 0.5 | 3 | 0.5
var: to | 38 | 46 | 1
var: Wo | 15 | 27 | 1
let: h1 = 1.005*24 + 0.0093*(2501 + 1.82*24)
let: h2 = 1.005*to + Wo/1000*(2501 + 1.82*to)
let: h3 = (m1*h1 + m2*h2)/(m1 + m2)
answer: h3
unit: kJ/kg
dp: 1
tol: 1
step: $h_R = {{h1:1}}$ kJ/kg, $h_O = {{h2:1}}$ kJ/kg
step: $h_M = \dfrac{ {{m1}} \times {{h1:1}} + {{m2}} \times {{h2:1}} }{ {{m1+m2}} } =$ **{{h3:1}} kJ/kg**
```

```ng-steps
id: ch01-any-process
title: Solving any duct process in five steps
step: **Draw the control volume** and number every stream in and out, air and water.
step: **Dry-air balance:** the dry-air mass flow in equals the dry-air mass flow out.
step: **Water balance:** $\dot m_a W_\text{in}$ + water added = $\dot m_a W_\text{out}$ + water removed.
step: **Energy balance:** $\dot m_a h_\text{in}$ + heat in + enthalpy of water added = $\dot m_a h_\text{out}$ + enthalpy of water removed.
step: **Check on the chart:** does the line go the right way, and is every outlet at or below saturation?
```

**In one breath:** solve every process with a dry-air balance, a water balance and an energy balance per kg of dry air. Sensible processes are horizontal, mixing is a straight line, a wet coil heads for its ADP on the saturation curve, and evaporative cooling runs along the wet-bulb line.

## In the Gulf

**The coast is humid.** The Gulf is warm and shallow, and in summer the coastal cities can see dew points above 30 °C ([Wikipedia, *Dubai*: climate](https://en.wikipedia.org/wiki/Dubai)). Air at 35 °C with a 30 °C dew point holds 27.2 g/kg and carries 105 kJ/kg, more than air at 46 °C with a 29 °C wet bulb (93.7 kJ/kg). Cooling it to 12.5 °C saturated removes about 18 g of water from every kg: roughly two thirds of the coil load is latent. That is why HVAC Mastery Ch 36 sizes fresh-air units on the most humid day, not the hottest.

**Evaporative cooling works inland and fails on the coast.** Take an illustrative dry inland afternoon at 45 °C with a 23 °C wet bulb and a pad of effectiveness 0.85: the air leaves at 26.3 °C and 76 % RH, a real cooling effect for a warehouse or a workshop. On a humid coastal afternoon at 38 °C with a 30 °C wet bulb the same pad gives 31.2 °C at 92 % RH: barely cooler and much stickier. The wet bulb sets the limit, and on the coast it is high.

**Cold surfaces sweat.** A 7 °C chilled-water pipe is below the dew point of any occupied space, so every gap in its vapour barrier drips. A void leaking outdoor air can reach a 25 °C dew point; a 13–14 °C diffuser drips once a tripped fresh-air unit lets the room's dew point climb. Find the air's dew point and keep every surface above it or sealed from it.

<aside class="side-note"><b>Side note:</b> condensate is clean water. The Burj Khalifa's cooling equipment collects about 15 million gallons a year of it to irrigate the park around the tower (<a href="https://gulfnews.com/amp/story/uae%2Fcool-job-air-conditioning-burj-dubai-1.559999">Gulf News, 2009</a>). The coil in the worked example above makes 39 L/h from just 1 kg/s of outdoor air; a fresh-air unit on a humid day makes several times that.</aside>

```ng-numerical
id: ch01-evap-cooler
title: How far can an evaporative pad cool?
question: Outdoor air is at {{t}} °C dry bulb and {{wb}} °C wet bulb. A pad has an effectiveness of {{e}}. Find the leaving dry-bulb temperature.
var: t | 36 | 48 | 1
var: wb | 18 | 31 | 1
var: e | 0.7 | 0.9 | 0.05
let: t2 = t - e*(t - wb)
answer: t2
unit: °C
dp: 1
tol: 1
step: $t_2 = t_1 - \varepsilon\,(t_1 - t_{wb})$
step: $t_2 = {{t}} - {{e}} \times ({{t}} - {{wb}}) =$ **{{t2:1}} °C**
```

**In one breath:** on the Gulf coast high dew points make the latent load the big part of fresh-air cooling; evaporative cooling only works where the wet bulb is low; and every surface below the air's dew point will sweat unless it is sealed.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the psychrometry chapters (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, Lessons 27 and 28, in this app as [Psychrometry](#/hvac/rac-iitkgp/ch-27) and [Psychrometric processes](#/hvac/rac-iitkgp/ch-28) (CC BY-SA): the processes, bypass factor and ADP.
- Y.A. Çengel and M.A. Boles, *Thermodynamics: An Engineering Approach*, the chapter on gas–vapour mixtures: $c_{pa}$ = 1.005, $h_g \approx 2501 + 1.82t$ and the adiabatic saturation balance.
- [IAPWS releases](https://iapws.org/release): the saturation pressure of water we computed with (through CoolProp).
- O.A. Alduchov and R.E. Eskridge, *Improved Magnus form approximation of saturation vapor pressure*, 1996 ([OSTI 548871](https://www.osti.gov/biblio/548871)): the pocket fit; its accuracy over 0–50 °C was checked by us against IAPWS.
- [CoolProp, *Humid Air Properties*](https://coolprop.org/fluid_properties/HumidAir.html): the real-gas humid-air model we used to check every hand number (all within 0.5 %).
- [Wikipedia, *Barometric formula*](https://en.wikipedia.org/wiki/Barometric_formula) and the US Standard Atmosphere 1976: pressure with height.
- [Wikipedia, *Lewis number*](https://en.wikipedia.org/wiki/Lewis_number): why the wet wick reads the adiabatic saturation temperature.
- [International Institute of Refrigeration, *100th anniversary of psychrometrics*](https://iifiir.org/en/news/100th-anniversary-of-psychrometrics): Carrier's 1911 paper.
- [Wikipedia, *Dubai*](https://en.wikipedia.org/wiki/Dubai) (coastal dew points) and [Gulf News, 2009](https://gulfnews.com/amp/story/uae%2Fcool-job-air-conditioning-burj-dubai-1.559999) (Burj Khalifa condensate).
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
