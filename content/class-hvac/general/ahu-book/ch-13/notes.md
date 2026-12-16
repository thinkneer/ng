# Ch 13 · Fire and smoke dampers at the unit

The air path ends where the duct leaves the unit and passes through the building. Each time a duct crosses a fire-rated wall or slab, it makes a hole in that fire separation. The hole must close itself in a fire. That is the **fire damper's** job. **Smoke dampers** and **duct smoke detectors** act on smoke, long before the heat arrives. These parts are small and cheap next to the unit. Codes and approvals decide them, not comfort.

:::tip Three big ideas
1. **Heat closes a fire damper; a signal moves a smoke damper.** One needs no power. The other needs power, a signal and a test.
2. **The rating lives in the wall.** A fire damper is rated as tested: in the line of the separation, in its sleeve, with its gap and seal.
3. **A smoke detector sees particles, not fire.** Put it where it sees smoke from the unit, not the dust of the desert.
:::

:::tip You need from earlier
- Damper blades, actuators and end switches (Ch 6, *Actuators, spring return and end switches*)
- Who decides fire ratings (Ch 3, *Fire: who decides, and what to ask for*)
- Sand in the outdoor air (Ch 5, *What an intake has to do*)
- Velocity from flow and area (Ch 0, *What a fan does*)
:::

## The puzzle: the FAHU that stopped in the sandstorm

First summer at the coastal hospital. A shamal blows for two days. The air is thick with dust. FAHU-02 shuts down three times on "duct smoke". There is no fire. Each time the fire team checks, resets it, and it runs again. The other three FAHUs, in the same storm, never trip.

```ng-explain
id: ch13-guess
prompt: Before reading on, write your guess on paper. Why would one FAHU's smoke detector trip in a dust storm when the other three do not?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a smoke detector that trips without a fire is telling you something about where it sits; this chapter shows what.

## Fire dampers, part by part

A **[[fire damper]]** is a shutter held open by a heat-sensitive **[[fusible link]]**. In a fire, hot gas melts the link. Springs (or gravity) close the curtain or blades across the duct. It needs no power and no signal. That is its strength.

<figure class="fig" id="ch13-fd">
<svg viewBox="0 0 360 210" role="img" aria-label="Section of a curtain fire damper in a sleeve through a fire-rated slab, with fusible link, folded curtain, retaining angles and access door" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="85" width="320" height="40" fill="currentColor" fill-opacity="0.12" stroke="none"/>
<path d="M20,85 H120 M240,85 H340 M20,125 H120 M240,125 H340"/>
<path d="M120,40 V170 M240,40 V170" stroke-width="2"/>
<rect x="130" y="40" width="100" height="18" class="u"/>
<path d="M135,44 H225 M135,49 H225 M135,54 H225" class="u" stroke-width="0.8"/>
<path d="M205,58 V70" stroke-width="1"/>
<circle cx="205" cy="74" r="4" fill="#E0B400" stroke="#E0B400"/>
<path d="M110,80 H120 V88 M250,80 H240 V88 M110,130 H120 V122 M250,130 H240 V122" stroke-width="2"/>
<rect x="245" y="140" width="30" height="24" stroke-dasharray="3 2"/>
<path d="M180,205 V180 M175,187 L180,180 L185,187"/>
<g fill="currentColor" stroke="none">
<text x="22" y="78">fire-rated slab</text>
<text x="250" y="30">sleeve</text>
<text x="200" y="196">air up</text>
<text x="282" y="160">access</text>
</g>
</svg>
<figcaption>A curtain fire damper in its steel sleeve through a fire-rated roof slab: the folded curtain (top) is held open by a fusible link (yellow); retaining angles on both faces hold the sleeve in the opening; an access door lets the link be checked and the curtain reset.</figcaption>
</figure>

```ng-figure
id: ch13-fd-parts
title: Label the fire damper
svg: ref: notes#ch13-fd
caption: Tap each pin; then say what closes the damper and what makes it close.
part: 172, 45 | Folded curtain | Interlocking steel blades that drop across the sleeve when released; closing springs help in vertical or horizontal mounting.
part: 205, 74 | Fusible link | Melts at its rated temperature and releases the curtain; must be a listed link of the same rating if replaced.
part: 120, 48 | Sleeve | The steel tube the damper sits in, through the fire separation; part of the tested assembly.
part: 115, 128 | Retaining angle | Steel angles on both faces that fix the sleeve to the wall or slab, leaving the tested gap.
part: 260, 152 | Access door | In the duct beside the damper, to inspect, test and reset it.
```

```ng-draw
id: ch13-draw-fd
title: Draw a fire damper in a slab
svg: ref: notes#ch13-fd
time: 4
```

- **Curtain or multi-blade:** a curtain damper folds interlocking blades above the opening. A multi-blade damper looks like an ordinary damper (Ch 6) with a link and springs. Some curtains sit in the airstream (cheaper, more pressure drop); others sit in a pocket outside it.
- **Fusible link:** a listed link with a rated temperature. A damaged link is replaced by a listed link of the same rating, never by wire.
- **Sleeve, angles and gap:** the damper is tested in a sleeve fixed by angles, with a gap for the steel to expand. Change any of these and the test no longer describes your installation.
- **Access door:** in the duct beside it, to check the link and reset the curtain.
- **Extras:** an end switch to tell the BMS it has closed; a thermoelectric release so the alarm or a test switch can close it.

```ng-mnemonic
id: ch13-heat-not-wire
title: What closes a plain fire damper?
trick: **Heat, not a wire**
meaning: A plain fire damper closes when heat melts its link; no power or signal is needed. Smoke dampers need a signal.
prompt: What makes a plain fire damper close?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

UL certifies fusible links to UL 33; a damaged link must be replaced with a listed link of the same temperature and load rating ([UL dampers marking and application guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/)).

</details>

**In one breath:** a fire damper is a spring- or gravity-closed curtain or blade set in a sleeve, held open by a fusible link that melts in a fire; the sleeve, angles, gap and access door are part of the tested assembly.

## Smoke dampers and duct smoke detectors

A fire damper closes only when it gets hot. Smoke travels long before that. A **[[smoke damper]]** is a motorised, low-leakage damper. It closes (or opens, in a smoke-control system) on a **signal**. A **combination fire/smoke damper** does both jobs: an actuator moves it on a signal, and a heat release closes it if it gets hot.

What matters on a smoke damper:

- **Blades and seals** for low leakage, tested hot.
- **Actuator:** electric or pneumatic, usually **spring return**, so it fails safe on power loss. The listing covers damper, actuator and linkage together. Fitting or swapping an actuator on site is not covered.
- **End switches** that prove open and closed to the fire alarm or BMS.
- **A test:** a key switch or BMS command to cycle it. A smoke damper that has not moved for a year may not move in a fire.

```ng-compare
id: ch13-types
title: Fire, smoke and combination dampers
cols: Closes on | Needs power?
row: Fire damper | heat melting a link | no
row: Smoke damper | a signal (detector, alarm, smoke control) | yes, to move; fails safe on spring return
row: Combination fire/smoke | signal, and heat as a backup | yes; heat release works without
row: Ordinary control damper | the BMS | yes; no fire or smoke rating
```

The signal often comes from a **duct smoke detector**: a housing on the duct with a sampling tube across it. Air flows through the housing past an optical sensor. Where it sits decides what it sees:

- **On the supply side, after the filters and fan,** it sees smoke from a burning filter, belt or motor, and smoke drawn in from outside.
- **Before the filters, in the outdoor air,** it also sees whatever the wind carries. In a sandstorm that can be a lot of dust.
- **Within the maker's velocity range,** with the tube a few duct widths clear of bends, so the sample is fair.

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

UL: airflow and pressure ratings belong to the damper, actuator and linkage together; fitting or swapping an actuator on site is not covered by the listing ([UL guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/)). One maker's duct detector instructions warn that excessive dust can cause false alarms, note that a unit after the filters detects a fire in the filters, and give a duct velocity range of 100–4000 ft/min ([Siemens, air duct monitoring housing 8744](https://sid.siemens.com/api/khub/documents/BV6gaH_tl4Xvt9anv4cN~w/content)). A distributor's guide gives 500–4000 fpm for standard detectors and 6–10 duct widths downstream of a bend ([Kele, selecting a duct smoke detector](https://www.kele.com/content/blog/considerations-for-selecting-a-smoke-duct-detector)). Use the figures of the detector you buy.

</details>

**In one breath:** smoke dampers are low-leakage motorised dampers that move on a signal and fail safe on spring return; the actuator is part of the listing; a duct smoke detector belongs after the filters, inside its velocity range, clear of bends.

## Reading the ratings: UL and EN

Gulf specifications quote both systems, sometimes in one clause.

**US (UL):**

- **UL 555** rates fire dampers **1½ hours** (for separations under 3 hours) or **3 hours** (3 hours or more). A **static** damper is for systems that shut down in a fire. A **dynamic** damper is tested to close against airflow and pressure. It carries an airflow rating (from 2000 fpm, about 10 m/s, in 1000 fpm steps) and a closure pressure rating (from 4 in. wg, about 1 kPa, in 2 in. wg steps).
- **UL 555S** rates smoke dampers by **leakage class**, the most air per square foot through the closed damper: Class I 8, Class II 20, Class III 80 cfm/ft² at 4 in. wg. It adds a temperature rating such as 250 °F or 350 °F. US model codes call for Class I or II.

**European (EN):**

- **EN 15650** is the fire damper product standard, tested to **EN 1366-2**. A class reads like **EI 120 (ve ho i↔o) S**: **E** integrity, **I** insulation (the far face stays cool), **S** low smoke leakage, **120** minutes, **ve/ho** walls and floors, **i↔o** fire from either side.
- **Smoke control dampers** have their own standard (EN 12101-8). Treat them as a different product.

:::formula Leakage units: US to SI
$1 \ \text{cfm/ft}^2 \approx 18.3 \ \text{m}^3/(\text{h}\cdot\text{m}^2)$

UL 555S Class I (8 cfm/ft²) ≈ 146 m³/h·m²; Class II ≈ 366.
:::

```ng-numerical
id: ch13-num-leak
title: Smoke damper leakage through a closed damper
question: A {{W}} m × {{H}} m smoke damper is UL 555S Class {{c}} (Class 1 = 8, Class 2 = 20 cfm/ft² at 4 in. wg). Find the most it may leak, in m³/h, at that pressure.
var: W | 0.6 | 1.6 | 0.1
var: H | 0.4 | 1.2 | 0.1
var: c | 1 | 2 | 1
let: q = 8 + 12*(c - 1)
answer: q*18.288*W*H
unit: m³/h
dp: 0
tol: 2
step: Class {{c}}: ${{q}}$ cfm/ft² $= {{q*18.288:0}}$ m³/h·m²
step: $\dot V = {{q*18.288:0}} \times {{W}} \times {{H}} =$ **{{q*18.288*W*H:0}} m³/h**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

UL 555 durations, static and dynamic ratings, and UL 555S leakage classes (11, 28 and 112 cfm/ft² at 8 in. wg) are from the [UL dampers marking and application guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/). One maker's explainer gives the EN limits: E fails above 360 m³/h per m², S above 200 m³/h per m² closed-blade leakage at ambient, and 10 000 open–close cycles at 300 Pa ([Swegon, fire damper classifications](https://blog.swegon.com/uk/demystifying-fire-damper-classifications)).

</details>

**In one breath:** UL 555 rates fire dampers 1½ or 3 hours, static or dynamic; UL 555S rates smoke dampers by leakage class and temperature; EN 15650 classifies fire dampers as E, I, S with minutes, orientation and fire side; check which system the authority accepts.

## The FAHU in a fire: static or dynamic?

What the fans do in a fire decides the damper:

- **Fans stop on alarm** (usual for a FAHU serving normal areas): the alarm stops the fans and closes the smoke dampers. A **static** fire damper closes in still air.
- **Fans keep running** (smoke control, stair pressurisation, or a strategy that keeps supply on): the damper closes against moving air. It must be **dynamic**, rated above the duct's real velocity and pressure.

The check is arithmetic. The project's outlet duct is about 1.2 × 1.0 m carrying 5.5 m³/s: about 4.6 m/s, roughly 900 fpm. That is far under a dynamic damper's 2000 fpm minimum rating. The closure pressure must still cover the fan's shut-off pressure in that duct.

```ng-numerical
id: ch13-num-vel
title: Duct velocity against a dynamic rating
question: A {{W}} m × {{H}} m duct carries {{V}} m³/s. Find the velocity in fpm and compare it with a 2000 fpm dynamic rating.
var: W | 0.6 | 1.6 | 0.1
var: H | 0.4 | 1.2 | 0.1
var: V | 1.0 | 8.0 | 0.5
answer: V/(W*H)*196.85
unit: fpm
dp: 0
tol: 2
step: $v = {{V}}/({{W}} \times {{H}}) = {{V/(W*H):2}}$ m/s
step: $v = {{V/(W*H):2}} \times 196.85 =$ **{{V/(W*H)*196.85:0}} fpm** (1 m/s ≈ 197 fpm)
```

The fire strategy decides fans-stop or fans-run, not the HVAC designer alone. Which standards and approvals a product needs is confirmed with the authority, project by project.

```ng-explain
id: ch13-explain-dyn
prompt: In three lines, explain when a FAHU's outlet fire damper must be dynamic, and what two ratings you then compare with the duct.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

In the UAE the governing document is the UAE Fire and Life Safety Code of Practice (updated in 2017 after a series of fires); products used under it need a certificate of conformity from a certification body the Civil Defence accepts ([BSI, exporting to the UAE](https://www.bsigroup.com/globalassets/localfiles/en-in/resources/exporters_uae_civil_defence_web.pdf)). $5.5/(1.2\times1.0)=4.58$ m/s; $\times 196.85 \approx 900$ fpm.

</details>

**In one breath:** if the fans stop on alarm a static damper will do; if they run in a fire the damper must be dynamic, rated above the duct velocity and closure pressure; the fire strategy and the authority decide.

## Installation is part of the rating

A fire damper earns its rating in a test furnace, in one kind of wall or slab, in one sleeve with one set of fixings. On site:

- Install it **in the line of the fire separation**, not a metre away in the duct.
- Use the maker's **sleeve, angles and gap**. Fill the gap only with the tested material, never foam.
- Keep **screws and rivets out of the curtain's path**.
- Do not paint the link. Keep insulation off it.
- Provide the **access door** and room to use it.
- **Drop-test** each damper at handover: trip it, see it close fully and latch, reset, record. Repeat as the authority requires.

| Symptom | Likely cause → fix |
|---|---|
| Curtain stops halfway in a drop test | screw in its path, distorted sleeve → remove, re-square, retest |
| Damper 800 mm away from the slab | in the duct, not the separation → move it into the slab line |
| Gap packed with foam | untested fill → maker's tested seal |
| BMS shows "closed" while open | end switch misaligned → adjust, test each switch |
| Smoke damper does not move on test | actuator seized or unpowered → repair; cycle it regularly |
| Smoke trips in dust storms, no fire | detector sampling outdoor air → move it after the filters |

```ng-mnemonic
id: ch13-in-the-wall
title: Where does the fire damper go?
trick: **In the wall, not near the wall**
meaning: The rated damper sits in the line of the fire separation, in its tested sleeve; a damper a metre away leaves the duct between unprotected.
prompt: Where must a rated fire damper be installed?
```

**In one breath:** the rating holds only for the tested installation: in the line of the separation, with the maker's sleeve, angles, gap and seal, no screws in the curtain's path, an unpainted link, an access door and a recorded drop test.

## Site walk

Walk to a FAHU's supply duct where it leaves the roof, with the maintenance team. Photos stay on your phone.

1. **Find the separation.** Where does the duct cross the fire-rated slab? Is the damper in that line, or somewhere near it?
2. **Open the access door.** Is the link clean, unpainted and the right kind? Is anything in the curtain's path?
3. **Look at the gap.** What fills the space between sleeve and slab? Does it look like the maker's seal, or foam?
4. **Find the duct smoke detector.** Is it before or after the filters? How far from the nearest bend?
5. **Ask for the records.** When was each damper last drop-tested, and each smoke detector last tested?

```ng-explain
id: ch13-explain-walk
prompt: After your walk, write on paper where the damper sits against the slab, what fills the gap, and where the smoke detector samples.
lines: 3
```

**In one breath:** at a real unit, check the damper is in the slab line, its link and path are clear, the gap is the tested seal, the detector sits after the filters, and the tests are recorded.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs. Each supply duct drops through the **roof slab**, a fire-rated separation, about 3 m from the unit outlet. The fire strategy stops the FAHUs on alarm.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *fire dampers at the unit outlet, UL listed, 3 hours, with fusible link, and duct smoke detectors shutting down the unit*. The traps:

- **"At the unit outlet"** is not where the separation is. The rated damper belongs **in the slab**, 3 m away. Ask who supplies it: AHU maker or duct contractor.
- **"3 hours":** confirm the slab's rating. UL 555 uses 3-hour dampers for 3-hour separations, 1½ hours below that.
- **Static or dynamic:** fans stop on alarm, so static is enough. State the basis.
- **Duct smoke detectors:** the clause does not say where. Ask: in the supply duct, after the filters and fan.
- **Approvals:** ask which listings and Civil Defence certificate the authority accepts.

**2 · Submittal.** The AHU maker offers a fire damper in the unit's outlet panel. The consultant rejects it: not in the separation, not a tested installation. The damper moves to the duct contractor's scope, in a sleeve through the slab. The AHU maker supplies the duct smoke detectors loose, with a sketch: supply duct, after the fan, 6 duct widths from the bend.

**3 · Factory.** Check the fire alarm interface relay in the control panel, and that each detector is packed with its sampling tube.

**4 · Delivery and storage.** The dampers arrive with links fitted. Two links are bent in handling. They are replaced with listed links of the same rating, not with wire.

**5 · Installation.** The duct installer packs one sleeve gap with expanding foam to stop a draught. It is removed and the maker's seal fitted. On FAHU-02 the supply duct has no straight run before the slab. The installer fits that detector on the **outdoor-air plenum**, before the filters, "where there was room". Nobody marks it on the as-built drawing.

**6 · Start-up.** Drop tests: one curtain stops halfway on a rivet through the sleeve. Fixed and retested. The alarm test stops all four FAHUs, and a smoke test at each detector does the same. In calm weather, nothing looks wrong.

**7 · First summer: the puzzle, solved.** FAHU-02's detector samples unfiltered outdoor air. In the shamal, the air it sees is full of fine dust. The optical sensor sees particles scattering light, and dense dust can look like smoke. On the other three units the detectors sit after two filter banks, where the dust has been caught.

The fix: move FAHU-02's detector into the supply duct after the fan, with a straight run made by a short extension and turning vanes, and check the duct velocity is within its range. Then mark it on the as-built drawing. The rule for the next project: **a detector moved is a detector that sees something else; tell the designer.**

```ng-explain
id: ch13-explain-project
prompt: On paper, write the tender query for this project's fire damper clause: where the separation is, the rating, static or dynamic, who supplies it, and which approvals the authority accepts.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The detector move is imagined for this project. That dust can cause false alarms is in the maker's instructions cited above (Siemens 8744). Whether dust trips a given detector depends on the detector and the storm, so treat this as a likely cause to test, not a law.

</details>

**In one breath:** put the rated damper where the separation is, base static or dynamic on the fire strategy, settle scope, detector positions and approvals at tender, protect the tested installation on site, and treat a moved detector as a new design.
