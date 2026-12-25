# Ch 8 · Electromagnetic Waves

A changing magnetic field makes an electric field: that was induction. Maxwell asked whether the reverse is true. His yes, one extra term in one law, led him to waves of electric and magnetic field that cross empty space at the speed of light. Radio, light and X-rays are all such waves. Two questions run through the chapter: *what is changing, and what does the change make?*

*Read beside the book:* [NCERT Physics Part I, Chapter 8](https://ncert.nic.in/textbook.php?leph1=8-8). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Parallel-plate capacitor** (Ch 2): field between the plates $E=\sigma/\varepsilon_0$.
- **Ampère's circuital law** (Ch 4): $\oint\vec B\cdot d\vec l=\mu_0i$.
- **Faraday's law** (Ch 6): a changing magnetic flux makes an electric field.
- **Wave speed** (Class 11, Waves): $v=\nu\lambda$.
:::

## A hole in Ampère's law

*NCERT 8.1, 8.2 · Figure 8.1*

[[Ampère's law|amperes-circuital-law]] says $\oint\vec B\cdot d\vec l=\mu_0i$, where $i$ is the current through **any** surface that has the loop as its rim. Usually every surface gives the same answer, because a current that enters must come out. Maxwell tried the law on a [[capacitor]] while it was charging.

```ng-figure
id: ch08-surfaces
title: One rim, two surfaces
svg:
<svg viewBox="0 0 344 268" role="img" aria-label="One circular rim round the wire of a charging capacitor, closed first by a flat disc cut by the wire, then by a pot-shaped surface that passes between the plates" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="90" cy="56" rx="11" ry="42" class="uf u" fill-opacity="0.3" stroke-width="2.2"/><path d="M12,56L214,56" stroke-width="2"/><path d="M262,56L332,56" stroke-width="2"/><path d="M214,26L214,86" stroke-width="3.4"/><path d="M262,26L262,86" stroke-width="3.4"/><path d="M219,36L252.2,36" stroke-dasharray="4 3"/><path d="M257,36L251,38.5L251,33.5Z" fill="currentColor" stroke="none"/><path d="M219,49L252.2,49" stroke-dasharray="4 3"/><path d="M257,49L251,51.5L251,46.5Z" fill="currentColor" stroke="none"/><path d="M219,63L252.2,63" stroke-dasharray="4 3"/><path d="M257,63L251,65.5L251,60.5Z" fill="currentColor" stroke="none"/><path d="M219,76L252.2,76" stroke-dasharray="4 3"/><path d="M257,76L251,78.5L251,73.5Z" fill="currentColor" stroke="none"/><path d="M28,44L51.6,44" stroke="#E0B400" stroke-width="2.2"/><path d="M58,44L50,47.4L50,40.6Z" fill="#E0B400" stroke="none"/><path d="M290,44L313.6,44" stroke="#E0B400" stroke-width="2.2"/><path d="M320,44L312,47.4L312,40.6Z" fill="#E0B400" stroke="none"/><path d="M90,142C130,132 200,134 226,146Q240,156 240,184Q240,212 226,222C200,234 130,236 90,226" class="uf u" fill-opacity="0.16" stroke-width="2"/><ellipse cx="90" cy="184" rx="11" ry="42" class="u" stroke-width="2.2"/><path d="M12,184L214,184" stroke-width="2"/><path d="M262,184L332,184" stroke-width="2"/><path d="M214,154L214,214" stroke-width="3.4"/><path d="M262,154L262,214" stroke-width="3.4"/><path d="M219,164L252.2,164" stroke-dasharray="4 3"/><path d="M257,164L251,166.5L251,161.5Z" fill="currentColor" stroke="none"/><path d="M219,177L252.2,177" stroke-dasharray="4 3"/><path d="M257,177L251,179.5L251,174.5Z" fill="currentColor" stroke="none"/><path d="M219,191L252.2,191" stroke-dasharray="4 3"/><path d="M257,191L251,193.5L251,188.5Z" fill="currentColor" stroke="none"/><path d="M219,204L252.2,204" stroke-dasharray="4 3"/><path d="M257,204L251,206.5L251,201.5Z" fill="currentColor" stroke="none"/><path d="M28,172L51.6,172" stroke="#E0B400" stroke-width="2.2"/><path d="M58,172L50,175.4L50,168.6Z" fill="#E0B400" stroke="none"/><path d="M290,172L313.6,172" stroke="#E0B400" stroke-width="2.2"/><path d="M320,172L312,175.4L312,168.6Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="43" y="34" text-anchor="middle">i</text><text x="305" y="34" text-anchor="middle">i</text><text x="172" y="120" text-anchor="middle">Flat surface: the current i cuts it</text><text x="43" y="162" text-anchor="middle">i</text><text x="305" y="162" text-anchor="middle">i</text><text x="172" y="252" text-anchor="middle">Pot-shaped surface: only the field E cuts it</text></g></svg>
caption: Both surfaces have the same circular rim round the wire. Gold: the current. Dashed: the electric field between the plates.
part: 90, 56 | Flat disc | The wire cuts it, so Ampère's law gives B on the rim.
part: 170, 152 | Side of the pot | It touches no wire.
part: 240, 200 | Bottom of the pot | Lies in the gap: no charge crosses it, but the electric field does.
```

Take a loop round the wire.

- Close it with a **flat disc**. The wire cuts the disc, so $\oint\vec B\cdot d\vec l=\mu_0i$.
- Close the same loop with a **pot** whose bottom lies between the plates. No charge crosses the gap, so the current through the pot is zero and $\oint\vec B\cdot d\vec l=0$.

The loop is the same, so $B$ on it is the same. It cannot be both $\mu_0i/2\pi r$ and zero. The law is not wrong for steady currents, but something is missing from it when things change.

```ng-draw
id: draw-two-surfaces
title: Draw one loop with two surfaces
svg: ref: notes#ch08-surfaces
time: 4
```

```ng-explain
id: why-ampere-fails
prompt: In three lines, say how a charging capacitor shows that Ampère's law is incomplete.
lines: 3
answer: Take a loop round the wire. A flat surface on it is cut by the current i, but a pot-shaped surface on the same loop passes between the plates and is cut by no current. The law then gives two values of B for one loop, so a term is missing.
```

**In one breath:** One loop, two surfaces: the flat one is cut by the current, the one through the gap is not, so Ampère's law contradicts itself while a capacitor charges.

## Displacement current

*NCERT 8.2 · Equations 8.3 to 8.6 · Exercise Q8.1*

Something does pass through the pot: the **electric field** between the plates. And it is growing. The missing term must be built from the changing [[electric flux|electric-flux]], and it must come out equal to $i$.

```ng-figure
id: ch08-displacement
title: Displacement current
svg:
<svg viewBox="0 0 360 168" role="img" aria-label="Displacement current in the gap of a charging capacitor" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,90L140,90" stroke-width="1.8"/><path d="M220,90L340,90" stroke-width="1.8"/><path d="M140,40L140,140" stroke-width="3"/><path d="M220,40L220,140" stroke-width="3"/><path d="M60,80L100,80" stroke="#E0B400" stroke-width="2"/><path d="M100,80L94.5,82.4L94.5,77.6Z" fill="#E0B400" stroke="none"/><path d="M260,80L300,80" stroke="#E0B400" stroke-width="2"/><path d="M300,80L294.5,82.4L294.5,77.6Z" fill="#E0B400" stroke="none"/><path class="u" d="M146,55L214,55" stroke-dasharray="4 3"/><path class="uf" d="M214,55L210.3,56.6L210.3,53.4Z" stroke="none"/><path class="u" d="M146,75L214,75" stroke-dasharray="4 3"/><path class="uf" d="M214,75L210.3,76.6L210.3,73.4Z" stroke="none"/><path class="u" d="M146,105L214,105" stroke-dasharray="4 3"/><path class="uf" d="M214,105L210.3,106.6L210.3,103.4Z" stroke="none"/><path class="u" d="M146,125L214,125" stroke-dasharray="4 3"/><path class="uf" d="M214,125L210.3,126.6L210.3,123.4Z" stroke="none"/><ellipse cx="80" cy="90" rx="8" ry="26" fill="none" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="52" y="72" font-style="italic">i<tspan font-size="9" dy="3">c</tspan><tspan dy="-3">&#8203;</tspan></text><text x="280" y="72" font-style="italic">i<tspan font-size="9" dy="3">c</tspan><tspan dy="-3">&#8203;</tspan></text><text x="180" y="158" font-size="12.5">i<tspan font-size="9" dy="3">d</tspan><tspan dy="-3">&#8203;</tspan> = ε₀ dΦ<tspan font-size="9" dy="3">E</tspan><tspan dy="-3">&#8203;</tspan>/dt in the gap</text><text x="80" y="132" font-size="12.5">loop</text><text x="132" y="36" text-anchor="end">+q</text><text x="228" y="36" text-anchor="start">−q</text></g></svg>
caption: While the capacitor charges, conduction current $i_{c}$ flows in the wires but no charge crosses the gap. There the changing electric field acts as a displacement current $i_{d}$ equal to $i_{c}$, so the current is continuous.
part: 80, 90 | Conduction current $i_{c}$ | Flows in the wire while the capacitor charges.
part: 180, 90 | Gap between the plates | Changing E gives $i_d=\varepsilon_0\,d\Phi_E/dt$.
part: 140, 66 | Plate +q | Charge grows, so the field in the gap grows.
```

With charge $Q$ on plates of area $A$, the field between them and its flux through the pot are

$$E=\frac{Q}{\varepsilon_0A}$$

$$\Phi_E=EA=\frac{Q}{\varepsilon_0}$$

Differentiate:

$$\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=i$$

So $\varepsilon_0\,d\Phi_E/dt$ is exactly equal to the current in the wire. Maxwell called it the **[[displacement current|displacement-current]]** $i_d$. The ordinary current of moving charges is the **conduction current** $i_c$.

:::formula Displacement current
$i_d=\varepsilon_0\dfrac{d\Phi_E}{dt}$

**[[Ampère–Maxwell law|ampere-maxwell-law]]:**

$\displaystyle\oint\vec B\cdot d\vec l=\mu_0\left(i_c+\varepsilon_0\dfrac{d\Phi_E}{dt}\right)$
:::

Outside the plates there is only $i_c$. Between them there is only $i_d$. The total $i_c+i_d$ is the same through every surface, so the contradiction is gone.

:::skeleton Worked example: a capacitor on a steady charging current
*Two circular plates of radius 10 cm, 4 mm apart, are charged by a steady 0.2 A. Find the capacitance, the rate of rise of voltage, and the displacement current. Does Kirchhoff's junction rule hold at a plate?*

$C=\dfrac{\varepsilon_0\pi R^2}{d}$

$C=\dfrac{8.85\times10^{-12}\times0.0314}{4\times10^{-3}}=$ **69.5 pF** [1]

$\dfrac{dV}{dt}=\dfrac iC$

$=\dfrac{0.2}{69.5\times10^{-12}}=$ **2.9 × 10⁹ V s⁻¹** [1]

$i_d=i_c=$ **0.2 A**. Yes: count $i_c+i_d$, and what enters a plate equals what leaves it. [1]
:::

```ng-derive
id: derive-displacement-current
title: Show that the two currents are equal
prompt: A parallel-plate capacitor of plate area $A$ is being charged by a current $i_c$. Show that the displacement current between its plates equals $i_c$.
time: 5
check: Field between the plates $E=\dfrac{Q}{\varepsilon_0A}$ | 1
check: Electric flux $\Phi_E=EA=\dfrac{Q}{\varepsilon_0}$ | 1
check: $i_d=\varepsilon_0\dfrac{d\Phi_E}{dt}=\dfrac{dQ}{dt}=i_c$ | 1
```

```ng-video
id: watch-displacement-current
title: Displacement current & Ampere Maxwell's law | Electromagnetic waves | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=t-W6_fn_1bI
channel: Khan Academy India - English
note: Then draw a charging capacitor with two surfaces on one loop and write why $i_d=\varepsilon_0\,d\Phi_E/dt$ is needed.
```

```ng-numerical
id: displacement-current
title: Displacement current in a charging capacitor
question: A {{C}} µF capacitor is being charged so that its voltage rises at {{r}} × 10⁴ V/s. Find the displacement current between its plates.
var: C | 1 | 10 | 1
var: r | 1 | 10 | 1
answer: C*1e-6*r*1e4
unit: A
step: $i_d=i_c=\dfrac{dQ}{dt}=C\dfrac{dV}{dt}={{C}}\times10^{-6}\times{{r}}\times10^{4}$
step: $i_d=$ **{{C*1e-6*r*1e4}} A**
```

```ng-compare
id: conduction-vs-displacement
title: Conduction current vs displacement current
cols: Conduction | Displacement
row: Cause | flow of charges | changing flux
row: Where | in wires | in changing $E$ (capacitor gap)
row: Rate | $dq/dt$ | $\varepsilon_0\,d\Phi_E/dt$
row: Makes a B field | yes | yes
```

:::tip No charge crosses the gap
"Current" here means "makes a magnetic field like a current". When the capacitor is full, $\Phi_E$ stops changing and both $i_c$ and $i_d$ are zero.
:::

**In one breath:** The changing electric flux between the plates acts as a displacement current equal to the current in the wires; add it to Ampère's law and every surface agrees.

## The magnetic field between the plates

*NCERT 8.2 · Figure 8.2 · Exercise Q8.2*

If $i_d$ really acts as a current, there must be a magnetic field in the gap, where there is no wire at all. There is, and it has been measured. By symmetry its lines are circles about the axis.

```ng-figure
id: ch08-between
title: B between circular plates
svg:
<svg viewBox="0 0 344 186" role="img" aria-label="Left: a round plate seen face on with circular magnetic field lines inside and outside its edge. Right: B rises in proportion to r up to the plate edge, then falls as 1 over r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="84" cy="92" r="52" class="uf" fill-opacity="0.14" stroke-width="2"/><circle cx="84" cy="92" r="26" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M110,89L113.4,97L106.6,97Z" fill="#E0B400" stroke="none"/><circle cx="84" cy="92" r="68" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M152,89L155.4,97L148.6,97Z" fill="#E0B400" stroke="none"/><circle cx="84" cy="92" r="2" fill="currentColor"/><circle cx="66" cy="66" r="2" fill="currentColor"/><circle cx="102" cy="66" r="2" fill="currentColor"/><circle cx="66" cy="118" r="2" fill="currentColor"/><circle cx="102" cy="118" r="2" fill="currentColor"/><circle cx="48" cy="92" r="2" fill="currentColor"/><circle cx="120" cy="92" r="2" fill="currentColor"/><path d="M190,150L329.6,150"/><path d="M336,150L328,153.4L328,146.6Z" fill="currentColor" stroke="none"/><path d="M190,150L190,34.4"/><path d="M190,28L193.4,36L186.6,36Z" fill="currentColor" stroke="none"/><path d="M250,150L250,50" stroke-width="1" stroke-dasharray="3 3"/><path d="M190,150L250,56L250,56L252.5,59.8L255.1,63.3L257.6,66.6L260.1,69.6L262.7,72.4L265.2,75L267.7,77.4L270.3,79.7L272.8,81.9L275.3,83.9L277.9,85.8L280.4,87.6L282.9,89.3L285.5,90.9L288,92.4L290.5,93.9L293.1,95.3L295.6,96.6L298.1,97.8L300.7,99L303.2,100.2L305.7,101.3L308.3,102.3L310.8,103.3L313.3,104.3L315.9,105.2L318.4,106.1L320.9,106.9L323.5,107.7L326,108.5" stroke="#E0B400" stroke-width="2.4"/><g fill="currentColor" stroke="none"><text x="84" y="178" text-anchor="middle">plate, face on</text><text x="202" y="34" text-anchor="start">B</text><text x="334" y="168" text-anchor="middle">r</text><text x="250" y="168" text-anchor="middle">r = R</text><text x="214" y="92" text-anchor="end">∝ r</text><text x="300" y="76" text-anchor="middle">∝ 1/r</text></g></svg>
caption: Left: the field in the gap points towards you (dots); gold circles are lines of B. Right: how B depends on the distance r from the axis.
part: 58, 92 | Circle inside the edge | Encloses only a share r²/R² of the displacement current.
part: 147, 122 | Circle outside the edge | Encloses all of it, just like a circle round the wire.
part: 250, 56 | Edge of the plate | B is largest here.
```

For circular plates of radius $R$, a circle of radius $r<R$ encloses only the share $r^2/R^2$ of the displacement current:

$$B(2\pi r)=\mu_0i\,\frac{r^2}{R^2}$$

:::formula Field between circular plates
Inside ($r<R$): $B=\dfrac{\mu_0i\,r}{2\pi R^2}$

Outside ($r>R$): $B=\dfrac{\mu_0i}{2\pi r}$, the same as for a wire
:::

This is the same pattern as inside and outside a thick wire (Ch 4), and for the same reason.

:::skeleton Worked example: field in the gap
*A 2 A current charges plates of radius 10 cm. Find $B$ between the plates 5 cm from the axis.*

$B=\dfrac{\mu_0i\,r}{2\pi R^2}=\dfrac{2\times10^{-7}\times2\times0.05}{(0.10)^2}$ [1]

$B=$ **2 × 10⁻⁶ T** [1]
:::

On an ac supply both currents alternate. They are equal at every instant, so their rms values are equal too. For the amplitude of $B$, put the **peak** current $\sqrt2\,I_\text{rms}$ in the formula.

```ng-graph
id: gap-field
title: B from the axis outwards
x: r (cm) | 0 | 30
y: B (µT) | 0 | 6
curve: B in the plane between the plates | 20*i*min(x/R^2, 1/x)
slider: i | current $i$ (A) | 0.5 | 2 | 0.5 | 1.5
slider: R | plate radius $R$ (cm) | 6 | 15 | 1 | 10
note: The peak is always at the edge, $r=R$. Outside the edge the size of the plates no longer matters.
```

```ng-fill
id: gap-field-fill
title: Where in the gap?
cols: Point | B compared with the edge
row: On the axis | [[zero]]
row: Half-way to the edge | [[half]]
row: At the edge | [[largest]]
row: At twice the plate radius | [[half again]]
```

**In one breath:** The displacement current makes circular magnetic field lines in the gap: $B$ grows as $r$ up to the plate edge and falls as $1/r$ beyond it.

## Four equations for electricity and magnetism

*NCERT 8.2, box "Maxwell's equations in vacuum"*

With the new term in place, four laws hold everything you have learnt about fields since Chapter 1. They are called [[Maxwell's equations|maxwells-equations]].

```ng-figure
id: ch08-four
title: Maxwell's equations in pictures
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="Four small pictures: field lines leaving a charge; closed magnetic lines of a bar magnet; a changing magnetic field ringed by an electric field; a changing electric field ringed by a magnetic field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M172,8L172,232" stroke-width="0.7"/><path d="M8,120L336,120" stroke-width="0.7"/><circle cx="86" cy="50" r="9" class="uf u" fill-opacity="0.3"/><path d="M98,50L116.4,50" class="u"/><path d="M122,50L115,52.9L115,47.1Z" class="uf" stroke="none"/><path d="M94.5,58.5L107.5,71.5" class="u"/><path d="M111.5,75.5L104.4,72.6L108.6,68.4Z" class="uf" stroke="none"/><path d="M86,62L86,80.4" class="u"/><path d="M86,86L83.1,79L88.9,79Z" class="uf" stroke="none"/><path d="M77.5,58.5L64.5,71.5" class="u"/><path d="M60.5,75.5L63.4,68.4L67.6,72.6Z" class="uf" stroke="none"/><path d="M74,50L55.6,50" class="u"/><path d="M50,50L57,47.1L57,52.9Z" class="uf" stroke="none"/><path d="M77.5,41.5L64.5,28.5" class="u"/><path d="M60.5,24.5L67.6,27.4L63.4,31.6Z" class="uf" stroke="none"/><path d="M86,38L86,19.6" class="u"/><path d="M86,14L88.9,21L83.1,21Z" class="uf" stroke="none"/><path d="M94.5,41.5L107.5,28.5" class="u"/><path d="M111.5,24.5L108.6,31.6L104.4,27.4Z" class="uf" stroke="none"/><rect x="238" y="41" width="40" height="18" stroke-width="1.6"/><path d="M258,41L258,59"/><path d="M278,47C296.2,41.6 283.6,28 258,28C232.4,28 219.8,41.6 238,47" stroke="#E0B400"/><path d="M254,28L261,25.1L261,30.9Z" fill="#E0B400" stroke="none"/><path d="M278,53C296.2,58.4 283.6,72 258,72C232.4,72 219.8,58.4 238,53" stroke="#E0B400"/><path d="M254,72L261,69.1L261,74.9Z" fill="#E0B400" stroke="none"/><path d="M278,47C311.8,34.4 288.4,16 258,16C227.6,16 204.2,34.4 238,47" stroke="#E0B400"/><path d="M254,16L261,13.1L261,18.9Z" fill="#E0B400" stroke="none"/><path d="M278,53C311.8,65.6 288.4,84 258,84C227.6,84 204.2,65.6 238,53" stroke="#E0B400"/><path d="M254,84L261,81.1L261,86.9Z" fill="#E0B400" stroke="none"/><path d="M72,194L72,144.4" stroke="#E0B400" stroke-width="2"/><path d="M72,138L75.4,146L68.6,146Z" fill="#E0B400" stroke="none"/><path d="M86,194L86,144.4" stroke="#E0B400" stroke-width="2"/><path d="M86,138L89.4,146L82.6,146Z" fill="#E0B400" stroke="none"/><path d="M100,194L100,144.4" stroke="#E0B400" stroke-width="2"/><path d="M100,138L103.4,146L96.6,146Z" fill="#E0B400" stroke="none"/><ellipse cx="86" cy="168" rx="44" ry="13" class="u" stroke-width="1.8"/><path d="M82,181L90,177.6L90,184.4Z" class="uf" stroke="none"/><path d="M244,194L244,144.4" class="u" stroke-width="2"/><path d="M244,138L247.4,146L240.6,146Z" class="uf" stroke="none"/><path d="M258,194L258,144.4" class="u" stroke-width="2"/><path d="M258,138L261.4,146L254.6,146Z" class="uf" stroke="none"/><path d="M272,194L272,144.4" class="u" stroke-width="2"/><path d="M272,138L275.4,146L268.6,146Z" class="uf" stroke="none"/><ellipse cx="258" cy="168" rx="44" ry="13" stroke="#E0B400" stroke-width="1.8"/><path d="M262,181L254,184.4L254,177.6Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="14" y="22" text-anchor="start" font-weight="bold">1</text><text x="184" y="22" text-anchor="start" font-weight="bold">2</text><text x="14" y="138" text-anchor="start" font-weight="bold">3</text><text x="184" y="138" text-anchor="start" font-weight="bold">4</text><text x="86" y="112" text-anchor="middle">E starts on charge</text><text x="258" y="112" text-anchor="middle">B lines are closed</text><text x="86" y="228" text-anchor="middle">changing B makes E</text><text x="258" y="228" text-anchor="middle">changing E makes B</text><text x="248" y="55" text-anchor="middle">S</text><text x="268" y="55" text-anchor="middle">N</text></g></svg>
caption: Four laws, four pictures. In 3 and 4 the straight field is growing.
part: 86, 50 | Charge | Lines of E start on + and end on −.
part: 258, 24 | Closed loop | As many lines enter a magnet as leave it.
part: 130, 168 | Ring of E | Made by a growing B; this is induction.
part: 302, 168 | Ring of B | Made by a growing E; this is Maxwell's new term.
```

:::formula Maxwell's equations in vacuum
1. Gauss, electricity: $\displaystyle\oint\vec E\cdot d\vec A=\frac{Q}{\varepsilon_0}$

2. Gauss, magnetism: $\displaystyle\oint\vec B\cdot d\vec A=0$

3. Faraday: $\displaystyle\oint\vec E\cdot d\vec l=-\frac{d\Phi_B}{dt}$

4. Ampère–Maxwell: $\displaystyle\oint\vec B\cdot d\vec l=\mu_0i_c+\mu_0\varepsilon_0\frac{d\Phi_E}{dt}$
:::

Look at the last two in empty space, where $i_c=0$. A changing $B$ makes $E$; a changing $E$ makes $B$. Before Maxwell only the first half was known. The symmetry is still not perfect: electric charges exist, but nobody has found a single [[magnetic pole|magnetic-monopole]].

```ng-fill
id: which-equation
title: Which equation says so?
cols: Fact | Law
row: A magnet cut in two has two poles again | [[Gauss, magnetism]]
row: A moving magnet lights a bulb in a coil | [[Faraday]]
row: B exists in the gap of a charging capacitor | [[Ampère–Maxwell]]
row: Field lines end on charges | [[Gauss, electricity]]
```

**In one breath:** Two laws say what charges and poles do, two say what changes do; changing $B$ makes $E$ and changing $E$ makes $B$, so the pair can keep itself going.

## What sends out a wave

*NCERT 8.3.1 · Exercise Q8.6 · Points to Ponder 2*

A charge at rest has a steady electric field. A charge moving steadily adds a steady magnetic field. Neither field changes, so nothing travels away. Only an **accelerated** charge makes fields that change, and those changes run outwards as an [[electromagnetic wave|electromagnetic-wave]].

```ng-steps
id: em-wave-production
title: How an oscillating charge sends out an EM wave
step: A charge oscillates (accelerates) at frequency $\nu$, so its electric field keeps changing.
step: The changing electric field produces a changing magnetic field (displacement current, Ampère–Maxwell).
step: The changing magnetic field produces a changing electric field (Faraday).
step: The pair keeps regenerating itself and travels outward at $c$, with $\vec E\perp\vec B\perp$ direction of travel, at the same frequency $\nu$.
```

The energy of the wave comes from the charge, so something must keep pushing it. An oscillating charge is the usual source, and the wave has the **same [[frequency]]** as the oscillation.

**Why did Hertz start with radio?** To make yellow light with a circuit, the current would have to swing about $5\times10^{14}$ times a second. Even modern circuits reach only about $10^{11}$ Hz. In 1887 Heinrich Hertz used sparks, which made waves a few metres long.

```ng-figure
id: ch08-hertz
title: Hertz's sender and receiver
svg:
<svg viewBox="0 0 344 196" role="img" aria-label="Hertz apparatus: an induction coil feeds two rods with a spark gap; a wire loop some metres away has its own tiny gap where a spark appears" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="72" width="58" height="44" rx="4" stroke-width="1.6"/><path d="M22,94a5,8 0 0 1 10,0a5,8 0 0 1 10,0a5,8 0 0 1 10,0a5,8 0 0 1 10,0" class="u" stroke-width="1.8"/><path d="M72,80L98,80L98,62L122,62"/><path d="M72,108L98,108L98,126L122,126"/><rect x="104" y="18" width="36" height="18" class="uf u" fill-opacity=".2"/><rect x="104" y="152" width="36" height="18" class="uf u" fill-opacity=".2"/><path d="M122,36L122,80" stroke-width="2.4"/><path d="M122,108L122,152" stroke-width="2.4"/><circle cx="122" cy="83" r="4.5" fill="currentColor"/><circle cx="122" cy="105" r="4.5" fill="currentColor"/><path d="M122,88L117,93L127,95L122,100" stroke="#E0B400" stroke-width="2.4"/><path d="M157.1,74.8A40,40 0 0 1 157.1,113.2" class="u" stroke-width="1.6"/><path d="M176.4,64.3A62,62 0 0 1 176.4,123.7" class="u" stroke-width="1.6"/><path d="M195.7,53.7A84,84 0 0 1 195.7,134.3" class="u" stroke-width="1.6"/><path d="M311,90A32,32 0 1 0 311,98" stroke-width="2.4"/><circle cx="311" cy="89" r="2.6" fill="currentColor"/><circle cx="311" cy="99" r="2.6" fill="currentColor"/><path d="M311,91L308,94L314,94L311,97" stroke="#E0B400" stroke-width="1.8"/><g fill="currentColor" stroke="none"><text x="43" y="136" text-anchor="middle">coil</text><text x="150" y="30" text-anchor="start">plate</text><text x="122" y="190" text-anchor="middle">sender</text><text x="279" y="150" text-anchor="middle">wire loop</text><text x="279" y="190" text-anchor="middle">receiver</text></g></svg>
caption: High voltage from the coil makes sparks jump. The charge rushes to and fro and sends out waves; they make a tiny spark in the loop.
part: 122, 94 | Spark gap | The oscillating charge here is the source.
part: 203, 94 | The wave | Fields that travel on their own through the air.
part: 311, 94 | Second spark gap | No wire joins it to the sender.
```

He moved the loop about and found the wave could be reflected and refracted, like light. In the 1890s Jagadish Chandra Bose in Kolkata made waves only 5 mm to 25 mm long, and Marconi sent signals over many kilometres.

An [[antenna]] radiates best when its size is comparable to the wavelength. That is why a phone hides its antenna in the case but an AM station needs a mast.

```ng-video
id: watch-hertz
title: Hertz and Radio Waves Explained, validating Maxwell's predictions
youtube: https://www.youtube.com/watch?v=UN37QEmW_ns
channel: PhysicsHigh
note: Then sketch Hertz's sender and receiver from memory and mark the two spark gaps.
```

```ng-fill
id: does-it-radiate
title: Does it send out a wave?
cols: Charge | Radiates?
row: At rest on a rod | [[no]]
row: In a steady current | [[no]]
row: Swinging on a spring | [[yes, at that frequency]]
row: An electron stopped by a metal | [[yes: X-rays]]
row: Going round a circle | [[yes: it is accelerated]]
```

**In one breath:** Only accelerated charges radiate; a charge oscillating at $\nu$ sends out a wave of frequency $\nu$, which Hertz first made with sparks in 1887.

## Electromagnetic waves and their properties

*NCERT 8.3.2 · Figure 8.3 · Equations 8.7 to 8.10 · Exercises Q8.4, Q8.7*

Between capacitor plates, $\vec E$ points from plate to plate and $\vec B$ circles round it, at right angles. The same is true in a wave: $\vec E$, $\vec B$ and the direction of travel are all perpendicular.

```ng-figure
id: ch08-wave
title: Electromagnetic wave
svg:
<svg viewBox="-20 0 410 190" role="img" aria-label="Electromagnetic wave: E along y, B along z, travelling along x" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M62,95L380,95"/><path d="M380,95L375.4,97L375.4,93Z" fill="currentColor" stroke="none"/><path d="M62,95L62,25"/><path d="M62,25L64,29.6L60,29.6Z" fill="currentColor" stroke="none"/><path d="M62,95L18,125.4"/><path d="M18,125.4L20.6,121.1L22.9,124.5Z" fill="currentColor" stroke="none"/><path class="u" d="M62,95L66.7,85.8L71.4,77L76.1,68.8L80.8,61.4L85.4,55.2L90.1,50.3L94.8,47L99.5,45.2L104.2,45.2L108.9,46.8L113.6,50.1L118.2,54.8L122.9,61L127.6,68.3L132.3,76.4L137,85.2L141.7,94.4L146.4,103.5L151.1,112.4L155.8,120.7L160.4,128.1L165.1,134.4L169.8,139.4L174.5,142.8L179.2,144.7L183.9,144.9L188.6,143.3L193.2,140.2L197.9,135.5L202.6,129.5L207.3,122.3L212,114.1L216.7,105.4L221.4,96.2L226.1,87.1L230.8,78.2L235.4,69.8L240.1,62.3L244.8,56L249.5,50.9L254.2,47.3L258.9,45.4L263.6,45.1L268.2,46.5L272.9,49.5L277.6,54.1L282.3,60.1L287,67.2L291.7,75.3L296.4,84L301.1,93.2L305.8,102.3L310.4,111.3L315.1,119.6L319.8,127.2L324.5,133.7L329.2,138.8L333.9,142.5L338.6,144.5L343.2,144.9L347.9,143.6L352.6,140.7L357.3,136.2L362,130.4" stroke-width="2"/><path d="M62,95L61.7,98.5L61.5,101.8L61.6,105L62.3,107.8L63.6,110.1L65.6,112L68.4,113.2L72.1,113.9L76.8,113.9L82.4,113.3L88.8,112.1L96.2,110.3L104.2,107.9L112.9,105.2L122.1,102.1L131.6,98.7L141.4,95.2L151.1,91.8L160.6,88.4L169.9,85.2L178.7,82.4L186.8,80L194.2,78.1L200.8,76.8L206.5,76.1L211.3,76.1L215.2,76.6L218.1,77.8L220.2,79.6L221.6,81.9L222.3,84.6L222.5,87.7L222.4,91.1L222,94.5L221.7,98L221.5,101.4L221.6,104.6L222.2,107.4L223.3,109.8L225.2,111.8L228,113.1L231.6,113.9L236.1,114L241.6,113.4L247.9,112.3L255.1,110.5L263.1,108.3L271.7,105.6L280.9,102.5L290.3,99.2L300.1,95.7L309.8,92.2L319.4,88.8L328.7,85.6L337.5,82.8L345.8,80.3L353.3,78.4L360,77L365.8,76.2L370.7,76L374.7,76.5L377.8,77.6L380,79.3L381.4,81.6" stroke="#E0B400" stroke-width="2"/><path class="u" d="M82,95L82,59.6" stroke-width="0.9"/><path d="M82,95L62.6,108.4" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M102,95L102,45" stroke-width="0.9"/><path d="M102,95L74.5,114" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M122,95L122,59.6" stroke-width="0.9"/><path d="M122,95L102.6,108.4" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M162,95L162,130.4" stroke-width="0.9"/><path d="M162,95L181.4,81.6" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M182,95L182,145" stroke-width="0.9"/><path d="M182,95L209.5,76" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M202,95L202,130.4" stroke-width="0.9"/><path d="M202,95L221.4,81.6" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M242,95L242,59.6" stroke-width="0.9"/><path d="M242,95L222.6,108.4" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M262,95L262,45" stroke-width="0.9"/><path d="M262,95L234.5,114" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M282,95L282,59.6" stroke-width="0.9"/><path d="M282,95L262.6,108.4" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M322,95L322,130.4" stroke-width="0.9"/><path d="M322,95L341.4,81.6" stroke="#E0B400" stroke-width="0.9"/><path class="u" d="M342,95L342,145" stroke-width="0.9"/><path d="M342,95L369.5,76" stroke="#E0B400" stroke-width="0.9"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="382" y="95" text-anchor="start" font-style="italic">x</text><text x="62" y="19" font-style="italic">y (E)</text><text x="10.7" y="131.7" text-anchor="end" font-style="italic">z (B)</text><text class="uf" x="102" y="37" font-style="italic" font-weight="bold">E</text><text x="68.5" y="128" font-style="italic" font-weight="bold">B</text><text x="300" y="182" text-anchor="end" font-size="12.5">E ⊥ B ⊥ direction of travel; E and B in phase</text></g></svg>
caption: A plane EM wave travelling along x: E oscillates along y, B along z, in phase, and the wave moves in the direction of E × B.
part: 122, 60 | Electric field E | Oscillates along y.
part: 102, 109 | Magnetic field B | Oscillates along z, in phase with E.
part: 312, 95 | Direction of travel | Along E × B, at speed c.
```

:::formula Plane electromagnetic wave
Travelling along $+x$:

$E_y=E_0\sin(kx-\omega t)$

$B_z=B_0\sin(kx-\omega t)$

$k=\dfrac{2\pi}{\lambda}$, $\omega=2\pi\nu$, $\omega=ck$, $c=\nu\lambda$, $\dfrac{E_0}{B_0}=c$
:::

The properties to know:

- **[[Transverse|transverse-wave]]:** both fields are perpendicular to the direction of travel.
- **[[In phase|in-phase]]:** $E$ and $B$ reach their peaks at the same place and time.
- **No medium needed:** nothing material vibrates; only the fields do.
- **One speed in vacuum:** the same $c$ for every wavelength.
- **They carry energy** (that is how sunlight warms you).

:::skeleton Worked example: amplitudes
*The magnetic field of an EM wave in vacuum has [[amplitude]] $B_0=4\times10^{-8}$ T. Find the amplitude of the electric field.*

$E_0=cB_0$ [½]

$=3\times10^8\times4\times10^{-8}=$ **12 V m⁻¹** [½]
:::

:::tip E and B are not out of phase
They are perpendicular in **direction**, not shifted in **phase**. Do not draw one curve a quarter wave behind the other.
:::

```ng-video
id: watch-em-waves
title: EM Waves: Production and Propagation | EM waves | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=1OUW4nbrZgc
channel: Khan Academy India - English
note: Then draw an EM wave moving along $x$ with $\vec E$ along $y$ and $\vec B$ along $z$, and label $\lambda$.
```

```ng-mnemonic
id: e-b-saath-saath
title: How are E and B related in an EM wave?
trick: **"E aur B saath saath, par ek doosre se tedhe"** (together in time, crossed in direction)
meaning: $E$ and $B$ are **in phase** and **perpendicular** to each other and to the direction of travel.
meaning: $E_0/B_0=c$.
prompt: State the phase and direction relation between E and B in an EM wave.
```

```ng-draw
id: draw-em-wave
title: Sketch an EM wave with E, B and the direction of travel
svg: ref: notes#ch08-wave
time: 3
```

```ng-numerical
id: e0-from-b0
title: Electric and magnetic amplitudes
question: The magnetic field of an EM wave in vacuum has amplitude {{B}} × 10⁻⁸ T and frequency {{f}} MHz. Find the amplitude of its electric field and its wavelength.
var: B | 1 | 9 | 1
var: f | 50 | 500 | 50
answer: 3e8*B*1e-8
unit: V/m
step: $E_0=cB_0=3\times10^8\times{{B}}\times10^{-8}=$ **{{3e8*B*1e-8}} V/m**
step: $\lambda=\dfrac{c}{\nu}=\dfrac{3\times10^8}{ {{f}}\times10^6 }={{300/f}}$ m
```

**In one breath:** An EM wave is transverse, with $\vec E\perp\vec B\perp$ travel, in phase, needing no medium, with $E_0=cB_0$ and one speed $c$ in vacuum.

## Which way do E and B point?

*NCERT 8.3.2 · Example 8.1*

Boards like to give two directions and ask for the third. One rule does all of them: **$\vec E\times\vec B$ points along the direction of travel.**

```ng-figure
id: ch08-directions
title: E, B and the direction of travel
svg:
<svg viewBox="0 0 344 176" role="img" aria-label="Left: E up, B towards you, travel to the right. Right: a wheel i to j to k to i, read clockwise" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M78,104L78,32.4" class="u" stroke-width="2.6"/><path d="M78,26L81.4,34L74.6,34Z" class="uf" stroke="none"/><path d="M78,104L38.7,139.7" stroke="#E0B400" stroke-width="2.6"/><path d="M34,144L37.7,136.1L42.2,141.1Z" fill="#E0B400" stroke="none"/><path d="M78,104L153.6,104" stroke-width="2.6"/><path d="M160,104L152,107.4L152,100.6Z" fill="currentColor" stroke="none"/><path d="M273.2,41.3A46,46 0 0 1 301.6,90.4" stroke-width="1.8"/><path d="M301,93.6L298.5,85.3L305.2,86Z" fill="currentColor" stroke="none"/><path d="M284.3,120.2A46,46 0 0 1 227.7,120.2" stroke-width="1.8"/><path d="M225.2,118.2L233.7,120.2L229.7,125.6Z" fill="currentColor" stroke="none"/><path d="M210.4,90.4A46,46 0 0 1 238.8,41.3" stroke-width="1.8"/><path d="M241.8,40.3L235.8,46.6L233.1,40.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="90" y="34" text-anchor="start">E  (ĵ)</text><text x="30" y="164" text-anchor="middle">B  (k̂)</text><text x="130" y="92" text-anchor="middle">travel  (î)</text><text x="256" y="43" text-anchor="middle" font-size="17">î</text><text x="295.8" y="112" text-anchor="middle" font-size="17">ĵ</text><text x="216.2" y="112" text-anchor="middle" font-size="17">k̂</text><text x="256" y="164" text-anchor="middle">E × B = travel</text></g></svg>
caption: Left: E up, B out of the page towards you, travel to the right. Right: follow the arrows for a plus sign.
part: 78, 58 | Electric field | Along $\hat j$.
part: 54, 126 | Magnetic field | Along $\hat k$, at right angles to E.
part: 296, 60 | $\hat i\times\hat j=\hat k$ | Follow the arrows from one letter to the next.
```

Use the wheel. Going clockwise, any two in order give the third:

- $\hat i\times\hat j=\hat k$
- $\hat j\times\hat k=\hat i$
- $\hat k\times\hat i=\hat j$

Going against the arrows gives a minus sign.

:::skeleton Worked example: find B
*A wave travels in vacuum along $+x$. At one point and instant $\vec E=6.0\,\hat j$ V m⁻¹. Find $\vec B$ there.*

$B=\dfrac Ec=\dfrac{6.0}{3\times10^8}=2\times10^{-8}$ T [1]

$\hat j\times(?)=\hat i$. From the wheel $\hat j\times\hat k=\hat i$, so $\vec B=$ **2 × 10⁻⁸ $\hat k$ T** [1]
:::

When $\vec E$ reverses half a period later, $\vec B$ reverses too, so $\vec E\times\vec B$ still points forwards. The wave does not turn back.

```ng-fill
id: find-the-third
title: Find the third direction
cols: E along | Travel along | B along
row: $+\hat j$ | $+\hat i$ | [[$+\hat k$]]
row: $+\hat i$ | $+\hat k$ | [[$+\hat j$]]
row: $+\hat k$ | $+\hat i$ | [[$-\hat j$]]
row: $-\hat j$ | $+\hat i$ | [[$-\hat k$]]
```

**In one breath:** $\vec E\times\vec B$ gives the direction of travel at every instant; read the third direction off the $\hat i\to\hat j\to\hat k$ wheel, and minus if you go backwards.

## Reading a wave equation

*NCERT 8.3.2 · Example 8.2 · Exercise Q8.8*

An equation such as $B_y=B_0\sin(kx+\omega t)$ tells you five things. Read it in this order.

1. **Amplitude:** the number in front.
2. **Wavelength:** the number with $x$ is $k$, so $\lambda=2\pi/k$.
3. **Frequency:** the number with $t$ is $\omega$ ([[angular frequency|angular-frequency]]), so $\nu=\omega/2\pi$.
4. **Direction of travel:** the letter with $k$ is the axis. **Opposite signs** ($kx-\omega t$): towards $+x$. **Same signs** ($kx+\omega t$): towards $-x$.
5. **The other field:** size from $E_0=cB_0$, direction from $\vec E\times\vec B$, and the **same bracket**.

```ng-figure
id: ch08-snapshot
title: The sign tells the direction
svg:
<svg viewBox="0 0 344 222" role="img" aria-label="Two waves, each drawn at one instant and a moment later. With minus omega t the wave has moved right; with plus omega t it has moved left" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18,62L329.6,62"/><path d="M336,62L328,65.4L328,58.6Z" fill="currentColor" stroke="none"/><path d="M18,62L21.4,57.1L24.7,52.4L28.1,47.9L31.4,43.9L34.8,40.4L38.1,37.7L41.5,35.6L44.8,34.4L48.2,34L51.6,34.5L54.9,35.8L58.3,37.9L61.6,40.8L65,44.4L68.3,48.4L71.7,52.9L75,57.7L78.4,62.6L81.8,67.5L85.1,72.2L88.5,76.6L91.8,80.5L95.2,83.9L98.5,86.6L101.9,88.6L105.2,89.7L108.6,90L112,89.4L115.3,88L118.7,85.7L122,82.8L125.4,79.2L128.7,75.1L132.1,70.5L135.4,65.7L138.8,60.8L142.2,56L145.5,51.3L148.9,46.9L152.2,43L155.6,39.7L158.9,37.1L162.3,35.2L165.6,34.2L169,34L172.4,34.7L175.7,36.3L179.1,38.6L182.4,41.6L185.8,45.3L189.1,49.5L192.5,54L195.8,58.8L199.2,63.8L202.6,68.6L205.9,73.3L209.3,77.6L212.6,81.4L216,84.6L219.3,87.2L222.7,88.9L226,89.9L229.4,89.9L232.8,89.1L236.1,87.5L239.5,85.1L242.8,82L246.2,78.2L249.5,74L252.9,69.4L256.2,64.6L259.6,59.7L263,54.8L266.3,50.2L269.7,45.9L273,42.2L276.4,39L279.7,36.6L283.1,34.9L286.4,34.1L289.8,34.1L293.2,35L296.5,36.7L299.9,39.2L303.2,42.4L306.6,46.2L309.9,50.5L313.3,55.2L316.6,60L320,64.9" class="u" stroke-width="2.4"/><path d="M18,86.2L21.4,83.4L24.7,79.9L28.1,75.9L31.4,71.5L34.8,66.7L38.1,61.8L41.5,56.9L44.8,52.2L48.2,47.7L51.6,43.8L54.9,40.3L58.3,37.6L61.6,35.5L65,34.3L68.3,34L71.7,34.5L75,35.9L78.4,38L81.8,41L85.1,44.5L88.5,48.6L91.8,53.1L95.2,57.9L98.5,62.8L101.9,67.7L105.2,72.4L108.6,76.8L112,80.7L115.3,84L118.7,86.7L122,88.6L125.4,89.7L128.7,90L132.1,89.4L135.4,87.9L138.8,85.6L142.2,82.7L145.5,79L148.9,74.9L152.2,70.3L155.6,65.5L158.9,60.6L162.3,55.8L165.6,51.1L169,46.8L172.4,42.9L175.7,39.6L179.1,37L182.4,35.2L185.8,34.2L189.1,34L192.5,34.8L195.8,36.3L199.2,38.7L202.6,41.7L205.9,45.4L209.3,49.6L212.6,54.2L216,59L219.3,64L222.7,68.8L226,73.4L229.4,77.7L232.8,81.5L236.1,84.7L239.5,87.3L242.8,89L246.2,89.9L249.5,89.9L252.9,89.1L256.2,87.4L259.6,85L263,81.8L266.3,78.1L269.7,73.8L273,69.2L276.4,64.4L279.7,59.5L283.1,54.6L286.4,50L289.8,45.8L293.2,42L296.5,38.9L299.9,36.5L303.2,34.9L306.6,34.1L309.9,34.1L313.3,35.1L316.6,36.8L320,39.3" class="u" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M18,178L329.6,178"/><path d="M336,178L328,181.4L328,174.6Z" fill="currentColor" stroke="none"/><path d="M18,178L21.4,173.1L24.7,168.4L28.1,163.9L31.4,159.9L34.8,156.4L38.1,153.7L41.5,151.6L44.8,150.4L48.2,150L51.6,150.5L54.9,151.8L58.3,153.9L61.6,156.8L65,160.4L68.3,164.4L71.7,168.9L75,173.7L78.4,178.6L81.8,183.5L85.1,188.2L88.5,192.6L91.8,196.5L95.2,199.9L98.5,202.6L101.9,204.6L105.2,205.7L108.6,206L112,205.4L115.3,204L118.7,201.7L122,198.8L125.4,195.2L128.7,191.1L132.1,186.5L135.4,181.7L138.8,176.8L142.2,172L145.5,167.3L148.9,162.9L152.2,159L155.6,155.7L158.9,153.1L162.3,151.2L165.6,150.2L169,150L172.4,150.7L175.7,152.3L179.1,154.6L182.4,157.6L185.8,161.3L189.1,165.5L192.5,170L195.8,174.8L199.2,179.8L202.6,184.6L205.9,189.3L209.3,193.6L212.6,197.4L216,200.6L219.3,203.2L222.7,204.9L226,205.9L229.4,205.9L232.8,205.1L236.1,203.5L239.5,201.1L242.8,198L246.2,194.2L249.5,190L252.9,185.4L256.2,180.6L259.6,175.7L263,170.8L266.3,166.2L269.7,161.9L273,158.2L276.4,155L279.7,152.6L283.1,150.9L286.4,150.1L289.8,150.1L293.2,151L296.5,152.7L299.9,155.2L303.2,158.4L306.6,162.2L309.9,166.5L313.3,171.2L316.6,176L320,180.9" class="u" stroke-width="2.4"/><path d="M18,153.8L21.4,151.7L24.7,150.4L28.1,150L31.4,150.4L34.8,151.7L38.1,153.8L41.5,156.7L44.8,160.2L48.2,164.3L51.6,168.7L54.9,173.5L58.3,178.4L61.6,183.3L65,188L68.3,192.4L71.7,196.4L75,199.8L78.4,202.5L81.8,204.5L85.1,205.7L88.5,206L91.8,205.4L95.2,204L98.5,201.8L101.9,198.9L105.2,195.3L108.6,191.2L112,186.7L115.3,181.9L118.7,177L122,172.1L125.4,167.5L128.7,163.1L132.1,159.2L135.4,155.8L138.8,153.2L142.2,151.3L145.5,150.2L148.9,150L152.2,150.7L155.6,152.2L158.9,154.5L162.3,157.5L165.6,161.1L169,165.3L172.4,169.8L175.7,174.7L179.1,179.6L182.4,184.4L185.8,189.1L189.1,193.4L192.5,197.3L195.8,200.5L199.2,203.1L202.6,204.9L205.9,205.8L209.3,205.9L212.6,205.2L216,203.6L219.3,201.2L222.7,198.1L226,194.4L229.4,190.2L232.8,185.6L236.1,180.8L239.5,175.9L242.8,171L246.2,166.4L249.5,162.1L252.9,158.3L256.2,155.1L259.6,152.7L263,151L266.3,150.1L269.7,150.1L273,151L276.4,152.7L279.7,155.1L283.1,158.3L286.4,162.1L289.8,166.3L293.2,171L296.5,175.8L299.9,180.7L303.2,185.6L306.6,190.2L309.9,194.4L313.3,198.1L316.6,201.2L320,203.6" class="u" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M48,22L75.6,22" stroke="#E0B400" stroke-width="2.4"/><path d="M82,22L74,25.4L74,18.6Z" fill="#E0B400" stroke="none"/><path d="M82,138L54.4,138" stroke="#E0B400" stroke-width="2.4"/><path d="M48,138L56,134.6L56,141.4Z" fill="#E0B400" stroke="none"/><path d="M48,96L168,96" stroke-width="1"/><path d="M48,96L54,93.5L54,98.5Z" fill="currentColor" stroke="none"/><path d="M168,96L162,98.5L162,93.5Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="94" y="26" text-anchor="start">sin(kx − ωt) moves right</text><text x="94" y="142" text-anchor="start">sin(kx + ωt) moves left</text><text x="108" y="112" text-anchor="middle">λ</text><text x="334" y="78" text-anchor="end">x</text><text x="334" y="194" text-anchor="end">x</text></g></svg>
caption: Each wave at one instant (solid) and a moment later (dashed).
part: 228, 90 | Solid curve | The wave at t = 0.
part: 308, 34 | Dashed curve | A moment later: the crest has moved to the right.
part: 270, 152 | Dashed curve | A moment later: the crest has moved to the left.
```

:::skeleton Worked example: read it all
*$B_y=(3\times10^{-7}\ \text{T})\sin(200x+6\times10^{10}t)$, in SI units. Find λ, ν and the electric field.*

$\lambda=\dfrac{2\pi}{200}=$ **3.14 cm** [½]

$\nu=\dfrac{6\times10^{10}}{2\pi}=$ **9.5 GHz** [½]

$E_0=cB_0=3\times10^8\times3\times10^{-7}=90$ V m⁻¹ [1]

Travel is along $-\hat i$ and $\vec B$ along $\hat j$. Since $\hat k\times\hat j=-\hat i$, $\vec E$ is along $\hat k$:

**$E_z=90\sin(200x+6\times10^{10}t)$ V m⁻¹** [1]
:::

:::tip Check the speed before you go on
$\omega/k$ must come out as $3\times10^8$ m s⁻¹ in vacuum. If it does not, you have misread a power of ten, or the wave is in a medium.
:::

```ng-numerical
id: read-k-and-omega
title: Wavelength and frequency from the equation
question: A wave in vacuum has $E_y=E_0\sin({{k}}x-\omega t)$, with $x$ in metres. Find its frequency in MHz.
var: k | 2 | 40 | 2
let: L = 2*pi/k
answer: 300/L
unit: MHz
tol: 2
step: $\lambda=\dfrac{2\pi}{k}={{L}}$ m
step: $\nu=\dfrac c\lambda=\dfrac{3\times10^8}{ {{L}} }=$ **{{300/L}} MHz**
```

**In one breath:** The number with $x$ gives $\lambda$, the number with $t$ gives $\nu$, opposite signs mean it moves forwards, and the other field has the same bracket.

## How fast? In vacuum and in matter

*NCERT 8.3.2 · Equations 8.9, 8.11 · Exercise Q8.3*

Maxwell's equations fix the speed of the wave from two constants measured with charges and coils on a table: the [[permittivity]] $\varepsilon_0$ and the [[permeability]] $\mu_0$.

:::formula Speed of EM waves
In vacuum: $c=\dfrac{1}{\sqrt{\mu_0\varepsilon_0}}$

In a medium: $v=\dfrac{1}{\sqrt{\mu\varepsilon}}=\dfrac{c}{\sqrt{\mu_r\varepsilon_r}}$
:::

Put in the numbers:

$$\frac{1}{\sqrt{4\pi\times10^{-7}\times8.85\times10^{-12}}}$$

$$=3.0\times10^8\ \text{m s}^{-1}$$

That was already known as the speed of light, measured with mirrors and lamps. The match was too good to be chance: **light is an electromagnetic wave**.

In glass or water $\varepsilon$ and $\mu$ replace $\varepsilon_0$ and $\mu_0$, and the wave slows down. The ratio $c/v$ is the [[refractive index|refractive-index]], so $n=\sqrt{\mu_r\varepsilon_r}$. The frequency stays that of the source; the wavelength shrinks to $\lambda/n$.

<aside class="side-note"><b>Side note:</b> The speed of light in vacuum is now fixed by definition at 299 792 458 m/s, and the metre is defined from it.</aside>

<aside class="side-note"><b>Side note:</b> Water has ε<sub>r</sub> about 80 in a steady field, which would give n ≈ 9, yet its index for light is 1.33. Water molecules cannot turn fast enough to follow light, so ε<sub>r</sub> at that frequency is only about 1.8. Always use ε<sub>r</sub> at the frequency of the wave.</aside>

```ng-numerical
id: speed-in-medium
title: Speed in a medium
question: A transparent, non-magnetic material ($\mu_r=1$) has relative permittivity {{e}} for a certain light. Find the speed of that light in it, in units of 10⁸ m/s.
var: e | 1.5 | 6 | 0.25
answer: 3/sqrt(e)
unit: × 10⁸ m/s
dp: 2
tol: 2
step: $v=\dfrac{c}{\sqrt{\mu_r\varepsilon_r}}=\dfrac{3\times10^8}{\sqrt{ {{e}} }}$
step: $v=$ **{{3/sqrt(e):2}} × 10⁸ m/s**; refractive index $n={{sqrt(e):2}}$
```

**In one breath:** $c=1/\sqrt{\mu_0\varepsilon_0}$ came out equal to the measured speed of light, so light is an EM wave; in matter $v=1/\sqrt{\mu\varepsilon}$ is smaller.

## Energy carried by the wave

*NCERT 8.3.2 · Exercise Q8.10*

An electric field stores $\tfrac12\varepsilon_0E^2$ in each cubic metre (Ch 2). A magnetic field stores $B^2/2\mu_0$ (Ch 6). In a wave the two are **always equal**, because $B=E/c$ and $\mu_0\varepsilon_0c^2=1$:

$$\frac{B^2}{2\mu_0}=\frac{E^2}{2\mu_0c^2}=\tfrac12\varepsilon_0E^2$$

```ng-figure
id: ch08-energy
title: Two equal shares
svg:
<svg viewBox="0 0 344 166" role="img" aria-label="Energy density along a wave: the electric share and the magnetic share are equal at every point; the average of the total is half its peak" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,140L32.6,139.8L35.2,139.2L37.8,138.3L40.4,137L43,135.4L45.6,133.5L48.2,131.3L50.8,128.9L53.4,126.2L56,123.4L58.6,120.5L61.2,117.5L63.8,114.5L66.4,111.5L69,108.6L71.6,105.8L74.2,103.1L76.8,100.7L79.4,98.5L82,96.6L84.6,95L87.2,93.7L89.8,92.8L92.4,92.2L95,92L97.6,92.2L100.2,92.8L102.8,93.7L105.4,95L108,96.6L110.6,98.5L113.2,100.7L115.8,103.1L118.4,105.8L121,108.6L123.6,111.5L126.2,114.5L128.8,117.5L131.4,120.5L134,123.4L136.6,126.2L139.2,128.9L141.8,131.3L144.4,133.5L147,135.4L149.6,137L152.2,138.3L154.8,139.2L157.4,139.8L160,140L162.6,139.8L165.2,139.2L167.8,138.3L170.4,137L173,135.4L175.6,133.5L178.2,131.3L180.8,128.9L183.4,126.2L186,123.4L188.6,120.5L191.2,117.5L193.8,114.5L196.4,111.5L199,108.6L201.6,105.8L204.2,103.1L206.8,100.7L209.4,98.5L212,96.6L214.6,95L217.2,93.7L219.8,92.8L222.4,92.2L225,92L227.6,92.2L230.2,92.8L232.8,93.7L235.4,95L238,96.6L240.6,98.5L243.2,100.7L245.8,103.1L248.4,105.8L251,108.6L253.6,111.5L256.2,114.5L258.8,117.5L261.4,120.5L264,123.4L266.6,126.2L269.2,128.9L271.8,131.3L274.4,133.5L277,135.4L279.6,137L282.2,138.3L284.8,139.2L287.4,139.8L290,140L292.6,139.8L295.2,139.2L297.8,138.3L300.4,137L303,135.4L305.6,133.5L308.2,131.3L310.8,128.9L313.4,126.2L316,123.4L316,140Z" class="uf" fill-opacity="0.35" stroke="none"/><path d="M30,140L32.6,139.6L35.2,138.5L37.8,136.6L40.4,134.1L43,130.8L45.6,127L48.2,122.6L50.8,117.7L53.4,112.4L56,106.8L58.6,101L61.2,95L63.8,89L66.4,83L69,77.2L71.6,71.6L74.2,66.3L76.8,61.4L79.4,57L82,53.2L84.6,49.9L87.2,47.4L89.8,45.5L92.4,44.4L95,44L97.6,44.4L100.2,45.5L102.8,47.4L105.4,49.9L108,53.2L110.6,57L113.2,61.4L115.8,66.3L118.4,71.6L121,77.2L123.6,83L126.2,89L128.8,95L131.4,101L134,106.8L136.6,112.4L139.2,117.7L141.8,122.6L144.4,127L147,130.8L149.6,134.1L152.2,136.6L154.8,138.5L157.4,139.6L160,140L162.6,139.6L165.2,138.5L167.8,136.6L170.4,134.1L173,130.8L175.6,127L178.2,122.6L180.8,117.7L183.4,112.4L186,106.8L188.6,101L191.2,95L193.8,89L196.4,83L199,77.2L201.6,71.6L204.2,66.3L206.8,61.4L209.4,57L212,53.2L214.6,49.9L217.2,47.4L219.8,45.5L222.4,44.4L225,44L227.6,44.4L230.2,45.5L232.8,47.4L235.4,49.9L238,53.2L240.6,57L243.2,61.4L245.8,66.3L248.4,71.6L251,77.2L253.6,83L256.2,89L258.8,95L261.4,101L264,106.8L266.6,112.4L269.2,117.7L271.8,122.6L274.4,127L277,130.8L279.6,134.1L282.2,136.6L284.8,138.5L287.4,139.6L290,140L292.6,139.6L295.2,138.5L297.8,136.6L300.4,134.1L303,130.8L305.6,127L308.2,122.6L310.8,117.7L313.4,112.4L316,106.8L316,123.4L313.4,126.2L310.8,128.9L308.2,131.3L305.6,133.5L303,135.4L300.4,137L297.8,138.3L295.2,139.2L292.6,139.8L290,140L287.4,139.8L284.8,139.2L282.2,138.3L279.6,137L277,135.4L274.4,133.5L271.8,131.3L269.2,128.9L266.6,126.2L264,123.4L261.4,120.5L258.8,117.5L256.2,114.5L253.6,111.5L251,108.6L248.4,105.8L245.8,103.1L243.2,100.7L240.6,98.5L238,96.6L235.4,95L232.8,93.7L230.2,92.8L227.6,92.2L225,92L222.4,92.2L219.8,92.8L217.2,93.7L214.6,95L212,96.6L209.4,98.5L206.8,100.7L204.2,103.1L201.6,105.8L199,108.6L196.4,111.5L193.8,114.5L191.2,117.5L188.6,120.5L186,123.4L183.4,126.2L180.8,128.9L178.2,131.3L175.6,133.5L173,135.4L170.4,137L167.8,138.3L165.2,139.2L162.6,139.8L160,140L157.4,139.8L154.8,139.2L152.2,138.3L149.6,137L147,135.4L144.4,133.5L141.8,131.3L139.2,128.9L136.6,126.2L134,123.4L131.4,120.5L128.8,117.5L126.2,114.5L123.6,111.5L121,108.6L118.4,105.8L115.8,103.1L113.2,100.7L110.6,98.5L108,96.6L105.4,95L102.8,93.7L100.2,92.8L97.6,92.2L95,92L92.4,92.2L89.8,92.8L87.2,93.7L84.6,95L82,96.6L79.4,98.5L76.8,100.7L74.2,103.1L71.6,105.8L69,108.6L66.4,111.5L63.8,114.5L61.2,117.5L58.6,120.5L56,123.4L53.4,126.2L50.8,128.9L48.2,131.3L45.6,133.5L43,135.4L40.4,137L37.8,138.3L35.2,139.2L32.6,139.8L30,140Z" fill="#E0B400" fill-opacity="0.5" stroke="none"/><path d="M30,140L32.6,139.8L35.2,139.2L37.8,138.3L40.4,137L43,135.4L45.6,133.5L48.2,131.3L50.8,128.9L53.4,126.2L56,123.4L58.6,120.5L61.2,117.5L63.8,114.5L66.4,111.5L69,108.6L71.6,105.8L74.2,103.1L76.8,100.7L79.4,98.5L82,96.6L84.6,95L87.2,93.7L89.8,92.8L92.4,92.2L95,92L97.6,92.2L100.2,92.8L102.8,93.7L105.4,95L108,96.6L110.6,98.5L113.2,100.7L115.8,103.1L118.4,105.8L121,108.6L123.6,111.5L126.2,114.5L128.8,117.5L131.4,120.5L134,123.4L136.6,126.2L139.2,128.9L141.8,131.3L144.4,133.5L147,135.4L149.6,137L152.2,138.3L154.8,139.2L157.4,139.8L160,140L162.6,139.8L165.2,139.2L167.8,138.3L170.4,137L173,135.4L175.6,133.5L178.2,131.3L180.8,128.9L183.4,126.2L186,123.4L188.6,120.5L191.2,117.5L193.8,114.5L196.4,111.5L199,108.6L201.6,105.8L204.2,103.1L206.8,100.7L209.4,98.5L212,96.6L214.6,95L217.2,93.7L219.8,92.8L222.4,92.2L225,92L227.6,92.2L230.2,92.8L232.8,93.7L235.4,95L238,96.6L240.6,98.5L243.2,100.7L245.8,103.1L248.4,105.8L251,108.6L253.6,111.5L256.2,114.5L258.8,117.5L261.4,120.5L264,123.4L266.6,126.2L269.2,128.9L271.8,131.3L274.4,133.5L277,135.4L279.6,137L282.2,138.3L284.8,139.2L287.4,139.8L290,140L292.6,139.8L295.2,139.2L297.8,138.3L300.4,137L303,135.4L305.6,133.5L308.2,131.3L310.8,128.9L313.4,126.2L316,123.4" class="u" stroke-width="1.8"/><path d="M30,140L32.6,139.6L35.2,138.5L37.8,136.6L40.4,134.1L43,130.8L45.6,127L48.2,122.6L50.8,117.7L53.4,112.4L56,106.8L58.6,101L61.2,95L63.8,89L66.4,83L69,77.2L71.6,71.6L74.2,66.3L76.8,61.4L79.4,57L82,53.2L84.6,49.9L87.2,47.4L89.8,45.5L92.4,44.4L95,44L97.6,44.4L100.2,45.5L102.8,47.4L105.4,49.9L108,53.2L110.6,57L113.2,61.4L115.8,66.3L118.4,71.6L121,77.2L123.6,83L126.2,89L128.8,95L131.4,101L134,106.8L136.6,112.4L139.2,117.7L141.8,122.6L144.4,127L147,130.8L149.6,134.1L152.2,136.6L154.8,138.5L157.4,139.6L160,140L162.6,139.6L165.2,138.5L167.8,136.6L170.4,134.1L173,130.8L175.6,127L178.2,122.6L180.8,117.7L183.4,112.4L186,106.8L188.6,101L191.2,95L193.8,89L196.4,83L199,77.2L201.6,71.6L204.2,66.3L206.8,61.4L209.4,57L212,53.2L214.6,49.9L217.2,47.4L219.8,45.5L222.4,44.4L225,44L227.6,44.4L230.2,45.5L232.8,47.4L235.4,49.9L238,53.2L240.6,57L243.2,61.4L245.8,66.3L248.4,71.6L251,77.2L253.6,83L256.2,89L258.8,95L261.4,101L264,106.8L266.6,112.4L269.2,117.7L271.8,122.6L274.4,127L277,130.8L279.6,134.1L282.2,136.6L284.8,138.5L287.4,139.6L290,140L292.6,139.6L295.2,138.5L297.8,136.6L300.4,134.1L303,130.8L305.6,127L308.2,122.6L310.8,117.7L313.4,112.4L316,106.8" stroke-width="2"/><path d="M30,140L329.6,140"/><path d="M336,140L328,143.4L328,136.6Z" fill="currentColor" stroke="none"/><path d="M30,140L30,28.4"/><path d="M30,22L33.4,30L26.6,30Z" fill="currentColor" stroke="none"/><path d="M30,92L316,92" stroke-width="1.2" stroke-dasharray="5 4"/><g fill="currentColor" stroke="none"><text x="38" y="24" text-anchor="start">energy in each m³</text><text x="334" y="158" text-anchor="end">x</text><text x="95" y="130" text-anchor="middle">E</text><text x="95" y="86" text-anchor="middle">B</text><text x="225" y="130" text-anchor="middle">E</text><text x="225" y="86" text-anchor="middle">B</text></g></svg>
caption: Lower band: electric share. Gold band: magnetic share. Dashed: the average total, half the peak.
part: 160, 140 | Fields are zero here | Both shares vanish together, because E and B are in phase.
part: 95, 44 | Peak | Total energy density $\varepsilon_0E_0^2$.
part: 290, 92 | Average line | Half the peak: ½ε₀E₀².
```

The average of $\sin^2$ over a cycle is $\tfrac12$, so the averages are equal too.

:::formula Average energy density of a wave
$u_E=\tfrac14\varepsilon_0E_0^2$ and $u_B=\dfrac{B_0^2}{4\mu_0}$, with $u_E=u_B$

Total: $u=\tfrac12\varepsilon_0E_0^2$
:::

The magnetic field looks tiny beside the electric one ($B_0=E_0/c$), but that is only because of the units. It carries half the energy.

<aside class="side-note"><b>Side note:</b> EM waves also carry momentum, so light pushes on whatever it hits ([[radiation pressure|radiation-pressure]]). The push of sunlight on your palm is far too small to feel, but it helps to bend the tails of comets away from the Sun. The current book does not take this further.</aside>

```ng-video
id: watch-energy-density
title: Energy Density | EM Waves | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=kOUclJRR8qI
channel: Khan Academy India - English
note: Then prove on paper, in four lines, that the electric and magnetic shares are equal.
```

```ng-numerical
id: energy-density
title: Energy in a cubic metre of wave
question: An EM wave in vacuum has electric amplitude {{E}} V/m. Find its average total energy density, in units of 10⁻⁹ J/m³. ($\varepsilon_0=8.85\times10^{-12}$ SI)
var: E | 20 | 100 | 10
answer: 0.5*8.85e-3*E^2
unit: × 10⁻⁹ J/m³
tol: 3
step: Electric share $=\tfrac14\varepsilon_0E_0^2$, and the magnetic share is equal
step: $u=\tfrac12\varepsilon_0E_0^2=\tfrac12\times8.85\times10^{-12}\times{{E}}^2=$ **{{0.5*8.85e-3*E^2}} × 10⁻⁹ J/m³**
```

**In one breath:** The electric and magnetic fields of a wave store equal energy at every point; the average total is $\tfrac12\varepsilon_0E_0^2$.

## The electromagnetic spectrum

*NCERT 8.4 · Figure 8.4 · Table 8.1 · Exercise Q8.5 · Points to Ponder 1*

All EM waves are the same thing. They differ only in [[wavelength]], and so in frequency. Laid out in order they form the **[[electromagnetic spectrum|electromagnetic-spectrum]]**. The names came from how each wave was first made or detected, so neighbouring bands overlap.

```ng-figure
id: ch08-spectrum
title: The EM spectrum
svg:
<svg viewBox="0 0 390 126" role="img" aria-label="The electromagnetic spectrum in order of frequency" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,40L70,40L70,80L20,80Z" fill="#8A8A8A" stroke="#8A8A8A" fill-opacity="0.25"/><path d="M70,40L120,40L120,80L70,80Z" fill="#6F8FB0" stroke="#6F8FB0" fill-opacity="0.25"/><path d="M120,40L170,40L170,80L120,80Z" fill="#B05A3C" stroke="#B05A3C" fill-opacity="0.25"/><path d="M170,40L220,40L220,80L170,80Z" fill="#E0B400" stroke="#E0B400" fill-opacity="0.25"/><path d="M220,40L270,40L270,80L220,80Z" fill="#7C4DB0" stroke="#7C4DB0" fill-opacity="0.25"/><path d="M270,40L320,40L320,80L270,80Z" fill="#4A7A9A" stroke="#4A7A9A" fill-opacity="0.25"/><path class="u uf" d="M320,40L370,40L370,80L320,80Z" fill-opacity="0.25"/><path d="M30,100L360,100"/><path d="M360,100L355.4,102L355.4,98Z" fill="currentColor" stroke="none"/><path d="M360,26L30,26"/><path d="M30,26L34.6,24L34.6,28Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="45" y="65" font-weight="bold">radio</text><text x="95" y="65" font-weight="bold">micro</text><text x="145" y="65" font-weight="bold">IR</text><text x="195" y="65" font-weight="bold">vis</text><text x="245" y="65" font-weight="bold">UV</text><text x="295" y="65" font-weight="bold">X</text><text x="345" y="65" font-weight="bold">γ</text><text x="195" y="118" font-size="12.5">frequency and photon energy increase →</text><text x="195" y="20" font-size="12.5">← wavelength increases</text></g></svg>
caption: Radio, microwave, infrared, visible, ultraviolet, X-rays, gamma rays: frequency rises and wavelength falls from left to right. All travel at c in vacuum.
part: 45, 86 | Radio waves | Longest wavelength, lowest frequency.
part: 195, 86 | Visible light | 700–400 nm.
part: 345, 86 | Gamma rays | Shortest wavelength, highest frequency.
```

```ng-mnemonic
id: spectrum-order
title: Order of the EM spectrum
trick: **"Raging Martians Invaded Venus Using X-ray Guns"**
meaning: Radio, Microwave, Infrared, Visible, Ultraviolet, X-rays, Gamma: increasing frequency, decreasing wavelength.
prompt: Arrange the EM spectrum in order of increasing frequency.
```

```ng-fill
id: em-spectrum-table
title: The EM spectrum: wavelengths
cols: Wave | Wavelength (about)
row: Radio | over 0.1 m
row: Microwaves | 0.1 m – 1 mm
row: Infrared | 1 mm – 700 nm
row: Visible | [[700 – 400 nm]]
row: Ultraviolet | 400 – 1 nm
row: X-rays | [[1 – $10^{-3}$ nm]]
row: Gamma rays | under $10^{-3}$ nm
```

```ng-fill
id: em-source-table
title: The EM spectrum: what makes each wave
cols: Wave | Made by
row: Radio | accelerated charges in aerials
row: Microwaves | [[klystron, magnetron]]
row: Infrared | [[hot bodies]]
row: Visible | [[electrons changing levels]]
row: Ultraviolet | [[Sun, arc lamps]]
row: X-rays | [[fast electrons on a target]]
row: Gamma rays | [[radioactive nuclei]]
```

```ng-fill
id: em-uses-table
title: The EM spectrum: what each wave is used for
cols: Wave | Main uses
row: Radio | [[AM, FM, TV, mobile phones]]
row: Microwaves | [[radar, microwave ovens]]
row: Infrared | [[remote controls, physiotherapy, greenhouse effect]]
row: Visible | [[vision, photography]]
row: Ultraviolet | [[water purification, LASIK]]
row: X-rays | [[medical diagnosis]]
row: Gamma rays | [[cancer treatment]]
```

```ng-fill
id: em-detect-table
title: How each wave is detected
cols: Wave | Detector
row: Radio | [[aerial of a receiver]]
row: Microwaves | [[point contact diode]]
row: Infrared | [[thermopile, bolometer, IR film]]
row: Visible | [[eye, photocell, film]]
row: Ultraviolet | [[photocell, film]]
row: X-rays and gamma rays | [[film, Geiger tube, ionisation chamber]]
```

```ng-graph
id: wavelength-frequency
title: Wavelength against frequency, c = νλ
x: ν (MHz) | 1 | 1000
y: λ (m) | 0 | 50
curve: λ = c/ν | 300/x
note: FM radio near 100 MHz has λ ≈ 3 m; a 1000 MHz microwave has λ = 30 cm.
```

```ng-video
id: watch-em-spectrum
title: Electromagnetic waves and the electromagnetic spectrum | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=7eutept5h0Q
channel: khanacademymedicine
note: Then write the seven bands in order of increasing frequency from memory and put one use beside each.
```

**In one breath:** From radio to gamma, frequency rises and wavelength falls; each band has its own source, detector and uses, and all travel at $c$ in vacuum.

## Long waves: radio, microwaves, infrared

*NCERT 8.4.1 to 8.4.3 · Points to Ponder 3*

**Radio** (longer than 0.1 m) comes from charges driven up and down an aerial. AM broadcasts use 530 to 1710 kHz, FM 88 to 108 MHz, and mobile phones the ultra-high-frequency band.

**[[Microwaves|microwave]]** (0.1 m to 1 mm) come from special tubes such as the klystron and the [[magnetron]]. Their short wavelength lets a small dish send a narrow beam that hardly bends round obstacles, so they suit radar and speed guns. In an oven they make the water molecules in food turn to and fro, and the food heats up while a dry plate stays fairly cool.

**[[Infrared]]** (1 mm to 700 nm) comes from every warm body. It makes whole molecules vibrate, so it heats whatever absorbs it: hence *heat waves*. It is used in physiotherapy lamps, remote controls, and satellites that watch crops.

```ng-figure
id: ch08-greenhouse
title: How infrared keeps the Earth warm
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="Sunlight passes through the air and warms the ground; the ground sends infrared up; gases absorb most of it and send part back down; some escapes to space" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,164H336V178H8Z" class="uf" fill-opacity="0.25"/><rect x="8" y="62" width="328" height="30" fill="#8A8A8A" fill-opacity=".22" stroke="none"/><path d="M28,14L89.4,154.1" stroke="#E0B400" stroke-width="2.6"/><path d="M92,160L85.7,154L91.9,151.3Z" fill="#E0B400" stroke="none"/><path d="M62,14L123.4,154.1" stroke="#E0B400" stroke-width="2.6"/><path d="M126,160L119.7,154L125.9,151.3Z" fill="#E0B400" stroke="none"/><path d="M172,160L174.4,159L175.8,158L175.8,156.9L174.4,155.9L172,154.9L169.6,153.9L168.2,152.9L168.2,151.9L169.6,150.8L172,149.8L174.4,148.8L175.8,147.8L175.8,146.8L174.4,145.8L172,144.8L169.6,143.7L168.2,142.7L168.2,141.7L169.6,140.7L172,139.7L174.4,138.7L175.8,137.6L175.8,136.6L174.4,135.6L172,134.6L169.6,133.6L168.2,132.6L168.2,131.5L169.6,130.5L172,129.5L174.4,128.5L175.8,127.5L175.8,126.4L174.4,125.4L172,124.4L169.6,123.4L168.2,122.4L168.2,121.4L169.6,120.3L172,119.3L174.4,118.3L175.8,117.3L175.8,116.3L174.4,115.3L172,114.2L169.6,113.2L168.2,112.2L168.2,111.2L169.6,110.2L172,109.2L174.4,108.2L175.8,107.1L175.8,106.1L174.4,105.1L172,104.1L169.6,103.1L168.2,102.1L168.2,101L169.6,100L172,99" class="u" stroke-width="1.8"/><path d="M172,92L175.4,100L168.6,100Z" class="uf" stroke="none"/><path d="M204,84L201.8,86L200.9,87.5L202,88.4L204.7,88.9L207.7,89.1L209.8,89.7L210,90.9L208.5,92.7L206.1,94.7L204.4,96.6L204.3,97.8L206.2,98.5L209.2,98.8L212,99.2L213.3,100L212.7,101.5L210.6,103.4L208.4,105.4L207.2,107L208,108.1L210.5,108.5L213.6,108.8L215.9,109.3L216.4,110.4L215.1,112.1L212.7,114.2L210.8,116L210.5,117.4L212.1,118.2L215,118.5L217.9,118.8L219.5,119.6L219.2,121L217.3,122.8L214.9,124.9L213.6,126.6L214.1,127.7L216.4,128.2L219.5,128.5L222,128.9L222.8,130L221.6,131.6L219.4,133.6L217.3,135.5L216.7,137L218,137.8L220.8,138.2L223.8,138.5L225.7,139.2L225.6,140.4L223.9,142.3L221.5,144.3L220,146.1L220.2,147.3L222.3,147.9L225.3,148.1L228,148.6L229.1,149.5L228.2,151L226,153" class="u" stroke-width="1.8"/><path d="M228.1,159.7L222.5,153.1L228.9,151Z" class="uf" stroke="none"/><path d="M252,84L249.8,86L248.9,87.5L250,88.4L252.7,88.9L255.7,89.1L257.8,89.7L258,90.9L256.5,92.7L254.1,94.7L252.4,96.6L252.3,97.8L254.2,98.5L257.2,98.8L260,99.2L261.3,100L260.7,101.5L258.6,103.4L256.4,105.4L255.2,107L256,108.1L258.5,108.5L261.6,108.8L263.9,109.3L264.4,110.4L263.1,112.1L260.7,114.2L258.8,116L258.5,117.4L260.1,118.2L263,118.5L265.9,118.8L267.5,119.6L267.2,121L265.3,122.8L262.9,124.9L261.6,126.6L262.1,127.7L264.4,128.2L267.5,128.5L270,128.9L270.8,130L269.6,131.6L267.4,133.6L265.3,135.5L264.7,137L266,137.8L268.8,138.2L271.8,138.5L273.7,139.2L273.6,140.4L271.9,142.3L269.5,144.3L268,146.1L268.2,147.3L270.3,147.9L273.3,148.1L276,148.6L277.1,149.5L276.2,151L274,153" class="u" stroke-width="1.8"/><path d="M276.1,159.7L270.5,153.1L276.9,151Z" class="uf" stroke="none"/><path d="M310,160L313.7,157.8L313,155.5L308.8,153.3L306,151.1L308,148.8L312.4,146.6L313.9,144.4L310.8,142.1L306.8,139.9L306.5,137.7L310.4,135.4L313.8,133.2L312.7,131L308.4,128.7L306,126.5L308.4,124.3L312.7,122L313.8,119.8L310.4,117.6L306.5,115.3L306.8,113.1L310.8,110.9L313.9,108.6L312.4,106.4L308,104.2L306,101.9L308.8,99.7L313,97.5L313.7,95.2L310,93L306.3,90.8L307,88.5L311.2,86.3L314,84.1L312,81.8L307.6,79.6L306.1,77.4L309.2,75.1L313.2,72.9L313.5,70.7L309.6,68.4L306.2,66.2L307.3,64L311.6,61.7L314,59.5L311.6,57.3L307.3,55L306.2,52.8L309.6,50.6L313.5,48.3L313.2,46.1L309.2,43.9L306.1,41.6L307.6,39.4L312,37.2L314,34.9L311.2,32.7L307,30.5L306.3,28.2L310,26" class="u" stroke-width="1.8"/><path d="M310,19L313.4,27L306.6,27Z" class="uf" stroke="none"/><g fill="currentColor" stroke="none"><text x="82" y="24" text-anchor="start">visible light</text><text x="214" y="54" text-anchor="middle">CO₂, water vapour</text><text x="172" y="194" text-anchor="middle">warm ground sends out infrared</text><text x="300" y="24" text-anchor="end">escapes</text></g></svg>
caption: Straight arrows: sunlight. Wavy arrows: infrared from the warm ground.
part: 78, 128 | Visible light | Passes through the air and is absorbed by the ground.
part: 172, 130 | Infrared going up | Absorbed by the gases.
part: 264, 124 | Infrared sent back | Keeps the surface warm.
part: 310, 130 | Infrared that escapes | Only a part gets out to space.
```

The [[greenhouse effect|greenhouse-effect]] depends on this. Visible sunlight passes through the air. The warm ground sends back infrared, which carbon dioxide and water vapour absorb. Without it the Earth would be far too cold for us.

<aside class="side-note"><b>Side note:</b> A pulse oximeter on a fingertip shines red light (about 660 nm) and infrared (about 940 nm) through it. Blood rich in oxygen absorbs more infrared and less red than blood poor in oxygen, so the ratio of the two signals gives the oxygen saturation.</aside>

<aside class="side-note"><b>Side note:</b> The book says oven microwaves match a resonance of the water molecule; write that in the exam. In fact 2.45 GHz lies well below water's strongest absorption. That is useful: the waves get a few centimetres into the food instead of stopping at its skin.</aside>

```ng-video
id: watch-microwave-oven
title: How a Microwave Oven Works
youtube: https://www.youtube.com/watch?v=kp33ZprO0Ck
channel: engineerguy
note: Then explain in three lines why the metal box and the mesh in the door keep the waves in.
```

```ng-explain
id: why-heat-waves
prompt: In two lines, say why infrared, and not visible light, is called a heat wave.
lines: 2
answer: Infrared has the right frequency to set whole atoms and molecules vibrating, so its energy goes straight into thermal motion. Visible light mostly affects electrons and is often reflected or let through.
```

**In one breath:** Radio carries signals, microwaves make beams and turn water molecules, and infrared shakes whole molecules, which is why it feels hot and keeps the Earth warm.

## Short waves: ultraviolet, X-rays, gamma rays

*NCERT 8.4.4 to 8.4.7*

**Visible light** (700 to 400 nm, about 4 to 7 × 10¹⁴ Hz) is the narrow strip our eyes detect. Some snakes sense infrared, and many insects see into the ultraviolet.

**[[Ultraviolet]]** (400 to about 1 nm) comes from the Sun, arcs and special lamps. It tans and burns skin, but ordinary glass absorbs most of the kind that burns. It kills germs in water purifiers. Because its wavelength is short it can be focused to a very fine spot, as in LASIK eye surgery. Welders need goggles because an arc is rich in it.

**[[X-rays|x-ray]]** (about 1 to 10⁻³ nm) appear when fast electrons are stopped by a metal target.

```ng-figure
id: ch08-xray
title: An X-ray tube
svg:
<svg viewBox="0 0 344 186" role="img" aria-label="X-ray tube: electrons from a hot filament are pulled across a vacuum by a high voltage, strike a slanted metal target, and X-rays leave through the side" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="30" width="286" height="92" rx="30" stroke-width="1.8"/><path d="M6,62L58,62L58,68L66,71L52,76L66,81L58,84L58,90L6,90" class="u" stroke-width="2"/><path d="M76,68L208.4,68" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M214,68L207,70.9L207,65.1Z" fill="currentColor" stroke="none"/><path d="M76,76L208.4,76" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M214,76L207,78.9L207,73.1Z" fill="currentColor" stroke="none"/><path d="M76,84L208.4,84" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M214,84L207,86.9L207,81.1Z" fill="currentColor" stroke="none"/><path d="M214,50L250,50L250,102L236,102Z" fill="#8A8A8A" fill-opacity="0.45" stroke-width="1.8"/><path d="M250,76L338,76" stroke-width="4"/><path d="M222,94L219.7,93.6L218.1,93.9L217.7,95.2L218.2,97.3L219,99.7L219.1,101.5L218.2,102.4L216.2,102.3L213.8,101.8L211.7,101.6L210.6,102.3L210.7,104L211.4,106.3L212,108.6L211.7,110L210.3,110.4L208.1,110.1L205.7,109.6L204,109.8L203.4,110.9L203.8,113L204.6,115.3L204.9,117.3L204.1,118.3L202.3,118.3L199.9,117.9L197.7,117.6L196.4,118.1L196.3,119.7L197,122L197.7,124.3L197.6,125.9L196.3,126.4L194.1,126.1L191.7,125.7L189.9,125.7L189.1,126.7L189.4,128.7L190.2,131L190.6,133.1L190,134.2L188.3,134.4L185.9,133.9L183.7,133.6L182.3,134L182,135.4L182.6,137.7L183.3,140L183.4,141.7L182.3,142.4L180.2,142.2L177.8,141.7L175.8,141.6L174.9,142.5L175,144.3L175.8,146.7L176.3,148.8L175.9,150.1L174.3,150.4L172,150" stroke="#E0B400" stroke-width="1.8"/><path d="M167.3,155.2L170.2,147L175.2,151.5Z" fill="#E0B400" stroke="none"/><path d="M222,94L219.8,94.1L218.5,94.7L218.6,95.8L219.8,97.5L221.4,99.3L222.2,100.7L221.7,101.6L219.9,101.9L217.5,102L215.6,102.3L214.9,103.1L215.6,104.5L217.1,106.3L218.4,107.9L218.8,109.2L217.6,109.8L215.5,110L213.2,110.1L211.7,110.6L211.6,111.6L212.7,113.2L214.3,115L215.3,116.5L215,117.5L213.4,117.9L211,118L209,118.2L208.1,119L208.6,120.3L210,122L211.4,123.7L211.9,125L211,125.8L209,126L206.6,126.1L205,126.5L204.7,127.5L205.7,129L207.3,130.8L208.4,132.4L208.3,133.4L206.8,133.9L204.5,134L202.4,134.2L201.2,134.8L201.6,136.1L202.9,137.7L204.4,139.5L205.1,140.9L204.4,141.7L202.5,142L200.1,142.1L198.3,142.4L197.8,143.3L198.6,144.7L200.2,146.5L201.4,148.2L201.5,149.3L200.2,149.9L198,150" stroke="#E0B400" stroke-width="1.8"/><path d="M195.2,156.4L195.3,147.8L201.5,150.4Z" fill="#E0B400" stroke="none"/><path d="M222,94L220,95L219.1,96L219.7,96.9L221.5,97.8L223.7,98.6L225.1,99.5L225,100.4L223.5,101.4L221.4,102.4L219.7,103.4L219.4,104.4L220.6,105.3L222.7,106.1L224.7,107L225.5,107.9L224.8,108.9L222.9,109.9L220.8,110.9L219.7,111.8L220.1,112.8L221.8,113.6L224,114.5L225.5,115.4L225.7,116.3L224.3,117.3L222.2,118.3L220.5,119.3L220,120.2L221,121.1L223,122L225,122.9L226,123.8L225.5,124.7L223.8,125.7L221.7,126.7L220.3,127.7L220.5,128.6L222,129.5L224.2,130.4L225.9,131.2L226.3,132.2L225.2,133.1L223.1,134.1L221.2,135.1L220.5,136.1L221.3,137L223.3,137.9L225.4,138.7L226.6,139.6L226.3,140.6L224.6,141.6L222.5,142.6L221,143.6L220.9,144.5L222.3,145.4L224.5,146.2L226.3,147.1L226.9,148L226,149L224,150" stroke="#E0B400" stroke-width="1.8"/><path d="M224.2,157L220.6,149.1L227.3,148.9Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="60" y="146" text-anchor="middle">hot filament</text><text x="145" y="56" text-anchor="middle">fast electrons</text><text x="284" y="20" text-anchor="middle">metal target</text><text x="204" y="180" text-anchor="middle">X-rays</text></g></svg>
caption: Electrons speed up through a high voltage in a vacuum and are stopped by a metal target.
part: 40, 90 | Cathode | A heated wire gives off electrons.
part: 110, 88 | Accelerating electrons | Tens of thousands of volts pull them across.
part: 240, 66 | Target | Stopping the electrons suddenly makes X-rays, and a lot of heat.
```

**[[Gamma rays|gamma-ray]]** (shorter still) come from nuclei, in nuclear reactions and radioactive decay. Carefully aimed, they destroy cancer cells.

X-rays, gamma rays and the shortest ultraviolet knock electrons out of atoms: they are [[ionising radiation|ionising-radiation]]. The same property kills a tumour and harms healthy tissue, so each exposure must be worth it.

<aside class="side-note"><b>Side note:</b> Bones look white on an X-ray picture because calcium, a heavier atom, absorbs X-rays far more strongly than the light atoms (H, C, O) of soft tissue. A CT scanner takes such pictures from many angles and builds slices of the body by computer.</aside>

```ng-fill
id: which-short-wave
title: Which wave, and why it suits the job
cols: Job | Wave and reason
row: Finding a crack in a bone | [[X-rays: pass flesh, stopped by bone]]
row: Purifying water | [[ultraviolet: kills germs]]
row: Treating a deep tumour | [[gamma rays: penetrate and ionise]]
row: Reshaping the cornea | [[ultraviolet: focused to a fine spot]]
```

**In one breath:** Ultraviolet burns, tans and kills germs, X-rays come from stopped electrons and show bones, gamma rays come from nuclei; the shortest waves ionise, so they heal and harm.

## Photon energy and the size of the source

*NCERT Exercise Q8.9 · Points to Ponder 2*

Why should a short wave be able to break a molecule when a strong radio wave cannot? Because the wave gives up its energy in packets, or [[photons|photon]], and each packet depends only on the frequency (Ch 11).

:::formula Energy of one photon
$E=h\nu=\dfrac{hc}{\lambda}$

Quick form: $E\,(\text{eV})=\dfrac{1240}{\lambda\,(\text{nm})}$
:::

```ng-figure
id: ch08-ladder
title: Small source, big photon
svg:
<svg viewBox="0 0 360 194" role="img" aria-label="Wavelength on a scale of powers of ten from 1 km to below 1 pm, with photon energies from neV to MeV and the size of the source: aerial, molecule, atom, nucleus" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="22" y="86" width="76" height="32" fill="#8A8A8A" stroke="#8A8A8A" fill-opacity="0.28"/><rect x="98" y="86" width="38" height="32" fill="#6F8FB0" stroke="#6F8FB0" fill-opacity="0.28"/><rect x="136" y="86" width="59.9" height="32" fill="#B05A3C" stroke="#B05A3C" fill-opacity="0.28"/><rect x="195.9" y="86" width="4.6" height="32" fill="#E0B400" stroke="#E0B400" fill-opacity="1"/><rect x="200.6" y="86" width="49.4" height="32" fill="#7C4DB0" stroke="#7C4DB0" fill-opacity="0.28"/><rect x="250" y="86" width="57" height="32" fill="#4A7A9A" stroke="#4A7A9A" fill-opacity="0.28"/><rect x="307" y="86" width="38" height="32" class="uf u" fill-opacity="0.28"/><path d="M22,118L22,125"/><path d="M79,118L79,125"/><path d="M136,118L136,125"/><path d="M193,118L193,125"/><path d="M250,118L250,125"/><path d="M307,118L307,125"/><path d="M197.6,86L197.6,72" stroke="#E0B400" stroke-width="1.6"/><path d="M60,70L60,30" stroke-width="2"/><path d="M48,30L60,42L72,30" stroke-width="1.8"/><circle cx="146" cy="50" r="8" fill="#B05A3C" fill-opacity="0.5"/><circle cx="178" cy="50" r="6" fill="#B05A3C" fill-opacity="0.3"/><path d="M154,50L157,45L161,55L165,45L169,55L172,50"/><circle cx="236" cy="50" r="20" stroke-width="1" stroke-dasharray="3 3"/><circle cx="236" cy="50" r="9" stroke-width="1"/><circle cx="236" cy="50" r="2.5" fill="currentColor"/><circle cx="256" cy="50" r="2.5" class="uf u"/><circle cx="312" cy="48" r="4.6" class="uf u" fill-opacity="0.35"/><circle cx="319" cy="51" r="4.6" class="uf u" fill-opacity="0.35"/><circle cx="306" cy="52" r="4.6" class="uf u" fill-opacity="0.35"/><circle cx="313" cy="56" r="4.6" class="uf u" fill-opacity="0.35"/><circle cx="314" cy="41" r="4.6" class="uf u" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="60" y="107" text-anchor="middle">radio</text><text x="117" y="107" text-anchor="middle">micro</text><text x="166" y="107" text-anchor="middle">IR</text><text x="225.3" y="107" text-anchor="middle">UV</text><text x="278.5" y="107" text-anchor="middle">X</text><text x="326" y="107" text-anchor="middle">γ</text><text x="22" y="140" text-anchor="middle">1 km</text><text x="22" y="164" text-anchor="middle">neV</text><text x="79" y="140" text-anchor="middle">1 m</text><text x="79" y="164" text-anchor="middle">µeV</text><text x="136" y="140" text-anchor="middle">1 mm</text><text x="136" y="164" text-anchor="middle">meV</text><text x="193" y="140" text-anchor="middle">1 µm</text><text x="193" y="164" text-anchor="middle">eV</text><text x="250" y="140" text-anchor="middle">1 nm</text><text x="250" y="164" text-anchor="middle">keV</text><text x="307" y="140" text-anchor="middle">1 pm</text><text x="307" y="164" text-anchor="middle">MeV</text><text x="60" y="20" text-anchor="middle">aerial</text><text x="162" y="20" text-anchor="middle">molecule</text><text x="236" y="20" text-anchor="middle">atom</text><text x="312" y="20" text-anchor="middle">nucleus</text><text x="180" y="186" text-anchor="middle">photon energy: 1.24 × the unit shown</text></g></svg>
caption: Each step on the scale is ten times shorter in wavelength. Gold: visible light, a very thin strip. Read 1 mm with meV: 1.24 meV.
part: 80, 58 | Aerial | Metres to hundreds of metres.
part: 162, 72 | Molecule | Vibrating atoms give infrared.
part: 264, 66 | Atom | Outer electrons give light and ultraviolet, inner ones X-rays.
part: 336, 58 | Nucleus | Gives gamma rays.
```

Read the ladder from left to right: as the source shrinks, the packets grow. A photon's energy equals the gap between two energy levels of whatever made it. The gaps are tiny for a molecule as a whole, a few [[electron volts|electron-volt]] for outer electrons, thousands for inner electrons of heavy atoms, and millions inside a nucleus.

:::skeleton Worked example: three photons
*Find the photon energy for (i) radio, λ = 300 m, (ii) green light, 550 nm, (iii) X-rays, 0.1 nm.*

(i) $\dfrac{1240}{300\times10^{9}}=$ **4.1 × 10⁻⁹ eV** [1]

(ii) $\dfrac{1240}{550}=$ **2.25 eV** [1]

(iii) $\dfrac{1240}{0.1}=$ **12 400 eV** [1]
:::

:::tip Brighter is not the same as more energetic
A stronger beam of the same colour has **more** photons, not bigger ones. A strong radio signal cannot ionise an atom; one X-ray photon can.
:::

```ng-numerical
id: photon-energy
title: Energy of one photon
question: Find the energy, in eV, of a photon of wavelength {{L}} nm. Use $hc=1240$ eV nm.
var: L | 100 | 1200 | 50
answer: 1240/L
unit: eV
dp: 2
tol: 2
step: $E=\dfrac{hc}{\lambda}=\dfrac{1240}{ {{L}} }$
step: $E=$ **{{1240/L:2}} eV**
```

**In one breath:** $E=h\nu$: aerials give nano-electron volts, atoms a few eV, nuclei MeV; the smaller the source, the shorter the wave and the bigger the photon.

## What the air lets through

*NCERT 8.4.3, 8.4.5 · board favourite: "give reasons"*

The atmosphere is a window that is open for some waves and shut for others.

```ng-figure
id: ch08-window
title: How far each wave gets
svg:
<svg viewBox="0 0 352 204" role="img" aria-label="How deep each wave gets: gamma rays, X-rays and most ultraviolet stop high up; visible light, microwaves and radio waves reach the ground; infrared gets through in part" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="170" width="336" height="10" class="uf" fill-opacity=".35" stroke="none"/><rect x="8" y="98" width="336" height="18" fill="#8A8A8A" fill-opacity=".25" stroke="none"/><path d="M8,64L344,64" stroke-width="0.9" stroke-dasharray="3 4"/><path d="M66,34L66,87.6" class="u" stroke-width="2.4"/><path d="M66,94L62.6,86L69.4,86Z" class="uf" stroke="none"/><path d="M59,96L73,96" stroke-width="2.2"/><path d="M108,34L108,67.6" class="u" stroke-width="2.4"/><path d="M108,74L104.6,66L111.4,66Z" class="uf" stroke="none"/><path d="M101,76L115,76" stroke-width="2.2"/><path d="M150,34L150,100.6" class="u" stroke-width="2.4"/><path d="M150,107L146.6,99L153.4,99Z" class="uf" stroke="none"/><path d="M143,109L157,109" stroke-width="2.2"/><path d="M192,34L192,161.6" stroke="#E0B400" stroke-width="2.4"/><path d="M192,168L188.6,160L195.4,160Z" fill="#E0B400" stroke="none"/><path d="M234,34L234,133.6" class="u" stroke-width="2.4"/><path d="M234,140L230.6,132L237.4,132Z" class="uf" stroke="none"/><path d="M276,34L276,161.6" class="u" stroke-width="2.4"/><path d="M276,168L272.6,160L279.4,160Z" class="uf" stroke="none"/><path d="M318,34L318,161.6" class="u" stroke-width="2.4"/><path d="M318,168L314.6,160L321.4,160Z" class="uf" stroke="none"/><path d="M234,140L234,162.4" class="u" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M234,168L231.1,161L236.9,161Z" class="uf" stroke="none"/><rect x="102" y="14" width="12" height="14" stroke-width="1.6"/><rect x="84" y="17" width="16" height="8" class="uf u" fill-opacity=".3"/><rect x="116" y="17" width="16" height="8" class="uf u" fill-opacity=".3"/><g fill="currentColor" stroke="none"><text x="66" y="196" text-anchor="middle">γ</text><text x="108" y="196" text-anchor="middle">X</text><text x="150" y="196" text-anchor="middle">UV</text><text x="192" y="196" text-anchor="middle">light</text><text x="234" y="196" text-anchor="middle">IR</text><text x="276" y="196" text-anchor="middle">micro</text><text x="318" y="196" text-anchor="middle">radio</text><text x="12" y="58" text-anchor="start">space</text><text x="12" y="111" text-anchor="start">ozone</text><text x="12" y="164" text-anchor="start">air</text><text x="140" y="27" text-anchor="start">X-ray telescope</text></g></svg>
caption: Heights are not to scale. A bar marks where the wave is stopped.
part: 108, 50 | X-rays | Stopped high in the air: they must be caught from a satellite.
part: 150, 84 | Ultraviolet | Mostly absorbed by ozone.
part: 192, 140 | Visible light | Reaches the ground.
part: 234, 130 | Infrared | Water vapour and CO₂ absorb much of it.
```

Four reasons that boards ask for follow at once:

- **X-ray telescopes ride on satellites.** The air absorbs X-rays from space, so none reach the ground. Radio and optical telescopes can stand on the ground.
- **The [[ozone layer|ozone-layer]] matters though there is little of it.** It absorbs most of the ultraviolet that would damage skin, eyes and crops. CFCs destroy it, so they are controlled all over the world.
- **Without an atmosphere the Earth would be colder.** There would be no greenhouse effect to hold back infrared.
- **Our eyes work from 400 to 700 nm.** Sunlight at the ground is strongest there, and eyes evolved to use it.

<aside class="side-note"><b>Side note:</b> The book puts the ozone layer at 40 to 50 km. Most of the ozone lies lower, at about 15 to 35 km, in the stratosphere.</aside>

```ng-explain
id: xray-telescope
prompt: Optical and radio telescopes are built on the ground, but X-ray astronomy needs satellites. Give the reason in two lines.
lines: 2
answer: The atmosphere absorbs X-rays coming from space, so they never reach the ground. Visible light and radio waves pass through the air, so those telescopes can stand on the ground.
```

**In one breath:** Air passes light and radio, holds back much infrared, and stops ultraviolet, X-rays and gamma rays; that is why we are warm, unburnt, and need satellites for X-ray astronomy.
