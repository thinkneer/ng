# Ch 6 · Dampers and mixing boxes

Behind the louvre, the air meets the first part that moves: the **damper.** A damper is a frame of blades that turn on shafts. At an AHU it does three jobs. It **shuts the unit off** from outside when the fan stops. It **sets how much outdoor and return air** a mixing unit takes. And it **protects the casing** by being open before the fan starts.

:::tip Three big ideas
1. **The blade type follows the job.** Opposed blades for smooth control; parallel blades for open-or-shut duty and for aiming streams together.
2. **A "closed" damper is a small window.** Its leakage class decides how big, and in the Gulf that window carries kilowatts.
3. **Prove the blades, then start the fan.** A fan started against a shut damper sucks the casing in; and a switch on the actuator proves only the actuator.
:::

:::tip You need from earlier
- Pressure loss and resistances in a row (Ch 0, *What a fan does*)
- Fan and system curves (Ch 0, *What a fan does*)
- Enthalpy of moist air (Ch 0, *Moist air*)
- The EN 1886 D class: how much suction the casing is tested for (Ch 2, *Casing strength: the D classes*)
:::

## The puzzle: open on the screen, shut in the unit

First summer at the coastal hospital, just after the shamal season. FAHU-04's airflow is down by about a third. Its fan is running harder than the other three. The filters read normal.

On the BMS screen, FAHU-04's outdoor-air damper shows **open**, and its end switch confirms it.

```ng-explain
id: ch06-guess
prompt: Before reading on, write your guess on paper. If the BMS and the end switch both say the damper is open, how can the damper still be the cause?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a signal says what one part did, not what the whole damper is doing; this chapter shows the parts.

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

- **Frame:** galvanised steel channel or aluminium. A frame racked out of square makes the blades bind.
- **Blades:** roll-formed steel (cheap) or **aerofoil** aluminium (stiffer, quieter, lower pressure drop).
- **Blade-edge seals:** rubber strips where neighbouring blades meet.
- **Jamb seals:** flexible stainless strips between the blade ends and the frame.
- **Bearings** on the blade shafts: nylon (cheap, no grease, wears in sand) or sealed ball bearings (last longer).
- **Linkage:** rods and cranks that join the blades. Inside the airstream it is cheaper and hidden. Outside the frame it stays clear of sand and is easy to check. For Gulf intakes, external linkage is worth its price.

The seals decide the leakage. The bearings and the linkage decide whether it still moves after a dusty season.

```ng-explain
id: ch06-explain-parts
prompt: In three lines, say which two damper parts decide its leakage and which two decide whether it still turns after a dusty season.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One maker notes up to a ten-to-one difference in leakage between a damper with locked-in blade seals and flexible metal jamb seals and one with no seals ([Ruskin on AMCA leakage ratings](https://www.ruskin.com/doc/id/3149)). The bearing and linkage advice is our reasoning from how sand behaves (it packs open, slow-moving joints); makers offer sealed bearings and external linkage as options.

</details>

**In one breath:** a damper is a frame, blades, edge and jamb seals, bearings, a linkage and an actuator; the seals decide leakage, and the bearings and linkage decide whether it still moves after a season of sand.

## Opposed or parallel blades

In a **[[parallel-blade damper]]** all blades turn the same way, like a venetian blind. Part-open, they deflect the air to one side.

In an **[[opposed-blade damper]]** neighbouring blades turn opposite ways. Part-open, they pinch the air into several straight jets.

The difference matters when the damper **controls** flow. The damper is in a row with the rest of the system. Its share of the total resistance, when fully open, is its **[[damper authority]]**:

:::formula Damper authority
$a = \dfrac{\Delta p_{d,open}}{\Delta p_{d,open} + \Delta p_{rest}}$

Low authority (the damper is a small part of the total resistance) means the first half of its stroke changes the flow very little.
:::

Model the system as a fixed resistance $K_s$ and the damper as $K_d$, which grows as it closes. At a fixed fan pressure, flow goes as $1/\sqrt{K}$:

$$\frac{\dot V}{\dot V_{open}} = \sqrt{\frac{K_s + K_{d,open}}{K_s + K_d}}$$

With an authority of 0.1, the damper's resistance must rise to **nine times** its open value just to cut the flow to 75 %.

A parallel-blade damper's resistance rises slowly at first. So in a low-authority system, most of its stroke does almost nothing, and the last few degrees do everything. The control loop hunts. An opposed-blade damper's resistance rises more steadily.

Hence the common rule: **opposed blades for modulating control; parallel blades for open/shut duty, and for aiming two streams into each other in a mixing box.**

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The flow ratio is our model (a fixed fan pressure and square-law resistances). With $a = 0.1$ and $K_s = 1$, $K_{d,open} = 0.111$. For 75 % flow, $K_s + K_d = 1.111/0.5625 = 1.975$, so $K_d = 0.975 \approx 8.8\,K_{d,open}$. The opposed-for-control, parallel-for-two-position rule is the usual guidance in damper makers' application notes; real characteristic curves differ by blade and seal, so read the maker's curve.

</details>

**In one breath:** parallel blades turn together and steer the air; opposed blades turn against each other and give an even response; with low authority a damper's first half-stroke does almost nothing, so use opposed blades for modulating control and parallel blades for open/shut duty and for mixing.

## How tight is shut? Leakage classes

A closed damper still leaks: between blades, at the jambs and round the shafts. Two rating systems are used:

- **EN 1751** classes for closed-blade leakage at 100 Pa. Class 1 below 0.2, class 2 below 0.04, class 3 below 0.008 and class 4 below 0.0015 m³/s per m² of damper. It grades the damper's own **casing** leakage separately.
- **AMCA 511** classes, in cfm per ft² at 1 inch of water (about 250 Pa): class 1A 3, class 1 4, class 2 10, class 3 40.

Leakage through a closed damper behaves like flow through a small hole. It grows with the **square root** of the pressure across it:

:::formula Damper leakage at another pressure
$q = q_{ref}\sqrt{\Delta p / \Delta p_{ref}}$

EN 1751: $\Delta p_{ref}$ = 100 Pa; AMCA: 1 in. w.g. Valid only within the pressure the damper is rated for.
:::

Take a mixing AHU with a 2 m² outdoor-air damper held shut, while the mixing box sits at 250 Pa suction:

- an EN 1751 **class 1** damper leaks up to about 0.63 m³/s of outdoor air;
- a **class 3** damper leaks about 0.025 m³/s.

With outdoor air 47 kJ/kg above the return air, that is about **34 kW** of unwanted load against about 1.4 kW. On a Gulf summer day, a "closed" class 1 damper is a large open window.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

EN 1751 values from the 1999 edition as summarised by [Engineering ToolBox](https://www.engineeringtoolbox.com/ventilation-dampers-d_203.html); the standard was revised in 2024, so check the edition a certificate uses. AMCA classes: [Ruskin](https://www.ruskin.com/doc/id/3149). Our sums: $0.2 \times \sqrt{2.5} \times 2 \approx 0.63$ m³/s; $1.15 \times 0.63 \times 47 \approx 34$ kW; class 3: $0.008 \times 1.58 \times 2 \approx 0.025$ m³/s, about 1.4 kW.

</details>

**In one breath:** closed dampers leak at blade edges, jambs and shafts; EN 1751 classes 1–4 (at 100 Pa) and AMCA 1A–3 (at 1 in. w.g.) grade it; leakage grows with the square root of pressure, and a low-class "closed" outdoor-air damper can add tens of kilowatts.

## Actuators, spring return and end switches

The **actuator** turns the damper. Read four things on its data sheet:

- **Torque.** The damper maker states the torque needed per m² for that blade and seal. The actuator must exceed it with margin. Seals, sand in the bearings and a racked frame all raise it.
- **Control signal:** on/off, or modulating (0–10 V, 2–10 V, or a bus such as BACnet or Modbus).
- **[[Spring return|spring-return-actuator]]:** a spring drives the damper to a safe position when power is lost. For a FAHU outdoor-air damper, safe normally means **closed.** Then a power cut or a fire-alarm stop does not leave the unit open to weather or smoke.
- **End switches:** contacts that prove the damper reached open or closed.

**Why the end switch matters.** If the fan starts against a shut damper, the suction side is pulled towards the fan's **shut-off pressure.** That is often well above the 1000 Pa at which the casing's D class was tested (Ch 2). Panels bow, gaskets lift, doors pull open.

The rule: **open the damper, prove it, then start the fan.** On stop: fan first, then close.

```ng-steps
id: ch06-start-sequence
title: Safe start and stop of a FAHU with an outdoor-air damper
step: **Start request** from the BMS (schedule, or operator).
step: **Open the outdoor-air and exhaust dampers.** The actuators drive the blades open.
step: **Prove open:** the end switches close; only then is the fan allowed to start.
step: **Start the fan** and ramp it up.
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

**What does the end switch prove?** Most end switches sit inside the actuator. They prove that the actuator turned. They do not prove that every blade followed. If a linkage slips or a crank comes loose, the actuator's blade turns and the others do not. A switch on the driven blade at the far end of the linkage, or an airflow proof, closes that gap.

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

That built-in auxiliary switches report the actuator's own rotation is how they are made: they are cam switches on the actuator's output. The shut-off pressure of a fan comes from its curve at zero flow (Ch 0, *What a fan does*); the D-class test pressure is from Ch 2.

</details>

**In one breath:** size actuator torque for the blade, seals and sand with margin; fail the outdoor-air damper closed on spring return; prove it open before the fan starts; and remember that a switch in the actuator proves the actuator, not the blades.

## Mixing boxes and stratification

A **mixing box** brings outdoor and return air together before the filters of a mixing AHU. The mixed state is found by mass:

:::formula Adiabatic mixing
$h_m = x\,h_o + (1 - x)\,h_r$, and nearly the same for temperature

$x$ = outdoor-air mass fraction. Use enthalpy for the load and moisture.
:::

With 30 % outdoor air at 46 °C and return air at 24 °C, the mix is about 30.6 °C. But only if the streams really mix.

Two streams entering side by side stay layered for a long way. One side of the filter and coil sees hot, humid outdoor air. The other side sees cool return air. This **[[stratification]]** means:

- a coil that condenses heavily on one side and not the other;
- a mixed-air sensor that reads whichever layer it sits in;
- a control loop answering the wrong question.

Remedies: parallel blades aimed so the two streams hit each other; a static mixer (baffles that swirl the streams); enough distance before the coil; and an averaging sensor across the face.

A FAHU has no return air, so no mixing box. But it may still carry two streams side by side, such as a wheel **bypass.** The same layering applies.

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

**In one breath:** mixed air is the mass-weighted average of the two streams, but only after real mixing; layered streams wet one side of the coil and fool the sensor, so aim the streams into each other, add a mixer and average the sensor.

## Site walk

Stand beside an AHU with an outdoor-air damper. Photos stay on your phone.

1. **Find the damper and its actuator.** Read the actuator's label: torque, signal, spring return?
2. **Look at the blades.** Do neighbours turn the same way (parallel) or opposite ways (opposed)?
3. **Find the linkage.** Inside the airstream or outside the frame? Any sand on the joints?
4. **Find the end switch.** Is it inside the actuator, or on a blade?
5. **Ask what happens on a power cut.** Does the damper close? Ask to see it tested.

```ng-explain
id: ch06-explain-walk
prompt: After your walk, write on paper the blade type, the linkage position, where the end switch sits, and the one risk you would raise.
lines: 3
```

**In one breath:** at a real damper, read the actuator, name the blade type, find the linkage and the end switch, and ask to see the fail-safe position tested.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, 800 m from the sea. Each has an outdoor-air damper behind its sand-trap plenum and an exhaust damper on the upper deck.

**1 · Tender: reading the specification.** The damper clause (our wording of a typical one) asks for *motorised low-leakage dampers to EN 1751 class 3, aerofoil blades, modulating actuators with spring return*. Four traps:

- Class 3 is a **closed-blade** class. The clause says nothing about the casing class or the edition. State both.
- **Modulating** on a 100 % outdoor-air FAHU adds cost and little value: the damper is open or shut. Offer two-position with spring return, and say why.
- "Spring return" with no direction: state **fail closed** for outdoor air and exhaust.
- Linkage and bearings: the clause is silent. Offer **external linkage and sealed bearings** for a sand-exposed intake, and price them.

**2 · Submittal.** The value-engineered offer keeps nylon bearings and an in-airstream linkage, to save cost; the consultant accepts. The actuator offered gives 10 N·m, below the damper maker's torque for a 2 m² aerofoil damper with seals. Resubmit with a larger actuator and the torque sum.

**3 · Factory.** Check that the end switches are fitted and wired to the unit's panel, and that spring return is set to close.

**4 · Delivery and storage.** One damper frame arrives twisted; its blades bind at mid-stroke. A racked frame is replaced, not forced.

**5 · Installation.** On the fire-alarm test, one actuator drives **open** on power loss: its spring direction was set wrongly on site. All four are reset and retested.

**6 · Start-up.** During a BMS test the fan is started by hand before the damper opens. The suction-side panels bow and a door gasket is pulled from its groove. The end-switch interlock is added in hardware, so the fan cannot start on a closed damper.

**7 · First summer: the puzzle, solved.** FAHU-04's damper has its actuator on one blade shaft, and an in-airstream linkage drives the rest. During the shamal, sand packed the nylon bearings. The extra torque made a crank slip on its shaft. Now the actuator's blade opens fully, and its built-in end switch says "open". The other blades stay stuck at about 30 %.

So the BMS was telling the truth about the actuator, not about the damper. The fix: clean the bearings and fit sealed ones, move the linkage outside, pin the cranks, and add a stroke check of every blade to planned maintenance. The tender offer in stage 1 would have prevented it; the value engineering in stage 2 removed it.

```ng-explain
id: ch06-explain-project
prompt: On paper, write the compliance line for this project's damper clause (EN 1751 class 3, aerofoil, modulating, spring return), stating the casing class, two-position duty, fail-closed direction and external linkage.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The failure is imagined for this project. "Down by about a third" is not computed: it depends on the damper's curve at 30 % open and on the fan. That most blades at 30 % open add a large resistance follows from the authority model above.

</details>

**In one breath:** at tender, pin down the leakage class and edition, two-position duty, the fail-safe direction and sand-proof linkage; prove torque at submittal; check spring direction and end switches; never start the fan on a shut damper; and prove the blades, not just the actuator.
