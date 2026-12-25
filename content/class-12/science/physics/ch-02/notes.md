# Ch 2 · Electrostatic Potential and Capacitance

In Chapter 1 we described charges with forces and fields, which are [[vectors|vector]]. This chapter brings in an easier tool: **potential**, a [[scalar]] that tells you the energy story. It then uses that tool to understand conductors, insulators in a field, and the capacitor, a device that stores charge and energy and sits inside almost every circuit you use.

:::tip You need from earlier
- **Work and potential energy** (Class 11, Work, Energy and Power): work done against a conservative force is stored as PE.
- **Electric field of a point charge and Gauss's law** (Ch 1).
- **Integration of $1/r^2$** (Class 11 Maths, basic integrals): $\int dr/r^2=-1/r$.
:::

*Read alongside NCERT Physics Part I, Chapter 2 (in your textbook, or [ncert.nic.in/textbook/pdf/leph102.pdf](https://ncert.nic.in/textbook/pdf/leph102.pdf)). Each section below names the NCERT sections, figures, examples and exercise questions it explains.*

## Potential energy and potential

*NCERT 2.1–2.3, 2.5 · Figures 2.1–2.4, 2.6–2.8 · Examples 2.1–2.3 · Exercise Q2.1, Q2.2*

Lifting a stone against gravity stores energy in it; the work you do does not depend on the route you take. The electrostatic force behaves the same way: it is **[[conservative|conservative-force]]**, so the work done in moving a charge from one point to another depends only on the end points. That lets us define a potential energy, and from it a potential.

```ng-figure
id: ch02-path
title: Two routes, the same work
svg:
<svg viewBox="0 0 330 170" role="img" aria-label="Two routes from R to P near a charge Q, with the same work on each" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="45" cy="120" r="9" class="uf" fill-opacity="0.18"/><circle cx="45" cy="120" r="9"/><path d="M41,120H49"/><path d="M45,116V124"/><path class="u" d="M285,40C230,0 150,10 125,85" stroke-width="2"/><path d="M125.0,85.0L130.0,80.1L124.6,78.0Z" class="uf" stroke="none"/><path class="u" d="M285,40C300,120 200,170 130,96" stroke-width="2"/><path d="M130.0,96.0L132.3,102.6L136.5,98.7Z" class="uf" stroke="none"/><circle cx="285" cy="40" r="4" fill="currentColor" stroke="none"/><circle cx="124" cy="92" r="4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="45" y="148" font-style="italic">+Q</text><text x="299" y="36">R</text><text x="100" y="82">P</text><text x="205" y="46">route 1</text><text x="215" y="152">route 2</text></g></svg>
caption: Bring a charge from R to P by any route: the work is the same, because only the two distances from Q matter.
part: 45, 120 | Fixed charge Q | It makes the field; we hold it still.
part: 232, 13 | Route 1 | Same work as route 2.
part: 262, 120 | Route 2 | Longer, but the extra parts cancel.
part: 124, 92 | End point P | Only the distances of R and P from Q count.
```

Two choices hide in the definition. We push with a force just equal to the electric force, so that the charge never speeds up and all our work is stored. And only **differences** of energy can be measured, so we are free to choose where the zero is. For charges in a small region, the usual choice is zero at infinity.

Bring a small positive [[test charge|test-charge]] $q$ from infinity to a point P without speeding it up. The work done against the field, per unit charge, is the **[[electric potential|electric-potential]]** at P.

:::formula Electric potential
$V_P=\dfrac{W_{\infty\to P}}{q}$; unit volt, 1 V = 1 J C⁻¹

Potential difference: $V_B-V_A=\dfrac{W_{A\to B}}{q}$, and the work done on any charge is $W=q(V_B-V_A)$
:::

For a point charge $Q$, push the test charge in from infinity to distance $r$ against the Coulomb force and add up the work: the result is the potential of a point charge. (The full working is on the *Sheets* page of this chapter.)

:::formula Potential of a point charge
$V=\dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r}$ (positive near $+Q$, negative near $-Q$, zero at infinity)

Many charges: $V=\dfrac{1}{4\pi\varepsilon_0}\sum\dfrac{q_i}{r_i}$, added as plain numbers with their signs
:::

Because potential is a scalar, adding potentials is just arithmetic. That is its great advantage over the field. Six equal charges $q$ at the corners of a regular hexagon of side $a$ are all a distance $a$ from the centre, so there $V=6kq/a$, in one line, while the six fields cancel to zero.

:::tip Adding potentials like vectors
Potential has no direction. Four charges $+q,+q,-q,-q$ at the corners of a square give $V=0$ at the centre, even though $E$ there is not zero.
:::

```ng-graph
id: potential-vs-field
title: Potential and field of a point charge
x: r (cm) | 1 | 20
y: value | 0 | 100
curve: V (kV) | 0.9*q*10/x
curve: E (kN/C) | 90*q/x^2
slider: q | $q$ (nC) | 1 | 10 | 1 | 5
note: $V$ falls as $1/r$, $E$ as $1/r^2$: the field falls off faster.
```

```ng-numerical
id: potential-and-work
title: Potential and work with fresh numbers
question: Find the potential at a point {{r}} cm from a charge of {{q}} nC, and the work done in bringing a charge of {{q0}} nC from infinity to that point.
var: q | 2 | 20 | 2
var: r | 5 | 30 | 5
var: q0 | 1 | 5 | 1
let: V = 9e9*q*1e-9/(r/100)
answer: q0*1e-9*V
unit: J
step: $V=\dfrac{kq}{r}=\dfrac{9\times10^9\times{{q}}\times10^{-9}}{ {{r/100}} }={{V:1}}$ V
step: $W=q_0V={{q0}}\times10^{-9}\times{{V:1}}=$ **{{q0*1e-9*V}} J**
```

```ng-numerical
id: zero-potential-point
title: Where is the potential zero?
question: Charges of +{{a}} nC and −{{b}} nC are {{d}} cm apart. At what distance from the positive charge, on the line between them, is the potential zero?
var: a | 3 | 9 | 1
var: b | 1 | 2 | 1
var: d | 10 | 30 | 5
answer: a*d/(a+b)
unit: cm
dp: 2
step: Let the point be $x$ cm from the positive charge. Then $\dfrac{ {{a}} }{x}=\dfrac{ {{b}} }{ {{d}}-x}$
step: $x=\dfrac{ {{a}}\times{{d}} }{ {{a}}+{{b}} }=$ **{{a*d/(a+b):2}} cm**
step: There is a second point on the line, beyond the smaller charge: $\dfrac{ {{a}}\times{{d}} }{ {{a}}-{{b}} }={{a*d/(a-b):2}}$ cm from the positive charge. A full answer gives both.
```

```ng-fill
id: signs-near-charges
title: Who does the work, and does the energy rise?
cols: A small charge is moved | Work we do | Its energy
row: Plus, closer to +Q | [[positive]] | rises
row: Minus, closer to +Q | [[negative]] | [[falls]]
row: Plus, closer to −Q | [[negative]] | falls
row: Minus, closer to −Q | [[positive]] | [[rises]]
```

**In one breath:** The electrostatic force is conservative, so we can define potential $V=W/q$ (work per unit charge from infinity). For a point charge $V=kQ/r$, and for many charges you add the $V$'s with their signs.

## Potential of a dipole

*NCERT 2.4 · Figure 2.5*

For an [[electric dipole|electric-dipole]], add the potentials of $+q$ and $-q$ at a point at distance $r$ from the centre, at angle $\theta$ to the axis. For $r\gg a$ the two distances are $r\mp a\cos\theta$ (the gold piece in the figure), and the result simplifies neatly:

$$V=kq\left(\frac{1}{r_1}-\frac{1}{r_2}\right)$$

$$V\approx\frac{kq\,(2a\cos\theta)}{r^2}$$

Since $q\times2a=p$, this is the formula in the box.

```ng-figure
id: ch02-dipole-point
title: A point near a dipole
svg:
<svg viewBox="0 0 330 200" role="img" aria-label="Dipole with point P at distance r from its centre at angle theta" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,150H310" stroke-dasharray="3 3" stroke-width="1"/><circle cx="98" cy="150" r="9" class="uf" fill-opacity="0.18"/><circle cx="98" cy="150" r="9"/><path d="M94,150H102"/><circle cx="202" cy="150" r="9" class="uf" fill-opacity="0.18"/><circle cx="202" cy="150" r="9"/><path d="M198,150H206"/><path d="M202,146V154"/><path d="M106,145L250,42" class="u"/><path d="M206,141L250,42" class="u"/><path d="M150,150L250,42" stroke-width="2"/><path d="M172,150A22,22 0 0 0 164.9,133.9"/><path d="M202,150L174.0,124.1" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 3"/><path d="M150,150L174.0,124.1" stroke="#E0B400" stroke-width="3.4"/><circle cx="150" cy="150" r="2.6" fill="currentColor" stroke="none"/><circle cx="250" cy="42" r="3.4" fill="currentColor" stroke="none"/><path d="M110,183L190,183" stroke="#E0B400" stroke-width="2.4"/><path d="M190.0,183.0L182.7,179.7L182.7,186.3Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="98" y="176">−q</text><text x="224" y="176">+q</text><text x="150" y="170">O</text><text x="262" y="40">P</text><text x="160" y="84" font-style="italic">r₂</text><text x="184" y="104" font-style="italic">r</text><text x="255" y="106" font-style="italic">r₁</text><text x="182" y="146" font-style="italic">θ</text><text x="198" y="190" text-anchor="start" font-style="italic">p</text><text x="262" y="143" text-anchor="middle" font-size="12">a cos θ is in gold</text></g></svg>
caption: P is nearer to +q by a cos θ and farther from −q by the same amount.
part: 98, 150 | Negative charge −q | Its potential at P is negative.
part: 202, 150 | Positive charge +q | Nearer to P here, so it wins.
part: 163, 135 | The gold piece, a cos θ | How much nearer +q is than the centre O.
part: 228, 90 | Distance r₁ | About r − a cos θ when P is far away.
```

:::formula Potential of a dipole
$V=\dfrac{1}{4\pi\varepsilon_0}\dfrac{p\cos\theta}{r^2}$ (for $r\gg a$)

Axial point ($\theta=0$): $V=\dfrac{kp}{r^2}$ · equatorial point ($\theta=90^\circ$): $V=0$
:::

So a dipole's potential falls as $1/r^2$, one power faster than a point charge, and it depends on direction. Notice that on the equatorial line $V=0$ but $E\neq0$: zero potential does not mean zero field.

```ng-numerical
id: dipole-axial-potential
title: Potential on a dipole's axis
question: A dipole of moment {{p}} × 10⁻⁹ C m sits in air. Find the potential at a point on its axis {{r}} m from its centre (far compared with its length).
var: p | 1 | 5 | 1
var: r | 0.5 | 2 | 0.5
answer: 9*p/r^2
unit: V
dp: 2
tol: 2
step: $V=\dfrac{kp}{r^2}=\dfrac{9\times10^9\times{{p}}\times10^{-9}}{ {{r}}^2 }$
step: $V=$ **{{9*p/r^2:2}} V**; on the equatorial line at the same distance it is 0 V
```

**In one breath:** A dipole's potential is $kp\cos\theta/r^2$: it depends on direction, falls as $1/r^2$ and is zero on the equatorial line, although the field there is not.

## Equipotential surfaces

*NCERT 2.6 · Figures 2.9–2.11 · Exercise Q2.3*

An **[[equipotential surface|equipotential-surface]]** joins points at the same potential. Moving a charge along it needs no work, because $\Delta V=0$. That has a direct consequence: the field can have no component along the surface, so **the field is always perpendicular to an equipotential surface**.

```ng-figure
id: ch02-equipotentials
title: Equipotential surfaces
svg:
<svg viewBox="0 0 380 178" role="img" aria-label="Equipotential surfaces for a point charge and for a uniform field" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="85" cy="85" r="20" stroke-dasharray="4 3"/><circle class="u" cx="85" cy="85" r="36" stroke-dasharray="4 3"/><circle class="u" cx="85" cy="85" r="58" stroke-dasharray="4 3"/><path d="M95.2,89.2L155.2,114.1"/><path d="M155.2,114.1L150.2,114.2L151.8,110.5Z" fill="currentColor" stroke="none"/><path d="M89.2,95.2L114.1,155.2"/><path d="M114.1,155.2L110.5,151.8L114.2,150.2Z" fill="currentColor" stroke="none"/><path d="M80.8,95.2L55.9,155.2"/><path d="M55.9,155.2L55.8,150.2L59.5,151.8Z" fill="currentColor" stroke="none"/><path d="M74.8,89.2L14.8,114.1"/><path d="M14.8,114.1L18.2,110.5L19.8,114.2Z" fill="currentColor" stroke="none"/><path d="M74.8,80.8L14.8,55.9"/><path d="M14.8,55.9L19.8,55.8L18.2,59.5Z" fill="currentColor" stroke="none"/><path d="M80.8,74.8L55.9,14.8"/><path d="M55.9,14.8L59.5,18.2L55.8,19.8Z" fill="currentColor" stroke="none"/><path d="M89.2,74.8L114.1,14.8"/><path d="M114.1,14.8L114.2,19.8L110.5,18.2Z" fill="currentColor" stroke="none"/><path d="M95.2,80.8L155.2,55.9"/><path d="M155.2,55.9L151.8,59.5L150.2,55.8Z" fill="currentColor" stroke="none"/><circle cx="85" cy="85" r="9"/><path d="M81,85L89,85"/><path d="M85,81L85,89"/><path class="u" d="M222,40L368,40" stroke-dasharray="4 3"/><path class="u" d="M222,70L368,70" stroke-dasharray="4 3"/><path class="u" d="M222,100L368,100" stroke-dasharray="4 3"/><path class="u" d="M222,130L368,130" stroke-dasharray="4 3"/><path d="M240,152L240,22"/><path d="M240,22L242,26.6L238,26.6Z" fill="currentColor" stroke="none"/><path d="M275,152L275,22"/><path d="M275,22L277,26.6L273,26.6Z" fill="currentColor" stroke="none"/><path d="M310,152L310,22"/><path d="M310,22L312,26.6L308,26.6Z" fill="currentColor" stroke="none"/><path d="M345,152L345,22"/><path d="M345,22L347,26.6L343,26.6Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="92" y="172" font-size="11">point charge: concentric spheres</text><text x="372" y="22" text-anchor="end" font-style="italic">E</text><text x="292" y="172" font-size="11">uniform field: equal spacing</text></g></svg>
caption: Dashed = equipotential surfaces, solid arrows = field lines. The field is always perpendicular to the equipotentials and points towards lower potential.
part: 85, 85 | Point charge | Its equipotentials are concentric spheres.
part: 121, 85 | Equipotential sphere | V = kq/r is the same everywhere on it.
part: 300, 70 | Equipotential plane | Perpendicular to the uniform field.
part: 345, 30 | Field line | Points from higher to lower potential.
```

For a point charge $V=kQ/r$ depends only on $r$, so the equipotentials are concentric spheres. For a uniform field they are equally spaced planes perpendicular to the field. Where equipotentials (drawn for equal steps of $V$) crowd together, the field is strong.

Two equipotential surfaces can never cross: at the crossing point there would be two different normals, so two directions of field.

```ng-figure
id: ch02-equipotential-pairs
title: Equipotentials of two charges
svg:
<svg viewBox="0 0 340 384" role="img" aria-label="Equipotential surfaces of a dipole and of two equal positive charges" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M135.5,82.0L135.4,84.3L135.0,86.5L134.3,88.7L133.3,90.8L132.0,92.8L130.6,94.6L128.9,96.1L127.0,97.5L124.9,98.6L122.7,99.4L120.4,100.0L118.0,100.2L115.6,100.1L113.3,99.7L111.0,99.0L108.8,98.0L106.7,96.7L104.9,95.1L103.3,93.3L101.9,91.3L100.8,89.1L100.0,86.8L99.5,84.4L99.3,82.0L99.5,79.6L100.0,77.2L100.8,74.9L101.9,72.7L103.3,70.7L104.9,68.9L106.7,67.3L108.8,66.0L111.0,65.0L113.3,64.3L115.6,63.9L118.0,63.8L120.4,64.0L122.7,64.6L124.9,65.4L127.0,66.5L128.9,67.9L130.6,69.4L132.0,71.2L133.3,73.2L134.3,75.3L135.0,77.5L135.4,79.7Z" class="u" stroke-dasharray="4 3"/><path d="M240.7,82.0L240.5,84.4L240.0,86.8L239.2,89.1L238.1,91.3L236.7,93.3L235.1,95.1L233.3,96.7L231.2,98.0L229.0,99.0L226.7,99.7L224.4,100.1L222.0,100.2L219.6,100.0L217.3,99.4L215.1,98.6L213.0,97.5L211.1,96.1L209.4,94.6L208.0,92.8L206.7,90.8L205.7,88.7L205.0,86.5L204.6,84.3L204.5,82.0L204.6,79.7L205.0,77.5L205.7,75.3L206.7,73.2L208.0,71.2L209.4,69.4L211.1,67.9L213.0,66.5L215.1,65.4L217.3,64.6L219.6,64.0L222.0,63.8L224.4,63.9L226.7,64.3L229.0,65.0L231.2,66.0L233.3,67.3L235.1,68.9L236.7,70.7L238.1,72.7L239.2,74.9L240.0,77.2L240.5,79.6Z" class="u" stroke-dasharray="4 3"/><path d="M145.2,82.0L145.0,85.5L144.4,89.1L143.4,92.5L142.0,95.8L140.2,99.0L138.0,102.0L135.4,104.7L132.5,107.1L129.2,109.0L125.7,110.6L121.9,111.7L118.0,112.3L114.0,112.3L110.0,111.8L106.1,110.7L102.4,109.1L98.8,107.0L95.6,104.4L92.8,101.3L90.4,97.9L88.5,94.2L87.0,90.3L86.2,86.2L85.9,82.0L86.2,77.8L87.0,73.7L88.5,69.8L90.4,66.1L92.8,62.7L95.6,59.6L98.8,57.0L102.4,54.9L106.1,53.3L110.0,52.2L114.0,51.7L118.0,51.7L121.9,52.3L125.7,53.4L129.2,55.0L132.5,56.9L135.4,59.3L138.0,62.0L140.2,65.0L142.0,68.2L143.4,71.5L144.4,74.9L145.0,78.5Z" class="u" stroke-dasharray="4 3"/><path d="M254.1,82.0L253.8,86.2L253.0,90.3L251.5,94.2L249.6,97.9L247.2,101.3L244.4,104.4L241.2,107.0L237.6,109.1L233.9,110.7L230.0,111.8L226.0,112.3L222.0,112.3L218.1,111.7L214.3,110.6L210.8,109.0L207.5,107.1L204.6,104.7L202.0,102.0L199.8,99.0L198.0,95.8L196.6,92.5L195.6,89.1L195.0,85.5L194.8,82.0L195.0,78.5L195.6,74.9L196.6,71.5L198.0,68.2L199.8,65.0L202.0,62.0L204.6,59.3L207.5,56.9L210.8,55.0L214.3,53.4L218.1,52.3L222.0,51.7L226.0,51.7L230.0,52.2L233.9,53.3L237.6,54.9L241.2,57.0L244.4,59.6L247.2,62.7L249.6,66.1L251.5,69.8L253.0,73.7L253.8,77.8Z" class="u" stroke-dasharray="4 3"/><path d="M156.7,82.0L156.5,87.1L155.9,92.2L154.9,97.3L153.4,102.4L151.3,107.5L148.6,112.6L145.2,117.5L141.1,122.1L136.3,126.2L130.8,129.7L124.6,132.5L118.0,134.3L111.0,135.2L103.8,134.9L96.6,133.6L89.6,131.2L82.9,127.7L76.8,123.2L71.3,117.8L66.6,111.7L62.8,104.9L60.1,97.5L58.4,89.8L57.8,82.0L58.4,74.2L60.1,66.5L62.8,59.1L66.6,52.3L71.3,46.2L76.8,40.8L82.9,36.3L89.6,32.8L96.6,30.4L103.8,29.1L111.0,28.8L118.0,29.7L124.6,31.5L130.8,34.3L136.3,37.8L141.1,41.9L145.2,46.5L148.6,51.4L151.3,56.5L153.4,61.6L154.9,66.7L155.9,71.8L156.5,76.9Z" class="u" stroke-dasharray="4 3"/><path d="M282.2,82.0L281.6,89.8L279.9,97.5L277.2,104.9L273.4,111.7L268.7,117.8L263.2,123.2L257.1,127.7L250.4,131.2L243.4,133.6L236.2,134.9L229.0,135.2L222.0,134.3L215.4,132.5L209.2,129.7L203.7,126.2L198.9,122.1L194.8,117.5L191.4,112.6L188.7,107.5L186.6,102.4L185.1,97.3L184.1,92.2L183.5,87.1L183.3,82.0L183.5,76.9L184.1,71.8L185.1,66.7L186.6,61.6L188.7,56.5L191.4,51.4L194.8,46.5L198.9,41.9L203.7,37.8L209.2,34.3L215.4,31.5L222.0,29.7L229.0,28.8L236.2,29.1L243.4,30.4L250.4,32.8L257.1,36.3L263.2,40.8L268.7,46.2L273.4,52.3L277.2,59.1L279.9,66.5L281.6,74.2Z" class="u" stroke-dasharray="4 3"/><path d="M127.5,82.0L128.5,82.0L132.5,82.0L136.5,82.0L140.5,82.0L144.5,82.0L148.5,82.0L152.5,82.0L156.5,82.0L160.5,82.0L164.5,82.0L168.5,82.0L172.5,82.0L176.5,82.0L180.5,82.0L184.5,82.0L188.5,82.0L192.5,82.0L196.5,82.0L200.5,82.0L204.5,82.0L208.5,82.0L212.5,82.0" stroke-width="1.2"/><path d="M168.5,82.0L162.1,79.1L162.1,84.9Z" fill="currentColor" stroke="none"/><path d="M125.1,88.4L125.8,89.0L128.8,91.7L131.9,94.2L135.0,96.8L138.1,99.2L141.4,101.6L144.7,103.7L148.2,105.8L151.8,107.5L155.5,109.1L159.3,110.3L163.1,111.2L167.1,111.7L171.1,111.9L175.1,111.6L179.0,111.0L182.9,110.0L186.7,108.6L190.3,107.0L193.9,105.1L197.3,103.0L200.5,100.7L203.7,98.3L206.8,95.8L209.9,93.2L212.9,90.5" stroke-width="1.2"/><path d="M167.1,111.7L161.2,108.1L160.4,113.7Z" fill="currentColor" stroke="none"/><path d="M125.1,75.6L125.8,75.0L128.8,72.3L131.9,69.8L135.0,67.2L138.1,64.8L141.4,62.4L144.7,60.3L148.2,58.2L151.8,56.5L155.5,54.9L159.3,53.7L163.1,52.8L167.1,52.3L171.1,52.1L175.1,52.4L179.0,53.0L182.9,54.0L186.7,55.4L190.3,57.0L193.9,58.9L197.3,61.0L200.5,63.3L203.7,65.7L206.8,68.2L209.9,70.8L212.9,73.5" stroke-width="1.2"/><path d="M167.1,52.3L160.4,50.3L161.2,55.9Z" fill="currentColor" stroke="none"/><path d="M119.0,91.4L119.1,92.4L119.6,96.4L120.1,100.4L120.7,104.3L121.5,108.3L122.3,112.2L123.2,116.1L124.3,119.9L125.6,123.7L127.0,127.5L128.5,131.1L130.3,134.7L132.3,138.2L134.5,141.5L136.9,144.7L139.5,147.8L142.3,150.6L145.4,153.2L148.6,155.5L152.1,157.5" stroke-width="1.2"/><path d="M127.0,127.5L127.4,120.5L122.0,122.5Z" fill="currentColor" stroke="none"/><path d="M119.0,72.6L119.1,71.6L119.6,67.6L120.1,63.6L120.7,59.7L121.5,55.7L122.3,51.8L123.2,47.9L124.3,44.1L125.6,40.3L127.0,36.5L128.5,32.9L130.3,29.3L132.3,25.8L134.5,22.5L136.9,19.3L139.5,16.2L142.3,13.4L145.4,10.8L148.6,8.5L152.1,6.5" stroke-width="1.2"/><path d="M127.0,36.5L122.0,41.5L127.4,43.5Z" fill="currentColor" stroke="none"/><path d="M111.9,89.3L111.3,90.0L108.7,93.1L106.2,96.2L103.7,99.4L101.3,102.5L98.9,105.7L96.5,109.0L94.2,112.2L91.9,115.5L89.7,118.8L87.5,122.2L85.4,125.6L83.3,129.0L81.3,132.5L79.3,136.0L77.5,139.5L75.6,143.0L73.9,146.6L72.2,150.3L70.5,153.9L69.0,157.6" stroke-width="1.2"/><path d="M87.5,122.2L93.4,118.4L88.6,115.3Z" fill="currentColor" stroke="none"/><path d="M111.9,74.7L111.3,74.0L108.7,70.9L106.2,67.8L103.7,64.6L101.3,61.5L98.9,58.3L96.5,55.0L94.2,51.8L91.9,48.5L89.7,45.2L87.5,41.8L85.4,38.4L83.3,35.0L81.3,31.5L79.3,28.0L77.5,24.5L75.6,21.0L73.9,17.4L72.2,13.7L70.5,10.1L69.0,6.4" stroke-width="1.2"/><path d="M87.5,41.8L88.6,48.7L93.4,45.6Z" fill="currentColor" stroke="none"/><path d="M108.5,82.0L107.5,82.0L103.5,82.0L99.5,82.0L95.5,82.0L91.5,82.0L87.5,82.0L83.5,82.0L79.5,82.0L75.5,82.0L71.5,82.0L67.5,82.0L63.5,82.0L59.5,82.0L55.5,82.0L51.5,82.0L47.5,82.0L43.5,82.0L39.5,82.0L35.5,82.0L31.5,82.0L27.5,82.0L23.5,82.0L19.5,82.0L15.5,82.0L11.5,82.0" stroke-width="1.2"/><path d="M59.5,82.0L65.9,84.9L65.9,79.1Z" fill="currentColor" stroke="none"/><path d="M170,6V158" class="u" stroke-dasharray="4 3" stroke-width="2.4"/><path d="M143.0,270.0L142.8,273.3L142.0,276.4L140.9,279.5L139.3,282.3L137.4,284.8L135.1,287.1L132.6,289.0L129.9,290.6L127.0,291.8L124.1,292.6L121.0,293.1L118.0,293.1L115.0,292.8L112.1,292.1L109.3,291.0L106.7,289.6L104.2,287.9L102.1,285.9L100.2,283.7L98.6,281.2L97.3,278.6L96.4,275.8L95.8,272.9L95.6,270.0L95.8,267.1L96.4,264.2L97.3,261.4L98.6,258.8L100.2,256.3L102.1,254.1L104.2,252.1L106.7,250.4L109.3,249.0L112.1,247.9L115.0,247.2L118.0,246.9L121.0,246.9L124.1,247.4L127.0,248.2L129.9,249.4L132.6,251.0L135.1,252.9L137.4,255.2L139.3,257.7L140.9,260.5L142.0,263.6L142.8,266.7Z" class="u" stroke-dasharray="4 3"/><path d="M244.4,270.0L244.2,272.9L243.6,275.8L242.7,278.6L241.4,281.2L239.8,283.7L237.9,285.9L235.8,287.9L233.3,289.6L230.7,291.0L227.9,292.1L225.0,292.8L222.0,293.1L219.0,293.1L215.9,292.6L213.0,291.8L210.1,290.6L207.4,289.0L204.9,287.1L202.6,284.8L200.7,282.3L199.1,279.5L198.0,276.4L197.2,273.3L197.0,270.0L197.2,266.7L198.0,263.6L199.1,260.5L200.7,257.7L202.6,255.2L204.9,252.9L207.4,251.0L210.1,249.4L213.0,248.2L215.9,247.4L219.0,246.9L222.0,246.9L225.0,247.2L227.9,247.9L230.7,249.0L233.3,250.4L235.8,252.1L237.9,254.1L239.8,256.3L241.4,258.8L242.7,261.4L243.6,264.2L244.2,267.1Z" class="u" stroke-dasharray="4 3"/><path d="M262.3,270.0L261.2,279.6L258.0,288.7L252.8,296.9L245.9,303.8L237.6,309.0L228.4,312.4L218.9,314.0L209.6,313.9L201.0,312.7L193.6,310.8L187.4,309.0L182.2,307.5L177.7,306.4L173.8,305.8L170.0,305.6L166.2,305.8L162.3,306.4L157.8,307.5L152.6,309.0L146.4,310.8L139.0,312.7L130.4,313.9L121.1,314.0L111.6,312.4L102.4,309.0L94.1,303.8L87.2,296.9L82.0,288.7L78.8,279.6L77.7,270.0L78.8,260.4L82.0,251.3L87.2,243.1L94.1,236.2L102.4,231.0L111.6,227.6L121.1,226.0L130.4,226.1L139.0,227.3L146.4,229.2L152.6,231.0L157.8,232.5L162.3,233.6L166.2,234.2L170.0,234.4L173.8,234.2L177.7,233.6L182.2,232.5L187.4,231.0L193.6,229.2L201.0,227.3L209.6,226.1L218.9,226.0L228.4,227.6L237.6,231.0L245.9,236.2L252.8,243.1L258.0,251.3L261.2,260.4Z" class="u" stroke-dasharray="4 3"/><path d="M278.8,270.0L277.8,281.3L274.7,292.2L269.6,302.4L263.0,311.4L254.9,319.0L245.9,325.2L236.4,329.8L226.7,332.9L217.1,334.9L208.0,335.9L199.5,336.3L191.5,336.3L184.1,336.2L176.9,336.0L170.0,336.0L163.1,336.0L155.9,336.2L148.5,336.3L140.5,336.3L132.0,335.9L122.9,334.9L113.3,332.9L103.6,329.8L94.1,325.2L85.1,319.0L77.0,311.4L70.4,302.4L65.3,292.2L62.2,281.3L61.2,270.0L62.2,258.7L65.3,247.8L70.4,237.6L77.0,228.6L85.1,221.0L94.1,214.8L103.6,210.2L113.3,207.1L122.9,205.1L132.0,204.1L140.5,203.7L148.5,203.7L155.9,203.8L163.1,204.0L170.0,204.0L176.9,204.0L184.1,203.8L191.5,203.7L199.5,203.7L208.0,204.1L217.1,205.1L226.7,207.1L236.4,210.2L245.9,214.8L254.9,221.0L263.0,228.6L269.6,237.6L274.7,247.8L277.8,258.7Z" class="u" stroke-dasharray="4 3"/><path d="M122.8,278.2L123.2,279.1L125.2,282.6L127.1,286.1L128.9,289.7L130.6,293.3L132.1,297.0L133.6,300.7L134.8,304.5L135.8,308.4L136.7,312.3L137.4,316.2L137.9,320.2L138.2,324.2L138.4,328.2L138.5,332.2L138.4,336.2L138.2,340.2L138.0,344.2L137.7,348.2L137.3,352.2" stroke-width="1.2"/><path d="M138.5,332.2L141.2,325.8L135.5,325.8Z" fill="currentColor" stroke="none"/><path d="M122.8,261.8L123.2,260.9L125.2,257.4L127.1,253.9L128.9,250.3L130.6,246.7L132.1,243.0L133.6,239.3L134.8,235.5L135.8,231.6L136.7,227.7L137.4,223.8L137.9,219.8L138.2,215.8L138.4,211.8L138.5,207.8L138.4,203.8L138.2,199.8L138.0,195.8L137.7,191.8L137.3,187.8" stroke-width="1.2"/><path d="M138.5,207.8L135.5,214.2L141.2,214.2Z" fill="currentColor" stroke="none"/><path d="M113.2,278.2L112.7,279.1L110.7,282.5L108.6,286.0L106.5,289.4L104.4,292.7L102.2,296.1L99.9,299.4L97.7,302.7L95.3,305.9L93.0,309.2L90.6,312.4L88.1,315.5L85.7,318.7L83.2,321.8L80.6,324.9L78.1,328.0L75.5,331.0L72.9,334.1L70.3,337.1L67.6,340.1L64.9,343.0L62.3,346.0L59.5,349.0L56.8,351.9" stroke-width="1.2"/><path d="M72.9,334.1L79.2,331.1L74.9,327.3Z" fill="currentColor" stroke="none"/><path d="M113.2,261.8L112.7,260.9L110.7,257.5L108.6,254.0L106.5,250.6L104.4,247.3L102.2,243.9L99.9,240.6L97.7,237.3L95.3,234.1L93.0,230.8L90.6,227.6L88.1,224.5L85.7,221.3L83.2,218.2L80.6,215.1L78.1,212.0L75.5,209.0L72.9,205.9L70.3,202.9L67.6,199.9L64.9,197.0L62.3,194.0L59.5,191.0L56.8,188.1" stroke-width="1.2"/><path d="M72.9,205.9L74.9,212.7L79.2,208.9Z" fill="currentColor" stroke="none"/><path d="M108.5,270.0L107.5,270.0L103.5,270.0L99.5,270.0L95.5,270.0L91.5,270.0L87.5,270.0L83.5,270.0L79.5,270.0L75.5,270.0L71.5,270.0L67.5,270.0L63.5,270.0L59.5,270.0L55.5,270.0L51.5,270.0L47.5,270.0L43.5,270.0L39.5,270.0L35.5,270.0L31.5,270.0L27.5,270.0L23.5,270.0L19.5,270.0L15.5,270.0L11.5,270.0" stroke-width="1.2"/><path d="M39.5,270.0L45.9,272.9L45.9,267.1Z" fill="currentColor" stroke="none"/><path d="M226.8,278.2L227.3,279.1L229.3,282.5L231.4,286.0L233.5,289.4L235.6,292.7L237.8,296.1L240.1,299.4L242.3,302.7L244.7,305.9L247.0,309.2L249.4,312.4L251.9,315.5L254.3,318.7L256.8,321.8L259.4,324.9L261.9,328.0L264.5,331.0L267.1,334.1L269.7,337.1L272.4,340.1L275.1,343.0L277.7,346.0L280.5,349.0L283.2,351.9" stroke-width="1.2"/><path d="M267.1,334.1L265.1,327.3L260.8,331.1Z" fill="currentColor" stroke="none"/><path d="M226.8,261.8L227.3,260.9L229.3,257.5L231.4,254.0L233.5,250.6L235.6,247.3L237.8,243.9L240.1,240.6L242.3,237.3L244.7,234.1L247.0,230.8L249.4,227.6L251.9,224.5L254.3,221.3L256.8,218.2L259.4,215.1L261.9,212.0L264.5,209.0L267.1,205.9L269.7,202.9L272.4,199.9L275.1,197.0L277.7,194.0L280.5,191.0L283.2,188.1" stroke-width="1.2"/><path d="M267.1,205.9L260.8,208.9L265.1,212.7Z" fill="currentColor" stroke="none"/><path d="M217.2,278.2L216.8,279.1L214.8,282.6L212.9,286.1L211.1,289.7L209.4,293.3L207.9,297.0L206.4,300.7L205.2,304.5L204.2,308.4L203.3,312.3L202.6,316.2L202.1,320.2L201.8,324.2L201.6,328.2L201.5,332.2L201.6,336.2L201.8,340.2L202.0,344.2L202.3,348.2L202.7,352.2" stroke-width="1.2"/><path d="M201.5,332.2L204.5,325.8L198.8,325.8Z" fill="currentColor" stroke="none"/><path d="M217.2,261.8L216.8,260.9L214.8,257.4L212.9,253.9L211.1,250.3L209.4,246.7L207.9,243.0L206.4,239.3L205.2,235.5L204.2,231.6L203.3,227.7L202.6,223.8L202.1,219.8L201.8,215.8L201.6,211.8L201.5,207.8L201.6,203.8L201.8,199.8L202.0,195.8L202.3,191.8L202.7,187.8" stroke-width="1.2"/><path d="M201.5,207.8L198.8,214.2L204.5,214.2Z" fill="currentColor" stroke="none"/><path d="M231.5,270.0L232.5,270.0L236.5,270.0L240.5,270.0L244.5,270.0L248.5,270.0L252.5,270.0L256.5,270.0L260.5,270.0L264.5,270.0L268.5,270.0L272.5,270.0L276.5,270.0L280.5,270.0L284.5,270.0L288.5,270.0L292.5,270.0L296.5,270.0L300.5,270.0L304.5,270.0L308.5,270.0L312.5,270.0L316.5,270.0L320.5,270.0L324.5,270.0L328.5,270.0" stroke-width="1.2"/><path d="M300.5,270.0L294.1,267.1L294.1,272.9Z" fill="currentColor" stroke="none"/><circle cx="170" cy="270" r="3.4" fill="#E0B400" stroke="none"/><circle cx="118" cy="82" r="9" class="uf" fill-opacity="0.18"/><circle cx="118" cy="82" r="9"/><path d="M114,82H122"/><path d="M118,78V86"/><circle cx="222" cy="82" r="9" class="uf" fill-opacity="0.18"/><circle cx="222" cy="82" r="9"/><path d="M218,82H226"/><circle cx="118" cy="270" r="9" class="uf" fill-opacity="0.18"/><circle cx="118" cy="270" r="9"/><path d="M114,270H122"/><path d="M118,266V274"/><circle cx="222" cy="270" r="9" class="uf" fill-opacity="0.18"/><circle cx="222" cy="270" r="9"/><path d="M218,270H226"/><path d="M222,266V274"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="170" y="176">dipole: the middle plane is V = 0</text><text x="170" y="376">two equal positive charges</text></g></svg>
caption: Dashed = equipotentials, solid = field lines. Both drawings are computed, so the shapes are true.
part: 118, 82 | Close to one charge | The surfaces are nearly spheres around it.
part: 170, 22 | Middle plane of the dipole | V = 0 everywhere on it; E crosses it at right angles, from + to −.
part: 170, 270 | Midpoint of two equal charges | E = 0 here, but V is not zero.
part: 170, 206 | A shared surface | Far away, the pair looks like one charge 2q.
```

A **dipole** has a flat equipotential, the plane midway between the charges, where $V=0$. The field on that plane points straight across it, parallel to the line from $+q$ to $-q$. For **two equal positive charges** the surfaces are separate near each charge and merge into one farther out.

```ng-draw
id: draw-equipotentials
title: Draw equipotentials for a point charge and a uniform field
svg: ref: notes#ch02-equipotentials
time: 3
```

```ng-draw
id: draw-dipole-equipotentials
title: Draw equipotentials for a dipole and for two equal charges
svg: ref: notes#ch02-equipotential-pairs
time: 5
```

```ng-video
id: watch-equipotential
title: Equipotential surfaces (& why they are perpendicular to field) | Electric potential | Khan Academy
youtube: https://www.youtube.com/watch?v=KJSgRc9_zBs
channel: Khan Academy India - English
note: Then sketch the equipotentials of a single point charge and of a uniform field, with the field lines crossing them at right angles.
```

```ng-explain
id: why-field-perpendicular
prompt: In three lines, explain why the field meets an equipotential surface at right angles, and why two equipotentials can never cross.
lines: 3
```

**In one breath:** Equipotentials are surfaces of equal $V$; no work is done along them, the field meets them at right angles, and they never cross.

## Reading the field from the potential

*NCERT 2.6.1 · Figure 2.12*

Field and potential are two descriptions of the same thing. The field points in the direction in which the potential falls fastest, and its size is how fast it falls with distance.

:::formula Field from potential
$E=-\dfrac{dV}{dr}$ (the minus sign: $E$ points from high to low potential)

Uniform field between points $d$ apart: $E=\dfrac{V}{d}$
:::

:::skeleton Worked example: field from a potential
*The potential in a region is $V=4x^2$ volt. Find the field at $x=1$ m.*

$E=-\dfrac{dV}{dx}=-8x$ [½]

At $x=1$ m: $E=-8$ V m⁻¹, i.e. **8 V m⁻¹ along $-x$** [½]
:::

Here is why. Take two equipotentials a small distance $\delta l$ apart and carry a unit positive charge straight across, against the field. The work is $E\,\delta l$, and it equals the rise in potential. So the size of the field is the [[gradient]]: volts per metre, measured along the shortest way between the surfaces.

On a graph of $V$ against $x$, then, **the field is the slope with its sign reversed**. A steep line means a strong field. A flat line means no field, however high the potential is.

```ng-figure
id: ch02-v-x-graph
title: From a V–x graph to an E–x graph
svg:
<svg viewBox="0 0 352 282" role="img" aria-label="Graph of potential against distance and the graph of field below it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,110L318,110" /><path d="M318.0,110.0L312.5,107.6L312.5,112.4Z" fill="currentColor" stroke="none"/><path d="M50,120L50,14" /><path d="M50.0,14.0L47.6,19.5L52.4,19.5Z" fill="currentColor" stroke="none"/><path d="M50,205L318,205" /><path d="M318.0,205.0L312.5,202.6L312.5,207.4Z" fill="currentColor" stroke="none"/><path d="M50,262L50,150" /><path d="M50.0,150.0L47.6,155.5L52.4,155.5Z" fill="currentColor" stroke="none"/><path d="M106,38V262" stroke-width="1" stroke-dasharray="2 4" opacity="0.6"/><path d="M190,38V262" stroke-width="1" stroke-dasharray="2 4" opacity="0.6"/><path d="M302,110V262" stroke-width="1" stroke-dasharray="2 4" opacity="0.6"/><path d="M50.0,110.0L106.0,38.0L190.0,38.0L302.0,110.0" class="u" stroke-width="2.6"/><path d="M50.0,255.0L106.0,255.0" stroke="#E0B400" stroke-width="3.4"/><path d="M106.0,205.0L190.0,205.0" stroke="#E0B400" stroke-width="3.4"/><path d="M190.0,180.0L302.0,180.0" stroke="#E0B400" stroke-width="3.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="56" y="22" text-anchor="start">V (volt)</text><text x="56" y="160" text-anchor="start">E (V/cm)</text><text x="42" y="43" text-anchor="end">20</text><text x="42" y="114" text-anchor="end">0</text><text x="42" y="209" text-anchor="end">0</text><text x="42" y="184" text-anchor="end">+5</text><text x="42" y="259" text-anchor="end">−10</text><text x="106" y="278">2</text><text x="190" y="278">5</text><text x="302" y="278">9</text><text x="348" y="221" text-anchor="end">x (cm)</text><text x="348" y="126" text-anchor="end">x (cm)</text><text x="78" y="248">−10</text><text x="148" y="196">0</text><text x="246" y="172">+5</text></g></svg>
caption: Top: potential. Bottom: the field, which is minus the slope of the graph above it.
part: 78, 74 | V rises: 20 V in 2 cm | Slope +10 V/cm, so E = −10 V/cm: it points towards −x.
part: 148, 38 | V is flat | Slope zero, so E = 0, although V is 20 V.
part: 218, 74 | V falls: 20 V in 4 cm | Slope −5 V/cm, so E = +5 V/cm = 500 V/m.
```

```ng-video
id: watch-field-potential
title: Relation between electric field & potential | Electrostatic potential & capacitance | Khan Academy
youtube: https://www.youtube.com/watch?v=xwaPxhmocdQ
channel: Khan Academy India - English
note: Then sketch any V–x graph with three straight pieces and draw the E–x graph under it.
```

```ng-numerical
id: field-from-slope
title: Field from two readings of the potential
question: Along the x-axis the potential falls evenly from {{V1}} V to {{V2}} V over a distance of {{s}} cm. Find the electric field there.
var: V1 | 40 | 90 | 10
var: V2 | 0 | 30 | 10
var: s | 2 | 10 | 2
answer: (V1-V2)*100/s
unit: V/m
step: Slope $=\dfrac{\Delta V}{\Delta x}=\dfrac{ {{V2}}-{{V1}} }{ {{s/100}} }$ V m⁻¹, which is negative
step: $E=-$slope $=$ **{{(V1-V2)*100/s}} V m⁻¹**, towards $+x$ (the way $V$ falls)
```

**In one breath:** $E=-dV/dr$: the field points the way the potential falls fastest, and its size is the slope. Flat potential, no field; zero potential says nothing about the field.

## Potential energy of a system of charges

*NCERT 2.7 · Figures 2.13–2.15 · Example 2.4*

The work needed to assemble a group of charges from infinity is stored as their **[[potential energy|potential-energy]]**. Bring $q_1$ in first: no work, since there is no field yet. Then bring $q_2$ to distance $r_{12}$ from it: work $kq_1q_2/r_{12}$. For three or more, add one term for every pair. The order in which you bring them does not matter, because the force is conservative: the energy belongs to the arrangement, not to its history.

:::formula Potential energy of charges
Two charges: $U=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}}$ (positive for like charges, negative for unlike)

Many charges: $U=\dfrac{1}{4\pi\varepsilon_0}\sum_\text{all pairs}\dfrac{q_iq_j}{r_{ij}}$
:::

:::tip Counting pairs
Three charges have three pairs, four charges have six. Missing one pair is the most common slip in "energy of the system" questions.
:::

:::skeleton Worked example: four charges on a square
*Charges $+q,-q,+q,-q$ with $q=2$ µC sit in order at the corners of a square of side $d=10$ cm. Find the work done in putting them together.*

Four sides, unlike pairs: $-\dfrac{4kq^2}{d}$ [½]

Two diagonals, like pairs at $\sqrt2\,d$: $+\dfrac{2kq^2}{\sqrt2\,d}$ [½]

$W=U=-\dfrac{kq^2}{d}\left(4-\sqrt2\right)$ [½]

$\dfrac{kq^2}{d}=0.36$ J, so **$U=-0.93$ J** [½]

The minus sign says the field did the work: the group is bound, and you would need 0.93 J to pull it apart.
:::

```ng-numerical
id: pe-two-charges
title: Potential energy of two charges
question: Charges of $+{{q1}}\ \mu$C and $-{{q2}}\ \mu$C are {{r}} cm apart. Find the potential energy of the pair.
var: q1 | 1 | 9 | 1
var: q2 | 1 | 9 | 1
var: r | 10 | 60 | 10
answer: -9e9*q1*q2*1e-12/(r/100)
unit: J
step: $U=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r}=\dfrac{9\times10^9\times({{q1}}\times10^{-6})\times(-{{q2}}\times10^{-6})}{ {{r/100}} }$
step: $U=$ **{{-9e9*q1*q2*1e-12/(r/100)}} J** (negative: the pair attracts)
```

**In one breath:** The energy of a set of charges is $kq_iq_j/r_{ij}$ summed over every pair, with signs. A negative total means the group is bound and energy is needed to separate it.

## Charges and dipoles in an external field

*NCERT 2.8 · Figure 2.16 · Examples 2.5–2.6*

So far the charges made their own field. Now let the field come from something else, such as charged plates or a distant cloud, whose sources are fixed. We ask only for the energy of *our* charge in that **external** field. If the external potential at its position is $V$, the work to bring it there is $qV$.

:::formula Energy in an external field
One charge: $U=qV$

Two charges: $U=q_1V_1+q_2V_2+\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}}$
:::

The first two terms are each charge with the outside field; the last is the pair with each other. In $qV$, never count the potential of $q$ itself: at its own position that would be infinite.

An electron that crosses 1 V gains $1.6\times10^{-19}$ J. This is a handy unit for atoms, the **[[electron volt|electron-volt]]** (eV). Through 1 000 V it gains 1 keV, whatever the length of the path.

A dipole in a uniform external field has potential energy that depends on how it points. Turning it from $\theta_1$ to $\theta_2$ against the [[torque]] $pE\sin\theta$ needs work $pE(\cos\theta_1-\cos\theta_2)$. Taking $U=0$ at $\theta=90^\circ$:

:::formula Dipole in a uniform field
$U=-\vec p\cdot\vec E=-pE\cos\theta$

Minimum $-pE$ at $\theta=0$ (stable); maximum $+pE$ at $\theta=180^\circ$ (unstable)
:::

The torque does the storing: $W=\int pE\sin\theta\,d\theta$ from $\theta_1$ to $\theta_2$. We choose $U=0$ at $90^\circ$ because there the two charges sit on the same equipotential, and their energies cancel.

:::tip Released, it swings
A dipole let go at an angle does not stop when it lines up. It swings past, like a pendulum, and settles along $\vec E$ only if something (collisions, friction) takes the energy away as heat.
:::

```ng-numerical
id: electron-through-volts
title: Speed of an electron from a voltage
question: An electron starts from rest and is accelerated through {{V}} V. Find its speed. ($e=1.6\times10^{-19}$ C, $m=9.1\times10^{-31}$ kg)
var: V | 100 | 1000 | 100
answer: sqrt(2*1.6*V/9.1)
unit: × 10⁶ m/s
dp: 2
step: Energy gained $=eV={{V}}$ eV $={{1.6*V}}\times10^{-19}$ J
step: $\tfrac12mv^2=eV$, so $v=\sqrt{\dfrac{2eV}{m}}$
step: $v=$ **{{sqrt(2*1.6*V/9.1):2}} × 10⁶ m s⁻¹**
```

```ng-explain
id: three-terms-of-energy
prompt: Two charges sit in an external field. In three lines, say what each of the three terms in their total energy stands for.
lines: 3
```

**In one breath:** In an external field one charge has $U=qV$; two charges have $q_1V_1+q_2V_2$ plus their own pair term. A dipole has $U=-pE\cos\theta$, lowest when it lines up with the field.

## Conductors in electrostatics

*NCERT 2.9 · Figures 2.17–2.19 · Example 2.7 · Exercise Q2.4*

A metal is full of free [[electrons|electron]]. If any field existed inside it, they would move until it vanished. Once everything settles (electrostatic equilibrium), a [[conductor]] obeys a set of rules that are worth knowing word for word:

- The field **inside** the conductor is zero.
- Just outside, the field is **perpendicular** to the surface; a sideways part would make charges slide along it. Its size is $\sigma/\varepsilon_0$.
- Any excess charge sits on the **outer surface**. A Gaussian surface drawn anywhere inside has no field on it, so no flux, so no net charge in it.
- The whole conductor, inside and surface, is at **one potential**.
- [[Surface charge density|surface-charge-density]] is greatest where the surface curves most sharply, which is why charge leaks from sharp points (the principle of the lightning conductor).

```ng-figure
id: ch02-conductor
title: A charged conductor at rest
svg:
<svg viewBox="0 0 340 192" role="img" aria-label="Charged conductor with a cavity: field normal to the surface, charge crowded at the sharp end" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,95C60,40 130,28 185,48C225,62 255,78 292,95C255,112 225,130 185,146C130,164 60,150 60,95Z" class="uf" fill-opacity="0.12"/><path d="M60,95C60,40 130,28 185,48C225,62 255,78 292,95C255,112 225,130 185,146C130,164 60,150 60,95Z" class="u" stroke-width="2.2"/><ellipse cx="130" cy="97" rx="46" ry="29" stroke-dasharray="4 3"/><path d="M60,95L30,95" /><path d="M30.0,95.0L35.5,97.4L35.5,92.6Z" fill="currentColor" stroke="none"/><path d="M78,56L57.1919,37.2643" /><path d="M57.2,37.3L59.6,42.7L62.9,39.1Z" fill="currentColor" stroke="none"/><path d="M78,136L56.5508,153.998" /><path d="M56.6,154.0L62.3,152.4L59.2,148.6Z" fill="currentColor" stroke="none"/><path d="M127,38L125.639,12.0356" /><path d="M125.6,12.0L123.5,17.6L128.4,17.4Z" fill="currentColor" stroke="none"/><path d="M127,155L125.639,180.964" /><path d="M125.6,181.0L128.4,175.6L123.5,175.4Z" fill="currentColor" stroke="none"/><path d="M292,95L328,95" /><path d="M328.0,95.0L322.5,92.6L322.5,97.4Z" fill="currentColor" stroke="none"/><path d="M272,85L287.962,54.9798" /><path d="M288.0,55.0L283.2,58.7L287.6,61.0Z" fill="currentColor" stroke="none"/><path d="M272,105L287.962,135.02" /><path d="M288.0,135.0L287.6,129.0L283.2,131.3Z" fill="currentColor" stroke="none"/><path d="M69,84H75M72,81V87" stroke-width="1.3"/><path d="M73,112H79M76,109V115" stroke-width="1.3"/><path d="M95,56H101M98,53V59" stroke-width="1.3"/><path d="M97,140H103M100,137V143" stroke-width="1.3"/><path d="M147,51H153M150,48V54" stroke-width="1.3"/><path d="M149,150H155M152,147V153" stroke-width="1.3"/><path d="M197,68H203M200,65V71" stroke-width="1.3"/><path d="M197,126H203M200,123V129" stroke-width="1.3"/><path d="M229,73H235M232,70V76" stroke-width="1.3"/><path d="M229,118H235M232,115V121" stroke-width="1.3"/><path d="M247,81H253M250,78V84" stroke-width="1.3"/><path d="M247,110H253M250,107V113" stroke-width="1.3"/><path d="M261,88H267M264,85V91" stroke-width="1.3"/><path d="M261,103H267M264,100V106" stroke-width="1.3"/><path d="M273,95H279M276,92V98" stroke-width="1.3"/><g transform="translate(188,49) rotate(20)"><rect x="-13" y="-11" width="26" height="22" stroke="#E0B400" stroke-width="2.2"/></g><path d="M192,38L203,8" stroke="#E0B400" stroke-width="2.4"/><path d="M203.0,8.0L197.4,13.7L203.5,16.0Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="130" y="101">E = 0</text><text x="196" y="101">E = 0</text><text x="215" y="16" text-anchor="start">E = σ/ε₀</text><text x="222" y="40" text-anchor="start" font-size="12">pillbox</text></g></svg>
caption: Field lines leave at right angles, charge crowds at the sharp end, and the metal and its empty cavity have no field.
part: 97, 77 | Empty cavity | E = 0: the metal shields it.
part: 284, 95 | Sharp end | Charge and field are greatest here, so charge leaks first.
part: 188, 49 | Pillbox | Flux leaves only through its top: E × area = σ × area/ε₀.
part: 127, 20 | Field line | Meets the surface at 90°.
```

The size $E=\sigma/\varepsilon_0$ comes from the small gold **pillbox**. No field crosses its base inside the metal, and none crosses its curved side. Only the top counts, so $E\,\delta S=\sigma\,\delta S/\varepsilon_0$.

Why sharp ends? Join a small and a large metal sphere by a wire. They share one potential $V=kQ/R$, and at each surface $E=V/R$. The smaller the radius, the stronger the field.

A hollow conductor shields its cavity: whatever charges sit outside, the field inside an empty cavity is zero. This is **[[electrostatic shielding|electrostatic-shielding]]**, and it is why the inside of a car is a safe place in a thunderstorm.

:::tip Shielding works one way
A hollow conductor protects its inside from charges outside. It does not hide a charge placed *inside* the cavity: that charge induces an equal charge on the outer surface, and its field is felt outside.
:::

Cross the surface of a charged shell and the field jumps from 0 to $\sigma/\varepsilon_0$. The potential does not jump: it is **continuous**, because a jump would need an infinite field.

```ng-figure
id: ch02-shell-graphs
title: E and V for a charged shell
svg:
<svg viewBox="0 0 400 145" role="img" aria-label="E and V against distance for a charged spherical shell" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,125L190,125"/><path d="M190,125L185.4,127L185.4,123Z" fill="currentColor" stroke="none"/><path d="M30,125L30,17"/><path d="M30,17L32,21.6L28,21.6Z" fill="currentColor" stroke="none"/><path class="u" d="M30,125L80,125" stroke-width="2.4"/><path d="M80,125L80,35" stroke-dasharray="4 3"/><path class="u" d="M80,35L84.2,48.3L88.3,58.9L92.5,67.4L96.7,74.4L100.8,80.2L105,85L109.2,89.1L113.3,92.6L117.5,95.6L121.7,98.2L125.8,100.5L130,102.5L134.2,104.3L138.3,105.8L142.5,107.2L146.7,108.5L150.8,109.6L155,110.6L159.2,111.5L163.3,112.3L167.5,113.1L171.7,113.8L175.8,114.4L180,115" stroke-width="2"/><path d="M220,125L380,125"/><path d="M380,125L375.4,127L375.4,123Z" fill="currentColor" stroke="none"/><path d="M220,125L220,17"/><path d="M220,17L222,21.6L218,21.6Z" fill="currentColor" stroke="none"/><path class="u" d="M220,35L270,35" stroke-width="2"/><path d="M270,35L270,125" stroke-dasharray="4 3"/><path class="u" d="M270,35L274.2,41.9L278.3,47.9L282.5,53L286.7,57.5L290.8,61.5L295,65L299.2,68.2L303.3,71L307.5,73.6L311.7,75.9L315.8,78L320,80L324.2,81.8L328.3,83.5L332.5,85L336.7,86.4L340.8,87.8L345,89L349.2,90.2L353.3,91.2L357.5,92.3L361.7,93.2L365.8,94.1L370,95" stroke-width="2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="190" y="138" text-anchor="end" font-style="italic">r</text><text x="26" y="21" text-anchor="end" font-style="italic">E</text><text x="80" y="138" font-style="italic">R</text><text x="130" y="53" text-anchor="start" font-size="14">E ∝ 1/r²</text><text x="380" y="138" text-anchor="end" font-style="italic">r</text><text x="216" y="21" text-anchor="end" font-style="italic">V</text><text x="270" y="138" font-style="italic">R</text><text x="278" y="27" text-anchor="start" font-size="14">← constant inside</text><text x="332" y="62" text-anchor="start" font-size="14">V ∝ 1/r</text></g></svg>
caption: Charged shell (or any charged conductor) of radius R: E is zero inside and jumps at the surface; V is constant inside and equals its surface value.
part: 55, 125 | E inside | Zero everywhere inside the shell.
part: 80, 35 | E at the surface | Largest value, kq/R².
part: 245, 35 | V inside | Constant, equal to the surface value kq/R.
part: 357, 92 | V outside | Falls as 1/r.
```

```ng-video
id: watch-charge-on-surface
title: Why charges reside on surface of conductors | Electrostatic potential & capacitance | Khan Academy
youtube: https://www.youtube.com/watch?v=OpPJoyK8tKw
channel: Khan Academy India - English
note: Write the argument in three lines on paper: field inside is zero, so Gauss's law gives zero charge inside, so the charge sits on the surface.
```

```ng-numerical
id: sphere-centre-potential
title: Potential at the centre of a charged metal sphere
question: A metal sphere of radius {{R}} cm carries a charge of {{Q}} nC. Find the potential at its centre.
var: Q | 1 | 10 | 1
var: R | 5 | 20 | 5
answer: 900*Q/R
unit: V
dp: 0
tol: 2
step: Inside a conductor $E=0$, so $V$ at the centre equals $V$ at the surface.
step: $V=\dfrac{kQ}{R}=\dfrac{9\times10^9\times{{Q}}\times10^{-9}}{ {{R}}\times10^{-2} }$
step: $V=$ **{{900*Q/R:0}} V** (the same as on the surface)
```

```ng-fill
id: conductors-around-you
title: Four things you have seen, explained
cols: What you see | The reason
row: Aircraft tyres conduct a little | [[Friction charge leaks to the ground, so no spark near fuel]]
row: A petrol tanker trails a chain | [[The same: the chain earths the charge]]
row: A bird sits safely on a live wire | [[Both feet are at nearly the same potential, so almost no current flows]]
row: A person on the ground touches that wire | [[Wire and ground differ by thousands of volts, so current flows]]
```

**In one breath:** In equilibrium a conductor has zero field and constant potential inside, all excess charge on the outer surface, and a field just outside that is normal to the surface; a hollow conductor shields its cavity.

## Dielectrics and polarisation

*NCERT 2.10 · Figures 2.20–2.23*

[[Insulators|insulator]] have no free electrons, but their charges can still shift a little. In a **non-polar** [[molecule]] (O₂, H₂, CO₂) the positive and negative centres coincide; an external field pulls them apart slightly and creates an induced dipole. A **polar** molecule (H₂O, HCl, NH₃) already has a dipole moment, but the molecules point every which way; a field lines them up partly.

In a polar substance there is a contest. The field tries to line the molecules up; heat keeps knocking them about. For a water molecule in a strong field of $10^6$ V m⁻¹, the energy of lining up is only about a thousandth of the energy of its jostling at room temperature. So the line-up is slight, but with over $10^{22}$ molecules in every gram it adds up.

Either way the material becomes **[[polarised|polarisation]]**: it acquires a dipole moment per unit volume, $\vec P$. The result is a thin layer of bound charge on each face of the slab, opposite in sign to the charges producing the field. That bound charge sets up a field opposing the applied one, so the field inside the [[dielectric]] is reduced.

```ng-figure
id: ch02-conductor-dielectric
title: Conductor and dielectric in the same field
svg:
<svg viewBox="0 0 332 166" role="img" aria-label="A conductor slab and a dielectric slab in the same external field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6,30L44,30" /><path d="M44.0,30.0L38.5,27.6L38.5,32.4Z" fill="currentColor" stroke="none"/><path d="M114,30L152,30" /><path d="M152.0,30.0L146.5,27.6L146.5,32.4Z" fill="currentColor" stroke="none"/><path d="M6,52L44,52" /><path d="M44.0,52.0L38.5,49.6L38.5,54.4Z" fill="currentColor" stroke="none"/><path d="M114,52L152,52" /><path d="M152.0,52.0L146.5,49.6L146.5,54.4Z" fill="currentColor" stroke="none"/><path d="M6,74L44,74" /><path d="M44.0,74.0L38.5,71.6L38.5,76.4Z" fill="currentColor" stroke="none"/><path d="M114,74L152,74" /><path d="M152.0,74.0L146.5,71.6L146.5,76.4Z" fill="currentColor" stroke="none"/><path d="M6,96L44,96" /><path d="M44.0,96.0L38.5,93.6L38.5,98.4Z" fill="currentColor" stroke="none"/><path d="M114,96L152,96" /><path d="M152.0,96.0L146.5,93.6L146.5,98.4Z" fill="currentColor" stroke="none"/><path d="M6,118L44,118" /><path d="M44.0,118.0L38.5,115.6L38.5,120.4Z" fill="currentColor" stroke="none"/><path d="M114,118L152,118" /><path d="M152.0,118.0L146.5,115.6L146.5,120.4Z" fill="currentColor" stroke="none"/><rect x="48" y="18" width="62" height="112" class="uf" fill-opacity="0.1"/><rect x="48" y="18" width="62" height="112" class="u" stroke-width="2"/><path d="M52,30h7M99,30h7M102.5,26.5v7" stroke-width="1.6"/><path d="M52,52h7M99,52h7M102.5,48.5v7" stroke-width="1.6"/><path d="M52,74h7M99,74h7M102.5,70.5v7" stroke-width="1.6"/><path d="M52,96h7M99,96h7M102.5,92.5v7" stroke-width="1.6"/><path d="M52,118h7M99,118h7M102.5,114.5v7" stroke-width="1.6"/><path d="M180,30L218,30" /><path d="M218.0,30.0L212.5,27.6L212.5,32.4Z" fill="currentColor" stroke="none"/><path d="M288,30L326,30" /><path d="M326.0,30.0L320.5,27.6L320.5,32.4Z" fill="currentColor" stroke="none"/><path d="M180,52L218,52" /><path d="M218.0,52.0L212.5,49.6L212.5,54.4Z" fill="currentColor" stroke="none"/><path d="M288,52L326,52" /><path d="M326.0,52.0L320.5,49.6L320.5,54.4Z" fill="currentColor" stroke="none"/><path d="M180,74L218,74" /><path d="M218.0,74.0L212.5,71.6L212.5,76.4Z" fill="currentColor" stroke="none"/><path d="M288,74L326,74" /><path d="M326.0,74.0L320.5,71.6L320.5,76.4Z" fill="currentColor" stroke="none"/><path d="M180,96L218,96" /><path d="M218.0,96.0L212.5,93.6L212.5,98.4Z" fill="currentColor" stroke="none"/><path d="M288,96L326,96" /><path d="M326.0,96.0L320.5,93.6L320.5,98.4Z" fill="currentColor" stroke="none"/><path d="M180,118L218,118" /><path d="M218.0,118.0L212.5,115.6L212.5,120.4Z" fill="currentColor" stroke="none"/><path d="M288,118L326,118" /><path d="M326.0,118.0L320.5,115.6L320.5,120.4Z" fill="currentColor" stroke="none"/><rect x="222" y="18" width="62" height="112" class="uf" fill-opacity="0.1"/><rect x="222" y="18" width="62" height="112" class="u" stroke-width="2"/><path d="M226,30h7M273,30h7M276.5,26.5v7" stroke-width="1.6"/><path d="M226,74h7M273,74h7M276.5,70.5v7" stroke-width="1.6"/><path d="M226,118h7M273,118h7M276.5,114.5v7" stroke-width="1.6"/><ellipse cx="239" cy="41" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="257" cy="41" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="239" cy="63" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="257" cy="63" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="239" cy="85" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="257" cy="85" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="239" cy="107" rx="8" ry="4.6" stroke-width="1"/><ellipse cx="257" cy="107" rx="8" ry="4.6" stroke-width="1"/><path d="M236,30L269,30" stroke="#E0B400" stroke-width="2"/><path d="M269.0,30.0L262.6,27.1L262.6,32.9Z" fill="#E0B400" stroke="none"/><path d="M236,74L269,74" stroke="#E0B400" stroke-width="2"/><path d="M269.0,74.0L262.6,71.1L262.6,76.9Z" fill="#E0B400" stroke="none"/><path d="M236,118L269,118" stroke="#E0B400" stroke-width="2"/><path d="M269.0,118.0L262.6,115.1L262.6,120.9Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="79" y="79">E = 0</text><text x="79" y="152">conductor</text><text x="253" y="152">dielectric</text><text x="24" y="14" font-style="italic">E₀</text><text x="198" y="14" font-style="italic">E₀</text></g></svg>
caption: In metal, free charge moves until the field inside is gone. In a dielectric the charge is bound, so the field inside (gold) is only reduced.
part: 52, 52 | Free charge on the metal | It moves until E inside is exactly zero.
part: 258, 107 | Molecular dipoles | They turn or stretch; no charge travels.
part: 277, 30 | Bound charge | Left over on the faces; inside, neighbours cancel.
```

:::formula Field in a dielectric
$E=\dfrac{E_0}{K}$, where $K$ ([[dielectric constant|dielectric-constant]]) $=\dfrac{\varepsilon}{\varepsilon_0}>1$

Polarisation $\vec P=\chi_e\varepsilon_0\vec E$, with $K=1+\chi_e$
:::

```ng-compare
id: polar-vs-nonpolar
title: Polar vs non-polar molecules
cols: Polar | Non-polar
row: Centres of + and − charge | do not coincide | coincide
row: Permanent dipole moment | yes | no
row: In an external field | dipoles partly line up | dipoles are induced
row: Examples | $\ce{H2O}$, $\ce{HCl}$, $\ce{NH3}$ | $\ce{O2}$, $\ce{H2}$, $\ce{CO2}$
```

<aside class="side-note"><b>Side note:</b> Every living cell is wrapped in a capacitor. Its membrane is a fatty insulating layer about 5 nm thick between two salty, conducting solutions, which works out to roughly 1 µF for each square centimetre. A resting voltage of about 70 mV across 5 nm is a field of over 10<sup>7</sup> V/m, stronger than the field that makes lightning jump through air. Nerve signals are this capacitor charging and discharging.</aside>

```ng-video
id: watch-dielectrics
title: Dielectrics in capacitors | Circuits | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=rkntp3_cZl4
channel: khanacademymedicine
note: Then draw a slab between two charged plates, mark the bound charges on its faces and the weaker field inside, and write $E=E_0/K$ under it.
```

```ng-numerical
id: field-in-dielectric
title: How much a dielectric weakens the field
question: The field between two charged plates is {{E}} kV m⁻¹ in air. A slab of dielectric constant {{K}} now fills the gap (charge kept fixed). Find the field inside the slab.
var: E | 10 | 60 | 10
var: K | 2 | 8 | 1
answer: E/K
unit: kV/m
tol: 2
step: The bound charge on the slab's faces opposes the applied field: $E=\dfrac{E_0}{K}$
step: $E=\dfrac{ {{E}} }{ {{K}} }=$ **{{E/K:2}} kV m⁻¹**
```

**In one breath:** A field induces or aligns molecular dipoles in an insulator; the bound surface charge opposes the field and reduces it by the factor $K$.

## Capacitors and capacitance

*NCERT 2.11–2.12 · Figures 2.24–2.25 · Exercise Q2.8*

A **[[capacitor]]** is two conductors separated by an insulator. Connect it to a battery and charge $+Q$ collects on one plate, $-Q$ on the other, with a potential difference $V$ between them. Doubling the charge doubles the voltage, so their ratio is fixed by the capacitor's shape, size and insulator. That ratio is its **[[capacitance]]**. The total charge of the capacitor is zero; "the charge $Q$" means the charge on the positive plate.

:::formula Capacitance
$C=\dfrac{Q}{V}$; unit [[farad]], 1 F = 1 C V⁻¹ (practical units µF, nF, pF)
:::

The most important example is the **parallel-plate capacitor**: two plates of area $A$ a small distance $d$ apart. Between the plates each sheet contributes $\sigma/2\varepsilon_0$ in the same direction, so $E=\sigma/\varepsilon_0=Q/A\varepsilon_0$; outside, the two fields cancel. Then $V=Ed=Qd/A\varepsilon_0$, and dividing $Q$ by $V$ gives the capacitance.

:::formula Parallel-plate capacitor
$C_0=\dfrac{\varepsilon_0A}{d}$ (air or vacuum); filled with a dielectric: $C=KC_0=\dfrac{K\varepsilon_0A}{d}$
:::

The outside cancels and the inside adds because each plate's field points away from $+$ and towards $-$. Near the edges the lines bulge outwards ([[fringing|fringing-field]]); with $d$ much smaller than the plates we ignore it.

**How big is a farad?** With a 1 mm air gap, 1 F would need plates of $1.1\times10^{8}$ m²: a square about 11 km on each side. That is why real capacitors are marked in µF, nF and pF, and why makers use very thin films with a large $K$.

**How much charge can it hold?** Not as much as you like. Above a certain field the insulator breaks down and conducts, with a spark. That limit is its **[[dielectric strength|dielectric-strength]]**, about $3\times10^{6}$ V m⁻¹ for air: 3 kV across each millimetre. A large $C$ is useful because it stores the same charge at a lower voltage, and so with a weaker field.

```ng-video
id: watch-capacitance
title: Capacitors and capacitance | Circuits | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=u-jigaMJT10
channel: khanacademymedicine
note: Then derive $C=\varepsilon_0A/d$ on paper from $E=\sigma/\varepsilon_0$ and $V=Ed$ without looking.
```

```ng-numerical
id: parallel-plate-c
title: Capacitance of a parallel-plate capacitor
question: A parallel-plate capacitor has plates of area {{A}} cm² separated by {{d}} mm. Find its capacitance in air, and with a dielectric of $K={{K}}$ filling the gap.
var: A | 50 | 500 | 50
var: d | 1 | 5 | 1
var: K | 2 | 8 | 1
let: C0 = 8.854e-12*A*1e-4/(d*1e-3)
answer: K*C0*1e12
unit: pF
step: $C_0=\dfrac{\varepsilon_0A}{d}=\dfrac{8.854\times10^{-12}\times{{A}}\times10^{-4}}{ {{d}}\times10^{-3}}={{C0*1e12}}$ pF
step: With the dielectric: $C=KC_0={{K}}\times{{C0*1e12}}=$ **{{K*C0*1e12}} pF**
```

**In one breath:** Capacitance $C=Q/V$ depends only on geometry and the insulator, never on $Q$ or $V$; for parallel plates $C=\varepsilon_0A/d$.

## A dielectric inside the capacitor

*NCERT 2.13 · Example 2.8 · Exercise Q2.5, Q2.9*

Slide an insulating slab between the charged plates. Follow what happens, one stage at a time.

```ng-steps
id: slab-polarises
title: What a slab does to the field
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="A dielectric slab between charged plates becoming polarised" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M60,30V150M280,30V150" stroke-width="3.4"/><path d="M46,42h8M50,38v8M286,42h8"/><path d="M46,66h8M50,62v8M286,66h8"/><path d="M46,90h8M50,86v8M286,90h8"/><path d="M46,114h8M50,110v8M286,114h8"/><path d="M46,138h8M50,134v8M286,138h8"/></g><g data-step="2"><rect x="100" y="30" width="140" height="120" class="uf" fill-opacity="0.1"/><rect x="100" y="30" width="140" height="120" class="u"/></g><g data-step="3"><ellipse cx="138" cy="54" rx="12" ry="6.5"/><path d="M130,54h5M141,54h5M143.5,51.5v5" stroke-width="1.1"/><ellipse cx="170" cy="54" rx="12" ry="6.5"/><path d="M162,54h5M173,54h5M175.5,51.5v5" stroke-width="1.1"/><ellipse cx="202" cy="54" rx="12" ry="6.5"/><path d="M194,54h5M205,54h5M207.5,51.5v5" stroke-width="1.1"/><ellipse cx="138" cy="78" rx="12" ry="6.5"/><path d="M130,78h5M141,78h5M143.5,75.5v5" stroke-width="1.1"/><ellipse cx="170" cy="78" rx="12" ry="6.5"/><path d="M162,78h5M173,78h5M175.5,75.5v5" stroke-width="1.1"/><ellipse cx="202" cy="78" rx="12" ry="6.5"/><path d="M194,78h5M205,78h5M207.5,75.5v5" stroke-width="1.1"/><ellipse cx="138" cy="102" rx="12" ry="6.5"/><path d="M130,102h5M141,102h5M143.5,99.5v5" stroke-width="1.1"/><ellipse cx="170" cy="102" rx="12" ry="6.5"/><path d="M162,102h5M173,102h5M175.5,99.5v5" stroke-width="1.1"/><ellipse cx="202" cy="102" rx="12" ry="6.5"/><path d="M194,102h5M205,102h5M207.5,99.5v5" stroke-width="1.1"/><ellipse cx="138" cy="126" rx="12" ry="6.5"/><path d="M130,126h5M141,126h5M143.5,123.5v5" stroke-width="1.1"/><ellipse cx="170" cy="126" rx="12" ry="6.5"/><path d="M162,126h5M173,126h5M175.5,123.5v5" stroke-width="1.1"/><ellipse cx="202" cy="126" rx="12" ry="6.5"/><path d="M194,126h5M205,126h5M207.5,123.5v5" stroke-width="1.1"/></g><g data-step="4"><path d="M104,42h8M228,42h8M232,38v8" stroke="#E0B400" stroke-width="2.4"/><path d="M104,66h8M228,66h8M232,62v8" stroke="#E0B400" stroke-width="2.4"/><path d="M104,90h8M228,90h8M232,86v8" stroke="#E0B400" stroke-width="2.4"/><path d="M104,114h8M228,114h8M232,110v8" stroke="#E0B400" stroke-width="2.4"/><path d="M104,138h8M228,138h8M232,134v8" stroke="#E0B400" stroke-width="2.4"/></g><g data-step="5"><path d="M66,162L94,162" /><path d="M94.0,162.0L88.5,159.6L88.5,164.4Z" fill="currentColor" stroke="none"/><path d="M246,162L274,162" /><path d="M274.0,162.0L268.5,159.6L268.5,164.4Z" fill="currentColor" stroke="none"/><path d="M148,162L192,162" stroke="#E0B400" stroke-width="2.4"/><path d="M192.0,162.0L184.7,158.7L184.7,165.3Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="80" y="180">E₀</text><text x="260" y="180">E₀</text><text x="170" y="180">E₀/K</text></g></g><g fill="currentColor" stroke="none" text-anchor="middle"><text x="60" y="20">+Q</text><text x="280" y="20">−Q</text></g></svg>
step: **Charged plates**, with a field $E_0=\sigma/\varepsilon_0$ from + to −.
step: **The slab goes in.** It has no free charge to move.
step: **Its molecules turn or stretch** along the field. Inside, each + sits beside a −, so they cancel.
step: **Bound charge is left on the faces:** − facing the + plate, + facing the − plate.
step: **The bound charge pushes back**, so the field in the slab is only $E_0/K$. The voltage falls and $C=Q/V$ rises.
```

If the bound charge density is $\sigma_p$, the field in the slab is $(\sigma-\sigma_p)/\varepsilon_0$, and this equals $\sigma/K\varepsilon_0$. So $\sigma_p=\sigma\left(1-\tfrac1K\right)$: always less than $\sigma$. The product $K\varepsilon_0=\varepsilon$ is the **[[permittivity]]** of the material.

:::formula Capacitor with a slab
Slab of thickness $t$ ($t<d$): $C=\dfrac{\varepsilon_0A}{d-t\left(1-\frac1K\right)}$ · metal slab: $C=\dfrac{\varepsilon_0A}{d-t}$
:::

The slab formula comes from adding the voltages across the air gap and the slab, as the skeleton below shows.

```ng-figure
id: ch02-slab
title: Capacitor with a dielectric slab
svg:
<svg viewBox="0 0 320 182" role="img" aria-label="Parallel-plate capacitor with a dielectric slab of thickness t" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="130" y="25" width="60" height="120" fill="#E0B400" fill-opacity="0.22" stroke="#E0B400"/><path d="M90,22L90,148" stroke-width="3"/><path d="M230,22L230,148" stroke-width="3"/><path d="M93,40L127,40"/><path d="M127,40L123.3,41.6L123.3,38.4Z" fill="currentColor" stroke="none"/><path d="M193,40L227,40"/><path d="M227,40L223.3,41.6L223.3,38.4Z" fill="currentColor" stroke="none"/><path d="M93,62L127,62"/><path d="M127,62L123.3,63.6L123.3,60.4Z" fill="currentColor" stroke="none"/><path d="M193,62L227,62"/><path d="M227,62L223.3,63.6L223.3,60.4Z" fill="currentColor" stroke="none"/><path d="M93,85L127,85"/><path d="M127,85L123.3,86.6L123.3,83.4Z" fill="currentColor" stroke="none"/><path d="M193,85L227,85"/><path d="M227,85L223.3,86.6L223.3,83.4Z" fill="currentColor" stroke="none"/><path d="M93,108L127,108"/><path d="M127,108L123.3,109.6L123.3,106.4Z" fill="currentColor" stroke="none"/><path d="M193,108L227,108"/><path d="M227,108L223.3,109.6L223.3,106.4Z" fill="currentColor" stroke="none"/><path d="M93,130L127,130"/><path d="M127,130L123.3,131.6L123.3,128.4Z" fill="currentColor" stroke="none"/><path d="M193,130L227,130"/><path d="M227,130L223.3,131.6L223.3,128.4Z" fill="currentColor" stroke="none"/><path d="M133,50L187,50" stroke-width="1"/><path d="M187,50L183.3,51.6L183.3,48.4Z" fill="currentColor" stroke="none"/><path d="M133,85L187,85" stroke-width="1"/><path d="M187,85L183.3,86.6L183.3,83.4Z" fill="currentColor" stroke="none"/><path d="M133,120L187,120" stroke-width="1"/><path d="M187,120L183.3,121.6L183.3,118.4Z" fill="currentColor" stroke="none"/><path d="M130,156L190,156"/><path d="M190,156L186.3,157.6L186.3,154.4Z" fill="currentColor" stroke="none"/><path d="M130,156L133.7,154.4L133.7,157.6Z" fill="currentColor" stroke="none"/><path d="M90,174L230,174"/><path d="M230,174L226.3,175.6L226.3,172.4Z" fill="currentColor" stroke="none"/><path d="M90,174L93.7,172.4L93.7,175.6Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="80" y="88" text-anchor="end">+Q</text><text x="240" y="88" text-anchor="start">−Q</text><text x="160" y="72" font-style="italic" font-weight="bold">K</text><text x="110" y="18" font-style="italic">E₀</text><text x="160" y="18" font-style="italic">E₀/K</text><text x="160" y="168" font-style="italic">t</text><text x="250" y="177" text-anchor="start" font-style="italic">d</text></g></svg>
caption: The slab is polarised, so the field inside it drops from E₀ to E₀/K. The air gaps still have E₀ = σ/ε₀.
part: 90, 30 | Positive plate +Q | Charge density σ = Q/A.
part: 230, 30 | Negative plate −Q | Equal and opposite charge.
part: 160, 100 | Dielectric slab, constant K | Field inside drops to E₀/K.
part: 110, 62 | Air gap | Field E₀ = σ/ε₀.
```

:::skeleton Answer skeleton: capacitor with a dielectric slab (3 marks)
In the air gaps $E_0=\dfrac{\sigma}{\varepsilon_0}=\dfrac{Q}{A\varepsilon_0}$ [½]; inside the slab $E=\dfrac{E_0}{K}$ [½]

$V=E_0(d-t)+\dfrac{E_0}{K}t=\dfrac{Q}{A\varepsilon_0}\left[d-t+\dfrac tK\right]$ [1]

$C=\dfrac QV=$ **$\dfrac{\varepsilon_0A}{d-t\left(1-\frac1K\right)}$** [1]

Check: $t=d$ gives $K\varepsilon_0A/d$, the fully filled capacitor.
:::

```ng-explain
id: metal-or-glass-slab
prompt: A metal sheet and a glass sheet of the same thickness are slid in turn into the same capacitor, without touching the plates. Which one raises the capacitance more, and why? Answer in three lines.
lines: 3
answer: The metal sheet. The field inside metal is zero, so the voltage across the sheet's thickness disappears; in glass the field is only reduced to $E_0/K$. The same charge at a lower voltage means a larger $C=Q/V$.
```

```ng-graph
id: slab-capacitance
title: How a slab raises the capacitance
x: t/d (fraction of gap filled) | 0 | 1
y: C/C₀ | 1 | 10
curve: dielectric slab | 1/(1 - x*(1 - 1/K))
curve: metal slab | 1/(1 - min(x, 0.9))
slider: K | $K$ | 1 | 10 | 0.5 | 4
note: A full dielectric gives $C=KC_0$. A metal slab acts like $K\to\infty$ and shortens the gap to $d-t$.
```

```ng-derive
id: derive-slab-capacitance
title: Derive the capacitance with a dielectric slab
prompt: A parallel-plate capacitor (area $A$, separation $d$) has a dielectric slab of thickness $t$ and constant $K$ between its plates. Derive its capacitance.
time: 6
check: Field in the air gaps $E_0=\sigma/\varepsilon_0=Q/A\varepsilon_0$ | 0.5
check: Field inside the slab $E_0/K$ (polarisation reduces it) | 0.5
check: $V=E_0(d-t)+\dfrac{E_0}{K}t$ | 1
check: $C=\dfrac QV=\dfrac{\varepsilon_0A}{d-t\left(1-\frac1K\right)}$ | 1
```

```ng-draw
id: draw-slab-capacitor
title: Draw a capacitor with a dielectric slab
svg: ref: notes#ch02-slab
time: 3
```

**In one breath:** The bound charge on a slab's faces weakens the field inside to $E_0/K$. A slab that fills the gap makes the capacitance $K$ times; a thinner one gives $\varepsilon_0A/[d-t(1-1/K)]$.

## Combining capacitors

*NCERT 2.14 · Figures 2.26–2.29 · Example 2.9 · Exercise Q2.6, Q2.7*

```ng-figure
id: ch02-combos
title: Series and parallel capacitors
svg:
<svg viewBox="0 0 360 112" role="img" aria-label="Capacitors in series and in parallel" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,50L30,50"/><g transform="translate(55,50) rotate(0)"><path d="M-25,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L25,0"/></g><g transform="translate(105,50) rotate(0)"><path d="M-25,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L25,0"/></g><g transform="translate(155,50) rotate(0)"><path d="M-25,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L25,0"/></g><path d="M180,50L195,50"/><g transform="translate(285,22) rotate(0)"><path d="M-45,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L45,0"/></g><g transform="translate(285,50) rotate(0)"><path d="M-45,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L45,0"/></g><g transform="translate(285,78) rotate(0)"><path d="M-45,0L-3.5,0"/><path d="M-3.5,-10L-3.5,10" stroke-width="2"/><path d="M3.5,-10L3.5,10" stroke-width="2"/><path d="M3.5,0L45,0"/></g><path d="M240,22L240,78"/><path d="M330,22L330,78"/><path d="M222,50L240,50"/><path d="M330,50L348,50"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="55" y="34" font-style="italic">C1</text><text x="105" y="34" font-style="italic">C2</text><text x="155" y="34" font-style="italic">C3</text><text x="105" y="95">series: same Q on each</text><text x="296" y="16" text-anchor="start" font-style="italic">C1</text><text x="296" y="44" text-anchor="start" font-style="italic">C2</text><text x="296" y="72" text-anchor="start" font-style="italic">C3</text><text x="285" y="105">parallel: same V on each</text></g></svg>
caption: Series: one path, so every plate gets the same charge Q. Parallel: every capacitor is connected across the same two points, so each has the same V.
part: 55, 50 | Series capacitor | Every capacitor in series carries the same charge Q.
part: 285, 22 | Parallel capacitor | Every capacitor in parallel has the same voltage V.
part: 240, 50 | Common junction | In parallel the charges add: C = C₁ + C₂ + C₃.
```

In **series**, the inner plates are isolated, so charge induced on them is equal and opposite: every capacitor carries the same $Q$, and the voltages add. In **parallel**, every capacitor is across the same two points, so each has the same $V$, and the charges add. Two lines each prove the rules:

$$V=\frac{Q}{C_1}+\frac{Q}{C_2}\ \Rightarrow\ \frac1C=\frac1{C_1}+\frac1{C_2}$$

$$Q=C_1V+C_2V\ \Rightarrow\ C=C_1+C_2$$

It helps to see it in the plates. Capacitors in parallel are like one capacitor with a larger area. Capacitors in series are like one with a wider gap.

:::formula Series and parallel capacitors
Series: $\dfrac{1}{C}=\dfrac{1}{C_1}+\dfrac{1}{C_2}+\dots$ (same $Q$; $C$ is less than the smallest)

Parallel: $C=C_1+C_2+\dots$ (same $V$)
:::

Capacitors combine the opposite way to resistors. In series the **smallest** capacitor takes the largest share of the voltage, since $V=Q/C$ with the same $Q$.

:::skeleton Worked example: a network
*$C_1=6$ µF in series with $C_2=2$ µF $\parallel$ $C_3=4$ µF, across 12 V. Find the equivalent capacitance and the charge on each.*

$C_2\parallel C_3=6$ µF; in series with 6 µF: **$C_\text{eq}=3$ µF** [1]

$Q=C_\text{eq}V=36$ µC on $C_1$; $V_1=36/6=6$ V, so the pair has 6 V: **$Q_2=12$ µC, $Q_3=24$ µC** [1]
:::

```ng-numerical
id: capacitor-network
title: A series–parallel network
question: A {{C1}} µF capacitor is in series with a parallel pair of {{C2}} µF and {{C3}} µF, across a {{V}} V battery. Find the charge on the {{C1}} µF capacitor.
var: C1 | 2 | 12 | 2
var: C2 | 1 | 6 | 1
var: C3 | 1 | 6 | 1
var: V | 6 | 24 | 6
let: Cp = C2 + C3
let: Ceq = C1*Cp/(C1 + Cp)
answer: Ceq*V
unit: µC
step: Parallel pair: $C_p={{C2}}+{{C3}}={{Cp}}$ µF
step: Series with $C_1$: $C_\text{eq}=\dfrac{ {{C1}}\times{{Cp}} }{ {{C1}}+{{Cp}} }={{Ceq}}$ µF
step: $Q=C_\text{eq}V={{Ceq}}\times{{V}}=$ **{{Ceq*V}} µC** (the same on $C_1$ and on the pair)
```

```ng-mnemonic
id: capacitor-opposite-resistor
title: Series and parallel for capacitors
trick: **"C is the ulta (opposite) of R"**
meaning: Capacitors in **series** add as reciprocals ($\frac1C=\frac1{C_1}+\frac1{C_2}$); in **parallel** they simply add.
meaning: Resistors do exactly the reverse.
prompt: How do capacitors combine in series and in parallel?
```

**In one breath:** Series capacitors share the same charge and combine as reciprocals; parallel capacitors share the same voltage and simply add.

## Energy stored in a capacitor

*NCERT 2.15 · Figures 2.30–2.31 · Example 2.10 · Exercise Q2.10, Q2.11*

Charging a capacitor means moving charge from one plate to the other against the growing voltage between them. When the charge is $q$, the voltage is $q/C$, and moving a further $dq$ costs $dW=(q/C)\,dq$. Adding this from $0$ to $Q$ gives $Q^2/2C$. This work is stored as electrostatic energy.

```ng-figure
id: ch02-energy-triangle
title: Energy as the area under a line
svg:
<svg viewBox="0 0 330 186" role="img" aria-label="Voltage against charge for a capacitor: a straight line, the area under it is the stored energy" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,150L300,150" /><path d="M300.0,150.0L294.5,147.6L294.5,152.4Z" fill="currentColor" stroke="none"/><path d="M50,160L50,14" /><path d="M50.0,14.0L47.6,19.5L52.4,19.5Z" fill="currentColor" stroke="none"/><path d="M50,150L250,40V150Z" class="uf" fill-opacity="0.14"/><path d="M50,150L250,40" class="u" stroke-width="2.6"/><path d="M250,40V150M50,40H250" stroke-dasharray="3 3" stroke-width="1"/><path d="M150,95V150H164V87.3Z" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="56" y="22" text-anchor="start">voltage</text><text x="42" y="45" text-anchor="end" font-style="italic">V</text><text x="298" y="168" text-anchor="end">charge</text><text x="250" y="168" font-style="italic">Q</text><text x="157" y="168" font-style="italic">dq</text><text x="140" y="122" text-anchor="end" font-style="italic">q/C</text><text x="205" y="120">½QV</text></g></svg>
caption: Each thin strip is the work for a little more charge. All the strips together make a triangle of area ½QV.
part: 100, 122 | The V = q/C line | Voltage grows in step with charge.
part: 157, 136 | One strip | Work (q/C) dq for a little charge dq.
part: 250, 40 | Fully charged | Charge Q at voltage V.
```

The ½ is there because the early charge is moved across almost no voltage, and only the last of it across the full $V$. The average is $V/2$.

:::formula Energy stored in a capacitor
$U=\dfrac{Q^2}{2C}=\dfrac12CV^2=\dfrac12QV$

Energy density of the field: $u=\dfrac12\varepsilon_0E^2$ (J m⁻³)
:::

For the parallel-plate capacitor the energy fills the volume $Ad$ between the plates. Put $C=\varepsilon_0A/d$ and $V=Ed$ into $\tfrac12CV^2$ and divide by $Ad$: you get $\tfrac12\varepsilon_0E^2$. So the energy can be thought of as stored in the field itself. This **[[energy density|energy-density]]** formula holds for any electric field, not only between plates.

When a charged capacitor is joined to an uncharged one, charge is shared and conserved, but some energy is always lost, as heat in the connecting wires and a little as radiation. For equal capacitors exactly half goes, however thick the wire. *Sheets* works out why.

:::skeleton Worked example: energy lost in sharing
*A 600 pF capacitor charged to 200 V is joined to an uncharged 600 pF capacitor. Find the energy lost.*

$U_i=\tfrac12\times600\times10^{-12}\times200^2=1.2\times10^{-5}$ J [½]

Charge conserved, capacitance doubled: common voltage 100 V [½]

$U_f=\tfrac12\times1200\times10^{-12}\times100^2=6\times10^{-6}$ J [½]

**Energy lost $=6\times10^{-6}$ J** [½]
:::

:::tip Battery on or off?
Dielectric inserted with the battery **connected** ($V$ fixed): $C$, $Q$ and $U$ all become $K$ times; $E$ between the plates is unchanged. Battery **removed** first ($Q$ fixed): $C$ becomes $K$ times, while $V$, $E$ and $U$ fall to $1/K$.
:::

```ng-graph
id: energy-vs-voltage
title: Energy stored grows as V²
x: V (volts) | 0 | 100
y: U (mJ) | 0 | 50
curve: U = ½CV² | 0.5*C*x^2/1000
slider: C | $C$ (µF) | 1 | 10 | 1 | 4
note: Double the voltage and the energy becomes four times; double $C$ and it doubles.
```

```ng-fill
id: dielectric-table
title: Dielectric slab inserted: what changes?
cols: Quantity | Battery connected (V fixed) | Battery removed (Q fixed)
row: Capacitance C | × K | [[× K]]
row: Charge Q | [[× K]] | same
row: Voltage V | same | [[÷ K]]
row: Field E | [[same]] | ÷ K
row: Energy U | [[× K]] | [[÷ K]]
```

```ng-mnemonic
id: jude-raho
title: Battery connected or removed?
trick: **"Jude raho to V wahi, tod do to Q wahi"** (stay connected: V same; cut off: Q same)
meaning: Connected: $V$ fixed, so $C$, $Q$, $U$ all × K.
meaning: Disconnected: $Q$ fixed, so $C$ × K while $V$, $E$, $U$ ÷ K.
prompt: When a dielectric is inserted with the battery disconnected, which quantity stays fixed?
```

<aside class="side-note"><b>Side note:</b> A heart defibrillator is a capacitor first. It is charged slowly from a battery to a few thousand volts and then emptied through the chest in a few milliseconds. With U = ½CV², a 100 µF capacitor at 2 000 V holds 200 J, the scale of energy such machines deliver.</aside>

**In one breath:** A capacitor stores $U=\tfrac12CV^2=Q^2/2C$, which lives in the field at $\tfrac12\varepsilon_0E^2$ per unit volume; decide first whether $Q$ or $V$ is held fixed.
