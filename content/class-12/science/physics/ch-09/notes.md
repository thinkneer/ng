# Ch 9 · Ray Optics and Optical Instruments

On a hot May afternoon on the highway to Jaipur, the road ahead turns into a lake. You can see the sky shining in it and even the cars reflected upside down. Drive closer and the water is gone. Light really did come up from that road, bent by layers of hot air; your brain assumed, as it always does, that light travels in straight lines. This chapter is about when that is true, when light bends, and how people learnt to bend it on purpose to see moons, cells and fleas.

Ray optics treats light as **rays** travelling in straight lines. That works whenever the things light meets (mirrors, lenses, raindrops) are far bigger than its wavelength, about half a micrometre. With two laws, reflection and refraction, and one careful sign convention, you can explain mirrors, lenses, prisms, sparkling diamonds and optical fibres, and design microscopes and telescopes. Boards ask for these formulas and diagrams every year.

*Read beside the book:* [NCERT Physics Part II, Chapter 9](https://ncert.nic.in/textbook.php?leph2=1-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Laws of reflection and refraction, mirror and lens formulas** (Class 10, Light).
- **Refractive index as a ratio of speeds** (Class 10, Light): $n=c/v$.
- **Sign convention** (Class 10, Light): distances from the pole, along the incident light positive.
- **Small-angle trigonometry** (Class 11 Maths): $\sin\theta\approx\tan\theta\approx\theta$ in radians.
:::

## Mirrors and the sign convention

*NCERT 9.1, 9.2 · Figures 9.1 to 9.5 · Example 9.3 · Exercise Q9.1*

Reflection follows two rules: the angle of incidence equals the angle of reflection, and the incident ray, reflected ray and normal lie in one plane. A curved mirror obeys them at every point; only the normal changes direction from point to point. That is how it gathers light or spreads it out.

Signs follow the **Cartesian sign convention**. Measure every distance from the pole P along the [[principal axis|principal-axis]]. Distances in the direction of the incident light are positive; distances against it are negative. Heights above the axis are positive, heights below are negative. Draw the light coming from the left and three things follow at once: the object distance $u$ is always negative, a concave mirror has a negative $f$, and a convex mirror has a positive $f$.

<aside class="side-note"><b>Side note:</b> Paraxial means "beside the axis". Rays far from the axis meet a little nearer the mirror, so a wide spherical mirror gives a blurred focus. That flaw is called spherical aberration.</aside>

Rays close to the axis ([[paraxial rays|paraxial-ray]]) that arrive parallel to it all meet at one point, the focus F, which sits halfway between the pole and the [[centre of curvature|centre-of-curvature]] C. So $f=R/2$.

<aside class="side-note"><b>Side note:</b> Large solar kitchens in India use big concave mirrors to bring sunlight to a focus and cook for thousands of people a day.</aside>

:::formula Mirror formula
$\dfrac1v+\dfrac1u=\dfrac1f$,   $f=\dfrac R2$

Magnification $m=\dfrac{h'}{h}=-\dfrac vu$ (negative: real and inverted; positive: virtual and erect)
:::

```ng-figure
id: ch09-mirror
title: Concave mirror image
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Concave mirror forming a real inverted image of an object beyond C" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,100L330,100" stroke-width="0.8"/><path class="u" d="M290.5,30 A120,120 0 0 1 290.5,170" stroke-width="2.4"/><circle cx="180" cy="100" r="2.2" fill="currentColor"/><circle cx="240" cy="100" r="2.2" fill="currentColor"/><path d="M150,100L150,70" stroke-width="2"/><path d="M150,70L152.4,75.5L147.6,75.5Z" fill="currentColor" stroke="none"/><path class="u" d="M200,100L200,120" stroke-width="2"/><path class="uf" d="M200,120L197.6,114.5L202.4,114.5Z" stroke="none"/><path d="M150,70L296.2,70L200,120" stroke-width="1.3"/><path d="M150,70L296.2,70" stroke-width="0.01"/><path d="M226.1,70L221.5,72L221.5,68Z" fill="currentColor" stroke="none"/><path d="M296.2,70L200,120" stroke-width="0.01"/><path d="M245.4,96.4L248.5,92.5L250.4,96.1Z" fill="currentColor" stroke="none"/><path d="M150,70L298.3,120L200,120" stroke="#E0B400" stroke-width="1.3"/><path d="M150,70L298.3,120" stroke="#E0B400" stroke-width="0.01"/><path d="M227,96L222,96.4L223.3,92.6Z" fill="#E0B400" stroke="none"/><path d="M298.3,120L200,120" stroke="#E0B400" stroke-width="0.01"/><path d="M246.2,120L250.7,118L250.7,122Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="180" y="115">C</text><text x="240" y="115">F</text><text x="308" y="115" text-anchor="start">P</text><text x="150" y="115">object</text><text class="uf" x="222" y="134" text-anchor="start">image</text><text x="300" y="190" text-anchor="end" font-size="11">object beyond C → real, inverted, diminished</text></g></svg>
caption: Concave mirror, object beyond C: a ray parallel to the axis reflects through F; a ray through F reflects parallel to the axis. They meet between F and C: real, inverted, diminished.
part: 180, 100 | C (centre of curvature) | R = 2f.
part: 240, 100 | F (focus) | Parallel rays reflect through it.
part: 150, 70 | Object (beyond C) | u is negative.
part: 200, 120 | Image | Real, inverted, diminished, between F and C.
```

To find an image, send two of the easy rays from the top of the object: one parallel to the axis (it reflects through F), one through F (it reflects parallel), or one aimed at C (it comes straight back). Where they meet, or seem to meet, is the image.

:::skeleton Worked example: concave mirror
*Object 15 cm in front of a concave mirror, $f=10$ cm. Find the image.*

$u=-15$ cm, $f=-10$ cm; $\dfrac1v=\dfrac1f-\dfrac1u=-\dfrac1{10}+\dfrac1{15}=-\dfrac1{30}$ [1]

$v=-30$ cm; $m=-\dfrac vu=-2$ [½]

**Image 30 cm in front of the mirror, real, inverted, twice the size** [½]
:::

:::tip Signs before substituting
Put in the sign of every known quantity first, then solve. The sign of the answer tells you the nature of the image.
:::

A **convex mirror** bulges towards the object. Parallel rays spread out as if from a focus behind the mirror, so the image is always behind the mirror, virtual, erect and smaller. That wide view suits the side of a car and a blind turn on a hill road.

```ng-figure
id: ch09-convex-mirror
title: Convex mirror image
svg:
<svg viewBox="0 0 380 196" role="img" aria-label="Convex mirror forming a virtual erect diminished image" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L370,100" stroke-width="0.8"/><path class="u" d="M248.5,36 A120,120 0 0 0 248.5,164" stroke-width="2.4"/><path d="M247.1,40l6,-6M239.4,56l7,-6M234.3,72l7,-6M234.3,128l7,-6M239.4,144l7,-6M247.1,160l6,-6" stroke-width="0.8"/><circle cx="290" cy="100" r="2.2" fill="currentColor"/><circle cx="350" cy="100" r="2.2" fill="currentColor"/><path d="M110,100L110,60" stroke-width="2"/><path d="M110,60L112.4,65.5L107.6,65.5Z" fill="currentColor" stroke="none"/><path d="M110,60L236.9,60" stroke-width="1.3"/><path d="M182.5,60L177,62.4L177,57.6Z" fill="currentColor" stroke="none"/><path d="M236.9,60L161,2.9" stroke-width="1.3"/><path d="M192.9,26.9L198.8,28.3L195.9,32.1Z" fill="currentColor" stroke="none"/><path d="M236.9,60L290,100" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M110,60L231.6,80.3" stroke="#E0B400" stroke-width="1.3"/><path d="M179.6,71.6L173.8,73.1L174.6,68.3Z" fill="#E0B400" stroke="none"/><path d="M231.6,80.3L172.4,70.4" stroke="#E0B400" stroke-width="1.3"/><path d="M196.4,74.4L202.2,72.9L201.4,77.7Z" fill="#E0B400" stroke="none"/><path d="M231.6,80.3L350,100" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><path class="u" d="M272.9,100L272.9,87.2" stroke-width="2" stroke-dasharray="3 2"/><path class="uf" d="M272.9,87.2L275.3,92.7L270.5,92.7Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="290" y="116">F</text><text x="350" y="116">C</text><text x="110" y="116">object</text><text x="222" y="116" text-anchor="end">P</text><text class="uf" x="272.9" y="74" font-size="11">image</text><text x="360" y="190" text-anchor="end" font-size="11">virtual, erect, diminished, behind the mirror</text></g></svg>
caption: A ray parallel to the axis reflects as if it came from F behind the mirror; a ray aimed at C comes straight back. Extended backwards they meet behind the mirror: virtual, erect, diminished.
part: 237, 140 | Convex mirror | Bulges towards the object; f and R are positive.
part: 160, 60 | Ray parallel to the axis | Reflects as if it came from F.
part: 273, 95 | Image | Virtual, erect, diminished, between P and F.
part: 320, 95 | Ray aimed at C | Meets the mirror along the normal, so it comes straight back.
```

```ng-numerical
id: mirror-formula
title: Concave mirror with fresh numbers
question: An object is {{u}} cm in front of a concave mirror of focal length {{f}} cm. Find the image distance and magnification (take distances against the incident light as negative).
var: u | 25 | 60 | 5
var: f | 10 | 20 | 5
let: v = 1/(-1/f + 1/u)
answer: v
unit: cm
dp: 1
step: $u=-{{u}}$ cm, $f=-{{f}}$ cm; $\dfrac1v=\dfrac1f-\dfrac1u=-\dfrac1{ {{f}} }+\dfrac1{ {{u}} }$
step: $v=$ **{{v:1}} cm** (negative: real image in front); $m=-\dfrac vu={{v/u}}$ (inverted)
```

```ng-mnemonic
id: sign-convention
title: Cartesian sign convention
trick: **"Roshni ki disha mein plus"** (along the light, plus)
meaning: Measure from the pole; along the incident light is **+**, against it is **−**; above the axis **+**.
meaning: So $u$ is always negative; concave mirror and concave lens have negative $f$.
prompt: State the Cartesian sign convention for mirrors and lenses.
```

```ng-draw
id: draw-concave-mirror
title: Draw the ray diagram for a concave mirror, object beyond C
svg: ref: notes#ch09-mirror
time: 3
```

**In one breath:** With distances measured from the pole and the incident direction positive, $\frac1v+\frac1u=\frac1f$, $f=R/2$ and $m=-v/u$; the signs tell you real or virtual, and a convex mirror always gives a small, erect, virtual image.

## What the mirror formula tells you without a drawing

*NCERT 9.2.2, 9.2.3 · Figure 9.6 · Examples 9.1, 9.2, 9.4 · Exercises Q9.2, Q9.15, Q9.30*

Solve the formula for $v$ once and it answers every "where is the image?" question:

$$v=\frac{uf}{u-f}$$

Walk an object in towards a [[concave mirror|concave-mirror]] and the image walks out to meet it, passes it at C, runs off to infinity, and comes back from behind the mirror, upright and large.

```ng-fill
id: concave-mirror-positions
title: Concave mirror: six places, six images
cols: Object | Image
row: Very far away | [[at F: a point]]
row: Beyond C | [[between F and C: real, smaller]]
row: At C | [[at C: real, same size]]
row: Between C and F | [[beyond C: real, larger]]
row: At F | [[at infinity]]
row: Between F and P | [[behind the mirror: virtual, erect, larger]]
```

```ng-figure
id: ch09-mirror-near
title: Object between F and P
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="Object between the focus and the pole of a concave mirror; the reflected rays spread out and seem to come from a larger upright image behind the mirror" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,120L334,120" stroke-width="0.8"/><path class="u" d="M209.4,177.3L211.3,172.1L213,166.8L214.5,161.4L215.9,156L217.1,150.5L218,145L218.8,139.5L219.4,133.9L219.8,128.4L220,122.8L220,117.2L219.8,111.6L219.4,106.1L218.8,100.5L218,95L217.1,89.5L215.9,84L214.5,78.6L213,73.2L211.3,67.9L209.4,62.7" stroke-width="2.4"/><circle cx="60" cy="120" r="2.4" fill="currentColor" stroke="none"/><circle cx="140" cy="120" r="2.4" fill="currentColor" stroke="none"/><circle cx="220" cy="120" r="2.4" fill="currentColor" stroke="none"/><path d="M180,120L180,90" stroke-width="2"/><path d="M180,90L182.8,96.3L177.2,96.3Z" fill="currentColor" stroke="none"/><path class="u" d="M300,120L300,60" stroke-width="2" stroke-dasharray="4 3"/><path class="uf" d="M300,60L302.8,66.3L297.2,66.3Z" fill="currentColor" stroke="none"/><path d="M180,90L217.2,90" stroke-width="1.5"/><path d="M206,90L200.2,92.6L200.2,87.4Z" fill="currentColor" stroke="none"/><path d="M217.2,90L60,146.9" stroke-width="1.5"/><path d="M138.6,118.5L143.1,114.1L144.9,118.9Z" fill="currentColor" stroke="none"/><path d="M217.2,90L300,60" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M180,90L215.2,81.2" stroke="#E0B400" stroke-width="1.5"/><path d="M206.4,83.4L201.4,87.3L200.2,82.3Z" fill="#E0B400" stroke="none"/><path d="M180,90L60,120" stroke="#E0B400" stroke-width="1.5"/><path d="M108,108L113,104.1L114.2,109.1Z" fill="#E0B400" stroke="none"/><path d="M215.2,81.2L300,60" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="60" y="137">C</text><text x="140" y="137">F</text><text x="212" y="137">P</text><text x="180" y="137">object</text><text x="300" y="137">image</text></g></svg>
caption: The last case: a shaving mirror. The rays spread out after reflection, so the image is behind the mirror. Here u = −40, f = −80 and v = +80: twice as tall.
part: 180, 96 | Object inside F | Closer than the focal length.
part: 95, 111 | Reflected through F | The ray that came in parallel to the axis.
part: 300, 88 | Virtual image | Erect and larger; no screen can catch it.
part: 214, 78 | Ray aimed along a radius | It comes straight back on itself.
```

For a [[convex mirror|convex-mirror]], $f$ is positive and $u$ negative, so $\frac1v=\frac1f+\frac1{|u|}$. This is positive and more than $\frac1f$, so $0<v<f$: the image is virtual and never farther back than F.

Two more results that examiners like:

- **Half the mirror covered:** every part of a mirror forms the whole image. Cover half and you still see all of it, at half the brightness.
- **A mirror that turns by $\theta$** turns the reflected ray by $2\theta$, because both $i$ and $r$ grow by $\theta$.

```ng-figure
id: ch09-turning-mirror
title: Turn the mirror by θ, the ray turns by 2θ
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="A mirror turned through a small angle theta turns the reflected ray through two theta" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M80,150L260,150" stroke-width="2.2"/><path class="u" d="M82,131.3L258,168.7" stroke-width="2.2" stroke-dasharray="6 4"/><path d="M170,24L170,150" stroke-width="1.5"/><path d="M170,87L167.4,81.2L172.6,81.2Z" fill="currentColor" stroke="none"/><path d="M170,150L216.8,44.9" stroke="#E0B400" stroke-width="1.6"/><path d="M216.8,44.9L216.8,51.8L211.6,49.5Z" fill="#E0B400" stroke="none"/><path d="M170,150L191.6,48.3" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M170,80L172.1,80L174.2,80.1L176.3,80.3L178.4,80.5L180.4,80.8L182.5,81.1L184.6,81.5L186.6,82L188.6,82.5L190.6,83.1L192.6,83.8L194.6,84.5L196.5,85.2L198.5,86.1" stroke="#E0B400" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="160" y="40" text-anchor="end">light in</text><text x="160" y="55" text-anchor="end">and back</text><text x="224.8" y="48.9" text-anchor="start">back after the turn</text><text x="204" y="98" text-anchor="start">2θ</text><text x="48" y="170">mirror</text><text x="262" y="190">turned by θ</text></g></svg>
caption: Light falls straight on the mirror and comes back. Turn the mirror by θ: the normal turns by θ, and the reflected ray by 2θ.
part: 170, 96 | Ray falling on the mirror | Before the turn it returns along the same line.
part: 212, 58 | Reflected ray | Turned by 2θ. The dashed line between is the new normal, turned by θ.
part: 235, 164 | Mirror after the turn | Turned by θ.
```

<aside class="side-note"><b>Side note:</b> Lay a phone along the axis of a concave mirror: its near end and far end have different $u$, so they are magnified differently and the image is stretched out of shape.</aside>

<aside class="side-note"><b>Side note:</b> A sensitive galvanometer carries a tiny mirror on its coil. A turn of 2° swings the light spot by 4°, which on a wall 1 m away is about 7 cm: a pointer of light with no weight.</aside>

```ng-graph
id: runner-in-mirror
title: How fast the runner's image moves
x: distance x (m) | 0 | 20
y: speed (m/s) | 0 | 4
curve: speed of the image | 4*(f/(f+x))^2
slider: f | $f$ (m) | 0.5 | 2 | 0.5 | 1
note: The runner comes at a steady 4 m/s. Slide your eye from right to left: the image crawls, then rushes in the last two metres. The runner never changed speed.
```

```ng-explain
id: half-covered-mirror
prompt: The lower half of a concave mirror is painted black. In three lines, say what happens to the image of a candle and why.
lines: 3
answer: Every point of the candle sends rays to all parts of the mirror, and the laws of reflection hold at each part. The upper half still brings those rays to the same image points, so the whole candle is seen. Only half the light arrives, so the image is half as bright.
```

**In one breath:** $v=uf/(u-f)$ gives every case: a concave mirror's image is real until the object passes F, a convex mirror's is always virtual, erect and small; half a mirror still gives a whole image.

## Refraction and refractive index

*NCERT 9.3 · Figure 9.8 · Equations 9.10, 9.11 · Exercise Q9.4*

When light crosses from one medium into another, it changes speed, and if it arrives at a slant, it changes direction. Picture a wide marching band crossing from road onto sand at an angle: the side that touches the sand first slows first, so each row swings round.

<aside class="discovery"><span class="discovery__kicker">Discovery · Baghdad, 984 and Leiden, 1621</span><b class="discovery__title">The law of refraction, found twice</b><figure><img src="content/class-12/science/physics/ch-09/art/ibn-sahl.jpg" alt="A page of an Arabic manuscript with a geometric drawing of rays and a curved lens surface above lines of handwritten text" loading="lazy" width="200"><figcaption>A page of Ibn Sahl's treatise on burning mirrors and lenses (about 984). Milli Library, Tehran, MS 867. Public domain, via Wikimedia Commons.</figcaption></figure><p>A thousand years ago the mathematician Ibn Sahl, working out how to shape a lens that would focus sunlight, drew the rule that a ray follows as it enters glass. His work was then forgotten. Six centuries later the Dutch astronomer Willebrord Snell found the same rule again but never printed it. Today it carries Snell's name, and it is the whole of this section.</p><p class="discovery__why"><b>Why it matters here:</b> $n_1\sin i=n_2\sin r$ is where every refraction question in this chapter starts.</p></aside>

<aside class="side-note"><b>Side note:</b> In glass light travels at about $2\times10^8$ m s⁻¹, two-thirds of its speed in air. In diamond it drops to about $1.24\times10^8$ m s⁻¹.</aside>

The [[refractive index|refractive-index]] of a medium is $n=c/v$, how many times slower light is there than in vacuum. [[Snell's law|snells-law]] links the angles: $n_1\sin i=n_2\sin r$. Going into a denser medium (larger $n$), light bends **towards** the normal; into a rarer one, away. The source sets the frequency, so the wavelength shrinks: $\lambda_\text{medium}=\lambda/n$.

```ng-figure
id: ch09-snell
title: Refraction at an air–glass surface
svg:
<svg viewBox="0 0 380 196" role="img" aria-label="Refraction of a ray from air into glass, bending towards the normal" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M10,100L10,190L370,190L370,100Z" stroke="none" fill-opacity="0.08"/><path d="M10,100L370,100" stroke-width="1.6"/><path d="M190,18L190,182" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M105.7,29.3L190,100" stroke-width="1.3"/><path d="M154.2,69.9L148.4,68.3L151.5,64.6Z" fill="currentColor" stroke="none"/><path class="u" d="M190,100L241.1,186" stroke-width="1.3"/><path class="uf" d="M219.5,149.7L214.6,146.1L218.7,143.7Z" stroke="none"/><path d="M190,100L251.3,48.6" stroke-width="0.8"/><path d="M225.8,69.9L223.1,75.3L220.1,71.6Z" fill="currentColor" stroke="none"/><path d="M190,66A34,34 0 0 0 164,78.1" stroke="#E0B400" stroke-width="1.4"/><path d="M190,140A40,40 0 0 0 210.4,134.4" stroke="#E0B400" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="20" y="88" text-anchor="start" font-size="11">air (n₁ = 1)</text><text x="20" y="182" text-anchor="start" font-size="11">glass (n₂ = 1.5)</text><text x="178" y="58" font-style="italic">i</text><text x="203" y="152" font-style="italic">r</text><text x="196" y="16" text-anchor="start" font-size="11">normal</text><text x="255.3" y="52.6" text-anchor="start" font-size="11">weak reflection</text></g></svg>
caption: From air into glass the ray slows down and bends towards the normal, so r is smaller than i; a little light is also reflected.
part: 148, 65 | Incident ray | Angle of incidence i, measured from the normal.
part: 234, 174 | Refracted ray | Bends towards the normal: r < i in the denser medium.
part: 190, 172 | Normal | Every angle is measured from it, never from the surface.
part: 320, 100 | Boundary | n₁ sin i = n₂ sin r holds here.
```

:::formula Refraction
$n_1\sin i=n_2\sin r$;   $n_{21}=\dfrac{n_2}{n_1}=\dfrac{v_1}{v_2}$
:::

The index of glass seen from water is the ratio of the two: $n_{gw}=\dfrac{n_g}{n_w}$. Light can always run backwards along its path, so $n_{12}=\dfrac1{n_{21}}$.

<aside class="side-note"><b>Side note:</b> "Optically denser" only means light is slower there, not that the stuff is heavier. Turpentine floats on water, yet its refractive index (1.47) is larger than water's (1.33).</aside>

```ng-fill
id: what-changes-in-glass
title: Light goes from air into glass at a slant
cols: Quantity | What happens
row: Speed | [[falls to c/n]]
row: Frequency | [[stays the same]]
row: Wavelength | [[shrinks to λ/n]]
row: Direction | [[bends towards the normal]]
row: Direction, if it falls straight on | [[no bending; still slower]]
```

**In one breath:** Snell's law $n_1\sin i=n_2\sin r$ with $n=c/v$; light slows and bends towards the normal in a denser medium, and its frequency never changes.

## Slabs, pools and raised images

*NCERT 9.3 · Figures 9.9, 9.10 · Exercises Q9.3, Q9.16*

A coin at the bottom of a glass of water looks raised. Its rays bend away from the normal as they leave the water, and your eye traces them straight back to a point higher up. A swimming pool looks shallow for the same reason: never judge its depth by eye.

```ng-figure
id: ch09-apparent-depth
title: Why a coin under water looks raised
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="A coin under water looks raised" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M20,70L20,190L300,190L300,70Z" stroke="none" fill-opacity="0.08"/><path d="M20,70L300,70" stroke-width="1.6"/><path class="u" d="M138,172L162,172" stroke-width="3"/><path d="M150,170L150,70" stroke-width="1.3"/><path d="M150,112.2L152.4,117.8L147.6,117.8Z" fill="currentColor" stroke="none"/><path d="M150,70L150,22" stroke-width="1.3"/><path d="M150,40.8L152.4,46.3L147.6,46.3Z" fill="currentColor" stroke="none"/><path d="M150,170L171.3,70" stroke-width="1.3"/><path d="M162.3,112.3L163.5,118.2L158.8,117.2Z" fill="currentColor" stroke="none"/><path d="M171.3,70L185.6,20" stroke-width="1.3"/><path d="M179.9,39.9L180.7,45.8L176.1,44.5Z" fill="currentColor" stroke="none"/><path d="M171.3,70L150,143.9" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M144,143.9L156,143.9" stroke="#E0B400" stroke-width="3"/><path d="M171.3,44L171.3,96" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M181.6,14Q191.6,0 201.6,14Q191.6,28 181.6,14Z" stroke-width="1.2"/><circle cx="191.6" cy="14" r="3" fill="currentColor"/><path d="M110,70L110,170M106,70L114,70M106,170L114,170" stroke-width="0.8"/><path d="M90,70L90,143.9M86,143.9L94,143.9" stroke-width="0.8" stroke="#E0B400"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="28" y="62" text-anchor="start" font-size="11">air</text><text x="292" y="184" text-anchor="end" font-size="11">water</text><text x="166" y="176" text-anchor="start" font-size="11">coin</text><text x="162" y="147.9" text-anchor="start" font-size="11" fill="#E0B400">seen here</text><text x="104" y="130" text-anchor="end" font-size="11">real</text><text x="84" y="112" text-anchor="end" font-size="11" fill="#E0B400">apparent</text><text x="205.6" y="18" text-anchor="start" font-size="11">eye</text></g></svg>
caption: Rays from the coin bend away from the normal as they leave the water. Traced back in straight lines, they seem to come from a point higher up: apparent depth = real depth / n.
part: 140, 172 | Coin (real position) | At the real depth.
part: 171, 70 | Ray leaves the water | Bends away from the normal (denser to rarer).
part: 138, 144 | Apparent position | Real depth / n, about ¾ of the real depth for water.
```

:::formula Apparent depth and raising
Apparent depth $=\dfrac{\text{real depth}}{n}$ (seen from above, near the normal)

A layer of thickness $t$ raises what is under it by $t\left(1-\dfrac1n\right)$
:::

The second line works for a glass slab held anywhere between your eye and the page: only its thickness counts, not its height.

```ng-numerical
id: apparent-depth
title: How far does the coin rise?
question: A coin lies at the bottom of a tank filled with water ($n=1.33$) to a depth of {{d}} cm. Seen from directly above, how far does the coin appear to be raised?
var: d | 20 | 80 | 5
let: a = d/1.33
answer: d - a
unit: cm
dp: 1
step: Apparent depth $=\dfrac{\text{real depth}}{n}=\dfrac{ {{d}} }{1.33}={{a:1}}$ cm
step: Rise $={{d}}-{{a:1}}=$ **{{d - a:1}} cm**
```

A **parallel-sided slab** bends a ray twice, by equal and opposite amounts. So the ray that leaves is parallel to the ray that came in, only moved sideways: a [[lateral shift|lateral-shift]].

```ng-figure
id: ch09-slab
title: Light through a glass slab
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="A ray crosses a parallel-sided glass slab and leaves parallel to its first direction but shifted sideways" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect class="uf" x="20" y="70" width="304" height="90" fill-opacity=".12" stroke="none"/><path class="u" d="M20,70L324,70" stroke-width="1.6"/><path class="u" d="M20,160L324,160" stroke-width="1.6"/><path d="M48.5,10L120,70" stroke-width="1.5"/><path d="M87.8,43L81.7,41.3L85.1,37.3Z" fill="currentColor" stroke="none"/><path d="M120,70L173.5,160" stroke="#E0B400" stroke-width="1.5"/><path d="M149.4,119.5L144.2,115.9L148.7,113.2Z" fill="#E0B400" stroke="none"/><path d="M173.5,160L242.6,218" stroke-width="1.5"/><path d="M211.5,191.9L205.4,190.2L208.7,186.2Z" fill="currentColor" stroke="none"/><path d="M120,70L296.4,218" stroke-width="1" stroke-dasharray="4 3"/><path d="M120,28L120,112" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M173.5,118L173.5,204" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M100.1,53.3L101.2,52.1L102.3,50.9L103.5,49.9L104.8,48.9L106.2,48L107.6,47.2L109,46.4L110.5,45.8L112,45.3L113.6,44.8L115.2,44.5L116.8,44.2L118.4,44.1L120,44" stroke="#E0B400" stroke-width="1.4"/><path d="M193.4,176.7L192.3,177.9L191.1,179.1L189.9,180.1L188.6,181.1L187.3,182L185.9,182.8L184.4,183.6L183,184.2L181.4,184.7L179.9,185.2L178.3,185.5L176.7,185.8L175.1,185.9L173.5,186" stroke="#E0B400" stroke-width="1.4"/><path d="M190.3,174.1L212.5,147.7" stroke="#E0B400" stroke-width="2.2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="107" y="40" text-anchor="end" font-style="italic">i</text><text x="160.5" y="198" text-anchor="end" font-style="italic">e</text><text x="218.5" y="149.7" text-anchor="start" font-style="italic">d</text><text x="30" y="60" text-anchor="start">air</text><text x="30" y="120" text-anchor="start">glass</text><text x="30" y="180" text-anchor="start">air</text></g></svg>
caption: The ray bends towards the normal at the top face and away from it at the bottom face: e = i. The dashed line is the path without the slab; d is the sideways shift.
part: 72, 30 | Ray in air | Angle of incidence i.
part: 143, 109 | Ray in glass | Closer to the normal.
part: 226, 198 | Ray that leaves | Parallel to the first ray: e = i.
part: 204, 157 | Sideways shift d | d = t sin(i − r)/cos r: larger for a thicker slab or a larger i.
```

```ng-numerical
id: slab-raises-dot
title: A dot under a glass block
question: A glass block ($n=1.5$) of thickness {{t}} cm lies on a dot. By how much does the dot seem to rise, seen from straight above?
var: t | 3 | 15 | 1.5
answer: t/3
unit: cm
dp: 1
step: Rise $=t\left(1-\dfrac1n\right)={{t}}\left(1-\dfrac1{1.5}\right)$
step: Rise $=$ **{{t/3:1}} cm**, a third of the thickness
```

**In one breath:** Depth looks $n$ times smaller, a layer raises things by $t(1-1/n)$, and a parallel slab shifts a ray sideways without turning it.

## Total internal reflection

*NCERT 9.4 · Figures 9.11, 9.12 · Table 9.1 · Exercise Q9.5*

Light going from glass towards air bends away from the normal. Now tilt the incoming ray more and more. The refracted ray swings closer and closer to the surface until, at one angle, the [[critical angle|critical-angle]] $c$, it just grazes along it ($r=90^\circ$). Tilt it further and no light gets out at all. This is [[total internal reflection|total-internal-reflection]] (TIR), and unlike an ordinary mirror it loses no light.

<aside class="discovery"><span class="discovery__kicker">Discovery · Geneva, 1842 and London, 1953</span><b class="discovery__title">Light that follows a curve</b><p>Daniel Colladon lit a jet of water from behind in a dark lecture hall, and the light followed the curving jet all the way down into the basin. A century later Narinder Singh Kapany, a young man from Moga in Punjab, sent a picture down a bundle of glass fibres at Imperial College London, and later gave the field its name, fibre optics. Both used the trick in this section.</p><p class="discovery__why"><b>Why it matters here:</b> Every bounce inside the jet or the fibre is total internal reflection, so almost no light leaks out.</p></aside>

```ng-figure
id: ch09-tir
title: Total internal reflection
svg:
<svg viewBox="0 0 380 196" role="img" aria-label="Total internal reflection at a glass–air surface" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M10,90L10,190L370,190L370,90Z" stroke="none" fill-opacity="0.08"/><path d="M10,90L370,90" stroke-width="1.6"/><circle cx="300" cy="170" r="2.2" fill="currentColor"/><path d="M300,170L267.7,90" stroke-width="1.3"/><path d="M300,170L267.7,90" stroke-width="0.01"/><path d="M282.7,127.2L286.3,130.7L282.5,132.2Z" fill="currentColor" stroke="none"/><path d="M267.7,60L267.7,120" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M267.7,90L228.3,32.1" stroke-width="1.3"/><path d="M267.7,90L228.3,32.1" stroke-width="0.01"/><path d="M246.3,58.6L250.6,61.2L247.2,63.5Z" fill="currentColor" stroke="none"/><path d="M300,170L228.4,90" stroke="#E0B400" stroke-width="1.3"/><path d="M300,170L228.4,90" stroke="#E0B400" stroke-width="0.01"/><path d="M262.2,127.8L266.8,129.8L263.7,132.5Z" fill="#E0B400" stroke="none"/><path d="M228.4,60L228.4,120" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M228.4,90L138.4,89.5" stroke="#E0B400" stroke-width="1.3"/><path d="M228.4,90L138.4,89.5" stroke="#E0B400" stroke-width="0.01"/><path d="M180.4,89.7L185,87.7L185,91.8Z" fill="#E0B400" stroke="none"/><path class="u" d="M300,170L172,90" stroke-width="1.3"/><path class="u" d="M300,170L172,90" stroke-width="0.01"/><path class="uf" d="M233.4,128.4L238.4,129.1L236.2,132.6Z" stroke="none"/><path d="M172,60L172,120" stroke-width="0.8" stroke-dasharray="4 3"/><path class="u" d="M172,90L121.1,121.8" stroke-width="1.3"/><path class="u" d="M172,90L121.1,121.8" stroke-width="0.01"/><path class="uf" d="M144,107.5L146.8,103.3L148.9,106.8Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="20" y="80" text-anchor="start" font-size="11">air (rarer)</text><text x="20" y="182" text-anchor="start" font-size="11">glass (denser)</text><text x="308" y="174" text-anchor="start">O</text><text x="224.3" y="32.1" text-anchor="end" font-size="11">i &lt; c</text><text x="178.4" y="82" fill="#E0B400" font-size="11">i = c (grazes)</text><text class="uf" x="131.1" y="129.8" text-anchor="start" font-size="11">i &gt; c: TIR</text></g></svg>
caption: From glass towards air: a small angle refracts away from the normal; at the critical angle c the ray grazes the surface; beyond c all the light is reflected back (total internal reflection).
part: 300, 170 | Source in glass | Light goes from denser to rarer.
part: 267, 90 | i less than c | Refracts away from the normal.
part: 228, 90 | Critical angle c | Refracted ray grazes the surface; sin c = 1/n.
part: 208, 121 | i greater than c | All light reflected: TIR.
```

:::formula Critical angle
$\sin c=\dfrac{1}{n_{21}}=\dfrac{n_\text{rarer}}{n_\text{denser}}$ (glass–air: $c\approx42^\circ$; diamond: $c\approx24.4^\circ$)

TIR needs both: light going from denser to rarer, and $i>c$.
:::

:::tip Two conditions, both stated
Denser to rarer, **and** $i$ greater than the critical angle. One line earns one mark.
:::

A lamp at the bottom of a tank shows the critical angle on the surface. Light gets out only through a bright circle; outside it every ray is turned back. If the lamp is $h$ deep, the edge ray meets the surface at $c$, so the radius is $h\tan c$:

$$r=\frac{h}{\sqrt{n^2-1}}$$

```ng-graph
id: critical-angle-graph
title: sin c against refractive index
x: n (relative to air) | 1 | 2.5
y: sin c | 0 | 1
curve: sin c = 1/n | 1/x
note: The denser the medium, the smaller the critical angle. Glass ($n=1.5$): $\sin c=0.67$, $c\approx42^\circ$. Diamond ($n=2.42$): $\sin c=0.41$, $c\approx24^\circ$.
```

```ng-fill
id: critical-angles
title: Critical angles worth knowing
cols: Medium (to air) | n | Critical angle
row: Water | 1.33 | [[about 49°]]
row: Glass | 1.5 | [[about 42°]]
row: Dense flint glass | 1.62 | [[about 38°]]
row: Diamond | [[2.42]] | about 24°
```

```ng-numerical
id: bright-circle
title: The bright circle over a lamp
question: A small lamp lies {{h}} cm deep in water ($n=\frac43$). Find the area of the surface through which its light comes out.
var: h | 30 | 90 | 10
let: r2 = h*h/(16/9 - 1)
answer: pi*r2/10000
unit: m²
dp: 2
step: $\sin c=\frac34$, so $r^2=\dfrac{h^2}{n^2-1}=\dfrac{ {{h}}^2}{0.778}={{r2:0}}$ cm²
step: Area $=\pi r^2=$ **{{pi*r2/10000:2}} m²**
```

```ng-draw
id: draw-tir
title: Draw rays at, below and above the critical angle
svg: ref: notes#ch09-tir
time: 3
```

**In one breath:** Going from denser to rarer beyond the critical angle ($\sin c=1/n$), no light gets out: all of it reflects.

## Prisms, fibres, diamonds and mirages

*NCERT 9.4.1 · Figures 9.13, 9.14 · Exercise Q9.17*

Four places where total internal reflection does the work:

- **Fibres**: an [[optical fibre|optical-fibre]] is hair-thin glass with a core of higher refractive index than the [[cladding]] around it. Light entering at a small angle meets the boundary at more than the critical angle every time, so repeated TIR carries it along with almost no loss, even round gentle bends. Fibres carry internet signals, and in an endoscope they show the inside of the stomach.
- **Totally reflecting prisms**: a right-angled glass [[prism]] turns light through 90° or 180° by TIR, because 45° is more than glass's 42°. Binoculars use them; no silvered mirror is as bright.
- **Sparkle of a diamond**: its critical angle is so small that light is trapped by TIR again and again; the cut lets it out mostly through the top.
- **Mirage**: a [[mirage]] needs a hot road, where the air just above the tarmac is hotter and rarer. Light from the sky bends more and more through the layers until it is totally reflected upwards: the "lake" from the start of this chapter.

```ng-figure
id: ch09-prisms
title: What a 45° prism can do
svg:
<svg viewBox="0 0 344 320" role="img" aria-label="Three right-angled glass prisms that turn light by 90 degrees, by 180 degrees, and swap two rays top for bottom" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf u" d="M50,20L50,110L140,110Z" fill-opacity=".12" stroke-width="1.8"/><path d="M8,65L50,65L95,65L95,110L95,142" stroke="#E0B400" stroke-width="1.5"/><path d="M31.1,65L25.3,67.6L25.3,62.4Z" fill="#E0B400" stroke="none"/><path d="M95,89.8L92.4,84L97.6,84Z" fill="#E0B400" stroke="none"/><path d="M95,127.6L92.4,121.8L97.6,121.8Z" fill="#E0B400" stroke="none"/><path class="uf u" d="M230,20L230,120L280,70Z" fill-opacity=".12" stroke-width="1.8"/><path d="M184,45L230,45L255,45L255,95L230,95L184,95" stroke="#E0B400" stroke-width="1.5"/><path d="M209.3,45L203.5,47.6L203.5,42.4Z" fill="#E0B400" stroke="none"/><path d="M255,72.5L252.4,66.7L257.6,66.7Z" fill="#E0B400" stroke="none"/><path d="M204.7,95L210.5,92.4L210.5,97.6Z" fill="#E0B400" stroke="none"/><path class="uf u" d="M70,290L270,290L170,190Z" fill-opacity=".12" stroke-width="1.8"/><path d="M20,278L82,278L121.6,290L235.5,255.5L325,255.5" stroke="#E0B400" stroke-width="1.5"/><path d="M54.1,278L48.3,280.6L48.3,275.4Z" fill="#E0B400" stroke="none"/><path d="M103.8,284.6L97.5,285.4L99,280.4Z" fill="#E0B400" stroke="none"/><path d="M184.2,271L179.4,275.2L177.9,270.2Z" fill="#E0B400" stroke="none"/><path d="M284.7,255.5L278.9,258L278.9,252.9Z" fill="#E0B400" stroke="none"/><path d="M20,256L104,256L216.1,290L257.5,277.5L325,277.5" stroke-width="1.5"/><path d="M66.2,256L60.4,258.6L60.4,253.4Z" fill="currentColor" stroke="none"/><path d="M165.6,274.7L159.4,275.5L160.9,270.5Z" fill="currentColor" stroke="none"/><path d="M238.8,283.1L234.1,287.3L232.6,282.3Z" fill="currentColor" stroke="none"/><path d="M294.6,277.5L288.8,280L288.8,274.9Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="118" y="45" text-anchor="start">turns by 90°</text><text x="256" y="140">turns by 180°</text><text x="170" y="312">turns the picture upside down</text><text x="26" y="250">1</text><text x="26" y="272">2</text></g></svg>
caption: Inside the glass each ray meets the long or short face at more than 42°, so it is totally reflected. In the lower prism rays 1 and 2 change places.
part: 95, 65 | Reflected at 45° | More than the critical angle, 42°.
part: 255, 70 | Two reflections | The ray goes back the way it came.
part: 170, 270 | Rays cross inside | The one on top leaves at the bottom: the picture is inverted, not enlarged.
```

```ng-figure
id: ch09-mirage
title: How a mirage forms (not to scale)
svg:
<svg viewBox="0 0 344 215" role="img" aria-label="Light from the sky curves up through hot air near a road and reaches the eye as if it came from the ground" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect class="uf" x="8" y="120" width="328" height="30" fill-opacity=".18" stroke="none"/><rect class="uf" x="8" y="98" width="328" height="22" fill-opacity=".08" stroke="none"/><path d="M8,150L336,150" stroke-width="2.4"/><path d="M30,70L40,78L50,85.5L60,92.5L70,98.9L80,104.8L90,110.2L100,115.1L110,119.4L120,123.2L130,126.5L140,129.2L150,131.4L160,133.1L170,134.2L180,134.9L190,135L200,134.5L210,133.6L220,132.1L230,130.1L240,127.6L250,124.5L260,120.9L270,116.8L280,112.1L290,106.9L300,101.2L310,95" stroke="#E0B400" stroke-width="1.8"/><path d="M90,110.2L83.7,109.8L86.1,105.2Z" fill="#E0B400" stroke="none"/><path d="M280,112.1L275.9,116.9L273.7,112.2Z" fill="#E0B400" stroke="none"/><path d="M310,95L156.1,195" stroke-width="1" stroke-dasharray="4 3"/><path d="M318,89.0Q306,95.0 318,101.0" stroke-width="1.6"/><circle cx="315" cy="95" r="2.4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="36" y="58" text-anchor="start">light from the sky</text><text x="330" y="80" text-anchor="end">eye</text><text x="16" y="113" text-anchor="start">warm air</text><text x="16" y="142" text-anchor="start">hot, rarer air</text><text x="150.1" y="199" text-anchor="end">seems to come from here</text><text x="330" y="166" text-anchor="end">road</text></g></svg>
caption: Air is hottest and rarest at the road. Light from the sky bends a little at each layer, turns back up, and the eye traces it straight back to the ground.
part: 50, 86 | Light from the sky | Passing from denser into rarer air.
part: 187, 135 | Turning point | Total internal reflection: the ray starts to climb.
part: 250, 134 | Traced back | The eye assumes straight lines, so it sees sky on the road.
```

```ng-figure
id: ch09-fibre
title: Optical fibre
svg:
<svg viewBox="0 40 380 150" role="img" aria-label="Light guided along an optical fibre by repeated total internal reflection" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M20,62L340,62L340,138L20,138Z" stroke="none" fill-opacity="0.06"/><path class="uf" d="M20,80L340,80L340,120L20,120Z" stroke="none" fill-opacity="0.14"/><path d="M20,62L340,62M20,138L340,138" stroke-width="1.2"/><path class="u" d="M20,80L340,80M20,120L340,120" stroke-width="1"/><path d="M4,64L20,96" stroke-width="1.3"/><path d="M14,84.1L9.4,80.2L13.7,78.1Z" fill="currentColor" stroke="none"/><path d="M20,96L68,120L148,80L228,120L308,80L330,91" stroke="#E0B400" stroke-width="1.3"/><path d="M48.9,110.4L42.9,110.1L45,105.8Z" fill="#E0B400" stroke="none"/><path d="M114.5,96.8L110.6,101.4L108.5,97.1Z" fill="#E0B400" stroke="none"/><path d="M194.5,103.2L188.5,102.9L190.6,98.6Z" fill="#E0B400" stroke="none"/><path d="M274.5,96.8L270.6,101.4L268.5,97.1Z" fill="#E0B400" stroke="none"/><path d="M322.6,87.3L316.6,87L318.7,82.7Z" fill="#E0B400" stroke="none"/><path d="M68,106L68,120" stroke-width="0.7" stroke-dasharray="2 2"/><path d="M148,80L148,94" stroke-width="0.7" stroke-dasharray="2 2"/><path d="M228,106L228,120" stroke-width="0.7" stroke-dasharray="2 2"/><path d="M308,80L308,94" stroke-width="0.7" stroke-dasharray="2 2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="180" y="55" font-size="11">cladding (lower n)</text><text x="180" y="153" font-size="11">cladding (lower n)</text><text class="uf" x="345" y="104" text-anchor="start" font-size="11">core</text><text x="180" y="185" font-size="11">every bounce: i &gt; c, so the light is totally reflected</text></g></svg>
caption: Light enters the core and strikes the core–cladding boundary at more than the critical angle each time, so it is guided along by total internal reflection.
part: 20, 96 | Light enters | At a small angle to the axis.
part: 190, 100 | Core | Higher refractive index.
part: 262, 130 | Cladding | Lower refractive index, so TIR can happen at the boundary.
part: 148, 80 | Total internal reflection | Angle of incidence greater than the critical angle.
```

<aside class="side-note"><b>Side note:</b> Most of the world's internet traffic between continents runs through glass fibres laid on the sea floor, guided all the way by total internal reflection.</aside>

How slanted may the light be when it enters a fibre? Follow it: bend at the end face, then strike the wall at $i'=90^\circ-r$, which must be more than $c$. The largest angle that works is

$$\sin i_\text{max}=\sqrt{n_1^2-n_2^2}$$

```ng-figure
id: ch09-cone
title: The widest ray a fibre accepts
svg:
<svg viewBox="0 0 344 170" role="img" aria-label="Light enters the end of a fibre at angle i, bends towards the axis at angle r and meets the wall at angle i prime" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect class="uf" x="110" y="60" width="226" height="80" fill-opacity=".16" stroke="none"/><path class="u" d="M110,60L336,60" stroke-width="1.6"/><path class="u" d="M110,140L336,140" stroke-width="1.6"/><path d="M110,46L336,46" stroke-width="1"/><path d="M110,154L336,154" stroke-width="1"/><path d="M110,46L110,154" stroke-width="1.6"/><path d="M20,100L330,100" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M32.1,145L110,100" stroke-width="1.5"/><path d="M74.9,120.2L71.2,125.4L68.6,120.9Z" fill="currentColor" stroke="none"/><path d="M110,100L223.1,60" stroke="#E0B400" stroke-width="1.5"/><path d="M172.2,78L167.6,82.4L165.9,77.5Z" fill="#E0B400" stroke="none"/><path d="M223.1,60L336,99.9" stroke="#E0B400" stroke-width="1.5"/><path d="M285.2,81.9L278.9,82.5L280.6,77.6Z" fill="#E0B400" stroke="none"/><path d="M223.1,60L223.1,96" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M80.6,117L79.9,115.9L79.4,114.8L78.8,113.6L78.4,112.4L77.9,111.2L77.5,110L77.2,108.8L76.9,107.6L76.6,106.3L76.4,105.1L76.2,103.8L76.1,102.5L76,101.3L76,100" stroke="#E0B400" stroke-width="1.4"/><path d="M155.2,84L155.6,85.1L156,86.2L156.3,87.3L156.6,88.4L156.9,89.6L157.1,90.7L157.3,91.9L157.5,93L157.6,94.2L157.8,95.3L157.9,96.5L157.9,97.7L158,98.8L158,100" stroke="#E0B400" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="68" y="113" text-anchor="end" font-style="italic">i</text><text x="168" y="94" text-anchor="middle" font-style="italic">r</text><text x="214.1" y="82" text-anchor="end" font-style="italic">i′</text><text x="326" y="56" text-anchor="end" font-size="11.5">cladding n₂</text><text x="326" y="132" text-anchor="end">core n₁</text><text x="20" y="86" text-anchor="start">air</text></g></svg>
caption: At the end face sin i = n₁ sin r; at the wall i′ = 90° − r must be more than the critical angle. The smaller i is, the larger i′ is.
part: 38, 141 | Ray entering | Angle i with the axis.
part: 140, 89 | Ray in the core | Angle r with the axis.
part: 223, 60 | Wall | TIR if i′ > c, where sin c = n₂/n₁.
part: 290, 100 | Axis | i and r are measured from it.
```

```ng-numerical
id: fibre-cone
title: How wide a cone of light?
question: A fibre has a core of index {{a}} and a cladding of index {{b}}. Find $\sin i$ for the most slanted ray it can guide, entering from air.
var: a | 1.5 | 1.6 | 0.02
var: b | 1.4 | 1.46 | 0.02
answer: sqrt(a*a - b*b)
dp: 2
step: At the limit $\sin i'=n_2/n_1$ and $r=90^\circ-i'$, so $\sin i=n_1\sin r=\sqrt{n_1^2-n_2^2}$
step: $\sin i=\sqrt{ {{a}}^2-{{b}}^2}=$ **{{sqrt(a*a - b*b):2}}**
```

```ng-video
id: watch-tir-applications
title: Applications of Total Internal Reflection | Ray Optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=L0lhqfFIjB4
channel: Khan Academy India - English
note: Then draw a ray inside an optical fibre bouncing by total internal reflection and write the condition $i>i_c$.
```

```ng-explain
id: why-diamond-sparkles
prompt: In three lines, explain why a cut diamond sparkles more than the same shape in glass.
lines: 3
answer: Diamond has a large refractive index, 2.42, so its critical angle is only about 24°. Light that enters meets most faces at more than 24° and is totally reflected again and again. The faces are cut so that it finally leaves through the top.
```

**In one breath:** Prisms turn light, fibres guide it, diamonds trap it and hot air bends it back up, all by total internal reflection; a fibre accepts light up to $\sin i=\sqrt{n_1^2-n_2^2}$.

## One curved surface

*NCERT 9.5.1 · Figure 9.15 · Equation 9.16 · Example 9.5*

A lens is just two curved refracting surfaces back to back, so we start with one surface. For refraction at a single spherical surface of radius $R$ between media $n_1$ (object side) and $n_2$, the sign convention gives:

:::formula Refraction at a spherical surface
$\dfrac{n_2}{v}-\dfrac{n_1}{u}=\dfrac{n_2-n_1}{R}$
:::

```ng-figure
id: ch09-curved
title: Refraction at one curved surface
svg:
<svg viewBox="0 0 370 176" role="img" aria-label="A ray from O in air meets a convex glass surface at N and bends towards the normal through C, reaching the axis at I" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,110L362,110" stroke-width="0.8"/><path class="uf" d="M181.8,163.0L178.2,160.9L174.7,158.5L171.4,156.0L168.3,153.2L165.4,150.1L162.7,146.9L160.3,143.6L158.0,140.0L156.1,136.3L154.4,132.5L152.9,128.5L151.8,124.5L150.9,120.4L150.3,116.3L150.0,112.1L150.0,107.9L150.3,103.7L150.9,99.6L151.8,95.5L152.9,91.5L154.4,87.5L156.1,83.7L158.0,80.0L160.3,76.4L162.7,73.1L165.4,69.9L168.3,66.8L171.4,64.0L174.7,61.5L178.2,59.1L181.8,57.0L362,57L362,163Z" fill-opacity=".1" stroke="none"/><path class="u" d="M181.8,163L178.2,160.9L174.7,158.5L171.4,156L168.3,153.2L165.4,150.1L162.7,146.9L160.3,143.6L158,140L156.1,136.3L154.4,132.5L152.9,128.5L151.8,124.5L150.9,120.4L150.3,116.3L150,112.1L150,107.9L150.3,103.7L150.9,99.6L151.8,95.5L152.9,91.5L154.4,87.5L156.1,83.7L158,80L160.3,76.4L162.7,73.1L165.4,69.9L168.3,66.8L171.4,64L174.7,61.5L178.2,59.1L181.8,57" stroke-width="2.2"/><path d="M14,110L160.9,75.6" stroke="#E0B400" stroke-width="1.5"/><path d="M94.8,91.1L89.7,94.9L88.6,89.9Z" fill="#E0B400" stroke="none"/><path d="M160.9,75.6L308.5,110" stroke="#E0B400" stroke-width="1.5"/><path d="M242.1,94.5L235.9,95.7L237,90.7Z" fill="#E0B400" stroke="none"/><path d="M210,110L124,49.8" stroke-width="1" stroke-dasharray="4 3"/><path d="M137.5,81.1L137.2,79.7L137,78.2L136.9,76.8L136.9,75.3L136.9,73.9L137.1,72.5L137.3,71L137.6,69.6L138,68.3L138.5,66.9L139,65.6L139.7,64.3L140.4,63L141.2,61.8" stroke="#E0B400" stroke-width="1.4"/><path d="M195.9,83.7L195.7,84.7L195.4,85.6L195.1,86.6L194.8,87.5L194.5,88.4L194.1,89.4L193.7,90.3L193.3,91.1L192.9,92L192.4,92.9L191.9,93.8L191.4,94.6L190.9,95.4L190.3,96.2" stroke="#E0B400" stroke-width="1.4"/><circle cx="14" cy="110" r="2.4" fill="currentColor" stroke="none"/><circle cx="210" cy="110" r="2.4" fill="currentColor" stroke="none"/><circle cx="308.5" cy="110" r="2.4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="14" y="128">O</text><text x="143" y="128" text-anchor="end">P</text><text x="210" y="128">C</text><text x="308.5" y="128">I</text><text x="124" y="71" text-anchor="end" font-style="italic">i</text><text x="208" y="99" text-anchor="middle" font-style="italic">r</text><text x="158" y="60">N</text><text x="40" y="40" text-anchor="start">air, n₁</text><text x="330" y="82" text-anchor="end">glass, n₂</text></g></svg>
caption: C is the centre of the surface, so CN is the normal at N. The ray bends towards it and meets the axis at I. (Drawn for n₂ = 2.)
part: 85, 93 | Ray from O | In the first medium, index n₁.
part: 182, 53 | Curved surface | R is positive here: C lies along the light.
part: 240, 94 | Ray in glass | Bent towards the normal NC.
part: 308, 110 | Image I | Real, inside the glass.
```

Put in the signs and it covers every case: $R$ is positive for a surface that bulges towards the light and negative for one that caves in. Even a flat surface is there: $R=\infty$ gives $v=\frac{n_2}{n_1}u$, the apparent depth again. The proof is on [Sheets](#/12/science/physics/ch-09/sheets).

:::skeleton Worked example: into a glass ball
*A point source in air is 60 cm from a convex glass surface ($n=1.5$, $R=15$ cm). Where is the image?*

$u=-60$ cm, $R=+15$ cm; $\dfrac{1.5}{v}-\dfrac1{-60}=\dfrac{1.5-1}{15}$ [1]

$\dfrac{1.5}{v}=\dfrac1{30}-\dfrac1{60}=\dfrac1{60}$

**$v=+90$ cm: a real image, 90 cm inside the glass** [1]
:::

<aside class="side-note"><b>Side note:</b> About two-thirds of your eye's focusing happens at one curved surface, the front of the cornea. Under water it nearly stops working, because water and the cornea have almost the same index. Goggles bring back the layer of air.</aside>

```ng-numerical
id: curved-surface
title: One curved surface, fresh numbers
question: A point source in air is {{d}} cm from a convex glass surface ($n=1.5$) of radius {{R}} cm. How far inside the glass is the image?
var: d | 60 | 200 | 20
var: R | 10 | 20 | 5
let: k = 0.5/R - 1/d
answer: 1.5/k
unit: cm
dp: 1
step: $\dfrac{1.5}{v}=\dfrac{0.5}{ {{R}} }-\dfrac1{ {{d}} }={{k:4}}$
step: $v=$ **{{1.5/k:1}} cm**
```

**In one breath:** $\frac{n_2}{v}-\frac{n_1}{u}=\frac{n_2-n_1}{R}$ handles any single surface, convex, concave or flat, once the signs are in.

## Lenses

*NCERT 9.5.2 · Figures 9.16, 9.17 · Example 9.6 · Exercises Q9.7, Q9.9*

<aside class="side-note"><b>Side note:</b> Spectacles first appeared in northern Italy around 1286: two small convex lenses in a frame. The same lens-grinding trade later made the first microscopes and telescopes.</aside>

For a thin lens, use the last result at the first surface; the image it forms becomes the object for the second surface. Add the two equations, put $u=\infty$ to find the focal length, and out comes the **lens maker's formula**, and with it the **thin lens formula**.

:::formula Lens maker's formula
$\dfrac1f=(n_{21}-1)\left(\dfrac{1}{R_1}-\dfrac{1}{R_2}\right)$, $n_{21}$ = index of the lens relative to the surroundings
:::

:::formula Thin lens formula
$\dfrac1v-\dfrac1u=\dfrac1f$;   magnification $m=\dfrac{h'}{h}=\dfrac vu$

Convex lens $f>0$; concave lens $f<0$
:::

Use it before proving it: a convex lens of focal length 20 cm with an object 30 cm away gives $\frac1v=\frac1{20}-\frac1{30}=\frac1{60}$, so $v=+60$ cm, a real image on the far side, twice as big and inverted.

To find an image by drawing, use any two of three rays: parallel to the axis (it goes through F′), through the optical centre (it goes straight on), through F (it leaves parallel).

```ng-figure
id: ch09-lens
title: Convex lens image
svg:
<svg viewBox="0 0 390 196" role="img" aria-label="Convex lens forming a real inverted image" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L385,100" stroke-width="0.8"/><path class="u" d="M200,38 Q212,100 200,162 Q188,100 200,38Z" stroke-width="1.6"/><circle cx="140" cy="100" r="2.2" fill="currentColor"/><circle cx="260" cy="100" r="2.2" fill="currentColor"/><circle cx="80" cy="100" r="2.2" fill="currentColor"/><circle cx="320" cy="100" r="2.2" fill="currentColor"/><path d="M50,100L50,64" stroke-width="2"/><path d="M50,64L52.4,69.5L47.6,69.5Z" fill="currentColor" stroke="none"/><path class="u" d="M300,100L300,124" stroke-width="2"/><path class="uf" d="M300,124L297.6,118.5L302.4,118.5Z" stroke="none"/><path d="M50,64L200,64L300,124L330,142" stroke-width="1.3"/><path d="M50,64L200,64" stroke-width="0.01"/><path d="M128,64L123.4,66L123.4,62Z" fill="currentColor" stroke="none"/><path d="M200,64L300,124" stroke-width="0.01"/><path d="M252.6,95.5L247.6,94.9L249.7,91.4Z" fill="currentColor" stroke="none"/><path d="M50,64L300,124L330,131.2" stroke="#E0B400" stroke-width="1.3"/><path d="M50,64L300,124" stroke="#E0B400" stroke-width="0.01"/><path d="M177.9,94.7L173,95.6L174,91.7Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="140" y="115">F</text><text x="260" y="115">F′</text><text x="80" y="115">2F</text><text x="320" y="115">2F′</text><text class="uf" x="300" y="150">image</text><text x="380" y="190" text-anchor="end" font-size="11">object beyond 2F → real, inverted, between F′ and 2F′</text></g></svg>
caption: Convex lens, object beyond 2F: the ray parallel to the axis passes through F′; the ray through the optical centre goes straight on. They meet between F′ and 2F′.
part: 200, 100 | Optical centre | Rays through it go straight on.
part: 260, 100 | F′ | Parallel rays converge here.
part: 50, 64 | Object (beyond 2F) | u is negative.
part: 300, 124 | Image | Real, inverted, between F′ and 2F′.
```

<aside class="side-note"><b>Side note:</b> Take the screen away and a real image is still there, hanging in the air. The rays cross at it and go on. A screen only scatters them so that everyone in the room can see it.</aside>

A [[concave lens|concave-lens]] spreads light out. Its image is always virtual, erect, smaller and between F and the lens.

```ng-figure
id: ch09-concave-lens
title: Concave lens image
svg:
<svg viewBox="0 0 390 196" role="img" aria-label="Concave lens forming a virtual erect diminished image" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L385,100" stroke-width="0.8"/><path class="u" d="M192,38L208,38Q198,100 208,162L192,162Q202,100 192,38Z" stroke-width="1.6"/><circle cx="120" cy="100" r="2.2" fill="currentColor"/><circle cx="280" cy="100" r="2.2" fill="currentColor"/><path d="M60,100L60,60" stroke-width="2"/><path d="M60,60L62.4,65.5L57.6,65.5Z" fill="currentColor" stroke="none"/><path d="M60,60L200,60" stroke-width="1.3"/><path d="M139.8,60L134.2,62.4L134.2,57.6Z" fill="currentColor" stroke="none"/><path d="M200,60L293.9,13" stroke-width="1.3"/><path d="M254.1,32.9L250.3,37.5L248.1,33.3Z" fill="currentColor" stroke="none"/><path d="M200,60L120,100" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M60,60L344.2,141.2" stroke="#E0B400" stroke-width="1.3"/><path d="M219,105.4L213,106.2L214.3,101.6Z" fill="#E0B400" stroke="none"/><path class="u" d="M149.1,100L149.1,85.5" stroke-width="2" stroke-dasharray="3 2"/><path class="uf" d="M149.1,85.5L151.5,91L146.7,91Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="120" y="116">F</text><text x="280" y="116">F′</text><text x="60" y="116">object</text><text class="uf" x="153.1" y="75.5" font-size="11">image</text><text x="380" y="190" text-anchor="end" font-size="11">always virtual, erect, diminished, between F and the lens</text></g></svg>
caption: A ray parallel to the axis leaves as if it came from F; a ray through the optical centre goes straight on. Extended back, they meet between F and the lens: virtual, erect, diminished.
part: 200, 150 | Concave lens | Thinner in the middle; f is negative.
part: 230, 45 | Ray appears to come from F | So the dashed line is drawn back to F.
part: 149, 95 | Image | Virtual, erect, diminished.
part: 60, 75 | Object | Any distance: the image is always virtual.
```

```ng-lab
id: lab-lens-bench
title: The optical bench in your hand
kind: lens-bench
note: Drag the object from far away towards the lens and watch the image run out to infinity at F, then flip to the same side, upright and virtual. Switch to the mirrors and do the same. Then close the page and draw the six convex-lens cases on paper.
```

:::skeleton Worked example: lens maker
*A biconvex lens of glass ($n=1.5$) has both radii 20 cm. Find its focal length and power.*

$\dfrac1f=(1.5-1)\left(\dfrac1{20}-\dfrac1{-20}\right)=0.5\times\dfrac{2}{20}$ [1]

**$f=20$ cm, $P=+5$ D** [1]
:::

:::tip A lens in a liquid
Use the index **relative to the surroundings**. A glass lens in water has a much longer focal length; in a liquid of its own index it acts like a plain sheet ($f\to\infty$); in a denser liquid a convex lens diverges.
:::

```ng-numerical
id: lens-maker-numerical
title: Lens maker's formula
question: A biconvex lens of refractive index {{n}} has radii of curvature {{R1}} cm and {{R2}} cm. Find its focal length and power.
var: n | 1.4 | 1.7 | 0.1
var: R1 | 10 | 40 | 10
var: R2 | 10 | 40 | 10
let: f = 1/((n - 1)*(1/R1 + 1/R2))
answer: f
unit: cm
dp: 1
step: $\dfrac1f=(n-1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)=({{n}}-1)\left(\dfrac1{ {{R1}} }+\dfrac1{ {{R2}} }\right)$ ($R_2$ negative)
step: $f=$ **{{f:1}} cm**; $P=\dfrac{100}{f}={{100/f}}$ D
```

```ng-numerical
id: lens-image
title: Convex lens image
question: An object is {{u}} cm from a convex lens of focal length {{f}} cm. Find the image distance and magnification.
var: u | 30 | 80 | 5
var: f | 10 | 25 | 5
let: v = 1/(1/f - 1/u)
answer: v
unit: cm
dp: 1
step: $\dfrac1v=\dfrac1f+\dfrac1u=\dfrac1{ {{f}} }+\dfrac1{-{{u}} }$
step: $v=$ **{{v:1}} cm** (positive: real, on the other side); $m=\dfrac vu={{-v/u}}$ (inverted)
```

```ng-derive
id: derive-lens-maker
title: Derive the lens maker's formula
prompt: Using the relation for refraction at a spherical surface, derive the lens maker's formula for a thin double convex lens.
time: 7
check: Surface 1: $\dfrac{n_2}{v_1}-\dfrac{n_1}{u}=\dfrac{n_2-n_1}{R_1}$ | 1
check: $I_1$ is the object for surface 2: $\dfrac{n_1}{v}-\dfrac{n_2}{v_1}=\dfrac{n_1-n_2}{R_2}$ | 0.5
check: Add: $\dfrac{n_1}{v}-\dfrac{n_1}{u}=(n_2-n_1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$ | 0.5
check: $u=\infty$, $v=f$: $\dfrac1f=(n_{21}-1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$; and $\dfrac1v-\dfrac1u=\dfrac1f$ | 1
```

```ng-fill
id: mirror-vs-lens
title: Mirror formula vs lens formula
cols: Feature | Mirror | Lens
row: Formula | $\frac1v+\frac1u=\frac1f$ | [[$\frac1v-\frac1u=\frac1f$]]
row: Magnification | [[$m=-v/u$]] | $m=v/u$
row: Real image has | [[$v$ negative]] | $v$ positive
row: Converging one has | $f$ negative (concave) | [[$f$ positive (convex)]]
```

**In one breath:** Two refracting surfaces add up to the lens maker's formula $\frac1f=(n_{21}-1)(\frac1{R_1}-\frac1{R_2})$; then $\frac1v-\frac1u=\frac1f$ and $m=v/u$.

## Power, and lenses together

*NCERT 9.5.3, 9.5.4 · Figures 9.18 to 9.20 · Examples 9.7, 9.8 · Exercises Q9.8, Q9.10, Q9.20*

The [[power]] of a lens says how strongly it bends light: a short focal length means a strong lens. Convex lenses have positive power, concave lenses negative.

<aside class="side-note"><b>Side note:</b> An eye prescription of −2.5 D means $f=1/(-2.5)$ m $=-40$ cm: a concave lens for a short-sighted eye.</aside>

:::formula Power and combination of lenses
$P=\dfrac{1}{f}$ ($f$ in metres; unit dioptre, D)

Thin lenses in contact: $\dfrac1F=\dfrac1{f_1}+\dfrac1{f_2}+\dots$, $P=P_1+P_2+\dots$, $m=m_1m_2\cdots$
:::

Two lenses **apart** do not follow this rule. Take them one at a time: the image made by the first is the object for the second.

Sometimes the second lens stands in the way before that image forms. The light reaching it is already closing in on a point P behind it. P is then a [[virtual object|virtual-object]], and its $u$ is **positive**.

```ng-figure
id: ch09-virtual-object
title: A lens in the way of converging light
svg:
<svg viewBox="0 0 344 220" role="img" aria-label="Light converging to P is stopped by a lens; a convex lens brings it together sooner, a concave lens later" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,60L336,60" stroke-width="0.8"/><path class="u" d="M60,20Q72,60 60,100Q48,60 60,20Z" stroke-width="1.8"/><path d="M8,19.9L60,32" stroke-width="1.5"/><path d="M39.2,27.1L33,28.4L34.2,23.3Z" fill="currentColor" stroke="none"/><path d="M60,32L180,60" stroke-width="1" stroke-dasharray="4 3"/><path d="M60,32L140,60" stroke="#E0B400" stroke-width="1.5"/><path d="M108,48.8L101.7,49.3L103.4,44.5Z" fill="#E0B400" stroke="none"/><path d="M8,100.1L60,88" stroke-width="1.5"/><path d="M39.2,92.9L34.2,96.7L33,91.6Z" fill="currentColor" stroke="none"/><path d="M60,88L180,60" stroke-width="1" stroke-dasharray="4 3"/><path d="M60,88L140,60" stroke="#E0B400" stroke-width="1.5"/><path d="M108,71.2L103.4,75.5L101.7,70.7Z" fill="#E0B400" stroke="none"/><circle cx="180" cy="60" r="2.4" fill="currentColor" stroke="none"/><circle cx="140" cy="60" r="2.4" fill="currentColor" stroke="none"/><path d="M8,170L336,170" stroke-width="0.8"/><path class="u" d="M54,130Q60,170 54,210L66,210Q60,170 66,130Z" stroke-width="1.8"/><path d="M8,129.9L60,142" stroke-width="1.5"/><path d="M39.2,137.1L33,138.4L34.2,133.3Z" fill="currentColor" stroke="none"/><path d="M60,142L180,170" stroke-width="1" stroke-dasharray="4 3"/><path d="M60,142L300,170" stroke="#E0B400" stroke-width="1.5"/><path d="M204,158.8L198,160.7L198.6,155.6Z" fill="#E0B400" stroke="none"/><path d="M8,210.1L60,198" stroke-width="1.5"/><path d="M39.2,202.9L34.2,206.7L33,201.6Z" fill="currentColor" stroke="none"/><path d="M60,198L180,170" stroke-width="1" stroke-dasharray="4 3"/><path d="M60,198L300,170" stroke="#E0B400" stroke-width="1.5"/><path d="M204,181.2L198.6,184.4L198,179.3Z" fill="#E0B400" stroke="none"/><circle cx="180" cy="170" r="2.4" fill="currentColor" stroke="none"/><circle cx="300" cy="170" r="2.4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="188" y="78">P</text><text x="140" y="78">I</text><text x="180" y="188">P</text><text x="300" y="188">I</text><text x="210" y="34" text-anchor="start">convex: meets sooner</text><text x="196" y="146" text-anchor="start">concave: meets later</text></g></svg>
caption: Light is heading for P, 15 cm behind the lens. A convex lens (f = 30 cm) brings it together at 10 cm; a concave lens (f = −30 cm) at 30 cm.
part: 100, 41 | Path without the lens | It would have met at P.
part: 140, 60 | Convex lens | 1/v = 1/30 + 1/15, so v = 10 cm.
part: 60, 170 | Concave lens | 1/v = −1/30 + 1/15.
part: 300, 170 | New image | v = 30 cm, still real.
```

**Cutting a lens** is a favourite trap. Ask what happened to the curved faces:

```ng-figure
id: ch09-cut-lens
title: Cut a lens two ways
svg:
<svg viewBox="0 0 344 170" role="img" aria-label="A convex lens; its upper half after a cut along the axis; one plano-convex half after a cut down the middle" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M50,26Q74,70 50,114Q26,70 50,26Z" stroke-width="1.8"/><path class="u" d="M155,26L157.3,30.4L159.3,34.8L161.1,39.2L162.7,43.6L164,48L165.1,52.4L165.9,56.8L166.5,61.2L166.9,65.6L167,70L143,70L143.1,65.6L143.5,61.2L144.1,56.8L144.9,52.4L146,48L147.3,43.6L148.9,39.2L150.7,34.8L152.7,30.4L155,26Z" stroke-width="1.8"/><path class="u" d="M270,26Q294,70 270,114Z" stroke-width="1.8"/><path d="M18,70L82,70" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M50,16L50,124" stroke-width="0.8" stroke-dasharray="3 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="50" y="142">whole lens</text><text x="155" y="142">cut along the axis</text><text x="275" y="142">cut down the middle</text><text x="50" y="160">f</text><text x="155" y="160">still f, half the light</text><text x="278" y="160">2f</text><text x="92" y="74">a</text><text x="50" y="11">b</text></g></svg>
caption: Cut along the axis: both curved faces are still there, so f is the same. Cut down the middle: one curved face is lost, so the power halves.
part: 50, 92 | Whole lens | Two curved faces, focal length f.
part: 155, 50 | Cut along line a | Same faces, same f; half the area, so half the light.
part: 275, 88 | Cut along line b | One curved face: power P/2, focal length 2f.
```

```ng-fill
id: cut-lens-table
title: A lens of focal length 20 cm (+5 D)
cols: What you do | Focal length | Power
row: Cut along the axis | [[20 cm]] | +5 D
row: Cut down the middle | [[40 cm]] | +2.5 D
row: Join those halves again | 20 cm | [[+5 D]]
row: Add a −3 D lens in contact | [[50 cm]] | +2 D
```

**In one breath:** $P=1/f$ in metres and powers in contact add; lenses apart are taken one by one, with a positive $u$ for a virtual object; a cut that keeps both faces keeps $f$.

## One lens, two places

*NCERT Exercises Q9.18, Q9.19*

Fix an object and a screen a distance $D$ apart and slide a convex lens between them. A sharp image appears at **two** places, because light can run backwards: if 40 cm and 60 cm work, so do 60 cm and 40 cm.

```ng-figure
id: ch09-two-places
title: Two sharp images on one screen
svg:
<svg viewBox="0 0 344 236" role="img" aria-label="One convex lens between an object and a screen 100 cm apart gives a large sharp image at 40 cm and a small one at 60 cm" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,56L336,56" stroke-width="0.8"/><path class="u" d="M142,22Q152,56 142,90Q132,56 142,22Z" stroke-width="1.8"/><path d="M22,56L22,32" stroke-width="2"/><path d="M22,32L24.8,38.3L19.2,38.3Z" fill="currentColor" stroke="none"/><path d="M322,14L322,98" stroke-width="2.4"/><path class="u" d="M322,56L322,92" stroke-width="2.4"/><path class="uf" d="M322,92L319.2,85.7L324.8,85.7Z" fill="currentColor" stroke="none"/><path d="M22,32L142,32L322,92" stroke="#E0B400" stroke-width="1.5"/><path d="M82,32L76.2,34.6L76.2,29.4Z" fill="#E0B400" stroke="none"/><path d="M232,62L225.7,62.6L227.3,57.7Z" fill="#E0B400" stroke="none"/><path d="M22,32L322,92" stroke-width="1.5"/><path d="M112,50L105.8,51.4L106.8,46.3Z" fill="currentColor" stroke="none"/><path d="M8,176L336,176" stroke-width="0.8"/><path class="u" d="M202,142Q212,176 202,210Q192,176 202,142Z" stroke-width="1.8"/><path d="M22,176L22,152" stroke-width="2"/><path d="M22,152L24.8,158.3L19.2,158.3Z" fill="currentColor" stroke="none"/><path d="M322,134L322,218" stroke-width="2.4"/><path class="u" d="M322,176L322,192" stroke-width="2.4"/><path class="uf" d="M322,192L319.2,185.7L324.8,185.7Z" fill="currentColor" stroke="none"/><path d="M22,152L202,152L322,192" stroke="#E0B400" stroke-width="1.5"/><path d="M112,152L106.2,154.6L106.2,149.4Z" fill="#E0B400" stroke="none"/><path d="M262,172L255.7,172.6L257.3,167.7Z" fill="#E0B400" stroke="none"/><path d="M22,152L322,192" stroke-width="1.5"/><path d="M112,164L105.9,165.8L106.6,160.7Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="142" y="106">40 cm from the object</text><text x="202" y="226">60 cm from the object</text><text x="22" y="72">object</text><text x="328" y="112" text-anchor="end">screen</text><text x="22" y="192">object</text></g></svg>
caption: Object and screen 100 cm apart, f = 24 cm. The lens gives a large image at 40 cm and a small one at 60 cm. The two places are d = 20 cm apart.
part: 142, 45 | First place | u = 40 cm, v = 60 cm: m = −1.5.
part: 322, 75 | Large image | Inverted, 1.5 times as tall.
part: 202, 165 | Second place | u = 60 cm, v = 40 cm.
part: 322, 186 | Small image | Inverted, two-thirds as tall.
```

If the places are $d$ apart, then $|u|=\frac{D-d}2$ and $v=\frac{D+d}2$. Put these in the lens formula:

:::formula Displacement method
$f=\dfrac{D^2-d^2}{4D}$;   a real image needs $D\ge4f$

Object height $h=\sqrt{h_1h_2}$, from the two image heights
:::

When $d=0$ the two places become one, at $2f$, and $D=4f$. Any closer and there is no sharp image. This is how the lab measures $f$: [Practical 19](#/12/science/physics/ch-19/read).

```ng-graph
id: object-screen-distance
title: Object to screen: never less than 4f
x: object distance (cm) | 12 | 80
y: D (cm) | 0 | 140
curve: object-to-screen distance D | min(x*x/max(x - f, 0.01), 400)
slider: f | $f$ (cm) | 10 | 25 | 1 | 20
note: The lowest point is at $2f$, where $D=4f$. Any height above it is met at two object distances: the two places of the lens.
```

```ng-numerical
id: displacement-method
title: Find f from the two places
question: An object and a screen are {{D}} cm apart. A convex lens gives a sharp image at two places {{d}} cm apart. Find its focal length.
var: D | 80 | 120 | 10
var: d | 20 | 40 | 10
answer: (D*D - d*d)/(4*D)
unit: cm
dp: 1
step: $f=\dfrac{D^2-d^2}{4D}=\dfrac{ {{D}}^2-{{d}}^2}{4\times{{D}} }$
step: $f=$ **{{(D*D - d*d)/(4*D):1}} cm**
```

**In one breath:** With object and screen fixed $D$ apart, a lens works at two mirror-image places, $f=(D^2-d^2)/4D$, and nothing works if $D<4f$.

## Refraction through a prism

*NCERT 9.6 · Figure 9.21 · Equations 9.34 to 9.38*

A ray passing through a triangular prism is bent twice, at the face it enters and the face it leaves, and both times towards the base. The angle between the direction it came in and the direction it goes out is the [[angle of deviation|angle-of-deviation]] $\delta$.

<aside class="discovery"><span class="discovery__kicker">Discovery · Cambridge, 1666</span><b class="discovery__title">Newton splits white light</b><figure><img src="content/class-12/science/physics/ch-09/art/newton.jpg" alt="Oil portrait of Isaac Newton aged 46, with long grey hair, in a dark robe" loading="lazy" width="200"><figcaption>Isaac Newton in 1689. Portrait by Godfrey Kneller. Public domain, via Wikimedia Commons.</figcaption></figure><p>The story goes that young Isaac Newton bought a glass prism at a country fair. He darkened his room, let in one thin beam through a hole in the shutter, and threw a long band of colours on the far wall. Then came his clever step: he picked out one colour and sent it through a second prism. It bent again, but stayed the same colour. White light, he concluded, is a mixture, and the prism only sorts it.</p><p class="discovery__why"><b>Why it matters here:</b> Each colour has its own refractive index, so each bends by its own angle. That is dispersion.</p></aside>

```ng-figure
id: ch09-prism
title: Refraction through a prism
svg:
<svg viewBox="0 0 400 196" role="img" aria-label="Refraction through a prism at minimum deviation" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u uf" d="M200,30L120,168.6L280,168.6Z" stroke-width="1.8" fill-opacity="0.06"/><path d="M44.8,146.7L153.8,110L246.2,110L355.2,146.7" stroke-width="1.8"/><path d="M44.8,146.7L153.8,110" stroke-width="0.01"/><path d="M102.2,127.4L98.5,130.8L97.2,126.9Z" fill="currentColor" stroke="none"/><path d="M153.8,110L246.2,110" stroke-width="0.01"/><path d="M203,110L198.4,112L198.4,108Z" fill="currentColor" stroke="none"/><path d="M246.2,110L355.2,146.7" stroke-width="0.01"/><path d="M303.5,129.3L298.5,129.8L299.8,125.9Z" fill="currentColor" stroke="none"/><path d="M123.5,92.5L179.8,125" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M276.5,92.5L220.2,125" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M153.8,110L296,62.2" stroke-width="0.8" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="127.8" y="120" font-style="italic">i</text><text x="272.2" y="120" font-style="italic">e</text><text x="200" y="52" font-style="italic">A</text><text x="283.8" y="60" font-style="italic" font-weight="bold">δ</text><text x="200" y="190" font-size="12.5">minimum deviation: i = e, ray inside parallel to base</text></g></svg>
caption: Ray through a prism with angle A: incidence i, emergence e, deviation δ between the incident direction (dashed) and the emergent ray. At minimum deviation i = e and the ray inside runs parallel to the base.
part: 200, 22 | Prism angle A | r₁ + r₂ = A.
part: 161, 97 | Entry point | Angle of incidence i.
part: 239, 97 | Exit point | Angle of emergence e.
part: 257, 76 | Deviation δ | i + e = A + δ; minimum when i = e.
```

From the two normals, the angles inside add up to $A$ and the angles outside add up to $A+\delta$.

:::formula Prism
$r_1+r_2=A$;   $i+e=A+\delta$

Minimum deviation ($i=e$, $r_1=r_2=A/2$): $n=\dfrac{\sin\left(\frac{A+\delta_m}{2}\right)}{\sin\left(\frac A2\right)}$

Thin prism (small $A$): $\delta=(n-1)A$
:::

Each colour has its own refractive index ($n_\text{violet}>n_\text{red}$), so a prism deviates violet most and red least, and white light fans out into a spectrum. That spreading is [[dispersion]], Newton's band of colours.

:::skeleton Worked example: minimum deviation
*An equilateral glass prism gives a minimum deviation of 30°. Find its refractive index.*

$n=\dfrac{\sin\left(\frac{A+\delta_m}{2}\right)}{\sin\frac A2}=\dfrac{\sin45^\circ}{\sin30^\circ}$ [1]

$=\dfrac{0.707}{0.5}=$ **1.414 ($\sqrt2$)** [1]
:::

```ng-graph
id: thin-prism-deviation
title: Deviation by a thin prism
x: A (degrees) | 0 | 10
y: δ (degrees) | 0 | 8
curve: δ = (n − 1)A | (n - 1)*x
slider: n | $n$ | 1.3 | 1.8 | 0.05 | 1.5
note: For a thin prism the deviation is proportional to the prism angle; violet (larger $n$) deviates more than red.
```

```ng-video
id: watch-prism-formula
title: Deriving prism formula | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=vaHzySzFGZk
channel: Khan Academy India - English
note: Then draw the prism with both normals and get $r_1+r_2=A$ and $i+e=A+\delta$ on your own.
```

```ng-numerical
id: prism-index
title: Refractive index from minimum deviation
question: A prism of angle {{A}}° gives a minimum deviation of {{d}}°. Find its refractive index.
var: A | 50 | 70 | 10
var: d | 30 | 50 | 5
answer: sin((A + d)/2*pi/180)/sin(A/2*pi/180)
dp: 3
step: $n=\dfrac{\sin\frac{A+\delta_m}{2}}{\sin\frac A2}=\dfrac{\sin{{(A + d)/2}}^\circ}{\sin{{A/2}}^\circ}$
step: $n=$ **{{sin((A + d)/2*pi/180)/sin(A/2*pi/180):3}}**
```

```ng-draw
id: draw-prism
title: Draw the path of a ray through a prism
svg: ref: notes#ch09-prism
time: 3
```

**In one breath:** A prism bends light twice towards its base: $r_1+r_2=A$, $i+e=A+\delta$; at minimum deviation the path is symmetric and $n=\sin\frac{A+\delta_m}{2}/\sin\frac A2$.

## Prism: the deviation curve and the ray that cannot leave

*NCERT 9.6 · Figure 9.22 · Exercises Q9.6, Q9.21*

As you increase $i$, $\delta$ first falls, reaches a smallest value $\delta_m$ (the [[minimum deviation|minimum-deviation]]), then rises again: the $\delta$–$i$ graph is a U. At minimum deviation the ray passes through symmetrically, and inside an equilateral prism it runs parallel to the base.

```ng-figure
id: ch09-delta-i
title: Deviation against angle of incidence
svg:
<svg viewBox="0 0 344 234" role="img" aria-label="Deviation against angle of incidence for a prism: a lopsided U with one lowest point; a higher deviation is met at two angles" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M46,210L336,210" stroke-width="1.4"/><path d="M336,210L329.7,212.8L329.7,207.2Z" fill="currentColor" stroke="none"/><path d="M46,210L46,18" stroke-width="1.4"/><path d="M46,18L48.8,24.3L43.2,24.3Z" fill="currentColor" stroke="none"/><path d="M76.9,69.3L78.1,89L79.3,97.9L80.4,104.4L81.6,109.6L82.8,114.1L83.9,118L85.1,121.4L86.3,124.6L87.5,127.4L88.6,130L89.8,132.4L93.7,139.4L97.6,145L101.5,149.7L105.4,153.7L109.3,157L113.2,159.9L117.1,162.4L121,164.6L124.9,166.4L128.8,167.9L132.7,169.2L136.6,170.3L140.5,171.1L144.4,171.8L148.3,172.2L152.2,172.5L156.1,172.7L160,172.6L163.9,172.5L167.8,172.1L171.7,171.7L175.6,171.1L179.5,170.4L183.4,169.6L187.3,168.6L191.2,167.5L195.1,166.3L199,164.9L202.9,163.5L206.8,161.9L210.7,160.2L214.6,158.4L218.5,156.5L222.4,154.5L226.3,152.3L230.2,150L234.1,147.6L238,145.1L241.9,142.5L245.8,139.7L249.7,136.8L253.6,133.8L257.5,130.7L261.4,127.5L265.3,124.1L269.2,120.6L273.1,117L277,113.3L280.9,109.4L284.8,105.4L288.7,101.3L292.6,97L296.5,92.6L300.4,88.1L304.3,83.5L308.2,78.7L312.1,73.8L316,68.8" stroke="#E0B400" stroke-width="2.4"/><path d="M46,172.7L157.5,172.7L157.5,210" stroke-width="1" stroke-dasharray="3 3"/><path d="M46,156.3L218.9,156.3L218.9,210" stroke-width="1" stroke-dasharray="3 3"/><path d="M108.4,156.3L108.4,210" stroke-width="1" stroke-dasharray="3 3"/><circle cx="157.5" cy="172.7" r="3" fill="currentColor" stroke="none"/><circle cx="108.4" cy="156.3" r="3" fill="currentColor" stroke="none"/><circle cx="218.9" cy="156.3" r="3" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="38" y="177.7" text-anchor="end">δₘ</text><text x="38" y="160.3" text-anchor="end">δ</text><text x="106.4" y="226">i₁</text><text x="157.5" y="226">i = e</text><text x="218.9" y="226">i₂</text><text x="330" y="226">i</text><text x="52" y="16" text-anchor="start">deviation</text></g></svg>
caption: Computed for A = 60° and n = 1.5: the lowest point is δₘ = 37° at i = 49°. A larger δ is met twice, at i₁ and i₂.
part: 157, 173 | Lowest point | i = e, and δ is smallest.
part: 108, 156 | First angle i₁ | It leaves at i₂.
part: 219, 156 | Second angle i₂ | It leaves at i₁: the same path run backwards.
part: 255, 125 | Right arm | Rises more gently than the left arm.
```

<aside class="side-note"><b>Side note:</b> Exam favourite: sketch the $\delta$–$i$ curve as a U with one lowest point at $i=e$. A straight line or a V loses the mark.</aside>

Why do two angles give one deviation? Run the light backwards: it goes in at $e$ and comes out at $i$ along the same path, so $\delta$ is the same. At the lowest point the two become one.

<aside class="side-note"><b>Side note:</b> In water, use $n_{gw}=n_g/n_w$ in the prism formula. A 60° prism of $n=1.5$ has $\delta_m\approx37^\circ$ in air but only about 8.5° in water ($n=\frac43$).</aside>

**A ray may fail to leave.** Inside, it meets the second face at $r_2=A-r_1$. If $r_2$ is more than the critical angle, it is totally reflected. For the 60° prism above ($c\approx41.8^\circ$) any ray entering at less than about 28° is trapped, which is why the curve starts there.

```ng-video
id: watch-minimum-deviation
title: Minimum deviation in prism | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=H23aQBhWVdg
channel: Khan Academy India - English
note: Then sketch the δ–i curve and mark $i_1$, $i_2$ and $\delta_m$ from memory.
```

```ng-numerical
id: other-angle
title: The other angle with the same deviation
question: A ray falls on a prism of angle 60° at {{i}}° and is deviated by {{d}}°. At what other angle of incidence is the deviation the same?
var: i | 40 | 46 | 2
var: d | 38 | 42 | 1
answer: 60 + d - i
unit: °
dp: 0
step: $i+e=A+\delta$, so $e=60+{{d}}-{{i}}={{60 + d - i}}^\circ$
step: Reverse the light: it goes in at $e$, so the other angle is **{{60 + d - i}}°**
```

**In one breath:** The δ–i curve is a lopsided U; each δ above $\delta_m$ has two angles, $i$ and $e$, because light is reversible; a ray meeting the second face beyond $c$ never gets out.

## How big does it look? The simple microscope

*NCERT 9.7.1 · Figure 9.23 · Equations 9.39 to 9.42 · Exercises Q9.22 to Q9.25*

How big a thing looks depends on the **angle** it makes at your eye, not its real size. Bring it closer and the angle grows, but your eye cannot focus closer than its [[near point|near-point]], about $D=25$ cm.

<aside class="discovery"><span class="discovery__kicker">Discovery · London, 1665 and Delft, 1676</span><b class="discovery__title">The first look at the very small</b><figure><img src="content/class-12/science/physics/ch-09/art/hooke.jpg" alt="Detailed engraving of a flea seen under a microscope, showing its armoured body and hairy legs" loading="lazy" width="200"><figcaption>A flea, drawn through a microscope. Robert Hooke, Micrographia, 1665. Public domain, via Wikimedia Commons.</figcaption></figure><p>Robert Hooke's book <em>Micrographia</em> opened with a fold-out flea nearly half a metre long, and readers were astonished that a pest had armour plates and hairy joints. In Delft, the cloth merchant Antonie van Leeuwenhoek did even better with a single tiny bead of glass, a simple microscope, and became the first person to see bacteria.</p><p class="discovery__why"><b>Why it matters here:</b> Leeuwenhoek's bead was a simple microscope and Hooke's a compound one: the two instruments of this section.</p></aside>

<aside class="side-note"><b>Side note:</b> Why 25 cm? It is the nearest distance at which a young, healthy eye sees clearly without strain. It is a standard, not a law of nature.</aside>

```ng-figure
id: ch09-angle
title: Why closer looks bigger
svg:
<svg viewBox="0 0 344 210" role="img" aria-label="The same small object makes a small angle at 25 cm from the eye and a much larger angle when it sits at the focus of a lens held at the eye" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,70L300,70" stroke-width="0.8"/><path d="M40,70L40,40" stroke-width="2.2"/><path d="M40,40L42.8,46.3L37.2,46.3Z" fill="currentColor" stroke="none"/><path d="M40,40L300,70" stroke-width="1.4"/><circle cx="300" cy="70" r="4" fill="currentColor" stroke="none"/><path d="M20,170L300,170" stroke-width="0.8"/><path class="u" d="M292,136Q302,170 292,204Q282,170 292,136Z" stroke-width="1.8"/><path d="M222,170L222,140" stroke-width="2.2"/><path d="M222,140L224.8,146.3L219.2,146.3Z" fill="currentColor" stroke="none"/><path d="M222,140L300,170" stroke="#E0B400" stroke-width="1.6"/><circle cx="312" cy="170" r="4" fill="currentColor" stroke="none"/><path d="M240,70L240,69.5L240,69L240,68.5L240,68L240.1,67.5L240.1,67L240.1,66.6L240.1,66.1L240.2,65.6L240.2,65.1L240.2,64.6L240.3,64.1L240.3,63.6L240.4,63.1" stroke-width="1.6"/><path d="M252,170L252,168.8L252.1,167.7L252.2,166.5L252.3,165.4L252.4,164.2L252.6,163.1L252.8,162L253.1,160.8L253.3,159.7L253.7,158.6L254,157.5L254.4,156.4L254.8,155.3L255.2,154.2" stroke="#E0B400" stroke-width="1.6"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="172" y="92">25 cm</text><text x="256" y="190">f</text><text x="316" y="60">eye</text><text x="326" y="150">eye</text><text x="222" y="48">θ₀</text><text x="196" y="152" text-anchor="end">object</text><text x="40" y="30">object</text></g><g fill="currentColor" stroke="none" text-anchor="middle"><text x="262" y="142">θ</text></g></svg>
caption: Same object, same height. At 25 cm it makes the angle θ₀ = h/D. A lens lets you bring it to its focus, where the angle is θ = h/f.
part: 40, 60 | Object at the near point | The closest the bare eye can focus.
part: 256, 67 | Small angle | θ₀ = h/D.
part: 222, 162 | Object at F of the lens | Much closer than 25 cm.
part: 292, 184 | Lens at the eye | m = θ/θ₀ = D/f.
```

A **simple microscope** is a convex lens of short focal length held close to the eye, with the object just inside its focus. The image is [[virtual|virtual-image]], erect and enlarged, and can sit at the near point for the biggest view.

```ng-figure
id: ch09-simple-microscope
title: Simple microscope
svg:
<svg viewBox="0 0 380 210" role="img" aria-label="Simple microscope: a convex lens with the object inside its focus" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,140L370,140" stroke-width="0.8"/><path class="u" d="M210,78 Q222,140 210,202 Q198,140 210,78Z" stroke-width="1.6"/><circle cx="150" cy="140" r="2.2" fill="currentColor"/><circle cx="270" cy="140" r="2.2" fill="currentColor"/><path d="M170,140L170,116" stroke-width="2"/><path d="M170,116L172.4,121.5L167.6,121.5Z" fill="currentColor" stroke="none"/><path d="M170,116L210,116" stroke-width="1.3"/><path d="M194.8,116L189.2,118.4L189.2,113.6Z" fill="currentColor" stroke="none"/><path d="M210,116L335,166" stroke-width="1.3"/><path d="M281.3,144.5L275.3,144.7L277.1,140.2Z" fill="currentColor" stroke="none"/><path d="M210,116L90,68" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M170,116L304.3,196.6" stroke="#E0B400" stroke-width="1.3"/><path d="M246.2,161.7L240.3,161L242.8,156.9Z" fill="#E0B400" stroke="none"/><path d="M170,116L90,68" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><path class="u" d="M90,140L90,68" stroke-width="2" stroke-dasharray="3 2"/><path class="uf" d="M90,68L92.4,73.5L87.6,73.5Z" stroke="none"/><path d="M318,192Q335,184 352,192Q335,200 318,192Z" stroke-width="1.2"/><circle cx="335" cy="192" r="3" fill="currentColor"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="150" y="156">F</text><text x="270" y="156">F′</text><text x="170" y="170" font-size="11">object</text><text class="uf" x="90" y="60" font-size="11">virtual image</text><text x="20" y="30" text-anchor="start" font-size="11">object inside F → virtual, erect, enlarged</text><text x="312" y="196" text-anchor="end" font-size="11">eye</text></g></svg>
caption: With the object inside F, the rays leave the lens spreading out; traced back they meet far behind the object, giving a virtual, erect, enlarged image (at D for the biggest view).
part: 210, 185 | Convex lens | Short focal length, held close to the eye.
part: 170, 125 | Object | Inside F (between F and the lens).
part: 90, 100 | Virtual image | Erect and enlarged; at the near point, m = 1 + D/f.
part: 335, 192 | Eye | Close behind the lens.
```

:::formula Simple microscope
Image at the near point: $m=1+\dfrac{D}{f}$;   image at infinity: $m=\dfrac Df$
:::

With the image at $D$, $\frac1{|u|}=\frac1D+\frac1f$, and $m=\frac{D}{|u|}=1+\frac Df$. The view at infinity gives one less, but the eye rests.

<aside class="side-note"><b>Side note:</b> Why not use a tiny $f$ and get $m=100$? A lens that strong is a small, fat ball: its edges blur the image and add colours. In practice one simple lens stops at about ×9.</aside>

```ng-fill
id: linear-vs-angular
title: Lens of focal length 10 cm held at the eye
cols: Object at | Image height ÷ object height | Magnifying power
row: 10 cm (at F) | infinite | [[2.5]]
row: 7.1 cm | [[3.5]] | 3.5
row: 9 cm | [[10]] | about 2.8
```

<aside class="side-note"><b>Side note:</b> In the last row the image is ten times as tall but far away (90 cm), so it looks only 2.8 times as big. <b>Magnification</b> compares heights; <b>magnifying power</b> compares angles. They agree only when the image is at 25 cm.</aside>

```ng-draw
id: draw-simple-microscope
title: Draw the ray diagram of a simple microscope
svg: ref: notes#ch09-simple-microscope
time: 3
```

**In one breath:** Size is an angle: a lens lets the object come closer than 25 cm, giving $m=D/f$ with a relaxed eye and $1+D/f$ with the image at the near point.

## The compound microscope

*NCERT 9.7.1 · Figure 9.24 · Equations 9.43 to 9.45 · Exercises Q9.11, Q9.12, Q9.26*

A **compound microscope** uses two convex lenses in turn. The [[objective]] (very short focal length, near the object) makes a real, inverted, magnified image; the [[eyepiece]] then works as a simple microscope on that image and magnifies it again.

```ng-figure
id: ch09-microscope
title: Compound microscope
svg:
<svg viewBox="0 0 410 196" role="img" aria-label="Ray diagram of a compound microscope in normal adjustment" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L405,100" stroke-width="0.8"/><path class="u" d="M90,70 Q102,100 90,130 Q78,100 90,70Z" stroke-width="1.6"/><path class="u" d="M254.3,45 Q266.3,100 254.3,155 Q242.3,100 254.3,45Z" stroke-width="1.6"/><path d="M58,100L58,88" stroke-width="2"/><path d="M58,88L60.4,93.5L55.6,93.5Z" fill="currentColor" stroke="none"/><path class="u" d="M204.3,100L204.3,142.9" stroke-width="2"/><path class="uf" d="M204.3,142.9L201.9,137.4L206.7,137.4Z" stroke="none"/><path d="M58,88L90,88L204.3,142.9" stroke-width="1.3"/><path d="M58,88L90,88" stroke-width="0.01"/><path d="M77,88L72.4,90L72.4,86Z" fill="currentColor" stroke="none"/><path d="M90,88L204.3,142.9" stroke-width="0.01"/><path d="M149.9,116.7L144.9,116.6L146.6,112.9Z" fill="currentColor" stroke="none"/><path d="M58,88L204.3,142.9" stroke="#E0B400" stroke-width="1.3"/><path d="M58,88L204.3,142.9" stroke="#E0B400" stroke-width="0.01"/><path d="M134,116.5L129,116.8L130.4,113Z" fill="#E0B400" stroke="none"/><path d="M204.3,142.9L254.3,142.9L400,17.9" stroke-width="1.3"/><path d="M204.3,142.9L254.3,142.9" stroke-width="0.01"/><path d="M232.3,142.9L227.7,144.9L227.7,140.9Z" fill="currentColor" stroke="none"/><path d="M254.3,142.9L400,17.9" stroke-width="0.01"/><path d="M329.4,78.4L327.3,83L324.6,79.9Z" fill="currentColor" stroke="none"/><path d="M204.3,142.9L370.8,0" stroke="#E0B400" stroke-width="1.3"/><path d="M204.3,142.9L370.8,0" stroke="#E0B400" stroke-width="0.01"/><path d="M304.4,57L302.3,61.5L299.6,58.4Z" fill="#E0B400" stroke="none"/><circle cx="115" cy="100" r="2.2" fill="currentColor"/><circle cx="204.3" cy="100" r="1.6" fill="currentColor"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="90" y="22" font-size="12.5">objective</text><text x="254.3" y="30" font-size="12.5">eyepiece</text><text x="52" y="114" text-anchor="end" font-size="12.5">object</text><text class="uf" x="204.3" y="160" font-size="12.5">real image</text><text x="115" y="93" font-size="12.5">F<tspan font-size="9" dy="3">o</tspan><tspan dy="-3">&#8203;</tspan></text><text x="400" y="190" text-anchor="end" font-size="12.5">image at F<tspan font-size="9" dy="3">e</tspan><tspan dy="-3">&#8203;</tspan> → parallel rays, final image at infinity</text></g></svg>
caption: Compound microscope: the objective forms a real, inverted, magnified image; the eyepiece, acting as a simple magnifier, makes the final image (here at infinity, normal adjustment).
part: 90, 100 | Objective | Short focal length; real, inverted, magnified image.
part: 254, 100 | Eyepiece | Acts as a simple magnifier.
part: 58, 78 | Object | Just beyond $F_{o}$.
part: 204, 122 | Intermediate image | At $F_{e}$ for normal adjustment.
```

:::formula Compound microscope
$m=m_om_e$;   normal adjustment (final image at infinity): $m=\dfrac{L}{f_o}\cdot\dfrac{D}{f_e}$

Final image at the near point: $m=\dfrac{L}{f_o}\left(1+\dfrac{D}{f_e}\right)$ ($L$ = tube length, the distance between the focal points)
:::

```ng-figure
id: ch09-micro-near
title: Final image at the near point
svg:
<svg viewBox="0 0 344 184" role="img" aria-label="Compound microscope with the final image at the near point: the objective makes a real inverted image inside the focus of the eyepiece, which makes a large virtual image on the object side" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,76L336,76" stroke-width="0.8"/><path class="u" d="M72,50Q80,76 72,102Q64,76 72,50Z" stroke-width="1.8"/><path class="u" d="M190.66666666666666,32Q202.66666666666666,76 190.66666666666666,120Q178.66666666666666,76 190.66666666666666,32Z" stroke-width="1.8"/><path d="M46,76L46,67" stroke-width="2"/><path d="M46,67L48.8,73.3L43.2,73.3Z" fill="currentColor" stroke="none"/><path class="u" d="M158.7,76L158.7,106" stroke-width="2"/><path class="uf" d="M158.7,106L155.8,99.7L161.5,99.7Z" fill="currentColor" stroke="none"/><path class="u" d="M101.8,76L101.8,159.3" stroke-width="2" stroke-dasharray="4 3"/><path class="uf" d="M101.8,159.3L99,153L104.6,153Z" fill="currentColor" stroke="none"/><path d="M46,67L72,76" stroke-width="1.4"/><path d="M64.2,73.3L57.9,73.9L59.6,69Z" fill="currentColor" stroke="none"/><path d="M72,76L190.7,117.1" stroke-width="1.4"/><path d="M125.4,94.5L119.1,95L120.8,90.2Z" fill="currentColor" stroke="none"/><path d="M190.7,117.1L312,59.4" stroke-width="1.4"/><path d="M263.5,82.5L259.4,87.3L257.1,82.6Z" fill="currentColor" stroke="none"/><path d="M190.7,117.1L101.8,159.3" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M46,67L72,67" stroke="#E0B400" stroke-width="1.4"/><path d="M64.2,67L58.4,69.6L58.4,64.4Z" fill="#E0B400" stroke="none"/><path d="M72,67L190.7,120.4" stroke="#E0B400" stroke-width="1.4"/><path d="M125.4,91L119.1,91L121.2,86.3Z" fill="#E0B400" stroke="none"/><path d="M190.7,120.4L312,67.3" stroke="#E0B400" stroke-width="1.4"/><path d="M263.5,88.5L259.2,93.2L257.1,88.5Z" fill="#E0B400" stroke="none"/><path d="M190.7,120.4L101.8,159.3" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="72" y="40">objective</text><text x="190.7" y="22">eyepiece</text><text x="42" y="60" text-anchor="end">A</text><text x="148" y="69">first image</text><text x="101.8" y="174.3">final image, 25 cm from the eye</text><text x="326" y="44" text-anchor="end">eye</text></g></svg>
caption: The first image falls just inside the focus of the eyepiece. The rays leave it spreading, and the eye sees them come from a large virtual image 25 cm away.
part: 46, 89 | Object | Just beyond the focus of the objective.
part: 159, 88 | First image | Real, inverted, magnified: m = v/u.
part: 102, 140 | Final image | Virtual, inverted compared with the object.
part: 250, 82 | Rays to the eye | They spread out, as if from the final image.
```

When the question gives the **distance between the lenses**, do not use $L$. Take one lens at a time:

:::skeleton Worked example: one lens at a time
*$f_o=2$ cm, $f_e=5$ cm; an object 2.5 cm from the objective; final image at 25 cm. Find the magnifying power and the distance between the lenses.*

Objective: $\dfrac1{v_o}=\dfrac12-\dfrac1{2.5}=\dfrac1{10}$, so $v_o=10$ cm and $m_o=\dfrac{10}{-2.5}=-4$ [1]

Eyepiece: $\dfrac1{|u_e|}=\dfrac15+\dfrac1{25}=\dfrac6{25}$, so $|u_e|=4.17$ cm and $m_e=1+\dfrac{25}5=6$ [1]

**$|m|=4\times6=24$; distance $=10+4.17\approx14.2$ cm** [1]
:::

For high magnification both focal lengths must be short, and the objective's the shorter of the two.

:::tip Ray-diagram marks
Arrows on every ray, both lenses named, the first image real and inverted, the final image marked. A neat diagram without arrows loses marks.
:::

```ng-steps
id: microscope-stages
title: How a compound microscope magnifies in two stages
step: The object is placed just beyond $F_o$ of the objective (short focal length).
step: The objective forms a **real, inverted, magnified** image $A'B'$, magnification $m_o\approx L/f_o$.
step: $A'B'$ lies at (or just inside) $F_e$ of the eyepiece, which acts as a **simple magnifier**.
step: The eyepiece gives the final **virtual, magnified** image, at infinity (normal adjustment) or at $D$; total $m=m_om_e$.
```

```ng-video
id: watch-compound-microscope
title: Compound microscope | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=IeqD7aPKpGo
channel: Khan Academy India - English
note: Then draw the ray diagram of a compound microscope (final image at the near point) from memory and label both lenses.
```

```ng-numerical
id: microscope-magnification
title: Compound microscope magnification
question: A compound microscope has an objective of focal length {{fo}} cm and an eyepiece of focal length {{fe}} cm; the tube length is {{L}} cm. Find the magnifying power in normal adjustment.
var: fo | 0.5 | 2 | 0.5
var: fe | 2 | 6 | 1
var: L | 10 | 20 | 2
answer: (L/fo)*(25/fe)
dp: 0
step: $m=\dfrac{L}{f_o}\cdot\dfrac{D}{f_e}=\dfrac{ {{L}} }{ {{fo}} }\times\dfrac{25}{ {{fe}} }$
step: $m=$ **{{(L/fo)*(25/fe):0}}**
```

```ng-draw
id: draw-microscope
title: Draw the ray diagram of a compound microscope
svg: ref: notes#ch09-microscope
time: 5
```

**In one breath:** The objective makes a real magnified image and the eyepiece magnifies it again: $m\approx\frac{L}{f_o}\frac{D}{f_e}$, so both focal lengths are short.

## Telescopes

*NCERT 9.7.2 · Figure 9.25 · Equation 9.46 · Exercises Q9.13, Q9.14, Q9.27, Q9.28*

A telescope makes a distant object look bigger by widening the angle it makes at your eye. In a **refracting (astronomical) telescope**, a large objective of long focal length forms a [[real image|real-image]] of the distant object at its focus, and the eyepiece magnifies that image. In [[normal adjustment|normal-adjustment]] the final image is at infinity and the lenses are $f_o+f_e$ apart. If the first image has height $h$, the object makes the angle $\alpha=h/f_o$ and the final image $\beta=h/f_e$, so $m=\beta/\alpha=f_o/f_e$.

<aside class="discovery"><span class="discovery__kicker">Discovery · Padua, January 1610</span><b class="discovery__title">Moons around Jupiter</b><figure><img src="content/class-12/science/physics/ch-09/art/galileo.jpg" alt="Oil portrait of Galileo Galilei as an old man with a white beard, in a dark coat" loading="lazy" width="200"><figcaption>Galileo Galilei in 1636. Portrait by Justus Sustermans. Public domain, via Wikimedia Commons.</figcaption></figure><p>Galileo pointed a home-made telescope, a tube with two lenses that magnified about twenty times, at Jupiter. Over a few nights he watched four small "stars" beside it shuffle from side to side. They were moons going round Jupiter, the first proof that not everything in the sky circles the Earth.</p><p class="discovery__why"><b>Why it matters here:</b> Angular magnification, $m=f_o/f_e$ for a telescope, is what turned four faint dots into a discovery.</p></aside>

```ng-figure
id: ch09-telescope
title: Astronomical telescope
svg:
<svg viewBox="0 0 400 194" role="img" aria-label="Astronomical refracting telescope in normal adjustment" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,100L395,100" stroke-width="0.8"/><path class="u" d="M40,50 Q52,100 40,150 Q28,100 40,50Z" stroke-width="1.6"/><path class="u" d="M280,62 Q292,100 280,138 Q268,100 280,62Z" stroke-width="1.6"/><path d="M10,73.8L40,78L220,125.3L280,141.1L390,94.7" stroke-width="1.3"/><path d="M10,73.8L40,78" stroke-width="0.01"/><path d="M28,76.3L23.2,77.7L23.7,73.7Z" fill="currentColor" stroke="none"/><path d="M280,141.1L390,94.7" stroke-width="0.01"/><path d="M337.8,116.7L334.3,120.4L332.8,116.6Z" fill="currentColor" stroke="none"/><path d="M10,95.8L40,100L220,125.3L280,133.7L390,87.4" stroke-width="1.3"/><path d="M10,95.8L40,100" stroke-width="0.01"/><path d="M28,98.3L23.2,99.7L23.7,95.7Z" fill="currentColor" stroke="none"/><path d="M280,133.7L390,87.4" stroke-width="0.01"/><path d="M337.8,109.4L334.3,113L332.8,109.3Z" fill="currentColor" stroke="none"/><path d="M10,117.8L40,122L220,125.3L280,126.4L390,80" stroke-width="1.3"/><path d="M10,117.8L40,122" stroke-width="0.01"/><path d="M28,120.3L23.2,121.7L23.7,117.7Z" fill="currentColor" stroke="none"/><path d="M280,126.4L390,80" stroke-width="0.01"/><path d="M337.8,102L334.3,105.7L332.8,101.9Z" fill="currentColor" stroke="none"/><path class="u" d="M220,100L220,125.3" stroke-width="2"/><path class="uf" d="M220,125.3L217.6,119.8L222.4,119.8Z" stroke="none"/><path d="M40,172L220,172"/><path d="M220,172L216.3,173.6L216.3,170.4Z" fill="currentColor" stroke="none"/><path d="M40,172L43.7,170.4L43.7,173.6Z" fill="currentColor" stroke="none"/><path d="M220,172L280,172"/><path d="M280,172L276.3,173.6L276.3,170.4Z" fill="currentColor" stroke="none"/><path d="M220,172L223.7,170.4L223.7,173.6Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="40" y="40" font-size="12.5">objective</text><text x="280" y="52" font-size="12.5">eyepiece</text><text x="130" y="186" font-style="italic">f<tspan font-size="9" dy="3">o</tspan><tspan dy="-3">&#8203;</tspan></text><text x="250" y="186" font-style="italic">f<tspan font-size="9" dy="3">e</tspan><tspan dy="-3">&#8203;</tspan></text><text x="390" y="30" text-anchor="end" font-size="12.5">eye sees angle β &gt; α</text></g></svg>
caption: Refracting telescope, normal adjustment: parallel rays from a distant object meet at the common focus; they leave the eyepiece parallel again but at a larger angle, so m = fo/fe and the tube length is fo + fe.
part: 40, 100 | Objective | Long focal length, large aperture.
part: 280, 100 | Eyepiece | Short focal length.
part: 220, 125 | Image at the common focus | Lenses $f_{o}$ + $f_{e}$ apart; m = $f_{o}$/$f_{e}$.
```

:::formula Astronomical telescope
Normal adjustment: $m=\dfrac{f_o}{f_e}$, length $L=f_o+f_e$

Final image at the near point: $m=\dfrac{f_o}{f_e}\left(1+\dfrac{f_e}{D}\right)$
:::

So the objective has a long focal length and a wide aperture, to collect more light and show finer detail; the eyepiece has a short focal length. The final image is upside down, which does not matter for stars.

```ng-video
id: watch-telescopes
title: How telescopes work | Class12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=LK8At6NVtoA
channel: Khan Academy India - English
note: Then draw the astronomical telescope in normal adjustment and write $m=-f_o/f_e$.
```

```ng-numerical
id: telescope-magnification
title: Astronomical telescope
question: A telescope has an objective of focal length {{fo}} cm and an eyepiece of focal length {{fe}} cm. Find its magnifying power and length in normal adjustment.
var: fo | 50 | 200 | 25
var: fe | 2 | 10 | 1
answer: fo/fe
dp: 1
step: $m=\dfrac{f_o}{f_e}=\dfrac{ {{fo}} }{ {{fe}} }=$ **{{fo/fe:1}}**
step: Length $L=f_o+f_e={{fo + fe}}$ cm
```

```ng-compare
id: microscope-vs-telescope
title: Compound microscope vs astronomical telescope
cols: Microscope | Telescope
row: Used for | tiny objects nearby | distant objects
row: Objective | short $f$, small aperture | long $f$, wide aperture
row: Focal lengths | $f_o<f_e$ (both short) | $f_o\gg f_e$
row: $m$ (normal adj.) | $\dfrac{L}{f_o}\cdot\dfrac{D}{f_e}$ | $\dfrac{f_o}{f_e}$
```

```ng-mnemonic
id: chhota-bada
title: Focal lengths in microscope and telescope
trick: **"Microscope: chhota-chhota; Telescope: bada-chhota"**
meaning: Microscope: both focal lengths short ($f_o<f_e$).
meaning: Telescope: objective long ($f_o$ big), eyepiece short.
prompt: Compare the focal lengths of the objective and eyepiece in a microscope and in a telescope.
```

```ng-draw
id: draw-telescope
title: Draw the ray diagram of an astronomical telescope
svg: ref: notes#ch09-telescope
time: 5
```

```ng-numerical
id: moon-image
title: How big is the Moon inside the telescope?
question: The Moon makes an angle of 0.0092 rad at the Earth. Find the height of its image formed by an objective of focal length {{f}} m.
var: f | 1 | 15 | 0.5
answer: 9.2*f
unit: mm
dp: 1
step: The image is at the focus, so $h=f_o\alpha={{f}}\times0.0092$ m
step: $h=$ **{{9.2*f:1}} mm**
```

**In one breath:** A refracting telescope widens the angle by $m=f_o/f_e$ and is $f_o+f_e$ long in normal adjustment; the objective is long-focus and wide.

## Telescopes with mirrors

*NCERT 9.7.2 · Figure 9.26 · Exercise Q9.29*

Big lenses are heavy, hard to make without flaws and suffer from [[chromatic aberration|chromatic-aberration]] (each colour focuses at a slightly different point). Newton, in 1668, used a curved mirror instead, and every large modern telescope is a **reflecting telescope**. In the **Cassegrain** design, light reflects from a large concave primary to a small convex secondary and back through a hole in the primary to the eyepiece.

```ng-figure
id: ch09-cassegrain
title: Cassegrain telescope
svg:
<svg viewBox="0 0 390 204" role="img" aria-label="Cassegrain reflecting telescope" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M318,22 A160,160 0 0 1 335,88" stroke-width="2.6"/><path class="u" d="M335,112 A160,160 0 0 1 318,178" stroke-width="2.6"/><path class="u" d="M205,80 A40,40 0 0 1 205,120" stroke-width="2.4"/><path d="M20,40L320,40L206,84L375,100" stroke-width="1.3"/><path d="M20,40L320,40" stroke-width="0.01"/><path d="M173,40L168.4,42L168.4,38Z" fill="currentColor" stroke="none"/><path d="M320,40L206,84" stroke-width="0.01"/><path d="M260.2,63.1L263.7,59.5L265.2,63.3Z" fill="currentColor" stroke="none"/><path d="M206,84L375,100" stroke-width="0.01"/><path d="M293.5,92.3L288.7,93.9L289.1,89.8Z" fill="currentColor" stroke="none"/><path d="M20,160L320,160L206,116L375,100" stroke-width="1.3"/><path d="M20,160L320,160" stroke-width="0.01"/><path d="M173,160L168.4,162L168.4,158Z" fill="currentColor" stroke="none"/><path d="M320,160L206,116" stroke-width="0.01"/><path d="M260.2,136.9L265.2,136.7L263.7,140.5Z" fill="currentColor" stroke="none"/><path d="M206,116L375,100" stroke-width="0.01"/><path d="M293.5,107.7L289.1,110.2L288.7,106.1Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text class="uf" x="330" y="196" text-anchor="end" font-size="11">primary (concave)</text><text class="uf" x="196" y="70" text-anchor="end" font-size="11">secondary (convex)</text><text x="386" y="124" text-anchor="end" font-size="11">eyepiece</text><text x="30" y="30" text-anchor="start" font-size="11">light from a distant star</text></g></svg>
caption: Cassegrain telescope: a large concave primary mirror reflects the light to a small convex secondary, which sends it back through a hole in the primary to the eyepiece.
part: 325, 45 | Concave primary mirror | Collects the light; no chromatic aberration.
part: 205, 100 | Convex secondary mirror | Sends light back through the hole.
part: 375, 100 | Eyepiece | Behind the hole in the primary.
```

Mirrors win because they have no chromatic aberration; a paraboloidal shape removes [[spherical aberration|spherical-aberration]]; they are lighter than a lens of the same width and can be held across the whole back; and folding the light makes the tube shorter.

:::skeleton Worked example: follow the light in a Cassegrain
*The primary has $f=100$ cm. A convex secondary of $f=25$ cm stands 80 cm in front of it. Where is the final image of a star?*

The primary aims the light at a point 100 cm away, 20 cm **behind** the secondary: a virtual object, $u=+20$ cm [1]

$\dfrac1v=\dfrac1{25}-\dfrac1{20}=-\dfrac1{100}$, so $v=-100$ cm: real, back towards the primary [1]

**100 cm from the secondary, so 20 cm behind the hole in the primary** [1]
:::

<aside class="side-note"><b>Side note:</b> India's largest optical telescope, the 3.6 m Devasthal telescope near Nainital, is a reflector with a Cassegrain-type design.</aside>

<aside class="side-note"><b>Side note:</b> Two reasons to build wide: light gathered grows as the <b>area</b> of the objective, so a 2 m mirror collects four times as much as a 1 m one; and a wide objective separates two close stars better, for a reason you meet in <a href="#/12/science/physics/ch-10/read">Wave Optics</a>. The largest lens ever used in a working telescope is about 1 m wide; mirrors now pass 10 m.</aside>

```ng-compare
id: refracting-vs-reflecting
title: Refracting vs reflecting telescope
cols: Refracting | Reflecting
row: Objective | large convex lens | large concave mirror
row: Chromatic aberration | present | absent
row: Spherical aberration | present | removed (paraboloid mirror)
row: Support | heavy lens, held at rim | lighter, held from behind
```

```ng-draw
id: draw-cassegrain
title: Draw the Cassegrain reflecting telescope
svg: ref: notes#ch09-cassegrain
time: 3
```

```ng-explain
id: why-mirrors-win
prompt: In four lines, give the reasons why every large modern telescope uses a mirror as its objective.
lines: 4
answer: A mirror reflects all colours alike, so there is no chromatic aberration. A paraboloid shape removes spherical aberration. A mirror is lighter than a lens of the same width and can be supported over its whole back. With a second mirror a long focal length folds into a short tube.
```

**In one breath:** Big telescopes collect light with a concave mirror; a Cassegrain's small convex mirror sends it back through a hole: no colour blur, less weight, a shorter tube.
