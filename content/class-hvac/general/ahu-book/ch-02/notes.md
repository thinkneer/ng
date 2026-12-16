# Ch 2 · Frame and casing performance: EN 1886 classes

Ch 3 and Ch 4 take the panel apart. This chapter is about everything that holds the panels together and keeps the air in: the frame and its corners, the base frame the unit stands on, the access doors and their gaskets, and the European standard that measures how well a whole casing does its job, **EN 1886**. When a specification says *D1, L1, F9, T2, TB2*, it is quoting EN 1886, and most arguments at tender and at the factory test are about what those letters really promise.

:::tip You need from earlier
- Pressure as force per area, and a column of water as a pressure (HVAC Mastery Ch 5)
- Beam bending and why stiffness depends on depth (Ch 3 of this book, sandwich panels)
- Fan pressure: suction before the fan, positive pressure after it (HVAC Mastery Ch 28)
- The thermal bridging factor $k_b$ and sweating (Ch 3 of this book)
:::

## The frame: profiles, corners and frameless casings

A modular AHU is built like a cage. Straight **frame profiles** run along every edge of each section, **corner pieces** join three profiles at each corner, and the panels fill the faces. Three builds are common:

- **Extruded aluminium profiles**, often with a nylon or polyamide **[[thermal break]]** splitting the profile into an outer and an inner half (Ch 3). Light, straight, and with the break they give the best TB classes.
- **Galvanised steel profiles**, powder-painted. One maker's catalogue, for example, lists a 1 mm galvanised profile (Z225) with ABS plastic corners and a 2 mm galvanised base frame ([Carrier 39HQ catalogue, Alarko](https://www.carrier.com/commercial/en/kw/media/17.%20Alarko%2039HQ-en_86pages_apr23_tcm477-289083.pdf)). Stiff and cheap; without a break the profile is a straight heat path.
- **Frameless** casings, where the panels themselves interlock and carry the load. Fewer metal paths through the casing, but the panel edges must do the frame's work.

Corner pieces are cast aluminium, nylon or ABS. On a coastal roof, check that every metal corner, screw and rivet is compatible with the skins (Ch 4): a carbon-steel rivet in an aluminium profile rusts within months.

```ng-explain
id: ch02-explain-frame
prompt: In three lines, compare an aluminium thermal-break frame with a painted galvanised-steel frame for a FAHU coil section in a humid plant room.
lines: 3
```

**In one breath:** the frame is a cage of profiles joined at corner pieces; aluminium with a thermal break gives the best thermal performance, painted steel is stiff and cheap, frameless designs let the panels carry the load, and every metal part must suit the site's corrosion class.

## The base frame and what stands on it

The unit sits on a **base frame**: galvanised steel channel or a welded section, with lifting lugs at the split points. Its height looks like a detail, but it decides whether the condensate trap fits under the drain connection.

The drain of a coil section under suction must hold back the fan's suction with a column of water (Ch 10). A pressure difference $\Delta p$ holds up a water column of height

$$h = \frac{\Delta p}{\rho_w g}$$

so 700 Pa of suction needs about 71 mm of water, **plus** a margin for the water that must stand on the outlet side. A 100 mm base frame cannot fit that trap below the pan: the unit then needs a plinth or a curb, and that must be in the tender. Base frame heights of about 60 to 160 mm are offered in one catalogue (Carrier 39HQ, above); taller frames and curbs are project options.

On the roof, the base frame must be **level** along its whole length. A frame that twists on an uneven curb racks the casing: doors stop closing, gaskets open, and drain pans tilt the wrong way.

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

**In one breath:** the base frame carries the unit and its lifting lugs, and its height (plus any plinth) must leave room for a trap that holds back the section's pressure, about 10 mm of water per 100 Pa; level it on the roof or the casing racks.

## Access doors, hinges and handles

Every section that needs service has a door: filters, wheel, coil, fan, humidifier. A door is a panel that must open, so it is the casing's weakest point for leakage and thermal bridging.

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

**Which way should a door open?** The pressure difference across a door pushes on its whole area. A door of 0.6 × 1.8 m on a section at 1000 Pa carries

$$F = \Delta p \, A = 1000 \times 1.08 \approx 1080 \text{ N}$$

the weight of about 110 kg. If that door opens **outward** on a positive-pressure section (after the fan), releasing the handle lets the air throw it open at whoever is standing there. So the rule is: on positive-pressure sections, doors open **inward**, or carry a two-stage safety catch; on suction sections, doors open **outward**, so the suction pulls them shut. Doors into the fan section get a guard or an interlock so nobody can reach a running impeller.

Other door details to read on the submittal: the hinge material (stainless or nylon on a coast), the number of handles (two or more on tall doors), lockable handles where the public can reach the unit, viewports and lights for filter and fan sections, and the door's own TB and leakage, because a door is usually the worst thermal bridge on the casing.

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

**In one breath:** doors are the casing's weak points; at 1000 Pa a full-height door carries about a kilonewton, so positive-pressure doors open inward or have a safety catch, suction doors open outward, and fan doors get guards or interlocks.

## Gaskets: where the leaks live

Every joint in the casing (panel to frame, door to frame, section to section, pipe and cable through a panel) is sealed by a gasket. Common materials:

- **EPDM** rubber, solid or sponge: the general choice; good with ozone, UV and water.
- **Silicone**: hygienic units and higher temperatures; easier to clean, dearer.
- **PVC or PE foam tape**: cheap section joints; compresses for good and hardens with sun and heat.

A gasket seals only while it is squeezed. Over the years it takes a **compression set** (it stays flat when released) and the joint opens. Doors, which are opened and shut, wear their gaskets first. On roofs, sun and heat age foam tapes fastest. That is why the casing's leakage class from a new test box is a best case, and why door gaskets belong on the maintenance list.

```ng-explain
id: ch02-explain-gasket
prompt: In three lines, explain why a casing that tested L1 when new may leak much more after three Gulf summers, and where you would look first.
lines: 3
```

**In one breath:** every joint is a gasket; EPDM is the general choice, silicone the hygienic one, foam tape the cheap one; gaskets seal only while squeezed and take a compression set, so doors and sun-exposed joints leak first.

## EN 1886: how a casing is tested

[[EN 1886]] is the European standard for the mechanical performance of AHU casings. It sets the test methods and the classes for **casing strength (D)**, **casing air leakage (L)**, **filter bypass leakage (F)**, **thermal transmittance (T, now U)** and **thermal bridging (TB)**, and it also covers acoustic insulation. The latest edition, **EN 1886:2025**, replaced the 2007 edition; the CEN foreword lists the main changes: leakage now tested at ±400 Pa, mechanical strength by declared pressure classes, a blanking plate for the bypass test, and new thermal classes **U1 to U3** replacing T1 to T5 ([EN 1886:2025 summary, iTeh](https://standards.iteh.ai/catalog/standards/sist/e8e31ccf-5b48-4b12-b93e-cd7561216aae/sist-en-1886-2025)).

Tests are run on a **[[model box]]**, a standard-sized casing built with the range's panels, frame and door, so that ranges can be compared; some classes can also be measured on a **real unit**. A real unit has more doors, joints and penetrations, so its results can differ ([Swegon on casing classes](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate)). Data sheets often mark which one a class came from, (M) or (R). Third-party certification programmes such as Eurovent's test the model box of a range and publish the results.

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

**In one breath:** EN 1886 tests a casing for strength, leakage, filter bypass, heat transfer and thermal bridging, on a model box (M) or a real unit (R); the 2025 edition changed the thermal classes to U1–U3 and the leakage test to ±400 Pa, so always ask which edition a certificate follows.

## Casing strength: the D classes

The strength test loads the casing with pressure and measures how far the panels and frame bow, as **relative deflection** in millimetres per metre of span. The classes, at 1000 Pa positive and negative: **D1 ≤ 4 mm/m, D2 ≤ 10 mm/m, D3 above 10 mm/m**; a separate test at the maximum declared pressure checks that nothing stays bent ([Swegon](https://blog.swegon.com/en/why-the-casing-of-air-handling-units-is-critical-for-a-healthy-indoor-climate)). Why it matters: a panel that bows opens its gaskets (leakage), cracks its sealant, and drums with the fan.

The physics is beam bending. For a uniformly loaded span, the mid-span deflection is

$$\delta = \frac{5\,p\,L^4}{384\,EI}$$

per unit width, so at the same pressure and panel the deflection grows with the **fourth power** of the span, and deflection per metre with the **cube**. A panel that bows 3 mm over a 1.0 m span (3 mm/m, D1) bows about $3 \times 1.5^4 \approx 15$ mm over 1.5 m, about 10 mm/m: D2 at best. That is why large sections need intermediate posts, deeper panels or thicker skins, and why a D1 certificate from a small model box does not prove a 2.2 m-high wheel section.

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

**In one breath:** D classes cap relative deflection at 1000 Pa (D1 ≤ 4, D2 ≤ 10 mm/m); deflection grows with the fourth power of span, so big sections need posts or deeper panels, and a small model box's D1 says little about a tall section.

## Leakage and filter bypass: L and F classes

**Casing leakage** (Ch 3 did the load it causes) is measured in litres per second per square metre of casing. Under the 2007 edition: L1 0.15, L2 0.44, L3 1.32 L/s·m² at −400 Pa, and 0.22, 0.63, 1.90 at +700 Pa (as summarised in a [GCC maker's guide](https://klimarc.com/blog/decoding-eurovent-en-1886-ahu-classes.html), a marketing page, so check the standard); the 2025 edition tests at ±400 Pa. On the project casing of about 115 m², L2 is about 50 L/s, under 1 % of 5.5 m³/s. Small in volume, but *where* it leaks matters: on the suction side it pulls hot, humid, dusty air in after the filters; on the positive side it pushes cooled air out.

**Filter bypass** is air that slips around the filter through gaps in its frame and seals, as a percentage of the airflow. The finer the filter, the less bypass the casing may allow: for F9 about 0.5 %, F8 1 %, F7 2 % (Swegon, above). The reason is simple arithmetic. If a fraction $k$ bypasses a filter of efficiency $\eta$, the effective efficiency is

:::formula Effective efficiency with bypass
$\eta_{eff} = (1 - k)\,\eta$

The penetration (what gets through) is $1 - \eta_{eff}$. Slip: treating a few per cent bypass as harmless on a fine filter.
:::

A 90 % filter with 2 % bypass passes 11.8 % of the dust instead of 10 %; with 6 % bypass it passes 15.4 %, half as much dust again. In a Gulf sandstorm that difference reaches the coil and the rooms.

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

**In one breath:** L classes cap casing leakage per m² (L1 0.15 L/s·m² at −400 Pa), and leaks on the suction side bring dirty, humid air in after the filters; F classes cap filter bypass (F9 about 0.5 %), because $\eta_{eff} = (1-k)\eta$ and a few per cent bypass ruins a fine filter.

## Heat and cold spots: T, U and TB classes

Ch 3 worked through the T and TB classes. Two points belong here. First, the 2007 T classes (T1 ≤ 0.5, T2 ≤ 1.0, T3 ≤ 1.4 W/m²K, and so on) and the 2025 U classes do not map one to one. One maker's summary gives U1 as "up to 1 W/m²K" and U3 as above 1.8 (Swegon, above): if that holds, a casing that was T1 and one that was T2 can both be U1, so a U class alone no longer tells you whether you have 0.4 or 0.9 W/m²K. Ask for the **measured value**, not just the class. Second, TB is unchanged in idea: the coldest outside spot, usually at a door or a corner, decides whether the casing sweats (Ch 3).

```ng-explain
id: ch02-explain-tu
prompt: A specification asks for "T2 to EN 1886"; the maker's certificate, under EN 1886:2025, says U1. In three lines, say whether it complies and what you would ask for.
lines: 3
```

**In one breath:** the 2025 U classes are broader than the old T classes, so ask for the measured casing U and the certified $k_b$, not just the letters.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, about 800 m from the sea, casing about 12 × 2.2 × 2.2 m (about 115 m²). Here we follow the casing as a whole.

**1 · Tender: reading the specification.** The casing clause (our wording of a typical one) says: *casing to EN 1886, D1, L1, F9, T2, TB2, Eurovent certified; all doors hinged, with viewports and lights*. Four traps:

- It does not say **model box or real unit**. L1 on a model box is common; L1 on a real two-deck unit with a wheel, many doors and pipe penetrations is much harder. Query it; price the real-unit test separately if asked.
- It quotes 2007 classes (T2) while the maker's latest certificate may be in 2025 classes (U1). State both in the compliance line, with the measured U.
- "All doors hinged" does not say which way they open. The doors after the fan are on positive pressure: state *inward opening or with safety catch*.
- D1 is certified on the model box; the 2.2 m wheel section is taller than the box. Say how that section is stiffened.

**2 · Submittal.** The consultant asks for the Eurovent certificate. It is for the maker's range with 50 mm panels; the offer is 50 mm, so it applies, but the wheel section is a "special" outside the certified range. The submittal must say so and show how that section is built.

**3 · Factory.** The consultant witnesses a leakage test on FAHU-01 at −400 Pa. L1 allows $0.15 \times 115 \approx 17$ L/s. The unit leaks 26 L/s. A smoke test finds the leaks at the wheel section's split joint and at two cable glands. They are resealed and the unit retests at 15 L/s. A real-unit test finds what a model box never will.

**4 · Delivery and storage.** One base frame is bent by a forklift at a lifting point. A bent base frame racks the section; it is straightened or replaced before lifting, not shimmed on the roof.

**5 · Installation.** The roof curb is out of level by 15 mm over 12 m. Bolted down like that, two doors on the coil section will not close and seal. Shim the base frame level along its length, then join the sections with new section gaskets and draw the bolts up evenly.

**6 · Start-up.** During commissioning a technician unlatches a door just after the fan; it is an outward-opening door with a single-stage latch and it swings open hard. Every positive-pressure door gets a two-stage safety catch, and the fan section door an isolator and a warning label.

**7 · First summer.** In the humid nights, water runs down from the edges of the coil-section doors, not from the panels. Doors are the worst thermal bridges (Ch 3), and their gaskets have already taken a set in the sun. Replace the gaskets, check the door $k_b$ on the certificate, and add door seals to the planned maintenance.

```ng-explain
id: ch02-explain-project
prompt: On paper, write the compliance line you would put against this project's casing clause (EN 1886 D1, L1, F9, T2, TB2, Eurovent; hinged doors), covering model box vs real unit, the 2025 classes and the door opening direction.
lines: 5
```

**In one breath:** a casing clause must say model box or real unit, which edition, and which way doors open; a real-unit leakage test finds the split joints and glands a model box hides; level the base frame before joining sections, put safety catches on positive-pressure doors, and expect door edges and gaskets to fail first.
