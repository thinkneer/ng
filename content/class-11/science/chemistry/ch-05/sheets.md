# Ch 5 · Thermodynamics — sheets

## Derivation sheet: Work of a reversible isothermal expansion

*Length: half a page · 6 minutes*

**To prove:** for n moles of an ideal gas at constant T

$$w=-2.303\,nRT\log\frac{V_f}{V_i}$$

<figure class="fig">
<svg viewBox="0 0 340 148" role="img" aria-label="Three pressure volume plots of the same expansion in one step, three steps and reversibly" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="38.91" y="90.75" width="62.73" height="21.25" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><path d="M38.91,27.01L41,34.74L43.09,41.18L45.18,46.62L47.27,51.29L49.36,55.34L51.45,58.88L53.55,62.01L55.64,64.78L57.73,67.27L59.82,69.51L61.91,71.53L64,73.37L66.09,75.05L68.18,76.59L70.27,78L72.36,79.31L74.45,80.52L76.55,81.65L78.64,82.69L80.73,83.67L82.82,84.58L84.91,85.44L87,86.25L89.09,87L91.18,87.72L93.27,88.39L95.36,89.03L97.45,89.63L99.55,90.21L101.64,90.75" stroke-width="1.8"/><circle cx="38.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="38.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="101.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="101.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M18,20V112H110" stroke-width="1.2"/><text x="15" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="110" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><rect x="148.91" y="69.51" width="20.91" height="42.49" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><rect x="169.82" y="83.67" width="20.91" height="28.33" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><rect x="190.73" y="90.75" width="20.91" height="21.25" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><path d="M148.91,27.01L151,34.74L153.09,41.18L155.18,46.62L157.27,51.29L159.36,55.34L161.45,58.88L163.55,62.01L165.64,64.78L167.73,67.27L169.82,69.51L171.91,71.53L174,73.37L176.09,75.05L178.18,76.59L180.27,78L182.36,79.31L184.45,80.52L186.55,81.65L188.64,82.69L190.73,83.67L192.82,84.58L194.91,85.44L197,86.25L199.09,87L201.18,87.72L203.27,88.39L205.36,89.03L207.45,89.63L209.55,90.21L211.64,90.75" stroke-width="1.8"/><circle cx="148.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="148.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="211.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="211.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M128,20V112H220" stroke-width="1.2"/><text x="125" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="220" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><path d="M258.91,27.01L261,34.74L263.09,41.18L265.18,46.62L267.27,51.29L269.36,55.34L271.45,58.88L273.55,62.01L275.64,64.78L277.73,67.27L279.82,69.51L281.91,71.53L284,73.37L286.09,75.05L288.18,76.59L290.27,78L292.36,79.31L294.45,80.52L296.55,81.65L298.64,82.69L300.73,83.67L302.82,84.58L304.91,85.44L307,86.25L309.09,87L311.18,87.72L313.27,88.39L315.36,89.03L317.45,89.63L319.55,90.21L321.64,90.75L321.64,112L258.91,112Z" fill="#E0B400" fill-opacity=".55" stroke="none"/><path d="M258.91,27.01L261,34.74L263.09,41.18L265.18,46.62L267.27,51.29L269.36,55.34L271.45,58.88L273.55,62.01L275.64,64.78L277.73,67.27L279.82,69.51L281.91,71.53L284,73.37L286.09,75.05L288.18,76.59L290.27,78L292.36,79.31L294.45,80.52L296.55,81.65L298.64,82.69L300.73,83.67L302.82,84.58L304.91,85.44L307,86.25L309.09,87L311.18,87.72L313.27,88.39L315.36,89.03L317.45,89.63L319.55,90.21L321.64,90.75" stroke-width="1.8"/><circle cx="258.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="258.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="321.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="321.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M238,20V112H330" stroke-width="1.2"/><text x="235" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="330" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><text x="64" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one step</text><text x="174" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">three steps</text><text x="284" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">reversible</text><text x="60" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1.87 kJ</text><text x="170" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2.70 kJ</text><text x="280" y="140" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3.46 kJ</text>
</svg>
<figcaption>1 mol at 300 K, from 5 L to 20 L. The gold area is the work the gas does.</figcaption>
</figure>

1. For a small change dV against the outside pressure the work is

$$dw=-p_{ex}\,dV$$

2. Reversible: the outside pressure differs from the gas pressure p only by an infinitely small dp. The product dp · dV is negligible, so

$$dw=-p\,dV$$

3. Ideal gas: p = nRT/V, with n, R and T constant.

4. Add up all the strips from the first to the last volume:

$$w=-nRT\int_{V_i}^{V_f}\frac{dV}{V}$$

$$w=-nRT\ln\frac{V_f}{V_i}$$

5. ln x = 2.303 log x:

$$\boxed{w=-2.303\,nRT\log\frac{V_f}{V_i}}$$

**Marks examiners look for:** the minus sign · why p can replace the outside pressure · T constant, taken out of the integral · the logarithm.

**Test it:** 1 mol, 300 K, from 5 L to 20 L gives −3.46 kJ, more than one step (−1.87) or three steps (−2.70).

## Derivation sheet: ΔH = ΔU + ΔnRT, and why Cp is larger than CV

*Length: two thirds of a page · 7 minutes*

**To prove:** (a) for a reaction of ideal gases at constant p and T, ΔH = ΔU + Δn<sub>g</sub>RT. (b) For one mole of an ideal gas, C<sub>p</sub> − C<sub>V</sub> = R.

**(a)**

1. By definition H = U + pV. At constant pressure ΔH = ΔU + pΔV.
2. Volumes of solids and liquids are neglected. For the gases:

$$pV_A=n_ART$$

$$pV_B=n_BRT$$

3. Subtract:

$$p\,\Delta V=(n_B-n_A)RT$$

4. Put it into line 1:

$$\boxed{\Delta H=\Delta U+\Delta n_g\,RT}$$

**(b)**

1. For one mole pV = RT, so H = U + RT.
2. Warm it by ΔT:

$$\Delta H=\Delta U+R\,\Delta T$$

3. ΔH = C<sub>p</sub>ΔT and ΔU = C<sub>V</sub>ΔT:

$$C_p\,\Delta T=C_V\,\Delta T+R\,\Delta T$$

$$\boxed{C_p-C_V=R}$$

**Marks examiners look for:** the definition of H · gases only · the subtraction · the final line boxed.

**In words:** at constant pressure the gas must also lift the piston, and R is the price of that work for one mole and one kelvin.

## Famous problem: Joule on his honeymoon

There is a story that in 1847 James Joule, just married, took a thermometer to a waterfall in the Alps. Water that falls must be warmer at the bottom, he said, if work turns into heat.

(a) A waterfall is 270 m high. How much warmer should the water be at the bottom, if nothing is lost? (g = 9.8 m s⁻², c = 4180 J kg⁻¹ K⁻¹)

(b) In his laboratory two weights, together 26 kg, sank by 1.6 m, and this was repeated 20 times. They turned a paddle in about 6.3 kg of water. By how much did the water warm? (*rounded numbers of the size he used*)

(c) Why did he need twenty falls, a very good thermometer and a wooden paddle?

(d) Which of the two quantities, q or w, is zero in the paddle experiment? What is ΔU?

*Try it on paper first.*

<details><summary>Our worked solution</summary>

**(a)** For each kilogram: g h = 9.8 × 270 = 2646 J.

ΔT = 2646 ÷ 4180 = **0.63 K**. In a real waterfall spray, wind and evaporation hide so small a rise.

**(b)** Work = 26 × 9.8 × 1.6 × 20 = 8154 J.

ΔT = 8154 ÷ (6.3 × 4180) = **0.31 K**.

**(c)** One fall warms the water by only 0.015 K. He needed many falls to see anything, a thermometer he could read to a small part of a degree, and little heat lost along the shaft.

**(d)** The vessel is insulated: **q = 0**. So ΔU = w = +8154 J, and the water’s energy rises exactly as if a flame had supplied 8154 J of heat.

</details>

## Famous problem: The diamond that will not wait

At 298 K and 1 bar:

| | Δ<sub>f</sub>H° (kJ mol⁻¹) | S° (J K⁻¹ mol⁻¹) |
|---|---|---|
| graphite | 0 | 5.74 |
| diamond | +1.90 | 2.38 |

(a) Find ΔG° for diamond → graphite.

(b) Is there a temperature at which diamond becomes the stable form, at 1 bar?

(c) What is K for this change, if we may write it so? What does it say about an engagement ring?

(d) Diamond has the density 3.51, graphite 2.26 g cm⁻³. Which does high pressure favour? Where in nature is that found?

*Try it on paper first.*

<details><summary>Our worked solution</summary>

**(a)** ΔH° = −1.90 kJ mol⁻¹; ΔS° = 5.74 − 2.38 = +3.36 J K⁻¹ mol⁻¹.

ΔG° = −1.90 − 298 × 0.00336 = −1.90 − 1.00 = **−2.90 kJ mol⁻¹**.

**(b)** ΔH is minus and ΔS is plus: ΔG is negative at **every** temperature. At 1 bar diamond is never the stable form.

**(c)** log K = 2900 ÷ 5706 = 0.51, K ≈ 3.2. For two pure solids there is no mixture, so diamond should turn over completely. It does not, because each atom would have to break strong bonds first. ΔG says *may*; it does not say *when*.

**(d)** High pressure favours the **denser** form, which takes less room: diamond. Such pressures exist about 150 km and more below the ground, where natural diamonds were formed.

</details>

## Famous problem: Can you cool the kitchen with the fridge?

On a hot day somebody opens the door of the refrigerator to cool the closed kitchen. The fridge takes 300 J of heat out of its inside for every 100 J of electrical work.

(a) Take the **fridge** as the system. Over a full cycle ΔU = 0. How much heat does it give to the kitchen?

(b) Now take the **whole kitchen**, walls tightly insulated, as the system. Find q, w and ΔU for each 100 J of electricity.

(c) Does the kitchen get cooler or warmer?

(d) What must an air conditioner have that a fridge in a kitchen has not?

*Try it on paper first.*

<details><summary>Our worked solution</summary>

**(a)** For the fridge: heat in 300 J, work in 100 J, ΔU = 0. So 300 + 100 − q<sub>out</sub> = 0 and **q<sub>out</sub> = 400 J**, from the warm grid at the back.

**(b)** Nothing passes through the walls except the current: q = 0, w = +100 J, so **ΔU = +100 J**.

**(c)** **Warmer.** With the door open the 300 J only go round in a circle; the 100 J stay.

**(d)** A part **outside** the room, where the 400 J can leave. Choosing the right wall answers the question.

</details>
