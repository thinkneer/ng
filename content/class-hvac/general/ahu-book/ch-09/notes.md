# Ch 9 · Cooling and heating coils

The air has been cleaned (Ch 7) and pre-treated by the wheel (Ch 8). Now it reaches the part that does most of the work: the chilled-water coil. In a Gulf FAHU this coil cools 100 % outdoor air to about 12 °C and pulls water out of it, every hour of the year. It is also the part that rots first on a coast, and throws water into the fan when it is pushed too hard.

:::tip Three big ideas
1. **A wet coil makes water, and fast air throws it.** Above its carryover limit, a coil blows drops downstream; a coating lowers that limit.
2. **The water inside must stay turbulent.** At a small valve opening it goes laminar and the coil loses more than the flow explains.
3. **On a coast, coils die where aluminium meets copper.** Coat the whole assembled coil, and put the coating's penalty in the selection.
:::

:::tip You need from earlier
- What a coil does to air: load, dew point, condensate (Ch 0, *What a coil does to air*)
- Enthalpy of moist air (Ch 0, *Moist air*)
- Face velocity (Ch 1, *Sizing the box: face velocity*)
- The air leaving the wheel at real flows (Ch 8, *Unbalanced flows and speed control*)
:::

## The puzzle: rain inside the duct

First summer at the coastal hospital. On humid nights, the insulation inside FAHU-01's supply duct, just after the fan, is found soaked. There are water streaks on the fan section floor. The coil was selected at 1.8 m/s face velocity, well inside the usual 2.5 m/s rule. Its drain pan drains freely, and its trap holds.

```ng-explain
id: ch09-guess
prompt: Before reading on, write your guess on paper. How can water reach the fan when the coil's average face velocity is well below the usual limit and the drain works?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a rule of thumb holds for an average coil at an average speed; this chapter shows what moves the limit.

## What a cooling coil does to the air

A cooling coil does two jobs at once. It cools the air (**sensible** load). And because its fins are colder than the air's dew point, it condenses water out (**latent** load). The air leaves close to saturated.

:::formula Coil load
$\dot Q = \dot m_a\,(h_{on} - h_{off})$

$\dot m_a$ in kg/s, $h$ in kJ/kg of dry air, $\dot Q$ in kW. Use the mass flow, not the volume: hot outdoor air is lighter.
:::

On the project's design day the air leaves the wheel at about 66.8 kJ/kg (real flows, Ch 8) and must leave the coil at about 33 kJ/kg. With 6.3 kg/s, that is about **213 kW.** On a humid night the wheel leaves it at about 70.4 kJ/kg, and the coil needs about **236 kW.** The humid night sets this coil's size.

A useful picture is the coil's **[[apparatus dew point]]** (ADP): the wet-surface temperature the air would reach if it touched all of it. Real air gets only part of the way:

:::formula Bypass factor
$\text{BF} = \dfrac{T_{off} - T_{ADP}}{T_{on} - T_{ADP}}$

Contact factor = 1 − BF. More rows and closer fins lower BF.
:::

More rows give the air more chances to touch the cold surface. If one row lets 60 % of the air "miss", eight rows let about $0.6^8 \approx 1.7$ % miss. A teaching model, but it shows why deep coils reach low temperatures, and why each extra row adds less than the one before.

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

**In one breath:** a cooling coil removes sensible and latent heat together; the load is mass flow times enthalpy drop; a humid night often sizes a Gulf FAHU coil; more rows bring the air closer to the ADP, with less gain per extra row.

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

- **Tubes:** seamless copper, typically 3/8, 1/2 or 5/8 in, in staggered rows. Thicker walls cost more and resist erosion and pressure.
- **Fins:** thin plates pressed onto the tubes. Aluminium is standard. Copper fins avoid the copper–aluminium couple but cost more. Fin shape (flat, wavy, louvred) trades heat transfer against pressure drop and cleaning.
- **[[Hydrophilic fin|hydrophilic-fin]] coating:** makes condensate spread into a film and drain, instead of sitting as drops between the fins.
- **Headers:** feed each circuit; vent at the top, drain at the bottom, both brought outside the casing.
- **Coil casing:** holds the tube sheets; stainless is safer in a wet section (Ch 4).
- **Circuits:** how many tubes the water is split between. They set the water velocity.
- **Eliminator:** zig-zag blades after the coil that catch blown-off drops.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Tube walls of 0.016 or 0.025 in for 1/2 in tubes and 0.020–0.035 in for 5/8 in, and about 6 to 15 fins per inch, from one maker's coil catalogue used as an example ([Trane COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf)). The fin-options table is our summary of common market options.

</details>

**In one breath:** a coil is copper tubes through thin fins, in a casing, with headers, a vent and a drain, a coating, and an eliminator when the air is fast; every part is an option on the data sheet.

## Rows, fins and face velocity

Three numbers fix the air side: **rows,** **fin spacing** and **[[face velocity]].**

- **More rows:** lower off-coil temperature and more capacity. But more pressure drop, and a deeper coil that is harder to clean.
- **Closer fins:** more surface, but more pressure drop, more dust caught, harder cleaning. In Gulf dust, a wider fin pitch is worth its small capacity loss.
- **Faster air:** a smaller, cheaper coil, but more pressure drop. And on a wet coil, **[[moisture carryover]]:** drops are stripped off the fins and blown into the fan, the insulation and the duct.

:::formula Face velocity
$v_f = \dfrac{\dot V}{A_{face}}$

$A_{face}$ = finned length × finned height, not the casing size.
:::

**Where does carryover start?** It depends on fin type, spacing and coating. One maker's charts put it between about 1.5 and 4 m/s for uncoated fins, and lower once the coil is coated. A common market rule is about 2.5 m/s for a wet coil, with an eliminator above that. Some owners ask for 2.0 m/s.

Two more things move the real limit:

- **The coating.** It changes how drops wet the fin.
- **Uneven air.** The face velocity is an average. Near the fan inlet, or where a duct turns just before the coil, part of the face can run much faster than the average.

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
A coil that was safe at 2.5 m/s uncoated may need an eliminator once coated. Ask for the carryover limit with the coating, and for the velocity profile across the face.
:::

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Carryover limits: about 300–800 ft/min uncoated and about 250–600 ft/min coated, depending on fin type and spacing ([Trane COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf)). AHRI 410 rates wet coils at about 0.5 to 4 m/s, a test range, not design advice ([AHRI 410-2023](https://www.ahrinet.org/system/files/2023-06/AHRI%20Standard%20410-2023%20SI%20I-P.pdf)). One owner's design guide asks for no more than 2.0 m/s and caps coils at 8 rows and 10 fins per inch for cleaning ([NIH, cooling coil and drain pan requirements, 2015](https://www.orf.od.nih.gov/PoliciesAndGuidelines/Documents/News%20to%20Use%20PDF%20Files/2015%20NTU/Cooling%20Coil%20and%20Drain%20Pan%20Requirements%20for%20Air%20Handling%20Units%20August%202015%20News%20to%20Use_508.pdf)). The 2.5 m/s market rule is common practice, not a standard.

</details>

**In one breath:** rows, fin spacing and face velocity set the air side; a wet coil above its carryover limit throws water downstream, and that limit falls with a coating and is reached first where the air is fastest, not at the average.

## The water side: velocity, circuits and pressure

Inside the tubes the water must be fast enough to stay **[[turbulent|turbulent-flow]].** Turbulent water scrubs the tube wall and carries heat well. **[[Laminar|laminar-flow]]** water forms a still layer at the wall, and the coil's capacity drops sharply. The [[Reynolds number|reynolds-number]] tells you which:

:::formula Reynolds number in a tube
$\text{Re} = \dfrac{v\,D}{\nu}$

Turbulent above about 4000; laminar below about 2300. Chilled water at 8 °C: $\nu \approx 1.39 \times 10^{-6}$ m²/s.
:::

In a 15 mm bore at 1.2 m/s, Re ≈ 13 000: well turbulent. At 0.15 m/s, Re ≈ 1 600: laminar. That happens when a control valve closes to a small opening at part load. The coil then loses more than the flow alone explains, the valve opens again, and the loop hunts.

The designer sets the velocity by the number of **circuits.** More circuits: lower velocity and pressure drop. Fewer: higher velocity, more drop, better heat transfer.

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

Other water-side checks:

- **Water flow:** $\dot m_w = \dot Q / (c_p\,\Delta T)$. On the humid night, 236 kW with an 8 K rise needs about 7.0 L/s.
- **Working pressure:** static head plus pump head at the coil's level. A coil in a tower's basement sees far more than one on a roof.
- **Factory leak test:** ask which method, which pressure, and for the certificate.
- **Vent and drain:** air at the top stops water reaching the upper tubes; a drain lets the coil be emptied.
- **Fouling allowance:** ask whether the printed capacity includes one.

```ng-mnemonic
id: ch09-vent-low
title: Where do the vent and drain go?
trick: **Air rises, water sinks**
meaning: Vent at the highest point of the header, drain at the lowest; both piped outside the casing.
prompt: Where must a coil's vent and drain be?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our sums: $1.2 \times 0.015 / 1.39 \times 10^{-6} \approx 12\,950$; $0.15 \times 0.015 / 1.39 \times 10^{-6} \approx 1\,620$; $236 / (4.19 \times 8) \approx 7.0$ kg/s. AHRI 410 rates tube velocities from about 0.15 to 2.4 m/s and allows a fouling allowance in ratings ([AHRI 410-2023](https://www.ahrinet.org/system/files/2023-06/AHRI%20Standard%20410-2023%20SI%20I-P.pdf)). One catalogue lists coil working pressures of 200–650 psi by construction ([Trane COIL-PRC002M](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/Product%20Catalog/COIL-PRC002M-EN_12012025.pdf)).

</details>

**In one breath:** the water in the tubes must stay turbulent, so circuits are chosen to keep velocity up at part load; then check flow, working pressure, the leak test, vents, drains and the fouling allowance.

## Coatings for salt, sand and kitchens

On a coast the weak point is where the aluminium fin touches the copper tube. Salt water on the fin makes an electrolyte. Aluminium, the less noble metal, corrodes away from the tube ([[galvanic corrosion]], Ch 4). The fins lose contact, then crumble. Capacity drops long before the coil leaks.

The options:

| Option | Covers | Penalty |
|---|---|---|
| Pre-coated fin stock | fins only | small |
| Fin-only spray | fins | up to ~3 % |
| [[e-coat]] (~25 µm) | whole coil | ~1 % or less |
| Baked phenolic or epoxy | whole coil | up to ~5 % |
| Copper fins | no Cu–Al couple | none |

The lesson is not which brand. **After-assembly coatings protect the edges and tube collars that pre-coated fins leave bare,** at a small price in capacity and pressure drop. The selection should show that price.

What to ask for in a coastal tender:

1. Which coating, applied before or after assembly.
2. Dry film thickness, and salt-spray hours by which test method.
3. The capacity and pressure-drop penalty, included in the selection.
4. The casing and headers protected too, or stainless.
5. A repair method for damage on site.

```ng-explain
id: ch09-explain-coat
prompt: In three lines, explain why a pre-coated fin still corrodes at the coast, and what an after-assembly coating adds.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Coverage and penalties are from one coil maker's comparison table, which also reports 6 048 h of ASTM B117 salt spray for its e-coat and about 4 000–6 000 h for the others: a seller's figures ([Alfa Laval e-coat leaflet](https://www.alfalaval.com/globalassets/documents/products/heat-transfer/finned-coil-air-heat-exchangers/product-leaflets/ahe00096en-1711_ecoat.pdf)). A lab study of microchannel coils found e-coat raised air pressure drop by up to about 15 % on a tight fin pitch, cost about 2 % of heat transfer at equal fan power, and that an uncoated coil lost about 70 % of its conductance after 480 h of acidified salt spray ([Kaltra, 2024](https://www.kaltra.com/single-post/2024/11/08/mche-protective-coatings-thermal-hydraulic-performance)).

</details>

**In one breath:** on a coast the copper–aluminium joint is where coils die, so coat the whole assembled coil (or use copper fins), and ask for thickness, salt-spray hours by method, and the penalty in the selection.

## Heating coils, DX coils and site faults

**Heating coils** in Gulf FAHUs are mainly for **reheat** after dehumidifying, for example in operating theatres that need low humidity at a comfortable temperature. They are dry, one or two rows.

**DX coils** have refrigerant boiling in the tubes, fed by a distributor so every circuit gets its share. On 100 % outdoor air, check them at the humid-night load and on mild days, when the suction temperature can fall and the coil can freeze.

| Symptom | Likely cause → fix |
|---|---|
| Water in the fan section | above the carryover limit → less air, or an eliminator |
| Warm off-coil air at part load | laminar water at a small valve opening → re-circuit, or change the valve and control |
| Upper tubes warm | trapped air → vent at high points |
| Fins powdery and crumbling | galvanic corrosion → re-coil, coated |
| Rising air pressure drop | dust in the fins → clean; review filters (Ch 7) |

```ng-fill
id: ch09-fill-faults
title: Coil faults: symptom to cause
cols: Symptom | Likely cause
row: Water reaches the fan | [[carryover above the coil's limit]]
row: Warm air at part load | [[laminar flow at low valve opening]]
row: Fins crumble at the coast | [[galvanic corrosion of aluminium on copper]]
```

**In one breath:** heating coils in the Gulf mostly reheat, DX coils need distributors and mild-day checks, and most coil faults trace to carryover, low water velocity, trapped air, coastal corrosion or dust.

## Site walk

Stand beside an AHU's coil section. Photos stay on your phone.

1. **Find the coil connections.** Which pipe is the flow? Does chilled water enter on the air-leaving side?
2. **Find the vent and drain** on the headers. Can you reach them from outside the unit?
3. **Look at the fins** through the door (with permission). Clean, dusty, bent? Any white powder?
4. **Look downstream** of the coil, on the floor and the fan inlet. Any water streaks? Is there an eliminator?
5. **Read the coil label** or data sheet: rows, fins per inch, coating.

```ng-explain
id: ch09-explain-walk
prompt: After your walk, write on paper whether the coil is piped counter-flow, the state of its fins, and any sign of carryover.
lines: 3
```

**In one breath:** at a real coil, check the piping direction, vents and drains, the fins, the floor downstream and the label.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each (6.3 kg/s), wheel at real flows, off-coil 12 °C, chilled water 5.5 °C in and 13.5 °C out (imagined figures).

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a chilled-water coil, copper tubes, aluminium fins, maximum 8 rows, face velocity not more than 2.5 m/s, with corrosion protection suitable for a coastal location*. Three traps:

- **Which load?** The schedule gives the 46 °C afternoon. The humid night needs about 236 kW against 213 kW: select at the night, check the afternoon.
- **"Corrosion protection" is not a specification.** Offer an after-assembly coating with its thickness, test hours and method, and the penalty in the capacity.
- **Coil size:** the cross-section allows about 1.9 × 1.6 m (3.0 m²), so the coil runs at **1.8 m/s.** That is lower pressure drop, and the offer drops the eliminator. The face is 1.6 m high, so it is built as two stacked coils (Ch 10's intermediate pan).

**2 · Submittal.** The first selection used the balanced-flow entering state. It is returned (Ch 8) and re-selected at 70.4 kJ/kg, with 10 fins per inch for cleaning. The e-coat is added at this stage, after the carryover check was done on the uncoated selection.

**3 · Factory.** Witness the coating thickness and the leak-test certificate. Check that vents and drains come outside the casing, and that the coil slides out for cleaning.

**4 · Delivery and storage.** One connection cap is missing, and sand has blown into a header. Flush before connecting.

**5 · Installation.** The flow is connected to the wrong side. For counter-flow, chilled water must enter on the **air-leaving** side; otherwise the coil cannot reach 12 °C. The pipes are swapped.

**6 · Start-up.** The upper coil is warm on the first humid night: air in its header. Automatic vents are added at the high points. A BMS test also shows the lower coil's tube velocity would go laminar at the minimum valve position; the minimum is raised (Ch 14).

**7 · First summer: the puzzle, solved.** FAHU-01 is draw-through: its fan sits just after the coil, with its inlet opposite the **upper** coil. So the upper part of the face runs faster than the average 1.8 m/s. A smoke test and a vane anemometer show about 2.3 m/s across the top third.

On its own, 2.3 m/s might be fine on an uncoated coil. But the coating went on after the carryover check. With it, this fin's carryover limit fell to about 2.0 m/s. So on humid nights, when the coil is wettest, the top third throws drops into the fan, which flings them into the duct.

The fix: a perforated plate to even the flow across the face, and an eliminator after the upper coil. And a rule: **re-check carryover whenever the coating or the fin changes.**

```ng-explain
id: ch09-explain-project
prompt: On paper, write the compliance line for this project's coil clause: rows, fins per inch, face velocity, the load you selected at and why, and the coating with its test basis.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The 2.3 m/s profile and the 2.0 m/s coated limit are imagined for this project; the coated limit lies inside the range one maker publishes for coated fins (about 1.3–3 m/s, Trane, above). That a fan inlet close to a coil makes the face velocity uneven is common practice knowledge; makers give minimum distances or ask for a diffuser plate. Our sum: $5.5 / 3.0 \approx 1.8$ m/s.

</details>

**In one breath:** select the coil at the humid night and real flows, turn "corrosion protection" into a coating with thickness, hours and penalty, check counter-flow, vents and minimum velocity on site, and re-check carryover whenever the coating changes and wherever the air runs fastest.
