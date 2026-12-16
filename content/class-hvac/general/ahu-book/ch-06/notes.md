# Ch 6 · Dampers and mixing boxes

Behind the louvre, the air meets the first part that moves: the **damper**. A damper is a frame of blades that turn on shafts. At an AHU it does three jobs: it **shuts the unit off** from the outside when the fan stops, it **sets how much outdoor and return air** a mixing unit takes, and it **protects the casing** by being open before the fan starts. A damper is simple to draw and easy to get wrong: the wrong blade type makes control jumpy, the wrong leakage class lets humid air in all night, and the wrong actuator leaves the blades stuck half-open in a sandstorm.

:::tip You need from earlier
- Pressure loss as $K \cdot \tfrac12\rho v^2$ and resistances in series (HVAC Mastery Ch 5)
- Fan and system curves (HVAC Mastery Ch 28)
- Adiabatic mixing of two air streams (HVAC Mastery Ch 19)
- Section order and the project FAHU (Ch 1 of this book)
:::

## What a damper is made of

<figure class="fig" id="ch06-damper">
<svg viewBox="0 0 360 210" role="img" aria-label="Front view of an opposed-blade damper with external linkage and an actuator" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="30" y="20" width="160" height="160" stroke-width="3"/>
<g class="u" stroke-width="2">
<ellipse cx="110" cy="42" rx="74" ry="7"/>
<ellipse cx="110" cy="74" rx="74" ry="7"/>
<ellipse cx="110" cy="106" rx="74" ry="7"/>
<ellipse cx="110" cy="138" rx="74" ry="7"/>
<ellipse cx="110" cy="166" rx="74" ry="7"/>
</g>
<path d="M33,30 V172 M187,30 V172" stroke="#E0B400" stroke-width="3"/>
<path d="M190,42 H214 M190,74 H214 M190,106 H214 M190,138 H214 M190,166 H214"/>
<path d="M214,36 V172" stroke-width="2.5"/>
<rect x="240" y="88" width="90" height="36" rx="4"/>
<path d="M214,106 H240"/>
<path d="M60,58 A10,10 0 0 1 72,52 M152,92 A10,10 0 0 0 140,86" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="30" y="200">Opposed-blade damper, air into the page</text>
<text x="256" y="148">actuator</text>
</g>
</svg>
<figcaption>An opposed-blade damper from the front: five blades (neighbours turn in opposite directions), jamb seals at the sides (yellow), an external linkage and an actuator.</figcaption>
</figure>

```ng-figure
id: ch06-damper-parts
title: Label the damper
svg: ref: notes#ch06-damper
caption: Tap each pin; then name the parts and say which ones wear first in sand.
part: 120, 58 | Blade | Aerofoil aluminium or roll-formed steel; blade-edge seals close the gap between neighbours.
part: 36, 150 | Jamb seal | Flexible stainless strip between blade ends and the frame; a big share of leakage is here.
part: 160, 20 | Frame | Galvanised steel or aluminium channel; it must stay square or the blades bind.
part: 214, 90 | Linkage | Rods and cranks joining the blade shafts; outside the airstream it stays clear of sand.
part: 286, 106 | Actuator | Turns the drive shaft; on/off or modulating, with or without spring return.
```

```ng-draw
id: ch06-draw-damper
title: Draw the opposed-blade damper
svg: ref: notes#ch06-damper
time: 3
```

Every damper has the same parts, and each comes in grades:

- **Frame:** galvanised steel channel, or extruded aluminium. A frame that is racked out of square makes the blades bind.
- **Blades:** roll-formed steel (cheap, flat or with a crease) or **aerofoil** aluminium extrusions (stiffer, quieter, lower pressure drop).
- **Blade-edge seals:** EPDM, silicone or TPE strips where neighbouring blades meet.
- **Jamb seals:** flexible stainless-steel strips between the blade ends and the frame. One maker notes up to a **10-to-1** difference in leakage between a damper with locked-in blade seals and flexible metal jamb seals and one with no seals ([Ruskin on AMCA leakage ratings](https://www.ruskin.com/doc/id/3149)).
- **Bearings:** nylon, bronze or ball bearings on the blade shafts. Nylon is cheap and needs no grease but wears in sand; sealed ball bearings last longer.
- **Linkage:** in the airstream (cheaper, hidden) or outside the frame (clear of sand and easy to adjust). For Gulf intakes, external linkage is worth its price.

```ng-explain
id: ch06-explain-parts
prompt: In three lines, say which two damper parts decide its leakage and which two decide whether it still turns after a dusty season.
lines: 3
```

**In one breath:** a damper is a frame, blades, edge and jamb seals, bearings, a linkage and an actuator; the seals decide leakage (up to ten to one), and the bearings and linkage decide whether it still moves after a season of sand.

## Opposed or parallel blades

In a **[[parallel-blade damper]]** all blades turn the same way, like a venetian blind; part-open, they deflect the air to one side. In an **[[opposed-blade damper]]** neighbouring blades turn opposite ways; part-open, they pinch the air into several jets that stay roughly straight.

The difference matters most when the damper is used to **control** flow. The flow through a damper and the rest of the system in series depends on how much of the total resistance the damper is. That share, with the damper fully open, is its **[[damper authority]]**:

:::formula Damper authority
$a = \dfrac{\Delta p_{d,open}}{\Delta p_{d,open} + \Delta p_{rest}}$

Low authority (the damper is a small part of the total resistance) means the first half of its stroke changes the flow very little.
:::

Model the system as a fixed resistance $K_s$ and the damper as $K_d$, which grows as it closes. At a fixed fan pressure, flow goes as $1/\sqrt{K}$, so

$$\frac{\dot V}{\dot V_{open}} = \sqrt{\frac{K_s + K_{d,open}}{K_s + K_d}}$$

With an authority of 0.1, the damper's resistance must rise to **nine times** its open value just to cut the flow to 75 %. A parallel-blade damper's resistance rises slowly at first, so in a low-authority system most of its stroke does almost nothing and the last few degrees do everything: the control loop hunts. An opposed-blade damper's resistance rises more steadily, so it gives a more even response. That is why the common rule is **opposed blades for modulating control, parallel blades for two-position (open/shut) duty and for steering air streams into each other in a mixing box**.

```ng-numerical
id: ch06-num-authority
title: Flow through a part-closed damper
question: A system has resistance $K_s$ = 1. The damper's open resistance gives an authority of {{a}}. When the damper closes until its resistance is {{m}} times its open value, what fraction of the open flow remains (fixed fan pressure)?
var: a | 0.05 | 0.5 | 0.05
var: m | 2 | 20 | 1
let: ko = a/(1 - a)
answer: sqrt((1 + ko)/(1 + m*ko))
unit: of open flow
dp: 2
tol: 2
step: $K_{d,open} = a/(1-a) = {{ko:3}}$
step: $\dot V/\dot V_{open} = \sqrt{(1 + {{ko:3}})/(1 + {{m}} \times {{ko:3}})} =$ **{{sqrt((1 + ko)/(1 + m*ko)):2}}**
```

```ng-mnemonic
id: ch06-opposed-parallel
title: Which blades for which job?
trick: **O**pposed **O**beys, **P**arallel **P**oints
meaning: Opposed blades obey the controller: an even response for modulating control.
meaning: Parallel blades point the air: good for open/shut duty and for aiming streams together in a mixing box.
prompt: Which blade type suits a modulating control damper?
```

**In one breath:** parallel blades turn together and steer the air; opposed blades turn against each other and give an even response; with low authority a damper's first half-stroke does almost nothing, so use opposed blades for modulating control and parallel blades for open/shut duty and for mixing.

## How tight is shut? Leakage classes

A closed damper still leaks: between blade edges, at the jambs and round the shafts. Two rating systems are used:

- **EN 1751** classes for closed-blade leakage, tested at 100 Pa: class 1 below 0.2, class 2 below 0.04, class 3 below 0.008 and class 4 below 0.0015 m³/s per m² of damper area (as summarised by [Engineering ToolBox](https://www.engineeringtoolbox.com/ventilation-dampers-d_203.html) from the 1999 edition; the standard was revised in 2024, so check the edition). EN 1751 also grades the damper's **casing** leakage separately (classes A to C).
- **AMCA 511** classes, in cfm per ft² at 1 in. w.g. (about 250 Pa): class 1A 3, class 1 4, class 2 10, class 3 40 ([Ruskin](https://www.ruskin.com/doc/id/3149)).

Leakage through a closed damper behaves like flow through a small orifice, so it grows with the **square root** of the pressure across it:

:::formula Damper leakage at another pressure
$q = q_{ref}\sqrt{\Delta p / \Delta p_{ref}}$

EN 1751: $\Delta p_{ref}$ = 100 Pa; AMCA: 1 in. w.g. Valid only within the pressure the damper is rated for.
:::

Take a mixing AHU with a 2 m² outdoor-air damper held shut while the mixing box sits at 250 Pa suction. An EN 1751 class 1 damper leaks up to $0.2 \times \sqrt{2.5} \times 2 \approx 0.63$ m³/s of outdoor air; class 3 leaks about 0.025 m³/s. With outdoor air 47 kJ/kg above the return air, that is about **34 kW** of unwanted load against about 1.4 kW. On a Gulf summer day a "closed" class 1 damper is a large open window.

```ng-numerical
id: ch06-num-leak
title: Leakage through a closed damper
question: A closed damper of {{A}} m² is rated {{q}} m³/s per m² at 100 Pa. Find its leakage at {{dp}} Pa.
var: A | 0.5 | 4.0 | 0.5
var: q | 0.008 | 0.2 | 0.002
var: dp | 100 | 600 | 50
answer: q*A*sqrt(dp/100)
unit: m³/s
dp: 3
tol: 2
step: $q = {{q}} \times \sqrt{ {{dp}}/100 } = {{q*sqrt(dp/100):4}}$ m³/s·m²
step: $\dot V = {{q*sqrt(dp/100):4}} \times {{A}} =$ **{{q*A*sqrt(dp/100):3}} m³/s**
```

**In one breath:** closed dampers leak at blade edges, jambs and shafts; EN 1751 classes 1–4 (at 100 Pa) and AMCA 1A–3 (at 1 in. w.g.) grade it, leakage grows with the square root of pressure, and in the Gulf a low-class "closed" outdoor-air damper can add tens of kilowatts.

## Actuators, spring return and end switches

The **actuator** turns the damper. Read four things on its data sheet:

- **Torque.** The damper maker states the torque needed per m² for that blade type and seal; the actuator's rated torque must exceed it with margin. Seals, sand in the bearings and a racked frame all raise it.
- **Control signal:** on/off (two-position) or modulating (typically 0–10 V or 2–10 V, or a bus such as BACnet or Modbus).
- **[[Spring return|spring-return-actuator]]:** a spring drives the damper to a safe position when power is lost. For a FAHU outdoor-air damper the safe position is normally **closed**, so a power cut or a fire-alarm shutdown does not leave the unit open to the weather or to smoke.
- **End switches:** contacts that prove the damper has reached open (or closed).

The end switch protects the casing. If the fan starts against a shut outdoor-air damper, the suction side is pulled towards the fan's **shut-off pressure**, often well above the 1000 Pa at which the casing's D class was tested (Ch 2). Panels bow, gaskets lift, doors pull open. The rule: **open the damper, prove it with the end switch, then start the fan**; on stop, stop the fan and then close the damper.

```ng-steps
id: ch06-start-sequence
title: Safe start and stop of a FAHU with an outdoor-air damper
step: **Start request** from the BMS (schedule, or operator).
step: **Open the outdoor-air and exhaust dampers.** The actuators drive the blades open.
step: **Prove open:** the end switches close; only then is the fan allowed to start.
step: **Start the fan** on its VFD and ramp up.
step: **Stop or fire signal:** stop the fan; the spring-return actuators close the dampers, with or without power.
```

```ng-explain
id: ch06-explain-endswitch
prompt: In three lines, explain why a FAHU fan must not start until its outdoor-air damper is proven open, using the fan curve and the casing's D class.
lines: 3
```

```ng-mnemonic
id: ch06-open-prove-power
title: Start order for a damper and fan
trick: **Open, Prove, then Power**
meaning: Open the damper, prove it with the end switch, then start the fan; on stop, fan off first, then close.
prompt: What must happen before a FAHU fan starts?
```

**In one breath:** size actuator torque for the blade type, seals and sand with margin; use spring return to fail the outdoor-air damper closed; and always prove the damper open with an end switch before the fan starts, or the casing sees the fan's shut-off suction.

## Mixing boxes and stratification

A **mixing box** brings outdoor air and return air together before the filters of a mixing AHU. The mixed state is found by mass:

:::formula Adiabatic mixing
$h_m = x\,h_o + (1 - x)\,h_r$, and nearly the same for temperature

$x$ = outdoor-air mass fraction. Use enthalpy for the load and moisture.
:::

With 30 % outdoor air at 46 °C and return air at 24 °C, the mix is about 30.6 °C. But only if the streams really mix. Two streams entering side by side stay layered for a long way: one side of the filter and coil sees hot, humid outdoor air and the other side cool return air. This **[[stratification]]** gives a coil that condenses heavily on one side and not on the other, a mixed-air sensor that reads whichever layer it sits in, and a control loop that is answering the wrong question. Remedies: parallel-blade dampers arranged so the two streams are aimed into each other, a static air mixer (a set of baffles that swirls the streams together), and enough distance before the coil; place the mixed-air sensor as an averaging element across the face.

A FAHU has no return air, so it has no mixing box, but it may still have two streams side by side: an enthalpy-wheel **bypass** damper, or a pre-cooled and a raw stream. The same layering applies.

```ng-numerical
id: ch06-num-mix
title: Mixed-air temperature
question: A mixing AHU takes {{x}} % outdoor air at {{to}} °C with return air at 24 °C. Find the mixed-air temperature (assume full mixing).
var: x | 10 | 50 | 5
var: to | 36 | 48 | 1
answer: x/100*to + (1 - x/100)*24
unit: °C
dp: 1
tol: 1
step: $T_m = {{x}}/100 \times {{to}} + (1 - {{x}}/100) \times 24$
step: $T_m =$ **{{x/100*to + (1 - x/100)*24:1}} °C**
```

**In one breath:** mixed air is the mass-weighted average of the two streams, but only after real mixing; layered streams wet one side of the coil and fool the mixed-air sensor, so aim the streams into each other, add a mixer and average the sensor.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, 800 m from the sea; each has an outdoor-air damper behind its sand-trap plenum and an exhaust damper on the upper deck.

**1 · Tender: reading the specification.** The damper clause (our wording of a typical one) asks for *motorised low-leakage dampers to EN 1751 class 3, aerofoil blades, modulating actuators with spring return*. The traps:

- Class 3 is a **closed-blade** class; the clause says nothing about the damper's casing class or which edition. State both.
- **Modulating** on a FAHU outdoor-air damper adds cost and little value: on a 100 % outdoor-air unit the damper is open or shut. Offer two-position with spring return, and say why; keep modulating only where the BMS sequence needs it (a wheel bypass, if fitted).
- "Spring return" without a direction: state **fail closed** for outdoor air and exhaust.
- Linkage and bearings: the clause is silent. Offer **external linkage and sealed bearings** for a sand-exposed intake, and price them.

**2 · Submittal.** The actuator offered gives 10 N·m; the damper maker's torque for a 2 m² aerofoil damper with blade and jamb seals needs more than that with margin. The consultant returns it. Resubmit with two actuators on a split shaft, or one larger one, and the torque calculation.

**3 · Factory.** The outdoor-air damper sits at the inlet of the unit, behind the plenum. Check that the end switches are fitted and wired to the unit's control panel terminals, and that the spring-return direction is set to close.

**4 · Delivery and storage.** One damper frame arrives twisted; its blades bind at mid-stroke. A racked frame is replaced, not forced.

**5 · Installation.** The fire alarm interface is wired so that a fire signal stops the fan; the dampers are expected to close on spring return. On test, one actuator drives **open** on power loss: its spring direction was set wrongly on site. Reset and retest all four.

**6 · Start-up.** During a BMS test the fan is started by hand before the damper opens. The suction-side panels bow and a door gasket is pulled out of its groove. Fit the end-switch interlock in hardware, not only in software, so the fan cannot start on a closed damper.

**7 · First summer.** After the shamal season FAHU-04's damper sticks at about 30 % open; airflow is down by a third. Sand has packed the nylon bearings and an in-airstream link. Clean, fit sealed bearings, move the linkage outside, and add damper stroke checks to planned maintenance.

```ng-explain
id: ch06-explain-project
prompt: On paper, write the compliance line for this project's damper clause (EN 1751 class 3, aerofoil, modulating, spring return), stating the casing class, two-position duty, fail-closed direction and external linkage.
lines: 5
```

**In one breath:** at tender, pin down the leakage class and edition, two-position vs modulating, the fail-safe direction and sand-proof linkage; prove actuator torque at submittal; check spring direction and end switches at the factory and on site; never let the fan start on a shut damper; expect sand to jam bearings in the first season.
