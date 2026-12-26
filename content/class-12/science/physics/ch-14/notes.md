# Ch 14 · Semiconductor Electronics: Materials, Devices and Simple Circuits

Every phone, computer and charger runs on [[semiconductors|semiconductor]]: solids that conduct a little, and whose conduction we can control. This chapter goes from a pure crystal to a working charger. Carry one question through all of it: ***are there free carriers here, and can they get across?*** A pure crystal has too few carriers. Doping supplies them. A junction puts up a wall. A battery lowers or raises the wall. That is a diode, and a diode turns AC into DC.

*Read beside the book:* [NCERT Physics Part II, Chapter 14](https://ncert.nic.in/textbook.php?leph2=6-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Resistivity, and why a metal resists** (Ch 3).
- **Energy levels of electrons in atoms** (Ch 12).
- **Potential difference, and field = V ÷ d** (Ch 2).
- **AC, its peak and its frequency** (Ch 7).
:::

## Between a metal and an insulator

*NCERT 14.1, 14.2 "On the basis of conductivity"*

Sort solids by [[resistivity]] and they spread over 27 powers of ten. Few properties of matter cover such a range.

```ng-figure
id: ch14-scale
title: Twenty-seven powers of ten
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="Resistivity of metals, semiconductors and insulators on a scale of powers of ten" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="22" y="26" width="66.7" height="16" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><rect x="22" y="26" width="66.7" height="16" class="u"/><rect x="55.3" y="62" width="122.2" height="16" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><rect x="55.3" y="62" width="122.2" height="16" class="u"/><rect x="233.1" y="98" width="88.9" height="16" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><rect x="233.1" y="98" width="88.9" height="16" class="u"/><text x="96.7" y="39" text-anchor="start" fill="currentColor" stroke="none">metals</text><text x="185.6" y="75" text-anchor="start" fill="currentColor" stroke="none">semiconductors</text><text x="225.1" y="111" text-anchor="end" fill="currentColor" stroke="none">insulators</text><circle cx="24.2" cy="34" r="4" fill="#E0B400" stroke="none"/><circle cx="148.2" cy="70" r="4" fill="#E0B400" stroke="none"/><circle cx="244.2" cy="106" r="4" fill="#E0B400" stroke="none"/><path d="M14,132L329,132" stroke-width="1.6"/><path d="M336,132L329,135.3L329,128.7Z" fill="currentColor" stroke="none"/><path d="M22,128L22,136"/><text x="22" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">−8</tspan></text><path d="M66.4,128L66.4,136"/><text x="66.4" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">−4</tspan></text><path d="M110.9,128L110.9,136"/><text x="110.9" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">0</tspan></text><path d="M155.3,128L155.3,136"/><text x="155.3" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">4</tspan></text><path d="M199.8,128L199.8,136"/><text x="199.8" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">8</tspan></text><path d="M244.2,128L244.2,136"/><text x="244.2" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">12</tspan></text><path d="M288.7,128L288.7,136"/><text x="288.7" y="152" text-anchor="middle" fill="currentColor" stroke="none">10<tspan font-size="10" dy="-5">16</tspan></text><text x="172" y="172" text-anchor="middle" fill="currentColor" stroke="none">resistivity in Ω m</text></svg>
caption: Each step along the line is a factor of ten. Doping can slide a semiconductor along its bar; a metal or an insulator stays where it is.
part: 23.9, 34 | Copper | About 10⁻⁸ Ω m.
part: 148.2, 70 | Pure silicon | About 2 × 10³ Ω m at room temperature.
part: 244.2, 106 | Glass | Around 10¹² Ω m; it varies with the type.
```

Semiconductors come in two kinds. **Elemental** ones are silicon and germanium. **Compound** ones include GaAs, CdS and InP.

Before them, electronics ran on glass [[vacuum tubes|vacuum-tube]], where a red-hot wire boiled electrons into empty space. They were bulky and burnt out. In a semiconductor the carriers are already inside the solid, so nothing has to be heated and a volt or two is enough.

<aside class="side-note"><b>Side note:</b> Low power is what lets electronics go inside the body. The circuits of a heart pacemaker draw only ten or twenty microamperes, so one small battery lasts for years.</aside>

```ng-fill
id: name-the-solid
title: Metal, semiconductor or insulator?
cols: Resistivity | The solid is
row: $5\times10^{-8}$ Ω m | [[a metal]]
row: $0.5$ Ω m | [[a semiconductor]]
row: $10^{14}$ Ω m | [[an insulator]]
row: $2\times10^{3}$ Ω m | [[a semiconductor (silicon)]]
```

**In one breath:** Metals have very low resistivity, insulators very high, semiconductors in between. Semiconductors may be elements (Si, Ge) or compounds (GaAs, CdS).

## Energy bands: conductors, insulators and semiconductors

*NCERT 14.2 "On the basis of energy bands" · Figs 14.1, 14.2 · Point to Ponder 1*

In an isolated atom, electrons occupy sharp energy levels. In a crystal, billions of atoms sit close together, and each level spreads into a **[[band|energy-band]]** of very closely spaced levels. Two bands matter:

- The **[[valence band|valence-band]]** holds the valence electrons. At absolute zero it is completely full.
- The **[[conduction band|conduction-band]]** is the next band above. Electrons in it are free to move and carry current.

Between them there may be a **forbidden energy gap** ([[band gap|band-gap]]) $E_g$ where no electron energy is allowed. A full band carries no current: as in a packed car park, nothing can move until there is an empty space.

```ng-figure
id: ch14-bands
title: Energy bands
svg:
<svg viewBox="0 0 400 176" role="img" aria-label="Energy bands of a conductor, an insulator and a semiconductor" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u uf" d="M20,40L120,40L120,95L20,95Z" fill-opacity="0.15"/><path class="u uf" d="M20,80L120,80L120,140L20,140Z" fill-opacity="0.35"/><path class="u uf" d="M150,30L250,30L250,60.0L150,60.0Z" fill-opacity="0.15"/><path class="u uf" d="M150,120.0L250,120.0L250,150L150,150Z" fill-opacity="0.35"/><path d="M235,62L235,118"/><path d="M235,118L233.8,115.3L236.2,115.3Z" fill="currentColor" stroke="none"/><path d="M235,62L236.2,64.7L233.8,64.7Z" fill="currentColor" stroke="none"/><path class="u uf" d="M280,30L380,30L380,79.0L280,79.0Z" fill-opacity="0.15"/><path class="u uf" d="M280,101.0L380,101.0L380,150L280,150Z" fill-opacity="0.35"/><path d="M365,81L365,99"/><path d="M365,99L363.8,96.3L366.2,96.3Z" fill="currentColor" stroke="none"/><path d="M365,81L366.2,83.7L363.8,83.7Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="70" y="60" font-size="12.5">CB</text><text x="70" y="125" font-size="12.5">VB</text><text x="70" y="89" font-size="12.5">overlap</text><text x="70" y="168" font-size="12.5">conductor</text><text x="200" y="49" font-size="12.5">CB</text><text x="200" y="139" font-size="12.5">VB</text><text x="230" y="94" text-anchor="end" font-size="12.5">E<tspan font-size="9" dy="3">g</tspan><tspan dy="-3">&#8203;</tspan> &gt; 3 eV</text><text x="200" y="168" font-size="12.5">insulator</text><text x="330" y="58.5" font-size="12.5">CB</text><text x="330" y="129.5" font-size="12.5">VB</text><text x="360" y="94" text-anchor="end" font-size="12.5">E<tspan font-size="9" dy="3">g</tspan><tspan dy="-3">&#8203;</tspan> &lt; 3 eV</text><text x="330" y="168" font-size="12.5">semiconductor</text></g></svg>
caption: Conductor: valence and conduction bands overlap. Insulator: wide forbidden gap (over 3 eV). Semiconductor: small gap (Si 1.1 eV, Ge 0.7 eV), so some electrons cross it at room temperature.
part: 104, 118 | Conductor: overlap | Bands overlap, so many free electrons.
part: 135, 90 | Insulator: wide gap | $E_{g}$ greater than 3 eV.
part: 265, 90 | Semiconductor: small gap | Si 1.1 eV; heat can bridge it.
```

- **[[Conductors|conductor]]** (metals): the bands overlap, or the conduction band is partly filled, so plenty of electrons are free.
- **[[Insulators|insulator]]**: $E_g>3$ eV. Heat cannot lift electrons across, so there are practically no free carriers.
- **Semiconductors**: $E_g<3$ eV. At 0 K they are insulators; at room temperature a few electrons cross.

Why is the lower band exactly full? In $N$ silicon atoms the outer shells offer $8N$ places for $4N$ electrons. They split into two bands of $4N$ each.

```ng-video
id: watch-bands
title: Conductors, insulators, and semiconductors | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=y865nLVyQsY
channel: Khan Academy India - English
note: Then draw the three band diagrams side by side from memory and write the gap of each under it.
```

```ng-fill
id: band-gaps
title: Energy gaps
cols: Material | Bands | Energy gap
row: Metal | [[overlap]] | none
row: Diamond | wide gap | [[over 3 eV]]
row: Silicon | small gap | [[1.1 eV]]
row: Germanium | small gap | [[0.7 eV]]
```

**In one breath:** In solids, levels spread into bands; conductors have overlapping bands, insulators a gap over 3 eV, semiconductors a small gap (Si 1.1 eV) that heat can bridge.

## Why the size of the gap decides everything

*NCERT 14.2 · Example 14.1 · Exercise Q14.3*

Carbon (as diamond), silicon and germanium stand in one column of the periodic table and build the same crystal. Yet diamond insulates and the others do not. The outer electrons of carbon are in the second shell, close to the nucleus and tightly held. In silicon they are in the third, in germanium in the fourth. Farther out means easier to free, so the gap shrinks: **5.4 eV, 1.1 eV, 0.7 eV**. In tin, one row lower, it is zero, and tin is a metal.

At room temperature the typical thermal energy is only about 0.026 eV. A rare electron collects forty times that and crosses silicon's gap; practically none collects two hundred times and crosses diamond's.

**Heating** now makes sense. In a metal the number of free electrons is fixed, and heat only makes them collide more often, so its resistance *rises*. In a semiconductor heat makes new carriers, and that wins easily: its resistance *falls*. A [[thermistor]] uses this.

```ng-graph
id: heat-metal-vs-semi
title: Warm it and watch the resistance
x: temperature (°C) | 0 | 100
y: R ÷ R at 20 °C | 0 | 3
curve: semiconductor | min(3, exp(Eg*5802*(1/(x+273)-1/293)))
curve: metal | 1+0.004*(x-20)
slider: Eg | energy gap (eV) | 0.3 | 1.1 | 0.1 | 0.7
preset: Germanium | Eg=0.7
preset: Silicon | Eg=1.1
note: The metal climbs slowly in a straight line; the semiconductor drops steeply, and more steeply when the gap is wider. (Shape only: the formula of the curve is not in the syllabus.)
```

<aside class="side-note"><b>Side note:</b> A digital fever thermometer has a tiny semiconductor bead at its tip. Its resistance changes by a few per cent for each degree, and the chip turns that into a reading near 37 °C.</aside>

```ng-explain
id: why-heat-helps
prompt: A copper wire and a silicon crystal are both warmed by 50 °C. In three lines, say what happens to the resistance of each, and why.
lines: 3
answer: The copper's resistance rises: its number of free electrons does not change, but they collide more often. The silicon's resistance falls: heat breaks more bonds, and the extra electrons and holes matter far more than the extra collisions.
```

**In one breath:** Same crystal, different gap: diamond 5.4 eV, silicon 1.1 eV, germanium 0.7 eV, tin 0. Heat makes a metal resist more and a semiconductor resist less.

## Intrinsic semiconductors: electrons and holes

*NCERT 14.3 · Figs 14.3 to 14.6 · Equation 14.1*

Pure silicon and germanium are **[[intrinsic semiconductors|intrinsic-semiconductor]]**. Each atom has four valence electrons and forms four [[covalent bonds|covalent-bond]] with its neighbours. Near 0 K every bond is whole, no electron is free, and the crystal insulates.

Warm it, and here and there a bond breaks. One electron goes free. It leaves behind a vacancy, a **[[hole]]**, which behaves like a positive charge.

```ng-figure
id: ch14-intrinsic
title: One broken bond, two carriers
svg:
<svg viewBox="0 0 344 194" role="img" aria-label="Silicon lattice with one broken bond: a free electron and a hole" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M54,30L88,30" stroke-width="1" stroke-opacity="0.45"/><path d="M54,38L88,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M36,48L36,82" stroke-width="1" stroke-opacity="0.45"/><path d="M44,48L44,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M116,30L150,30" stroke-width="1" stroke-opacity="0.45"/><path d="M116,38L150,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M98,48L98,82" stroke-width="1" stroke-opacity="0.45"/><path d="M106,48L106,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M160,48L160,82" stroke-width="1" stroke-opacity="0.45"/><path d="M168,48L168,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M54,92L88,92" stroke-width="1" stroke-opacity="0.45"/><path d="M54,100L88,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="100" r="3.2" fill="currentColor" stroke="none"/><path d="M36,110L36,144" stroke-width="1" stroke-opacity="0.45"/><path d="M44,110L44,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M116,92L150,92" stroke-width="1" stroke-opacity="0.45"/><path d="M116,100L150,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="100" r="4.6" stroke="#E0B400" stroke-width="2"/><path d="M98,110L98,144" stroke-width="1" stroke-opacity="0.45"/><path d="M106,110L106,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M160,110L160,144" stroke-width="1" stroke-opacity="0.45"/><path d="M168,110L168,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M54,154L88,154" stroke-width="1" stroke-opacity="0.45"/><path d="M54,162L88,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M116,154L150,154" stroke-width="1" stroke-opacity="0.45"/><path d="M116,162L150,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M26,38L14,38" stroke-width="1" stroke-opacity="0.45"/><path d="M26,30L14,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,30L190,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,38L190,38" stroke-width="1" stroke-opacity="0.45"/><path d="M44,20L44,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,20L36,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,172L36,184" stroke-width="1" stroke-opacity="0.45"/><path d="M44,172L44,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,100L14,100" stroke-width="1" stroke-opacity="0.45"/><path d="M26,92L14,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,92L190,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,100L190,100" stroke-width="1" stroke-opacity="0.45"/><path d="M106,20L106,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,20L98,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,172L98,184" stroke-width="1" stroke-opacity="0.45"/><path d="M106,172L106,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,162L14,162" stroke-width="1" stroke-opacity="0.45"/><path d="M26,154L14,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,154L190,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,162L190,162" stroke-width="1" stroke-opacity="0.45"/><path d="M168,20L168,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,20L160,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,172L160,184" stroke-width="1" stroke-opacity="0.45"/><path d="M168,172L168,184" stroke-width="1" stroke-opacity="0.45"/><circle cx="40" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="34" r="14" stroke-width="1.2"/><text x="40" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="34" r="14" stroke-width="1.2"/><text x="102" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="34" r="14" stroke-width="1.2"/><text x="164" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="96" r="14" stroke-width="1.2"/><text x="40" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="96" r="14" stroke-width="1.2"/><text x="102" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="96" r="14" stroke-width="1.2"/><text x="164" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="158" r="14" stroke-width="1.2"/><text x="40" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="158" r="14" stroke-width="1.2"/><text x="102" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="158" r="14" stroke-width="1.2"/><text x="164" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><path d="M142,93L147.6,77.6" stroke="#E0B400" stroke-width="1.8"/><path d="M150,71L150.7,78.7L144.5,76.5Z" fill="#E0B400" stroke="none"/><circle cx="151.5" cy="64" r="4" fill="#E0B400" stroke="none"/><path d="M159,64L212,64" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="68" text-anchor="start" fill="currentColor" stroke="none">free electron</text><path d="M141,108L147,127L212,127" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="131" text-anchor="start" fill="currentColor" stroke="none">hole</text></svg>
caption: Each circle is a silicon atom without its four valence electrons (charge +4). Each pair of dots is a bond. Heat has broken one bond.
part: 314, 61 | Free electron | Shaken out of its bond by heat. It can go anywhere.
part: 262, 127 | Hole | The place the electron left. It acts as a charge +e.
part: 71, 141 | A whole bond | Two shared electrons, one from each atom.
```

In a pure crystal every free electron leaves one hole, so the numbers are equal:

:::formula Carrier concentrations
Intrinsic: $n_e=n_h=n_i$

Doped (in equilibrium): $n_en_h=n_i^2$
:::

For silicon at room temperature $n_i=1.5\times10^{16}$ per m³. With $5\times10^{28}$ atoms per m³, that is one pair for about three million million atoms.

Pairs are being made all the time, and all the time free electrons fall back into holes ([[recombination|carrier-recombination]]). At a steady temperature the two rates are equal, so the number stays the same.

```ng-video
id: watch-recombination
title: Generation and recombination in semiconductors| Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=oCjzjB2J9Dg
channel: Khan Academy India - English
note: Then write in two lines why the number of electron–hole pairs stays constant though pairs are made every second.
```

```ng-fill
id: intrinsic-check
title: Pure silicon at two temperatures
cols: Question | Answer
row: Free electrons at 0 K | [[none]]
row: At 0 K it behaves as | [[an insulator]]
row: At 300 K, electrons compared with holes | [[equal numbers]]
row: Where the free electrons came from | [[broken covalent bonds]]
```

**In one breath:** In pure silicon, broken bonds give equal numbers of free electrons and holes; holes act as positive carriers. Pairs form and recombine at the same rate.

## How a hole moves

*NCERT 14.3 · Fig 14.5 · Equation 14.2*

A hole is not a particle, so how can it travel? Think of one empty seat in a full row: as people shift along, the empty seat moves the other way.

```ng-steps
id: hole-moves
title: The empty place moves
svg:
<svg viewBox="0 0 344 184" role="img" aria-label="A row of six bonds: an electron leaves a hole, neighbours fill it in turn, and the hole moves to the right" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><rect x="21" y="15" width="30" height="22" stroke-width="1"/><circle cx="36" cy="26" r="5" fill="currentColor" stroke="none"/><rect x="65" y="15" width="30" height="22" stroke-width="1"/><circle cx="80" cy="26" r="5" fill="currentColor" stroke="none"/><rect x="109" y="15" width="30" height="22" stroke-width="1"/><circle cx="124" cy="26" r="5" fill="currentColor" stroke="none"/><rect x="153" y="15" width="30" height="22" stroke-width="1"/><circle cx="168" cy="26" r="5" fill="currentColor" stroke="none"/><rect x="197" y="15" width="30" height="22" stroke-width="1"/><circle cx="212" cy="26" r="5" fill="currentColor" stroke="none"/><rect x="241" y="15" width="30" height="22" stroke-width="1"/><circle cx="256" cy="26" r="5" fill="currentColor" stroke="none"/></g><g data-step="2"><rect x="21" y="61" width="30" height="22" stroke-width="1"/><circle cx="36" cy="72" r="5" fill="currentColor" stroke="none"/><rect x="65" y="61" width="30" height="22" stroke-width="1"/><circle cx="80" cy="72" r="6" stroke="#E0B400" stroke-width="2.2"/><rect x="109" y="61" width="30" height="22" stroke-width="1"/><circle cx="124" cy="72" r="5" fill="currentColor" stroke="none"/><rect x="153" y="61" width="30" height="22" stroke-width="1"/><circle cx="168" cy="72" r="5" fill="currentColor" stroke="none"/><rect x="197" y="61" width="30" height="22" stroke-width="1"/><circle cx="212" cy="72" r="5" fill="currentColor" stroke="none"/><rect x="241" y="61" width="30" height="22" stroke-width="1"/><circle cx="256" cy="72" r="5" fill="currentColor" stroke="none"/></g><g data-step="3"><rect x="21" y="107" width="30" height="22" stroke-width="1"/><circle cx="36" cy="118" r="5" fill="currentColor" stroke="none"/><rect x="65" y="107" width="30" height="22" stroke-width="1"/><circle cx="80" cy="118" r="5" fill="currentColor" stroke="none"/><rect x="109" y="107" width="30" height="22" stroke-width="1"/><circle cx="124" cy="118" r="6" stroke="#E0B400" stroke-width="2.2"/><rect x="153" y="107" width="30" height="22" stroke-width="1"/><circle cx="168" cy="118" r="5" fill="currentColor" stroke="none"/><rect x="197" y="107" width="30" height="22" stroke-width="1"/><circle cx="212" cy="118" r="5" fill="currentColor" stroke="none"/><rect x="241" y="107" width="30" height="22" stroke-width="1"/><circle cx="256" cy="118" r="5" fill="currentColor" stroke="none"/><path d="M120,82L93.4,103.6" stroke="#E0B400" stroke-width="1.6"/><path d="M88,108L91.4,101L95.5,106.1Z" fill="#E0B400" stroke="none"/></g><g data-step="4"><rect x="21" y="153" width="30" height="22" stroke-width="1"/><circle cx="36" cy="164" r="5" fill="currentColor" stroke="none"/><rect x="65" y="153" width="30" height="22" stroke-width="1"/><circle cx="80" cy="164" r="5" fill="currentColor" stroke="none"/><rect x="109" y="153" width="30" height="22" stroke-width="1"/><circle cx="124" cy="164" r="5" fill="currentColor" stroke="none"/><rect x="153" y="153" width="30" height="22" stroke-width="1"/><circle cx="168" cy="164" r="6" stroke="#E0B400" stroke-width="2.2"/><rect x="197" y="153" width="30" height="22" stroke-width="1"/><circle cx="212" cy="164" r="5" fill="currentColor" stroke="none"/><rect x="241" y="153" width="30" height="22" stroke-width="1"/><circle cx="256" cy="164" r="5" fill="currentColor" stroke="none"/><path d="M164,128L137.4,149.6" stroke="#E0B400" stroke-width="1.6"/><path d="M132,154L135.4,147L139.5,152.1Z" fill="#E0B400" stroke="none"/></g><g data-step="1"><text x="294" y="30" text-anchor="start" fill="currentColor" stroke="none">full</text></g><g data-step="2"><text x="294" y="76" text-anchor="start" fill="currentColor" stroke="none">hole</text></g><g data-step="3"><text x="294" y="122" text-anchor="start" fill="currentColor" stroke="none">moves</text></g><g data-step="4"><text x="294" y="168" text-anchor="start" fill="currentColor" stroke="none">again</text></g></svg>
step: Each box is a bond with its electron. All are full: **nothing can move**.
step: Heat frees one electron. Its bond is now empty: **a hole**.
step: The electron of the next bond jumps **left** into the hole. The hole is now one place to the **right**.
step: It happens again. Bound electrons shift left, and the hole travels right.
```

The electron set free in step 2 takes no part in this. It wanders off on its own. So there are two streams. In a field, free electrons drift towards the positive end and holes towards the negative end. Opposite charges moving in opposite directions carry current the **same** way, and the two currents add:

$$I=I_e+I_h$$

Holes are slower, since each step is a jump from bond to bond.

:::tip A hole is not a positron or a proton
It is a missing electron in a bond. Nothing positive leaves its atom: only electrons ever move.
:::

```ng-explain
id: hole-in-words
prompt: A silicon bar has its left end joined to + and its right end to −. In three lines, say which way the holes, the free electrons and the conventional current go.
lines: 3
answer: Holes drift right, towards the negative end. Free electrons drift left, towards the positive end. Both give a conventional current to the right, so the two currents add.
```

**In one breath:** A bound electron fills the hole and leaves a new one behind, so the hole moves the opposite way. Electron and hole currents add: I = Iₑ + Iₕ.

## Doping: one atom in a million

*NCERT 14.4*

The conductivity of pure silicon is too low to be useful. The cure is **[[doping]]**: replace about one silicon atom in a million by an atom of another element, a **[[dopant]]**. The crystal is then an [[extrinsic semiconductor|extrinsic-semiconductor]].

One in a million sounds like nothing. Of $5\times10^{28}$ atoms per m³, one in a million is $5\times10^{22}$, and each gives one carrier. Heat alone gave $1.5\times10^{16}$. **The carriers have gone up about three million times**, while the crystal still looks and weighs the same.

The dopant must sit in the lattice without bending it, so its atom should be nearly the size of the atom it replaces. That is why dopants come from the neighbouring groups of the periodic table:

- **group 15**, five valence electrons: P, As, Sb
- **group 13**, three valence electrons: B, Al, Ga, In

```ng-fill
id: doping-sum
title: How far does a pinch go?
cols: In 1 m³ of silicon | How many
row: Atoms | [[5 × 10²⁸]]
row: Free electrons made by heat (300 K) | [[1.5 × 10¹⁶]]
row: Dopant atoms at 1 in a million | [[5 × 10²²]]
row: Dopant atoms at 1 in 10 million | [[5 × 10²¹]]
```

**In one breath:** Doping swaps about one atom in a million for one of nearly the same size with five or three valence electrons, and raises the number of carriers millions of times.

## n-type: one electron to spare

*NCERT 14.4 (i) · Fig 14.7 · Equation 14.3 · Exercise Q14.1*

Put a **pentavalent** atom (phosphorus, arsenic, antimony) in silicon. Four of its five valence electrons form the four bonds. The fifth has no bond to join.

```ng-figure
id: ch14-n-lattice
title: A phosphorus atom in silicon
svg:
<svg viewBox="0 0 344 194" role="img" aria-label="Silicon lattice with one phosphorus atom, whose fifth electron is not in any bond" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M54,30L88,30" stroke-width="1" stroke-opacity="0.45"/><path d="M54,38L88,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M36,48L36,82" stroke-width="1" stroke-opacity="0.45"/><path d="M44,48L44,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M116,30L150,30" stroke-width="1" stroke-opacity="0.45"/><path d="M116,38L150,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M98,48L98,82" stroke-width="1" stroke-opacity="0.45"/><path d="M106,48L106,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M160,48L160,82" stroke-width="1" stroke-opacity="0.45"/><path d="M168,48L168,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M54,92L88,92" stroke-width="1" stroke-opacity="0.45"/><path d="M54,100L88,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="100" r="3.2" fill="currentColor" stroke="none"/><path d="M36,110L36,144" stroke-width="1" stroke-opacity="0.45"/><path d="M44,110L44,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M116,92L150,92" stroke-width="1" stroke-opacity="0.45"/><path d="M116,100L150,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="100" r="3.2" fill="currentColor" stroke="none"/><path d="M98,110L98,144" stroke-width="1" stroke-opacity="0.45"/><path d="M106,110L106,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M160,110L160,144" stroke-width="1" stroke-opacity="0.45"/><path d="M168,110L168,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M54,154L88,154" stroke-width="1" stroke-opacity="0.45"/><path d="M54,162L88,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M116,154L150,154" stroke-width="1" stroke-opacity="0.45"/><path d="M116,162L150,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M26,38L14,38" stroke-width="1" stroke-opacity="0.45"/><path d="M26,30L14,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,30L190,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,38L190,38" stroke-width="1" stroke-opacity="0.45"/><path d="M44,20L44,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,20L36,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,172L36,184" stroke-width="1" stroke-opacity="0.45"/><path d="M44,172L44,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,100L14,100" stroke-width="1" stroke-opacity="0.45"/><path d="M26,92L14,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,92L190,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,100L190,100" stroke-width="1" stroke-opacity="0.45"/><path d="M106,20L106,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,20L98,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,172L98,184" stroke-width="1" stroke-opacity="0.45"/><path d="M106,172L106,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,162L14,162" stroke-width="1" stroke-opacity="0.45"/><path d="M26,154L14,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,154L190,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,162L190,162" stroke-width="1" stroke-opacity="0.45"/><path d="M168,20L168,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,20L160,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,172L160,184" stroke-width="1" stroke-opacity="0.45"/><path d="M168,172L168,184" stroke-width="1" stroke-opacity="0.45"/><circle cx="40" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="34" r="14" stroke-width="1.2"/><text x="40" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="34" r="14" stroke-width="1.2"/><text x="102" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="34" r="14" stroke-width="1.2"/><text x="164" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="96" r="14" stroke-width="1.2"/><text x="40" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="96" r="14" fill="#E0B400" fill-opacity="0.3" stroke="#E0B400" stroke-width="2"/><text x="102" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+5</text><circle cx="164" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="96" r="14" stroke-width="1.2"/><text x="164" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="158" r="14" stroke-width="1.2"/><text x="40" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="158" r="14" stroke-width="1.2"/><text x="102" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="158" r="14" stroke-width="1.2"/><text x="164" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="124" cy="74" r="4.4" fill="#E0B400" stroke="none"/><path d="M133,69L212,69" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="68" text-anchor="start" fill="currentColor" stroke="none">the fifth electron</text><text x="216" y="85" text-anchor="start" fill="currentColor" stroke="none">has no bond</text><path d="M113,107L126,127L212,127" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="131" text-anchor="start" fill="currentColor" stroke="none">phosphorus</text></svg>
caption: The fifth electron is held by only about 0.05 eV, against 1.1 eV for one in a bond. At room temperature it is free.
part: 304, 127 | Donor atom | Charge +5 with its valence electrons removed; one more than silicon's +4.
part: 330, 68 | Fifth electron | In no bond, so almost any warmth sets it free.
```

So each dopant atom gives one conduction electron. It is a **[[donor]]**. Electrons are now the **[[majority carriers|majority-carrier]]**, and the few holes made by heat are the **[[minority carriers|minority-carrier]]**: $n_e\gg n_h$. The name *n-type* comes from the **n**egative carriers.

:::tip Doped semiconductors are neutral
An n-type crystal has many free electrons but is **electrically neutral**: each free electron came from a donor atom that is left as a fixed positive ion. The same goes for p-type with negative acceptor ions.
:::

```ng-video
id: watch-n-type
title: Extrinsic semiconductors N-type | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=rJfOWb7zKmw
channel: Khan Academy India - English
note: Then draw a silicon lattice with one phosphorus atom and its fifth electron, and a second one with a boron atom and its hole.
```

```ng-explain
id: n-type-neutral
prompt: A friend says, "n-type silicon is full of extra electrons, so it must be negatively charged." Put it right in three lines.
lines: 3
answer: The atoms that went in were neutral, so the crystal is neutral. When the fifth electron of a donor goes free, a fixed positive ion stays behind. For every extra free electron there is one such ion.
```

**In one breath:** A pentavalent donor gives one free electron each; electrons are the majority carriers. The donor stays as a fixed positive ion, so the crystal is neutral.

## p-type: one bond with a gap

*NCERT 14.4 (ii) · Fig 14.8 · Equation 14.4 · Exercise Q14.2*

Now put in a **trivalent** atom (boron, aluminium, gallium, indium). Three electrons make three bonds. The fourth bond is one electron short: it comes with a hole ready made.

```ng-figure
id: ch14-p-lattice
title: A boron atom in silicon
svg:
<svg viewBox="0 0 344 194" role="img" aria-label="Silicon lattice with one boron atom, which leaves one bond an electron short" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M54,30L88,30" stroke-width="1" stroke-opacity="0.45"/><path d="M54,38L88,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M36,48L36,82" stroke-width="1" stroke-opacity="0.45"/><path d="M44,48L44,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M116,30L150,30" stroke-width="1" stroke-opacity="0.45"/><path d="M116,38L150,38" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="30" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M98,48L98,82" stroke-width="1" stroke-opacity="0.45"/><path d="M106,48L106,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M160,48L160,82" stroke-width="1" stroke-opacity="0.45"/><path d="M168,48L168,82" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="58" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="72" r="3.2" fill="currentColor" stroke="none"/><path d="M54,92L88,92" stroke-width="1" stroke-opacity="0.45"/><path d="M54,100L88,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="100" r="3.2" fill="currentColor" stroke="none"/><path d="M36,110L36,144" stroke-width="1" stroke-opacity="0.45"/><path d="M44,110L44,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="36" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="44" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M116,92L150,92" stroke-width="1" stroke-opacity="0.45"/><path d="M116,100L150,100" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="100" r="4.6" stroke="#E0B400" stroke-width="2"/><path d="M98,110L98,144" stroke-width="1" stroke-opacity="0.45"/><path d="M106,110L106,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="98" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="106" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M160,110L160,144" stroke-width="1" stroke-opacity="0.45"/><path d="M168,110L168,144" stroke-width="1" stroke-opacity="0.45"/><circle cx="160" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="168" cy="134" r="3.2" fill="currentColor" stroke="none"/><path d="M54,154L88,154" stroke-width="1" stroke-opacity="0.45"/><path d="M54,162L88,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="64" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="78" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M116,154L150,154" stroke-width="1" stroke-opacity="0.45"/><path d="M116,162L150,162" stroke-width="1" stroke-opacity="0.45"/><circle cx="126" cy="154" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="162" r="3.2" fill="currentColor" stroke="none"/><path d="M26,38L14,38" stroke-width="1" stroke-opacity="0.45"/><path d="M26,30L14,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,30L190,30" stroke-width="1" stroke-opacity="0.45"/><path d="M178,38L190,38" stroke-width="1" stroke-opacity="0.45"/><path d="M44,20L44,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,20L36,8" stroke-width="1" stroke-opacity="0.45"/><path d="M36,172L36,184" stroke-width="1" stroke-opacity="0.45"/><path d="M44,172L44,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,100L14,100" stroke-width="1" stroke-opacity="0.45"/><path d="M26,92L14,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,92L190,92" stroke-width="1" stroke-opacity="0.45"/><path d="M178,100L190,100" stroke-width="1" stroke-opacity="0.45"/><path d="M106,20L106,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,20L98,8" stroke-width="1" stroke-opacity="0.45"/><path d="M98,172L98,184" stroke-width="1" stroke-opacity="0.45"/><path d="M106,172L106,184" stroke-width="1" stroke-opacity="0.45"/><path d="M26,162L14,162" stroke-width="1" stroke-opacity="0.45"/><path d="M26,154L14,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,154L190,154" stroke-width="1" stroke-opacity="0.45"/><path d="M178,162L190,162" stroke-width="1" stroke-opacity="0.45"/><path d="M168,20L168,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,20L160,8" stroke-width="1" stroke-opacity="0.45"/><path d="M160,172L160,184" stroke-width="1" stroke-opacity="0.45"/><path d="M168,172L168,184" stroke-width="1" stroke-opacity="0.45"/><circle cx="40" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="34" r="14" stroke-width="1.2"/><text x="40" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="34" r="14" stroke-width="1.2"/><text x="102" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="34" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="34" r="14" stroke-width="1.2"/><text x="164" y="38.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="96" r="14" stroke-width="1.2"/><text x="40" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="96" r="14" fill="#E0B400" fill-opacity="0.3" stroke="#E0B400" stroke-width="2"/><text x="102" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+3</text><circle cx="164" cy="96" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="96" r="14" stroke-width="1.2"/><text x="164" y="100.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="40" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="40" cy="158" r="14" stroke-width="1.2"/><text x="40" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="102" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="102" cy="158" r="14" stroke-width="1.2"/><text x="102" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><circle cx="164" cy="158" r="14" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="164" cy="158" r="14" stroke-width="1.2"/><text x="164" y="162.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">+4</text><path d="M141,108L147,127L212,127" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="131" text-anchor="start" fill="currentColor" stroke="none">one electron short:</text><text x="216" y="148" text-anchor="start" fill="currentColor" stroke="none">a hole</text><path d="M113,85L126,65L212,65" stroke-width="0.9" stroke-dasharray="2 3"/><text x="216" y="69" text-anchor="start" fill="currentColor" stroke="none">boron</text></svg>
caption: No heat was needed to break a bond here. The hole arrives with the atom.
part: 272, 65 | Acceptor atom | Three valence electrons for four bonds.
part: 272, 153 | Hole | An electron from a neighbouring bond soon jumps in, and the hole moves on.
```

A neighbouring electron jumps in, the hole wanders off, and the boron atom, which has *accepted* an electron, becomes a fixed **negative** ion. It is an **[[acceptor]]**. Holes are the majority carriers: $n_h\gg n_e$.

```ng-video
id: watch-p-type
title: Extrinsic semiconductors P-type | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=fEXCchZl9XM
channel: Khan Academy India - English
note: Then draw two small lattices side by side, one with a phosphorus atom and one with a boron atom, and mark the extra electron and the hole.
```

```ng-mnemonic
id: pentavalent-negative
title: Which dopant makes which type?
trick: **"Paanch se N, Teen se P"** (five gives N, three gives P)
meaning: **Pentavalent** (5 valence electrons: P, As, Sb) → extra electron → **n-type**.
meaning: **Trivalent** (3: B, Al, Ga, In) → missing electron (hole) → **p-type**.
prompt: Which impurity makes an n-type semiconductor and which makes a p-type one?
```

```ng-fill
id: dopant-type
title: Name the type each dopant makes
cols: Dopant in Si | Valence electrons | Type and majority carrier
row: Arsenic | [[5]] | [[n-type, electrons]]
row: Gallium | 3 | [[p-type, holes]]
row: Antimony | [[5]] | n-type, electrons
row: Indium | [[3]] | [[p-type, holes]]
```

**In one breath:** A trivalent acceptor leaves one bond short, so each one brings a hole; holes are the majority carriers. The acceptor becomes a fixed negative ion.

## Donor and acceptor levels

*NCERT 14.4 · Fig 14.9*

The same story, told with bands. Each kind of dopant adds its own energy level inside the forbidden gap.

```ng-figure
id: ch14-levels
title: Where the new levels lie
svg:
<svg viewBox="0 0 344 188" role="img" aria-label="Energy bands of n-type and p-type silicon with the donor and acceptor levels" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="42" y="20" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><rect x="42" y="124" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M42,54L154,54" stroke-width="1.8"/><path d="M42,124L154,124" stroke-width="1.8"/><text x="36" y="58" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="36" y="128" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">V</tspan><tspan dy="-3">&#8203;</tspan></text><text x="98" y="180" text-anchor="middle" fill="currentColor" stroke="none">n-type</text><path d="M42,68L154,68" stroke-width="2" stroke="#E0B400" stroke-dasharray="7 5"/><circle cx="54" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="72" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="90" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="108" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="126" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="144" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="98" cy="136" r="3.8" stroke-width="1.6"/><text x="36" y="80" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">D</tspan><tspan dy="-3">&#8203;</tspan></text><rect x="214" y="20" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><rect x="214" y="124" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M214,54L326,54" stroke-width="1.8"/><path d="M214,124L326,124" stroke-width="1.8"/><text x="208" y="58" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="208" y="128" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">V</tspan><tspan dy="-3">&#8203;</tspan></text><text x="270" y="180" text-anchor="middle" fill="currentColor" stroke="none">p-type</text><path d="M214,110L326,110" stroke-width="2" stroke="#E0B400" stroke-dasharray="7 5"/><circle cx="226" cy="136" r="3.8" stroke-width="1.6"/><circle cx="244" cy="136" r="3.8" stroke-width="1.6"/><circle cx="262" cy="136" r="3.8" stroke-width="1.6"/><circle cx="280" cy="136" r="3.8" stroke-width="1.6"/><circle cx="298" cy="136" r="3.8" stroke-width="1.6"/><circle cx="316" cy="136" r="3.8" stroke-width="1.6"/><circle cx="270" cy="44" r="3.6" fill="currentColor" stroke="none"/><text x="208" y="106" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">A</tspan><tspan dy="-3">&#8203;</tspan></text><text x="98" y="14" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">conduction band</text><text x="270" y="14" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">conduction band</text><text x="98" y="153" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">valence band</text><text x="270" y="153" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">valence band</text></svg>
caption: Filled dots are electrons, rings are holes. The gold level is a short step from one band and far from the other.
part: 168, 68 | Donor level | About 0.05 eV below the conduction band in silicon.
part: 340, 110 | Acceptor level | Just above the valence band.
```

- **Donor level** $E_D$, just *below* the conduction band. Its electrons need only a tiny lift, so at room temperature nearly all of them are up in the conduction band.
- **Acceptor level** $E_A$, just *above* the valence band. Electrons from the valence band step up into it and leave holes below.

```ng-compare
id: n-vs-p-type
title: n-type vs p-type semiconductor
cols: n-type | p-type
row: Dopant | pentavalent (P, As, Sb): donor | trivalent (B, Al, Ga, In): acceptor
row: Majority carriers | electrons | holes
row: Minority carriers | holes | electrons
row: Extra energy level | donor level just below the conduction band | acceptor level just above the valence band
row: Overall charge | neutral | neutral
```

```ng-fill
id: read-the-levels
title: Read the band picture
cols: What you see | The crystal is
row: Extra level close under the conduction band | [[n-type]]
row: Many holes in the valence band, few electrons above | [[p-type]]
row: No extra level; equal electrons and holes | [[intrinsic]]
row: No gap at all | [[a metal]]
```

**In one breath:** Donors add a level just below the conduction band, acceptors a level just above the valence band. A tiny lift is enough, so nearly all dopants are ionised at room temperature.

## Counting electrons and holes

*NCERT 14.4 · Equation 14.5 · Example 14.2*

Doping with donors does more than add electrons. Holes are now filled faster, so they *drop below* their number in pure silicon. The product stays fixed at a given temperature:

$$n_en_h=n_i^2$$

:::skeleton Worked example: one atom in ten million
*Silicon has $5\times10^{28}$ atoms m⁻³ and $n_i=1.5\times10^{16}$ m⁻³. One atom in $10^7$ is replaced by arsenic. Find $n_e$ and $n_h$.*

Arsenic is pentavalent, so each atom gives one electron:

$n_e=\dfrac{5\times10^{28}}{10^7}=5\times10^{21}$ m⁻³ [1]

Heat gives only about $10^{16}$, which we ignore. [½]

$n_h=\dfrac{n_i^2}{n_e}=\dfrac{2.25\times10^{32}}{5\times10^{21}}$ [½]

$n_h=$ **$4.5\times10^{10}$ m⁻³**: n-type [1]
:::

:::tip Which one do you know first?
Pentavalent dopant: the number of dopant atoms is $n_e$. Trivalent: it is $n_h$. Find the other from $n_i^2$. Mixing them up is the commonest slip here.
:::

```ng-numerical
id: minority-holes
title: Holes in doped silicon
question: Pure silicon at room temperature has $n_i=1.5\times10^{16}$ m⁻³. It is doped so that $n_e={{k}}\times10^{21}$ m⁻³. Find the hole concentration $n_h$.
var: k | 1 | 9 | 1
let: nh = 2.25e32/(k*1e21)
answer: nh
unit: m⁻³
tol: 2
step: $n_en_h=n_i^2$, so $n_h=\dfrac{n_i^2}{n_e}=\dfrac{(1.5\times10^{16})^2}{ {{k}}\times10^{21} }$
step: $n_h=$ **{{nh}} m⁻³**, far fewer than the electrons: holes are now the minority
```

**In one breath:** At a fixed temperature the product of electrons and holes stays at nᵢ². The dopant fixes the majority; the minority is nᵢ² divided by it.

## The p-n junction

*NCERT 14.5.1 · Fig 14.10 · Example 14.3 · Exercise Q14.4*

Take one crystal of p-type silicon and dope part of it until it becomes n-type. Where the two regions meet is a [[p-n junction|p-n-junction]]. There are many holes on the p side and many electrons on the n side, so both **[[diffuse|diffusion]]**, from crowded to empty: holes into the n side, electrons into the p side. Nothing pulls them; crowding alone does it.

```ng-figure
id: ch14-junction
title: p-n junction
svg:
<svg viewBox="0 0 340 184" role="img" aria-label="p-n junction with depletion region" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M30,40L170,40L170,120L30,120Z"/><path class="u" d="M170,40L310,40L310,120L170,120Z"/><path d="M140,40L200,40L200,120L140,120Z" fill="#E0B400" stroke="#E0B400" fill-opacity="0.18"/><circle cx="50" cy="60" r="4"/><circle cx="80" cy="90" r="4"/><circle cx="110" cy="65" r="4"/><circle cx="60" cy="105" r="4"/><circle cx="100" cy="100" r="4"/><circle cx="220" cy="60" r="2.5" fill="currentColor"/><circle cx="250" cy="90" r="2.5" fill="currentColor"/><circle cx="280" cy="65" r="2.5" fill="currentColor"/><circle cx="230" cy="105" r="2.5" fill="currentColor"/><circle cx="270" cy="100" r="2.5" fill="currentColor"/><path class="u" d="M186,136L154,136" stroke-width="1.6"/><path class="uf" d="M154,136L158.6,134L158.6,138Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="85" y="32" font-size="12.5">p-type</text><text x="255" y="32" font-size="12.5">n-type</text><text x="170" y="32" font-size="12.5">depletion</text><text x="50" y="53" font-size="12.5">+</text><text x="80" y="83" font-size="12.5">+</text><text x="110" y="58" font-size="12.5">+</text><text x="60" y="98" font-size="12.5">+</text><text x="100" y="93" font-size="12.5">+</text><text x="220" y="54" font-size="12.5">−</text><text x="250" y="84" font-size="12.5">−</text><text x="280" y="59" font-size="12.5">−</text><text x="230" y="99" font-size="12.5">−</text><text x="270" y="94" font-size="12.5">−</text><text x="150" y="64" font-size="12">⊖</text><text x="150" y="89" font-size="12">⊖</text><text x="150" y="114" font-size="12">⊖</text><text x="190" y="64" font-size="12">⊕</text><text x="190" y="89" font-size="12">⊕</text><text x="190" y="114" font-size="12">⊕</text><text x="170" y="150" font-size="12.5">E (barrier field)</text><text x="70" y="140" font-size="12.5">holes (majority)</text><text x="270" y="140" font-size="12.5">electrons (majority)</text></g></svg>
caption: Holes diffuse from p to n and electrons from n to p, leaving immobile negative ions on the p side and positive ions on the n side. This depletion layer has a field from n to p that opposes further diffusion: the barrier potential.
part: 122, 24 | p side | Holes are the majority carriers.
part: 292, 24 | n side | Electrons are the majority carriers.
part: 170, 80 | Depletion region | Only fixed ions; no mobile carriers.
part: 170, 169 | Barrier field | Points from n to p; opposes diffusion.
```

Each electron that leaves the n side leaves behind a fixed positive donor ion. Each hole that leaves the p side leaves a fixed negative acceptor ion. So a thin layer at the junction loses its mobile carriers and keeps only ions. This is the **depletion region** (or [[depletion layer|depletion-layer]]), about a tenth of a micrometre wide.

The ions set up an electric field from the n side to the p side. It pushes minority carriers across (a **[[drift]]** current) and holds majority carriers back. As the layer grows, diffusion weakens and drift strengthens, until the two are **equal and opposite**.

```ng-steps
id: junction-formation
title: How a p-n junction forms
step: Holes are crowded on the p side and electrons on the n side, so both **diffuse** across the junction.
step: They recombine near the junction, leaving **fixed ions**: negative acceptor ions on the p side, positive donor ions on the n side.
step: This thin layer with no mobile carriers is the **depletion region**.
step: The ions set up a field from **n to p** and a **barrier potential** (Si ≈ 0.7 V) that opposes further diffusion.
step: The field drives a small **drift** of minority carriers; equilibrium when drift balances diffusion.
```

:::tip You cannot press two slabs together
Even a polished face is rough on the scale of atoms, whose spacing is 2 to 3 Å. The slabs would touch at a few points only, and carriers could not flow across. A junction must be made inside *one* crystal.
:::

```ng-draw
id: draw-junction
title: Draw a p-n junction with its depletion region
svg: ref: notes#ch14-junction
time: 3
```

```ng-video
id: watch-pn-junction
title: The PN junction | Semiconductors | Class 12 | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=JRf2VuwBVvs
channel: Khan Academy India - English
note: Then draw the junction with the depletion layer, mark diffusion and drift currents and the barrier potential.
```

```ng-explain
id: why-depletion-stops
prompt: In three lines, explain why electrons do not keep diffusing from the n side to the p side until the two sides are mixed.
lines: 3
```

**In one breath:** At a p-n junction, diffusion of majority carriers leaves a depletion layer of fixed ions. Their field, from n to p, drives a drift that grows until it balances diffusion.

## The barrier potential

*NCERT 14.5.1 · Fig 14.11*

The n side has lost electrons and the p side has gained them, so the n side is at a higher potential. The difference is the **[[barrier potential|barrier-potential]]** $V_0$: about 0.7 V for silicon and 0.3 V for germanium.

```ng-figure
id: ch14-profile
title: The wall inside the crystal
svg:
<svg viewBox="0 0 344 212" role="img" aria-label="A p-n junction and, below it, the potential, which rises by V0 across the depletion region from p to n" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="44" y="16" width="256" height="56"/><rect x="136" y="16" width="72" height="56" fill="#E0B400" fill-opacity="0.2" stroke="none"/><path d="M172,16L172,72" stroke-width="1" stroke-dasharray="3 3"/><text x="152" y="34.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊖</text><text x="192" y="34.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊕</text><text x="152" y="50.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊖</text><text x="192" y="50.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊕</text><text x="152" y="66.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊖</text><text x="192" y="66.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="14">⊕</text><text x="66" y="49" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">p</text><text x="278" y="49" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">n</text><circle cx="86" cy="30" r="3.8" stroke-width="1.6"/><circle cx="110" cy="40" r="3.8" stroke-width="1.6"/><circle cx="92" cy="60" r="3.8" stroke-width="1.6"/><circle cx="118" cy="60" r="3.8" stroke-width="1.6"/><circle cx="226" cy="32" r="3.4" fill="currentColor" stroke="none"/><circle cx="250" cy="42" r="3.4" fill="currentColor" stroke="none"/><circle cx="228" cy="60" r="3.4" fill="currentColor" stroke="none"/><circle cx="254" cy="62" r="3.4" fill="currentColor" stroke="none"/><path d="M44,190L315,190" stroke-width="1.6"/><path d="M322,190L315,193.3L315,186.7Z" fill="currentColor" stroke="none"/><path d="M44,190L44,99" stroke-width="1.6"/><path d="M44,92L47.3,99L40.7,99Z" fill="currentColor" stroke="none"/><text x="52" y="100" text-anchor="start" fill="currentColor" stroke="none">potential</text><text x="322" y="207" text-anchor="end" fill="currentColor" stroke="none">position</text><path d="M48,178L51.1,178L54.3,178L57.5,178L60.6,178L63.8,178L66.9,178L70,178L73.2,178L76.3,178L79.5,178L82.7,178L85.8,178L89,178L92.1,178L95.2,178L98.4,178L101.5,178L104.7,178L107.8,178L111,178L114.2,178L117.3,178L120.5,178L123.6,178L126.8,178L129.9,178L133.1,178L136.2,178L139.3,177.7L142.5,177.1L145.7,175.9L148.8,174.3L151.9,172.3L155.1,169.8L158.2,166.9L161.4,163.6L164.6,159.8L167.7,155.5L170.8,150.8L174,145.9L177.2,141.3L180.3,137.2L183.4,133.5L186.6,130.2L189.8,127.5L192.9,125.1L196.1,123.2L199.2,121.7L202.3,120.7L205.5,120.1L208.7,120L211.8,120L214.9,120L218.1,120L221.2,120L224.4,120L227.6,120L230.7,120L233.8,120L237,120L240.2,120L243.3,120L246.4,120L249.6,120L252.8,120L255.9,120L259.1,120L262.2,120L265.4,120L268.5,120L271.6,120L274.8,120L277.9,120L281.1,120L284.2,120L287.4,120L290.6,120L293.7,120L296.9,120L300,120" class="u" stroke-width="2.4"/><path d="M136,72L136,190" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M208,72L208,190" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M208,178L300,178" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M262,150L262,129" stroke="#E0B400" stroke-width="2"/><path d="M262,122L265.3,129L258.7,129Z" fill="#E0B400" stroke="none"/><path d="M262,150L262,170" stroke="#E0B400" stroke-width="2"/><path d="M262,177L258.7,170L265.3,170Z" fill="#E0B400" stroke="none"/><text x="272" y="155" text-anchor="start" fill="currentColor" stroke="none">V<tspan font-size="10" dy="3">0</tspan><tspan dy="-3">&#8203;</tspan></text></svg>
caption: Above, the junction; below, the potential along it. All the change happens across the ions. A hole trying to go from p to n must climb this wall, and so must an electron going the other way.
part: 172, 90 | Depletion region | Only fixed ions, so the whole potential difference falls here.
part: 172, 149 | The slope | Steep potential means a strong field, from n to p.
part: 290, 120 | Height | The barrier potential.
```

How strong is that field? Take 0.7 V across $10^{-7}$ m:

$$E=\frac{V_0}{d}=\frac{0.7}{10^{-7}}=7\times10^{6}\ \text{V m}^{-1}$$

That is more than twice the field that makes air spark, from less than a volt.

The potential rises going from p to n. A hole climbs because it is positive. An electron going from n to p climbs too: it is negative, so *falling* potential is uphill for it. One wall stops both.

```ng-derive
id: explain-junction
title: The junction in five steps
prompt: Explain, as in a board answer, how the depletion region and the barrier potential form in a p-n junction. End with the condition for equilibrium.
time: 5
check: Holes diffuse p to n and electrons n to p, because of the difference in concentration | 1
check: Fixed ions are left behind, negative on the p side and positive on the n side: the depletion region | 1
check: Their field, from n to p, gives the barrier potential; it opposes diffusion and causes drift; at equilibrium the two currents are equal and opposite | 1
```

```ng-fill
id: profile-check
title: Read the wall
cols: Question | Answer
row: Side at higher potential | [[the n side]]
row: Direction of the field | [[from n to p]]
row: Net current with no battery | [[zero]]
row: Barrier for silicon | [[about 0.7 V]]
```

**In one breath:** The n side ends up at a higher potential, by about 0.7 V in silicon. This barrier stops holes and electrons alike, and at equilibrium the net current is zero.

## Forward bias: lowering the barrier

*NCERT 14.6, 14.6.1 · Figs 14.12 to 14.14 · Exercise Q14.5*

A junction with metal contacts is a **semiconductor [[diode]]**. In its symbol the triangle is the p side and the bar is the n side; the arrow points the way current can go.

Join the p side to the positive terminal and the n side to the negative: **[[forward bias|forward-bias]]**. The battery works *against* the barrier. Almost all its voltage falls across the depletion region, because a layer with no carriers has by far the largest resistance.

```ng-figure
id: ch14-barrier
title: One wall, three heights
svg:
<svg viewBox="0 0 344 218" role="img" aria-label="Barrier across a junction: lower and narrower in forward bias, higher and wider in reverse bias" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,196L329,196" stroke-width="1.6"/><path d="M336,196L329,199.3L329,192.7Z" fill="currentColor" stroke="none"/><path d="M24,196L24,21" stroke-width="1.6"/><path d="M24,14L27.3,21L20.7,21Z" fill="currentColor" stroke="none"/><text x="32" y="20" text-anchor="start" fill="currentColor" stroke="none">potential</text><text x="336" y="212" text-anchor="end" fill="currentColor" stroke="none">position</text><path d="M30,184L32.8,184L35.5,184L38.2,184L41,184L43.8,184L46.5,184L49.2,184L52,184L54.8,184L57.5,184L60.2,184L63,184L65.8,184L68.5,184L71.2,184L74,184L76.8,184L79.5,184L82.2,184L85,184L87.8,184L90.5,184L93.2,184L96,183.9L98.8,183.3L101.5,182.3L104.2,180.8L107,178.8L109.8,176.3L112.5,173.4L115.2,170.1L118,166.2L120.8,161.9L123.5,157.1L126.2,151.9L129,146.2L131.8,140.2L134.5,134.6L137.2,129.5L140,124.9L142.8,120.7L145.5,117L148.2,113.7L151,110.9L153.8,108.6L156.5,106.8L159.2,105.4L162,104.5L164.8,104L167.5,104L170.2,104L173,104L175.8,104L178.5,104L181.2,104L184,104L186.8,104L189.5,104L192.2,104L195,104L197.8,104L200.5,104L203.2,104L206,104L208.8,104L211.5,104L214.2,104L217,104L219.8,104L222.5,104L225.2,104L228,104L230.8,104L233.5,104L236.2,104L239,104L241.8,104L244.5,104L247.2,104L250,104" stroke-width="2" stroke-dasharray="6 4"/><path d="M30,184L32.8,184L35.5,184L38.2,184L41,184L43.8,184L46.5,184L49.2,184L52,184L54.8,184L57.5,184L60.2,184L63,184L65.8,184L68.5,184L71.2,184L74,184L76.8,184L79.5,184L82.2,184L85,184L87.8,184L90.5,184L93.2,184L96,184L98.8,184L101.5,184L104.2,184L107,184L109.8,183.9L112.5,183.3L115.2,182.2L118,180.5L120.8,178.3L123.5,175.6L126.2,172.3L129,168.5L131.8,164.4L134.5,160.8L137.2,157.6L140,155.1L142.8,153L145.5,151.5L148.2,150.5L151,150L153.8,150L156.5,150L159.2,150L162,150L164.8,150L167.5,150L170.2,150L173,150L175.8,150L178.5,150L181.2,150L184,150L186.8,150L189.5,150L192.2,150L195,150L197.8,150L200.5,150L203.2,150L206,150L208.8,150L211.5,150L214.2,150L217,150L219.8,150L222.5,150L225.2,150L228,150L230.8,150L233.5,150L236.2,150L239,150L241.8,150L244.5,150L247.2,150L250,150" stroke-width="2.6" stroke="#E0B400"/><path d="M30,184L32.8,184L35.5,184L38.2,184L41,184L43.8,184L46.5,184L49.2,184L52,184L54.8,184L57.5,184L60.2,184L63,184L65.8,184L68.5,184L71.2,184L74,184L76.8,184L79.5,183.9L82.2,183.5L85,182.8L87.8,181.6L90.5,180.1L93.2,178.2L96,175.9L98.8,173.2L101.5,170.1L104.2,166.7L107,162.9L109.8,158.6L112.5,154.1L115.2,149.1L118,143.8L120.8,138L123.5,131.9L126.2,125.5L129,118.6L131.8,111.5L134.5,104.7L137.2,98.4L140,92.4L142.8,86.7L145.5,81.5L148.2,76.6L151,72.2L153.8,68.1L156.5,64.4L159.2,61L162,58.1L164.8,55.5L167.5,53.3L170.2,51.5L173,50L175.8,49L178.5,48.3L181.2,48L184,48L186.8,48L189.5,48L192.2,48L195,48L197.8,48L200.5,48L203.2,48L206,48L208.8,48L211.5,48L214.2,48L217,48L219.8,48L222.5,48L225.2,48L228,48L230.8,48L233.5,48L236.2,48L239,48L241.8,48L244.5,48L247.2,48L250,48" class="u" stroke-width="2.4"/><text x="256" y="52.5" text-anchor="start" fill="currentColor" stroke="none">reverse</text><text x="256" y="68" text-anchor="start" fill="currentColor" stroke="none">V<tspan font-size="10" dy="3">0</tspan><tspan dy="-3">&#8203;</tspan> + V</text><text x="256" y="108.5" text-anchor="start" fill="currentColor" stroke="none">no battery</text><text x="256" y="124" text-anchor="start" fill="currentColor" stroke="none">V<tspan font-size="10" dy="3">0</tspan><tspan dy="-3">&#8203;</tspan></text><text x="256" y="154.5" text-anchor="start" fill="currentColor" stroke="none">forward</text><text x="256" y="170" text-anchor="start" fill="currentColor" stroke="none">V<tspan font-size="10" dy="3">0</tspan><tspan dy="-3">&#8203;</tspan> − V</text><text x="44" y="176" text-anchor="start" fill="currentColor" stroke="none">p side</text><text x="170" y="212" text-anchor="middle" fill="currentColor" stroke="none">n side</text></svg>
caption: The battery changes the height of the wall and, with it, the width of the depletion region.
part: 210, 150 | Forward bias | Height V₀ − V. Lower and thinner.
part: 210, 104 | No battery | Height V₀.
part: 210, 48 | Reverse bias | Height V₀ + V. Higher and wider.
```

With the wall at $V_0-V$, more and more majority carriers have energy enough to cross. Electrons pour into the p side and holes into the n side. There they are minority carriers, so this is called **minority carrier injection**. The current is in milliamperes and grows fast.

```ng-video
id: watch-forward-bias
title: Forward biasing a PN junction | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=2iWnCoL1F04
channel: Khan Academy India - English
note: Then draw the three walls on one pair of axes from memory and write the height of each.
```

```ng-explain
id: why-voltage-at-junction
prompt: In two lines, explain why nearly all of the battery's voltage appears across the depletion region and not across the rest of the crystal.
lines: 2
answer: The depletion region has no mobile carriers, so its resistance is very high compared with the doped p and n regions beside it. In series, the largest resistance takes the largest share of the voltage.
```

**In one breath:** Forward bias (p to +) lowers the barrier to V₀ − V and thins the depletion layer, so majority carriers cross and the current is in milliamperes.

## Reverse bias: raising the barrier

*NCERT 14.6.2 · Fig 14.15*

Turn the battery round, p to negative and n to positive: **[[reverse bias|reverse-bias]]**. The wall rises to $V_0+V$. Majority carriers are pulled away from the junction and the depletion region widens.

```ng-figure
id: ch14-bias
title: Towards the junction, or away from it
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="A junction in forward bias with a thin depletion region and in reverse bias with a wide one" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="72" y="24" width="200" height="46"/><rect x="163" y="24" width="18" height="46" fill="#E0B400" fill-opacity="0.28" stroke="none"/><path d="M172,24L172,70" stroke-width="1" stroke-dasharray="3 3"/><text x="88" y="52" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">p</text><text x="256" y="52" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">n</text><circle cx="108" cy="38" r="3.8" stroke-width="1.6"/><path d="M114,38L135,38" stroke-width="1.6"/><path d="M142,38L135,41.3L135,34.7Z" fill="currentColor" stroke="none"/><circle cx="108" cy="58" r="3.8" stroke-width="1.6"/><path d="M114,58L135,58" stroke-width="1.6"/><path d="M142,58L135,61.3L135,54.7Z" fill="currentColor" stroke="none"/><circle cx="236" cy="38" r="3.2" fill="currentColor" stroke="none"/><path d="M230,38L209,38" stroke-width="1.6"/><path d="M202,38L209,34.7L209,41.3Z" fill="currentColor" stroke="none"/><circle cx="236" cy="58" r="3.2" fill="currentColor" stroke="none"/><path d="M230,58L209,58" stroke-width="1.6"/><path d="M202,58L209,54.7L209,61.3Z" fill="currentColor" stroke="none"/><path d="M72,47L40,47L40,96L166,96"/><path d="M272,47L304,47L304,96L178,96"/><path d="M166,83L166,109" stroke-width="1.8"/><path d="M178,89L178,103" stroke-width="3.2"/><text x="154" y="90" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="190" y="90" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="248" y="113" text-anchor="middle" fill="currentColor" stroke="none">large current, mA</text><text x="72" y="16" text-anchor="start" fill="currentColor" stroke="none">Forward bias: p to +</text><path d="M40,96L40,73" stroke="#E0B400" stroke-width="2"/><path d="M40,66L43.3,73L36.7,73Z" fill="#E0B400" stroke="none"/><rect x="72" y="142" width="200" height="46"/><rect x="144" y="142" width="56" height="46" fill="#E0B400" fill-opacity="0.28" stroke="none"/><path d="M172,142L172,188" stroke-width="1" stroke-dasharray="3 3"/><text x="88" y="170" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">p</text><text x="256" y="170" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">n</text><circle cx="134" cy="156" r="3.8" stroke-width="1.6"/><path d="M128,156L109,156" stroke-width="1.6"/><path d="M102,156L109,152.7L109,159.3Z" fill="currentColor" stroke="none"/><circle cx="134" cy="176" r="3.8" stroke-width="1.6"/><path d="M128,176L109,176" stroke-width="1.6"/><path d="M102,176L109,172.7L109,179.3Z" fill="currentColor" stroke="none"/><circle cx="210" cy="156" r="3.2" fill="currentColor" stroke="none"/><path d="M216,156L235,156" stroke-width="1.6"/><path d="M242,156L235,159.3L235,152.7Z" fill="currentColor" stroke="none"/><circle cx="210" cy="176" r="3.2" fill="currentColor" stroke="none"/><path d="M216,176L235,176" stroke-width="1.6"/><path d="M242,176L235,179.3L235,172.7Z" fill="currentColor" stroke="none"/><path d="M72,165L40,165L40,214L166,214"/><path d="M272,165L304,165L304,214L178,214"/><path d="M178,201L178,227" stroke-width="1.8"/><path d="M166,207L166,221" stroke-width="3.2"/><text x="190" y="208" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="154" y="208" text-anchor="middle" fill="currentColor" stroke="none">−</text><text x="248" y="231" text-anchor="middle" fill="currentColor" stroke="none">tiny current, µA</text><text x="72" y="134" text-anchor="start" fill="currentColor" stroke="none">Reverse bias: p to −</text></svg>
caption: Rings are holes, dots are electrons, and the shaded strip is the depletion region. Forward bias pushes majority carriers in; reverse bias pulls them out.
part: 172, 60 | Thin | Majority carriers crowd in from both sides.
part: 172, 178 | Wide | Majority carriers have been pulled back.
```

A little current still flows. The wall is a slope *down* for minority carriers, and any that wander near are swept across. Only heat makes them, so they are few. A higher voltage cannot make more of them, so this **reverse saturation current**, a few microamperes, hardly depends on voltage. Temperature changes it a great deal.

At a large enough reverse voltage, the **[[breakdown voltage|breakdown-voltage]]**, the current suddenly shoots up. That alone does not destroy a diode; overheating does. Too much *forward* current kills it the same way.

```ng-mnemonic
id: forward-patla
title: Depletion layer in forward and reverse bias
trick: **"Forward mein patla, reverse mein mota"** (thin in forward, thick in reverse)
meaning: Forward bias: barrier and depletion layer get **thinner**, current flows easily.
meaning: Reverse bias: both get **wider**, only a tiny current.
prompt: What happens to the depletion layer in forward and in reverse bias?
```

```ng-compare
id: forward-vs-reverse
title: Forward bias vs reverse bias
cols: Forward bias | Reverse bias
row: Connection | p to +, n to − | p to −, n to +
row: Barrier and depletion width | decrease | increase
row: Current | large (mA), majority carriers | tiny (µA), minority carriers
row: Resistance | low | very high
```

```ng-fill
id: what-sets-current
title: What limits the current?
cols: Change | Reverse current
row: Voltage from 2 V to 4 V | [[hardly changes]]
row: Crystal warmed by 30 °C | [[rises several times]]
row: Voltage past breakdown | [[shoots up]]
```

**In one breath:** Reverse bias raises the barrier to V₀ + V and widens the depletion layer. Only minority carriers cross: a few microamperes, nearly constant until breakdown.

## The V–I characteristic

*NCERT 14.6.2 · Fig 14.16*

To measure a diode, change the voltage in small steps and note the current each time. The two directions need two circuits.

```ng-figure
id: ch14-circuits
title: Circuits for the characteristic
svg:
<svg viewBox="0 0 340 174" role="img" aria-label="Circuits to study a p-n diode in forward bias with a milliammeter and in reverse bias with a microammeter" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M74,56H12V130H76M84,130H152V107M152,79V56H90"/><path d="M74,48V64L90,56Z" fill="currentColor"/><path d="M90,48V64" stroke-width="2"/><path d="M42,56V22H69M95,22H122V56"/><circle cx="82" cy="22" r="13"/><circle cx="152" cy="93" r="14"/><path d="M76,121V139M84,125V135" stroke-width="2"/><path d="M66,144L94,116"/><path d="M97,113l-7,2l5,5z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="82" y="26.5" text-anchor="middle">V</text><text x="152" y="97.5" text-anchor="middle">mA</text><text x="64" y="48" text-anchor="middle">p</text><text x="102" y="48" text-anchor="middle">n</text><text x="60" y="124" text-anchor="middle">+</text><text x="106" y="126" text-anchor="middle">−</text><text x="82" y="166" text-anchor="middle">forward bias</text></g><path d="M242,56H180V130H244M252,130H320V107M320,79V56H258"/><path d="M242,48V64L258,56Z" fill="currentColor"/><path d="M258,48V64" stroke-width="2"/><path d="M210,56V22H237M263,22H290V56"/><circle cx="250" cy="22" r="13"/><circle cx="320" cy="93" r="14"/><path d="M244,125V135M252,121V139" stroke-width="2"/><path d="M234,144L262,116"/><path d="M265,113l-7,2l5,5z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="250" y="26.5" text-anchor="middle">V</text><text x="320" y="97.5" text-anchor="middle">µA</text><text x="232" y="48" text-anchor="middle">p</text><text x="270" y="48" text-anchor="middle">n</text><text x="228" y="124" text-anchor="middle">−</text><text x="274" y="126" text-anchor="middle">+</text><text x="250" y="166" text-anchor="middle">reverse bias</text></g></svg>
caption: The voltmeter goes across the diode, the current meter in series. Forward currents are thousands of times larger, so the meters differ.
part: 82, 84 | Diode, forward | p side towards the + terminal.
part: 250, 84 | Diode, reverse | p side towards the − terminal.
```

```ng-figure
id: ch14-iv
title: Diode I–V characteristic
svg:
<svg viewBox="0 0 380 192" role="img" aria-label="I–V characteristic of a silicon p-n junction diode" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,100L360,100"/><path d="M360,100L355.4,102L355.4,98Z" fill="currentColor" stroke="none"/><path d="M180,175L180,15"/><path d="M180,15L182,19.6L178,19.6Z" fill="currentColor" stroke="none"/><path class="u" d="M180,100L183.8,99.9L187.5,99.8L191.2,99.7L195,99.6L198.8,99.5L202.5,99.3L206.2,99.1L210,98.9L213.8,98.6L217.5,98.3L221.2,97.9L225,97.5L228.8,97.1L232.5,96.5L236.2,95.9L240,95.1L243.8,94.2L247.5,93.2L251.2,92.1L255,90.7L258.8,89.1L262.5,87.3L266.2,85.1L270,82.6L273.8,79.7L277.5,76.4L281.2,72.5L285,68L288.8,62.7L292.5,56.6L296.2,49.5L300,41.2L303.8,31.6L307.5,20.5L311.2,7.5" stroke-width="2"/><path class="u" d="M180,100L173.5,102.6L167,104.4L160.5,105.6L154,106.4L147.5,106.9L141,107.3L134.5,107.5L128,107.7L121.5,107.8L115,107.9L108.5,107.9L102,107.9L95.5,108L89,108L82.5,108L76,108L69.5,108L63,108L56.5,108L50,108" stroke-width="2"/><path class="u" d="M50,108 L30,170" stroke-width="2"/><path d="M308,100L308,96" stroke-width="1"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="360" y="114" text-anchor="end" font-style="italic">V</text><text x="176" y="20" text-anchor="end" font-size="12.5">I (mA)</text><text x="300" y="114" font-size="12.5">≈0.7 V (Si)</text><text x="110" y="128" font-size="12.5">µA</text><text x="46" y="186" font-size="12.5">breakdown</text><text x="236" y="40" font-size="12.5">forward bias</text><text x="70" y="40" font-size="12.5">reverse bias</text></g></svg>
caption: Forward bias: almost no current until the threshold (about 0.7 V for Si), then a steep rise (mA). Reverse bias: a tiny, nearly constant current (µA) until breakdown.
part: 300, 41 | Forward current | Rises steeply after about 0.7 V (Si); mA.
part: 72, 90 | Reverse current | Tiny µA current of minority carriers.
part: 64, 146 | Breakdown | Sudden rise at a large reverse voltage.
```

Read the curve from the middle outwards:

- **Forward:** almost nothing until the **threshold** (cut-in or [[knee|knee-voltage]]) voltage, about 0.7 V for silicon and 0.2 V for germanium. Then the current climbs steeply.
- **Reverse:** a flat line at a few microamperes, until breakdown.

A diode does not obey Ohm's law: the graph is not a straight line. The two halves use different scales; on one scale the reverse part would be lost in the axis.

```ng-graph
id: diode-forward
title: Forward characteristic of a silicon diode
x: V (volts) | 0 | 1
y: I (mA) | 0 | 50
curve: diode current | I0*1e-6*(exp(x/0.04) - 1)
slider: I0 | reverse saturation current (×10⁻⁶ mA) | 0.1 | 5 | 0.1 | 1
note: Almost no current below about 0.6 V, then a steep rise: the knee near 0.7 V for silicon. (Shape only; the exponential law itself is not in the syllabus.)
```

```ng-fill
id: read-the-iv
title: From the graph
cols: On the graph | What it tells you
row: Knee at 0.2 V | [[germanium]]
row: Knee at 0.7 V | [[silicon]]
row: Flat part on the left | [[reverse saturation current]]
row: Sudden drop at the far left | [[breakdown]]
```

**In one breath:** Forward: almost no current up to the threshold (0.7 V for silicon, 0.2 V for germanium), then a steep rise in mA. Reverse: a constant few µA until breakdown.

## Dynamic resistance

*NCERT 14.6.2 · Equation 14.6 · Example 14.4*

A curve has no single resistance. For small changes about one point we use the **[[dynamic resistance|dynamic-resistance]]**:

:::formula Dynamic resistance of a diode
$r_d=\dfrac{\Delta V}{\Delta I}$ (small above the knee in forward bias; very large in reverse bias)
:::

On a graph of $I$ against $V$ it is 1 ÷ slope: **steeper means smaller**.

```ng-figure
id: ch14-slope
title: Two points on one curve
svg:
<svg viewBox="0 0 344 210" role="img" aria-label="Forward characteristic with two small triangles: the steeper part has the smaller dynamic resistance" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,186L323,186" stroke-width="1.6"/><path d="M330,186L323,189.3L323,182.7Z" fill="currentColor" stroke="none"/><path d="M40,186L40,21" stroke-width="1.6"/><path d="M40,14L43.3,21L36.7,21Z" fill="currentColor" stroke="none"/><text x="48" y="22" text-anchor="start" fill="currentColor" stroke="none">I (mA)</text><text x="330" y="203" text-anchor="end" fill="currentColor" stroke="none">V (volt)</text><path d="M40,186L43,186L46,186L49,186L52,186L55,186L58,186L61,186L64,186L67,185.9L70,185.9L73,185.9L76,185.9L79,185.9L82,185.9L85,185.9L88,185.8L91,185.8L94,185.8L97,185.8L100,185.7L103,185.7L106,185.7L109,185.6L112,185.6L115,185.5L118,185.5L121,185.4L124,185.3L127,185.3L130,185.2L133,185.1L136,185L139,184.9L142,184.7L145,184.6L148,184.4L151,184.2L154,184L157,183.8L160,183.6L163,183.3L166,183L169,182.6L172,182.2L175,181.8L178,181.4L181,180.8L184,180.3L187,179.6L190,178.9L193,178.1L196,177.2L199,176.2L202,175.1L205,173.9L208,172.5L211,171L214,169.4L217,167.5L220,165.4L223,163.1L226,160.6L229,157.7L232,154.6L235,151.1L238,147.2L241,142.8L244,138L247,132.7L250,126.7L253,120.1L256,112.7L259,104.5L262,95.4L265,85.3L268,74.1L271,61.6L274,47.7L277,32.3" class="u" stroke-width="2.4"/><path d="M267,78L275.1,78L275.1,42" stroke-width="2" stroke="#E0B400"/><path d="M190.3,178.8L221.4,178.8L221.4,164.4" stroke-width="2" stroke="#E0B400"/><text x="257" y="64" text-anchor="end" fill="currentColor" stroke="none">steep: small r</text><text x="180.3" y="160.4" text-anchor="end" fill="currentColor" stroke="none">flatter: larger r</text></svg>
caption: The two gold triangles are drawn at different points of one characteristic. Near the knee the diode resists about ten times as much as higher up.
part: 297, 66 | High on the curve | A small ΔV gives a large ΔI: about 3 Ω here.
part: 244, 167 | Near the knee | The same diode: about 26 Ω here.
```

:::skeleton Worked example: dynamic resistance
*In the forward characteristic of a diode, the current rises from 10 mA to 20 mA when the voltage rises from 0.70 V to 0.75 V. Find the dynamic resistance.*

$r_d=\dfrac{\Delta V}{\Delta I}=\dfrac{0.05}{10\times10^{-3}}$ [½]

**$r_d=5$ Ω** [½]
:::

In reverse bias, 10 V may drive only 1 µA. That is $10^7$ Ω, a million times more. That is how a [[multimeter]] tests a diode: a good one conducts one way only.

```ng-numerical
id: dynamic-resistance
title: Dynamic resistance from the characteristic
question: Near the knee of a diode, the current rises from {{I1}} mA to {{I2}} mA when the voltage rises from 0.70 V to {{V2}} V. Find the dynamic resistance.
var: I1 | 5 | 15 | 5
var: I2 | 20 | 40 | 5
var: V2 | 0.72 | 0.8 | 0.02
answer: (V2 - 0.7)/((I2 - I1)*1e-3)
unit: Ω
dp: 2
step: $r_d=\dfrac{\Delta V}{\Delta I}=\dfrac{ {{V2}}-0.70 }{({{I2}}-{{I1}})\times10^{-3}}$
step: $r_d=$ **{{(V2 - 0.7)/((I2 - I1)*1e-3):2}} Ω**
```

**In one breath:** Dynamic resistance is ΔV ÷ ΔI at a point on the curve: a few ohms in forward bias, about ten million ohms in reverse.

## Does this diode conduct?

*NCERT 14.6, applied to circuits*

Circuit questions with diodes need one test, made for each diode in turn: **is its p side (the triangle) at the higher potential?**

- **Yes:** forward biased. An *ideal* diode is then a plain wire. A real silicon diode is a wire that takes 0.7 V.
- **No:** reverse biased. Treat it as a break in the circuit.

```ng-figure
id: ch14-which
title: Same battery, two branches
svg:
<svg viewBox="0 0 344 186" role="img" aria-label="A 6 volt battery feeding two branches: diode 1 points along the current, diode 2 points against it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,30L290,30"/><path d="M40,170L290,170"/><path d="M40,30L40,92"/><path d="M40,104L40,170"/><path d="M27,92L53,92" stroke-width="1.8"/><path d="M33,104L47,104" stroke-width="3.2"/><text x="20" y="90" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="62" y="103" text-anchor="start" fill="currentColor" stroke="none">6 V</text><path d="M180,30L180,60"/><path d="M171,60L189,60L180,76Z" stroke-width="1.6" fill="#E0B400" fill-opacity="0.9"/><path d="M171,76L189,76" stroke-width="2.4"/><path d="M180,76L180,98"/><path d="M180,98L180,102L174,105L186,111L174,117L186,123L174,129L186,135L180,138L180,142"/><path d="M180,142L180,170"/><text x="162" y="73" text-anchor="end" fill="currentColor" stroke="none">D<tspan font-size="10" dy="3">1</tspan><tspan dy="-3">&#8203;</tspan></text><text x="166" y="125" text-anchor="end" fill="currentColor" stroke="none">100 Ω</text><path d="M290,30L290,60"/><path d="M281,76L299,76L290,60Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M281,60L299,60" stroke-width="2.4"/><path d="M290,76L290,98"/><path d="M290,98L290,102L284,105L296,111L284,117L296,123L284,129L296,135L290,138L290,142"/><path d="M290,142L290,170"/><text x="272" y="73" text-anchor="end" fill="currentColor" stroke="none">D<tspan font-size="10" dy="3">2</tspan><tspan dy="-3">&#8203;</tspan></text><text x="276" y="125" text-anchor="end" fill="currentColor" stroke="none">200 Ω</text><path d="M100,30L125,30" stroke="#E0B400" stroke-width="2.2"/><path d="M132,30L125,33.3L125,26.7Z" fill="#E0B400" stroke="none"/><path d="M180,146L180,155" stroke="#E0B400" stroke-width="2.2"/><path d="M180,162L176.7,155L183.3,155Z" fill="#E0B400" stroke="none"/></svg>
caption: Current leaves the + terminal and comes down each branch. D₁ points along it; D₂ points against it.
part: 204, 68 | D₁ conducts | Its triangle faces the + side.
part: 314, 68 | D₂ is off | No current in the 200 Ω resistor.
```

With ideal diodes, the current here is $6\div100=0.060$ A, or 60 mA. Reverse the battery and it is the other way round: D₂ conducts and the current is 30 mA.

```ng-numerical
id: diode-series
title: Current through a silicon diode
question: A {{V}} V battery, a {{R}} Ω resistor and a silicon diode are in series, with the diode forward biased. The diode drops 0.7 V when it conducts. Find the current.
var: V | 3 | 12 | 1
var: R | 100 | 500 | 50
answer: (V-0.7)/R*1000
unit: mA
dp: 1
tol: 2
step: The diode takes 0.7 V, so the resistor has ${{V}}-0.7={{V-0.7:1}}$ V
step: $I=\dfrac{ {{V-0.7:1}} }{ {{R}} }$ A $=$ **{{(V-0.7)/R*1000:1}} mA**
```

:::tip Turn the battery round
In reverse bias the same circuit carries practically no current, and the *whole* battery voltage is across the diode, not the resistor.
:::

**In one breath:** Check whether the p side is at the higher potential. If yes, an ideal diode is a wire (silicon takes 0.7 V); if no, it is a break.

## Half-wave rectifier

*NCERT 14.7 · Fig 14.18 · Exercise Q14.6*

Mains supply is AC, but a phone needs current that always flows one way. A diode passes one direction only, so it can do the change: **rectification**, in a circuit called a [[rectifier]].

The simplest one is a [[transformer]], one diode and a load resistor $R_L$ in series. In one half-cycle the diode is forward biased, current flows, and a voltage appears across $R_L$. In the other half the output is zero.

```ng-figure
id: ch14-half
title: Half-wave rectifier
svg:
<svg viewBox="0 0 400 118" role="img" aria-label="Half-wave rectifier circuit with input and output waveforms" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="40" cy="70" rx="7" ry="22" fill="none"/><ellipse cx="52" cy="70" rx="7" ry="22" fill="none"/><path d="M59,48L120,48"/><path d="M120,40L120,56L136,48Z" fill="currentColor"/><path d="M136,40L136,56" stroke-width="2"/><path d="M136,48L180,48"/><g transform="translate(180,70) rotate(90)"><path d="M-22,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L22,0"/></g><path d="M180,92L59,92"/><path d="M230,45L231.3,43.1L232.7,41.3L234,39.4L235.3,37.7L236.7,36L238,34.4L239.3,33L240.7,31.6L242,30.4L243.3,29.4L244.7,28.6L246,27.9L247.3,27.4L248.7,27.1L250,27L251.3,27.1L252.7,27.4L254,27.9L255.3,28.6L256.7,29.4L258,30.4L259.3,31.6L260.7,33L262,34.4L263.3,36L264.7,37.7L266,39.4L267.3,41.3L268.7,43.1L270,45L271.3,46.9L272.7,48.7L274,50.6L275.3,52.3L276.7,54L278,55.6L279.3,57L280.7,58.4L282,59.6L283.3,60.6L284.7,61.4L286,62.1L287.3,62.6L288.7,62.9L290,63L291.3,62.9L292.7,62.6L294,62.1L295.3,61.4L296.7,60.6L298,59.6L299.3,58.4L300.7,57L302,55.6L303.3,54L304.7,52.3L306,50.6L307.3,48.7L308.7,46.9L310,45L311.3,43.1L312.7,41.3L314,39.4L315.3,37.7L316.7,36L318,34.4L319.3,33L320.7,31.6L322,30.4L323.3,29.4L324.7,28.6L326,27.9L327.3,27.4L328.7,27.1L330,27L331.3,27.1L332.7,27.4L334,27.9L335.3,28.6L336.7,29.4L338,30.4L339.3,31.6L340.7,33L342,34.4L343.3,36L344.7,37.7L346,39.4L347.3,41.3L348.7,43.1L350,45L351.3,46.9L352.7,48.7L354,50.6L355.3,52.3L356.7,54L358,55.6L359.3,57L360.7,58.4L362,59.6L363.3,60.6L364.7,61.4L366,62.1L367.3,62.6L368.7,62.9L370,63L371.3,62.9L372.7,62.6L374,62.1L375.3,61.4L376.7,60.6L378,59.6L379.3,58.4L380.7,57L382,55.6L383.3,54L384.7,52.3L386,50.6L387.3,48.7L388.7,46.9L390,45" stroke-width="1.8"/><path d="M230,45L390,45" stroke-width="0.6"/><path class="u" d="M230,100L231.3,98.1L232.7,96.3L234,94.4L235.3,92.7L236.7,91L238,89.4L239.3,88L240.7,86.6L242,85.4L243.3,84.4L244.7,83.6L246,82.9L247.3,82.4L248.7,82.1L250,82L251.3,82.1L252.7,82.4L254,82.9L255.3,83.6L256.7,84.4L258,85.4L259.3,86.6L260.7,88L262,89.4L263.3,91L264.7,92.7L266,94.4L267.3,96.3L268.7,98.1L270,100L271.3,100L272.7,100L274,100L275.3,100L276.7,100L278,100L279.3,100L280.7,100L282,100L283.3,100L284.7,100L286,100L287.3,100L288.7,100L290,100L291.3,100L292.7,100L294,100L295.3,100L296.7,100L298,100L299.3,100L300.7,100L302,100L303.3,100L304.7,100L306,100L307.3,100L308.7,100L310,100L311.3,98.1L312.7,96.3L314,94.4L315.3,92.7L316.7,91L318,89.4L319.3,88L320.7,86.6L322,85.4L323.3,84.4L324.7,83.6L326,82.9L327.3,82.4L328.7,82.1L330,82L331.3,82.1L332.7,82.4L334,82.9L335.3,83.6L336.7,84.4L338,85.4L339.3,86.6L340.7,88L342,89.4L343.3,91L344.7,92.7L346,94.4L347.3,96.3L348.7,98.1L350,100L351.3,100L352.7,100L354,100L355.3,100L356.7,100L358,100L359.3,100L360.7,100L362,100L363.3,100L364.7,100L366,100L367.3,100L368.7,100L370,100L371.3,100L372.7,100L374,100L375.3,100L376.7,100L378,100L379.3,100L380.7,100L382,100L383.3,100L384.7,100L386,100L387.3,100L388.7,100L390,100" stroke-width="1.8"/><path d="M230,100L390,100" stroke-width="0.6"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="46" y="104" font-size="12.5">transformer</text><text x="128" y="34" font-size="12.5">D</text><text x="190" y="74" text-anchor="start" font-size="12.5">R<tspan font-size="9" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><text x="390" y="30" text-anchor="end" font-size="12.5">input</text><text x="390" y="85" text-anchor="end" font-size="12.5">output</text></g></svg>
caption: Half-wave rectifier: the diode conducts only in the half-cycles when it is forward-biased, so only those halves appear across the load. Output frequency = input frequency (50 Hz).
part: 100, 70 | Diode D | Conducts only when forward biased.
part: 157, 70 | Load $R_{L}$ | Output appears across it.
part: 290, 86 | Output | Half-waves; frequency = input frequency.
```

There is one pulse for each cycle, so 50 Hz in gives **50 Hz** out. Half of every cycle is wasted.

In the "off" half the diode stands the full peak in reverse, so its breakdown voltage must be well above that peak.

```ng-video
id: watch-half-wave
title: Half wave rectifiers | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=9xoByZ9qyPo
channel: Khan Academy India - English
note: Then draw the input wave and, straight below it on the same time axis, the output across the load.
```

```ng-explain
id: half-wave-flip
prompt: The diode of a half-wave rectifier is taken out and put back the other way round. In two lines, say what the output looks like now.
lines: 2
answer: The diode now conducts in the other half-cycle, and the current through the load is reversed. The output is again one pulse per cycle at 50 Hz, but all the pulses are negative.
```

**In one breath:** One diode passes only one half of each cycle, so the output is one pulse per cycle: 50 Hz in, 50 Hz out.

## Full-wave rectifier

*NCERT 14.7 · Fig 14.19 · Exercise Q14.6*

To use both halves, take two diodes and a **centre-tap transformer**, whose secondary has a connection at its middle. Measured from the middle, the two ends are always opposite: when A is positive, B is negative.

```ng-figure
id: ch14-full
title: Full-wave rectifier
svg:
<svg viewBox="0 0 400 145" role="img" aria-label="Full-wave centre-tap rectifier with input and output waveforms" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="40" cy="75" rx="7" ry="40" fill="none"/><ellipse cx="52" cy="75" rx="7" ry="40" fill="none"/><path d="M59,35L120,35"/><path d="M120,27L120,43L136,35Z" fill="currentColor"/><path d="M136,27L136,43" stroke-width="2"/><path d="M59,115L120,115"/><path d="M120,107L120,123L136,115Z" fill="currentColor"/><path d="M136,107L136,123" stroke-width="2"/><path d="M136,35L175,35"/><path d="M136,115L175,115"/><path d="M175,35L175,115"/><path d="M59,75L100,75"/><g transform="translate(130,75) rotate(0)"><path d="M-30,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L30,0"/></g><path d="M160,75L175,75"/><circle cx="59" cy="75" r="2.2" fill="currentColor"/><path d="M230,50L231.3,48.1L232.7,46.3L234,44.4L235.3,42.7L236.7,41L238,39.4L239.3,38L240.7,36.6L242,35.4L243.3,34.4L244.7,33.6L246,32.9L247.3,32.4L248.7,32.1L250,32L251.3,32.1L252.7,32.4L254,32.9L255.3,33.6L256.7,34.4L258,35.4L259.3,36.6L260.7,38L262,39.4L263.3,41L264.7,42.7L266,44.4L267.3,46.3L268.7,48.1L270,50L271.3,51.9L272.7,53.7L274,55.6L275.3,57.3L276.7,59L278,60.6L279.3,62L280.7,63.4L282,64.6L283.3,65.6L284.7,66.4L286,67.1L287.3,67.6L288.7,67.9L290,68L291.3,67.9L292.7,67.6L294,67.1L295.3,66.4L296.7,65.6L298,64.6L299.3,63.4L300.7,62L302,60.6L303.3,59L304.7,57.3L306,55.6L307.3,53.7L308.7,51.9L310,50L311.3,48.1L312.7,46.3L314,44.4L315.3,42.7L316.7,41L318,39.4L319.3,38L320.7,36.6L322,35.4L323.3,34.4L324.7,33.6L326,32.9L327.3,32.4L328.7,32.1L330,32L331.3,32.1L332.7,32.4L334,32.9L335.3,33.6L336.7,34.4L338,35.4L339.3,36.6L340.7,38L342,39.4L343.3,41L344.7,42.7L346,44.4L347.3,46.3L348.7,48.1L350,50L351.3,51.9L352.7,53.7L354,55.6L355.3,57.3L356.7,59L358,60.6L359.3,62L360.7,63.4L362,64.6L363.3,65.6L364.7,66.4L366,67.1L367.3,67.6L368.7,67.9L370,68L371.3,67.9L372.7,67.6L374,67.1L375.3,66.4L376.7,65.6L378,64.6L379.3,63.4L380.7,62L382,60.6L383.3,59L384.7,57.3L386,55.6L387.3,53.7L388.7,51.9L390,50" stroke-width="1.8"/><path d="M230,50L390,50" stroke-width="0.6"/><path class="u" d="M230,112L231.3,110.1L232.7,108.3L234,106.4L235.3,104.7L236.7,103L238,101.4L239.3,100L240.7,98.6L242,97.4L243.3,96.4L244.7,95.6L246,94.9L247.3,94.4L248.7,94.1L250,94L251.3,94.1L252.7,94.4L254,94.9L255.3,95.6L256.7,96.4L258,97.4L259.3,98.6L260.7,100L262,101.4L263.3,103L264.7,104.7L266,106.4L267.3,108.3L268.7,110.1L270,112L271.3,110.1L272.7,108.3L274,106.4L275.3,104.7L276.7,103L278,101.4L279.3,100L280.7,98.6L282,97.4L283.3,96.4L284.7,95.6L286,94.9L287.3,94.4L288.7,94.1L290,94L291.3,94.1L292.7,94.4L294,94.9L295.3,95.6L296.7,96.4L298,97.4L299.3,98.6L300.7,100L302,101.4L303.3,103L304.7,104.7L306,106.4L307.3,108.3L308.7,110.1L310,112L311.3,110.1L312.7,108.3L314,106.4L315.3,104.7L316.7,103L318,101.4L319.3,100L320.7,98.6L322,97.4L323.3,96.4L324.7,95.6L326,94.9L327.3,94.4L328.7,94.1L330,94L331.3,94.1L332.7,94.4L334,94.9L335.3,95.6L336.7,96.4L338,97.4L339.3,98.6L340.7,100L342,101.4L343.3,103L344.7,104.7L346,106.4L347.3,108.3L348.7,110.1L350,112L351.3,110.1L352.7,108.3L354,106.4L355.3,104.7L356.7,103L358,101.4L359.3,100L360.7,98.6L362,97.4L363.3,96.4L364.7,95.6L366,94.9L367.3,94.4L368.7,94.1L370,94L371.3,94.1L372.7,94.4L374,94.9L375.3,95.6L376.7,96.4L378,97.4L379.3,98.6L380.7,100L382,101.4L383.3,103L384.7,104.7L386,106.4L387.3,108.3L388.7,110.1L390,112" stroke-width="1.8"/><path d="M230,112L390,112" stroke-width="0.6"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="46" y="128" font-size="12.5">centre-tap</text><text x="128" y="21" font-size="12.5">D₁</text><text x="128" y="138" font-size="12.5">D₂</text><text x="130" y="68" font-size="12.5">R<tspan font-size="9" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><text x="390" y="30" text-anchor="end" font-size="12.5">input</text><text x="390" y="92" text-anchor="end" font-size="12.5">output</text></g></svg>
caption: Full-wave rectifier: D₁ conducts in one half-cycle and D₂ in the other, both sending current the same way through the load. Every half-cycle appears at the output, so its frequency is 100 Hz.
part: 104, 55 | Diode D₁ | Conducts in one half-cycle.
part: 104, 96 | Diode D₂ | Conducts in the other half-cycle.
part: 157, 95 | Load $R_{L}$ | Current through it in the same direction both times.
part: 310, 126 | Output | Every half-cycle; frequency doubled.
```

A half-cycle later they swap, and so do the diodes. Watch the direction through the load: both loops enter it at the same end.

```ng-steps
id: full-wave-working
title: How the full-wave rectifier works
svg:
<svg viewBox="0 0 344 160" role="img" aria-label="Centre-tap rectifier: current takes the upper loop in one half-cycle and the lower loop in the next, always the same way through the load" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M24,34a5,7.7 0 0 1 0,15.3a5,7.7 0 0 1 0,15.3a5,7.7 0 0 1 0,15.3a5,7.7 0 0 1 0,15.3a5,7.7 0 0 1 0,15.3a5,7.7 0 0 1 0,15.3"/><path d="M44,34a5,7.7 0 0 0 0,15.3a5,7.7 0 0 0 0,15.3a5,7.7 0 0 0 0,15.3a5,7.7 0 0 0 0,15.3a5,7.7 0 0 0 0,15.3a5,7.7 0 0 0 0,15.3"/><path d="M32.5,32L32.5,128" stroke-width="1"/><path d="M35.5,32L35.5,128" stroke-width="1"/><path d="M44,34L82,34"/><path d="M82,26L82,42L98,34Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M98,26L98,42" stroke-width="2.4"/><path d="M98,34L196,34"/><path d="M44,126L82,126"/><path d="M82,118L82,134L98,126Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M98,118L98,134" stroke-width="2.4"/><path d="M98,126L196,126"/><path d="M196,34L196,126"/><path d="M44,80L96,80"/><path d="M152,80L196,80"/><path d="M96,80L108,80L111,74L117,86L123,74L129,86L135,74L141,86L144,80L152,80"/><text x="90" y="20" text-anchor="middle" fill="currentColor" stroke="none">D<tspan font-size="10" dy="3">1</tspan><tspan dy="-3">&#8203;</tspan></text><text x="90" y="152" text-anchor="middle" fill="currentColor" stroke="none">D<tspan font-size="10" dy="3">2</tspan><tspan dy="-3">&#8203;</tspan></text><text x="126" y="102" text-anchor="middle" fill="currentColor" stroke="none">R<tspan font-size="10" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><path d="M216,80L333,80" stroke-width="1.6"/><path d="M340,80L333,83.3L333,76.7Z" fill="currentColor" stroke="none"/><path d="M216,80L216,27" stroke-width="1.6"/><path d="M216,20L219.3,27L212.7,27Z" fill="currentColor" stroke="none"/><text x="222" y="24" text-anchor="start" fill="currentColor" stroke="none" font-size="12">output</text><text x="340" y="96" text-anchor="end" fill="currentColor" stroke="none" font-size="12">time</text><text x="56" y="28" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="56" y="143" text-anchor="middle" fill="currentColor" stroke="none">−</text></g><g data-step="2"><path d="M46,34L196,34L196,80L46,80" class="flow" stroke="#E0B400" stroke-width="2.6"/><path d="M218,80L219.4,73.1L220.8,66.4L222.2,60L223.6,54.1L225,48.9L226.4,44.4L227.8,40.8L229.2,38.2L230.6,36.5L232,36L233.4,36.5L234.8,38.2L236.2,40.8L237.6,44.4L239,48.9L240.4,54.1L241.8,60L243.2,66.4L244.6,73.1L246,80" stroke="#E0B400" stroke-width="2.4"/></g><g data-step="3"><path d="M46,126L196,126L196,80L46,80" class="flow u" stroke-width="2.6"/></g><g data-step="4"><path d="M246,80L247.4,73.1L248.8,66.4L250.2,60L251.6,54.1L253,48.9L254.4,44.4L255.8,40.8L257.2,38.2L258.6,36.5L260,36L261.4,36.5L262.8,38.2L264.2,40.8L265.6,44.4L267,48.9L268.4,54.1L269.8,60L271.2,66.4L272.6,73.1L274,80" class="u" stroke-width="2.4"/><path d="M274,80L275.4,73.1L276.8,66.4L278.2,60L279.6,54.1L281,48.9L282.4,44.4L283.8,40.8L285.2,38.2L286.6,36.5L288,36L289.4,36.5L290.8,38.2L292.2,40.8L293.6,44.4L295,48.9L296.4,54.1L297.8,60L299.2,66.4L300.6,73.1L302,80" stroke="#E0B400" stroke-width="2.4"/><path d="M302,80L303.4,73.1L304.8,66.4L306.2,60L307.6,54.1L309,48.9L310.4,44.4L311.8,40.8L313.2,38.2L314.6,36.5L316,36L317.4,36.5L318.8,38.2L320.2,40.8L321.6,44.4L323,48.9L324.4,54.1L325.8,60L327.2,66.4L328.6,73.1L330,80" class="u" stroke-width="2.4"/></g><g data-step="5"><path d="M232,36L233,36.3L234,37L235,37.5L236,38L237,38.5L238,39L239,39.5L240,40L241,40.5L242,40.9L243,41.4L244,41.9L245,42.3L246,42.8L247,43.2L248,43.6L249,44.1L250,44.5L251,44.9L252,45.3L253,45.7L254,45.6L255,42.7L256,40.4L257,38.5L258,37.1L259,36.3L260,36L261,36.3L262,37L263,37.5L264,38L265,38.5L266,39L267,39.5L268,40L269,40.5L270,40.9L271,41.4L272,41.9L273,42.3L274,42.8L275,43.2L276,43.6L277,44.1L278,44.5L279,44.9L280,45.3L281,45.7L282,45.6L283,42.7L284,40.4L285,38.5L286,37.1L287,36.3L288,36L289,36.3L290,37L291,37.5L292,38L293,38.5L294,39L295,39.5L296,40L297,40.5L298,40.9L299,41.4L300,41.9L301,42.3L302,42.8L303,43.2L304,43.6L305,44.1L306,44.5L307,44.9L308,45.3L309,45.7L310,45.6L311,42.7L312,40.4L313,38.5L314,37.1L315,36.3L316,36L317,36.3L318,37L319,37.5L320,38L321,38.5L322,39L323,39.5L324,40L325,40.5L326,40.9L327,41.4L328,41.9L329,42.3L330,42.8" stroke-width="2"/><text x="278" y="120" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">with a capacitor</text></g></svg>
step: First half-cycle: the top end is positive. **D₁** is forward biased and conducts; **D₂** is reverse biased.
step: The gold loop: through D₁, through $R_L$ **from right to left**, back to the centre tap. This gives the first pulse.
step: Next half-cycle: the bottom end is positive. **D₂** conducts and D₁ is off. The other loop also crosses $R_L$ from right to left.
step: So every half-cycle gives a pulse of the **same sign**: 100 pulses a second from a 50 Hz input.
step: A capacitor across $R_L$ charges at each peak and smooths the pulses into nearly steady DC.
```

:::formula Rectifier output frequency
Half-wave: output frequency = input frequency (50 Hz for mains)

Full-wave: output frequency = 2 × input frequency (100 Hz)
:::

Each diode works with only half of the secondary, so the output peak is the peak of **one half**, not of the whole winding.

:::skeleton Answer skeleton: full-wave rectifier (3 marks)
Labelled circuit: centre-tap transformer, diodes D₁ and D₂, load $R_L$ from the joined diode ends to the centre tap [1]

Working: first half-cycle D₁ forward biased, D₂ reverse; second half-cycle D₂ forward, D₁ reverse; current through $R_L$ in the same direction both times [1]

Input and output waveforms (output: every half-cycle positive; frequency 100 Hz for 50 Hz input) [1]
:::

```ng-draw
id: draw-full-wave
title: Draw the full-wave rectifier with input and output waveforms
svg: ref: notes#ch14-full
time: 4
```

```ng-video
id: watch-full-wave
title: Full wave rectifiers | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=Oy4384Od1vA
channel: Khan Academy India - English
note: Then draw the centre-tap full-wave rectifier and its input and output waveforms one under the other.
```

```ng-numerical
id: full-wave-peak
title: Peak output of a full-wave rectifier
question: Each half of a centre-tap secondary gives {{V}} V rms at 50 Hz. Each silicon diode drops 0.7 V when it conducts. Find the peak voltage across the load.
var: V | 6 | 24 | 3
let: Vm = sqrt(2)*V
answer: Vm - 0.7
unit: V
dp: 1
tol: 2
step: Peak of each half: $V_m=\sqrt2\times{{V}}={{Vm:2}}$ V
step: Peak across load $=V_m-0.7=$ **{{Vm-0.7:1}} V**, and the pulses come at **100 Hz**
```

**In one breath:** Two diodes and a centre-tap transformer use both halves of the cycle. The load current always flows one way, in 100 pulses a second from 50 Hz mains.

## Smoothing the pulses

*NCERT 14.7 · Fig 14.20*

The output of a rectifier never changes direction, but it keeps falling to zero. A large [[capacitor]] across the load acts as a store.

```ng-figure
id: ch14-filter
title: Filling the gaps
svg:
<svg viewBox="0 0 344 144" role="img" aria-label="Pulses of a full-wave rectifier, dashed, and the nearly steady output when a capacitor is added" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,120L331,120" stroke-width="1.6"/><path d="M338,120L331,123.3L331,116.7Z" fill="currentColor" stroke="none"/><path d="M34,120L34,25" stroke-width="1.6"/><path d="M34,18L37.3,25L30.7,25Z" fill="currentColor" stroke="none"/><text x="40" y="24" text-anchor="start" fill="currentColor" stroke="none">output voltage</text><text x="338" y="137" text-anchor="end" fill="currentColor" stroke="none">time</text><path d="M34,120L36,114.1L38,108.2L40,102.4L42,96.7L44,91.2L46,85.9L48,80.8L50,76L52,71.6L54,67.5L56,63.7L58,60.4L60,57.5L62,55L64,53.1L66,51.6L68,50.6L70,50.1L72,50.1L74,50.6L76,51.6L78,53.1L80,55L82,57.5L84,60.4L86,63.7L88,67.5L90,71.6L92,76L94,80.8L96,85.9L98,91.2L100,96.7L102,102.4L104,108.2L106,114.1L108,120L110,114.1L112,108.2L114,102.4L116,96.7L118,91.2L120,85.9L122,80.8L124,76L126,71.6L128,67.5L130,63.7L132,60.4L134,57.5L136,55L138,53.1L140,51.6L142,50.6L144,50.1L146,50.1L148,50.6L150,51.6L152,53.1L154,55L156,57.5L158,60.4L160,63.7L162,67.5L164,71.6L166,76L168,80.8L170,85.9L172,91.2L174,96.7L176,102.4L178,108.2L180,114.1L182,120L184,114.1L186,108.2L188,102.4L190,96.7L192,91.2L194,85.9L196,80.8L198,76L200,71.6L202,67.5L204,63.7L206,60.4L208,57.5L210,55L212,53.1L214,51.6L216,50.6L218,50.1L220,50.1L222,50.6L224,51.6L226,53.1L228,55L230,57.5L232,60.4L234,63.7L236,67.5L238,71.6L240,76L242,80.8L244,85.9L246,91.2L248,96.7L250,102.4L252,108.2L254,114.1L256,120L258,114.1L260,108.2L262,102.4L264,96.7L266,91.2L268,85.9L270,80.8L272,76L274,71.6L276,67.5L278,63.7L280,60.4L282,57.5L284,55L286,53.1L288,51.6L290,50.6L292,50.1L294,50.1L296,50.6L298,51.6L300,53.1L302,55L304,57.5L306,60.4L308,63.7L310,67.5L312,71.6L314,76L316,80.8L318,85.9L320,91.2L322,96.7L324,102.4L326,108.2L328,114.1L330,120" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M72,50.1L74,50.6L76,51.6L78,52.9L80,53.8L82,54.6L84,55.4L86,56.2L88,56.9L90,57.7L92,58.5L94,59.2L96,60L98,60.7L100,61.4L102,62.1L104,62.8L106,63.5L108,64.2L110,64.9L112,65.6L114,66.2L116,66.9L118,67.6L120,68.2L122,68.8L124,69.5L126,70.1L128,67.5L130,63.7L132,60.4L134,57.5L136,55L138,53.1L140,51.6L142,50.6L144,50.1L146,50.1L148,50.6L150,51.6L152,52.9L154,53.8L156,54.6L158,55.4L160,56.2L162,56.9L164,57.7L166,58.5L168,59.2L170,60L172,60.7L174,61.4L176,62.1L178,62.8L180,63.5L182,64.2L184,64.9L186,65.6L188,66.2L190,66.9L192,67.6L194,68.2L196,68.8L198,69.5L200,70.1L202,67.5L204,63.7L206,60.4L208,57.5L210,55L212,53.1L214,51.6L216,50.6L218,50.1L220,50.1L222,50.6L224,51.6L226,52.9L228,53.8L230,54.6L232,55.4L234,56.2L236,56.9L238,57.7L240,58.5L242,59.2L244,60L246,60.7L248,61.4L250,62.1L252,62.8L254,63.5L256,64.2L258,64.9L260,65.6L262,66.2L264,66.9L266,67.6L268,68.2L270,68.8L272,69.5L274,70.1L276,67.5L278,63.7L280,60.4L282,57.5L284,55L286,53.1L288,51.6L290,50.6L292,50.1L294,50.1L296,50.6L298,51.6L300,52.9L302,53.8L304,54.6L306,55.4L308,56.2L310,56.9L312,57.7L314,58.5L316,59.2L318,60L320,60.7L322,61.4L324,62.1L326,62.8L328,63.5L330,64.2" class="u" stroke-width="2.6"/><path d="M71,50L326.3,50" stroke-width="0.8" stroke-dasharray="2 4"/></svg>
caption: Dashed: the pulses alone. Solid: with a capacitor across the load.
part: 145, 32 | Peak | The capacitor charges to the peak voltage.
part: 108, 80 | Falling slowly | The diodes are off; the capacitor alone feeds the load.
part: 206, 32 | Topped up | The next pulse overtakes and charges it again.
```

Between peaks the capacitor feeds the load and its voltage sags. How much depends on the **time constant** $R_LC$. A large one means a slow fall and a steadier output, so filters use large capacitors. The wobble that is left is the [[ripple]]. With no load at all the capacitor simply stays at the peak.

```ng-graph
id: ripple-graph
title: Choose the capacitor
x: time (ms) | 5 | 45
y: output ÷ peak | 0 | 1.1
curve: with capacitor | max(abs(sin(pi*x/10)), exp(-(x-10*round((x-5)/10-0.4999)-5)/T))
curve: pulses alone | abs(sin(pi*x/10))
slider: T | time constant (ms) | 2 | 100 | 1 | 20
preset: Small capacitor | T=5
preset: Large capacitor | T=100
note: The pulses come every 10 ms. When the time constant is much longer than that, the voltage has no time to fall.
```

:::tip Why full-wave is easier to smooth
Its pulses come every 10 ms, not every 20 ms. The capacitor has half as long to discharge, so the same capacitor leaves about half the ripple.
:::

```ng-explain
id: bigger-load
prompt: A charger's smoothed output is steady with a small load. In three lines, say what happens to the ripple when the load draws a much larger current, and why.
lines: 3
answer: A larger current means a smaller load resistance, so the time constant is shorter. The capacitor empties faster between peaks and its voltage falls further. The ripple grows.
```

**In one breath:** A capacitor across the load charges at each peak and feeds the load in between. The longer the time constant, the smaller the ripple.

## Drawings to have ready

*NCERT Figs 14.2, 14.9, 14.16, 14.18, 14.19*

Five drawings cover nearly all of this unit. You have done the junction and the full-wave rectifier. Here are the other three.

```ng-draw
id: draw-bands
title: Draw the energy bands of a conductor, an insulator and a semiconductor
svg: ref: notes#ch14-bands
time: 3
```

```ng-draw
id: draw-diode-iv
title: Sketch the I–V characteristic of a p-n junction diode
svg: ref: notes#ch14-iv
time: 3
```

```ng-draw
id: draw-half-wave
title: Draw the half-wave rectifier with input and output waveforms
svg: ref: notes#ch14-half
time: 3
```

```ng-fill
id: label-that-wins
title: The label that is forgotten
cols: Drawing | Do not leave out
row: Three band diagrams | [[Eg marked, with 3 eV as the border]]
row: p-n junction | [[fixed ions: − on p, + on n]]
row: V–I curve | [[mA above, µA below]]
row: Full-wave rectifier | [[the centre tap, and both waves]]
```

**In one breath:** Five drawings carry this chapter: bands, junction, V–I curve, half-wave and full-wave rectifier. Label them fully and draw the waves under each other.
