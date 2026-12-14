# Lecture 7 · The Theory of Gravitation

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 7](https://www.feynmanlectures.caltech.edu/I_07.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

One short law, that every mass pulls every other mass with a force that falls off as the square of the distance, explains why apples fall, why the Moon goes round, why the planets keep their clockwork, why there are two tides a day, how much the Earth weighs and how galaxies hold together. Feynman calls it one of the greatest generalisations the human mind has made. This lecture follows how it was found, from careful naked-eye records of the planets to Newton's leap, how it was tested on the Moon and in a laboratory, and where it finally needed Einstein's correction.

:::tip You need from earlier
- Uniform circular motion and centripetal acceleration $v^2/r$ (Class 11 Physics, Motion in a Plane)
- Newton's laws of motion, $F = ma$ (Class 11 Physics, Laws of Motion)
- Universal law of gravitation and $g = GM/R^2$ (Class 9 Science and Class 11 Physics, Gravitation)
- Measuring time and distance, parallax, radar echoes (Lecture 5)
:::

## 7-1 · Planetary motions

For thousands of years people watched the planets wander against the stars, sometimes even looping backwards for a while. The old **[[geocentric]]** picture put the Earth at the centre and needed wheels on wheels to copy those loops. In 1543 Copernicus published a **[[heliocentric]]** picture: the Earth and the planets go round the Sun, and the backward loops are just what we see when the faster-moving Earth overtakes an outer planet. Simpler, but at first no more accurate.

Deciding between pictures needed better data. Tycho Brahe, working without a telescope in the late 1500s, measured planet positions night after night for about twenty years, to roughly one minute of arc, far better than anyone before him. Physics, as Lecture 1 said, is judged by experiment; Tycho supplied the experiment.

```ng-explain
id: l07-backward-loops
prompt: In three lines, explain why Mars seems to move backwards against the stars for a few weeks every two years, using only the idea that the Earth goes round the Sun faster than Mars does.
lines: 3
answer: Both planets go round the Sun, the Earth on a smaller, faster orbit. When the Earth catches up with Mars and passes it, the line of sight from Earth to Mars swings backwards against the distant stars, just as a slower car seems to slide backwards when you overtake it.
```

**In one breath:** the planets' wandering, loops included, is explained by everything going round the Sun. To settle the question astronomers needed accurate positions, and Tycho Brahe measured them to about a minute of arc.

## 7-2 · Kepler's laws

Johannes Kepler spent years fitting Tycho's records for Mars. Circles failed by about 8 minutes of arc, small but larger than Tycho's errors, and Kepler trusted the data over the circles. He found three rules, **[[Kepler's laws|keplers-laws]]**:

1. Each planet moves on an **[[ellipse]]**, with the Sun at one **[[focus|focus-of-an-ellipse]]**.
2. The line from the Sun to a planet sweeps out equal areas in equal times.
3. The square of the period is proportional to the cube of the orbit's size: $T^2 \propto a^3$, where $a$ is the **[[semi-major axis]]**, half the longest diameter of the ellipse.

The second law means a planet moves fastest at **[[perihelion]]**, its closest point to the Sun, and slowest at **[[aphelion]]**, its farthest: near the Sun a short stretch of path sweeps a fat triangle; far away a long stretch sweeps a thin one.

```ng-figure
id: l07-kepler-ellipse
title: Equal areas in equal times
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="A strongly elongated ellipse with the Sun at the left focus; two shaded wedges from the Sun have equal area: a short wide one near the Sun and a long thin one at the far end" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path class="uf" fill-opacity="0.35" stroke="none" d="M64,100 L90.3,158.6 L79.1,153.2 L67.3,145.7 L55.4,135.3 L44.8,120.2 L40.0,100.0 L44.8,79.8 L55.4,64.7 L67.3,54.3 L79.1,46.8 L90.3,41.4 Z"/>
<path class="uf" fill-opacity="0.35" stroke="none" d="M64,100 L278.3,88.0 L278.9,90.4 L279.4,92.8 L279.7,95.2 L279.9,97.6 L280.0,100.0 L279.9,102.4 L279.7,104.8 L279.4,107.2 L278.9,109.6 L278.3,112.0 Z"/>
<ellipse cx="160" cy="100" rx="120" ry="72"/>
<path d="M40,100 H280" stroke-width="0.8" stroke-dasharray="3 3"/>
<circle cx="64" cy="100" r="7" fill="#E0B400" stroke="none"/>
<path d="M252,96 l8,8 M260,96 l-8,8" stroke-width="1.5"/>
<circle cx="204" cy="33" r="5" fill="currentColor" stroke="none"/>
<path d="M214,37 l14,8 M222,40 l6,5 l-8,1" class="u" stroke-width="1.5"/>
<g fill="currentColor" stroke="none">
<text x="6" y="22">fast near the Sun</text>
<text x="314" y="162" text-anchor="end">slow far away</text>
<text x="64" y="190" text-anchor="middle">Sun</text>
<text x="256" y="131" text-anchor="middle">empty focus</text>
<text x="150" y="16" text-anchor="middle">planet</text>
<text x="200" y="196" text-anchor="middle">equal areas, equal times</text>
</g>
</svg>
caption: Our sketch of an exaggerated orbit (real planetary orbits are nearly circles). The two shaded wedges are swept in the same time, so they have the same area.
part: 64, 100 | Sun at one focus | The other focus of the ellipse is empty.
part: 55, 65 | Near perihelion | The closest point is the left end of the orbit: the planet moves fastest there.
part: 271, 72 | Near aphelion | The farthest point is the right end of the orbit: the planet moves slowest there.
part: 256, 100 | Empty focus | Nothing is there; it only marks the ellipse's shape.
part: 204, 33 | Planet | The Sun–planet line sweeps area at a steady rate.
```

```ng-draw
id: l07-draw-kepler
title: Draw an orbit with two equal-area wedges
svg: ref: notes#l07-kepler-ellipse
time: 4
```

The third law ties all the planets together. Measure $a$ in **[[astronomical units|astronomical-unit]]** and $T$ in years, and for the Sun's planets the constant is 1:

:::formula Kepler's third law (Sun's planets)
$T^2 = a^3$, so $T = a^{3/2}$

$T$ in years, $a$ in AU. In general $T^2 \propto a^3$ for everything orbiting the same central body.
:::

Easy example: Jupiter has $a = 5.2$ AU, so $T = 5.2^{1.5} = 11.9$ years. Kepler's laws are a perfect description, but not yet an explanation: why ellipses, why equal areas, why the 3/2 power?

```ng-graph
id: l07-kepler-third
title: Period against orbit size
x: semi-major axis a (AU) | 0 | 10
y: period T (years) | 0 | 35
curve: T | x^1.5/sqrt(M)
slider: M | central mass (Sun = 1) | 0.25 | 4 | 0.25 | 1
preset: Our Sun | M=1
preset: A star of 4 Suns | M=4
note: The curve bends upward: outer planets have farther to go and also move more slowly. A heavier star whirls its planets round faster: $T \propto a^{3/2}/\sqrt{M}$.
```

```ng-fill
id: l07-planet-table
title: Kepler's third law for real planets
cols: Planet | a (AU) | T (years)
row: Mercury | 0.387 | [[0.241]]
row: Venus | 0.723 | [[0.615]]
row: Mars | 1.52 | [[1.88]]
row: Jupiter | 5.20 | [[11.9]]
row: Saturn | 9.54 | [[29.5]]
```

```ng-numerical
id: l07-period-from-a
title: How long is its year?
question: An asteroid orbits the Sun with a semi-major axis of {{a}} AU. How long is its year?
var: a | 1.5 | 5 | 0.1
answer: a^1.5
unit: years
dp: 2
tol: 2
step: $T^2 = a^3$, so $T = a^{3/2}$
step: $T = {{a}}^{1.5} =$ **{{a^1.5:2}} years**
```

```ng-mnemonic
id: l07-three-es
title: Kepler's three laws
trick: **Ellipse, Equal areas, Exponents two and three**
meaning: Orbits are **ellipses** with the Sun at a focus; the Sun–planet line sweeps **equal areas** in equal times; **$T^2 \propto a^3$**.
prompt: What are Kepler's three laws of planetary motion?
```

**In one breath:** Kepler found three rules in Tycho's data: elliptical orbits with the Sun at a focus, equal areas in equal times, and $T^2 \propto a^3$ ($T = a^{3/2}$ in years and AU). They describe the motion perfectly but do not say why.

## 7-3 · Development of dynamics

The "why" came from a new science of motion. Galileo, studying balls on ramps, found the principle of **[[inertia]]**: a body left alone keeps moving in a straight line at a steady speed. No push is needed to keep the planets going; a force is needed only to *change* their motion. Newton made this precise: force changes velocity, $F = ma$.

So what force bends a planet's straight path into an orbit? Newton first asked what the equal-areas law says about its direction. His argument uses nothing but triangles.

```ng-steps
id: l07-equal-areas
title: Why equal areas mean a pull towards the Sun
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Newton's triangle argument: a planet moving in equal straight steps from A to B sweeps a triangle from the Sun; a kick towards the Sun at B moves its next position from C' to C along a line parallel to SB, which keeps the triangle's area the same" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="60" cy="170" r="8" fill="#E0B400" stroke="none"/>
<text x="40" y="192" fill="currentColor" stroke="none">Sun S</text>
<g data-step="1">
<path class="uf" fill-opacity="0.3" stroke="none" d="M60,170 L80,40 L160,40 Z"/>
<path d="M80,40 H160" stroke-width="2"/>
<circle cx="80" cy="40" r="4" fill="currentColor" stroke="none"/><circle cx="160" cy="40" r="4" fill="currentColor" stroke="none"/>
<text x="74" y="28" fill="currentColor" stroke="none">A</text><text x="155" y="28" fill="currentColor" stroke="none">B</text>
</g>
<g data-step="2">
<path d="M60,170 L160,40 L240,40 Z" stroke-dasharray="4 3"/>
<circle cx="240" cy="40" r="4" stroke-width="1.5"/>
<text x="246" y="34" fill="currentColor" stroke="none">C′</text>
</g>
<g data-step="3">
<path d="M240,40 L215,72.5" stroke="#E0B400" stroke-width="2.5"/>
<path d="M215,72.5 l2,-9 M215,72.5 l8,-4" stroke="#E0B400" stroke-width="2.5"/>
<text x="248" y="64" fill="currentColor" stroke="none">kick to S</text>
</g>
<g data-step="4">
<path class="uf" fill-opacity="0.3" stroke="none" d="M60,170 L160,40 L215,72.5 Z"/>
<path d="M160,40 L215,72.5" stroke-width="2"/>
<circle cx="215" cy="72.5" r="4" fill="currentColor" stroke="none"/>
<text x="222" y="92" fill="currentColor" stroke="none">C</text>
</g>
</svg>
step: **No force:** the planet moves in equal straight steps, A to B in each tick. The triangle S-A-B is swept in one tick.
step: **Still no force:** the next step, B to C′, is the same length on the same line. Triangle S-B-C′ has the same base and the same height as S-A-B, so the same area.
step: **A kick at B, aimed at the Sun,** shifts the next position from C′ to C along a line parallel to SB.
step: **The new triangle S-B-C** has the same base SB and, because C′C is parallel to SB, the same height as S-B-C′: equal area again.
step: **So:** any force aimed exactly at the Sun keeps equal areas in equal times, and a force aimed anywhere else would break it. Kepler's second law says the pull points to the Sun.
```

```ng-explain
id: l07-explain-equal-areas
prompt: In three lines, say why a kick aimed exactly at the Sun leaves the swept area unchanged, and what would happen to the areas if the kick pointed partly along the planet's motion.
lines: 3
answer: A kick towards the Sun moves the next position parallel to the line to the Sun, so the triangle's base (the line to the Sun) and its height stay the same, and so does its area. A kick partly along the motion would speed the planet up sideways and the triangles would grow, breaking the equal-areas law.
```

**In one breath:** by inertia, planets need no force to keep moving, only to turn. Newton's triangles show that equal areas in equal times hold exactly when the force always points to the Sun: Kepler's second law reveals the direction of the pull.

## 7-4 · Newton's law of gravitation

The third law gives the strength. Take the simple case of a circular orbit of radius $r$ and period $T$. Some force must supply the **[[centripetal force]]** that keeps the planet turning; its acceleration towards the Sun is $v^2/r$, the **[[centripetal acceleration]]**, with $v = 2\pi r/T$, which is $4\pi^2r/T^2$. Kepler says $T^2 \propto r^3$, so the acceleration is proportional to $r/r^3 = 1/r^2$: the pull falls off as the **[[inverse square|inverse-square-law]]** of the distance. Newton's **[[law of universal gravitation]]**:

:::formula Newton's law of gravitation
$F = \dfrac{GMm}{r^2}$

$G = 6.67\times10^{-11}$ N m² kg⁻²; $r$ between the centres; always attractive.
:::

```ng-derive
id: l07-derive-kepler-third
title: Kepler's third law from Newton's law
prompt: A planet of mass $m$ moves in a circle of radius $r$ round a star of mass $M$. Using $F = GMm/r^2$ as the centripetal force, show that $T^2 = \dfrac{4\pi^2}{GM}r^3$, and explain why the planet's own mass does not matter.
time: 6
check: Gravity supplies the centripetal force: $\dfrac{GMm}{r^2} = \dfrac{mv^2}{r}$ | 1
check: $m$ cancels: $v^2 = GM/r$ | 1
check: Put $v = 2\pi r/T$: $\dfrac{4\pi^2r^2}{T^2} = \dfrac{GM}{r}$ | 1
check: Rearrange: $T^2 = \dfrac{4\pi^2}{GM}r^3$, the same constant for every planet | 1
```

:::formula Period of a circular orbit
$T^2 = \dfrac{4\pi^2}{GM}\,r^3$, orbital speed $v = \sqrt{\dfrac{GM}{r}}$

$M$ = mass of the central body; the orbiting body's mass cancels.
:::

Newton's great test was the Moon. If the same force that pulls an apple also holds the Moon, then at the Moon's distance, about 60 Earth radii, the pull should be $60^2 = 3600$ times weaker than at the surface: $9.8/3600 = 0.00272$ m/s². The Moon's actual acceleration from its orbit ($r = 3.84\times10^8$ m, $T = 27.3$ days) is

$$a = \frac{4\pi^2 r}{T^2} = \frac{4\pi^2\times3.84\times10^8}{(2.36\times10^6)^2}$$

$$a = 0.00272\ \text{m/s}^2$$

They agree. Put another way, in each second the Moon "falls" towards the Earth by about 1.4 mm away from the straight line it would otherwise follow, exactly as much as an apple 60 Earth radii up would fall.

```ng-mnemonic
id: l07-sixty-squared
title: The Moon test
trick: **Sixty out, 3600 weaker**
meaning: The Moon is about **60** Earth radii away, so its acceleration towards Earth is $g/60^2 = 9.8/3600 \approx$ **0.0027 m/s²**, which is what its orbit shows.
prompt: How does the Moon's acceleration compare with g, and why?
```

The same reasoning, turned round, weighs any body that has something orbiting it. A moon's orbit gives the mass of its planet; the Earth's orbit gives the mass of the Sun.

```ng-numerical
id: l07-weigh-planet
title: Weigh a planet by its moon
question: A moon circles a planet in a nearly circular orbit of radius {{r}} × 10⁸ m, taking {{T}} days. Find the planet's mass. ($G = 6.67\times10^{-11}$ N m² kg⁻²)
var: r | 1 | 8 | 0.5
var: T | 2 | 20 | 1
let: s = T*86400
answer: 4*pi^2*(r*1e8)^3/(6.67e-11*s^2)/1e24
unit: × 10²⁴ kg
dp: 1
tol: 2
step: $T = {{T}}\times86\,400 = {{s}}$ s
step: $M = \dfrac{4\pi^2r^3}{GT^2} = \dfrac{4\pi^2({{r}}\times10^8)^3}{6.67\times10^{-11}\times{{s}}^2}$
step: $M =$ **{{4*pi^2*(r*1e8)^3/(6.67e-11*s^2)/1e24:1}} × 10²⁴ kg**
```

**In one breath:** for circular orbits, Kepler's $T^2 \propto r^3$ makes the acceleration fall as $1/r^2$, so $F = GMm/r^2$. The Moon, 60 Earth radii away, accelerates at $g/3600$, proving that the apple's gravity and the Moon's are the same force.

## 7-5 · Universal gravitation

Newton claimed more: *every* mass attracts *every* other. That reaches far beyond the planets.

**[[Tides|tide]]** are the clearest everyday proof. The Moon pulls hardest on the ocean nearest it, less on the Earth's centre, least on the far ocean. Relative to the centre, the near water is pulled towards the Moon and the far water is left behind, so the ocean bulges on both sides. As the Earth turns under the two bulges, most coasts get two high tides a day.

```ng-figure
id: l07-tides
title: Why there are two tidal bulges
svg:
<svg viewBox="0 0 320 180" role="img" aria-label="The Earth with an ocean stretched into two bulges, one facing the Moon and one on the far side; arrows show the Moon's pull strongest on the near side, medium at the centre and weakest on the far side" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<ellipse cx="100" cy="90" rx="60" ry="44" class="u" stroke-dasharray="5 3"/>
<circle cx="100" cy="90" r="40"/>
<circle cx="290" cy="90" r="11" fill="currentColor" stroke="none" fill-opacity="0.5"/>
<g stroke="#E0B400" stroke-width="2.2">
<path d="M40,90 h14 M50,86 l4,4 l-4,4"/>
<path d="M100,90 h22 M118,86 l4,4 l-4,4"/>
<path d="M160,90 h34 M190,86 l4,4 l-4,4"/>
</g>
<g fill="currentColor" stroke="none">
<text x="100" y="32" text-anchor="middle">Earth</text>
<text x="290" y="124" text-anchor="middle">Moon</text>
<text x="34" y="162" text-anchor="middle">far bulge</text>
<text x="168" y="162" text-anchor="middle">near bulge</text>
<text x="232" y="66" text-anchor="middle">pull falls</text>
<text x="232" y="78" text-anchor="middle">with distance</text>
</g>
</svg>
caption: Our sketch (bulges hugely exaggerated, Moon far too close). The Moon pulls the near side most and the far side least; seen from the Earth's centre, both sides stretch away.
part: 160, 90 | Near bulge | Pulled towards the Moon more than the Earth's centre is.
part: 40, 90 | Far bulge | Pulled less than the centre, so it is left behind.
part: 100, 90 | Earth's centre | Its pull sets the average; only the differences raise tides.
part: 290, 90 | Moon | About 60 Earth radii away in reality.
```

The size of the tide depends on how fast the pull *changes* across the Earth, which goes as $M/d^3$, not $M/d^2$. That is why the Moon, though its pull on the Earth is about 180 times weaker than the Sun's, raises tides about 2.2 times bigger: it is much closer. When Sun and Moon line up (new and full moon) their tides add, giving the big spring tides.

:::formula Tidal stretch across a body
$\Delta a \approx \dfrac{2GMR}{d^3}$

$R$ = radius of the stretched body, $d$ = distance to the pulling mass.
:::

Further out, gravity rules everything. Pairs of stars, **[[binary stars|binary-star]]**, orbit each other exactly as Newton's law predicts, and their orbits give their masses. Star clusters hold together by gravity, and whole **[[galaxies|galaxy]]**, hundreds of billions of stars, turn under it. From the apple to the galaxy, one law.

```ng-numerical
id: l07-satellite-speed
title: How fast must a satellite go?
question: A satellite circles the Earth at a height of {{h}} km. Find its speed and its period. ($GM_E = 3.99\times10^{14}$ m³ s⁻², $R_E = 6370$ km)
var: h | 200 | 2000 | 100
let: r = (6370+h)*1000
let: v = sqrt(3.99e14/r)
answer: 2*pi*r/v/60
unit: min
dp: 1
tol: 2
step: $r = R_E + h = {{r/1000:0}}$ km
step: $v = \sqrt{GM_E/r} = {{v:0}}$ m/s
step: $T = \dfrac{2\pi r}{v} =$ **{{2*pi*r/v/60:1}} min**
```

**In one breath:** every mass attracts every other. Tides come from the difference in the Moon's pull across the Earth, which falls as $1/d^3$, so the near Moon beats the massive Sun; binary stars, clusters and galaxies obey the same law.

## 7-6 · Cavendish's experiment

Newton's law contains $G$, but planetary orbits only ever give the product $GM$. To find $G$ itself you must measure the pull between two masses you have weighed, and between everyday masses that pull is tiny. In 1798 Henry Cavendish did it with a **[[torsion balance]]**: a light rod with a small lead ball at each end, hung from a thin fibre. Two large lead balls were brought close, one beside each small ball on opposite sides, and their pull twisted the rod by a tiny angle, read from a scale. Knowing how stiff the fibre was, he found the force.

```ng-figure
id: l07-cavendish
title: Cavendish's torsion balance, seen from above
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Top view of a torsion balance: a rod hangs from a fibre at its centre with a small ball at each end; two large balls sit beside the small ones on opposite sides and pull them, twisting the rod; a light beam from a mirror at the centre moves along a scale" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M80,104 L240,96" stroke-width="2.5"/>
<circle cx="80" cy="104" r="7" fill="currentColor" stroke="none"/>
<circle cx="240" cy="96" r="7" fill="currentColor" stroke="none"/>
<circle cx="88" cy="136" r="18" class="uf" stroke="none"/>
<circle cx="232" cy="64" r="18" class="uf" stroke="none"/>
<circle cx="160" cy="100" r="4"/>
<path d="M155,96 h10" stroke-width="3"/>
<path d="M160,96 L196,22" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 3"/>
<path d="M120,16 H280" stroke-width="2"/>
<path d="M140,16 v6 M160,16 v6 M180,16 v6 M200,16 v6 M220,16 v6 M240,16 v6 M260,16 v6" stroke-width="1"/>
<path d="M80,113 v8 M77,118 l3,3 l3,-3" class="u" stroke-width="1.6"/>
<path d="M240,87 v-8 M237,82 l3,-3 l3,3" class="u" stroke-width="1.6"/>
<g fill="currentColor" stroke="none">
<text x="316" y="36" text-anchor="end">light spot moves</text>
<text x="10" y="80">small ball</text>
<text x="120" y="174" text-anchor="middle">large lead ball</text>
<text x="236" y="128">rod twists</text>
<text x="160" y="196" text-anchor="middle">fibre at the centre, hanging down out of the page</text>
</g>
</svg>
caption: Our sketch of the idea (not to scale): each large ball pulls the nearby small ball, the two pulls make a twisting turn, and a light beam off a small mirror magnifies the tiny twist on a far scale.
part: 160, 100 | Fibre and mirror | A very thin fibre resists twisting a little; the mirror turns with the rod.
part: 80, 104 | Small lead ball | Pulled towards the large ball beside it.
part: 88, 140 | Large lead ball | Its gravity supplies the tiny force being measured.
part: 120, 102 | Light rod | The two pulls, on opposite sides, twist it the same way.
part: 196, 22 | Scale | The light spot moves along it, magnifying the twist.
```

```ng-numerical
id: l07-two-spheres
title: The pull between two lead balls
question: A large lead ball of {{M}} kg sits with its centre {{d}} cm from the centre of a small 0.73 kg ball. Find the gravitational force between them. ($G = 6.67\times10^{-11}$ N m² kg⁻²)
var: M | 50 | 200 | 10
var: d | 15 | 40 | 1
let: F = 6.67e-11*M*0.73/(d/100)^2
answer: F*1e9
unit: × 10⁻⁹ N
dp: 1
tol: 2
step: $F = \dfrac{GMm}{d^2} = \dfrac{6.67\times10^{-11}\times{{M}}\times0.73}{({{d/100}})^2}$
step: $F =$ **{{F*1e9:1}} × 10⁻⁹ N**, the weight of a few millionths of a gram
```

Cavendish's measured value, in modern units, comes out within about 1 % of today's $G = 6.674\times10^{-11}$ N m² kg⁻². With $G$ known, the surface value $g = GM_E/R_E^2$ suddenly gives the mass of the Earth. That is why his work is often called weighing the Earth.

:::skeleton Estimate: weighing the Earth
**Given:** $g = 9.8$ m/s², $R_E = 6.37\times10^6$ m, $G = 6.67\times10^{-11}$ N m² kg⁻².<br>
**To find:** the Earth's mass and mean density.

$$M_E = \frac{gR_E^2}{G} = \frac{9.8\times(6.37\times10^6)^2}{6.67\times10^{-11}}$$

$$M_E \approx 6.0\times10^{24}\ \text{kg}$$

$$\rho = \frac{M_E}{\tfrac43\pi R_E^3} = \frac{6.0\times10^{24}}{1.08\times10^{21}}$$

$$\boxed{\rho \approx 5500\ \text{kg/m}^3}$$

Surface rocks are only about 2700–3000 kg/m³, so the inside must be much denser: the first evidence for the Earth's heavy iron core.
:::

**In one breath:** orbits give only $GM$; Cavendish's torsion balance measured the tiny pull between lead balls and so found $G$. With $G$, $g = GM_E/R_E^2$ weighs the Earth at $6\times10^{24}$ kg, mean density 5.5 times water, so its core must be dense.

## 7-7 · What is gravity?

Newton's law tells us *how* gravity acts, not *what* it is. Many people have tried to build a mechanism under it. One old idea: space is full of tiny particles rushing in all directions; two bodies shield each other, so more particles push them together from outside. It gives an inverse square law, but it fails: a moving planet would run into more particles in front than behind, and that drag would have slowed the Earth long ago. No mechanism of this kind has worked. Feynman's view is that a law which predicts everything we can measure is already a great deal; demanding a picture made of everyday pushes and pulls may be asking the wrong question.

Two strange facts are worth holding onto. First, gravity is extraordinarily weak: between two electrons the electric repulsion is about $4\times10^{42}$ times the gravitational attraction (Lecture 2). Gravity wins on the large scale only because matter is electrically neutral overall, while every mass attracts. Second, the force is proportional to mass, the same mass that resists acceleration. So every body, feather or cannonball, falls with the same acceleration in a vacuum. That exact match was a coincidence in Newton's theory; Einstein made it the foundation of his.

```ng-compare
id: l07-gravity-vs-electric
title: Gravity and the electric force
cols: Gravity | Electric force
row: Law | $F = Gm_1m_2/r^2$ | $F = kq_1q_2/r^2$
row: Sign | always attracts | likes repel, unlikes attract
row: Strength between two electrons | 1 | about $4\times10^{42}$ times bigger
row: Can it be screened? | no | yes: charges cancel
row: Who wins at large scales | gravity: masses never cancel | cancels out in neutral matter
```

```ng-explain
id: l07-same-fall
prompt: In three lines, explain from $F = GMm/r^2$ and $F = ma$ why a heavy ball and a light ball fall with the same acceleration, and why that is a surprising fact about mass.
lines: 3
answer: The pull is proportional to the falling body's mass m, and so is its resistance to acceleration, so a = F/m = GM/r² does not depend on m. Surprising because the mass that gravity pulls on (gravitational mass) and the mass that resists changes in motion (inertial mass) need not have been the same; experiments show they agree to better than one part in a trillion.
```

**In one breath:** Newton's law says how gravity acts, not what it is, and pushing-particle mechanisms fail. Gravity is incredibly weak but never cancels, and the mass it pulls is the same mass that resists acceleration, so everything falls alike.

## 7-8 · Gravity and relativity

Newton's law assumes the pull acts instantly across any distance. Einstein's relativity (Lectures 15–17) says nothing travels faster than light, so Newton's law had to be revised. His **[[general relativity]]** (1915) starts from the **[[equivalence principle]]**: in a small closed lab you cannot tell gravity from acceleration, which explains why all masses fall alike.

The changes are tiny at the Earth's scale but measurable. Mercury's elliptical orbit slowly turns round the Sun, a **[[precession]]**; almost all of it comes from the other planets' pulls, but 43 seconds of arc per century was left over, and Einstein's theory gave exactly that. Light grazing the Sun is bent by 1.75 seconds of arc, as eclipse photographs first showed in 1919. Clocks run faster higher up in gravity: GPS satellite clocks would drift by tens of microseconds a day, kilometres of position error, if this were not corrected. Since energy has mass ($E = mc^2$), energy itself feels gravity. And where gravity is very strong the corrections become enormous: black holes.

```ng-fill
id: l07-relativity-tests
title: Where Newton needed Einstein
cols: Effect | Size | Newton's law alone predicts
row: Extra turning of Mercury's orbit | [[43″ per century]] | [[none]]
row: Starlight bent at the Sun's edge | [[1.75″]] | [[half as much at most]]
row: GPS clocks, gravity part | [[about +45 µs a day]] | [[no change]]
```

:::tip Where Feynman goes next
Lecture 9 turns $F = ma$ into a method for working out any motion, orbits included, step by step; Lectures 13–14 treat gravitational potential energy; Lectures 15–17 build relativity; Vol II Lecture 42 (Curved Space) returns to Einstein's gravity.
:::

**In one breath:** Newton's instant pull clashes with relativity. Einstein's general relativity, built on the equivalence of gravity and acceleration, adds tiny measured corrections: Mercury's 43″ per century, light bending at the Sun, and gravity's effect on GPS clocks.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l07-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without formulas, (a) why the Moon does not fall onto the Earth even though the Earth pulls it, (b) how Newton checked that the Moon and an apple feel the same force, and (c) why there are two high tides a day, not one.
lines: 6
answer: (a) The Moon is falling all the time, but it moves sideways so fast that it keeps missing the Earth: it falls around it. (b) The Moon is 60 times farther from the Earth's centre than the apple; if the pull weakens as distance squared it should be 3600 times weaker, and the Moon's curving path shows exactly that. (c) The Moon pulls the near ocean more than the Earth and the Earth more than the far ocean, so the water bulges on both sides; the Earth spins under both bulges each day.
```

**In one breath:** Kepler's three laws, read through Newton's dynamics, give one law, $F = GMm/r^2$, that explains apples, the Moon, planets, tides, double stars and galaxies; Cavendish measured $G$ and weighed the Earth, and Einstein refined the law where it is strongest.
