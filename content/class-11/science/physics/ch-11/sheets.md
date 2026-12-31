# Ch 11 · Thermodynamics — sheets

## Derivation sheet: Two works from one integral

*Length: one page · 9 minutes*

**To prove:** W = μRT ln (V₂/V₁) at constant temperature, and W = (P₁V₁ − P₂V₂)/(γ − 1) without heat.

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="Isotherm and adiabat through one point: the adiabat is steeper on both sides" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,150L287.5,150" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M294,150L287.5,152.9L287.5,147.1Z" stroke="none" fill="currentColor"/><path d="M44,150L44,22.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,16L46.9,22.5L41.1,22.5Z" stroke="none" fill="currentColor"/><text x="292" y="164" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="24" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M88,32.9L92.4,43.5L96.8,52.4L101.2,59.9L105.6,66.4L110,71.9L114.4,76.8L118.8,81.1L123.2,84.9L127.6,88.4L132,91.5L136.4,94.2L140.8,96.8L145.2,99.1L149.6,101.2L154,103.2L158.4,105L162.8,106.6L167.2,108.2L171.6,109.6L176,111L180.4,112.2L184.8,113.4L189.2,114.5L193.6,115.6L198,116.5L202.4,117.5L206.8,118.4L211.2,119.2L215.6,120L220,120.7L224.4,121.4L228.8,122.1L233.2,122.8L237.6,123.4L242,124L246.4,124.5L250.8,125.1L255.2,125.6L259.6,126.1L264,126.6" stroke-width="2.2" class="u"/><path d="M98.4,29.3L102.5,41.1L106.7,51L110.8,59.5L115,66.8L119.1,73.2L123.2,78.7L127.4,83.6L131.5,88L135.7,91.9L139.8,95.3L143.9,98.5L148.1,101.3L152.2,103.9L156.4,106.3L160.5,108.4L164.6,110.4L168.8,112.3L172.9,113.9L177.1,115.5L181.2,116.9L185.3,118.3L189.5,119.6L193.6,120.7L197.8,121.8L201.9,122.8L206,123.8L210.2,124.7L214.3,125.6L218.5,126.4L222.6,127.2L226.7,127.9L230.9,128.6L235,129.2L239.2,129.8L243.3,130.4L247.4,131L251.6,131.5L255.7,132L259.9,132.5L264,132.9" stroke-width="2.8"/><circle cx="143.7" cy="98.3" r="4.4" fill="currentColor" stroke="none"/><text x="151.7" y="92.3" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text><text x="269" y="127.6" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T fixed</text><text x="269" y="141.9" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q = 0</text><text x="150" y="34" font-size="11" text-anchor="start" fill="currentColor" stroke="none">squeezed: warmer, so P is higher</text><path d="M147,31L107,40" stroke-width="0.9"/><text x="180" y="72" font-size="11" text-anchor="start" fill="currentColor" stroke="none">let out: colder, so P is lower</text><path d="M214,76L214,106" stroke-width="0.9"/>
</svg>
<figcaption>1 mol of air through S. The adiabatic curve is steeper by the factor γ.</figcaption>
</figure>

1. For a slow change the work is the area under the curve:

$$W=\int_{V_1}^{V_2}P\,dV$$

2. **T constant.** Put P = μRT/V. The factor μRT does not change and comes out:

$$W=\mu RT\int_{V_1}^{V_2}\frac{dV}V$$

$$\boxed{W=\mu RT\,\ln\frac{V_2}{V_1}}$$

3. **No heat.** Now PV<sup>γ</sup> = K, so P = KV<sup>−γ</sup>:

$$W=K\int_{V_1}^{V_2}V^{-\gamma}dV$$

$$=\frac{K\left(V_2^{1-\gamma}-V_1^{1-\gamma}\right)}{1-\gamma}$$

4. K is equal to P₂V₂<sup>γ</sup> and also to P₁V₁<sup>γ</sup>. Use the first with V₂ and the second with V₁:

$$W=\frac{P_2V_2-P_1V_1}{1-\gamma}$$

$$\boxed{W=\frac{P_1V_1-P_2V_2}{\gamma-1}}$$

5. With PV = μRT the same work is μR(T₁ − T₂)/(γ − 1).

**Marks examiners look for:** the integral · which quantity is constant and why · the limits · the change of sign in the last step.

**Test it:** 1 mol of air, 300 K, volume doubled: 1.73 kJ with heat, 1.51 kJ without.

## Derivation sheet: Where the power γ comes from

*Length: half a page · 7 minutes. Beyond the book, which quotes the result.*

**To prove:** PV<sup>γ</sup> is constant when no heat passes.

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="The adiabat falls from the 300 kelvin isotherm to the 227 kelvin isotherm; the area under it is 1.51 kilojoule" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M143.7,150L143.7,46.7L147.9,52.4L152,57.6L156.2,62.4L160.3,66.7L164.5,70.7L168.6,74.4L172.8,77.8L177,80.9L181.1,83.8L185.3,86.5L189.4,89.1L193.6,91.4L197.7,93.6L201.9,95.7L206,97.6L210.2,99.5L214.4,101.2L218.5,102.8L222.7,104.3L226.8,105.8L231,107.1L235.1,108.4L239.3,109.7L243.4,110.8L243.4,150Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M44,150L287.5,150" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M294,150L287.5,152.9L287.5,147.1Z" stroke="none" fill="currentColor"/><path d="M44,150L44,22.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,16L46.9,22.5L41.1,22.5Z" stroke="none" fill="currentColor"/><text x="292" y="164" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="24" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M132,32.9L137.8,40.2L143.7,46.6L149.5,52.3L155.3,57.4L161.2,62.1L167,66.2L172.8,70L178.7,73.5L184.5,76.7L190.3,79.6L196.2,82.3L202,84.8L207.8,87.1L213.7,89.3L219.5,91.3L225.3,93.2L231.2,94.9L237,96.6L242.8,98.2L248.7,99.7L254.5,101L260.3,102.4L266.2,103.6L272,104.8" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M112,35.1L118.7,45.4L125.3,54L132,61.2L138.7,67.5L145.3,72.9L152,77.7L158.7,81.9L165.3,85.6L172,89L178.7,92L185.3,94.7L192,97.2L198.7,99.5L205.3,101.6L212,103.5L218.7,105.3L225.3,106.9L232,108.5L238.7,109.9L245.3,111.2L252,112.4L258.7,113.6L265.3,114.7L272,115.7" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M143.7,46.7L147.9,52.4L152,57.6L156.2,62.4L160.3,66.7L164.5,70.7L168.6,74.4L172.8,77.8L177,80.9L181.1,83.8L185.3,86.5L189.4,89.1L193.6,91.4L197.7,93.6L201.9,95.7L206,97.6L210.2,99.5L214.4,101.2L218.5,102.8L222.7,104.3L226.8,105.8L231,107.1L235.1,108.4L239.3,109.7L243.4,110.8" stroke-width="2.4"/><path d="M201.7,95.7L191.9,95.1L195.7,87.9Z" stroke="none" fill="currentColor"/><circle cx="143.7" cy="46.7" r="3.4" fill="currentColor" stroke="none"/><circle cx="243.4" cy="110.8" r="3.4" fill="currentColor" stroke="none"/><text x="276" y="105.8" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">300 K</text><text x="276" y="124.7" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">227 K</text><path d="M143.7,148L143.7,153" stroke-width="1"/><text x="143.7" y="164" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><path d="M243.4,148L243.4,153" stroke-width="1"/><text x="243.4" y="164" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2V</text><text x="190" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.51 kJ</text><text x="150.7" y="41.7" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>The gas pays for the work from its own purse and cools.</figcaption>
</figure>

1. First law with no heat, one mole:

$$C_V\,dT+P\,dV=0$$

2. Gas law PV = RT, both sides changed a little:

$$P\,dV+V\,dP=R\,dT$$

3. Take dT from step 2 and put it into step 1:

$$\frac{C_V}R(P\,dV+V\,dP)+P\,dV=0$$

4. Multiply by R and use C<sub>V</sub> + R = C<sub>P</sub>:

$$C_P\,P\,dV+C_V\,V\,dP=0$$

5. Divide by C<sub>V</sub>PV:

$$\gamma\,\frac{dV}V+\frac{dP}P=0$$

6. Integrate: γ ln V + ln P is constant.

$$\boxed{PV^\gamma=\text{constant}}$$

7. Step 5 also gives the slope, −γP/V. On the isotherm it is −P/V: the adiabat is steeper by the factor γ.

**Marks examiners look for:** Q = 0 in the first law · C<sub>P</sub> − C<sub>V</sub> = R · separation before the integral.

**Test it:** halve the volume of air: P rises 2.64 times, T 1.32 times, and 2.64/1.32 = 2, as PV/T demands.

## Famous problem: Newton’s sound was too slow

Newton calculated the speed of sound in air. He took it for granted that the air stays equally warm where a sound wave presses it, and found v = √(P/ρ). Measurements gave a clearly higher speed. For more than a century nobody could say why.

**Try it on paper:** calculate √(P/ρ) for P = 1.013 × 10⁵ Pa and ρ = 1.293 kg m⁻³ (0 °C). The measured speed is 331 m s⁻¹. What did Newton forget?

<details><summary>Our worked solution</summary>

**Newton’s value:**

$$v=\sqrt{\frac{1.013\times10^5}{1.293}}=280\ \text{m s}^{-1}$$

It is 15 % too low.

**The mistake:** in a sound wave the air is pressed and let go hundreds of times in a second. There is no time for heat to pass. The change is not isothermal but **adiabatic**. Pressed air warms up and pushes back harder, so the wave runs faster.

An adiabat is steeper by the factor γ, so P must be replaced by γP:

$$v=\sqrt{\frac{\gamma P}\rho}$$

$$=\sqrt{1.4}\times280=331\ \text{m s}^{-1}$$

Laplace found this in the early 1800s. Chapter 14 uses his formula.

</details>

## Famous problem: Joule and the waterfall

James Joule was sure that work turns into heat at a fixed rate. The story goes that he carried a thermometer to waterfalls in the Alps, even on his wedding journey: the water should be warmer at the bottom.

**Try it on paper:** a fall is 120 m high. How much warmer is the water below, if all its energy stays in it? Why is that so hard to measure? (g = 9.8 m s⁻², s = 4186 J kg⁻¹ K⁻¹)

<details><summary>Our worked solution</summary>

**For each kilogram:** no heat comes in, and the energy of the fall ends as internal energy.

$$gh=s\,\Delta T$$

$$\Delta T=\frac{9.8\times120}{4186}=0.28\ \text{K}$$

The mass has cancelled: a brook and a river warm up equally.

**Why it is hard to see:** a quarter of a degree is easily lost. The spray evaporates and cools the water, and the air may be warmer or colder. Joule’s better way was the laboratory: falling weights that turned paddles in a well-insulated vessel. His result stands to this day: 4.19 J for one calorie.

</details>

## Famous problem: Two impossible machines

An inventor brings a refrigerator that needs **no work**: it carries heat from cold to hot by itself. “That breaks only Clausius’s rule,” the inventor says, “not Kelvin’s.”

**Try it on paper:** connect this refrigerator to an honest heat engine that takes 100 J from the hot body, does 30 J of work and gives 70 J to the cold one. What does the pair do together?

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 340 192" role="img" aria-label="Heat engine: heat flows from hot to cold and part becomes work. Refrigerator: work drives heat from cold to hot" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,16h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="20" y="16" width="120" height="26" stroke-width="1.6"/><text x="80" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hot, T₁</text><path d="M20,140h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="20" y="140" width="120" height="26" stroke-width="1.6"/><text x="80" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">cold, T₂</text><circle cx="64" cy="91" r="19" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><circle cx="64" cy="91" r="19" stroke-width="1.8"/><path d="M64,44L64,60" stroke-width="13" stroke="currentColor" stroke-linecap="butt"/><path d="M64,72L51,60L77,60Z" stroke="none" fill="currentColor"/><path d="M64,110L64,128" stroke-width="7" stroke="currentColor" stroke-linecap="butt"/><path d="M64,138L56,128L72,128Z" stroke="none" fill="currentColor"/><path d="M84,91L112,91" stroke-width="8" stroke="#E0B400" stroke-linecap="butt"/><path d="M124,91L112,100.6L112,81.4Z" stroke="none" fill="#E0B400"/><text x="42" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₁</text><text x="42" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₂</text><text x="110" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><path d="M200,16h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="200" y="16" width="120" height="26" stroke-width="1.6"/><text x="260" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hot, T₁</text><path d="M200,140h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="200" y="140" width="120" height="26" stroke-width="1.6"/><text x="260" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">cold, T₂</text><circle cx="244" cy="91" r="19" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><circle cx="244" cy="91" r="19" stroke-width="1.8"/><path d="M244,72L244,56" stroke-width="13" stroke="currentColor" stroke-linecap="butt"/><path d="M244,44L257,56L231,56Z" stroke="none" fill="currentColor"/><path d="M244,138L244,120" stroke-width="7" stroke="currentColor" stroke-linecap="butt"/><path d="M244,110L252,120L236,120Z" stroke="none" fill="currentColor"/><path d="M304,91L276,91" stroke-width="8" stroke="#E0B400" stroke-linecap="butt"/><path d="M264,91L276,81.4L276,100.6Z" stroke="none" fill="#E0B400"/><text x="222" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₁</text><text x="222" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₂</text><text x="290" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><text x="80" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heat engine</text><text x="260" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">refrigerator</text>
</svg>
<figcaption>Q₁ = Q₂ + W on both sides. Only the arrows turn.</figcaption>
</figure>

Let the refrigerator carry just the 70 J back from the cold body to the hot one.

**Cold body:** gets 70 J and loses 70 J. Nothing has happened to it.

**Hot body:** loses 100 J and gets 70 J back: it loses 30 J.

**Work done:** 30 J.

So the pair takes 30 J of heat from **one** body and turns it **wholly** into work. That is just what Kelvin and Planck forbid.

Whoever breaks Clausius’s statement breaks Kelvin’s too, and the other way round. There is only one second law, in two sentences.

</details>
