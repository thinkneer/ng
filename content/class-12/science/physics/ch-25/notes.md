# Practical · Light and device activities (Section B)

Section B has seven activities: four with light and three with electronic parts. You do at least three in the year, and one activity from either section on the day. These pages keep each one short: what to do, what to draw, what to write as the result.

:::tip You need from earlier
- **Lens formula and magnification:** $\frac1v-\frac1u=\frac1f$ and $m=v/u$ (Ch 9).
- **Snell's law** (Ch 9) and **single-slit [[diffraction]]** (Ch 10).
- **[[Diode|diode]] in [[forward|forward-bias]] and [[reverse|reverse-bias]] bias** (Ch 14 and the diode practical, Ch 23).
- **Use of a multimeter** (the electrical activities, Ch 24).
:::

## A candle, a lens and a screen

**Aim (Activity 6).** To study the nature and size ([[magnification]]) of the image formed by a [[convex lens|convex-lens]] or a [[concave mirror|concave-mirror]] on a screen, for different distances of a candle.

The image caught on a screen is a [[real image|real-image]]; one you can only see by looking in is a [[virtual image|virtual-image]]. First find the rough [[focal length|focal-length]]: focus a distant tree on the wall and measure from lens to wall. Never look at the Sun through a lens.

```ng-figure
id: act-image
title: Candle beyond 2F
svg:
<svg viewBox="0 0 350 186" role="img" aria-label="A candle beyond 2F of a convex lens gives a smaller, upside down image between F and 2F on a screen" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.5" d="M8,104L344,104"/><path class="u" stroke-width="1.8" d="M190,32Q203,104 190,176Q177,104 190,32Z"/><path d="M82,100L82,108"/><text x="82" y="124" text-anchor="middle" fill="currentColor" stroke="none">2F</text><path d="M136,100L136,108"/><text x="136" y="124" text-anchor="middle" fill="currentColor" stroke="none">F</text><path d="M244,100L244,108"/><text x="238" y="124" text-anchor="middle" fill="currentColor" stroke="none">F</text><path d="M298,100L298,108"/><text x="298" y="124" text-anchor="middle" fill="currentColor" stroke="none">2F</text><rect x="24" y="70" width="8" height="34" rx="0" /><path fill="#E0B400" stroke="#E0B400" d="M28.0,54q7,9 0,15q-7,-6 0,-15Z"/><path stroke="#E0B400" d="M28,54L190,54L271,129"/><path stroke="#E0B400" d="M28,54L190,104L271,129"/><rect x="270" y="58" width="3" height="92" rx="1" fill="currentColor" /><path stroke-width="3" class="u" d="M266.0,104V122.0"/><text x="32" y="124" text-anchor="middle" fill="currentColor" stroke="none">candle</text><text x="273" y="50" text-anchor="middle" fill="currentColor" stroke="none">screen</text><text x="190" y="24" text-anchor="middle" fill="currentColor" stroke="none">lens</text></svg>
caption: Drawn to scale for f = 15 cm and u = 45 cm. The image is half as tall as the flame and upside down.
part: 60, 34 | Flame | The object: measure its height first.
part: 218, 38 | Convex lens | Its centre is level with the flame.
part: 252, 148 | Image on the screen | Real, inverted, between F and 2F.
```

```ng-draw
id: draw-act-image
title: Draw the ray diagram
svg: ref: notes#act-image
time: 5
```

```ng-steps
id: act-image-steps
title: From far to near
step: Put flame, centre of the lens and centre of the screen at **one height**, in a dark corner.
step: Start with the candle **beyond 2F**. Move the screen until the flame is sharp.
step: Write u, v, the height of the image, and whether it is **upright or inverted**.
step: Bring the candle closer in steps: at 2F, between 2F and F. The screen must move **away**.
step: Put the candle **inside F**. No screen position works. Look through the lens instead.
```

**Sample readings** (lens, f = 15 cm, flame 2.0 cm tall)

| u (cm) | v (cm) | Image height (cm) |
|---|---|---|
| 60 | 20.0 | 0.7 |
| 45 | 22.5 | 1.0 |
| 30 | 30.0 | 2.0 |
| 25 | 37.5 | 3.0 |
| 20 | 60.0 | 6.0 |
| 10 | no image on the screen | virtual, upright, larger |

```ng-fill
id: act-image-cases
title: The result in five lines
cols: Candle at | Image on the screen
row: Beyond 2F | [[smaller, between F and 2F]]
row: At 2F | [[same size, at 2F]]
row: Between F and 2F | [[larger, beyond 2F]]
row: At F | [[very far away: none on the table]]
row: Inside F | [[none: virtual, upright, larger]]
```

**With a concave mirror** the same five lines hold, with C, the [[centre of curvature|centre-of-curvature]], in place of 2F. Two things differ: the image is on the **same side** as the candle, and at C the candle blocks the screen. So keep the screen a little to one side or below.

```ng-graph
id: act-size-graph
title: How the size changes with distance
x: u (cm) | 15 | 90
y: image ÷ object | 0 | 6
curve: m | min(20, f/max(0.05, x-f))
slider: f | $f$ (cm) | 10 | 25 | 1 | 15
preset: f = 15 cm | f=15
preset: f = 25 cm | f=25
note: Real images only, so read the curve for u greater than f. The size is 1 exactly at u = 2f and shoots up near F.
```

```ng-numerical
id: act-image-size
title: How tall is the image?
question: A flame {{h:1}} cm tall stands {{u}} cm from a convex lens of focal length {{f}} cm. How tall is the image on the screen?
var: h | 1.5 | 3 | 0.5
var: u | 25 | 60 | 5
var: f | 10 | 20 | 5
let: v = u*f/(u-f)
answer: h*v/u
unit: cm
dp: 2
tol: 3
step: $v=\dfrac{uf}{u-f}=\dfrac{ {{u}}\times{{f}} }{ {{u-f}} }={{v:1}}$ cm (sizes only)
step: Height $={{h:1}}\times\dfrac{ {{v:1}} }{ {{u}} }=$ **{{h*v/u:2}} cm**, inverted
```

```ng-video
id: video-lens-cases
title: Convex lens examples | Geometric optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=xxF_mdoZom0
channel: Khan Academy
note: Pause before each case and draw the two rays yourself first.
```

**In one breath:** Candle comes nearer, image goes farther and grows; equal sizes at 2F; inside F nothing reaches the screen.

## Two lenses for one focal length

**Aim (Activity 7).** To obtain a lens combination with a given focal length by using two lenses from a set.

Lenses in contact add their **powers**. So change every focal length into power first. The sum becomes easy.

```ng-figure
id: act-pair
title: Two lenses act as one
svg:
<svg viewBox="0 0 350 182" role="img" aria-label="Parallel light passes through two convex lenses in contact and meets at one focus on a screen" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.5" d="M14,90L338,90"/><path class="u" stroke-width="1.8" d="M140,28Q152,90 140,152Q128,90 140,28Z"/><path class="u" stroke-width="1.8" d="M153,28Q165,90 153,152Q141,90 153,28Z"/><path stroke="#E0B400" d="M20,50L64,50"/><path fill="#E0B400" stroke="none" d="M72,50L64,53.2L64,46.8Z"/><path stroke="#E0B400" d="M64,50L146.5,50L300,90"/><path stroke="#E0B400" d="M20,130L64,130"/><path fill="#E0B400" stroke="none" d="M72,130L64,133.2L64,126.8Z"/><path stroke="#E0B400" d="M64,130L146.5,130L300,90"/><path stroke="#E0B400" d="M20,90L64,90"/><path fill="#E0B400" stroke="none" d="M72,90L64,93.2L64,86.8Z"/><path stroke="#E0B400" d="M64,90L300,90"/><rect x="299" y="40" width="3" height="100" rx="1" fill="currentColor" /><circle cx="300" cy="90" r="3.2" fill="currentColor" stroke="none"/><text x="300" y="32" text-anchor="middle" fill="currentColor" stroke="none">screen</text><text x="134" y="20" text-anchor="middle" fill="currentColor" stroke="none">L₁</text><text x="162" y="20" text-anchor="middle" fill="currentColor" stroke="none">L₂</text><path stroke-opacity="0.7" d="M146.5,158L146.5,172"/><path d="M206.5,165L156.5,165"/><path fill="currentColor" stroke="none" d="M148.5,165L156.5,161.8L156.5,168.2Z"/><path d="M244,165L290,165"/><path fill="currentColor" stroke="none" d="M298,165L290,168.2L290,161.8Z"/><text x="223.2" y="169.5" text-anchor="middle" fill="currentColor" stroke="none">F</text><path stroke-opacity="0.7" d="M300,158L300,172"/><text x="44" y="40" text-anchor="middle" fill="currentColor" stroke="none">parallel light</text></svg>
caption: Light from a distant object is parallel, so the sharp spot is at the focus of the pair.
part: 138, 130 | The two lenses | In contact, on the same axis.
part: 60, 68 | Parallel light | From a distant tree or a collimator.
part: 316, 72 | Screen at the focus | Its distance from the pair is F.
```

:::formula Lenses in contact
$$P=P_1+P_2,\qquad \frac1F=\frac1{f_1}+\frac1{f_2}$$

$P=1/f$ with $f$ in **metres**. Unit: [[dioptre]] (D).
:::

```ng-derive
id: derive-lens-pair
title: Derive the rule for two thin lenses
prompt: Two thin lenses of focal lengths $f_1$ and $f_2$ are in contact. Derive the focal length F of the combination.
time: 5
check: First lens alone would form an image at $v_1$: $\dfrac1{v_1}-\dfrac1u=\dfrac1{f_1}$ | 1
check: That image is the object for the second lens: $\dfrac1v-\dfrac1{v_1}=\dfrac1{f_2}$ | 1
check: Add the two; $v_1$ cancels: $\dfrac1v-\dfrac1u=\dfrac1{f_1}+\dfrac1{f_2}=\dfrac1F$ | 1
```

:::skeleton Worked choice: make F = 20 cm
**Power needed:** $P=\dfrac{1}{0.20}=+5$ D

**From the set** (50 cm, 33.3 cm, 25 cm): powers +2 D, +3 D, +4 D

$$2+3=5\ \text{D}$$

**Take** the 50 cm and the 33.3 cm lenses.

**Check on the bench:** the image of a distant tree is sharp at 20.2 cm, 19.8 cm and 20.1 cm *(sample readings)*. Mean $F=\boxed{20.0\ \text{cm}}$
:::

```ng-numerical
id: act-second-lens
title: Which second lens?
question: You need a combination of focal length {{F}} cm. One lens has a focal length of {{f1}} cm. What must the other one be?
var: F | 10 | 20 | 5
var: f1 | 30 | 60 | 10
answer: F*f1/(f1-F)
unit: cm
dp: 1
tol: 2
step: Powers: ${{100/F:2}}$ D needed, ${{100/f1:2}}$ D from the first lens
step: Second lens: ${{100/F-100/f1:2}}$ D, so $f_2=\dfrac{100}{ {{100/F-100/f1:2}} }=$ **{{F*f1/(f1-F):1}} cm**
```

```ng-video
id: video-lens-pair
title: Thin lenses in contact | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=OYmVOkT4qIU
channel: Khan Academy India - English
note: Close the video before the last step and finish the derivation on paper.
```

<aside class="side-note"><b>Side note:</b> Your eye uses this rule. The cornea gives about 43 D and the lens behind it about 20 D, and together they bring light to a focus on the retina. Spectacles add or take away the few dioptres that are missing: that is all the number on the prescription means.</aside>

**In one breath:** Change f to power, add powers, choose the pair whose sum is 1/F; check it with a distant object.

## Light through a glass slab

**Aim (Activity 4).** To observe the refraction and [[lateral displacement|lateral-displacement]] of a beam of light incident obliquely on a glass slab.

```ng-figure
id: act-slab
title: Parallel, but shifted
svg:
<svg viewBox="0 0 330 238" role="img" aria-label="A ray crosses a glass slab and leaves parallel to its first direction, shifted sideways by a distance d" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="48" y="72" width="240" height="80" rx="2" class="uf" fill-opacity="0.12" /><rect x="48" y="72" width="240" height="80" rx="2" /><path stroke-dasharray="4 4" stroke-opacity="0.7" d="M112,26L112,106"/><path stroke-dasharray="4 4" stroke-opacity="0.7" d="M159.5,118L159.5,196"/><path class="u" stroke-width="2.2" d="M53.8,23.1L112,72L159.5,152L245.3,224"/><path stroke-dasharray="6 4" d="M112,72L264,199.6"/><path stroke="#E0B400" stroke-width="2.6" d="M210.1,194.4L229.8,170.9"/><circle cx="63" cy="30.9" r="3.2" fill="currentColor" stroke="none"/><text x="54" y="43.9" text-anchor="end" fill="currentColor" stroke="none">P</text><circle cx="90.6" cy="54" r="3.2" fill="currentColor" stroke="none"/><text x="81.6" y="67" text-anchor="end" fill="currentColor" stroke="none">Q</text><circle cx="185.6" cy="173.9" r="3.2" fill="currentColor" stroke="none"/><text x="194.6" y="172.9" text-anchor="start" fill="currentColor" stroke="none">R</text><circle cx="233.1" cy="213.7" r="3.2" fill="currentColor" stroke="none"/><text x="224.1" y="226.7" text-anchor="end" fill="currentColor" stroke="none">S</text><text x="102" y="40" text-anchor="middle" fill="currentColor" stroke="none">i</text><text x="172.5" y="190" text-anchor="middle" fill="currentColor" stroke="none">e</text><text x="121" y="104" text-anchor="middle" fill="currentColor" stroke="none">r</text><text x="239.8" y="170.9" text-anchor="start" fill="currentColor" stroke="none">d</text><text x="280" y="90" text-anchor="end" fill="currentColor" stroke="none">glass</text></svg>
caption: Computed for glass of n = 1.5 and i = 50°. The dashed line is the path the ray would have taken without the slab.
part: 100, 30 | Incident ray | Two pins, P and Q, fix it.
part: 116, 124 | Refracted ray | Bends towards the normal.
part: 250, 206 | Emergent ray | Pins R and S fix it; parallel to the incident ray.
part: 266, 162 | Shift d | The perpendicular distance between the two parallel lines.
```

```ng-draw
id: draw-act-slab
title: Draw the slab and its rays
svg: ref: notes#act-slab
time: 5
```

Mark the edge of the slab, draw the normal and the incident ray, and fix two pins at least 8 cm apart. Look through the other side and fix two more pins in line with the **feet** of the images. Remove the slab and join the points.

:::formula Lateral displacement
$$d=\frac{t\,\sin(i-r)}{\cos r}$$

$t$ = thickness of the slab, $i$ and $r$ = angles of incidence and refraction.
:::

**Sample readings** (t = 5.0 cm, n = 1.5)

| i | e | d (cm) |
|---|---|---|
| 30° | 30° | 0.97 |
| 45° | 45° | 1.65 |
| 60° | 59.5° | 2.55 |

**Result.** Within the error of the protractor e = i, so the emergent ray is parallel to the incident ray. The shift grows with the angle of incidence *(sample readings)*.

```ng-numerical
id: act-shift
title: How far is the ray shifted?
question: Light falls at {{i}}° on a slab {{t:1}} cm thick. The refractive index is 1.5. Find the lateral displacement.
var: i | 30 | 60 | 5
var: t | 3 | 8 | 0.5
let: s = sin(i*pi/180)
let: c = cos(i*pi/180)
let: q = sqrt(2.25-s^2)
answer: t*s*(1-c/q)
unit: cm
dp: 2
tol: 3
step: $\sin r=\dfrac{\sin {{i}}^\circ}{1.5}={{s/1.5:3}}$ and $\cos r={{q/1.5:3}}$
step: $d=t\,\sin i\left(1-\dfrac{\cos i}{1.5\cos r}\right)$ (the formula above, opened out)
step: $d={{t:1}}\times{{s:3}}\times{{1-c/q:3}}=$ **{{t*s*(1-c/q):2}} cm**
```

```ng-video
id: video-slab
title: Refraction through glass slab
youtube: https://www.youtube.com/watch?v=YIYnSAb9Q9Y
channel: Khan Academy India - English
note: Then say in one line why the two bends cancel in a slab and do not cancel in a prism.
```

:::tip Displacement, not deviation
The ray is shifted sideways, but its direction does not change. The angle of deviation of a parallel-sided slab is zero.
:::

**In one breath:** In at i, out at e = i; the ray leaves parallel, shifted by d, and d grows with the angle and the thickness.

## Diffraction at a thin slit

**Aim (Activity 5).** To observe the diffraction of light due to a thin slit.

Fix two razor blades edge to edge on a glass plate, over a hole in black paper, with a hair-thin gap. Your teacher usually prepares this. Send [[laser]] light through the gap to a wall 2 m away, or look through the gap at a straight-filament lamp across the room.

```ng-figure
id: act-slit
title: Laser, slit and screen
svg:
<svg viewBox="0 0 350 186" role="img" aria-label="Laser light spreads after a thin slit and gives a wide bright band with weaker bands on both sides on a screen" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="81" width="64" height="22" rx="4" /><text x="44" y="96.5" text-anchor="middle" fill="currentColor" stroke="none">laser</text><path stroke="#E0B400" stroke-width="2.4" d="M76,92L128,92"/><path stroke-width="3" d="M128,40L128,88"/><path stroke-width="3" d="M128,96L128,144"/><path stroke="#E0B400" stroke-opacity="0.7" d="M128,92L248,72"/><path stroke="#E0B400" stroke-opacity="0.7" d="M128,92L248,112"/><path stroke-width="2.4" d="M248,22L248,162"/><path class="u" stroke-width="2" d="M262.4,26L262.2,28L262.1,30L262,32L262.1,34L262.3,36L262.6,38L262.8,40L263,42L263,44L262.8,46L262.4,48L262.1,50L262,52L262.2,54L262.7,56L263.4,58L264.2,60L264.8,62L264.9,64L264.4,66L263.5,68L262.5,70L262,72L262.7,74L265.4,76L270.4,78L277.8,80L287.1,82L297.5,84L307.7,86L316.3,88L322,90L324,92L322,94L316.3,96L307.7,98L297.5,100L287.1,102L277.8,104L270.4,106L265.4,108L262.7,110L262,112L262.5,114L263.5,116L264.4,118L264.9,120L264.8,122L264.2,124L263.4,126L262.7,128L262.2,130L262,132L262.1,134L262.4,136L262.8,138L263,140L263,142L262.8,144L262.6,146L262.3,148L262.1,150L262,152L262.1,154L262.2,156L262.4,158"/><path stroke-opacity="0.4" d="M262,22L262,162"/><text x="128" y="32" text-anchor="middle" fill="currentColor" stroke="none">slit</text><text x="248" y="14" text-anchor="middle" fill="currentColor" stroke="none">screen</text><text x="300" y="178" text-anchor="middle" fill="currentColor" stroke="none">brightness</text><text x="188" y="158" text-anchor="middle" fill="currentColor" stroke="none">D</text><path d="M178,154L138,154"/><path fill="currentColor" stroke="none" d="M130,154L138,150.8L138,157.2Z"/><path d="M198,154L238,154"/><path fill="currentColor" stroke="none" d="M246,154L238,157.2L238,150.8Z"/></svg>
caption: The curve shows the brightness along the screen: one wide band, then weak narrow ones. Angles are greatly enlarged.
part: 102, 72 | Laser beam | One colour, almost parallel.
part: 148, 128 | Thin slit | Two blades almost touching.
part: 338, 110 | Central band | Twice as wide as the others and by far the brightest.
part: 290, 136 | Side bands | Weak; they fade quickly.
```

```ng-fill
id: act-slit-see
title: What you do, what you see
cols: Change | On the screen
row: Slit made narrower | [[the pattern spreads out and becomes dimmer]]
row: Red light changed to blue | [[the bands come closer together]]
row: Laser changed to a lamp | [[white centre, coloured edges]]
row: Slit made wide | [[one sharp bright patch, no bands to see]]
```

:::tip Laser safety
Never look into a laser or its reflection. Look at the screen only. Look **through** the slit only at an ordinary lamp.
:::

```ng-numerical
id: act-band-width
title: How wide is the central band?
question: Laser light of wavelength {{w}} nm passes a slit {{a:2}} mm wide. The wall is {{D:1}} m away. Find the width of the central band in millimetres.
var: w | 530 | 670 | 20
var: a | 0.10 | 0.30 | 0.05
var: D | 1 | 3 | 0.5
answer: 2*w*D/a/1000
unit: mm
dp: 1
tol: 3
step: Width $=\dfrac{2\lambda D}{a}$
step: $=\dfrac{2\times{{w}}\times10^{-9}\times{{D:1}} }{ {{a:2}}\times10^{-3} }$ m $=$ **{{2*w*D/a/1000:1}} mm**
```

```ng-video
id: video-slit
title: Optics: Fraunhofer diffraction - adjustable slit | MIT Video Demonstrations in Lasers and Optics
youtube: https://www.youtube.com/watch?v=PgW7qaOZD0U
channel: MIT OpenCourseWare
note: Watch the pattern while the slit is closed. Then sketch it for a wide slit and for a narrow one.
```

**In one breath:** A thin slit gives a wide bright band with weak bands beside it; narrower slit or longer wavelength, wider pattern.

## Name the part

**Aim (Activity 1).** To identify a diode, an LED, a resistor and a [[capacitor]] from a mixed collection.

A [[resistor]] has colour bands, but all four parts have two legs. Look first, then test with a multimeter.

```ng-figure
id: act-parts
title: Four parts and their symbols
svg:
<svg viewBox="0 0 352 172" role="img" aria-label="Diode with a ring, LED with one long leg, resistor with colour bands and capacitor with a marked negative leg, each with its circuit symbol" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,46L26,46"/><rect x="26" y="38" width="36" height="16" rx="2" /><rect x="52" y="38" width="5" height="16" rx="0" fill="#E0B400" stroke="none" /><path d="M62,46L78,46"/><path class="u" stroke-width="1.8" d="M119,50V32a13,13 0 0 1 26,0V50Z"/><path d="M115,50L149,50"/><path stroke="#E0B400" stroke-width="2.2" d="M126,50L126,90"/><path d="M138,50L138,74"/><path d="M184,46L198,46"/><rect x="198" y="37" width="44" height="18" rx="6" /><path stroke-width="3" d="M208,37L208,55"/><path stroke-width="3" d="M217,37L217,55"/><path stroke-width="3" d="M226,37L226,55"/><path stroke="#E0B400" stroke-width="3" d="M235,37L235,55"/><path d="M242,46L256,46"/><rect x="294" y="18" width="28" height="38" rx="3" /><rect x="312" y="18" width="10" height="38" rx="0" class="uf" fill-opacity="0.35" stroke="none" /><text x="317" y="41" text-anchor="middle" fill="currentColor" stroke="none">−</text><path d="M301,56L301,90"/><path d="M315,56L315,76"/><path d="M18,124L35,124"/><path d="M35,115V133L53,124Z"/><path stroke-width="2.4" d="M53,114L53,134"/><path d="M53,124L70,124"/><path d="M106,124L123,124"/><path d="M123,115V133L141,124Z"/><path stroke-width="2.4" d="M141,114L141,134"/><path d="M141,124L158,124"/><path d="M134,112L140.8,105.2"/><path fill="currentColor" stroke="none" d="M145,101L142.6,107.1L138.9,103.4Z"/><path d="M144,112L150.8,105.2"/><path fill="currentColor" stroke="none" d="M155,101L152.6,107.1L148.9,103.4Z"/><path d="M188,124L198,124"/><path stroke-width="1.8" d="M198,124L201.1,117L207.4,131L213.7,117L220,131L226.3,117L232.6,131L238.9,117L242,124"/><path d="M242,124L252,124"/><path d="M282,124L304,124"/><path stroke-width="2.4" d="M304,112L304,136"/><path stroke-width="2.4" d="M312,112L312,136"/><path d="M312,124L334,124"/><text x="44" y="162" text-anchor="middle" fill="currentColor" stroke="none">diode</text><text x="132" y="162" text-anchor="middle" fill="currentColor" stroke="none">LED</text><text x="220" y="162" text-anchor="middle" fill="currentColor" stroke="none">resistor</text><text x="308" y="162" text-anchor="middle" fill="currentColor" stroke="none">capacitor</text></svg>
caption: Top: what you see on the tray. Bottom: what you draw in the record.
part: 72, 22 | Diode | The ring marks the n side, the cathode.
part: 156, 66 | LED | Clear or coloured cap; the longer leg is the p side.
part: 220, 74 | Resistor | Coloured bands; no direction.
part: 338, 70 | Capacitor | On this type a stripe marks the negative leg.
```

```ng-fill
id: act-identify
title: The multimeter test
cols: Both ways round, the meter shows | It is a
row: The same value | [[resistor]]
row: Conducts one way only, no light | [[diode]]
row: Conducts one way only and glows | [[LED]]
row: Jumps, then climbs to no reading | [[capacitor of large value]]
row: No reading either way | [[small capacitor, or a broken part]]
```

```ng-explain
id: act-cap-jump
prompt: Why does the reading of a large capacitor start low and then climb to "no reading"? Three lines.
lines: 3
answer: On the ohm range the battery inside the meter begins to charge the capacitor, so at first a current flows and the resistance looks small. As the capacitor charges, the current falls. When it is fully charged no direct current flows, and the meter shows a break.
```

**In one breath:** Bands: resistor; ring: diode; clear cap: LED; can or disc: capacitor. Then confirm with the ohm range both ways.

## One way only: diode and LED

**Aim (Activity 2).** To use a multimeter to see the one-way flow of current in a diode and an [[LED|light-emitting-diode]], and to check whether a given part works.

Turn a digital [[multimeter]] to the diode mark. Its **red** lead is then positive. Touch red to one leg and black to the other, read, then swap.

**Sample readings** (diode range, the reading is the forward voltage)

| Part | Red on p side | Red on n side |
|---|---|---|
| Silicon diode | 0.62 V | OL |
| Red LED | 1.8 V, faint glow | OL |

```ng-fill
id: act-working
title: Is it working?
cols: The two readings | Verdict
row: Reads one way, OL the other | [[working]]
row: Almost zero both ways | [[short-circuited inside]]
row: OL both ways | [[open: the junction is broken]]
```

:::tip Red is not always positive
In an old **needle** multimeter on the ohm range the **black** lead is joined to the + of the inner battery. So a diode conducts with black on the p side. Say which meter you used.
:::

```ng-numerical
id: act-led-resistor
title: Keep the LED alive
question: An LED needs {{V:1}} V and {{I}} mA. What resistor must be in series with it on a {{E}} V battery?
var: V | 1.8 | 3.2 | 0.2
var: I | 10 | 20 | 2
var: E | 5 | 12 | 1
answer: (E-V)/(I/1000)
unit: Ω
dp: 0
tol: 2
step: Voltage left for the resistor $={{E}}-{{V:1}}={{E-V:1}}$ V
step: $R=\dfrac{ {{E-V:1}} }{ {{I/1000:3}} }=$ **{{(E-V)/(I/1000):0}} Ω**
```

**In one breath:** One low reading and one "no reading": a working diode. Low both ways: shorted. None both ways: open.

## A resistor that sees light

**Aim (Activity 3).** To study the effect of the intensity of light, by varying the distance of the source, on an [[LDR|light-dependent-resistor]].

An LDR is a strip of [[semiconductor]], often cadmium sulphide. Light frees more carriers, so its resistance falls.

```ng-figure
id: act-ldr
title: Lamp, LDR and meters
svg:
<svg viewBox="0 0 352 194" role="img" aria-label="A lamp shines on a light dependent resistor joined to a battery and a milliammeter, with a voltmeter across it" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="44" cy="82" r="17" class="u" stroke-width="1.8" /><path d="M32,70L56,94"/><path d="M32,94L56,70"/><text x="44" y="120" text-anchor="middle" fill="currentColor" stroke="none">lamp</text><path stroke="#E0B400" d="M70,72.2L168,68.3"/><path fill="#E0B400" stroke="none" d="M176,68L168.1,71.5L167.9,65.1Z"/><path stroke="#E0B400" d="M70,82L168,82"/><path fill="#E0B400" stroke="none" d="M176,82L168,85.2L168,78.8Z"/><path stroke="#E0B400" d="M70,91.8L168,95.7"/><path fill="#E0B400" stroke="none" d="M176,96L167.9,98.9L168.1,92.5Z"/><path d="M206,26L206,62"/><rect x="199" y="62" width="14" height="40" rx="1" class="u" stroke-width="1.8" /><circle cx="206" cy="82" r="24" /><path d="M206,102L206,160"/><text x="206" y="184" text-anchor="middle" fill="currentColor" stroke="none">LDR</text><path d="M206,26L326,26L326,46"/><circle cx="326" cy="62" r="16" /><text x="326" y="66.5" text-anchor="middle" fill="currentColor" stroke="none">mA</text><path d="M326,78L326,112"/><path d="M314,112L338,112"/><path stroke-width="3" d="M320,120L332,120"/><path d="M326,120L326,160L206,160"/><path d="M266,26L266,68"/><circle cx="266" cy="82" r="14" /><text x="266" y="86.5" text-anchor="middle" fill="currentColor" stroke="none">V</text><path d="M266,96L266,160"/><circle cx="266" cy="26" r="2.8" fill="currentColor" stroke="none"/><circle cx="266" cy="160" r="2.8" fill="currentColor" stroke="none"/><text x="306" y="110" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="122" y="132" text-anchor="middle" fill="currentColor" stroke="none">d</text><path d="M112,128L54,128"/><path fill="currentColor" stroke="none" d="M46,128L54,124.8L54,131.2Z"/><path d="M132,128L196,128"/><path fill="currentColor" stroke="none" d="M204,128L196,131.2L196,124.8Z"/></svg>
caption: Do it in a dark corner, so that only the lamp lights the LDR.
part: 26, 54 | Lamp | Its brightness is kept fixed.
part: 174, 42 | LDR | Faces the lamp squarely.
part: 88, 148 | Distance d | The only thing you change.
part: 296, 86 | Milliammeter | More light, more current.
```

**Sample readings** (5.0 V across the LDR)

| d (cm) | I (mA) | R = V/I (Ω) |
|---|---|---|
| 10 | 25.0 | 200 |
| 20 | 9.5 | 530 |
| 30 | 5.4 | 930 |
| 40 | 3.6 | 1390 |
| 50 | 2.6 | 1920 |

**Result.** As the lamp moves away the light on the LDR becomes weaker and its resistance rises *(sample readings)*.

At twice the distance the light spreads over four times the area, so the [[intensity]] is a quarter ([[inverse-square law|inverse-square-law]]). The resistance here rose only 2.65 times. So R does depend on intensity, but it is not simply $1/\text{intensity}$.

```ng-graph
id: act-ldr-graph
title: Resistance against distance
x: d (cm) | 5 | 60
y: R (kΩ) | 0 | 4
curve: R | k/1000*(x/10)^(2*g)
slider: k | R at 10 cm (Ω) | 100 | 500 | 20 | 200
slider: g | light response | 0.5 | 1 | 0.05 | 0.7
preset: Sample LDR | k=200, g=0.7
preset: R follows d² | k=200, g=1
note: With response 1 the resistance would grow as the square of the distance. Real LDRs respond less strongly. (A simple model, not a data sheet.)
```

```ng-numerical
id: act-intensity
title: How much light is left?
question: A small lamp is moved from {{a}} cm to {{b}} cm from an LDR. What percentage of the first intensity now falls on it?
var: a | 10 | 20 | 5
var: b | 25 | 60 | 5
answer: 100*a^2/b^2
unit: %
dp: 1
tol: 3
step: $\dfrac{I_2}{I_1}=\left(\dfrac{ {{a}} }{ {{b}} }\right)^2={{a^2/b^2:3}}$
step: That is **{{100*a^2/b^2:1}} %** of the first intensity
```

<aside class="side-note"><b>Side note:</b> A clip on a fingertip measures oxygen in the blood with the same two kinds of part: LEDs that shine red and infrared light through the finger, and a light sensor on the other side. Blood rich in oxygen lets more of the red light through.</aside>

```ng-mnemonic
id: act-ldr-trick
title: What light does to an LDR
trick: **L**ight up, **D**own goes **R**
meaning: LDR: when the **L**ight goes up, **D**own goes the **R**esistance.
prompt: What happens to the resistance of an LDR when more light falls on it?
```

```ng-mnemonic
id: act-led-leg
title: Which leg of an LED is positive?
trick: The **l**onger **l**eg **l**eads: it gets the plus
meaning: The longer leg of an LED is the p side (anode) and goes to +.
prompt: Which leg of an LED is joined to the + terminal?
```

**In one breath:** Lamp farther, light weaker, resistance higher; keep the lamp's brightness fixed and the room dark.
