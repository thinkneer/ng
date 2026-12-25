# Ch 6 · Electromagnetic Induction

If a current makes a magnetic field, can a magnetic field make a current? Around 1830 Faraday in England and Henry in America showed that it can, but only while something is **changing**. That discovery, [[electromagnetic induction|electromagnetic-induction]], runs every power station, transformer and induction cooker. One question runs through the chapter: *what is changing, and how fast?*

*Read beside the book:* [NCERT Physics Part I, Chapter 6](https://ncert.nic.in/textbook.php?leph1=6-8). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Magnetic flux idea** (Ch 1, electric flux): $\phi=BA\cos\theta$ works the same way.
- **Force on a moving charge and a current** (Ch 4): $qvB$ and $IlB$.
- **Field inside a solenoid** (Ch 4): $B=\mu_0nI$.
- **Differentiation of $\sin$ and $\cos$** (Class 11 Maths).
:::

## Three experiments, one pattern

*NCERT 6.1, 6.2 · Figures 6.1–6.3 · Example 6.1 · Points to Ponder 1*

Join a coil to a [[galvanometer]] and nothing else. There is no battery, so no current is expected. Now try three things.

```ng-figure
id: ch06-experiments
title: Three experiments with one coil
svg:
<svg viewBox="0 0 340 344" role="img" aria-label="Three experiments: a magnet moved towards a coil, a coil with a current moved towards it, and a key pressed beside it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="210" cy="62" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="224" cy="62" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="238" cy="62" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="252" cy="62" rx="7" ry="26" class="u" stroke-width="2"/><path d="M210,88V100H305V75M305,49V24H252V36"/><circle cx="305" cy="62" r="13"/><path d="M40,50H130V74H40ZM85,50V74" stroke-width="2"/><path d="M140,62L178,62" stroke="#E0B400" stroke-width="2.6"/><path d="M186,62L178,65.6L178,58.4Z" stroke="none" fill="#E0B400"/><ellipse cx="210" cy="176" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="224" cy="176" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="238" cy="176" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="252" cy="176" rx="7" ry="26" class="u" stroke-width="2"/><path d="M210,202V214H305V189M305,163V138H252V150"/><circle cx="305" cy="176" r="13"/><ellipse cx="88" cy="176" rx="7" ry="26"  stroke-width="2"/><ellipse cx="102" cy="176" rx="7" ry="26"  stroke-width="2"/><ellipse cx="116" cy="176" rx="7" ry="26"  stroke-width="2"/><ellipse cx="130" cy="176" rx="7" ry="26"  stroke-width="2"/><path d="M88,202V214H30V181M30,171V138H130V150"/><path d="M19,171H41"/><path d="M24,181H36" stroke-width="3.2"/><path d="M146,176L182,176" stroke="#E0B400" stroke-width="2.6"/><path d="M190,176L182,179.6L182,172.4Z" stroke="none" fill="#E0B400"/><ellipse cx="210" cy="290" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="224" cy="290" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="238" cy="290" rx="7" ry="26" class="u" stroke-width="2"/><ellipse cx="252" cy="290" rx="7" ry="26" class="u" stroke-width="2"/><path d="M210,316V328H305V303M305,277V252H252V264"/><circle cx="305" cy="290" r="13"/><ellipse cx="88" cy="290" rx="7" ry="26"  stroke-width="2"/><ellipse cx="102" cy="290" rx="7" ry="26"  stroke-width="2"/><ellipse cx="116" cy="290" rx="7" ry="26"  stroke-width="2"/><ellipse cx="130" cy="290" rx="7" ry="26"  stroke-width="2"/><path d="M88,316V328H30V295M30,285V252H52M78,252H130V264"/><path d="M54,252L74,264" stroke="#E0B400" stroke-width="2.6"/><circle cx="53" cy="252" r="2.4" fill="currentColor" stroke="none"/><circle cx="77" cy="252" r="2.4" fill="currentColor" stroke="none"/><path d="M19,285H41"/><path d="M24,295H36" stroke-width="3.2"/><g fill="currentColor" stroke="none"><text x="305" y="66.5" text-anchor="middle" font-weight="bold">G</text><text x="12" y="15" text-anchor="start" font-weight="bold">1 · a magnet moves</text><text x="62" y="67" text-anchor="middle" font-weight="bold">S</text><text x="108" y="67" text-anchor="middle" font-weight="bold">N</text><text x="305" y="180.5" text-anchor="middle" font-weight="bold">G</text><text x="12" y="129" text-anchor="start" font-weight="bold">2 · a coil with a current moves</text><text x="305" y="294.5" text-anchor="middle" font-weight="bold">G</text><text x="12" y="243" text-anchor="start" font-weight="bold">3 · nothing moves: a key is pressed</text></g></svg>
caption: The coloured coil has no battery. Its needle moves in all three, but only while something is changing.
part: 85, 90 | Magnet | Only its motion matters. A magnet at rest gives nothing.
part: 231, 62 | Test coil | No battery here: the current is induced.
part: 109, 200 | Coil with a steady current | Acts like the magnet: it must move.
part: 62, 282 | Key | Pressing or releasing it changes the current, so the field changes.
```

- **Move a magnet** towards the coil: the needle kicks. Hold it still: nothing. Pull it back: a kick the other way. Faster gives more. Moving the coil instead of the magnet does the same.
- **Move a coil carrying a steady current** instead of the magnet: the same result.
- **Move nothing at all.** Press the key: one short kick. Hold it down: nothing. Release it: a kick the other way. An iron rod through both coils makes the kicks far bigger.

<aside class="discovery discovery--story" id="story-faraday"><span class="discovery__kicker">True story · London, 1805 to 1831</span><b class="discovery__title">The bookbinder's boy who made current from magnets</b>
<svg class="story__strip" viewBox="0 0 360 144" role="img" aria-label="Three panels: a boy reading beside a stack of books; bound lecture notes sent to Humphry Davy; an iron ring with two coils and a galvanometer needle" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(4,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><circle cx="36" cy="34" r="9"/><path d="M36,43 V70 M36,70 L28,96 M36,70 L44,96"/><path d="M25,60 L36,50 L48,58"/><path d="M44,40 h16 v-6 h-16 Z" stroke-width="1.5"/><path d="M70,90 h34 M72,90 v-10 h30 v10 M74,80 v-10 h28 v10 M70,70 v-10 h30 v10" class="u"/></g><text x="60.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A bookbinder's</text><text x="60.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">boy reads</text><g transform="translate(123,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M16,28 h36 v52 h-36 Z" fill="#E0B400" stroke="currentColor"/><path d="M22,40 h24 M22,48 h24 M22,56 h18"/><path d="M58,54 H78 M72,48 L78,54 L72,60"/><circle cx="94" cy="46" r="7"/><path d="M94,54 V75 M94,75 L88,96 M94,75 L100,96"/><path d="M85,70 L94,59 L103,70"/><text x="94" y="22" font-size="10" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Davy</text></g><text x="179.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1812: his notes</text><text x="179.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">win him a job</text><g transform="translate(242,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><circle cx="40" cy="54" r="24" stroke-width="5"/><path d="M14,46 q6,4 0,8 q6,4 0,8 M66,46 q-6,4 0,8 q-6,4 0,8" class="u"/><path d="M66,50 H80 V36 M66,62 H86"/><circle cx="92" cy="34" r="14"/><path d="M92,34 L100,24" stroke="#E0B400" stroke-width="3"/></g><text x="298.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">29 Aug 1831:</text><text x="298.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">the needle kicks</text></svg>
<p>Michael Faraday, a blacksmith's son, left school early and at about 14 was apprenticed to a London bookbinder. He read the science books he bound and did small experiments in the back room. In 1812 a customer gave him tickets to Humphry Davy's lectures at the Royal Institution. Faraday wrote up careful notes, bound them into a book and sent them to Davy, asking for any work in science. In 1813 Davy took him on as a laboratory assistant.</p>
<p>On 29 August 1831 Faraday wound two coils of wire on an iron ring. When he connected a battery to one coil, the needle of a galvanometer on the other coil kicked, then fell back to zero; when he disconnected it, the needle kicked the other way. A steady current did nothing. Within weeks he was making current by pushing a magnet into a coil.</p>
<p class="story__myth"><b>Myth check:</b> The story that he told a prime minister "one day, sir, you may tax it" appears only decades after his death, with no record from the time. Enjoy it as a legend, not as history.</p>
<p class="discovery__why"><b>Why it matters here:</b> The kick only when the current changed is the whole of this chapter: an emf appears only while the magnetic flux is changing.</p></aside>

So motion is not the cause. The third experiment has none. What all three share is that the magnetic field *through* the coil is changing.

```ng-fill
id: kick-or-not
title: Does the needle move?
cols: What you do | Needle
row: A strong magnet rests inside the coil | [[stays at zero]]
row: Coil and magnet move together, same velocity | [[stays at zero]]
row: The key of the second coil is held down | [[stays at zero]]
row: The key is released | [[one short kick]]
row: The coil moves, the magnet is still | [[deflects while it moves]]
```

**In one breath:** A current appears in a closed coil only while the magnetic field through it is changing, by motion or by switching a nearby current; steady means nothing.

## Magnetic flux

*NCERT 6.3 · Figures 6.4, 6.5*

To say "the field through the coil" in numbers we use **[[magnetic flux|magnetic-flux]]**, defined just like electric flux in Chapter 1.

:::formula Magnetic flux
$\Phi_B=\vec B\cdot\vec A=BA\cos\theta$ ($\theta$ = angle between $\vec B$ and the normal to the area)

Unit: [[weber]], 1 Wb = 1 T m²; flux is a scalar
:::

```ng-figure
id: ch06-flux
title: Flux depends on the tilt
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="A loop seen from the side at three angles in the same field: it catches all, half or none of the field lines" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,33L100,33" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M106,33L100,35.7L100,30.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M14,43L100,43" class="u" stroke-width="1.8"/><path d="M106,43L100,45.7L100,40.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,53L100,53" class="u" stroke-width="1.8"/><path d="M106,53L100,55.7L100,50.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,63L100,63" class="u" stroke-width="1.8"/><path d="M106,63L100,65.7L100,60.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,73L100,73" class="u" stroke-width="1.8"/><path d="M106,73L100,75.7L100,70.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,83L100,83" class="u" stroke-width="1.8"/><path d="M106,83L100,85.7L100,80.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,93L100,93" class="u" stroke-width="1.8"/><path d="M106,93L100,95.7L100,90.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,103L100,103" class="u" stroke-width="1.8"/><path d="M106,103L100,105.7L100,100.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,113L100,113" class="u" stroke-width="1.8"/><path d="M106,113L100,115.7L100,110.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M14,123L100,123" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M106,123L100,125.7L100,120.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M60,38L60,118" stroke-width="4"/><path d="M60,78L92,78" stroke="#E0B400" stroke-width="2.6"/><path d="M100,78L92,81.6L92,74.4Z" stroke="none" fill="#E0B400"/><path d="M126,33L212,33" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,33L212,35.7L212,30.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M126,43L212,43" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,43L212,45.7L212,40.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M126,53L212,53" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,53L212,55.7L212,50.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M126,63L212,63" class="u" stroke-width="1.8"/><path d="M218,63L212,65.7L212,60.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M126,73L212,73" class="u" stroke-width="1.8"/><path d="M218,73L212,75.7L212,70.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M126,83L212,83" class="u" stroke-width="1.8"/><path d="M218,83L212,85.7L212,80.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M126,93L212,93" class="u" stroke-width="1.8"/><path d="M218,93L212,95.7L212,90.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M126,103L212,103" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,103L212,105.7L212,100.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M126,113L212,113" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,113L212,115.7L212,110.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M126,123L212,123" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M218,123L212,125.7L212,120.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M137.4,58L206.6,98" stroke-width="4"/><path d="M172,78L188,50.3" stroke="#E0B400" stroke-width="2.6"/><path d="M192,43.4L191.1,52.1L184.9,48.5Z" stroke="none" fill="#E0B400"/><path d="M238,33L324,33" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,33L324,35.7L324,30.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,43L324,43" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,43L324,45.7L324,40.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,53L324,53" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,53L324,55.7L324,50.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,63L324,63" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,63L324,65.7L324,60.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,73L324,73" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,73L324,75.7L324,70.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,83L324,83" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,83L324,85.7L324,80.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,93L324,93" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,93L324,95.7L324,90.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,103L324,103" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,103L324,105.7L324,100.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,113L324,113" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,113L324,115.7L324,110.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M238,123L324,123" class="u" stroke-opacity=".35" stroke-width="1"/><path d="M330,123L324,125.7L324,120.3Z" stroke="none" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M244,78L324,78" stroke-width="4"/><path d="M284,78L284,32" stroke="#E0B400" stroke-width="2.6"/><path d="M284,24L287.6,32L280.4,32Z" stroke="none" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="60" y="150" text-anchor="middle">θ = 0°</text><text x="60" y="170" text-anchor="middle" font-weight="bold">Φ = BA</text><text x="172" y="150" text-anchor="middle">θ = 60°</text><text x="172" y="170" text-anchor="middle" font-weight="bold">Φ = ½BA</text><text x="284" y="150" text-anchor="middle">θ = 90°</text><text x="284" y="170" text-anchor="middle" font-weight="bold">Φ = 0</text></g></svg>
caption: The same loop, edge on. Bold lines pass through it; the gold arrow is the normal.
part: 60, 112 | Loop facing the field | θ = 0°: it catches every line it can.
part: 205, 98 | Loop tilted | θ = 60°: half as many lines, cos 60° = ½.
part: 256, 78 | Loop along the field | θ = 90°: no line goes through.
```

The [[area vector|area-vector]] points along the normal. If the field is not the same everywhere, cut the surface into small pieces and add: $\Phi_B=\sum\vec B_i\cdot d\vec A_i$.

The formula shows the only three ways to change the flux: change $B$ (move a magnet, change a current), change $A$ (stretch the loop, slide a rod), or change $\theta$ (turn the coil).

```ng-numerical
id: flux-tilted-coil
title: Flux through a tilted coil
question: A flat coil of {{N}} turns and area {{A}} cm² sits in a uniform field of {{B}} T. The normal to the coil makes {{th}}° with the field. Find the flux linkage $N\Phi$.
var: N | 10 | 200 | 10
var: A | 10 | 100 | 10
var: B | 0.1 | 1 | 0.1
var: th | 0 | 60 | 30
let: phi = B*A*1e-4*cos(th*pi/180)
answer: N*phi*1000
unit: mWb
step: $\Phi=BA\cos\theta={{B}}\times{{A}}\times10^{-4}\times\cos{{th}}^\circ={{phi}}$ Wb
step: $N\Phi={{N}}\times{{phi}}=$ **{{N*phi*1000}} mWb** ($\theta$ is measured from the **normal**, not from the plane of the coil)
```

**In one breath:** Magnetic flux $\Phi=BA\cos\theta$, in webers, counts the field through a loop; change $B$, $A$ or $\theta$ and you change it.

## Faraday's law of induction

*NCERT 6.4 · Example 6.2 · Exercise Q6.3*

Faraday's insight: the [[emf]] depends only on **how fast** the flux changes, not on how large it is.

:::formula Faraday's law
$\varepsilon=-\dfrac{d\Phi_B}{dt}$; for a coil of $N$ turns $\varepsilon=-N\dfrac{d\Phi_B}{dt}$

Average form: $\varepsilon=-N\dfrac{\Delta\Phi}{\Delta t}$
:::

For $N$ turns, $N\Phi_B$ is called the [[flux linkage|flux-linkage]]: each turn adds its own emf, like cells in series. The minus sign carries the direction, and that is Lenz's law.

:::skeleton Worked example: a field across a tilted loop
*A square loop of side 20 cm and resistance 0.40 Ω stands with its normal at 60° to a field of 0.30 T. The field falls steadily to zero in 0.50 s. Find the emf and the current.*

$\Phi_i=BA\cos\theta$ [½]

$=0.30\times0.040\times0.5=6.0\times10^{-3}$ Wb [½]

$|\varepsilon|=\dfrac{\Delta\Phi}{\Delta t}=\dfrac{6.0\times10^{-3}}{0.50}=$ **12 mV** [½]

$I=\varepsilon/R=$ **30 mA** [½]
:::

The Earth's field also passes through this loop, but it is steady, so it adds nothing.

<aside class="side-note"><b>Side note:</b> Transcranial magnetic stimulation (TMS) holds a coil against the scalp and sends a short, strong current pulse through it. The field changes so fast that it induces small currents in the brain tissue under the coil, enough to make nerve cells fire: placed over the movement area, it makes a thumb twitch. It is Faraday's law with living tissue as the circuit, used in research and to treat some cases of depression.</aside>

```ng-video
id: watch-faraday-law
title: Faraday's Law Introduction | Grade 12 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=0fEL1Etp2XM
channel: Khan Academy India - English
note: Then write Faraday's law for a coil of $N$ turns and list on paper three ways of changing the flux through it.
```

```ng-numerical
id: emf-changing-field
title: emf from a changing field
question: A coil of {{N}} turns and area {{A}} cm² lies perpendicular to a field that falls uniformly from {{B}} T to zero in {{t}} s. Find the induced emf.
var: N | 50 | 500 | 50
var: A | 10 | 100 | 10
var: B | 0.1 | 1 | 0.1
var: t | 0.1 | 1 | 0.1
answer: N*A*1e-4*B/t
unit: V
step: $|\varepsilon|=N\dfrac{\Delta\Phi}{\Delta t}=N\dfrac{A\,\Delta B}{\Delta t}=\dfrac{ {{N}}\times{{A}}\times10^{-4}\times{{B}} }{ {{t}} }$
step: $|\varepsilon|=$ **{{N*A*1e-4*B/t}} V**
```

**In one breath:** An emf is induced whenever the flux through a circuit changes, of size $N\,d\Phi/dt$; a steady flux, however large, induces nothing.

## Reading a flux–time graph

*NCERT 6.4 (the idea behind equation 6.3)*

The emf is the **slope** of the flux–time graph with its sign turned round. So one graph gives you the other.

```ng-figure
id: ch06-flux-graph
title: From flux to emf
svg:
<svg viewBox="0 0 344 250" role="img" aria-label="Flux against time above, induced emf against time below: a gentle rise, a flat part and a steep fall" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,116L330,116" stroke="currentColor" stroke-width="1.4"/><path d="M338,116L330,119.6L330,112.4Z" stroke="none" fill="currentColor"/><path d="M50,116L50,22" stroke="currentColor" stroke-width="1.4"/><path d="M50,14L53.6,22L46.4,22Z" stroke="none" fill="currentColor"/><path d="M50,202L330,202" stroke="currentColor" stroke-width="1.4"/><path d="M338,202L330,205.6L330,198.4Z" stroke="none" fill="currentColor"/><path d="M50,242L50,170" stroke="currentColor" stroke-width="1.4"/><path d="M50,162L53.6,170L46.4,170Z" stroke="none" fill="currentColor"/><path d="M50,116L134,38H260L302,116" class="u" stroke-width="2.6"/><path d="M50,226H134V202H260V154H302V202" stroke="#E0B400" stroke-width="2.8"/><path d="M134,38V154M260,38V154M302,116V154" stroke-dasharray="3 4" stroke-width="1"/><path d="M50,38H134" stroke-dasharray="3 4" stroke-width="1"/><g fill="currentColor" stroke="none"><text x="44" y="24" text-anchor="end" font-weight="bold">Φ</text><text x="44" y="42.5" text-anchor="end">6</text><text x="338" y="108" text-anchor="end">t (s)</text><text x="44" y="142" text-anchor="end" font-weight="bold">ε</text><text x="44" y="158.5" text-anchor="end">+6</text><text x="44" y="230.5" text-anchor="end">−3</text><text x="338" y="194" text-anchor="end">t (s)</text><text x="56" y="24" text-anchor="start">(mWb)</text><text x="56" y="142" text-anchor="start">(mV)</text><text x="127" y="131" text-anchor="middle">2</text><text x="253" y="131" text-anchor="middle">5</text><text x="295" y="131" text-anchor="middle">6</text></g></svg>
caption: Above: flux. Below: the emf, which is minus the slope of the graph above.
part: 92, 77 | Flux rises | Slope +3 mWb/s, so the emf is −3 mV.
part: 197, 38 | Flux is constant | Largest flux, zero emf.
part: 281, 77 | Flux falls fast | Slope −6 mWb/s, so the emf is +6 mV.
```

Read it in three parts. **Rising** flux: slope +3 mWb s⁻¹, emf −3 mV. **Flat** flux: it is at its largest here, yet the emf is zero. **Falling** flux: twice as steep, so twice the emf, and of the other sign.

The two gold areas are equal (3 × 2 and 6 × 1). Each is the change of flux, 6 mWb.

```ng-explain
id: explain-largest-flux
prompt: A student says: "The emf is greatest when the flux is greatest." Use the graph above to correct this in two or three lines.
lines: 3
answer: The emf depends on the slope of the flux graph, not on its height. Between 2 s and 5 s the flux is greatest but constant, so its slope and the emf are zero. The emf is greatest between 5 s and 6 s, where the flux changes fastest.
```

**In one breath:** The emf is minus the slope of the flux–time graph: steep means large, flat means zero, and the sign flips when the flux turns from rising to falling.

## Flipping a coil, and the charge that flows

*NCERT Example 6.3*

Turn a coil over in a steady field, from $\theta=0^\circ$ to $180^\circ$. Its flux goes from $+BA$ to $-BA$, so the change is $2BA$, **not zero**.

:::skeleton Worked example: a coil turned over
*A coil of 200 turns, radius 5.0 cm and resistance 4.0 Ω faces the Earth's horizontal field, 3.5 × 10⁻⁵ T. It is turned through 180° in 0.20 s. Find the average emf and the charge that flows.*

$N\,\Delta\Phi=2NBA=2\times200\times3.5\times10^{-5}\times\pi(0.050)^2$ [½]

$=1.1\times10^{-4}$ Wb [½]

$\varepsilon=\dfrac{1.1\times10^{-4}}{0.20}=$ **0.55 mV** [½]

$q=\dfrac{N\,\Delta\Phi}{R}=\dfrac{1.1\times10^{-4}}{4.0}=$ **27 μC** [½]
:::

Why does the charge not need the time? Current is $\varepsilon/R$, and charge is current × time:

:::formula Induced charge
$q=I\,\Delta t=\dfrac{N}{R}\dfrac{\Delta\Phi}{\Delta t}\,\Delta t=\dfrac{N\,\Delta\Phi}{R}$
:::

Flip it fast and you get a large current for a short time; slowly, a small current for a long time. The charge is the same.

```ng-graph
id: same-charge
title: Fast or slow, the same charge
x: time (s) | 0 | 2
y: current (mA) | 0 | 10
curve: I | 2/T*min(1,max(0,(T-x)*400))
slider: T | time taken $T$ (s) | 0.2 | 2 | 0.1 | 1
preset: Fast | T=0.3
preset: Slow | T=1.6
note: The area under the current is the charge, 2 mC. It stays the same while you change $T$.
```

```ng-numerical
id: search-coil-charge
title: Charge through a coil pulled out of a field
question: A small coil of {{N}} turns and area {{A}} cm² faces a field of {{B}} T. It is pulled right out of the field. The circuit has a resistance of {{R}} Ω. How much charge flows?
var: N | 20 | 100 | 10
var: A | 1 | 5 | 1
var: B | 0.1 | 1 | 0.1
var: R | 10 | 100 | 10
answer: N*B*A*1e-4/R*1e6
unit: μC
step: $N\,\Delta\Phi=NBA={{N}}\times{{B}}\times{{A}}\times10^{-4}$ Wb
step: $q=N\,\Delta\Phi/R=$ **{{N*B*A*1e-4/R*1e6}} μC**, whatever the speed
```

**In one breath:** Turning a coil over changes its flux by $2BA$; the emf depends on how fast you do it, but the charge $N\,\Delta\Phi/R$ does not.

## Lenz's law and energy

*NCERT 6.5 · Figures 6.1, 6.6 · Points to Ponder 2*

**[[Lenz's law|lenzs-law]] (1834):** the induced current flows in the direction that **opposes the change** in flux that produced it.

```ng-figure
id: ch06-lenz
title: Lenz law with a magnet and coil
svg:
<svg viewBox="0 0 400 170" role="img" aria-label="Lenz law: north pole approaching a coil" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,80L120,80L120,110L20,110Z" stroke-width="2"/><path d="M70,80L70,110"/><path d="M60,128L110,128" stroke="#E0B400" stroke-width="2"/><path d="M110,128L104.5,130.4L104.5,125.6Z" fill="#E0B400" stroke="none"/><ellipse class="u" cx="170" cy="95" rx="8" ry="32" fill="none"/><ellipse class="u" cx="186" cy="95" rx="8" ry="32" fill="none"/><ellipse class="u" cx="202" cy="95" rx="8" ry="32" fill="none"/><ellipse class="u" cx="218" cy="95" rx="8" ry="32" fill="none"/><ellipse class="u" cx="234" cy="95" rx="8" ry="32" fill="none"/><path d="M170,127L170,160"/><path d="M234,127L234,160"/><path d="M170,160L234,160"/><g transform="translate(202.5,160) rotate(0)"><path d="M-17.5,0L-9,0"/><circle cx="0" cy="0" r="9"/><path d="M9,0L17.5,0"/></g><g fill="currentColor" stroke="none" text-anchor="middle"><text x="45" y="100" font-weight="bold">S</text><text x="95" y="100" font-weight="bold">N</text><text x="85" y="147" font-size="14">moved in</text><text x="202.5" y="164" font-size="14">G</text><text x="202" y="50" font-size="14">induced current</text><text class="uf" x="160" y="100" text-anchor="end" font-weight="bold">N</text><text x="264" y="78" text-anchor="start" font-size="14">near face: N,</text><text x="264" y="96" text-anchor="start" font-size="14">repels the</text><text x="264" y="114" text-anchor="start" font-size="14">incoming N</text></g></svg>
caption: Push a north pole towards the coil and the induced current makes the near face a north pole, opposing the motion. You must do work, and that work becomes electrical energy.
part: 70, 80 | N pole moving in | The change in flux that the coil opposes.
part: 170, 127 | Near face of the coil | Becomes N and repels the magnet.
part: 202, 160 | Galvanometer | Deflects only while the magnet moves.
```

Push a north pole towards a coil. The flux grows, so the near face becomes a north pole and pushes back. Seen from the magnet, the current runs **anticlockwise**. Pull the magnet away and the near face becomes a south pole, with a clockwise current, and pulls it back.

This is the [[conservation of energy|conservation-of-energy]] at work. If the near face became a *south* pole as the north pole came in, the magnet would be pulled in faster, making a bigger current, pulling harder: energy from nothing. Instead you must push, and your work appears as heat in the coil.

:::tip Opposes the change, not the field
The induced current opposes the **change** in flux. If the flux is decreasing, the induced field points the **same** way as the original field, to try to keep it up.
:::

```ng-steps
id: lenz-direction
title: Finding the direction of an induced current
step: Find the direction of the **original** field through the coil.
step: Decide whether the flux is **increasing** or **decreasing**.
step: Increasing: the induced field points **opposite** to the original. Decreasing: it points the **same** way.
step: Use the right-hand thumb rule on that induced field to get the direction of the current round the coil.
```

```ng-mnemonic
id: lenz-ladne-wala
title: What does Lenz's law say?
trick: **"Lenz = ladne wala"**: the induced current always fights the change
meaning: N pole comes in → near face becomes **N** (repels). N pole goes away → near face becomes **S** (attracts back).
meaning: It opposes the **change**, not the field; that is energy conservation.
prompt: State Lenz's law and the face polarity when a north pole approaches a coil.
```

```ng-draw
id: draw-lenz
title: Draw a magnet approaching a coil, showing the induced polarity
svg: ref: notes#ch06-lenz
time: 3
```

```ng-video
id: watch-lenz
title: Lenz's law | Grade 12 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=iOseytjPIoM
channel: Khan Academy India - English
note: Then draw a magnet approaching a coil, N pole first, and mark the direction of the induced current as seen from the magnet.
```

```ng-fill
id: lenz-cases
title: Which way does the induced current push?
cols: Change | Near face of the coil | Effect on the magnet
row: N pole pushed in | [[N]] | [[repels it]]
row: N pole pulled out | [[S]] | [[pulls it back]]
row: S pole pushed in | [[S]] | [[repels it]]
row: S pole pulled out | [[N]] | [[pulls it back]]
```

**What if the loop is cut?** The flux still changes, so an emf is still there across the gap. No current flows, so there is no opposing force and no heat.

**In one breath:** The induced current always opposes the change that causes it (Lenz); that is energy conservation, because you must do work to keep the change going.

## Which way round? Practice with loops

*NCERT Example 6.4, 6.5(d) · Figures 6.7, 6.9 · Exercise Q6.1, Q6.2*

Use the same four steps every time. Here the field points **into** the page. More flux inwards calls for an induced field outwards, and that needs an anticlockwise current.

```ng-fill
id: which-way-round
title: Say it before you tap (field into the page)
cols: What happens to the loop | Flux | Current
row: It moves into the field | grows | [[anticlockwise]]
row: It moves out of the field | falls | [[clockwise]]
row: A crumpled loop is pulled into a circle | [[grows]] | [[anticlockwise]]
row: A circle is squeezed into a thin strip | [[falls]] | [[clockwise]]
row: It slides about inside a uniform field | [[constant]] | [[none]]
```

A straight wire can be the source too. Say it carries a current to the right, and a loop lies below it on the page. By the [[right-hand thumb rule|right-hand-thumb-rule]] its field goes into the page there. If the current grows, the loop's current is anticlockwise. If it falls, clockwise.

:::tip A circle gives the largest area
For a wire of fixed length, a circle encloses more area than any other shape. So making a loop rounder always raises the flux; flattening it always lowers it.
:::

**In one breath:** Ask four things in order: which way is the field, is the flux growing or falling, which way must the induced field point, and which current makes it.

## A loop crosses a field

*NCERT Example 6.4, 6.5(a)–(c) · Figures 6.7, 6.8 · Exercise Q6.4*

Pull a square loop at a steady speed through a region of field.

```ng-figure
id: ch06-loop
title: A loop entering, inside and leaving
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="A square loop entering, inside and leaving a field, with a graph of the induced emf below" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="100" y="24" width="144" height="96" class="u" stroke-dasharray="5 4" stroke-width="1"/><path d="M108.5,32.5L115.5,39.5M108.5,39.5L115.5,32.5M108.5,56.5L115.5,63.5M108.5,63.5L115.5,56.5M108.5,80.5L115.5,87.5M108.5,87.5L115.5,80.5M108.5,104.5L115.5,111.5M108.5,111.5L115.5,104.5M128.5,32.5L135.5,39.5M128.5,39.5L135.5,32.5M128.5,56.5L135.5,63.5M128.5,63.5L135.5,56.5M128.5,80.5L135.5,87.5M128.5,87.5L135.5,80.5M128.5,104.5L135.5,111.5M128.5,111.5L135.5,104.5M148.5,32.5L155.5,39.5M148.5,39.5L155.5,32.5M148.5,56.5L155.5,63.5M148.5,63.5L155.5,56.5M148.5,80.5L155.5,87.5M148.5,87.5L155.5,80.5M148.5,104.5L155.5,111.5M148.5,111.5L155.5,104.5M168.5,32.5L175.5,39.5M168.5,39.5L175.5,32.5M168.5,56.5L175.5,63.5M168.5,63.5L175.5,56.5M168.5,80.5L175.5,87.5M168.5,87.5L175.5,80.5M168.5,104.5L175.5,111.5M168.5,111.5L175.5,104.5M188.5,32.5L195.5,39.5M188.5,39.5L195.5,32.5M188.5,56.5L195.5,63.5M188.5,63.5L195.5,56.5M188.5,80.5L195.5,87.5M188.5,87.5L195.5,80.5M188.5,104.5L195.5,111.5M188.5,111.5L195.5,104.5M208.5,32.5L215.5,39.5M208.5,39.5L215.5,32.5M208.5,56.5L215.5,63.5M208.5,63.5L215.5,56.5M208.5,80.5L215.5,87.5M208.5,87.5L215.5,80.5M208.5,104.5L215.5,111.5M208.5,111.5L215.5,104.5M228.5,32.5L235.5,39.5M228.5,39.5L235.5,32.5M228.5,56.5L235.5,63.5M228.5,63.5L235.5,56.5M228.5,80.5L235.5,87.5M228.5,87.5L235.5,80.5M228.5,104.5L235.5,111.5M228.5,111.5L235.5,104.5" class="u" stroke-width="1"/><rect x="73" y="46" width="50" height="52" stroke-width="2.6"/><rect x="147" y="46" width="50" height="52" stroke-width="2.6"/><rect x="221" y="46" width="50" height="52" stroke-width="2.6"/><path d="M123,90L123,71" stroke="currentColor" stroke-width="2.6"/><path d="M123,62L127,71L119,71Z" stroke="none" fill="currentColor"/><path d="M221,90L221,71" stroke="currentColor" stroke-width="2.6"/><path d="M221,62L225.1,71L216.9,71Z" stroke="none" fill="currentColor"/><path d="M66,72L38,72" stroke="#E0B400" stroke-width="2.6"/><path d="M30,72L38,68.4L38,75.6Z" stroke="none" fill="#E0B400"/><path d="M320,72L292,72" stroke="#E0B400" stroke-width="2.6"/><path d="M284,72L292,68.4L292,75.6Z" stroke="none" fill="#E0B400"/><path d="M140,12L196,12" stroke="currentColor" stroke-width="1.6"/><path d="M204,12L196,15.6L196,8.4Z" stroke="none" fill="currentColor"/><path d="M28,182L322,182" stroke="currentColor" stroke-width="1.4"/><path d="M330,182L322,185.6L322,178.4Z" stroke="none" fill="currentColor"/><path d="M28,218L28,148" stroke="currentColor" stroke-width="1.4"/><path d="M28,140L31.6,148L24.4,148Z" stroke="none" fill="currentColor"/><path d="M28,182H75V156H125V182H219V208H269V182H318" stroke="#E0B400" stroke-width="2.8"/><g fill="currentColor" stroke="none"><text x="134" y="16" text-anchor="end">moving at v</text><text x="22" y="76" text-anchor="middle" font-weight="bold">F</text><text x="330" y="76" text-anchor="middle" font-weight="bold">F</text><text x="340" y="16" text-anchor="end">B into page</text><text x="22" y="150" text-anchor="end" font-weight="bold">ε</text><text x="332" y="174" text-anchor="end">t</text><text x="100" y="200" text-anchor="middle">entering</text><text x="172" y="200" text-anchor="middle">inside</text><text x="244" y="172" text-anchor="middle">leaving</text></g></svg>
caption: Arrows on the loops: the induced current. In the graph, anticlockwise is positive.
part: 98, 46 | Entering | Flux grows: anticlockwise current.
part: 172, 46 | Fully inside | Flux is constant: no emf and no current.
part: 246, 98 | Leaving | Flux falls: clockwise current.
part: 302, 94 | Force on the loop | Backwards, both entering and leaving.
```

While it **enters**, the flux grows steadily: constant emf $Blv$. **Fully inside**, the flux is constant: no emf, though the loop is still moving. While it **leaves**, the flux falls: the same emf, reversed. The force opposes the motion both times.

A rectangle cuts the edge of the field with a side of fixed length, so its emf is constant. A circle does not: its emf rises and falls again.

:::skeleton Worked example: which way to pull it out?
*A loop 10 cm × 4.0 cm with a tiny cut leaves a field of 0.25 T at 2.0 cm s⁻¹. Find the emf across the cut, and how long it lasts, if it moves at right angles to (a) the longer side, (b) the shorter side.*

(a) $\varepsilon=Blv=0.25\times0.10\times0.020=$ **0.50 mV** for $4.0/2.0=$ **2.0 s** [1]

(b) $\varepsilon=0.25\times0.040\times0.020=$ **0.20 mV** for $10/2.0=$ **5.0 s** [1]
:::

Multiply each emf by its time: 1.0 mWb in both cases. That is the flux $BA$ the loop had to lose.

```ng-numerical
id: loop-entering
title: A square loop enters a field
question: A square loop of side {{a}} cm and resistance {{R}} Ω enters a field of {{B}} T at {{v}} m/s. Find the current while it is entering.
var: a | 5 | 20 | 5
var: R | 0.5 | 2 | 0.5
var: B | 0.2 | 1 | 0.2
var: v | 0.5 | 3 | 0.5
answer: B*a/100*v/R*1000
unit: mA
step: Only the front side cuts the field: $\varepsilon=Blv={{B}}\times{{a/100}}\times{{v}}={{B*a/100*v}}$ V
step: $I=\varepsilon/R=$ **{{B*a/100*v/R*1000}} mA**, and zero once the loop is fully inside
```

**In one breath:** A loop has an emf only while it crosses the edge of the field: one way entering, the other way leaving, none inside; the force always holds it back.

## A magnet falls through a ring

*NCERT 6.5 (the idea of Figure 6.6)*

Drop a bar magnet, N pole down, through a horizontal metal ring. Does the ring speed it up at any stage?

```ng-figure
id: ch06-falling
title: The ring always pushes up
svg:
<svg viewBox="0 30 360 202" role="img" aria-label="A magnet falling with its N pole down, above a metal ring and below it; the force of the ring on the magnet is upward both times" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="90" cy="140" rx="48" ry="14" class="u" stroke-width="3.4"/><path d="M77,40H103V92H77Z" stroke-width="2"/><path d="M77,66L103,66"/><path d="M97,154L84,159.8L84,148.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M62,84L62,48" stroke="#E0B400" stroke-width="2.6"/><path d="M62,48L65.6,56L58.4,56Z" stroke="none" fill="#E0B400"/><path d="M118,48L118,84" stroke="currentColor" stroke-width="2"/><path d="M118,84L114.4,76L121.6,76Z" stroke="none" fill="currentColor"/><ellipse cx="262" cy="72" rx="48" ry="14" class="u" stroke-width="3.4"/><path d="M249,112H275V164H249Z" stroke-width="2"/><path d="M249,138L275,138"/><path d="M255,86L268,80.2L268,91.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M234,156L234,120" stroke="#E0B400" stroke-width="2.6"/><path d="M234,120L237.6,128L230.4,128Z" stroke="none" fill="#E0B400"/><path d="M290,120L290,156" stroke="currentColor" stroke-width="2"/><path d="M290,156L286.4,148L293.6,148Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="90" y="58" text-anchor="middle" font-weight="bold">S</text><text x="90" y="84" text-anchor="middle" font-weight="bold">N</text><text x="54" y="64" text-anchor="end" font-weight="bold">F</text><text x="126" y="74" text-anchor="start">mg</text><text x="262" y="130" text-anchor="middle" font-weight="bold">S</text><text x="262" y="156" text-anchor="middle" font-weight="bold">N</text><text x="226" y="136" text-anchor="end" font-weight="bold">F</text><text x="298" y="146" text-anchor="start">mg</text><text x="90" y="172" text-anchor="middle">top face of ring: N</text><text x="90" y="190" text-anchor="middle">repels the N pole</text><text x="262" y="46" text-anchor="middle">lower face of ring: N</text><text x="262" y="190" text-anchor="middle">attracts the S pole</text><text x="90" y="220" text-anchor="middle" font-weight="bold">coming near</text><text x="262" y="220" text-anchor="middle" font-weight="bold">moving away</text></g></svg>
caption: Coming near, the ring repels. Moving away, it attracts. The force F is upward both times.
part: 40, 92 | Force while coming near | Up: like poles repel.
part: 138, 140 | Ring below the magnet | Its top face is N.
part: 212, 158 | Force while moving away | Up again: unlike poles attract.
part: 310, 72 | Ring above the magnet | Its lower face is N, facing the S end.
```

**Coming near:** the flux grows, so the upper face becomes N and pushes the magnet up. **Moving away:** the flux falls, so the lower face becomes N and pulls the S end back up. Both forces are upward, so the acceleration is less than $g$ both times.

Cut the ring and the magnet falls freely: there is an emf but no current. Drop it down a long copper pipe, which is ring after ring, and it soon drifts down at a steady [[terminal speed|terminal-velocity]].

```ng-numerical
id: falling-magnet-heat
title: Where did the energy go?
question: A magnet of mass {{m}} g falls {{h}} m through a coil and is then moving at {{v}} m/s. How much energy became electrical energy, and then heat? (g = 9.8 m s⁻²)
var: m | 20 | 100 | 10
var: h | 1 | 2 | 0.2
var: v | 2 | 4 | 0.5
answer: m*(9.8*h-0.5*v^2)
unit: mJ
step: Lost potential energy: $mgh={{m/1000}}\times9.8\times{{h}}={{m/1000*9.8*h}}$ J
step: Kinetic energy: $\tfrac12mv^2={{0.5*m/1000*v^2}}$ J
step: The rest: **{{m*(9.8*h-0.5*v^2)}} mJ**
```

**In one breath:** A ring pushes a falling magnet up as it comes and pulls it up as it goes, so $a<g$ throughout; a cut ring does nothing.

## Motional emf

*NCERT 6.6 · Figure 6.10*

A rod of length $l$ slides at speed $v$ along two rails, at right angles to a uniform [[magnetic field|magnetic-field]] $\vec B$. A resistor $R$ joins the rails at one end. As the rod moves, the area of the circuit grows.

```ng-figure
id: ch06-rod
title: Rod sliding on rails
svg:
<svg viewBox="0 0 320 182" role="img" aria-label="Conducting rod sliding on rails in a magnetic field" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M56.5,31.5L63.5,38.5" stroke-width="1"/><path class="u" d="M56.5,38.5L63.5,31.5" stroke-width="1"/><path class="u" d="M56.5,61.5L63.5,68.5" stroke-width="1"/><path class="u" d="M56.5,68.5L63.5,61.5" stroke-width="1"/><path class="u" d="M56.5,91.5L63.5,98.5" stroke-width="1"/><path class="u" d="M56.5,98.5L63.5,91.5" stroke-width="1"/><path class="u" d="M56.5,121.5L63.5,128.5" stroke-width="1"/><path class="u" d="M56.5,128.5L63.5,121.5" stroke-width="1"/><path class="u" d="M90.5,31.5L97.5,38.5" stroke-width="1"/><path class="u" d="M90.5,38.5L97.5,31.5" stroke-width="1"/><path class="u" d="M90.5,61.5L97.5,68.5" stroke-width="1"/><path class="u" d="M90.5,68.5L97.5,61.5" stroke-width="1"/><path class="u" d="M90.5,91.5L97.5,98.5" stroke-width="1"/><path class="u" d="M90.5,98.5L97.5,91.5" stroke-width="1"/><path class="u" d="M90.5,121.5L97.5,128.5" stroke-width="1"/><path class="u" d="M90.5,128.5L97.5,121.5" stroke-width="1"/><path class="u" d="M124.5,31.5L131.5,38.5" stroke-width="1"/><path class="u" d="M124.5,38.5L131.5,31.5" stroke-width="1"/><path class="u" d="M124.5,61.5L131.5,68.5" stroke-width="1"/><path class="u" d="M124.5,68.5L131.5,61.5" stroke-width="1"/><path class="u" d="M124.5,91.5L131.5,98.5" stroke-width="1"/><path class="u" d="M124.5,98.5L131.5,91.5" stroke-width="1"/><path class="u" d="M124.5,121.5L131.5,128.5" stroke-width="1"/><path class="u" d="M124.5,128.5L131.5,121.5" stroke-width="1"/><path class="u" d="M158.5,31.5L165.5,38.5" stroke-width="1"/><path class="u" d="M158.5,38.5L165.5,31.5" stroke-width="1"/><path class="u" d="M158.5,61.5L165.5,68.5" stroke-width="1"/><path class="u" d="M158.5,68.5L165.5,61.5" stroke-width="1"/><path class="u" d="M158.5,91.5L165.5,98.5" stroke-width="1"/><path class="u" d="M158.5,98.5L165.5,91.5" stroke-width="1"/><path class="u" d="M158.5,121.5L165.5,128.5" stroke-width="1"/><path class="u" d="M158.5,128.5L165.5,121.5" stroke-width="1"/><path class="u" d="M192.5,31.5L199.5,38.5" stroke-width="1"/><path class="u" d="M192.5,38.5L199.5,31.5" stroke-width="1"/><path class="u" d="M192.5,61.5L199.5,68.5" stroke-width="1"/><path class="u" d="M192.5,68.5L199.5,61.5" stroke-width="1"/><path class="u" d="M192.5,91.5L199.5,98.5" stroke-width="1"/><path class="u" d="M192.5,98.5L199.5,91.5" stroke-width="1"/><path class="u" d="M192.5,121.5L199.5,128.5" stroke-width="1"/><path class="u" d="M192.5,128.5L199.5,121.5" stroke-width="1"/><path class="u" d="M226.5,31.5L233.5,38.5" stroke-width="1"/><path class="u" d="M226.5,38.5L233.5,31.5" stroke-width="1"/><path class="u" d="M226.5,61.5L233.5,68.5" stroke-width="1"/><path class="u" d="M226.5,68.5L233.5,61.5" stroke-width="1"/><path class="u" d="M226.5,91.5L233.5,98.5" stroke-width="1"/><path class="u" d="M226.5,98.5L233.5,91.5" stroke-width="1"/><path class="u" d="M226.5,121.5L233.5,128.5" stroke-width="1"/><path class="u" d="M226.5,128.5L233.5,121.5" stroke-width="1"/><path class="u" d="M260.5,31.5L267.5,38.5" stroke-width="1"/><path class="u" d="M260.5,38.5L267.5,31.5" stroke-width="1"/><path class="u" d="M260.5,61.5L267.5,68.5" stroke-width="1"/><path class="u" d="M260.5,68.5L267.5,61.5" stroke-width="1"/><path class="u" d="M260.5,91.5L267.5,98.5" stroke-width="1"/><path class="u" d="M260.5,98.5L267.5,91.5" stroke-width="1"/><path class="u" d="M260.5,121.5L267.5,128.5" stroke-width="1"/><path class="u" d="M260.5,128.5L267.5,121.5" stroke-width="1"/><path class="u" d="M294.5,31.5L301.5,38.5" stroke-width="1"/><path class="u" d="M294.5,38.5L301.5,31.5" stroke-width="1"/><path class="u" d="M294.5,61.5L301.5,68.5" stroke-width="1"/><path class="u" d="M294.5,68.5L301.5,61.5" stroke-width="1"/><path class="u" d="M294.5,91.5L301.5,98.5" stroke-width="1"/><path class="u" d="M294.5,98.5L301.5,91.5" stroke-width="1"/><path class="u" d="M294.5,121.5L301.5,128.5" stroke-width="1"/><path class="u" d="M294.5,128.5L301.5,121.5" stroke-width="1"/><path d="M40,25L300,25" stroke-width="2"/><path d="M40,155L300,155" stroke-width="2"/><g transform="translate(40,90) rotate(-90)"><path d="M-65,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L65,0"/></g><path d="M210,20L210,160" stroke="#E0B400" stroke-width="4"/><path d="M216,90L262,90" stroke="#E0B400" stroke-width="2"/><path d="M262,90L256.5,92.4L256.5,87.6Z" fill="#E0B400" stroke="none"/><path d="M210,56L212.9,62.4L207.1,62.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="30" y="94" text-anchor="end" font-style="italic">R</text><text x="266" y="94" text-anchor="start" font-style="italic">v</text><text x="222" y="140" text-anchor="start" font-style="italic">l</text><text x="200" y="64" text-anchor="end" font-style="italic">I</text><text x="300" y="175" text-anchor="end" font-size="11">B into page</text></g></svg>
caption: Rod of length l moving at v across B (into page). The magnetic force on its free charges drives a current; the emf is Blv. The current flows up the rod, so it goes anticlockwise round the circuit, opposing the growing flux (Lenz).
part: 210, 34 | Rod of length l | emf Blv across its ends.
part: 240, 113 | Velocity v | Area of the circuit grows at the rate lv.
part: 40, 128 | Resistor R | Current I = Blv/R flows through it.
part: 100, 65 | Field B into the page | Flux through the circuit increases.
```

In time $dt$ the area grows by $lv\,dt$, so the flux grows at the rate $Blv$. That is the [[motional emf|motional-emf]].

:::formula Motional emf
$\varepsilon=Blv$ (rod, $\vec B$ and $\vec v$ mutually perpendicular)

Current $I=\dfrac{Blv}{R}$;   retarding force on the rod $F=IlB=\dfrac{B^2l^2v}{R}$
:::

The current in the rod feels a force $IlB$ backwards (Lenz again). To keep the speed steady you must push with the same force. Your power, $Fv=\dfrac{B^2l^2v^2}{R}$, is exactly the heat $I^2R$ in the resistor.

:::skeleton Answer skeleton: motional emf by flux (2 marks)
Area of the circuit $A=lx$; flux $\Phi=Blx$ [½]

$\varepsilon=-\dfrac{d\Phi}{dt}=-Bl\dfrac{dx}{dt}$ [½]

$|\varepsilon|=$ **$Blv$** [1]
:::

```ng-numerical
id: sliding-rod
title: Rod sliding on rails
question: A rod {{l}} cm long slides at {{v}} m/s on rails joined by a {{R}} Ω resistor, in a field of {{B}} T perpendicular to the rails. Find the current and the force needed to keep it moving.
var: l | 10 | 50 | 10
var: v | 1 | 10 | 1
var: R | 1 | 10 | 1
var: B | 0.1 | 1 | 0.1
let: emf = B*l/100*v
let: I = emf/R
answer: I*l/100*B
unit: N
step: $\varepsilon=Blv={{B}}\times{{l/100}}\times{{v}}={{emf}}$ V; $I=\varepsilon/R={{I}}$ A
step: $F=IlB={{I}}\times{{l/100}}\times{{B}}=$ **{{I*l/100*B}} N** (power $Fv=I^2R$)
```

**Let go of the rod.** Nothing pushes it now, but the backward force remains. It is proportional to $v$, so it fades as the rod slows down: the speed falls quickly at first, then ever more slowly.

```ng-graph
id: rod-let-go
title: The rod after you let go
x: time (s) | 0 | 6
y: speed (m/s) | 0 | 2
curve: v | 2*exp(-B^2*0.0625*x/(0.02*R))
slider: B | $B$ (T) | 0 | 0.8 | 0.1 | 0.4
slider: R | $R$ (Ω) | 0.2 | 2 | 0.1 | 0.5
preset: No field | B=0, R=0.5
preset: Strong field | B=0.8, R=0.5
note: A 20 g rod, 25 cm long, starting at 2 m/s. More field or less resistance brakes it harder. With $B=0$ it never slows.
```

```ng-mnemonic
id: right-for-generator
title: Fleming's right hand or left hand?
trick: **"Right hand for geneRator, Left hand for motor (Left = Lagao force)"**
meaning: Right-hand rule gives the direction of the **induced current** in a moving conductor.
meaning: Left-hand rule (FBI) gives the **force** on a current.
prompt: Which of Fleming's rules gives the direction of an induced current?
```

```ng-draw
id: draw-sliding-rod
title: Draw the rod-on-rails circuit
svg: ref: notes#ch06-rod
time: 3
```

**In one breath:** A rod cutting across a field gets emf $Blv$; the induced current feels a backward force $B^2l^2v/R$, and the work done against it becomes the electrical energy.

## Why the charges move

*NCERT 6.6 (equation 6.6) · Exercise Q6.6 · Points to Ponder 3*

Forget flux for a moment and look at one free charge $q$ in the moving rod. It is carried along at $\vec v$, so it feels the [[Lorentz force|lorentz-force]] $q\vec v\times\vec B$, directed **along the rod**.

```ng-figure
id: ch06-charges
title: A moving rod is a cell
svg:
<svg viewBox="0 0 344 196" role="img" aria-label="A rod moving to the right in a field into the page: positive charge gathers at the top, so the rod acts like a cell" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16.5,26.5L23.5,33.5M16.5,33.5L23.5,26.5M16.5,58.5L23.5,65.5M16.5,65.5L23.5,58.5M16.5,90.5L23.5,97.5M16.5,97.5L23.5,90.5M16.5,122.5L23.5,129.5M16.5,129.5L23.5,122.5M16.5,154.5L23.5,161.5M16.5,161.5L23.5,154.5M50.5,26.5L57.5,33.5M50.5,33.5L57.5,26.5M50.5,58.5L57.5,65.5M50.5,65.5L57.5,58.5M50.5,154.5L57.5,161.5M50.5,161.5L57.5,154.5M118.5,26.5L125.5,33.5M118.5,33.5L125.5,26.5M118.5,122.5L125.5,129.5M118.5,129.5L125.5,122.5M152.5,26.5L159.5,33.5M152.5,33.5L159.5,26.5M152.5,58.5L159.5,65.5M152.5,65.5L159.5,58.5M152.5,90.5L159.5,97.5M152.5,97.5L159.5,90.5M152.5,122.5L159.5,129.5M152.5,129.5L159.5,122.5" class="u" stroke-width="1"/><rect x="78" y="22" width="20" height="142" rx="4" stroke-width="2"/><circle cx="88" cy="92" r="7" class="uf" fill="currentColor" stroke="none"/><path d="M110,92L110,66" stroke="#E0B400" stroke-width="2.6"/><path d="M110,58L113.6,66L106.4,66Z" stroke="none" fill="#E0B400"/><path d="M66,92L66,118" class="u" stroke-width="2.6"/><path d="M66,126L62.4,118L69.6,118Z" stroke="none" class="uf" fill="currentColor"/><path d="M122,148L156,148" stroke="currentColor" stroke-width="2"/><path d="M164,148L156,151.6L156,144.4Z" stroke="none" fill="currentColor"/><path d="M262,84V34H322V76M322,110V152H262V94"/><path d="M248,84H276"/><path d="M255,94H269" stroke-width="3.4"/><rect x="314" y="76" width="16" height="34"/><path d="M280,34L292,34" stroke="currentColor" stroke-width="1.6"/><path d="M300,34L292,37.6L292,30.4Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="88" y="38" text-anchor="middle" font-weight="bold">+</text><text x="88" y="52" text-anchor="middle" font-weight="bold">+</text><text x="88" y="66" text-anchor="middle" font-weight="bold">+</text><text x="88" y="132" text-anchor="middle" font-weight="bold">−</text><text x="88" y="145" text-anchor="middle" font-weight="bold">−</text><text x="88" y="158" text-anchor="middle" font-weight="bold">−</text><text x="116" y="74" text-anchor="start" font-weight="bold">qvB</text><text x="60" y="114" text-anchor="end" font-weight="bold">qE</text><text x="168" y="152" text-anchor="start" font-weight="bold">v</text><text x="88" y="186" text-anchor="middle">moving rod</text><text x="238" y="88" text-anchor="end" font-weight="bold">+</text><text x="238" y="104" text-anchor="end" font-weight="bold">−</text><text x="306" y="98" text-anchor="end">R</text><text x="292" y="26" text-anchor="middle">I</text><text x="290" y="186" text-anchor="middle">same as a cell</text><text x="208" y="98" text-anchor="middle" font-size="22">=</text></g></svg>
caption: Positive charge is driven to the top end. The rod is a cell of emf Blv with its + terminal at the top.
part: 110, 40 | Magnetic force qvB | Drives positive charge up the rod.
part: 66, 150 | Electric force qE | From the charge already piled up; it balances qvB on open circuit.
part: 262, 60 | The equivalent cell | Emf Blv; + at the end where v × B points.
```

The force $qvB$ carries the charge the whole length $l$. Work done is $qvBl$; emf is work per unit charge, so $\varepsilon=Blv$ again. If no circuit is joined, charge piles up at the ends until its electric field balances the magnetic force: $qE=qvB$.

The end to which $\vec v\times\vec B$ points is the **positive** end. It works for any wire. Let a horizontal wire lying east–west fall. $\vec v$ is down, the Earth's horizontal field is north, so $\vec v\times\vec B$ points east: the **eastern end** is at the higher potential.

```ng-numerical
id: falling-wire
title: A wire falls across the Earth's field
question: A horizontal wire {{l}} m long, lying east–west, falls at {{v}} m/s. The Earth's horizontal field there is {{B}} × 10⁻⁵ T. Find the emf between its ends.
var: l | 2 | 20 | 2
var: v | 2 | 10 | 1
var: B | 2.5 | 4 | 0.5
answer: B*1e-5*l*v*1000
unit: mV
step: $\varepsilon=Blv={{B}}\times10^{-5}\times{{l}}\times{{v}}$ V
step: $\varepsilon=$ **{{B*1e-5*l*v*1000}} mV**, with the eastern end positive
```

**But what if nothing moves?** In the key experiment the coil is at rest, so its charges feel no magnetic force. Yet they flow. A charge at rest can be pushed only by an [[electric field|electric-field]]. So we must accept something new: **a changing magnetic field makes an electric field.** You will meet its twin in Chapter 8.

**In one breath:** In a moving rod the magnetic force $qvB$ drives the charge towards the end where $\vec v\times\vec B$ points; in a fixed coil it is an electric field, made by the changing magnetic field.

## A rod that turns about one end

*NCERT Example 6.6, 6.7 · Figure 6.11 · Exercise Q6.5*

Now fix one end of the rod and turn it. The far end moves at $\omega l$, the fixed end not at all. So we cannot simply put one speed into $Blv$.

```ng-figure
id: ch06-turning-rod
title: A rod turning about O
svg:
<svg viewBox="0 0 340 226" role="img" aria-label="Rod OA turning about O in a field into the page, with a small element dr at distance r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70.5,112.5L77.5,119.5M70.5,119.5L77.5,112.5" class="u" stroke-width="1"/><path d="M108.5,74.5L115.5,81.5M108.5,81.5L115.5,74.5" class="u" stroke-width="1"/><path d="M108.5,112.5L115.5,119.5M108.5,119.5L115.5,112.5" class="u" stroke-width="1"/><path d="M108.5,150.5L115.5,157.5M108.5,157.5L115.5,150.5" class="u" stroke-width="1"/><path d="M146.5,150.5L153.5,157.5M146.5,157.5L153.5,150.5" class="u" stroke-width="1"/><path d="M146.5,188.5L153.5,195.5M146.5,195.5L153.5,188.5" class="u" stroke-width="1"/><path d="M184.5,150.5L191.5,157.5M184.5,157.5L191.5,150.5" class="u" stroke-width="1"/><path d="M212.5,106.5L219.5,113.5M212.5,113.5L219.5,106.5" class="u" stroke-width="1"/><ellipse cx="150" cy="116" rx="92" ry="92" stroke-dasharray="5 4" stroke-width="1"/><path d="M150,116L222.5,59.4" class="u" stroke-width="5"/><path d="M191,84L197.3,79.1" stroke="#E0B400" stroke-width="6"/><circle cx="150" cy="116" r="4" fill="currentColor" stroke="none"/><path d="M194.1,81.5L173.2,54.7" stroke="currentColor" stroke-width="1.8"/><path d="M173.2,54.7L181,58.8L175.3,63.3Z" stroke="none" fill="currentColor"/><path d="M198.1,85.5L262,122" stroke-width="1"/><path d="M255,101.2A106,106 0 0 0 245.3,69.5" stroke="#E0B400" stroke-width="2"/><path d="M244.4,67.9L251.3,73.4L244.9,76.6Z" stroke="none" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="140" y="132" text-anchor="middle">O</text><text x="230.5" y="57.4" text-anchor="start" font-weight="bold">A</text><text x="167.2" y="51.7" text-anchor="end">v = ωr</text><text x="266" y="127" text-anchor="start">dr at r</text><text x="266" y="90" text-anchor="start" font-weight="bold">ω</text><text x="334" y="204" text-anchor="end">B into page</text></g></svg>
caption: Here the field is into the page and the rod turns anticlockwise. Every piece dr moves at its own speed ωr. Positive charge is pushed towards O.
part: 172, 134 | Fixed end O | At rest. For this direction of turning it is the positive end.
part: 170, 92 | Small piece dr | Speed ωr, emf Bωr dr.
part: 215, 45 | Free end A | Moves fastest, at ωl.
```

:::formula Rod turning about one end
$\varepsilon=\displaystyle\int_0^lB\,\omega r\,dr=\tfrac12B\omega l^2$, with $\omega=2\pi\nu$
:::

Two quick checks. The **average** speed along the rod is $\tfrac12\omega l$, and $B\times l\times\tfrac12\omega l$ gives the same answer. Or count area: in one turn the rod sweeps $\pi l^2$, and $B\pi l^2\nu=\tfrac12B\omega l^2$.

:::tip Spokes do not add up
A wheel with 10 spokes has the same emf between axle and rim as a wheel with one. The spokes are cells **in parallel**. And a rod turning about its **middle** has zero voltage between its two ends: both are equally far from the centre.
:::

```ng-video
id: watch-rotating-rod
title: Emf induced in a rotating rod (& disc) - Motional EMF | Electromagnetic induction | Khan Academy
youtube: https://www.youtube.com/watch?v=p4LDwOJTjBc
channel: Khan Academy India - English
note: Then derive $\varepsilon=\tfrac12 B\omega l^2$ for a rod rotating about one end, on paper.
```

```ng-numerical
id: turning-rod-emf
title: A spinning rod
question: A rod {{l}} cm long turns about one end at {{n}} revolutions per second, in a field of {{B}} T along the axis. Find the emf between its ends.
var: l | 20 | 100 | 10
var: n | 2 | 20 | 2
var: B | 0.1 | 0.5 | 0.1
let: w = 2*pi*n
answer: 0.5*B*w*(l/100)^2
unit: V
step: $\omega=2\pi\nu={{w}}$ rad s⁻¹
step: $\varepsilon=\tfrac12B\omega l^2=0.5\times{{B}}\times{{w}}\times({{l/100}})^2=$ **{{0.5*B*w*(l/100)^2}} V**
```

**In one breath:** Along a turning rod the speed grows from 0 to $\omega l$, so the emf is $\tfrac12B\omega l^2$, half of what the tip speed alone would give.

## Self-inductance

*NCERT 6.7, 6.7.2 · Exercise Q6.7*

A coil's own current sends flux through its own turns. Change the current and that flux changes, so the coil induces an emf **in itself**, against the change. This is **self-induction**. The flux linkage is proportional to the current, and the constant is the [[self-inductance]] $L$.

:::formula Self-inductance
$N\Phi_B=LI$;   induced emf $\varepsilon=-L\dfrac{dI}{dt}$

Unit: [[henry]], 1 H = 1 Wb A⁻¹ = 1 V s A⁻¹
:::

$L$ is a scalar with dimensions $[\text{M L}^2\,\text{T}^{-2}\,\text{A}^{-2}]$. Like capacitance, it depends only on the geometry of the coil and the material in it. It plays the part of **inertia**: a steady current meets no opposition, but every start, stop or change does.

```ng-figure
id: ch06-switch
title: Switching a coil on and off
svg:
<svg viewBox="0 0 344 212" role="img" aria-label="Current in a coil against time and the self-induced emf below: small and backward while the current grows, large and forward when it is cut" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M46,100L322,100" stroke="currentColor" stroke-width="1.4"/><path d="M330,100L322,103.6L322,96.4Z" stroke="none" fill="currentColor"/><path d="M46,100L46,24" stroke="currentColor" stroke-width="1.4"/><path d="M46,16L49.6,24L42.4,24Z" stroke="none" fill="currentColor"/><path d="M46,206L46,126" stroke="currentColor" stroke-width="1.4"/><path d="M46,118L49.6,126L42.4,126Z" stroke="none" fill="currentColor"/><path d="M46,172L322,172" stroke="currentColor" stroke-width="1.4"/><path d="M330,172L322,175.6L322,168.4Z" stroke="none" fill="currentColor"/><path d="M46,100L158,36H242L270,100" class="u" stroke-width="2.6"/><path d="M46,183H158V172H242V128H270V172" stroke="#E0B400" stroke-width="2.8"/><path d="M158,36V172M242,36V172M270,100V172" stroke-dasharray="3 4" stroke-width="1"/><g fill="currentColor" stroke="none"><text x="38" y="24" text-anchor="end" font-weight="bold">I</text><text x="38" y="128" text-anchor="end" font-weight="bold">ε</text><text x="334" y="92" text-anchor="end">t</text><text x="334" y="164" text-anchor="end">t</text><text x="94" y="200" text-anchor="middle">back emf</text><text x="200" y="162" text-anchor="middle">none</text><text x="278" y="136" text-anchor="start">forward</text><text x="278" y="152" text-anchor="start">spike</text><text x="88" y="32" text-anchor="middle">switch on</text><text x="276" y="60" text-anchor="start">switch off</text></g></svg>
caption: Above: current. Below: the emf the coil induces in itself.
part: 102, 84 | Current grows slowly | The back emf is small and opposes it.
part: 200, 36 | Steady current | No emf at all.
part: 256, 128 | Current is cut quickly | A large emf that tries to keep it flowing: the spark.
```

This [[back emf|back-emf]] explains the spark at a switch: opened quickly, the current falls in almost no time, so $L\,dI/dt$ is very large.

For a long [[solenoid]] of length $l$, area $A$ and $n$ turns per metre, $B=\mu_0nI$ inside. The flux linkage is $(nl)(\mu_0nI)A$.

```ng-figure
id: ch06-long-solenoid
title: A long solenoid
svg:
<svg viewBox="0 0 340 176" role="img" aria-label="Long solenoid of length l and cross-section A carrying a current I, with a uniform field inside" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M68.8,38A7,34 0 0 0 68.8,106" class="u" stroke-width="1.8"/><path d="M68.8,38A7,34 0 0 1 68.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M86.2,38A7,34 0 0 0 86.2,106" class="u" stroke-width="1.8"/><path d="M86.2,38A7,34 0 0 1 86.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M103.8,38A7,34 0 0 0 103.8,106" class="u" stroke-width="1.8"/><path d="M103.8,38A7,34 0 0 1 103.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M121.2,38A7,34 0 0 0 121.2,106" class="u" stroke-width="1.8"/><path d="M121.2,38A7,34 0 0 1 121.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M138.8,38A7,34 0 0 0 138.8,106" class="u" stroke-width="1.8"/><path d="M138.8,38A7,34 0 0 1 138.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M156.2,38A7,34 0 0 0 156.2,106" class="u" stroke-width="1.8"/><path d="M156.2,38A7,34 0 0 1 156.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M173.8,38A7,34 0 0 0 173.8,106" class="u" stroke-width="1.8"/><path d="M173.8,38A7,34 0 0 1 173.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M191.2,38A7,34 0 0 0 191.2,106" class="u" stroke-width="1.8"/><path d="M191.2,38A7,34 0 0 1 191.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M208.8,38A7,34 0 0 0 208.8,106" class="u" stroke-width="1.8"/><path d="M208.8,38A7,34 0 0 1 208.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M226.2,38A7,34 0 0 0 226.2,106" class="u" stroke-width="1.8"/><path d="M226.2,38A7,34 0 0 1 226.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M243.8,38A7,34 0 0 0 243.8,106" class="u" stroke-width="1.8"/><path d="M243.8,38A7,34 0 0 1 243.8,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M261.2,38A7,34 0 0 0 261.2,106" class="u" stroke-width="1.8"/><path d="M261.2,38A7,34 0 0 1 261.2,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M46,56L300,56" stroke="#E0B400" stroke-width="1.6"/><path d="M300,56L292,59.6L292,52.4Z" stroke="none" fill="#E0B400"/><path d="M46,72L300,72" stroke="#E0B400" stroke-width="1.6"/><path d="M300,72L292,75.6L292,68.4Z" stroke="none" fill="#E0B400"/><path d="M46,88L300,88" stroke="#E0B400" stroke-width="1.6"/><path d="M300,88L292,91.6L292,84.4Z" stroke="none" fill="#E0B400"/><path d="M68.8,106V150H40"/><path d="M261.3,106V150H292"/><path d="M40,150L56,150" stroke="currentColor"/><path d="M56,150L48,153.6L48,146.4Z" stroke="none" fill="currentColor"/><ellipse cx="24" cy="72" rx="9" ry="34" stroke-dasharray="3 3" stroke-width="1.2"/><path d="M155,128L66,128" stroke="currentColor" stroke-width="1"/><path d="M66,128L74,124.4L74,131.6Z" stroke="none" fill="currentColor"/><path d="M175,128L264,128" stroke="currentColor" stroke-width="1"/><path d="M264,128L256,131.6L256,124.4Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="36" y="140" text-anchor="end">I</text><text x="306" y="76" text-anchor="start" font-weight="bold">B</text><text x="24" y="28" text-anchor="middle">A</text><text x="165" y="24" text-anchor="middle">N turns</text><text x="165" y="132.5" text-anchor="middle">l</text></g></svg>
caption: Each of the N turns encloses the area A of a uniform field B.
part: 165, 72 | Uniform field inside | B = μ₀nI.
part: 265, 60 | One turn | Flux through it: BA.
```

:::formula Self-inductance of a long solenoid
$L=\mu_0n^2Al=\dfrac{\mu_0N^2A}{l}$; filled with a core of [[relative permeability|relative-permeability]] $\mu_r$: $L=\mu_r\mu_0n^2Al$
:::

:::skeleton Worked example: back emf
*The current in a 0.2 H coil falls from 5 A to 1 A in 0.04 s. Find the self-induced emf.*

$|\varepsilon|=L\dfrac{\Delta I}{\Delta t}$ [½]

$=0.2\times\dfrac{4}{0.04}=$ **20 V**, in the direction that tries to keep the current flowing [½]
:::

```ng-video
id: watch-inductors
title: What are inductors?(self-inductance) | Electromagnetic Induction | Class 12 | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=0H3Ru8O2zG0
channel: Khan Academy India - English
note: Then write $L=\mu_0 n^2 A l$ for a long solenoid and explain in one line why an inductor opposes a change in current.
```

```ng-derive
id: derive-solenoid-inductance
title: Derive the self-inductance of a long solenoid
prompt: Define self-inductance. Derive an expression for the self-inductance of a long solenoid of length $l$, cross-section $A$ and $N$ turns.
time: 5
check: Definition: $N\Phi=LI$ (or $\varepsilon=-L\,dI/dt$); unit henry | 1
check: $B=\mu_0\dfrac{N}{l}I$ inside the solenoid | 0.5
check: Flux linkage $N\Phi=N\cdot\mu_0\dfrac NlI\cdot A$ | 0.5
check: $L=\dfrac{\mu_0N^2A}{l}$ | 1
```

**In one breath:** A coil opposes changes in its own current with emf $-L\,dI/dt$; for a solenoid $L=\mu_0n^2Al$, so doubling the turns makes it four times larger.

## Energy in a magnetic field

*NCERT 6.7.2 (equation 6.17), Example 6.9*

To build up a current in an [[inductor]] you must push against the back emf. At current $i$ the power needed is $Li\,\frac{di}{dt}$. So in a time $dt$ the work is

$$dW=Li\,di$$

Add this from 0 to $I$:

:::formula Energy stored in an inductor
$U=\dfrac12LI^2$
:::

Compare $\tfrac12mv^2$: $L$ is the inertia, $I$ the velocity. Where is this energy? In the **field**. Put $L=\mu_0n^2Al$ and $I=B/\mu_0n$ into $\tfrac12LI^2$ and you get $\dfrac{B^2}{2\mu_0}\,Al$. $Al$ is the volume inside.

:::formula Magnetic energy density
$u_B=\dfrac{B^2}{2\mu_0}$;   compare the electric field: $u_E=\tfrac12\varepsilon_0E^2$
:::

Both go as the **square** of the field, and both hold for any field, not only in a solenoid or a capacitor.

<aside class="side-note"><b>Side note:</b> Air breaks down at about 3 × 10⁶ V m⁻¹, so an electric field in air can hold only about 40 J in a cubic metre. The 1.5 T field of a hospital MRI scanner holds about 900 000 J in the same space. The current that makes it runs in coils kept cold with liquid helium. In an emergency shutdown that energy turns to heat and boils the helium away, so the gas must be led out of the room through a pipe.</aside>

```ng-numerical
id: solenoid-inductance
title: Self-inductance of a solenoid
question: A solenoid of {{N}} turns, length {{l}} cm and cross-section {{A}} cm² carries {{I}} A. Find its self-inductance and the energy stored.
var: N | 100 | 1000 | 100
var: l | 10 | 50 | 10
var: A | 1 | 10 | 1
var: I | 1 | 5 | 1
let: L = 4*pi*1e-7*N^2*A*1e-4/(l/100)
answer: 0.5*L*I^2
unit: J
step: $L=\dfrac{\mu_0N^2A}{l}=\dfrac{4\pi\times10^{-7}\times{{N}}^2\times{{A}}\times10^{-4}}{ {{l/100}} }={{L}}$ H
step: $U=\tfrac12LI^2=\tfrac12\times{{L}}\times{{I}}^2=$ **{{0.5*L*I^2}} J**
```

```ng-graph
id: inductor-energy
title: Energy stored in an inductor
x: I (A) | 0 | 10
y: U (J) | 0 | 10
curve: U = ½LI² | 0.5*L*x^2
slider: L | $L$ (H) | 0.05 | 1 | 0.05 | 0.2
note: Like $\tfrac12mv^2$: $L$ plays mass, $I$ plays velocity.
```

**In one breath:** An inductor stores $\tfrac12LI^2$ in its magnetic field, $B^2/2\mu_0$ in every cubic metre.

## Mutual inductance

*NCERT 6.7.1 · Figure 6.12 · Exercise Q6.8*

Put two coils near each other. A changing current in one changes the flux through the other and induces an emf there. This is **mutual induction**, measured by the [[mutual inductance|mutual-inductance]] $M$; it is the principle of the [[transformer]].

:::formula Mutual inductance
$N_2\Phi_2=MI_1$;   $\varepsilon_2=-M\dfrac{dI_1}{dt}$ (and $M_{12}=M_{21}=M$)
:::

```ng-figure
id: ch06-coaxial
title: Two coaxial solenoids
svg:
<svg viewBox="0 0 340 176" role="img" aria-label="Two coaxial solenoids of the same length, the inner one of radius r1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M68.8,30A9,52 0 0 0 68.8,134" stroke-width="1.5"/><path d="M68.8,30A9,52 0 0 1 68.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M86.2,30A9,52 0 0 0 86.2,134" stroke-width="1.5"/><path d="M86.2,30A9,52 0 0 1 86.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M103.8,30A9,52 0 0 0 103.8,134" stroke-width="1.5"/><path d="M103.8,30A9,52 0 0 1 103.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M121.2,30A9,52 0 0 0 121.2,134" stroke-width="1.5"/><path d="M121.2,30A9,52 0 0 1 121.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M138.8,30A9,52 0 0 0 138.8,134" stroke-width="1.5"/><path d="M138.8,30A9,52 0 0 1 138.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M156.2,30A9,52 0 0 0 156.2,134" stroke-width="1.5"/><path d="M156.2,30A9,52 0 0 1 156.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M173.8,30A9,52 0 0 0 173.8,134" stroke-width="1.5"/><path d="M173.8,30A9,52 0 0 1 173.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M191.2,30A9,52 0 0 0 191.2,134" stroke-width="1.5"/><path d="M191.2,30A9,52 0 0 1 191.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M208.8,30A9,52 0 0 0 208.8,134" stroke-width="1.5"/><path d="M208.8,30A9,52 0 0 1 208.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M226.2,30A9,52 0 0 0 226.2,134" stroke-width="1.5"/><path d="M226.2,30A9,52 0 0 1 226.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M243.8,30A9,52 0 0 0 243.8,134" stroke-width="1.5"/><path d="M243.8,30A9,52 0 0 1 243.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M261.2,30A9,52 0 0 0 261.2,134" stroke-width="1.5"/><path d="M261.2,30A9,52 0 0 1 261.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M67.5,58A5,24 0 0 0 67.5,106" class="u" stroke-width="1.8"/><path d="M67.5,58A5,24 0 0 1 67.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M82.5,58A5,24 0 0 0 82.5,106" class="u" stroke-width="1.8"/><path d="M82.5,58A5,24 0 0 1 82.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M97.5,58A5,24 0 0 0 97.5,106" class="u" stroke-width="1.8"/><path d="M97.5,58A5,24 0 0 1 97.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M112.5,58A5,24 0 0 0 112.5,106" class="u" stroke-width="1.8"/><path d="M112.5,58A5,24 0 0 1 112.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M127.5,58A5,24 0 0 0 127.5,106" class="u" stroke-width="1.8"/><path d="M127.5,58A5,24 0 0 1 127.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M142.5,58A5,24 0 0 0 142.5,106" class="u" stroke-width="1.8"/><path d="M142.5,58A5,24 0 0 1 142.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M157.5,58A5,24 0 0 0 157.5,106" class="u" stroke-width="1.8"/><path d="M157.5,58A5,24 0 0 1 157.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M172.5,58A5,24 0 0 0 172.5,106" class="u" stroke-width="1.8"/><path d="M172.5,58A5,24 0 0 1 172.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M187.5,58A5,24 0 0 0 187.5,106" class="u" stroke-width="1.8"/><path d="M187.5,58A5,24 0 0 1 187.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M202.5,58A5,24 0 0 0 202.5,106" class="u" stroke-width="1.8"/><path d="M202.5,58A5,24 0 0 1 202.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M217.5,58A5,24 0 0 0 217.5,106" class="u" stroke-width="1.8"/><path d="M217.5,58A5,24 0 0 1 217.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M232.5,58A5,24 0 0 0 232.5,106" class="u" stroke-width="1.8"/><path d="M232.5,58A5,24 0 0 1 232.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M247.5,58A5,24 0 0 0 247.5,106" class="u" stroke-width="1.8"/><path d="M247.5,58A5,24 0 0 1 247.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M262.5,58A5,24 0 0 0 262.5,106" class="u" stroke-width="1.8"/><path d="M262.5,58A5,24 0 0 1 262.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M40,82L304,82" stroke="#E0B400" stroke-width="1.8"/><path d="M304,82L296,85.6L296,78.4Z" stroke="none" fill="#E0B400"/><path d="M283,82L283,58" stroke-width="1"/><path d="M283,58L285.7,64L280.3,64Z" stroke="none" fill="currentColor"/><path d="M100,24L92,34" stroke-width="1"/><path d="M48,100L66,98" stroke-width="1"/><path d="M155,158L62,158" stroke="currentColor" stroke-width="1"/><path d="M62,158L70,154.4L70,161.6Z" stroke="none" fill="currentColor"/><path d="M175,158L268,158" stroke="currentColor" stroke-width="1"/><path d="M268,158L260,161.6L260,154.4Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="310" y="86" text-anchor="start" font-weight="bold">B₂</text><text x="289" y="70" text-anchor="start">r₁</text><text x="166" y="20" text-anchor="middle">outer S₂: n₂, current I₂</text><text x="44" y="104" text-anchor="end">S₁</text><text x="44" y="120" text-anchor="end">(n₁)</text><text x="165" y="162.5" text-anchor="middle">l</text></g></svg>
caption: The field of the outer solenoid fills the inner one.
part: 72, 150 | Outer solenoid | Carries I₂ and makes B₂ = μ₀n₂I₂.
part: 190, 58 | Inner solenoid | Each turn encloses only πr₁².
part: 250, 82 | Field of the outer solenoid | Uniform across the inner one.
```

Take two long [[coaxial]] solenoids of the same length. A current $I_2$ in the outer one makes $B_2=\mu_0n_2I_2$ everywhere inside it. The inner solenoid's $n_1l$ turns each enclose $\pi r_1^2$ of that field.

:::formula Mutual inductance of coaxial solenoids
$M=\mu_0n_1n_2\pi r_1^2l$ ($r_1$ = radius of the inner solenoid)
:::

:::skeleton Answer skeleton: mutual inductance of coaxial solenoids (3 marks)
Diagram: inner solenoid $S_1$ (radius $r_1$, $n_1$) inside $S_2$ ($n_2$), length $l$ [½]

Current $I_2$ in $S_2$: $B_2=\mu_0n_2I_2$ inside [½]

Flux linked with $S_1$: $N_1\Phi_1=(n_1l)(\pi r_1^2)(\mu_0n_2I_2)$ [1]

$M_{12}=\dfrac{N_1\Phi_1}{I_2}=$ **$\mu_0n_1n_2\pi r_1^2l$** [1]
:::

:::tip Use the inner radius
In $M=\mu_0n_1n_2\pi r_1^2l$ the area is that of the **inner** solenoid, because the field of the outer one exists everywhere inside it, but the inner one only encloses its own cross-section.
:::

$M$ depends on the shape, distance and **tilt** of the coils, and on what lies between them. A [[soft-iron]] core multiplies it by $\mu_r$. Turn one coil until its plane lies along the other's field and $M$ falls to zero.

```ng-numerical
id: coaxial-mutual
title: Mutual inductance of coaxial solenoids
question: Two coaxial solenoids are {{l}} cm long. The inner one has radius {{r}} cm and {{n1}} turns per cm; the outer one has {{n2}} turns per cm. Find their mutual inductance.
var: l | 20 | 100 | 10
var: r | 1 | 5 | 1
var: n1 | 5 | 20 | 5
var: n2 | 5 | 20 | 5
answer: 4*pi*1e-7*(n1*100)*(n2*100)*pi*(r/100)^2*(l/100)*1000
unit: mH
step: $M=\mu_0n_1n_2\pi r_1^2l=4\pi\times10^{-7}\times{{n1*100}}\times{{n2*100}}\times\pi\times({{r/100}})^2\times{{l/100}}$ H
step: $M=$ **{{4*pi*1e-7*(n1*100)*(n2*100)*pi*(r/100)^2*(l/100)*1000}} mH**
```

```ng-derive
id: derive-mutual-inductance
title: Derive the mutual inductance of two coaxial solenoids
prompt: Derive the mutual inductance of two long coaxial solenoids of length $l$, the inner of radius $r_1$ with $n_1$ turns per unit length and the outer with $n_2$.
time: 5
check: Diagram; current $I_2$ in the outer gives $B_2=\mu_0n_2I_2$ inside | 1
check: Flux linkage with the inner: $(n_1l)(\pi r_1^2)(\mu_0n_2I_2)$ | 1
check: $M=\mu_0n_1n_2\pi r_1^2l$ | 1
```

<aside class="side-note"><b>Side note:</b> A cochlear implant has no wire through the skin. A coil worn behind the ear, held in place by a small magnet, carries a changing current; it induces an emf in a matching coil under the skin, which powers the implant and carries the sound signal. Mutual induction across a few millimetres of tissue keeps the skin closed and safe from infection.</aside>

```ng-video
id: watch-mutual
title: Mutual induction & inductance | Electromagnetic induction | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=9UVu7DvaNMk
channel: Khan Academy India - English
note: Then write the definition of $M$ and one line on why a steady current in the first coil gives nothing in the second.
```

```ng-compare
id: self-vs-mutual
title: Self-induction vs mutual induction
cols: Self-induction | Mutual induction
row: Coils involved | one | two
row: emf is induced by | a change in the coil's **own** current | a change in the current of the **neighbouring** coil
row: Formula | $\varepsilon=-L\dfrac{dI}{dt}$ | $\varepsilon_2=-M\dfrac{dI_1}{dt}$
row: Example | spark when switching off a coil | transformer
```

```ng-explain
id: explain-tilted-coils
prompt: Two flat coils lie face to face, close together. In two or three lines, say how their mutual inductance changes when (a) they are pulled apart, (b) one is turned through 90°, (c) an iron rod is pushed through both.
lines: 3
answer: (a) It falls, because less of the first coil's flux reaches the second. (b) It falls almost to zero, because the field now runs along the plane of the second coil. (c) It rises greatly, because iron multiplies the field and guides it through both coils.
```

**In one breath:** A changing current in one coil induces $-M\,dI/dt$ in its neighbour; for coaxial solenoids $M=\mu_0n_1n_2\pi r_1^2l$, the same either way round.

## The easy way round: a small coil in a big one

*NCERT 6.7.1, 6.7.2 (two coils together) · Example 6.8*

Why is it useful that $M_{12}=M_{21}$? Because one way round is often easy and the other nearly impossible. Put a tiny coil at the centre of a large one.

```ng-figure
id: ch06-two-coils
title: A small coil at the centre of a large one
svg:
<svg viewBox="0 0 364 212" role="img" aria-label="A small circular coil at the centre of a large one, face on, with the field of the large coil into the page" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="120" cy="110" r="92" stroke-width="3"/><circle cx="120" cy="110" r="20" class="u" stroke-width="3"/><path d="M116.5,106.5L123.5,113.5M116.5,113.5L123.5,106.5M106.5,99.5L113.5,106.5M106.5,106.5L113.5,99.5M126.5,99.5L133.5,106.5M126.5,106.5L133.5,99.5M106.5,113.5L113.5,120.5M106.5,120.5L113.5,113.5M126.5,113.5L133.5,120.5M126.5,120.5L133.5,113.5M169.1,125.7L176.1,132.7M169.1,132.7L176.1,125.7M140.2,157.3L147.2,164.3M140.2,164.3L147.2,157.3M97.3,159.1L104.3,166.1M97.3,166.1L104.3,159.1M65.7,130.2L72.7,137.2M65.7,137.2L72.7,130.2M63.9,87.3L70.9,94.3M63.9,94.3L70.9,87.3M92.8,55.7L99.8,62.7M92.8,62.7L99.8,55.7M135.7,53.9L142.7,60.9M135.7,60.9L142.7,53.9M167.3,82.8L174.3,89.8M167.3,89.8L174.3,82.8" class="u" stroke-width="1"/><path d="M118,18l-0,0"/><path d="M128,18L115,12.5V23.5Z" fill="currentColor" stroke="none"/><path d="M145,97L232,64M209,130L236,136" stroke-width="1"/><path d="M120,110L178.9,169.9" stroke="#E0B400" stroke-width="2"/><path d="M184.5,175.6L176.3,172.4L181.5,167.4Z" stroke="none" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="238" y="60" text-anchor="start">small coil: N₁, r₁</text><text x="238" y="78" text-anchor="start">emf ε₁</text><text x="238" y="140" text-anchor="start">large coil: N₂, r₂</text><text x="238" y="158" text-anchor="start">current I₂</text><text x="142" y="150" text-anchor="end" font-weight="bold">r₂</text></g></svg>
caption: Face on. The large coil sends its field into the page through the small one.
part: 92, 116 | Small coil | So small that the field across it is uniform.
part: 28, 110 | Large coil | Its current I₂ makes the field μ₀N₂I₂/2r₂ at the centre.
```

A current in the **small** coil makes a complicated field over the large one. So send the current through the **large** coil instead. Its field at the centre, $\mu_0N_2I_2/2r_2$, is almost uniform over the small coil.

:::formula Small coil at the centre of a large coil
$M=\dfrac{\mu_0\pi r_1^2N_1N_2}{2r_2}$ (for $r_1\ll r_2$)
:::

The same $M$ then answers the hard question, the emf in the large coil when the current in the small one changes.

**When both currents change,** the emfs add: $\varepsilon_1=-L_1\dfrac{dI_1}{dt}-M\dfrac{dI_2}{dt}$.

```ng-video
id: watch-concentric
title: Mutual inductance of two concentric coils | Electromagnetic induction | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=lw82uqtga_Q
channel: Khan Academy India - English
note: Then derive $M$ for one turn in each coil, on paper, and mark the step that needs $r_1\ll r_2$.
```

```ng-numerical
id: loop-in-solenoid
title: A small loop inside a long solenoid
question: A long solenoid has {{n}} turns per cm. A loop of area {{A}} cm² sits inside it, facing along the axis. The current changes by {{dI}} A in {{t}} s. Find the emf in the loop.
var: n | 10 | 40 | 5
var: A | 1 | 5 | 1
var: dI | 1 | 5 | 1
var: t | 0.1 | 0.5 | 0.1
answer: 4*pi*1e-7*n*100*A*1e-4*dI/t*1e6
unit: μV
step: $\Phi=\mu_0nIA$, so $\varepsilon=\mu_0nA\dfrac{\Delta I}{\Delta t}$
step: $\varepsilon=4\pi\times10^{-7}\times{{n*100}}\times{{A}}\times10^{-4}\times\dfrac{ {{dI}} }{ {{t}} }$
step: $\varepsilon=$ **{{4*pi*1e-7*n*100*A*1e-4*dI/t*1e6}} μV**
```

**In one breath:** The mutual inductance is the same in both directions, so send the current through the coil whose field is easy; a small coil inside a big one has $M=\mu_0\pi r_1^2N_1N_2/2r_2$.

## Turning a coil: the AC generator

*NCERT 6.8 · Figures 6.13, 6.14 · Example 6.10*

The third way to change the flux is to turn the coil. Turn it steadily and $\theta=\omega t$, so the flux linkage is $NBA\cos\omega t$ and

$$\varepsilon=NBA\,\omega\sin\omega t$$

```ng-figure
id: ch06-generator
title: Flux and emf as the coil turns
svg:
<svg viewBox="0 0 344 208" role="img" aria-label="A turning coil seen from the side at five angles, with curves of flux and emf against angle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22,20L61,20" class="u" stroke-width="1"/><path d="M66,20L61,22.2L61,17.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M22,48L61,48" class="u" stroke-width="1"/><path d="M66,48L61,50.2L61,45.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M44,14L44,54" stroke-width="4"/><path d="M44,34L55,34" stroke="currentColor" stroke-width="1.6"/><path d="M61,34L55,36.7L55,31.3Z" stroke="none" fill="currentColor"/><path d="M89.5,20L128.5,20" class="u" stroke-width="1"/><path d="M133.5,20L128.5,22.2L128.5,17.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M89.5,48L128.5,48" class="u" stroke-width="1"/><path d="M133.5,48L128.5,50.2L128.5,45.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M91.5,34L131.5,34" stroke-width="4"/><path d="M111.5,34L111.5,23" stroke="currentColor" stroke-width="1.6"/><path d="M111.5,17L114.2,23L108.8,23Z" stroke="none" fill="currentColor"/><path d="M157,20L196,20" class="u" stroke-width="1"/><path d="M201,20L196,22.2L196,17.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M157,48L196,48" class="u" stroke-width="1"/><path d="M201,48L196,50.2L196,45.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M179,54L179,14" stroke-width="4"/><path d="M179,34L168,34" stroke="currentColor" stroke-width="1.6"/><path d="M162,34L168,31.3L168,36.7Z" stroke="none" fill="currentColor"/><path d="M224.5,20L263.5,20" class="u" stroke-width="1"/><path d="M268.5,20L263.5,22.2L263.5,17.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M224.5,48L263.5,48" class="u" stroke-width="1"/><path d="M268.5,48L263.5,50.2L263.5,45.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M266.5,34L226.5,34" stroke-width="4"/><path d="M246.5,34L246.5,45" stroke="currentColor" stroke-width="1.6"/><path d="M246.5,51L243.8,45L249.2,45Z" stroke="none" fill="currentColor"/><path d="M292,20L331,20" class="u" stroke-width="1"/><path d="M336,20L331,22.2L331,17.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M292,48L331,48" class="u" stroke-width="1"/><path d="M336,48L331,50.2L331,45.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M314,14L314,54" stroke-width="4"/><path d="M314,34L325,34" stroke="currentColor" stroke-width="1.6"/><path d="M331,34L325,36.7L325,31.3Z" stroke="none" fill="currentColor"/><path d="M44,128L330,128" stroke="currentColor" stroke-width="1.4"/><path d="M338,128L330,131.6L330,124.4Z" stroke="none" fill="currentColor"/><path d="M44,184L44,78" stroke="currentColor" stroke-width="1.4"/><path d="M44,70L47.6,78L40.4,78Z" stroke="none" fill="currentColor"/><path d="M44,82L50,82.4L56,83.8L62,86L68,89L74,92.8L80,97.2L86,102.3L92,107.8L98,113.8L104,120L110,126.4L116,132.8L122,139.1L128,145.2L134,151L140,156.3L146,161.1L152,165.2L158,168.6L164,171.2L170,173L176,173.9L182,173.9L188,173L194,171.2L200,168.6L206,165.2L212,161.1L218,156.3L224,151L230,145.2L236,139.1L242,132.8L248,126.4L254,120L260,113.8L266,107.8L272,102.3L278,97.2L284,92.8L290,89L296,86L302,83.8L308,82.4L314,82" stroke-width="2.2"/><path d="M44,128L50,121.6L56,115.3L62,109.3L68,103.6L74,98.4L80,93.8L86,89.9L92,86.7L98,84.3L104,82.7L110,82L116,82.3L122,83.4L128,85.3L134,88.2L140,91.8L146,96L152,101L158,106.4L164,112.3L170,118.4L176,124.8L182,131.2L188,137.6L194,143.7L200,149.6L206,155L212,160L218,164.2L224,167.8L230,170.7L236,172.6L242,173.7L248,174L254,173.3L260,171.7L266,169.3L272,166.1L278,162.2L284,157.6L290,152.4L296,146.7L302,140.7L308,134.4L314,128" stroke="#E0B400" stroke-width="2.8"/><path d="M111.5,125v6M179,125v6M246.5,125v6M314,125v6"/><g fill="currentColor" stroke="none"><text x="44" y="200" text-anchor="middle">0°</text><text x="111.5" y="200" text-anchor="middle">90°</text><text x="179" y="200" text-anchor="middle">180°</text><text x="246.5" y="200" text-anchor="middle">270°</text><text x="314" y="200" text-anchor="middle">360°</text><text x="56" y="78" text-anchor="start">flux</text><text x="138.5" y="84" text-anchor="start" font-weight="bold">emf</text><text x="338" y="120" text-anchor="end">θ</text></g></svg>
caption: Top row: the coil edge on, with the arrow as its normal. Dark curve: flux. Gold: emf.
part: 78, 34 | 0°: facing the field | Flux greatest, emf zero.
part: 112, 82 | 90°: along the field | Flux zero, emf greatest.
part: 246, 154 | 270° | The emf is greatest again, but reversed.
```

The emf is greatest, $\varepsilon_0=NBA\omega$, when the flux is **zero**: there the coil's sides cut straight across the field. It reverses every half turn, so the current is an [[alternating current|alternating-current]]. In India it repeats 50 times a second.

The energy comes from whatever turns the shaft: falling water, or steam made with coal or nuclear fuel. The labelled machine, its [[slip rings|slip-ring]] and brushes are in [Chapter 7](#/12/science/physics/ch-07/read).

```ng-fill
id: generator-positions
title: Where is the coil?
cols: Plane of the coil | Flux | emf
row: At right angles to B | [[greatest]] | [[zero]]
row: Along B | [[zero]] | [[greatest]]
row: Half a turn later than "along B" | zero | [[greatest, reversed]]
```

**In one breath:** A coil turning at $\omega$ gives $NBA\omega\sin\omega t$: zero emf where the flux is greatest, greatest emf where the flux is zero.
