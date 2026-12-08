# Ch 3 · The second law: refrigerators, heat pumps and COP

A split air conditioner pulls heat out of a room at 24 °C and throws it into a street at 40 °C. Heat never does that on its own; it always runs downhill, from hot to cold. The first law (Ch 1) is happy either way, because it only checks that the energy adds up. The second law is the rule that says which way heat flows by itself, what it costs to push it uphill, and the best any machine could ever do. Every COP on a selection sheet, every kW/TR target in a chiller plant and every "this claim is impossible" judgement comes from this chapter.

:::tip You need from earlier
- The first law for a cycle and for a steady-flow device (Ch 1)
- TR, kW and BTU/h conversions (Ch 1)
- Saturation tables, quality and the T–s dome (Ch 2)
- Temperature in kelvin and the ideal-gas equation (Class 11 Physics, Kinetic Theory)
:::

## What the first law cannot tell you

Drop a hot cup of tea in a cool room and it cools. Run the film backwards (the tea takes heat from the room and gets hotter) and the first law is still satisfied: energy is conserved both ways. Yet it never happens. A heater coil turns electric work into heat; no one has ever warmed a wire and got the electricity back. The first law is silent on **direction** and on **how much** of one form of energy can become another. That gap is what the second law fills.

The first law does rule out one fantasy, the **[[perpetual motion machine|perpetual-motion-machine]] of the first kind** (PMM-I): a device that gives out work continuously with no energy going in. Its mirror image, a device that swallows work continuously with no other energy appearing, is just as impossible.

Two ideas make the second law easy to state.

- A **[[thermal reservoir|thermal-reservoir]]** is a body so large that taking heat from it, or giving heat to it, does not change its temperature. The atmosphere, a lake and a cooling-tower basin act as reservoirs. One that gives heat is a **source**; one that takes heat is a **sink**.
- A **cyclic device** returns to its starting state again and again, so it can run for ever. Over one cycle its internal energy change is zero, so net heat in equals net work out.

```ng-explain
id: ch03-why-compressor
prompt: In three lines, explain why the first law alone cannot tell you that a refrigerator needs a compressor.
lines: 3
```

**In one breath:** the first law checks that energy balances but says nothing about which way a process runs. The second law is stated in terms of reservoirs (large bodies at fixed temperature) and cyclic devices.

## Heat engines and the Kelvin–Planck statement

A **[[heat engine|heat-engine]]** is a cyclic device that takes heat $Q_H$ from a hot source, delivers work $W$, and rejects the rest, $Q_L$, to a cold sink. A gas-engine generator, a steam power plant and a car engine all fit this picture. By the first law, $W = Q_H - Q_L$.

:::formula Thermal efficiency of a heat engine
$\eta = \dfrac{W}{Q_H} = 1 - \dfrac{Q_L}{Q_H}$
:::

Could an engine reject nothing, so that $\eta = 100\ \%$? Experience says no, and that experience is the **[[Kelvin–Planck statement|kelvin-planck-statement]]**: *no device working in a cycle can take heat from a single reservoir and turn all of it into work.* Every engine needs a sink. A machine that broke this rule would be a perpetual motion machine of the second kind (PMM-II).

:::skeleton Worked example: an engine-driven generator
**Given:** fuel heat in $Q_H = 2400$ kW; shaft output $W = 900$ kW.<br>
**To find:** thermal efficiency and heat rejected.<br>
**Formula:** $\eta = W/Q_H$; $Q_L = Q_H - W$ (1 mark)<br>
**Solution:** $\eta = 900/2400 = 0.375$; $Q_L = 2400 - 900 = 1500$ kW (1 mark)<br>
**Answer:** $\boxed{\eta = 37.5\ \%,\ Q_L = 1500\ \text{kW}}$ (1 mark)
:::

:::tip On site
That rejected heat is not useless. In a combined heat and power plant, engine jacket water and exhaust drive an absorption chiller (Ch 12), so the "waste" becomes cooling.
:::

```ng-numerical
id: ch03-engine-efficiency
title: Thermal efficiency of an engine
question: An engine takes {{QH}} kW of heat from burning fuel and delivers {{W}} kW of shaft work. Find its thermal efficiency in per cent.
var: QH | 2000 | 4000 | 200
var: W | 400 | 1200 | 100
answer: W/QH*100
unit: %
dp: 1
step: $\eta = \dfrac{W}{Q_H} = \dfrac{ {{W}} }{ {{QH}} }$
step: $\eta =$ **{{W/QH*100:1}} %**; heat rejected $= {{QH-W}}$ kW
```

**In one breath:** a heat engine turns part of the heat from a hot source into work and must reject the rest to a sink. Kelvin–Planck: no cyclic device turns heat from one reservoir fully into work.

## Refrigerators, heat pumps and the Clausius statement

Reverse the engine's arrows and you get a **refrigerator**: it takes heat $Q_L$ from a cold space, needs work $W$, and rejects $Q_H = Q_L + W$ to a warm sink. A **[[heat pump|heat-pump]]** is the same machine bought for the other end: the heat it delivers to a warm room. A reversing valve lets one split unit do both jobs.

```ng-figure
id: ch03-three-devices
title: Heat engine and refrigerator between two reservoirs
svg:
<svg viewBox="0 0 340 232" role="img" aria-label="Left: heat engine takes heat from a hot source, gives work and rejects heat to a cold sink. Right: refrigerator or heat pump takes heat from a cold space with work input and rejects heat to a hot body" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="10" width="130" height="32" rx="4" class="u"/><rect x="190" y="10" width="130" height="32" rx="4" class="u"/>
<rect x="20" y="190" width="130" height="32" rx="4"/><rect x="190" y="190" width="130" height="32" rx="4"/>
<circle cx="85" cy="116" r="24"/><circle cx="255" cy="116" r="24" stroke="#E0B400" stroke-width="2"/>
<path d="M85,42 V90 M80,82 L85,90 L90,82"/><path d="M85,140 V188 M80,180 L85,188 L90,180"/><path d="M109,116 H150 M142,111 L150,116 L142,121"/>
<path d="M255,190 V142 M250,150 L255,142 L260,150"/><path d="M255,92 V44 M250,52 L255,44 L260,52"/><path d="M322,116 H281 M289,111 L281,116 L289,121"/>
<g fill="currentColor" stroke="none">
<text x="34" y="31">Source at T<tspan font-size="8" dy="3">H</tspan></text><text x="42" y="211">Sink at T<tspan font-size="8" dy="3">L</tspan></text>
<text x="200" y="31">Warm body at T<tspan font-size="8" dy="3">H</tspan></text><text x="202" y="211">Cold space at T<tspan font-size="8" dy="3">L</tspan></text>
<text x="75" y="120" font-weight="bold">HE</text><text x="241" y="120" font-weight="bold" font-size="10">R/HP</text>
<text x="92" y="70">Q<tspan font-size="8" dy="3">H</tspan></text><text x="92" y="168">Q<tspan font-size="8" dy="3">L</tspan></text><text x="114" y="104">W</text>
<text x="262" y="84">Q<tspan font-size="8" dy="3">H</tspan></text><text x="262" y="152">Q<tspan font-size="8" dy="3">L</tspan></text><text x="312" y="104">W</text>
</g>
</svg>
caption: Left: a heat engine (HE) splits the heat from the source into work and rejected heat. Right: a refrigerator or heat pump (R/HP) uses work to lift heat from the cold side to the warm side.
part: 135, 26 | Hot source | Gives heat $Q_H$ to the engine; its temperature stays fixed.
part: 146, 116 | Work output | $W = Q_H - Q_L$; always less than $Q_H$ (Kelvin–Planck).
part: 290, 116 | Work input | The compressor's job: without it, no heat flows uphill (Clausius).
part: 255, 178 | Heat absorbed | $Q_L$ taken from the cold space: the refrigerating effect.
part: 255, 54 | Heat rejected | $Q_H = Q_L + W$: the heat pump's useful output.
```

```ng-draw
id: ch03-draw-three-devices
title: Draw the engine and the refrigerator between reservoirs
svg: ref: notes#ch03-three-devices
time: 3
```

For a machine that is bought for its heat, "efficiency" is the wrong word; we use the **[[coefficient of performance|coefficient-of-performance]]** (COP), useful heat divided by work. It is usually well above 1, because the machine moves heat rather than making it.

:::formula COP of a refrigerator and a heat pump
$\text{COP}_R = \dfrac{Q_L}{W} = \dfrac{Q_L}{Q_H - Q_L}$

$\text{COP}_{HP} = \dfrac{Q_H}{W} = \dfrac{Q_H}{Q_H - Q_L}$
:::

Since $Q_H = Q_L + W$, dividing by $W$ gives the link between them.

:::formula Heat pump vs refrigerator
$\text{COP}_{HP} = \text{COP}_R + 1$
:::

```ng-mnemonic
id: ch03-one-more
title: COP of a heat pump
trick: "**The heat pump gets one more**"
meaning: It delivers the heat it lifted **plus** the compressor work, so $\text{COP}_{HP} = \text{COP}_R + 1$.
meaning: So a heat pump always beats an electric heater, whose "COP" is exactly 1.
prompt: How is the COP of a heat pump related to the COP of the same machine as a refrigerator?
```

Again experience gives the law. Heat flows from cold to hot only when work (or other help) is supplied: the **[[Clausius statement|clausius-statement]]** says *no cyclic device can have as its only effect the transfer of heat from a colder body to a hotter one.* A refrigerator without a compressor motor would break it. The two statements are equivalent: hook a Clausius-breaking refrigerator to an ordinary engine that dumps its $Q_L$ into the same cold reservoir, and the pair becomes a machine taking heat from one reservoir and turning it all into work.

```ng-mnemonic
id: ch03-kp-clausius
title: Which statement is which?
trick: "**Kelvin–Planck runs the Plant, Clausius keeps it Cool**"
meaning: **Kelvin–Planck** is about heat engines (power plants): no engine with a single reservoir.
meaning: **Clausius** is about refrigerators: no heat lifted from cold to hot without work.
prompt: Which statement of the second law is about refrigerators?
```

The trade measures the same idea in its own units. The **[[energy efficiency ratio|energy-efficiency-ratio]]** (EER) is cooling in BTU/h per watt of input, so $\text{EER} = 3.412 \times \text{COP}$; chiller plants quote kW of input per TR, so $\text{kW/TR} = 3.517/\text{COP}$. Typical COPs: a domestic refrigerator 1–2, a split air conditioner about 3, a large water-cooled chiller 5–6 (0.6–0.7 kW/TR).

:::skeleton Worked example: a 1.5 TR split unit
**Given:** cooling 1.5 TR; electrical input 1.65 kW.<br>
**To find:** COP, EER, kW/TR and heat rejected outdoors.<br>
**Formula:** $\text{COP} = Q_L/W$; $\text{EER} = 3.412\,\text{COP}$; $Q_H = Q_L + W$ (1 mark)<br>
**Solution:** $Q_L = 1.5 \times 3.517 = 5.276$ kW; $\text{COP} = 5.276/1.65 = 3.20$ (1 mark)<br>
$\text{EER} = 18\,000/1650 = 10.9$; $1.65/1.5 = 1.10$ kW/TR; $Q_H = 6.93$ kW (1 mark)<br>
**Answer:** $\boxed{\text{COP} \approx 3.2}$, $\boxed{\text{EER} \approx 10.9}$, $\boxed{Q_H \approx 6.9\ \text{kW}}$
:::

:::tip COP is not efficiency
A COP of 3.2 does not mean "320 % efficient" or a broken first law. Energy in ($W + Q_L$) still equals energy out ($Q_H$).
:::

A heat pump also beats an electric heater for warming a room. If a room loses 6 kW, a heater must draw 6 kW; a heat pump with $\text{COP}_{HP} = 3.2$ draws $6/3.2 = 1.875$ kW, about 69 % less. On very cold days its COP falls (the lift is bigger and the outdoor coil needs defrosting), so many units carry a resistance back-up heater.

```ng-numerical
id: ch03-cop-from-rating
title: COP and EER from a rating plate
question: An air conditioner gives {{TR}} TR of cooling and draws {{P}} kW. Find its COP and EER.
var: TR | 1.0 | 2.0 | 0.25
var: P | 1.0 | 2.0 | 0.1
answer: TR*3.517/P
dp: 2
tol: 2
step: $Q_L = {{TR}} \times 3.517 = {{TR*3.517:3}}$ kW
step: $\text{COP} = Q_L/W = {{TR*3.517:3}}/{{P}} =$ **{{TR*3.517/P:2}}**
step: $\text{EER} = 3.412 \times \text{COP} = {{3.412*TR*3.517/P:1}}$ BTU/h per W
```

```ng-numerical
id: ch03-hp-vs-heater
title: Heat pump or electric heater?
question: A room loses {{L}} kW in winter. A heat pump that would have $\text{COP}_R = {{c}}$ as a refrigerator is used to heat it. Find the heat pump's power input.
var: L | 3 | 12 | 1
var: c | 2.0 | 4.0 | 0.2
answer: L/(c + 1)
unit: kW
dp: 2
step: $\text{COP}_{HP} = \text{COP}_R + 1 = {{c+1:1}}$
step: $W = Q_H/\text{COP}_{HP} = {{L}}/{{c+1:1}} =$ **{{L/(c+1):2}} kW** (a heater would draw {{L}} kW)
```

**In one breath:** a refrigerator and a heat pump are the same machine judged by different ends; $\text{COP}_R = Q_L/W$, $\text{COP}_{HP} = Q_H/W = \text{COP}_R + 1$. Clausius: heat goes from cold to hot only with work put in.

## Reversible and irreversible processes

A **[[reversible process|reversible-process]]** can be run backwards so that both the system and its surroundings return exactly to where they started, leaving no trace. It must be [[quasi-static|quasi-static]] (a chain of equilibrium states) and free of every dissipative effect. No real process is reversible; it is the limit we measure real ones against.

What spoils reversibility is an **[[irreversibility|irreversibility]]**. The common ones are friction, heat transfer across a finite temperature difference, unrestrained expansion (gas or liquid rushing through a valve), mixing of different fluids or temperatures, and electrical resistance. A refrigeration system has all of them: friction in the compressor, a valve that throttles the liquid, and coils that need the refrigerant colder than the air it cools and hotter than the air it heats.

Engineers split them into two kinds. **Internal** irreversibilities happen inside the working fluid (friction, throttling). **External** ones happen between the fluid and its reservoirs (heat transfer across a temperature difference). A process free of internal ones is *internally reversible*; that is the meaning of "ideal compression" on the p–h chart.

```ng-fill
id: ch03-irreversibilities
title: Where a refrigeration system loses
cols: Irreversibility | Where it happens
row: Unrestrained expansion | [[expansion valve (throttling)]]
row: Friction | [[compressor, pipes, fans]]
row: Heat transfer across ΔT | [[evaporator and condenser coils]]
row: Mixing | [[return and outdoor air in a mixing box]]
```

**In one breath:** a reversible process leaves no trace when run backwards; friction, finite-ΔT heat transfer, throttling and mixing make real processes irreversible. Internal losses live in the fluid, external ones between the fluid and its reservoirs.

## The Carnot principle and the absolute temperature scale

Which refrigerator working between two fixed reservoirs has the highest COP? The answer is the **[[Carnot principle|carnot-principle]]**, two corollaries of the second law:

1. No refrigerator between two reservoirs has a higher COP than a reversible one between the same reservoirs.
2. All reversible refrigerators between the same two reservoirs have the same COP, whatever the refrigerant.

The proof is by contradiction, the classic 5-mark derivation.

```ng-derive
id: ch03-derive-carnot-principle
title: Prove the Carnot principle for refrigerators
prompt: An irreversible refrigerator I and a reversible refrigerator R both take $Q_L$ from a cold reservoir at $T_L$ and reject heat to a hot reservoir at $T_H$. Assume $\text{COP}_I > \text{COP}_R$ and show that this leads to a violation of the Kelvin–Planck statement.
time: 8
check: Same $Q_L$ and $\text{COP}_I > \text{COP}_R$ give $W_I < W_R$, so $Q_{H,I} < Q_{H,R}$ | 1
check: Run R backwards as an engine: it takes $Q_{H,R}$, gives $W_R$, rejects $Q_L$ | 1
check: Let R drive I: the cold reservoir gains and loses $Q_L$, so it is unchanged | 1
check: Net: heat $Q_{H,R} - Q_{H,I}$ from the hot reservoir alone becomes net work $W_R - W_I$ | 1
check: That breaks Kelvin–Planck, so $\text{COP}_I \le \text{COP}_R$ | 1
```

Because the best COP depends only on the two reservoirs, it can depend only on their temperatures. Kelvin used this to define the **[[thermodynamic temperature scale|thermodynamic-temperature-scale]]**: for a reversible cycle, $Q_H/Q_L = T_H/T_L$, with T in kelvin. That is the kelvin scale you already use, and it hands us the Carnot limits.

:::formula Carnot (reversible) limits
$\eta_C = 1 - \dfrac{T_L}{T_H}$

$\text{COP}_{R,C} = \dfrac{T_L}{T_H - T_L}$

$\text{COP}_{HP,C} = \dfrac{T_H}{T_H - T_L}$

T in kelvin, always.
:::

```ng-mnemonic
id: ch03-cold-over-gap
title: Carnot COP in three words
trick: "**Cold over the gap**"
meaning: Refrigerator: $T_L$ (the cold one) over the gap $T_H - T_L$.
meaning: Heat pump: **hot over the gap**, $T_H/(T_H - T_L)$. Both in kelvin.
prompt: What is the Carnot COP of a refrigerator in terms of $T_L$ and $T_H$?
```

Easy use first. Evaporating at −10 °C and condensing at 40 °C: $\text{COP}_{R,C} = 263.15/50 = 5.26$ and $\text{COP}_{HP,C} = 6.26$. No refrigerant and no compressor can beat 5.26 between those temperatures.

Two lessons follow. The COP rises when $T_L$ rises and when $T_H$ falls, because the gap shrinks. It tends to zero as $T_L$ approaches absolute zero (deep cold is very expensive) and grows without limit as $T_L$ approaches $T_H$. A heat pump's Carnot COP lies between 1 and infinity.

```ng-graph
id: ch03-carnot-cop-graph
title: Carnot COP against evaporating temperature
x: evaporating temperature (°C) | -40 | 20
y: COP | 0 | 20
curve: refrigerator | (x + 273.15)/(tH - x)
curve: heat pump | (tH + 273.15)/(tH - x)
slider: tH | condensing temperature $t_H$ (°C) | 30 | 60 | 1 | 40
preset: Water-cooled | tH=38
preset: Air-cooled, hot day | tH=55
note: Raising the evaporating temperature or lowering the condensing temperature both shrink the gap and lift the COP; the heat-pump curve always sits exactly 1 above.
```

:::skeleton Worked example: checking an inventor's claim
**Given:** a claimed 5 kW of cooling for 0.6 kW of input, cold room at −5 °C, ambient 35 °C.<br>
**To find:** whether the claim is possible.<br>
**Formula:** $\text{COP}_{R,C} = T_L/(T_H - T_L)$ (1 mark)<br>
**Solution:** claimed $\text{COP} = 5/0.6 = 8.33$; $\text{COP}_{R,C} = 268.15/40 = 6.70$ (1 mark)<br>
**Answer:** $8.33 > 6.70$: $\boxed{\text{impossible}}$; at least $5/6.70 = 0.75$ kW is needed. (1 mark)
:::

:::tip Kelvin, not Celsius
$263/50$ is right; $-10/50$ is nonsense. Temperature *differences* are the same in K and °C, single temperatures are not.
:::

```ng-numerical
id: ch03-min-power
title: Minimum power for a cooling load
question: A cold space at {{tL}} °C needs {{Q}} kW of cooling and heat is rejected to surroundings at {{tH}} °C. Find the least possible power input.
var: Q | 2 | 20 | 1
var: tL | -30 | 10 | 5
var: tH | 30 | 50 | 5
answer: Q*(tH - tL)/(tL + 273.15)
unit: kW
dp: 3
step: $\text{COP}_{R,C} = \dfrac{ {{tL+273.15:2}} }{ {{tH-tL}} } = {{(tL+273.15)/(tH-tL):3}}$
step: $W_\text{min} = Q/\text{COP}_{R,C} =$ **{{Q*(tH - tL)/(tL + 273.15):3}} kW**
```

**In one breath:** a reversible refrigerator has the highest COP and all reversible ones share it, so it depends only on the temperatures: $\text{COP}_{R,C} = T_L/(T_H - T_L)$, in kelvin. Any claim above it is impossible.

## Real temperatures and second-law efficiency

The Carnot formula is only as good as the temperatures you feed it. Heat flows only down a temperature difference, so the refrigerant must evaporate colder than the thing it cools and condense hotter than the air or water that carries heat away. To keep a room at 24 °C, the coil supplies air at about 13 °C and the refrigerant boils at about 5 °C. Approximate evaporating temperatures: comfort cooling 0–10 °C, chilled cold stores −10 to 2 °C, domestic freezers about −25 °C, frozen food −35 °C.

The condensing side is where the cooling medium matters. Outdoor air at 40 °C warms as it crosses the coil and is a poor conductor, so an air-cooled condenser runs at about 55 °C. Cooling-tower water arrives near the outdoor wet-bulb, say 32 °C, carries heat well and warms only a few kelvin, so a water-cooled condenser can run at about 40 °C. With evaporation at 5 °C, the Carnot COP is $278.15/50 = 5.56$ (0.63 kW/TR) air-cooled but $278.15/35 = 7.95$ (0.44 kW/TR) water-cooled: 30 % less power. That is why large plants are water-cooled.

Real machines fall short of Carnot even between the right temperatures. The ratio is the **[[second-law efficiency|second-law-efficiency]]**:

:::formula Second-law efficiency
$\eta_{II} = \dfrac{\text{COP}_\text{actual}}{\text{COP}_\text{Carnot}} = \dfrac{W_\text{min}}{W_\text{actual}}$

Same two temperatures in both COPs.
:::

Good chillers reach about 0.6–0.7; small units 0.3–0.5. A water-cooled chiller with COP 5.4 between 5 °C and 40 °C has $\eta_{II} = 5.4/7.95 = 0.68$.

:::tip On site
Every kelvin off the condensing temperature counts: near these conditions the Carnot COP rises by roughly 3 % per kelvin ($1/(T_H - T_L) = 1/35$). Dirty condenser coils, fouled tubes and recirculating hot air on a rooftop all raise the condensing temperature and the bill.
:::

```ng-numerical
id: ch03-second-law-eff
title: Second-law efficiency of a real unit
question: A unit evaporates at {{tL}} °C, condenses at {{tH}} °C and has a measured COP of {{c}}. Find its second-law efficiency.
var: tL | 0 | 10 | 1
var: tH | 35 | 50 | 1
var: c | 2.0 | 4.5 | 0.1
answer: c*(tH - tL)/(tL + 273.15)
dp: 3
step: $\text{COP}_C = \dfrac{ {{tL+273.15:2}} }{ {{tH-tL}} } = {{(tL+273.15)/(tH-tL):3}}$
step: $\eta_{II} = {{c}}/{{(tL+273.15)/(tH-tL):3}} =$ **{{c*(tH - tL)/(tL + 273.15):3}}**
```

**In one breath:** the refrigerant must be colder than the space and hotter than the condensing medium, so real temperature gaps are wider than the room-to-outdoors gap. Water-cooled condensing narrows the gap; $\eta_{II} = \text{COP}/\text{COP}_C$ shows how close a machine gets.

## The reversed Carnot cycle and why we cannot build it

The reversible refrigerator has a concrete form, the **[[reversed Carnot cycle|reversed-carnot-cycle]]**: two isentropic and two isothermal processes.

```ng-figure
id: ch03-carnot-pv-ts
title: Reversed Carnot cycle on p–v and T–s
svg:
<svg viewBox="0 0 340 214" role="img" aria-label="Reversed Carnot cycle: on p–v a curved four-sided loop, on T–s a rectangle between the two temperatures" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,12 V190 H160"/><path d="M26,20 L30,12 L34,20"/><path d="M152,186 L160,190 L152,194"/>
<path d="M190,12 V190 H330"/><path d="M186,20 L190,12 L194,20"/><path d="M322,186 L330,190 L322,194"/>
<path d="M150,160 Q130,135 120,62" class="u" stroke-width="2"/>
<path d="M120,62 Q80,58 50,35" stroke="#E0B400" stroke-width="2.5"/>
<path d="M50,35 Q53,95 62,120" class="u" stroke-width="2"/>
<path d="M62,120 Q90,150 150,160" stroke-width="2"/>
<rect x="225" y="140" width="80" height="50" fill="currentColor" opacity="0.08" stroke="none"/>
<rect x="225" y="60" width="80" height="80" fill="#E0B400" opacity="0.25" stroke="none"/>
<path d="M305,140 V60" class="u" stroke-width="2"/><path d="M305,60 H225" stroke="#E0B400" stroke-width="2.5"/><path d="M225,60 V140" class="u" stroke-width="2"/><path d="M225,140 H305" stroke-width="2"/>
<path d="M190,60 H225 M190,140 H225" stroke-dasharray="3 3"/>
<g fill="currentColor" stroke="none">
<text x="12" y="20">p</text><text x="150" y="207">v</text><text x="172" y="20">T</text><text x="318" y="207">s</text>
<text x="154" y="172">1</text><text x="125" y="58">2</text><text x="38" y="34">3</text><text x="48" y="132">4</text>
<text x="309" y="152">1</text><text x="309" y="56">2</text><text x="214" y="56">3</text><text x="214" y="152">4</text>
<text x="166" y="64">T<tspan font-size="8" dy="3">H</tspan></text><text x="166" y="144">T<tspan font-size="8" dy="3">L</tspan></text>
<text x="257" y="104">W</text><text x="252" y="172">Q<tspan font-size="8" dy="3">L</tspan></text>
</g>
</svg>
caption: 1–2 isentropic compression, 2–3 isothermal heat rejection at $T_H$, 3–4 isentropic expansion, 4–1 isothermal heat absorption at $T_L$. On T–s the loop is a rectangle: the area under 4–1 is $Q_L$, the rectangle is $W$.
part: 132, 123 | Isentropic compression 1–2 | Temperature rises from $T_L$ to $T_H$ with no heat flow.
part: 82, 53 | Isothermal compression 2–3 | Heat $Q_H$ rejected at $T_H$; the piston must creep.
part: 54, 86 | Isentropic expansion 3–4 | Temperature falls from $T_H$ to $T_L$.
part: 98, 145 | Isothermal expansion 4–1 | Heat $Q_L$ absorbed from the cold space at $T_L$.
part: 285, 82 | Net work | Rectangle area $(T_H - T_L)(s_1 - s_4)$.
part: 285, 165 | Refrigerating effect | Area under 4–1: $T_L(s_1 - s_4)$.
```

On T–s the heat in any reversible process is the area under it (you will see why in the next section), so the COP falls straight out of the rectangle.

```ng-derive
id: ch03-derive-carnot-cop
title: Derive the Carnot COP from the T–s diagram
prompt: Sketch the reversed Carnot cycle on T–s and derive $\text{COP}_R$ and $\text{COP}_{HP}$ in terms of $T_L$ and $T_H$.
time: 6
check: Rectangle 1-2-3-4 with isentropes 1–2, 3–4 and isotherms 2–3 at $T_H$, 4–1 at $T_L$ | 1
check: $Q_L = T_L(s_1 - s_4)$, area under 4–1 | 1
check: $Q_H = T_H(s_1 - s_4)$ and $W = Q_H - Q_L = (T_H - T_L)(s_1 - s_4)$ | 1
check: $\text{COP}_R = T_L/(T_H - T_L)$ | 1
check: $\text{COP}_{HP} = T_H/(T_H - T_L)$; depends on temperatures only | 1
```

**With a gas** the cycle cannot be built. The isentropic parts need a piston moving very fast and the isothermal parts one moving dead slow, in the same stroke; isothermal heat transfer needs huge areas or endless time; and friction is never zero. Real air cycles swap the isotherms for constant-pressure processes (the Bell–Coleman cycle, Ch 7).

**With a vapour** the isotherms come for free: inside the dome, boiling and condensing happen at constant temperature *and* pressure. Two problems remain, and fixing them turns Carnot into the cycle every refrigerator uses.

```ng-steps
id: ch03-carnot-to-vcr
title: From reversed Carnot to the practical vapour cycle
svg:
<svg viewBox="0 0 320 222" role="img" aria-label="T–s dome with a Carnot rectangle, then dry compression with a superheat horn and a throttling line" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,12 V205 H310"/><path d="M36,20 L40,12 L44,20"/><path d="M302,201 L310,205 L302,209"/>
<path d="M70,195 C85,130 120,60 165,40 C210,60 245,130 260,195" class="u" stroke-width="2.5"/>
<g fill="currentColor" stroke="none"><text x="22" y="20">T</text><text x="298" y="220">s</text></g>
<g data-step="1"><path d="M109.6,150 H220.4 V95 H109.6 Z" stroke-width="2"/><g fill="currentColor" stroke="none"><text x="224" y="166">1</text><text x="206" y="88">2</text><text x="98" y="88">3</text><text x="98" y="166">4</text></g></g>
<g data-step="2"><path d="M220.4,150 H246.6 V70"/><path d="M220.4,95 C232,86 240,78 246.6,70" stroke="#E0B400" stroke-width="2"/><path d="M220.4,95 L246.6,70 L246.6,95 Z" fill="#E0B400" opacity="0.35" stroke="none"/><g fill="currentColor" stroke="none"><text x="252" y="160">1′</text><text x="252" y="70">2′</text><text x="258" y="88" font-size="10">superheat</text><text x="258" y="100" font-size="10">horn</text></g></g>
<g data-step="3"><path d="M109.6,95 C112,115 117,135 126,150" stroke-dasharray="4 3" stroke-width="2"/><g fill="currentColor" stroke="none"><text x="128" y="166">4′</text></g></g>
<g data-step="4"><path d="M126,150 H246.6" class="u" stroke-width="3"/><g fill="currentColor" stroke="none"><text x="140" y="140" font-size="10">evaporation 4′–1′</text></g></g>
</svg>
step: **Carnot with a vapour.** Evaporate 4–1 and condense 2–3 inside the dome; compress 1–2 and expand 3–4 isentropically.
step: **Dry compression.** Start compression from saturated vapour 1′, not a wet mixture. The discharge 2′ is superheated, and the extra triangle above $T_H$, the **superheat horn**, is extra work.
step: **Throttle instead of expander.** Replace the turbine 3–4 by a valve 3–4′ at constant enthalpy. It is cheap and reliable but irreversible, so a little refrigerating effect and all the expansion work are lost.
step: **The result** is the standard vapour compression cycle 1′–2′–3–4′ (Ch 8): slightly worse COP than Carnot, but it can actually be built.
```

The first problem is **[[wet compression|wet-compression]]**. In the Carnot cycle, point 1 is a wet mixture. Liquid drops trapped by the rising piston can break valves; in a fast compressor they have no time to evaporate, so the end state is unpredictable; and liquid washes the oil off the cylinder walls. So compression starts from dry saturated vapour, and the discharge is superheated: the **[[superheat horn|superheat-horn]]** is the price. The second problem is the expander: the work it would recover from a liquid is small, and a two-phase turbine is hard to build and lubricate. A simple [[throttling]] valve replaces it.

How much do the two fixes cost? With R-134a between −10 °C and 40 °C (Ch 2 tables), the Carnot cycle has $s_1 - s_4 = s_g(40) - s_f(40) = 1.7111 - 1.1905 = 0.5206$ kJ/kg K, so $Q_L = 263.15 \times 0.5206 = 137.0$ and $W = 50 \times 0.5206 = 26.0$ kJ/kg: COP 5.26. The dry-compression, throttled cycle gives $Q_L = 392.7 - 256.4 = 136.3$ and $W = 426.2 - 392.7 = 33.5$ kJ/kg: COP 4.07, or $\eta_{II} = 0.77$. Most of the loss is extra compressor work.

```ng-explain
id: ch03-why-dry-compression
prompt: In three lines, explain why practical systems compress dry vapour instead of the wet mixture of the Carnot cycle, and what it costs.
lines: 3
```

**In one breath:** the reversed Carnot cycle is a rectangle on T–s with $\text{COP} = T_L/(T_H - T_L)$. With a vapour, dry compression (superheat horn) and a throttle valve replace the wet compressor and the expander, giving the practical vapour compression cycle.

## Entropy: the property behind the second law

Take any cycle and add up the small heat transfers $\delta Q$, each divided by the absolute temperature at which it crosses the boundary. Clausius showed that the sum is never positive, the **[[Clausius inequality|clausius-inequality]]**:

:::formula Clausius inequality
$\oint \dfrac{\delta Q}{T} \le 0$

Equal to zero for a reversible cycle; negative for an irreversible one.
:::

For a reversible cycle the sum is zero, so $\delta Q/T$ along a reversible path depends only on the end states. Anything that depends only on the state is a property, and this one is **[[entropy|entropy]]**:

:::formula Entropy
$dS = \left(\dfrac{\delta Q}{T}\right)_\text{rev}$

S in kJ/K; specific entropy s in kJ/kg K.
:::

Turn it round, $\delta Q_\text{rev} = T\,dS$, and the heat in a reversible process is the area under its line on T–s. A reversible adiabatic process has $dS = 0$: it is [[isentropic|isentropic]].

Easy cases first. When a pure substance changes phase at constant T, $\Delta s = h_{fg}/T$. Ice melting at 0 °C: $\Delta s = 333.5/273.15 = 1.22$ kJ/kg K. R-134a boiling at −10 °C: $206.0/263.15 = 0.7828$ kJ/kg K, exactly the $s_{fg}$ in the Ch 2 table. For a liquid or solid with constant c, $\Delta s = c\ln(T_2/T_1)$. For an ideal gas, combining $T\,ds = dh - v\,dp$ with $dh = c_p\,dT$ and $pv = RT$ gives:

:::formula Entropy change of an ideal gas
$s_2 - s_1 = c_p\ln\dfrac{T_2}{T_1} - R\ln\dfrac{p_2}{p_1}$

Air: $c_p = 1.005$, $R = 0.287$ kJ/kg K.
:::

:::skeleton Worked example: is this compressor reversible?
**Given:** air compressed adiabatically from 100 kPa, 20 °C to 400 kPa, 180 °C.<br>
**To find:** $\Delta s$, and what it says about the compressor.<br>
**Formula:** $\Delta s = c_p\ln(T_2/T_1) - R\ln(p_2/p_1)$ (1 mark)<br>
**Solution:** $\Delta s = 1.005\ln(453.15/293.15) - 0.287\ln 4 = 0.4377 - 0.3979$ (1 mark)<br>
**Answer:** $\boxed{\Delta s \approx +0.040\ \text{kJ/kg K}}$: adiabatic yet entropy rose, so the compressor is irreversible (friction). An isentropic one would stop at about 162 °C. (1 mark)
:::

```ng-numerical
id: ch03-ideal-gas-ds
title: Entropy change of air
question: Air goes from 100 kPa, 20 °C to {{p2}} kPa, {{t2}} °C. Find its entropy change ($c_p = 1.005$, $R = 0.287$ kJ/kg K).
var: p2 | 300 | 600 | 50
var: t2 | 150 | 250 | 10
answer: 1.005*ln((t2 + 273.15)/293.15) - 0.287*ln(p2/100)
unit: kJ/kg K
dp: 4
tol: 3
step: $c_p\ln\dfrac{T_2}{T_1} = 1.005\ln\dfrac{ {{t2+273.15:2}} }{293.15} = {{1.005*ln((t2 + 273.15)/293.15):4}}$
step: $R\ln\dfrac{p_2}{p_1} = 0.287\ln{{p2/100:1}} = {{0.287*ln(p2/100):4}}$
step: $\Delta s =$ **{{1.005*ln((t2 + 273.15)/293.15) - 0.287*ln(p2/100):4}} kJ/kg K**
```

**In one breath:** the Clausius inequality makes $(\delta Q/T)_\text{rev}$ a property, entropy. Heat in a reversible process is the area under its T–s line; $\Delta s = h_{fg}/T$ for a phase change and $c_p\ln(T_2/T_1) - R\ln(p_2/p_1)$ for an ideal gas.

## Entropy generation and lost work

In an isolated system entropy can only grow or, in the reversible limit, stay the same. Every irreversibility *creates* entropy, the **[[entropy generation|entropy-generation]]** $S_\text{gen}$, and the entropy balance of any system reads: change = entropy carried in by heat ($Q/T$) + $S_\text{gen}$, with $S_\text{gen} \ge 0$.

:::formula Increase of entropy principle
$\Delta S_\text{isolated} = S_\text{gen} \ge 0$
:::

Take heat $Q$ flowing from room air at $T_H$ to a coil at $T_L$. The air loses $Q/T_H$ of entropy, the coil gains $Q/T_L$, which is more, so $S_\text{gen} = Q(1/T_L - 1/T_H)$. A bigger temperature difference generates more entropy. For 10 kW from air at 25 °C to refrigerant at 5 °C, $S_\text{gen} = 10(1/278.15 - 1/298.15) = 0.00241$ kW/K.

Why care about a number in kW/K? Because entropy generated in a refrigerator costs work. Apply the first law and the entropy balance to a refrigerator taking $Q_L$ at $T_L$ and rejecting to surroundings at $T_0$.

```ng-derive
id: ch03-derive-lost-work
title: Show that every entropy generated costs work
prompt: A refrigerator takes $Q_L$ from a space at $T_L$, uses work $W$ and rejects $Q_H$ to surroundings at $T_0$. Using the first law and an entropy balance, show that $W = Q_L\left(\dfrac{T_0}{T_L} - 1\right) + T_0 S_\text{gen}$.
time: 6
check: First law: $Q_H = Q_L + W$ | 1
check: Entropy balance on the cycle: $Q_H/T_0 - Q_L/T_L = S_\text{gen}$ | 1
check: Substitute $Q_H$ and multiply by $T_0$: $W = Q_L(T_0/T_L - 1) + T_0 S_\text{gen}$ | 2
check: First term $= W_\text{min}$ (Carnot); second $=$ lost work, zero only if reversible | 1
```

:::formula Lost work
$W_\text{actual} = W_\text{min} + W_\text{lost}$

$W_\text{lost} = T_0 S_\text{gen}$

$T_0$ = surroundings temperature, K.
:::

This is the **[[lost work|lost-work]]**: each kW/K of entropy generated anywhere in the plant costs $T_0$ kW of extra compressor power. It is the second-law way to find where a chiller wastes energy.

:::skeleton Worked example: where the power goes
**Given:** a cold room at −5 °C; cooling 10 kW; power 3.2 kW; surroundings 35 °C.<br>
**To find:** $S_\text{gen}$, lost work and $\eta_{II}$.<br>
**Formula:** $S_\text{gen} = Q_H/T_0 - Q_L/T_L$; $W_\text{lost} = T_0 S_\text{gen}$ (1 mark)<br>
**Solution:** $Q_H = 13.2$ kW; $S_\text{gen} = 13.2/308.15 - 10/268.15 = 0.00554$ kW/K (1 mark)<br>
$W_\text{lost} = 308.15 \times 0.00554 = 1.71$ kW; $W_\text{min} = 10(308.15/268.15 - 1) = 1.49$ kW (1 mark)<br>
**Answer:** $\boxed{W_\text{lost} \approx 1.71\ \text{kW}}$, $\boxed{\eta_{II} = 1.49/3.2 \approx 0.47}$; check $1.49 + 1.71 = 3.2$ kW.
:::

:::tip On site
Chiller selection sheets list the evaporator and condenser **approach** (refrigerant temperature minus leaving water, and so on). A smaller approach means less entropy generated in the heat exchangers and lower kW/TR, bought with a bigger, dearer heat exchanger.
:::

```ng-numerical
id: ch03-sgen-coil
title: Entropy generated in a cooling coil
question: A coil removes {{Q}} kW from air at {{tA}} °C into refrigerant boiling at {{tR}} °C. Treating both as reservoirs, find the entropy generated in W/K.
var: Q | 2 | 20 | 1
var: tA | 20 | 30 | 1
var: tR | 0 | 10 | 1
answer: 1000*Q*(1/(tR + 273.15) - 1/(tA + 273.15))
unit: W/K
dp: 2
tol: 3
step: $S_\text{gen} = Q\left(\dfrac{1}{T_L} - \dfrac{1}{T_H}\right) = {{Q*1000}}\left(\dfrac{1}{ {{tR+273.15:2}} } - \dfrac{1}{ {{tA+273.15:2}} }\right)$
step: $S_\text{gen} =$ **{{1000*Q*(1/(tR + 273.15) - 1/(tA + 273.15)):2}} W/K**
```

**In one breath:** irreversibilities generate entropy, and $S_\text{gen} \ge 0$ for every real process. In a refrigerator $W = W_\text{min} + T_0 S_\text{gen}$, so every bit of entropy generated is paid for in compressor power.
