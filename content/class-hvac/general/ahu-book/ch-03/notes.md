# Ch 3 · Panel insulation: PUF vs mineral wool

Every AHU and [[fresh-air handling unit|fresh-air-handling-unit]] is a box of sandwich panels: a steel skin outside, a steel skin inside, and insulation between them. The insulation decides how much heat leaks in, how much the unit weighs, how it behaves in a fire and how quiet it is. In the Gulf it also decides an argument you will have on almost every project: the supplier offers **polyurethane foam (PUF)** as standard, and the specification, the consultant or Civil Defence asks for **mineral wool**. This chapter gives you the numbers to settle that argument, and shows why the panel that sweats in a humid plant room is usually let down by its frame, not by its foam.

:::tip You need from earlier
- Thermal resistances in series and the U-value $U = 1/\sum R$ (HVAC Mastery Ch 4)
- Dew point, and why a surface below it gets wet (HVAC Mastery Ch 18)
- Enthalpy of moist air, $h \approx 1.006\,T + w(2501 + 1.86\,T)$ kJ/kg (HVAC Mastery Ch 18)
- The EN 1886 casing classes D, L, T and TB (Ch 2 of this book)
:::

## The double-skin panel, layer by layer

A modern AHU casing is a frame of extruded aluminium profiles with **[[double-skin panels|double-skin-panel]]** fixed into it. From the outside in, a panel has:

- an **outer skin**: steel sheet, usually pre-painted galvanised steel, about 0.5 to 1.5 mm thick (Ch 4);
- the **insulation core**: injected [[polyurethane foam]] (PUF), its fire-better cousin [[polyisocyanurate]] (PIR), or a slab of [[mineral wool]], 25, 50 or 60 mm thick;
- an **inner skin**: galvanised or stainless steel facing the air stream, so no insulation is ever exposed to the air (Ch 4);
- **gaskets** where the panel meets the frame, which decide air leakage;
- in better casings, a **[[thermal break]]** in the frame: a nylon or polyamide strip that splits the aluminium profile into an outer and an inner half, so heat cannot run straight through the metal.

<figure class="fig" id="ch03-panel">
<svg viewBox="0 0 340 210" role="img" aria-label="Cross-section of a double-skin AHU panel fixed into an aluminium frame profile with a thermal break" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="24" y="36" width="56" height="52"/>
<rect x="24" y="96" width="56" height="52"/>
<rect x="24" y="88" width="56" height="8" fill="#E0B400" stroke="none"/>
<path d="M80,48 H320" class="u" stroke-width="3"/>
<path d="M80,136 H320" class="u" stroke-width="3"/>
<path d="M262,56 L280,128 M286,56 L304,128 M300,56 L316,120" stroke-dasharray="3 4"/>
<rect x="76" y="44" width="8" height="8" fill="currentColor" stroke="none"/>
<rect x="76" y="132" width="8" height="8" fill="currentColor" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="130" y="18">Outside: plant room or roof</text>
<text x="200" y="42">Outer skin</text>
<text x="128" y="122">Insulation 25–60 mm</text>
<text x="200" y="154">Inner skin</text>
<text x="90" y="96">Thermal break</text>
<text x="6" y="166">Frame profile</text>
<text x="110" y="194">Air stream inside the unit</text>
</g>
</svg>
<figcaption>A double-skin panel in its frame. The steel skins carry the load, the core insulates, the gaskets seal, and the thermal break (yellow) stops heat running through the aluminium.</figcaption>
</figure>

```ng-figure
id: ch03-panel-parts
title: Label the double-skin panel
svg: ref: notes#ch03-panel
caption: Tap each pin, then cover the labels and name the layers yourself.
part: 290, 48 | Outer skin | Pre-painted galvanised steel as standard; carries weather and knocks.
part: 280, 92 | Insulation core | PUF, PIR or mineral wool; sets the U-value, fire behaviour and sound.
part: 305, 136 | Inner skin | Faces the air stream; galvanised as standard, stainless in wet or hygienic sections.
part: 52, 92 | Thermal break | Nylon strip splitting the profile; it decides the coldest outer spot.
part: 40, 132 | Frame profile | Extruded aluminium; without a break it is a straight heat path.
part: 80, 40 | Gasket | Seals panel to frame; it sets the casing's air leakage class.
```

```ng-draw
id: ch03-draw-panel
title: Draw the panel section
svg: ref: notes#ch03-panel
time: 4
```

Why two skins and a bonded core? A sandwich panel works like an I-beam: the skins carry the bending stress and the core holds them apart. Its bending stiffness grows with the **square of the distance between the skins** and only linearly with skin thickness. A 50 mm panel is about four times as stiff as a 25 mm panel with the same skins, while going from 0.5 to 0.8 mm skins makes it only 1.6 times as stiff. That is why the casing-strength class (D1, D2) in Ch 2 depends so much on panel depth, and why a core that is **well bonded** to the skins (injected foam) gives a stiffer panel than a core that is only partly glued (many mineral-wool panels), which is one reason mineral-wool panels often come with thicker skins.

```ng-explain
id: ch03-why-sandwich
prompt: In three lines, explain why a 50 mm panel is much stiffer than a 25 mm panel with the same skins, and why the core must be bonded to the skins.
lines: 3
```

**In one breath:** an AHU panel is a sandwich: two steel skins carry the load, a bonded insulation core holds them apart and insulates, gaskets seal it to an aluminium frame, and a thermal break in the frame stops heat taking the short way through the metal.

## Heat through a panel: the U-value

Heat crosses a panel through three resistances in series: the air film inside, the insulation, and the air film outside. The steel skins are so thin and conductive that their resistance is negligible.

:::formula U-value of a panel (clear of the frame)
$U = \dfrac{1}{R_{si} + \dfrac{t}{\lambda} + R_{so}}$

$t$ insulation thickness (m), $\lambda$ its [[thermal conductivity]] (W/m·K), $R_{si}$ ≈ 0.04 m²K/W inside (moving air), $R_{so}$ ≈ 0.13 m²K/W outside (still air). Slip: using the panel thickness for $t$ in mm, or forgetting that λ rises with temperature.
:::

What are the conductivities? The market scan for this chapter found PUF quoted at about **0.017 to 0.020 W/m·K** at 40 kg/m³ (Daikin quotes 0.017 for its modular AHU panels, [Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf); Carrier quotes 0.019 for its 39HQM, [Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf); Daikin's hygienic PIR panels 0.02, [Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)). Mineral wool is typically **about 0.034 to 0.040 W/m·K** at room temperature, roughly double. This book uses 0.022 for aged PUF (foam loses a little of its insulating gas over the years) and 0.036 for mineral wool, both *typical* values.

For a 50 mm panel:

$$U_\text{PUF} = \frac{1}{0.04 + 2.27 + 0.13}$$

$$U_\text{PUF} = 0.41\ \text{W/m}^2\text{K}$$

$$U_\text{MW} = \frac{1}{0.04 + 1.39 + 0.13}$$

$$U_\text{MW} = 0.64\ \text{W/m}^2\text{K}$$

So mineral wool lets through about 55 % more heat through the middle of a panel. A maker selling 50 mm PUF panels quotes 0.35 W/m²K for its thermal-break panel ([HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf)), the same order as our estimate.

But the whole casing does worse than its panels. EN 1886 measures the **casing** U-value, frames, corners and doors included, and grades it T1 (best, U ≤ 0.5) to T5. A good 50 mm casing typically reaches **T2 (U ≤ 1.0 W/m²K)**, which is more than double the clear-panel value: the frames and joints matter as much as the foam. Rosenberg's mineral-wool casing is tested at T2 with U = 1.0 ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)); Carrier's 60 mm PUF casing reaches T2 with 0.6 or 0.8 mm skins and T3 with other skins ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)).

```ng-numerical
id: ch03-u-value
title: U-value of a panel
question: A panel has {{t}} mm of insulation with λ = {{k}} W/m·K. Take $R_{si}$ = 0.04 and $R_{so}$ = 0.13 m²K/W. Find its U-value away from the frame.
var: t | 25 | 60 | 5
var: k | 0.018 | 0.040 | 0.002
let: R = 0.04 + t/1000/k + 0.13
answer: 1/R
unit: W/m²K
dp: 3
tol: 2
step: $R = 0.04 + \dfrac{ {{t}}/1000 }{ {{k}} } + 0.13 = {{R:3}}$ m²K/W
step: $U = 1/R =$ **{{1/R:3}} W/m²K**
```

How much does the insulation choice matter for the cooling load? Take a FAHU with 40 m² of casing, 13 °C air inside, 46 °C outside on a roof. With a T2 casing (U ≈ 0.9) the gain is $0.9 \times 40 \times 33 \approx 1.2$ kW; with a T3 casing (U ≈ 1.3) about 1.7 kW. Against a FAHU coil of a few hundred kilowatts, half a kilowatt is small. **Insulation is not mainly about energy here: it is about sweating, fire and sound.** The next two sections deal with each.

**In one breath:** clear of the frame, 50 mm PUF gives U ≈ 0.4 and 50 mm mineral wool U ≈ 0.64 W/m²K, but the whole casing (EN 1886 T class) is often twice as bad because of frames and joints; the heat gain is small next to the coil load, so the real reasons to choose are sweating, fire and noise.

## Where a casing sweats: thermal bridges

Inside a cooling section the air is about 12 to 14 °C. Outside, in an unconditioned plant room or on a Gulf roof in summer, the [[dew point]] can be 27 to 30 °C. Any outer surface colder than the dew point gets wet: drips on the roof, rust on the skin, and stained ceilings below a plant room.

Check the middle of a 50 mm PUF panel first. The outer surface sits a little below the room temperature:

:::formula Outer surface temperature, clear of the frame
$T_{so} = T_a - U\,R_{so}\,(T_a - T_i)$

$T_a$ outside air, $T_i$ inside air (°C), $U$ in W/m²K, $R_{so}$ ≈ 0.13 m²K/W. Slip: using the casing (T-class) U here: this is the clear-panel value.
:::

For 35 °C outside and 13 °C inside: PUF gives $35 - 0.41 \times 0.13 \times 22 = 33.8$ °C, mineral wool 33.2 °C. Both are far above any dew point. **The middle of a panel never sweats.** The trouble is at the frame, the corners, the door edges and the screws: the **[[thermal bridges|thermal-bridge]]**, where metal runs from the cold inside to the warm outside.

EN 1886 measures this with the **[[thermal bridging factor]]** $k_b$: the smallest temperature difference between inside air and the outer surface, as a fraction of the air-to-air difference. A casing with $k_b = 1$ would have no bridges at all; the lower $k_b$, the colder the worst spot outside. The classes run TB1 ($k_b$ 0.75 to 1.0) to TB5 (no requirement), with TB2 at 0.60 to 0.75 and TB3 at 0.45 to 0.60.

:::formula Coldest outer spot from the thermal bridging factor
$T_{s,\min} = T_a - (1 - k_b)(T_a - T_i)$

No sweating if $T_{s,\min} > T_{dp}$, so $k_b > 1 - \dfrac{T_a - T_{dp}}{T_a - T_i}$. Slip: checking only the clear panel and forgetting the frame.
:::

Work it for a humid plant room at 35 °C with a 27 °C dew point and 13 °C air inside: $k_b$ must exceed $1 - 8/22 = 0.64$. TB2 (0.60 to 0.75) is borderline; **TB1 is safe**; a TB3 casing will drip. On a roof at 46 °C with a 30 °C dew point, the limit is $1 - 16/33 = 0.52$: the hotter dry air actually helps, and TB2 is safe. The worst case is not the hottest place but **the most humid, mildly warm one**: a basement plant room fed by humid outdoor air, or a coastal roof at night.

Notice what decides $k_b$: the frame profile and its thermal break, not the insulation core. Makers say so themselves: Daikin's 50 mm thermal-break panel reaches TB1, its standard 50 mm TB2 and its 25 mm panel TB3, all with the same 40 kg/m³ PUF ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf)); Rosenberg's frameless mineral-wool casing is TB3 with $k_b$ = 0.5 ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)).

:::tip Insulation does not cure sweating
A sweating casing is a thermal-bridging problem. Thicker or better foam barely moves $T_{s,\min}$; a thermal-break frame (TB1 or TB2) does. Specify the TB class, not just the panel thickness.
:::

```ng-steps
id: ch03-sweat-check
title: Will this casing sweat? A five-step check
step: **Find the worst outside air:** the most humid condition at the unit's location (plant room, roof by day and by night), as dry-bulb and dew point.
step: **Find the coldest air inside:** the off-coil temperature in the cooling and downstream sections, usually 12–14 °C.
step: **Work out the required $k_b$:** $k_b > 1 - (T_a - T_{dp})/(T_a - T_i)$, and add a margin of about 0.05.
step: **Compare with the casing's TB class** from its EN 1886 or Eurovent certificate: TB1 0.75–1.0, TB2 0.60–0.75, TB3 0.45–0.60.
step: **If it falls short:** ask for a thermal-break frame, a better class, or dry the space around the unit; do not ask for thicker foam.
```

```ng-numerical
id: ch03-kb-required
title: The thermal bridging factor a casing needs
question: A cooling section runs with {{Ti}} °C air inside. The plant room is at {{Ta}} °C with a dew point of {{Td}} °C. What is the smallest $k_b$ that keeps the outer surface dry?
var: Ti | 11 | 15 | 1
var: Ta | 32 | 40 | 1
var: Td | 24 | 30 | 1
answer: 1 - (Ta - Td)/(Ta - Ti)
dp: 2
tol: 3
step: $k_b > 1 - \dfrac{ {{Ta}} - {{Td}} }{ {{Ta}} - {{Ti}} }$
step: $k_b >$ **{{1 - (Ta - Td)/(Ta - Ti):2}}**: compare with TB1 (0.75–1.0), TB2 (0.60–0.75), TB3 (0.45–0.60).
```

**In one breath:** the middle of a panel stays near room temperature and never sweats; the frame, corners and doors do, and EN 1886's thermal bridging factor $k_b$ tells you how cold the worst spot gets. Need $k_b > 1 - (T_a - T_{dp})/(T_a - T_i)$: in a humid 35 °C plant room with 13 °C air inside, that is TB1.

## PUF, PIR and mineral wool side by side

Now the materials themselves. **[[Polyurethane foam|polyurethane-foam]]** is injected as a liquid between the two skins, where it expands, fills every corner and bonds to the steel: the panel comes out as one stiff piece. It is a closed-cell foam, so it does not soak up water. **[[Polyisocyanurate|polyisocyanurate]]** (PIR) is a related foam with better fire behaviour, used in some premium and hygienic casings. **[[Mineral wool|mineral-wool]]** (rock wool or glass wool) is a slab of fibres, cut to size and glued or held between the skins. It does not burn and it absorbs sound well, but it is open to moisture: if a skin or seam is breached, it can take up water and lose much of its insulating value.

```ng-compare
id: ch03-puf-vs-mw
title: PUF vs mineral wool in AHU panels
cols: PUF | Mineral wool
row: Density | 40–48 kg/m³ | 33–100 kg/m³
row: λ | 0.017–0.022 W/m·K | 0.034–0.040 W/m·K
row: U, 50 mm | ≈ 0.4 W/m²K | ≈ 0.64 W/m²K
row: Fire | combustible; FR grades (e.g. DIN 4102 B2) | A1, non-combustible
row: Water | closed cell; sheds it | open fibre; soaks it if breached
row: Sound | light; little absorption | heavy, fibrous; quieter
row: Build | injected, bonded, stiff | slab glued in; thicker skins
row: Core, 50 mm | ≈ 2 kg/m² | ≈ 4.5 kg/m² at 90 kg/m³
row: Market | standard | option or specified
```

What does the market actually offer as standard? The scan for this chapter (December 2026) found the same pattern in maker after maker:

- **PUF at about 40 kg/m³ is the standard core**, in 25 mm and 50 mm panels: Acson's modular AHU ([Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf)), Daikin's modular AHU ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf)), a Gulf-based maker selling to the Middle East and India (40 to 48 kg/m³, [HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf)), and a UAE maker offering 25 or 50 mm PU at 40 kg/m³ ([Shinko AHU catalogue](https://shinkoind.com/wp-content/uploads/2024/03/SHINKO-Air-Handling-Unit-1.pdf)). Carrier's 39HQM uses 60 mm injected PU at 40 kg/m³, rated B2 to DIN 4102 ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)).
- **Mineral wool is the option**: HNG offers rock wool at 90 kg/m³ in 25, 30 and 50 mm panels, class A1 to BS EN 13501-1, and its Eurovent certificate covers both cores; Shinko offers "high density mineral wool". Some European makers use it as standard: Rosenberg's casing has 40 mm non-combustible rock wool at 33 kg/m³, class A1 ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)).
- **PIR** turns up in premium hygienic casings: Daikin's hygienic AHU uses 62 mm PIR at 40 to 42 kg/m³ ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)).

These are single catalogues, not a census: always read the actual offer, its certificate and the core it was tested with.

```ng-mnemonic
id: ch03-puf-traits
title: What PUF brings
trick: **PUF is LIGHT and TIGHT, but it BURNS**
meaning: **Light:** about 2 kg/m² of core for 50 mm.
meaning: **Tight:** closed cells, low λ, bonded to the skins.
meaning: **Burns:** combustible; needs fire-retardant grades and the authority's acceptance.
prompt: Name PUF's two strengths and its weakness in AHU panels.
```

```ng-mnemonic
id: ch03-mw-traits
title: What mineral wool brings
trick: **Rock wool: Rock doesn't burn, Rock is heavy, Rock drinks**
meaning: **Doesn't burn:** non-combustible, class A1.
meaning: **Heavy:** about twice PUF's core weight; better at stopping sound.
meaning: **Drinks:** open fibres soak up water if the skin or seams leak.
prompt: Give mineral wool's fire, weight and moisture behaviour in one line each.
```

```ng-fill
id: ch03-fill-cores
title: Fill in the cores
cols: Property | PUF | Wool
row: λ (W/m·K) | [[≈ 0.02]] | [[≈ 0.036]]
row: Fire | [[burns; FR grades]] | [[A1]]
row: Water | [[sheds it]] | [[soaks it]]
row: Market | [[standard]] | [[option]]
```

**In one breath:** PUF is light, stiff, closed-cell and about twice as insulating, and it is the standard core in most offers; mineral wool is non-combustible (A1), heavier and quieter, but holds water if breached, and is usually an option or a specification demand; PIR sits between them in premium hygienic units.

## Fire: who decides, and what to ask for

In the UAE, the fire behaviour of building materials comes under the **UAE Fire and Life Safety Code**, and materials are tested and certified through bodies such as Dubai Municipality's Central Laboratory, which publishes test procedures for thermal insulation under the code ([Dubai Municipality test procedure, thermal insulation](https://www.dm.gov.ae/wp-content/uploads/2020/05/DM-DCLD-RD-DP21-2210-IC-Thermal-insulation-as-per-UAE-F-S-Safety-Certificate-R4.pdf)). How the code applies to an AHU casing (a factory-made product, not wall insulation) is decided project by project by the consultant and the authority: check the current edition and ask early. The chapter does not state a code clause it has not read.

What you can do is know which tests and classes appear in AHU offers, so you can see what each claims:

- **EN 13501-1** (European reaction to fire): A1 is non-combustible; mineral wool is typically A1.
- **DIN 4102** (German, older): A1/A2 non-combustible, B1 hardly flammable, B2 normally flammable. A PUF core rated B2 is combustible.
- **BS 476 Parts 6 and 7** (British): fire propagation and surface spread of flame; "Class 0" combines the two. Many Gulf specifications still call for these.
- **ASTM E84 / NFPA 90A** (American): flame spread and smoke developed indices for materials in air-handling systems.

:::tip A test of the facing is not a test of the core
A panel can show a good surface-spread class because its steel skin was tested, while the foam inside is combustible. Ask which component the certificate covers: the core, the panel or the whole casing.
:::

```ng-steps
id: ch03-choose-core
title: Choosing the core on a project
step: **Read the specification and the authority's requirement first.** If they demand non-combustible insulation, the answer is mineral wool (or a certified non-combustible system), whatever the standard offer.
step: **Check the location:** kitchens, car parks, escape routes and smoke-control duty push towards mineral wool; ordinary plant rooms usually accept FR PUF with the right certificates.
step: **Check sound:** a unit beside offices or bedrooms gains from mineral wool's mass and absorption.
step: **Check humidity and the TB class:** mineral wool panels need sound skins and seals, because wet wool stops insulating.
step: **Ask for the certificate that covers the core actually offered,** with its test standard and date, and the casing's EN 1886 classes with that core.
```

```ng-explain
id: ch03-explain-fire
prompt: In three lines, tell a supplier why a BS 476 Class 0 certificate for the panel's outer skin does not prove that its PUF core is acceptable.
lines: 3
```

**In one breath:** in the UAE the fire code and the authority decide what core is acceptable, project by project; know the classes (EN 13501-1 A1, DIN 4102 B2, BS 476 Class 0, ASTM E84) and always ask which component a certificate covers.

## Air leakage: the heat gain you forget

A perfectly insulated casing that leaks still lets in hot, humid air. Under negative pressure (the sections before the fan), outside air is sucked in through panel joints and doors; under positive pressure, cooled air escapes. EN 1886 grades **casing leakage**: L1 is the tightest, L3 the loosest. Carrier gives the limits it tests to: L1 at 0.15, L2 at 0.44 and L3 at 1.32 L/s per m² of casing at −400 Pa ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)).

:::formula Load from casing leakage
$\dot Q = \rho\,\dot V\,(h_o - h_i)$, with $\dot V = q\,A$

$q$ leakage rate (L/s per m², so divide by 1000 for m³/s), $A$ casing area (m²), $h$ enthalpies of outside and inside air (kJ/kg), ρ ≈ 1.1 kg/m³. Slip: using the sensible ΔT only and missing the moisture.
:::

Take the 40 m² FAHU again, with humid outside air at 46 °C and a 28 °C dew point ($h_o$ ≈ 108.5 kJ/kg) and saturated 13 °C air inside ($h_i$ ≈ 36.6 kJ/kg). At the test pressure an L3 casing lets in 53 L/s and about **4.2 kW**; an L1 casing 6 L/s and under **0.5 kW**. That is more than the whole conduction gain through the panels, and most of it is moisture. Real pressures are often lower than the test pressure, so treat these as upper estimates.

```ng-numerical
id: ch03-leak-load
title: Cooling load from a leaky casing
question: A casing of {{A}} m² leaks {{q}} L/s per m². Outside air has $h$ = {{ho}} kJ/kg; the air inside has $h$ = 36.6 kJ/kg. Take ρ = 1.1 kg/m³. Find the load the leakage adds.
var: A | 20 | 80 | 5
var: q | 0.15 | 1.35 | 0.05
var: ho | 85 | 110 | 1
let: V = q*A/1000
answer: 1.1*V*(ho - 36.6)
unit: kW
dp: 2
tol: 2
step: $\dot V = {{q}} \times {{A}} / 1000 = {{V:4}}$ m³/s
step: $\dot Q = 1.1 \times {{V:4}} \times ({{ho}} - 36.6) =$ **{{1.1*V*(ho - 36.6):2}} kW**
```

**In one breath:** EN 1886 L classes cap casing leakage (L1 0.15, L3 1.32 L/s·m² at −400 Pa); on a humid day an L3 FAHU casing can let in several kilowatts, mostly moisture, more than all the conduction through its panels, so ask for L1 or L2 with the core and frame actually offered.

## On site: checking the panels

The submittal and the delivery are where you catch the problems.

**On the submittal, ask for:** the core (PUF, PIR or mineral wool), its density and thickness; λ with the temperature it was measured at; the fire certificate and which component it covers; and the EN 1886 classes (D, L, T, TB) **for the casing with that core and that frame**, ideally on a Eurovent or third-party certificate. A class tested with a 50 mm thermal-break PUF casing says nothing about a 25 mm mineral-wool one.

**On delivery and installation, look for:** dents and open seams (mineral wool behind a breached skin will get wet), missing or torn gaskets, screws driven through to the inner skin without seals, and site-cut openings with exposed insulation. Seal every penetration on the inside.

**Common faults:** drips under the frame of a cooling section in a humid plant room (TB class too low); wet, sagging mineral wool behind a dented skin; a FAHU that runs warm and humid off-coil because of air drawn in through leaky doors on the suction side.

```ng-explain
id: ch03-explain-site
prompt: A FAHU in a basement plant room drips from its frame joints every humid morning, though its 50 mm PUF panels are dry to the touch. In four lines, give the likely cause, the test you would do, and the fix.
lines: 4
```

**In one breath:** on the submittal, get the core, density, thickness, fire certificate and EN 1886 classes for the casing actually offered; on site, look for breached skins, missing gaskets and unsealed cuts; drips at the frame mean a thermal-bridging problem, not a foam problem.

## Project file: the coastal hospital FAHUs

Every chapter ends with one imagined project, followed from tender to the first summer. **The project (not a real job):** a 300-bed hospital on a Gulf coast, about 800 m from the sea. Four rooftop [[fresh-air handling units|fresh-air-handling-unit]], FAHU-01 to FAHU-04, each 5.5 m³/s of 100 % outdoor air, with an enthalpy wheel and a chilled-water coil leaving air at about 12 °C. Each casing is about 12 m long, 2.2 m wide and 2.2 m high. Summer design about 46 °C by day; on humid nights about 34 °C with a dew point near 30 °C.

```ng-steps
id: ch03-project-stages
title: The seven stages the project file follows
step: **Tender:** read the specification and schedules, raise queries, price, and write the compliance statement.
step: **Submittal:** data sheets, drawings, certificates and samples go to the consultant for approval.
step: **Factory:** production drawings, manufacture and the witness test.
step: **Delivery and storage:** inspect on arrival; protect until it is lifted.
step: **Installation:** lifting, joining sections, connections and penetrations.
step: **Start-up and commissioning:** first run, tests and air balancing.
step: **First summer:** the defects that show up in the first humid season.
```

**1 · Tender: reading the specification.** The casing clause (our own wording of a typical one) asks for *50 mm double-skin panels, insulation non-combustible or fire-rated, density not less than 40 kg/m³, casing to EN 1886 T2, TB2, L1*. Three traps: "non-combustible **or** fire-rated" lets PUF in only if "fire-rated" is accepted for it; 40 kg/m³ is a PUF number; TB2 is a range, not a value. Raise a tender query before pricing: *which core does the consultant accept for a hospital, and is a certified $k_b$ required?* Without an answer, price PUF as base and mineral wool as an alternative, and say so: *Clause 3.2: complies with PUF 40 kg/m³, fire class as per attached certificate; mineral-wool core offered as alternative price*. A bare "Complies" here is the line that costs money later.

**The rooftop numbers the tender must carry.** On a humid night the casing sits in air at 34 °C, dew point 30 °C, with 12 °C air inside the coil section. The frame stays dry only if

$$k_b > 1 - \dfrac{34 - 30}{34 - 12} = 0.82$$

TB2 (0.60–0.75) cannot promise that, and even the bottom of TB1 (0.75) leaves the frame at $34 - 0.25 \times 22 = 28.5$ °C, below the dew point. So the offer needs a certified $k_b$ of about 0.82 for the coil section, or a stated fix (external frame insulation, or drained light condensation), agreed now. The weight goes in the tender too: switching 50 mm PUF (40 kg/m³) to mineral wool (about 90 kg/m³) on about 115 m² of casing adds about $115 \times 0.05 \times 50 \approx 290$ kg a unit, over a tonne on the roof for four units: tell the structural engineer.

**2 · Submittal.** The consultant returns the first submittal *Revise and resubmit*: the TB and L classes came from a certificate for a 60 mm casing with a different frame profile, and the fire certificate covers the foam, not the panel. Resubmit with certificates for the casing and panel actually offered, plus density and $\lambda$ with its test temperature.

**3 · Factory.** At the witness test, have one panel cut: look for voids at the edges and weigh a known volume of core for density. Watch the leakage test at −400 Pa against L1 (0.15 L/s·m²).

**4 · Delivery and storage.** Panels arrive with dents from the lifting slings on two sections. Over PUF a dent is cosmetic unless the foam has separated (tap it: hollow means delamination); over mineral wool it is a future wet spot. Keep stored sections covered and off the slab.

**5 · Installation.** The installer cuts openings on site for the coil connections and a sensor gland, leaving the core exposed. Every cut gets a sealed sleeve or sealant on both skins; an open mineral-wool edge sheds fibres into a hospital's supply air.

**6 · Start-up.** On the first humid morning of commissioning, water drips from the frame joints under the coil section. The panels are dry: it is the tender's $k_b$ problem, now fixed with external frame insulation, paid by whoever signed "Complies".

**7 · First summer.** Off-coil air runs warmer and wetter than the selection. A smoke pencil at the suction-side doors finds a crushed gasket drawing in humid air. Replace it and add door seals to the maintenance list.

```ng-explain
id: ch03-explain-project
prompt: On paper, write the compliance line you would put against this project's casing clause (50 mm, non-combustible or fire-rated, 40 kg/m³, T2 TB2 L1), offering PUF with a mineral-wool alternative, and the one tender query you would raise first.
lines: 5
```

**In one breath:** read the casing clause for its traps (an "or" in the fire line, a density that fits only one core, a TB range that cannot keep a humid rooftop frame dry), answer them in the compliance statement with an alternative price and the weight, then prove the real casing at submittal and factory, seal every site cut, and expect frame drips and door leaks to be the first-summer faults.
