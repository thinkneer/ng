# Ch 13 · Fire and smoke dampers at the unit

The air path ends where the duct leaves the unit and passes through the building. Every time a duct crosses a fire-rated wall, floor or roof slab it makes a hole in that fire separation, and the hole must close itself in a fire. That is the job of the **fire damper**. **Smoke dampers** close (or open) on a signal to stop smoke moving through the ducts, and the FAHU itself must stop or change mode when the fire alarm sounds. These parts are small, cheap against the unit, and decided by codes and approvals rather than by comfort. This chapter takes them apart, reads their ratings in both the US (UL) and European (EN) systems used in Gulf specifications, and shows why the installation is part of the rating.

:::tip You need from earlier
- Damper blades, seals, actuators and leakage classes (Ch 6 of this book)
- Fire ratings of panels and the authority's role (Ch 3 of this book)
- Face velocity and pressure in a duct (Ch 5 and Ch 11 of this book)
- Where the FAHU sits and where its duct goes (Ch 1 of this book)
:::

## Fire dampers, part by part

A **[[fire damper]]** is a spring-closed shutter held open by a heat-sensitive **[[fusible link]]**. In a fire, hot gas melts the link, and the springs (or gravity) close the curtain or blades across the duct. It needs no power and no signal: that is its strength.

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

- **Curtain or multi-blade:** a curtain damper folds interlocking blades above the opening; a multi-blade damper looks like an ordinary damper (Ch 6) with a link and springs. Some curtain designs fold the blades into the airstream (cheaper, more pressure drop); others keep them in a pocket outside it.
- **Fusible link:** UL certifies links to UL 33, and a damaged link must be replaced by a listed link of the same temperature and load rating ([UL dampers marking and application guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/)). Higher-temperature links exist for places that run hot.
- **Sleeve, retaining angles and the gap:** the damper is tested in a sleeve fixed by angles, with a gap left for the steel to expand. Change any of that and the test no longer describes your installation.
- **Access:** an access door in the duct, sized to reach the link and reset the curtain.
- **Optional extras:** an end switch to tell the BMS it has closed; a thermoelectric release so the fire alarm or a test switch can close it.

```ng-mnemonic
id: ch13-heat-not-wire
title: What closes a plain fire damper?
trick: **Heat, not a wire**
meaning: A plain fire damper closes when heat melts its link; no power or signal is needed. Smoke dampers need a signal.
prompt: What makes a plain fire damper close?
```

**In one breath:** a fire damper is a spring- or gravity-closed curtain or blade set in a sleeve, held open by a fusible link that melts in a fire; the sleeve, angles, gap and access door are part of the tested assembly.

## Smoke and combination dampers

A fire damper closes only when it gets hot. Smoke travels long before that. A **[[smoke damper]]** is a motorised damper with low leakage that closes (or opens, in a smoke-control system) on a **signal**: from a duct smoke detector, the fire alarm panel or the smoke-control system. A **combination fire/smoke damper** does both jobs in one: an actuator drives it on a signal, and a heat-sensitive release closes it if it gets hot.

Parts that matter on a smoke damper:

- **Blades and seals** for low leakage, tested hot.
- **Actuator:** electric (24 V or 230 V) or pneumatic, usually **spring return** so it fails to its safe position on power loss. UL notes that the airflow and pressure ratings belong to the damper, actuator and linkage together, and that fitting or swapping an actuator on site is not covered by the listing ([UL guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/)).
- **End switches** that prove open and closed positions to the fire alarm or BMS.
- **Test:** a key switch or BMS command to cycle it, because a smoke damper that has not moved for a year may not move in a fire.

```ng-compare
id: ch13-types
title: Fire, smoke and combination dampers
cols: Closes on | Needs power?
row: Fire damper | heat melting a link | no
row: Smoke damper | a signal (detector, alarm, smoke control) | yes, to move; fails safe on spring return
row: Combination fire/smoke | signal, and heat as a backup | yes; heat release works without
row: Ordinary control damper | the BMS | yes; no fire or smoke rating
```

**In one breath:** smoke dampers are low-leakage motorised dampers that move on a signal and fail safe on spring return; combination dampers add a heat release; the actuator is part of the listing and cannot be swapped on site.

## Reading the ratings: UL and EN

Gulf specifications quote both systems, sometimes in one clause.

**US (UL) system:**

- **UL 555** rates fire dampers for **1½ hours** (for separations rated under 3 hours) or **3 hours** (3 hours or more). A **static** damper is for systems that shut down in a fire; a **dynamic** damper is tested to close against airflow and pressure, and carries an airflow rating (in 1000 fpm steps from at least 2000 fpm, about 10 m/s) and a closure pressure rating (in 2 in. wg steps from at least 4 in. wg, about 1 kPa) ([UL guide](https://code-authorities.ul.com/dampers-marking-and-application-guide/)).
- **UL 555S** rates smoke dampers by **leakage class**, the most air per square foot that leaks through the closed damper: Class I 8, Class II 20, Class III 80 cfm/ft² at 4 in. wg (11, 28, 112 at 8 in. wg), with an elevated-temperature rating such as 250 °F or 350 °F. US model codes call for Class I or II (same source).

**European (EN) system:**

- **EN 15650** is the product standard for fire dampers, tested to **EN 1366-2** and classified like **EI 120 (ve ho i↔o) S**: **E** integrity (mandatory), **I** insulation (the unexposed face stays cool), **S** low smoke leakage, **120** minutes, **ve/ho** tested in walls and floors, **i↔o** fire from either side. One maker's explainer gives the limits: E fails above 360 m³/h per m² of leakage, S above 200 m³/h per m² closed-blade leakage at ambient, and 10 000 open–close cycles at 300 Pa test pressure ([Swegon, fire damper classifications](https://blog.swegon.com/uk/demystifying-fire-damper-classifications)).
- **Smoke control dampers** in Europe have their own standard (EN 12101-8); treat them as a different product from fire dampers.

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

**In one breath:** UL 555 rates fire dampers 1½ or 3 hours, static or dynamic with velocity and pressure ratings; UL 555S rates smoke dampers by leakage class and temperature; EN 15650 classifies fire dampers as E, I, S with minutes, orientation and fire side; check which system the spec and the authority accept.

## The FAHU in a fire: static or dynamic?

What the fans do in a fire decides which damper you need:

- **Fans stop on alarm** (the usual case for a FAHU serving normal areas): the fire alarm stops the fans and closes the smoke dampers; a **static** fire damper closes in still air. Simple and cheap.
- **Fans keep running** (smoke control, stair or lobby pressurisation, or a fire strategy that keeps supply air on): the fire damper must close against moving air and pressure: a **dynamic** damper, rated above the duct's real velocity and pressure.

The check is arithmetic. The project's outlet duct is about 1.2 × 1.0 m carrying 5.5 m³/s: about 4.6 m/s, roughly 900 fpm. That is well under a dynamic damper's 2000 fpm minimum rating, so the airflow rating is easy; the closure pressure must cover the fan's shut-off pressure in that duct.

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

The fire strategy, not the HVAC designer alone, decides fans-stop or fans-run. In the UAE the governing document is the UAE Fire and Life Safety Code of Practice (updated in 2017 after a series of fires, as a certification body's guide notes); products used under it need a certificate of conformity from a certification body the Civil Defence accepts ([BSI, exporting to the UAE](https://www.bsigroup.com/globalassets/localfiles/en-in/resources/exporters_uae_civil_defence_web.pdf)). Which damper standards and approvals a project needs is confirmed with the authority, project by project; do not assume.

```ng-explain
id: ch13-explain-dyn
prompt: In three lines, explain when a FAHU's outlet fire damper must be dynamic, and what two ratings you then compare with the duct.
lines: 3
```

**In one breath:** if the fans stop on alarm a static damper will do; if they run in a fire the damper must be dynamic, rated above the duct velocity and the fan's closure pressure; the fire strategy and the authority decide, and the product needs the approval they accept.

## Installation is part of the rating

A fire damper's rating is earned in a test furnace, in a particular wall or slab, in a particular sleeve with particular fixings. On site:

- Install it **in the line of the fire separation**, not a metre away in the duct.
- Use the maker's **sleeve, angles and gap**; fill the gap only with the tested material, never foam.
- Keep **screws and rivets out of the curtain's path**; a screw through the sleeve can jam the blades.
- Do not paint the link; keep insulation off it.
- Provide the **access door** and leave room to use it.
- **Drop-test** each damper at handover (remove the link or trip the release, see it close fully and latch, reset), record it, and repeat as the authority or the code requires.

| Symptom | Likely cause → fix |
|---|---|
| Curtain stops halfway in a drop test | screw in its path, distorted sleeve → remove, re-square, retest |
| Damper 800 mm away from the slab | installed in the duct, not the separation → move it into the line of the slab |
| Gap packed with foam | untested fill → maker's tested sealing method |
| BMS shows "closed" while open | end switch misaligned or not wired → adjust, test each switch |
| Smoke damper does not move on test | actuator seized or not powered → repair; add periodic cycling |

```ng-mnemonic
id: ch13-in-the-wall
title: Where does the fire damper go?
trick: **In the wall, not near the wall**
meaning: The rated damper sits in the line of the fire separation, in its tested sleeve; a damper a metre away leaves the duct between unprotected.
prompt: Where must a rated fire damper be installed?
```

**In one breath:** the rating holds only for the tested installation: in the line of the separation, with the maker's sleeve, angles, gap and seal, no screws in the curtain's path, an unpainted link, an access door, and a recorded drop test.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs; each supply duct drops through the **roof slab**, a fire-rated separation, about 3 m from the unit outlet. The fire strategy stops the FAHUs on alarm.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *fire dampers at the unit outlet, UL listed, 3 hours, with fusible link, and duct smoke detectors shutting down the unit*. The traps:

- **"At the unit outlet"** is not where the fire separation is. The rated damper belongs **in the slab**, 3 m away. Ask whether a damper at the outlet is also wanted (e.g. for unit isolation) and who supplies the one in the slab: AHU maker or duct contractor.
- **"3 hours":** confirm the slab's rating; UL 555 uses 3-hour dampers for separations of 3 hours or more, 1½ hours below that.
- **Static or dynamic:** with fans stopping on alarm, static is enough; state the basis.
- **Approvals:** ask which listings and Civil Defence certificate the authority accepts.

**2 · Submittal.** The AHU maker offered a fire damper in the unit's outlet panel. The consultant rejects it: it is not in the separation and not in a tested installation. The scope moves to the duct contractor, with a listed damper in a sleeve through the slab. The AHU submittal now shows only the outlet connection and the smoke detector sampling tube, with the BMS and fire alarm interface.

**3 · Factory.** Check the duct smoke detector housing and sampling tube orientation on the unit; check the fire alarm interface relay in the control panel.

**4 · Delivery and storage.** The dampers arrive with links fitted; two links are bent in handling. Replace with listed links of the same rating, not with wire.

**5 · Installation.** The duct installer packs the sleeve gap with expanding foam to stop a draught. It is removed and the maker's tested seal fitted.

**6 · Start-up.** Drop tests: one curtain stops halfway on a rivet through the sleeve. Fixed and retested. The fire-alarm test stops all four FAHUs within the time the strategy sets, and the smoke detector test does the same.

**7 · First summer.** During a planned fire-alarm test the FAHUs stop, but one does not restart afterwards because its reset needs a manual action in the panel that nobody knew about. The restart sequence is added to the operations manual (Ch 14).

```ng-explain
id: ch13-explain-project
prompt: On paper, write the tender query for this project's fire damper clause: where the separation is, the rating, static or dynamic, who supplies it, and which approvals the authority accepts.
lines: 5
```

**In one breath:** put the rated damper where the fire separation is, confirm its rating and static or dynamic basis from the fire strategy, settle scope and approvals at tender, and on site protect the tested installation and prove it with drop tests and alarm tests.
