# Ch 6 · System of Particles and Rotational Motion

So far every body was a point. Real bodies have a size, so they can **turn**. Then one question decides nearly everything: **how much, and how far out?**

:::tip You need from earlier
- **Momentum and its conservation**, third-law pairs (Chapter 4).
- **v² = u² + 2as** and its two sisters (Chapter 2).
- **Unit vectors and components** (Chapter 3).
- **Kinetic energy, work and power** (Chapter 5).
:::

*Read alongside [NCERT Physics Part I, Chapter 6](https://ncert.nic.in/textbook/pdf/keph106.pdf). Gold is always “how far out”: an arm or a radius, and the balance point it is measured from. We use g = 10 m s⁻².*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a spinning hammer in flight, a man walking in a boat, two pushes on a door, a forearm holding a load, a ring and a disc on cords, a spinning skater" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><rect x="118" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><rect x="230" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><rect x="6" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><rect x="118" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><rect x="230" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><path d="M23.5,89.3L32.2,74.2" stroke-width="2.4"/><path d="M36.5,76.7L27.9,71.8L30,68L38.6,73Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M70.8,52.3L53.7,49.2" stroke-width="2.4"/><path d="M54.6,44.4L52.9,54.1L48.6,53.4L50.3,43.6Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M83.5,65.8L89.5,82.1" stroke-width="2.4"/><path d="M84.8,83.8L94.1,80.4L95.6,84.5L86.3,87.9Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><text x="58" y="106" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which point?</text><path d="M128,72Q170,84 212,72L204,88H136Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="142" cy="44.4" r="3.4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M142,47.8L142,60.7" stroke-width="2"/><path d="M142,60.7L137.6,75" stroke-width="2"/><path d="M142,60.7L146.4,75" stroke-width="2"/><path d="M142,50.5L136.9,59.7" stroke-width="2"/><path d="M142,50.5L147.1,59.7" stroke-width="2"/><path d="M152,56L180,56" stroke-width="2"/><path d="M188,56L180,59.6L180,52.4Z" stroke="none" fill="currentColor"/><path d="M122,90q6,-4 12,0t12,0t12,0t12,0t12,0t12,0t12,0" stroke-width="1"/><text x="170" y="106" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">and the boat?</text><circle cx="244" cy="60" r="4" fill="currentColor" stroke="none"/><path d="M244,60L322,60" stroke-width="4" class="u"/><path d="M256,32L256,49" stroke-width="2.6"/><path d="M256,57L252.4,49L259.6,49Z" stroke="none" fill="currentColor"/><path d="M312,88L312,71" stroke-width="1.6"/><path d="M312,63L315.6,71L308.4,71Z" stroke="none" fill="currentColor"/><text x="272" y="36" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">200 N</text><text x="296" y="82" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">30 N</text><text x="282" y="106" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">who wins?</text><path d="M22,176L22,142" stroke-width="6" class="u"/><path d="M22,176L84,176" stroke-width="6" class="u"/><path d="M24,146Q34,158 32,173" stroke-width="2.4"/><rect x="76" y="155" width="18" height="18" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><text x="85" y="168" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5</text><text x="58" y="218" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">muscle: ? N</text><circle cx="143" cy="164" r="18" stroke-width="4"/><circle cx="188" cy="164" r="18" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M161,164L161,188" stroke-width="1.8"/><path d="M161,196L157.4,188L164.6,188Z" stroke="none" fill="currentColor"/><path d="M206,164L206,188" stroke-width="1.8"/><path d="M206,196L202.4,188L209.6,188Z" stroke="none" fill="currentColor"/><text x="170" y="218" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which is faster?</text><circle cx="282" cy="150.8" r="4.8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M282,155.6L282,173.8" stroke-width="2"/><path d="M282,173.8L275.8,194" stroke-width="2"/><path d="M282,173.8L288.2,194" stroke-width="2"/><path d="M282,159.4L275.8,165.2L282,169M282,159.4L288.2,165.2L282,169" stroke-width="2"/><path d="M259.4,198.4L261.2,199.5L263.6,200.5L266.6,201.4L270,202.1L273.8,202.6L277.8,202.9L282,203L286.2,202.9L290.2,202.6L294,202.1L297.4,201.4L300.4,200.5L302.8,199.5L304.6,198.4" stroke-width="1.8"/><path d="M309.6,195.2L306.7,201.8L302.4,195Z" stroke="none" fill="currentColor"/><text x="282" y="218" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">faster: why?</text>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. A hammer flies through the air, spinning wildly. Does any point of it move on a smooth curve?
2. A man walks along a boat that floats at rest. What does the boat do?
3. A strong man pushes a door with 200 N, 10 cm from the hinge. A child pushes back with 30 N, 80 cm from it. Who wins?
4. You hold 5 kg in your hand, forearm level. How hard does the muscle pull?
5. A ring and a disc have the same mass and size, and the same pull on a cord. Which spins up faster?
6. A skater pulls in the arms and turns faster. Nobody pushed. Where does the extra energy come from?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** How much, and how far out?

## Sliding, turning, or both

<figure class="fig" id="kinds">
<svg viewBox="0 0 340 170" role="img" aria-label="A sliding book: all arrows equal. A turning wheel: arrows of different size and direction. A rolling wheel: arrows from zero at the ground to double at the top" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,120L60,120L60,84L20,84Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M22,88L46,88" stroke-width="2"/><path d="M54,88L46,91.6L46,84.4Z" stroke="none" fill="currentColor"/><path d="M56,88L80,88" stroke-width="2"/><path d="M88,88L80,91.6L80,84.4Z" stroke="none" fill="currentColor"/><path d="M22,116L46,116" stroke-width="2"/><path d="M54,116L46,119.6L46,112.4Z" stroke="none" fill="currentColor"/><path d="M56,116L80,116" stroke-width="2"/><path d="M88,116L80,119.6L80,112.4Z" stroke="none" fill="currentColor"/><text x="54" y="150" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slides</text><circle cx="168" cy="102" r="30" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><circle cx="168" cy="102" r="3" fill="currentColor" stroke="none"/><path d="M198,102L198,120" stroke-width="2"/><path d="M198,128L194.4,120L201.6,120Z" stroke="none" fill="currentColor"/><path d="M168,72L186,72" stroke-width="2"/><path d="M194,72L186,75.6L186,68.4Z" stroke="none" fill="currentColor"/><path d="M138,102L138,84" stroke-width="2"/><path d="M138,76L141.6,84L134.4,84Z" stroke="none" fill="currentColor"/><path d="M168,132L150,132" stroke-width="2"/><path d="M142,132L150,128.4L150,135.6Z" stroke="none" fill="currentColor"/><text x="168" y="150" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">turns</text><path d="M222,132L336,132" stroke-width="1.6"/><circle cx="262" cy="102" r="30" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><path d="M262,102L280,102" stroke-width="2"/><path d="M288,102L280,105.6L280,98.4Z" stroke="none" fill="currentColor"/><path d="M262,72L306,72" stroke-width="2"/><path d="M314,72L306,75.6L306,68.4Z" stroke="none" fill="currentColor"/><circle cx="262" cy="132" r="4" fill="currentColor" stroke="none"/><path d="M292,102L312.3,122.3" stroke-width="2"/><path d="M318,128L309.8,124.9L314.9,119.8Z" stroke="none" fill="currentColor"/><path d="M232,102L248.1,87.4" stroke-width="2"/><path d="M254,82L250.5,90L245.7,84.7Z" stroke="none" fill="currentColor"/><text x="278" y="150" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rolls: both</text><text x="262" y="166" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at rest here</text><path d="M114,20V136M214,20V136" stroke-width="0.8" stroke-dasharray="2 4"/><text x="56" y="30" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">all arrows</text><text x="56" y="44" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">equal</text><text x="168" y="30" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">arrows point</text><text x="168" y="44" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">round</text><text x="278" y="30" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slide + turn</text>
</svg>
<figcaption>Look at the velocity arrows of single points.</figcaption>
</figure>

A **[[rigid body|rigid-body]]** keeps its shape: the distance between any two of its points never changes.

- **Translation:** all points have the same velocity.
- **Rotation about a fixed axis:** every point goes round in a circle.

A rolling wheel does both: its centre moves on while it turns, and its lowest point is at rest for a moment.

<aside class="side-note"><b>Side note:</b> Rolling is only looked at here. Its equations are not in the syllabus.</aside>

```ng-fill
id: kinds-fill
title: Slide, turn or both?
cols: Motion | Kind
row: a drawer being opened | [[translation]]
row: the blades of a ceiling fan | [[rotation]]
row: a cricket ball with spin in flight | [[both]]
row: a cabin of a giant wheel that stays upright | [[translation, on a circular path]]
```

**In one breath:** Same velocity everywhere: translation. Circles round one line: rotation.

## Every point has its own circle

<figure class="fig" id="circles">
<svg viewBox="0 0 340 196" role="img" aria-label="A body turning about a vertical axis: point P1 far out runs on a large circle, P2 nearer on a small one, P3 on the axis stays at rest" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M150,12L150,186" stroke-width="1.4" stroke-dasharray="7 4"/><ellipse cx="150" cy="70" rx="34" ry="11" stroke-width="1.2" stroke-dasharray="4 3"/><ellipse cx="150" cy="130" rx="84" ry="24" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M110,40Q150,24 192,44Q250,84 240,140Q196,170 130,158Q84,120 110,40Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.14"/><path d="M150,130L234,130" stroke-width="4" stroke="#E0B400"/><path d="M150,70L184,70" stroke-width="4" stroke="#E0B400"/><circle cx="234" cy="130" r="4.5" fill="currentColor" stroke="none"/><circle cx="184" cy="70" r="4.5" fill="currentColor" stroke="none"/><circle cx="150" cy="100" r="4.5" fill="currentColor" stroke="none"/><path d="M234,130L249.1,110.3" stroke-width="2.2"/><path d="M254,104L252,112.5L246.3,108.1Z" stroke="none" fill="currentColor"/><path d="M184,70L188.6,64.9" stroke-width="2"/><path d="M194,59L191.3,67.3L186,62.5Z" stroke="none" fill="currentColor"/><text x="192" y="148" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r₁</text><text x="168" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r₂</text><text x="254" y="136" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₁</text><text x="204" y="78" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₂</text><text x="136" y="104" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₃</text><path d="M131.2,20.1L132.7,21L134.7,21.9L137.1,22.6L140,23.2L143.2,23.6L146.5,23.9L150,24L153.5,23.9L156.8,23.6L160,23.2L162.9,22.6L165.3,21.9L167.3,21L168.8,20.1" stroke-width="1.8"/><path d="M173.8,16.8L171,23.4L166.6,16.7Z" stroke="none" fill="currentColor"/><text x="182" y="20" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">axis</text>
</svg>
<figcaption>Three points of one body, three radii: r₁, r₂ and zero.</figcaption>
</figure>

Fix a body along a line, the **[[axis of rotation|axis-of-rotation]]**. Then each point runs on a circle with its centre **on** the axis and its plane at right angles to it. Points on the axis stay at rest.

<aside class="side-note"><b>Side note:</b> The axis itself may move. The axis of a spinning top slowly sweeps out a cone (precession), that of a swinging table fan swings. We keep to a fixed axis.</aside>

```ng-explain
id: circles-check
prompt: The Earth turns once a day. Which is the radius of the circle of a town at latitude 60°, if the Earth’s radius is 6400 km?
lines: 2
answer: The distance to the axis counts, not to the centre: 6400 × cos 60° = 3200 km.
```

**In one breath:** Radius means distance from the axis.

## The balance point of two masses

<figure class="fig" id="two">
<svg viewBox="0 0 340 150" role="img" aria-label="Two balls of 1 kg and 3 kg, 2 m apart: the centre of mass is 1.5 m from the light ball and 0.5 m from the heavy one" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,70L290,70" stroke-width="1.2"/><circle cx="50" cy="70" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><circle cx="290" cy="70" r="18" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M50,70L230,70" stroke-width="4" stroke="#E0B400"/><path d="M230,70L290,70" stroke-width="4" stroke="#E0B400"/><circle cx="50" cy="70" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><circle cx="290" cy="70" r="18" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M230,76L218,98H242Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.3"/><circle cx="230" cy="70" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="230" y="56" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="140" y="58" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.5 m</text><text x="260" y="56" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0.5 m</text><text x="50" y="104" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 kg</text><text x="290" y="112" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 kg</text><text x="170" y="138" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 × 1.5 = 3 × 0.5</text>
</svg>
<figcaption>Three times the mass, one third of the distance.</figcaption>
</figure>

Two balls on a light rod balance at their **[[centre of mass|centre-of-mass]]** C: the average position, in which every kilogram has one vote.

:::formula Centre of mass of two particles
$$X=\frac{m_1x_1+m_2x_2}{m_1+m_2}$$
:::

C is nearer to the **heavier** one: m₁r₁ = m₂r₂.

```ng-numerical
id: two-num
title: Where is the balance point?
question: Masses of {{a}} kg and {{b}} kg are {{d}} m apart. How far from the first is the centre of mass?
var: a | 1 | 5 | 1
var: b | 1 | 8 | 1
var: d | 1 | 4 | 0.5
answer: b*d/(a+b)
unit: m
dp: 2
tol: 1
step: Put the first mass at x = 0: $X=\dfrac{ {{b}}\times{{d:1}} }{ {{a}}+{{b}} }$
step: $X=$ **{{b*d/(a+b):2}} m**
```

**In one breath:** Mass × distance is equal on both sides of C.

## Many particles

<figure class="fig" id="three">
<svg viewBox="0 0 340 212" role="img" aria-label="Three masses at (0,0), (4,0) and (0,3): the centre of mass lies nearer to the heaviest corner than the centroid" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M70,176L311.6,176" stroke-width="1.2"/><path d="M319.6,176L311.6,179.6L311.6,172.4Z" stroke="none" fill="currentColor"/><path d="M70,176L70,13.8" stroke-width="1.2"/><path d="M70,5.8L73.6,13.8L66.4,13.8Z" stroke="none" fill="currentColor"/><path d="M70,176L278,176L70,38Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.12"/><circle cx="70" cy="176" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="278" cy="176" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="70" cy="38" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M70,130L174,130" stroke-width="1" stroke-dasharray="3 3"/><path d="M174,130L174,176" stroke-width="1" stroke-dasharray="3 3"/><circle cx="174" cy="130" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="139.3" cy="130" r="4" stroke-width="1.4"/><text x="189" y="146" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="139.3" y="118" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">centroid</text><text x="56" y="198" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 kg</text><text x="278" y="208" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 kg</text><text x="90" y="30" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2 kg</text><text x="327.6" y="180" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="56" y="11.8" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">y</text><text x="174" y="196" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">X</text><text x="54" y="134" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Y</text>
</svg>
<figcaption>C is pulled away from the centroid, towards the 3 kg corner.</figcaption>
</figure>

For any number of particles do the same for each axis:

:::formula Centre of mass of a system
$$X=\frac{\sum m_ix_i}{M}\qquad Y=\frac{\sum m_iy_i}{M}$$

In one line: $\vec R=\dfrac{\sum m_i\vec r_i}{M}$
:::

:::skeleton Three masses at the corners of a triangle
1 kg at (0, 0), 3 kg at (4, 0), 2 kg at (0, 3), in metres; M = 6 kg

$$X=\frac{1(0)+3(4)+2(0)}{6}=2\ \text{m}$$

$$Y=\frac{1(0)+3(0)+2(3)}{6}=1\ \text{m}$$

$$\boxed{C=(2\ \text{m},\ 1\ \text{m})}$$
:::

With three **equal** masses C would be the **[[centroid]]**. And measured from C itself the sum Σmᵢrᵢ is zero.

```ng-explain
id: three-check
prompt: Double all three masses. Where does C go?
lines: 1
answer: Nowhere. Every mass and M double, so the factor 2 cancels. Only the ratios of the masses count.
```

**In one breath:** Weigh each position with its mass, add, divide by M.

## Let symmetry do the sum

<figure class="fig" id="symm">
<svg viewBox="0 0 340 160" role="img" aria-label="Rod, ring, disc, square plate and a bent boomerang with their centres of mass; for ring and boomerang it lies outside the material" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="16" y="58" width="74" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="53" cy="63" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="132" cy="63" r="26" stroke-width="5"/><circle cx="132" cy="63" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="204" cy="63" r="28" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><circle cx="204" cy="63" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M252,30Q300,64 252,98L246,90Q276,64 246,38Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="263.5" cy="64" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="53" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rod</text><text x="132" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ring</text><text x="204" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">disc</text><text x="270" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">boomerang</text><text x="170" y="148" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Equal pairs left and right cancel.</text>
</svg>
<figcaption>Gold: the centre of mass. It need not lie in the material.</figcaption>
</figure>

For countless atoms the sum becomes an integral, $X=\frac1M\int x\,dm$. Regular, uniform bodies do not need it: for every bit at x there is an equal bit at −x, and the pair cancels. So the centre of mass of a uniform rod, ring, disc, ball, cylinder or cube is its **geometric centre**.

<aside class="side-note"><b>Side note:</b> A ring has its centre of mass in empty space. When a high jumper bends backwards over the bar, C can even pass below the bar.</aside>

```ng-explain
id: symm-check
prompt: Stand up and bend forwards with straight legs to touch your toes. Which way must your hips move, and why?
lines: 2
answer: Backwards. The upper body goes forwards, so the hips must go back to keep the centre of mass above the feet.
```

**In one breath:** Equal pairs cancel, so C is at the centre of symmetry.

## Triangles and L-shapes

<figure class="fig" id="strips">
<svg viewBox="0 0 340 190" role="img" aria-label="A triangle cut into thin strips; the midpoints of the strips lie on a median; the medians meet in the centroid G" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M150,18L40,160L300,160Z" stroke-width="1.5" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M136.2,35.8L168.8,35.8" stroke-width="0.8"/><circle cx="152.5" cy="35.8" r="2" fill="currentColor" stroke="none"/><path d="M122.5,53.5L187.5,53.5" stroke-width="0.8"/><circle cx="155" cy="53.5" r="2" fill="currentColor" stroke="none"/><path d="M108.8,71.2L206.2,71.2" stroke-width="0.8"/><circle cx="157.5" cy="71.2" r="2" fill="currentColor" stroke="none"/><path d="M95,89L225,89" stroke-width="0.8"/><circle cx="160" cy="89" r="2" fill="currentColor" stroke="none"/><path d="M81.2,106.8L243.8,106.8" stroke-width="0.8"/><circle cx="162.5" cy="106.8" r="2" fill="currentColor" stroke="none"/><path d="M67.5,124.5L262.5,124.5" stroke-width="0.8"/><circle cx="165" cy="124.5" r="2" fill="currentColor" stroke="none"/><path d="M53.8,142.2L281.2,142.2" stroke-width="0.8"/><circle cx="167.5" cy="142.2" r="2" fill="currentColor" stroke="none"/><path d="M150,18L170,160" stroke-width="1.8" class="u"/><path d="M40,160L225,89" stroke-width="1.2" stroke-dasharray="5 3"/><path d="M300,160L95,89" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="163.3" cy="112.7" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M170,111L282,70" stroke-width="0.9" stroke-dasharray="2 3"/><text x="292" y="72" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">G</text><text x="170" y="180" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">middle of the base</text>
</svg>
<figcaption>Each strip balances at its middle. The middles form a median.</figcaption>
</figure>

Cut a triangular plate into strips. Each balances at its middle, so C lies on the median. That holds for all three: C is the **centroid G**.

In an L of squares, put each mass at its square’s centre:

<figure class="fig" id="ell">
<svg viewBox="0 0 340 196" role="img" aria-label="An L-shaped plate of three equal squares; the centre of mass lies at 50 cm, 50 cm" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="100" y="100" width="70" height="70" rx="0" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="135" cy="135" r="3.5" fill="currentColor" stroke="none"/><rect x="170" y="100" width="70" height="70" rx="0" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="205" cy="135" r="3.5" fill="currentColor" stroke="none"/><rect x="100" y="30" width="70" height="70" rx="0" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="135" cy="65" r="3.5" fill="currentColor" stroke="none"/><path d="M135.0,135.0L205.0,135.0L135.0,65.0Z" stroke-width="1" stroke-dasharray="4 3"/><circle cx="158.3" cy="111.7" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="146.3" y="125.7" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="120" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C₁</text><text x="222" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C₂</text><text x="120" y="52" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C₃</text><text x="135" y="188" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 cm</text><text x="205" y="188" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 cm</text><text x="82" y="138" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 cm</text><text x="82" y="68" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 cm</text><text x="286" y="80" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">each</text><text x="286" y="96" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">square 1 kg</text>
</svg>
<figcaption>Three squares, three points.</figcaption>
</figure>

$$X=\frac{30+90+30}{3}=50\ \text{cm}$$

and by symmetry Y = 50 cm.

```ng-explain
id: ell-check
prompt: The square C₂ is now made of steel and has 4 kg, the others still 1 kg. Find X and Y.
lines: 2
answer: M = 6 kg. X = (30 + 4 × 90 + 30)/6 = 70 cm. Y = (30 + 4 × 30 + 90)/6 = 40 cm.
```

**In one breath:** Cut it into easy pieces; replace each by a point.

## A hole is a negative mass

<figure class="fig" id="hole">
<svg viewBox="0 0 340 178" role="img" aria-label="A disc of radius R with a hole of radius R/2: the centre of mass moves by R/6 to the side away from the hole" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,90m-70,0a70,70 0 1 0 140,0a70,70 0 1 0 -140,0ZM145,90m-35,0a35,35 0 1 1 70,0a35,35 0 1 1 -70,0Z" stroke-width="1.5" fill-rule="evenodd" class="uf" fill="currentColor" fill-opacity="0.25"/><circle cx="110" cy="90" r="3" fill="currentColor" stroke="none"/><circle cx="98.3" cy="90" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="145" cy="90" r="2.5" fill="currentColor" stroke="none"/><text x="114" y="80" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="90" y="80" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="146" y="82" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hole</text><text x="262" y="40" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">whole disc: 4 parts</text><text x="262" y="58" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hole: 1 part</text><text x="262" y="76" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">left: 3 parts</text><text x="262" y="108" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 × OC = 1 × R/2</text><text x="262" y="130" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">OC = R/6</text>
</svg>
<figcaption>Half the radius means a quarter of the area.</figcaption>
</figure>

A disc loses a round piece of radius R/2. With the piece in place C was at O. So the piece and the rest must balance **about O**.

The piece is 1 part, the rest is 3 parts:

$$3\times OC=1\times\frac R2$$

$$\boxed{OC=\frac R6}$$

on the side away from the hole.

```ng-explain
id: hole-check
prompt: From a square plate of side 40 cm one quarter, the upper right square of 20 cm, is cut away. How far does the centre of mass move along x?
lines: 2
answer: The piece is 1 part with its centre 10 cm to the right of the middle, the rest 3 parts. 3x = 10, so C moves 3.3 cm to the left (and as much down).
```

**In one breath:** What is left balances what was cut out.

## The point that obeys Newton

Differentiate MR = m₁r₁ + m₂r₂ + … twice with respect to time:

$$M\vec A=m_1\vec a_1+m_2\vec a_2+\dots$$

On the right stand all forces. The **[[internal forces|internal-force]]** come in third-law pairs and cancel. Only the **[[external forces|external-force]]** are left:

:::formula Motion of the centre of mass
$$M\vec A=\vec F_{\text{ext}}$$

C moves as if the whole mass sat there and all external forces acted there.
:::

That is why a car could be treated as a point until now.

```ng-video
id: video-com
title: Center of Mass and Projectile Motion
youtube: https://www.youtube.com/watch?v=_DzgPB9646k
channel: Alejandro Garcia
note: Then draw the path of C and, in another colour, the path of one end.
```

```ng-derive
id: derive-com
title: Derive the law of motion of C
prompt: Show that the centre of mass of a system of particles moves as if all external forces acted on the total mass at that point.
time: 6
check: $M\vec R=\sum m_i\vec r_i$, differentiated: $M\vec V=\sum m_i\vec v_i$ | 1
check: Again: $M\vec A=\sum m_i\vec a_i=\sum\vec F_i$ | 1
check: Internal forces cancel in pairs (third law), so $M\vec A=\vec F_{\text{ext}}$ | 1
```

**In one breath:** Inside forces cannot move C.

## The shell that bursts

<figure class="fig" id="shell">
<svg viewBox="0 0 340 190" role="img" aria-label="A shell bursts at the top of its path; two pieces fly on different curves, their centre of mass keeps to the old parabola" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,160L332,160" stroke-width="1.6"/><path d="M12,166L18,160M24,166L30,160M36,166L42,160M48,166L54,160M60,166L66,160M72,166L78,160M84,166L90,160M96,166L102,160M108,166L114,160M120,166L126,160M132,166L138,160M144,166L150,160M156,166L162,160M168,166L174,160M180,166L186,160M192,166L198,160M204,166L210,160M216,166L222,160M228,166L234,160M240,166L246,160M252,166L258,160M264,166L270,160M276,166L282,160M288,166L294,160M300,166L306,160M312,166L318,160M324,166L330,160" stroke-width="0.7"/><path d="M20,160L27,148.3L34,137.2L41,126.7L48,116.8L55,107.5L62,98.8L69,90.7L76,83.2L83,76.3L90,70L97,64.3L104,59.2L111,54.7L118,50.8L125,47.5L132,44.8L139,42.7L146,41.2L153,40.3L160,40" stroke-width="2.2" class="u"/><path d="M160,40L167,40.3L174,41.2L181,42.7L188,44.8L195,47.5L202,50.8L209,54.7L216,59.2L223,64.3L230,70L237,76.3L244,83.2L251,90.7L258,98.8L265,107.5L272,116.8L279,126.7L286,137.2L293,148.3L300,160" stroke-width="2.2" class="u" stroke-dasharray="6 4"/><path d="M160,46L160,150" stroke-width="1.6" stroke-dasharray="2 4"/><path d="M160,40L183.3,40.8L206.7,43.3L230,47.5L253.3,53.3L276.7,60.8L300,70L323.3,80.8" stroke-width="1.6" stroke-dasharray="2 4"/><path d="M160,76.3L314,76.3" stroke-width="1"/><circle cx="160" cy="76.3" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="314" cy="76.3" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="237" cy="76.3" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="239" y="66.3" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><path d="M160,40l-10,-7M160,40l10,-7M160,40l0,-12M160,40l-12,3M160,40l12,3" stroke-width="1.4"/><text x="160" y="22" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bursts here</text><text x="80" y="184" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">C keeps to the old path</text>
</svg>
<figcaption>Two equal pieces. One drops straight down.</figcaption>
</figure>

A shell bursts in the air. The forces of the burst are internal, and gravity is the same as before. So C stays on the **old parabola** until a piece touches the ground.

This finds a lost piece. Unbroken, the shell would land at a distance R. It bursts at the top into two halves, and one drops straight down. Both land together with C midway, at R. So the other lands at **3R/2**.

```ng-numerical
id: shell-num
title: Find the second piece
question: A shell should land {{R}} m away. At the highest point it bursts into two equal pieces; one falls straight down. How far from the gun does the other land?
var: R | 200 | 1000 | 50
answer: 1.5*R
unit: m
dp: 0
tol: 1
step: First piece at ${{R}}/2={{R/2:0}}$ m, C at ${{R}}$ m
step: C is midway: ${{R}}=\dfrac{ {{R/2:0}}+x }{2}$
step: $x=$ **{{1.5*R:0}} m**
```

**In one breath:** The pieces scatter, C flies on.

## Momentum of a whole system

The momenta of all particles add up to MV.

:::formula Momentum of a system
$$\vec P=M\vec V$$

$$\frac{d\vec P}{dt}=\vec F_{\text{ext}}$$
:::

If the external force is zero, P stays constant, and so does the velocity of C.

<figure class="fig" id="decay">
<svg viewBox="0 0 340 170" role="img" aria-label="Left: a moving radium nucleus splits, both pieces go on forwards at angles, their centre of mass goes straight on. Right: seen from the centre of mass the pieces fly back to back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="64" y="20" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">seen from the lab</text><text x="262" y="20" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">seen from C</text><path d="M178,10L178,160" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="22" cy="92" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M35,92L54,92" stroke-width="2"/><path d="M62,92L54,95.6L54,88.4Z" stroke="none" fill="currentColor"/><text x="24" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Ra</text><path d="M72,92L160,92" stroke-width="1.6" class="u" stroke-dasharray="6 4"/><path d="M72,92L128,46" stroke-width="1.4"/><path d="M72,92L129.8,44.5" stroke-width="1.8"/><path d="M136,39.4L132.1,47.3L127.5,41.7Z" stroke="none" fill="currentColor"/><path d="M72,92L132,97.3" stroke-width="2.4"/><path d="M140,98L131.7,100.9L132.3,93.7Z" stroke="none" fill="currentColor"/><circle cx="136" cy="39" r="5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><circle cx="140" cy="98" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><text x="146" y="30" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">α</text><text x="140" y="126" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Rn</text><text x="112" y="84" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><circle cx="262" cy="92" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M268,86L302.3,51.7" stroke-width="1.8"/><path d="M308,46L304.9,54.2L299.8,49.1Z" stroke="none" fill="currentColor"/><path d="M256,98L243.7,110.3" stroke-width="2.4"/><path d="M238,116L241.1,107.8L246.2,112.9Z" stroke="none" fill="currentColor"/><circle cx="312" cy="42" r="5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><circle cx="230" cy="124" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><text x="322" y="34" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">α</text><text x="230" y="152" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Rn</text><text x="276" y="106" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text>
</svg>
<figcaption>One decay, two views.</figcaption>
</figure>

Radium in flight splits into radon and an [[alpha particle|alpha-particle]]. C keeps the old velocity. Seen **from C** the pieces fly back to back with equal momenta.

```ng-explain
id: decay-check
prompt: Seen from C, the alpha particle (4 u) leaves with 1.5 × 10⁷ m s⁻¹. How fast is the radon nucleus (222 u)?
lines: 2
answer: Equal momenta: v = 4 × 1.5 × 10⁷ ÷ 222 = 2.7 × 10⁵ m s⁻¹.
```

<aside class="side-note"><b>Side note:</b> Double stars look simple from C too: each just circles round it.</aside>

**In one breath:** P = MV; no external force, no change.

## The man in the boat

<figure class="fig" id="boat">
<svg viewBox="0 0 340 214" role="img" aria-label="A man walks 4 m along a boat towards the shore end; the boat slides back 1 m, and the common centre of mass stays" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M90,60Q170,76 250,60L238,80H102Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.3"/><circle cx="110" cy="26.2" r="4.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M110,30.4L110,46.4" stroke-width="2"/><path d="M110,46.4L104.5,64" stroke-width="2"/><path d="M110,46.4L115.5,64" stroke-width="2"/><path d="M110,33.8L103.7,45.1" stroke-width="2"/><path d="M110,33.8L116.3,45.1" stroke-width="2"/><path d="M58,150Q138,166 218,150L206,170H70Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.3"/><circle cx="206" cy="117.2" r="4.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M206,121.4L206,137.4" stroke-width="2"/><path d="M206,137.4L200.5,155" stroke-width="2"/><path d="M206,137.4L211.5,155" stroke-width="2"/><path d="M206,124.8L199.7,136.1" stroke-width="2"/><path d="M206,124.8L212.3,136.1" stroke-width="2"/><path d="M20,80q8,-4 16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0" stroke-width="1"/><path d="M20,170q8,-4 16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0t16,0" stroke-width="1"/><path d="M155,14L155,196" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="155" cy="70" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="155" cy="160" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="155" y="210" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C has not moved</text><path d="M88,126L68,126" stroke-width="2"/><path d="M60,126L68,122.4L68,129.6Z" stroke="none" fill="currentColor"/><text x="74" y="118" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">boat 1 m</text><path d="M128,40L142,40" stroke-width="2"/><path d="M150,40L142,43.6L142,36.4Z" stroke="none" fill="currentColor"/><text x="290" y="44" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">before</text><text x="290" y="134" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">after</text>
</svg>
<figcaption>Man 60 kg, boat 180 kg. C stays above the same spot.</figcaption>
</figure>

Man and boat start at rest, and nothing pushes from outside (no drag). So C cannot move: the man goes one way, the boat the other.

:::skeleton How far does the boat slide?
The man walks 4 m **along the boat**. Let the boat slide back by s. Over the ground he moves only 4 − s.

$$60(4-s)=180\,s$$

$$240=240\,s$$

$$\boxed{s=1\ \text{m}}$$
:::

:::tip Metres in the boat, metres on the shore
The walk is measured along the boat; C needs distances over the ground.
:::

```ng-numerical
id: boat-num
title: Walking in a boat
question: A boy of {{m}} kg walks {{L}} m along a boat of {{B}} kg. How far does the boat slide back?
var: m | 40 | 60 | 5
var: L | 2 | 5 | 0.5
var: B | 100 | 200 | 20
answer: m*L/(m+B)
unit: m
dp: 2
tol: 1
step: ${{m}}({{L:1}}-s)={{B}}\,s$
step: $s=\dfrac{ {{m}}\times{{L:1}} }{ {{m+B}} }=$ **{{m*L/(m+B):2}} m**
```

**In one breath:** At rest and no push from outside: C stays.

## A product that is an arrow

```ng-figure
id: cross
title: The vector product
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="Arrows a and b in a flat plane with the angle theta; a cross b stands upright on the plane" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,150L230,150L300,104L130,104Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.14"/><path d="M130,140L218,140" stroke-width="2.4"/><path d="M226,140L218,143.6L218,136.4Z" stroke="none" fill="currentColor"/><path d="M130,140L178.8,115.6" stroke-width="2.4"/><path d="M186,112L180.5,118.8L177.2,112.4Z" stroke="none" fill="currentColor"/><path d="M130,140L130,38" stroke-width="2.8" class="u"/><path d="M130,30L133.6,38L126.4,38Z" stroke="none" class="uf" fill="currentColor"/><path d="M130,140L130,182" stroke-width="1.4"/><path d="M130,190L126.4,182L133.6,182Z" stroke="none" fill="currentColor"/><path d="M130,128h10v12" stroke-width="1"/><path d="M164,140L163.9,138.2L163.7,136.4L163.3,134.6L162.7,132.8L161.9,131.1L161.1,129.4" stroke-width="1.4"/><path d="M158.3,124.1L164.6,127.6L157.5,131.3Z" stroke="none" fill="currentColor"/><text x="240" y="144" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="199" y="124" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">b</text><text x="174" y="135" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="112" y="30" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a × b</text><text x="172" y="190" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">b × a</text><path d="M113.1,66.1L114.4,67L116.2,67.9L118.4,68.6L121,69.2L123.8,69.6L126.9,69.9L130,70L133.1,69.9L136.2,69.6L139,69.2L141.6,68.6L143.8,67.9L145.6,67L146.9,66.1" stroke-width="1.8"/><path d="M151.8,62.6L149.2,69.3L144.6,62.8Z" stroke="none" fill="currentColor"/><text x="196" y="60" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">fingers: a to b</text><text x="196" y="76" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">thumb: a × b</text>
</svg>
caption: a × b stands at right angles to both.
part: 205, 140 | First arrow a | Point the fingers of the right hand along it.
part: 130, 92 | a × b | The thumb, when the fingers curl from a to b through the smaller angle.
part: 92, 138 | Plane of a and b | The product is never in this plane.
part: 130, 176 | b × a | Same size, opposite direction.
```

Turning has a size **and** an axis. For that arrows are multiplied in a second way: the **vector product** or **[[cross product|cross-product]]**.

:::formula Vector product
$$|\vec a\times\vec b|=ab\sin\theta$$

Direction: at right angles to both, by the right-hand rule
:::

Order matters: $\vec b\times\vec a=-\vec a\times\vec b$. Parallel arrows give **zero**, also $\vec a\times\vec a=0$.

```ng-mnemonic
id: curl-thumb
title: Direction of a cross product
trick: **Fingers** follow the turn, the **thumb** tells the arrow
meaning: Curl the right hand from the first vector to the second; the thumb is the product.
prompt: Which hand, and how, gives the direction of a × b?
```

```ng-fill
id: dotcross-fill
title: Dot or cross?
cols: Question | Dot | Cross
row: result | [[number]] | [[arrow]]
row: parallel arrows | [[AB]] | [[0]]
row: right angle | [[0]] | [[AB]]
row: order | [[no matter]] | [[changes sign]]
```

**In one breath:** Size ab sin θ, direction by the right hand.

## The cross product from components

<figure class="fig" id="cycle">
<svg viewBox="0 0 340 150" role="img" aria-label="i, j and k on a circle: along the arrows the product is plus, against them minus" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="100" cy="28" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><text x="100" y="33" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">î</text><circle cx="143.3" cy="103" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><text x="143.3" y="108" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ĵ</text><circle cx="56.7" cy="103" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><text x="56.7" y="108" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">k̂</text><path d="M118.7,31.6L126.5,35.6L133.5,40.8L139.4,47.2L144.1,54.5L147.6,62.5L149.5,71L150,79.7" stroke-width="2" class="u"/><path d="M150.3,85.7L146,80L154,79.5Z" stroke="none" class="uf" fill="currentColor"/><path d="M130.8,117.4L123.5,122.1L115.5,125.6L107,127.5L98.3,128L89.6,126.9L81.3,124.4L73.5,120.4" stroke-width="2" class="u"/><path d="M68.2,117.7L75.3,116.8L71.7,124Z" stroke="none" class="uf" fill="currentColor"/><path d="M50.5,85L50.1,75.1L51.6,65.3L55.1,56.1L60.2,47.7L67,40.5L75,34.7" stroke-width="2" class="u"/><path d="M79.9,31.2L77.3,37.9L72.7,31.4Z" stroke="none" class="uf" fill="currentColor"/><text x="256" y="42" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">with the arrows: +</text><text x="256" y="62" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">î × ĵ = k̂</text><text x="256" y="96" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">against them: −</text><text x="256" y="116" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ĵ × î = −k̂</text>
</svg>
<figcaption>Go round with the arrows: plus. Against them: minus.</figcaption>
</figure>

All nine products of the parts fit into one determinant:

:::formula Cross product as a determinant
$$\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\a_x&a_y&a_z\\b_x&b_y&b_z\end{vmatrix}$$
:::

:::skeleton Product of two given vectors
$\vec a=2\hat i-\hat j+\hat k,\quad\vec b=\hat i+3\hat j-2\hat k$

$\hat i$: (−1)(−2) − (1)(3) = −1

$\hat j$: −[(2)(−2) − (1)(1)] = 5

$\hat k$: (2)(3) − (−1)(1) = 7

$$\boxed{\vec a\times\vec b=-\hat i+5\hat j+7\hat k}$$

**Test:** a · (a × b) = −2 − 5 + 7 = 0.
:::

```ng-numerical
id: cross-num
title: Cross product in a plane
question: Find the $\hat k$ component of $\vec a\times\vec b$ for $\vec a={{a}}\,\hat i+{{b}}\,\hat j$ and $\vec b={{c}}\,\hat i+{{d}}\,\hat j$.
var: a | 1 | 6 | 1
var: b | 1 | 4 | 1
var: c | 1 | 4 | 1
var: d | 5 | 9 | 1
answer: a*d-b*c
dp: 0
tol: 1
step: $a_xb_y-a_yb_x={{a}}\times{{d}}-{{b}}\times{{c}}$
step: $=$ **{{a*d-b*c}}**
```

**In one breath:** i → j → k → i is plus; the middle term of the determinant has a minus.

## What it measures: an area

<figure class="fig" id="area">
<svg viewBox="0 0 340 160" role="img" aria-label="Parallelogram with sides a and b: its height is b sin theta, its area is the size of a cross b" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,126L210,126L280,46L120,46Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.16"/><path d="M50,126L202,126" stroke-width="2.4"/><path d="M210,126L202,129.6L202,122.4Z" stroke="none" fill="currentColor"/><path d="M50,126L113.7,53" stroke-width="2.4"/><path d="M119,47L116.4,55.4L111,50.7Z" stroke="none" fill="currentColor"/><path d="M120,48L120,126" stroke-width="4" stroke="#E0B400"/><path d="M120,116h-10v10" stroke-width="1"/><path d="M84,126L83.8,122.1L83.1,118.2L81.9,114.4L80.4,110.7L78.4,107.3L76,104.1" stroke-width="1.3"/><path d="M72.5,99.3L79.3,101.8L72.8,106.5Z" stroke="none" fill="currentColor"/><text x="96" y="114" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="130" y="146" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="72" y="78" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">b</text><text x="120" y="34" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">b sin θ</text><path d="M210,126L120,46" stroke-width="1" stroke-dasharray="4 3"/>
</svg>
<figcaption>Base a, height b sin θ.</figcaption>
</figure>

ab sin θ is base × height of the parallelogram:

- parallelogram: area = |a × b|
- triangle: area = ½ |a × b|
- the box on a, b, c: volume = |a · (b × c)|, base area times height.

:::tip Two sides of a triangle
Take both sides as arrows from the **same** corner, then half the product.
:::

```ng-explain
id: area-check
prompt: Two sides of a triangle are î + 2ĵ + 2k̂ and 2î − ĵ (metres). Find its area.
lines: 2
answer: The cross product is 2î + 4ĵ − 5k̂, of size √45 = 6.7. Half of it: about 3.4 m².
```

**In one breath:** The cross product is the area between two arrows.

## One ω for the whole body

<figure class="fig" id="speeds">
<svg viewBox="0 0 340 150" role="img" aria-label="On one turning bar the speed grows with the distance from the axis: at one, two and three metres" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="40" y="96" width="250" height="12" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="52" cy="102" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.9"/><path d="M128,96L128,80" stroke-width="2.4"/><path d="M128,72L131.6,80L124.4,80Z" stroke="none" fill="currentColor"/><circle cx="128" cy="102" r="3.5" fill="currentColor" stroke="none"/><path d="M204,96L204,56" stroke-width="2.4"/><path d="M204,48L207.6,56L200.4,56Z" stroke="none" fill="currentColor"/><circle cx="204" cy="102" r="3.5" fill="currentColor" stroke="none"/><path d="M280,96L280,32" stroke-width="2.4"/><path d="M280,24L283.6,32L276.4,32Z" stroke="none" fill="currentColor"/><circle cx="280" cy="102" r="3.5" fill="currentColor" stroke="none"/><path d="M52,96L280,24" stroke-width="1" stroke-dasharray="4 3"/><text x="128" y="130" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 m</text><text x="204" y="130" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 m</text><text x="280" y="130" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 m</text><text x="52" y="130" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">axis</text><text x="110" y="70" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="184" y="48" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2v</text><text x="260" y="24" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3v</text>
</svg>
<figcaption>One turning bar: same ω, different v.</figcaption>
</figure>

In one second every point of a turning body goes through the same angle: the **[[angular velocity|angular-velocity]]** ω belongs to the whole body. The speed does not.

:::formula Speed of a point
$$v=\omega r$$

ω in rad s⁻¹, r = distance from the axis
:::

One turn is 2π [[radians|radian]], so n turns a minute give ω = 2πn/60.

```ng-numerical
id: fan-num
title: The tip of a fan blade
question: A fan makes {{n}} turns a minute. How fast is the tip of a blade, {{r}} m from the axis?
var: n | 150 | 360 | 30
var: r | 0.4 | 0.7 | 0.05
answer: 2*pi*n/60*r
unit: m s⁻¹
dp: 1
tol: 2
step: $\omega=\dfrac{2\pi\times{{n}}}{60}={{2*pi*n/60:1}}$ rad s⁻¹
step: $v=\omega r={{2*pi*n/60:1}}\times{{r:2}}=$ **{{2*pi*n/60*r:1}} m s⁻¹**
```

**In one breath:** ω is shared; v grows with the distance out.

## ω is an arrow too

```ng-figure
id: omega
title: The arrow of a rotation
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A turning disc: the arrow omega stands on the axis, r goes from the centre to P, v is the tangent at P" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<ellipse cx="150" cy="130" rx="100" ry="34" stroke-width="1.5" class="uf" fill="currentColor" fill-opacity="0.16"/><path d="M150,130L150,32" stroke-width="2.8" class="u"/><path d="M150,24L153.6,32L146.4,32Z" stroke="none" class="uf" fill="currentColor"/><path d="M150,164L150,190" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M150,130L232,149" stroke-width="4" stroke="#E0B400"/><circle cx="232" cy="149" r="4.5" fill="currentColor" stroke="none"/><circle cx="150" cy="130" r="3" fill="currentColor" stroke="none"/><path d="M232,149L282.7,125.4" stroke-width="2.4"/><path d="M290,122L284.3,128.6L281.2,122.1Z" stroke="none" fill="currentColor"/><path d="M99.2,142L106.6,145L115.6,147.5L125.7,149.3L136.6,150.5L148,151L159.4,150.8L170.6,149.8L181,148.2" stroke-width="2"/><path d="M186.9,147.3L181.6,152.1L180.4,144.2Z" stroke="none" fill="currentColor"/><text x="166" y="30" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ω</text><text x="204" y="130" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="240" y="170" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><text x="300" y="120" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text>
</svg>
caption: ω lies along the axis, not along the motion.
part: 150, 66 | Angular velocity ω | Fingers with the turning, thumb = ω.
part: 178, 137 | Position r | From the axis to the point P.
part: 264, 134 | Velocity v | Along the tangent, at right angles to ω and r.
```

The points move in all directions; only the axis is common to all. So the arrow ω lies **along the axis**, by the right-hand rule.

:::formula Velocity as a cross product
$$\vec v=\vec\omega\times\vec r$$
:::

```ng-explain
id: omega-check
prompt: The hands of a wall clock turn. Where does their ω point?
lines: 1
answer: Into the wall. Curl the right hand clockwise, as you look at the clock, and the thumb points away from you.
```

**In one breath:** ω lies along the axis, v = ω × r.

## Old equations in new clothes

**[[Angular acceleration|angular-acceleration]]** α = dω/dt is the change of ω per second. For constant α the equations of Chapter 2 return:

:::formula Rotation with constant angular acceleration
$$\omega=\omega_0+\alpha t$$

$$\theta=\omega_0t+\tfrac12\alpha t^2$$

$$\omega^2=\omega_0^2+2\alpha\theta$$
:::

:::skeleton A motor speeds up
From 600 to 1500 turns a minute in 10 s

ω₀ = 20π rad s⁻¹, ω = 50π rad s⁻¹

$$\alpha=\frac{50\pi-20\pi}{10}=3\pi\ \text{rad s}^{-2}$$

θ = 20π × 10 + ½ × 3π × 100 = 350π rad

$$\boxed{\frac{350\pi}{2\pi}=175\ \text{turns}}$$
:::

:::tip Turns are not radians
Change turns a minute into rad s⁻¹ first, and divide by 2π at the end.
:::

```ng-numerical
id: fanstop-num
title: The fan is switched off
question: A fan with ω₀ = {{w}} rad s⁻¹ comes to rest in {{t}} s. How many turns does it still make?
var: w | 20 | 40 | 2
var: t | 20 | 60 | 5
answer: w*t/(4*pi)
dp: 0
tol: 2
step: Average speed: $\theta=\tfrac12\times{{w}}\times{{t}}={{w*t/2:0}}$ rad
step: Turns: ${{w*t/2:0}}\div2\pi=$ **{{w*t/(4*pi):0}}**
```

**In one breath:** x, v, a become θ, ω, α.

## Why the handle is far from the hinge

<figure class="fig" id="door">
<svg viewBox="0 0 340 176" role="img" aria-label="A door seen from above with four equal pushes: at the hinge, in the middle, at the edge, and along the door towards the hinge" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,60H40V100H14Z" stroke-width="1.2" fill="currentColor" fill-opacity="0.25"/><circle cx="46" cy="80" r="6" fill="currentColor" stroke="none"/><path d="M46,80L290,80" stroke-width="7" class="u"/><path d="M46,130L46,100" stroke-width="2.6"/><path d="M46,92L49.6,100L42.4,100Z" stroke="none" fill="currentColor"/><path d="M168,130L168,98" stroke-width="2.6"/><path d="M168,90L171.6,98L164.4,98Z" stroke="none" fill="currentColor"/><path d="M284,130L284,98" stroke-width="2.6"/><path d="M284,90L287.6,98L280.4,98Z" stroke="none" fill="currentColor"/><path d="M334,80L306,80" stroke-width="2.6"/><path d="M298,80L306,76.4L306,83.6Z" stroke="none" fill="currentColor"/><path d="M46,40L284,40" stroke-width="4" stroke="#E0B400"/><path d="M284,40L284,72" stroke-width="1" stroke-dasharray="3 3"/><text x="166" y="30" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">longest arm</text><text x="46" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">none</text><text x="168" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half</text><text x="284" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">most</text><text x="318" y="66" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">none</text><text x="28" y="48" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hinge</text>
</svg>
<figcaption>Four equal pushes on one door, seen from above.</figcaption>
</figure>

Push a door at the hinge, or **along** the door: nothing. Push at the edge, straight across: it swings.

The turning effect is the **[[torque]]**, or **moment** of the force: force × arm. The arm is the shortest distance from the axis to the **line** of the force.

Now puzzle 3: the man has 200 N × 0.1 m = 20 N m, the child 30 N × 0.8 m = 24 N m. The **child** wins.

```ng-explain
id: door-check
prompt: Name two tools that work by a long arm, and one place where you make the arm short on purpose.
lines: 2
answer: For example a spanner and a door handle; short: you grip a heavy tray close to the body.
```

**In one breath:** Torque = force × arm.

## Torque as a cross product

```ng-figure
id: torque
title: A force on a spanner
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="A spanner on a nut O: force F at the end at the angle theta; the gold arm is the distance from O to the line of the force" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="70" cy="120" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M84,112L236,112L236,128L84,128Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="70" cy="120" r="3.5" fill="currentColor" stroke="none"/><circle cx="236" cy="120" r="3.5" fill="currentColor" stroke="none"/><path d="M236,120L288.7,57.2" stroke-width="2.8"/><path d="M293.9,51.1L291.5,59.5L286,54.9Z" stroke="none" fill="currentColor"/><path d="M236,120L155.8,215.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M70,120L167.4,201.7" stroke-width="4" stroke="#E0B400"/><path d="M236,120L310,120" stroke-width="1" stroke-dasharray="4 3"/><path d="M268,120L267.7,115.4L266.7,110.8L265,106.5L262.7,102.4L259.9,98.7L256.6,95.5" stroke-width="1.3"/><path d="M252.3,91.3L259.4,92.6L253.8,98.4Z" stroke="none" fill="currentColor"/><text x="278" y="112" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="94" y="98" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="150" y="104" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="303.9" y="55.1" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="96" y="176" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r⊥</text><path d="M61.1,95.6L57,97.5L53.3,100.1L50.1,103.3L47.5,107L45.6,111.1L44.4,115.5L44,120L44.4,124.5L45.6,128.9L47.5,133L50.1,136.7L53.3,139.9" stroke-width="1.8"/><path d="M57.5,144.2L50.5,142.7L56.1,137.1Z" stroke="none" fill="currentColor"/>
</svg>
caption: The gold arm meets the line of the force at a right angle.
part: 128, 120 | Position r | From O to the point where the force acts.
part: 270, 80 | Force F | It makes the angle θ with r.
part: 135, 173 | Arm r⊥ | r sin θ, the shortest way to the line of F.
```

:::formula Torque
$$\vec\tau=\vec r\times\vec F\qquad\tau=rF\sin\theta$$

Unit: N m. Dimensions: [ML²T⁻²]
:::

Read it as F × **arm** (r sin θ), or as r × **the part of F across it** (F sin θ). It is zero if the line of the force passes through O.

It has the dimensions of work, but torque is an arrow, work a number. So write N m, never joule.

```ng-video
id: video-torque
title: Cross product and torque | Moments, torque, and angular momentum | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=s38l6nmTrvM
channel: Khan Academy
note: Then draw r and F for a door handle and find the direction of the torque with your right hand.
```

```ng-graph
id: torque-graph
title: Which angle turns best?
x: angle (degrees) | 0 | 180
y: torque (N m) | 0 | 30
curve: torque | r*F*sin(x*pi/180)
slider: r | r (m) | 0.1 | 0.3 | 0.05 | 0.2
slider: F | force (N) | 20 | 100 | 10 | 80
preset: short spanner | r=0.1, F=80
preset: long spanner | r=0.3, F=80
note: Best at 90°. Even at 60° or 120° still 87 % is left, but near 0° and 180° nearly nothing.
```

```ng-explain
id: torque-check
prompt: A force F = 2î + 3ĵ − k̂ (N) acts at r = î − ĵ + 2k̂ (m). Find the torque about the origin.
lines: 2
answer: î: (−1)(−1) − (2)(3) = −5. ĵ: −[(1)(−1) − (2)(2)] = 5. k̂: (1)(3) − (−1)(2) = 5. So τ = (−5î + 5ĵ + 5k̂) N m.
```

```ng-draw
id: draw-torque
title: Draw force, position and arm
svg: ref: notes#torque
time: 4
```

**In one breath:** τ = r × F, size r F sin θ.

## Momentum with an arm

Momentum gets an arm in the same way. **[[Angular momentum|angular-momentum]]** of a particle about O:

:::formula Angular momentum of a particle
$$\vec l=\vec r\times\vec p\qquad l=mvr\sin\theta$$

Unit: kg m² s⁻¹
:::

<figure class="fig" id="lpart">
<svg viewBox="0 0 340 160" role="img" aria-label="A particle moves on a straight line past the point O; its distance d from O to the line stays the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,40L326,40" stroke-width="1" stroke-dasharray="5 4"/><circle cx="70" cy="40" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M78,40L108,40" stroke-width="2.4"/><path d="M116,40L108,43.6L108,36.4Z" stroke="none" fill="currentColor"/><path d="M170,130L70,40" stroke-width="1.2"/><circle cx="170" cy="40" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M178,40L208,40" stroke-width="2.4"/><path d="M216,40L208,43.6L208,36.4Z" stroke="none" fill="currentColor"/><path d="M170,130L170,40" stroke-width="1.2"/><circle cx="250" cy="40" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M258,40L288,40" stroke-width="2.4"/><path d="M296,40L288,43.6L288,36.4Z" stroke="none" fill="currentColor"/><path d="M170,130L250,40" stroke-width="1.2"/><path d="M170,130L170,46" stroke-width="4" stroke="#E0B400"/><circle cx="170" cy="130" r="4" fill="currentColor" stroke="none"/><text x="184" y="142" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="182" y="92" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><text x="106" y="98" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="226" y="98" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="90" y="26" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mv</text><path d="M170,50h8v-10" stroke-width="1"/>
</svg>
<figcaption>r changes, the arm d does not.</figcaption>
</figure>

Even on a **straight** path a body has angular momentum about a point beside it. In steady motion l = mvd is constant: no force, no torque, no change.

```ng-numerical
id: lpart-num
title: A car passes a tree
question: A car of {{m}} kg goes straight at {{v}} m s⁻¹. The road passes {{d}} m from a tree. What is its angular momentum about the tree?
var: m | 800 | 1200 | 100
var: v | 10 | 25 | 5
var: d | 4 | 10 | 1
answer: m*v*d
unit: kg m² s⁻¹
dp: 0
tol: 1
step: $l=mvd={{m}}\times{{v}}\times{{d}}$
step: $l=$ **{{m*v*d:0}} kg m² s⁻¹**, from far away to far away
```

**In one breath:** l = momentum × arm, also on a straight road.

## Torque changes angular momentum

By the product rule:

$$\frac{d\vec l}{dt}=\frac{d\vec r}{dt}\times\vec p+\vec r\times\frac{d\vec p}{dt}$$

The first term is v × mv: parallel arrows, so zero. In the second, dp/dt = F.

:::formula Newton’s second law for turning
$$\frac{d\vec l}{dt}=\vec\tau$$
:::

```ng-derive
id: derive-l
title: Show that torque is the rate of change of angular momentum
prompt: Prove that the rate of change of the angular momentum of a particle equals the torque on it.
time: 5
check: $\vec l=\vec r\times\vec p$ and the product rule: $\dfrac{d\vec l}{dt}=\dfrac{d\vec r}{dt}\times\vec p+\vec r\times\dfrac{d\vec p}{dt}$ | 1
check: $\dfrac{d\vec r}{dt}\times\vec p=\vec v\times m\vec v=0$ | 1
check: $\dfrac{d\vec p}{dt}=\vec F$, so $\dfrac{d\vec l}{dt}=\vec r\times\vec F=\vec\tau$ | 1
```

```ng-explain
id: planet-check
prompt: The Sun’s pull on a planet always points to the Sun. What follows for the planet’s angular momentum about the Sun?
lines: 2
answer: The line of the force passes through the Sun, so the torque is zero and l stays constant. That is why a planet is faster when it is nearer.
```

**In one breath:** Force changes p, torque changes l.

## Forces inside cannot turn it

<figure class="fig" id="pair">
<svg viewBox="0 0 340 150" role="img" aria-label="Two particles push each other along the line that joins them; both forces have the same arm from O and turn opposite ways" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,58L320,58" stroke-width="1" stroke-dasharray="5 4"/><circle cx="120" cy="58" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="230" cy="58" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M133,58L156,58" stroke-width="2.6"/><path d="M164,58L156,61.6L156,54.4Z" stroke="none" fill="currentColor"/><path d="M217,58L194,58" stroke-width="2.6"/><path d="M186,58L194,54.4L194,61.6Z" stroke="none" fill="currentColor"/><circle cx="175" cy="126" r="4" fill="currentColor" stroke="none"/><path d="M175,126L175,60" stroke-width="4" stroke="#E0B400"/><text x="190" y="136" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="142" y="44" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="206" y="44" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−F</text><text x="262" y="104" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same arm,</text><text x="262" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">opposite turn</text>
</svg>
<figcaption>One line, one arm, two opposite torques.</figcaption>
</figure>

For a system add all l to the total L. Internal forces cancel again: each pair is equal, opposite **and on one line**, so both have the same arm.

:::formula Law of rotation for a system
$$\frac{d\vec L}{dt}=\vec\tau_{\text{ext}}$$

No external torque: $\vec L$ = constant
:::

This is the **conservation of angular momentum**.

```ng-explain
id: pair-check
prompt: Two particles of mass m run with speed v in opposite directions on parallel lines a distance d apart. Find L about any point between the lines.
lines: 2
answer: Arms x and d − x, both turning the same way: L = mvx + mv(d − x) = mvd. The place of the point drops out.
```

**In one breath:** Only torque from outside changes L.

## Two conditions for rest

A rigid body is in mechanical **[[equilibrium]]** when neither its velocity nor its rotation changes. That takes **two** balances:

:::formula Equilibrium of a rigid body
$$\sum\vec F=0\quad\text{(translation)}$$

$$\sum\vec\tau=0\quad\text{(rotation)}$$
:::

One does not include the other:

<figure class="fig" id="couple">
<svg viewBox="0 0 340 170" role="img" aria-label="Left: two equal forces in the same direction move a rod without turning it. Right: two equal opposite forces turn it without moving it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="82" width="130" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M25,82L25,48" stroke-width="2.6"/><path d="M25,40L28.6,48L21.4,48Z" stroke="none" fill="currentColor"/><path d="M145,82L145,48" stroke-width="2.6"/><path d="M145,40L148.6,48L141.4,48Z" stroke="none" fill="currentColor"/><circle cx="85" cy="87" r="3" fill="currentColor" stroke="none"/><text x="85" y="124" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">moves, no turn</text><path d="M170,16L170,150" stroke-width="0.8" stroke-dasharray="2 4"/><rect x="192" y="82" width="130" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M197,92L197,126" stroke-width="2.6"/><path d="M197,134L193.4,126L200.6,126Z" stroke="none" fill="currentColor"/><path d="M317,82L317,48" stroke-width="2.6"/><path d="M317,40L320.6,48L313.4,48Z" stroke="none" fill="currentColor"/><circle cx="257" cy="87" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M285.2,76.7L283,72L280,67.7L276.3,64L272,61L267.3,58.8L262.2,57.5L257,57L251.8,57.5L246.7,58.8L242,61L237.7,64L234,67.7L231,72" stroke-width="1.8"/><path d="M227.6,76.9L227.7,69.7L234.3,74.3Z" stroke="none" fill="currentColor"/><text x="252" y="124" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">turns, no move</text><text x="25" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="145" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="317" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="197" y="152" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text>
</svg>
<figcaption>Left: torques balance, forces do not. Right: the other way round.</figcaption>
</figure>

In one plane that makes three equations: forces along x, along y, and torques about **any one** point.

```ng-explain
id: eq-check
prompt: A ceiling fan turns steadily. Is it in equilibrium?
lines: 2
answer: Yes. ω does not change, so the net torque is zero: the motor’s torque just balances air and friction. Equilibrium does not mean rest.
```

**In one breath:** Forces add to zero, and torques add to zero.

## The couple

Two equal, opposite forces on **different** lines form a **[[couple]]**. The net force is zero, so C stays; the body only turns.

:::formula Moment of a couple
$$\tau=F\times d$$

d = distance between the two lines
:::

It is the same about every point. With O between the lines, x from the first: Fx + F(d − x) = Fd.

<aside class="side-note"><b>Side note:</b> A couple opens a bottle cap, and the Earth’s field turns a compass needle with one.</aside>

```ng-numerical
id: couple-num
title: Both hands on the wheel
question: Two hands push with {{F}} N each, in opposite directions, on a steering wheel {{d}} cm across. What is the moment of the couple?
var: F | 10 | 40 | 5
var: d | 30 | 45 | 5
answer: F*d/100
unit: N m
dp: 1
tol: 1
step: One force × distance between the lines: ${{F}}\times{{d/100:2}}$
step: $\tau=$ **{{F*d/100:1}} N m**
```

**In one breath:** A couple turns without pushing away.

## The lever

```ng-figure
id: lever
title: Principle of moments
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="A lever: heavy load close to the fulcrum, small effort far from it, the support pushes up" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,96L310,96" stroke-width="7" class="u"/><path d="M110,100L94,134H126Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.4"/><rect x="38" y="64" width="28" height="28" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M52,96L52,144" stroke-width="3"/><path d="M52,152L48.4,144L55.6,144Z" stroke="none" fill="currentColor"/><path d="M300,96L300,120" stroke-width="2.2"/><path d="M300,128L296.4,120L303.6,120Z" stroke="none" fill="currentColor"/><path d="M110,96L110,42" stroke-width="2.4"/><path d="M110,34L113.6,42L106.4,42Z" stroke="none" fill="currentColor"/><path d="M52,164L110,164" stroke-width="4" stroke="#E0B400"/><path d="M110,164L300,164" stroke-width="4" stroke="#E0B400"/><path d="M110,136L110,170" stroke-width="1"/><path d="M52,156L52,170" stroke-width="1"/><path d="M300,132L300,170" stroke-width="1"/><text x="80" y="182" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d₁</text><text x="206" y="182" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d₂</text><text x="30" y="150" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F₁</text><text x="322" y="134" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F₂</text><text x="124" y="38" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text>
</svg>
caption: A small force far out balances a big one close in.
part: 110, 122 | Fulcrum | Torques are taken about this point.
part: 52, 128 | Load | F₁ with the short arm d₁.
part: 300, 112 | Effort | F₂ with the long arm d₂.
part: 110, 62 | Reaction R | F₁ + F₂, but no arm: no torque.
```

A **[[lever]]** turns about a **[[fulcrum]]**. The torques balance:

:::formula Principle of moments
$$d_1F_1=d_2F_2$$

load arm × load = effort arm × effort
:::

The **[[mechanical advantage|mechanical-advantage]]** is F₁/F₂ = d₂/d₁. Above 1, a small effort lifts a large load, but over a longer way.

```ng-numerical
id: lever-num
title: Lifting a stone
question: A stone of {{W}} N presses on a bar {{a}} cm from the fulcrum. You push on the other side, {{b}} cm from it. What force do you need?
var: W | 300 | 900 | 50
var: a | 10 | 30 | 5
var: b | 100 | 150 | 10
answer: W*a/b
unit: N
dp: 0
tol: 1
step: ${{W}}\times{{a}}=F\times{{b}}$
step: $F=$ **{{W*a/b:0}} N**
```

**In one breath:** Arm × force on one side = arm × force on the other.

## The lever in your arm

```ng-figure
id: elbow
title: Holding 5 kg
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="A bent arm: elbow, biceps pulling up 4 cm from the elbow, a load in the hand 35 cm from it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M66,20L92,20L88,128L62,128Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.16"/><path d="M62,122L300,120L304,136L62,148Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.16"/><path d="M90,30Q120,70 106,124L98,124Q96,70 88,32Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.55"/><circle cx="72" cy="134" r="5" fill="currentColor" stroke="none"/><path d="M104,124L104,66" stroke-width="3"/><path d="M104,58L107.6,66L100.4,66Z" stroke="none" fill="currentColor"/><rect x="282" y="84" width="34" height="34" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><text x="299" y="106" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 kg</text><path d="M300,136L300,168" stroke-width="2.6"/><path d="M300,176L296.4,168L303.6,168Z" stroke="none" fill="currentColor"/><path d="M166,136L166,156" stroke-width="1.8"/><path d="M166,164L162.4,156L169.6,156Z" stroke="none" fill="currentColor"/><path d="M72,186L104,186" stroke-width="4" stroke="#E0B400"/><path d="M104,186L300,186" stroke-width="2" stroke="#E0B400"/><path d="M72,142L72,190" stroke-width="1"/><path d="M104,130L104,190" stroke-width="1"/><text x="88" y="203" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 cm</text><text x="212" y="203" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">35 cm from the elbow</text><text x="126" y="66" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="200" y="167" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">15 N</text><text x="322" y="170" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">50 N</text>
</svg>
caption: Not to scale. The muscle has the short arm.
part: 72, 134 | Elbow joint | The fulcrum. Its own force has no arm.
part: 104, 84 | Biceps | Pulls up only 4 cm from the joint.
part: 166, 148 | Weight of the forearm | 15 N, 15 cm from the joint.
part: 300, 150 | Load | 50 N, 35 cm from the joint.
```

Torques about the elbow, in N cm:

$$F\times4=50\times35+15\times15$$

$$\boxed{F\approx494\ \text{N}}$$

That is almost the weight of a 50 kg person, to hold 5 kg! In exchange the hand moves far when the muscle shortens by a centimetre.

<aside class="side-note"><b>Side note:</b> The muscles along the spine have an arm of only about 5 cm. So lift with bent knees and the load close to the body.</aside>

```ng-explain
id: elbow-check
prompt: What force does the upper arm bone put on the forearm at the elbow?
lines: 2
answer: Forces must balance too. Up: 494 N. Down: 50 + 15 = 65 N. So the bone pushes down with 494 − 65 = 429 N.
```

**In one breath:** Muscles pull with a short arm, so they pull hard.

## The centre of gravity

<figure class="fig" id="hang">
<svg viewBox="0 0 340 180" role="img" aria-label="A card of odd shape hung from A and then from B: the plumb lines cross at the centre of gravity G" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,54L88,34L140,60L150,112L100,146L52,120Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="88" cy="42" r="3.5" fill="currentColor" stroke="none"/><path d="M88,18L88,166" stroke-width="1.4" stroke-dasharray="5 3"/><path d="M48,66L142,118" stroke-width="1.2" stroke-dasharray="2 4"/><circle cx="88" cy="88.1" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="106" y="86" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">G</text><text x="76" y="30" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="58" y="64" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><rect x="82" y="160" width="12" height="12" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M258.5,14.9L299.3,47.2L301.8,105.3L261.2,139.3L207.2,112.1L206.6,57.5Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="252" cy="30" r="3.5" fill="currentColor" stroke="none"/><path d="M252,12L252,166" stroke-width="1.4" stroke-dasharray="5 3"/><rect x="246" y="160" width="12" height="12" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M292.3,51.1L206.6,98.7" stroke-width="1.2" stroke-dasharray="2 4"/><circle cx="252" cy="73.5" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="238" y="89.5" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">G</text><text x="266" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="310.3" y="45.1" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text>
</svg>
<figcaption>Hang it twice. G is where the lines cross.</figcaption>
</figure>

About one point G the torques of all the little weights add up to zero: the **[[centre of gravity|centre-of-gravity]]**. Support a body there and it balances; for torques you may put its whole weight there.

Where g is the same for all parts, G is the centre of mass. The ideas still differ: C needs only the masses, G needs gravity too.

Hang a card from a corner: at rest G is straight below the pin. Draw that line, then use another corner.

```ng-explain
id: hang-check
prompt: Why must G lie below the pin when the card hangs at rest?
lines: 2
answer: Otherwise the weight would have an arm about the pin and turn the card. Only straight below the pin is the arm zero.
```

**In one breath:** At G the torques of all the little weights cancel.

## A bar on two supports

```ng-steps
id: barsteps
title: Three steps to every support force
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="The same bar in three steps: weights, then support forces, then the arms measured from the left support" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><rect x="30" y="84" width="280" height="9" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M58.0,94l-9,16h18Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M282.0,94l-9,16h18Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M170,93L170,116" stroke-width="2.2"/><path d="M170,124L166.4,116L173.6,116Z" stroke="none" fill="currentColor"/><path d="M114,93L114,112" stroke-width="1.2"/><rect x="103" y="112" width="22" height="18" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="170" cy="88.5" r="4" fill="currentColor" stroke="none"/><text x="114" y="146" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">40 N</text><text x="174" y="140" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">20 N</text><text x="170" y="74" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">G</text></g><g data-step="2"><path d="M58,84L58,48" stroke-width="2.4"/><path d="M58,40L61.6,48L54.4,48Z" stroke="none" fill="currentColor"/><path d="M282,84L282,48" stroke-width="2.4"/><path d="M282,40L285.6,48L278.4,48Z" stroke="none" fill="currentColor"/><text x="58" y="32" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R₁</text><text x="282" y="32" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R₂</text></g><g data-step="3"><path d="M58,162L114,162" stroke-width="4" stroke="#E0B400"/><text x="122" y="166" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">20 cm</text><path d="M58,180L170,180" stroke-width="4" stroke="#E0B400"/><text x="178" y="184" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">40 cm</text><path d="M58,198L282,198" stroke-width="4" stroke="#E0B400"/><text x="290" y="202" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">80 cm</text></g>
</svg>
step: Draw **all weights**: the bar’s own 20 N at its middle G, and the load of 40 N.
step: Draw the **unknown forces** R₁ and R₂ at the supports.
step: Take torques about **one support**. Its own force has no arm, so one unknown drops out. Arms: 20, 40 and 80 cm.
```

:::skeleton The support forces
**About the left support:**

80 R₂ = 40 × 20 + 20 × 40 = 1600

$$\boxed{R_2=20\ \text{N}}$$

**Forces:** R₁ + R₂ = 60 N

$$\boxed{R_1=40\ \text{N}}$$
:::

```ng-explain
id: bar-check
prompt: Where must the 40 N load hang so that both supports carry 30 N?
lines: 1
answer: In the middle, at the 50 cm mark. Then everything is symmetric.
```

**In one breath:** All weights, all supports, torques about one of them.

## The ladder on a smooth wall

```ng-figure
id: ladder
title: Four forces on a ladder
svg:
<svg viewBox="0 0 340 226" role="img" aria-label="A ladder leans on a smooth wall: weight in the middle, wall pushes sideways at the top, floor pushes up and friction acts towards the wall at the foot" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M250,14L250,196" stroke-width="2"/><path d="M250,26l7,-7M250,38l7,-7M250,50l7,-7M250,62l7,-7M250,74l7,-7M250,86l7,-7M250,98l7,-7M250,110l7,-7M250,122l7,-7M250,134l7,-7M250,146l7,-7M250,158l7,-7M250,170l7,-7M250,182l7,-7M250,194l7,-7" stroke-width="0.7"/><path d="M30,196L250,196" stroke-width="1.6"/><path d="M32,202L38,196M44,202L50,196M56,202L62,196M68,202L74,196M80,202L86,196M92,202L98,196M104,202L110,196M116,202L122,196M128,202L134,196M140,202L146,196M152,202L158,196M164,202L170,196M176,202L182,196M188,202L194,196M200,202L206,196M212,202L218,196M224,202L230,196M236,202L242,196" stroke-width="0.7"/><path d="M116,196L250,32" stroke-width="5" class="u"/><path d="M250,32L204,32" stroke-width="2.6"/><path d="M196,32L204,28.4L204,35.6Z" stroke="none" fill="currentColor"/><path d="M183,114L183,160" stroke-width="2.6"/><path d="M183,168L179.4,160L186.6,160Z" stroke="none" fill="currentColor"/><path d="M116,196L116,142" stroke-width="2.6"/><path d="M116,134L119.6,142L112.4,142Z" stroke="none" fill="currentColor"/><path d="M116,196L156,196" stroke-width="2.8"/><path d="M164,196L156,199.6L156,192.4Z" stroke="none" fill="currentColor"/><text x="190" y="26" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F₁</text><text x="198" y="166" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><text x="102" y="140" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="176" y="188" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="100" y="192" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="264" y="30" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="272" y="204" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><path d="M116,216L250,216" stroke-width="1"/><path d="M116,212L116,220" stroke-width="1"/><path d="M250,212L250,220" stroke-width="1"/><text x="183" y="213" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.5 m</text><path d="M276,32L276,190" stroke-width="1"/><path d="M272,32L280,32" stroke-width="1"/><path d="M272,190L280,190" stroke-width="1"/><text x="300" y="114" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 m</text><text x="66" y="60" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">length 2.5 m</text>
</svg>
caption: The smooth wall can only push sideways. W = 200 N.
part: 220, 32 | Wall, F₁ | At right angles to the wall: no friction there.
part: 183, 142 | Weight W | At the middle of the ladder.
part: 116, 158 | Floor, N | Carries the whole weight.
part: 141, 196 | Friction F | Towards the wall; it stops the foot from sliding out.
```

:::skeleton Forces on the ladder
**Up and down:** N = W = 200 N

**Sideways:** F = F₁

**Torques about the foot A:** W has the arm 0.75 m, F₁ the arm 2 m

$$2F_1=0.75\times200$$

$$\boxed{F_1=F=75\ \text{N}}$$

**Floor in all:** √(200² + 75²) = 214 N, at tan⁻¹(200/75) = 69° to the floor
:::

<aside class="side-note"><b>Side note:</b> Friction must supply 75 N, so μ must be at least 75/200 = 0.38.</aside>

```ng-draw
id: draw-ladder
title: Draw the ladder with its forces
svg: ref: notes#ladder
time: 6
```

```ng-explain
id: ladder-check
prompt: A man climbs the ladder. Why does it grow more dangerous the higher he gets?
lines: 2
answer: The arm of his weight about the foot grows, so F₁ grows, and friction must grow with it. N stays the same, and so does the limit μN.
```

**In one breath:** N against the weight, friction against the wall.

## The mass of rotation

What replaces mass when a body turns? Add the kinetic energies of all its bits:

$$K=\sum\tfrac12m_i(\omega r_i)^2=\tfrac12\Big(\sum m_ir_i^2\Big)\omega^2$$

:::formula Moment of inertia
$$I=\sum m_ir_i^2\qquad K=\tfrac12I\omega^2$$

Unit: kg m²
:::

The **[[moment of inertia|moment-of-inertia]]** says how hard it is to start or stop the turning.

<figure class="fig" id="inertia">
<svg viewBox="0 0 340 170" role="img" aria-label="Two rods with the same two masses: near the axis easy to turn, far from it hard" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M4,90L156,90" stroke-width="3"/><circle cx="56" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="104" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M80,90L92,90" stroke-width="4" stroke="#E0B400"/><circle cx="80" cy="90" r="4" fill="currentColor" stroke="none"/><path d="M105,46.7L97.1,43L88.7,40.8L80,40L71.3,40.8L62.9,43L55,46.7" stroke-width="1.8"/><path d="M49.6,49.2L53.3,43.1L56.7,50.3Z" stroke="none" fill="currentColor"/><path d="M174,90L326,90" stroke-width="3"/><circle cx="178" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="322" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M250,90L310,90" stroke-width="4" stroke="#E0B400"/><circle cx="250" cy="90" r="4" fill="currentColor" stroke="none"/><path d="M275,46.7L267.1,43L258.7,40.8L250,40L241.3,40.8L232.9,43L225,46.7" stroke-width="1.8"/><path d="M219.6,49.2L223.3,43.1L226.7,50.3Z" stroke="none" fill="currentColor"/><text x="80" y="132" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">near: easy</text><text x="250" y="132" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">far: hard</text><text x="170" y="160" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">three times as far, nine times the inertia</text>
</svg>
<figcaption>Same masses, same rod.</figcaption>
</figure>

The distance is **squared**. So a body has no fixed I: another axis, another number.

```ng-numerical
id: inertia-num
title: Two weights on a light rod
question: Two balls of {{m}} kg sit on a light rod, each {{r}} m from the axis in the middle. It turns with {{w}} rad s⁻¹. Find the kinetic energy.
var: m | 0.5 | 2 | 0.5
var: r | 0.2 | 0.5 | 0.1
var: w | 5 | 20 | 5
answer: m*r*r*w*w
unit: J
dp: 1
tol: 2
step: $I=2\times{{m:1}}\times{{r:1}}^2={{2*m*r*r:2}}$ kg m²
step: $K=\tfrac12I\omega^2=$ **{{m*r*r*w*w:1}} J**
```

**In one breath:** I = Σmr²: far-out mass counts most.

## Ring, disc, rod, ball

<figure class="fig" id="shapes">
<svg viewBox="0 0 340 330" role="img" aria-label="Eight bodies of mass M with their axes and moments of inertia" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,20L44,104" stroke-width="1.3" stroke-dasharray="6 3"/><ellipse cx="44" cy="62" rx="32" ry="11" stroke-width="3"/><path d="M128,20L128,104" stroke-width="1.3" stroke-dasharray="6 3"/><ellipse cx="128" cy="62" rx="32" ry="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M212,14L212,108" stroke-width="1.3" stroke-dasharray="6 3"/><circle cx="212" cy="62" r="30" stroke-width="3"/><path d="M296,14L296,108" stroke-width="1.3" stroke-dasharray="6 3"/><circle cx="296" cy="62" r="30" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><text x="44" y="126" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ring</text><text x="44" y="144" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">MR²</text><text x="128" y="126" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">disc</text><text x="128" y="144" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½MR²</text><text x="212" y="126" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ring</text><text x="212" y="144" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½MR²</text><text x="296" y="126" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">disc</text><text x="296" y="144" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">¼MR²</text><path d="M44,170L44,264" stroke-width="1.3" stroke-dasharray="6 3"/><ellipse cx="44" cy="190" rx="24" ry="8" stroke-width="2"/><path d="M20,190L20,244" stroke-width="2"/><path d="M68,190L68,244" stroke-width="2"/><path d="M20,244A24,8 0 0 0 68,244" stroke-width="2"/><path d="M128,170L128,264" stroke-width="1.3" stroke-dasharray="6 3"/><path d="M104,190V244A24,8 0 0 0 152,244V190" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.3"/><ellipse cx="128" cy="190" rx="24" ry="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.45"/><path d="M212,170L212,264" stroke-width="1.3" stroke-dasharray="6 3"/><rect x="176" y="214" width="72" height="8" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M296,170L296,264" stroke-width="1.3" stroke-dasharray="6 3"/><circle cx="296" cy="218" r="30" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="44" y="286" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pipe</text><text x="44" y="304" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">MR²</text><text x="128" y="286" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">solid roller</text><text x="128" y="304" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½MR²</text><text x="212" y="286" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rod</text><text x="212" y="304" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ML²/12</text><text x="296" y="286" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ball</text><text x="296" y="304" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2MR²/5</text><text x="170" y="326" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Farther out on average: bigger number.</text>
</svg>
<figcaption>Dashed: the axis. Learn these eight.</figcaption>
</figure>

In a ring **all** the mass is at R, so I = MR². In a disc most of it is nearer: just half. You need not derive these values.

```ng-mnemonic
id: shell-solid
title: Ring or disc?
trick: **R**ing: **r**eally all out there, MR². **D**isc: **d**ivide by two.
meaning: Ring and pipe have all the mass at R. Disc and solid cylinder have half: ½MR².
prompt: Moments of inertia of a ring and of a disc about their own axes?
```

```ng-fill
id: shapes-fill
title: Say it before you tap
cols: Body and axis | I
row: ring, through the centre, at right angles to its plane | [[MR²]]
row: disc, same axis | [[½MR²]]
row: ring, along a diameter | [[½MR²]]
row: disc, along a diameter | [[¼MR²]]
row: thin rod, through the middle, across it | [[ML²/12]]
row: solid ball, along a diameter | [[2MR²/5]]
```

**In one breath:** Same M and R: the more mass outside, the bigger I.

## One distance for the whole body

Where would you have to put **all** the mass, in one point, to get the same I? That distance is the **[[radius of gyration|radius-of-gyration]]** k:

:::formula Radius of gyration
$$I=Mk^2\qquad k=\sqrt{\frac IM}$$
:::

Ring: k = R. Disc: k = R/√2 = 0.71 R. It does not depend on the mass.

A **[[flywheel]]** has a heavy rim on purpose: its large I smooths the jerks of an engine.

```ng-numerical
id: k-num
title: Radius of gyration of a ball
question: A solid ball has a radius of {{R}} cm. What is its radius of gyration about a diameter?
var: R | 5 | 30 | 5
answer: R*sqrt(0.4)
unit: cm
dp: 1
tol: 2
step: $Mk^2=\tfrac25MR^2$, so $k=R\sqrt{0.4}$
step: $k={{R}}\times0.632=$ **{{R*sqrt(0.4):1}} cm**
```

**In one breath:** k is the distance at which one point would do the same.

## Force becomes torque, mass becomes I

Push at distance r through a small angle dθ. The way is r dθ, so the work is

$$dW=F_\perp\,r\,d\theta=\tau\,d\theta$$

Divide by dt: power **P = τω**. This work goes into ½Iω², which grows at the rate Iωα. Hence τω = Iωα:

:::formula Newton’s second law for a fixed axis
$$\tau=I\alpha$$

Power: $P=\tau\omega$
:::

Puzzle 5: with the same torque and half the I, the disc gets **twice** the α.

```ng-derive
id: derive-tau
title: Derive the law of the turning wheel
prompt: Starting from work and kinetic energy, derive τ = Iα for a body that turns about a fixed axis.
time: 6
check: Work for a small angle: $dW=\tau\,d\theta$, so $P=\tau\omega$ | 1
check: $\dfrac{d}{dt}\left(\tfrac12I\omega^2\right)=I\omega\dfrac{d\omega}{dt}=I\omega\alpha$ (I constant) | 1
check: Equal rates: $\tau\omega=I\omega\alpha$, so $\tau=I\alpha$ | 1
```

```ng-numerical
id: power-num
title: Power of a turning shaft
question: A shaft turns steadily at {{w}} rad s⁻¹ against a friction torque of {{T}} N m. What power must the motor give?
var: w | 50 | 300 | 50
var: T | 20 | 200 | 20
answer: w*T/1000
unit: kW
dp: 1
tol: 1
step: Steady: motor torque = friction torque
step: $P=\tau\omega={{T}}\times{{w}}=$ **{{w*T/1000:1}} kW**
```

**In one breath:** τ = Iα, just as F = ma.

## A cord round a wheel

<figure class="fig" id="fly">
<svg viewBox="0 0 340 180" role="img" aria-label="A cord wound round a wheel is pulled with force F: torque F times R" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="120" cy="86" r="62" stroke-width="3" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="120" cy="86" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M120,86L176,86" stroke-width="4" stroke="#E0B400"/><path d="M182,86L182,150" stroke-width="1.6"/><path d="M182,120L182,152" stroke-width="2.8"/><path d="M182,160L178.4,152L185.6,152Z" stroke="none" fill="currentColor"/><text x="198" y="158" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="150" y="78" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><path d="M100,51.4L106.3,48.4L113.1,46.6L120,46L126.9,46.6L133.7,48.4L140,51.4L145.7,55.4L150.6,60.3" stroke-width="2"/><path d="M154.9,64.5L147.8,63.1L153.5,57.5Z" stroke="none" fill="currentColor"/><text x="112" y="112" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">M</text><text x="266" y="54" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">torque FR</text><text x="266" y="74" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">I = ½MR²</text><text x="266" y="94" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">α = FR/I</text>
</svg>
<figcaption>The arm of the pull is the radius.</figcaption>
</figure>

:::skeleton Force, energy, and a check
Solid wheel: M = 10 kg, R = 0.30 m. A pull of 18 N unwinds 2.5 m of cord, starting from rest.

I = ½MR² = ½ × 10 × 0.09 = 0.45 kg m²

τ = FR = 18 × 0.30 = 5.4 N m

$$\boxed{\alpha=\frac{5.4}{0.45}=12\ \text{rad s}^{-2}}$$

θ = 2.5 ÷ 0.30 = 8.33 rad

ω² = 2αθ = 200, ω = 14.1 rad s⁻¹

K = ½ × 0.45 × 200 = **45 J**

Work of the pull: 18 × 2.5 = **45 J**. They agree.
:::

```ng-explain
id: fly-check
prompt: A load of 18 N is hung on the cord instead of a pull of 18 N. Is α again 12 rad s⁻²?
lines: 2
answer: No, smaller. The load speeds up downwards, so the cord pulls with less than its weight. The work also has to set the load in motion.
```

**In one breath:** τ = FR, then α, then ω; check with the energy.

## Two languages, one physics

```ng-fill
id: twin-fill
title: From straight to turning
cols: Straight | Turning
row: x | [[θ]]
row: v = dx/dt | [[ω = dθ/dt]]
row: a = dv/dt | [[α = dω/dt]]
row: m | [[I]]
row: F = ma | [[τ = Iα]]
row: W = F s | [[W = τθ]]
row: K = ½mv² | [[K = ½Iω²]]
row: P = F v | [[P = τω]]
row: p = mv | [[L = Iω]]
```

The bridges all contain the distance out: s = rθ, v = rω, a = rα, I = Σmr².

```ng-explain
id: twin-check
prompt: In K = p²/2m swap the letters. What do you get, and which body has more K for the same L?
lines: 2
answer: K = L²/2I. For the same angular momentum the body with the smaller I has more kinetic energy. Keep it in mind for the skater.
```

**In one breath:** Swap m for I, F for τ, v for ω.

## Angular momentum of a turning body

A point at distance r has l = r × m(ωr) = mr²ω. Sum over the body:

:::formula Angular momentum about a fixed axis
$$L=I\omega$$
:::

If the body is symmetric about the axis, $\vec L$ lies along $\vec\omega$.

<aside class="side-note"><b>Side note:</b> If it is not symmetric, L also has parts across the axis and a wheel shakes. That is why car wheels are balanced with small weights.</aside>

With constant I, dL/dt = τ gives τ = Iα again.

```ng-numerical
id: turning-l-num
title: Angular momentum of a grinding wheel
question: A solid grinding wheel of {{M}} kg and radius {{R}} m turns with {{w}} rad s⁻¹. Find its angular momentum.
var: M | 2 | 20 | 2
var: R | 0.1 | 0.3 | 0.05
var: w | 50 | 200 | 50
answer: 0.5*M*R*R*w
unit: kg m² s⁻¹
dp: 2
tol: 2
step: $I=\tfrac12MR^2={{0.5*M*R*R:3}}$ kg m²
step: $L=I\omega=$ **{{0.5*M*R*R*w:2}} kg m² s⁻¹**
```

**In one breath:** L = Iω, along the axis of a symmetric body.

## Arms in, arms out

<figure class="fig" id="skater">
<svg viewBox="0 0 340 190" role="img" aria-label="A skater with arms out turns slowly, with arms in fast; the product I omega is the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="90" cy="63.6" r="9.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M90,73.2L90,109.7" stroke-width="2"/><path d="M90,109.7L77.5,150" stroke-width="2"/><path d="M90,109.7L102.5,150" stroke-width="2"/><path d="M49.7,80.9L130.3,80.9" stroke-width="2"/><circle cx="250" cy="63.6" r="9.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M250,73.2L250,109.7" stroke-width="2"/><path d="M250,109.7L237.5,150" stroke-width="2"/><path d="M250,109.7L262.5,150" stroke-width="2"/><path d="M250,80.9L237.5,92.4L250,100.1M250,80.9L262.5,92.4L250,100.1" stroke-width="2"/><path d="M90,81L130,81" stroke-width="4" stroke="#E0B400"/><ellipse cx="90" cy="154" rx="40" ry="9" stroke-width="1.2"/><ellipse cx="250" cy="154" rx="40" ry="9" stroke-width="1.2"/><path d="M52.4,157.1L55.4,158.5L59.4,159.8L64.3,160.9L70,161.8L76.3,162.5L83.1,162.9" stroke-width="2.2"/><path d="M89,163.2L82.8,166.9L83.3,158.9Z" stroke="none" fill="currentColor"/><path d="M210.6,155.6L212.4,157.1L215.4,158.5L219.4,159.8L224.3,160.9L230,161.8L236.3,162.5L243.1,162.9L250,163L256.9,162.9L263.7,162.5L270,161.8L275.7,160.9L280.6,159.8L284.6,158.5L287.6,157.1L289.4,155.6" stroke-width="2.6"/><path d="M294,151.7L292,158.6L286.8,152.5Z" stroke="none" fill="currentColor"/><text x="90" y="184" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">big I, small ω</text><text x="250" y="184" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">small I, big ω</text><text x="170" y="40" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">I₁ω₁ = I₂ω₂</text>
</svg>
<figcaption>Gold: the masses’ distance from the axis.</figcaption>
</figure>

On ice there is almost no outside torque. L stays, though I may change:

:::formula Conservation of angular momentum
$$I_1\omega_1=I_2\omega_2$$

if the external torque is zero
:::

Arms in: I falls, ω grows.

<aside class="side-note"><b>Side note:</b> A diver tucks to turn fast and stretches out to enter the water almost without turning.</aside>

```ng-graph
id: skater-graph
title: On a swivel chair with two weights
x: arm length (m) | 0.1 | 0.9
y: turns per second | 0 | 4
curve: turns per second | 0.5*(2+2*m*0.81)/(2+2*m*x^2)
slider: m | in each hand (kg) | 0 | 5 | 0.5 | 3
preset: empty hands | m=0
preset: 5 kg in each hand | m=5
note: Start on the right: arms out, half a turn a second. Pull in along the curve. The heavier the weights, the stronger the effect.
```

```ng-video
id: video-chair
title: MIT Physics: Spinning Bike Wheel and Conservation of Angular Momentum
youtube: https://www.youtube.com/watch?v=iaauRiRX4do
channel: MITK12Videos
note: Then write I₁ω₁ = I₂ω₂ and find ω₂ for I₂ = 2I₁/5 and 40 turns a minute.
```

```ng-numerical
id: skater-num
title: How fast after the arms come in?
question: A skater turns {{n}} times a second. Pulling in the arms lowers I to {{p}} % of what it was. How many turns a second now?
var: n | 1 | 3 | 0.5
var: p | 40 | 80 | 10
answer: n*100/p
dp: 2
tol: 1
step: $I_1\omega_1=I_2\omega_2$
step: ${{n:1}}\div{{p/100:1}}=$ **{{n*100/p:2}}** turns a second
```

**In one breath:** No torque: I down, ω up, Iω unchanged.

## Where the extra energy comes from

In K = L²/2I a smaller I with the same L makes K **larger**. If I falls to 2/5, ω and K both grow 5/2 times.

Pulling the arms inwards while they circle takes **work**: the muscles pay.

:::tip Two laws, one kept
L is conserved here, kinetic energy is not.
:::

```ng-explain
id: energy-check
prompt: The skater stretches the arms out again. ω falls. Where does the kinetic energy go?
lines: 2
answer: The arms are held back by the muscles while they move out: negative work. The energy ends as heat in the muscles.
```

**In one breath:** Same L, smaller I, more K, paid by the muscles.

## The wheel that will not fall

<figure class="fig" id="gyro">
<svg viewBox="0 0 340 196" role="img" aria-label="A spinning bicycle wheel hangs from a string at one end of its axle; the axle slowly goes round instead of falling" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M100,10L100,92" stroke-width="1.6"/><path d="M100,92L226,92" stroke-width="3"/><ellipse cx="170" cy="92" rx="16" ry="56" stroke-width="3" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M226,92L278,92" stroke-width="2.6" class="u"/><path d="M286,92L278,95.6L278,88.4Z" stroke="none" class="uf" fill="currentColor"/><path d="M170,92L170,164" stroke-width="2.4"/><path d="M170,172L166.4,164L173.6,164Z" stroke="none" fill="currentColor"/><path d="M50.9,103.5L58.1,106.3L66.8,108.7L76.7,110.4L87.4,111.6L98.5,112L109.7,111.7L120.5,110.8" stroke-width="2"/><path d="M126.5,110.3L120.9,114.8L120.2,106.8Z" stroke="none" fill="currentColor"/><circle cx="100" cy="92" r="4" fill="currentColor" stroke="none"/><path d="M104,92L152,92" stroke-width="4" stroke="#E0B400"/><text x="296" y="96" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text><text x="190" y="172" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Mg</text><text x="86" y="96" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="80" y="134" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">goes</text><text x="80" y="148" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">round</text><text x="260" y="40" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fast spin</text>
</svg>
<figcaption>A fast bicycle wheel, held at one end of its axle.</figcaption>
</figure>

Hang a bicycle wheel by one end of its axle and it flops down. Spin it fast, and it stays upright and slowly walks round the string: **[[precession]]**.

The torque of the weight points **sideways**, at right angles to L. An arrow that is always pushed from the side does not grow; it **turns**, as a velocity does in a circle.

```ng-video
id: video-gyro
title: Gyroscopic Precession
youtube: https://www.youtube.com/watch?v=ty9QSiVC2g0
channel: Veritasium
note: Then draw L, the torque and the new L from above, with small arrows.
```

```ng-explain
id: gyro-check
prompt: Why does the wheel go round faster as its spin dies down?
lines: 2
answer: The torque stays the same but L gets shorter. The same sideways step turns a short arrow through a larger angle.
```

**In one breath:** A torque across L turns L instead of growing it.

## The six puzzles, answered

1. **The hammer:** yes, its centre of mass, on a parabola.
2. **The boat:** it slides the other way, so that C stays.
3. **The door:** the child, 24 N m against 20 N m.
4. **The arm:** about 494 N, ten times the load.
5. **Ring and disc:** the disc, with twice the angular acceleration.
6. **The skater:** from the muscles, which pull the arms inwards. L stays, K grows.

```ng-explain
id: friend
prompt: Explain to a friend why a rope walker carries a long, heavy pole.
lines: 3
answer: Its mass is far out, so it has a large moment of inertia. The torque of a small slip then gives only a small angular acceleration, and there is time to correct. The hanging ends also bring the centre of gravity down.
```

**In one breath:** Force, mass or momentum: always ask how far out.
