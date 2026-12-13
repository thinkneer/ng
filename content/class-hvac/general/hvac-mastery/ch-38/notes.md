# Ch 38 · Chilled-water plants: pumping, ΔT, thermal storage and optimisation

A chiller on its own cools nothing. It needs pumps to move the water, pipes and valves to share it between coils, controls to decide how many machines run, and, in many Gulf plants, a tank of cold water or ice to carry the afternoon peak. Most of the complaints a technical engineer hears about "the chillers" are really plant problems: water that comes back too cold, pumps that never slow down, a second chiller that starts when the first is only half loaded. This chapter treats the plant as one machine. You will lay out the two common pumping arrangements, size pumps from the system curve, trace the low-ΔT problem to its causes, size thermal storage, and judge where a plant's kilowatts really go. Ch 39 then scales the same ideas up to district cooling.

:::tip You need from earlier
- Chilled-water flow from load and ΔT, $\dot m = \dot Q/(c_p\Delta T)$, and kW/TR (Ch 36–37)
- The system curve, $\Delta p \propto Q^2$, and fan or pump power (Ch 5)
- Lift and why condenser water temperature sets chiller power (Ch 37)
- Sensible and latent heat (Ch 2)
:::

## The plant on one page: flow, ΔT and where the kilowatts go

Every chilled-water plant obeys one energy balance. The cooling delivered to the coils equals the water's mass flow times its specific heat times the temperature rise it picks up:

:::formula Cooling carried by chilled water
$\dot Q = \dot m\, c_p\, \Delta T$

$\dot Q$ kW, $\dot m$ kg/s (≈ L/s), $c_p$ = 4.19 kJ/kg K, $\Delta T$ = return minus supply, K. Slip: the same load at half the ΔT needs twice the flow.
:::

Flow and ΔT trade against each other. A 1000 TR load (3517 kW) needs 153 L/s at a ΔT of 5.5 K but only 105 L/s at 8 K. Many Gulf office and hotel plants are now designed for supply near 5.5 °C and return near 13 °C (a ΔT of about 7–8 K, *typical*), and [[district cooling|district-cooling]] networks push the ΔT higher still, because every litre that does not have to be pumped saves pipe size, pump power and money.

The second number on the page is the **whole-plant** efficiency. The chillers are only part of it: chilled-water pumps, condenser-water pumps and cooling-tower fans all draw power too.

:::formula Whole-plant kW/TR
$\text{kW/TR}_\text{plant} = \dfrac{\sum P}{\text{TR delivered}}$

$\sum P$ = chillers + chilled-water pumps + condenser-water pumps + tower fans, all measured at the same moment. Slip: quoting the chiller's kW/TR as the plant's.
:::

A water-cooled plant with chillers at 0.58 kW/TR, chilled-water pumps at 0.06, condenser-water pumps at 0.07 and towers at 0.04 runs at **0.75 kW/TR** as a plant. The auxiliaries are a fifth of the total, and unlike the chiller they are entirely in the designer's hands: pipe sizes, ΔT, pump control and tower selection set them. A [[chiller]] brochure can only promise its own share.

```ng-numerical
id: ch38-plant-kwtr
title: Whole-plant kW/TR from four meters
question: A plant delivers {{TR}} TR. The meters read: chillers {{Pc}} kW, chilled-water pumps {{Pp}} kW, condenser-water pumps {{Pw}} kW, tower fans {{Pt}} kW. Find the whole-plant kW/TR.
var: TR | 1000 | 3000 | 100
var: Pc | 500 | 1800 | 50
var: Pp | 40 | 150 | 10
var: Pw | 50 | 180 | 10
var: Pt | 30 | 120 | 10
let: P = Pc + Pp + Pw + Pt
answer: P/TR
unit: kW/TR
dp: 3
tol: 1
step: $P = {{Pc}} + {{Pp}} + {{Pw}} + {{Pt}} = {{P}}$ kW
step: $\text{kW/TR} = {{P}}/{{TR}} =$ **{{P/TR:3}} kW/TR**
```

**In one breath:** chilled water carries $\dot m c_p \Delta T$, so a bigger ΔT means less flow for the same cooling. Judge a plant by its whole-plant kW/TR, chillers plus pumps plus towers; the auxiliaries are often a fifth of it and are set by the design.

## Constant primary, variable secondary

The oldest robust layout separates two jobs. Each chiller has its own constant-speed **primary pump** that pushes the evaporator's design flow through it whenever it runs. The building has **secondary pumps**, usually variable-speed, that send water to the coils as their two-way valves call for it. The two loops meet at a short, open pipe between the supply and return headers: the **[[decoupler]]** (or bridge). Because it has almost no pressure drop, the two pump sets cannot fight each other. This is **[[primary-secondary pumping|primary-secondary-pumping]]**.

<figure class="fig" id="ch38-ps-plant">
<svg viewBox="0 0 340 230" role="img" aria-label="Primary-secondary chilled-water plant: two chillers with primary pumps on the left, a decoupler pipe in the middle, a secondary pump and a coil with a two-way valve on the right" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="75" width="50" height="50"/>
<rect x="80" y="75" width="50" height="50"/>
<path d="M45,75 V40 M105,75 V40 M45,40 H300 V90" class="u" stroke-width="2.5"/>
<path d="M45,125 V190 M105,125 V190 M45,190 H300 V140" stroke-width="2.5"/>
<circle cx="45" cy="160" r="8"/>
<circle cx="105" cy="160" r="8"/>
<circle cx="210" cy="40" r="9" fill="none"/>
<path d="M160,40 V190" stroke="#E0B400" stroke-width="3"/>
<rect x="285" y="90" width="30" height="50"/>
<path d="M290,98 L310,106 L290,114 L310,122 L290,130"/>
<path d="M292,158 L308,172 V158 L292,172 Z"/>
<g fill="currentColor" stroke="none">
<text x="30" y="90">CH-1</text>
<text x="90" y="90">CH-2</text>
<text x="230" y="32">Supply</text>
<text x="230" y="206">Return</text>
<text x="166" y="118">Decoupler</text>
<text x="180" y="72">Secondary pump</text>
<text x="245" y="118">Coil</text>
<text x="205" y="170">2-way valve</text>
<text x="40" y="212">Primary pumps</text>
</g>
</svg>
<figcaption>Our sketch of a primary–secondary plant. The decoupler (yellow) carries the difference between primary and secondary flow.</figcaption>
</figure>

```ng-figure
id: ch38-ps-figure
title: Reading a primary–secondary plant
svg: ref: notes#ch38-ps-plant
caption: Tap each part: what does it do, and what flows through it?
part: 45, 115 | Chiller CH-1 | Its evaporator always sees its design flow from its own primary pump.
part: 105, 160 | Primary pump | Constant speed, staged on and off with its chiller.
part: 160, 160 | Decoupler | Carries primary minus secondary flow; direction tells you surplus or deficit.
part: 210, 40 | Secondary pump | Variable speed, holds a differential pressure out in the building.
part: 300, 115 | Cooling coil | Takes the cooling the room asks for.
part: 300, 165 | Two-way valve | Throttles the coil's flow; this is what makes the secondary flow vary.
```

```ng-draw
id: ch38-draw-ps
title: Draw a primary–secondary plant
svg: ref: notes#ch38-ps-plant
time: 5
```

The decoupler is the plant's honest witness. If the chillers' primary flow is larger than the building's secondary flow, the surplus runs down the decoupler from supply to return: cold water bypasses the building and comes back to the chillers, lowering their return temperature. If the building pulls more than the primary pumps make, **[[deficit flow]]** runs the other way, up the decoupler from return to supply, and warm return water mixes into the supply the coils receive.

:::formula Supply temperature with deficit flow
$T_\text{s} = \dfrac{\dot m_p T_\text{ch} + (\dot m_s - \dot m_p)\,T_\text{r}}{\dot m_s}$

$\dot m_p$ primary flow at chiller leaving temperature $T_\text{ch}$; $\dot m_s$ secondary flow; $T_\text{r}$ building return. Only when $\dot m_s > \dot m_p$.
:::

With 150 L/s of primary water at 5.5 °C and a building pulling 180 L/s, 30 L/s of 11 °C return water joins the supply: $(150 \times 5.5 + 30 \times 11)/180 = 6.4$ °C. The coils now receive warmer water, their valves open further, secondary flow rises again and the mixing gets worse. The cure is to start another chiller and primary pump, or better, to find out why the building wants so much water (the low-ΔT section below).

```ng-mnemonic
id: ch38-decoupler-direction
title: Which way is the decoupler flowing?
trick: **Down is dull, up is trouble**
meaning: Supply → return (down the bridge): surplus primary flow, only a waste of pumping.
meaning: Return → supply (up the bridge): deficit flow, warm water mixes into the coils' supply.
prompt: What does flow from return to supply in the decoupler mean?
```

```ng-numerical
id: ch38-blend
title: Supply temperature with deficit flow
question: Chillers deliver {{mp}} L/s at 5.5 °C. The building pulls {{ms}} L/s and returns water at {{Tr}} °C. Find the supply temperature the coils receive.
var: mp | 100 | 300 | 10
var: ms | 320 | 400 | 10
var: Tr | 10 | 14 | 0.5
let: d = ms - mp
answer: (mp*5.5 + d*Tr)/ms
unit: °C
dp: 2
tol: 1
step: Deficit flow $= {{ms}} - {{mp}} = {{d}}$ L/s, from return to supply
step: $T_s = \dfrac{ {{mp}} \times 5.5 + {{d}} \times {{Tr}} }{ {{ms}} } =$ **{{(mp*5.5 + d*Tr)/ms:2}} °C**
```

**In one breath:** primary pumps give each chiller its design flow, variable secondary pumps serve the building, and the decoupler carries the difference. Flow down the decoupler is surplus; flow up it is deficit, which warms the supply and starts a spiral.

## Variable primary flow

Since chillers' controls learned to tolerate changing evaporator flow, many plants drop the primary pumps' constant flow and let one set of variable-speed pumps push water through both the chillers and the building. This is **[[variable primary flow]]** (VPF). It saves a set of pumps, plant-room space and, above all, pump energy, because no water is pumped round the decoupler for nothing.

It brings three duties the designer and the commissioning engineer must respect:

1. **Minimum evaporator flow.** Each chiller has a lowest flow below which its tubes can freeze or its controls trip (often around 30–60 % of design, *typical*; read the maker's figure). A **[[minimum-flow bypass]]**, a modulating valve between supply and return headers controlled by a flow meter, keeps the running chillers above it at low load.
2. **Rate of flow change.** A chiller controls leaving water by sensing it; if flow through it changes too fast, it overshoots or trips. The maker gives a safe rate (often around 10 % of design flow per minute, *typical*).
3. **Staging transients.** When a second chiller's isolation valve opens, flow through the first one suddenly halves. Sequences open the new valve slowly and stage on measured load and flow, not only on supply temperature.

```ng-compare
id: ch38-ps-vs-vpf
title: Primary–secondary vs variable primary
cols: Primary–secondary | Variable primary
row: Chiller flow | constant | varies, above minimum
row: Pumps | two sets | one set
row: Waste | decoupler surplus | bypass at low load only
row: Controls | simple, forgiving | careful staging
row: Low ΔT | deficit, warm supply | more chillers on flow
```

:::tip On site: the bypass valve that never closes
A minimum-flow bypass that is left open, or whose flow meter reads wrong, turns a VPF plant into a constant-flow plant that wastes pump energy and lowers the chillers' ΔT. During commissioning, check that it is shut at moderate load and opens only near the minimum flow.
:::

```ng-explain
id: ch38-explain-vpf
prompt: In three lines, explain why a VPF plant needs a minimum-flow bypass and why it should be shut most of the time.
lines: 3
```

**In one breath:** variable primary flow uses one set of variable-speed pumps through chillers and building, saving pumps and energy. Respect each chiller's minimum flow (bypass valve), its safe rate of flow change and the flow jump when a chiller stages on.

## Pumps, the system curve and control head

A pump delivers what the system curve lets it. The **[[pump curve]]** (head against flow at one speed) falls as flow rises; the [[system curve]] rises with flow squared. They meet at the operating point. The pump's power follows from the head it makes:

:::formula Pump shaft power
$P = \dfrac{\rho\, g\, H\, Q}{\eta}$

$P$ W, $\rho$ = 1000 kg/m³, $H$ m of water, $Q$ m³/s, $\eta$ pump efficiency. 1 m of water ≈ 9.81 kPa.
:::

A pump moving 400 L/s against 35 m at 75 % efficiency takes $1000 \times 9.81 \times 35 \times 0.4/0.75 = 183$ kW, about 245 hp.

For a variable-speed pump the **[[affinity laws]]** say how flow, head and power change with speed $N$: $Q \propto N$, $H \propto N^2$, $P \propto N^3$. That cube is the reason variable-speed pumping is so attractive: half the flow in a pure friction system needs only an eighth of the power.

A real chilled-water system is not pure friction. The secondary pump holds a differential-pressure setpoint across the far coil and its valve, so even at low flow the pump must still make that pressure: the **[[control head]]**. The system curve becomes

:::formula System curve with control head
$H = H_0 + (H_d - H_0)\left(\dfrac{Q}{Q_d}\right)^2$

$H_0$ control head (the DP setpoint), $H_d$ design head at design flow $Q_d$.
:::

With $H_0$ at 30 % of $H_d$, half flow needs $0.30 + 0.70 \times 0.25 = 0.475$ of design head, so the power (at constant efficiency) is $0.5 \times 0.475 = 0.24$ of design: about twice the "cube law" eighth. That is why the position of the differential-pressure sensor matters. Put it at the plant and the setpoint must cover the whole pipe run at design, so $H_0$ is large. Put it near the far end and the setpoint only covers the last coil and valve. ASHRAE 90.1 makes the point in its own way: variable-flow pumps must draw no more than 30 % of design power at 50 % flow, and the DP setpoint may be no more than 110 % of what the design flow needs at the sensor ([ASHRAE 90.1-2019 §6.5.4.2, Oregon BCD training](https://www.oregon.gov/bcd/codes-stand/Documents/90.1-2019-HVAC-training.pdf); check the edition your authority adopts).

```ng-graph
id: ch38-pump-power
title: Pump power against flow, with control head
x: Flow fraction Q/Qd | 0 | 1
y: Power fraction P/Pd | 0 | 1
curve: With control head | x*(h0 + (1 - h0)*x^2)
curve: Pure cube law | x^3
slider: h0 | Control head $H_0/H_d$ | 0 | 0.6 | 0.05 | 0.3
preset: Sensor at the far coil | h0=0.15
preset: Sensor in the plant room | h0=0.5
note: The bigger the control head, the further the real curve sits above the cube law. Constant pump efficiency assumed.
```

```ng-derive
id: ch38-derive-pump-fraction
title: Derive the part-flow power of a pump with control head
prompt: Starting from $P = \rho g H Q/\eta$ and the system curve with control head, show that at constant efficiency $P/P_d = x\,[h_0 + (1-h_0)x^2]$, where $x = Q/Q_d$ and $h_0 = H_0/H_d$.
time: 6
check: Write $P/P_d = (H/H_d)(Q/Q_d)$ at constant $\eta$ | 1
check: Divide the system curve by $H_d$: $H/H_d = h_0 + (1-h_0)x^2$ | 1
check: Multiply: $P/P_d = x[h_0 + (1-h_0)x^2]$ | 1
check: Check limits: $h_0 = 0$ gives $x^3$; $x = 1$ gives 1 | 1
```

```ng-mnemonic
id: ch38-affinity
title: The affinity laws
trick: **One, two, three: flow, head, power**
meaning: Flow goes with speed to the power **1**, head with speed to the power **2**, power with speed to the power **3**.
prompt: How do flow, head and power change with pump speed?
```

```ng-numerical
id: ch38-pump-kw
title: Pump power at design and at part flow
question: A secondary pump moves {{Q}} L/s against {{H}} m at {{eta}} % efficiency. Find its design power, then its power at 50 % flow if the control head is {{h0}} % of design head (same efficiency).
var: Q | 100 | 600 | 20
var: H | 20 | 45 | 1
var: eta | 65 | 85 | 1
var: h0 | 10 | 50 | 5
let: P = 9.81*H*Q/eta*100/1000
let: f = 0.5*(h0/100 + (1 - h0/100)*0.25)
answer: P
unit: kW
dp: 1
tol: 2
step: $P_d = \dfrac{1000 \times 9.81 \times {{H}} \times {{Q/1000:3}} }{ {{eta/100:2}} } =$ **{{P:1}} kW**
step: At half flow: $0.5\,[{{h0/100:2}} + {{1 - h0/100:2}} \times 0.25] = {{f:3}}$, so about {{P*f:1}} kW
```

**In one breath:** pump power is $\rho g H Q/\eta$; with variable speed it would fall with the cube of flow, but the control head held by the DP setpoint keeps it higher. Put the DP sensor far out and keep its setpoint low.

## Low ΔT syndrome

Almost every large chilled-water plant suffers from it at some point: the water comes back only 3–5 K warmer than it left, when the design said 7–8 K. This is **[[low ΔT syndrome|low-delta-t-syndrome]]**, and the chillers are almost never the cause. The coils and valves are.

The consequence follows from $\dot Q = \dot m c_p \Delta T$. Take a plant of four 1000 TR chillers, each designed for 105 L/s at an 8 K ΔT. On an afternoon the building needs 2400 TR, which three chillers could carry. But it returns water at only 5 K above supply, so it needs

$$\dot m = \frac{2400 \times 3.517}{4.19 \times 5} = 403\ \text{L/s}$$

Three chillers' primary pumps give only 315 L/s, so a primary–secondary plant runs in deficit: about 88 L/s of return water mixes into the supply. The fourth chiller and its pump must start, and all four now run at 60 % load, where the plant's auxiliaries cost the most per ton. In a VPF plant the chillers see the low ΔT directly and must be staged on flow, with the same result. In district cooling, the provider bills for it (Ch 39).

The usual causes, in the order an experienced engineer checks them:

- **Three-way valves** or open bypasses that send supply water straight to return.
- **Coil valves that cannot close** against the pump's pressure, or are oversized and hunt; a **[[pressure-independent control valve]]** (PICV) holds the coil's flow whatever the pressure around it.
- **Fouled or wrongly selected coils**: a coil selected for 7/12 °C water cannot make a 5.5/13.5 °C ΔT however it is controlled.
- **Air-side setpoints colder than the coil can make**, so the valve sits wide open all day.
- **Lower supply temperature than design**: colder water does not make a coil take more heat per litre once its air side limits it.
- **Bad sensors** in the BMS, which make the problem look worse or better than it is.

```ng-mnemonic
id: ch38-low-dt-causes
title: Where low ΔT comes from
trick: **Three-way, wide open, wrong coil, too cold**
meaning: **Three-way** valves and bypasses; valves **wide open** (oversized, cannot close, setpoints unreachable); the **wrong coil** (fouled or selected for another ΔT); supply water **too cold**.
prompt: Name four causes of low ΔT syndrome.
```

```ng-steps
id: ch38-low-dt-hunt
title: Hunting a low ΔT
step: **Trend it:** plant supply, return, flow and load for a week; confirm the sensors against a calibrated probe.
step: **Find the bypasses:** three-way valves, open decoupler valves, manual bypasses left after flushing.
step: **Rank the coils:** compare each AHU's return water temperature; the coldest returns are the culprits.
step: **Check each culprit:** valve size and authority, actuator stroke, air-side setpoint, coil fouling, strainer.
step: **Fix and prove:** replace or re-tune valves (PICVs), clean coils, correct setpoints, then trend the ΔT again.
```

```ng-fill
id: ch38-low-dt-fill
title: Low ΔT: cause and fix
cols: Symptom | Likely cause | Fix
row: Return near supply at light load | [[three-way valve or open bypass]] | convert to two-way, close bypass
row: One AHU returns 8 °C water | [[valve wide open, setpoint unreachable]] | reset setpoint, check coil
row: ΔT falls as pump speed rises | [[valves cannot close against pressure]] | PICVs or lower DP setpoint
row: ΔT low on all coils, old plant | [[fouled coils or strainers]] | clean, then retest
```

```ng-numerical
id: ch38-low-dt-flow
title: How much extra water a low ΔT costs
question: A building needs {{TR}} TR. The plant was designed for an 8 K ΔT but the building returns water only {{dt}} K above supply. Find the flow it draws and the extra flow over design.
var: TR | 1000 | 4000 | 100
var: dt | 3.5 | 6.5 | 0.5
let: m = TR*3.517/(4.19*dt)
let: md = TR*3.517/(4.19*8)
answer: m
unit: L/s
dp: 0
tol: 2
step: $\dot m = \dfrac{ {{TR}} \times 3.517}{4.19 \times {{dt}} } =$ **{{m:0}} L/s**
step: At 8 K it would be {{md:0}} L/s, so {{(m/md - 1)*100:0}} % more water is pumped
```

**In one breath:** low ΔT means more flow for the same cooling, so more chillers and pumps run at poor part load. It comes from three-way valves, open bypasses, valves that are wide open or cannot close, wrong or fouled coils and over-cold supply; hunt it coil by coil.

## Thermal energy storage: shifting the peak

A Gulf cooling load has a sharp afternoon peak and a much lower night. **[[Thermal energy storage|thermal-energy-storage]]** (TES) makes cold when the load is low and spends it at the peak, so the chillers can be smaller, the grid sees a flatter demand, and the plant has a reserve if a chiller trips.

Two media dominate. **Chilled water** stores only sensible heat: each kilogram warmed through the plant's ΔT gives $c_p \Delta T$, about 33.5 kJ at 8 K. **Ice** stores the latent heat of melting, about 334 kJ/kg, ten times more, so the tank is far smaller; the price is that the chiller must make it at around −5 °C evaporating or colder, which lowers its capacity and COP while charging.

:::formula Storage size
$E = \dot Q \times t$ (TR-h or kWh); 1 TR-h = 3.517 kWh = 12 660 kJ

Water: $m = \dfrac{E}{c_p\,\Delta T\,\varepsilon}$; ice: $m = \dfrac{E}{h_{sf}\,\varepsilon}$, $h_{sf}$ ≈ 334 kJ/kg. $\varepsilon$ = fraction of the store you can really use.
:::

To store 10 000 TR-h (35 170 kWh) in chilled water at an 8 K ΔT with 90 % usable, the tank must hold $35\,170 \times 3600/(4.19 \times 8 \times 0.9) \approx 4.2$ million kg, about **4200 m³**. As ice, the same energy needs about 420 t of ice: roughly a tenth of the mass, before the space for the ice-making coils and the water around them.

A chilled-water tank works because warm water floats on cold. Water enters and leaves through slow-velocity **diffusers** at the top and bottom, so the warm return sits on the cold supply with a thin mixed layer between them, the **[[thermocline]]**. Charging moves the thermocline up; discharging moves it down. A **[[stratified tank|stratified-tank]]** is only as good as its thermocline is thin.

<figure class="fig" id="ch38-tes-tank">
<svg viewBox="0 0 300 220" role="img" aria-label="Stratified chilled-water storage tank: warm water above, a thin thermocline band in the middle and cold water below, with diffusers at the top and bottom" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="90" y="15" width="120" height="190"/>
<rect x="91" y="100" width="118" height="20" fill="#E0B400" fill-opacity="0.35" stroke="none"/>
<path d="M90,100 H210 M90,120 H210" stroke="#E0B400" stroke-width="2"/>
<path d="M100,30 H200 M100,190 H200" class="u" stroke-width="3"/>
<path d="M100,30 H40 M200,190 H260" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="110" y="65">Warm water</text>
<text x="110" y="160">Cold water</text>
<text x="216" y="114">Thermocline</text>
<text x="4" y="22">Top diffuser</text>
<text x="210" y="214">Bottom diffuser</text>
</g>
</svg>
<figcaption>Our sketch of a stratified chilled-water tank. Charging pushes the thermocline up; discharging lets it fall.</figcaption>
</figure>

```ng-figure
id: ch38-tes-figure
title: Inside a stratified storage tank
svg: ref: notes#ch38-tes-tank
caption: Tap each layer and each diffuser.
part: 180, 85 | Warm layer | Return water from the building, about 13 °C, lighter so it floats.
part: 150, 110 | Thermocline | The thin mixed layer; it moves up as the tank charges.
part: 190, 140 | Cold layer | Supply water, about 5 °C, drawn off at the bottom at the peak.
part: 150, 30 | Top diffuser | Slow, wide inlet so warm water spreads without stirring.
part: 150, 190 | Bottom diffuser | Cold water in (charging) and out (discharging).
```

```ng-draw
id: ch38-draw-tank
title: Draw a stratified storage tank
svg: ref: notes#ch38-tes-tank
time: 3
```

**Full storage** carries the whole peak from the store with chillers off; **[[partial storage]]** runs the chillers all day at a steady output and lets the store cover the rest. The cheapest partial strategy, **load levelling**, sizes the chillers at the day's average load:

:::formula Load-levelling chiller size
$\dot Q_\text{ch} = \dfrac{\text{daily cooling (TR-h)}}{24\ \text{h}}$; storage $= \sum (\text{load} - \dot Q_\text{ch})$ over the hours the load exceeds it

Ice charging lowers chiller capacity: check it at the charging temperature.
:::

A building that needs 1000 TR for 8 night hours, 2000 TR for 8 shoulder hours and 3000 TR for 8 afternoon hours uses 48 000 TR-h a day. Levelled chillers of 2000 TR replace a 3000 TR peak plant, and the store must hold $8 \times (3000 - 2000) = 8000$ TR-h, which the chillers make back in the 8 night hours at $2000 - 1000 = 1000$ TR spare.

The Gulf has used storage at every scale. Burj Khalifa's plant makes ice slurry at night, off-peak, and melts it in the afternoon or if a chiller fails ([Alfa Laval](https://www.alfalaval.com/media/stories/industries/worlds-tallest-building-stays-cool-with-innovative-ice-storage-system)). Empower's planned 47 000 RT plant at Dubai Science Park includes TES "that significantly reduce peak load pressure on the state power grid" ([Dubai Media Office, 18 Aug 2025](https://mediaoffice.ae/en/news/2025/august/18-08/empower-signs-a-contract-to-design-its-new-district)). Tabreed's chief executive has described storage holding the equivalent of 20–30 MW for a 2–3 hour peak, a peak-shifting pilot in Abu Dhabi with the Abu Dhabi Distribution Company, and chiller capital savings of 30 % rising to as much as 50 % with more tanks; those are the company's claims, not measured results ([Zawya Projects interview, undated](https://zawya.com/projects/utilities/interview-district-cooling-can-be-a-game-changer-for-energy-storage-says-tabreed-ceo-r4zj68gl)).

:::tip On site: a tank that will not stratify
If the tank's supply temperature creeps up long before the store should be empty, the thermocline has thickened: diffuser velocities too high, a charging flow above design, or a chiller supplying warmer water than the bottom of the tank. Trend the tank's temperature sensors top to bottom during one full charge and discharge.
:::

```ng-numerical
id: ch38-tank-volume
title: Size a chilled-water storage tank
question: A plant must store {{E}} TR-h in chilled water with a ΔT of {{dt}} K and {{eps}} % of the volume usable. Find the tank volume in m³ (1000 kg per m³).
var: E | 2000 | 20000 | 1000
var: dt | 6 | 10 | 1
var: eps | 80 | 95 | 5
let: kJ = E*12660
let: m = kJ/(4.19*dt*eps/100)
answer: m/1000
unit: m³
dp: 0
tol: 2
step: $E = {{E}} \times 12\,660 = {{kJ:0}}$ kJ
step: $m = \dfrac{ {{kJ:0}} }{4.19 \times {{dt}} \times {{eps/100:2}} } = {{m:0}}$ kg
step: $V \approx$ **{{m/1000:0}} m³**
```

**In one breath:** storage makes cold off-peak and spends it at the peak. Chilled water stores $c_p\Delta T$ (about 34 kJ/kg at 8 K) in a stratified tank; ice stores about 334 kJ/kg but costs chiller capacity to make. Load levelling sizes chillers at the daily average and stores the rest.

## Optimising a running plant

Once a plant is built, its kW/TR is decided by its controls. Three levers matter most.

**Chilled-water supply reset.** A warmer supply lowers [[lift]] and saves chiller power, but makes the coils need more water and the pumps more power. The best reset watches the valves: if no coil valve is nearly wide open, the supply is colder than anyone needs, so raise it a little; if several are wide open, lower it. This "**[[trim and respond|trim-and-respond]]**" logic is written out in ASHRAE Guideline 36, whose 2021 edition added sequences for central chilled- and hot-water plants ([ASHRAE Journal, 14 Sep 2021](https://www.ashrae.org/news/ashraejournal/guideline-36-2021-what-s-new-and-why-it-s-important)); the current edition is Guideline 36-2024 ([ANSI webstore](https://webstore.ansi.org/standards/ashrae/ashraeguideline362024)). ASHRAE 90.1 also requires supply-temperature reset on plants above 300 000 Btu/h, about 25 TR, with exceptions (same Oregon BCD training, §6.5.4.4). In the humid Gulf, reset has a limit: warmer water dries the air less, so watch space humidity before pushing it far.

**Condenser-water temperature.** Colder tower water lowers lift and chiller power, but needs more tower fan power, and in the Gulf the high wet-bulb puts a floor under it. The best setpoint is where one more kilowatt of fan saves less than one kilowatt of chiller. A common rule is that each kelvin colder saves roughly 1.5–3 % of chiller power (*typical*; take the chiller's own data), so the answer changes with load and weather and is best found by trending the sum of chiller and tower power.

**[[Chiller staging|chiller-staging]].** Run the number of chillers that gives the lowest total plant power, not the fewest. Variable-speed centrifugals are often most efficient well below full load (Ch 37), so two machines at 60 % may beat one at 100 % plus its high lift. Stage on measured load and flow, with time delays so the plant does not cycle.

:::tip On site: you cannot optimise what you cannot measure
A kW/TR figure is only as good as its flow meter and its two temperature sensors. With a 5.5 K ΔT, a 0.1 K error in each sensor and a 2 % flow error give about 3 % uncertainty in the cooling, more than many optimisation savings. ASHRAE Guideline 22 covers instrumentation for monitoring chilled-water plant efficiency; the current edition is 2025 ([ANSI webstore](https://webstore.ansi.org/standards/ashrae/ashraeguideline222025)). Matched, calibrated sensors come first.
:::

```ng-numerical
id: ch38-tower-tradeoff
title: Colder condenser water: saving or loss?
question: Chillers draw {{Pc}} kW. Lowering condenser water by 1 K saves {{s}} % of chiller power but raises tower fan power from {{Pt}} kW by {{u}} %. Find the net change in plant power (negative = saving).
var: Pc | 400 | 1500 | 50
var: s | 1.5 | 3.0 | 0.5
var: u | 10 | 40 | 5
var: Pt | 30 | 120 | 10
let: dC = -Pc*s/100
let: dT = Pt*u/100
answer: dC + dT
unit: kW
dp: 1
tol: 2
step: Chiller: $-{{Pc}} \times {{s/100:3}} = {{dC:1}}$ kW
step: Towers: $+{{Pt}} \times {{u/100:2}} = +{{dT:1}}$ kW
step: Net: **{{dC + dT:1}} kW** (negative means lower the setpoint)
```

**In one breath:** reset chilled-water supply from valve positions (trim and respond, ASHRAE Guideline 36), set condenser water where extra fan power stops paying, and stage chillers for the lowest total plant power. Measure flow and ΔT accurately first.
