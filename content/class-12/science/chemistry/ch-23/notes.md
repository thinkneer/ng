# Practical · Heat changes and cell voltage

Two measurements, one theme: the energy of a reaction. In the first you catch it as heat, with a beaker, some cotton wool and a thermometer. In the second you read it as a voltage, and watch it slip as the solution is diluted.

:::tip You need from earlier
- **[[Enthalpy]], $q=mc\,\Delta T$:** Class 11 Chemistry.
- **The Daniell cell and the Nernst equation:** Ch 2.
- **Hydrogen bonds and negative deviation from Raoult's law:** Ch 1.
- **Logarithms to base 10:** log 0.1 = −1.
:::

## A calorimeter from two beakers

Heat leaks. So stand a small beaker on a wooden block inside a large one, pack the gap with cotton wool, and cover it with cardboard. The wool and the trapped air are [[insulators|insulator]]. That is your **[[calorimeter]]**.

```ng-figure
id: beaker-calorimeter
title: The home-made calorimeter
svg:
<svg viewBox="0 0 336 210" role="img" aria-label="Home-made calorimeter: a small beaker on a block inside a large one, packed with cotton wool, with lid, thermometer and stirrer" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="196" width="160" height="4" fill="currentColor" fill-opacity="0" stroke="none"/><path d="M30,196H190" stroke-width="1"/><path d="M26,60H30V200H190V60H194"/><rect x="70" y="192" width="80" height="8" fill="currentColor" fill-opacity="0.25"/><path d="M55.0,74.0q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M54.9,85.4q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M35.2,96.8q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M35.9,108.2q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M52.4,119.6q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M50.2,131.0q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M48.7,142.4q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M40.8,153.8q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M47.3,165.2q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M47.3,176.6q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M46.8,188.0q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M157.5,74.0q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M163.5,85.4q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M162.7,96.8q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M169.9,108.2q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M175.9,119.6q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M174.9,131.0q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M166.0,142.4q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M163.8,153.8q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M159.9,165.2q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M154.8,176.6q4,-6 8,0t-4,5" stroke-width="0.9"/><path d="M154.6,188.0q4,-6 8,0t-4,5" stroke-width="0.9"/><rect x="72" y="112" width="76" height="80" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M72,112H148" stroke-width="1"/><path d="M68,80H72V192H148V80H152"/><rect x="56" y="52" width="108" height="9" fill="#E0B400" fill-opacity="0.6"/><rect x="97" y="18" width="7" height="138" rx="3.5" fill="currentColor" fill-opacity="0.06"/><path d="M100.5,150V70" stroke="#C0392B" stroke-width="2"/><circle cx="100.5" cy="152" r="4" fill="#C0392B" stroke="none"/><path d="M128,24V168H112"/><path d="M122,24H134"/><path d="M136,26L204,26" stroke-width="1" stroke-dasharray="1 4"/><text x="208" y="30" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">stirrer</text><path d="M164,56L204,56" stroke-width="1" stroke-dasharray="1 4"/><text x="208" y="60" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">cardboard lid</text><path d="M178,96L204,96" stroke-width="1" stroke-dasharray="1 4"/><text x="208" y="100" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">cotton wool</text><path d="M144,136L204,136" stroke-width="1" stroke-dasharray="1 4"/><text x="208" y="140" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">100 mL solution</text><path d="M150,196L204,180" stroke-width="1" stroke-dasharray="1 4"/><text x="208" y="180" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">wooden block</text><text x="90" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">thermometer</text></svg>
caption: Everything here has one job: keep the heat where the thermometer can see it.
part: 48, 118 | Cotton wool | Trapped air conducts heat badly.
part: 86, 176 | Inner beaker | It warms up too, so it takes a share of the heat.
```

```ng-draw
id: draw-calorimeter
title: Draw and label the calorimeter
svg: ref: notes#beaker-calorimeter
time: 5
```

The glass, thermometer and stirrer warm up along with the water. The heat they take for each degree is the **[[calorimeter constant|calorimeter-constant]]**, $W$. Find it by mixing hot and cold water:

$$\begin{aligned}&\text{heat lost by hot water}\\&=\text{heat gained by cold water}\\&\quad+\text{heat gained by beaker}\end{aligned}$$

:::skeleton Calorimeter constant (sample readings)
**Given:** 100 mL cold water at 25.0 °C, 100 mL hot water at 55.0 °C, mixture 39.0 °C

**Heat lost by hot water** $=100\times4.184\times16.0=6694$ J

**Gained by cold water** $=100\times4.184\times14.0=5858$ J

$$\begin{aligned}W&=\frac{6694-5858}{14.0}\\[4pt]&=\boxed{60\ \text{J K}^{-1}}\end{aligned}$$
:::

If the beaker took nothing, the mixture would be at 40.0 °C. The missing degree *is* the beaker.

```ng-numerical
id: calorimeter-w
title: Find W for another beaker
question: 100 mL of water at 25.0 °C is mixed with 100 mL at 55.0 °C. The mixture reaches {{m}} °C. Find the calorimeter constant.
var: m | 38.0 | 39.6 | 0.2
answer: 418.4*((55-m)-(m-25))/(m-25)
unit: J K⁻¹
dp: 1
tol: 4
step: Hot water loses $418.4\times{{55-m:1}}$ J; cold water gains $418.4\times{{m-25:1}}$ J
step: $W=\dfrac{418.4\times({{55-m:1}}-{{m-25:1}})}{ {{m-25:1}} }$
step: $=$ **{{418.4*((55-m)-(m-25))/(m-25):1}} J K⁻¹**
```

**In one breath:** Insulate a beaker, then find W, the heat it takes for each degree, by mixing known hot and cold water.

## Heat of dissolving

**Aim.** To determine the [[enthalpy]] of dissolution of potassium nitrate.

Pulling ions out of a crystal costs energy. Wrapping them in water gives energy back. Which is larger decides whether the beaker cools or warms. For potassium nitrate the cost wins: the process is **[[endothermic]]** and the water gets cold.

```ng-steps
id: dissolve-steps
title: Potassium nitrate in water
step: Put 100 mL of distilled water in the calorimeter. Read the temperature, $t_1$.
step: Weigh about 4 g of **finely powdered** potassium nitrate.
step: Tip it in, put the lid on, and stir gently until it has all dissolved.
step: Read the **lowest** temperature reached, $t_2$.
```

:::skeleton Enthalpy of dissolution (sample readings)
**Given:** 4.0 g $\ce{KNO3}$ (101.1 g mol⁻¹), 100 mL water, 25.0 °C → 22.2 °C, $W=60$ J K⁻¹

**Heat taken in**
$$\begin{aligned}q&=(104\times4.184+60)\times2.8\\&=1386\ \text{J}\end{aligned}$$

**Moles** $=\dfrac{4.0}{101.1}=0.0396$

$$\begin{aligned}\Delta_\text{sol}H&=+\frac{1386}{0.0396}\\[4pt]&=\boxed{+35\ \text{kJ mol}^{-1}}\end{aligned}$$
:::

The sign comes from the thermometer: temperature falls, $\Delta H$ is **positive**.

```ng-numerical
id: kno3-enthalpy
title: Your turn with fresh readings
question: {{m}} g of KNO₃ (101.1 g mol⁻¹) in 100 g of water cools it by {{d}} °C. Take W = 60 J K⁻¹. Find the size of the enthalpy of dissolution.
var: m | 4 | 6 | 0.5
var: d | 2.7 | 3.3 | 0.1
answer: ((100+m)*4.184+60)*d/(m/101.1)/1000
unit: kJ mol⁻¹
dp: 1
tol: 3
step: $q=({{100+m}}\times4.184+60)\times{{d}}={{((100+m)*4.184+60)*d:0}}$ J
step: moles $=\dfrac{ {{m}} }{101.1}={{m/101.1:4}}$
step: $\Delta H=+$ **{{((100+m)*4.184+60)*d/(m/101.1)/1000:1}} kJ mol⁻¹**
```

:::tip Which copper sulphate?
White, anhydrous $\ce{CuSO4}$ warms the water a lot (about $-66$ kJ mol⁻¹): its ions still have to gather their water. Blue $\ce{CuSO4.5H2O}$ already has five molecules and takes in a little heat (about $+12$ kJ mol⁻¹). Write in the record which one you used.
:::

<aside class="side-note"><b>Side note:</b> An instant cold pack for a sprained ankle is this experiment in a bag. Squeeze it, an inner pouch of water bursts, and a salt such as ammonium nitrate dissolves and takes heat from the skin.</aside>

```ng-explain
id: cold-or-warm
prompt: In three lines, explain why some salts cool water as they dissolve and others warm it.
lines: 3
answer: Breaking the crystal takes in energy, the lattice enthalpy. Surrounding the ions with water gives out energy, the hydration enthalpy. If breaking costs more, the water cools; if hydration gives more, the water warms.
```

**In one breath:** Heat = (mass × 4.184 + W) × ΔT; divide by moles, and give a fall in temperature a positive ΔH.

## Heat of neutralisation

**Aim.** To determine the [[enthalpy of neutralisation|enthalpy-of-neutralisation]] of hydrochloric acid with sodium hydroxide.

Mix 100 mL of 1.0 M acid with 100 mL of 1.0 M alkali, both at the **same** starting temperature. Pour quickly, cover, stir, and read the **highest** temperature.

:::skeleton Enthalpy of neutralisation (sample readings)
**Given:** 200 mL in all, 25.0 °C → 31.3 °C, $W=60$ J K⁻¹

$$\begin{aligned}q&=(200\times4.184+60)\times6.3\\&=5650\ \text{J}\end{aligned}$$

**Water formed** $=0.100\times1.0=0.100$ mol

$$\begin{aligned}\Delta_\text{neut}H&=-\frac{5650}{0.100}\\[4pt]&=\boxed{-56.5\ \text{kJ mol}^{-1}}\end{aligned}$$
:::

Heat comes out, so the reaction is **[[exothermic]]**. The accepted value is about $-57$ kJ mol⁻¹, for *any* strong acid with *any* strong base, because the reaction is always the same one:

$$\ce{H+ + OH- -> H2O}$$

With a weak acid some energy goes into pulling its proton off first, so less heat comes out.

```ng-numerical
id: neut-enthalpy
title: Another strong pair
question: 100 mL of 1.0 M HNO₃ and 100 mL of 1.0 M KOH warm by {{d}} °C on mixing. Take W = {{w}} J K⁻¹. How much heat is given out per mole of water formed?
var: d | 6.0 | 6.5 | 0.1
var: w | 50 | 80 | 10
answer: (200*4.184+w)*d/0.1/1000
unit: kJ mol⁻¹
dp: 1
tol: 2
step: $q=(836.8+{{w}})\times{{d}}={{(200*4.184+w)*d:0}}$ J
step: 0.100 mol of water is formed
step: Heat given out $=$ **{{(200*4.184+w)*d/0.1/1000:1}} kJ mol⁻¹**, so $\Delta H$ is negative
```

:::tip Double the volume, same rise
Use 200 mL of each and the thermometer rises by almost the same 6 °C. Twice the heat, but twice the water to warm.
:::

**If your school does acetone and chloroform.** Mix 0.1 mol of each (7.3 mL and 8.1 mL). The tube warms, because a new [[hydrogen bond|hydrogen-bond]] forms between $\ce{Cl3C-H}$ and $\ce{O=C(CH3)2}$ that neither liquid has alone. Work out the heat gained by each liquid and by the tube, add them, and give $\Delta H$ a minus sign. This is Ch 1's negative deviation, felt by hand. Keep it in a fume cupboard, and never let the mixture touch alkali: the two then react violently.

```ng-mnemonic
id: heat-sign
title: Plus or minus?
trick: **Beaker hot, minus got. Beaker cold, plus told.**
meaning: Temperature rises: exothermic, ΔH negative. Temperature falls: endothermic, ΔH positive.
prompt: The beaker gets colder. What is the sign of ΔH?
```

```ng-fill
id: thermo-slips
title: Which way does the slip push the answer?
cols: Slip | Size of ΔH
row: No lid, no cotton wool | [[too small: heat leaks]]
row: W left out | [[too small: the beaker's share is forgotten]]
row: Some solid left undissolved | [[too small: fewer moles than you weighed]]
row: Very hard stirring | [[adds heat by friction; keep it gentle]]
```

**In one breath:** Strong acid + strong base always gives about −57 kJ per mole of water, because the only reaction is H⁺ + OH⁻.

## Cell voltage and concentration

**Aim.** To study how the potential of the cell $\ce{Zn|Zn^2+||Cu^2+|Cu}$ changes with the concentration of copper ions.

```ng-figure
id: zn-cu-cell
title: The cell on the bench
svg:
<svg viewBox="0 0 336 226" role="img" aria-label="Zinc strip in zinc sulphate joined by a salt bridge and a voltmeter to a copper strip in copper sulphate" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="130" width="100" height="70" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M30,130H130" stroke-width="1"/><path d="M26,110H30V200H130V110H134"/><rect x="206" y="130" width="100" height="70" fill="#2E86C1" fill-opacity="0.35" stroke="none"/><path d="M206,130H306" stroke-width="1"/><path d="M202,110H206V200H306V110H310"/><path d="M112,176V96Q112,82 126,82H210Q224,82 224,96V176" stroke-width="9" stroke-opacity="0.18"/><path d="M107,176V94Q107,77 124,77H212Q229,77 229,94V176M117,176V96Q117,87 126,87H210Q219,87 219,96V176" stroke-width="1.2"/><rect x="52" y="66" width="12" height="112" fill="currentColor" fill-opacity="0.25"/><rect x="272" y="66" width="12" height="112" fill="#C0703A" fill-opacity="0.75"/><path d="M58,66V34H148M188,34H278V66"/><circle cx="168" cy="34" r="20" /><text x="168" y="39" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">V</text><text x="140" y="28" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">−</text><text x="197" y="28" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">+</text><text x="80" y="218" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1.0 M ZnSO₄</text><text x="256" y="218" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x M CuSO₄</text><text x="168" y="72" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">salt bridge</text><text x="34" y="60" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Zn</text><text x="302" y="60" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Cu</text></svg>
caption: Keep zinc sulphate at 1.0 M. Change only the copper beaker.
part: 98, 60 | Zinc, anode | Negative terminal of the voltmeter.
part: 240, 60 | Copper, cathode | Positive terminal.
part: 168, 104 | Salt bridge | In place only while you read; then into distilled water.
```

```ng-draw
id: draw-zn-cu-cell
title: Draw the cell set-up
svg: ref: notes#zn-cu-cell
time: 5
```

```ng-steps
id: cell-steps
title: Five solutions, one bridge
step: Rub both strips with **sandpaper**, rinse and dry.
step: Make 0.2 M copper sulphate, then dilute it by **halves**: 0.1, 0.05, 0.025, 0.0125 M.
step: Join the beakers with the salt bridge. Read the voltmeter as soon as it is steady.
step: Lift the bridge out, rinse it, change the copper solution, and read again.
step: Work out $\log[\ce{Cu^2+}]$ and plot voltage against it.
```

The [[Nernst equation|nernst-equation]] with $[\ce{Zn^2+}]=1$ M becomes the equation of a line:

:::formula Zn–Cu cell with 1 M zinc
$$\begin{aligned}E&=E^\circ_\text{cell}\\&\quad+\frac{0.059}{2}\log[\ce{Cu^2+}]\end{aligned}$$

At 298 K. Slope $0.0295$ V, intercept $1.10$ V. Common slip: plotting concentration instead of its log.
:::

**Sample readings** (made up, digital voltmeter)

| [Cu²⁺] (M) | log [Cu²⁺] | E (V) |
|---|---|---|
| 0.2 | −0.70 | 1.078 |
| 0.1 | −1.00 | 1.070 |
| 0.05 | −1.30 | 1.061 |
| 0.025 | −1.60 | 1.052 |
| 0.0125 | −1.90 | 1.043 |

```ng-figure
id: nernst-points
title: A line you can check
svg:
<svg viewBox="0 0 336 222" role="img" aria-label="Cell voltage against log of copper ion concentration: five points on a line of slope about 0.029 V" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50,180H316M50,180V24"/><path d="M266,180v5" stroke-width="1"/><text x="266" y="198" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">−0.8</text><path d="M198,180v5" stroke-width="1"/><text x="198" y="198" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">−1.2</text><path d="M130,180v5" stroke-width="1"/><text x="130" y="198" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">−1.6</text><path d="M62,180v5" stroke-width="1"/><text x="62" y="198" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">−2.0</text><path d="M50,153h-5" stroke-width="1"/><text x="42" y="157" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1.04</text><path d="M50,126h-5" stroke-width="1"/><text x="42" y="130" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1.05</text><path d="M50,99h-5" stroke-width="1"/><text x="42" y="103" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1.06</text><path d="M50,72h-5" stroke-width="1"/><text x="42" y="76" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1.07</text><path d="M50,45h-5" stroke-width="1"/><text x="42" y="49" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1.08</text><path d="M62.0,151.9L296.6,43.5" class="u" stroke-width="2.4"/><circle cx="283.17" cy="50.4" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="232" cy="72" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="180.83" cy="96.3" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="129.66" cy="120.6" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="78.49" cy="144.9" r="4.5" fill="#E0B400" stroke-width="1"/><text x="182" y="216" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">log [Cu²⁺]</text><text x="56" y="18" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">E (V)</text></svg>
caption: Sample readings. Each halving moves one step left and about 9 mV down.
part: 284, 78 | 0.2 M | log = −0.70, E = 1.078 V.
part: 100, 122 | 0.0125 M | log = −1.90, E = 1.043 V.
```

:::skeleton Slope from the graph (sample readings)
$$\begin{aligned}\text{slope}&=\frac{1.078-1.043}{-0.70-(-1.90)}\\[4pt]&=\frac{0.035}{1.20}=\boxed{0.029\ \text{V}}\end{aligned}$$
Theory: $\dfrac{0.059}{2}=0.0295$ V.
:::

Sixteen times less copper, and the voltage falls by only 35 mV. That is what a logarithm does. It is also why the voltmeter must read to a millivolt: on a school [[voltmeter]] marked in tenths, nothing would seem to happen.

```ng-numerical
id: cell-predict
title: Predict before you read
question: The zinc side is 1.0 M. What voltage should the cell give at 298 K when the copper sulphate is {{c}} M? (E° = 1.10 V)
var: c | 0.01 | 0.5 | 0.01
answer: 1.10+0.0295*log(c)
unit: V
dp: 3
tol: 0.3
step: $\log {{c}}={{log(c):3}}$
step: $E=1.10+0.0295\times({{log(c):3}})$
step: $=$ **{{1.10+0.0295*log(c):3}} V**
```

Zinc is the [[anode]] here and copper the [[cathode]]; the [[salt bridge|salt-bridge]] keeps both solutions neutral.

**Le Chatelier agrees.** In $\ce{Zn + Cu^2+ <=> Zn^2+ + Cu}$, taking away $\ce{Cu^2+}$ makes the forward change less willing, so the push, the voltage, drops.

```ng-mnemonic
id: dilute-copper
title: Dilute which beaker?
trick: **Less copper, less volts. Less zinc, more volts.**
meaning: Diluting Cu²⁺ (a reactant) lowers E; diluting Zn²⁺ (a product) raises it.
prompt: What happens to the cell voltage when the zinc sulphate is diluted?
```

```ng-explain
id: why-lift-bridge
prompt: In two lines, say why the salt bridge is lifted out between readings.
lines: 2
answer: With the bridge in place the solutions slowly mix into it and into each other, and any current drawn changes the concentrations. Lifting it out keeps each solution at the strength you made.
```

**In one breath:** With zinc fixed at 1 M, E against log [Cu²⁺] is a straight line of slope about 0.03 V.
