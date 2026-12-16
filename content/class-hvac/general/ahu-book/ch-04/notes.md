# Ch 4 · Panel skins: GI, pre-painted GI and stainless steel

Ch 3 looked inside the panel. This chapter looks at the two steel sheets that hold it together, and they matter more in the Gulf than almost anywhere else. The outer skin of a rooftop FAHU sits in sun, sand and, near the coast, salt-laden humid air for twenty years. The inner skin of a cooling section is wet for most of its life and must stay clean. Choose the wrong skin and the unit rusts from its cut edges in three summers, or stains in a hospital where it should be spotless. Here you will learn what each skin is, what the market offers as standard and as options, how to estimate how long a coating lasts, and how to choose for a plant room, a roof, the coast, a hospital, a kitchen or a pool.

:::tip You need from earlier
- The double-skin panel and its layers (Ch 3 of this book)
- Condensation on cold surfaces and the dew point (HVAC Mastery Ch 18)
- Where water sits in an AHU: coils, drain pans, humidifiers (Ch 9, 10 and 12 of this book)
:::

## What a skin has to do

A skin has four jobs: carry load (it is one flange of the sandwich, Ch 3), keep air in (it holds the gaskets and screws), survive its environment (corrosion, sunlight, cleaning chemicals), and, inside, stay hygienic (smooth, cleanable, not shedding rust into the air). The **outer** and **inner** skins face different enemies, so they are often different materials.

Almost every skin in the Gulf market is one of four things: plain **[[galvanised steel]]** (GI), **[[pre-painted steel|pre-painted-steel]]** (pre-painted GI, often called PPGI), **[[stainless steel]]** (grade 304 or 316), or occasionally **aluminium**. Most of them start as the same product: steel sheet with a zinc coating.

<figure class="fig" id="ch04-ppgi">
<svg viewBox="0 0 340 200" role="img" aria-label="Layers of a pre-painted galvanised steel sheet from the top coat down to the back coat" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="28" width="180" height="16" class="uf" stroke="none" opacity="0.55"/>
<rect x="20" y="44" width="180" height="10" fill="currentColor" stroke="none" opacity="0.25"/>
<rect x="20" y="54" width="180" height="12" fill="#E0B400" stroke="none"/>
<rect x="20" y="66" width="180" height="70"/>
<rect x="20" y="136" width="180" height="12" fill="#E0B400" stroke="none"/>
<rect x="20" y="148" width="180" height="10" fill="currentColor" stroke="none" opacity="0.4"/>
<g fill="currentColor" stroke="none">
<text x="214" y="40">Top coat (paint)</text>
<text x="214" y="54">Primer</text>
<text x="214" y="68">Zinc layer</text>
<text x="214" y="106">Steel core</text>
<text x="214" y="144">Zinc layer</text>
<text x="214" y="160">Back coat</text>
<text x="20" y="186">Not to scale: zinc ≈ 20 µm, steel 500–1500 µm</text>
</g>
</svg>
<figcaption>A pre-painted galvanised sheet: steel core, zinc on both faces, then a thin conversion pre-treatment (not drawn), primer and top coat on the show face, and a back coat on the other face. Plain GI is the same sheet without the paint.</figcaption>
</figure>

```ng-figure
id: ch04-ppgi-parts
title: Label the layers of pre-painted GI
svg: ref: notes#ch04-ppgi
caption: Tap each pin, then cover the labels and name the layers from the top down.
part: 40, 36 | Top coat | Polyester, PVDF or another paint; sets colour, UV and chemical resistance.
part: 95, 49 | Primer | Bonds the paint to the zinc and adds corrosion resistance.
part: 150, 60 | Zinc layer | Sacrificial protection; Z275 is about 20 µm a face.
part: 100, 100 | Steel core | Carries the load; 0.5 to 1.5 mm in AHU skins.
part: 150, 153 | Back coat | Thinner coat on the hidden face, against the insulation.
```

```ng-draw
id: ch04-draw-ppgi
title: Draw a pre-painted GI sheet in section
svg: ref: notes#ch04-ppgi
time: 3
```

```ng-explain
id: ch04-explain-jobs
prompt: In three lines, say why the outer skin of a rooftop FAHU and the inner skin of its cooling section are often different materials.
lines: 3
```

**In one breath:** a skin carries load, holds the seal, survives its environment and stays clean; outer and inner skins face different enemies, and most of them start as zinc-coated steel, sold plain (GI), painted (PPGI), or replaced by stainless steel or aluminium.

## Galvanised steel: how zinc protects

Galvanising coats steel with zinc, usually by running the strip through molten zinc. Zinc protects twice: as a **barrier**, and as a **sacrificial anode**. Zinc is less noble than iron, so where the coating is scratched and water bridges the gap, the zinc corrodes instead of the steel. A small scratch on GI does not rust red; a cut edge on thin GI stays protected for a while by the zinc on either side.

The coating is specified by mass. **Z275** means at least 275 g/m² of zinc in total on both faces, which is about **20 µm a face** ([SSAB, zinc coating](https://www.ssab.com/en/brands-and-products/steel-categories/coated-steel/zinc-coating)). You can check that from first principles: 137.5 g/m² on one face divided by zinc's density of 7.14 g/cm³ gives 19.3 µm. The American equivalent is **G90** (0.90 oz/ft² in ASTM A653), almost exactly the same mass. Fan coil and AHU makers quote both: one FCU maker states "G90/Z275" galvanised casings ([Carrier 42MEL/MEH](https://www.carrier.com/commercial/en/sa/media/42MEL-MEH_tcm198-284338.pdf)).

:::formula Zinc thickness from coating mass
$t_{Zn} = \dfrac{m/2}{\rho_{Zn}}$

$m$ total coating mass (g/m², both faces), $\rho_{Zn}$ = 7.14 g/cm³ = 7.14 g/(m²·µm). Z275 gives about 19–20 µm a face. Slip: forgetting that the designation counts both faces.
:::

How long does 20 µm last? That depends on the air. ISO 9223 sorts sites into **[[corrosivity categories|corrosivity-category]]** and gives first-year zinc corrosion rates: C2 rural 0.1–0.7 µm a year, C3 urban 0.7–2.1, C4 within about a kilometre of the sea 2.1–4.2, C5 industrial coast 4.2–8.4, and CX in the splash zone 8.4–25 ([American Galvanizers Association, ISO 9223 rates](https://galvanizeit.org/knowledgebase/article/hdg-corrosion-rates-for-iso-categories-c1-c5-x)). First-year rates are higher than long-term ones, because a protective film of zinc products builds up, so dividing coating thickness by the first-year rate gives a **cautious** estimate of time to first red rust.

:::formula Time to first rust of bare zinc (cautious)
$t_\text{life} \approx \dfrac{t_{Zn}}{r_{Zn}}$

$t_{Zn}$ zinc a face (µm), $r_{Zn}$ first-year zinc loss (µm/year) for the site's category. Slip: using it for a painted sheet, which lasts much longer.
:::

For bare Z275: inside a dry plant room (C2, say 0.5 µm a year) about 40 years; on an inland roof in a city (C3, up to 2.1) about 10 years; near the sea (C4, up to 4.2) about 5 years; on a coastal industrial site (C5, up to 8.4) under 3 years. Gulf coastal sites combine salt, humidity and long wet nights, so assume C4 to C5 near the sea unless the site has been measured. **Bare GI is fine indoors and not acceptable outdoors on the coast.**

```ng-numerical
id: ch04-zinc-life
title: How long does the zinc last?
question: A skin is galvanised to Z{{m}} (total g/m², both faces). The site's first-year zinc loss is {{r}} µm a year. Estimate the zinc thickness a face and a cautious time to first rust.
var: m | 100 | 350 | 25
var: r | 0.5 | 8.0 | 0.5
let: t = m/2/7.14
answer: t/r
unit: years
dp: 1
tol: 3
step: $t_{Zn} = \dfrac{ {{m}}/2 }{7.14} = {{t:1}}$ µm a face
step: $t_\text{life} \approx \dfrac{ {{t:1}} }{ {{r}} } =$ **{{t/r:1}} years**
```

```ng-steps
id: ch04-zinc-sacrifice
title: How zinc protects a scratch
step: **The scratch exposes steel** between two edges of zinc.
step: **Water bridges the gap** and becomes an electrolyte, linking zinc and iron.
step: **Zinc, the less noble metal, corrodes** and sends electrons to the iron, which is protected.
step: **Zinc corrosion products** partly fill the scratch and slow further attack.
step: **Once the nearby zinc is used up,** the steel starts to rust red: thin coatings and wide scratches run out first.
```

**In one breath:** zinc protects steel as a barrier and by corroding first; Z275 means 275 g/m² on both faces, about 20 µm a face; dividing by ISO 9223's first-year zinc rate (C3 up to 2.1, C4 up to 4.2, C5 up to 8.4 µm a year) gives a cautious life: decades indoors, a few years bare on the coast.

## Pre-painted GI: the standard outer skin

**Pre-painted galvanised steel** is GI painted in a continuous coil-coating line before it is cut and formed: a chemical pre-treatment, a primer, a top coat on the show face, and a thinner back coat behind. It is the standard outer skin of almost every modular AHU in the market:

- Acson's modular AHU: 0.5 mm pre-painted steel outside, 0.5 mm GI inside ([Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf));
- Daikin's modular AHU: the same 0.5/0.5 mm build, with 0.8, 1.0 or 1.2 mm skins on request ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf));
- a maker selling across the Gulf and India: pre-painted GI outside, GI inside, 0.6 to 1.5 mm, with stainless 304 or 316 and aluminium as options ([HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf));
- Carrier's 39HQM: galvanised skins (or stainless) of 0.6, 0.8, 1.0 or 1.5 mm, painted with primer, base coat and top coat in grey RAL 7035 ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)).

**What the paint system says.** Paint systems are graded in EN 10169 by corrosion resistance (RC classes) and UV resistance (Ruv classes). A plain 25 µm polyester system on Z275, for example, is graded RC3 with 360 hours of salt spray and Ruv3, and its maker says it is **not recommended for distinctly marine environments** ([Tata Steel, Colorcoat PE 25](https://tatasteeluk.com/construction/products/coil-flat-sheet/prefinished-steel-cladding/colorcoat-pe25)). For harsh UV and salt, coil coaters offer thicker polyester, polyurethane or PVDF systems with higher RC and Ruv classes. A premium hygienic AHU quotes a 0.7 mm pre-coated outer skin tested to 1000 hours of salt spray to ASTM B117 ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)).

:::tip Salt-spray hours are a comparison, not a life
A **[[salt spray test]]** (ASTM B117, ISO 9227) sprays a sample with salt mist in a cabinet. It ranks coatings tested the same way; it does not predict years on a roof. Compare hours only between samples tested to the same standard, and ask for the scribe and edge results, not just the face.
:::

**Where pre-painted GI fails: [[cut edges|cut-edge-corrosion]].** Coil coating paints the face, but the panel maker then cuts and punches the sheet. At every cut edge and screw hole, bare steel and a sliver of zinc are exposed. Outdoors, the zinc there is used up, rust starts at the edge and creeps under the paint (edge creep). Rust streaks from panel edges and screw heads after a few Gulf summers are the typical failure. Hemmed or folded edges, sealed or capped edges, stainless fixings with isolating washers, and a roof canopy all help.

```ng-mnemonic
id: ch04-ppgi-edges
title: Where pre-painted GI rusts first
trick: **Paint protects the Face, not the Edge**
meaning: Coil coating covers the faces; every cut, punch and screw hole is bare steel with only a sliver of zinc.
meaning: Check edges, holes and fixings first on any rooftop unit.
prompt: Where does pre-painted GI rust first outdoors, and why?
```

```ng-explain
id: ch04-explain-salt-spray
prompt: A supplier says his 1000-hour salt-spray skin "lasts four times longer" than a competitor's 250-hour skin. In three lines, say what is wrong with that claim and what you would ask for.
lines: 3
```

**In one breath:** pre-painted GI (primer and top coat over Z275) is the standard outer skin, commonly 0.5–0.8 mm; paint systems are graded by RC and Ruv classes; a basic polyester is not for marine sites; salt-spray hours only compare coatings; outdoors, cut edges and screw holes rust first.

## Stainless steel: 304 and 316

Stainless steel resists corrosion because its chromium forms a thin, self-healing **passive film**. It needs no paint and cleans well, which is why it is the standard choice wherever a surface is wet or must stay hygienic. Two grades cover almost every AHU use:

- **304** (EN 1.4301): the everyday austenitic stainless, about 18 % chromium and 8 % nickel. Excellent indoors and in wet but chloride-free places, such as drain pans and the inner skins of coil and humidifier sections.
- **316** (EN 1.4401/1.4404): adds **2 to 3 % molybdenum**, which greatly improves resistance to **[[pitting corrosion]]** by chlorides; 316L is typically the minimum near the seashore, and even 316 is not fully rust-proof ([Wikipedia, marine grade stainless](https://en.wikipedia.org/wiki/Marine_grade_stainless)).

Chlorides (salt spray, cleaning chemicals with chlorine, swimming-pool air) attack the passive film at weak points and drill small pits. On 304 near the sea this first shows as brown **tea staining**: harmless at first, but a sign that 304 is at its limit there. Smooth finishes and regular washing slow it down; 316 is the real answer.

```ng-compare
id: ch04-304-vs-316
title: Stainless 304 vs 316 in AHUs
cols: 304 (1.4301) | 316 / 316L (1.4401 / 1.4404)
row: Alloying | about 18 % Cr, 8 % Ni | about 17 % Cr, 10–14 % Ni, 2–3 % Mo
row: Chlorides | pits and tea-stains near the sea | much better pitting resistance
row: Typical AHU use | drain pans, inner skins of wet and hygienic sections | coastal outer skins, pools, kitchens, chloride cleaning
row: Market position | the usual stainless option and standard in hygienic units | a further option, at higher cost
```

In the market, stainless is mostly **inside**. Hygienic AHUs pair a stainless inner skin with a pre-painted outer: Daikin's hygienic unit uses 0.5 mm stainless inside (304 named for internal sheet metal) and a 304 three-way-sloped drain pan ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)); Carrier and Acson describe their hygienic variants the same way ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf), [Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf)). Some makers let you choose stainless outside and inside separately: Rosenberg offers 1.4301 (304) or AlMg3 aluminium for either skin, galvanised 1.0 mm being its standard ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)).

```ng-mnemonic
id: ch04-moly
title: What 316 adds
trick: **316 has Moly for the sea**
meaning: The 2–3 % molybdenum in 316 resists chloride pitting; 304 has none.
prompt: Which element makes 316 better than 304 near the sea?
```

```ng-fill
id: ch04-fill-stainless
title: Fill in the stainless grades
cols: Question | Answer
row: Element that resists chloride pitting | [[molybdenum (2–3 %)]]
row: First sign of 304 struggling near the sea | [[brown tea staining]]
row: Usual stainless position in a hygienic AHU | [[inner skin and drain pan]]
row: Grade for a pool dehumidifier's wet section | [[316]]
```

**In one breath:** stainless steel resists corrosion through a self-healing chromium film; 304 suits wet, chloride-free places such as drain pans and inner skins; 316's 2–3 % molybdenum resists chloride pitting, so it goes near the sea, in pools and where chlorine cleaners are used; in the market stainless is mostly the inner skin of hygienic units.

## Mixing metals: galvanic corrosion

An AHU mixes metals: aluminium frames, steel skins, stainless screws, copper coils. When two different metals touch and water connects them, the less noble one corrodes faster: **[[galvanic corrosion]]**. How fast depends on how far apart the metals are in the galvanic series, how conductive the water is (salt makes it much worse), and the **area ratio**. A small anode next to a large cathode corrodes fast, because all the cathode's current is focused on it; a large anode with a small cathode barely notices.

So stainless screws in a big galvanised skin are usually acceptable (small cathode, large anode), while a galvanised or aluminium washer under a big stainless panel on a coastal roof is not. Aluminium frames with stainless fixings in salt air need isolating washers or sleeves.

```ng-explain
id: ch04-explain-galvanic
prompt: In three lines, explain why stainless screws in a large galvanised panel are usually acceptable, but an aluminium rivet in a large stainless panel on a coastal roof is not.
lines: 3
```

**In one breath:** different metals in contact with salty water form a cell; the less noble one corrodes, fastest when it is small and the noble one large; isolate aluminium from stainless outdoors, and keep the small part the noble one.

## Choosing skins by location

Put it together as a choice for each place an AHU sits. These are this book's recommendations from the reasoning above, not a code: the project specification governs.

```ng-compare
id: ch04-choose-skins
title: Skin choice by location
cols: Outer skin | Inner skin
row: Indoor plant room, dry | pre-painted GI 0.5–0.8 mm (standard) | GI (standard)
row: Inland roof | pre-painted GI with a UV-rated system, canopy | GI; stainless in coil and drain sections
row: Coastal roof (C4–C5) | higher RC/Ruv paint system, or aluminium or 316; sealed edges | stainless 304 in wet sections
row: Hospital, clean room | pre-painted GI (smooth, cleanable) | stainless 304 throughout
row: Kitchen exhaust, pool, chlorine cleaning | 316 or a chemical-resistant coating | 316 in wet and exhaust sections
```

```ng-steps
id: ch04-choose-steps
title: Choosing the skins on a project
step: **Classify the site:** indoor or outdoor; distance from the sea; ISO 9223 category (assume C4–C5 on the Gulf coast unless measured).
step: **Mark the wet sections:** cooling coil, drain pan, humidifier, heat-recovery condensate: these get stainless inner skins.
step: **Check hygiene and chemicals:** hospitals, food, pools and chlorine cleaning push towards 304 inside and 316 where chlorides meet water.
step: **Pick the outer system:** standard pre-painted GI indoors; a higher RC and Ruv system, aluminium or 316 outdoors on the coast; ask how edges and fixings are protected.
step: **Write it into the specification and the compliance check:** grade, thickness, coating mass (Z275), paint system and its classes, for each skin separately.
```

Skin thickness also adds weight: 7850 kg/m³ steel gives 3.9 kg/m² at 0.5 mm, 6.3 at 0.8 mm and 7.9 at 1.0 mm (stainless is about the same). Upgrading 100 m² of skins from 0.5 to 0.8 mm adds about 240 kg a skin.

```ng-numerical
id: ch04-skin-weight
title: Extra weight of thicker skins
question: An AHU has {{A}} m² of panels. Both skins go from 0.5 mm to {{t}} mm steel (7850 kg/m³). How much heavier is the casing?
var: A | 40 | 200 | 10
var: t | 0.6 | 1.5 | 0.1
answer: 2*A*(t - 0.5)/1000*7850
unit: kg
dp: 0
tol: 2
step: $\Delta m = 2 \times {{A}} \times ({{t}} - 0.5) \times 10^{-3} \times 7850$
step: $\Delta m =$ **{{2*A*(t - 0.5)/1000*7850:0}} kg**
```

**In one breath:** classify the site, give every wet section a stainless inner skin, add 304 for hygiene and 316 where chlorides meet water, choose the outer system for the exposure (standard PPGI indoors, a stronger system, aluminium or 316 on the coast), and write each skin's grade, thickness, zinc mass and paint system into the specification.

## On site: checking the skins

**On the submittal, ask for:** each skin separately (outer, inner, and any section-specific inner skins), its material and grade, thickness, zinc coating mass (Z275 or more), the paint system with its RC and Ruv classes or salt-spray result and the standard it was tested to, and how cut edges and fixings are protected on outdoor units.

**On delivery, look for:** scratched or chipped paint (touch up only with the maker's system), unprotected cut edges, carbon-steel screws or rivets on outdoor faces, and plain GI where stainless was specified (a magnet does not settle it: some stainless steels are magnetic, and 304 can become slightly magnetic after forming; ask for the mill certificate or use a test kit).

**Typical faults:** rust streaks from edges and screw heads on rooftop units near the sea; white zinc corrosion on bare GI in wet sections; tea staining on 304 outer skins on the coast; rust under the coil where a GI inner skin meets the drain pan.

```ng-explain
id: ch04-explain-site
prompt: Two years after handover, rooftop FAHUs on a beach hotel show rust streaks running down from panel edges and screw heads; the panel faces look fine. In four lines, give the cause, how to confirm it, the repair, and what to specify next time.
lines: 4
```

**In one breath:** review each skin separately (grade, thickness, zinc mass, paint classes, edge and fixing protection), check edges and fixings on delivery, verify stainless by certificate, not by magnet, and expect rooftop coastal failures to start at edges and screws.

## Project file: the coastal hospital FAHUs

The same imagined project as Ch 3: four rooftop FAHUs for a hospital about 800 m from a Gulf sea front. Here we follow their skins from the tender to the first summer.

**1 · Tender: reading the specification.** The skin clause (our wording of a typical one) asks for *outer skin pre-painted galvanised steel suitable for a coastal environment; inner skin galvanised steel, SS304 in wet sections*. "Suitable for a coastal environment" names no paint system, so it decides nothing. Classify the site first: 800 m from the sea, on a roof, is C5 at least. The maker's standard outer skin is often a PE25-type polyester (RC3, about 360 h salt spray, not meant for marine sites), so it does not comply in spirit even if the clause cannot prove it. Raise a query (*which paint system or salt-spray class is required?*) and price the base offer with a marine-grade system (PVDF or a thicker coastal system), with 316 or aluminium outer skins as an alternative. The inner clause hides a second trap: "wet sections" must be listed (coil, drain pan area, humidifier), and with salt-laden fresh air on the coil, 316 there is worth an alternative price too.

**Why the paint carries the whole life.** Once the paint is gone, Z275 gives about 20 µm of zinc a face; at C5 rates of 4.2–8.4 µm a year that is

$$t \approx \dfrac{20}{8.4} \text{ to } \dfrac{20}{4.2} \approx 2.4 \text{ to } 4.8 \text{ years}$$

before red rust. That is why the tender answer is about the paint system and the edges, not the zinc.

**2 · Submittal.** Ask the maker for each skin separately: grade, thickness, zinc mass, the paint system with RC and Ruv classes or salt-spray hours to a named standard, and how cut edges and fixings are protected. The first submittal lists "A2 stainless fixings" for the roof units; ask for A4 (316) on a coastal roof.

**3 · Factory.** Check mill certificates against the inner skins in the coil section (a magnet does not settle 304 against GI). Look at how cut edges on the outer skin are sealed or folded, because that is where coastal rust starts.

**4 · Delivery and storage.** Rigging chains scratch the outer paint on two sections. Touch up only with the maker's repair system, the same day, before the salt air finds the zinc.

**5 · Installation.** The duct installer fixes flanges to the outer skin with carbon-steel self-drilling screws, and leaves drilling swarf on the roof of the units. Both rust within weeks: change the screws to stainless (A4), and brush and vacuum the swarf, because iron filings lying on paint make rust spots that look like failed skins. Isolate galvanised support steel from any stainless skin with a gasket or sleeve.

**6 · Start-up.** Nothing in the skins shows at start-up; this is the stage to photograph every unit face and edge, so the first-summer survey has a baseline.

**7 · First summer.** Rust streaks start at screw heads and panel edges on the sea-facing side, and white zinc corrosion shows where a GI inner skin meets the drain pan. Both were decided at tender: fixings, edge protection and the list of wet sections.

```ng-explain
id: ch04-explain-project
prompt: On paper, write the tender query and the compliance line you would raise against the clause "outer skin pre-painted GI suitable for a coastal environment" for a rooftop unit 800 m from the sea.
lines: 4
```

**In one breath:** a coastal clause that names no paint system must be pinned down at tender (site class, paint system, wet sections, fixings), because the zinc alone lasts only a few years at C5; then check certificates and edges in the factory, touch up scratches the same day, and keep carbon-steel screws and swarf off the units on site.
