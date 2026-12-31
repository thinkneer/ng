# Ch 9 · Mechanical Properties of Fluids

What lifts a car with one hand, bends a cricket ball in the air and pulls water up a thread? One question answers all of it: **what is the pressure here, and why is it different there?**

:::tip You need from earlier
- **Stress, shear and bulk modulus** (Chapter 8).
- **Work done, kinetic and potential energy** (Chapter 5).
- **Resultant force and equilibrium** (Chapter 4).
- **Upthrust and floating** (Class 9 Science).
:::

*Read alongside [NCERT Physics Part II, Chapter 9](https://ncert.nic.in/textbook/pdf/keph202.pdf). Gold is always the difference in pressure: the height that shows it, or the push it gives.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: two dams of the same depth, a very long straw, air blown between two sheets of paper, a narrowed artery, a small and a large drop falling, two soap bubbles joined by a tube" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><text x="58" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which dam?</text><rect x="118" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><text x="170" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">how long a straw?</text><rect x="230" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><text x="282" y="106" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">blow between</text><rect x="6" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><text x="58" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">narrow artery</text><rect x="118" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><text x="170" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which falls faster?</text><rect x="230" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><text x="282" y="218" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which one grows?</text><path d="M14,40H44V78H14Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="44" y="34" width="8" height="44" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.5"/><path d="M70,40H104V78H70Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="62" y="34" width="8" height="44" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.5"/><text x="29" y="64" font-size="9" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100 m</text><text x="88" y="64" font-size="9" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100 km</text><path d="M12,78L106,78" stroke-width="1.8"/><rect x="146" y="72" width="34" height="18" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.05"/><rect x="147" y="76" width="32" height="13" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M163,86V22Q163,16 170,16H186" stroke-width="2.4"/><path d="M196,84L196,30" stroke-width="1.4" stroke="currentColor"/><path d="M196,22L199.6,30L192.4,30Z" stroke="none" fill="currentColor"/><path d="M196,22L196,78" stroke-width="1.4" stroke="currentColor"/><path d="M196,86L192.4,78L199.6,78Z" stroke="none" fill="currentColor"/><text x="204" y="58" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">?</text><path d="M268,30Q262,56 268,86" stroke-width="2"/><path d="M296,30Q302,56 296,86" stroke-width="2"/><path d="M282,18L282,48" stroke-width="2.2" stroke="currentColor"/><path d="M282,56L278.4,48L285.6,48Z" stroke="none" fill="currentColor"/><path d="M276,18L276,40" stroke-width="1" stroke-dasharray="2 3"/><path d="M288,18L288,40" stroke-width="1" stroke-dasharray="2 3"/><path d="M12,152C34,152 40,160 58,160S82,152 104,152V188C82,188 76,180 58,180S34,188 12,188Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M12,152C34,152 40,160 58,160S82,152 104,152" stroke-width="1.4"/><path d="M12,188C34,188 40,180 58,180S82,188 104,188" stroke-width="1.4"/><path d="M18,170L32,170" stroke-width="1.8" stroke="currentColor"/><path d="M40,170L32,173.6L32,166.4Z" stroke="none" fill="currentColor"/><text x="58" y="174" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P ?</text><circle cx="148" cy="152" r="7" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><circle cx="186" cy="154" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><text x="148" y="186" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">r</text><text x="186" y="188" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2r</text><path d="M148,162L148,168" stroke-width="1.6" stroke="currentColor"/><path d="M148,176L144.4,168L151.6,168Z" stroke="none" fill="currentColor"/><path d="M186,170L186,172" stroke-width="1.6" stroke="currentColor"/><path d="M186,178L183.3,172L188.7,172Z" stroke="none" fill="currentColor"/><circle cx="252" cy="164" r="11" stroke-width="1.6"/><circle cx="304" cy="164" r="24" stroke-width="1.6"/><path d="M263,162L280,162" stroke-width="1.4"/><path d="M263,166L280,166" stroke-width="1.4"/><rect x="268" y="158" width="6" height="12" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.6"/>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. Two lakes are equally deep at the dam. One is 100 m long, the other 100 km. Which dam must be stronger?
2. How long can a drinking straw be?
3. Blow between two hanging sheets of paper. Do they fly apart?
4. In a narrowed piece of an artery, is the blood pressure higher or lower than before it?
5. One mist droplet has twice the radius of another. How much faster does it fall?
6. A small and a large soap bubble are joined by a tube. Which one grows?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** What is the pressure here, and why is it different there?

## What makes a fluid a fluid?

<figure class="fig" id="shear">
<svg viewBox="0 0 340 150" role="img" aria-label="A sideways push: a solid block leans and holds, the layers of a fluid keep sliding" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="86" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">solid</text><text x="254" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fluid</text><path d="M20,120L152,120" stroke-width="1.8"/><path d="M26,120L21,126" stroke-width="1"/><path d="M36,120L31,126" stroke-width="1"/><path d="M46,120L41,126" stroke-width="1"/><path d="M56,120L51,126" stroke-width="1"/><path d="M66,120L61,126" stroke-width="1"/><path d="M76,120L71,126" stroke-width="1"/><path d="M86,120L81,126" stroke-width="1"/><path d="M96,120L91,126" stroke-width="1"/><path d="M106,120L101,126" stroke-width="1"/><path d="M116,120L111,126" stroke-width="1"/><path d="M126,120L121,126" stroke-width="1"/><path d="M136,120L131,126" stroke-width="1"/><path d="M146,120L141,126" stroke-width="1"/><path d="M44,120L60,46H126L110,120Z" stroke-width="1.4"/><path d="M44,120L60,46H126L110,120Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M44,120L44,46" stroke-width="1" stroke-dasharray="2 3"/><path d="M66,36L104,36" stroke-width="2.4" stroke="currentColor"/><path d="M112,36L104,39.6L104,32.4Z" stroke="none" fill="currentColor"/><text x="86" y="140" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">leans, then holds</text><path d="M188,120L320,120" stroke-width="1.8"/><path d="M194,120L189,126" stroke-width="1"/><path d="M204,120L199,126" stroke-width="1"/><path d="M214,120L209,126" stroke-width="1"/><path d="M224,120L219,126" stroke-width="1"/><path d="M234,120L229,126" stroke-width="1"/><path d="M244,120L239,126" stroke-width="1"/><path d="M254,120L249,126" stroke-width="1"/><path d="M264,120L259,126" stroke-width="1"/><path d="M274,120L269,126" stroke-width="1"/><path d="M284,120L279,126" stroke-width="1"/><path d="M294,120L289,126" stroke-width="1"/><path d="M304,120L299,126" stroke-width="1"/><path d="M314,120L309,126" stroke-width="1"/><rect x="248" y="46" width="66" height="14" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M248,60.5L314,60.5" stroke-width="0.8"/><rect x="236" y="61" width="66" height="14" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M236,75.5L302,75.5" stroke-width="0.8"/><rect x="224" y="76" width="66" height="14" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M224,90.5L290,90.5" stroke-width="0.8"/><rect x="212" y="91" width="66" height="14" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M212,105.5L278,105.5" stroke-width="0.8"/><rect x="200" y="106" width="66" height="14" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M200,120.5L266,120.5" stroke-width="0.8"/><path d="M256,36L296,36" stroke-width="2.4" stroke="currentColor"/><path d="M304,36L296,39.6L296,32.4Z" stroke="none" fill="currentColor"/><text x="254" y="140" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slides on and on</text>
</svg>
<figcaption>The same sideways push.</figcaption>
</figure>

Pushed sideways, a solid leans and holds. A liquid or a gas keeps giving way: it is a **[[fluid]]**. At rest it cannot hold any [[shearing stress|shearing-stress]], so it takes the shape of its vessel.

A liquid keeps its volume; it is nearly incompressible. A gas fills all the space and is easily squeezed.

```ng-fill
id: fluid-fill
title: Solid, liquid or gas?
cols: It … | Which?
row: keeps its shape | [[solid]]
row: keeps its volume, not its shape | [[liquid]]
row: keeps neither | [[gas]]
row: gives way to the smallest sideways push | [[liquid and gas]]
```

**In one breath:** A fluid at rest cannot resist a sideways push.

## Pressure: how hard on each square metre?

<figure class="fig" id="needle">
<svg viewBox="0 0 340 150" role="img" aria-label="The same force of 10 newton on a thumb and on the tip of a needle: 0.1 megapascal against 1000 megapascal" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="86" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 N on a thumb</text><text x="254" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 N on a needle tip</text><path d="M58,30V74Q58,96 86,96Q114,96 114,74V30" stroke-width="1.6"/><path d="M58,30V74Q58,96 86,96Q114,96 114,74V30Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M26,98L146,98" stroke-width="2.2"/><path d="M86,34L86,64" stroke-width="2.6" stroke="currentColor"/><path d="M86,72L82.4,64L89.6,64Z" stroke="none" fill="currentColor"/><path d="M68,100L68,109" stroke-width="1.4" stroke="#E0B400"/><path d="M68,114L65.8,109L70.2,109Z" stroke="none" fill="#E0B400"/><path d="M77,100L77,109" stroke-width="1.4" stroke="#E0B400"/><path d="M77,114L74.8,109L79.2,109Z" stroke="none" fill="#E0B400"/><path d="M86,100L86,109" stroke-width="1.4" stroke="#E0B400"/><path d="M86,114L83.8,109L88.2,109Z" stroke="none" fill="#E0B400"/><path d="M95,100L95,109" stroke-width="1.4" stroke="#E0B400"/><path d="M95,114L92.8,109L97.2,109Z" stroke="none" fill="#E0B400"/><path d="M104,100L104,109" stroke-width="1.4" stroke="#E0B400"/><path d="M104,114L101.8,109L106.2,109Z" stroke="none" fill="#E0B400"/><text x="86" y="134" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 cm²: 0.1 MPa</text><path d="M250,30V74L254,97L258,74V30Z" stroke-width="1.4"/><path d="M250,30V74L254,97L258,74V30Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M194,98L314,98" stroke-width="2.2"/><path d="M276,34L276,64" stroke-width="2.6" stroke="currentColor"/><path d="M276,72L272.4,64L279.6,64Z" stroke="none" fill="currentColor"/><path d="M254,100L254,110" stroke-width="5" stroke="#E0B400"/><path d="M254,122L248.6,110L259.4,110Z" stroke="none" fill="#E0B400"/><text x="254" y="142" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0.01 mm²: 1000 MPa</text>
</svg>
<figcaption>The same push, a very different pressure.</figcaption>
</figure>

The same 10 N hardly dents the skin under a thumb, but drives a needle through it.

:::formula Pressure
$$P=\frac FA$$

F is the push at right angles to the area. Unit: pascal, 1 Pa = 1 N m⁻².
:::

**[[Pressure|pressure]]** is a [[scalar]]. The force has a direction: at right angles to whatever surface you hold into the fluid.

```ng-numerical
id: heel-num
title: Two feet or one heel
question: A girl of mass {{m}} kg balances on one heel, a circle {{d}} cm across. What pressure does it put on the floor? (g = 9.8 m s⁻²)
var: m | 40 | 60 | 5
var: d | 1 | 3 | 0.5
let: A = pi*(d/200)^2
answer: m*9.8/A/10^6
unit: MPa
dp: 2
tol: 3
step: $A=\pi r^2$ with r = {{d/2}} cm = {{d/200}} m
step: $P=\dfrac{mg}{A}=$ **{{m*9.8/A/10^6:2}} MPa**
```

**In one breath:** Same force, smaller area, higher pressure.

## Why the push is always at right angles

<figure class="fig" id="normal">
<svg viewBox="0 0 340 164" role="img" aria-label="A block in a beaker: the liquid pushes at right angles on every face and on the walls. A slanting push would make the liquid flow" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,20V150H190V20" stroke-width="2"/><rect x="31" y="40" width="158" height="109" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M30,40L190,40" stroke-width="1"/><rect x="86" y="72" width="48" height="34" rx="2" transform="rotate(24 110 89)" stroke-width="1.6" fill="var(--surface, #fff)"/><path d="M114.9,48.5L109.6,60.4" stroke-width="1.8" stroke="currentColor"/><path d="M106.8,66.8L106.7,59.1L112.5,61.6Z" stroke="none" fill="currentColor"/><path d="M136.8,58.3L131.5,70.1" stroke-width="1.8" stroke="currentColor"/><path d="M128.7,76.5L128.7,68.8L134.4,71.4Z" stroke="none" fill="currentColor"/><path d="M83.2,119.7L88.5,107.9" stroke-width="1.8" stroke="currentColor"/><path d="M91.3,101.5L91.3,109.2L85.6,106.6Z" stroke="none" fill="currentColor"/><path d="M105.1,129.5L110.4,117.6" stroke-width="1.8" stroke="currentColor"/><path d="M113.2,111.2L113.3,118.9L107.5,116.4Z" stroke="none" fill="currentColor"/><path d="M68,70.3L79.9,75.6" stroke-width="1.8" stroke="currentColor"/><path d="M86.2,78.4L78.6,78.5L81.1,72.7Z" stroke="none" fill="currentColor"/><path d="M152,107.7L140.1,102.4" stroke-width="1.8" stroke="currentColor"/><path d="M133.8,99.6L141.4,99.5L138.9,105.3Z" stroke="none" fill="currentColor"/><path d="M48,134L38,134" stroke-width="1.8" stroke="currentColor"/><path d="M31,134L38,130.8L38,137.2Z" stroke="none" fill="currentColor"/><path d="M48,70L38,70" stroke-width="1.8" stroke="currentColor"/><path d="M31,70L38,66.8L38,73.2Z" stroke="none" fill="currentColor"/><path d="M172,134L182,134" stroke-width="1.8" stroke="currentColor"/><path d="M189,134L182,137.2L182,130.8Z" stroke="none" fill="currentColor"/><text x="268" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">sideways part?</text><text x="268" y="46" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">the fluid would flow</text><path d="M222,130L314,130" stroke-width="1.8"/><path d="M228,130L223,136" stroke-width="1"/><path d="M238,130L233,136" stroke-width="1"/><path d="M248,130L243,136" stroke-width="1"/><path d="M258,130L253,136" stroke-width="1"/><path d="M268,130L263,136" stroke-width="1"/><path d="M278,130L273,136" stroke-width="1"/><path d="M288,130L283,136" stroke-width="1"/><path d="M298,130L293,136" stroke-width="1"/><path d="M308,130L303,136" stroke-width="1"/><path d="M238,82L263.6,121.3" stroke-width="2" stroke="currentColor"/><path d="M268,128L260.6,123.3L266.6,119.3Z" stroke="none" fill="currentColor"/><path d="M268,84L268,128" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M238,82L268,82" stroke-width="2" stroke="currentColor"/><text x="268" y="152" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">not at rest: ruled out</text><path d="M226,70L312,140" stroke-width="2.2"/>
</svg>
<figcaption>At right angles, everywhere.</figcaption>
</figure>

Suppose a fluid at rest pushed slantwise on a wall. By the third law the wall would push it sideways, and it would flow. But it is at rest, so the sideways part must be zero.

```ng-explain
id: normal-check
prompt: A bottle full of water has a small hole in its side. In which direction does the water first leave?
lines: 2
answer: At right angles to the wall at that point, because the pressure pushes at right angles. Only afterwards does gravity bend the jet.
```

**In one breath:** Fluid at rest, push at right angles.

## Density: how much in each cubic metre?

:::formula Density
$$\rho=\frac mV$$

Water at 4 °C: 1000 kg m⁻³.
:::

**[[Relative density|relative-density]]** compares a substance with water at 4 °C. It is a pure number: mercury 13.6, whole blood 1.06, ethanol 0.79, ice 0.92.

A liquid has nearly the same [[density]] at every pressure, a gas does not. Air at sea level has about 1.2 kg m⁻³: a room of 50 m³ holds 60 kg of it, as much as a person.

```ng-numerical
id: density-num
title: Weighing with a bottle
question: A bottle holds {{w}} g of water or {{x}} g of a sample of urine. What is the relative density of the sample?
var: w | 40 | 60 | 10
var: r | 1.005 | 1.03 | 0.005
let: x = w*r
answer: x/w
dp: 3
tol: 0.2
step: Equal volumes, so the ratio of the masses is the ratio of the densities
step: {{x}} ÷ {{w}} = **{{x/w:3}}**
```

**In one breath:** Mass in each cubic metre; relative to water, a pure number.

## The same in every direction

<figure class="fig" id="wedge">
<svg viewBox="0 0 340 172" role="img" aria-label="A tiny wedge of fluid at rest pressed on three faces; the three pressures are equal whatever the slope" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,130H150L150,50Z" stroke-width="1.8"/><path d="M40,130H150V50Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M95,162L95,140" stroke-width="2.2" stroke="currentColor"/><path d="M95,132L98.6,140L91.4,140Z" stroke="none" fill="currentColor"/><text x="108" y="160" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">b</tspan></text><path d="M182,92L160,92" stroke-width="2.2" stroke="currentColor"/><path d="M152,92L160,88.4L160,95.6Z" stroke="none" fill="currentColor"/><text x="186" y="96" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">a</tspan></text><path d="M75,62.5L89.1,81.9" stroke-width="2.2" stroke="currentColor"/><path d="M93.8,88.4L86.2,84L92,79.8Z" stroke="none" fill="currentColor"/><text x="67" y="60.5" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">c</tspan></text><path d="M62,130A22,22 0 0 0 57,117" stroke-width="1.2"/><text x="74" y="126" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="224" y="56" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">any slope θ:</text><text x="224" y="80" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">a</tspan><tspan dy="-3"> = </tspan>P<tspan dy="3" font-size="9">b</tspan><tspan dy="-3"> = </tspan>P<tspan dy="3" font-size="9">c</tspan></text>
</svg>
<figcaption>A tiny wedge of fluid, much enlarged.</figcaption>
</figure>

The fluid around presses on the three faces of a tiny wedge at rest. Balance the forces:

$$P_cA_c\sin\theta=P_aA_a$$

$$P_cA_c\cos\theta=P_bA_b$$

By geometry $A_c\sin\theta=A_a$ and $A_c\cos\theta=A_b$, so the areas cancel:

$$P_a=P_b=P_c$$

At one point the pressure is the same in all directions, and also **at all points of one level**: a difference would make the fluid flow. This is **[[Pascal’s law|pascals-law]]**.

```ng-explain
id: pascal-check
prompt: Turn your head sideways under water. Does the pressure on your eardrum change? What does change it?
lines: 2
answer: Turning changes nothing, because the pressure at a point is the same in all directions. Only going deeper or higher changes it.
```

**In one breath:** One level, one pressure, whatever the direction.

## Deeper means harder

<figure class="fig" id="depth">
<svg viewBox="0 0 340 186" role="img" aria-label="A column of liquid at rest: the push from below equals the push from above plus the weight of the column" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,16V176H200V16" stroke-width="2"/><rect x="31" y="34" width="168" height="141" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M30,34L200,34" stroke-width="1.2"/><rect x="92" y="60" width="44" height="80" rx="0" stroke-width="1.4" fill="currentColor" fill-opacity="0.18"/><text x="114" y="104" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M114,108L114,122" stroke-width="1.8" stroke="currentColor"/><path d="M114,130L110.4,122L117.6,122Z" stroke="none" fill="currentColor"/><path d="M114,40L114,51" stroke-width="2.2" stroke="currentColor"/><path d="M114,59L110.4,51L117.6,51Z" stroke="none" fill="currentColor"/><text x="126" y="52" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">1</tspan>A</text><path d="M114,168L114,150" stroke-width="2.8" stroke="currentColor"/><path d="M114,142L117.6,150L110.4,150Z" stroke="none" fill="currentColor"/><text x="126" y="166" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan>A</text><path d="M160,60L160,140" stroke-width="3" stroke="#E0B400"/><path d="M155,60L165,60" stroke-width="1.2"/><path d="M155,140L165,140" stroke-width="1.2"/><text x="169" y="104" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h</text><text x="222" y="60" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan><tspan dy="-3"> − </tspan>P<tspan dy="3" font-size="9">1</tspan><tspan dy="-3"> = hρg</tspan></text><text x="222" y="92" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">10 m of water:</text><text x="222" y="108" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1 more atmosphere</text>
</svg>
<figcaption>The lower end must carry the column.</figcaption>
</figure>

The lower face of a column at rest must hold up the push from above and the weight of the column:

$$P_2A=P_1A+mg$$

With $m=\rho Ah$ the area cancels:

:::formula Pressure at a depth
$$P_2-P_1=h\rho g$$

Below an open surface: $P=P_a+h\rho g$
:::

Every 10 m of water add about 10⁵ Pa, one more atmosphere. Your ears feel it at two metres.

```ng-graph
id: depth-graph
title: Going down
x: depth (m) | 0 | 50
y: pressure (atm) | 0 | 10
curve: pressure | P0+d*9.8*x/101300
slider: d | density (kg m⁻³) | 800 | 1200 | 10 | 1000
slider: P0 | on the surface (atm) | 0 | 2 | 0.1 | 1
preset: lake | d=1000, P0=1
preset: sea | d=1030, P0=1
note: The density sets the slope. The air above only lifts the whole line.
```

```ng-numerical
id: depth-num
title: At the bottom of the pool
question: What is the total pressure {{h}} m below the surface of a lake? (Pₐ = 1.01 × 10⁵ Pa, g = 9.8 m s⁻²)
var: h | 2 | 40 | 1
answer: (101000+h*9800)/10^5
unit: × 10⁵ Pa
dp: 2
tol: 2
step: $h\rho g={{h}}\times1000\times9.8={{h*9800}}$ Pa
step: Add the air: **{{(101000+h*9800)/10^5:2}} × 10⁵ Pa**
```

**In one breath:** The lower point also carries the column.

## The shape does not matter

<figure class="fig" id="paradox">
<svg viewBox="0 0 340 184" role="img" aria-label="Three vessels of different shape joined at the bottom, filled to the same level; the pressure at the bottom is the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,40L48,130H76L100,40Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M22,30L48,130V146M76,146V130L102,30" stroke-width="1.4"/><rect x="150" y="40" width="14" height="90" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M150,30V146M164,146V130V30" stroke-width="1.4"/><path d="M232,40H262C262,70 312,90 312,130H222C222,100 232,70 232,40Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M232,30V40C232,70 222,100 222,130V146M262,30V40C262,70 312,90 312,130V146" stroke-width="1.4"/><rect x="48" y="130" width="28" height="16" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="150" y="130" width="14" height="16" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="222" y="130" width="90" height="16" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><rect x="48" y="146" width="264" height="12" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M48,146L48,158" stroke-width="1.4"/><path d="M312,146L312,158" stroke-width="1.4"/><path d="M48,158L312,158" stroke-width="1.4"/><path d="M76,146L150,146" stroke-width="1.4"/><path d="M164,146L222,146" stroke-width="1.4"/><path d="M14,40L326,40" stroke-width="1.2" stroke-dasharray="4 4"/><circle cx="62" cy="134" r="4" fill="#E0B400" stroke="none"/><circle cx="157" cy="134" r="4" fill="#E0B400" stroke="none"/><circle cx="267" cy="134" r="4" fill="#E0B400" stroke="none"/><text x="62" y="20" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="157" y="20" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="247" y="20" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="170" y="176" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">equal depth, equal pressure</text>
</svg>
<figcaption>Three shapes, one level.</figcaption>
</figure>

In hρg there is no area and no volume. Three joined vessels fill to one level, though they hold very different amounts: the **hydrostatic paradox**. The rest of the water in the wide vessel is carried by its slanting walls.

So a dam feels only the **depth** in front of it, not the length of the lake.

```ng-explain
id: paradox-check
prompt: A drip bag is hung higher. The bag is the same, the tube is the same. Why does the liquid enter the vein more easily?
lines: 2
answer: The pressure at the needle is hρg above that of the air. Greater height h, greater pressure. The amount in the bag does not count.
```

**In one breath:** Depth counts, not the amount.

## The sea of air

<figure class="fig" id="air">
<svg viewBox="0 0 340 210" role="img" aria-label="The air is dense at the ground and thins out upwards: half the pressure at 5.5 kilometres, a third on Everest, a tenth at 16 kilometres" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,196L160,196" stroke-width="1.8"/><path d="M26,196L21,202" stroke-width="1"/><path d="M36,196L31,202" stroke-width="1"/><path d="M46,196L41,202" stroke-width="1"/><path d="M56,196L51,202" stroke-width="1"/><path d="M66,196L61,202" stroke-width="1"/><path d="M76,196L71,202" stroke-width="1"/><path d="M86,196L81,202" stroke-width="1"/><path d="M96,196L91,202" stroke-width="1"/><path d="M106,196L101,202" stroke-width="1"/><path d="M116,196L111,202" stroke-width="1"/><path d="M126,196L121,202" stroke-width="1"/><path d="M136,196L131,202" stroke-width="1"/><path d="M146,196L141,202" stroke-width="1"/><path d="M156,196L151,202" stroke-width="1"/><circle cx="121.9" cy="138.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="148.4" cy="104.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="145.7" cy="117.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="85.5" cy="190.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="109.7" cy="34.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="38.9" cy="64.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="56.5" cy="157.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="99.8" cy="148.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="52.6" cy="191.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="145" cy="174" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="45.1" cy="112.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="42.3" cy="104.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="40.7" cy="139.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="139" cy="191.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="52.4" cy="179.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="62.2" cy="78.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="113.5" cy="149.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="148.2" cy="179.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="151.6" cy="127.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="63.4" cy="68.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="45.9" cy="167.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="32.6" cy="183.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="103.6" cy="172.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="113.5" cy="191.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="64.9" cy="169.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.5" cy="98.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.5" cy="171.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="31.5" cy="124.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="123" cy="190.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="26.4" cy="89.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="72.3" cy="106.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="25.2" cy="144.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="47.9" cy="189.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="49.9" cy="21.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="146.7" cy="114.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="69.5" cy="35.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="93.3" cy="167.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="38.3" cy="109.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="129.2" cy="116.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="28.8" cy="84" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="36" cy="31.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="104.6" cy="169.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="68.9" cy="54.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="96" cy="50.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="65.8" cy="171.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="34.3" cy="181.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="115" cy="183.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="30.4" cy="182.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="77.6" cy="150.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="102.4" cy="177.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="84.1" cy="95.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="31.4" cy="161.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="28.3" cy="55.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="134.7" cy="154.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="120.6" cy="184.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="107.2" cy="27.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="38.1" cy="106.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="43.7" cy="160.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="62.9" cy="89.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="155.9" cy="158.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="152.8" cy="86.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="88.4" cy="158.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.2" cy="120.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="77.3" cy="173.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="73.8" cy="183.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="89.9" cy="137.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="35.8" cy="169.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="127.2" cy="174.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="71.7" cy="80.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="126.3" cy="107.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="111.7" cy="126.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="72" cy="113.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="61.1" cy="125" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="125.6" cy="155.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="62.8" cy="127.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="109.8" cy="31.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="25.5" cy="144.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="57.1" cy="148.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="85.1" cy="130.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="109.5" cy="98.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="69.9" cy="104.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="121.4" cy="135.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="70.2" cy="95.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="138.8" cy="90.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="152.8" cy="127.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="93.9" cy="151.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="134.4" cy="182" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87" cy="39.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="119" cy="127.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="46.7" cy="119.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="100.7" cy="108.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="79.5" cy="131.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="126.3" cy="138.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="119.1" cy="136.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="45.1" cy="190.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="109.8" cy="160" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="114.5" cy="178.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="29.5" cy="137.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="53.9" cy="156.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="41.6" cy="188.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="48" cy="171" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="28.7" cy="180.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="74.2" cy="157.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="101.9" cy="140" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="143.2" cy="177.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="77.5" cy="192" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="78.1" cy="174" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="133.7" cy="185.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="28.8" cy="166.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="36.5" cy="139.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="68.8" cy="148.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="150.5" cy="144.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="79.3" cy="98.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="108.8" cy="99.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="42.8" cy="166.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="98.4" cy="142.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="70.3" cy="140.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="24.1" cy="68.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="98.7" cy="185.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="42.6" cy="139.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="141.6" cy="137.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="81" cy="166.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="62.5" cy="177.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="150.9" cy="165.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="102.6" cy="57.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="153.5" cy="175.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="78.8" cy="154.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="153.9" cy="170.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="61.8" cy="154.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="40.1" cy="156.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="82.5" cy="138.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="127.2" cy="172.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="25.7" cy="95.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="60.1" cy="150.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="127.2" cy="41.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="59.3" cy="176.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="154.5" cy="182.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="104.3" cy="172.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="109.1" cy="156.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="122.1" cy="141.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="124.4" cy="185.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="94.4" cy="172.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="63.2" cy="169.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="85.3" cy="150.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="122.3" cy="167.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="28.8" cy="142.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="84.1" cy="176" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="141.2" cy="55.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="25.9" cy="148.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="80.5" cy="109.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="117.5" cy="144.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.6" cy="137" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="74.9" cy="58.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="136.5" cy="164.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="63.1" cy="180" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="32.7" cy="94.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="115.7" cy="92.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="61.8" cy="160.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="144.2" cy="108.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.2" cy="183.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="89.7" cy="148.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="44.3" cy="169.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="131.2" cy="143.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="54.4" cy="188.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="128.5" cy="97.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="27.4" cy="132.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="153.2" cy="121.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="30.5" cy="125.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="52.9" cy="90.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="149.7" cy="134.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="41.8" cy="123.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="145.2" cy="173" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="104.6" cy="183.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="45.3" cy="162.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="29.8" cy="138.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="74.1" cy="185.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="31.6" cy="187.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="122" cy="144.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="41.7" cy="76.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="65.5" cy="160.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="88.6" cy="141.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="73.4" cy="38.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="116" cy="188.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="107.3" cy="183" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="144.2" cy="153.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="106" cy="147.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="96.8" cy="175.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="123.1" cy="175.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="41.7" cy="152" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="73" cy="177.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="47.7" cy="118.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="110.5" cy="123.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="112.2" cy="187.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="40.5" cy="186.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="55.5" cy="142.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="87.4" cy="76.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="129.1" cy="170.5" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="119.7" cy="190.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="43.9" cy="189" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="113.9" cy="24.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="39.3" cy="178.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="132.3" cy="131.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="106.5" cy="183.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="55" cy="167.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="105" cy="169.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="74.9" cy="168.4" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="133.7" cy="183.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="130.2" cy="134.6" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="136.4" cy="160.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="102.2" cy="151.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="121.7" cy="145.2" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="36.8" cy="164.3" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="50.7" cy="190.1" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="141.4" cy="189.8" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="124.4" cy="155.9" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="86.1" cy="192" r="1.3" class="uf" fill="currentColor" stroke="none"/><circle cx="105.8" cy="70.7" r="1.3" class="uf" fill="currentColor" stroke="none"/><path d="M176,196L176,12" stroke-width="1.4"/><path d="M176,20L176,18" stroke-width="1.4" stroke="currentColor"/><path d="M176,10L179.6,18L172.4,18Z" stroke="none" fill="currentColor"/><path d="M171,196L181,196" stroke-width="1.4"/><text x="188" y="196" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">sea level: 1 atm</text><path d="M171,137.7L181,137.7" stroke-width="1.4"/><text x="188" y="141.7" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">5.5 km: half</text><path d="M171,102.7L181,102.7" stroke-width="1.4"/><text x="188" y="106.7" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">8.8 km (Everest): a third</text><path d="M171,26.4L181,26.4" stroke-width="1.4"/><text x="188" y="30.4" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">16 km: a tenth</text>
</svg>
<figcaption>No surface, only thinner air.</figcaption>
</figure>

On every square metre at sea level the air presses with the weight of about ten tonnes: **[[atmospheric pressure|atmospheric-pressure]]**. We are not crushed, because the fluids inside us press outwards just as hard.

:::formula One atmosphere
$$1\ \text{atm}=1.013\times10^5\ \text{Pa}$$

1 bar = 10⁵ Pa · 1 torr = 1 mm Hg = 133 Pa
:::

If air were as dense everywhere as at the ground, it would end at 8 km. In fact it thins out and reaches beyond 100 km.

```ng-graph
id: air-graph
title: Two kinds of air
x: height (km) | 0 | 30
y: pressure (atm) | 0 | 1
curve: real air | exp(-x/H)
curve: even density | max(0,1-x/H)
slider: H | scale height (km) | 6 | 10 | 0.5 | 8
note: A simple model at one temperature. Read off the height where half of the pressure is left.
```

```ng-explain
id: air-check
prompt: Why does a mountaineer at 6 km breathe hard, though the air there also has 21 % oxygen?
lines: 2
answer: The total pressure is only about half, so the oxygen pressure is about half too, and each breath brings in about half as many oxygen molecules.
```

**In one breath:** The air’s weight presses; half of it is below 5.5 km.

## The barometer, and the longest straw

<figure class="fig" id="barometer">
<svg viewBox="0 0 340 194" role="img" aria-label="Left: mercury barometer, column of 76 centimetres. Right: the same air holds up 10.3 metres of water" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,130V170H120V130" stroke-width="2"/><rect x="31" y="144" width="88" height="25" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><path d="M66,160V34Q66,28 75,28Q84,28 84,34V160" stroke-width="1.6"/><rect x="67" y="56" width="16" height="104" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><path d="M104,56L104,144" stroke-width="3" stroke="#E0B400"/><path d="M99,56L109,56" stroke-width="1.2"/><path d="M99,144L109,144" stroke-width="1.2"/><text x="113" y="104" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">76 cm</text><text x="58" y="46" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">empty</text><path d="M42,118L42,134" stroke-width="2" stroke="currentColor"/><path d="M42,142L38.4,134L45.6,134Z" stroke="none" fill="currentColor"/><text x="44" y="112" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air</text><circle cx="75" cy="144" r="3" fill="currentColor" stroke="none"/><text x="75" y="186" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mercury</text><path d="M210,136V170H290V136" stroke-width="2"/><rect x="211" y="148" width="78" height="21" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M242,162V20M254,162V20" stroke-width="1.6"/><rect x="243" y="28" width="10" height="134" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M272,28L272,148" stroke-width="3" stroke="#E0B400"/><path d="M267,28L277,28" stroke-width="1.2"/><path d="M267,148L277,148" stroke-width="1.2"/><text x="281" y="92" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">10.3 m</text><path d="M222,122L222,138" stroke-width="2" stroke="currentColor"/><path d="M222,146L218.4,138L225.6,138Z" stroke="none" fill="currentColor"/><text x="222" y="116" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air</text><text x="250" y="186" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water</text>
</svg>
<figcaption>Not to the same scale.</figcaption>
</figure>

Fill a glass tube with mercury and turn it upside down in a dish: the mercury sinks to 76 cm and stays, with almost nothing above it. At the level of the open surface

$$P_a=h\rho g$$

In this **[[barometer]]** water would stand 13.6 times higher: 10.3 m.

A straw does not pull either. You lower the pressure in your mouth, and **the outside air pushes** the drink up, never higher than 10.3 m.

```ng-numerical
id: baro-num
title: Another liquid
question: How high would a barometer column stand if the liquid had a density of {{r}} kg m⁻³? (Pₐ = 1.013 × 10⁵ Pa, g = 9.8 m s⁻²)
var: r | 800 | 1300 | 20
answer: 101300/(r*9.8)
unit: m
dp: 1
tol: 2
step: $h=\dfrac{P_a}{\rho g}=\dfrac{1.013\times10^5}{ {{r}}\times9.8}$
step: **{{101300/(r*9.8):1}} m**
```

**In one breath:** Air holds up 76 cm of mercury or 10.3 m of water.

## Absolute and gauge

<figure class="fig" id="gauge">
<svg viewBox="0 0 340 180" role="img" aria-label="A car tyre: gauge pressure 2 atmospheres on top of 1 atmosphere of air, absolute 3; a flat tyre has gauge zero" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150L320,150" stroke-width="1.8"/><path d="M26,150L21,156" stroke-width="1"/><path d="M36,150L31,156" stroke-width="1"/><path d="M46,150L41,156" stroke-width="1"/><path d="M56,150L51,156" stroke-width="1"/><path d="M66,150L61,156" stroke-width="1"/><path d="M76,150L71,156" stroke-width="1"/><path d="M86,150L81,156" stroke-width="1"/><path d="M96,150L91,156" stroke-width="1"/><path d="M106,150L101,156" stroke-width="1"/><path d="M116,150L111,156" stroke-width="1"/><path d="M126,150L121,156" stroke-width="1"/><path d="M136,150L131,156" stroke-width="1"/><path d="M146,150L141,156" stroke-width="1"/><path d="M156,150L151,156" stroke-width="1"/><path d="M166,150L161,156" stroke-width="1"/><path d="M176,150L171,156" stroke-width="1"/><path d="M186,150L181,156" stroke-width="1"/><path d="M196,150L191,156" stroke-width="1"/><path d="M206,150L201,156" stroke-width="1"/><path d="M216,150L211,156" stroke-width="1"/><path d="M226,150L221,156" stroke-width="1"/><path d="M236,150L231,156" stroke-width="1"/><path d="M246,150L241,156" stroke-width="1"/><path d="M256,150L251,156" stroke-width="1"/><path d="M266,150L261,156" stroke-width="1"/><path d="M276,150L271,156" stroke-width="1"/><path d="M286,150L281,156" stroke-width="1"/><path d="M296,150L291,156" stroke-width="1"/><path d="M306,150L301,156" stroke-width="1"/><path d="M316,150L311,156" stroke-width="1"/><rect x="60" y="90" width="44" height="60" rx="0" stroke-width="1.2" fill="currentColor" fill-opacity="0.18"/><rect x="60" y="40" width="44" height="50" fill="#E0B400" stroke="none"/><rect x="60" y="40" width="44" height="50" stroke-width="1.2"/><rect x="200" y="90" width="44" height="60" rx="0" stroke-width="1.2" fill="currentColor" fill-opacity="0.18"/><path d="M40,90L300,90" stroke-width="1.2" stroke-dasharray="4 4"/><text x="82" y="124" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 atm</text><text x="222" y="124" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 atm</text><text x="82" y="69" font-size="12" text-anchor="middle" font-weight="bold" fill="#1b1b1b" stroke="none">2 atm</text><text x="112" y="69" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">gauge</text><path d="M22,40L22,150" stroke-width="1.4"/><path d="M17,40L27,40" stroke-width="1.4"/><text x="30" y="30" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">absolute: 3 atm</text><text x="254" y="84" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">gauge: 0</text><text x="82" y="172" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">car tyre</text><text x="222" y="172" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">flat tyre</text>
</svg>
<figcaption>A tyre gauge shows only the gold part.</figcaption>
</figure>

The air in a flat tyre has 1 atm, but the gauge shows zero. It measures only **what is above the atmosphere**:

:::formula Gauge pressure
$$P_g=P-P_a$$

Below an open surface: $P_g=h\rho g$
:::

Tyre and blood pressures are **[[gauge pressures|gauge-pressure]]**. For the force on a window with ordinary air behind it the gauge pressure is enough.

```ng-numerical
id: window-num
title: The window of a submarine
question: A submarine lies {{h}} m deep in sea water (1030 kg m⁻³). Inside is air at 1 atm. What force acts on a window of 0.04 m²? (g = 9.8 m s⁻²)
var: h | 100 | 1000 | 50
answer: h*1030*9.8*0.04/1000
unit: kN
dp: 0
tol: 2
step: The air inside cancels $P_a$: use $P_g=h\rho g$
step: $F=P_gA=$ **{{h*1030*9.8*0.04/1000:0}} kN**
```

**In one breath:** Gauge = absolute minus the air.

## Reading a U-tube

<figure class="fig" id="mano">
<svg viewBox="0 0 340 188" role="img" aria-label="A U-tube with liquid joined to a gas bulb; the liquid stands higher in the open arm by h" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="46" cy="60" r="26" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.18"/><text x="46" y="56" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gas</text><text x="46" y="71" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><path d="M72,54H110V150Q110,166 126,166H154Q170,166 170,150V24" stroke-width="1.6"/><path d="M72,66H98V150Q98,178 126,178H154Q182,178 182,150V24" stroke-width="1.6"/><path d="M98,128H110V150Q110,166 126,166H154Q170,166 170,150V56H182V150Q182,178 154,178H126Q98,178 98,150Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><path d="M98,128L214,128" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M170,56L214,56" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M206,56L206,128" stroke-width="3" stroke="#E0B400"/><path d="M201,56L211,56" stroke-width="1.2"/><path d="M201,128L211,128" stroke-width="1.2"/><text x="215" y="96" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h</text><circle cx="104" cy="128" r="3.2" fill="currentColor" stroke="none"/><text x="92" y="132" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">A</text><circle cx="176" cy="128" r="3.2" fill="currentColor" stroke="none"/><text x="188" y="142" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M176,14L176,32" stroke-width="2" stroke="currentColor"/><path d="M176,40L172.4,32L179.6,32Z" stroke="none" fill="currentColor"/><text x="188" y="24" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">air, P<tspan dy="3" font-size="9">a</tspan></text><text x="236" y="150" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P = P<tspan dy="3" font-size="9">a</tspan><tspan dy="-3"> + hρg</tspan></text>
</svg>
<figcaption>A and B: one liquid, one level.</figcaption>
</figure>

A **[[manometer]]** compares two pressures. Go down to the lowest level where both arms hold **the same liquid**. There, left and right are equal:

$$P=P_a+h\rho g$$

For two liquids that do not mix, take the level of their meeting surface:

$$h_1\rho_1=h_2\rho_2$$

```ng-numerical
id: utube-num
title: Water against oil
question: In a U-tube {{a}} cm of oil in one arm balance {{w}} cm of water in the other, measured from their meeting level. What is the relative density of the oil?
var: a | 10 | 12 | 0.5
var: w | 8 | 9.5 | 0.5
answer: w/a
dp: 2
tol: 2
step: Equal pressures: $h_o\rho_o=h_w\rho_w$
step: {{w}} ÷ {{a}} = **{{w/a:2}}**
```

**In one breath:** One liquid, one level, one pressure.

## A column of blood

<figure class="fig" id="body">
<svg viewBox="0 0 340 194" role="img" aria-label="A standing person: mean blood pressure about 70 at the brain, 100 at the heart, 200 millimetres of mercury at the feet" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="80" cy="26" r="13" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M80,39V104M80,104L68,176M80,104L92,176M80,56L56,92M80,56L104,92" stroke-width="4"/><circle cx="84" cy="62" r="5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.9"/><path d="M90,62L150,62" stroke-width="1" stroke-dasharray="2 3"/><path d="M94,24L150,24" stroke-width="1" stroke-dasharray="2 3"/><path d="M96,176L150,176" stroke-width="1" stroke-dasharray="2 3"/><text x="156" y="28" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">brain: about 70 mm Hg</text><text x="156" y="66" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">heart: about 100 mm Hg</text><text x="156" y="180" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">feet: about 200 mm Hg</text><path d="M140,64L140,174" stroke-width="3" stroke="#E0B400"/><text x="156" y="124" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">1.3 m of blood: + 100</text><path d="M40,182L130,182" stroke-width="1.8"/><path d="M46,182L41,188" stroke-width="1"/><path d="M56,182L51,188" stroke-width="1"/><path d="M66,182L61,188" stroke-width="1"/><path d="M76,182L71,188" stroke-width="1"/><path d="M86,182L81,188" stroke-width="1"/><path d="M96,182L91,188" stroke-width="1"/><path d="M106,182L101,188" stroke-width="1"/><path d="M116,182L111,188" stroke-width="1"/><path d="M126,182L121,188" stroke-width="1"/>
</svg>
<figcaption>Mean pressure, standing still. Lying down, all three are nearly equal.</figcaption>
</figure>

From the heart to the feet are about 1.3 m, and blood has 1060 kg m⁻³:

$$h\rho g=1060\times9.8\times1.3$$

$$\approx13.5\ \text{kPa}\approx100\ \text{mm Hg}$$

So the arteries of the feet have twice the pressure at the heart, and the brain has less. Stand up too fast, and you feel dizzy.

The cuff goes round the **upper arm** because that is at the level of the heart. 120/80 are gauge pressures in mm Hg, at the beat and between two beats.

```ng-video
id: video-blood
title: How blood pressure works - Wilfred Manzano
youtube: https://www.youtube.com/watch?v=Ab9OZsDECZw
channel: TED-Ed
note: Then change 120 mm Hg into pascal on paper.
```

```ng-numerical
id: arm-num
title: The cuff too low
question: A patient’s arm hangs so that the cuff is {{h}} cm below the heart. By how many mm Hg is the reading too high? (Blood 1060 kg m⁻³, 1 mm Hg = 133 Pa, g = 9.8 m s⁻²)
var: h | 10 | 40 | 5
answer: h/100*1060*9.8/133
unit: mm Hg
dp: 0
tol: 4
step: $h\rho g={{h/100}}\times1060\times9.8={{h/100*1060*9.8:0}}$ Pa
step: ÷ 133 = **{{h/100*1060*9.8/133:0}} mm Hg**
```

**In one breath:** Each 1.3 m of blood adds 100 mm Hg.

## Push here, lift there

Press on a closed liquid anywhere: the extra pressure arrives **undiminished at every point**. This second form of Pascal’s law makes a small force large:

```ng-figure
id: lift
title: The hydraulic lift
svg:
<svg viewBox="0 0 340 188" role="img" aria-label="Hydraulic lift: a small force on a small piston, a large force on a large piston, the same extra pressure everywhere in the oil" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,86H64V150H200V70H290V178H40Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M40,40V178H290V30M64,40V150H200V30" stroke-width="2"/><rect x="41" y="78" width="22" height="9" rx="0" stroke-width="1" fill="currentColor" fill-opacity="0.7"/><rect x="201" y="62" width="88" height="9" rx="0" stroke-width="1" fill="currentColor" fill-opacity="0.7"/><path d="M52,34L52,68" stroke-width="2.4" stroke="currentColor"/><path d="M52,76L48.4,68L55.6,68Z" stroke="none" fill="currentColor"/><text x="66" y="32" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">F<tspan dy="3" font-size="9">1</tspan></text><path d="M214,60V46H226L236,34H262L272,46H280V60Z" stroke-width="1.4"/><path d="M214,60V46H226L236,34H262L272,46H280V60Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><path d="M245,112L245,84" stroke-width="3.4" stroke="currentColor"/><path d="M245,74L249.5,84L240.5,84Z" stroke="none" fill="currentColor"/><text x="256" y="110" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">F<tspan dy="3" font-size="9">2</tspan></text><text x="52" y="108" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A<tspan dy="3" font-size="9">1</tspan></text><text x="222" y="90" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A<tspan dy="3" font-size="9">2</tspan></text><circle cx="100" cy="164" r="4" fill="#E0B400" stroke="none"/><circle cx="150" cy="164" r="4" fill="#E0B400" stroke="none"/><circle cx="270" cy="164" r="4" fill="#E0B400" stroke="none"/><text x="132" y="142" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the same extra pressure</text>
</svg>
caption: One pressure, two areas.
part: 52, 78 | Small piston | A small force on a small area makes the pressure F₁/A₁.
part: 196, 166 | The oil | It carries the extra pressure to every point, without loss.
part: 245, 64 | Large piston | The same pressure on a large area gives a large force.
```

:::formula Hydraulic lift
$$\frac{F_1}{A_1}=\frac{F_2}{A_2}$$

With diameters: $\dfrac{F_2}{F_1}=\left(\dfrac{d_2}{d_1}\right)^2$
:::

Pistons of 2 cm² and 400 cm²: 100 N on the small one hold 20 000 N, the weight of a two-tonne car.

```ng-draw
id: draw-lift
title: Draw the hydraulic lift
svg: ref: notes#lift
time: 4
```

```ng-video
id: video-pascal
title: Pressure and Pascal's principle (part 1) | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=TNjehZUKJWc
channel: Khan Academy India - English
note: Then write the lift equation and say where the energy comes from.
```

```ng-numerical
id: lift-num
title: What must your hand give?
question: A car of {{m}} kg stands on a piston of radius {{R}} cm. The small piston has a radius of 2 cm. What force must act on the small one? (g = 9.8 m s⁻²)
var: m | 900 | 1800 | 100
var: R | 10 | 20 | 2
answer: m*9.8*(2/R)^2
unit: N
dp: 0
tol: 2
step: $F_1=F_2\left(\dfrac{r_1}{r_2}\right)^2$
step: ${{m*9.8}}\times\left(\dfrac{2}{ {{R}} }\right)^2=$ **{{m*9.8*(2/R)^2:0}} N**
```

**In one breath:** Same pressure, so the force grows with the area.

## Nothing is free

<figure class="fig" id="volumes">
<svg viewBox="0 0 340 178" role="img" aria-label="The oil pushed out of the narrow cylinder is a long thin column; in the wide cylinder the same volume is a thin slab" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="60" y="18" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pushed in</text><text x="236" y="18" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">lifted</text><path d="M48,28V150M72,28V150" stroke-width="1.8"/><rect x="49" y="40" width="22" height="90" fill="#E0B400" stroke="none"/><rect x="49" y="130" width="22" height="8" rx="0" stroke-width="1" fill="currentColor" fill-opacity="0.7"/><text x="84" y="88" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">20 cm</text><path d="M180,28V150M292,28V150" stroke-width="1.8"/><rect x="181" y="96" width="110" height="54" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="181" y="78" width="110" height="18" fill="#E0B400" stroke="none"/><rect x="181" y="70" width="110" height="8" rx="0" stroke-width="1" fill="currentColor" fill-opacity="0.7"/><text x="236" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">very little</text><text x="60" y="170" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">narrow, long</text><text x="236" y="170" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">wide, thin</text><text x="136" y="96" font-size="22" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">=</text>
</svg>
<figcaption>The gold volumes are equal.</figcaption>
</figure>

The liquid cannot be squeezed, so the volume pushed in equals the volume that rises:

$$A_1L_1=A_2L_2$$

With 200 times the area, press 20 cm, and the car rises 1 mm. The lift multiplies the force, never the work.

<aside class="side-note"><b>Side note:</b> Hydraulic brakes do the same: your foot on a small piston, larger pistons at the wheels, and the same pressure at all four.</aside>

```ng-explain
id: free-check
prompt: How does the mechanic then lift the car by a metre?
lines: 2
answer: With many strokes. A valve lets fresh oil in after each stroke and keeps the large piston from sinking back. The work adds up stroke by stroke.
```

**In one breath:** What you gain in force you pay in distance.

## Why things float

<figure class="fig" id="upthrust">
<svg viewBox="0 0 340 186" role="img" aria-label="A block under water: the push from below is larger than the push from above, the sides cancel" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,16V176H200V16" stroke-width="2"/><rect x="31" y="34" width="168" height="141" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M30,34L200,34" stroke-width="1.4"/><rect x="84" y="70" width="60" height="60" stroke-width="1.6" fill="var(--surface, #fff)"/><path d="M100,50L100,62" stroke-width="1.8" stroke="currentColor"/><path d="M100,69L96.8,62L103.2,62Z" stroke="none" fill="currentColor"/><path d="M128,50L128,62" stroke-width="1.8" stroke="currentColor"/><path d="M128,69L124.8,62L131.2,62Z" stroke="none" fill="currentColor"/><path d="M100,164L100,140" stroke-width="2.8" stroke="currentColor"/><path d="M100,132L103.6,140L96.4,140Z" stroke="none" fill="currentColor"/><path d="M128,164L128,140" stroke-width="2.8" stroke="currentColor"/><path d="M128,132L131.6,140L124.4,140Z" stroke="none" fill="currentColor"/><path d="M64,100L76,100" stroke-width="1.6" stroke="currentColor"/><path d="M83,100L76,103.2L76,96.8Z" stroke="none" fill="currentColor"/><path d="M164,100L152,100" stroke-width="1.6" stroke="currentColor"/><path d="M145,100L152,96.8L152,103.2Z" stroke="none" fill="currentColor"/><text x="114" y="105" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">h</text><path d="M152,70L176,70" stroke-width="1" stroke-dasharray="2 3"/><path d="M152,130L176,130" stroke-width="1" stroke-dasharray="2 3"/><path d="M172,70L172,130" stroke-width="3" stroke="#E0B400"/><text x="222" y="60" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">pushed down: little</text><text x="222" y="130" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">pushed up: more</text><text x="222" y="96" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">difference:</text><text x="222" y="111" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">the upthrust</text>
</svg>
<figcaption>The sides cancel. Bottom and top do not.</figcaption>
</figure>

The bottom of a block lies deeper than its top, so it is pressed harder. The difference is the **[[upthrust|buoyant-force]]**:

$$F=h\rho g\times A=V\rho g$$

That is the weight of the liquid whose place the block takes, just as **Archimedes** said.

```ng-numerical
id: ice-num
title: The hidden part
question: A block with a density of {{r}} kg m⁻³ floats in water. How many per cent of it are under water?
var: r | 500 | 950 | 10
answer: r/10
unit: %
dp: 0
tol: 1
step: Floating: weight = upthrust, $V\rho_b g=V_\text{in}\,\rho_w g$
step: ${{r}}\div1000=$ **{{r/10:0}} %**
```

**In one breath:** The bottom is deeper than the top: that is upthrust.

## Now it flows: streamlines

<figure class="fig" id="stream">
<svg viewBox="0 0 340 176" role="img" aria-label="Streamlines in a tube that narrows: wide apart where the flow is slow, crowded where it is fast" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,46L20,46L26,46L32,46L38,46L44,46L50,46L56,46L62,46L68,46.1L74,46.1L80,46.2L86,46.3L92,46.4L98,46.6L104,46.9L110,47.4L116,48.1L122,49.1L128,50.5L134,52.3L140,54.5L146,57.2L152,59.9L158,62.6L164,65L170,67L176,68.5L182,69.6L188,70.4L194,70.9L200,71.3L206,71.5L212,71.7L218,71.8L224,71.9L230,71.9L236,71.9L242,72L248,72L254,72L260,72L266,72L272,72L278,72L284,72L290,72L296,72L302,72L308,72L314,72L320,72L320,72V108L320,108L314,108L308,108L302,108L296,108L290,108L284,108L278,108L272,108L266,108L260,108L254,108L248,108L242,108L236,108.1L230,108.1L224,108.1L218,108.2L212,108.3L206,108.5L200,108.7L194,109.1L188,109.6L182,110.4L176,111.5L170,113L164,115L158,117.4L152,120.1L146,122.8L140,125.5L134,127.7L128,129.5L122,130.9L116,131.9L110,132.6L104,133.1L98,133.4L92,133.6L86,133.7L80,133.8L74,133.9L68,133.9L62,134L56,134L50,134L44,134L38,134L32,134L26,134L20,134Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke="none"/><path d="M20,46L26,46L32,46L38,46L44,46L50,46L56,46L62,46L68,46.1L74,46.1L80,46.2L86,46.3L92,46.4L98,46.6L104,46.9L110,47.4L116,48.1L122,49.1L128,50.5L134,52.3L140,54.5L146,57.2L152,59.9L158,62.6L164,65L170,67L176,68.5L182,69.6L188,70.4L194,70.9L200,71.3L206,71.5L212,71.7L218,71.8L224,71.9L230,71.9L236,71.9L242,72L248,72L254,72L260,72L266,72L272,72L278,72L284,72L290,72L296,72L302,72L308,72L314,72L320,72" stroke-width="1.4"/><path d="M20,63.6L26,63.6L32,63.6L38,63.6L44,63.6L50,63.6L56,63.6L62,63.6L68,63.6L74,63.7L80,63.7L86,63.8L92,63.8L98,64L104,64.2L110,64.4L116,64.9L122,65.5L128,66.3L134,67.4L140,68.7L146,70.3L152,72L158,73.6L164,75L170,76.2L176,77.1L182,77.8L188,78.2L194,78.6L200,78.8L206,78.9L212,79L218,79.1L224,79.1L230,79.1L236,79.2L242,79.2L248,79.2L254,79.2L260,79.2L266,79.2L272,79.2L278,79.2L284,79.2L290,79.2L296,79.2L302,79.2L308,79.2L314,79.2L320,79.2" stroke-width="1.4"/><path d="M20,81.2L26,81.2L32,81.2L38,81.2L44,81.2L50,81.2L56,81.2L62,81.2L68,81.2L74,81.2L80,81.2L86,81.3L92,81.3L98,81.3L104,81.4L110,81.5L116,81.6L122,81.8L128,82.1L134,82.5L140,82.9L146,83.4L152,84L158,84.5L164,85L170,85.4L176,85.7L182,85.9L188,86.1L194,86.2L200,86.3L206,86.3L212,86.3L218,86.4L224,86.4L230,86.4L236,86.4L242,86.4L248,86.4L254,86.4L260,86.4L266,86.4L272,86.4L278,86.4L284,86.4L290,86.4L296,86.4L302,86.4L308,86.4L314,86.4L320,86.4" stroke-width="1.4"/><path d="M20,98.8L26,98.8L32,98.8L38,98.8L44,98.8L50,98.8L56,98.8L62,98.8L68,98.8L74,98.8L80,98.8L86,98.7L92,98.7L98,98.7L104,98.6L110,98.5L116,98.4L122,98.2L128,97.9L134,97.5L140,97.1L146,96.6L152,96L158,95.5L164,95L170,94.6L176,94.3L182,94.1L188,93.9L194,93.8L200,93.7L206,93.7L212,93.7L218,93.6L224,93.6L230,93.6L236,93.6L242,93.6L248,93.6L254,93.6L260,93.6L266,93.6L272,93.6L278,93.6L284,93.6L290,93.6L296,93.6L302,93.6L308,93.6L314,93.6L320,93.6" stroke-width="1.4"/><path d="M20,116.4L26,116.4L32,116.4L38,116.4L44,116.4L50,116.4L56,116.4L62,116.4L68,116.4L74,116.3L80,116.3L86,116.2L92,116.2L98,116L104,115.8L110,115.6L116,115.1L122,114.5L128,113.7L134,112.6L140,111.3L146,109.7L152,108L158,106.4L164,105L170,103.8L176,102.9L182,102.2L188,101.8L194,101.4L200,101.2L206,101.1L212,101L218,100.9L224,100.9L230,100.9L236,100.8L242,100.8L248,100.8L254,100.8L260,100.8L266,100.8L272,100.8L278,100.8L284,100.8L290,100.8L296,100.8L302,100.8L308,100.8L314,100.8L320,100.8" stroke-width="1.4"/><path d="M20,134L26,134L32,134L38,134L44,134L50,134L56,134L62,134L68,133.9L74,133.9L80,133.8L86,133.7L92,133.6L98,133.4L104,133.1L110,132.6L116,131.9L122,130.9L128,129.5L134,127.7L140,125.5L146,122.8L152,120.1L158,117.4L164,115L170,113L176,111.5L182,110.4L188,109.6L194,109.1L200,108.7L206,108.5L212,108.3L218,108.2L224,108.1L230,108.1L236,108.1L242,108L248,108L254,108L260,108L266,108L272,108L278,108L284,108L290,108L296,108L302,108L308,108L314,108L320,108" stroke-width="1.4"/><path d="M50,90L74,90" stroke-width="2.2" stroke="currentColor"/><path d="M82,90L74,93.6L74,86.4Z" stroke="none" fill="currentColor"/><path d="M226,90L296,90" stroke-width="2.2" stroke="currentColor"/><path d="M304,90L296,93.6L296,86.4Z" stroke="none" fill="currentColor"/><text x="66" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wide apart: slow</text><text x="256" y="52" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">crowded: fast</text><circle cx="120" cy="65.2" r="3.4" fill="currentColor" stroke="none"/><text x="140" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one particle keeps to its line</text><path d="M122,70L136,154" stroke-width="0.8" stroke-dasharray="2 3"/>
</svg>
<figcaption>A fixed map of the flow.</figcaption>
</figure>

Flow is **steady** if the velocity at each point does not change with time. From point to point it may differ.

The path of a particle is then a fixed **[[streamline]]**; its tangent gives the direction of the velocity. Two streamlines never cross: a particle there would have two velocities at once.

```ng-explain
id: stream-check
prompt: A particle in a steady flow speeds up on its way. Is that not a contradiction?
lines: 2
answer: No. Steady means that at one fixed point the velocity does not change with time. The particle moves to other points, where the velocity is different.
```

**In one breath:** Steady flow has a fixed map, and its lines never cross.

## Narrow means fast

<figure class="fig" id="aorta">
<svg viewBox="0 0 340 174" role="img" aria-label="The aorta with 3 square centimetres and 30 centimetres per second; all capillaries together 3000 square centimetres and 0.03 centimetres per second" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="56" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">aorta</text><text x="260" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">all capillaries</text><rect x="16" y="62" width="90" height="24" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M16,62L106,62" stroke-width="1.4"/><path d="M16,86L106,86" stroke-width="1.4"/><path d="M30,74L84,74" stroke-width="2.4" stroke="currentColor"/><path d="M92,74L84,77.6L84,70.4Z" stroke="none" fill="currentColor"/><text x="60" y="106" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 cm²</text><text x="60" y="122" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30 cm/s</text><rect x="200" y="28" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,28L320,28" stroke-width="0.8"/><path d="M200,34L320,34" stroke-width="0.8"/><circle cx="222" cy="31" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="40" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,40L320,40" stroke-width="0.8"/><path d="M200,46L320,46" stroke-width="0.8"/><circle cx="245" cy="43" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="52" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,52L320,52" stroke-width="0.8"/><path d="M200,58L320,58" stroke-width="0.8"/><circle cx="268" cy="55" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="64" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,64L320,64" stroke-width="0.8"/><path d="M200,70L320,70" stroke-width="0.8"/><circle cx="291" cy="67" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="76" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,76L320,76" stroke-width="0.8"/><path d="M200,82L320,82" stroke-width="0.8"/><circle cx="234" cy="79" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="88" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,88L320,88" stroke-width="0.8"/><path d="M200,94L320,94" stroke-width="0.8"/><circle cx="257" cy="91" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="100" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,100L320,100" stroke-width="0.8"/><path d="M200,106L320,106" stroke-width="0.8"/><circle cx="280" cy="103" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="112" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,112L320,112" stroke-width="0.8"/><path d="M200,118L320,118" stroke-width="0.8"/><circle cx="223" cy="115" r="1.6" fill="currentColor" stroke="none"/><rect x="200" y="124" width="120" height="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M200,124L320,124" stroke-width="0.8"/><path d="M200,130L320,130" stroke-width="0.8"/><circle cx="246" cy="127" r="1.6" fill="currentColor" stroke="none"/><path d="M106,74C140,74 150,31 200,31M106,74C140,74 160,79 200,79M106,74C140,74 150,127 200,127" stroke-width="1"/><text x="260" y="150" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3000 cm² in all</text><text x="260" y="166" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0.03 cm/s</text>
</svg>
<figcaption>Both pass 90 cm³ each second (round figures).</figcaption>
</figure>

What enters a pipe in one second must leave it in one second:

:::formula Equation of continuity
$$A_1v_1=A_2v_2$$

Av is the volume flowing past each second, in m³ s⁻¹.
:::

The **[[equation of continuity|equation-of-continuity]]** says that **mass is conserved**, for a liquid that cannot be squeezed. Close half of a hose, and the water leaves twice as fast.

The [[capillaries|capillary]] are tiny, but together a thousand times wider than the [[aorta]]. There the blood creeps and hands over its oxygen.

```ng-numerical
id: hose-num
title: Thumb on the hose
question: Water runs at {{v}} m s⁻¹ in a hose {{D}} mm wide and leaves through a nozzle {{d}} mm wide. How fast is the jet?
var: v | 0.5 | 2 | 0.1
var: D | 16 | 24 | 2
var: d | 6 | 10 | 1
answer: v*(D/d)^2
unit: m s⁻¹
dp: 1
tol: 3
step: Areas go with the square: $\left(\dfrac{ {{D}} }{ {{d}} }\right)^2={{(D/d)^2:2}}$
step: × {{v}} = **{{v*(D/d)^2:1}} m s⁻¹**
```

**In one breath:** Same volume each second: small area, high speed.

## Smooth or wild

<figure class="fig" id="tap">
<svg viewBox="0 0 340 192" role="img" aria-label="A tap: a smooth glassy thread when a little open, a rough swirling jet when wide open" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="80" y="16" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">tap a little open</text><text x="250" y="16" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wide open</text><rect x="52" y="24" width="56" height="14" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.4"/><path d="M66,38C68,80 74,110 74,166H86C86,110 92,80 94,38Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M66,38C68,80 74,110 74,166M94,38C92,80 86,110 86,166" stroke-width="1.4"/><path d="M80,42V160" stroke-width="0.9"/><rect x="222" y="24" width="56" height="14" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.4"/><path d="M232,38L231.4,46L231.2,54L230.1,62L229.3,70L231.7,78L231.9,86L225.7,94L229.8,102L229.8,110L221.4,118L226.5,126L221.3,134L225.4,142L222.5,150L229.6,158L221.2,166L281.7,166L274.3,158L281.8,150L277.9,142L279.2,134L276.4,126L273,118L276.3,110L268.3,102L270.2,94L271.8,86L272,78L268.3,70L270.1,62L269.6,54L268.6,46L268,38Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M232,38L231.4,46L231.2,54L230.1,62L229.3,70L231.7,78L231.9,86L225.7,94L229.8,102L229.8,110L221.4,118L226.5,126L221.3,134L225.4,142L222.5,150L229.6,158L221.2,166" stroke-width="1.4"/><path d="M268,38L268.6,46L269.6,54L270.1,62L268.3,70L272,78L271.8,86L270.2,94L268.3,102L276.3,110L273,118L276.4,126L279.2,134L277.9,142L281.8,150L274.3,158L281.7,166" stroke-width="1.4"/><path d="M238,64a6,6 0 1 1 6,6a3.5,3.5 0 1 1 -1,-7" stroke-width="1"/><path d="M252,86a6,6 0 1 1 6,6a3.5,3.5 0 1 1 -1,-7" stroke-width="1"/><path d="M234,106a6,6 0 1 1 6,6a3.5,3.5 0 1 1 -1,-7" stroke-width="1"/><path d="M256,126a6,6 0 1 1 6,6a3.5,3.5 0 1 1 -1,-7" stroke-width="1"/><path d="M240,146a6,6 0 1 1 6,6a3.5,3.5 0 1 1 -1,-7" stroke-width="1"/><text x="80" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">laminar</text><text x="250" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">turbulent</text>
</svg>
<figcaption>Below and above the critical speed.</figcaption>
</figure>

A tap opened a little gives a thread like glass. Layers slide beside each other and do not mix: **[[laminar flow|laminar-flow]]**.

Above a **critical speed** the thread breaks up into whirls: **[[turbulent flow|turbulent-flow]]**. Speed and pressure then jump about at every point. A thick liquid stays laminar longer.

Blood whirls behind a narrowing: a stethoscope hears it.

```ng-video
id: video-turbulent
title: Turbulent Flow is MORE Awesome Than Laminar Flow
youtube: https://www.youtube.com/watch?v=5zI9sG3pjVU
channel: Veritasium
note: Then try it at a tap and draw the thread just before and just after it breaks up.
```

```ng-explain
id: tap-check
prompt: While a cuff on the arm is slowly let down, a tapping sound begins at one point and stops at another. Why does it begin?
lines: 2
answer: The blood first squeezes through the pressed artery in fast, turbulent spurts, and these can be heard. When the artery is fully open the flow is smooth and silent again.
```

**In one breath:** Below the critical speed layers, above it whirls.

## Fast here, so less pressure here

<figure class="fig" id="venturi">
<svg viewBox="0 0 340 180" role="img" aria-label="A tube with a narrow part and three standing pipes: the liquid stands lowest over the narrow part" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,106L20,106L26,106L32,106L38,106L44,106L50,106L56,106L62,106L68,106L74,106.1L80,106.1L86,106.2L92,106.4L98,106.7L104,107.1L110,107.7L116,108.5L122,109.5L128,110.8L134,112.2L140,113.8L146,115.4L152,116.8L158,118L164,118.7L170,119L176,118.7L182,118L188,116.8L194,115.4L200,113.8L206,112.2L212,110.8L218,109.5L224,108.5L230,107.7L236,107.1L242,106.7L248,106.4L254,106.2L260,106.1L266,106.1L272,106L278,106L284,106L290,106L296,106L302,106L308,106L314,106L320,106V154L320,154L314,154L308,154L302,154L296,154L290,154L284,154L278,154L272,154L266,153.9L260,153.9L254,153.8L248,153.6L242,153.3L236,152.9L230,152.3L224,151.5L218,150.5L212,149.2L206,147.8L200,146.2L194,144.6L188,143.2L182,142L176,141.3L170,141L164,141.3L158,142L152,143.2L146,144.6L140,146.2L134,147.8L128,149.2L122,150.5L116,151.5L110,152.3L104,152.9L98,153.3L92,153.6L86,153.8L80,153.9L74,153.9L68,154L62,154L56,154L50,154L44,154L38,154L32,154L26,154L20,154Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M20,106L26,106L32,106L38,106L44,106L50,106L56,106L62,106L68,106L74,106.1L80,106.1L86,106.2L92,106.4L98,106.7L104,107.1L110,107.7L116,108.5L122,109.5L128,110.8L134,112.2L140,113.8L146,115.4L152,116.8L158,118L164,118.7L170,119L176,118.7L182,118L188,116.8L194,115.4L200,113.8L206,112.2L212,110.8L218,109.5L224,108.5L230,107.7L236,107.1L242,106.7L248,106.4L254,106.2L260,106.1L266,106.1L272,106L278,106L284,106L290,106L296,106L302,106L308,106L314,106L320,106" stroke-width="1.4"/><path d="M20,154L26,154L32,154L38,154L44,154L50,154L56,154L62,154L68,154L74,153.9L80,153.9L86,153.8L92,153.6L98,153.3L104,152.9L110,152.3L116,151.5L122,150.5L128,149.2L134,147.8L140,146.2L146,144.6L152,143.2L158,142L164,141.3L170,141L176,141.3L182,142L188,143.2L194,144.6L200,146.2L206,147.8L212,149.2L218,150.5L224,151.5L230,152.3L236,152.9L242,153.3L248,153.6L254,153.8L260,153.9L266,153.9L272,154L278,154L284,154L290,154L296,154L302,154L308,154L314,154L320,154" stroke-width="1.4"/><rect x="54" y="44" width="12" height="62" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><path d="M54,24L54,106" stroke-width="1.3"/><path d="M66,24L66,106" stroke-width="1.3"/><rect x="164" y="86" width="12" height="33" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><path d="M164,24L164,119" stroke-width="1.3"/><path d="M176,24L176,119" stroke-width="1.3"/><rect x="274" y="44" width="12" height="62" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><path d="M274,24L274,106" stroke-width="1.3"/><path d="M286,24L286,106" stroke-width="1.3"/><path d="M40,44L300,44" stroke-width="1" stroke-dasharray="4 4"/><path d="M170,44L170,86" stroke-width="3.4" stroke="#E0B400"/><path d="M36,130L54,130" stroke-width="2" stroke="currentColor"/><path d="M62,130L54,133.6L54,126.4Z" stroke="none" fill="currentColor"/><path d="M142,130L192,130" stroke-width="2.4" stroke="currentColor"/><path d="M200,130L192,133.6L192,126.4Z" stroke="none" fill="currentColor"/><path d="M276,130L294,130" stroke-width="2" stroke="currentColor"/><path d="M302,130L294,133.6L294,126.4Z" stroke="none" fill="currentColor"/><text x="60" y="172" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slow, high P</text><text x="170" y="172" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fast, low P</text><text x="282" y="172" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slow, high P</text>
</svg>
<figcaption>Gold: the missing pressure.</figcaption>
</figure>

In the narrow part the liquid is faster, so on its way in **it was accelerated**. The pressure behind it must be greater than the pressure ahead. On the way out it slows down: now the higher pressure is in front.

So in a level pipe **the pressure is low where the speed is high**. The pressure difference makes the speed, not the other way round.

```ng-explain
id: venturi-check
prompt: A friend says that the water is squeezed in the narrow part, so the pressure must be higher there. What do you answer?
lines: 3
answer: Water is not squeezed; its density stays the same. It runs faster in the narrow part, so it was accelerated on the way in. The net force pointed from the wide part into the narrow part, so the pressure is higher in the wide part.
```

**In one breath:** The liquid speeds up from high pressure to low.

## Bernoulli’s equation

<figure class="fig" id="pipe">
<svg viewBox="0 0 340 196" role="img" aria-label="A pipe that rises and gets narrower; the same small volume enters below and leaves above" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150H110C150,150 160,66 200,66H320V36H190C150,36 140,104 100,104H20Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M20,104H100C140,104 150,36 190,36H320M20,150H110C150,150 160,66 200,66H320" stroke-width="1.6"/><path d="M20,184L320,184" stroke-width="1.8"/><path d="M26,184L21,190" stroke-width="1"/><path d="M36,184L31,190" stroke-width="1"/><path d="M46,184L41,190" stroke-width="1"/><path d="M56,184L51,190" stroke-width="1"/><path d="M66,184L61,190" stroke-width="1"/><path d="M76,184L71,190" stroke-width="1"/><path d="M86,184L81,190" stroke-width="1"/><path d="M96,184L91,190" stroke-width="1"/><path d="M106,184L101,190" stroke-width="1"/><path d="M116,184L111,190" stroke-width="1"/><path d="M126,184L121,190" stroke-width="1"/><path d="M136,184L131,190" stroke-width="1"/><path d="M146,184L141,190" stroke-width="1"/><path d="M156,184L151,190" stroke-width="1"/><path d="M166,184L161,190" stroke-width="1"/><path d="M176,184L171,190" stroke-width="1"/><path d="M186,184L181,190" stroke-width="1"/><path d="M196,184L191,190" stroke-width="1"/><path d="M206,184L201,190" stroke-width="1"/><path d="M216,184L211,190" stroke-width="1"/><path d="M226,184L221,190" stroke-width="1"/><path d="M236,184L231,190" stroke-width="1"/><path d="M246,184L241,190" stroke-width="1"/><path d="M256,184L251,190" stroke-width="1"/><path d="M266,184L261,190" stroke-width="1"/><path d="M276,184L271,190" stroke-width="1"/><path d="M286,184L281,190" stroke-width="1"/><path d="M296,184L291,190" stroke-width="1"/><path d="M306,184L301,190" stroke-width="1"/><path d="M316,184L311,190" stroke-width="1"/><path d="M66,127L66,184" stroke-width="1" stroke-dasharray="3 3"/><text x="72" y="176" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">1</tspan></text><path d="M284,51L284,184" stroke-width="1" stroke-dasharray="3 3"/><text x="290" y="130" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">2</tspan></text><rect x="36" y="105" width="18" height="44" fill="#E0B400" stroke="none"/><rect x="36" y="105" width="18" height="44" stroke-width="1"/><rect x="270" y="37" width="28" height="28" fill="#E0B400" stroke="none"/><rect x="270" y="37" width="28" height="28" stroke-width="1"/><path d="M4,127L24,127" stroke-width="2.6" stroke="currentColor"/><path d="M32,127L24,130.6L24,123.4Z" stroke="none" fill="currentColor"/><text x="20" y="93" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">1</tspan>, v<tspan dy="3" font-size="9">1</tspan></text><path d="M336,51L312,51" stroke-width="2.6" stroke="currentColor"/><path d="M304,51L312,47.4L312,54.6Z" stroke="none" fill="currentColor"/><text x="262" y="25" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan>, v<tspan dy="3" font-size="9">2</tspan></text>
</svg>
<figcaption>Equal volumes, in below and out above.</figcaption>
</figure>

Do the accounts of energy for a small volume ΔV.

```ng-steps
id: pipe-steps
title: The account of a litre
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Energy account of the liquid in a rising, narrowing pipe" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M20,150H110C150,150 160,66 200,66H320V36H190C150,36 140,104 100,104H20Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M20,104H100C140,104 150,36 190,36H320M20,150H110C150,150 160,66 200,66H320" stroke-width="1.6"/><path d="M20,184L320,184" stroke-width="1.8"/><path d="M26,184L21,190" stroke-width="1"/><path d="M36,184L31,190" stroke-width="1"/><path d="M46,184L41,190" stroke-width="1"/><path d="M56,184L51,190" stroke-width="1"/><path d="M66,184L61,190" stroke-width="1"/><path d="M76,184L71,190" stroke-width="1"/><path d="M86,184L81,190" stroke-width="1"/><path d="M96,184L91,190" stroke-width="1"/><path d="M106,184L101,190" stroke-width="1"/><path d="M116,184L111,190" stroke-width="1"/><path d="M126,184L121,190" stroke-width="1"/><path d="M136,184L131,190" stroke-width="1"/><path d="M146,184L141,190" stroke-width="1"/><path d="M156,184L151,190" stroke-width="1"/><path d="M166,184L161,190" stroke-width="1"/><path d="M176,184L171,190" stroke-width="1"/><path d="M186,184L181,190" stroke-width="1"/><path d="M196,184L191,190" stroke-width="1"/><path d="M206,184L201,190" stroke-width="1"/><path d="M216,184L211,190" stroke-width="1"/><path d="M226,184L221,190" stroke-width="1"/><path d="M236,184L231,190" stroke-width="1"/><path d="M246,184L241,190" stroke-width="1"/><path d="M256,184L251,190" stroke-width="1"/><path d="M266,184L261,190" stroke-width="1"/><path d="M276,184L271,190" stroke-width="1"/><path d="M286,184L281,190" stroke-width="1"/><path d="M296,184L291,190" stroke-width="1"/><path d="M306,184L301,190" stroke-width="1"/><path d="M316,184L311,190" stroke-width="1"/></g><g data-step="2"><rect x="36" y="105" width="18" height="44" fill="#E0B400" stroke="none"/><rect x="36" y="105" width="18" height="44" stroke-width="1"/><rect x="270" y="37" width="28" height="28" fill="#E0B400" stroke="none"/><rect x="270" y="37" width="28" height="28" stroke-width="1"/></g><g data-step="3"><path d="M4,127L24,127" stroke-width="2.6" stroke="currentColor"/><path d="M32,127L24,130.6L24,123.4Z" stroke="none" fill="currentColor"/><text x="20" y="93" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">1</tspan>, v<tspan dy="3" font-size="9">1</tspan></text><path d="M336,51L312,51" stroke-width="2.6" stroke="currentColor"/><path d="M304,51L312,47.4L312,54.6Z" stroke="none" fill="currentColor"/><text x="262" y="25" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan>, v<tspan dy="3" font-size="9">2</tspan></text></g><g data-step="4"><path d="M66,127L66,184" stroke-width="1" stroke-dasharray="3 3"/><text x="72" y="176" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">1</tspan></text><path d="M284,51L284,184" stroke-width="1" stroke-dasharray="3 3"/><text x="290" y="130" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">2</tspan></text></g>
</svg>
step: A liquid without friction flows steadily through a pipe that climbs and narrows.
step: In the same time a volume ΔV goes in below and an equal ΔV comes out above. All the rest looks as before.
step: Work on the liquid: $+P_1\Delta V$ from behind, $-P_2\Delta V$ from the front. Together $(P_1-P_2)\Delta V$.
step: This work pays for more height, $\rho\Delta V\,g(h_2-h_1)$, and more speed, $\tfrac12\rho\Delta V(v_2^2-v_1^2)$. Divide by ΔV.
```

:::formula Bernoulli’s equation
$$P+\tfrac12\rho v^2+\rho gh=\text{constant}$$

along a streamline: three energies of each cubic metre.
:::

This is **[[Bernoulli’s principle|bernoullis-principle]]**: energy conservation, told per cubic metre. Put v = 0, and hρg is back.

```ng-derive
id: derive-bernoulli
title: Derive Bernoulli’s equation
prompt: An ideal liquid flows steadily through a pipe of changing width and height. Derive Bernoulli’s equation from the work–energy theorem.
time: 9
check: Labelled sketch: P, A, v, h at both ends, equal volumes ΔV | 1
check: Work done on the liquid: $(P_1-P_2)\,\Delta V$ | 1
check: $\Delta K=\tfrac12\rho\,\Delta V\,(v_2^2-v_1^2)$ | 1
check: $\Delta U=\rho g\,\Delta V\,(h_2-h_1)$ | 1
check: W = ΔK + ΔU, divided by ΔV: $P+\tfrac12\rho v^2+\rho gh=$ constant | 1
```

```ng-draw
id: draw-pipe
title: Draw the pipe for Bernoulli
svg: ref: notes#pipe
time: 4
```

```ng-video
id: video-bernoulli
title: Bernoulli's equation derivation part 1 | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=WclxYdg8uPE
channel: Khan Academy India - English
note: Pause after the work done and finish the derivation yourself.
```

```ng-numerical
id: bern-num
title: Level pipe, half the area
question: Water flows at {{v}} m s⁻¹ in a level pipe. Further on the area is only a third. By how many kPa is the pressure lower there?
var: v | 0.5 | 2 | 0.1
answer: 0.5*1000*(9*v^2-v^2)/1000
unit: kPa
dp: 2
tol: 3
step: Continuity: $v_2=3v_1={{3*v}}$ m s⁻¹
step: $\Delta P=\tfrac12\rho(v_2^2-v_1^2)=$ **{{0.5*1000*(9*v^2-v^2)/1000:2}} kPa**
```

**In one breath:** Pressure pays for speed and for height.

## Where Bernoulli stops

The account had three conditions:

```ng-fill
id: limits-fill
title: Three conditions
cols: Condition | It fails for …
row: no friction inside (no viscosity) | [[honey, or a long thin pipe]]
row: constant density | [[air near the speed of sound]]
row: steady flow | [[rapids, whirls, a tap just opened]]
```

With friction some energy turns into heat, and P₂ is lower than calculated.

**In one breath:** Thin, not squeezed, steady: then it holds.

## A hole in the tank

<figure class="fig" id="efflux">
<svg viewBox="0 0 340 190" role="img" aria-label="A tank with a hole at depth h below the surface; the jet leaves with the speed of a body that has fallen through h" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,16V176H130V16" stroke-width="2"/><rect x="37" y="34" width="92" height="141" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M36,34L130,34" stroke-width="1.4"/><path d="M131,104L134,104.1L137,104.3L140,104.8L143,105.3L146,106.1L149,107L152,108.1L155,109.4L158,110.8L161,112.4L164,114.1L167,116L170,118.1L173,120.4L176,122.8L179,125.4L182,128.2L185,131.1L188,134.2L191,137.4L194,140.9L197,144.5L200,148.2L203,152.2L206,156.3L209,160.5L212,165L215,169.6L218,174.3" stroke-width="5"/><path d="M131,104L134,104.1L137,104.3L140,104.8L143,105.3L146,106.1L149,107L152,108.1L155,109.4L158,110.8L161,112.4L164,114.1L167,116L170,118.1L173,120.4L176,122.8L179,125.4L182,128.2L185,131.1L188,134.2L191,137.4L194,140.9L197,144.5L200,148.2L203,152.2L206,156.3L209,160.5L212,165L215,169.6L218,174.3" stroke-width="2.6" stroke="var(--surface, #fff)"/><rect x="127" y="100" width="6" height="8" fill="var(--surface, #fff)" stroke="none"/><path d="M82,34L82,104" stroke-width="3.2" stroke="#E0B400"/><path d="M76,34L88,34" stroke-width="1.4"/><path d="M76,104L130,104" stroke-width="1" stroke-dasharray="3 3"/><text x="72" y="74" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">h</text><path d="M140,96L168,96" stroke-width="2.2" stroke="currentColor"/><path d="M176,96L168,99.6L168,92.4Z" stroke="none" fill="currentColor"/><text x="180" y="100" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">v = √(2gh)</text><path d="M20,178L330,178" stroke-width="1.8"/><path d="M26,178L21,184" stroke-width="1"/><path d="M36,178L31,184" stroke-width="1"/><path d="M46,178L41,184" stroke-width="1"/><path d="M56,178L51,184" stroke-width="1"/><path d="M66,178L61,184" stroke-width="1"/><path d="M76,178L71,184" stroke-width="1"/><path d="M86,178L81,184" stroke-width="1"/><path d="M96,178L91,184" stroke-width="1"/><path d="M106,178L101,184" stroke-width="1"/><path d="M116,178L111,184" stroke-width="1"/><path d="M126,178L121,184" stroke-width="1"/><path d="M136,178L131,184" stroke-width="1"/><path d="M146,178L141,184" stroke-width="1"/><path d="M156,178L151,184" stroke-width="1"/><path d="M166,178L161,184" stroke-width="1"/><path d="M176,178L171,184" stroke-width="1"/><path d="M186,178L181,184" stroke-width="1"/><path d="M196,178L191,184" stroke-width="1"/><path d="M206,178L201,184" stroke-width="1"/><path d="M216,178L211,184" stroke-width="1"/><path d="M226,178L221,184" stroke-width="1"/><path d="M236,178L231,184" stroke-width="1"/><path d="M246,178L241,184" stroke-width="1"/><path d="M256,178L251,184" stroke-width="1"/><path d="M266,178L261,184" stroke-width="1"/><path d="M276,178L271,184" stroke-width="1"/><path d="M286,178L281,184" stroke-width="1"/><path d="M296,178L291,184" stroke-width="1"/><path d="M306,178L301,184" stroke-width="1"/><path d="M316,178L311,184" stroke-width="1"/><path d="M326,178L321,184" stroke-width="1"/><circle cx="262" cy="40" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M262,48L262,96" stroke-width="1" stroke-dasharray="3 3"/><path d="M262,100L262,112" stroke-width="2.2" stroke="currentColor"/><path d="M262,120L258.4,112L265.6,112Z" stroke="none" fill="currentColor"/><text x="272" y="46" font-size="11" text-anchor="start" fill="currentColor" stroke="none">a ball that</text><text x="272" y="60" font-size="11" text-anchor="start" fill="currentColor" stroke="none">falls h is</text><text x="272" y="74" font-size="11" text-anchor="start" fill="currentColor" stroke="none">just as fast</text>
</svg>
<figcaption>As fast as a falling ball.</figcaption>
</figure>

At the surface and at the hole the pressure is $P_a$, and in a wide tank the surface hardly sinks. Bernoulli leaves only

$$\rho gh=\tfrac12\rho v^2$$

:::formula Torricelli’s law
$$v=\sqrt{2gh}$$

h is the depth of the hole **below the surface**.
:::

The density is gone: water and oil leave equally fast. In a closed tank at a pressure P add $2(P-P_a)/\rho$ under the root.

```ng-numerical
id: efflux-num
title: Speed of the jet
question: A tank is filled to {{H}} m. A hole is {{y}} m above the ground. How fast does the water leave? (g = 9.8 m s⁻²)
var: H | 2 | 5 | 0.5
var: y | 0.2 | 1.6 | 0.2
answer: sqrt(2*9.8*(H-y))
unit: m s⁻¹
dp: 1
tol: 2
step: Depth below the surface: h = {{H-y:1}} m
step: $v=\sqrt{2\times9.8\times{{H-y:1}}}=$ **{{sqrt(2*9.8*(H-y)):1}} m s⁻¹**
```

**In one breath:** The jet is as fast as a fall from the surface.

## The narrowed artery

<figure class="fig" id="artery">
<svg viewBox="0 0 340 154" role="img" aria-label="An artery narrowed by deposits: the blood is fast there and presses less on the wall from inside" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,60H110C130,60 135,76 160,76S190,60 210,60H320V116H210C190,116 185,100 160,100S130,116 110,116H20Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M20,60H110C130,60 135,76 160,76S190,60 210,60H320" stroke-width="2"/><path d="M20,116H110C130,116 135,100 160,100S190,116 210,116H320" stroke-width="2"/><path d="M110,60C130,60 135,76 160,76S190,60 210,60Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke="none"/><path d="M110,116C130,116 135,100 160,100S190,116 210,116Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke="none"/><path d="M44,88L64,88" stroke-width="2" stroke="currentColor"/><path d="M72,88L64,91.6L64,84.4Z" stroke="none" fill="currentColor"/><path d="M132,88L182,88" stroke-width="2.6" stroke="currentColor"/><path d="M190,88L182,91.6L182,84.4Z" stroke="none" fill="currentColor"/><path d="M262,88L282,88" stroke-width="2" stroke="currentColor"/><path d="M290,88L282,91.6L282,84.4Z" stroke="none" fill="currentColor"/><path d="M160,48L160,65" stroke-width="2.4" stroke="currentColor"/><path d="M160,73L156.4,65L163.6,65Z" stroke="none" fill="currentColor"/><path d="M160,130L160,111" stroke-width="2.4" stroke="currentColor"/><path d="M160,103L163.6,111L156.4,111Z" stroke="none" fill="currentColor"/><text x="160" y="42" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pushed from outside</text><text x="58" y="136" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slow, P high</text><text x="160" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fast, P low</text><text x="276" y="136" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slow, P high</text><path d="M160,56L160,58" stroke-width="1"/>
</svg>
<figcaption>Fast blood holds the wall open less.</figcaption>
</figure>

Deposits narrow an artery to a third of its area: the blood there must run three times as fast. The pressure **inside** falls, while the tissue outside presses as before.

The wall can be pushed in until the vessel closes. The flow stops, the pressure behind it rises and opens it again: the artery flutters.

```ng-numerical
id: artery-num
title: The missing pressure
question: Blood (1060 kg m⁻³) flows at 0.30 m s⁻¹. In a narrowing the area is only {{p}} % of the usual. By how many pascal does the pressure fall there?
var: p | 20 | 60 | 5
let: v = 0.3*100/p
answer: 0.5*1060*(v^2-0.09)
unit: Pa
dp: 0
tol: 3
step: $v_2=0.30\times\dfrac{100}{ {{p}} }={{v:2}}$ m s⁻¹
step: $\tfrac12\rho(v_2^2-v_1^2)=$ **{{0.5*1060*(v^2-0.09):0}} Pa**
```

**In one breath:** Narrow, fast, less pressure: the wall gives in.

## Blow, and see what comes

<figure class="fig" id="paper">
<svg viewBox="0 0 340 158" role="img" aria-label="A strip of paper rises when you blow over it; two sheets come together when you blow between them" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="84" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">blow over it</text><text x="256" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">blow between them</text><rect x="18" y="64" width="14" height="34" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.4"/><path d="M32,80C70,70 110,70 150,82" stroke-width="2.4"/><path d="M32,80C46,92 56,108 62,136" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M26,48L72,51.4" stroke-width="2" stroke="currentColor"/><path d="M80,52L71.8,55L72.3,47.8Z" stroke="none" fill="currentColor"/><path d="M90,52L136.1,58.8" stroke-width="2" stroke="currentColor"/><path d="M144,60L135.6,62.4L136.6,55.3Z" stroke="none" fill="currentColor"/><path d="M100,112L100,90" stroke-width="3" stroke="#E0B400"/><path d="M100,82L103.6,90L96.4,90Z" stroke="none" fill="#E0B400"/><text x="118" y="130" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P higher below</text><path d="M226,34Q246,84 232,146" stroke-width="2.4"/><path d="M286,34Q266,84 280,146" stroke-width="2.4"/><path d="M256,30L256,58" stroke-width="2" stroke="currentColor"/><path d="M256,66L252.4,58L259.6,58Z" stroke="none" fill="currentColor"/><path d="M256,74L256,104" stroke-width="2" stroke="currentColor"/><path d="M256,112L252.4,104L259.6,104Z" stroke="none" fill="currentColor"/><path d="M196,90L226,90" stroke-width="3" stroke="#E0B400"/><path d="M234,90L226,93.6L226,86.4Z" stroke="none" fill="#E0B400"/><path d="M316,90L286,90" stroke-width="3" stroke="#E0B400"/><path d="M278,90L286,86.4L286,93.6Z" stroke="none" fill="#E0B400"/>
</svg>
<figcaption>The still air wins.</figcaption>
</figure>

Blow over a strip of paper: it rises. Blow between two sheets: they come together. The still air on the other side does the pushing.

A storm can lift a roof in the same way, from **below**.

<aside class="side-note"><b>Side note:</b> Careful with “fast air always has low pressure”. A jet from your mouth has the pressure of the room. It is the bending of the jet over the paper that makes the pressure low there. For the school answer, name both speeds and the pressure difference.</aside>

```ng-explain
id: paper-check
prompt: Two boats sail close beside each other in the same direction. Why are they in danger of colliding?
lines: 3
answer: Between them the water has to pass through a narrow channel, so it runs faster relative to the boats. The pressure there is lower than on their outer sides, and the boats are pushed together.
```

**In one breath:** The still side pushes towards the fast side.

## The ball that turns in the air

<figure class="fig" id="magnus">
<svg viewBox="0 0 340 168" role="img" aria-label="Air streaming past a ball. Without spin the lines are even; with spin they crowd above the ball and it is pushed up" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="82" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">no spin</text><text x="252" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">spinning</text><path d="M14,83L19,82.9L24,82.8L29,82.6L34,82.1L39,81.4L44,80.2L49,78.5L54,76.1L59,73.2L64,70L69,66.9L74,64.5L79,63L84,62.9L89,64.1L94,66.4L99,69.4L104,72.6L109,75.6L114,78L119,79.9L124,81.2L129,82L134,82.5L139,82.8L144,82.9L149,83" stroke-width="1.2"/><path d="M14,72L19,71.9L24,71.8L29,71.6L34,71.3L39,70.6L44,69.6L49,68.1L54,66L59,63.5L64,60.8L69,58.1L74,56L79,54.7L84,54.6L89,55.6L94,57.6L99,60.2L104,63L109,65.6L114,67.7L119,69.3L124,70.4L129,71.2L134,71.6L139,71.8L144,71.9L149,72" stroke-width="1.2"/><path d="M14,59L19,58.9L24,58.9L29,58.7L34,58.4L39,57.9L44,57L49,55.8L54,54.1L59,52.1L64,49.9L69,47.7L74,45.9L79,44.9L84,44.8L89,45.7L94,47.3L99,49.4L104,51.7L109,53.8L114,55.5L119,56.8L124,57.7L129,58.3L134,58.7L139,58.8L144,58.9L149,59" stroke-width="1.2"/><path d="M14,89L19,89.1L24,89.2L29,89.4L34,89.9L39,90.6L44,91.8L49,93.5L54,95.9L59,98.8L64,102L69,105.1L74,107.5L79,109L84,109.1L89,107.9L94,105.6L99,102.6L104,99.4L109,96.4L114,94L119,92.1L124,90.8L129,90L134,89.5L139,89.2L144,89.1L149,89" stroke-width="1.2"/><path d="M14,100L19,100.1L24,100.2L29,100.4L34,100.7L39,101.4L44,102.4L49,103.9L54,106L59,108.5L64,111.2L69,113.9L74,116L79,117.3L84,117.4L89,116.4L94,114.4L99,111.8L104,109L109,106.4L114,104.3L119,102.7L124,101.6L129,100.8L134,100.4L139,100.2L144,100.1L149,100" stroke-width="1.2"/><path d="M14,113L19,113.1L24,113.1L29,113.3L34,113.6L39,114.1L44,115L49,116.2L54,117.9L59,119.9L64,122.1L69,124.3L74,126.1L79,127.1L84,127.2L89,126.3L94,124.7L99,122.6L104,120.3L109,118.2L114,116.5L119,115.2L124,114.3L129,113.7L134,113.3L139,113.2L144,113.1L149,113" stroke-width="1.2"/><circle cx="82" cy="86" r="18" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M184,84L189,83.9L194,83.8L199,83.6L204,83.1L209,82.4L214,81.2L219,79.4L224,77L229,74.1L234,70.9L239,67.7L244,65.2L249,63.8L254,63.6L259,64.8L264,67.2L269,70.2L274,73.4L279,76.5L284,79L289,80.9L294,82.2L299,83L304,83.5L309,83.8L314,83.9L319,84" stroke-width="1.2"/><path d="M184,78L189,77.9L194,77.8L199,77.6L204,77.2L209,76.5L214,75.4L219,73.7L224,71.5L229,68.8L234,65.8L239,62.9L244,60.6L249,59.2L254,59.1L259,60.2L264,62.4L269,65.2L274,68.2L279,71L284,73.3L289,75.1L294,76.3L299,77.1L304,77.5L309,77.8L314,77.9L319,78" stroke-width="1.2"/><path d="M184,71L189,70.9L194,70.8L199,70.6L204,70.3L209,69.6L214,68.6L219,67.1L224,65.1L229,62.7L234,59.9L239,57.3L244,55.2L249,54L254,53.8L259,54.9L264,56.8L269,59.4L274,62.1L279,64.7L284,66.8L289,68.4L294,69.5L299,70.2L304,70.6L309,70.8L314,70.9L319,71" stroke-width="1.2"/><path d="M184,63L189,62.9L194,62.8L199,62.7L204,62.4L209,61.8L214,60.9L219,59.6L224,57.8L229,55.6L234,53.2L239,50.9L244,49L249,47.9L254,47.8L259,48.7L264,50.5L269,52.7L274,55.1L279,57.4L284,59.3L289,60.7L294,61.6L299,62.3L304,62.6L309,62.8L314,62.9L319,63" stroke-width="1.2"/><path d="M184,94L189,94.1L194,94.2L199,94.4L204,94.8L209,95.5L214,96.6L219,98.3L224,100.5L229,103.2L234,106.2L239,109.1L244,111.4L249,112.8L254,112.9L259,111.8L264,109.6L269,106.8L274,103.8L279,101L284,98.7L289,96.9L294,95.7L299,94.9L304,94.5L309,94.2L314,94.1L319,94" stroke-width="1.2"/><path d="M184,116L189,116.1L194,116.1L199,116.3L204,116.6L209,117.1L214,117.9L219,119L224,120.6L229,122.5L234,124.7L239,126.7L244,128.4L249,129.3L254,129.4L259,128.6L264,127.1L269,125.1L274,123L279,121L284,119.3L289,118.1L294,117.2L299,116.7L304,116.3L309,116.2L314,116.1L319,116" stroke-width="1.2"/><circle cx="252" cy="86" r="18" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M242,80a12,12 0 0 1 20,0" stroke-width="1.8"/><path d="M259,77L259.3,77.3" stroke-width="1.8" stroke="currentColor"/><path d="M263,82L257.1,79L261.4,75.6Z" stroke="none" fill="currentColor"/><path d="M252,86L252,48" stroke-width="3.2" stroke="#E0B400"/><path d="M252,38L256.5,48L247.5,48Z" stroke="none" fill="#E0B400"/><text x="82" y="160" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">even: no force</text><text x="252" y="160" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fast above, slow below</text>
</svg>
<figcaption>Seen from the ball.</figcaption>
</figure>

A spinning ball drags a layer of air round with it, more if it is rough. On one side this layer runs with the passing air, on the other against it. The ball is pushed towards the side of the crowded lines: the **[[Magnus effect|magnus-effect]]**. It makes a football curl round the wall.

```ng-video
id: video-magnus
title: Backspin Basketball Flies Off Dam
youtube: https://www.youtube.com/watch?v=2OSrvzNW9FE
channel: Veritasium
note: Then draw the ball with backspin, the air lines and the force.
```

```ng-explain
id: magnus-check
prompt: A tennis ball flies to the right with topspin (its top moves forward). Where is the air faster relative to the ball, and where does the force point?
lines: 3
answer: Relative to the ball the air streams to the left. The bottom of the ball also moves to the left, so the air is faster below. The pressure is lower below, and the force points down: the ball dives.
```

**In one breath:** Spin crowds the air on one side, and the ball goes there.

## The wing

<figure class="fig" id="wing">
<svg viewBox="0 0 340 166" role="img" aria-label="Air past a wing: the lines crowd above, the wing is pushed up" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M70,96C80,70 130,62 180,74C220,84 250,98 274,108C220,106 130,110 88,108C76,107 68,104 70,96Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><path d="M70,96C80,70 130,62 180,74C220,84 250,98 274,108C220,106 130,110 88,108C76,107 68,104 70,96Z" stroke-width="1.6"/><path d="M16,89C60,87 90,58 140,56S250,86 326,105" stroke-width="1.2"/><path d="M16,75C60,76 90,51 140,49S250,77 326,96" stroke-width="1.2"/><path d="M16,60C60,64 90,43 140,41S250,67 326,87" stroke-width="1.2"/><path d="M16,41C60,50 90,33 140,31S250,54 326,75" stroke-width="1.2"/><path d="M16,114C80,114 200,114 326,124" stroke-width="1.2"/><path d="M16,132C80,132 200,132 326,142" stroke-width="1.2"/><path d="M170,112L170,76" stroke-width="3.4" stroke="#E0B400"/><path d="M170,66L174.5,76L165.5,76Z" stroke="none" fill="#E0B400"/><text x="250" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">faster, P lower</text><text x="236" y="158" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slower, P higher</text>
</svg>
<figcaption>Crowded above, wide below.</figcaption>
</figure>

A wing is shaped and tilted so that the streamlines crowd above it. There the pressure is lower, and the wing is lifted: **[[dynamic lift|dynamic-lift]]**.

$$F=\tfrac12\rho\,(v_\text{up}^2-v_\text{low}^2)\,A$$

An airliner of 3 × 10⁵ kg on 500 m² of wing needs a difference of only 6 kPa, six hundredths of an atmosphere.

<aside class="side-note"><b>Side note:</b> Often you read that the air above must hurry to meet the air below again at the rear edge. It need not, and it does not: it arrives earlier. By the third law you can also say: the wing pushes air down, the air pushes the wing up. Both accounts give the same lift.</aside>

```ng-numerical
id: wing-num
title: Lift on a model
question: In a wind tunnel the air runs at {{a}} m s⁻¹ above and {{b}} m s⁻¹ below a wing of 2.0 m². What is the lift? (Air 1.3 kg m⁻³)
var: a | 60 | 80 | 5
var: b | 40 | 55 | 5
answer: 0.5*1.3*(a^2-b^2)*2/1000
unit: kN
dp: 2
tol: 2
step: $\Delta P=\tfrac12\times1.3\times({{a}}^2-{{b}}^2)={{0.5*1.3*(a^2-b^2):0}}$ Pa
step: × 2.0 m² = **{{0.5*1.3*(a^2-b^2)*2/1000:2}} kN**
```

**In one breath:** Faster above, pressed up from below.

## Friction inside a liquid

<figure class="fig" id="layers">
<svg viewBox="0 0 340 164" role="img" aria-label="Liquid between a fixed and a moving plate: the layers move faster the nearer they are to the moving plate" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="40" y="30" width="180" height="10" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="0.6"/><rect x="40" y="130" width="240" height="10" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="0.6"/><rect x="40" y="40" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="40" y="55" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><rect x="40" y="70" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.18" stroke="none"/><rect x="40" y="85" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.21" stroke="none"/><rect x="40" y="100" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.24" stroke="none"/><rect x="40" y="115" width="240" height="14.4" class="uf" fill="currentColor" fill-opacity="0.27" stroke="none"/><path d="M90,48L173,48" stroke-width="1.8" stroke="currentColor"/><path d="M180,48L173,51.1L173,44.9Z" stroke="none" fill="currentColor"/><path d="M90,63L158,63" stroke-width="1.8" stroke="currentColor"/><path d="M165,63L158,66.2L158,59.9Z" stroke="none" fill="currentColor"/><path d="M90,78L143,78" stroke-width="1.8" stroke="currentColor"/><path d="M150,78L143,81.2L143,74.8Z" stroke="none" fill="currentColor"/><path d="M90,93L128,93" stroke-width="1.8" stroke="currentColor"/><path d="M135,93L128,96.2L128,89.8Z" stroke="none" fill="currentColor"/><path d="M90,108L113,108" stroke-width="1.8" stroke="currentColor"/><path d="M120,108L113,111.2L113,104.8Z" stroke="none" fill="currentColor"/><path d="M90,123L98,123" stroke-width="1.8" stroke="currentColor"/><path d="M105,123L98,126.2L98,119.8Z" stroke="none" fill="currentColor"/><path d="M90,40L90,130" stroke-width="1.2"/><path d="M188,40L90,130" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M224,35L254,35" stroke-width="2.6" stroke="currentColor"/><path d="M262,35L254,38.6L254,31.4Z" stroke="none" fill="currentColor"/><text x="270" y="39" font-size="14" text-anchor="start" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><text x="150" y="22" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">moving plate, area A</text><text x="160" y="156" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fixed plate: this layer stands still</text><path d="M300,40L300,130" stroke-width="1.2"/><path d="M295,40L305,40" stroke-width="1.4"/><path d="M295,130L305,130" stroke-width="1.4"/><text x="310" y="90" font-size="15" text-anchor="start" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">l</text>
</svg>
<figcaption>Layer drags layer.</figcaption>
</figure>

Layers that slide over each other rub. This inner friction is **[[viscosity]]**.

The layer at a plate sticks to it; between the plates the speed rises evenly from 0 to v. In a solid the stress depends on the strain, in a fluid on **how fast the strain grows**: v/l.

:::formula Coefficient of viscosity
$$\eta=\frac{F/A}{v/l}\qquad F=\eta A\frac vl$$

Unit: Pa s (also called poiseuille, Pl). Dimensions [ML⁻¹T⁻¹].
:::

```ng-numerical
id: visc-num
title: Pulling a plate over oil
question: A plate of 0.10 m² lies on a film of oil {{t}} mm thick. A force of {{F}} N keeps it moving at 0.05 m s⁻¹. What is the viscosity?
var: t | 0.2 | 1 | 0.1
var: F | 0.5 | 3 | 0.5
answer: F*t/1000/(0.1*0.05)
unit: Pa s
dp: 3
tol: 2
step: $\eta=\dfrac{Fl}{Av}$, with l = {{t}} × 10⁻³ m
step: **{{F*t/1000/(0.1*0.05):3}} Pa s**
```

**In one breath:** Stress divided by how fast the layers shear.

## Honey in winter, air in summer

<figure class="fig" id="scale">
<svg viewBox="0 0 340 144" role="img" aria-label="Viscosities on a scale of powers of ten: air, water, blood, oil, honey, glycerine" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,96L320,96" stroke-width="1.6"/><path d="M20,91L20,101" stroke-width="1.2"/><text x="20" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0.01</text><path d="M80,91L80,101" stroke-width="1.2"/><text x="80" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0.1</text><path d="M140,91L140,101" stroke-width="1.2"/><text x="140" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M200,91L200,101" stroke-width="1.2"/><text x="200" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M260,91L260,101" stroke-width="1.2"/><text x="260" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">100</text><path d="M320,91L320,101" stroke-width="1.2"/><text x="320" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1000</text><circle cx="35.3" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M35.3,90L35.3,45" stroke-width="0.9" stroke-dasharray="2 3"/><text x="35.3" y="40" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air</text><circle cx="130.7" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M130.7,90L130.7,67" stroke-width="0.9" stroke-dasharray="2 3"/><text x="130.7" y="62" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water, 37 °C</text><circle cx="165.9" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M165.9,90L165.9,45" stroke-width="0.9" stroke-dasharray="2 3"/><text x="165.9" y="40" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">blood, 37 °C</text><circle cx="231.9" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M231.9,90L231.9,67" stroke-width="0.9" stroke-dasharray="2 3"/><text x="231.9" y="62" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">oil, 38 °C</text><circle cx="278.1" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M278.1,90L278.1,45" stroke-width="0.9" stroke-dasharray="2 3"/><text x="278.1" y="40" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">honey</text><circle cx="315.1" cy="96" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><path d="M315.1,90L315.1,25" stroke-width="0.9" stroke-dasharray="2 3"/><text x="280" y="20" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">glycerine, 20 °C</text><text x="170" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">viscosity in mPa s, each step ten times more</text>
</svg>
<figcaption>From air to glycerine: almost 50,000 times.</figcaption>
</figure>

Blood is about four times thicker than water, mainly because of its red cells.

Warm a **liquid**: its molecules get loose more easily, and the viscosity **falls**. Warm a **gas**: its faster molecules carry more push from layer to layer, and the viscosity **rises**.

```ng-mnemonic
id: hot-honey
title: Which way with heat?
trick: Hot **h**oney **h**urries, hot **g**as is **g**lue
meaning: Heat makes a liquid thinner and a gas thicker.
prompt: What does heating do to the viscosity of a liquid and of a gas?
```

```ng-explain
id: oil-check
prompt: Why does a car engine need a different oil in Ladakh than in Chennai?
lines: 2
answer: In the cold, oil becomes thick and hardly reaches the moving parts, so a thin oil is needed. In the heat, a thin oil would be squeezed out from between the parts, so it must be thicker to start with.
```

**In one breath:** Heat: liquids thinner, gases thicker.

## What a needle does to the flow

<figure class="fig" id="profile">
<svg viewBox="0 0 340 156" role="img" aria-label="Speeds in a pipe: zero at the wall, greatest in the middle; the pressure falls along the pipe" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,40L316,40" stroke-width="2.4"/><path d="M24,120L316,120" stroke-width="2.4"/><rect x="24" y="40" width="292" height="80" class="uf" fill="currentColor" fill-opacity="0.18" stroke="none"/><path d="M60,48L85,48" stroke-width="1.4" stroke="currentColor"/><path d="M91,48L85,50.7L85,45.3Z" stroke="none" fill="currentColor"/><path d="M60,56L103,56" stroke-width="1.4" stroke="currentColor"/><path d="M109,56L103,58.7L103,53.3Z" stroke="none" fill="currentColor"/><path d="M60,64L115.8,64" stroke-width="1.4" stroke="currentColor"/><path d="M121.8,64L115.8,66.7L115.8,61.3Z" stroke="none" fill="currentColor"/><path d="M60,72L123.4,72" stroke-width="1.4" stroke="currentColor"/><path d="M129.4,72L123.4,74.7L123.4,69.3Z" stroke="none" fill="currentColor"/><path d="M60,80L126,80" stroke-width="1.4" stroke="currentColor"/><path d="M132,80L126,82.7L126,77.3Z" stroke="none" fill="currentColor"/><path d="M60,88L123.4,88" stroke-width="1.4" stroke="currentColor"/><path d="M129.4,88L123.4,90.7L123.4,85.3Z" stroke="none" fill="currentColor"/><path d="M60,96L115.8,96" stroke-width="1.4" stroke="currentColor"/><path d="M121.8,96L115.8,98.7L115.8,93.3Z" stroke="none" fill="currentColor"/><path d="M60,104L103,104" stroke-width="1.4" stroke="currentColor"/><path d="M109,104L103,106.7L103,101.3Z" stroke="none" fill="currentColor"/><path d="M60,112L85,112" stroke-width="1.4" stroke="currentColor"/><path d="M91,112L85,114.7L85,109.3Z" stroke="none" fill="currentColor"/><path d="M68,40L80.2,44L91,48L100.6,52L109,56L116,60L121.8,64L126.2,68L129.4,72L131.4,76L132,80L131.4,84L129.4,88L126.2,92L121.8,96L116,100L109,104L100.6,108L91,112L80.2,116L68,120" stroke-width="1.2" stroke-dasharray="3 3"/><text x="176" y="84" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">fastest in the middle</text><text x="176" y="60" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">still at the wall</text><path d="M172,56L140,43" stroke-width="0.8"/><text x="24" y="30" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">1</tspan><tspan dy="-3"> high</tspan></text><text x="316" y="30" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan><tspan dy="-3"> lower</tspan></text><path d="M24,134H316V136L24,148Z" fill="#E0B400" stroke="none"/>
</svg>
<figcaption>Gold: pressure, used up along the pipe.</figcaption>
</figure>

At the wall the liquid stands still. To keep a real liquid moving at all, the pressure must **fall along the pipe**. The volume each second through radius r and length l is

$$Q=\frac{\pi\,\Delta P\,r^4}{8\,\eta\,l}$$

<aside class="side-note"><b>Side note:</b> This is Poiseuille’s formula. The reprint does not derive it, but its exercise with the glycerine needs it.</aside>

Look at the **fourth power**: half the radius lets through a sixteenth. So the needle rules an injection far more than the thumb, and a slightly narrower artery makes the heart work much harder.

```ng-numerical
id: needle-num
title: A little narrower
question: The radius of an artery shrinks by {{p}} %. How many per cent of the old flow are left at the same pressure difference?
var: p | 5 | 50 | 5
answer: (1-p/100)^4*100
unit: %
dp: 0
tol: 4
step: r becomes {{1-p/100}} of the old value
step: ${{1-p/100}}^4=$ **{{(1-p/100)^4*100:0}} %**
```

**In one breath:** Friction eats pressure, and radius counts four times.

## Drag on a small ball

A moving ball drags the nearest layer along. The layers rub and hold it back. For a small, slow ball:

:::formula Stokes’ law
$$F=6\pi\eta av$$

a = radius of the ball, v = its speed.
:::

In [[Stokes’ law|stokes-law]] the force **grows with the speed**. Friction between solids does not do that.

```ng-mnemonic
id: six-pies
title: The drag formula
trick: **Six pies, eat a very** small one
meaning: **6 π**, then **η** (say “eat-a”), **a**, **v**.
prompt: Write Stokes’ law.
```

```ng-explain
id: stokes-check
prompt: Check with dimensions that ηav is a force.
lines: 3
answer: η has [ML⁻¹T⁻¹], a has [L], v has [LT⁻¹]. The product is [MLT⁻²], a force. Dimensions cannot tell the 6π.
```

**In one breath:** Thicker, bigger, faster: more drag.

## Terminal velocity

<figure class="fig" id="stokes">
<svg viewBox="0 0 340 172" role="img" aria-label="Forces on a falling ball: only weight and a small upthrust at first, then drag grows with the speed until the forces balance" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="60" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">just let go</text><text x="170" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">faster</text><text x="280" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steady</text><circle cx="60" cy="86" r="20" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.45"/><path d="M60,108L60,154" stroke-width="2.8" stroke="currentColor"/><path d="M60,162L56.4,154L63.6,154Z" stroke="none" fill="currentColor"/><text x="68" y="160" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M52,64L52,60" stroke-width="2" stroke="currentColor"/><path d="M52,52L55.6,60L48.4,60Z" stroke="none" fill="currentColor"/><circle cx="170" cy="86" r="20" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.45"/><path d="M170,108L170,154" stroke-width="2.8" stroke="currentColor"/><path d="M170,162L166.4,154L173.6,154Z" stroke="none" fill="currentColor"/><text x="178" y="160" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M162,64L162,60" stroke-width="2" stroke="currentColor"/><path d="M162,52L165.6,60L158.4,60Z" stroke="none" fill="currentColor"/><path d="M178,64L178,52" stroke-width="2.4" stroke="currentColor"/><path d="M178,44L181.6,52L174.4,52Z" stroke="none" fill="currentColor"/><text x="184" y="50" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">6πηav</text><path d="M204,86L204,102" stroke-width="1.6" stroke="currentColor"/><path d="M204,108L201.3,102L206.7,102Z" stroke="none" fill="currentColor"/><text x="210" y="100" font-size="12" text-anchor="start" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><circle cx="280" cy="86" r="20" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.45"/><path d="M280,108L280,154" stroke-width="2.8" stroke="currentColor"/><path d="M280,162L276.4,154L283.6,154Z" stroke="none" fill="currentColor"/><text x="288" y="160" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M272,64L272,60" stroke-width="2" stroke="currentColor"/><path d="M272,52L275.6,60L268.4,60Z" stroke="none" fill="currentColor"/><path d="M288,64L288,32" stroke-width="2.4" stroke="currentColor"/><path d="M288,24L291.6,32L284.4,32Z" stroke="none" fill="currentColor"/><text x="294" y="30" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">6πηav</text><path d="M314,86L314,114" stroke-width="1.6" stroke="currentColor"/><path d="M314,120L311.3,114L316.7,114Z" stroke="none" fill="currentColor"/><text x="320" y="100" font-size="12" text-anchor="start" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><text x="26" y="52" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">upthrust</text>
</svg>
<figcaption>The drag grows until nothing is left over.</figcaption>
</figure>

A ball falling through oil speeds up, but the drag grows with it, until drag and upthrust together carry the weight. From then on the speed stays: the **[[terminal velocity|terminal-velocity]]**.

$$6\pi\eta av_t+\tfrac43\pi a^3\sigma g=\tfrac43\pi a^3\rho g$$

:::formula Terminal velocity
$$v_t=\frac{2a^2(\rho-\sigma)g}{9\eta}$$

ρ = density of the ball, σ = density of the fluid.
:::

The radius enters as a **square**. If σ is larger than ρ, v is negative: a gas bubble rises.

```ng-graph
id: fall-graph
title: The speed settles
x: time | 0 | 10
y: speed | 0 | 10
curve: with drag | a^2*(1-exp(-x/a^2))
curve: no drag | min(x, 10)
slider: a | radius of the ball | 1 | 3 | 0.1 | 2
note: Units chosen so that every ball starts alike. Double the radius: four times the final speed, reached four times later.
```

```ng-derive
id: derive-terminal
title: Derive the terminal velocity
prompt: A small ball (radius a, density ρ) falls through a liquid (density σ, viscosity η). Derive its terminal velocity.
time: 6
check: Three forces named: weight down, upthrust and drag up | 1
check: At constant speed: $6\pi\eta av_t+\tfrac43\pi a^3\sigma g=\tfrac43\pi a^3\rho g$ | 1
check: $v_t=\dfrac{2a^2(\rho-\sigma)g}{9\eta}$ | 1
```

```ng-numerical
id: vt-num
title: A steel ball in glycerine
question: A steel ball (7800 kg m⁻³) of radius {{a}} mm sinks in glycerine (1260 kg m⁻³, 0.83 Pa s). What is its terminal velocity? (g = 9.8 m s⁻²)
var: a | 0.5 | 2 | 0.1
answer: 2*(a/1000)^2*(7800-1260)*9.8/(9*0.83)*100
unit: cm s⁻¹
dp: 2
tol: 3
step: $v_t=\dfrac{2a^2(\rho-\sigma)g}{9\eta}$, with a = {{a}} × 10⁻³ m
step: **{{2*(a/1000)^2*(7800-1260)*9.8/(9*0.83)*100:2}} cm s⁻¹**
```

**In one breath:** When drag plus upthrust equals weight, the speed stays.

## Why clouds do not fall

Put in a cloud droplet with a radius of 0.01 mm (air: η = 1.8 × 10⁻⁵ Pa s):

$$v_t\approx1.2\ \text{cm s}^{-1}$$

A cloud does fall, but so slowly that the faintest rising air carries it. A droplet ten times wider falls a hundred times faster: drizzle.

<aside class="side-note"><b>Side note:</b> A tube of blood left standing uses the same law. Single red cells sink very slowly. If they stick together in rolls, as they do in many inflammations, the rolls sink much faster. Laboratories measure this as the <i>sedimentation rate</i>.</aside>

```ng-explain
id: cloud-check
prompt: Eight equal droplets, each falling at v, join to make one. How fast does the large drop fall?
lines: 3
answer: Eight times the volume means twice the radius. The terminal velocity goes with the square of the radius, so it falls at 4v.
```

**In one breath:** Speed goes with radius squared, so mist floats and rain falls.

## The skin of a liquid

<figure class="fig" id="skin">
<svg viewBox="0 0 340 180" role="img" aria-label="A molecule inside the liquid is attracted from all sides, one at the surface only sideways and downwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="50" width="300" height="122" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M20,50L320,50" stroke-width="1.6"/><circle cx="32" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="53" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="74" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="95" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="116" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="137" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="158" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="179" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="200" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="221" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="242" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="263" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="284" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="305" cy="60" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="42" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="63" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="84" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="105" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="126" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="147" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="168" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="189" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="210" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="231" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="252" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="273" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="294" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="315" cy="83" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="32" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="53" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="74" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="95" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="116" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="137" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="158" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="179" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="200" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="221" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="242" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="263" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="284" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="305" cy="106" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="42" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="63" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="84" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="105" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="126" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="147" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="168" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="189" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="210" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="231" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="252" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="273" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="294" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="315" cy="129" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="32" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="53" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="74" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="95" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="116" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="137" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="158" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="179" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="200" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="221" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="242" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="263" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="284" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="305" cy="152" r="7" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="116" cy="106" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.95"/><path d="M125,106L134,106" stroke-width="1.8" stroke="currentColor"/><path d="M140,106L134,108.7L134,103.3Z" stroke="none" fill="currentColor"/><path d="M120.5,113.8L125,121.6" stroke-width="1.8" stroke="currentColor"/><path d="M128,126.8L122.7,122.9L127.3,120.2Z" stroke="none" fill="currentColor"/><path d="M111.5,113.8L107,121.6" stroke-width="1.8" stroke="currentColor"/><path d="M104,126.8L104.7,120.2L109.3,122.9Z" stroke="none" fill="currentColor"/><path d="M107,106L98,106" stroke-width="1.8" stroke="currentColor"/><path d="M92,106L98,103.3L98,108.7Z" stroke="none" fill="currentColor"/><path d="M111.5,98.2L107,90.4" stroke-width="1.8" stroke="currentColor"/><path d="M104,85.2L109.3,89.1L104.7,91.8Z" stroke="none" fill="currentColor"/><path d="M120.5,98.2L125,90.4" stroke-width="1.8" stroke="currentColor"/><path d="M128,85.2L127.3,91.8L122.7,89.1Z" stroke="none" fill="currentColor"/><circle cx="242" cy="60" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.95"/><path d="M251,60L260,60" stroke-width="1.8" stroke="currentColor"/><path d="M266,60L260,62.7L260,57.3Z" stroke="none" fill="currentColor"/><path d="M248.4,66.4L254.7,72.7" stroke-width="1.8" stroke="currentColor"/><path d="M259,77L252.8,74.6L256.6,70.8Z" stroke="none" fill="currentColor"/><path d="M242,69L242,78" stroke-width="1.8" stroke="currentColor"/><path d="M242,84L239.3,78L244.7,78Z" stroke="none" fill="currentColor"/><path d="M235.6,66.4L229.3,72.7" stroke-width="1.8" stroke="currentColor"/><path d="M225,77L227.4,70.8L231.2,74.6Z" stroke="none" fill="currentColor"/><path d="M233,60L224,60" stroke-width="1.8" stroke="currentColor"/><path d="M218,60L224,57.3L224,62.7Z" stroke="none" fill="currentColor"/><path d="M242,86L242,114" stroke-width="3" stroke="#E0B400"/><path d="M242,122L238.4,114L245.6,114Z" stroke="none" fill="#E0B400"/><text x="116" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">inside: pulled all round</text><text x="250" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">surface: no one above</text>
</svg>
<figcaption>At the surface half the neighbours are missing.</figcaption>
</figure>

A molecule at the surface has neighbours only beside and below. It is bound less firmly than one inside, so it has **more energy**. The extra energy per square metre is the **[[surface energy|surface-energy]]**.

The liquid saves where it can and takes the **smallest surface** possible. That is why small drops are round.

```ng-explain
id: skin-check
prompt: Eight small drops of mercury run together into one. Does the surface grow or shrink, and what happens to the energy?
lines: 3
answer: The volume stays, the radius doubles. The surface was 8 × 4πr² and becomes 4π(2r)² = 4 × 4πr²: half. The surface energy that is set free warms the drop a little.
```

**In one breath:** Surface costs energy, so liquids keep it small.

## Surface tension

<figure class="fig" id="film">
<svg viewBox="0 0 340 178" role="img" aria-label="A soap film on a frame with a sliding bar; a force F holds the bar against the pull of the film" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,30H270M60,140H270M60,30V140" stroke-width="2.4"/><rect x="61" y="31" width="139" height="108" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M200,22L200,148" stroke-width="4"/><rect x="201" y="31" width="34" height="108" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M235,22L235,148" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M204,84L254,84" stroke-width="2.6" stroke="currentColor"/><path d="M262,84L254,87.6L254,80.4Z" stroke="none" fill="currentColor"/><text x="268" y="88" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="217" y="170" font-size="14" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">d</text><path d="M200,154L235,154" stroke-width="1.2"/><path d="M44,30L44,140" stroke-width="1.2"/><path d="M39,30L49,30" stroke-width="1.4"/><path d="M39,140L49,140" stroke-width="1.4"/><text x="34" y="90" font-size="15" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">l</text><path d="M196,46L179,46" stroke-width="1.8" stroke="#E0B400"/><path d="M172,46L179,42.9L179,49.1Z" stroke="none" fill="#E0B400"/><path d="M196,66L179,66" stroke-width="1.8" stroke="#E0B400"/><path d="M172,66L179,62.9L179,69.2Z" stroke="none" fill="#E0B400"/><path d="M196,104L179,104" stroke-width="1.8" stroke="#E0B400"/><path d="M172,104L179,100.8L179,107.2Z" stroke="none" fill="#E0B400"/><path d="M196,124L179,124" stroke-width="1.8" stroke="#E0B400"/><path d="M172,124L179,120.8L179,127.2Z" stroke="none" fill="#E0B400"/><text x="118" y="90" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">soap film</text>
</svg>
<figcaption>Gold: the pull of the skin.</figcaption>
</figure>

Moving the bar of a soap film by d costs the work Fd and makes new surface on **both** faces, 2ld:

$$Fd=S\times2ld$$

:::formula Surface tension
$$S=\frac F{2l}$$

Force per metre of edge, or energy per square metre: 1 N m⁻¹ = 1 J m⁻².
:::

**[[Surface tension|surface-tension]]** acts along the surface, not into the liquid. Water at 20 °C has 0.073 N m⁻¹, mercury six times as much. Heat lowers it, and soap to about a third.

<aside class="side-note"><b>Side note:</b> Unlike rubber, the film pulls no harder when it is stretched: new molecules simply come up from inside.</aside>

```ng-numerical
id: film-num
title: A film that carries a weight
question: A slider {{l}} cm long on a wire frame is held by a soap film with S = 0.025 N m⁻¹. What weight can the film carry?
var: l | 10 | 40 | 5
answer: 0.025*2*l/100*1000
unit: mN
dp: 1
tol: 2
step: Two faces: $F=2Sl$
step: $2\times0.025\times{{l/100}}=$ **{{0.025*2*l/100*1000:1}} mN**
```

**In one breath:** Pull per metre of edge, and a film has two faces.

## Wet or not wet?

<figure class="fig" id="contact">
<svg viewBox="0 0 340 156" role="img" aria-label="A flat drop on glass with an acute angle of contact and a round drop on a lotus leaf with an obtuse angle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="86" y="16" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water on glass</text><text x="254" y="16" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water on a lotus leaf</text><path d="M20,120L152,120" stroke-width="1.8"/><path d="M26,120L21,126" stroke-width="1"/><path d="M36,120L31,126" stroke-width="1"/><path d="M46,120L41,126" stroke-width="1"/><path d="M56,120L51,126" stroke-width="1"/><path d="M66,120L61,126" stroke-width="1"/><path d="M76,120L71,126" stroke-width="1"/><path d="M86,120L81,126" stroke-width="1"/><path d="M96,120L91,126" stroke-width="1"/><path d="M106,120L101,126" stroke-width="1"/><path d="M116,120L111,126" stroke-width="1"/><path d="M126,120L121,126" stroke-width="1"/><path d="M136,120L131,126" stroke-width="1"/><path d="M146,120L141,126" stroke-width="1"/><path d="M36,120Q86,70 136,120Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M36,120Q86,70 136,120" stroke-width="1.8"/><path d="M36,120L84,72" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M58,120A22,22 0 0 0 51.6,104.4" stroke-width="2.6" stroke="#E0B400"/><text x="66" y="114" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><path d="M188,120L320,120" stroke-width="1.8"/><path d="M194,120L189,126" stroke-width="1"/><path d="M204,120L199,126" stroke-width="1"/><path d="M214,120L209,126" stroke-width="1"/><path d="M224,120L219,126" stroke-width="1"/><path d="M234,120L229,126" stroke-width="1"/><path d="M244,120L239,126" stroke-width="1"/><path d="M254,120L249,126" stroke-width="1"/><path d="M264,120L259,126" stroke-width="1"/><path d="M274,120L269,126" stroke-width="1"/><path d="M284,120L279,126" stroke-width="1"/><path d="M294,120L289,126" stroke-width="1"/><path d="M304,120L299,126" stroke-width="1"/><path d="M314,120L309,126" stroke-width="1"/><path d="M234.7,120A34,34 0 1 1 273.3,120Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M234.7,120A34,34 0 1 1 273.3,120" stroke-width="1.8"/><path d="M234.7,120L191.9,90.5" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M250.7,120A16,16 0 0 0 221.5,110.9" stroke-width="2.6" stroke="#E0B400"/><text x="254.7" y="106" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="86" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">acute: it wets</text><text x="254" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">obtuse: it rolls off</text>
</svg>
<figcaption>θ is measured inside the liquid.</figcaption>
</figure>

Where a liquid meets a wall, its own molecules and the wall compete. The **[[angle of contact|angle-of-contact]]** θ shows who wins.

- **Acute:** the wall wins, the liquid wets. Water on clean glass.
- **Obtuse:** the liquid holds together. Water on wax, mercury on glass.

Along the edge three tensions balance:

$$S_\text{la}\cos\theta+S_\text{sl}=S_\text{sa}$$

[[Detergents|detergent]] make θ small, so water creeps into the cloth. Raincoats are treated to make it large.

<aside class="side-note"><b>Side note:</b> The book compares S<sub>sl</sub> with S<sub>la</sub> to decide between acute and obtuse. From the equation above it is S<sub>sa</sub> that matters: obtuse if S<sub>sl</sub> is larger than S<sub>sa</sub>.</aside>

```ng-draw
id: draw-contact
title: Draw the two drops
svg: ref: notes#contact
time: 4
```

```ng-fill
id: contact-fill
title: Acute or obtuse?
cols: Pair | Angle of contact
row: water, clean glass | [[acute, near 0°]]
row: mercury, glass | [[obtuse, about 140°]]
row: water, duck feathers | [[obtuse]]
row: water with detergent, cloth | [[acute, small]]
```

**In one breath:** Acute wets, obtuse beads.

## Inside a drop it presses harder

<figure class="fig" id="bubbles">
<svg viewBox="0 0 340 152" role="img" aria-label="A drop and an air bubble in water have one surface, a soap bubble has two" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="60" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">drop</text><text x="164" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air bubble in water</text><text x="290" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><circle cx="60" cy="80" r="34" stroke-width="2" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="60" y="84" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+ 2S/r</text><rect x="118" y="34" width="92" height="92" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><circle cx="164" cy="80" r="34" stroke-width="2" fill="var(--surface, #fff)"/><text x="164" y="84" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+ 2S/r</text><text x="280" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">soap bubble</text><circle cx="280" cy="80" r="38" stroke-width="2"/><circle cx="280" cy="80" r="33" stroke-width="2"/><text x="280" y="84" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+ 4S/r</text><text x="60" y="144" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one surface</text><text x="164" y="144" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one surface</text><text x="280" y="144" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">two surfaces</text>
</svg>
<figcaption>How much higher the pressure is inside.</figcaption>
</figure>

The skin squeezes a drop, so the pressure inside is higher. Let the radius grow by a tiny Δr. The pressure does the work, the surface takes it:

$$\Delta P\times4\pi r^2\,\Delta r=S\times8\pi r\,\Delta r$$

:::formula Excess pressure
$$\Delta P=\frac{2S}r\quad\text{drop or air bubble}$$

$$\Delta P=\frac{4S}r\qquad\text{soap bubble}$$
:::

A soap bubble has an outer and an inner surface, so everything counts twice.

```ng-mnemonic
id: two-four
title: Two or four?
trick: One skin, **two** S. Two skins, **four** S.
meaning: Drop or air bubble in water: 2S/r. Soap bubble in air: 4S/r.
prompt: Excess pressure in a drop, and in a soap bubble?
```

```ng-derive
id: derive-excess
title: Derive the excess pressure
prompt: Derive the excess pressure inside a liquid drop of radius r. What changes for a soap bubble?
time: 5
check: New surface: $4\pi(r+\Delta r)^2-4\pi r^2\approx8\pi r\,\Delta r$, energy $8\pi r\,\Delta r\,S$ | 1
check: Work of the pressure: $\Delta P\times4\pi r^2\,\Delta r$; equate: $\Delta P=2S/r$ | 1
check: Soap bubble: two surfaces, twice the energy: $4S/r$ | 1
```

```ng-numerical
id: excess-num
title: Pressure in a soap bubble
question: What is the excess pressure in a soap bubble of radius {{r}} mm? (S = 0.025 N m⁻¹)
var: r | 2 | 20 | 1
answer: 4*0.025/(r/1000)
unit: Pa
dp: 1
tol: 2
step: Two surfaces: $\Delta P=\dfrac{4S}r=\dfrac{4\times0.025}{ {{r/1000}} }$
step: **{{4*0.025/(r/1000):1}} Pa**
```

**In one breath:** Smaller radius, higher pressure inside.

## The small one feeds the large one

<figure class="fig" id="twobubbles">
<svg viewBox="0 0 340 150" role="img" aria-label="A small and a large soap bubble joined by a tube with a valve" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="70" cy="80" r="26" stroke-width="2"/><circle cx="250" cy="80" r="56" stroke-width="2"/><path d="M96,76L195,76" stroke-width="1.6"/><path d="M96,84L195,84" stroke-width="1.6"/><rect x="140" y="68" width="10" height="24" rx="2" stroke-width="1.4" fill="currentColor" fill-opacity="0.7"/><text x="70" y="84" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P high</text><text x="250" y="84" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P lower</text><path d="M104,56L178,56" stroke-width="2.4" stroke="#E0B400"/><path d="M186,56L178,59.6L178,52.4Z" stroke="none" fill="#E0B400"/><text x="145" y="44" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which way?</text>
</svg>
<figcaption>Now open the valve.</figcaption>
</figure>

In the small bubble the pressure is **higher**, so its air flows into the large one. It shrinks, its pressure rises still more, and it vanishes.

Your lungs hold hundreds of millions of tiny [[alveoli|alveolus]], all lined with liquid. The small ones do not empty into the large ones, because their cells make a [[surfactant]], which lowers S most where the bubble is smallest. Babies born very early lack it and are given some.

```ng-numerical
id: lung-num
title: One alveolus
question: An alveolus is taken as an air bubble in liquid with a radius of 0.10 mm. What is the excess pressure if S = {{s}} × 10⁻³ N m⁻¹?
var: s | 5 | 70 | 5
answer: 2*s/1000/0.0001
unit: Pa
dp: 0
tol: 2
step: One surface: $\Delta P=\dfrac{2S}r$
step: **{{2*s/1000/0.0001:0}} Pa** (plain water, 70: 1400 Pa)
```

**In one breath:** High pressure in the small one, so the large one grows.

## Up the narrow tube

<figure class="fig" id="capillary">
<svg viewBox="0 0 340 180" role="img" aria-label="Three glass tubes in water: the narrower the tube, the higher the water stands" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,60V170H320V60" stroke-width="2"/><rect x="21" y="110" width="298" height="59" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M20,110L320,110" stroke-width="1"/><rect x="51.0" y="110" width="18" height="36" class="uf" fill="currentColor" fill-opacity="0" stroke="none"/><path d="M51.0,148V86Q60,102.2 69.0,86V148Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M51,16L51,148" stroke-width="1.6"/><path d="M69,16L69,148" stroke-width="1.6"/><rect x="115.0" y="110" width="10" height="36" class="uf" fill="currentColor" fill-opacity="0" stroke="none"/><path d="M115.0,148V66Q120,75.0 125.0,66V148Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M115,16L115,148" stroke-width="1.6"/><path d="M125,16L125,148" stroke-width="1.6"/><rect x="173.5" y="110" width="5" height="36" class="uf" fill="currentColor" fill-opacity="0" stroke="none"/><path d="M173.5,148V30Q176,34.5 178.5,30V148Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M173.5,16L173.5,148" stroke-width="1.6"/><path d="M178.5,16L178.5,148" stroke-width="1.6"/><path d="M192,32L192,110" stroke-width="3.2" stroke="#E0B400"/><path d="M186,32L198,32" stroke-width="1.4"/><text x="201" y="74" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h</text><text x="270" y="166" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><text x="262" y="60" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">narrower tube,</text><text x="262" y="75" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">higher water</text>
</svg>
<figcaption>Highest in the narrowest.</figcaption>
</figure>

In a thin glass tube the water surface is hollow, with the radius r = a/cos θ. Just below it the pressure is **lower** than in the air, by 2S/r. So the outside air pushes water up until the column makes good the difference.

<figure class="fig" id="meniscus">
<svg viewBox="0 0 340 198" role="img" aria-label="The curved surface in a narrow glass tube, with angle of contact and tube radius a" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,10V190M230,10V190" stroke-width="2.2"/><path d="M110,60Q170,136 230,60V190H110Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M110,60Q170,136 230,60" stroke-width="1.8"/><path d="M110,60L146,104" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M110,88A28,28 0 0 0 127,82" stroke-width="2.4" stroke="#E0B400"/><text x="124" y="104" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="170" y="40" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">a</tspan><tspan dy="-3"> above</tspan></text><text x="170" y="130" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">lower just below</text><text x="170" y="146" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">by 2S/r</text><path d="M110,176L230,176" stroke-width="1.2"/><path d="M170,170L170,182" stroke-width="1.2"/><text x="200" y="170" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><path d="M98,64L98,38" stroke-width="2.4" stroke="currentColor"/><path d="M98,30L101.6,38L94.4,38Z" stroke="none" fill="currentColor"/><text x="92" y="46" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">S</text><path d="M242,64L242,38" stroke-width="2.4" stroke="currentColor"/><path d="M242,30L245.6,38L238.4,38Z" stroke="none" fill="currentColor"/><text x="248" y="46" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>The surface hangs on the wall all round.</figcaption>
</figure>

$$h\rho g=\frac{2S\cos\theta}a$$

:::formula Capillary rise
$$h=\frac{2S\cos\theta}{a\rho g}$$

a = radius of the tube. Clean glass and water: cos θ ≈ 1.
:::

With a = 0.5 mm the **[[capillary rise|capillary-rise]]** is 3 cm.

```ng-video
id: video-capillary
title: Capillary rise | Mechanical properties of Solids | Grade 11 | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=LNJIiExDP1g
channel: Khan Academy India - English
note: Then derive the formula again from the pressure just below the curved surface.
```

```ng-derive
id: derive-capillary
title: Derive the capillary rise
prompt: Derive the height to which a liquid rises in a capillary tube of radius a.
time: 6
check: Figure with hollow surface, θ, a and h; $r=a/\cos\theta$ | 1
check: Pressure below the surface is lower by $\dfrac{2S}r=\dfrac{2S\cos\theta}a$ | 1
check: Equal pressures at the outer level: $h\rho g=\dfrac{2S\cos\theta}a$, so h follows | 1
```

```ng-graph
id: rise-graph
title: The thinner, the higher
x: radius of the tube (mm) | 0.05 | 1
y: rise (cm) | 0 | 15
curve: rise | min(15, 2*S*c/1000/(x/1000*1000*9.8)*100)
slider: S | S (10⁻³ N m⁻¹) | 20 | 75 | 1 | 73
slider: c | cos θ | 0 | 1 | 0.05 | 1
preset: clean water | S=73, c=1
preset: soap water | S=25, c=1
note: A product that stays the same: rise × radius. Soap wets better, yet the water stands lower.
```

```ng-numerical
id: rise-num
title: Water in a thin tube
question: How high does water rise in a clean glass tube of diameter {{d}} mm? (S = 0.073 N m⁻¹, θ = 0°, g = 9.8 m s⁻²)
var: d | 0.2 | 2 | 0.2
answer: 2*0.073/(d/2000*1000*9.8)*100
unit: cm
dp: 1
tol: 3
step: Radius a = {{d/2}} mm
step: $h=\dfrac{2S}{a\rho g}=$ **{{2*0.073/(d/2000*1000*9.8)*100:1}} cm**
```

**In one breath:** Lower pressure under the hollow surface lifts the column.

## Mercury goes down

<figure class="fig" id="updown">
<svg viewBox="0 0 340 186" role="img" aria-label="In a glass tube water rises with a hollow surface, mercury sinks with a bulging one" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="86" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water</text><text x="254" y="16" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mercury</text><rect x="24" y="90" width="124" height="70" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M24,90L148,90" stroke-width="1.4"/><rect x="77" y="42" width="18" height="104" fill="var(--surface, #fff)" stroke="none"/><path d="M77,56Q86,70 95,56V146H77Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M77,56Q86,70 95,56" stroke-width="1.6"/><path d="M77,28L77,146" stroke-width="1.8"/><path d="M95,28L95,146" stroke-width="1.8"/><rect x="192" y="90" width="124" height="70" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><path d="M192,90L316,90" stroke-width="1.4"/><rect x="245" y="76" width="18" height="70" fill="var(--surface, #fff)" stroke="none"/><path d="M245,122Q254,108 263,122V146H245Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><path d="M245,122Q254,108 263,122" stroke-width="1.6"/><path d="M245,28L245,146" stroke-width="1.8"/><path d="M263,28L263,146" stroke-width="1.8"/><text x="86" y="178" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">acute angle: up</text><text x="254" y="178" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">obtuse angle: down</text>
</svg>
<figcaption>Hollow and up, bulging and down.</figcaption>
</figure>

For mercury in glass θ is obtuse, so cos θ is negative and h too: the mercury stands **lower** in the tube, and its surface bulges.

Capillaries are everywhere: in a towel, a wick, soil, or the test strip that draws in a drop of blood.

<aside class="side-note"><b>Side note:</b> And trees? In a wood vessel of radius 0.01 mm water would climb about 1.5 m. That does not reach the top of a tree. The rest is done by the pull of the leaves as they lose water.</aside>

```ng-explain
id: short-check
prompt: Water would rise 6 cm in a tube, but only 4 cm of the tube stand out of the water. Does it overflow?
lines: 3
answer: No. At the rim the surface becomes flatter (its radius grows) until 2S/r fits the 4 cm. A steady fountain would give work for nothing.
```

**In one breath:** Acute climbs, obtuse sinks.

## Which law, when?

```ng-fill
id: which-fill
title: Where does the pressure difference come from?
cols: Situation | Pressure difference
row: deeper in a liquid at rest | [[hρg]]
row: two pistons, one oil | [[none: the same P]]
row: faster in a level pipe | [[½ρ(v₂² − v₁²)]]
row: along a pipe with friction | [[grows with η, l and Q]]
row: across a drop or an air bubble | [[2S/r]]
row: across a soap bubble | [[4S/r]]
```

**In one breath:** Depth, speed, friction, curved skin: four reasons for a difference.

## The six puzzles, answered

1. **The dams.** The same. Only the depth counts: **hρg**.
2. **The straw.** At most **10.3 m**, and only with a perfect vacuum in your mouth. The air does the pushing.
3. **The sheets.** They **come together**: less pressure in the moving air between them.
4. **The artery.** **Lower.** The blood was speeded up on the way in.
5. **The droplets.** **Four times** as fast: v goes with a².
6. **The bubbles.** **The large one grows.** The pressure 4S/r is higher in the small one.

```ng-explain
id: six-again
prompt: Take your page of guesses. Under each one write the answer with the one formula or word that decides it.
lines: 6
answer: 1 hρg · 2 Pₐ/ρg · 3 Bernoulli · 4 Av and ½ρv² · 5 a² · 6 4S/r.
```

**In one breath:** What is the pressure here, and why is it different there: every answer began with that.
