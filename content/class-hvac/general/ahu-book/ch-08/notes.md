# Ch 8 · Heat recovery for humid fresh air

Ch 1 showed why this section earns its place: the project FAHU's coil would need about 390 kW on a 46 °C day with no recovery, and about 170 kW with a good [[enthalpy wheel]]. The exhaust air leaving the building is cool and fairly dry; the outdoor air coming in is hot and wet. A heat-recovery device lets one pre-treat the other. In the Gulf the best devices recover moisture as well as heat, because most of the night-time load and much of the daytime load is water. This chapter takes the wheel apart, compares it with plates, heat pipes and run-around coils, and shows the two things that most often go wrong: effectiveness quoted at the wrong conditions, and exhaust air leaking back into the supply.

:::tip You need from earlier
- Heat-exchanger effectiveness, ε = actual / maximum possible transfer (HVAC Mastery Ch 4)
- Enthalpy and humidity ratio of moist air (HVAC Mastery Ch 18)
- The FAHU's coil load on hot days and humid nights (Ch 1 of this book)
- Leakage through gaps, $\dot V \propto \sqrt{\Delta p}$ (Ch 6 of this book)
:::

## Effectiveness: sensible, latent and total

A recovery device's **effectiveness** is the energy it actually transfers divided by the most it could transfer if the supply air came all the way to the exhaust air's state. With supply mass flow $\dot m_s$ and the smaller of the two flows $\dot m_{min}$:

:::formula Effectiveness
$\varepsilon = \dfrac{\dot m_s\,(x_{s,in} - x_{s,out})}{\dot m_{min}\,(x_{s,in} - x_{e,in})}$

$x$ = dry-bulb temperature for **sensible**, humidity ratio for **latent**, enthalpy for **total** effectiveness. With balanced flows, $\dot m_s = \dot m_{min}$ and ε is just the fraction of the gap closed.
:::

AHRI 1061 defines the three effectivenesses this way and rates air-to-air exchangers (wheels, plates and heat pipes) on them ([AHRI Standard 1061-2023](https://www.ahrinet.org/system/files/2023-11/AHRI%20Standard%201061-2023%20SI.pdf)). The three numbers can differ a lot: a wheel can be 75 % sensible and 70 % latent; a plate or heat pipe can be 70 % sensible and **zero** latent. A clause that says "70 % efficiency" without saying which one, at which airflows and conditions, cannot be checked.

Back to the project unit, balanced flows, outdoor 95 kJ/kg and room exhaust 48 kJ/kg: a 75 % total effectiveness closes three quarters of the 47 kJ/kg gap, about 35 kJ/kg, bringing the supply to about 60 kJ/kg before the coil and recovering about $6.3 \times 35 \approx 220$ kW.

```ng-numerical
id: ch08-num-eff
title: Air leaving an enthalpy wheel
question: Outdoor air at {{ho}} kJ/kg meets room exhaust at {{he}} kJ/kg in a wheel with {{eps}} % total effectiveness (balanced flows). Find the supply enthalpy leaving the wheel.
var: ho | 85 | 105 | 1
var: he | 44 | 52 | 1
var: eps | 55 | 85 | 5
answer: ho - eps/100*(ho - he)
unit: kJ/kg
dp: 1
tol: 1
step: Gap $= {{ho}} - {{he}} = {{ho - he}}$ kJ/kg
step: $h_{s,out} = {{ho}} - {{eps}}/100 \times {{ho - he}} =$ **{{ho - eps/100*(ho - he):1}} kJ/kg**
```

```ng-mnemonic
id: ch08-three-questions
title: Before you trust "70 % efficient"
trick: **Which one, which flows, which day?**
meaning: Which effectiveness (sensible, latent or total), at which supply and exhaust flows, at which outdoor and room conditions.
prompt: What three things must a heat-recovery efficiency figure state?
```

**In one breath:** effectiveness is the share of the outdoor-to-exhaust gap a device closes, measured in temperature (sensible), humidity ratio (latent) or enthalpy (total), based on the smaller flow; always ask which one, at what flows and conditions.

## The enthalpy wheel, part by part

<figure class="fig" id="ch08-wheel">
<svg viewBox="0 0 360 210" role="img" aria-label="Face of an enthalpy wheel split into exhaust and supply halves, with a purge sector, seals, hub and belt drive" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="150" cy="105" r="88" class="u" stroke-width="2"/>
<path d="M62,105 H238" stroke-width="4"/>
<circle cx="150" cy="105" r="8" fill="currentColor"/>
<path d="M150,105 L230,70" stroke="#E0B400" stroke-width="2"/>
<path d="M238,105 A88,88 0 0 0 230,70 L150,105 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/>
<path d="M74,60 A88,88 0 0 1 120,22" stroke-width="1"/>
<path d="M118,16 L124,22 L116,26" stroke-width="1"/>
<path d="M238,105 C270,60 300,60 312,90 C320,120 290,150 238,140" stroke-dasharray="4 3"/>
<rect x="296" y="88" width="34" height="26" rx="3"/>
<g fill="currentColor" stroke="none">
<text x="96" y="60">exhaust out</text>
<text x="104" y="160">outdoor air in</text>
<text x="296" y="132">motor</text>
</g>
</svg>
<figcaption>An enthalpy wheel seen from the supply side: the upper half carries exhaust, the lower half outdoor air. The rotor turns from the exhaust side into the supply side through the purge sector (yellow). The centre seal (thick line) and rim seals separate the streams; a belt from the motor drives the rim.</figcaption>
</figure>

```ng-figure
id: ch08-wheel-parts
title: Label the enthalpy wheel
svg: ref: notes#ch08-wheel
caption: Tap each pin; then say which way the wheel must turn for the purge sector to work.
part: 112, 128 | Media (rotor) | Corrugated aluminium foil coated with a desiccant; thousands of small channels.
part: 205, 98 | Purge sector | A small wedge where outdoor air flushes exhaust out of the channels before they turn into the supply side.
part: 86, 105 | Centre seal | Brush or labyrinth seal across the face; with the rim seals it limits leakage between streams.
part: 150, 125 | Hub and bearings | Carries the rotor; bearing life and access matter on a 2 m wheel.
part: 280, 70 | Drive belt | Turns the rim from the motor; tension and wear checked in maintenance.
part: 313, 101 | Drive motor | Constant speed or on a VFD; speed sets the recovery.
```

```ng-draw
id: ch08-draw-wheel
title: Draw the wheel face
svg: ref: notes#ch08-wheel
time: 4
```

- **Media:** corrugated aluminium foil wound into a disc of small channels. A **sensible** wheel has bare aluminium; an **enthalpy** wheel has a desiccant coating (silica gel or a molecular sieve) that adsorbs water vapour from the humid stream and gives it up to the drier one. A molecular sieve with small pores (such as 3 Å) is chosen to take water while keeping larger odour molecules out.
- **Casing or cassette:** a steel frame that holds the rotor, the seals and the drive; large wheels come split in segments for transport.
- **Seals:** brush or labyrinth seals on the rim and across the centre line. They wear and need adjusting.
- **Purge sector:** a wedge where a little outdoor air blows through the channels just before they rotate into the supply side, flushing out the exhaust air trapped in them (carryover).
- **Drive:** a small motor and a belt round the rim; on a VFD the wheel speed can be turned down to reduce recovery.

```ng-explain
id: ch08-explain-desiccant
prompt: In three lines, explain how a desiccant-coated wheel moves water from the humid outdoor air to the drier exhaust air, and why a bare aluminium wheel cannot.
lines: 3
```

**In one breath:** an enthalpy wheel is a desiccant-coated foil rotor in a cassette, with rim and centre seals, a purge sector and a belt drive; the desiccant moves water from the wet stream to the dry one, which a bare sensible wheel cannot.

## Leakage between the streams: EATR and OACF

A wheel lets some exhaust air into the supply in two ways: **carryover** (air trapped in the channels as they rotate) and **seal leakage** (air pushed across the seals by the pressure difference). AHRI 1061 measures them with a tracer gas and reports two numbers:

- **[[EATR|exhaust-air-transfer-ratio]]** (exhaust air transfer ratio): the share of the supply air leaving the wheel that came from the exhaust, as a percentage.
- **OACF** (outdoor air correction factor): the entering outdoor airflow divided by the leaving supply airflow. An OACF of 1.05 means you must draw 5 % more outdoor air than you supply, because some leaks to the exhaust side.

Two design rules keep the leakage in the safe direction. **Pressure:** arrange the fans so that the supply side at the wheel is at a higher pressure than the exhaust side; then seal leakage runs from supply to exhaust (fresh air wasted) rather than exhaust to supply (dirty air reused). **Purge:** the purge sector only works if the wheel turns from the exhaust side, through the purge, into the supply side; turned the wrong way, it does nothing.

For a hospital, some exhaust streams (isolation rooms, laboratories) must never be recovered with a wheel, whatever its EATR: infection-control guidance and the consultant decide, and a plate, heat pipe or run-around coil is used instead.

```ng-mnemonic
id: ch08-push-fresh
title: Which way should a wheel leak?
trick: **Fresh pushes, foul pulls**
meaning: Keep the supply (fresh) side at the higher pressure at the wheel, so leakage goes from fresh to foul, never foul into fresh.
prompt: At a wheel, which stream should be at the higher pressure?
```

```ng-numerical
id: ch08-num-oacf
title: Outdoor air needed with an OACF
question: A FAHU must supply {{V}} m³/s. The wheel's OACF is {{f}}. How much outdoor air must enter the unit?
var: V | 2.0 | 8.0 | 0.5
var: f | 1.00 | 1.15 | 0.01
answer: V*f
unit: m³/s
dp: 2
tol: 1
step: $\dot V_{oa} = \text{OACF} \times \dot V_{supply} = {{f}} \times {{V}}$
step: $\dot V_{oa} =$ **{{V*f:2}} m³/s**
```

**In one breath:** wheels leak by carryover and across seals, measured as EATR (exhaust in the supply) and OACF (extra outdoor air needed); keep the supply side at higher pressure, turn the wheel through the purge in the right direction, and keep wheels off exhausts the infection-control rules forbid.

## Plates, heat pipes and run-around coils

```ng-compare
id: ch08-devices
title: Air-to-air recovery devices
cols: Recovers | Cross-leakage
row: Enthalpy wheel | heat + moisture, high | some (EATR); purge and pressure control it
row: Plate (aluminium) | heat only | very low; streams must be side by side
row: Enthalpy plate (membrane) | heat + some moisture | very low
row: Heat pipe | heat only | none through the tubes
row: Run-around coils | heat only, lower | none; streams can be far apart
```

A **plate exchanger** passes the two streams through alternate channels of a stack of thin plates: cross-flow (cheaper, lower effectiveness) or counterflow (higher). Aluminium plates recover heat only; membrane "enthalpy plates" pass some moisture. A **heat pipe** is a bank of sealed tubes with a refrigerant that boils at the warm end and condenses at the cool end: no moving parts and no leakage path, but sensible only. **Run-around coils** are two water coils, one in each stream, joined by a pumped glycol or water loop: the streams can be in different plant rooms, with zero cross-contamination, at a lower effectiveness and a pump to run.

In a Gulf FAHU the choice is usually between the wheel (best recovery, moisture included, leakage to manage) and a sensible device (no leakage, but none of the latent load, which on a humid night is two-thirds of it).

```ng-explain
id: ch08-explain-choice
prompt: In four lines, say which recovery device you would offer for a hotel FAHU and which for a hospital isolation-ward FAHU, and why.
lines: 4
```

**In one breath:** plates and heat pipes recover heat with little or no leakage, run-around coils join distant streams with none, and only wheels and membrane plates recover moisture; in the Gulf that latent share often decides for the wheel, unless the exhaust must never touch the supply.

## Unbalanced flows and speed control

Hospitals and hotels usually exhaust less air from the FAHU than they supply (toilet and kitchen extracts take the rest). If the exhaust through the wheel is only 80 % of the supply, the energy the wheel can move is limited by the smaller flow. At the same effectiveness of 75 %, the supply air's enthalpy now falls by only $0.75 \times 0.8 \times 47 \approx 28$ kJ/kg instead of 35, and the coil sees about 67 kJ/kg instead of 60. A selection printed at balanced flows overstates the recovery: ask for it at the real flows.

The wheel's speed sets how much it recovers. Turning it down (on a VFD) or stopping it is useful when recovery would **add** load: on a mild winter day in the Gulf, when the outdoor air is cooler and drier than the exhaust, running the wheel would warm and wet the supply. The BMS compares outdoor and exhaust enthalpy and slows or stops the wheel when recovery would hurt; a bypass damper (Ch 6) can also send outdoor air round it.

```ng-numerical
id: ch08-num-unbal
title: Recovery with less exhaust than supply
question: Outdoor air is 95 kJ/kg, exhaust 48 kJ/kg. The wheel's effectiveness is {{eps}} % and the exhaust is {{r}} % of the supply. Find the supply enthalpy leaving the wheel.
var: eps | 60 | 85 | 5
var: r | 60 | 100 | 5
answer: 95 - eps/100*r/100*47
unit: kJ/kg
dp: 1
tol: 1
step: Drop $= {{eps}}/100 \times {{r}}/100 \times 47 = {{eps/100*r/100*47:1}}$ kJ/kg
step: $h_{s,out} = 95 - {{eps/100*r/100*47:1}} =$ **{{95 - eps/100*r/100*47:1}} kJ/kg**
```

**In one breath:** with less exhaust than supply, recovery is limited by the smaller flow, so ask for selections at the real flows; slow or stop the wheel (or bypass it) when outdoor air is better than the exhaust.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, enthalpy wheels about 2.2 m across, exhaust from general areas only.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a heat recovery wheel with efficiency not less than 70 %*. The traps:

- **Which efficiency?** Sensible, latent or total, at which airflows and conditions? Offer total effectiveness at the project's real flows (exhaust 80 % of supply), and quote sensible and latent too.
- **Leakage:** no EATR or OACF limit is given. For a hospital, ask; offer a purge sector and state the EATR and OACF at the design pressure difference.
- **Which exhausts?** Confirm that no isolation-room or laboratory exhaust goes through the wheel; if it does, offer a run-around coil for that stream.
- **Size:** a 2.2 m wheel decides the unit's cross-section (Ch 1) and comes as a split cassette.

**2 · Submittal.** The wheel selection shows 78 % total at balanced flow. The consultant returns it: the exhaust is 80 % of the supply. At real flows the supply-side recovery is lower, and the coil selection (Ch 9) must be redone with the higher entering enthalpy.

**3 · Factory.** Check the purge sector is on the side where the rotor enters the supply, and that the drive motor's rotation matches it. Check seal adjustment and that the cassette splits where the GA shows.

**4 · Delivery and storage.** One wheel segment arrives with crushed media at the rim from a forklift tine. Crushed channels do not recover and can shed foil; the segment is replaced.

**5 · Installation.** The segments are joined on the roof and the belt fitted. On first run the wheel turns the wrong way: the purge now works backwards. The motor rotation is reversed.

**6 · Start-up.** Staff report a faint toilet-extract odour in corridors. Pressure readings at the wheel show the exhaust side 60 Pa **above** the supply side: the exhaust fan is pushing through the wheel. Balance dampers are reset so the supply side is higher, and the odour goes.

**7 · First summer.** After the shamal season the wheel's pressure drop has risen and its recovery fallen: the exhaust side has no filter and the media is coated with dust and lint. Clean to the maker's method and add a filter on the exhaust inlet of the wheel.

```ng-explain
id: ch08-explain-project
prompt: On paper, write the compliance line for this project's wheel clause (≥ 70 % efficiency), stating which effectiveness, at which flows, the EATR and OACF, and the purge sector.
lines: 5
```

**In one breath:** pin down which effectiveness at which flows and the leakage limits at tender, re-select the coil at real flows, check purge side and rotation in the factory and on site, keep the supply side at the higher pressure, and filter both sides of the wheel.
