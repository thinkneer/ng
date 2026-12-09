# Ch 9 · Ray Optics and Optical Instruments

<figure class="ce-plate" id="ch09-plate">
<svg viewBox="0 0 360 210" role="img" aria-label="Painted plate: a glass prism on a seashore at dusk splits a beam of sunlight into a rainbow fan, while the setting sun's reflection shimmers on the sea">
<defs>
<linearGradient id="ce9-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14203A"/><stop offset="0.55" stop-color="#5A1E4A"/><stop offset="0.85" stop-color="#B0204F"/><stop offset="1" stop-color="#E8A13A"/></linearGradient>
<linearGradient id="ce9-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1838"/><stop offset="1" stop-color="#0E1424"/></linearGradient>
<radialGradient id="ce9-sun" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF3C4"/><stop offset="0.45" stop-color="#F6C445"/><stop offset="1" stop-color="#F6C445" stop-opacity="0"/></radialGradient>
<linearGradient id="ce9-glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.55"/><stop offset="1" stop-color="#9FC8E8" stop-opacity="0.18"/></linearGradient>
<linearGradient id="ce9-b0" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#E53935"/><stop offset="0.55" stop-color="#E53935" stop-opacity="0.85"/><stop offset="1" stop-color="#E53935" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b1" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#FB8C00"/><stop offset="0.55" stop-color="#FB8C00" stop-opacity="0.85"/><stop offset="1" stop-color="#FB8C00" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b2" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#FDD835"/><stop offset="0.55" stop-color="#FDD835" stop-opacity="0.85"/><stop offset="1" stop-color="#FDD835" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b3" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#43A047"/><stop offset="0.55" stop-color="#43A047" stop-opacity="0.85"/><stop offset="1" stop-color="#43A047" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b4" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#1E88E5"/><stop offset="0.55" stop-color="#1E88E5" stop-opacity="0.85"/><stop offset="1" stop-color="#1E88E5" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b5" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#3949AB"/><stop offset="0.55" stop-color="#3949AB" stop-opacity="0.85"/><stop offset="1" stop-color="#3949AB" stop-opacity="0"/></linearGradient><linearGradient id="ce9-b6" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="236" y2="0"><stop offset="0" stop-color="#8E24AA"/><stop offset="0.55" stop-color="#8E24AA" stop-opacity="0.85"/><stop offset="1" stop-color="#8E24AA" stop-opacity="0"/></linearGradient></defs>
<rect width="360" height="150" fill="url(#ce9-sky)"/>
<g fill="#FFF7DD"><circle cx="30" cy="22" r="0.9"/><circle cx="74" cy="12" r="0.7"/><circle cx="118" cy="30" r="1"/><circle cx="160" cy="16" r="0.6"/><circle cx="214" cy="9" r="0.9"/><circle cx="250" cy="28" r="0.7"/><circle cx="300" cy="14" r="1"/><circle cx="338" cy="34" r="0.7"/><circle cx="96" cy="48" r="0.6"/><circle cx="276" cy="46" r="0.6"/></g>
<circle cx="272" cy="146" r="46" fill="url(#ce9-sun)"/>
<circle cx="272" cy="150" r="15" fill="#FFE9A8"/>
<rect y="150" width="360" height="60" fill="url(#ce9-sea)"/>
<g fill="#F6C445"><rect x="254" y="155" width="36" height="1.6" rx="0.8" opacity="0.9"/><rect x="246" y="161" width="52" height="1.4" rx="0.7" opacity="0.7"/><rect x="258" y="167" width="30" height="1.3" rx="0.6" opacity="0.65"/><rect x="240" y="174" width="62" height="1.2" rx="0.6" opacity="0.45"/><rect x="252" y="182" width="40" height="1.1" rx="0.5" opacity="0.4"/><rect x="236" y="191" width="72" height="1" rx="0.5" opacity="0.28"/><rect x="250" y="200" width="44" height="1" rx="0.5" opacity="0.22"/></g>
<path d="M0,150 L360,150" stroke="#F6C445" stroke-opacity="0.5" stroke-width="0.8"/>
<path d="M0,182 Q40,170 96,176 L130,210 L0,210 Z" fill="#0A0E18"/>
<path d="M4,128 L68,112" stroke="#FFF7DD" stroke-width="3.2" stroke-linecap="round" opacity="0.95"/>
<g><path d="M84.0,124.0 L236.0,175.6 L236.0,187.1 Z" fill="url(#ce9-b0)"/><path d="M84.0,124.0 L236.0,187.1 L236.0,198.6 Z" fill="url(#ce9-b1)"/><path d="M84.0,124.0 L236.0,198.6 L236.0,210.0 Z" fill="url(#ce9-b2)"/><path d="M84.0,124.0 L236.0,210.0 L236.0,210.0 L218.1,210.0 Z" fill="url(#ce9-b3)"/><path d="M84.0,124.0 L218.1,210.0 L203.9,210.0 Z" fill="url(#ce9-b4)"/><path d="M84.0,124.0 L203.9,210.0 L192.5,210.0 Z" fill="url(#ce9-b5)"/><path d="M84.0,124.0 L192.5,210.0 L183.1,210.0 Z" fill="url(#ce9-b6)"/></g>
<path d="M68,112 L84,124" stroke="#FFF7DD" stroke-width="2.4" opacity="0.8"/>
<path d="M74,86 L50,176 L100,176 Z" fill="url(#ce9-glass)" stroke="#FFF7DD" stroke-width="1.2" stroke-linejoin="round"/>
<path d="M74,86 L62,128" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="0.8"/>
<g font-family="ui-serif, Georgia, serif" fill="#FFF7DD" text-anchor="end">
<text x="344" y="40" font-size="11" letter-spacing="2.5">CHAPTER 9 · COLLECTOR'S EDITION</text>
<text x="344" y="76" font-size="31" font-weight="700">Ray Optics</text>
<text x="344" y="98" font-size="13.5" font-style="italic">and Optical Instruments</text>
</g>
</svg>
<figcaption>Plate I. A prism on the shore at dusk: one beam in, seven colours out. Painted in code for ng.</figcaption>
</figure>

<p class="ce-story">On a hot May afternoon on the highway to Jaipur, the road ahead turns into a lake. You can see the sky shining in it and even the cars reflected upside down. Drive closer and the water is gone. Nobody lied to your eyes: light really did come up from that road, bent along a curved path by layers of hot air. Your brain simply assumed, as it always does, that light travels in straight lines. This chapter is about that assumption: when it is true, when light bends, and how people learnt to bend it on purpose to see moons, cells and fleas.</p>

Ray optics treats light as **rays** travelling in straight lines. That works whenever the things light meets (mirrors, lenses, raindrops) are far bigger than its wavelength, about half a micrometre. With two laws, reflection and refraction, and one careful sign convention, you can explain mirrors, lenses, prisms, sparkling diamonds and optical fibres, and design microscopes and telescopes. It is one of the highest-scoring chapters in the paper, so every formula and ray diagram here pays off directly.

:::tip You need from earlier
- **Laws of reflection and refraction, mirror and lens formulas** (Class 10, Light).
- **Refractive index as a ratio of speeds** (Class 10, Light): $n=c/v$.
- **Sign convention** (Class 10, Light): distances from the pole, along the incident light positive.
- **Small-angle trigonometry** (Class 11 Maths): $\sin\theta\approx\tan\theta\approx\theta$ in radians.
:::

## Mirrors and the sign convention

<div class="ce-scene"><span class="ce-kicker">A story · Syracuse, 212 BCE (a legend)</span><p>As Roman ships closed in on the harbour, Archimedes is said to have lined up polished bronze shields so that their sunlight met on one hull, and set it on fire. Historians doubt it, and modern tests only managed it on still, cloudless days with a ship that held still. But the idea is sound, and today large solar kitchens in India use curved mirrors in exactly this way to cook for thousands of people.</p></div>

Reflection follows two rules you met in Class 10: the angle of incidence equals the angle of reflection, and the incident ray, the reflected ray and the normal all lie in one plane. A curved mirror obeys the same rules at every point; it is only the normal that changes direction from point to point. That is why a curved mirror can gather light to a point or spread it out.

To use formulas we need a fixed way of giving signs, the **Cartesian sign convention**. Measure every distance from the pole P along the principal axis. Distances in the direction of the incident light are positive; distances against it are negative. Heights above the axis are positive, heights below are negative. Draw the light coming from the left and three things follow at once: the object distance $u$ is always negative, a concave mirror has a negative $f$, and a convex mirror has a positive $f$.

<aside class="ce-margin"><b>In the margin</b>Paraxial means "beside the axis". Rays far from the axis meet a little nearer the mirror, so a wide spherical mirror gives a blurred focus. That flaw is called spherical aberration.</aside>

Rays close to the axis (**paraxial rays**) that arrive parallel to it all meet at one point, the focus F, which sits halfway between the pole and the centre of curvature C. So $f=R/2$.

:::formula Mirror formula
$\dfrac1v+\dfrac1u=\dfrac1f$,   $f=\dfrac R2$

Magnification $m=\dfrac{h'}{h}=-\dfrac vu$ (negative: real and inverted; positive: virtual and erect)
:::

```ng-figure
id: ch09-mirror
title: Concave mirror image
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Concave mirror forming a real inverted image of an object beyond C" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,100L330,100" stroke-width="0.8"/><path class="u" d="M290.5,30 A120,120 0 0 1 290.5,170" stroke-width="2.4"/><circle cx="180" cy="100" r="2.2" fill="currentColor"/><circle cx="240" cy="100" r="2.2" fill="currentColor"/><path d="M150,100L150,70" stroke-width="2"/><path d="M150,70L152.4,75.5L147.6,75.5Z" fill="currentColor" stroke="none"/><path class="u" d="M200,100L200,120" stroke-width="2"/><path class="uf" d="M200,120L197.6,114.5L202.4,114.5Z" stroke="none"/><path d="M150,70L296.2,70L200,120" stroke-width="1.3"/><path d="M150,70L296.2,70" stroke-width="0.01"/><path d="M226.1,70L221.5,72L221.5,68Z" fill="currentColor" stroke="none"/><path d="M296.2,70L200,120" stroke-width="0.01"/><path d="M245.4,96.4L248.5,92.5L250.4,96.1Z" fill="currentColor" stroke="none"/><path d="M150,70L298.3,120L200,120" stroke="#E0B400" stroke-width="1.3"/><path d="M150,70L298.3,120" stroke="#E0B400" stroke-width="0.01"/><path d="M227,96L222,96.4L223.3,92.6Z" fill="#E0B400" stroke="none"/><path d="M298.3,120L200,120" stroke="#E0B400" stroke-width="0.01"/><path d="M246.2,120L250.7,118L250.7,122Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="180" y="115">C</text><text x="240" y="115">F</text><text x="308" y="115" text-anchor="start">P</text><text x="150" y="115">object</text><text class="uf" x="206" y="130" text-anchor="start">image</text><text x="300" y="190" text-anchor="end" font-size="11">object beyond C → real, inverted, diminished</text></g></svg>
caption: Concave mirror, object beyond C: a ray parallel to the axis reflects through F; a ray through F reflects parallel to the axis. They meet between F and C: real, inverted, diminished.
part: 180, 100 | C (centre of curvature) | R = 2f.
part: 240, 100 | F (focus) | Parallel rays reflect through it.
part: 150, 70 | Object (beyond C) | u is negative.
part: 200, 120 | Image | Real, inverted, diminished, between F and C.
```

To find an image, send two of the easy rays from the top of the object: one parallel to the axis (it reflects through F), one through F (it reflects parallel), or one aimed at C (it comes straight back). Where they meet, or seem to meet, is the image.

:::skeleton Worked example: concave mirror
*An object is 15 cm in front of a concave mirror of focal length 10 cm. Find the position and nature of the image.*

$u=-15$ cm, $f=-10$ cm; $\dfrac1v=\dfrac1f-\dfrac1u=-\dfrac1{10}+\dfrac1{15}=-\dfrac1{30}$ [1]

$v=-30$ cm; $m=-\dfrac vu=-2$ [½]

**Image 30 cm in front of the mirror, real, inverted, twice the size** [½]
:::

:::tip Signs before substituting
Put the sign of every known quantity in first ($u$ negative, concave $f$ negative), then solve. The sign of your answer tells you the nature of the image.
:::

A **convex mirror** bulges towards the object. Parallel rays spread out after reflection as if they came from a focus behind the mirror, so whatever the object distance, the image is behind the mirror, virtual, erect and smaller. That wide, shrunken view is why it is the mirror on the side of a car and at a blind turn in a hill road.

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

## Refraction and refractive index

<figure class="ce-portrait"><img src="content/class-12/science/physics/ch-09/art/ibn-sahl.jpg" alt="A page of an Arabic manuscript with a geometric drawing of rays and a curved lens surface above lines of handwritten text" loading="lazy"><figcaption>A page of Ibn Sahl's treatise on burning mirrors and lenses (about 984).<i>Milli Library, Tehran, MS 867. Public domain, via Wikimedia Commons.</i></figcaption></figure>

<div class="ce-scene"><span class="ce-kicker">A story · Baghdad, 984 and Leiden, 1621</span><p>A thousand years ago the mathematician Ibn Sahl, working out how to shape a lens that would focus sunlight, drew the rule that a ray follows as it enters glass. His work was then forgotten. Six centuries later the Dutch astronomer Willebrord Snell found the same rule again but never printed it. Today it carries Snell's name, and it is the whole of this section.</p></div>

When light crosses from one medium into another, it changes speed, and if it arrives at a slant, it changes direction. A neat way to picture it: a wide marching band crosses from a road onto sand at an angle. The rows that touch the sand first slow down first, so each row swings round. Light does the same.

<aside class="ce-margin"><b>In the margin</b>In glass light travels at about $2\times10^8$ m s⁻¹, two-thirds of its speed in air. In diamond it drops to about $1.24\times10^8$ m s⁻¹.</aside>

The **refractive index** of a medium is $n=c/v$, how many times slower light is there than in vacuum. **Snell's law** links the angles: $n_1\sin i=n_2\sin r$. Going into a denser medium (larger $n$), light bends **towards** the normal; going into a rarer one, it bends away. The frequency never changes (the source sets it), so the wavelength shrinks inside a denser medium: $\lambda_\text{medium}=\lambda/n$.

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

Apparent depth $=\dfrac{\text{real depth}}{n}$ (viewed from above, near-normal)
:::

A coin at the bottom of a glass of water looks raised. The rays from the coin bend away from the normal as they leave the water, and your eye traces them back in straight lines to a point higher up. A swimming pool looks shallower than it is for the same reason, which is why you should never judge its depth by eye.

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

**In one breath:** Snell's law $n_1\sin i=n_2\sin r$ with $n=c/v$; light slows and bends towards the normal in a denser medium, keeping its frequency, and a pool looks shallower by a factor $n$.

## Total internal reflection

<div class="ce-scene"><span class="ce-kicker">A story · Geneva, 1842 and London, 1953</span><p>Daniel Colladon lit a jet of water from behind in a dark lecture hall, and the light followed the curving jet all the way down into the basin. A century later Narinder Singh Kapany, a young man from Moga in Punjab, sent a picture down a bundle of glass fibres at Imperial College London, and later gave the field its name, fibre optics. Both used the trick in this section.</p></div>

Send light from a denser medium towards a rarer one, from glass towards air, and it bends away from the normal. Now tilt the incoming ray more and more. The refracted ray swings closer and closer to the surface until, at one angle, the **critical angle** $c$, it just grazes along it ($r=90^\circ$). Tilt it any further and no light gets out at all: every bit is reflected back inside. This is **total internal reflection** (TIR), and unlike an ordinary mirror it loses no light.

```ng-figure
id: ch09-tir
title: Total internal reflection
svg:
<svg viewBox="0 0 380 196" role="img" aria-label="Total internal reflection at a glass–air surface" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M10,90L10,190L370,190L370,90Z" stroke="none" fill-opacity="0.08"/><path d="M10,90L370,90" stroke-width="1.6"/><circle cx="300" cy="170" r="2.2" fill="currentColor"/><path d="M300,170L267.7,90" stroke-width="1.3"/><path d="M300,170L267.7,90" stroke-width="0.01"/><path d="M282.7,127.2L286.3,130.7L282.5,132.2Z" fill="currentColor" stroke="none"/><path d="M267.7,60L267.7,120" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M267.7,90L228.3,32.1" stroke-width="1.3"/><path d="M267.7,90L228.3,32.1" stroke-width="0.01"/><path d="M246.3,58.6L250.6,61.2L247.2,63.5Z" fill="currentColor" stroke="none"/><path d="M300,170L228.4,90" stroke="#E0B400" stroke-width="1.3"/><path d="M300,170L228.4,90" stroke="#E0B400" stroke-width="0.01"/><path d="M262.2,127.8L266.8,129.8L263.7,132.5Z" fill="#E0B400" stroke="none"/><path d="M228.4,60L228.4,120" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M228.4,90L138.4,89.5" stroke="#E0B400" stroke-width="1.3"/><path d="M228.4,90L138.4,89.5" stroke="#E0B400" stroke-width="0.01"/><path d="M180.4,89.7L185,87.7L185,91.8Z" fill="#E0B400" stroke="none"/><path class="u" d="M300,170L172,90" stroke-width="1.3"/><path class="u" d="M300,170L172,90" stroke-width="0.01"/><path class="uf" d="M233.4,128.4L238.4,129.1L236.2,132.6Z" stroke="none"/><path d="M172,60L172,120" stroke-width="0.8" stroke-dasharray="4 3"/><path class="u" d="M172,90L121.1,121.8" stroke-width="1.3"/><path class="u" d="M172,90L121.1,121.8" stroke-width="0.01"/><path class="uf" d="M144,107.5L146.8,103.3L148.9,106.8Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="20" y="80" text-anchor="start" font-size="11">air (rarer)</text><text x="20" y="182" text-anchor="start" font-size="11">glass (denser)</text><text x="308" y="174" text-anchor="start">O</text><text x="224.3" y="32.1" text-anchor="end" font-size="11">i &lt; c</text><text x="178.4" y="82" fill="#E0B400" font-size="11">i = c (grazes)</text><text class="uf" x="131.1" y="129.8" text-anchor="start" font-size="11">i &gt; c: TIR</text></g></svg>
caption: From glass towards air: a small angle refracts away from the normal; at the critical angle c the ray grazes the surface; beyond c all the light is reflected back (total internal reflection).
part: 300, 170 | Source in glass | Light goes from denser to rarer.
part: 267, 90 | i less than c | Refracts away from the normal.
part: 228, 90 | Critical angle c | Refracted ray grazes the surface; sin c = 1/n.
part: 172, 90 | i greater than c | All light reflected: TIR.
```

:::formula Critical angle
$\sin c=\dfrac{1}{n_{21}}=\dfrac{n_\text{rarer}}{n_\text{denser}}$ (glass–air: $c\approx42^\circ$; diamond: $c\approx24.4^\circ$)

TIR needs both: light going from denser to rarer, and $i>c$.
:::

:::tip Two conditions, both stated
A 2-mark "state the conditions for TIR" answer needs **both** lines: denser to rarer, and angle of incidence greater than the critical angle. One line earns one mark.
:::

Where it shows up:

- **Optical fibres**: hair-thin glass with a core of higher refractive index than the cladding around it. Light that enters at a small angle meets the core–cladding boundary at more than the critical angle every time, so it is passed along by repeated TIR with almost no loss, even round gentle bends. Fibres carry telephone and internet signals, and doctors use bundles of them (endoscopes) to look inside the body.
- **Totally reflecting prisms**: a right-angled glass prism turns light through 90° or 180° by TIR, because 45° is more than glass's 42°. Binoculars and periscopes use them; no silvered mirror can match the brightness.
- **Sparkle of a diamond**: its critical angle is so small that light entering it is trapped by TIR again and again, and is cut so that it escapes mostly through the top.
- **Mirage**: on a hot road the air just above the tarmac is hotter and rarer. Light from the sky heading down bends more and more through the layers until it is totally reflected upwards, and you see a "pool" of sky on the road, the lake from the start of this chapter.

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

<aside class="ce-margin"><b>In the margin</b>Most of the world's internet traffic between continents runs through glass fibres laid on the sea floor, guided all the way by total internal reflection.</aside>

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
row: Diamond | [[2.42]] | about 24°
```

```ng-draw
id: draw-tir
title: Draw rays at, below and above the critical angle
svg: ref: notes#ch09-tir
time: 3
```

**In one breath:** From denser to rarer beyond the critical angle ($\sin c=1/n$), all light reflects; optical fibres, reflecting prisms, diamonds and mirages all use TIR.

## Refraction at a spherical surface and lenses

<div class="ce-scene"><span class="ce-kicker">A story · Northern Italy, around 1286</span><p>For most of history, people whose eyes failed with age simply stopped reading. Then craftsmen in northern Italy began grinding pairs of small convex glass discs and mounting them in a frame on the nose. Spectacles gave scholars twenty more years of work, and the same lens-grinding trade later produced the first microscopes and telescopes.</p></div>

A lens is just two curved refracting surfaces back to back, so we start with one surface. For refraction at a single spherical surface of radius $R$ between media $n_1$ (object side) and $n_2$, the sign convention gives:

:::formula Refraction at a spherical surface
$\dfrac{n_2}{v}-\dfrac{n_1}{u}=\dfrac{n_2-n_1}{R}$
:::

For a thin lens, apply this at the first surface; the image it forms becomes the object for the second surface. Add the two equations, put $u=\infty$ to find the focal length, and out comes the **lens maker's formula**, and with it the **thin lens formula**.

:::formula Lens maker's formula
$\dfrac1f=(n_{21}-1)\left(\dfrac{1}{R_1}-\dfrac{1}{R_2}\right)$, $n_{21}$ = index of the lens relative to the surroundings
:::

:::formula Thin lens formula
$\dfrac1v-\dfrac1u=\dfrac1f$;   magnification $m=\dfrac{h'}{h}=\dfrac vu$

Convex lens $f>0$; concave lens $f<0$
:::

Use it before proving it: a convex lens of focal length 20 cm with an object 30 cm away gives $\frac1v=\frac1{20}-\frac1{30}=\frac1{60}$, so $v=+60$ cm, a real image on the far side, twice as big and inverted.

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

A **concave lens** spreads light out. Whatever the object distance, its image is virtual, erect, smaller and on the same side as the object, between F and the lens.

```ng-figure
id: ch09-concave-lens
title: Concave lens image
svg:
<svg viewBox="0 0 390 196" role="img" aria-label="Concave lens forming a virtual erect diminished image" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L385,100" stroke-width="0.8"/><path class="u" d="M192,38L208,38Q198,100 208,162L192,162Q202,100 192,38Z" stroke-width="1.6"/><circle cx="120" cy="100" r="2.2" fill="currentColor"/><circle cx="280" cy="100" r="2.2" fill="currentColor"/><path d="M60,100L60,60" stroke-width="2"/><path d="M60,60L62.4,65.5L57.6,65.5Z" fill="currentColor" stroke="none"/><path d="M60,60L200,60" stroke-width="1.3"/><path d="M139.8,60L134.2,62.4L134.2,57.6Z" fill="currentColor" stroke="none"/><path d="M200,60L293.9,13" stroke-width="1.3"/><path d="M254.1,32.9L250.3,37.5L248.1,33.3Z" fill="currentColor" stroke="none"/><path d="M200,60L120,100" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M60,60L344.2,141.2" stroke="#E0B400" stroke-width="1.3"/><path d="M219,105.4L213,106.2L214.3,101.6Z" fill="#E0B400" stroke="none"/><path class="u" d="M149.1,100L149.1,85.5" stroke-width="2" stroke-dasharray="3 2"/><path class="uf" d="M149.1,85.5L151.5,91L146.7,91Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="120" y="116">F</text><text x="280" y="116">F′</text><text x="60" y="116">object</text><text class="uf" x="153.1" y="75.5" font-size="11">image</text><text x="380" y="190" text-anchor="end" font-size="11">always virtual, erect, diminished, between F and the lens</text></g></svg>
caption: A ray parallel to the axis leaves as if it came from F; a ray through the optical centre goes straight on. Extended back, they meet between F and the lens: virtual, erect, diminished.
part: 200, 150 | Concave lens | Thinner in the middle; f is negative.
part: 176, 72 | Ray appears to come from F | So the dashed line is drawn back to F.
part: 149, 95 | Image | Virtual, erect, diminished.
part: 60, 75 | Object | Any distance: the image is always virtual.
```

:::skeleton Answer skeleton: lens maker's formula (3 marks)
First surface: $\dfrac{n_2}{v_1}-\dfrac{n_1}{u}=\dfrac{n_2-n_1}{R_1}$ [1]

Image $I_1$ is the object for the second surface: $\dfrac{n_1}{v}-\dfrac{n_2}{v_1}=\dfrac{n_1-n_2}{R_2}$ [½]

Add: $\dfrac{n_1}{v}-\dfrac{n_1}{u}=(n_2-n_1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$ [½]

Put $u=\infty$, $v=f$: **$\dfrac1f=(n_{21}-1)\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$**; then $\dfrac1v-\dfrac1u=\dfrac1f$ [1]
:::

The **power** of a lens says how strongly it bends light: a short focal length means a strong lens.

<aside class="ce-margin"><b>In the margin</b>An eye prescription of −2.5 D means $f=1/(-2.5)$ m $=-40$ cm: a concave lens for a short-sighted eye.</aside>

:::formula Power and combination of lenses
$P=\dfrac{1}{f}$ ($f$ in metres; unit dioptre, D)

Thin lenses in contact: $\dfrac1F=\dfrac1{f_1}+\dfrac1{f_2}+\dots$, $P=P_1+P_2+\dots$, $m=m_1m_2\cdots$
:::

:::skeleton Worked example: lens maker
*A biconvex lens of glass ($n=1.5$) has both radii 20 cm. Find its focal length and power.*

$\dfrac1f=(1.5-1)\left(\dfrac1{20}-\dfrac1{-20}\right)=0.5\times\dfrac{2}{20}$ [1]

**$f=20$ cm, $P=+5$ D** [1]
:::

:::tip A lens in a liquid
In $n_{21}$ use the index **relative to the surrounding medium**. A glass lens ($n=1.5$) in water ($n=1.33$) has a much longer focal length; in a liquid of the same index it behaves like a plain sheet ($f\to\infty$). If the liquid is denser, a convex lens diverges.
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

**In one breath:** Two refracting surfaces add up to the lens maker's formula $\frac1f=(n_{21}-1)(\frac1{R_1}-\frac1{R_2})$; then $\frac1v-\frac1u=\frac1f$, $m=v/u$, $P=1/f$, and powers in contact add.

## Refraction through a prism

<figure class="ce-portrait"><img src="content/class-12/science/physics/ch-09/art/newton.jpg" alt="Oil portrait of Isaac Newton aged 46, with long grey hair, in a dark robe" loading="lazy"><figcaption>Isaac Newton in 1689.<i>Portrait by Godfrey Kneller. Public domain, via Wikimedia Commons.</i></figcaption></figure>

<div class="ce-scene"><span class="ce-kicker">A story · Cambridge, 1666</span><p>The story goes that young Isaac Newton bought a glass prism at a country fair. He darkened his room, let in one thin beam through a hole in the shutter, and threw a long band of colours on the far wall. Then came his clever step: he picked out one colour and sent it through a second prism. It bent again, but stayed the same colour. White light, he concluded, is a mixture, and the prism only sorts it.</p></div>

A ray passing through a triangular prism is bent twice, at the face it enters and the face it leaves, and both times towards the base. The angle between the direction it came in and the direction it goes out is the **angle of deviation** $\delta$.

```ng-figure
id: ch09-prism
title: Refraction through a prism
svg:
<svg viewBox="0 0 400 196" role="img" aria-label="Refraction through a prism at minimum deviation" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u uf" d="M200,30L120,168.6L280,168.6Z" stroke-width="1.8" fill-opacity="0.06"/><path d="M44.8,146.7L153.8,110L246.2,110L355.2,146.7" stroke-width="1.8"/><path d="M44.8,146.7L153.8,110" stroke-width="0.01"/><path d="M102.2,127.4L98.5,130.8L97.2,126.9Z" fill="currentColor" stroke="none"/><path d="M153.8,110L246.2,110" stroke-width="0.01"/><path d="M203,110L198.4,112L198.4,108Z" fill="currentColor" stroke="none"/><path d="M246.2,110L355.2,146.7" stroke-width="0.01"/><path d="M303.5,129.3L298.5,129.8L299.8,125.9Z" fill="currentColor" stroke="none"/><path d="M123.5,92.5L179.8,125" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M276.5,92.5L220.2,125" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M153.8,110L296,62.2" stroke-width="0.8" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="127.8" y="120" font-style="italic">i</text><text x="272.2" y="120" font-style="italic">e</text><text x="200" y="52" font-style="italic">A</text><text x="283.8" y="60" font-style="italic" font-weight="bold">δ</text><text x="200" y="190" font-size="12.5">minimum deviation: i = e, ray inside parallel to base</text></g></svg>
caption: Ray through a prism with angle A: incidence i, emergence e, deviation δ between the incident direction (dashed) and the emergent ray. At minimum deviation i = e and the ray inside runs parallel to the base.
part: 200, 38 | Prism angle A | r₁ + r₂ = A.
part: 154, 110 | Entry point | Angle of incidence i.
part: 246, 110 | Exit point | Angle of emergence e.
part: 284, 60 | Deviation δ | i + e = A + δ; minimum when i = e.
```

From the geometry of the two normals, the two angles of refraction inside add up to the prism angle, and the two angles outside add up to $A+\delta$.

:::formula Prism
$r_1+r_2=A$;   $i+e=A+\delta$

Minimum deviation ($i=e$, $r_1=r_2=A/2$): $n=\dfrac{\sin\left(\frac{A+\delta_m}{2}\right)}{\sin\left(\frac A2\right)}$

Thin prism (small $A$): $\delta=(n-1)A$
:::

As you increase $i$, $\delta$ first falls, reaches a smallest value $\delta_m$, then rises again: the $\delta$–$i$ graph is a U. At minimum deviation the ray passes through symmetrically, and inside an equilateral prism it runs parallel to the base.

<aside class="ce-margin"><b>In the margin</b>Exam favourite: sketch the $\delta$–$i$ curve as a U with one lowest point at $i=e$. A straight line or a V loses the mark.</aside>

Each colour has its own refractive index ($n_\text{violet}>n_\text{red}$), so a prism deviates violet most and red least, and white light fans out into a spectrum. That spreading is **dispersion**, Newton's band of colours.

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

## Microscopes

<figure class="ce-portrait"><img src="content/class-12/science/physics/ch-09/art/hooke.jpg" alt="Detailed engraving of a flea seen under a microscope, showing its armoured body and hairy legs" loading="lazy"><figcaption>A flea, drawn through a microscope.<i>Robert Hooke, Micrographia, 1665. Public domain, via Wikimedia Commons.</i></figcaption></figure>

<div class="ce-scene"><span class="ce-kicker">A story · London, 1665 and Delft, 1676</span><p>Robert Hooke's book <em>Micrographia</em> opened with a fold-out flea nearly half a metre long, and readers were astonished that a pest had armour plates and hairy joints. In Delft, the cloth merchant Antonie van Leeuwenhoek did even better with a single tiny bead of glass, a simple microscope, and became the first person to see bacteria.</p></div>

How big a thing looks depends on the **angle** it makes at your eye, not its real size. Bring it closer and the angle grows, but your eye cannot focus closer than its **near point**, about $D=25$ cm. A lens lets you cheat that limit.

<aside class="ce-margin"><b>In the margin</b>Why 25 cm? It is the nearest distance at which a young, healthy eye sees clearly without strain. It is a standard, not a law of nature.</aside>

A **simple microscope** is a convex lens of short focal length held close to the eye, with the object just inside its focus. The image is virtual, erect and enlarged, and can sit at the near point for the biggest view.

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

A **compound microscope** uses two convex lenses in turn. The **objective** (very short focal length, near the object) makes a real, inverted, magnified image; the **eyepiece** then works as a simple microscope on that image and magnifies it again.

```ng-figure
id: ch09-microscope
title: Compound microscope
svg:
<svg viewBox="0 0 410 196" role="img" aria-label="Ray diagram of a compound microscope in normal adjustment" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,100L405,100" stroke-width="0.8"/><path class="u" d="M90,70 Q102,100 90,130 Q78,100 90,70Z" stroke-width="1.6"/><path class="u" d="M254.3,45 Q266.3,100 254.3,155 Q242.3,100 254.3,45Z" stroke-width="1.6"/><path d="M58,100L58,88" stroke-width="2"/><path d="M58,88L60.4,93.5L55.6,93.5Z" fill="currentColor" stroke="none"/><path class="u" d="M204.3,100L204.3,142.9" stroke-width="2"/><path class="uf" d="M204.3,142.9L201.9,137.4L206.7,137.4Z" stroke="none"/><path d="M58,88L90,88L204.3,142.9" stroke-width="1.3"/><path d="M58,88L90,88" stroke-width="0.01"/><path d="M77,88L72.4,90L72.4,86Z" fill="currentColor" stroke="none"/><path d="M90,88L204.3,142.9" stroke-width="0.01"/><path d="M149.9,116.7L144.9,116.6L146.6,112.9Z" fill="currentColor" stroke="none"/><path d="M58,88L204.3,142.9" stroke="#E0B400" stroke-width="1.3"/><path d="M58,88L204.3,142.9" stroke="#E0B400" stroke-width="0.01"/><path d="M134,116.5L129,116.8L130.4,113Z" fill="#E0B400" stroke="none"/><path d="M204.3,142.9L254.3,142.9L400,17.9" stroke-width="1.3"/><path d="M204.3,142.9L254.3,142.9" stroke-width="0.01"/><path d="M232.3,142.9L227.7,144.9L227.7,140.9Z" fill="currentColor" stroke="none"/><path d="M254.3,142.9L400,17.9" stroke-width="0.01"/><path d="M329.4,78.4L327.3,83L324.6,79.9Z" fill="currentColor" stroke="none"/><path d="M204.3,142.9L370.8,0" stroke="#E0B400" stroke-width="1.3"/><path d="M204.3,142.9L370.8,0" stroke="#E0B400" stroke-width="0.01"/><path d="M304.4,57L302.3,61.5L299.6,58.4Z" fill="#E0B400" stroke="none"/><circle cx="115" cy="100" r="2.2" fill="currentColor"/><circle cx="204.3" cy="100" r="1.6" fill="currentColor"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="90" y="22" font-size="12.5">objective</text><text x="254.3" y="30" font-size="12.5">eyepiece</text><text x="52" y="114" text-anchor="end" font-size="12.5">object</text><text class="uf" x="204.3" y="160" font-size="12.5">real image</text><text x="115" y="93" font-size="12.5">F<tspan font-size="9" dy="3">o</tspan><tspan dy="-3">&#8203;</tspan></text><text x="400" y="190" text-anchor="end" font-size="12.5">image at F<tspan font-size="9" dy="3">e</tspan><tspan dy="-3">&#8203;</tspan> → parallel rays, final image at infinity</text></g></svg>
caption: Compound microscope: the objective forms a real, inverted, magnified image; the eyepiece, acting as a simple magnifier, makes the final image (here at infinity, normal adjustment).
part: 90, 100 | Objective | Short focal length; real, inverted, magnified image.
part: 254, 100 | Eyepiece | Acts as a simple magnifier.
part: 58, 94 | Object | Just beyond $F_{o}$.
part: 204, 140 | Intermediate image | At $F_{e}$ for normal adjustment.
```

:::formula Compound microscope
$m=m_om_e$;   normal adjustment (final image at infinity): $m=\dfrac{L}{f_o}\cdot\dfrac{D}{f_e}$

Final image at the near point: $m=\dfrac{L}{f_o}\left(1+\dfrac{D}{f_e}\right)$ ($L$ = tube length, the distance between the focal points)
:::

For high magnification both focal lengths must be short, and the objective's the shorter of the two.

:::tip Ray-diagram marks
Examiners give the diagram marks only for arrows on every ray, both lenses named (objective, eyepiece), the intermediate image drawn real and inverted, and the final image marked. A neat diagram without arrows loses half its marks.
:::

```ng-steps
id: microscope-stages
title: How a compound microscope magnifies in two stages
step: The object is placed just beyond $F_o$ of the objective (short focal length).
step: The objective forms a **real, inverted, magnified** image $A'B'$, magnification $m_o\approx L/f_o$.
step: $A'B'$ lies at (or just inside) $F_e$ of the eyepiece, which acts as a **simple magnifier**.
step: The eyepiece gives the final **virtual, magnified** image, at infinity (normal adjustment) or at $D$; total $m=m_om_e$.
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

```ng-draw
id: draw-simple-microscope
title: Draw the ray diagram of a simple microscope
svg: ref: notes#ch09-simple-microscope
time: 3
```

**In one breath:** A simple magnifier gives $1+D/f$; a compound microscope multiplies the objective's real magnified image by the eyepiece, $m\approx\frac{L}{f_o}\frac{D}{f_e}$, so both focal lengths are short.

## Telescopes

<figure class="ce-portrait"><img src="content/class-12/science/physics/ch-09/art/galileo.jpg" alt="Oil portrait of Galileo Galilei as an old man with a white beard, in a dark coat" loading="lazy"><figcaption>Galileo Galilei in 1636.<i>Portrait by Justus Sustermans. Public domain, via Wikimedia Commons.</i></figcaption></figure>

<div class="ce-scene"><span class="ce-kicker">A story · Padua, January 1610</span><p>Galileo pointed a home-made telescope, a tube with two lenses that magnified about twenty times, at Jupiter. Over a few nights he watched four small "stars" beside it shuffle from side to side. They were moons going round Jupiter, the first proof that not everything in the sky circles the Earth.</p></div>

A telescope makes a distant object look bigger by widening the angle it makes at your eye. In a **refracting (astronomical) telescope**, a large objective of long focal length forms a real image of the distant object at its focus, and the eyepiece magnifies that image. In normal adjustment the final image is at infinity and the lenses are $f_o+f_e$ apart.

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

So the objective should have a long focal length and a wide aperture, which collects more light and shows finer detail; the eyepiece should have a short focal length. The final image is upside down, which does not matter for stars.

<aside class="ce-margin"><b>In the margin</b>India's largest optical telescope, the 3.6 m Devasthal telescope near Nainital, is a reflector with a Cassegrain-type design.</aside>

Big lenses are heavy, hard to make without flaws and suffer from chromatic aberration (each colour focuses at a slightly different point). Newton's answer, in 1668, was to collect the light with a curved mirror instead. Every large modern telescope is a **reflecting telescope**. In the **Cassegrain** design, light reflects from a large concave primary to a small convex secondary and back through a hole in the primary to the eyepiece.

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

Why mirrors win: no chromatic aberration (a mirror reflects all colours alike); a paraboloidal mirror removes spherical aberration; a mirror is far lighter than a lens of the same width and can be supported across its whole back; and folding the light path makes the tube shorter.

:::skeleton Worked example: telescope
*A telescope has an objective of focal length 150 cm and an eyepiece of 5 cm. Find its magnifying power and length in normal adjustment.*

$m=\dfrac{f_o}{f_e}=\dfrac{150}{5}=$ **30** [½]

$L=f_o+f_e=$ **155 cm** [½]
:::

:::tip Microscope versus telescope
Microscope: objective of **short** focal length, $f_o<f_e$. Telescope: objective of **long** focal length, $f_o\gg f_e$. Swapping them is a classic MCQ trap.
:::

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

```ng-compare
id: refracting-vs-reflecting
title: Refracting vs reflecting telescope
cols: Refracting | Reflecting
row: Objective | large convex lens | large concave mirror
row: Chromatic aberration | present | absent
row: Spherical aberration | present | removed (paraboloid mirror)
row: Support | heavy lens, held at rim | lighter, held from behind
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

```ng-draw
id: draw-cassegrain
title: Draw the Cassegrain reflecting telescope
svg: ref: notes#ch09-cassegrain
time: 3
```

**In one breath:** A refracting telescope gives $m=f_o/f_e$ with length $f_o+f_e$ in normal adjustment; big telescopes use mirrors (Cassegrain), which avoid chromatic aberration and are lighter.
