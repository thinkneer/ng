# Ch 3 · Panel insulation: PUF vs mineral wool

Every AHU and [[fresh-air handling unit|fresh-air-handling-unit]] is a box of sandwich panels. A steel skin outside, a steel skin inside, and insulation between them. In the Gulf this insulation starts an argument on almost every project. The supplier offers **polyurethane foam (PUF)** as standard. The specification, the consultant or Civil Defence asks for **mineral wool**. This chapter gives you the numbers to settle it.

:::tip Three big ideas
1. **The middle of a panel never sweats; the frame does.** Sweating is a thermal-bridge problem. Better foam barely helps; a thermal-break frame does.
2. **PUF wins on heat and weight; mineral wool wins on fire and sound.** Fire rules and the authority usually decide, not the U-value.
3. **Wet insulation stops insulating.** Mineral wool behind a breached skin takes up water, and then the "never" in idea 1 breaks.
:::

:::tip You need from earlier
- U-value, and why a thermal bridge sweats (Ch 0, *Heat through a wall*)
- Dew point and enthalpy of moist air (Ch 0, *Moist air*)
- The EN 1886 classes D, L, T/U and TB (Ch 2, *EN 1886: how a casing is tested*)
- Which sections are under suction (Ch 1, *The order of the sections, and why*)
:::

## The puzzle: a panel that sweats in the middle

First summer at the coastal hospital, whose FAHUs have mineral-wool panels. After two humid months, a technician finds a damp patch on the outer skin of FAHU-03's coil section. It is hand-sized, in the middle of a panel, far from any frame. The panels around it are dry.

This chapter will tell you that the middle of a panel never sweats. Yet this one does.

```ng-explain
id: ch03-guess
prompt: Before reading on, write your guess on paper. What could make one patch in the middle of a mineral-wool panel colder than the panels around it?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** insulation only works while it is dry and whole; this chapter shows what each core does and how each one fails.

## The double-skin panel, layer by layer

An AHU casing is a frame of profiles with **[[double-skin panels|double-skin-panel]]** fixed into it. From the outside in, a panel has:

- an **outer skin:** steel sheet, usually pre-painted galvanised, about 0.5 to 1.5 mm thick (Ch 4);
- the **insulation core:** injected [[polyurethane foam]] (PUF), its fire-better cousin [[polyisocyanurate]] (PIR), or a slab of [[mineral wool]], 25, 50 or 60 mm thick;
- an **inner skin:** galvanised or stainless steel facing the air, so no insulation is ever open to the air stream (Ch 4);
- **gaskets** where the panel meets the frame (Ch 2);
- in better casings, a **[[thermal break]]** in the frame: a nylon strip that stops heat running straight through the metal.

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

**Why two skins and a core?** A sandwich panel works like an I-beam. The skins carry the bending. The core holds them apart. Stiffness grows with the **square of the gap** between the skins, but only in step with skin thickness.

So a 50 mm panel is about four times as stiff as a 25 mm one with the same skins. Going from 0.5 to 0.8 mm skins makes it only 1.6 times as stiff. That is why the D class (Ch 2) depends so much on panel depth.

The core must be **bonded** to the skins to do this. Injected foam bonds everywhere; a wool slab is often glued only in part, so wool panels often get thicker skins.

```ng-explain
id: ch03-why-sandwich
prompt: In three lines, explain why a 50 mm panel is much stiffer than a 25 mm panel with the same skins, and why the core must be bonded to the skins.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Sandwich-beam theory: with thin skins of thickness $t_f$ a distance $d$ apart, bending stiffness per unit width is about $E\,t_f\,d^2/2$. So stiffness goes as $d^2$ and as $t_f$: $(50/25)^2 = 4$; $0.8/0.5 = 1.6$. This ignores the core's own stiffness and shear, which is fair for foam and wool cores.

</details>

**In one breath:** an AHU panel is a sandwich: two steel skins carry the load, a bonded core holds them apart and insulates, gaskets seal it to the frame, and a thermal break in the frame stops heat taking the short way through the metal.

## Heat through a panel: the U-value

Heat crosses a panel through three resistances in a row. The air film inside, the insulation, and the air film outside. The steel skins are so thin that they hardly count.

:::formula U-value of a panel (clear of the frame)
$U = \dfrac{1}{R_{si} + \dfrac{t}{\lambda} + R_{so}}$

$t$ insulation thickness (m), $\lambda$ its [[thermal conductivity]] (W/m·K), $R_{si}$ ≈ 0.04 m²K/W inside (moving air), $R_{so}$ ≈ 0.13 m²K/W outside (still air). Slip: using the panel thickness for $t$ in mm, or forgetting that λ rises with temperature.
:::

Makers quote PUF at about **0.017 to 0.020 W/m·K**; mineral wool is about **0.034 to 0.040**, roughly double. This book uses 0.036 for wool and 0.022 for PUF, because foam slowly loses its insulating gas.

For a 50 mm panel:

$$U_\text{PUF} = \frac{1}{0.04 + 2.27 + 0.13}$$

$$U_\text{PUF} = 0.41\ \text{W/m}^2\text{K}$$

$$U_\text{MW} = \frac{1}{0.04 + 1.39 + 0.13}$$

$$U_\text{MW} = 0.64\ \text{W/m}^2\text{K}$$

So mineral wool lets about 55 % more heat through the middle of a panel.

**The whole casing does worse than its panels.** EN 1886 measures the casing U-value with frames, corners and doors included. A good 50 mm casing typically reaches about **U ≤ 1.0 W/m²K** (T2 in the 2007 classes). That is more than double the clear-panel value. The frames and joints matter as much as the core.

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

**Does the core matter for the cooling load?** A 40 m² casing, 13 °C inside, 46 °C outside: at U ≈ 0.9 the gain is $0.9 \times 40 \times 33 \approx 1.2$ kW; at U ≈ 1.3, about 1.7 kW. Small next to a coil of a few hundred kilowatts.

So **the core is not mainly about energy here. It is about sweating, fire and sound.**

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

λ quoted by makers: PUF 0.017 W/m·K ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf)); 0.019 ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)); PIR 0.02 ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)). One maker quotes 0.35 W/m²K for its 50 mm thermal-break PUF panel ([HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf)), close to our 0.41.

Casings: Rosenberg's 40 mm rock-wool casing is certified T2 at U = 1.0 W/m²K on a model box ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)); Carrier's 60 mm PUF casing reaches T2 with 0.6 or 0.8 mm skins and T3 with others (Carrier 39HQM, above).

Films: 0.04 m²K/W inside (moving air), 0.13 outside (still air); Ch 0 used 0.10 outside, which gives 0.42 instead of 0.41. Wool's 0.034–0.040 is a typical range, not one catalogue.

</details>

**In one breath:** clear of the frame, 50 mm PUF gives U ≈ 0.4 and 50 mm mineral wool U ≈ 0.64 W/m²K, but the whole casing is often twice as bad because of frames and joints; the heat gain is small next to the coil load, so choose on sweating, fire and noise.

## Where a casing sweats: thermal bridges

Inside a cooling section the air is 12 to 14 °C. Outside, on a Gulf roof or in a humid plant room, the [[dew point]] can be 27 to 30 °C. Any outer surface colder than that gets wet.

Check the middle of a panel first. Its outer surface sits only a little below the outside air:

:::formula Outer surface temperature, clear of the frame
$T_{so} = T_a - U\,R_{so}\,(T_a - T_i)$

$T_a$ outside air, $T_i$ inside air (°C), $U$ in W/m²K, $R_{so}$ ≈ 0.13 m²K/W. Slip: using the casing (T-class) U here: this is the clear-panel value.
:::

For 35 °C outside and 13 °C inside, PUF gives $35 - 0.41 \times 0.13 \times 22 = 33.8$ °C. Mineral wool gives 33.2 °C. Both are far above any dew point. **The middle of a dry panel never sweats.**

The trouble is at the frame, corners, door edges and screws: the **[[thermal bridges|thermal-bridge]]**, where metal runs from the cold inside to the warm outside.

EN 1886 rates them with the **[[thermal bridging factor]]** $k_b$. It compares the coldest outside spot with the air on both sides. $k_b = 1$ means no bridges at all. The lower $k_b$, the colder the worst spot. The classes:

- **TB1:** $k_b$ 0.75 to 1.0;
- **TB2:** 0.60 to 0.75;
- **TB3:** 0.45 to 0.60.

:::formula Coldest outer spot from the thermal bridging factor
$T_{s,\min} = T_a - (1 - k_b)(T_a - T_i)$

No sweating if $T_{s,\min} > T_{dp}$, so $k_b > 1 - \dfrac{T_a - T_{dp}}{T_a - T_i}$. Slip: checking only the clear panel and forgetting the frame.
:::

Try a humid plant room: 35 °C, dew point 27 °C, 13 °C inside. Then $k_b$ must exceed $1 - 8/22 = 0.64$. TB2 is borderline. **TB1 is safe.** TB3 will drip.

Now a roof at 46 °C with a 30 °C dew point. The limit is $1 - 16/33 = 0.52$, and TB2 is safe. The hot, dry air helps. **The worst case is not the hottest place, but a humid, mildly warm one:** a basement plant room, or a coastal roof at night.

What decides $k_b$? The frame and its thermal break, not the core.

:::tip Insulation does not cure sweating
A sweating frame is a thermal-bridge problem. Thicker or better foam barely moves the coldest spot; a thermal-break frame (TB1 or TB2) does. Specify the TB class, not just the panel thickness.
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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

TB1–TB3 ranges are the EN 1886:2007 classes, still quoted in specifications; the 2025 edition keeps the TB idea (Ch 2). The frame, not the core, decides it: Daikin's 50 mm thermal-break panel reaches TB1, its standard 50 mm TB2 and its 25 mm panel TB3, all with the same 40 kg/m³ PUF ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf)). Rosenberg's frameless rock-wool casing is TB3 at $k_b$ = 0.5 ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)). The surface temperatures are our own computations.

</details>

**In one breath:** the middle of a dry panel stays near outside temperature and never sweats; the frame, corners and doors do, and $k_b$ says how cold the worst spot gets: need $k_b > 1 - (T_a - T_{dp})/(T_a - T_i)$, which in a humid 35 °C plant room means TB1.

## PUF, PIR and mineral wool side by side

Now the materials.

- **[[Polyurethane foam|polyurethane-foam]] (PUF)** is injected as a liquid. It expands, fills every corner and bonds to the steel. Its cells are closed, so it sheds water.
- **[[Polyisocyanurate|polyisocyanurate]] (PIR)** is a related foam that behaves better in fire.
- **[[Mineral wool|mineral-wool]]** is a slab of rock or glass fibres, glued between the skins. It does not burn and it absorbs sound. But its fibres are open: through a breached skin it takes up water.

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

What does the market offer as standard? A scan of makers' catalogues (December 2026) found the same pattern again and again:

- **PUF at about 40 kg/m³ is the standard core,** in 25 mm and 50 mm panels.
- **Mineral wool is the option,** often at about 90 kg/m³. Some European makers use it as standard.
- **PIR** turns up in premium hygienic casings.

Single catalogues, not a census: read the actual offer and its certificate.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

PUF standard at about 40 kg/m³: Acson's modular AHU ([Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf)); Daikin's modular AHU (Daikin India catalogue, above); a Gulf-based maker selling to the Middle East and India, 40 to 48 kg/m³ ([HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf)); a UAE maker, 25 or 50 mm PU at 40 kg/m³ ([Shinko AHU catalogue](https://shinkoind.com/wp-content/uploads/2024/03/SHINKO-Air-Handling-Unit-1.pdf)); Carrier's 39HQM, 60 mm injected PU at 40 kg/m³, rated B2 to DIN 4102 ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)).

Mineral wool: HNG offers rock wool at 90 kg/m³ in 25, 30 and 50 mm panels, A1 to BS EN 13501-1, with a Eurovent certificate covering both cores; Shinko offers "high density mineral wool"; Rosenberg uses 40 mm rock wool at 33 kg/m³, A1 to DIN 4102, as standard ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)). PIR: Daikin's hygienic AHU, 62 mm at 40 to 42 kg/m³ ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)).

</details>

**In one breath:** PUF is light, stiff, closed-cell and about twice as insulating, and it is the standard core in most offers; mineral wool is non-combustible, heavier and quieter, but holds water if breached; PIR sits between them in premium hygienic units.

## Fire: who decides, and what to ask for

In the UAE, the fire behaviour of building materials comes under the **UAE Fire and Life Safety Code**. Materials are tested and certified through bodies such as Dubai Municipality's Central Laboratory.

How the code applies to a factory-made AHU casing is decided project by project, by the consultant and the authority. Ask early. This chapter quotes no clause it has not read.

What you can do is know the tests that appear in AHU offers, and what each claims:

- **EN 13501-1** (European): A1 is non-combustible. Mineral wool is typically A1.
- **DIN 4102** (German, older): A1 and A2 non-combustible, B1 hardly flammable, B2 normally flammable. A PUF core rated B2 burns.
- **BS 476 Parts 6 and 7** (British): fire propagation and surface spread of flame. "Class 0" combines the two. Many Gulf specifications still ask for it.
- **ASTM E84 / NFPA 90A** (American): flame spread and smoke indices for materials in air systems.

:::tip A test of the facing is not a test of the core
A panel can show a good surface-spread class because its steel skin was tested, while the foam inside burns. Ask which part the certificate covers: the core, the panel or the whole casing.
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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Dubai Municipality's Central Laboratory publishes a test procedure for thermal insulation under the UAE Fire and Life Safety Code ([Dubai Municipality test procedure, thermal insulation](https://www.dm.gov.ae/wp-content/uploads/2020/05/DM-DCLD-RD-DP21-2210-IC-Thermal-insulation-as-per-UAE-F-S-Safety-Certificate-R4.pdf)). The class names are from the standards' own titles and scopes; which class a project needs is for the consultant and the authority.

</details>

**In one breath:** in the UAE the fire code and the authority decide which core is acceptable, project by project; know the classes (EN 13501-1 A1, DIN 4102 B2, BS 476 Class 0, ASTM E84), and always ask which part a certificate covers.

## Air leakage: the heat gain you forget

A well-insulated casing that leaks still lets in hot, humid air through the suction-side joints. Ch 2 gave the classes: L1 is 0.15, L3 1.32 L/s per m² at −400 Pa.

:::formula Load from casing leakage
$\dot Q = \rho\,\dot V\,(h_o - h_i)$, with $\dot V = q\,A$

$q$ leakage rate (L/s per m², so divide by 1000 for m³/s), $A$ casing area (m²), $h$ enthalpies of outside and inside air (kJ/kg), ρ ≈ 1.1 kg/m³. Slip: using the sensible ΔT only and missing the moisture.
:::

Take the 40 m² casing again. Outside: 46 °C with a 28 °C dew point, $h_o$ ≈ 108.5 kJ/kg. Inside: saturated 13 °C air, $h_i$ ≈ 36.6 kJ/kg.

- An **L3** casing at the test pressure lets in 53 L/s: about **4.2 kW**.
- An **L1** casing lets in 6 L/s: under **0.5 kW**.

More than all the heat through the panels, and mostly moisture. Real pressures are often lower, so these are upper estimates.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Leakage limits as Carrier states them for its tests: L1 0.15, L2 0.44, L3 1.32 L/s·m² at −400 Pa ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)). Our sums: $1.32 \times 40 = 53$ L/s; $1.1 \times 0.053 \times (108.5 - 36.6) \approx 4.2$ kW. Enthalpies from $h = 1.006t + w(2501 + 1.86t)$ at 101.325 kPa.

</details>

**In one breath:** on a humid day an L3 casing can let in several kilowatts, mostly moisture, more than all the conduction through its panels; ask for L1 or L2 with the core and frame actually offered.

## Site walk

Stand beside any AHU or FAHU, ideally its cooling section. Photos stay on your phone.

1. **Find a site-cut opening** (a pipe, a sensor, a cable). Can you see the core? Foam (yellow, hard) or wool (fibres)?
2. **Run your hand along a frame line** of the coil section on a humid morning. Is it colder than the panel middle? Is it wet?
3. **Look for dents** in the outer skin. Tap round each one: does it sound hollow?
4. **Find the name plate or the data sheet.** What core, thickness and TB class does it state?
5. **Look below the unit.** Are there stains or rust lines under the frame joints?

On a submittal, the same list becomes: the core, its density and thickness, λ with its test temperature, the fire certificate and which part it covers, and the EN 1886 classes for the casing with that core and that frame.

```ng-explain
id: ch03-explain-walk
prompt: After your walk, write on paper where that casing is most likely to sweat, and whether the core or the frame is to blame.
lines: 3
```

```ng-explain
id: ch03-explain-site
prompt: A FAHU in a basement plant room drips from its frame joints every humid morning, though its 50 mm PUF panels are dry to the touch. In four lines, give the likely cause, the test you would do, and the fix.
lines: 4
```

**In one breath:** at a real unit, look at cut edges, frame lines, dents, the data sheet and the roof below; sweating follows frames and damage, not the middle of a sound panel.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, about 800 m from the sea, casing about 12 × 2.2 × 2.2 m (about 115 m²). Humid nights about 34 °C with a dew point near 30 °C; 12 °C air in the coil section. Here we follow the panels.

**1 · Tender: reading the specification.** The casing clause (our wording of a typical one) asks for *50 mm double-skin panels, insulation non-combustible or fire-rated, density not less than 40 kg/m³, casing to EN 1886 T2, TB2, L1*. Three traps:

- "Non-combustible **or** fire-rated" lets PUF in only if "fire-rated" is accepted for it.
- 40 kg/m³ is a PUF number. Mineral wool is usually denser.
- TB2 is a range, not a value. On this roof it is not enough (below).

Query before pricing: *which core is accepted for a hospital, and is a certified $k_b$ required?* Without an answer, price PUF as base and mineral wool as an alternative, and say so. A bare "Complies" costs money later.

**The rooftop numbers.** On a humid night the frame stays dry only if

$$k_b > 1 - \dfrac{34 - 30}{34 - 12} = 0.82$$

TB2 (0.60–0.75) cannot promise that. Even the bottom of TB1 (0.75) leaves the frame at $34 - 0.25 \times 22 = 28.5$ °C, below the dew point. So the offer needs a certified $k_b$ of about 0.82 for the coil section, or a stated fix: external frame insulation, or a way to drain light condensation.

Weight too: wool at about 90 kg/m³ instead of PUF at 40 adds about $115 \times 0.05 \times 50 \approx 290$ kg a unit, over a tonne for four. Tell the structural engineer.

**2 · Submittal.** After award, the consultant chooses the **mineral-wool** alternative. The first submittal is returned: its TB and L classes came from a 60 mm casing with another frame, and its fire certificate covers the wool, not the panel.

**3 · Factory.** At the witness test, have one panel cut: no gaps at the edges, wool glued to both skins.

**4 · Delivery and storage.** Two sections arrive with dents from the lifting slings, one on FAHU-03's coil section. The skins look closed, so they are passed as cosmetic. Over PUF that is usually true. Over mineral wool, a dent that has opened a seam is a future wet spot.

**5 · Installation.** Site-cut openings for pipes and a sensor leave the core showing. Every cut gets a sealed sleeve on both skins; open wool also sheds fibres into a hospital's air.

**6 · Start-up.** On the first humid morning the coil-section frame joints drip; the panels are dry. The tender's $k_b$ problem, fixed with external frame insulation.

**7 · First summer: the puzzle, solved.** The damp patch on FAHU-03 sits over the sling dent from stage 4. The dent had opened a hairline gap at the panel seam. Every humid night, roof air at a 30 °C dew point crept into the wool, towards the 12 °C inner skin. Somewhere inside, the wool was colder than 30 °C, so the water condensed there and stayed.

Water conducts heat about 20 times better than still air. As the wool fills with water, that patch insulates less, so its outer skin gets colder. How bad must it get to sweat? The outer skin falls below 30 °C when $U$ passes about 1.4 W/m²K. For 50 mm of wool that means λ above about 0.09 W/m·K: about two and a half times its dry value. Once the patch is wet enough to sweat, it feeds itself.

The fix: replace the panel, check every dented panel on the wool units, and add dents over wool to the maintenance list.

```ng-explain
id: ch03-explain-project
prompt: On paper, write the compliance line you would put against this project's casing clause (50 mm, non-combustible or fire-rated, 40 kg/m³, T2 TB2 L1), offering PUF with a mineral-wool alternative, and the one tender query you would raise first.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Water conducts about 0.6 W/m·K, still air about 0.026. The threshold is our own computation: $T_{so} < 30$ °C needs $U \times 0.13 \times (34 - 12) > 4$, so $U > 1.40$; then $0.05/\lambda < 1/1.40 - 0.17$, so $\lambda > 0.092$ W/m·K. The threshold says how wet the wool must get, not how wet it was: this case is imagined.

</details>

**In one breath:** read the casing clause for its traps (an "or" in the fire line, a density that fits one core, a TB range that cannot keep a humid roof frame dry), prove the real casing at submittal and factory, seal every cut, and treat a dent over mineral wool as a future wet patch.
