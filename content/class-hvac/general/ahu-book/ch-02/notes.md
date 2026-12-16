# Ch 2 · Frame and casing performance: EN 1886 classes

The panels of an AHU need something to hold them, and something to keep the air in. This chapter covers that: the frame, the base frame, the doors and the gaskets. It also covers the European standard that tests a whole casing, **EN 1886**. When a specification says *D1, L1, F9, T2, TB2*, it is quoting that standard.

:::tip Three big ideas
1. **A casing leaks at its joints, not its panels.** Doors, gaskets, split joints and cable glands are where air, dust and water get through.
2. **Pressure pushes hard on big surfaces.** At 1000 Pa a door carries the weight of about 110 kg. That decides which way it opens and how stiff the casing must be.
3. **An EN 1886 class is a test result, not a promise.** Ask which edition, model box or real unit, and the measured value behind the letter.
:::

:::tip You need from earlier
- Pressure in pascals and in mm of water (Ch 0, *What a fan does*)
- Heat through a wall, and why a thermal bridge sweats (Ch 0, *Heat through a wall*)
- Which sections sit before the fan, under suction, and which after it (Ch 1, *The order of the sections, and why*)
- The hospital FAHUs and their sections (Ch 1, *Project file*)
:::

## The puzzle: dust behind new filters

First summer at the coastal hospital, just after the shamal weeks. A technician opens the coil section of FAHU-02. The face of the cooling coil is grey with fine dust.

The fine filters were changed six weeks ago. Their pressure gauge reads normal. But on the clean side of the filter bank, dark streaks run along the edges of the filter cells.

```ng-explain
id: ch02-guess
prompt: Before reading on, write your guess on paper. How does dust reach the coil when the filters are new and their pressure drop is normal? What do the streaks at the cell edges tell you?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a good filter is only as good as the seal round it; this chapter is about seals, joints and the tests that measure them.

## The frame: profiles, corners and frameless casings

A modular AHU is built like a cage. Straight **frame profiles** run along every edge of each section. **Corner pieces** join three profiles at each corner. The panels fill the faces.

Three builds are common:

- **Aluminium profiles.** Often split into an outer and an inner half by a nylon or polyamide **[[thermal break]]**. Light and straight. With the break, they give the best thermal bridging classes.
- **Galvanised steel profiles,** powder-painted. Stiff and cheap. Without a break, the profile is a straight path for heat.
- **Frameless casings.** The panels interlock and carry the load themselves. Fewer metal paths through the casing, but the panel edges must do the frame's work.

Corner pieces are cast aluminium, nylon or ABS plastic. On a coastal roof, every metal corner, screw and rivet must suit the skins (Ch 4). A carbon-steel rivet in an aluminium profile can rust within months.

```ng-explain
id: ch02-explain-frame
prompt: In three lines, compare an aluminium thermal-break frame with a painted galvanised-steel frame for a FAHU coil section in a humid plant room.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One maker's catalogue shows the steel build: a 1 mm galvanised profile (Z225 zinc coating), polyester powder-painted, with shock-proof ABS corners and a 2 mm painted galvanised base frame ([Carrier 39HQ catalogue, Alarko](https://www.carrier.com/commercial/en/kw/media/17.%20Alarko%2039HQ-en_86pages_apr23_tcm477-289083.pdf)). The rust warning is the usual galvanic rule: the less noble metal corrodes when two metals touch in salty, wet air (Ch 4).

</details>

**In one breath:** the frame is a cage of profiles joined at corner pieces; aluminium with a thermal break is best for heat, painted steel is stiff and cheap, frameless designs let the panels carry the load, and every metal part must suit the coast.

## The base frame and what stands on it

The unit sits on a **base frame**: galvanised steel channel, with lifting lugs at the split points. Its height looks like a detail. It decides whether the condensate trap fits under the drain.

A coil section under suction pulls on its drain. The trap must hold that suction back with a column of water (Ch 10). A pressure difference $\Delta p$ holds up a water column of height

$$h = \frac{\Delta p}{\rho_w g}$$

So 700 Pa of suction needs about 71 mm of water. The trap needs more than that, because water must also stand on the outlet side. A 100 mm base frame cannot fit it below the pan. The unit then needs a plinth or a curb, and that must be in the tender.

On the roof, the base frame must be **level** along its whole length. A frame that twists on an uneven curb racks the casing: it goes out of square. Doors stop closing, gaskets open, and drain pans tilt the wrong way.

```ng-numerical
id: ch02-num-trap
title: Water column for a suction section
question: A coil section runs at {{dp}} Pa below the plant room. How tall a water column does that suction hold up? (ρ = 1000 kg/m³, g = 9.81 m/s²)
var: dp | 300 | 1200 | 50
answer: dp/(1000*9.81)*1000
unit: mm
dp: 0
tol: 2
step: $h = \dfrac{\Delta p}{\rho g} = \dfrac{ {{dp}} }{1000 \times 9.81}$ m
step: $h =$ **{{dp/9.81:0}} mm** of water, before any margin
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

$h = 700 / (1000 \times 9.81) = 0.071$ m. The same catalogue offers base frames of 62, 100 and 160 mm, and says a unit on the 62 mm frame needs a separate base at least 100 mm high under it for the trap ([Carrier 39HQ catalogue, Alarko](https://www.carrier.com/commercial/en/kw/media/17.%20Alarko%2039HQ-en_86pages_apr23_tcm477-289083.pdf)). Taller frames and curbs are project options. Ch 10 sizes the trap itself.

</details>

**In one breath:** the base frame carries the unit and its lifting lugs; its height, plus any plinth, must leave room for a trap that holds back the section's pressure, about 10 mm of water per 100 Pa; level it on the roof or the casing racks.

## Access doors, hinges and handles

Every section that needs service has a door: filters, wheel, coil, fan, humidifier. A door is a panel that must open. So it is the casing's weakest point for leakage and for cold spots.

<figure class="fig" id="ch02-door">
<svg viewBox="0 0 360 215" role="img" aria-label="Front view of an AHU access door with hinges, handles, viewport and light, and a plan view showing an inward-opening door on a positive-pressure section" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="10" y="20" width="160" height="170"/>
<rect x="40" y="35" width="100" height="140" class="u"/>
<rect x="34" y="50" width="10" height="14" fill="currentColor"/>
<rect x="34" y="146" width="10" height="14" fill="currentColor"/>
<rect x="128" y="70" width="8" height="22" fill="currentColor"/>
<rect x="128" y="120" width="8" height="22" fill="currentColor"/>
<circle cx="90" cy="70" r="14"/>
<rect x="66" y="124" width="22" height="10" stroke-dasharray="3 2"/>
<path d="M40,175 H140" stroke="#E0B400" stroke-width="3"/>
<path d="M190,100 H240 M300,100 H350" stroke-width="3"/>
<path d="M240,100 L282,138" stroke-width="3" class="u"/>
<path d="M300,100 A60,60 0 0 1 282,138" stroke-dasharray="3 3"/>
<path d="M330,160 V118 M325,126 L330,118 L335,126 M215,160 V118 M210,126 L215,118 L220,126"/>
<g fill="currentColor" stroke="none">
<text x="60" y="206">Front view</text>
<text x="240" y="206">Plan view</text>
<text x="200" y="40">Outside (plant room)</text>
<text x="196" y="184">Inside: +800 Pa</text>
</g>
</svg>
<figcaption>Left: an access door with two hinges, two handles, a viewport, an inside light (dashed) and the gasket (yellow). Right: on a positive-pressure section, a door that opens inward is pressed shut by the air.</figcaption>
</figure>

```ng-figure
id: ch02-door-parts
title: Label the access door
svg: ref: notes#ch02-door
caption: Tap each pin; then cover the labels and name each part, and say which way the door should open.
part: 40, 57 | Hinge | Lift-off or fixed; stainless or nylon on coastal units.
part: 132, 81 | Handle | Lever or lockable; at least two on a tall door so it seals along its length.
part: 90, 70 | Viewport | Toughened or double glass to see the filter or fan without opening.
part: 77, 129 | Inside light | Lets you inspect through the viewport; sealed fitting, switched outside.
part: 112, 175 | Door gasket | EPDM or silicone; it sets the door's leakage and wears first.
part: 265, 122 | Inward-opening door | Pressure behind it pushes it shut; outward-opening doors here need a safety catch.
```

**Which way should a door open?** The pressure difference pushes on the whole door. A door of 0.6 × 1.8 m on a section at 1000 Pa carries

$$F = \Delta p \, A = 1000 \times 1.08 \approx 1080 \text{ N}$$

That is the weight of about 110 kg. Suppose that door is after the fan, on positive pressure, and opens **outward**. Release the handle and the air throws it open at whoever is standing there.

So the rule is simple:

- On **positive-pressure** sections (after the fan), doors open **inward**, or carry a two-stage safety catch.
- On **suction** sections (before the fan), doors open **outward**, so the suction pulls them shut.
- **Fan section** doors get a guard or an interlock, so nobody can reach a running impeller.

Other door details to read on the submittal: hinge material (stainless or nylon on a coast), two or more handles on tall doors, lockable handles where the public can reach, viewports and lights for filter and fan sections. And the door's own thermal bridging: a door is usually the worst cold spot on the casing.

```ng-numerical
id: ch02-num-door
title: Force on an access door
question: A door {{w}} m wide and {{ht}} m high closes a section at {{dp}} Pa. Find the force the air puts on it.
var: w | 0.4 | 0.8 | 0.1
var: ht | 0.8 | 2.0 | 0.1
var: dp | 300 | 1500 | 100
answer: dp*w*ht
unit: N
dp: 0
tol: 2
step: $A = {{w}} \times {{ht}} = {{w*ht:2}}$ m²
step: $F = {{dp}} \times {{w*ht:2}} =$ **{{dp*w*ht:0}} N**
```

```ng-mnemonic
id: ch02-door-rule
title: Which way does the door open?
trick: **PI-SO**: **P**ositive opens **I**n, **S**uction opens **O**ut
meaning: After the fan (positive pressure) the door opens inward, so the air holds it shut.
meaning: Before the fan (suction) the door opens outward, so the suction pulls it shut.
prompt: On a positive-pressure section, should the access door open inward or outward?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The force is our own computation: $1000 \times 0.6 \times 1.8 = 1080$ N, and $1080 / 9.81 \approx 110$ kg. The opening rule is our reasoning from that force. EN 1886 classes the casing, not the door direction; the specification or the maker sets it, so write it in the compliance line.

</details>

**In one breath:** doors are the casing's weak points; at 1000 Pa a full-height door carries about a kilonewton, so positive-pressure doors open inward or have a safety catch, suction doors open outward, and fan doors get guards or interlocks.

## Gaskets: where the leaks live

Every joint in the casing is sealed by a gasket: panel to frame, door to frame, section to section, and every pipe and cable through a panel. Three materials are common:

- **EPDM** rubber, solid or sponge. The general choice. Stands up to ozone, sunlight and water.
- **Silicone.** For hygienic units and higher temperatures. Easier to clean, and dearer.
- **PVC or PE foam tape.** Cheap, for section joints. It stays flat once squashed, and hardens in sun and heat.

A gasket seals only while it is squeezed. Over the years it takes a **[[compression set]]**: it stays flat when the load comes off, and the joint opens. Doors are opened and shut, so their gaskets wear first. On roofs, sun and heat age foam tape fastest.

So a casing's leakage class, measured when new, is its best day. Door gaskets belong on the maintenance list.

```ng-explain
id: ch02-explain-gasket
prompt: In three lines, explain why a casing that tested L1 when new may leak much more after three Gulf summers, and where you would look first.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The material notes are general rubber properties: EPDM is known for ozone and weather resistance, silicone for a wide temperature range. Compression set is a standard rubber property, tested for example under ISO 815. We give no lifetime in years: it depends on the compound, the squeeze and the sun, so ask the maker.

</details>

**In one breath:** every joint is a gasket; EPDM is the general choice, silicone the hygienic one, foam tape the cheap one; gaskets seal only while squeezed and take a set, so doors and sun-exposed joints leak first.

## EN 1886: how a casing is tested

[[EN 1886]] is the European standard for the mechanical performance of AHU casings. It sets test methods and classes for five things:

- **D:** casing strength (how far it bends under pressure);
- **L:** air leaking through the casing;
- **F:** air bypassing the filter;
- **T** (from 2025, **U**): heat through the casing;
- **TB:** thermal bridging, the coldest spot.

It covers sound insulation too.

The latest edition is **EN 1886:2025**. It replaced the 2007 edition. Leakage is now tested at ±400 Pa, and new heat classes **U1 to U3** replace the old T1 to T5.

Tests run on a **[[model box]]**: a casing of set size, built with the range's panels, frame and door. That lets ranges be compared. Some classes can also be measured on a **real unit**. A real unit has more doors, joints and pipe and cable penetrations, so its results can differ. Data sheets often mark which one a class came from: (M) or (R).

```ng-fill
id: ch02-fill-classes
title: What each EN 1886 letter measures
cols: Letter | Measures
row: D | [[deflection of the casing under pressure]]
row: L | [[air leaking through the casing]]
row: F | [[air bypassing the filter]]
row: T (2025: U) | [[heat through the casing]]
row: TB | [[the coldest spot: thermal bridging]]
```

```ng-mnemonic
id: ch02-en1886-letters
title: The EN 1886 letters
trick: **D**on't **L**et **F**ans **T**urn **T**o **B**ent
meaning: **D** strength, **L** leakage, **F** filter bypass, **T** (now U) heat, **TB** thermal bridging.
prompt: Name the five casing classes of EN 1886.
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The 2025 changes are from the CEN foreword as summarised by iTeh: leakage at ±400 Pa, strength by declared pressure classes, a blanking plate for the bypass test, U1–U3 in place of T1–T5 ([EN 1886:2025 summary, iTeh](https://standards.iteh.ai/catalog/standards/sist/e8e31ccf-5b48-4b12-b93e-cd7561216aae/sist-en-1886-2025)). Model box and real unit: [Swegon on casing classes](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate). Third-party programmes such as Eurovent's test the model box of a range and publish the results.

</details>

**In one breath:** EN 1886 tests strength, leakage, filter bypass, heat and thermal bridging, on a model box (M) or a real unit (R); the 2025 edition moved to U1–U3 and a ±400 Pa leakage test, so always ask which edition a certificate follows.

## Casing strength: the D classes

The strength test puts the casing under pressure and measures how far it bows, in millimetres per metre of span. The classes:

- **D1:** up to 4 mm/m;
- **D2:** up to 10 mm/m;
- **D3:** more than 10 mm/m.

Why it matters: a panel that bows opens its gaskets (leakage), cracks its sealant, and drums when the fan runs.

The physics is beam bending. For a panel strip loaded evenly by pressure $p$ over a span $L$, the bow at mid-span is

$$\delta = \frac{5\,p\,L^4}{384\,EI}$$

where $EI$ is the panel's bending stiffness. The span is raised to the **fourth power**. So deflection per metre grows with the **cube** of the span.

Take a panel that bows 3 mm over 1.0 m: 3 mm/m, D1. Over 1.5 m it bows about $3 \times 1.5^4 \approx 15$ mm. That is about 10 mm/m: D2 at best. So large sections need posts, deeper panels or thicker skins. A D1 certificate from a small model box does not prove a 2.2 m-high wheel section.

```ng-numerical
id: ch02-num-span
title: Deflection grows with span
question: A panel bows {{d1}} mm over a span of 1.0 m at 1000 Pa. Estimate the deflection over a span of {{L}} m, same panel and pressure, and the deflection per metre.
var: d1 | 2.0 | 4.0 | 0.5
var: L | 1.2 | 2.0 | 0.1
let: d = d1*L^4
answer: d/L
unit: mm/m
dp: 1
tol: 2
step: $\delta \propto L^4$: $\delta = {{d1}} \times {{L}}^4 = {{d:1}}$ mm
step: Per metre: ${{d:1}} / {{L}} =$ **{{d/L:1}} mm/m**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

D-class limits as stated by [Swegon](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate): D1 under 4 mm/m, D2 up to 10 mm/m, D3 above. In the 2007 edition the test pressure was 1000 Pa; the 2025 edition tests at declared pressure classes (iTeh summary, above). The $5pL^4/384EI$ formula is the textbook result for a simply supported beam under an even load; a real panel is held on four edges, so treat the scaling as a guide, not a prediction.

</details>

**In one breath:** D classes cap how far the casing bows (D1 up to 4 mm/m, D2 up to 10); bow grows with the fourth power of span, so big sections need posts or deeper panels, and a small model box's D1 says little about a tall section.

## Leakage and filter bypass: L and F classes

**Casing leakage** is measured in litres per second per square metre of casing. Under the 2007 edition, at −400 Pa:

- **L1:** 0.15 L/s·m²;
- **L2:** 0.44 L/s·m²;
- **L3:** 1.32 L/s·m².

The project casing is about 115 m². At L2 it leaks about 50 L/s: under 1 % of 5.5 m³/s. Small in volume. But *where* it leaks matters. On the suction side, it pulls hot, humid, dusty roof air in, after the filters. On the positive side, it pushes cooled air out.

**[[Filter bypass|filter-bypass]]** is air that slips round the filter: through gaps between cells, frames and seals. It is given as a share of the airflow. The finer the filter, the less bypass is allowed: about 0.5 % for F9, 2 % for F7.

The reason is simple. Say a fraction $k$ goes round a filter of efficiency $\eta$. Then

:::formula Effective efficiency with bypass
$\eta_{eff} = (1 - k)\,\eta$

What gets through is $1 - \eta_{eff}$. Slip: treating a few per cent bypass as harmless on a fine filter.
:::

A 90 % filter with no bypass lets 10 % of the dust through. With 2 % bypass, 11.8 %. With 6 % bypass, 15.4 %: half as much dust again. In a Gulf sandstorm, that extra dust lands on the coil.

```ng-numerical
id: ch02-num-bypass
title: Filter bypass and what gets through
question: A filter of efficiency {{eta}} % sits in a frame with {{k}} % bypass. Find the effective efficiency.
var: eta | 60 | 95 | 5
var: k | 0.5 | 6 | 0.5
answer: (1 - k/100)*eta
unit: %
dp: 1
tol: 1
step: $\eta_{eff} = (1 - {{k}}/100) \times {{eta}}$
step: $\eta_{eff} =$ **{{(1 - k/100)*eta:1}} %**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

L1–L3 values (and 0.22, 0.63, 1.90 L/s·m² at +700 Pa) are the 2007 edition's figures, as summarised in a [GCC maker's guide](https://klimarc.com/blog/decoding-eurovent-en-1886-ahu-classes.html), a marketing page; the 2025 edition tests at ±400 Pa. Bypass: [Swegon](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate) gives F9 below 0.54 % and F7 up to 2 % of nominal flow. Our arithmetic: $115 \times 0.44 \approx 50$ L/s; $0.98 \times 0.90 = 0.882$; $0.94 \times 0.90 = 0.846$.

</details>

**In one breath:** L classes cap casing leakage per m², and leaks on the suction side bring dirty, humid air in after the filters; F classes cap filter bypass (about 0.5 % for F9), because $\eta_{eff} = (1-k)\eta$ and a few per cent bypass spoils a fine filter.

## Heat and cold spots: T, U and TB classes

Ch 3 works through heat and cold spots in detail. Two points belong here.

**First, the new U classes are broader.** The 2007 T classes were T1 up to 0.5 W/m²K, T2 up to 1.0, T3 up to 1.4, and so on. One maker's summary of the 2025 classes gives U1 as "up to 1 W/m²K". If so, a casing that was T1 and one that was T2 can both be U1. A U class alone no longer tells you whether you have 0.4 or 0.9 W/m²K. Ask for the **measured value**, not just the class.

**Second, TB has not changed in idea.** It rates the coldest outside spot, usually at a door or a corner. That spot decides whether the casing sweats on a humid night (Ch 0, *Heat through a wall*).

```ng-explain
id: ch02-explain-tu
prompt: A specification asks for "T2 to EN 1886"; the maker's certificate, under EN 1886:2025, says U1. In three lines, say whether it complies and what you would ask for.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

T1–T5 limits are from the 2007 edition (T1 ≤ 0.5, T2 ≤ 1.0, T3 ≤ 1.4, T4 ≤ 2.0 W/m²K, T5 no limit). The U-class wording is from [Swegon](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate): U1 up to 1 W/m²K, U3 above 1.8 W/m²K. We have not read the 2025 text itself, which is why the line above says "if so".

</details>

**In one breath:** the 2025 U classes are broader than the old T classes, so ask for the measured casing U and the certified thermal bridging factor, not just the letters.

## Site walk

Stand beside any AHU or FAHU. Photos stay on your phone.

1. **Find a frame profile** at a corner. Aluminium or painted steel? Is there a plastic strip (a thermal break) between inside and outside?
2. **Open a door** on each side of the fan. Which way does each open? Is there a safety catch on the one after the fan?
3. **Press a door gasket** with your thumb. Does it spring back, or stay flat and hard?
4. **Find the filter bank** and look at the clean side. Are there dark streaks at the cell edges? Is every cell sealed and clamped?
5. **Find the base frame** and the trap. Is the frame level? Is the trap taller than the pan's drain height allows?

```ng-explain
id: ch02-explain-walk
prompt: After your walk, write on paper the weakest joint you found on that casing, and what you would check or replace first.
lines: 3
```

**In one breath:** at a real unit, look at the frame, the door directions, the gaskets, the clean side of the filters and the base frame: that is where a casing shows its age.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, about 800 m from the sea, casing about 12 × 2.2 × 2.2 m (about 115 m²). Here we follow the casing as a whole.

**1 · Tender: reading the specification.** The casing clause (our wording of a typical one) says: *casing to EN 1886, D1, L1, F9, T2, TB2, Eurovent certified; all doors hinged, with viewports and lights*. Four traps:

- It does not say **model box or real unit**. L1 on a model box is common. L1 on a real two-deck unit, with a wheel, many doors and pipe penetrations, is much harder. Query it, and price a real-unit test separately if asked.
- It quotes 2007 classes (T2), while the maker's certificate may be in 2025 classes (U1). State both in the compliance line, with the measured U.
- "All doors hinged" does not say which way they open. Doors after the fan are on positive pressure: state *inward opening or with safety catch*.
- F9 is a bypass class for the maker's own filter frame **with the maker's filters and seals**. Write the filter cell size and gasket into the O&M manual, so later replacements match.

**2 · Submittal.** The consultant asks for the Eurovent certificate. It covers the maker's range with 50 mm panels; the offer is 50 mm, so it applies. But the 2.2 m wheel section is taller than the certified range. The submittal says so and shows how that section is stiffened (D class).

**3 · Factory.** The consultant witnesses a leakage test on FAHU-01 at −400 Pa. L1 allows $0.15 \times 115 \approx 17$ L/s. The unit leaks 26 L/s. A smoke test finds the leaks at the wheel section's split joint and at two cable glands. They are resealed; the retest gives 15 L/s. A real-unit test finds what a model box never will.

**4 · Delivery and storage.** A forklift bends one base frame at a lifting point. A bent base frame racks the section. It is straightened or replaced before lifting, not shimmed on the roof.

**5 · Installation.** The roof curb is 15 mm out of level over 12 m. Bolted down like that, two coil-section doors would not close and seal. The base frame is shimmed level along its length. Sections are joined with new gaskets, and the bolts drawn up evenly.

**6 · Start-up.** A technician unlatches a door just after the fan. It opens outward, with a single-stage latch, and swings open hard. Every positive-pressure door gets a two-stage safety catch. The fan door gets an isolator and a warning label.

**7 · First summer: the puzzle, solved.** At the first filter change after handover, FAHU-02 got fine-filter cells from a local supplier. Same nominal size, but a few millimetres smaller, and with no gasket. The frame's clamps were made to press on a gasketed cell. So air went round every cell. The dark streaks at the edges are the dust that air carried.

How much does it matter? If about 5 % of the air goes round a 90 % filter, $\eta_{eff} = 0.95 \times 0.90 = 0.855$. What gets through rises from 10 % to 14.5 %: nearly half as much dust again. That is a guess at the bypass, not a measurement. The pressure gauge cannot see it: air going round the filter makes the pressure drop *lower*, not higher.

The fix: cells to the maker's frame size, with gaskets, clamped and checked with a torch from the clean side. The coil is cleaned. The filter specification goes into the O&M manual, as the tender line said it should.

```ng-explain
id: ch02-explain-project
prompt: On paper, write the compliance line you would put against this project's casing clause (EN 1886 D1, L1, F9, T2, TB2, Eurovent; hinged doors), covering model box vs real unit, the 2025 classes, the door opening direction and replacement filters.
lines: 5
```

**In one breath:** a casing clause must say model box or real unit, which edition, which way doors open, and which filters keep the F class; a real-unit leak test finds the joints a model box hides, and the dusty coil came from filter cells that did not seal.
