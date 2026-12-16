# Ch 4 · Panel skins: GI, pre-painted GI and stainless steel

Ch 3 looked inside the panel. This chapter looks at the two steel sheets that hold it together. In the Gulf they matter more than almost anywhere. The outer skin of a rooftop FAHU sits in sun, sand and salty, humid air for twenty years. The inner skin of a cooling section is wet for most of its life, and must stay clean.

:::tip Three big ideas
1. **Paint protects the face, not the edge.** Pre-painted GI rusts first at cut edges, screw holes and fixings.
2. **Zinc buys time; the paint carries the life.** On a coastal roof, bare zinc lasts only a few years.
3. **Match the metal to the water.** Wet sections get stainless; where chlorides meet water, 316 instead of 304. Keep the small part the noble one.
:::

:::tip You need from earlier
- The double-skin panel and its layers (Ch 3, *The double-skin panel, layer by layer*)
- Dew point, and why cold surfaces get wet (Ch 0, *Moist air*)
- The sections of a FAHU, and which are wet (Ch 1, *Five jobs in one box*)
:::

## The puzzle: rust where the paint is fine

First summer at the coastal hospital. A survey of the four rooftop FAHUs finds two kinds of rust.

On the top of FAHU-02, orange spots are scattered round the supply duct connection. On the sea-facing side of every unit, rust streaks run down from screw heads and panel edges. Yet the painted faces between them pass a scratch test: the paint is sound.

```ng-explain
id: ch04-guess
prompt: Before reading on, write your guess on paper. If the paint is sound, where is the rust coming from? Why on the top of only one unit, and why at screws and edges on all of them?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a skin fails at its weakest points, not its average; this chapter shows where those points are.

## What a skin has to do

A skin has four jobs:

- **carry load:** it is one flange of the sandwich (Ch 3);
- **keep the air in:** it holds the gaskets and screws;
- **survive its place:** corrosion, sunlight, cleaning chemicals;
- **inside, stay clean:** smooth, cleanable, not shedding rust into the air.

The outer and inner skins face different enemies, so they are often different materials.

Almost every skin in the Gulf market is one of four things:

- plain **[[galvanised steel]]** (GI);
- **[[pre-painted steel|pre-painted-steel]]**, often called PPGI;
- **[[stainless steel]]**, grade 304 or 316;
- occasionally **aluminium**.

The first two start as the same product: steel sheet with a zinc coating.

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

**In one breath:** a skin carries load, holds the seal, survives its place and stays clean; outer and inner skins face different enemies, and most start as zinc-coated steel, sold plain (GI), painted (PPGI), or replaced by stainless steel or aluminium.

## Galvanised steel: how zinc protects

Galvanising coats steel with zinc, usually by running the strip through molten zinc. Zinc protects in two ways:

- as a **barrier** between the steel and the air;
- as a **sacrificial anode.** Zinc is less noble than iron. Where the coating is scratched and water bridges the gap, the zinc corrodes instead of the steel.

So a small scratch on GI does not rust red at once.

```ng-steps
id: ch04-zinc-sacrifice
title: How zinc protects a scratch
step: **The scratch exposes steel** between two edges of zinc.
step: **Water bridges the gap** and becomes an electrolyte, linking zinc and iron.
step: **Zinc, the less noble metal, corrodes** and sends electrons to the iron, which is protected.
step: **Zinc corrosion products** partly fill the scratch and slow further attack.
step: **Once the nearby zinc is used up,** the steel starts to rust red: thin coatings and wide scratches run out first.
```

The coating is given by mass. **Z275** means at least 275 g/m² of zinc, counting **both** faces. That is about **20 µm a face**. The American equal is **G90**.

:::formula Zinc thickness from coating mass
$t_{Zn} = \dfrac{m/2}{\rho_{Zn}}$

$m$ total coating mass (g/m², both faces), $\rho_{Zn}$ = 7.14 g/cm³ = 7.14 g/(m²·µm). Z275 gives about 19–20 µm a face. Slip: forgetting that the designation counts both faces.
:::

**How long does 20 µm last?** It depends on the air. ISO 9223 sorts sites into **[[corrosivity categories|corrosivity-category]]**, each with a first-year zinc loss:

- **C2** (dry, rural): 0.1–0.7 µm a year;
- **C3** (urban; 1 to 30 km from the sea): 0.7–2.1;
- **C4** (industrial; under 1 km from the sea): 2.1–4.2;
- **C5** (marine; within a few hundred metres of the sea): 4.2–8.4.

Zinc corrodes faster in its first year than later. So dividing the coating by the first-year rate gives a **cautious** time to first red rust:

:::formula Time to first rust of bare zinc (cautious)
$t_\text{life} \approx \dfrac{t_{Zn}}{r_{Zn}}$

$t_{Zn}$ zinc a face (µm), $r_{Zn}$ first-year zinc loss (µm/year) for the site's category. Slip: using it for a painted sheet, which lasts much longer.
:::

For bare Z275: in a dry plant room (C2), about 40 years. On an inland city roof (C3), about 10. On a coastal roof (C4 to C5), about 2 to 5.

**Bare GI is fine indoors and not acceptable outdoors on the coast.**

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Z275 is about 20 µm a face ([SSAB, zinc coating](https://www.ssab.com/en/brands-and-products/steel-categories/coated-steel/zinc-coating)); check: $137.5 / 7.14 = 19.3$ µm. G90 is 0.90 oz/ft² total (ASTM A653), about the same mass; one FCU maker writes "G90/Z275" ([Carrier 42MEL/MEH](https://www.carrier.com/commercial/en/sa/media/42MEL-MEH_tcm198-284338.pdf)). First-year zinc rates by ISO 9223 category: [American Galvanizers Association](https://galvanizeit.org/knowledgebase/article/hdg-corrosion-rates-for-iso-categories-c1-c5-x). The distances are the AGA's summary of ISO 9223's examples, and depend on wind, buildings and terrain; the real category of a site comes from measurement or a corrosion consultant. The lives are our arithmetic: $20/0.5 = 40$, $20/2.1 \approx 10$, $20/8.4 \approx 2.4$, $20/4.2 \approx 4.8$ years.

</details>

**In one breath:** zinc protects as a barrier and by corroding first; Z275 is 275 g/m² on both faces, about 20 µm a face; divided by ISO 9223's first-year rate it gives decades indoors and only a few years bare on the coast.

## Pre-painted GI: the standard outer skin

**Pre-painted GI** is GI painted on a continuous coil line before it is cut and formed. A chemical pre-treatment, a primer, a top coat on the show face, and a thinner back coat behind. It is the standard outer skin of almost every modular AHU on the market, usually 0.5 to 0.8 mm thick, with GI inside.

**What the paint system says.** Coil paints are graded in EN 10169 for corrosion (RC classes) and for sunlight (Ruv classes). A plain 25 µm polyester on Z275 is graded about RC3 and Ruv3, and its maker says it is not for marine sites. For harsh sun and salt there are thicker polyester, polyurethane and PVDF systems with higher classes.

:::tip Salt-spray hours are a comparison, not a life
A **[[salt spray test]]** (ASTM B117, ISO 9227) sprays a sample with salt mist in a cabinet. It ranks coatings tested the same way. It does not predict years on a roof. Ask for the scribe and edge results, not just the face.
:::

**Where pre-painted GI fails: [[cut edges|cut-edge-corrosion]].** The coil line paints the faces. Then the panel maker cuts and punches the sheet. At every cut edge and screw hole, bare steel and a sliver of zinc are exposed. Outdoors that zinc is used up. Rust starts at the edge and creeps under the paint.

What helps: folded or hemmed edges, sealed or capped edges, stainless fixings with isolating washers, and a canopy over the unit.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Standard builds: 0.5 mm pre-painted outside and 0.5 mm GI inside ([Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf)); the same, with 0.8, 1.0 or 1.2 mm on request ([Daikin India air-side catalogue](https://daikinindia.com/sites/default/files/Download%20Brochure/air_side_catalogue.pdf)); pre-painted GI outside, GI inside, 0.6–1.5 mm, with 304, 316 and aluminium as options, from a maker selling across the Gulf and India ([HNG AHU catalogue](https://hngair.com/wp-content/uploads/2025/02/AHU-CATALOGUE_Eurovent.pdf)); galvanised or stainless skins of 0.6–1.5 mm with primer, base and top coat in RAL 7035 ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf)). The 25 µm polyester: RC3, 360 h salt spray, Ruv3, "not recommended for distinctly marine environments" ([Tata Steel, Colorcoat PE 25](https://tatasteeluk.com/construction/products/coil-flat-sheet/prefinished-steel-cladding/colorcoat-pe25)). A premium hygienic AHU quotes a 0.7 mm pre-coated outer skin at 1000 h to ASTM B117 ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)).

</details>

**In one breath:** pre-painted GI is the standard outer skin; paint systems are graded by RC and Ruv classes, and a basic polyester is not for marine sites; salt-spray hours only compare coatings; outdoors, cut edges and screw holes rust first.

## Stainless steel: 304 and 316

Stainless steel resists corrosion because its chromium forms a thin, self-healing **passive film**. It needs no paint and cleans well. So it is the usual choice wherever a surface is wet or must stay hygienic. Two grades cover almost every AHU use:

- **304** (EN 1.4301): about 18 % chromium, 8 % nickel. Excellent indoors and in wet places without chlorides: drain pans, the inner skins of coil and humidifier sections.
- **316** (EN 1.4401/1.4404): adds **2 to 3 % molybdenum.** That greatly improves resistance to **[[pitting corrosion]]** by chlorides.

Chlorides come from sea spray, chlorine cleaners and pool air. They attack the passive film at weak points and drill small pits. On 304 near the sea this first shows as brown **tea staining**. Harmless at first, but a sign that 304 is at its limit. 316 is the real answer, and even 316 needs washing.

```ng-compare
id: ch04-304-vs-316
title: Stainless 304 vs 316 in AHUs
cols: 304 (1.4301) | 316 / 316L (1.4401 / 1.4404)
row: Alloying | about 18 % Cr, 8 % Ni | about 17 % Cr, 10–14 % Ni, 2–3 % Mo
row: Chlorides | pits and tea-stains near the sea | much better pitting resistance
row: Typical AHU use | drain pans, inner skins of wet and hygienic sections | coastal outer skins, pools, kitchens, chloride cleaning
row: Market position | the usual stainless option and standard in hygienic units | a further option, at higher cost
```

On the market, stainless is mostly **inside.** Hygienic AHUs pair a stainless inner skin and a 304 drain pan with a pre-painted outer skin. Some makers let you choose stainless or aluminium for each skin separately.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Compositions are the standard nominal grades. 316 and the sea: 316L is typically the minimum near the shore, and even 316 is not fully rust-proof ([Wikipedia, marine grade stainless](https://en.wikipedia.org/wiki/Marine_grade_stainless)). Hygienic units: 0.5 mm stainless inside (304 named for internal sheet metal) and a 304 drain pan ([Daikin D-AHU Hygienic 2024](https://www.daikinmea.com/content/dam/DameaWebsite/test/air-handling-units/D-AHU%20Hygienic%20Catalogue%202024.pdf)); Carrier and Acson describe their hygienic variants the same way ([Carrier 39HQM](https://www.carrier.com/commercial/en/sa/media/39HQM_tcm198-226381.pdf), [Acson CAT-AHU-2502](https://www.acson.com.my/wp-content/uploads/2025/06/CAT-AHU-2502.pdf)). Rosenberg offers 1.4301 or AlMg3 aluminium for either skin, galvanised 1.0 mm as standard ([Rosenberg Airbox F40](https://www.rosenberg-gmbh.com/app/uploads/2026/02/rosenberg_F40_AIRBOX_EN.pdf)).

</details>

**In one breath:** stainless resists corrosion through a self-healing chromium film; 304 suits wet, chloride-free places such as drain pans and inner skins; 316's molybdenum resists chloride pitting, so it goes near the sea, in pools and where chlorine cleaners are used.

## Mixing metals: galvanic corrosion

An AHU mixes metals: aluminium frames, steel skins, stainless screws, copper coils. When two different metals touch and water connects them, the less noble one corrodes faster. That is **[[galvanic corrosion]]**.

How fast depends on three things:

- how far apart the metals are in the galvanic series;
- how well the water conducts (salt makes it much worse);
- the **area ratio.** A small anode beside a large cathode corrodes fast, because all the current is focused on it.

So stainless screws in a big galvanised skin are usually acceptable: the small part is the noble one. A carbon-steel screw in a stainless or aluminium skin is not. Aluminium frames with stainless fixings in salt air need isolating washers or sleeves.

```ng-explain
id: ch04-explain-galvanic
prompt: In three lines, explain why stainless screws in a large galvanised panel are usually acceptable, but an aluminium rivet in a large stainless panel on a coastal roof is not.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The area-ratio rule is standard corrosion engineering: the corrosion current of a couple is set largely by the cathode's area, so it is concentrated on a small anode. Exact rates depend on the metals, the wetness and the salt; this is a rule for choosing, not a prediction.

</details>

**In one breath:** different metals in salty water form a cell; the less noble one corrodes, fastest when it is small and the noble one large; isolate aluminium from stainless outdoors, and keep the small part the noble one.

## Choosing skins by location

Put it together for each place an AHU sits. These are this book's recommendations from the reasoning above, not a code. The project specification governs.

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

Thicker skins add weight. Steel at 7850 kg/m³ gives 3.9 kg/m² at 0.5 mm, 6.3 at 0.8 mm and 7.9 at 1.0 mm. Stainless is about the same.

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

**In one breath:** classify the site, give every wet section a stainless inner skin, use 316 where chlorides meet water, choose the outer system for the exposure, and write each skin's grade, thickness, zinc mass and paint system into the specification.

## Site walk

Stand beside a rooftop AHU, ideally near the sea. Photos stay on your phone.

1. **Find a cut edge** on the outer skin, at a panel joint or an opening. Is it folded, sealed, or bare? Any rust?
2. **Look at five screw heads** on the sea-facing side. Are they stainless? Is there a streak below any of them?
3. **Look at the roof of the unit** near the duct connections. Any orange dots? Any metal filings?
4. **Open the coil section** (with permission). Is the inner skin GI or stainless? Is there white powder where it meets the drain pan?
5. **Find where two metals touch:** an aluminium frame and a stainless screw, a steel support and the base frame. Is there an isolating washer?

On a submittal, the same list becomes: each skin separately (material, grade, thickness, zinc mass), the paint system with its classes and test standard, and how edges and fixings are protected. Verify stainless by certificate, not by magnet: some stainless grades are magnetic, and 304 can become slightly magnetic after forming.

```ng-explain
id: ch04-explain-site
prompt: Two years after handover, rooftop FAHUs on a beach hotel show rust streaks running down from panel edges and screw heads; the panel faces look fine. In four lines, give the cause, how to confirm it, the repair, and what to specify next time.
lines: 4
```

**In one breath:** at a real unit, look at cut edges, screw heads, the unit roof, the wet inner skins and every place two metals meet; on paper, ask for each skin separately and verify stainless by certificate.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs about 800 m from a Gulf sea front. Here we follow their skins.

**1 · Tender: reading the specification.** The skin clause (our wording of a typical one) asks for *outer skin pre-painted galvanised steel suitable for a coastal environment; inner skin galvanised steel, SS304 in wet sections*. Three traps:

- "Suitable for a coastal environment" names no paint system, so it decides nothing. At 800 m the distance rule says C4; hot, humid Gulf nights push towards C5. Assume C5 until the site is measured. A basic polyester (RC3, not for marine sites) does not comply in spirit. Query the system or salt-spray class; price a marine-grade system, with 316 or aluminium as an alternative.
- "Wet sections" must be listed: coil, drain pan area, humidifier.
- Fixings are not mentioned at all. State A4 (316) stainless for every outdoor fixing.

**Why the paint carries the whole life.** Once the paint is gone, Z275 gives about 20 µm of zinc a face. At C5 rates of 4.2–8.4 µm a year that is

$$t \approx \dfrac{20}{8.4} \text{ to } \dfrac{20}{4.2} \approx 2.4 \text{ to } 4.8 \text{ years}$$

before red rust. So the tender answer is about the paint system and the edges, not the zinc.

**2 · Submittal.** The first submittal lists "A2 stainless fixings" for the roof units. A2 is 304. Ask for A4 on a coastal roof.

**3 · Factory.** Check mill certificates for the coil-section inner skins. Look at how the outer cut edges are sealed or folded. Here the maker's standard is bare, cut edges at the panel joints, under the frame cover strips.

**4 · Delivery and storage.** Rigging chains scratch the outer paint on two sections. Touch up with the maker's repair system the same day.

**5 · Installation.** The duct installer fixes flanges to the outer skin of FAHU-02 with carbon-steel self-drilling screws. The drilling leaves [[swarf]] on the unit roof. Nobody cleans it.

**6 · Start-up.** Nothing shows yet. This is the stage to photograph every unit face and edge, so the first-summer survey has a baseline.

**7 · First summer: the puzzle, solved.** Two causes, both decided before start-up:

- **The orange spots on FAHU-02** are the swarf. Iron filings lying on paint rust in the humid nights and stain it. The paint under them is fine. Brush and vacuum, then touch up any stain that has eaten into the coat. The carbon-steel flange screws are changed to A4.
- **The streaks on every unit** come from the A2 screws and the bare cut edges (stages 2 and 3). The zinc at each edge and hole is used up, and rust runs down the face. The paint between them never failed.

A third finding: white zinc corrosion where the GI inner skin meets the drain pan. That section was missing from the "wet sections" list at tender.

```ng-explain
id: ch04-explain-project
prompt: On paper, write the tender query and the compliance line you would raise against the clause "outer skin pre-painted GI suitable for a coastal environment" for a rooftop unit 800 m from the sea.
lines: 4
```

**In one breath:** a coastal clause that names no paint system, wet sections or fixings must be pinned down at tender; then check edges in the factory, touch up scratches the same day, and keep carbon-steel screws and swarf off the units: rust starts where the paint is not.
