# Ch 9 · Cooling and heating coils

The air has been cleaned (Ch 7) and pre-treated by the wheel (Ch 8). Now it reaches the part that does most of the work: the chilled-water coil. In a Gulf FAHU this coil cools 100 % outdoor air from the wheel's leaving state to about 12 °C and pulls water out of it, every hour of the year. It is also the part that rots first on a coast, carries water into the fan when it is pushed too hard, and loses capacity quietly when its water flow is turned down. This chapter takes the coil apart (tubes, fins, headers, casing, coating, eliminator), then shows the physics behind each choice: rows and fins, face velocity, water velocity, and coatings for salt and dust.

:::tip You need from earlier
- Coil load from an enthalpy difference, $\dot Q = \dot m\,\Delta h$ (HVAC Mastery Ch 18)
- [[Dew point|dew-point]] and humidity ratio of moist air (HVAC Mastery Ch 18)
- Laminar and turbulent flow, Reynolds number (HVAC Mastery Ch 4)
- The project FAHU's air leaving the wheel at real flows (Ch 8 of this book)
:::

## What a cooling coil does to the air

A cooling coil does two jobs at once. It cools the air (a **sensible** load) and, because its fins are colder than the air's dew point, it condenses water out of it (a **latent** load). The air leaving the coil is close to saturated. The two together are the enthalpy drop:

:::formula Coil load
$\dot Q = \dot m_a\,(h_{on} - h_{off})$

$\dot m_a$ in kg/s, $h$ in kJ/kg of dry air, $\dot Q$ in kW. Use the mass flow, not the volume: hot outdoor air is lighter.
:::

On the project's design day the air leaves the wheel at about 66.8 kJ/kg at real flows (Ch 8) and must leave the coil at about 33 kJ/kg (12 °C, near saturation). With 6.3 kg/s that is $6.3 \times 33.8 \approx 213$ kW. On a humid night (outdoor 104 kJ/kg) the wheel leaves the air at about 70.4 kJ/kg, so the coil needs about 236 kW. **The humid night, not the hot afternoon, sets this coil's size.**

A useful picture is the coil's **[[apparatus dew point]]** (ADP): the temperature of a wet coil surface the air would reach if it touched all of it. Real air leaves somewhere between its entering state and the ADP, on a straight line on the psychrometric chart. The share of the way it gets is the **contact factor**; the rest is the **[[bypass factor]]**:

:::formula Bypass factor
$\text{BF} = \dfrac{T_{off} - T_{ADP}}{T_{on} - T_{ADP}}$

Contact factor = 1 − BF. More rows and closer fins lower BF.
:::

More rows give the air more chances to touch the cold surface, so the bypass factor falls roughly geometrically with rows: if one row lets 60 % of the air "miss", eight rows let about $0.6^8 \approx 1.7$ % miss. This is a teaching model, but it shows why deep coils reach low off-coil temperatures and why each extra row adds less than the one before.

```ng-numerical
id: ch09-num-load
title: Coil load from the enthalpy drop
question: A FAHU coil handles {{m}} kg/s of air entering at {{hon}} kJ/kg and leaving at {{hoff}} kJ/kg. Find the coil load.
var: m | 4.0 | 8.0 | 0.1
var: hon | 60 | 75 | 0.5
var: hoff | 31 | 36 | 0.5
answer: m*(hon - hoff)
unit: kW
dp: 0
tol: 1
step: $\Delta h = {{hon}} - {{hoff}} = {{hon - hoff}}$ kJ/kg
step: $\dot Q = {{m}} \times {{hon - hoff}} =$ **{{m*(hon - hoff):0}} kW**
```

```ng-mnemonic
id: ch09-night-sizes
title: Which hour sizes a FAHU coil?
trick: **The night is wetter than the noon**
meaning: In the Gulf a humid night (dew point near 30 °C) carries more enthalpy than a 46 °C afternoon, so it sizes the coil.
prompt: Which design hour usually sizes a Gulf FAHU cooling coil?
```

**In one breath:** a cooling coil removes sensible and latent heat together, the load is mass flow times enthalpy drop, a humid night often sizes a Gulf FAHU coil, and more rows bring the air closer to the apparatus dew point with less gain per extra row.

## The coil, part by part

<figure class="fig" id="ch09-coil">
<svg viewBox="0 0 360 220" role="img" aria-label="Side section of a chilled-water coil in an AHU: staggered tubes, fins, coil casing, eliminator and drain pan" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="15" width="320" height="180" stroke-width="1"/>
<rect x="120" y="40" width="90" height="120" class="u" stroke-width="2"/>
<g stroke-width="0.6">
<path d="M120,50 H210 M120,60 H210 M120,70 H210 M120,80 H210 M120,90 H210 M120,100 H210 M120,110 H210 M120,120 H210 M120,130 H210 M120,140 H210 M120,150 H210"/>
</g>
<g class="u">
<circle cx="135" cy="55" r="5"/><circle cx="135" cy="85" r="5"/><circle cx="135" cy="115" r="5"/><circle cx="135" cy="145" r="5"/>
<circle cx="155" cy="70" r="5"/><circle cx="155" cy="100" r="5"/><circle cx="155" cy="130" r="5"/>
<circle cx="175" cy="55" r="5"/><circle cx="175" cy="85" r="5"/><circle cx="175" cy="115" r="5"/><circle cx="175" cy="145" r="5"/>
<circle cx="195" cy="70" r="5"/><circle cx="195" cy="100" r="5"/><circle cx="195" cy="130" r="5"/>
</g>
<polyline points="240,45 252,55 240,65 252,75 240,85 252,95 240,105 252,115 240,125 252,135 240,145 252,155"/>
<path d="M105,165 V178 H275 V165" stroke="#E0B400" stroke-width="2"/>
<path d="M270,178 V200"/>
<path d="M35,100 H105 M98,95 L105,100 L98,105"/>
<path d="M262,100 H325 M318,95 L325,100 L318,105"/>
<g fill="currentColor" stroke="none">
<text x="35" y="90">air in</text>
<text x="280" y="90">air out</text>
<text x="150" y="32">coil</text>
<text x="226" y="32">eliminator</text>
<text x="110" y="200">drain pan</text>
<text x="282" y="212">drain</text>
</g>
</svg>
<figcaption>Side section of a four-row chilled-water coil: staggered tubes (circles) threaded through thin fins (lines), held in a coil casing; a drain pan (yellow) runs under the coil and past it downstream; an eliminator stops drops reaching the fan.</figcaption>
</figure>

```ng-figure
id: ch09-coil-parts
title: Label the coil section
svg: ref: notes#ch09-coil
caption: Tap each pin; then say which part fails first on a coastal roof.
part: 155, 70 | Tubes | Copper, typically 3/8, 1/2 or 5/8 in, in staggered rows; chilled water flows inside.
part: 165, 140 | Fins | Thin aluminium (or copper) plates pressed onto the tubes; most of the heat passes through them.
part: 120, 112 | Coil casing | The frame that holds the tube sheets; stainless or galvanised steel; sits in the drain pan.
part: 246, 120 | Eliminator | Zig-zag blades that catch drops blown off a wet coil.
part: 240, 175 | Drain pan | Runs under the coil and past it downstream; Ch 10.
```

```ng-draw
id: ch09-draw-coil
title: Draw a coil section
svg: ref: notes#ch09-coil
time: 4
```

- **Tubes:** seamless copper, typically 3/8, 1/2 or 5/8 in outside diameter, in staggered rows. Wall thickness is an option: one coil maker lists 0.016 or 0.025 in for 1/2 in tubes and 0.020 to 0.035 in for 5/8 in ([Trane coil catalogue COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf), one maker, used as an example). Thicker walls cost more and resist erosion and higher pressures.
- **Fins:** thin plate fins pressed onto the tubes when the tubes are expanded. Aluminium is standard; copper fins cost more and are heavier but avoid the copper–aluminium couple. The same catalogue offers about 72 to 180 fins per foot (6 to 15 fins per inch) depending on the fin type. Fin shape (flat, wavy, louvred) trades heat transfer against pressure drop and cleanability.
- **[[Hydrophilic fin|hydrophilic-fin]] coating:** a thin factory coating that makes condensate spread into a film and drain, instead of sitting as drops that bridge the fins.
- **Headers and connections:** copper (sometimes steel) pipes that feed each circuit; vent at the top, drain at the bottom; threaded or flanged connections brought through the casing.
- **Coil casing:** the frame that holds the tube sheets; galvanised steel or stainless steel. In a wet coil section stainless is the safer choice (Ch 4).
- **Circuits:** how many tubes the water is split between; it sets the water velocity (next section).
- **Eliminator:** zig-zag blades after the coil, needed when the face velocity is high enough to strip drops off the fins.

```ng-compare
id: ch09-fins
title: Fin options on the market
cols: Strength | Watch for
row: Plain aluminium | cheapest, light, good conduction | corrodes at the coast against copper tubes
row: Hydrophilic aluminium | drains condensate as a film; less carryover | coating thin; not a corrosion barrier
row: Pre-coated aluminium | coated before stamping, low cost | cut edges and collars left bare
row: Copper fins | no copper–aluminium couple | heavy, costly, still corrodes in sulphur or ammonia
row: Coil coated after assembly | whole coil sealed, edges included | adds cost; check the thickness and the capacity penalty
```

**In one breath:** a coil is copper tubes through thin aluminium or copper fins, in a casing, with headers, a vent and a drain, a hydrophilic or protective coating, and an eliminator when the air is fast; every part is an option on the data sheet.

## Rows, fins and face velocity

Three numbers fix the air side: **rows** (depth), **fin spacing** and **[[face velocity]]** (air volume over the coil's face area).

- **More rows:** lower off-coil temperature and more capacity, but more air pressure drop and a deeper coil that is harder to clean right through.
- **Closer fins:** more surface in the same face, but more pressure drop, more dust caught, harder cleaning. One owner's design guide caps coils at 8 rows and 10 fins per inch so they can be cleaned ([NIH, Cooling coil and drain pan requirements, 2015](https://www.orf.od.nih.gov/PoliciesAndGuidelines/Documents/News%20to%20Use%20PDF%20Files/2015%20NTU/Cooling%20Coil%20and%20Drain%20Pan%20Requirements%20for%20Air%20Handling%20Units%20August%202015%20News%20to%20Use_508.pdf)). In Gulf dust, a wider fin pitch is worth its small capacity loss.
- **Face velocity:** faster air means a smaller, cheaper coil and casing, but more pressure drop (roughly as $v^{1.8}$ to $v^2$) and, on a wet coil, **[[moisture carryover]]**: drops are stripped off the fins and blown downstream into the fan, the insulation and the duct.

Where carryover starts depends on fin type, fin spacing and coating. One maker's charts put the limit for uncoated fins between about 300 and 800 ft/min (1.5 to 4 m/s), and lower (about 250 to 600 ft/min) once the coil is coated ([Trane COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf)). The rating standard for coils, [AHRI 410-2023](https://www.ahrinet.org/system/files/2023-06/AHRI%20Standard%20410-2023%20SI%20I-P.pdf), allows ratings of wet coils from about 0.5 to 4 m/s; that is a test range, not a design advice. The NIH guide asks for no more than 2.0 m/s at design. A common market selection for wet coils is about 2.5 m/s, with an eliminator above that: ask the maker for the carryover limit of **this** fin, spacing and coating.

:::formula Face velocity
$v_f = \dfrac{\dot V}{A_{face}}$

$A_{face}$ = finned length × finned height, not the casing size.
:::

```ng-numerical
id: ch09-num-face
title: Face velocity and coil face
question: A coil must handle {{V}} m³/s. Its finned face is {{L}} m long and {{H}} m high. Find the face velocity.
var: V | 3.0 | 7.0 | 0.1
var: L | 1.5 | 2.2 | 0.1
var: H | 1.0 | 1.8 | 0.1
answer: V/(L*H)
unit: m/s
dp: 2
tol: 2
step: $A = {{L}} \times {{H}} = {{L*H:2}}$ m²
step: $v_f = {{V}} / {{L*H:2}} =$ **{{V/(L*H):2}} m/s**
```

:::tip Coated coils carry water over sooner
A coating changes how drops wet the fin: a coil that was safe at 2.5 m/s uncoated may need an eliminator once coated. Ask for the limit with the coating.
:::

**In one breath:** rows, fin spacing and face velocity set the air side; more of each gives capacity at the cost of pressure drop, dust and cleanability, and a wet coil above its carryover limit (lower when coated) throws water downstream.

## The water side: velocity, circuits and pressure

Inside the tubes the water has to be fast enough to stay **[[turbulent|turbulent-flow]]**. Turbulent water scrubs the tube wall and carries heat well; [[laminar|laminar-flow]] water forms a still layer next to the wall and the coil's capacity drops sharply. The [[Reynolds number|reynolds-number]] tells you which:

:::formula Reynolds number in a tube
$\text{Re} = \dfrac{v\,D}{\nu}$

Turbulent above about 4000; laminar below about 2300. Chilled water at 8 °C: $\nu \approx 1.39 \times 10^{-6}$ m²/s.
:::

In a 15 mm bore at 1.2 m/s, Re ≈ 13 000: well turbulent. At 0.15 m/s, Re ≈ 1 600: laminar. That happens in real plants when a control valve closes to a small opening at part load. The coil then loses more capacity than the flow alone explains, the valve opens again, and the loop hunts. AHRI 410 rates water coils for tube velocities from about 0.15 to 2.4 m/s; staying well above the bottom of that range at minimum flow is a design choice.

The coil designer sets velocity by the number of **circuits**. More circuits: lower velocity and lower water pressure drop. Fewer circuits: higher velocity, more pressure drop, better heat transfer. A **half-serpentine** or **double-serpentine** circuit is just a way to get the velocity right for the flow.

```ng-numerical
id: ch09-num-re
title: Is the water still turbulent?
question: Chilled water ($\nu = 1.39 \times 10^{-6}$ m²/s) flows at {{v}} m/s in tubes of {{D}} mm bore. Find the Reynolds number.
var: v | 0.1 | 1.5 | 0.05
var: D | 9 | 16 | 1
answer: v*D/1000/1.39e-6
dp: 0
tol: 2
step: $\text{Re} = \dfrac{ {{v}} \times {{D/1000:3}} }{1.39 \times 10^{-6}}$
step: $\text{Re} =$ **{{v*D/1000/1.39e-6:0}}** (turbulent above about 4000)
```

Other water-side items to check:

- **Water flow:** $\dot m_w = \dot Q / (c_p\,\Delta T)$. On the project's humid night, 236 kW with an 8 K rise needs about 7.0 L/s.
- **Working pressure:** the coil must take the loop's highest pressure at its height: static head plus pump head. Makers rate coils for a maximum operating pressure; one catalogue lists 200 to 650 psi (about 14 to 45 bar) depending on construction ([Trane COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf)). A coil in a basement plant room of a tower sees far more than one on a hospital roof.
- **Factory test:** every coil is leak-tested before it leaves (ask which method, which pressure, and for the certificate).
- **Vent and drain:** air at the top stops water reaching the upper tubes; a drain at the bottom lets the coil be emptied. Both must be reachable outside the unit.
- **Fouling:** water-side scale lowers capacity; AHRI 410 lets a fouling allowance be included in the rating. Ask whether the printed capacity includes one.

```ng-mnemonic
id: ch09-vent-low
title: Where do the vent and drain go?
trick: **Air rises, water sinks**
meaning: Vent at the highest point of the header, drain at the lowest; both piped outside the casing.
prompt: Where must a coil's vent and drain be?
```

**In one breath:** water inside the tubes must stay turbulent, so circuits are chosen to keep velocity up even at part load; then check flow, working pressure, the factory test, vents, drains and whether a fouling allowance is in the rating.

## Coatings for salt, sand and kitchens

On a coast the weak point is where the aluminium fin touches the copper tube. Salt water on the fin makes an electrolyte, and aluminium, the less noble metal, corrodes away from the tube ([[galvanic corrosion]], Ch 4). The fins lose contact, then fall apart; capacity drops long before the coil leaks. The options:

| Option | Covers | Penalty |
|---|---|---|
| Pre-coated fin stock | fins, not cut edges or collars | small |
| Fin-only spray | fins | up to about 3 % |
| Electro-deposited [[e-coat]] (about 25 µm) | the whole coil | about 1 % or less |
| Baked phenolic or epoxy | the whole coil | up to about 5 % |
| Copper fins | no Cu–Al couple | none |

Penalties and coverage are from one coil maker's comparison table ([Alfa Laval e-coat leaflet](https://www.alfalaval.com/globalassets/documents/products/heat-transfer/finned-coil-air-heat-exchangers/product-leaflets/ahe00096en-1711_ecoat.pdf)), which also reports 6 048 hours in the ASTM B117 salt-spray test for its e-coat and about 4 000 to 6 000 hours for the other coatings it lists: a seller's figures, but useful for comparing like with like. A lab study of microchannel coils found an e-coat raised air pressure drop by up to about 15 % on a tight fin pitch while costing about 2 % in heat transfer at equal fan power, and that an uncoated coil lost about 70 % of its conductance after 480 hours of acidified salt spray ([Kaltra, 2024](https://www.kaltra.com/single-post/2024/11/08/mche-protective-coatings-thermal-hydraulic-performance)). The lesson is not which brand: it is that **after-assembly coatings protect the edges and collars that pre-coated fins leave bare**, at a small price in capacity and pressure drop that the selection should show.

What to ask for in a coastal tender:

1. Which coating, applied before or after the coil is assembled.
2. Dry film thickness and the salt-spray hours, by which test method.
3. The capacity and pressure-drop penalty included in the selection.
4. The coil casing and headers also protected or in stainless steel.
5. A repair method for damage on site.

```ng-explain
id: ch09-explain-coat
prompt: In three lines, explain why a pre-coated fin still corrodes at the coast, and what an after-assembly coating adds.
lines: 3
```

**In one breath:** on a coast the copper–aluminium joint is where coils die, so coat the whole assembled coil (or use copper fins), and ask for thickness, salt-spray hours by method, and the capacity and pressure-drop penalty in the selection.

## Heating coils, DX coils and site faults

**Heating coils** (hot water, steam or electric) in Gulf FAHUs are mainly used for **reheat** after dehumidifying, for example in operating theatres that need low humidity at a comfortable temperature. They are dry, usually one or two rows, and their risks are different: stratification and low-flow control.

**DX coils** have refrigerant boiling inside the tubes. They are circuited with a distributor so every circuit gets the same refrigerant, and they come split into stages to follow the load. In a FAHU on 100 % outdoor air, a DX coil must be checked at the humid-night load and at mild days, where the suction temperature can fall and the coil can freeze.

| Symptom | Likely cause → fix |
|---|---|
| Water in the fan section | over the carryover limit, no eliminator → cut airflow or add an eliminator |
| Warm off-coil air at part load | laminar water at a small valve opening → re-circuit, or change valve and control |
| Upper tubes warm | air trapped → vent; automatic vents at high points |
| Fins powdery and crumbling | galvanic corrosion at the coast → re-coil coated; coat in place only if early |
| Rising air pressure drop | dust packed in the fins → clean; review filters (Ch 7) |

```ng-fill
id: ch09-fill-faults
title: Coil faults: symptom to cause
cols: Symptom | Likely cause
row: Water reaches the fan | [[carryover above the coil's limit]]
row: Warm air at part load | [[laminar flow at low valve opening]]
row: Fins crumble at the coast | [[galvanic corrosion of aluminium on copper]]
```

**In one breath:** heating coils in the Gulf mostly reheat after dehumidifying, DX coils need distributors and stage checks on mild days, and most coil site faults trace to carryover, low water velocity, trapped air, coastal corrosion or dust.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each (6.3 kg/s), wheel at real flows (exhaust 80 % of supply), off-coil 12 °C, chilled water 5.5 °C in and 13.5 °C out (imagined figures).

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a chilled-water coil, copper tubes, aluminium fins, maximum 8 rows, face velocity not more than 2.5 m/s, with corrosion protection suitable for a coastal location*. The traps:

- **Which load?** The coil schedule gives the 46 °C afternoon. The humid night needs about 236 kW against 213 kW in the afternoon: select at the night and check the afternoon.
- **"Corrosion protection" is not a specification.** Offer an after-assembly coating with its thickness, test hours and method, and the penalty included in the capacity.
- **Coil size:** at 2.5 m/s the finned face is 2.2 m². The unit's cross-section allows about 1.9 × 1.6 m (3.0 m²), so offer **1.8 m/s**: lower pressure drop and no eliminator needed. The face is 1.6 m high, so it will be built as two stacked coils, and Ch 10's intermediate drain pan follows.

**2 · Submittal.** The first selection shows 8 rows at 12 fins per inch, entering air at the balanced-flow state (59.8 kJ/kg). The consultant returns it: wrong entering state (Ch 8) and fins too close for the cleaning clause. The re-selection at 70.4 kJ/kg with 10 fins per inch needs 8 rows and a slightly larger water flow; the water pressure drop and the tube velocity at the minimum valve position are added to the sheet.

**3 · Factory.** Witness the coating thickness on a sample and the leak-test certificate. Check that vents and drains come outside the casing and that the coil can slide out on rails for cleaning.

**4 · Delivery and storage.** Coils arrive with plastic caps on the connections. One cap is missing and sand has blown into a header: flush before connecting.

**5 · Installation.** The contractor connects the flow to the top and return to the bottom. For a counter-flow coil, chilled water must enter at the **air-leaving** side; connected the wrong way round the coil works as parallel flow and cannot reach 12 °C off-coil. The pipes are swapped.

**6 · Start-up.** On the first humid night the upper coil is warm: air is trapped in its header. Manual vents are opened and automatic vents added at the high points.

**7 · First summer.** The water velocity in the lower coil falls below 0.3 m/s at night set-back, off-coil humidity climbs, and the ward feels clammy. The minimum valve position and the control sequence are changed (Ch 14).

```ng-explain
id: ch09-explain-project
prompt: On paper, write the compliance line for this project's coil clause: rows, fins per inch, face velocity, the load you selected at and why, and the coating with its test basis.
lines: 5
```

**In one breath:** select the coil at the humid night and real flows, turn "corrosion protection" into a coating with thickness, test hours and penalty, keep the face velocity low enough to drop the eliminator, then check counter-flow connections, vents and velocity at minimum flow on site.
