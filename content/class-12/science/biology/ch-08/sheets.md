# Ch 8 · Microbes in Human Welfare — sheets

## Derivation sheet: How a BOD is really measured

*About 8 lines · 7 minutes · an extra beyond the textbook.*

**To prove:** if a fraction $P$ of a sealed bottle is sewage and the rest clean water, then $\text{BOD}=\dfrac{D_1-D_2}{P}$.

<figure class="fig" id="sheet-bottles">
<svg viewBox="0 0 344 176" role="img" aria-label="Two sealed bottles: at the start with much dissolved oxygen, after five days with little" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,20H84V40Q110,52 110,70V140H34V70Q34,52 60,40Z" class="uf" fill-opacity="0.18"/><path d="M64,20V8H80V20" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="46" cy="74" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="63" cy="74" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="80" cy="74" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="97" cy="74" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="46" cy="98" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="63" cy="98" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="80" cy="98" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="97" cy="98" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="46" cy="122" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="63" cy="122" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="80" cy="122" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="97" cy="122" r="3.6" fill="#E0B400" stroke-width="0.8"/><path d="M230,20H254V40Q280,52 280,70V140H204V70Q204,52 230,40Z" class="uf" fill-opacity="0.18"/><path d="M234,20V8H250V20" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="216" cy="80" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="233" cy="114" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="250" cy="80" r="3.6" fill="#E0B400" stroke-width="0.8"/><circle cx="267" cy="114" r="3.6" fill="#E0B400" stroke-width="0.8"/><path d="M130,92L188,92M182.7,89.1L188,92L182.7,94.9" /><g fill="currentColor" stroke="none" font-size="11"><text x="72" y="156" text-anchor="middle">day 0: D₁</text><text x="242" y="156" text-anchor="middle">day 5: D₂</text><text x="159" y="82" text-anchor="middle">5 days,</text><text x="159" y="108" text-anchor="middle">dark, 20 °C</text><text x="72" y="170" text-anchor="middle">oxygen dissolved</text><text x="242" y="170" text-anchor="middle">oxygen left</text></g>
</svg>
<figcaption>The bacteria in the bottle use the oxygen. No air can enter to replace it.</figcaption>
</figure>

1. Water at 20 °C can hold only about **9 mg** of dissolved oxygen in a litre.
2. Raw sewage needs some **300 mg/L**. Sealed undiluted, it would use up all its oxygen within hours and tell us nothing more.
3. So **dilute** it with clean water full of oxygen. Let sewage be a fraction $P$ of the bottle.
4. Measure the dissolved oxygen at once: $D_1$. Keep the bottle in the dark, so that no alga adds oxygen. Measure again after 5 days: $D_2$.
5. Oxygen used in each litre of the **mixture** is $D_1-D_2$.
6. Only the sewage brought organic matter, and it is a fraction $P$ of the mixture. So for a litre of **sewage**

$$\boxed{\text{BOD}=\frac{D_1-D_2}{P}}$$

**Try it:** 6 mL of sewage is made up to 300 mL. $D_1=8.2$ and $D_2=3.8$ mg/L.

$$P=\frac{6}{300}=0.02$$

$$\text{BOD}=\frac{8.2-3.8}{0.02}=220\ \text{mg/L}$$

**Check:** if the bottle is all sample, ${P=1}$ and the BOD is simply the oxygen used. That works for clean river water.

**Marks examiners look for:** BOD as oxygen used by bacteria, dilution explained, dark sealed bottle, unit mg/L.

## Famous problem: The medicine they collected from the patient

In February 1941 Albert Alexander, a policeman in Oxford, became the first patient treated with purified penicillin for a grave infection. Within a day his fever fell. But the whole stock was tiny, so each day the doctors took penicillin back **from his urine** and gave it to him again. On the fifth day it ran out. He fell ill again and died in March.

The body clears half of the penicillin in its blood about every **30 minutes**. How much of a dose is left after 4 hours? If a dose is 16 times what is needed to stop the bacteria, how long does it protect?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-halves">
<svg viewBox="0 0 360 166" role="img" aria-label="Penicillin left in the body after each half hour, halving every time" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,130H340" stroke-width="1.2"/><rect x="26" y="18" width="24" height="112" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="61" y="74" width="24" height="56" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="96" y="102" width="24" height="28" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="131" y="116" width="24" height="14" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="166" y="123" width="24" height="7" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="201" y="126.5" width="24" height="3.5" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="236" y="128.2" width="24" height="1.8" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="271" y="129.1" width="24" height="0.9" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><rect x="306" y="129.6" width="24" height="0.6" rx="0" fill="#E0B400" fill-opacity="0.8" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="38" y="146" text-anchor="middle">0</text><text x="73" y="146" text-anchor="middle">½</text><text x="108" y="146" text-anchor="middle">1</text><text x="143" y="146" text-anchor="middle">1½</text><text x="178" y="146" text-anchor="middle">2</text><text x="213" y="146" text-anchor="middle">2½</text><text x="248" y="146" text-anchor="middle">3</text><text x="283" y="146" text-anchor="middle">3½</text><text x="318" y="146" text-anchor="middle">4</text><text x="180" y="160" text-anchor="middle">hours after the injection</text><text x="38" y="12" text-anchor="middle">all</text><text x="73" y="68" text-anchor="middle">½</text><text x="108" y="96" text-anchor="middle">¼</text></g>
</svg>
<figcaption>Each bar is half the one before it.</figcaption>
</figure>

1. In 4 hours there are $\dfrac{240}{30}=8$ halvings.
2. What is left:

$$\left(\frac12\right)^8=\frac1{256}\approx\boxed{0.4\,\%}$$

3. The dose protects while more than $\tfrac1{16}$ remains. Since $16=2^4$, that is 4 halvings:

$$4\times30=\boxed{120\ \text{minutes}}$$

4. **Doubling the dose adds only one halving**, 30 minutes. That is why early penicillin was dripped in without a pause, and why it was given many times a day.
5. Most of it leaves the body **unchanged** in the urine. So there really was something to collect.

A better mould, *Penicillium chrysogenum* from a melon, and deep fermentors ended the shortage within three years.

</details>

## Famous problem: How much river does a litre of sewage need?

A river has 8 mg of dissolved oxygen in each litre and no BOD of its own. Fish need at least 4 mg/L. How many litres of this river does **1 litre** of raw sewage (BOD 320 mg/L, no oxygen) use up, if the air adds nothing? What if the sewage is treated first to a BOD of 25 mg/L?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-bod">
<svg viewBox="0 0 360 197" role="img" aria-label="Oxygen demand drawn to scale: river water 5, treated effluent 25 and raw sewage 320 milligrams per litre" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,162H346" stroke-width="1.2"/><rect x="40" y="159.8" width="64" height="2.2" rx="0" fill="#E0B400" stroke-width="1"/><rect x="144" y="151.1" width="64" height="10.9" rx="0" fill="#E0B400" stroke-width="1"/><rect x="248" y="22" width="64" height="140" rx="0" fill="#E0B400" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="72" y="152" text-anchor="middle">5 mg/L</text><text x="176" y="143" text-anchor="middle">25 mg/L</text><text x="280" y="14" text-anchor="middle">320 mg/L</text><text x="72" y="178" text-anchor="middle">clean river</text><text x="176" y="178" text-anchor="middle">after secondary</text><text x="176" y="190.5" text-anchor="middle">treatment</text><text x="280" y="178" text-anchor="middle">raw sewage</text></g>
</svg>
<figcaption>What bacteria will demand from the river, sample by sample.</figcaption>
</figure>

1. Let 1 L of sewage mix with $V$ litres of river. Oxygen brought: $8V$ mg.
2. The bacteria take 320 mg. At least 4 mg must stay in each of the ${V+1}$ litres:

$$8V-320=4(V+1)$$

$$4V=324$$

$$\boxed{V=81\ \text{litres}}$$

3. Treated sewage: $8V-25=4(V+1)$, so $V=\dfrac{29}{4}=\boxed{7.25}$ litres.
4. A city that makes 100 million litres a day needs, untreated, 8100 million litres of clean river **every day**: about 94 cubic metres a second. Few rivers have that to spare in summer.
5. Treated, it needs less than a tenth of that.

In 1912 a Royal Commission in Britain did much the same sum. It asked for a BOD of at most 20 mg/L wherever the river could dilute the effluent at least eight times. Air does add oxygen on the way, so our answer is on the safe side.

</details>

## Famous problem: Why a thread and not a thicker root?

A plant has **1 mm³** of living matter to spend on searching the soil for phosphate. It can grow a root 0.5 mm thick, or feed a fungus whose threads are 0.005 mm thick. How long is each, and how much surface does each have?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-myco">
<svg viewBox="0 0 360 178" role="img" aria-label="A root whose hairs have emptied the phosphate close to it, and threads of a fungus reaching phosphate much further away" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M0,22H360" stroke-width="1" stroke-opacity="0.4" stroke-dasharray="4 4"/><path d="M170,4V150M190,4V150" stroke-width="1.8"/><path d="M170,4H190V150Q180,162 170,150Z" class="uf" fill-opacity="0.35" stroke="none"/><path d="M170,40q-8,2 -15,-1M190,45q8,2 15,-1M170,52q-8,2 -15,-1M190,57q8,2 15,-1M170,64q-8,2 -15,-1M190,69q8,2 15,-1M170,76q-8,2 -15,-1M190,81q8,2 15,-1M170,88q-8,2 -15,-1M190,93q8,2 15,-1M170,100q-8,2 -15,-1M190,105q8,2 15,-1M170,112q-8,2 -15,-1M190,117q8,2 15,-1M170,124q-8,2 -15,-1M190,129q8,2 15,-1M170,136q-8,2 -15,-1M190,141q8,2 15,-1" stroke-width="1.1"/><rect x="152" y="30" width="56" height="128" rx="24" stroke-width="1" stroke-dasharray="3 3" stroke-opacity="0.7"/><path d="M182,48Q230,44 262,60T340,44M182,48M262,60Q290,80 330,82M182,92Q226,90 250,112T336,130M250,112Q270,98 300,104M178,66Q130,62 100,48T22,58M100,48Q80,72 40,88M178,110Q136,112 110,128T26,136M110,128Q90,108 56,112" stroke="#E0B400" stroke-width="2"/><circle cx="282.7" cy="130.3" r="2" fill="currentColor" stroke="none"/><circle cx="5.2" cy="110.9" r="2" fill="currentColor" stroke="none"/><circle cx="135.6" cy="124" r="2" fill="currentColor" stroke="none"/><circle cx="100.4" cy="127.8" r="2" fill="currentColor" stroke="none"/><circle cx="260.4" cy="80.5" r="2" fill="currentColor" stroke="none"/><circle cx="72.5" cy="97.5" r="2" fill="currentColor" stroke="none"/><circle cx="286.8" cy="62.4" r="2" fill="currentColor" stroke="none"/><circle cx="286.2" cy="113.7" r="2" fill="currentColor" stroke="none"/><circle cx="300.5" cy="70.9" r="2" fill="currentColor" stroke="none"/><circle cx="37.6" cy="127.6" r="2" fill="currentColor" stroke="none"/><circle cx="286.7" cy="84.3" r="2" fill="currentColor" stroke="none"/><circle cx="37.8" cy="54.1" r="2" fill="currentColor" stroke="none"/><circle cx="227.2" cy="65.5" r="2" fill="currentColor" stroke="none"/><circle cx="338" cy="101.8" r="2" fill="currentColor" stroke="none"/><circle cx="75.3" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="131.1" cy="143.8" r="2" fill="currentColor" stroke="none"/><circle cx="323.3" cy="92.8" r="2" fill="currentColor" stroke="none"/><circle cx="230.6" cy="115.1" r="2" fill="currentColor" stroke="none"/><circle cx="286.9" cy="149.1" r="2" fill="currentColor" stroke="none"/><circle cx="14.9" cy="74.1" r="2" fill="currentColor" stroke="none"/><circle cx="215.6" cy="67.1" r="2" fill="currentColor" stroke="none"/><circle cx="313" cy="94.1" r="2" fill="currentColor" stroke="none"/><circle cx="45.9" cy="110.9" r="2" fill="currentColor" stroke="none"/><circle cx="114.3" cy="53.9" r="2" fill="currentColor" stroke="none"/><circle cx="78.5" cy="135.6" r="2" fill="currentColor" stroke="none"/><circle cx="249.4" cy="31.5" r="2" fill="currentColor" stroke="none"/><circle cx="277.3" cy="32.1" r="2" fill="currentColor" stroke="none"/><circle cx="121.5" cy="140.3" r="2" fill="currentColor" stroke="none"/><circle cx="222.1" cy="67.3" r="2" fill="currentColor" stroke="none"/><circle cx="137.1" cy="77.5" r="2" fill="currentColor" stroke="none"/><circle cx="49.4" cy="152" r="2" fill="currentColor" stroke="none"/><circle cx="23.8" cy="81.6" r="2" fill="currentColor" stroke="none"/><circle cx="266.2" cy="78.5" r="2" fill="currentColor" stroke="none"/><circle cx="348.3" cy="59.9" r="2" fill="currentColor" stroke="none"/><circle cx="347.7" cy="138.9" r="2" fill="currentColor" stroke="none"/><circle cx="239.6" cy="138.5" r="2" fill="currentColor" stroke="none"/><circle cx="283.6" cy="93" r="2" fill="currentColor" stroke="none"/><circle cx="266.3" cy="62.4" r="2" fill="currentColor" stroke="none"/><circle cx="30" cy="170" r="2" fill="currentColor" stroke="none"/><path d="M116,170h16" stroke="#E0B400" stroke-width="2.4"/><path d="M224,170h16" stroke-width="1" stroke-dasharray="3 3"/><g fill="currentColor" stroke="none" font-size="11"><text x="38" y="174">phosphate</text><text x="138" y="174">fungal thread</text><text x="246" y="174">reach of root hairs</text></g>
</svg>
<figcaption>The gold threads cost little and reach far.</figcaption>
</figure>

1. A cylinder has volume $V=\dfrac{\pi d^2L}{4}$, so $L=\dfrac{4V}{\pi d^2}$.
2. **Root:** $L=\dfrac{4\times1}{\pi\times0.5^2}=5.1$ mm.
3. **Thread:** $L=\dfrac{4\times1}{\pi\times0.005^2}=50\,900$ mm, about **51 metres**.
4. Surface is $\pi dL=\dfrac{4V}{d}$: **8 mm²** for the root, **800 mm²** for the thread.

$$\boxed{\begin{gathered}10\,000\ \text{times the length}\\100\ \text{times the surface}\end{gathered}}$$

5. Phosphate hardly moves in soil, so length is what counts. The plant gets the reach of a fungus and pays for it in sugar.

</details>
