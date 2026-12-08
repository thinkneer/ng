# Ch 3 · The second law: refrigerators, heat pumps and COP — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Carnot COP of a refrigerator or heat pump; minimum power; check an inventor's claim. [2–5]
2. ★★★ Kelvin–Planck and Clausius statements; PMM-II; equivalence of the two. [2–3]
3. ★★★ Reversed Carnot cycle on p–v and T–s; derive COP from the areas. [5]
4. ★★ COP, EER and kW/TR from a rating; $\text{COP}_{HP} = \text{COP}_R + 1$; heat pump vs heater. [2–3]
5. ★★ Why the reversed Carnot cycle is impractical; wet compression, superheat horn, throttling. [3–5]
6. ★ Entropy change, entropy generation, lost work and second-law efficiency. [3–5]

## Must-know lines and definitions

- **Thermal reservoir:** a body so large its temperature stays fixed as heat flows.
- **Source and sink:** a source gives heat; a sink takes heat.
- **Heat engine:** cyclic device turning part of the source's heat into work.
- **Thermal efficiency:** work out divided by heat in, $W/Q_H$.
- **Kelvin–Planck statement:** no cycle turns heat from one reservoir fully into work.
- **Clausius statement:** no cycle moves heat from cold to hot with no other effect.
- **PMM of the second kind:** a machine that breaks either statement of the second law.
- **Refrigerator COP:** heat taken from the cold space divided by work, $Q_L/W$.
- **Heat pump COP:** heat delivered to the warm space divided by work, $Q_H/W$.
- **Energy efficiency ratio:** cooling in BTU/h per watt input; EER = 3.412 × COP.
- **Chiller kW per TR:** electrical input per ton of cooling; kW/TR = 3.517/COP.
- **Reversible process:** can be undone leaving no trace on system or surroundings.
- **Common irreversibilities:** friction, finite-ΔT heat transfer, throttling, mixing, resistance.
- **Carnot principle (first):** no refrigerator beats a reversible one between the same reservoirs.
- **Carnot principle (second):** all reversible refrigerators between two reservoirs share one COP.
- **Thermodynamic temperature scale:** defined by $Q_H/Q_L = T_H/T_L$ for a reversible cycle.
- **Reversed Carnot cycle:** isentropic compression, isothermal rejection, isentropic expansion, isothermal absorption.
- **Wet compression:** compressing a liquid–vapour mix; risks valve damage and oil wash.
- **Superheat horn:** extra work area above condensing temperature from dry compression.
- **Second-law efficiency:** actual COP divided by Carnot COP between the same temperatures.
- **Entropy definition:** $dS = (\delta Q/T)_\text{rev}$; a property, kJ/K.
- **Increase of entropy principle:** entropy of an isolated system never decreases.
- **Lost work:** surroundings temperature times entropy generated, $T_0 S_\text{gen}$.

## Key formulas

:::formula Thermal efficiency of an engine
$\eta = \dfrac{W}{Q_H} = 1 - \dfrac{Q_L}{Q_H}$

Always below 1 (Kelvin–Planck).
:::

:::formula Refrigerator and heat pump COP
$\text{COP}_R = \dfrac{Q_L}{W}$; $\text{COP}_{HP} = \dfrac{Q_H}{W}$

$Q_H = Q_L + W$, so $\text{COP}_{HP} = \text{COP}_R + 1$.
:::

:::formula Carnot refrigerator COP
$\text{COP}_{R,C} = \dfrac{T_L}{T_H - T_L}$

T in kelvin. Slip: putting °C on top.
:::

:::formula Carnot heat pump COP
$\text{COP}_{HP,C} = \dfrac{T_H}{T_H - T_L}$

Between 1 and infinity.
:::

:::formula Trade ratings from COP
$\text{EER} = 3.412\,\text{COP}$; $\text{kW/TR} = \dfrac{3.517}{\text{COP}}$
:::

:::formula Second-law efficiency
$\eta_{II} = \dfrac{\text{COP}}{\text{COP}_C} = \dfrac{W_\text{min}}{W}$

Use the same $T_L$, $T_H$ in both.
:::

:::formula Entropy change of an ideal gas
$\Delta s = c_p\ln\dfrac{T_2}{T_1} - R\ln\dfrac{p_2}{p_1}$

Phase change at constant T: $\Delta s = h_{fg}/T$.
:::

:::formula Lost work in a refrigerator
$W = Q_L\left(\dfrac{T_0}{T_L} - 1\right) + T_0 S_\text{gen}$

First term = Carnot minimum.
:::

## Answer skeletons

:::skeleton Carnot COP and minimum power (3 marks)
1. Convert both temperatures to kelvin (½)
2. $\text{COP}_C = T_L/(T_H - T_L)$ (1)
3. $W_\text{min} = Q_L/\text{COP}_C$; $Q_H = Q_L + W$ (1)
4. Box answers with units; compare with any claim (½)
:::

:::skeleton Reversed Carnot cycle (5 marks)
1. p–v sketch: two isentropes, two isotherms, numbered 1–4 (1)
2. T–s rectangle with $T_H$, $T_L$ marked (1)
3. $Q_L = T_L\Delta s$ (area under 4–1) (1)
4. $W = (T_H - T_L)\Delta s$ (rectangle) (1)
5. $\text{COP}_R = T_L/(T_H - T_L)$; $\text{COP}_{HP} = T_H/(T_H - T_L)$ (1)
:::

:::skeleton Is the claim possible? (2 marks)
1. Claimed COP = useful heat / work (½)
2. Carnot COP from the two temperatures in K (1)
3. Claimed > Carnot: impossible; else possible in principle (½)
:::

## Quick 1-mark facts (MCQ, A–R)

- Carnot COP depends only on the two reservoir temperatures, not the refrigerant.
- Raising the evaporating temperature raises the COP.
- Lowering the condensing temperature raises the COP.
- Carnot COP of a refrigerator lies between 0 and infinity.
- Carnot COP of a heat pump is always above 1.
- An electric resistance heater gives exactly 1 kW of heat per kW.
- Area under a reversible process on T–s equals the heat transferred.
- On T–s the reversed Carnot cycle is a rectangle.
- Isotherms and isobars coincide inside the saturation dome.
- Throttling is irreversible: it generates entropy at constant enthalpy.
- Water-cooled condensing runs about 15 K cooler than air-cooled.
- Entropy generated is zero only for a reversible process.

## Mark-losing traps

:::tip Celsius in the Carnot formula
Use kelvin for every single temperature; only differences are the same in °C.
:::

:::tip Heat pump COP below 1
In theory $\text{COP}_{HP} \ge 1$ always; below 1 means an arithmetic slip.
:::

:::tip Which heat goes on top
Refrigerator: $Q_L$ over W. Heat pump: $Q_H$ over W. Never mix them.
:::

:::tip Carnot COP between which temperatures
Use refrigerant temperatures for the cycle; room and outdoor values give a looser limit.
:::

:::tip Entropy of the system can fall
A cooled system loses entropy; only the isolated total must not fall.
:::
