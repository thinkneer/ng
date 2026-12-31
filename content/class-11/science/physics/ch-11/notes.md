# Ch 11 · Thermodynamics

Pump up a bicycle tyre and the pump gets hot, with no flame near it. Every change in this chapter is settled by one account: **what came in as heat, what went out as work, and what stayed inside?** Then comes a second law, which says that many honest accounts still never happen.

:::tip You need from earlier
- **Heat is energy on its way from hot to cold** (Chapter 10).
- **Ideal gas: PV = μRT, with T in kelvin** (Chapter 10).
- **Work = force × distance = area under a graph** (Chapter 5).
- **Pressure = force ÷ area** (Chapter 9).
:::

*Read alongside [NCERT Physics Part II, Chapter 11](https://ncert.nic.in/textbook/pdf/keph204.pdf). Gold is always work: a gold area under a curve, a gold arrow out of a machine.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a bicycle pump, a cold mountain, a rigid can and a free piston, gas that rushes into an empty bulb, a refrigerator with its door open, a ship on a warm sea" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><text x="58" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">no flame: why hot?</text><path d="M50,46h16v44h-16Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="50" y="46" width="16" height="44" stroke-width="1.5"/><path d="M51,64h14v5h-14Z" fill="currentColor" fill-opacity="0.6" stroke="none"/><rect x="51" y="64" width="14" height="5" stroke-width="1"/><path d="M58,64L58,30" stroke-width="2"/><path d="M46,30L70,30" stroke-width="3"/><path d="M66,86H78Q86,86 86,78V70" stroke-width="2"/><path d="M74,52q4,-4 0,-8M80,56q4,-5 0,-11" stroke-width="1"/><rect x="118" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><text x="170" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">why so cold?</text><path d="M126,92L156,40L172,64L184,46L214,92Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M126,92L156,40L172,64L184,46L214,92" stroke-width="1.5"/><path d="M156,40l-8,14l6,-3l4,5l5,-4l3,2ZM184,46l-6,9l5,-1l4,4l3,-4Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke="none"/><path d="M147,55l7,-3l4,5l5,-4l3,2M177,56l6,-2l4,4l4,-3" stroke-width="1.2"/><circle cx="208" cy="28" r="7" stroke-width="1.4"/><path d="M218,28L222,28" stroke-width="1.1"/><path d="M215.1,35.1L217.9,37.9" stroke-width="1.1"/><path d="M208,38L208,42" stroke-width="1.1"/><path d="M200.9,35.1L198.1,37.9" stroke-width="1.1"/><path d="M198,28L194,28" stroke-width="1.1"/><path d="M200.9,20.9L198.1,18.1" stroke-width="1.1"/><path d="M208,18L208,14" stroke-width="1.1"/><path d="M215.1,20.9L217.9,18.1" stroke-width="1.1"/><rect x="230" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><text x="282" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">where are 8 J?</text><path d="M244,46h30v40h-30Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="244" y="46" width="30" height="40" stroke-width="1.8"/><text x="259" y="40" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">21 J</text><path d="M292,52h30v34h-30Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M292,40V86H322V40" stroke-width="1.8"/><path d="M293,45h28v7h-28Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="293" y="45" width="28" height="7" stroke-width="1.2"/><text x="307" y="36" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">29 J</text><rect x="6" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><text x="58" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">does it get cold?</text><circle cx="36" cy="166" r="17" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><circle cx="36" cy="166" r="17" stroke-width="1.5"/><circle cx="80" cy="166" r="17" stroke-width="1.5"/><path d="M53,163H63M53,169H63" stroke-width="1.3"/><path d="M58,157L58,175" stroke-width="2.4"/><path d="M53,157L63,157" stroke-width="2"/><circle cx="30.8" cy="166.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="38.5" cy="157.3" r="1.8" fill="currentColor" stroke="none"/><circle cx="26.3" cy="172.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="31.2" cy="160.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="45.9" cy="165.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="38.7" cy="173.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="41.2" cy="167.8" r="1.8" fill="currentColor" stroke="none"/><text x="80" y="170" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">empty</text><rect x="118" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><text x="170" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a cooler room?</text><path d="M146,134h30v62h-30Z" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><rect x="146" y="134" width="30" height="62" rx="2" stroke-width="1.6"/><path d="M146,156L176,156" stroke-width="1.2"/><path d="M176,157L198,163V203L176,195Z" stroke-width="1.4"/><path d="M176,157L198,163V203L176,195Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M152,142V149M152,164V176" stroke-width="1.6"/><path d="M184,140q6,4 12,0t12,0M184,148q6,4 12,0t12,0" stroke-width="1"/><rect x="230" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><text x="282" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">free fuel?</text><path d="M240,190q7,-6 14,0t14,0t14,0t14,0t14,0t14,0" stroke-width="1.3"/><path d="M240,198q7,-6 14,0t14,0t14,0t14,0t14,0t14,0" stroke-width="1"/><path d="M252,172H314L304,188H262Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M252,172H314L304,188H262Z" stroke-width="1.5"/><rect x="270" y="158" width="24" height="14" stroke-width="1.3"/><rect x="278" y="146" width="8" height="12" stroke-width="1.3"/><path d="M282,142q-4,-5 1,-9t1,-9" stroke-width="1"/>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. You pump up a tyre. Why does the pump get hot, although nothing heats it?
2. A mountain top is nearer to the Sun. Why is it colder up there?
3. One mole of nitrogen becomes 1 K warmer. In a closed can that takes 21 J, under a free piston 29 J. Where do the 8 J go?
4. A gas rushes into an empty bulb. Does it get colder?
5. The kitchen is hot. You close all doors and leave the refrigerator open. Will it get cooler?
6. The sea holds a vast amount of energy. Why does no ship live on it?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** In as heat, out as work, the rest stays inside.

## Draw the wall first

```ng-figure
id: walls
title: Two kinds of wall
svg:
<svg viewBox="0 0 340 132" role="img" aria-label="Two gases A and B: behind an insulating wall they stay at 60 and 20 degrees, with a conducting wall both end at 45 degrees" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="84" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">insulating wall</text><text x="256" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">conducting wall</text><rect x="20" y="28" width="128" height="78" stroke-width="3.4"/><path d="M23,31h56v72h-56Z" class="uf" fill="currentColor" fill-opacity="0.42" stroke="none"/><path d="M89,31h56v72h-56Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><text x="50" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="118" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="50" y="84" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">60 °C</text><text x="118" y="84" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20 °C</text><rect x="79" y="30" width="10" height="74" stroke-width="1.4"/><path d="M79,38L89,30" stroke-width="0.8"/><path d="M79,46L89,38" stroke-width="0.8"/><path d="M79,54L89,46" stroke-width="0.8"/><path d="M79,62L89,54" stroke-width="0.8"/><path d="M79,70L89,62" stroke-width="0.8"/><path d="M79,78L89,70" stroke-width="0.8"/><path d="M79,86L89,78" stroke-width="0.8"/><path d="M79,94L89,86" stroke-width="0.8"/><path d="M79,102L89,94" stroke-width="0.8"/><rect x="192" y="28" width="128" height="78" stroke-width="3.4"/><path d="M195,31h56v72h-56Z" class="uf" fill="currentColor" fill-opacity="0.27" stroke="none"/><path d="M261,31h56v72h-56Z" class="uf" fill="currentColor" fill-opacity="0.27" stroke="none"/><text x="222" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="290" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="222" y="84" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">45 °C</text><text x="290" y="84" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">45 °C</text><path d="M256,30L256,104" stroke-width="1.4"/><text x="84" y="124" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">nothing changes</text><text x="256" y="124" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">until both are alike</text>
</svg>
caption: Thick wall: no heat passes. Thin wall: heat passes until both are equally hot.
part: 84, 42 | Adiabatic wall | No heat passes. Any two temperatures can sit side by side.
part: 256, 42 | Diathermic wall | Heat passes until both temperatures are equal.
part: 148, 42 | Outer wall | Insulating here, so that only A and B take part.
```

Choose what you want to follow: the gas in a cylinder, a cup of tea, a patient. That is the **[[system]]**. All the rest is the **[[surroundings]]**, and between them runs a wall.

An **[[adiabatic wall|adiabatic-wall]]** lets no heat through. A **[[diathermic wall|diathermic-wall]]** does.

[[Thermodynamics|thermodynamics]] follows a system with a few quantities you can measure: P, V, T and the mass.

```ng-fill
id: wall-fill
title: Which wall is it, nearly?
cols: Wall | Kind
row: thin copper cup | [[diathermic]]
row: vacuum flask | [[adiabatic]]
row: thick block of foam | [[adiabatic]]
row: glass of a thermometer | [[diathermic]]
```

**In one breath:** System, wall, surroundings: say them before you calculate.

## When nothing changes any more

When P, V and T of a system no longer change with time, it is in **thermodynamic equilibrium**. The molecules still race about; only the measurable quantities stand still.

Two bodies joined by a diathermic wall come to **[[thermal equilibrium|thermal-equilibrium]]**: equal temperatures, no net heat between them.

The final temperature is **not** simply the mean of the two. In the drawing A pulls it to 45 °C, because A has the larger heat capacity.

```ng-numerical
id: mean-num
title: Not in the middle
question: A at {{a}} °C has twice the heat capacity of B at {{b}} °C. They touch, and no heat escapes. Where do they meet?
var: a | 60 | 90 | 6
var: b | 15 | 30 | 3
answer: (2*a+b)/3
unit: °C
dp: 0
tol: 2
step: Lost = gained: $2({{a}}-T)=T-{{b}}$
step: $T=\dfrac{2\times{{a}}+{{b}}}{3}=$ **{{(2*a+b)/3:0}} °C**
```

**In one breath:** Equilibrium: the measurable quantities stand still.

## The law before the first

<figure class="fig" id="zeroth">
<svg viewBox="0 0 340 154" role="img" aria-label="First A and B each touch C through a conductor. Then A and B touch each other and nothing changes" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,26h60v44h-60Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><rect x="14" y="26" width="60" height="44" stroke-width="1.6"/><path d="M98,26h60v44h-60Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><rect x="98" y="26" width="60" height="44" stroke-width="1.6"/><path d="M14,94h144v34h-144Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="14" y="94" width="144" height="34" stroke-width="1.6"/><text x="44" y="52" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="128" y="52" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="86" y="116" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><rect x="81" y="26" width="10" height="44" stroke-width="1"/><path d="M81,36L91,26" stroke-width="0.7"/><path d="M81,43L91,33" stroke-width="0.7"/><path d="M81,50L91,40" stroke-width="0.7"/><path d="M81,57L91,47" stroke-width="0.7"/><path d="M81,64L91,54" stroke-width="0.7"/><path d="M44,70L44,94" stroke-width="5"/><path d="M128,70L128,94" stroke-width="5"/><path d="M182,26h60v44h-60Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><rect x="182" y="26" width="60" height="44" stroke-width="1.6"/><path d="M266,26h60v44h-60Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><rect x="266" y="26" width="60" height="44" stroke-width="1.6"/><path d="M182,94h144v34h-144Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="182" y="94" width="144" height="34" stroke-width="1.6"/><text x="212" y="52" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="296" y="52" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="254" y="116" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><path d="M242,48L266,48" stroke-width="5"/><rect x="182" y="77" width="144" height="10" stroke-width="1"/><path d="M182,87L192,77" stroke-width="0.7"/><path d="M189,87L199,77" stroke-width="0.7"/><path d="M196,87L206,77" stroke-width="0.7"/><path d="M203,87L213,77" stroke-width="0.7"/><path d="M210,87L220,77" stroke-width="0.7"/><path d="M217,87L227,77" stroke-width="0.7"/><path d="M224,87L234,77" stroke-width="0.7"/><path d="M231,87L241,77" stroke-width="0.7"/><path d="M238,87L248,77" stroke-width="0.7"/><path d="M245,87L255,77" stroke-width="0.7"/><path d="M252,87L262,77" stroke-width="0.7"/><path d="M259,87L269,77" stroke-width="0.7"/><path d="M266,87L276,77" stroke-width="0.7"/><path d="M273,87L283,77" stroke-width="0.7"/><path d="M280,87L290,77" stroke-width="0.7"/><path d="M287,87L297,77" stroke-width="0.7"/><path d="M294,87L304,77" stroke-width="0.7"/><path d="M301,87L311,77" stroke-width="0.7"/><path d="M308,87L318,77" stroke-width="0.7"/><path d="M315,87L325,77" stroke-width="0.7"/><text x="86" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">first: both touch C</text><text x="254" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">then: A touches B</text><text x="86" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">wait until all is still</text><text x="254" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">nothing happens</text>
</svg>
<figcaption>Black bar: heat can pass. Hatched: it cannot.</figcaption>
</figure>

A is in equilibrium with C. B is in equilibrium with C. Now let A and B touch: **nothing happens**.

:::formula Zeroth law of thermodynamics
Two systems, each in thermal equilibrium with a third, are in thermal equilibrium with each other.
:::

C can be a thermometer. If it shows 37 °C under two tongues, those two people are equally warm. The quantity they share is called **[[temperature]]**.

<aside class="side-note"><b>Side note:</b> R. H. Fowler named the <b>zeroth law</b> around 1931, long after the first and second. It had to come before them, and the number 1 was taken.</aside>

```ng-mnemonic
id: mn-zero
title: The zeroth law
trick: A **friend** of my **friend** is no **stranger** to me.
meaning: A with C, B with C → A with B. The common friend C is the **thermometer**.
prompt: Which law lets a thermometer compare two bodies that never touch?
```

```ng-explain
id: zeroth-check
prompt: Two iron bars attract the same magnet. Must they attract each other? What does this say about the zeroth law?
lines: 2
answer: No, two plain iron bars do not attract each other. “Each with a third, so with each other” is not true for every relation. For thermal equilibrium it had to be found by experience.
```

**In one breath:** Equal to the same thermometer means equal to each other.

## What is inside

<figure class="fig" id="inside">
<svg viewBox="0 0 340 146" role="img" aria-label="A box of moving molecules at rest, and the same box rolling: the internal energy is the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,34h110v76h-110Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke="none"/><rect x="24" y="34" width="110" height="76" stroke-width="1.8"/><circle cx="90.1" cy="85.5" r="2.2" fill="currentColor" stroke="none"/><path d="M90.1,85.5L87.9,94.3" stroke-width="0.9"/><circle cx="105.6" cy="96.8" r="2.2" fill="currentColor" stroke="none"/><path d="M105.6,96.8L114.3,94.6" stroke-width="0.9"/><circle cx="36.6" cy="70.1" r="2.2" fill="currentColor" stroke="none"/><path d="M36.6,70.1L27.9,67.9" stroke-width="0.9"/><circle cx="118.9" cy="80.3" r="2.2" fill="currentColor" stroke="none"/><path d="M118.9,80.3L114.9,72.3" stroke-width="0.9"/><circle cx="115.1" cy="50.3" r="2.2" fill="currentColor" stroke="none"/><path d="M115.1,50.3L117.6,59" stroke-width="0.9"/><circle cx="76.2" cy="57.8" r="2.2" fill="currentColor" stroke="none"/><path d="M76.2,57.8L84.6,54.5" stroke-width="0.9"/><circle cx="82.9" cy="76.1" r="2.2" fill="currentColor" stroke="none"/><path d="M82.9,76.1L79.6,67.8" stroke-width="0.9"/><circle cx="35.2" cy="56.1" r="2.2" fill="currentColor" stroke="none"/><path d="M35.2,56.1L44,54.2" stroke-width="0.9"/><circle cx="59.2" cy="95.3" r="2.2" fill="currentColor" stroke="none"/><path d="M59.2,95.3L66.2,89.7" stroke-width="0.9"/><circle cx="102.9" cy="52.9" r="2.2" fill="currentColor" stroke="none"/><path d="M102.9,52.9L100.2,61.5" stroke-width="0.9"/><circle cx="89.6" cy="51.1" r="2.2" fill="currentColor" stroke="none"/><path d="M89.6,51.1L83.8,58" stroke-width="0.9"/><circle cx="34.2" cy="92.8" r="2.2" fill="currentColor" stroke="none"/><path d="M34.2,92.8L38.7,100.6" stroke-width="0.9"/><circle cx="52.9" cy="56.1" r="2.2" fill="currentColor" stroke="none"/><path d="M52.9,56.1L58.3,63.2" stroke-width="0.9"/><circle cx="122.4" cy="92.9" r="2.2" fill="currentColor" stroke="none"/><path d="M122.4,92.9L130.7,96.4" stroke-width="0.9"/><text x="79" y="20" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">counts: U</text><path d="M186,34h110v76h-110Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke="none"/><rect x="186" y="34" width="110" height="76" stroke-width="1.8"/><circle cx="252.1" cy="85.5" r="2.2" fill="currentColor" stroke="none"/><path d="M252.1,85.5L249.9,94.3" stroke-width="0.9"/><circle cx="267.6" cy="96.8" r="2.2" fill="currentColor" stroke="none"/><path d="M267.6,96.8L276.3,94.6" stroke-width="0.9"/><circle cx="198.6" cy="70.1" r="2.2" fill="currentColor" stroke="none"/><path d="M198.6,70.1L189.9,67.9" stroke-width="0.9"/><circle cx="280.9" cy="80.3" r="2.2" fill="currentColor" stroke="none"/><path d="M280.9,80.3L276.9,72.3" stroke-width="0.9"/><circle cx="277.1" cy="50.3" r="2.2" fill="currentColor" stroke="none"/><path d="M277.1,50.3L279.6,59" stroke-width="0.9"/><circle cx="238.2" cy="57.8" r="2.2" fill="currentColor" stroke="none"/><path d="M238.2,57.8L246.6,54.5" stroke-width="0.9"/><circle cx="244.9" cy="76.1" r="2.2" fill="currentColor" stroke="none"/><path d="M244.9,76.1L241.6,67.8" stroke-width="0.9"/><circle cx="197.2" cy="56.1" r="2.2" fill="currentColor" stroke="none"/><path d="M197.2,56.1L206,54.2" stroke-width="0.9"/><circle cx="221.2" cy="95.3" r="2.2" fill="currentColor" stroke="none"/><path d="M221.2,95.3L228.2,89.7" stroke-width="0.9"/><circle cx="264.9" cy="52.9" r="2.2" fill="currentColor" stroke="none"/><path d="M264.9,52.9L262.2,61.5" stroke-width="0.9"/><circle cx="251.6" cy="51.1" r="2.2" fill="currentColor" stroke="none"/><path d="M251.6,51.1L245.8,58" stroke-width="0.9"/><circle cx="196.2" cy="92.8" r="2.2" fill="currentColor" stroke="none"/><path d="M196.2,92.8L200.7,100.6" stroke-width="0.9"/><circle cx="214.9" cy="56.1" r="2.2" fill="currentColor" stroke="none"/><path d="M214.9,56.1L220.3,63.2" stroke-width="0.9"/><circle cx="284.4" cy="92.9" r="2.2" fill="currentColor" stroke="none"/><path d="M284.4,92.9L292.7,96.4" stroke-width="0.9"/><circle cx="206" cy="117" r="7" stroke-width="1.6"/><circle cx="276" cy="117" r="7" stroke-width="1.6"/><path d="M300,72L323,72" stroke-width="2.4" stroke="currentColor" stroke-linecap="butt"/><path d="M332,72L323,76L323,68Z" stroke="none" fill="currentColor"/><text x="316" y="62" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><text x="241" y="20" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">does not count: ½Mv²</text><text x="79" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">box at rest</text><text x="241" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">box on wheels, same U</text>
</svg>
<figcaption>U is the disordered motion inside, not the trip of the box.</figcaption>
</figure>

The **[[internal energy|internal-energy]]** U is the kinetic and potential energy of all the molecules, counted while the body as a whole is at rest. The motion of the whole body is **not** part of it. A flying bullet is not hot because it flies. It gets hot when it is stopped.

In an ideal gas the molecules do not attract each other. So U depends on one quantity alone:

:::formula Ideal gas
U depends only on T.

T constant ⇒ ΔU = 0
:::

```ng-explain
id: inside-check
prompt: A sealed bottle of air rides in a train at 100 km/h. Is the air in it warmer than in a bottle at the station? And when the train brakes hard?
lines: 2
answer: No: the common motion does not belong to U. While braking, the walls stir the gas a little, and that ordered motion turns into disordered motion: a tiny warming.
```

**In one breath:** U is the disordered energy inside, not the trip of the whole.

## Two ways in

<figure class="fig" id="twoways">
<svg viewBox="0 0 340 160" role="img" aria-label="A gas is warmed by flames, or by pushing the piston down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,62h64v44h-64Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M50,30V106H114V30" stroke-width="1.8"/><path d="M51,55h62v7h-62Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="51" y="55" width="62" height="7" stroke-width="1.2"/><path d="M82,55L82,38" stroke-width="2.4"/><path d="M73,38L91,38" stroke-width="2.4"/><path d="M70,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M70,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><path d="M94,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M94,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><text x="82" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heat</text><text x="82" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">hotter body needed</text><path d="M218,76h64v30h-64Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M218,30V106H282V30" stroke-width="1.8"/><path d="M219,69h62v7h-62Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="219" y="69" width="62" height="7" stroke-width="1.2"/><path d="M250,69L250,52" stroke-width="2.4"/><path d="M241,52L259,52" stroke-width="2.4"/><path d="M250,18L250,35" stroke-width="3" stroke="currentColor" stroke-linecap="butt"/><path d="M250,44L245.9,35L254.1,35Z" stroke="none" fill="currentColor"/><text x="266" y="28" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">push</text><text x="250" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">no hotter body needed</text><circle cx="273.7" cy="101" r="1.8" fill="currentColor" stroke="none"/><circle cx="226.9" cy="83.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="267.4" cy="96.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="258.8" cy="88.2" r="1.8" fill="currentColor" stroke="none"/><circle cx="255.5" cy="94.1" r="1.8" fill="currentColor" stroke="none"/><circle cx="246.4" cy="89.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="261.6" cy="101.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="273.4" cy="92.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="243.8" cy="99.8" r="1.8" fill="currentColor" stroke="none"/><circle cx="236.3" cy="82.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="105.7" cy="100.2" r="1.8" fill="currentColor" stroke="none"/><circle cx="58.9" cy="70.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="99.4" cy="93" r="1.8" fill="currentColor" stroke="none"/><circle cx="90.8" cy="78.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="87.5" cy="88.6" r="1.8" fill="currentColor" stroke="none"/><circle cx="78.4" cy="81.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="93.6" cy="101.8" r="1.8" fill="currentColor" stroke="none"/><circle cx="105.4" cy="86.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="75.8" cy="98.3" r="1.8" fill="currentColor" stroke="none"/><circle cx="68.3" cy="68.8" r="1.8" fill="currentColor" stroke="none"/>
</svg>
<figcaption>Two doors, one room: U grows either way.</figcaption>
</figure>

There are two ways to raise U:

- **[[Heat|heat]]:** put the gas next to something **hotter**.
- **[[Work|work]]:** **push**: press the piston down, stir, rub.

The warm gas does not tell you which.

<aside class="side-note"><b>Side note:</b> In 1798 Count Rumford watched cannon being bored in Munich. A blunt drill, turned by horses, brought water to the boil, and the heat came for as long as the horses walked. So heat could not be a fluid stored in the metal. The older <b>caloric</b> picture had said just that: a fluid that runs from the hotter to the colder body.</aside>

```ng-fill
id: door-fill
title: Heat or work?
cols: What happens | Door
row: palms rubbed together | [[work]]
row: hands round a cup of tea | [[heat]]
row: milk stirred for long | [[work]]
row: air pressed in a pump | [[work]]
row: a hot-water bag on a sore back | [[heat]]
```

**In one breath:** Heat needs a hotter body, work needs a push.

## Inside, or on the way?

U is like the money **in** your purse. Heat and work are payments: they exist only while they are made. No gas “contains 50 J of heat”.

So U is a **[[state variable|state-variable]]**: it depends only on the state now, not on the story behind it. P, V and T are too. **Q and W are not.**

```ng-fill
id: state-fill
title: In the purse, or a payment?
cols: Quantity | State variable?
row: temperature | [[yes]]
row: heat supplied | [[no]]
row: internal energy | [[yes]]
row: work done | [[no]]
row: volume | [[yes]]
```

**In one breath:** The state has U. Only the road has Q and W.

## The account

```ng-figure
id: account
title: The account of a system
svg:
<svg viewBox="0 0 340 154" role="img" aria-label="Heat enters a system from the left, work leaves on the right, the rest stays inside" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M112,44h116v84h-116Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="112" y="44" width="116" height="84" rx="6" stroke-width="2"/><path d="M114,82h112v44h-112Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="170" y="68" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">inside: U</text><text x="170" y="110" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔU</text><path d="M14,86L90,86" stroke-width="14" stroke="currentColor" stroke-linecap="butt"/><path d="M108,86L90,100.4L90,71.6Z" stroke="none" fill="currentColor"/><text x="52" y="68" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔQ</text><path d="M232,86L308,86" stroke-width="14" stroke="#E0B400" stroke-linecap="butt"/><path d="M326,86L308,100.4L308,71.6Z" stroke="none" fill="#E0B400"/><text x="280" y="68" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔW</text><text x="56" y="118" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">in as heat</text><text x="284" y="118" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">out as work</text><text x="170" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">what stays</text>
</svg>
caption: Gold, from now on, is work.
part: 24, 86 | Heat supplied, ΔQ | Energy that comes in because the surroundings are hotter.
part: 128, 108 | Rise of internal energy, ΔU | What stays inside. For an ideal gas it shows as a rise of T.
part: 312, 86 | Work done, ΔW | Energy that goes out because the gas pushes something away.
```

Energy is never lost. What comes in as heat goes partly out as work, and the rest stays:

:::formula First law of thermodynamics
$$\Delta Q=\Delta U+\Delta W$$

ΔQ: heat **to** the system

ΔW: work **by** the system
:::

The **[[first law|first-law-of-thermodynamics]]** is conservation of energy with heat in the account.

```ng-numerical
id: heater-num
title: Heater and piston
question: A heater gives a gas {{q}} J each second. The gas pushes a piston and does {{w}} J of work each second. How fast does its internal energy grow?
var: q | 100 | 200 | 10
var: w | 40 | 90 | 5
answer: q-w
unit: W
dp: 0
tol: 1
step: $\Delta U=\Delta Q-\Delta W$, for every second
step: $={{q}}-{{w}}=$ **{{q-w}} W**
```

```ng-video
id: video-first
title: First law of thermodynamics / internal energy | Grade 11 | Physics | NCERT | Khan Academy(IN accent)
youtube: https://www.youtube.com/watch?v=vZ5PMz8DNBk
channel: Khan Academy India - English
note: Afterwards draw the account on paper, with your own numbers on the two arrows. If a video writes ΔU = Q + W, its W is the work done on the gas.
```

**In one breath:** In as heat = stays inside + out as work.

## Signs, once and for all

:::formula Signs in physics
ΔQ > 0: heat goes **in**

ΔW > 0: the gas **pushes out**

ΔU > 0: more energy inside
:::

:::tip Chemistry has the other sign
Chemistry writes ΔU = q + w. There w is the work done **on** the system. Same law, other sign of w. Never mix the two in one answer.
:::

```ng-fill
id: sign-fill
title: Plus, minus or zero?
cols: The gas … | ΔQ | ΔW
row: is heated in a rigid can | [[+]] | [[0]]
row: is pressed, in an insulated cylinder | [[0]] | [[−]]
row: is pressed slowly, in a water bath | [[−]] | [[−]]
row: is heated under a free piston | [[+]] | [[+]]
```

```ng-numerical
id: sign-num
title: Pressed and cooled
question: A gas is pressed together with {{w}} J of work and gives {{q}} J of heat to the water around it. By how much does its internal energy change?
var: w | 200 | 400 | 20
var: q | 50 | 180 | 10
answer: w-q
unit: J
dp: 0
tol: 1
step: $\Delta W=-{{w}}$ J, $\Delta Q=-{{q}}$ J
step: $\Delta U=-{{q}}-(-{{w}})=$ **+{{w-q}} J**
```

**In one breath:** In is plus for heat, out is plus for work.

## Work is an area

<figure class="fig" id="parea">
<svg viewBox="0 0 340 136" role="img" aria-label="A piston of area A moves out by delta x; on the P–V graph the work is the rectangle under the line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,44h76v54h-76Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M150,40H14V102H150" stroke-width="1.8"/><path d="M90,43h9v56h-9Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="90" y="43" width="9" height="56" stroke-width="1.2"/><path d="M122,43h9v56h-9Z" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M102,71L115,71" stroke-width="2.2" stroke="#E0B400" stroke-linecap="butt"/><path d="M122,71L115,74.2L115,67.8Z" stroke="none" fill="#E0B400"/><text x="52" y="75" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gas, P</text><path d="M94,110L94,116" stroke-width="1"/><path d="M126,110L126,116" stroke-width="1"/><path d="M94,113L126,113" stroke-width="1"/><text x="110" y="128" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">Δx</text><text x="110" y="33" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area A</text><path d="M229.6,112V58.7H287.8V112Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M196,112L311.5,112" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M318,112L311.5,114.9L311.5,109.1Z" stroke="none" fill="currentColor"/><path d="M196,112L196,34.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M196,28L198.9,34.5L193.1,34.5Z" stroke="none" fill="currentColor"/><text x="316" y="126" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="192" y="36" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M229.6,58.7L287.8,58.7" stroke-width="2.4"/><path d="M229.6,58.7L229.6,112" stroke-width="1" stroke-dasharray="3 3"/><path d="M287.8,58.7L287.8,112" stroke-width="1" stroke-dasharray="3 3"/><text x="258.7" y="88" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">PΔV</text><text x="258.7" y="127" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔV</text>
</svg>
<figcaption>Force PA times distance Δx = pressure × change of volume.</figcaption>
</figure>

The gas presses with F = PA. The piston moves by Δx. So the work is PA Δx, and A Δx is the added volume:

:::formula Work of a gas
$$\Delta W=P\,\Delta V$$

P constant; P in Pa, V in m³
:::

On a P–V graph this is the **rectangle** under the line.

<figure class="fig" id="strips">
<svg viewBox="0 0 340 148" role="img" aria-label="The area under a falling P–V curve cut into thin strips" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M95,128L95,47.8L102.3,55.8L109.6,62.3L116.9,67.6L124.2,72.1L131.5,75.9L138.8,79.2L146,82.1L153.3,84.6L160.6,86.8L167.9,88.8L175.2,90.6L182.5,92.3L189.8,93.8L197.1,95.1L204.4,96.4L211.7,97.5L219,98.6L226.2,99.6L233.5,100.5L240.8,101.3L248.1,102.1L255.4,102.9L262.7,103.6L270,104.2L270,128Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M95,128V58.1H114.4V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M95,128V58.1H114.4V128" stroke-width="0.8"/><path d="M114.4,128V72.1H133.9V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M114.4,128V72.1H133.9V128" stroke-width="0.8"/><path d="M133.9,128V81.2H153.3V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M133.9,128V81.2H153.3V128" stroke-width="0.8"/><path d="M153.3,128V87.5H172.8V128Z" fill="#E0B400" fill-opacity="1" stroke="none"/><path d="M153.3,128V87.5H172.8V128" stroke-width="0.8"/><path d="M172.8,128V92.3H192.2V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M172.8,128V92.3H192.2V128" stroke-width="0.8"/><path d="M192.2,128V96H211.7V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M192.2,128V96H211.7V128" stroke-width="0.8"/><path d="M211.7,128V98.9H231.1V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M211.7,128V98.9H231.1V128" stroke-width="0.8"/><path d="M231.1,128V101.3H250.6V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M231.1,128V101.3H250.6V128" stroke-width="0.8"/><path d="M250.6,128V103.3H270V128Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M250.6,128V103.3H270V128" stroke-width="0.8"/><path d="M40,128L293.5,128" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M300,128L293.5,130.9L293.5,125.1Z" stroke="none" fill="currentColor"/><path d="M40,128L40,28.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M40,22L42.9,28.5L37.1,28.5Z" stroke="none" fill="currentColor"/><text x="298" y="142" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="36" y="30" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M95,47.8L102.3,55.8L109.6,62.3L116.9,67.6L124.2,72.1L131.5,75.9L138.8,79.2L146,82.1L153.3,84.6L160.6,86.8L167.9,88.8L175.2,90.6L182.5,92.3L189.8,93.8L197.1,95.1L204.4,96.4L211.7,97.5L219,98.6L226.2,99.6L233.5,100.5L240.8,101.3L248.1,102.1L255.4,102.9L262.7,103.6L270,104.2" stroke-width="2.4"/><text x="200" y="56" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">one strip: P dV</text><path d="M196,60L146,92" stroke-width="1"/><path d="M95,126L95,131" stroke-width="1"/><text x="95" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V<tspan dy="3" font-size="9">1</tspan></text><path d="M270,126L270,131" stroke-width="1"/><text x="270" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V<tspan dy="3" font-size="9">2</tspan></text>
</svg>
<figcaption>Pressure changes? Add up thin strips.</figcaption>
</figure>

If P changes on the way, cut the area into thin strips; $W=\int P\,dV$ is their sum. Volume grows: W is positive. Volume shrinks: negative. Volume fixed: no work.

```ng-numerical
id: pv-num
title: Pushing the lid
question: A gas at a steady {{p}} × 10⁵ Pa grows from {{a}} L to {{b}} L. How much work does it do?
var: p | 1 | 4 | 0.5
var: a | 1 | 3 | 0.5
var: b | 4 | 9 | 1
answer: p*100*(b-a)
unit: J
dp: 0
tol: 1
step: 1 L = 10⁻³ m³, so $\Delta V={{b-a}}\times10^{-3}$ m³
step: $W={{p}}\times10^5\times{{b-a}}\times10^{-3}=$ **{{p*100*(b-a):0}} J**
```

```ng-draw
id: draw-area
title: Draw the piston and its area
svg: ref: notes#parea
time: 4
```

**In one breath:** Work is the area under the P–V curve.

## Where the heat of boiling goes

<figure class="fig" id="steam">
<svg viewBox="0 0 340 146" role="img" aria-label="Of 2256 joule for boiling one gram, 2087 stay inside and 169 are work on the air" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="20" y="18" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1 g of water at 100 °C becomes steam</text><path d="M20,28h277.5v30h-277.5Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="20" y="28" width="277.5" height="30" stroke-width="1.3"/><path d="M297.5,28h22.5v30h-22.5Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><rect x="297.5" y="28" width="22.5" height="30" stroke-width="1.3"/><text x="158.8" y="48" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2087 J stay inside</text><text x="320" y="76" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">169 J push the air back</text><path d="M309,60L309,65" stroke-width="1"/><circle cx="34" cy="112" r="3.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><circle cx="34" cy="112" r="3.4" stroke-width="1.1"/><text x="46" y="116" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1 cm³</text><path d="M94,112L117,112" stroke-width="1.6" stroke="currentColor" stroke-linecap="butt"/><path d="M124,112L117,115.2L117,108.8Z" stroke="none" fill="currentColor"/><path d="M140,88h110v48h-110Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="140" y="88" width="110" height="48" stroke-width="1.3"/><text x="195" y="116" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1671 cm³ of steam</text>
</svg>
<figcaption>To scale. Gold: the work.</figcaption>
</figure>

One gram of water at 100 °C takes 2256 J to become steam. From 1 cm³ it swells to 1671 cm³ and must push the air aside:

:::skeleton Worked example: 1 g of water boils
**Given:** ΔQ = 2256 J, P = 1.013 × 10⁵ Pa

$$\Delta V=1670\times10^{-6}\ \text{m}^3$$

**Work on the air:**

$$\Delta W=P\,\Delta V=169\ \text{J}$$

**Stays inside:**

$$\Delta U=2256-169$$

$$\boxed{\Delta U=2087\ \text{J}}$$
:::

T did not change, and yet U rose: the molecules were pulled apart, and that is stored as potential energy.

```ng-explain
id: steam-check
prompt: Would boiling one gram need more or less heat if there were no air to push back?
lines: 2
answer: Less, by about 169 J: only ΔU would have to be paid. (The boiling point would shift too, so the number is not exact.)
```

**In one breath:** Most of the latent heat pulls molecules apart, a little lifts the air.

## Two roads from A to B

<figure class="fig" id="roads">
<svg viewBox="0 0 340 158" role="img" aria-label="Two roads from A to B on the P–V graph with different areas, 600 and 200 joule" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M66,120L66,57L118,57L118,120Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M40,120L147.5,120" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M154,120L147.5,122.9L147.5,117.1Z" stroke="none" fill="currentColor"/><path d="M40,120L40,32.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M40,26L42.9,32.5L37.1,32.5Z" stroke="none" fill="currentColor"/><text x="152" y="134" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="36" y="34" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M66,57L118,57" stroke-width="2.4"/><path d="M99.1,57L90.1,61L90.1,53Z" stroke="none" fill="currentColor"/><path d="M118,57L118,99" stroke-width="2.4"/><path d="M118,84.6L114,75.6L122,75.6Z" stroke="none" fill="currentColor"/><circle cx="66" cy="57" r="3.4" fill="currentColor" stroke="none"/><circle cx="118" cy="99" r="3.4" fill="currentColor" stroke="none"/><text x="63" y="49" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="128" y="93" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M66,118L66,123" stroke-width="1"/><text x="66" y="134" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><path d="M118,118L118,123" stroke-width="1"/><text x="118" y="134" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><path d="M37,99L42,99" stroke-width="1"/><text x="34" y="103" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">1</text><path d="M37,57L42,57" stroke-width="1"/><text x="34" y="61" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="92" y="86" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">600 J</text><path d="M234,120L234,99L286,99L286,120Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M208,120L315.5,120" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M322,120L315.5,122.9L315.5,117.1Z" stroke="none" fill="currentColor"/><path d="M208,120L208,32.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M208,26L210.9,32.5L205.1,32.5Z" stroke="none" fill="currentColor"/><text x="320" y="134" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="204" y="34" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M234,57L234,99" stroke-width="2.4"/><path d="M234,84.6L229.9,75.6L238.1,75.6Z" stroke="none" fill="currentColor"/><path d="M234,99L286,99" stroke-width="2.4"/><path d="M267.1,99L258.1,103L258.1,95Z" stroke="none" fill="currentColor"/><circle cx="234" cy="57" r="3.4" fill="currentColor" stroke="none"/><circle cx="286" cy="99" r="3.4" fill="currentColor" stroke="none"/><text x="231" y="49" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="296" y="93" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M234,118L234,123" stroke-width="1"/><text x="234" y="134" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><path d="M286,118L286,123" stroke-width="1"/><text x="286" y="134" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><path d="M205,99L210,99" stroke-width="1"/><text x="202" y="103" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">1</text><path d="M205,57L210,57" stroke-width="1"/><text x="202" y="61" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="274" y="112" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">200 J</text><text x="92" y="150" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">out first, then cool</text><text x="262" y="150" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">cool first, then out</text>
</svg>
<figcaption>P in 10⁵ Pa, V in litre. Same A, same B, different gold.</figcaption>
</figure>

A gas can grow first and then cool, or cool first and then grow. Same start, same end, but 600 J of work on one road and 200 J on the other.

ΔU is the same on both, because A and B are. So the **heat** must differ by the same 400 J.

:::formula Same ends, other road
ΔU: the same

ΔQ and ΔW: depend on the road

ΔQ − ΔW: the same
:::

```ng-numerical
id: road-num
title: Find one road from the other
question: On an adiabatic road from A to B, {{w}} J of work is done on a gas. On another road from A to B it takes in {{q}} J of heat. How much work does the gas do on that road?
var: w | 20 | 30 | 2
var: q | 40 | 60 | 5
answer: q-w
unit: J
dp: 0
tol: 1
step: First road: $\Delta Q=0$, $\Delta W=-{{w}}$ J, so $\Delta U=+{{w}}$ J
step: Second road, same ends, same ΔU: $\Delta W={{q}}-{{w}}=$ **{{q-w}} J**
```

**In one breath:** ΔU looks only at the ends. Q and W remember the road.

## The map of a gas

<figure class="fig" id="isotherms">
<svg viewBox="0 0 340 160" role="img" aria-label="Three isotherms of one mole of gas at 300, 450 and 600 kelvin, and the starting point S at 25 litre and 100 kilopascal" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,140L287.5,140" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M294,140L287.5,142.9L287.5,137.1Z" stroke="none" fill="currentColor"/><path d="M44,140L44,24.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,18L46.9,24.5L41.1,24.5Z" stroke="none" fill="currentColor"/><text x="292" y="154" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="26" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M92,46.9L99.7,59.7L107.3,69.5L115,77.1L122.7,83.2L130.3,88.3L138,92.5L145.7,96.1L153.3,99.1L161,101.8L168.7,104.2L176.3,106.2L184,108.1L191.7,109.7L199.3,111.2L207,112.6L214.7,113.8L222.3,114.9L230,116L237.7,116.9L245.3,117.8L253,118.6L260.7,119.4L268.3,120.1L276,120.7" stroke-width="2.6" class="u"/><text x="280" y="128.7" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">300 K</text><path d="M107.7,34.7L114.7,45.2L121.7,53.7L128.7,60.9L135.7,66.9L142.7,72.1L149.7,76.6L156.8,80.6L163.8,84L170.8,87.1L177.8,89.9L184.8,92.4L191.8,94.7L198.8,96.7L205.9,98.6L212.9,100.3L219.9,101.9L226.9,103.4L233.9,104.7L240.9,106L247.9,107.1L255,108.2L262,109.3L269,110.2L276,111.1" stroke-width="1.5"/><text x="280" y="115.1" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">450 K</text><path d="M128.9,34.7L135,41.8L141.1,48L147.3,53.5L153.4,58.3L159.5,62.7L165.7,66.6L171.8,70.1L177.9,73.3L184,76.2L190.2,78.9L196.3,81.3L202.4,83.6L208.6,85.7L214.7,87.7L220.8,89.5L227,91.2L233.1,92.7L239.2,94.2L245.3,95.6L251.5,96.9L257.6,98.2L263.7,99.3L269.9,100.4L276,101.5" stroke-width="1.5"/><text x="280" y="101.5" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">600 K</text><path d="M143.7,95.2L143.7,140" stroke-width="1" stroke-dasharray="3 3"/><path d="M143.7,95.2L44,95.2" stroke-width="1" stroke-dasharray="3 3"/><circle cx="143.7" cy="95.2" r="4" fill="currentColor" stroke="none"/><path d="M143.7,138L143.7,143" stroke-width="1"/><text x="143.7" y="154" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">25</text><path d="M244,138L244,143" stroke-width="1"/><text x="244" y="154" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">50</text><path d="M41,95.2L46,95.2" stroke-width="1"/><text x="38" y="99.2" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">100</text><path d="M41,50.4L46,50.4" stroke-width="1"/><text x="38" y="54.4" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">200</text><text x="135.7" y="111.2" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>1 mol. P in kPa, V in litre. S: our test gas at the start.</figcaption>
</figure>

For a fixed amount of gas, any two of P, V and T settle the third. The rule that ties them is the **[[equation of state|equation-of-state]]**:

:::formula Ideal gas
$$PV=\mu RT$$

R = 8.31 J mol⁻¹ K⁻¹
:::

So one **point** on the P–V map is one state. All points with the same T lie on a curve, an **[[isotherm]]**. Higher curves are hotter.

Our **test gas** starts at S: 1 mol of air, 300 K, 100 kPa, 25 L. It will go down every road of this chapter.

```ng-numerical
id: state-num
title: Read the map
question: 1 mol of gas has a volume of {{v}} L at {{p}} kPa. What is its temperature?
var: v | 20 | 40 | 4
var: p | 100 | 200 | 20
answer: p*v/8.31
unit: K
dp: 0
tol: 2
step: PV = {{p}} × 10³ × {{v}} × 10⁻³ = {{p*v}} J
step: $T=\dfrac{PV}{\mu R}=\dfrac{ {{p*v}} }{8.31}=$ **{{p*v/8.31:0}} K**
```

**In one breath:** A point is a state, a curve is a road.

## How much, or how strong?

<figure class="fig" id="halves">
<svg viewBox="0 0 340 108" role="img" aria-label="A box of gas is cut into two halves: pressure, temperature and density stay, volume, energy and mass are halved" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,26h130v70h-130Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="20" y="26" width="130" height="70" stroke-width="1.8"/><text x="85" y="54" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P, T, density</text><text x="85" y="76" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V, U, mass</text><path d="M158,61L178,61" stroke-width="1.8" stroke="currentColor" stroke-linecap="butt"/><path d="M186,61L178,64.6L178,57.4Z" stroke="none" fill="currentColor"/><path d="M196,26h130v70h-130Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="196" y="26" width="130" height="70" stroke-width="1.8"/><path d="M261,26L261,96" stroke-width="2.6"/><text x="228.5" y="54" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same</text><text x="228.5" y="76" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half</text><text x="293.5" y="54" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same</text><text x="293.5" y="76" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half</text>
</svg>
<figcaption>Cut the system in two and look.</figcaption>
</figure>

Cut a system in two, in your mind. What is halved is **[[extensive|extensive-property]]**: V, U, mass. What stays is **[[intensive|intensive-property]]**: P, T, density.

<aside class="side-note"><b>Side note:</b> This gives a quick test for formulas. Both sides must be of the same kind. PΔV is intensive × extensive, so extensive, like ΔQ and ΔU. The first law passes.</aside>

```ng-fill
id: ext-fill
title: Halved, or the same?
cols: Quantity | Kind
row: pressure | [[intensive]]
row: internal energy | [[extensive]]
row: temperature | [[intensive]]
row: volume | [[extensive]]
row: density | [[intensive]]
```

**In one breath:** Halved: extensive. Unchanged: intensive.

## Slowly, please

<figure class="fig" id="quasi">
<svg viewBox="0 0 340 138" role="img" aria-label="A block lifted off a piston gives a jump with no curve; sand removed grain by grain gives a smooth curve" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,76h60v34h-60Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M16,40V110H76V40" stroke-width="1.8"/><path d="M17,69h58v7h-58Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="17" y="69" width="58" height="7" stroke-width="1.2"/><path d="M30,49h32v20h-32Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="30" y="49" width="32" height="20" stroke-width="1.4"/><path d="M46,45L46,31" stroke-width="2.2" stroke="currentColor" stroke-linecap="butt"/><path d="M46,23L49.6,31L42.4,31Z" stroke="none" fill="currentColor"/><text x="46" y="130" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">block off: jump</text><path d="M188,76h60v34h-60Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M188,40V110H248V40" stroke-width="1.8"/><path d="M189,69h58v7h-58Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="189" y="69" width="58" height="7" stroke-width="1.2"/><path d="M196,69q22,-34 44,0Z" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M196,69q22,-34 44,0" stroke-width="1.2"/><circle cx="222" cy="43" r="1.4" fill="currentColor" stroke="none"/><circle cx="230" cy="37" r="1.4" fill="currentColor" stroke="none"/><circle cx="239" cy="34" r="1.4" fill="currentColor" stroke="none"/><text x="218" y="130" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">grain by grain</text><path d="M94,104L155.5,104" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M162,104L155.5,106.9L155.5,101.1Z" stroke="none" fill="currentColor"/><path d="M94,104L94,38.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M94,32L96.9,38.5L91.1,38.5Z" stroke="none" fill="currentColor"/><text x="160" y="118" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="90" y="40" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><circle cx="107" cy="54.4" r="3" fill="currentColor" stroke="none"/><circle cx="141.8" cy="90" r="3" fill="currentColor" stroke="none"/><text x="127.4" y="74.2" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">?</text><path d="M268,104L329.5,104" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M336,104L329.5,106.9L329.5,101.1Z" stroke="none" fill="currentColor"/><path d="M268,104L268,38.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M268,32L270.9,38.5L265.1,38.5Z" stroke="none" fill="currentColor"/><text x="334" y="118" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="264" y="40" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><circle cx="281.1" cy="54.4" r="3" fill="currentColor" stroke="none"/><circle cx="315.9" cy="90" r="3" fill="currentColor" stroke="none"/><path d="M281.1,54.1L282.5,59.1L283.9,63.1L285.4,66.5L286.9,69.4L288.3,71.9L289.8,74L291.2,75.9L292.6,77.6L294.1,79L295.6,80.3L297,81.5L298.4,82.6L299.9,83.6L301.4,84.5L302.8,85.3L304.2,86L305.7,86.7L307.1,87.4L308.6,87.9L310.1,88.5L311.5,89L312.9,89.5L314.4,90L315.9,90.4" stroke-width="2.4"/>
</svg>
<figcaption>A curve can be drawn only for the slow way.</figcaption>
</figure>

Pull the load off at once and the piston jumps. For a moment the gas has no single pressure and no single temperature.

Take the sand away grain by grain, and the gas is in equilibrium at every step. Such a process is **[[quasi-static]]**, “almost standing”. Only this kind gives a curve and an area.

```ng-explain
id: quasi-check
prompt: An explosion in a cylinder starts at one point of the P–V map and ends at another. Why can you not draw its path?
lines: 2
answer: In between, pressure and temperature differ from place to place. The gas as a whole has no P and no T, so there is no point on the map.
```

**In one breath:** No equilibrium on the way, no curve on the map.

## Four special roads

<figure class="fig" id="four">
<svg viewBox="0 0 360 182" role="img" aria-label="Four curves from one state S: straight up, straight to the right, and two falling curves, the adiabatic one steeper" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,160L297.5,160" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M304,160L297.5,162.9L297.5,157.1Z" stroke="none" fill="currentColor"/><path d="M44,160L44,24.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,18L46.9,24.5L41.1,24.5Z" stroke="none" fill="currentColor"/><text x="302" y="174" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="26" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M147.9,105L147.9,41.8" stroke-width="2.4"/><path d="M147.9,65.7L151.9,74.7L143.8,74.7Z" stroke="none" fill="currentColor"/><path d="M147.9,105L260.7,105" stroke-width="2.4"/><path d="M220.1,105L211.1,109L211.1,101Z" stroke="none" fill="currentColor"/><path d="M147.9,105L152.2,107.2L156.6,109.3L160.9,111.1L165.3,112.9L169.6,114.5L174,116L178.3,117.5L182.7,118.8L187,120.1L191.4,121.2L195.8,122.4L200.1,123.4L204.5,124.4L208.8,125.3L213.2,126.2L217.5,127.1L221.9,127.9L226.2,128.6L230.6,129.4L234.9,130.1L239.3,130.7L243.6,131.4L248,132L252.3,132.6" stroke-width="2.4"/><path d="M239.4,130.8L229.8,133.4L231.1,125.4Z" stroke="none" fill="currentColor"/><path d="M147.9,105L152.2,108.1L156.6,110.9L160.9,113.4L165.3,115.7L169.6,117.9L174,119.8L178.3,121.6L182.7,123.3L187,124.9L191.4,126.3L195.8,127.6L200.1,128.9L204.5,130.1L208.8,131.2L213.2,132.2L217.5,133.2L221.9,134.1L226.2,135L230.6,135.8L234.9,136.5L239.3,137.3L243.6,138L248,138.6L252.3,139.2" stroke-width="2.4"/><path d="M226.3,135L216.6,137.1L218.3,129.2Z" stroke="none" fill="currentColor"/><circle cx="147.9" cy="105" r="4.4" fill="currentColor" stroke="none"/><text x="155.9" y="51.8" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">isochoric (V)</text><text x="264.7" y="97" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">isobaric (P)</text><text x="257.3" y="134.6" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">isothermal (T)</text><text x="257.3" y="148.2" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">adiabatic (Q = 0)</text><text x="139.9" y="109" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>Four roads from the same state S.</figcaption>
</figure>

:::formula The four processes
**Isochoric:** V constant, W = 0

**Isobaric:** P constant, W = PΔV

**Isothermal:** T constant, ΔU = 0

**Adiabatic:** no heat, Q = 0
:::

Each name removes or simplifies one term of the first law. Find it first.

```ng-draw
id: draw-four
title: Draw the four roads
svg: ref: notes#four
time: 4
```

```ng-mnemonic
id: mn-four
title: What is constant?
trick: **CH**amber, **BAR**ometer, **THERM**ometer
meaning: iso**ch**oric: **ch**amber, V. iso**bar**ic: **bar**ometer, P. iso**therm**al: **therm**ometer, T. **Adiabatic**: no heat passes.
prompt: Isochoric, isobaric, isothermal: what stays constant in each?
```

```ng-fill
id: four-fill
title: Which term is zero?
cols: Process | Zero | So the first law says
row: isochoric | [[W]] | [[Q = ΔU]]
row: isothermal, ideal gas | [[ΔU]] | [[Q = W]]
row: adiabatic | [[Q]] | [[W = −ΔU]]
row: isobaric | [[none]] | [[Q = ΔU + PΔV]]
```

**In one breath:** Name the road, and you know which term is gone.

## Volume fixed

<figure class="fig" id="isochor">
<svg viewBox="0 0 340 154" role="img" aria-label="A rigid can is heated: on the graph a vertical line with no area below it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,40h70v66h-70Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="36" y="40" width="70" height="66" stroke-width="2.6"/><circle cx="56.7" cy="53.2" r="2" fill="currentColor" stroke="none"/><path d="M56.7,53.2L61.9,48.4" stroke-width="0.9"/><circle cx="47.6" cy="68.1" r="2" fill="currentColor" stroke="none"/><path d="M47.6,68.1L51.6,62.4" stroke-width="0.9"/><circle cx="93.6" cy="88" r="2" fill="currentColor" stroke="none"/><path d="M93.6,88L86.6,87.7" stroke-width="0.9"/><circle cx="85.3" cy="59.1" r="2" fill="currentColor" stroke="none"/><path d="M85.3,59.1L79.3,62.7" stroke-width="0.9"/><circle cx="73" cy="61.8" r="2" fill="currentColor" stroke="none"/><path d="M73,61.8L67.3,57.8" stroke-width="0.9"/><circle cx="55.6" cy="94.4" r="2" fill="currentColor" stroke="none"/><path d="M55.6,94.4L49.2,97.3" stroke-width="0.9"/><circle cx="60.7" cy="79.3" r="2" fill="currentColor" stroke="none"/><path d="M60.7,79.3L64.4,85.3" stroke-width="0.9"/><circle cx="83.5" cy="90.7" r="2" fill="currentColor" stroke="none"/><path d="M83.5,90.7L81.2,97.3" stroke-width="0.9"/><circle cx="76.7" cy="81.6" r="2" fill="currentColor" stroke="none"/><path d="M76.7,81.6L79.4,75.1" stroke-width="0.9"/><circle cx="93.1" cy="76.6" r="2" fill="currentColor" stroke="none"/><path d="M93.1,76.6L99.8,78.5" stroke-width="0.9"/><path d="M56,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M56,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><path d="M84,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M84,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><text x="71" y="28" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rigid can</text><path d="M200,116L313.5,116" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M320,116L313.5,118.9L313.5,113.1Z" stroke="none" fill="currentColor"/><path d="M200,116L200,32.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M200,26L202.9,32.5L197.1,32.5Z" stroke="none" fill="currentColor"/><text x="318" y="130" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="196" y="34" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M255,92L255,50" stroke-width="2.4"/><path d="M255,62.3L259.1,71.3L250.9,71.3Z" stroke="none" fill="currentColor"/><circle cx="255" cy="92" r="3.4" fill="currentColor" stroke="none"/><circle cx="255" cy="50" r="3.4" fill="currentColor" stroke="none"/><text x="264" y="96" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="264" y="54" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2</text><text x="272" y="146" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">no area: W = 0</text>
</svg>
<figcaption>The volume is fixed, so nothing is pushed.</figcaption>
</figure>

In an **[[isochoric]]** process nothing moves. **All** the heat stays inside, and the gas gets hotter. The heat for one mole and one kelvin is the **[[molar specific heat capacity|molar-specific-heat-capacity]]** at constant volume:

:::formula Heat at constant volume
$$\Delta Q=\Delta U=\mu C_V\,\Delta T$$

Air, N₂, O₂, H₂: C<sub>V</sub> = 20.8

He, Ar: 12.5 (J mol⁻¹ K⁻¹)
:::

<aside class="side-note"><b>Side note:</b> A spray can in a fire is just this road: no work, all the heat inside, P up with T, until the can bursts.</aside>

```ng-numerical
id: can-num
title: The can in the sun
question: A closed can holds {{m}} mol of air at 27 °C. In a parked car it warms up to {{t}} °C. How much heat has the air taken in? ($C_V$ = 20.8 J mol⁻¹ K⁻¹)
var: m | 0.5 | 2 | 0.5
var: t | 47 | 77 | 5
answer: m*20.8*(t-27)
unit: J
dp: 0
tol: 2
step: V fixed: $W=0$, $\Delta Q=\mu C_V\Delta T$
step: $={{m}}\times20.8\times{{t-27}}=$ **{{m*20.8*(t-27):0}} J**
```

**In one breath:** V fixed: all the heat stays inside.

## Pressure fixed

<figure class="fig" id="isobar">
<svg viewBox="0 0 340 154" role="img" aria-label="A gas under a free piston is heated: on the graph a level line with a rectangle below" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,72h64v34h-64Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M40,36V106H104V36" stroke-width="1.8"/><path d="M41,65h62v7h-62Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="41" y="65" width="62" height="7" stroke-width="1.2"/><path d="M41,42h62v7h-62Z" stroke-width="1" stroke-dasharray="3 3"/><path d="M56,49h32v16h-32Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="56" y="49" width="32" height="16" stroke-width="1.3"/><path d="M122,66L122,54" stroke-width="2" stroke="#E0B400" stroke-linecap="butt"/><path d="M122,46L125.6,54L118.4,54Z" stroke="none" fill="#E0B400"/><path d="M58,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M58,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><path d="M86,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M86,136c-9,-1 -9,-11 -3,-17c0,4 2,4 3,-7c7,7 10,21 0,24Z" stroke-width="1"/><text x="72" y="26" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">free piston</text><path d="M227.5,116L227.5,68L282.5,68L282.5,116Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M200,116L313.5,116" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M320,116L313.5,118.9L313.5,113.1Z" stroke="none" fill="currentColor"/><path d="M200,116L200,32.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M200,26L202.9,32.5L197.1,32.5Z" stroke="none" fill="currentColor"/><text x="318" y="130" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="196" y="34" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M227.5,68L282.5,68" stroke-width="2.4"/><path d="M262.2,68L253.2,72L253.2,64Z" stroke="none" fill="currentColor"/><circle cx="227.5" cy="68" r="3.4" fill="currentColor" stroke="none"/><circle cx="282.5" cy="68" r="3.4" fill="currentColor" stroke="none"/><text x="255" y="98" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><text x="272" y="146" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W = P(V₂ − V₁)</text>
</svg>
<figcaption>The load stays the same, so the pressure does.</figcaption>
</figure>

Under a free piston with a steady load the gas is heated, grows, and pushes. This is the **[[isobaric]]** road:

:::formula Work at constant pressure
$$W=P(V_2-V_1)=\mu R\,(T_2-T_1)$$
:::

The test gas doubles its volume at 100 kPa. So T doubles too, to 600 K, and W = 8.31 × 300 = 2.49 kJ.

```ng-numerical
id: isobar-num
title: The work, from T alone
question: {{m}} mol of gas are warmed by {{t}} K at constant pressure. How much work does the gas do?
var: m | 1 | 4 | 0.5
var: t | 20 | 100 | 10
answer: m*8.31*t
unit: J
dp: 0
tol: 2
step: $W=\mu R\,\Delta T$; the pressure itself is not needed
step: $={{m}}\times8.31\times{{t}}=$ **{{m*8.31*t:0}} J**
```

**In one breath:** P fixed: heat pays for U and for the push.

## Why the free piston costs more

<figure class="fig" id="cpcv">
<svg viewBox="0 0 340 154" role="img" aria-label="One mole warmed by one kelvin: 20.8 joule in a rigid can, 29.1 joule under a free piston" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="86" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V fixed</text><text x="256" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P fixed</text><path d="M50,40h50v50h-50Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="50" y="40" width="50" height="50" stroke-width="2.6"/><text x="75" y="69" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+1 K</text><path d="M220,48h50v42h-50Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M220,30V90H270V30" stroke-width="1.8"/><path d="M221,41h48v7h-48Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="221" y="41" width="48" height="7" stroke-width="1.2"/><text x="245" y="75" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+1 K</text><path d="M116,49.6h26v82.4h-26Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="116" y="49.6" width="26" height="82.4" stroke-width="1.3"/><path d="M286,49.6h26v82.4h-26Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="286" y="49.6" width="26" height="82.4" stroke-width="1.3"/><path d="M286,16.7h26v32.9h-26Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><rect x="286" y="16.7" width="26" height="32.9" stroke-width="1.3"/><text x="129" y="146" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">20.8 J</text><text x="299" y="146" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">29.1 J</text><text x="200" y="122" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gold: 8.3 J</text><text x="200" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">lift the piston</text><text x="75" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">all stays inside</text>
</svg>
<figcaption>One mole of nitrogen, one kelvin, two bills.</figcaption>
</figure>

Warm one mole by one kelvin. In both vessels U rises by the same amount, since U depends only on T. But the free piston is lifted as well, and that must be paid extra: exactly **R**.

:::formula Difference of the two heat capacities
$$C_P-C_V=R$$

for one mole of an ideal gas
:::

:::skeleton Derivation (3 marks)
**First law, 1 mol:** ΔQ = ΔU + PΔV

**V fixed**, ΔV = 0:

$$C_V=\frac{\Delta U}{\Delta T}$$

**P fixed**, the same ΔU:

$$C_P=\frac{\Delta U}{\Delta T}+P\,\frac{\Delta V}{\Delta T}$$

**PV = RT**, P fixed, so PΔV = RΔT:

$$\boxed{C_P-C_V=R}$$
:::

Their ratio has a name of its own: **γ = C<sub>P</sub>/C<sub>V</sub>**, 1.40 for air, 1.67 for helium. It comes back below.

```ng-derive
id: derive-cpcv
title: Derive the difference of the heat capacities
prompt: Show that for one mole of an ideal gas the molar specific heat capacities at constant pressure and at constant volume differ by R.
time: 6
check: First law for one mole: $\Delta Q=\Delta U+P\Delta V$ | 1
check: At constant volume $C_V=\Delta U/\Delta T$, and U depends only on T | 1
check: At constant pressure $P\Delta V=R\Delta T$ from $PV=RT$, so $C_P-C_V=R$ | 1
```

```ng-numerical
id: n2-num
title: Warming nitrogen
question: {{g}} g of nitrogen (M = 28 g mol⁻¹) are warmed by {{t}} K at constant pressure. How much heat is needed? ($C_P$ = 29.1 J mol⁻¹ K⁻¹)
var: g | 14 | 42 | 7
var: t | 20 | 60 | 5
answer: g/28*29.1*t
unit: J
dp: 0
tol: 2
step: $\mu=\dfrac{ {{g}} }{28}={{g/28:2}}$ mol
step: $\Delta Q=\mu C_P\Delta T=$ **{{g/28*29.1*t:0}} J**
```

**In one breath:** The extra R lifts the piston.

## A mole of a solid

<figure class="fig" id="solids">
<svg viewBox="0 0 340 150" role="img" aria-label="Molar heat capacities of carbon, aluminium, copper, silver and lead against the line 3R" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,107.3h34v20.7h-34Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="30" y="107.3" width="34" height="20.7" stroke-width="1.2"/><text x="47" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">carbon</text><text x="47" y="121.6" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6.1</text><path d="M90,45h34v83h-34Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="90" y="45" width="34" height="83" stroke-width="1.2"/><text x="107" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">aluminium</text><text x="107" y="90.5" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">24.4</text><path d="M150,44.7h34v83.3h-34Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="150" y="44.7" width="34" height="83.3" stroke-width="1.2"/><text x="167" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">copper</text><text x="167" y="90.3" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">24.5</text><path d="M210,41.3h34v86.7h-34Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="210" y="41.3" width="34" height="86.7" stroke-width="1.2"/><text x="227" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">silver</text><text x="227" y="88.7" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">25.5</text><path d="M270,37.9h34v90.1h-34Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="270" y="37.9" width="34" height="90.1" stroke-width="1.2"/><text x="287" y="142" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">lead</text><text x="287" y="87" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">26.5</text><path d="M18,128L326,128" stroke-width="1.4"/><path d="M18,43.2L326,43.2" stroke-width="1.6" stroke-dasharray="5 4"/><text x="26" y="37.2" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3R = 24.9</text>
</svg>
<figcaption>J mol⁻¹ K⁻¹ at room temperature.</figcaption>
</figure>

A solid hardly expands, so C<sub>P</sub> and C<sub>V</sub> are nearly equal. Per **kilogram** copper needs 386 J, lead only 128. Per **mole** almost every solid needs the same:

:::formula Molar heat of a solid
$$C\approx3R=24.9\ \text{J mol}^{-1}\,\text{K}^{-1}$$
:::

A mole is a count of atoms, and at room temperature each atom takes the same share. Carbon is an exception. Chapter 12 explains the 3R.

```ng-numerical
id: solid-num
title: Guess the metal’s heat
question: An unknown metal has a molar mass of {{m}} g mol⁻¹. Estimate its specific heat capacity from 3R.
var: m | 50 | 200 | 10
answer: 24.93/m*1000
unit: J kg⁻¹ K⁻¹
dp: 0
tol: 3
step: $s=\dfrac{3R}{M}=\dfrac{24.9}{ {{m/1000}} }$
step: **{{24.93/m*1000:0}} J kg⁻¹ K⁻¹**
```

**In one breath:** Count atoms, not kilograms, and solids agree.

## Temperature fixed

<figure class="fig" id="isowork">
<svg viewBox="0 0 340 162" role="img" aria-label="A gas in a large bath expands slowly at 300 kelvin; the area under the isotherm is 1.73 kilojoule" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,86h108v52h-108Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M16,64V138H124V64" stroke-width="1.6"/><path d="M42,74h56v46h-56Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M42,34V120H98V34" stroke-width="1.8"/><path d="M43,67h54v7h-54Z" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="43" y="67" width="54" height="7" stroke-width="1.2"/><text x="70" y="104" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">300 K</text><text x="70" y="154" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">large water bath</text><path d="M110,60L110,48" stroke-width="2" stroke="#E0B400" stroke-linecap="butt"/><path d="M110,40L113.6,48L106.4,48Z" stroke="none" fill="#E0B400"/><path d="M28,112L35,112" stroke-width="3" stroke="currentColor" stroke-linecap="butt"/><path d="M42,112L35,115.2L35,108.8Z" stroke="none" fill="currentColor"/><path d="M112,112L105,112" stroke-width="3" stroke="currentColor" stroke-linecap="butt"/><path d="M98,112L105,108.8L105,115.2Z" stroke="none" fill="currentColor"/><path d="M236,132L236,48.7L238.3,52L240.5,55.1L242.8,57.9L245,60.6L247.3,63L249.5,65.3L251.8,67.5L254,69.5L256.3,71.4L258.5,73.2L260.8,74.9L263,76.4L265.3,77.9L267.5,79.4L269.8,80.7L272,82L274.3,83.2L276.5,84.4L278.8,85.5L281,86.5L283.3,87.6L285.5,88.5L287.8,89.4L290,90.3L290,132Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M182,132L315.5,132" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M322,132L315.5,134.9L315.5,129.1Z" stroke="none" fill="currentColor"/><path d="M182,132L182,28.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M182,22L184.9,28.5L179.1,28.5Z" stroke="none" fill="currentColor"/><text x="320" y="146" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="178" y="30" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M236,48.7L238.3,52L240.5,55.1L242.8,57.9L245,60.6L247.3,63L249.5,65.3L251.8,67.5L254,69.5L256.3,71.4L258.5,73.2L260.8,74.9L263,76.4L265.3,77.9L267.5,79.4L269.8,80.7L272,82L274.3,83.2L276.5,84.4L278.8,85.5L281,86.5L283.3,87.6L285.5,88.5L287.8,89.4L290,90.3" stroke-width="2.4"/><path d="M269,80.4L259.3,78.8L263.8,72.1Z" stroke="none" fill="currentColor"/><circle cx="236" cy="48.7" r="3.4" fill="currentColor" stroke="none"/><circle cx="290" cy="90.3" r="3.4" fill="currentColor" stroke="none"/><path d="M236,130L236,135" stroke-width="1"/><text x="236" y="146" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><path d="M290,130L290,135" stroke-width="1"/><text x="290" y="146" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2V</text><text x="262" y="112" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.73 kJ</text>
</svg>
<figcaption>Heat in from the bath, work out at the piston, the same amount.</figcaption>
</figure>

Now the test gas grows slowly in a large bath, a **heat reservoir** that keeps it at 300 K. T is constant, so ΔU = 0. Whatever comes in as heat goes out as work: **Q = W**. This is the **[[isothermal]]** road.

The pressure falls on the way, so P must be written with V before you add up the strips:

:::skeleton Derivation (3 marks)
**Strip by strip,** with P = μRT/V:

$$W=\int_{V_1}^{V_2}P\,dV=\mu RT\int_{V_1}^{V_2}\frac{dV}V$$

$$\boxed{W=\mu RT\,\ln\frac{V_2}{V_1}}$$
:::

For the doubled volume: 8.31 × 300 × ln 2 = **1.73 kJ**. If the gas is pressed instead, ln is negative: work goes in, heat comes out.

```ng-derive
id: derive-iso
title: Derive the isothermal work
prompt: Derive the work done by μ moles of an ideal gas that expands isothermally from V₁ to V₂ at temperature T. What is the heat taken in?
time: 6
check: $W=\int P\,dV$ with $P=\mu RT/V$ | 1
check: T is constant and comes out of the integral: $W=\mu RT\ln(V_2/V_1)$ | 1
check: $\Delta U=0$ for an ideal gas, so $Q=W$ | 1
```

```ng-numerical
id: iso-num
title: Slow expansion
question: {{m}} mol of an ideal gas expand slowly at 27 °C to {{r}} times the volume. How much heat do they take in?
var: m | 1 | 3 | 0.5
var: r | 2 | 5 | 1
answer: m*8.31*300*ln(r)
unit: J
dp: 0
tol: 3
step: $\Delta U=0$, so $Q=W=\mu RT\ln\dfrac{V_2}{V_1}$
step: $={{m}}\times8.31\times300\times{{ln(r):3}}=$ **{{m*8.31*300*ln(r):0}} J**
```

```ng-video
id: video-iso
title: Work done by isothermic process | Thermodynamics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=iiFWoXQPOJc
channel: Khan Academy
note: It writes n for the moles where we write μ. Afterwards derive the formula once with the page closed.
```

**In one breath:** T fixed: heat in = work out = μRT ln (V₂/V₁).

## No heat at all

<figure class="fig" id="steeper">
<svg viewBox="0 0 340 170" role="img" aria-label="Isotherm and adiabat through one point: the adiabat is steeper on both sides" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,150L287.5,150" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M294,150L287.5,152.9L287.5,147.1Z" stroke="none" fill="currentColor"/><path d="M44,150L44,22.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,16L46.9,22.5L41.1,22.5Z" stroke="none" fill="currentColor"/><text x="292" y="164" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="24" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M88,32.9L92.4,43.5L96.8,52.4L101.2,59.9L105.6,66.4L110,71.9L114.4,76.8L118.8,81.1L123.2,84.9L127.6,88.4L132,91.5L136.4,94.2L140.8,96.8L145.2,99.1L149.6,101.2L154,103.2L158.4,105L162.8,106.6L167.2,108.2L171.6,109.6L176,111L180.4,112.2L184.8,113.4L189.2,114.5L193.6,115.6L198,116.5L202.4,117.5L206.8,118.4L211.2,119.2L215.6,120L220,120.7L224.4,121.4L228.8,122.1L233.2,122.8L237.6,123.4L242,124L246.4,124.5L250.8,125.1L255.2,125.6L259.6,126.1L264,126.6" stroke-width="2.2" class="u"/><path d="M98.4,29.3L102.5,41.1L106.7,51L110.8,59.5L115,66.8L119.1,73.2L123.2,78.7L127.4,83.6L131.5,88L135.7,91.9L139.8,95.3L143.9,98.5L148.1,101.3L152.2,103.9L156.4,106.3L160.5,108.4L164.6,110.4L168.8,112.3L172.9,113.9L177.1,115.5L181.2,116.9L185.3,118.3L189.5,119.6L193.6,120.7L197.8,121.8L201.9,122.8L206,123.8L210.2,124.7L214.3,125.6L218.5,126.4L222.6,127.2L226.7,127.9L230.9,128.6L235,129.2L239.2,129.8L243.3,130.4L247.4,131L251.6,131.5L255.7,132L259.9,132.5L264,132.9" stroke-width="2.8"/><circle cx="143.7" cy="98.3" r="4.4" fill="currentColor" stroke="none"/><text x="151.7" y="92.3" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text><text x="269" y="127.6" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T fixed</text><text x="269" y="141.9" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q = 0</text><text x="150" y="34" font-size="11" text-anchor="start" fill="currentColor" stroke="none">squeezed: warmer, so P is higher</text><path d="M147,31L107,40" stroke-width="0.9"/><text x="180" y="72" font-size="11" text-anchor="start" fill="currentColor" stroke="none">let out: colder, so P is lower</text><path d="M214,76L214,106" stroke-width="0.9"/>
</svg>
<figcaption>1 mol of air through S. The adiabatic curve is steeper by the factor γ.</figcaption>
</figure>

Wrap the cylinder in foam, or be so quick that heat has no time to pass: **[[adiabatic]]**. Let the gas grow, and it pays for the work from its own U. It **cools**. Press it, and it **warms**, with no flame anywhere. That is the bicycle pump.

So P falls faster than on the isotherm.

:::formula Adiabatic process
$$PV^\gamma=\text{constant}$$

$$TV^{\gamma-1}=\text{constant}$$

γ = C<sub>P</sub>/C<sub>V</sub>; quasi-static, ideal gas
:::

At the crossing point the adiabat is steeper by just the factor γ. The Sheets page proves the law; the book only quotes it.

```ng-graph
id: gamma-graph
title: Two curves through S
x: volume (L) | 8 | 60
y: pressure (kPa) | 0 | 320
curve: T fixed | 2493/x
curve: no heat | 100*(24.93/x)^g
slider: g | γ | 1.05 | 1.70 | 0.05 | 1.40
preset: air | g=1.40
preset: helium | g=1.65
note: Move γ towards 1 and the two curves become one. The larger γ, the less a molecule can store inside, and the faster it cools.
```

```ng-numerical
id: half-num
title: Pressed to a part
question: An insulated cylinder of air is pressed quickly to 1/{{r}} of its volume. By what factor does the pressure rise? (γ = 1.4)
var: r | 2 | 6 | 1
answer: r^1.4
unit: times
dp: 2
tol: 3
step: $P_1V_1^\gamma=P_2V_2^\gamma$, so $\dfrac{P_2}{P_1}=\left(\dfrac{V_1}{V_2}\right)^{1.4}$
step: $={{r}}^{1.4}=$ **{{r^1.4:2}}**, more than the {{r}} of an isotherm
```

```ng-video
id: video-syringe
title: Fire Syringe
youtube: https://www.youtube.com/watch?v=4qe1Ueifekg
channel: Veritasium
note: Watch the cotton at the bottom. Then calculate the temperature in the tube for a volume pressed to 1/15, starting at 300 K. Never try it with fuel.
```

**In one breath:** No heat in: grow and cool, shrink and warm.

## Paid from its own purse

<figure class="fig" id="adwork">
<svg viewBox="0 0 340 170" role="img" aria-label="The adiabat falls from the 300 kelvin isotherm to the 227 kelvin isotherm; the area under it is 1.51 kilojoule" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M143.7,150L143.7,46.7L147.9,52.4L152,57.6L156.2,62.4L160.3,66.7L164.5,70.7L168.6,74.4L172.8,77.8L177,80.9L181.1,83.8L185.3,86.5L189.4,89.1L193.6,91.4L197.7,93.6L201.9,95.7L206,97.6L210.2,99.5L214.4,101.2L218.5,102.8L222.7,104.3L226.8,105.8L231,107.1L235.1,108.4L239.3,109.7L243.4,110.8L243.4,150Z" fill="#E0B400" fill-opacity="0.75" stroke="none"/><path d="M44,150L287.5,150" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M294,150L287.5,152.9L287.5,147.1Z" stroke="none" fill="currentColor"/><path d="M44,150L44,22.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,16L46.9,22.5L41.1,22.5Z" stroke="none" fill="currentColor"/><text x="292" y="164" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="24" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M132,32.9L137.8,40.2L143.7,46.6L149.5,52.3L155.3,57.4L161.2,62.1L167,66.2L172.8,70L178.7,73.5L184.5,76.7L190.3,79.6L196.2,82.3L202,84.8L207.8,87.1L213.7,89.3L219.5,91.3L225.3,93.2L231.2,94.9L237,96.6L242.8,98.2L248.7,99.7L254.5,101L260.3,102.4L266.2,103.6L272,104.8" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M112,35.1L118.7,45.4L125.3,54L132,61.2L138.7,67.5L145.3,72.9L152,77.7L158.7,81.9L165.3,85.6L172,89L178.7,92L185.3,94.7L192,97.2L198.7,99.5L205.3,101.6L212,103.5L218.7,105.3L225.3,106.9L232,108.5L238.7,109.9L245.3,111.2L252,112.4L258.7,113.6L265.3,114.7L272,115.7" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M143.7,46.7L147.9,52.4L152,57.6L156.2,62.4L160.3,66.7L164.5,70.7L168.6,74.4L172.8,77.8L177,80.9L181.1,83.8L185.3,86.5L189.4,89.1L193.6,91.4L197.7,93.6L201.9,95.7L206,97.6L210.2,99.5L214.4,101.2L218.5,102.8L222.7,104.3L226.8,105.8L231,107.1L235.1,108.4L239.3,109.7L243.4,110.8" stroke-width="2.4"/><path d="M201.7,95.7L191.9,95.1L195.7,87.9Z" stroke="none" fill="currentColor"/><circle cx="143.7" cy="46.7" r="3.4" fill="currentColor" stroke="none"/><circle cx="243.4" cy="110.8" r="3.4" fill="currentColor" stroke="none"/><text x="276" y="105.8" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">300 K</text><text x="276" y="124.7" font-size="10.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">227 K</text><path d="M143.7,148L143.7,153" stroke-width="1"/><text x="143.7" y="164" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><path d="M243.4,148L243.4,153" stroke-width="1"/><text x="243.4" y="164" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2V</text><text x="190" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.51 kJ</text><text x="150.7" y="41.7" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>The gas pays for the work from its own purse and cools.</figcaption>
</figure>

With Q = 0 the first law reads W = −ΔU. For an ideal gas ΔU = μC<sub>V</sub>ΔT, and C<sub>V</sub> = R/(γ − 1):

:::formula Adiabatic work
$$W=\frac{\mu R\,(T_1-T_2)}{\gamma-1}$$

$$=\frac{P_1V_1-P_2V_2}{\gamma-1}$$
:::

The test gas doubles its volume again, now insulated. T₂ = 300/2<sup>0.4</sup> = **227 K**, and W = 8.31 × 72.6/0.4 = **1.51 kJ**. The isotherm gave more, 1.73 kJ.

:::tip Kelvin, always
TV<sup>γ−1</sup> with °C gives nonsense. Change to kelvin first, and back at the end.
:::

```ng-numerical
id: diesel-num
title: An engine without a spark
question: A diesel engine takes in air at 27 °C and presses it to 1/{{r}} of its volume, so fast that no heat escapes. How hot does the air get? (γ = 1.4)
var: r | 14 | 22 | 1
answer: 300*r^0.4
unit: K
dp: 0
tol: 3
step: $T_2=T_1\left(\dfrac{V_1}{V_2}\right)^{0.4}=300\times{{r}}^{0.4}$
step: **{{300*r^0.4:0}} K**, enough to light the fuel
```

**In one breath:** Adiabatic work = loss of internal energy.

## Why mountains are cold

<figure class="fig" id="mountain">
<svg viewBox="0 0 340 156" role="img" aria-label="A parcel of dry air rises beside a mountain, swells and cools by ten degrees for each kilometre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,146L120,60L150,84L186,38L250,146Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><path d="M10,146L120,60L150,84L186,38L250,146" stroke-width="1.4"/><path d="M6,146L334,146" stroke-width="1.4"/><circle cx="282" cy="122" r="16" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="282" cy="122" r="16" stroke-width="1.4"/><text x="282" y="126" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30 °C</text><circle cx="282" cy="80" r="19" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="282" cy="80" r="19" stroke-width="1.4"/><text x="282" y="84" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">20 °C</text><circle cx="282" cy="32" r="22" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="282" cy="32" r="22" stroke-width="1.4"/><text x="282" y="36" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 °C</text><path d="M282,106L282,106" stroke-width="1.6" stroke="currentColor" stroke-linecap="butt"/><path d="M282,100L284.7,106L279.3,106Z" stroke="none" fill="currentColor"/><path d="M282,61L282,61" stroke-width="1.6" stroke="currentColor" stroke-linecap="butt"/><path d="M282,55L284.7,61L279.3,61Z" stroke="none" fill="currentColor"/><text x="318" y="130" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0</text><text x="322" y="86" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="326" y="14" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 km</text>
</svg>
<figcaption>Dry air on its way up: it swells, pushes, and cools.</figcaption>
</figure>

Air that rises comes under less pressure. It swells and pushes the air around it aside. It is a poor conductor, so almost no heat comes in, and it **cools**: dry air by about 10 °C for each kilometre.

Sunlight warms the **ground**, and the ground warms the air from below. Being nearer to the Sun changes nothing.

<aside class="side-note"><b>Side note:</b> When damp air has cooled far enough, its vapour condenses: a cloud. That gives back latent heat, so damp air cools by only 5 to 7 °C for each kilometre.</aside>

```ng-numerical
id: hill-num
title: Up to the pass
question: Dry air at {{t}} °C climbs {{h}} km. Take 9.8 °C for each kilometre. How cold does it get?
var: t | 20 | 40 | 5
var: h | 1 | 3 | 0.5
answer: t-9.8*h
unit: °C
dp: 1
tol: 3
step: Cooling: $9.8\times{{h}}={{9.8*h:1}}$ °C
step: **{{t-9.8*h:1}} °C**
```

**In one breath:** Rising air swells, works, and pays with its warmth.

## Three bills for one doubling

<figure class="fig" id="bills">
<svg viewBox="0 0 340 150" role="img" aria-label="Heat, change of internal energy and work, in kilojoule, for one mole doubled in volume in three ways" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="72" y="13" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P fixed</text><path d="M30,34.4h22v71.6h-22Z" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><rect x="30" y="34.4" width="22" height="71.6" stroke-width="1.2"/><text x="41" y="30.4" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">8.7</text><text x="41" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Q</text><path d="M58,54.9h22v51.1h-22Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="58" y="54.9" width="22" height="51.1" stroke-width="1.2"/><text x="69" y="50.9" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6.2</text><text x="69" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">ΔU</text><path d="M86,85.6h22v20.4h-22Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><rect x="86" y="85.6" width="22" height="20.4" stroke-width="1.2"/><text x="97" y="81.6" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2.5</text><text x="97" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">W</text><text x="180" y="13" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T fixed</text><path d="M138,91.8h22v14.2h-22Z" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><rect x="138" y="91.8" width="22" height="14.2" stroke-width="1.2"/><text x="149" y="87.8" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.7</text><text x="149" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Q</text><text x="177" y="102" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0</text><text x="177" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">ΔU</text><path d="M194,91.8h22v14.2h-22Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><rect x="194" y="91.8" width="22" height="14.2" stroke-width="1.2"/><text x="205" y="87.8" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.7</text><text x="205" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">W</text><text x="288" y="13" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q = 0</text><text x="257" y="102" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0</text><text x="257" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Q</text><path d="M274,106h22v12.4h-22Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="274" y="106" width="22" height="12.4" stroke-width="1.2"/><text x="285" y="130.4" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−1.5</text><text x="285" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">ΔU</text><path d="M302,93.6h22v12.4h-22Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><rect x="302" y="93.6" width="22" height="12.4" stroke-width="1.2"/><text x="313" y="89.6" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.5</text><text x="313" y="142" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">W</text><path d="M20,106L330,106" stroke-width="1.3"/>
</svg>
<figcaption>1 mol from S to twice the volume. All in kJ.</figcaption>
</figure>

One gas, one start, the volume doubled three times. The **isobar** gives the most work and needs the most heat. The **isotherm** passes all its heat on. The **adiabat** gets nothing and pays from inside.

For a **compression** the order turns round: there the adiabat costs the most work, because the gas grows hot and pushes back harder.

```ng-explain
id: bills-check
prompt: You must press a gas to half its volume with as little work as possible. Quickly or slowly? Insulated or in water?
lines: 2
answer: Slowly and in cool water (isothermal). Quick or insulated pressing warms the gas, its pressure rises faster and the area gets larger. This is why big compressors are cooled.
```

```ng-draw
id: draw-steeper
title: Draw isotherm and adiabat
svg: ref: notes#steeper
time: 4
```

**In one breath:** Expansion: isobaric > isothermal > adiabatic work.

## Expansion into nothing

<figure class="fig" id="free">
<svg viewBox="0 0 340 132" role="img" aria-label="Gas in one bulb, the other empty; after the tap is opened the gas fills both at the same temperature" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="46" cy="68" r="30" class="uf" fill="currentColor" fill-opacity="0.38" stroke="none"/><circle cx="46" cy="68" r="30" stroke-width="1.8"/><circle cx="122" cy="68" r="30" stroke-width="1.8"/><path d="M76,63H92M76,73H92" stroke-width="1.6"/><path d="M84,56L84,80" stroke-width="3"/><path d="M84,52L84,56" stroke-width="2"/><path d="M76,52L92,52" stroke-width="2.4"/><circle cx="36.6" cy="69.6" r="1.8" fill="currentColor" stroke="none"/><circle cx="50.5" cy="52.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="28.5" cy="80.1" r="1.8" fill="currentColor" stroke="none"/><circle cx="37.3" cy="58.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="63.8" cy="66.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="50.9" cy="81.2" r="1.8" fill="currentColor" stroke="none"/><circle cx="46.8" cy="76.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="55.3" cy="71.3" r="1.8" fill="currentColor" stroke="none"/><circle cx="38.8" cy="51.1" r="1.8" fill="currentColor" stroke="none"/><circle cx="44" cy="83.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="59.6" cy="53.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="50.6" cy="60.8" r="1.8" fill="currentColor" stroke="none"/><circle cx="58.8" cy="85.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="38.6" cy="77.7" r="1.8" fill="currentColor" stroke="none"/><text x="122" y="72" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">nothing</text><circle cx="218" cy="68" r="30" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="218" cy="68" r="30" stroke-width="1.8"/><circle cx="294" cy="68" r="30" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="294" cy="68" r="30" stroke-width="1.8"/><path d="M248,63H264M248,73H264" stroke-width="1.6"/><path d="M256,52L256,56" stroke-width="2"/><path d="M256,44L256,56" stroke-width="2.4"/><circle cx="208.5" cy="53.7" r="1.8" fill="currentColor" stroke="none"/><circle cx="202.4" cy="64.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="233" cy="78.8" r="1.8" fill="currentColor" stroke="none"/><circle cx="227.5" cy="58" r="1.8" fill="currentColor" stroke="none"/><circle cx="219.3" cy="60" r="1.8" fill="currentColor" stroke="none"/><circle cx="207.7" cy="83.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="211.2" cy="72.6" r="1.8" fill="currentColor" stroke="none"/><circle cx="284.2" cy="84.6" r="1.8" fill="currentColor" stroke="none"/><circle cx="280.5" cy="75.4" r="1.8" fill="currentColor" stroke="none"/><circle cx="279.1" cy="58.9" r="1.8" fill="currentColor" stroke="none"/><circle cx="312" cy="57.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="299.1" cy="66.5" r="1.8" fill="currentColor" stroke="none"/><circle cx="289.6" cy="54.1" r="1.8" fill="currentColor" stroke="none"/><circle cx="289.6" cy="73.8" r="1.8" fill="currentColor" stroke="none"/><text x="84" y="18" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">tap shut</text><text x="256" y="18" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">tap open</text><text x="84" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P, V, T</text><text x="256" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½P, 2V, T</text>
</svg>
<figcaption>Insulated all round. Nobody is pushed.</figcaption>
</figure>

Open a tap between a full and an empty bulb, all insulated. The gas grows, but does it **push** anybody? No: W = 0. No heat comes: Q = 0. So ΔU = 0, and an ideal gas has **the same temperature** as before.

At twice the volume and the same T the pressure is **half**.

:::tip Insulated, but no curve
Free expansion is not quasi-static. On the way there is no P and no curve. Use only the start and the end.
:::

<aside class="side-note"><b>Side note:</b> A real gas cools a very little here, because its molecules attract each other and have to be pulled apart.</aside>

```ng-numerical
id: free-num
title: Through the tap
question: A gas at {{p}} kPa fills a bulb of 2.0 L. A tap to an empty bulb of {{v}} L is opened. All is insulated. What is the final pressure?
var: p | 100 | 300 | 25
var: v | 2 | 8 | 1
answer: p*2/(2+v)
unit: kPa
dp: 1
tol: 2
step: T stays the same, so $P_1V_1=P_2V_2$
step: $P_2=\dfrac{ {{p}}\times2}{ {{2+v}} }=$ **{{p*2/(2+v):1}} kPa**
```

**In one breath:** Nobody pushed, nothing paid: T stays.

## There and back again

```ng-steps
id: cycle-steps
title: Where the net work comes from
svg:
<svg viewBox="0 0 340 162" role="img" aria-label="A closed loop on the P–V graph: area under the way out, area under the way back, and the area inside" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M70,142L263.5,142" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M270,142L263.5,144.9L263.5,139.1Z" stroke="none" fill="currentColor"/><path d="M70,142L70,26.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M70,20L72.9,26.5L67.1,26.5Z" stroke="none" fill="currentColor"/><text x="268" y="156" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="66" y="28" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2L226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2Z" stroke-width="1" stroke-dasharray="3 3"/><circle cx="103.2" cy="83.2" r="3.4" fill="currentColor" stroke="none"/><text x="93.2" y="87.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><circle cx="226.8" cy="83.2" r="3.4" fill="currentColor" stroke="none"/><text x="237.8" y="87.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text></g><g data-step="2"><path d="M103.2,142L103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2L226.8,142Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2" stroke-width="2.4"/><path d="M174.2,50L165.1,53.7L165.4,45.6Z" stroke="none" fill="currentColor"/></g><g data-step="3"><path d="M103.2,142L103.2,83.2L108,89.1L112.8,93.5L117.5,97.2L122.2,100.6L127,103.7L131.8,106.4L136.5,108.7L141.2,110.8L146,112.4L150.8,113.7L155.5,114.6L160.2,115.2L165,115.4L169.8,115.2L174.5,114.6L179.2,113.7L184,112.4L188.8,110.8L193.5,108.7L198.2,106.4L203,103.7L207.7,100.6L212.5,97.2L217.2,93.5L222,89.1L226.8,83.2L226.8,142Z" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2" stroke-width="2.4"/><path d="M155.8,115L164.9,111.3L164.6,119.4Z" stroke="none" fill="currentColor"/></g><g data-step="4"><path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2L226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2Z" fill="#E0B400" fill-opacity="1" stroke="none"/><path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2L226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2Z" stroke-width="2.4"/><text x="165" y="88" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">net work</text></g>
</svg>
step: A gas goes from A to B and back to A, by another road.
step: On the way out it does work: the whole area under the upper road.
step: On the way back work is done on it: the area under the lower road.
step: What is left is the area **inside** the loop.
```

<figure class="fig" id="cycle">
<svg viewBox="0 0 340 162" role="img" aria-label="A closed clockwise loop on the P–V graph with its inside shaded" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2L226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2Z" fill="#E0B400" fill-opacity="0.8" stroke="none"/><path d="M70,142L263.5,142" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M270,142L263.5,144.9L263.5,139.1Z" stroke="none" fill="currentColor"/><path d="M70,142L70,26.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M70,20L72.9,26.5L67.1,26.5Z" stroke="none" fill="currentColor"/><text x="268" y="156" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="66" y="28" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M103.2,83.2L108,77L112.8,72.5L117.5,68.5L122.2,65L127,61.8L131.8,59L136.5,56.5L141.2,54.4L146,52.7L150.8,51.4L155.5,50.4L160.2,49.8L165,49.6L169.8,49.8L174.5,50.4L179.2,51.4L184,52.7L188.8,54.4L193.5,56.5L198.2,59L203,61.8L207.7,65L212.5,68.5L217.2,72.5L222,77L226.8,83.2" stroke-width="2.4"/><path d="M174.2,50L165.1,53.7L165.4,45.6Z" stroke="none" fill="currentColor"/><path d="M226.8,83.2L222,89.1L217.2,93.5L212.5,97.2L207.7,100.6L203,103.7L198.2,106.4L193.5,108.7L188.8,110.8L184,112.4L179.2,113.7L174.5,114.6L169.8,115.2L165,115.4L160.2,115.2L155.5,114.6L150.8,113.7L146,112.4L141.2,110.8L136.5,108.7L131.8,106.4L127,103.7L122.2,100.6L117.5,97.2L112.8,93.5L108,89.1L103.2,83.2" stroke-width="2.4"/><path d="M155.8,115L164.9,111.3L164.6,119.4Z" stroke="none" fill="currentColor"/><text x="165" y="88" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">net work</text><circle cx="103.2" cy="83.2" r="3.4" fill="currentColor" stroke="none"/><text x="93.2" y="87.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text>
</svg>
<figcaption>Back at A: ΔU = 0. Clockwise: work comes out.</figcaption>
</figure>

A **[[cyclic process|cyclic-process]]** ends where it began. So ΔU = 0, and over the whole round:

:::formula Cyclic process
$$Q_\text{net}=W_\text{net}$$

= area inside the loop

Clockwise: work comes out
:::

<aside class="side-note"><b>Side note:</b> Your lungs draw such a loop with each breath, and the heart does so with each beat: its area is the work of the muscle.</aside>

```ng-numerical
id: loop-num
title: Once round the rectangle
question: A gas goes clockwise round a rectangle on the P–V graph: from {{a}} L to {{b}} L at {{p}} × 10⁵ Pa, and back at 1 × 10⁵ Pa. What is the net work of one round?
var: a | 1 | 3 | 1
var: b | 4 | 8 | 1
var: p | 2 | 5 | 0.5
answer: (p-1)*100*(b-a)
unit: J
dp: 0
tol: 1
step: Sides of the loop: ${{p-1}}\times10^5$ Pa and ${{b-a}}\times10^{-3}$ m³
step: **{{(p-1)*100*(b-a):0}} J**
```

**In one breath:** A full round: ΔU = 0, work = area inside.

## What the first law allows

<figure class="fig" id="book">
<svg viewBox="0 0 340 162" role="img" aria-label="A book falls on a table and warms it; the reverse, a book that jumps up while the table cools, never happens" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,100L130,100" stroke-width="3"/><path d="M34,100L34,136" stroke-width="2"/><path d="M116,100L116,136" stroke-width="2"/><path d="M55,88h40v12h-40Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="55" y="88" width="40" height="12" rx="2" stroke-width="1.4"/><path d="M59,97L91,97" stroke-width="0.8"/><path d="M55,40h40v12h-40Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="55" y="40" width="40" height="12" rx="2" stroke-width="1.4"/><path d="M59,49L91,49" stroke-width="0.8"/><path d="M75,56L75,76" stroke-width="1.8" stroke="currentColor" stroke-linecap="butt"/><path d="M75,84L71.4,76L78.6,76Z" stroke="none" fill="currentColor"/><text x="75" y="24" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">every day</text><path d="M200,100L310,100" stroke-width="3"/><path d="M214,100L214,136" stroke-width="2"/><path d="M296,100L296,136" stroke-width="2"/><path d="M235,40h40v12h-40Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="235" y="40" width="40" height="12" rx="2" stroke-width="1.4"/><path d="M239,49L271,49" stroke-width="0.8"/><path d="M255,84L255,64" stroke-width="1.8" stroke="currentColor" stroke-linecap="butt"/><path d="M255,56L258.6,64L251.4,64Z" stroke="none" fill="currentColor"/><path d="M235,88h40v12h-40Z" stroke-width="1" stroke-dasharray="3 3"/><text x="255" y="24" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">never</text><text x="75" y="154" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">table a little warmer</text><text x="255" y="154" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">table a little cooler</text>
</svg>
<figcaption>Both pictures obey the first law.</figcaption>
</figure>

A book falls: its energy ends as warmth in book and table. Now backwards: the table cools a little, and the book jumps up. Energy is conserved here too. **Yet nobody has ever seen it.**

So there must be a second rule, one that gives a **direction**: the **[[second law of thermodynamics|second-law-of-thermodynamics]]**.

```ng-numerical
id: book-num
title: How little it would take
question: A table of {{m}} kg (s = 1700 J kg⁻¹ K⁻¹) would have to cool to throw a 1 kg book up by 1 m. By how much? (g = 9.8 m s⁻²)
var: m | 5 | 20 | 1
answer: 9.8/(m*1700)*1000
unit: mK
dp: 2
tol: 4
step: Energy needed: $mgh=9.8$ J
step: $\Delta T=\dfrac{9.8}{ {{m}}\times1700}$ K = **{{9.8/(m*1700)*1000:2}} mK**. There is plenty of energy, and it never happens.
```

**In one breath:** The first law counts, the second gives the direction.

## No free ride on warm water

<figure class="fig" id="machines">
<svg viewBox="0 0 340 192" role="img" aria-label="Heat engine: heat flows from hot to cold and part becomes work. Refrigerator: work drives heat from cold to hot" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,16h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="20" y="16" width="120" height="26" stroke-width="1.6"/><text x="80" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hot, T₁</text><path d="M20,140h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="20" y="140" width="120" height="26" stroke-width="1.6"/><text x="80" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">cold, T₂</text><circle cx="64" cy="91" r="19" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><circle cx="64" cy="91" r="19" stroke-width="1.8"/><path d="M64,44L64,60" stroke-width="13" stroke="currentColor" stroke-linecap="butt"/><path d="M64,72L51,60L77,60Z" stroke="none" fill="currentColor"/><path d="M64,110L64,128" stroke-width="7" stroke="currentColor" stroke-linecap="butt"/><path d="M64,138L56,128L72,128Z" stroke="none" fill="currentColor"/><path d="M84,91L112,91" stroke-width="8" stroke="#E0B400" stroke-linecap="butt"/><path d="M124,91L112,100.6L112,81.4Z" stroke="none" fill="#E0B400"/><text x="42" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₁</text><text x="42" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₂</text><text x="110" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><path d="M200,16h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><rect x="200" y="16" width="120" height="26" stroke-width="1.6"/><text x="260" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hot, T₁</text><path d="M200,140h120v26h-120Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="200" y="140" width="120" height="26" stroke-width="1.6"/><text x="260" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">cold, T₂</text><circle cx="244" cy="91" r="19" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><circle cx="244" cy="91" r="19" stroke-width="1.8"/><path d="M244,72L244,56" stroke-width="13" stroke="currentColor" stroke-linecap="butt"/><path d="M244,44L257,56L231,56Z" stroke="none" fill="currentColor"/><path d="M244,138L244,120" stroke-width="7" stroke="currentColor" stroke-linecap="butt"/><path d="M244,110L252,120L236,120Z" stroke="none" fill="currentColor"/><path d="M304,91L276,91" stroke-width="8" stroke="#E0B400" stroke-linecap="butt"/><path d="M264,91L276,81.4L276,100.6Z" stroke="none" fill="#E0B400"/><text x="222" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₁</text><text x="222" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q₂</text><text x="290" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><text x="80" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heat engine</text><text x="260" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">refrigerator</text>
</svg>
<figcaption>Q₁ = Q₂ + W on both sides. Only the arrows turn.</figcaption>
</figure>

Work turns wholly into heat: just rub. The other way there is always a rest. A **[[heat engine|heat-engine]]** takes Q₁ from a hot body, does work W and must hand Q₂ on to a **colder** one.

:::formula Kelvin–Planck statement
No process is possible whose **sole result** is that heat from a reservoir is absorbed and **completely** turned into work.
:::

:::formula Efficiency
$$\eta=\frac W{Q_1}=1-\frac{Q_2}{Q_1}<1$$
:::

A ship in a warm sea lacks not energy but a colder body to give Q₂ to.

:::tip “Sole result”
In an isothermal expansion heat turns fully into work, and that is allowed. It is not the only result: the gas is larger afterwards.
:::

<aside class="side-note"><b>Side note:</b> Heat engines and refrigerators are not named in the 2026–27 syllabus. They stay here because the second law is stated with them. Know the two drawings and the two statements.</aside>

```ng-numerical
id: eta-num
title: The bill of an engine
question: An engine takes {{q}} J of heat in each round and does {{w}} J of work. How much heat does it hand on?
var: q | 500 | 1000 | 50
var: w | 100 | 300 | 25
answer: q-w
unit: J
dp: 0
tol: 1
step: A full round: $\Delta U=0$, so $Q_2=Q_1-W$
step: **{{q-w}} J**; the efficiency is {{100*w/q:0}} %
```

**In one breath:** Heat never turns wholly into work and nothing else.

## Heat does not climb by itself

:::formula Clausius statement
No process is possible whose **sole result** is the transfer of heat from a colder to a hotter body.
:::

Turn the engine round and you have a **[[refrigerator]]**. It does carry heat from cold to hot, but only with work, and the socket pays: Q₁ = Q₂ + W.

So look at the coil at the back. It gives the kitchen the heat from the food **and** the electric energy. With the door open the two heats cancel, and W is left over: the room gets **warmer**.

Break one statement and you break the other: see the Sheets page.

```ng-numerical
id: fridge-num
title: The kitchen with the open fridge
question: A refrigerator with its door open runs on {{p}} W in a closed, insulated kitchen. How much energy does the kitchen gain in one hour?
var: p | 100 | 250 | 10
answer: p*3.6
unit: kJ
dp: 0
tol: 1
step: Heat taken from the room and given back to it cancel.
step: What stays is the electric energy: ${{p}}\times3600$ J = **{{p*3.6:0}} kJ**
```

```ng-video
id: video-entropy
title: What is entropy? - Jeff Phillips
youtube: https://www.youtube.com/watch?v=YM-uykVfq_E
channel: TED-Ed
note: Why does energy spread out? Watch it for the picture, then answer in two lines: why does ice in a warm room never get colder? Entropy itself is taught in Chemistry, Chapter 5.
```

```ng-mnemonic
id: mn-second
title: Two people, one law
trick: **K**elvin: no engine **k**eeps it all. **C**lausius: **c**old never pays hot for nothing.
meaning: **K**elvin–Planck: some heat must be handed on, so η < 1. **C**lausius: heat goes from **c**old to hot only with work.
prompt: Which statement of the second law is about engines, and which about refrigerators?
```

**In one breath:** From cold to hot only for a price.

## The film run backwards

<figure class="fig" id="oneway">
<svg viewBox="0 0 340 136" role="img" aria-label="Three one-way processes: ink spreads in water, a sliding box stops, heat flows from hot to cold" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="58" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mixing</text><text x="170" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction</text><text x="282" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heat through a gap</text><path d="M30,34V104Q30,110 36,110H80Q86,110 86,104V34" stroke-width="1.6"/><path d="M31,48H85V104Q85,109 80,109H36Q31,109 31,104Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M58,52c10,4 4,14 14,18s2,14 -4,16s-12,-6 -20,0s-12,-6 -4,-14s4,-16 14,-20Z" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><circle cx="58" cy="40" r="2.6" class="uf" fill="currentColor" fill-opacity="0.7" stroke="none"/><circle cx="58" cy="40" r="2.6" stroke-width="1"/><path d="M120,100L222,100" stroke-width="1.8"/><path d="M186,78h28v22h-28Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="186" y="78" width="28" height="22" stroke-width="1.4"/><path d="M126,78h28v22h-28Z" stroke-width="1" stroke-dasharray="3 3"/><path d="M158,88L175,88" stroke-width="1.6" stroke="currentColor" stroke-linecap="butt"/><path d="M182,88L175,91.2L175,84.8Z" stroke="none" fill="currentColor"/><path d="M192,108q4,4 8,0t8,0" stroke-width="1"/><path d="M236,56h40v44h-40Z" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="236" y="56" width="40" height="44" stroke-width="1.6"/><path d="M292,56h40v44h-40Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke="none"/><rect x="292" y="56" width="40" height="44" stroke-width="1.6"/><path d="M270,78L290,78" stroke-width="5" stroke="currentColor" stroke-linecap="butt"/><path d="M300,78L290,86L290,70Z" stroke="none" fill="currentColor"/><text x="251" y="50" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hot</text><text x="314" y="50" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">cold</text><text x="58" y="128" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">ink in water</text><text x="170" y="128" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">a box slides</text><text x="284" y="128" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">hot to cold</text>
</svg>
<figcaption>Film any of them, run the film backwards, and everybody laughs.</figcaption>
</figure>

A process is **[[reversible|reversible-process]]** if it can be turned back so that system **and** surroundings return to where they were. Real processes are **[[irreversible|irreversible-process]]**. There are two causes:

1. **No equilibrium on the way:** free expansion, an explosion, heat across a real difference in temperature.
2. **Dissipation:** friction, viscosity, electric resistance.

So reversible means **quasi-static and without friction**. It is an ideal that shows the best that could be done.

```ng-fill
id: rev-fill
title: Why can it not be undone?
cols: Process | Cause
row: a brake stops a wheel | [[friction]]
row: gas leaks into the kitchen | [[no equilibrium]]
row: a hot pan cools in the room | [[no equilibrium]]
row: a spoon stirs honey | [[viscosity]]
row: sand taken off grain by grain, no friction | [[reversible (ideal)]]
```

**In one breath:** Reversible = quasi-static + no friction, and never quite real.

## The best engine there can be

<figure class="fig" id="carnot">
<svg viewBox="0 0 340 180" role="img" aria-label="Carnot cycle: two isotherms at T1 and T2 joined by two adiabats, the area inside shaded" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2L153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145L278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124L141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8Z" fill="#E0B400" fill-opacity="0.8" stroke="none"/><path d="M44,160L297.5,160" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M304,160L297.5,162.9L297.5,157.1Z" stroke="none" fill="currentColor"/><path d="M44,160L44,20.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,14L46.9,20.5L41.1,20.5Z" stroke="none" fill="currentColor"/><text x="302" y="174" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="22" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2" stroke-width="2.4"/><path d="M127.2,89.6L117.9,86.4L123.5,80.5Z" stroke="none" fill="currentColor"/><path d="M153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145" stroke-width="2.4"/><path d="M225.5,137L215.8,138.9L217.7,131Z" stroke="none" fill="currentColor"/><path d="M278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124" stroke-width="2.4"/><path d="M200.1,137.5L209.6,134.6L208.5,142.7Z" stroke="none" fill="currentColor"/><path d="M141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8" stroke-width="2.4"/><path d="M110.9,92.6L119.3,97.7L112.6,102.3Z" stroke="none" fill="currentColor"/><circle cx="89.5" cy="30.8" r="3.4" fill="currentColor" stroke="none"/><text x="98.5" y="24.8" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><circle cx="153.1" cy="106.2" r="3.4" fill="currentColor" stroke="none"/><text x="163.1" y="102.2" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2</text><circle cx="278.7" cy="145" r="3.4" fill="currentColor" stroke="none"/><text x="288.7" y="141" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><circle cx="141.8" cy="124" r="3.4" fill="currentColor" stroke="none"/><text x="132.8" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><text x="136.6" y="82.9" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T₁, Q₁ in</text><text x="223.9" y="128.8" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q = 0</text><text x="196.9" y="155.3" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T₂, Q₂ out</text><text x="107.6" y="103.5" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Q = 0</text>
</svg>
<figcaption>Two isotherms, two adiabats. Gold: the work of one round.</figcaption>
</figure>

```ng-steps
id: carnot-steps
title: One round of the Carnot cycle
svg:
<svg viewBox="0 0 340 180" role="img" aria-label="The four steps of the Carnot cycle, one after the other" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M44,160L297.5,160" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M304,160L297.5,162.9L297.5,157.1Z" stroke="none" fill="currentColor"/><path d="M44,160L44,20.5" stroke-width="1.3" stroke="currentColor" stroke-linecap="butt"/><path d="M44,14L46.9,20.5L41.1,20.5Z" stroke="none" fill="currentColor"/><text x="302" y="174" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">V</text><text x="40" y="22" font-size="12" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">P</text><path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2L153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145L278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124L141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8Z" stroke-width="1" stroke-dasharray="3 3"/><circle cx="89.5" cy="30.8" r="3.4" fill="currentColor" stroke="none"/><text x="98.5" y="24.8" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><circle cx="153.1" cy="106.2" r="3.4" fill="currentColor" stroke="none"/><text x="163.1" y="102.2" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2</text><circle cx="278.7" cy="145" r="3.4" fill="currentColor" stroke="none"/><text x="288.7" y="141" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><circle cx="141.8" cy="124" r="3.4" fill="currentColor" stroke="none"/><text x="132.8" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text></g><g data-step="2"><path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2" stroke-width="2.8"/><path d="M127.2,89.6L117.9,86.4L123.5,80.5Z" stroke="none" fill="currentColor"/></g><g data-step="3"><path d="M153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145" stroke-width="2.8"/><path d="M225.5,137L215.8,138.9L217.7,131Z" stroke="none" fill="currentColor"/></g><g data-step="4"><path d="M278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124" stroke-width="2.8"/><path d="M200.1,137.5L209.6,134.6L208.5,142.7Z" stroke="none" fill="currentColor"/></g><g data-step="5"><path d="M141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8" stroke-width="2.8"/><path d="M110.9,92.6L119.3,97.7L112.6,102.3Z" stroke="none" fill="currentColor"/></g><g data-step="6"><path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2L153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145L278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124L141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><path d="M89.5,30.8L92.1,38L94.8,44.3L97.4,50.1L100.1,55.3L102.7,60L105.4,64.3L108,68.3L110.7,71.9L113.3,75.3L116,78.4L118.6,81.3L121.3,84L123.9,86.5L126.6,88.9L129.2,91.1L131.9,93.2L134.5,95.1L137.2,97L139.8,98.7L142.5,100.4L145.1,102L147.8,103.4L150.4,104.8L153.1,106.2" stroke-width="2.4"/><path d="M127.2,89.6L117.9,86.4L123.5,80.5Z" stroke="none" fill="currentColor"/><path d="M153.1,106.2L158.3,110.2L163.6,113.8L168.8,117L174,119.8L179.3,122.4L184.5,124.7L189.7,126.8L195,128.7L200.2,130.4L205.4,132L210.7,133.4L215.9,134.8L221.1,136L226.4,137.1L231.6,138.2L236.8,139.2L242.1,140.1L247.3,140.9L252.6,141.7L257.8,142.5L263,143.2L268.3,143.8L273.5,144.4L278.7,145" stroke-width="2.4"/><path d="M225.5,137L215.8,138.9L217.7,131Z" stroke="none" fill="currentColor"/><path d="M278.7,145L273,144.6L267.3,144.2L261.6,143.8L255.9,143.4L250.2,142.9L244.5,142.4L238.8,141.9L233.1,141.4L227.4,140.8L221.7,140.2L216,139.5L210.3,138.8L204.6,138.1L198.9,137.3L193.1,136.4L187.4,135.4L181.7,134.4L176,133.3L170.3,132.1L164.6,130.8L158.9,129.3L153.2,127.7L147.5,126L141.8,124" stroke-width="2.4"/><path d="M200.1,137.5L209.6,134.6L208.5,142.7Z" stroke="none" fill="currentColor"/><path d="M141.8,124L139.6,122.6L137.4,121.1L135.3,119.6L133.1,117.9L130.9,116.1L128.7,114.2L126.5,112.2L124.4,110L122.2,107.7L120,105.2L117.8,102.4L115.6,99.5L113.4,96.3L111.3,92.8L109.1,89L106.9,84.8L104.7,80.3L102.5,75.3L100.4,69.7L98.2,63.6L96,56.8L93.8,49.1L91.6,40.5L89.5,30.8" stroke-width="2.4"/><path d="M110.9,92.6L119.3,97.7L112.6,102.3Z" stroke="none" fill="currentColor"/></g>
</svg>
step: Two reservoirs, hot at T₁ and cold at T₂. The gas starts at 1.
step: **1 → 2** isothermal expansion at T₁. The gas takes in Q₁.
step: **2 → 3** adiabatic expansion. No heat; it cools to T₂.
step: **3 → 4** isothermal compression at T₂. The gas gives out Q₂.
step: **4 → 1** adiabatic compression. No heat; it warms up to T₁.
step: The area inside is the work of the round, $W=Q_1-Q_2$.
```

The engine that wastes least has no irreversible step. Heat may pass only at equal temperatures: two **isotherms**. Between them T must change without heat: two **adiabats**. That is the **[[Carnot engine|carnot-engine]]**.

<aside class="side-note"><b>Side note:</b> The Carnot engine is printed in the book, but the 2026–27 syllabus does not name it. Ask your teacher whether your school examines it.</aside>

```ng-explain
id: carnot-check
prompt: Why may the gas not be cooled from T₁ to T₂ at constant volume, by simply touching the cold body?
lines: 2
answer: Then heat would flow across a finite difference of temperature. That cannot be undone, so the engine would no longer be reversible.
```

**In one breath:** Two isotherms, two adiabats, nothing wasted.

## Only two temperatures count

On the isotherms the heats are μRT₁ ln (V₂/V₁) and μRT₂ ln (V₃/V₄). The adiabats make the two ratios equal, the logarithms cancel, and what is left is short:

:::formula Carnot efficiency
$$\frac{Q_2}{Q_1}=\frac{T_2}{T_1}$$

$$\eta=1-\frac{T_2}{T_1}$$

T in kelvin
:::

No engine between the same two temperatures does better, whatever it is filled with. Steam at 800 K and a river at 300 K allow at most 62 %.

```ng-graph
id: eta-graph
title: The highest possible efficiency
x: hot side (K) | 300 | 1500
y: efficiency (%) | 0 | 100
curve: best possible | max(0, 100*(1-c/x))
slider: c | cold side (K) | 250 | 350 | 10 | 300
note: Read off: how hot must the hot side be for 50 %? Then for 75 %? Even at 1500 K a fifth of the heat is lost.
```

```ng-numerical
id: carnot-num
title: Steam and river
question: Steam at {{h}} °C drives an engine that gives its waste heat to a river at 27 °C. What efficiency can it reach at most?
var: h | 227 | 527 | 50
answer: 100*(1-300/(h+273))
unit: %
dp: 0
tol: 3
step: In kelvin: $T_1={{h+273}}$, $T_2=300$
step: $\eta=1-\dfrac{300}{ {{h+273}} }=$ **{{100*(1-300/(h+273)):0}} %**
```

**In one breath:** Best efficiency = 1 − cold/hot, in kelvin.

## The account of a body

<figure class="fig" id="body">
<svg viewBox="0 0 340 134" role="img" aria-label="Energy of a cyclist: 400 watt from food become 100 watt at the pedals and 300 watt of heat" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,58h86v60h-86Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="14" y="58" width="86" height="60" stroke-width="1.3"/><text x="57" y="46" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">food</text><text x="57" y="92" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">400 W</text><path d="M100,58H170Q200,58 214,38L232,38V53H222Q206,73 180,73H100Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><path d="M100,58H170Q200,58 214,38H232M100,73H180Q206,73 222,53H232" stroke-width="1"/><path d="M100,73H232V118H100Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><path d="M100,73H180M100,118H232M232,73V118" stroke-width="1"/><text x="240" y="50" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">100 W pedals</text><text x="240" y="92" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">300 W heat</text><text x="240" y="107" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">(sweat, warm air)</text>
</svg>
<figcaption>To scale. The body is an engine too, but not a heat engine.</figcaption>
</figure>

A living body obeys the first law too. A cyclist turns 400 W from food into 100 W at the pedals. The other 300 W must leave as heat, or the body would warm up by 1 °C in about a quarter of an hour. That is why you sweat.

It is no heat engine, though. Between 37 °C inside and 27 °C outside, a heat engine could reach only 3 %. Muscles reach about 25 %, because they use chemical energy **directly**, without turning it into heat first.

<aside class="side-note"><b>Side note:</b> At rest you still give out about 80 W, much like an old light bulb. If you eat more than you spend, ΔU is positive, and the body stores it, mostly as fat.</aside>

```ng-numerical
id: body-num
title: The diet’s first law
question: Someone eats {{f}} kJ a day and spends {{s}} kJ as heat and work. How much fat could the body store in 30 days? (39 kJ in each gram)
var: f | 9000 | 12000 | 500
var: s | 8000 | 8800 | 200
answer: (f-s)*30/39/1000
unit: kg
dp: 2
tol: 4
step: Each day $\Delta U={{f}}-{{s}}={{f-s}}$ kJ
step: In 30 days {{(f-s)*30}} kJ, so **{{(f-s)*30/39/1000:2}} kg**
```

**In one breath:** Food in = heat + work + what is stored.

## Which line, when?

```ng-fill
id: which-fill
title: Read the word, write the line
cols: The question says … | You write
row: rigid vessel | [[$W=0$, $Q=\mu C_V\Delta T$]]
row: free piston, open to the air | [[$W=P\Delta V$, $Q=\mu C_P\Delta T$]]
row: slowly, in a large bath | [[ΔU = 0, Q = W = μRT ln (V₂/V₁)]]
row: insulated, or very quickly | [[$Q=0$, $PV^\gamma$ constant]]
row: into a vacuum, insulated | [[Q = W = ΔU = 0]]
row: returns to the start | [[ΔU = 0, W = area]]
row: same start and end, other road | [[same ΔU]]
```

**In one breath:** The word names the road, the road names the zero.

## The six puzzles, answered

1. **The pump.** You do **work** on the air, too fast for heat to leave: Q = 0, so ΔU = work done on it.
2. **The mountain.** Rising air **swells, works and cools**, about 10 °C for each kilometre.
3. **The 8 J.** They **lift the piston**: C<sub>P</sub> − C<sub>V</sub> = R = 8.3 J mol⁻¹ K⁻¹.
4. **The empty bulb.** No. **Nobody is pushed**, W = 0, and T stays (ideal gas).
5. **The refrigerator.** The room gets **warmer**, by the electric energy it uses.
6. **The ship.** It has no **colder body** to give Q₂ to. The first law would let it sail, the second does not.

```ng-explain
id: six-again
prompt: Take your page of guesses. Under each one write the answer with the one term or word that decides it.
lines: 6
answer: 1 Q = 0, W negative · 2 adiabatic · 3 PΔV = R · 4 W = 0 · 5 Q₁ = Q₂ + W · 6 Kelvin–Planck.
```

**In one breath:** Account first, direction second.
