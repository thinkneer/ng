# Ch 39 · District cooling in the GCC: plants, networks, ETS and tariffs

In Dubai Marina, Business Bay or Lusail, most towers have no chillers at all. Their chilled water arrives through buried pipes from a plant a few kilometres away, and the building's own plant room holds only heat exchangers, pumps and a meter. That is **[[district cooling|district-cooling]]**, and the Gulf runs more of it than anywhere else. For a technical engineer it changes the job: you no longer select chillers for the building, you design the connection to someone else's plant, you live inside a contract that charges for capacity and for energy, and a poor temperature difference at your heat exchanger becomes a line on the bill. This chapter follows the water from the central plant, through the network, into the **[[energy transfer station]]** (ETS) and back, and then reads the contract that pays for it all.

:::tip You need from earlier
- Chilled-water flow from load and ΔT, $\dot m = \dot Q/(c_p\Delta T)$ (Ch 38)
- Low ΔT syndrome and its causes in the building (Ch 38)
- Counterflow heat exchangers and the LMTD (Ch 4)
- Cooling-tower make-up, blowdown and TSE water (Ch 37)
:::

## Why one big plant: diversity and scale

A district plant does not have to be as big as the sum of its customers. An office tower peaks at three in the afternoon, a mall in the early evening, a residential tower late at night, and a hotel stays steady. The plant only has to meet the largest **coincident** load, the highest total at any one hour. The ratio of that coincident peak to the sum of the individual peaks is the **[[diversity factor]]**.

:::formula Diversity factor
$\text{DF} = \dfrac{\text{coincident peak of the group}}{\sum \text{individual building peaks}}$

DF ≤ 1 in this book's convention. Plant capacity ≈ DF × Σ peaks, plus a margin. Slip: some texts invert it (Σ peaks ÷ coincident peak, ≥ 1); check which one a report uses.
:::

Take an office of 4000 TR, a hotel of 2500 TR, a residential cluster of 3000 TR and a mall of 3500 TR. Their peaks add up to 13 000 TR, but the hour-by-hour sum never goes above 9800 TR. The diversity factor is $9800/13\,000 = 0.75$, and 3200 TR of chillers, towers, pumps and switchgear never need to be built. Mixed-use districts give the best diversity; a district of identical office towers gives very little.

Scale brings three more gains. Large water-cooled centrifugal chillers run at a lower kW/TR than the air-cooled machines most single buildings would use in the Gulf (Ch 37). The plant can carry **[[thermal energy storage]]**, which no single tower has room for. And one professional operating team runs the plant all year, with meters on everything.

The Gulf has taken this further than any other region. Empower, founded in Dubai in 2003 with a single plant, reported about 1.7 million RT of connected capacity at the end of 2025 ([Dubai Media Office, 20 Jan 2026](https://www.mediaoffice.ae/en/news/2026/january/20-01/empower-connected-capacity)). Tabreed reported 1.57 million RT and 99 plants across the GCC and beyond at 31 December 2025 ([Tabreed via Zawya, Feb 2026](https://www.zawya.com/en/press-release/companies-news/tabreed-reports-fy-2025-revenue-of-aed-246bln-as-capacity-growth-and-strategic-execution-drive-platform-resilience-lotmz2su)). Qatar Cool's plant on The Pearl is listed at 130 000 TR and its three West Bay plants at 107 500 TR combined ([International District Energy Association awards page](https://www.districtenergyaward.org/qatar-district-cooling-company-qatar-cool/)). Lusail's network holds a Guinness record as the world's largest district cooling network, 123.5 km long, with a 12 000 RT chilled-water storage tank 46 m tall ([Qatar News Agency, 1 Jul 2026](https://qna.org.qa/en/News-Area/News/2026-7/1/world-record-breakthrough-qatars-lusail-district-cooling-network-recognized-by-guinness)).

```ng-numerical
id: ch39-diversity
title: Plant size from diversity
question: Four buildings peak at {{a}}, {{b}}, {{c}} and {{d}} TR. The diversity factor for this mix is {{df}}. What plant capacity, in TR, meets the coincident peak (no margin)?
var: a | 2000 | 6000 | 500
var: b | 1000 | 4000 | 500
var: c | 1500 | 5000 | 500
var: d | 1000 | 4000 | 500
var: df | 0.65 | 0.90 | 0.05
let: S = a + b + c + d
answer: df*S
unit: TR
dp: 0
tol: 1
step: $\sum \text{peaks} = {{a}} + {{b}} + {{c}} + {{d}} = {{S}}$ TR
step: Plant $= {{df}} \times {{S}} =$ **{{df*S:0}} TR**
```

**In one breath:** a district plant is sized for the coincident peak of all its customers, not the sum of their peaks; the diversity factor (often about 0.7–0.8 for a good mix) is the saving. Big water-cooled chillers, storage and full-time operators add to the gain.

## Inside the central plant

A district plant is a chilled-water plant of Ch 38, scaled up and pushed harder. Three design choices set it apart.

**A large ΔT.** Every kelvin of ΔT shrinks the flow, and the flow sets the size of kilometres of buried pipe and the pumps that push water through them. A building plant may run 5.5 to 13 °C; a district plant aims for a ΔT of 9 K or more (*typical*). At 9 K, 1000 TR needs 93 L/s instead of 153 L/s at 5.5 K: 39 % less water to pump for the same cooling.

**Chillers in series.** To make a big ΔT without forcing one chiller to do all the lift, many district plants pipe two chillers in **series**, so the upstream machine cools 14 °C water to about 9 °C and the downstream one takes it on to about 5 °C. The upstream chiller works at a warmer evaporating temperature and a lower lift, so the pair uses less power than two machines each doing the full range. Piping the condenser water through the pair in the opposite direction, **[[series-counterflow chillers|series-counterflow-chillers]]**, evens out the lift between the two.

**Water.** A water-cooled plant evaporates water to reject heat, and in the Gulf that water is precious. Each kilowatt of cooling rejects about $1 + 1/\text{COP}$ kilowatts at the tower, and every kilogram evaporated carries away about 2430 kJ. The rest of the **[[makeup water]]** is **[[blowdown]]**, set by the **[[cycles of concentration]]** $C$:

:::formula Tower make-up water
$\dot m_\text{evap} = \dfrac{\dot Q\,(1 + 1/\text{COP})}{h_{fg}}$, $\quad \dot m_\text{make-up} = \dot m_\text{evap}\,\dfrac{C}{C-1}$

$h_{fg}$ ≈ 2430 kJ/kg at tower temperatures; $C$ = dissolved solids in tower water ÷ in make-up. Drift is ignored here.
:::

At a plant COP of 6 and four cycles, each running TR evaporates about 6.1 L/h and needs about 8.1 L/h of make-up. A 50 000 TR plant at full load therefore draws about 400 m³ of water an hour. That is why Gulf regulators push district plants towards **[[treated sewage effluent|treated-sewage-effluent]]** (TSE) and seawater. Abu Dhabi's Department of Energy put the emirate's district cooling at about 600 000 RT using around 150 000 m³ of water a day, about 5 % of daily desalinated water demand, and its 2022 policy asks plants to use the most feasible recycled, sea or potable source and to reuse blowdown ([DoE Water Management in District Cooling Plants Policy, effective 1 Sep 2022](https://www.doe.gov.ae/-/media/Project/DOE/Department-Of-Energy/Media-Center-Publications/Policy/Water-Management-in-District-Cooling-Plant-Policy-Final.pdf)). Qatar Cool's integrated plant on The Pearl is described as able to use treated sewage water (same IDEA page).

```ng-numerical
id: ch39-makeup
title: Make-up water for a district plant
question: A plant delivers {{Q}} TR at a whole-plant COP of {{cop}} with {{C}} cycles of concentration. Take $h_{fg}$ = 2430 kJ/kg and 1 kg = 1 L. Find the make-up water in m³/h.
var: Q | 10000 | 60000 | 5000
var: cop | 4 | 7 | 0.5
var: C | 3 | 7 | 1
let: rej = Q*3.517*(1 + 1/cop)
let: ev = rej/2430*3600/1000
answer: ev*C/(C - 1)
unit: m³/h
dp: 0
tol: 2
step: Heat rejected $= {{Q}} \times 3.517 \times (1 + 1/{{cop}}) = {{rej:0}}$ kW
step: Evaporation $= {{rej:0}}/2430 \times 3600/1000 = {{ev:1}}$ m³/h
step: Make-up $= {{ev:1}} \times {{C}}/({{C}} - 1) =$ **{{ev*C/(C-1):0}} m³/h**
```

:::tip On site: TSE is not tap water
TSE brings more suspended solids, ammonia and biological load than potable water. Expect side-stream filtration, tighter biocide control and a lower practical cycles of concentration. When a plant switches source, the water treatment contract and the tower's blowdown setpoint must change the same week.
:::

**In one breath:** district plants chase a large ΔT (about 9 K or more) with chillers in series, carry thermal storage, and evaporate a great deal of water; make-up is evaporation × C/(C − 1), which is why TSE and seawater matter so much in the Gulf.

## The network: pipes, pumps and heat gain

Chilled water leaves the plant through a pair of buried **[[pre-insulated pipes|pre-insulated-pipe]]**, supply and return, that branch out to every building. Two numbers size them: flow and velocity. The flow comes from the load and the ΔT; the pipe diameter then follows from continuity (Ch 5), with design velocities in large mains of roughly 2–3 m/s (*typical*; the network's hydraulic model decides).

:::formula Pipe diameter from flow
$\dot V = \dfrac{\dot Q}{\rho\, c_p\, \Delta T}$, $\quad D = \sqrt{\dfrac{4\dot V}{\pi v}}$

$\dot V$ m³/s, $v$ m/s, $D$ m. Slip: using the plant's design ΔT when the buildings return a lower one.
:::

A 20 000 TR branch at 9 K carries 1.87 m³/s. At 2.5 m/s one pipe would be about 0.97 m in diameter; designers often split it into two parallel mains of about 0.69 m each.

The network gains heat in two ways, and both shrink the useful ΔT. Heat leaks in from the warm ground through the insulation, typically a few tens of watts per metre of pipe. And **all of the pumping power ends up as heat in the water**: friction turns the pump's work into internal energy. That second term is easy to forget and often the larger one.

:::formula Temperature rise in the network
$\Delta T_\text{gain} = \dfrac{\dot Q_\text{ground} + P_\text{pump}}{\dot m\, c_p}$

$P_\text{pump} = \Delta p\,\dot V/\eta$; every kilowatt of pump power is a kilowatt of extra load on the chillers.
:::

For the 20 000 TR branch, a pump delivering 600 kPa at 80 % efficiency draws about 1400 kW: the supply arrives about 0.18 K warmer, and the chillers carry about 400 TR of pump heat. Eight kilometres of supply pipe gaining 20 W/m adds only 160 kW, about 0.02 K. Pumping, not the ground, eats most of the ΔT in a long Gulf network.

Elevation matters too. A tall tower served directly from the network would expose the network to the tower's static head, or expose the building to the network's pressure. That is the first reason almost every Gulf connection is **indirect**, through a heat exchanger, and why super-tall buildings add **[[pressure-break heat exchangers|pressure-break-heat-exchanger]]** part way up.

```ng-derive
id: ch39-derive-pump-heat
title: Derive the temperature rise caused by pumping
prompt: Starting from the steady-flow energy equation for an adiabatic pipe loop with one pump, show that the water's temperature rise is $\Delta T = P/(\dot m c_p)$, and explain where the pump work goes.
time: 6
check: SFEE for the loop: $\dot W_\text{in} = \dot m (h_2 - h_1)$ with no heat and no KE or PE change | 1
check: For liquid water, $h_2 - h_1 \approx c_p \Delta T + v\Delta p$, and round the loop $\Delta p$ returns to zero | 1
check: So $\Delta T = P/(\dot m c_p)$ | 1
check: Pump work becomes pressure, then friction turns it into internal energy | 1
```

```ng-numerical
id: ch39-pump-heat
title: How warm does pumping make the water?
question: A network pump moves {{V}} m³/s against {{dp}} kPa at {{eta}} % efficiency. Find the temperature rise of the water it pumps (ρ = 1000 kg/m³, $c_p$ = 4.19 kJ/kg K).
var: V | 0.5 | 3.0 | 0.25
var: dp | 300 | 900 | 50
var: eta | 70 | 88 | 2
let: P = dp*V/(eta/100)
answer: P/(V*1000*4.19)
unit: K
dp: 3
tol: 2
step: $P = {{dp}} \times {{V}}/{{eta/100:2}} = {{P:0}}$ kW
step: $\Delta T = {{P:0}}/({{V}} \times 1000 \times 4.19) =$ **{{P/(V*1000*4.19):3}} K**
```

**In one breath:** network pipes are sized from flow (load ÷ ρcₚΔT) and velocity; ground heat gain is small, but every kilowatt of pumping becomes heat in the water and load on the chillers. Indirect connection through a heat exchanger keeps the network and a tall building's pressures apart.

## The energy transfer station

The ETS is the building's front door to the network. At its heart are one or more **[[plate heat exchangers|plate-heat-exchanger]]** (PHEs): the district's primary water on one side, the building's secondary water on the other, never mixing. On the primary side sit a strainer, a control valve and the **[[cooling energy meter]]** the provider bills from. On the secondary side the building has its own variable-speed pumps, expansion vessel and water treatment, so the building loop of Ch 38 starts at the heat exchanger.

<figure class="fig" id="ch39-ets">
<svg viewBox="0 0 360 240" role="img" aria-label="Energy transfer station: district primary supply and return on the left with a strainer, control valve and energy meter; a counterflow plate heat exchanger in the middle; the building's secondary pump and pipes on the right" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path class="u" stroke-width="2.5" d="M20,80 H160 M20,170 H160"/>
<path stroke-width="2.5" d="M200,80 H340 M200,170 H340"/>
<rect x="160" y="60" width="40" height="130"/>
<path stroke="#E0B400" stroke-width="2" d="M168,64 V186 M176,64 V186 M184,64 V186 M192,64 V186"/>
<path d="M60,72 L80,88 V72 L60,88 Z M70,80 V66"/>
<rect x="64" y="60" width="12" height="6"/>
<circle cx="125" cy="80" r="9"/>
<path d="M119,80 H131 M125,74 V86"/>
<path d="M95,170 L105,182 L111,176"/>
<circle cx="265" cy="170" r="10"/>
<path d="M259,165 L273,170 L259,175"/>
<path class="u" d="M38,75 L30,80 L38,85 M40,165 L48,170 L40,175"/>
<path d="M318,75 L310,80 L318,85 M312,165 L320,170 L312,175"/>
<path stroke-width="0.8" d="M70,54 V60 M125,54 V71 M102,200 V182 M180,222 V190 M265,222 V180"/>
<g fill="currentColor" stroke="none">
<text x="5" y="22">DC return 13.5 °C</text>
<text x="215" y="22">Building return 14.5 °C</text>
<text x="35" y="50">Control valve</text>
<text x="112" y="50">Energy meter</text>
<text x="5" y="212">DC supply 4.5 °C</text>
<text x="105" y="212">Strainer</text>
<text x="215" y="212">Building supply 5.5 °C</text>
<text x="105" y="234">Plate heat exchanger</text>
<text x="250" y="234">Secondary pump</text>
</g>
</svg>
<figcaption>Our sketch of an ETS. District (primary) water rises through the plate heat exchanger while the building's (secondary) water falls: counterflow, with about 1 K approach at each end.</figcaption>
</figure>

```ng-figure
id: ch39-ets-figure
title: Reading an energy transfer station
svg: ref: notes#ch39-ets
caption: Tap each part: whose is it, and what does it do?
part: 70, 80 | Primary control valve | On the DC return; throttles district flow to hold the building's supply temperature.
part: 125, 80 | Energy meter | Flow meter plus a matched pair of temperature sensors; the bill comes from it.
part: 100, 170 | Strainer | Protects the plates from scale and debris from the network.
part: 180, 125 | Plate heat exchanger | Counterflow plates; the approach at each end is about 1 K.
part: 265, 170 | Secondary pump | The building's own variable-speed pump; the Ch 38 loop starts here.
part: 300, 80 | Building return | The temperature that sets the DC return and the bill's ΔT.
```

```ng-draw
id: ch39-draw-ets
title: Draw an energy transfer station
svg: ref: notes#ch39-ets
time: 5
```

The PHE is counterflow (Ch 4): primary water at 4.5 °C enters at one end and meets the building's 5.5 °C supply leaving; at the other end the primary leaves at 13.5 °C next to the building's 14.5 °C return entering. The gap at each end is the **[[heat-exchanger approach|heat-exchanger-approach]]**, here 1 K (*typical* design values are about 1–1.5 K). With equal flows and equal approaches, the temperature difference is the same all along the plates, so the **[[log-mean temperature difference|log-mean-temperature-difference]]** equals the approach.

:::formula Size of the exchanger
$\dot Q = UA\,\Delta T_\text{lm}$

With 1 K at both ends, $\Delta T_\text{lm}$ = 1 K, so $UA = \dot Q/1\ \text{K}$. A 1000 TR ETS needs $UA$ ≈ 3500 kW/K: a large plate pack. Halving the approach roughly doubles the area.
:::

The most important rule of the ETS follows from an energy balance and the approach. The primary return can be no warmer than the building return minus the hot-end approach, and the primary supply is colder than the building supply by the cold-end approach. So:

:::formula The plant's ΔT is capped by the building's
$\Delta T_\text{p} \le \Delta T_\text{s} + a_\text{cold} - a_\text{hot}$

With equal approaches, $\Delta T_\text{p} \le \Delta T_\text{s}$: no ETS can return the district a bigger ΔT than the building gives it.
:::

```ng-derive
id: ch39-derive-dt-cap
title: Show that the district ΔT cannot beat the building ΔT
prompt: For a counterflow ETS with primary supply $T_{ps}$, building supply $T_{ss} = T_{ps} + a_c$, building return $T_{sr}$ and a hot-end approach $a_h$, show that $\Delta T_p \le \Delta T_s + a_c - a_h$, and state what happens with equal approaches.
time: 5
check: Hot end: primary return cannot exceed $T_{sr} - a_h$ | 1
check: $\Delta T_p = T_{pr} - T_{ps} \le T_{sr} - a_h - T_{ps}$ | 1
check: Substitute $T_{ps} = T_{ss} - a_c$ to get $\Delta T_s + a_c - a_h$ | 1
check: Equal approaches: $\Delta T_p \le \Delta T_s$; the building owns the ΔT | 1
```

```ng-mnemonic
id: ch39-dt-owner
title: Who owns the district ΔT?
trick: **The plant can only send back what the building gives**
meaning: Through a counterflow ETS with equal approaches, the district ΔT is at most the building's ΔT.
meaning: A low building ΔT reaches the plant, the network pumps and the bill.
prompt: Can an ETS return the district a bigger ΔT than the building's?
```

The primary control valve sits on the DC return and throttles district flow to hold the building's supply temperature. When the building's load falls, its return gets cooler, the valve closes and the district flow falls. The energy meter multiplies the measured primary flow by the ΔT between its two matched sensors, hour by hour, into **[[refrigeration ton-hours|refrigeration-ton-hour]]** (RTh), the unit the consumption charge is billed in: 1 RTh is 1 TR for an hour, 3.517 kWh.

:::tip On site: the meter is the cash register
The provider owns the meter, but the building pays by it. At an ETS ΔT of 9 K, a 0.1 K error in one temperature sensor is a 1.1 % billing error, every hour of the year. Ask for the meter's calibration certificates and the sensor pair's matching, and witness the meter's first reading at handover.
:::

```ng-fill
id: ch39-ets-parts
title: Who owns which part of an ETS?
cols: Part | Usually owned by | Why it matters
row: Primary control valve and meter | [[district cooling provider]] | sets district flow; bills the building
row: Plate heat exchangers | [[provider or building, per contract]] | approach sets the building supply temperature
row: Secondary pumps and expansion vessel | [[building owner]] | the building loop starts here
row: Secondary water treatment | [[building owner]] | fouled plates raise the approach
```

**In one breath:** the ETS hands district cooling to the building through counterflow plate heat exchangers with about a 1 K approach; the primary valve on the DC return holds the building supply temperature and the energy meter bills in RTh. With equal approaches, the district's ΔT can never be larger than the building's.

## Low ΔT at the building, and why the provider charges for it

When the building returns water too cold (Ch 38's low ΔT syndrome), the ETS rule above passes the problem straight to the district. Suppose a 1000 TR building was designed for 5.5 °C supply and 14.5 °C return, a 9 K ΔT, but actually returns 11.5 °C. Its ΔT is 6 K; with 1 K approaches the primary ΔT is at most 6 K. The district must now send $3517/(4.19 \times 6) = 140$ L/s instead of $3517/(4.19 \times 9) = 93$ L/s for the same cooling: **50 % more water** through mains and pumps sized for the lower figure.

:::formula Extra district flow at low ΔT
$\dfrac{\dot m_\text{actual}}{\dot m_\text{design}} = \dfrac{\Delta T_\text{design}}{\Delta T_\text{actual}}$

Same load, lower ΔT, proportionally more flow. Pump power rises faster, with roughly the cube of flow on a friction-only network.
:::

Spread that over a network and the plant runs out of pumping before it runs out of chillers; customers at the far end get warm water. This is why Dubai's district cooling regulation lists a **[[low ΔT surcharge|low-delta-t-surcharge]]** among the charges the Supreme Council of Energy may approve, alongside capacity charges, consumption tariffs, connection fees and an excess cooling load surcharge ([Executive Council Resolution No. 6 of 2021, Art. 12, Dubai Legislation Portal](https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html)). How a surcharge is worked out depends on the customer's contract; read the contract's ΔT clause before you design the building's controls.

```ng-numerical
id: ch39-extra-flow
title: Extra district flow from a low building ΔT
question: An ETS carries {{Q}} TR. The contract ΔT is {{dtd}} K but the building returns only a {{dta}} K ΔT. Find the extra primary flow in L/s (c_p = 4.19 kJ/kg K, 1 L = 1 kg).
var: Q | 500 | 3000 | 100
var: dtd | 8 | 10 | 0.5
var: dta | 4 | 7.5 | 0.5
let: md = Q*3.517/(4.19*dtd)
let: ma = Q*3.517/(4.19*dta)
answer: ma - md
unit: L/s
dp: 1
tol: 2
step: Design flow $= {{Q}} \times 3.517/(4.19 \times {{dtd}}) = {{md:1}}$ L/s
step: Actual flow $= {{Q}} \times 3.517/(4.19 \times {{dta}}) = {{ma:1}}$ L/s
step: Extra $=$ **{{ma - md:1}} L/s**
```

```ng-explain
id: ch39-explain-low-dt
prompt: In three lines, explain to a building owner why their tower's low ΔT costs the district plant money, even though the cooling delivered is the same.
lines: 3
```

**In one breath:** a building's low ΔT passes through the ETS to the district as proportionally more flow: 6 K instead of 9 K means 50 % more water. Dubai's regulation allows a low ΔT surcharge; the contract's ΔT clause tells you how it is charged.

## Reading a district cooling contract

A district cooling bill has two main parts, and they pay for different things. The **[[capacity charge]]** is a yearly price per TR of **[[contracted capacity]]**, the peak the provider promises to supply whenever you ask. It pays for the plant, the network and the money borrowed to build them, so it is due even in a month you use nothing. The **[[consumption charge]]** is a price per RTh actually metered. It pays mostly for the electricity, water and chemicals used to make that cooling.

```ng-compare
id: ch39-capacity-vs-consumption
title: Capacity charge vs consumption charge
cols: Capacity charge | Consumption charge
row: Billed on | contracted peak TR | metered RTh
row: Pays for | plant, network, finance | electricity, water, chemicals
row: Due when idle? | yes | no
row: Building controls it by | not over-contracting | efficient use, good ΔT
```

Dubai's regulation requires a bill to show the contracted capacity and its unit rate and the consumption and its rate, in dirhams (Resolution No. 6 of 2021, Art. 11, as above). As an example of published prices, Gulf News listed Empower's capacity charge at AED 750 per RT a year and its consumption charge as 0.568 per RTh; the article prints the unit as fils, which reads as a slip for dirhams ([Gulf News, 3 Jul 2024](https://gulfnews.com/living-in-uae/housing/uae-what-are-the-district-cooling-charges-in-dubai-1.1720017124527)). Our worked numbers below use AED 750 per RT a year and AED 0.568 per RTh as illustrative values only; check the provider's current tariff.

:::formula Annual district cooling bill
$B = c_\text{cap}\,\text{RT}_\text{contract} + c_\text{cons}\,E_\text{RTh}$

$c_\text{cap}$ AED/RT·yr; $c_\text{cons}$ AED/RTh; $E$ RTh a year. Plus meter and other approved fees.
:::

A hotel contracts 1200 RT and uses 4.2 million RTh a year. It pays $750 \times 1200 = 900\,000$ for capacity and $0.568 \times 4.2 \times 10^6 = 2\,385\,600$ for consumption: AED 3.29 million, or about AED 0.78 per RTh all in. Dividing the year's RTh by the contracted RT gives the **[[equivalent full-load hours]]** (EFLH), here 3500 h. The fewer hours a building uses its contracted peak, the more the capacity charge weighs on each RTh.

```ng-graph
id: ch39-effective-price
title: All-in price per RTh against equivalent full-load hours
x: Equivalent full-load hours (h/yr) | 1000 | 6000
y: AED per RTh | 0.5 | 1.5
curve: All-in price | cc/x + cu
slider: cc | Capacity charge (AED/RT·yr) | 500 | 1000 | 50 | 750
slider: cu | Consumption charge (AED/RTh) | 0.3 | 0.8 | 0.02 | 0.57
preset: Office, short hours | cc=750, cu=0.57
preset: Cheaper energy | cc=750, cu=0.40
note: All-in price = capacity charge ÷ EFLH + consumption charge. Illustrative tariffs; a building with few full-load hours pays most per RTh.
```

That is why the contracted capacity is the most expensive number a designer writes down. Every surplus TR costs the capacity charge every year for the life of the contract: contracting 1200 RT for a building whose real peak is 1000 RT wastes about AED 150 000 a year at the illustrative rate. Contract too little and the building pays an excess-load surcharge or simply gets warm water at the peak. In Dubai the rules for setting contracted load are themselves regulated: a 2025 Executive Council resolution on district cooling service is on the Dubai Legislation Portal, and the Trakhees authority published a 2025 circular on regulations for establishing the contracted cooling load. We could not open either text for this chapter, so read them before you quote a figure from them.

Abu Dhabi regulates district cooling through its Department of Energy. The DoE's District Cooling Regulation (Chairman Decision No. 44 of 2019) sets out a tariff of a one-time connection charge, a recurring capacity charge, a consumption charge and ancillary charges, with consumption bills based on actual metered energy, and requires the levelised cost to be below the best conventional cooling alternative ([DoE District Cooling Regulation, first edition](https://www.doe.gov.ae/-/media/Project/DOE/Department-Of-Energy/Media-Center-Publications/English-Files/Decision-44---District-Cooling-Regulation.pdf)).

```ng-mnemonic
id: ch39-seat-ride
title: Two charges, two things paid for
trick: **Capacity books the seat, consumption pays the ride**
meaning: Capacity charge: the TR reserved for you, paid every year whether you use it or not.
meaning: Consumption charge: the RTh you actually metered.
prompt: Which charge do you still pay in a month with no cooling?
```

```ng-numerical
id: ch39-annual-bill
title: Annual bill and all-in price
question: A building contracts {{RT}} RT at AED {{cc}} per RT a year and meters {{E}} million RTh a year at AED {{cu}} per RTh. Find the all-in price in AED per RTh.
var: RT | 500 | 3000 | 100
var: cc | 600 | 900 | 50
var: E | 1 | 12 | 0.5
var: cu | 0.4 | 0.7 | 0.02
let: B = cc*RT + cu*E*1000000
answer: B/(E*1000000)
unit: AED/RTh
dp: 3
tol: 1
step: Capacity $= {{cc}} \times {{RT}} = {{cc*RT}}$ AED
step: Consumption $= {{cu}} \times {{E}} \times 10^6 = {{cu*E*1000000:0}}$ AED
step: All-in $= {{B:0}}/({{E}} \times 10^6) =$ **{{B/(E*1000000):3}} AED/RTh**
```

**In one breath:** the bill is capacity (AED per contracted RT a year, due whatever you use) plus consumption (AED per metered RTh); the all-in price per RTh is the capacity charge over the EFLH plus the consumption charge. Contracted capacity is the costliest number in the design; Dubai and Abu Dhabi both regulate how it is charged.

## Commissioning an ETS and the faults you will meet

An ETS joins two owners' water at one heat exchanger, so commissioning is a joint job. The provider will not open its valves onto a building loop that is dirty, full of air or untested.

```ng-steps
id: ch39-ets-commissioning
title: Bringing an ETS online
step: **Flush and clean the building loop** with the ETS bypassed; strainers checked, water quality tested against the provider's limits.
step: **Pressure-test** both sides of the heat exchangers to the contract test pressures; check for cross-leaks.
step: **Fill the primary side** under the provider's supervision; vent air at the high points.
step: **Commission the meter:** flow meter, matched sensor pair, communication to the provider's system; record the first reading.
step: **Tune the control valve** on the DC return to hold the building supply temperature without hunting.
step: **Prove the ΔT** under real load: trend primary and secondary temperatures for a week before handover.
```

The site faults are almost always on the building side, even when the complaint is "district cooling is not cold enough".

```ng-fill
id: ch39-ets-faults
title: ETS faults: symptom and first suspect
cols: Symptom | First suspect | First check
row: Building supply 2 K above setpoint at peak | [[plate pack fouled or primary strainer blocked]] | approach and strainer ΔP
row: Low ΔT surcharge every month | [[building bypasses or three-way valves]] | coil return temperatures
row: Primary valve hunting | [[valve oversized or tuned too fast]] | valve authority and loop tuning
row: Meter reads more than expected | [[sensor pair drift or flow meter error]] | calibration certificates
```

:::tip On site: is it the network or the building?
Compare the primary supply temperature at the ETS with the provider's contract supply. If the primary arrives on time and cold but the building supply is warm, the fault is in the plate pack, the strainer or the valve. If the primary itself arrives warm, it is the network's problem: ask the provider for the plant supply and the network flow at the same hour.
:::

**In one breath:** commission an ETS as a joint job (flush, test, fill, meter, tune, prove the ΔT), and when the building is warm, compare the primary supply with the contract before blaming anyone: most faults sit in the building's plates, strainers, valves or coils.
