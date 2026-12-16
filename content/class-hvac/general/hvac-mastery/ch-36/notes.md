# Ch 36 · Designing for the Gulf: climate, codes and landmark projects

Everything in Units A to G works anywhere on Earth. This unit is about one place: the Gulf, where cooling runs most of the year, where a summer afternoon can pass 46 °C, where the sea breeze carries water vapour that a chiller has to condense, and where some of the largest cooling plants in the world sit under car parks. An engineer who has learnt the theory and then moves into a technical role here meets the same questions every week: which design day sizes the fresh-air unit, which authority signs off the drawings, which rating system sets the minimum, and why a design that works in Europe trips on a July afternoon in Dubai. This chapter answers them and sets the map for the rest of Unit H: chillers, plants, district cooling, air-side products, controls, submittals, commissioning and the site casebook.

:::tip You need from earlier
- Moist air: humidity ratio, enthalpy and the psychrometric chart (Ch 18–19)
- Cooling load: sensible and latent parts, fresh-air load (Ch 24–25)
- COP, EER and the ton of refrigeration (Ch 1 and Ch 3)
- Pressure as $\rho g h$ and pump head (Ch 5)
:::

## Why the Gulf is a different design problem

Three things make Gulf cooling different from the textbook case. First, **duration**: cooling is needed nearly all year, so an inefficient plant is not a small summer cost but a twelve-month one, and part-load efficiency matters more than the peak figure. Second, **moisture**: the coastal cities sit beside a warm, shallow sea. Summer [[dew points|dew-point]] can exceed 30 °C on the coast ([Wikipedia, *Dubai*: climate](https://en.wikipedia.org/wiki/Dubai)), higher than the dry-bulb temperature of a European summer afternoon. That moisture arrives with every litre of fresh air and has to be condensed out, so the **[[latent load]]** of fresh air often decides the size of the coil. Third, **dust, sand and salt**: coils foul, filters load, air-cooled condensers recirculate their own hot air on still afternoons, and outdoor steel corrodes. Every product chapter in this unit comes back to these three.

The heat itself is real too. Dubai's recorded maximum is 49.0 °C and August, the hottest month, averages a high of about 40 °C (same source). Air-cooled equipment must reject heat into that air, and every degree it climbs raises the compressor's lift.

<aside class="side-note"><b>Side note:</b> the inland cities (Riyadh, Al Ain) are hotter and much drier than the coast. Their fresh-air load is mostly sensible; the coastal ones carry a heavy latent load. Never copy a design day from one to the other.</aside>

```ng-explain
id: ch36-why-gulf
prompt: In three lines, explain why part-load efficiency matters more in the Gulf than in a cool climate.
lines: 3
```

**In one breath:** the Gulf asks for cooling almost all year, its coastal air is very humid and its air is dusty and salty. Long running hours make part-load efficiency count; humid fresh air makes the latent load decide the coil; dust and heat attack condensers and filters.

## Two design days, not one

<aside class="side-note"><b>ASHRAE Handbook companion:</b> Climatic design data per weather station is in Fundamentals Ch 14, <a href="#/hvac/ashrae-companion/ch-14">Climatic Design Information</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

Students learn one outdoor design point. Gulf engineers use two. The **hottest-day** point (high dry-bulb with its usual wet-bulb) sizes the envelope load and the air-cooled condenser. The **most-humid** point (highest dew point with its usual dry-bulb) sizes everything that handles fresh air: the **[[fresh-air handling unit]]** coil, the dehumidifying capacity and the condensate drains. A **[[design day]]** is chosen from long weather records so that it is exceeded only a small fraction of the year; ASHRAE publishes these values per weather station, and a local authority or a project brief may fix its own. Always use the values your authority or client states, and say which in the design basis.

Here is why two points matter, with illustrative numbers (not an authority's values). Take a hot day at 46 °C dry-bulb with 29 °C wet-bulb, and a humid day at 35 °C with a 30 °C dew point. On the chart:

| Point | W, g/kg | h, kJ/kg |
|---|---|---|
| Hot, 46 °C | 18.4 | 93.7 |
| Humid, 35 °C | 27.2 | 105.0 |
| Room, 24 °C | 9.3 | 47.8 |
| Coil off, 13 °C | 9.3 | 36.6 |

The humid day is eleven degrees cooler but carries **more** energy per kilogram, because nearly 9 g more water vapour each holding about 2.5 kJ of latent heat.

<figure class="fig" id="ch36-two-design-days">
<svg viewBox="0 0 340 220" role="img" aria-label="Sketch of a psychrometric chart with the saturation curve, a hot design day at 46 degrees, a humid design day at 35 degrees, the room point and the coil leaving point, with process lines from both design points to the coil leaving point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,190 H320 M30,190 V20"/>
<path d="M30,148 C50,138 65,131 100,109 C120,96 135,80 156,58 C163,50 170,40 181,26" stroke-width="2"/>
<path d="M205,40 L51,139" class="u" stroke-dasharray="5 4"/>
<path d="M282,89 L51,139" class="u" stroke-dasharray="5 4"/>
<path d="M51,139 H128" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<circle cx="51" cy="139" r="4"/><circle cx="128" cy="139" r="4"/><circle cx="205" cy="40" r="4"/><circle cx="282" cy="89" r="4"/>
<text x="228" y="55">Humid day</text>
<text x="238" y="122">Hot day 46 °C</text>
<text x="96" y="172">Room 24 °C</text>
<text x="4" y="180">Coil off</text>
<text x="240" y="208">dry-bulb →</text>
<text x="4" y="14">W ↑</text>
<text x="190" y="22">saturation</text>
</g>
</svg>
<figcaption>Two design days on one chart. The humid day (left, high) sits on a higher enthalpy line than the hot day (right, lower), so it sizes the fresh-air coil.</figcaption>
</figure>

```ng-figure
id: ch36-design-days-figure
title: Hot day or humid day?
svg: ref: notes#ch36-two-design-days
caption: Tap each point: which one sizes which piece of equipment?
part: 205, 40 | Humid design day | Highest dew point: sizes the FAHU coil and condensate drains.
part: 282, 89 | Hot design day | Highest dry-bulb: sizes the envelope load and air-cooled condensers.
part: 128, 139 | Room | 24 °C, 50 %: the space condition the supply must hold.
part: 51, 139 | Coil leaving air | About 13 °C saturated, dry enough to absorb the room's latent gains.
```

The fresh-air load is simply mass flow times the enthalpy drop:

:::formula Fresh-air (FAHU) coil load
$\dot Q = \dot m_a (h_\text{out} - h_\text{coil})$, with $\dot m_a = \dfrac{\dot V}{v}$

$\dot V$ in m³/s, $v$ ≈ 0.91 m³/kg for hot humid air, h in kJ/kg of dry air, $\dot Q$ in kW. Slip: using 1.2 kg/m³ for hot humid air overstates the mass by about 10 %.
:::

For 1000 L/s of fresh air on the humid day: $\dot m_a = 1/0.911 = 1.10$ kg/s and $\dot Q = 1.10 \times (105.0 - 36.6) = 75$ kW, about 21 TR. On the hot day the same air needs only $1.10 \times (93.7 - 36.6) \approx 61$ kW (using its own specific volume, a little higher). A FAHU sized on the hot day would be about one fifth short on the very days when the building feels sticky.

The condensate is large too: $1.10 \times (27.2 - 9.3)$ g/kg ≈ 20 g/s, about 70 L/h per 1000 L/s of fresh air. That water is clean enough to reuse for irrigation or cooling-tower make-up, which is why **[[condensate recovery]]** appears in Gulf green-building rules and in the Burj Khalifa story below.

:::tip The trap: one design point
A load sheet that shows only "46 °C / 29 °C" for every system is a red flag. Ask which point sized the FAHU coils and the condensate drains.
:::

```ng-numerical
id: ch36-fahu-load
title: Fresh-air coil load on a humid day
question: A FAHU brings in {{V}} L/s of outdoor air at an enthalpy of {{ho}} kJ/kg (specific volume 0.91 m³/kg) and cools it to 36.6 kJ/kg. Find the coil load in kW and in TR.
var: V | 500 | 5000 | 250
var: ho | 90 | 110 | 1
let: m = V/1000/0.91
let: Q = m*(ho - 36.6)
answer: Q
unit: kW
dp: 1
tol: 2
step: $\dot m_a = \dfrac{ {{V}}/1000 }{0.91} = {{m:3}}$ kg/s
step: $\dot Q = {{m:3}} \times ({{ho}} - 36.6) =$ **{{Q:1}} kW** $= {{Q/3.517:1}}$ TR
```

**In one breath:** size envelope loads and air-cooled condensers on the hottest day, but fresh-air coils and drains on the most humid day; on the coast the humid day carries more enthalpy. Fresh-air load is $\dot m_a \Delta h$, and its condensate is worth recovering.

## How much fresh air: ASHRAE 62.1 in one page

Most Gulf specifications call up **ASHRAE Standard 62.1** for ventilation (check the edition the authority adopts). Its **[[ventilation rate procedure]]** gives the outdoor air a zone needs from two parts: one for people and one for the floor area, because pollutants come from both.

:::formula Breathing-zone outdoor air (ventilation rate procedure)
$V_{bz} = R_p P_z + R_a A_z$, then $V_{oz} = V_{bz}/E_z$

$R_p$ L/s per person, $P_z$ people, $R_a$ L/s per m², $A_z$ m², $E_z$ zone air-distribution effectiveness (1.0 for cool air supplied at the ceiling). Office: $R_p = 2.5$, $R_a = 0.3$.
:::

A 500 m² open office for 50 people: $V_{bz} = 2.5 \times 50 + 0.3 \times 500 = 125 + 150 = 275$ L/s. With ceiling supply of cool air $E_z = 1.0$, so 275 L/s goes to that zone. Several zones on one air handler need the system calculation of the standard (it adds for the zone that is worst off); the FAHU-plus-FCU layout common in the Gulf avoids most of that because the FAHU delivers 100 % outdoor air straight to each zone.

```ng-numerical
id: ch36-vrp
title: Outdoor air for an office zone
question: An office zone of {{A}} m² holds {{P}} people. Using $R_p = 2.5$ L/s per person, $R_a = 0.3$ L/s per m² and $E_z = 1.0$, find the zone outdoor airflow.
var: A | 100 | 1500 | 50
var: P | 8 | 150 | 2
answer: 2.5*P + 0.3*A
unit: L/s
dp: 0
tol: 1
step: $V_{bz} = 2.5 \times {{P}} + 0.3 \times {{A}} = {{2.5*P}} + {{0.3*A}}$
step: $V_{oz} = V_{bz}/1.0 =$ **{{2.5*P + 0.3*A:0}} L/s**
```

:::tip Occupancy is a design input, not a guess
Take $P_z$ from the architect's occupancy schedule or the standard's default density, and write it in the design basis. A meeting room designed for 6 and used by 20 will feel stuffy whatever the FAHU does; demand control with CO₂ sensors (Ch 44) helps only if the peak airflow was right.
:::

**In one breath:** ASHRAE 62.1 sets outdoor air as people times $R_p$ plus floor area times $R_a$, divided by the distribution effectiveness. An office needs 2.5 L/s per person plus 0.3 L/s per m²; a dedicated FAHU sends that air straight to each zone.

## The rulebook: who signs what

A Gulf project answers to several layers of rules at once. Learn who owns which layer and you will know where a comment on your drawing came from.

**International standards** set the engineering method. ASHRAE 90.1 is the energy standard (minimum equipment efficiencies, controls, fan power, pump power); 62.1 is ventilation. Specifications also call up AHRI rating standards for equipment (Ch 37), SMACNA for ductwork and CIBSE or BSRIA guides for commissioning. Read the edition the local code names, not the newest one on the shelf: ASHRAE published 90.1-2025 in 2025 ([ANSI blog](https://blog.ansi.org/ansi/ansi-ashrae-ies-90-1-2025-energy-standard/)), but an authority may still refer to an older one.

**City and emirate rules** decide approval. In Dubai, **[[Al Sa'fat|al-safat]]**, Dubai Municipality's green building system, replaced the Green Building Regulations and Specifications from 19 October 2020; every new building must meet its mandatory requirements for the **Silver Sa'fa**, with Golden and Platinum optional; the second edition is dated January 2023 ([Dubai Municipality](https://www.dm.gov.ae/municipality-business/al-safat-dubai-green-building-system/)). Dubai also has the **Dubai Building Code** (2021 edition), which relies mainly on British-European and American codes in their latest editions unless it names a specific one ([Dubai Building Code 2021, Part A](https://u.ae/-/media/Documents-2023/Dubai-Building-Code_English_2021-Edition_compressed-(1).pdf)). In Abu Dhabi, **[[Estidama|estidama]]**'s Pearl Rating System has required at least **1 Pearl** for all new development since autumn 2010, and **2 Pearls** for government buildings ([Wikipedia, *Pearl Rating System*](https://en.wikipedia.org/wiki/Pearl_Rating_System_(Abu_Dhabi))).

**Federal product rules** decide what may be sold. The UAE energy-efficiency labelling standard UAE.S 5010 has parts for small air conditioners (5010-1) and large ones (5010-5); a 2024 draft revision of both drew comments from European manufacturers on test methods ([Eurovent position paper, Oct 2024](https://www.eurovent.eu/wp-content/uploads/position-papers-files-public/pp-2024-10-18-eurovent-comments-on-uae.s-5010-5.pdf)). The labelling body was known as ESMA; its standards work now sits with the federal Ministry of Industry and Advanced Technology. A product without the right registration cannot be supplied, however good its sheet.

**Utility and district-cooling rules** decide the connection. DEWA supplies Dubai's electricity and water. District cooling in Dubai is regulated by the Regulatory and Supervisory Bureau (RSB) under Executive Council Resolution No. 6 of 2021: only licensed providers may supply cooling, they need approval before installing equipment, and consumption is billed under a tariff based on cooling capacity or another RSB-approved system ([Khaleej Times, 10 Mar 2021](https://www.khaleejtimes.com/news/dubai-issues-new-regulations-for-district-cooling-services)). Abu Dhabi's Department of Energy issues its own district cooling regulations. Dubai's legislation portal also lists a 2025 resolution on district cooling services; read the current text before you quote any clause.

**Fire and life safety** (civil defence) owns smoke control, stair pressurisation and fire dampers; Ch 42 and Ch 47 return to them.

```ng-fill
id: ch36-who-owns-what
title: Which layer owns which question?
cols: Question on a project | Who answers it
row: Minimum chiller efficiency in the energy model | [[ASHRAE 90.1 (as adopted)]]
row: Outdoor air for each zone | [[ASHRAE 62.1 (as adopted)]]
row: Mandatory green requirements for a new Dubai building | [[Al Sa'fat, Silver Sa'fa]]
row: Minimum rating for a new Abu Dhabi building | [[Estidama, 1 Pearl]]
row: Licence to sell cooling to a Dubai tower | [[RSB (district cooling)]]
row: May this split unit be sold in the UAE? | [[UAE.S 5010 registration]]
```

```ng-compare
id: ch36-safat-vs-estidama
title: Al Sa'fat and Estidama side by side
cols: Al Sa'fat (Dubai) | Estidama Pearl (Abu Dhabi)
row: Owner | Dubai Municipality | Abu Dhabi planning authority (Urban Planning Council at launch)
row: In force | Replaced the Green Building Regulations from 19 Oct 2020 | Mandatory since autumn 2010
row: Minimum for new buildings | Silver Sa'fa | 1 Pearl
row: Higher levels | Golden, Platinum | 2 Pearls (government) up to 5
```

```ng-mnemonic
id: ch36-five-layers
title: Five layers of Gulf rules
trick: **S**ome **C**ities **F**ix **U**nusual **F**ines
meaning: **S**tandards (ASHRAE, AHRI), **C**ity codes (Al Sa'fat, Estidama, Dubai Building Code), **F**ederal product rules (UAE.S 5010), **U**tility and district-cooling regulators (DEWA, RSB, DoE), **F**ire and life safety.
prompt: Name the five layers of rules a Gulf HVAC design answers to.
```

**In one breath:** ASHRAE 90.1 and 62.1 give the method; Al Sa'fat (Silver mandatory in Dubai), the Dubai Building Code and Estidama (1 Pearl mandatory in Abu Dhabi) give approval; UAE.S 5010 decides which products may be sold; RSB licenses district cooling in Dubai; civil defence owns smoke control.

## Efficiency language: kW/TR, COP and EER

Gulf plant rooms talk in **[[kW per ton|kw-per-ton]]**: electrical kilowatts drawn per [[ton of refrigeration|ton-of-refrigeration]] delivered. Lower is better. A chiller at 0.55 kW/TR and a whole plant (chillers plus pumps plus cooling towers) at 0.85 kW/TR are two different numbers; always ask which one a brochure quotes.

:::formula kW/TR and COP
$\text{COP} = \dfrac{3.517}{\text{kW/TR}}$, $\text{EER} = \dfrac{12}{\text{kW/TR}}$ (Btu/Wh)

1 TR = 3.517 kW = 12 000 Btu/h. Slip: comparing a chiller-only kW/TR with a plant kW/TR.
:::

So 0.60 kW/TR is a [[COP|coefficient-of-performance]] of $3.517/0.60 = 5.86$; 0.55 kW/TR is 6.39. The same idea runs through the energy standard (minimum full-load and part-load values), the district cooling contract (plant kW/TR is the provider's cost) and the BMS dashboard (Ch 45).

```ng-graph
id: ch36-cop-vs-kwtr
title: COP against kW/TR
x: kW/TR | 0.4 | 1.4
y: COP | 2 | 9
curve: COP | 3.517/x
note: A hyperbola: saving 0.1 kW/TR is worth more COP at the efficient end than at the poor end.
```

```ng-numerical
id: ch36-kwtr-cop
title: From kW/TR to COP and annual energy
question: A chiller delivers {{TR}} TR at {{k}} kW/TR for {{h}} equivalent full-load hours a year. Find its COP and its yearly electricity use in MWh.
var: TR | 200 | 2000 | 100
var: k | 0.50 | 0.90 | 0.05
var: h | 2000 | 5000 | 250
answer: TR*k*h/1000
unit: MWh
dp: 0
tol: 1
step: $\text{COP} = 3.517/{{k}} = {{3.517/k:2}}$
step: Power $= {{TR}} \times {{k}} = {{TR*k:0}}$ kW
step: Energy $= {{TR*k:0}} \times {{h}}/1000 =$ **{{TR*k*h/1000:0}} MWh**
```

**In one breath:** kW/TR is power drawn per ton delivered; COP is 3.517 divided by it. Always separate chiller kW/TR from whole-plant kW/TR, and multiply by full-load hours to see what an efficiency gap costs in a year.

## Case study: Burj Khalifa, cooling a vertical city

The tower (828 m, 160 floors, opened January 2010) is cooled from its own district cooling plant, **DCP-1**, of **42 000 TR**, with **20** centrifugal chillers of one maker's water-cooled range and four air-cooled chillers on the 155th and 159th floors as standby for the data rooms. Chilled water climbs the tower through **heat exchangers at three different elevations**, each with its own primary and secondary pump sets ([Gulf News, 2009](https://gulfnews.com/amp/story/uae%2Fcool-job-air-conditioning-burj-dubai-1.559999)). An ice-slurry **[[thermal energy storage]]** system makes ice at night, off-peak, and melts it in the afternoon peak or if a chiller fails ([Alfa Laval](https://www.alfalaval.com/media/stories/industries/worlds-tallest-building-stays-cool-with-innovative-ice-storage-system)). Condensate from the cooling equipment, about **15 million gallons a year**, irrigates the park around the tower (Gulf News, same article). The chillers used HCFC-123, chosen then for its low GWP; Ch 37 explains why newer plants choose different refrigerants.

<aside class="discovery"><span class="discovery__kicker">Lesson · Dubai, 2010</span><b class="discovery__title">Why a tall tower needs heat exchangers on the way up</b><p>Water standing in a pipe presses on everything below it with $\rho g h$. Every 100 m of water column adds about 9.8 bar. Chiller water boxes are commonly built for about 10 bar (150 psig) as standard; a pipe run straight up hundreds of metres would put several times that on the plant.</p><p class="discovery__why"><b>Why it matters here:</b> a <b>pressure-break heat exchanger</b> separates the tower into zones, so each loop carries only its own height of water.</p></aside>

The physics is Ch 5's $\Delta p = \rho g h$. A 300 m column of water gives $1000 \times 9.81 \times 300 = 2.94$ MPa, about 29 bar, on the equipment at the bottom, before the pump adds its head. Splitting the tower into zones with a **[[pressure-break heat exchanger]]** keeps each loop within the rating of its pipes, valves and coils. The price is temperature: each plate heat exchanger needs an approach of roughly 1 K, so the chilled water reaching the top zone is a little warmer than the plant's supply, and the coils up there must be selected for it.

<figure class="fig" id="ch36-pressure-zones">
<svg viewBox="0 0 340 260" role="img" aria-label="A tall tower split into three pressure zones, each fed through a heat exchanger station from the zone below, with the cooling plant at the base" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M120,240 V20 H180 V240" stroke-width="2"/>
<path d="M120,160 H180 M120,100 H180" stroke-dasharray="4 4"/>
<rect x="15" y="215" width="80" height="25"/>
<path d="M95,228 H150 V190" class="u" stroke-width="2"/>
<path d="M150,180 V130" class="u" stroke-width="2"/>
<path d="M150,120 V70" class="u" stroke-width="2"/>
<rect x="140" y="180" width="20" height="10" fill="#E0B400" stroke="none"/>
<rect x="140" y="120" width="20" height="10" fill="#E0B400" stroke="none"/>
<rect x="140" y="60" width="20" height="10" fill="#E0B400" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="196" y="60">Zone 3 loop</text>
<text x="196" y="125">Zone 2 loop</text>
<text x="196" y="190">Zone 1 loop</text>
<text x="15" y="205">Cooling plant</text>
<text x="196" y="250">plate HX (yellow)</text>
</g>
</svg>
<figcaption>Each zone's water loop is separate; a plate heat exchanger (yellow) passes the cooling upward without passing the static pressure.</figcaption>
</figure>

```ng-figure
id: ch36-zones-figure
title: Pressure zones in a supertall tower
svg: ref: notes#ch36-pressure-zones
caption: Tap each heat-exchanger station and the plant.
part: 150, 185 | First heat-exchanger station | Separates the plant loop from zone 1; each side has its own pumps.
part: 150, 125 | Second station | Zone 2 sees only its own column of water.
part: 150, 65 | Third station | The top zone gets water about one approach warmer than the zone below.
part: 55, 228 | Cooling plant | Chillers, pumps and ice storage; the heaviest equipment stays low.
```

```ng-draw
id: ch36-draw-zones
title: Draw the pressure zones of a tall tower
svg: ref: notes#ch36-pressure-zones
time: 4
```

```ng-numerical
id: ch36-static-head
title: Static pressure at the bottom of a riser
question: A closed chilled-water riser is {{H}} m tall. Find the static pressure it puts on equipment at the bottom (water 1000 kg/m³), in bar, and say whether a 10.3 bar (150 psig) water box is enough before any pump head is added.
var: H | 40 | 400 | 10
answer: 1000*9.81*H/100000
unit: bar
dp: 2
tol: 1
step: $p = \rho g H = 1000 \times 9.81 \times {{H}} = {{9810*H:0}}$ Pa
step: $p =$ **{{9810*H/100000:2}} bar**, compared with 10.3 bar for a standard water box
```

**In one breath:** Burj Khalifa runs on a 42 000 TR plant of 20 centrifugal chillers, ice storage for the peak and heat exchangers at three heights that break the tower into pressure zones; condensate irrigates its park. Each 100 m of water adds about 10 bar, so supertall towers need pressure breaks.

## Case study: district cooling at city scale

**[[District cooling]]** makes chilled water in large central plants and pipes it to many buildings, which pay for capacity and consumption instead of owning chillers. The Gulf runs the largest systems anywhere. Empower, in Dubai, began in 2003 with one plant and about 5 400 RT connected in 2004; by the end of 2025 it had about **1.7 million RT** connected, and its Business Bay network alone served 201 buildings with 276 545 RT ([Dubai Media Office, Jan 2026](https://www.mediaoffice.ae/en/news/2026/january/20-01/empower-connected-capacity)). Tabreed, based in Abu Dhabi, reported **1.57 million RT** connected and **99** operating plants at the end of 2025 (81 in the UAE, others in Saudi Arabia, Oman, Bahrain, India and Egypt), and a concession for 250 000 RT at Palm Jebel Ali with first cooling expected in late 2027 or early 2028 ([Zawya, Feb 2026](https://www.zawya.com/en/press-release/companies-news/tabreed-reports-fy-2025-revenue-of-aed-246bln-as-capacity-growth-and-strategic-execution-drive-platform-resilience-lotmz2su)). For Expo 2020, Emicool built a plant designed for **60 000 TR** in two phases; phase 1, about 20 000 TR, was running by March 2021 ([Emicool](https://www.emicool.com/media-center/press-releases/emicool-completes-phase-1-of-ai-enabled-cooling-plant-delivering-a-total-of-60-000-tr-to-dubai-expo-2020)).

Why does the Gulf favour it? A large plant runs big water-cooled centrifugal chillers near their best efficiency, shares standby between hundreds of buildings (their peaks do not all coincide) and can carry thermal storage; the building owner frees roof and plant space. The engineer on the building side meets it at the **[[energy transfer station]]** (ETS): plate heat exchangers, control valves and meters where the provider's water hands its cooling to the building loop. Ch 39 is all about that interface, and about the most common complaint in it: a building that returns water too cold (low ΔT) and so pays for flow it did not need.

:::tip On site: the ΔT clause
District cooling contracts set a minimum return temperature or ΔT. A building with dirty coils, open bypasses or three-way valves returns cold water and the provider may charge for it. Check ΔT on the BMS before blaming the provider's supply temperature.
:::

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/DXBMediaOffice/status/2025810632889766018">Empower's fifth Business Bay district cooling plant: 44,000 RT</a> · Dubai Media Office (@DXBMediaOffice), 2026. The official announcement of a design contract in the network this section describes. Use it to check the scale on paper: how many 2 000 TR chillers would 44,000 RT need, before standby? <i>Opens X in a new tab.</i></aside>

**In one breath:** Gulf district cooling runs at the scale of millions of tons: Empower about 1.7 million RT and Tabreed 1.57 million RT at the end of 2025, Expo 2020 a 60 000 TR plant. Buildings meet it at the energy transfer station, where ΔT decides the bill.

## Case study: cooling open-air stadiums in Qatar

Qatar 2022 cooled open stadiums with air, not by chilling the whole volume. Seven of the eight tournament stadiums used the system; Stadium 974, fully demountable, was naturally ventilated. Cooled air was supplied through grilles in the stands and large nozzles at the pitch side, then drawn back, re-cooled, filtered and supplied again. The stadium shell and insulation held a "cool bubble" with **[[spot cooling]]** only where people are, aimed at 18–24 °C, and the bowls needed cooling only for about two hours before an event. At Al Janoub, under-seat diffusers pushed air out at an angle; at Al Bayt, a lighter façade lowered the inside temperature by about 5 °C. The idea was first shown at Khalifa International Stadium in 2017, developed by the organising committee with Qatar University and Dr Saud Abdulaziz Abdul Ghani, who estimated it 40 % more sustainable than existing methods ([FIFA, *Dr Cool*](https://inside.fifa.com/en/news/dr-cool-the-mastermind-behind-qatar-2022-s-air-cooled-stadiums); [FIFA, *Legacy in action*](https://inside.fifa.com/en/news/legacy-in-action-qatars-revolutionary-stadium-cooling-technology)).

The engineering lesson travels: cool the **occupied zone**, not the volume; use the building's shape to keep wind from blowing the cool air away; recirculate because the air you have already cooled is the cheapest air to cool again; and fix the envelope (colour, shading) before adding chillers.

```ng-explain
id: ch36-stadium-lesson
prompt: In three lines, explain why cooling only the occupied zone of a stadium uses far less energy than cooling the whole bowl.
lines: 3
```

**In one breath:** Qatar's stadiums cooled people, not the bowl: supply through grilles and pitch-side nozzles, recirculation, a shell that holds a cool bubble, 18–24 °C for about two hours before a match. The lesson: occupied-zone cooling, recirculation and envelope first.

## Your role in the project chain

Most technical roles in Gulf HVAC sit in one link of a long chain, and knowing the chain makes you useful in any link. A **consultant** (the design engineer) writes the design basis, drawings and specification. A **main or MEP contractor** buys and installs. A **manufacturer or supplier** selects the product, prepares the **[[submittal]]** that proves it meets the specification, and supports start-up. The authority or green-building reviewer checks compliance. A **commissioning** and **TAB** team proves it works; the **facility manager** runs it for twenty years.

```ng-steps
id: ch36-project-chain
title: From specification to handover
step: **Design basis and specification:** design days, loads, standards, efficiency and acoustic limits written by the consultant.
step: **Selection and submittal:** the supplier selects the product and shows compliance clause by clause (Ch 45).
step: **Approval and order:** consultant comments, resubmission, approval; long-lead items like chillers ordered early.
step: **Factory test and delivery:** witnessed performance test where specified, then shipping and storage on site.
step: **Installation and pre-commissioning:** flushing, pressure tests, electrical checks, controls wiring.
step: **Commissioning and TAB:** start-up, functional tests, air and water balancing, BMS sequences proved (Ch 46).
step: **Handover and operation:** O&M manuals, training, snag closure, then years of operation and its faults (Ch 47).
```

```ng-mnemonic
id: ch36-chain
title: The project chain
trick: **D**on't **S**ubmit **A**nything **F**ailing **I**nspection, **C**hecker **H**appy
meaning: **D**esign basis, **S**ubmittal, **A**pproval, **F**actory test, **I**nstallation, **C**ommissioning and TAB, **H**andover.
prompt: List the seven links from specification to handover.
```

:::tip On site: read the design basis first
Whatever your link, the design basis (design days, indoor conditions, diversity, standards and editions) answers half the arguments later. If a project has none, write one and get it agreed before selecting anything.
:::

```ng-explain
id: ch36-chain-explain
prompt: In three lines, explain why a supplier's engineer should read the consultant's design basis before selecting a chiller.
lines: 3
```

**In one breath:** design basis, submittal, approval, factory test, installation, commissioning and handover: a Gulf HVAC role sits in one link but must understand all seven. The design basis settles most arguments.
