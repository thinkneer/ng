# Ch 10 · Wave Optics

Ray optics explains mirrors and lenses, but not why light passing through two slits makes stripes, or why the edge of a shadow is never perfectly sharp. For that, light must be treated as a wave. One question runs through the chapter: *do the waves arrive in step?* Huygens uses it to build the next wavefront, Young to explain bright and dark, and diffraction to explain a single slit.

*Read beside the book:* [NCERT Physics Part II, Chapter 10](https://ncert.nic.in/textbook.php?leph2=2-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Wave terms** (Class 11, Waves): wavelength, phase, superposition.
- **Refraction and Snell's law** (Ch 9).
- **Path difference and phase difference** (Class 11, Waves): $\Delta\phi=\dfrac{2\pi}{\lambda}\Delta x$.
:::

## Wavefronts and Huygens' principle

*NCERT 10.1, 10.2 · Figures 10.1 to 10.3 · Exercise Q10.2*

Drop a stone in a pond and circular ripples spread out. Every point on one ripple is moving up and down in step with every other point on it. A surface joining points that vibrate in the same phase is a **[[wavefront]]**. The energy travels along the ray, and the ray is always perpendicular to the wavefront.

```ng-figure
id: ch10-wavefronts
title: Plane and spherical wavefronts
svg:
<svg viewBox="0 0 380 180" role="img" aria-label="Plane and spherical wavefronts with rays perpendicular to them" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M30,30L30,150" stroke-width="1.6"/><path class="u" d="M55,30L55,150" stroke-width="1.6"/><path class="u" d="M80,30L80,150" stroke-width="1.6"/><path class="u" d="M105,30L105,150" stroke-width="1.6"/><path d="M18,55L130,55"/><path d="M130,55L125.4,57L125.4,53Z" fill="currentColor" stroke="none"/><path d="M18,90L130,90"/><path d="M130,90L125.4,92L125.4,88Z" fill="currentColor" stroke="none"/><path d="M18,125L130,125"/><path d="M130,125L125.4,127L125.4,123Z" fill="currentColor" stroke="none"/><circle cx="220" cy="90" r="2.2" fill="currentColor"/><path class="u" d="M233.5,69 A25,25 0 0 1 233.5,111" stroke-width="1.6"/><path class="u" d="M247,47.9 A50,50 0 0 1 247,132.1" stroke-width="1.6"/><path class="u" d="M260.5,26.9 A75,75 0 0 1 260.5,153.1" stroke-width="1.6"/><path d="M220,90L289.7,18.3"/><path d="M289.7,18.3L288,23L285,20.1Z" fill="currentColor" stroke="none"/><path d="M220,90L320,90"/><path d="M320,90L315.4,92L315.4,88Z" fill="currentColor" stroke="none"/><path d="M220,90L289.7,161.7"/><path d="M289.7,161.7L285,159.9L288,157Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="75" y="172" font-size="12.5">plane wavefront</text><text x="200" y="95" text-anchor="end">S</text><text x="265" y="172" font-size="12.5">spherical wavefront</text></g></svg>
caption: A wavefront joins points vibrating in the same phase; rays are always perpendicular to it. A point source gives spherical wavefronts; far away they become plane.
part: 55, 90 | Plane wavefront | From a distant source.
part: 110, 55 | Ray | Always perpendicular to the wavefront.
part: 220, 90 | Point source | Sends out spherical wavefronts.
part: 270, 90 | Spherical wavefront | Points on it vibrate in the same phase.
```

A point source sends out **spherical** wavefronts. Far from the source, a small part of a huge sphere is practically flat, so light from a star arrives as **plane** wavefronts. A line source (a slit) gives cylindrical wavefronts.

**[[Huygens' principle|huygens-principle]]** tells us how a wavefront moves on:

1. Every point on a wavefront acts as a source of [[secondary wavelets|secondary-wavelet]], which spread out in all directions with the speed of the wave.
2. The new wavefront a time $\tau$ later is the surface that touches all these wavelets in the forward direction, their forward [[envelope]].

```ng-figure
id: ch10-huygens-sphere
title: From one wavefront to the next
svg:
<svg viewBox="0 0 260 232" role="img" aria-label="A spherical wavefront F1F2 with five secondary wavelets and their forward envelope G1G2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M125.3,10.6L129.9,9L134.7,8L139.6,7.5L144.5,7.5L149.4,8.1L154.2,9.2L158.8,10.8L163.2,13L167.4,15.6L171.2,18.7L174.7,22.2L177.7,26L180.3,30.2L182.4,34.6L184.1,39.3L185.1,44.1L185.7,49L185.7,53.9L185.1,58.7L184.1,63.5L182.4,68.2L180.3,72.6L177.7,76.8L174.7,80.6L171.2,84.1" stroke-width="1.1"/><circle cx="141.8" cy="51.4" r="2.6" fill="currentColor" stroke="none"/><path class="u" d="M150.8,38.2L155.7,37.9L160.6,38.2L165.4,39.1L170.1,40.5L174.6,42.4L178.9,44.8L182.9,47.6L186.6,50.9L189.8,54.6L192.7,58.6L195,62.9L196.9,67.5L198.3,72.2L199.1,77L199.4,81.9L199.1,86.8L198.3,91.7L196.9,96.4L195,100.9L192.7,105.2L189.8,109.3L186.6,112.9L182.9,116.2L178.9,119.1L174.6,121.5" stroke-width="1.1"/><circle cx="155.4" cy="81.9" r="2.6" fill="currentColor" stroke="none"/><path class="u" d="M167.6,71.7L172.4,72.8L177.1,74.4L181.5,76.6L185.6,79.2L189.4,82.3L192.9,85.8L196,89.6L198.6,93.8L200.7,98.2L202.3,102.9L203.4,107.7L203.9,112.5L203.9,117.5L203.4,122.3L202.3,127.1L200.7,131.8L198.6,136.2L196,140.4L192.9,144.2L189.4,147.7L185.6,150.8L181.5,153.4L177.1,155.6L172.4,157.2L167.6,158.3" stroke-width="1.1"/><circle cx="160" cy="115" r="2.6" fill="currentColor" stroke="none"/><path class="u" d="M174.6,108.5L178.9,110.9L182.9,113.8L186.6,117.1L189.8,120.7L192.7,124.8L195,129.1L196.9,133.6L198.3,138.3L199.1,143.2L199.4,148.1L199.1,153L198.3,157.8L196.9,162.5L195,167.1L192.7,171.4L189.8,175.4L186.6,179.1L182.9,182.4L178.9,185.2L174.6,187.6L170.1,189.5L165.4,190.9L160.6,191.8L155.7,192.1L150.8,191.8" stroke-width="1.1"/><circle cx="155.4" cy="148.1" r="2.6" fill="currentColor" stroke="none"/><path class="u" d="M171.2,145.9L174.7,149.4L177.7,153.2L180.3,157.4L182.4,161.8L184.1,166.5L185.1,171.3L185.7,176.1L185.7,181L185.1,185.9L184.1,190.7L182.4,195.4L180.3,199.8L177.7,204L174.7,207.8L171.2,211.3L167.4,214.4L163.2,217L158.8,219.2L154.2,220.8L149.4,221.9L144.5,222.5L139.6,222.5L134.7,222L129.9,221L125.3,219.4" stroke-width="1.1"/><circle cx="141.8" cy="178.6" r="2.6" fill="currentColor" stroke="none"/><path d="M131.9,37.9L135.2,41.9L138.3,46.2L141.2,50.5L143.9,55L146.4,59.6L148.8,64.3L150.9,69.1L152.8,74L154.4,78.9L155.9,83.9L157.2,89L158.2,94.2L159,99.3L159.5,104.5L159.9,109.8L160,115L159.9,120.2L159.5,125.5L159,130.7L158.2,135.8L157.2,141L155.9,146.1L154.4,151.1L152.8,156L150.9,160.9L148.8,165.7L146.4,170.4L143.9,175L141.2,179.5L138.3,183.8L135.2,188.1L131.9,192.1" stroke-width="2.2"/><path d="M172.7,18.6L175.8,23L178.8,27.6L181.6,32.2L184.2,36.9L186.7,41.8L189.1,46.6L191.3,51.6L193.3,56.6L195.1,61.7L196.8,66.9L198.3,72.1L199.6,77.4L200.8,82.7L201.8,88L202.6,93.4L203.2,98.8L203.6,104.2L203.9,109.6L204,115L203.9,120.4L203.6,125.8L203.2,131.2L202.6,136.6L201.8,142L200.8,147.3L199.6,152.6L198.3,157.9L196.8,163.1L195.1,168.3L193.3,173.4L191.3,178.4L189.1,183.4L186.7,188.2L184.2,193.1L181.6,197.8L178.8,202.4L175.8,207L172.7,211.4" stroke="#E0B400" stroke-width="3"/><path d="M101.5,70.3L104,74.1L106.4,78L108.5,82L110.3,86.2L111.9,90.4L113.3,94.8L114.3,99.2L115.2,103.7L115.7,108.2L116,112.7L116,117.3L115.7,121.8L115.2,126.3L114.3,130.8L113.3,135.2L111.9,139.6L110.3,143.8L108.5,148L106.4,152L104,155.9L101.5,159.7" stroke-dasharray="4 3"/><circle cx="40" cy="115" r="3" fill="currentColor" stroke="none"/><path d="M160,115L196,115"/><path d="M204,115L196,118.4L196,111.6Z" fill="currentColor" stroke="none"/><text x="18" y="120" text-anchor="middle" fill="currentColor" stroke="none">O</text><text x="127.9" y="29.9" text-anchor="middle" fill="currentColor" stroke="none">F₁</text><text x="127.9" y="210.1" text-anchor="middle" fill="currentColor" stroke="none">F₂</text><text x="186.7" y="16.6" text-anchor="middle" fill="currentColor" stroke="none">G₁</text><text x="186.7" y="221.4" text-anchor="middle" fill="currentColor" stroke="none">G₂</text><text x="182" y="108" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">vτ</text></svg>
caption: Every point of F₁F₂ sends out a wavelet of radius vτ. The gold surface that touches them all is the next wavefront, a sphere with the same centre O. The dashed backward wave does not exist.
part: 40, 115 | Source O | Centre of both wavefronts.
part: 150, 66 | Wavefront now | F₁F₂, all in one phase.
part: 195, 65 | Next wavefront G₁G₂ | Touches every wavelet in front.
part: 109, 82 | No backward wave | The wavelets are strongest forward and give nothing backward.
```

Why is there no wave going back towards the source? Huygens simply assumed that the wavelets have no strength backwards. The full wave theory, worked out much later, proves it.

```ng-video
id: watch-huygens
title: Huygen's principle of secondary waves | Wave optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=4JjhiyXcPl8
channel: Khan Academy India - English
note: Then draw a plane wavefront, five secondary wavelets on it and the new wavefront as their common tangent.
```

```ng-fill
id: wavefront-shapes
title: Which wavefront?
cols: Source of light | Shape of the wavefront
row: A point source close by | [[spherical]]
row: A distant star or the Sun | [[plane]]
row: A narrow slit lit from behind | [[cylindrical]]
row: A point source at the focus of a convex lens, after the lens | [[plane]]
row: Angle between a ray and its wavefront | [[90°]]
```

**In one breath:** A wavefront joins points in the same phase, with rays perpendicular to it; by Huygens' principle every point on it sends out wavelets, and their forward envelope is the next wavefront.

## Refraction by Huygens' construction

*NCERT 10.3.1 · Figure 10.4 · Equations 10.1 to 10.6*

Let a plane wavefront AB meet the boundary between two media at an angle $i$, with speed $v_1$ in the first medium and $v_2$ in the second.

```ng-figure
id: ch10-huygens
title: Huygens construction for refraction
svg:
<svg viewBox="0 0 380 200" role="img" aria-label="Huygens construction for refraction of a plane wavefront" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" d="M10,110L10,195L370,195L370,110Z" stroke="none" fill-opacity="0.07"/><path d="M10,110L370,110" stroke-width="1.6"/><path class="u" d="M100,110L180,30" stroke-width="2"/><path class="u" d="M260,110L135.5,176.5" stroke-width="2"/><path d="M50,60L100,110L135.5,176.5" stroke-width="1.3"/><path d="M50,60L100,110" stroke-width="0.01"/><path d="M77.1,87.1L72.5,85.3L75.3,82.5Z" fill="currentColor" stroke="none"/><path d="M100,110L135.5,176.5" stroke-width="0.01"/><path d="M119.2,145.9L115.2,142.8L118.8,140.9Z" fill="currentColor" stroke="none"/><path d="M150,0L180,30L260,110L278.9,145.3" stroke-width="1.3"/><path d="M150,0L180,30" stroke-width="0.01"/><path d="M167.1,17.1L162.5,15.3L165.3,12.5Z" fill="currentColor" stroke="none"/><path d="M260,110L278.9,145.3" stroke-width="0.01"/><path d="M270.8,130.3L266.9,127.2L270.5,125.3Z" fill="currentColor" stroke="none"/><path d="M175.4,110 A75.4,75.4 0 0 1 77.4,181.9" stroke-dasharray="4 3"/><path d="M100,65L100,190" stroke-width="0.8" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="186" y="30" text-anchor="start">B</text><text x="94" y="106" text-anchor="end">A</text><text x="266" y="106" text-anchor="start">C</text><text x="127" y="196" text-anchor="end">E</text><text x="86" y="84" font-style="italic">i</text><text x="110" y="150" font-style="italic">r</text><text x="225" y="62" font-style="italic">v₁τ</text><text x="80" y="160" font-style="italic">v₂τ</text><text x="360" y="100" text-anchor="end" font-size="12.5">rarer (v₁)</text><text x="360" y="186" text-anchor="end" font-size="12.5">denser (v₂)</text></g></svg>
caption: While B travels v₁τ to C, the wavelet from A grows to radius v₂τ in the denser medium. The refracted wavefront CE is the tangent from C to that wavelet; triangles ABC and AEC give sin i / sin r = v₁/v₂.
part: 140, 70 | Incident wavefront AB | A touches the surface first.
part: 240, 90 | BC = v₁τ | How far B still has to travel.
part: 127, 161 | AE = v₂τ | How far the wavelet from A grows in the same time.
part: 198, 143 | Refracted wavefront CE | Tangent from C; sin i/sin r = v₁/v₂.
```

Point A touches the surface first. In the time $\tau$ that the edge B takes to travel $BC=v_1\tau$ to the surface, the wavelet from A spreads into the second medium to a radius $AE=v_2\tau$. The refracted wavefront CE is the tangent drawn from C to this wavelet.

In triangle ABC:

$$\sin i=\frac{BC}{AC}=\frac{v_1\tau}{AC}$$

In triangle AEC:

$$\sin r=\frac{AE}{AC}=\frac{v_2\tau}{AC}$$

Divide one by the other:

:::formula Snell's law from wave theory
$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}=n_{21}$, and since $n=\dfrac cv$: $n_1\sin i=n_2\sin r$
:::

This is [[Snell's law|snells-law]], with $n_{21}=n_2/n_1$.

:::skeleton Answer skeleton: Snell's law using Huygens (3 marks)
Diagram: incident wavefront AB, surface AC, wavelet of radius $v_2\tau$ about A, refracted wavefront CE, angles $i$ and $r$ marked [1]

$BC=v_1\tau$, $AE=v_2\tau$; $\sin i=\dfrac{v_1\tau}{AC}$, $\sin r=\dfrac{v_2\tau}{AC}$ [1]

**$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}=n_{21}$** (Snell's law) [1]
:::

```ng-steps
id: huygens-refraction-steps
title: Huygens' construction for refraction, step by step
step: A plane wavefront AB meets the surface; end A touches it first.
step: In time $\tau$, end B travels $BC=v_1\tau$ in the first medium to reach the surface at C.
step: In the same time, the wavelet from A spreads into the second medium to radius $AE=v_2\tau$.
step: Draw the tangent from C to this wavelet: CE is the refracted wavefront.
step: Triangles ABC and AEC give $\sin i=\dfrac{v_1\tau}{AC}$ and $\sin r=\dfrac{v_2\tau}{AC}$, so $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}=n_{21}$.
```

```ng-video
id: watch-snell-huygens
title: Snell's laws proof using Huygen's principle | Wave optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=1GcW9jWj4FM
channel: Khan Academy India - English
note: Then close the video and draw the figure: AB, the surface, the wavelet from A, the tangent from C. Mark i and r.
```

```ng-derive
id: derive-snell-huygens
title: Verify Snell's law with Huygens' principle
prompt: Use Huygens' principle to verify Snell's law of refraction for a plane wavefront passing from a rarer to a denser medium. Draw the diagram.
time: 6
check: Diagram: AB, surface AC, wavelet of radius $v_2\tau$ about A, tangent CE; $i$ and $r$ marked | 1
check: $BC=v_1\tau=AC\sin i$; $AE=v_2\tau=AC\sin r$ | 1
check: $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}=n_{21}$, and $v_2<v_1$ in the denser medium | 1
```

```ng-draw
id: draw-huygens
title: Draw the Huygens construction for refraction
svg: ref: notes#ch10-huygens
time: 4
```

```ng-explain
id: why-tangent
prompt: In three lines, say why the refracted wavefront must be the tangent from C to the wavelet of A.
lines: 3
answer: When B reaches C, the wave from C has only just started, so the new wavefront passes through C itself. The wave from A has reached a distance v₂τ. Points between A and C have smaller wavelets, and one line through C touches them all: the common tangent CE.
```

**In one breath:** While B travels $v_1\tau$ to the surface, the wavelet from A grows to $v_2\tau$; the tangent from C is the refracted wavefront, and two triangles give $\sin i/\sin r=v_1/v_2$.

## What changes in the second medium, and what does not

*NCERT 10.1, 10.3.1 · Equation 10.7 · Example 10.1 · Exercises Q10.1, Q10.3*

The construction carries a bonus. If the ray bends towards the normal, $r<i$, so $v_2<v_1$: light is **slower** in the denser medium. Newton's [[corpuscular model|corpuscular-theory]], which pictured light as a stream of tiny particles, needed it to be faster. Foucault settled it in 1850 by timing light in water: it is slower.

The [[frequency]] stays the same. The atoms of the second medium are driven by the arriving wave, so they vibrate, and send out light, at the wave's own frequency. With $v=\nu\lambda$ and $\nu$ fixed, the [[wavelength]] must shrink with the speed:

:::formula Speed and wavelength in a medium
$v=\dfrac cn$, $\quad\lambda'=\dfrac\lambda n$, $\quad\nu$ unchanged
:::

Less speed does not mean less energy. The energy a wave carries depends on its [[amplitude]], not on how fast it moves. (In the [[photon]] picture of Ch 11, the [[intensity]] of one colour depends on how many photons cross each square metre every second.)

```ng-fill
id: what-changes
title: Light of 600 nm goes from air into glass, n = 1.5
cols: Quantity | In glass | Why
row: Frequency | [[$5\times10^{14}$ Hz, the same]] | set by the source
row: Speed | [[$2\times10^8$ m/s]] | $c/n$
row: Wavelength | [[400 nm]] | λ/n
row: Reflected light in air | [[600 nm, same speed]] | it never left the air
row: Slower in glass: red or violet? | [[violet]] | n is larger for violet
```

```ng-numerical
id: wavelength-in-glass
title: What changes when light enters a medium
question: Yellow light of wavelength 589 nm in air enters a medium of refractive index {{n}}. Find its wavelength in the medium. (Its frequency stays the same.)
var: n | 1.3 | 1.7 | 0.05
answer: 589/n
unit: nm
dp: 0
step: $\nu$ is fixed by the source, and $v=c/n$, so $\lambda'=\dfrac{v}{\nu}=\dfrac{\lambda}{n}$
step: $\lambda'=\dfrac{589}{ {{n}} }=$ **{{589/n:0}} nm**
```

<aside class="side-note"><b>Side note:</b> The eye is a stack of media: light slows from air into the cornea ($n\approx1.38$), the watery aqueous humour ($1.34$) and the lens ($1.41$). Most of the bending happens at the air–cornea surface, where the change in speed is largest; that is why the cornea, not the lens, does about two-thirds of the eye's focusing, and why swimmers see blurred under water.</aside>

**In one breath:** In a denser medium light slows and its wavelength shrinks, both by the factor $n$; the frequency stays, and slower light has not lost energy.

## Into a rarer medium: where the tangent runs out

*NCERT 10.3.2 · Figure 10.5 · Equation 10.8*

Now let the wave go from a denser to a rarer medium, so $v_2>v_1$. Nothing in the construction changes, except that the wavelet from A now grows **faster** than B moves. The refracted ray bends away from the normal.

```ng-figure
id: ch10-rarer
title: Huygens: denser to rarer
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="Huygens construction for a plane wave going from a denser to a rarer medium: the refracted wavefront turns away from the normal" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="112" width="328" height="122" class="uf" fill-opacity="0.07" stroke="none"/><path d="M8,112L336,112" stroke-width="1.8"/><path d="M28.4,38.3L52.2,72.3"/><path d="M56.8,78.8L49.4,74.2L55,70.3Z" fill="currentColor" stroke="none"/><path d="M56.2,78L80,112"/><path d="M162.3,15.3L172.4,29.7"/><path d="M177,36.3L169.6,31.7L175.2,27.8Z" fill="currentColor" stroke="none"/><path d="M176.4,35.5L180.7,41.5"/><path d="M180.7,41.5L203.2,73.7"/><path d="M207.8,80.3L200.4,75.7L206,71.8Z" fill="currentColor" stroke="none"/><path d="M207.2,79.5L230,112"/><path d="M80,112L126.8,146.7"/><path d="M133.2,151.5L124.7,149.4L128.8,144Z" fill="currentColor" stroke="none"/><path d="M132.4,150.9L176.7,183.8"/><path d="M176.7,183.8L212.1,210"/><path d="M218.5,214.8L210,212.7L214.1,207.3Z" fill="currentColor" stroke="none"/><path d="M230,112L287.8,154.9"/><path d="M294.2,159.7L285.8,157.6L289.8,152.2Z" fill="currentColor" stroke="none"/><path class="u" d="M80,112L180.7,41.5" stroke-width="2.4"/><path d="M230,112L176.7,183.8" stroke="#E0B400" stroke-width="3"/><path d="M187.3,166.7L186,169.3L184.5,171.9L183,174.4L181.5,176.9L179.9,179.4L178.2,181.8L176.4,184.2L174.7,186.5L172.8,188.8L170.9,191" stroke-dasharray="4 3"/><text x="70" y="130" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="192.7" y="39.5" text-anchor="start" fill="currentColor" stroke="none">B</text><text x="242" y="106" text-anchor="start" fill="currentColor" stroke="none">C</text><text x="177.7" y="204.8" text-anchor="middle" fill="currentColor" stroke="none">E</text><text x="112" y="104" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">i</text><text x="196" y="131" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="222" y="78" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">v₁τ</text><text x="104" y="160" text-anchor="end" fill="currentColor" stroke="none" font-style="italic">v₂τ</text><text x="332" y="26" text-anchor="end" fill="currentColor" stroke="none">denser (v₁)</text><text x="332" y="226" text-anchor="end" fill="currentColor" stroke="none">rarer (v₂)</text></svg>
caption: The wavelet from A outruns B, so the refracted wavefront CE is steeper than AB and the ray bends away from the normal: r > i.
part: 150, 63 | Incident wavefront AB | It makes angle i with the surface.
part: 198, 154 | Refracted wavefront CE | Tangent from C to the wavelet.
part: 137, 153 | AE = v₂τ | Longer than BC, because v₂ > v₁.
```

Tilt the wavefront more and AE grows with BC. At one angle AE becomes as long as AC. Then $\sin r=1$ and the refracted ray skims the surface. This is the **[[critical angle|critical-angle]]**.

:::formula Critical angle from the speeds
$\sin i_c=\dfrac{v_1}{v_2}=\dfrac{n_2}{n_1}\qquad(v_1<v_2)$
:::

```ng-figure
id: ch10-beyond
title: Beyond the critical angle
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="Beyond the critical angle the wavelet from A has already passed C, so no tangent can be drawn from C" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="100" width="328" height="136" class="uf" fill-opacity="0.07" stroke="none"/><path d="M8,100L336,100" stroke-width="1.8"/><path d="M56.9,52L95.7,74.4"/><path d="M102.6,78.4L94,77.3L97.4,71.5Z" fill="currentColor" stroke="none"/><path d="M101.7,77.9L140,100"/><path d="M113,26.7L134.7,39.2"/><path d="M141.6,43.2L133,42.1L136.4,36.3Z" fill="currentColor" stroke="none"/><path d="M140.8,42.7L165,56.7"/><path d="M165,56.7L199.3,76.5"/><path d="M206.2,80.5L197.6,79.5L201,73.6Z" fill="currentColor" stroke="none"/><path d="M205.4,80L240,100"/><path class="u" d="M140,100L165,56.7" stroke-width="2.4"/><path d="M261.2,100L261.1,105.8L260.7,111.5L260,117.3L259.1,122.9L257.8,128.6L256.3,134.2L254.6,139.7L252.6,145.1L250.3,150.4L247.8,155.6L245,160.6L242,165.5L238.8,170.3L235.3,174.9L231.6,179.4L227.7,183.7L223.7,187.7L219.4,191.6L214.9,195.3L210.3,198.8L205.5,202L200.6,205L195.6,207.8L190.4,210.3L185.1,212.6L179.7,214.6L174.2,216.3L168.6,217.8L162.9,219.1L157.3,220L151.5,220.7L145.8,221.1L140,221.2L134.2,221.1L128.5,220.7L122.7,220L117.1,219.1L111.4,217.8L105.8,216.3L100.3,214.6L94.9,212.6L89.6,210.3L84.4,207.8L79.4,205L74.5,202L69.7,198.8L65.1,195.3L60.6,191.6L56.3,187.7L52.3,183.7L48.4,179.4L44.7,174.9L41.2,170.3L38,165.5L35,160.6L32.2,155.6L29.7,150.4L27.4,145.1L25.4,139.7L23.7,134.2L22.2,128.6L20.9,122.9L20,117.3L19.3,111.5L18.9,105.8L18.8,100" stroke="#E0B400" stroke-width="2.6"/><path d="M140,100L196.6,198.1"/><path d="M200.6,205L193.7,199.8L199.6,196.4Z" fill="currentColor" stroke="none"/><circle cx="240" cy="100" r="3.4" fill="currentColor" stroke="none"/><text x="132" y="118" text-anchor="end" fill="currentColor" stroke="none">A</text><text x="169" y="47.7" text-anchor="middle" fill="currentColor" stroke="none">B</text><text x="240" y="128" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="166" y="92" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">i</text><text x="216" y="70" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">v₁τ</text><text x="158" y="166" text-anchor="end" fill="currentColor" stroke="none" font-style="italic">v₂τ</text><text x="332" y="20" text-anchor="end" fill="currentColor" stroke="none">denser (v₁)</text><text x="332" y="229" text-anchor="end" fill="currentColor" stroke="none">rarer (v₂)</text></svg>
caption: For a larger angle, the wavelet from A has already passed C when B arrives there. From a point inside a circle no tangent can be drawn: there is no refracted wavefront.
part: 88, 70 | Incoming ray | i is now more than the critical angle.
part: 240, 100 | C | Lies inside the wavelet of A.
part: 99, 159 | Wavelet from A | Its radius v₂τ is longer than AC.
```

No tangent means no refracted wave. All the light goes back: [[total internal reflection|total-internal-reflection]], seen now with a compass instead of a formula.

```ng-fill
id: critical-from-speeds
title: Is there a refracted ray? Speeds in units of 10⁸ m/s
cols: From → into | sin of critical angle | Ray at 50°
row: 2.0 → 3.0 | [[0.67 (42°)]] | [[totally reflected]]
row: 2.0 → 2.5 | [[0.80 (53°)]] | [[refracted]]
row: 2.4 → 3.0 | [[0.80 (53°)]] | [[refracted]]
row: 3.0 → 2.0 | [[none exists]] | [[always refracted]]
```

**In one breath:** Going into a faster medium the wavelet from A outgrows BC; when it reaches C itself, $\sin i_c=v_1/v_2$, and beyond that no tangent, so no refracted wave, exists.

## Reflection by Huygens' construction

*NCERT 10.3.3 · Figure 10.6*

For a mirror, the wavelet from A grows back into the same medium. The speed is the same, so in the time $\tau$ it grows exactly as far as B travels.

```ng-figure
id: ch10-reflection
title: Huygens: reflection
svg:
<svg viewBox="0 0 344 196" role="img" aria-label="Huygens construction for reflection: incident wavefront AB and reflected wavefront CE with equal wavelet radius and equal BC" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,160L324,160" stroke-width="2.2"/><path d="M30,160L22,169" stroke-width="0.9"/><path d="M44,160L36,169" stroke-width="0.9"/><path d="M58,160L50,169" stroke-width="0.9"/><path d="M72,160L64,169" stroke-width="0.9"/><path d="M86,160L78,169" stroke-width="0.9"/><path d="M100,160L92,169" stroke-width="0.9"/><path d="M114,160L106,169" stroke-width="0.9"/><path d="M128,160L120,169" stroke-width="0.9"/><path d="M142,160L134,169" stroke-width="0.9"/><path d="M156,160L148,169" stroke-width="0.9"/><path d="M170,160L162,169" stroke-width="0.9"/><path d="M184,160L176,169" stroke-width="0.9"/><path d="M198,160L190,169" stroke-width="0.9"/><path d="M212,160L204,169" stroke-width="0.9"/><path d="M226,160L218,169" stroke-width="0.9"/><path d="M240,160L232,169" stroke-width="0.9"/><path d="M254,160L246,169" stroke-width="0.9"/><path d="M268,160L260,169" stroke-width="0.9"/><path d="M282,160L274,169" stroke-width="0.9"/><path d="M296,160L288,169" stroke-width="0.9"/><path d="M310,160L302,169" stroke-width="0.9"/><path d="M324,160L316,169" stroke-width="0.9"/><path d="M33.4,92.6L59.4,123.5"/><path d="M64.5,129.7L56.8,125.7L62,121.4Z" fill="currentColor" stroke="none"/><path d="M63.9,128.9L90,160"/><path d="M141.5,30.7L159.7,52.3"/><path d="M164.8,58.5L157.1,54.5L162.3,50.2Z" fill="currentColor" stroke="none"/><path d="M164.2,57.7L183.9,81.2"/><path d="M183.9,81.2L215.1,118.4"/><path d="M220.3,124.5L212.5,120.6L217.7,116.2Z" fill="currentColor" stroke="none"/><path d="M219.6,123.8L250,160"/><path d="M90,160L114.6,130.7"/><path d="M119.7,124.5L117.2,132.9L112,128.5Z" fill="currentColor" stroke="none"/><path d="M119.1,125.3L156.1,81.2"/><path d="M156.1,81.2L189.5,41.4"/><path d="M194.7,35.3L192.1,43.6L186.9,39.2Z" fill="currentColor" stroke="none"/><path d="M250,160L301.4,98.7"/><path d="M306.6,92.6L304,100.9L298.8,96.5Z" fill="currentColor" stroke="none"/><path class="u" d="M90,160L183.9,81.2" stroke-width="2.4"/><path d="M250,160L156.1,81.2" stroke="#E0B400" stroke-width="3"/><path d="M93.6,57.2L98.6,57.5L103.7,58.1L108.6,58.9L113.6,59.9L118.5,61.2L123.3,62.7L128,64.4L132.7,66.4L137.2,68.6L141.7,71.1L146,73.7L150.1,76.6L154.2,79.6L158,82.9L161.7,86.3L165.3,89.9L168.6,93.7L171.8,97.6L174.7,101.7L177.5,106L180,110.3L182.4,114.8L184.5,119.4L186.4,124.1L188,128.9L189.4,133.7L190.6,138.6" stroke-dasharray="4 3"/><text x="86" y="188" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="252" y="188" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="195.9" y="84.2" text-anchor="start" fill="currentColor" stroke="none">B</text><text x="144.1" y="84.2" text-anchor="end" fill="currentColor" stroke="none">E</text><text x="126" y="152" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">i</text><text x="213" y="152" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text></svg>
caption: Both waves stay in one medium, so AE = BC = vτ. The two right-angled triangles share AC and are congruent: i = r.
part: 150, 115 | Incident wavefront AB | Makes angle i with the mirror.
part: 200, 122 | Reflected wavefront CE | Tangent from C to the wavelet of A.
part: 90, 160 | A | Its wavelet starts first.
part: 250, 160 | C | B arrives here after time τ.
```

Compare triangles ABC and AEC:

- $AE=BC=v\tau$
- $AC$ is common
- the angles at B and E are 90° (a ray is perpendicular to its wavefront)

So the triangles are [[congruent]] and $\angle BAC=\angle ECA$, that is $i=r$. The full answer is written out in **Sheets**.

```ng-video
id: watch-reflection-huygens
title: Reflection laws proof using Huygen's principle | Class 12 | Wave optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=N3levs4TzTA
channel: Khan Academy India - English
note: Then write the three equal things (AE = BC, common AC, right angles) from memory and finish the proof.
```

```ng-fill
id: refraction-or-reflection
title: Two constructions, side by side
cols: In the figure | Refraction | Reflection
row: BC is | $v_1\tau$ | [[$v\tau$]]
row: AE is | [[$v_2\tau$]] | [[$v\tau$]]
row: The triangles are | not congruent | [[congruent]]
row: Result | [[$\sin i/\sin r=v_1/v_2$]] | [[$i=r$]]
```

**In one breath:** In reflection the wavelet grows as far as B travels, $AE=BC=v\tau$; the triangles are congruent, so $i=r$.

## Prisms, lenses and mirrors: the part that arrives late

*NCERT 10.3.3 · Figure 10.7 · Exercise Q10.2(b)*

Think of a wavefront as a row of runners holding a rope. Those who must cross more glass fall behind, and the rope bends.

```ng-figure
id: ch10-devices
title: What a prism, a lens and a mirror do to a plane wavefront
svg:
<svg viewBox="0 0 344 334" role="img" aria-label="Plane wavefronts tilted by a prism, turned into converging spheres by a convex lens and by a concave mirror" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M24,18L24,100" stroke-width="1.6"/><path class="u" d="M46,18L46,100" stroke-width="1.6"/><path class="u" d="M68,18L68,100" stroke-width="1.6"/><path class="u" d="M90,18L90,100" stroke-width="1.6"/><path d="M128,104L176,104L152,12Z" class="uf" fill-opacity="0.16"/><path class="u" d="M211.1,35.3L189,112.2" stroke-width="1.6"/><path class="u" d="M234.2,41.9L212.1,118.8" stroke-width="1.6"/><path class="u" d="M257.2,48.6L235.2,125.5" stroke-width="1.6"/><path class="u" d="M280.3,55.2L258.2,132.1" stroke-width="1.6"/><path d="M280,96L310.3,104.7"/><path d="M318,106.9L309.4,108L311.2,101.4Z" fill="currentColor" stroke="none"/><path class="u" d="M24,130L24,214" stroke-width="1.6"/><path class="u" d="M46,130L46,214" stroke-width="1.6"/><path class="u" d="M68,130L68,214" stroke-width="1.6"/><path class="u" d="M90,130L90,214" stroke-width="1.6"/><path class="u" d="M112,130L112,214" stroke-width="1.6"/><path class="uf" d="M152,126L153.7,130L155.2,134L156.5,138L157.7,142L158.8,146L159.7,150L160.5,154L161.1,158L161.5,162L161.8,166L162,170L162,174L161.8,178L161.5,182L161.1,186L160.5,190L159.7,194L158.8,198L157.7,202L156.5,206L155.2,210L153.7,214L152,218L152,218L150.3,214L148.8,210L147.5,206L146.3,202L145.2,198L144.3,194L143.5,190L142.9,186L142.5,182L142.2,178L142,174L142,170L142.2,166L142.5,162L142.9,158L143.5,154L144.3,150L145.2,146L146.3,142L147.5,138L148.8,134L150.3,130L152,126" fill-opacity="0.16"/><path class="u" d="M186.9,205.5L185.7,201.4L184.7,197.3L183.9,193.1L183.2,188.9L182.7,184.7L182.3,180.5L182.1,176.2L182,172L182.1,167.8L182.3,163.5L182.7,159.3L183.2,155.1L183.9,150.9L184.7,146.7L185.7,142.6L186.9,138.5" stroke-width="1.6"/><path class="u" d="M211.8,198.1L210.8,194.5L209.9,190.8L209.2,187.1L208.7,183.3L208.3,179.6L208.1,175.8L208,172L208.1,168.2L208.3,164.4L208.7,160.7L209.2,156.9L209.9,153.2L210.8,149.5L211.8,145.9" stroke-width="1.6"/><path class="u" d="M236.7,190.7L235.9,187.7L235.2,184.6L234.7,181.5L234.3,178.3L234.1,175.2L234,172L234.1,168.8L234.3,165.7L234.7,162.5L235.2,159.4L235.9,156.3L236.7,153.3" stroke-width="1.6"/><path class="u" d="M261.6,183.4L261,180.9L260.5,178.4L260.2,175.8L260,173.3L260,170.7L260.2,168.2L260.5,165.6L261,163.1L261.6,160.6" stroke-width="1.6"/><circle cx="300" cy="172" r="3.4" fill="#E0B400" stroke="none"/><text x="310" y="177" text-anchor="start" fill="currentColor" stroke="none">F</text><path class="u" d="M24,242L24,326" stroke-width="1.6"/><path class="u" d="M46,242L46,326" stroke-width="1.6"/><path class="u" d="M68,242L68,326" stroke-width="1.6"/><path class="u" d="M90,242L90,326" stroke-width="1.6"/><path d="M294.4,238L295.4,242.6L296.4,247.1L297.2,251.7L298,256.2L298.6,260.8L299.1,265.5L299.5,270.1L299.8,274.7L299.9,279.4L300,284L299.9,288.6L299.8,293.3L299.5,297.9L299.1,302.5L298.6,307.2L298,311.8L297.2,316.3L296.4,320.9L295.4,325.4L294.4,330" stroke-width="2.4"/><path class="u" d="M276.9,248.9L278.7,252.8L280.2,256.8L281.6,260.8L282.7,265L283.6,269.1L284.3,273.4L284.7,277.6L285,281.9L285,286.1L284.7,290.4L284.3,294.6L283.6,298.9L282.7,303L281.6,307.2L280.2,311.2L278.7,315.2L276.9,319.1" stroke-width="1.6"/><path class="u" d="M255.3,259.5L256.8,262.8L258.1,266.2L259.1,269.6L259.9,273.2L260.5,276.8L260.9,280.4L261,284L260.9,287.6L260.5,291.2L259.9,294.8L259.1,298.4L258.1,301.8L256.8,305.2L255.3,308.5" stroke-width="1.6"/><path class="u" d="M233.8,270L234.9,272.6L235.8,275.4L236.5,278.2L236.9,281.1L237,284L236.9,286.9L236.5,289.8L235.8,292.6L234.9,295.4L233.8,298" stroke-width="1.6"/><circle cx="205" cy="284" r="3.4" fill="#E0B400" stroke="none"/><text x="197" y="302" text-anchor="end" fill="currentColor" stroke="none">F</text><path d="M102,284L124,284"/><path d="M132,284L124,287.4L124,280.6Z" fill="currentColor" stroke="none"/><path d="M110,60L114,60"/><path d="M122,60L114,63.4L114,56.6Z" fill="currentColor" stroke="none"/><path d="M120,172L128,172"/><path d="M136,172L128,175.4L128,168.6Z" fill="currentColor" stroke="none"/></svg>
caption: Top: the lower part crosses more glass, falls behind, and the wavefront tilts. Middle: the centre crosses most glass and falls behind, so the wavefront closes in on F. Bottom: the edge meets the concave mirror first and turns back first.
part: 152, 86 | Thick base of the prism | Delays the lower part most.
part: 152, 172 | Thick centre of the lens | Delays the middle most.
part: 232, 172 | Converging wavefront | Part of a sphere with centre F.
part: 298, 284 | Pole of the mirror | The centre of the wavefront arrives here last.
```

This gives a new way to see a focus. The ray through the middle of a lens is the shortest, but it spends the most time in glass. The rays near the edge go a longer way round in fast air. **All of them take the same time** from object to image, so they arrive in step and the image is bright. Glass of thickness $t$ holds as many waves as a length $nt$ of air: 3 mm of glass with $n=1.5$ counts as 4.5 mm.

```ng-explain
id: same-time
prompt: In three lines, explain why light through the edge and light through the centre of a convex lens reach the image at the same time.
lines: 3
answer: The path through the centre is shorter, but more of it lies in glass, where light is slower. The path through the edge is longer, but most of it is in air. The lens is shaped so that the two effects balance for every ray, so all the light arrives in phase.
```

**In one breath:** More glass means more delay: a prism tilts a plane wavefront, a convex lens or a concave mirror turns it into a sphere closing in on F, and every ray from object to image takes the same time.

## Coherent sources and interference

*NCERT 10.4 · Figures 10.8 to 10.10 · Equations 10.9, 10.10*

Dip two needles into still water and move them up and down together. Where the ripples overlap, the displacement at each point is the sum of the two (**[[superposition]]**).

```ng-figure
id: ch10-ripples
title: Two sources in step
svg:
<svg viewBox="0 0 344 250" role="img" aria-label="Ripples from two sources in step: gold lines where crest meets crest, dashed lines where crest meets trough" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M56,72L57.3,72L58.5,72.1L59.8,72.3L61,72.5L62.2,72.8L63.4,73.2L64.6,73.6L65.8,74.1L66.9,74.6L68,75.2L69.1,75.9L70.1,76.6L71.1,77.3L72.1,78.2L73,79L73.8,79.9L74.7,80.9L75.4,81.9L76.1,82.9L76.8,84L77.4,85.1L77.9,86.2L78.4,87.4L78.8,88.6L79.2,89.8L79.5,91L79.7,92.2L79.9,93.5L80,94.7L80,96L80,97.3L79.9,98.5L79.7,99.8L79.5,101L79.2,102.2L78.8,103.4L78.4,104.6L77.9,105.8L77.4,106.9L76.8,108L76.1,109.1L75.4,110.1L74.7,111.1L73.8,112.1L73,113L72.1,113.8L71.1,114.7L70.1,115.4L69.1,116.1L68,116.8L66.9,117.4L65.8,117.9L64.6,118.4L63.4,118.8L62.2,119.2L61,119.5L59.8,119.7L58.5,119.9L57.3,120L56,120" stroke-width="0.9"/><path class="u" d="M56,48L58.5,48.1L61,48.3L63.5,48.6L66,49L68.4,49.6L70.8,50.3L73.2,51.2L75.5,52.1L77.8,53.2L80,54.4L82.1,55.7L84.2,57.2L86.2,58.7L88.1,60.3L89.9,62.1L91.7,63.9L93.3,65.8L94.8,67.8L96.3,69.9L97.6,72L98.8,74.2L99.9,76.5L100.8,78.8L101.7,81.2L102.4,83.6L103,86L103.4,88.5L103.7,91L103.9,93.5L104,96L103.9,98.5L103.7,101L103.4,103.5L103,106L102.4,108.4L101.7,110.8L100.8,113.2L99.9,115.5L98.8,117.8L97.6,120L96.3,122.1L94.8,124.2L93.3,126.2L91.7,128.1L89.9,129.9L88.1,131.7L86.2,133.3L84.2,134.8L82.1,136.3L80,137.6L77.8,138.8L75.5,139.9L73.2,140.8L70.8,141.7L68.4,142.4L66,143L63.5,143.4L61,143.7L58.5,143.9L56,144" stroke-width="0.9"/><path class="u" d="M56,24L59.8,24.1L63.5,24.4L67.3,24.9L71,25.6L74.6,26.5L78.2,27.5L81.8,28.8L85.3,30.2L88.7,31.8L92,33.6L95.2,35.6L98.3,37.8L101.3,40L104.2,42.5L106.9,45.1L109.5,47.8L112,50.7L114.2,53.7L116.4,56.8L118.4,60L120.2,63.3L121.8,66.7L123.2,70.2L124.5,73.8L125.5,77.4L126.4,81L127.1,84.7L127.6,88.5L127.9,92.2L128,96L127.9,99.8L127.6,103.5L127.1,107.3L126.4,111L125.5,114.6L124.5,118.2L123.2,121.8L121.8,125.3L120.2,128.7L118.4,132L116.4,135.2L114.2,138.3L112,141.3L109.5,144.2L106.9,146.9L104.2,149.5L101.3,152L98.3,154.2L95.2,156.4L92,158.4L88.7,160.2L85.3,161.8L81.8,163.2L78.2,164.5L74.6,165.5L71,166.4L67.3,167.1L63.5,167.6L59.8,167.9L56,168" stroke-width="0.9"/><path class="u" d="M99.6,10.5L104,12.9L108.3,15.5L112.4,18.3L116.4,21.4L120.2,24.7L123.9,28.1L127.3,31.8L130.6,35.6L133.7,39.6L136.5,43.7L139.1,48L141.5,52.4L143.7,57L145.6,61.6L147.3,66.3L148.7,71.2L149.9,76L150.8,81L151.5,86L151.9,91L152,96L151.9,101L151.5,106L150.8,111L149.9,116L148.7,120.8L147.3,125.7L145.6,130.4L143.7,135L141.5,139.6L139.1,144L136.5,148.3L133.7,152.4L130.6,156.4L127.3,160.2L123.9,163.9L120.2,167.3L116.4,170.6L112.4,173.7L108.3,176.5L104,179.1L99.6,181.5L95,183.7L90.4,185.6L85.7,187.3L80.8,188.7L76,189.9L71,190.8L66,191.5L61,191.9L56,192" stroke-width="0.9"/><path class="u" d="M140.9,11.1L145.2,15.7L149.3,20.5L153.1,25.5L156.6,30.6L159.9,36L162.9,41.5L165.6,47.2L168,53L170.1,58.9L171.9,64.9L173.4,71.1L174.5,77.2L175.3,83.5L175.8,89.7L176,96L175.8,102.3L175.3,108.5L174.5,114.8L173.4,120.9L171.9,127.1L170.1,133.1L168,139L165.6,144.8L162.9,150.5L159.9,156L156.6,161.4L153.1,166.5L149.3,171.5L145.2,176.3L140.9,180.9L136.3,185.2L131.5,189.3L126.5,193.1L121.4,196.6L116,199.9L110.5,202.9L104.8,205.6L99,208L93.1,210.1L87.1,211.9L80.9,213.4L74.8,214.5L68.5,215.3L62.3,215.8L56,216" stroke-width="0.9"/><path class="u" d="M172.5,11.4L176.8,17.6L180.7,24L184.3,30.6L187.6,37.4L190.4,44.4L193,51.5L195.1,58.7L196.9,66.1L198.2,73.5L199.2,80.9L199.8,88.5L200,96L199.8,103.5L199.2,111.1L198.2,118.5L196.9,125.9L195.1,133.3L193,140.5L190.4,147.6L187.6,154.6L184.3,161.4L180.7,168L176.8,174.4L172.5,180.6L167.9,186.6L163,192.4L157.8,197.8L152.4,203L146.6,207.9L140.6,212.5L134.4,216.8L128,220.7L121.4,224.3L114.6,227.6L107.6,230.4L100.5,233L93.3,235.1L85.9,236.9L78.5,238.2L71.1,239.2L63.5,239.8L56,240" stroke-width="0.9"/><path class="u" d="M201.5,12L205.7,19.7L209.5,27.7L212.8,35.8L215.8,44.1L218.3,52.5L220.3,61.1L221.9,69.7L223.1,78.4L223.8,87.2L224,96L223.8,104.8L223.1,113.6L221.9,122.3L220.3,130.9L218.3,139.5L215.8,147.9L212.8,156.2L209.5,164.3L205.7,172.3L201.5,180L196.9,187.5L191.9,194.7L186.6,201.7L180.8,208.4L174.8,214.8L168.4,220.8L161.7,226.6L154.7,231.9L147.5,236.9L140,241.5" stroke-width="0.9"/><path class="u" d="M231.4,17.9L235.2,27.2L238.6,36.7L241.5,46.3L243.8,56.1L245.6,66L246.9,75.9L247.7,86L248,96L247.7,106L246.9,116.1L245.6,126L243.8,135.9L241.5,145.7L238.6,155.3L235.2,164.8L231.4,174.1L227.1,183.2L222.3,192L217,200.6L211.3,208.9L205.2,216.8L198.7,224.5L191.8,231.8L184.5,238.7" stroke-width="0.9"/><path class="u" d="M257.7,18.6L261.4,29.3L264.6,40.1L267.3,51.1L269.3,62.2L270.8,73.4L271.7,84.7L272,96L271.7,107.3L270.8,118.6L269.3,129.8L267.3,140.9L264.6,151.9L261.4,162.7L257.7,173.4L253.3,183.9L248.5,194.1L243.1,204L237.2,213.6L230.7,223L223.9,231.9L216.5,240.5" stroke-width="0.9"/><path class="u" d="M284.3,21.8L287.8,33.9L290.8,46.1L293,58.5L294.7,70.9L295.7,83.4L296,96L295.7,108.6L294.7,121.1L293,133.5L290.8,145.9L287.8,158.1L284.3,170.2L280.1,182L275.3,193.6L269.8,205L263.8,216L257.3,226.7L250.2,237.1" stroke-width="0.9"/><path class="u" d="M56,132L57.3,132L58.5,132.1L59.8,132.3L61,132.5L62.2,132.8L63.4,133.2L64.6,133.6L65.8,134.1L66.9,134.6L68,135.2L69.1,135.9L70.1,136.6L71.1,137.3L72.1,138.2L73,139L73.8,139.9L74.7,140.9L75.4,141.9L76.1,142.9L76.8,144L77.4,145.1L77.9,146.2L78.4,147.4L78.8,148.6L79.2,149.8L79.5,151L79.7,152.2L79.9,153.5L80,154.7L80,156L80,157.3L79.9,158.5L79.7,159.8L79.5,161L79.2,162.2L78.8,163.4L78.4,164.6L77.9,165.8L77.4,166.9L76.8,168L76.1,169.1L75.4,170.1L74.7,171.1L73.8,172.1L73,173L72.1,173.8L71.1,174.7L70.1,175.4L69.1,176.1L68,176.8L66.9,177.4L65.8,177.9L64.6,178.4L63.4,178.8L62.2,179.2L61,179.5L59.8,179.7L58.5,179.9L57.3,180L56,180" stroke-width="0.9"/><path class="u" d="M56,108L58.5,108.1L61,108.3L63.5,108.6L66,109L68.4,109.6L70.8,110.3L73.2,111.2L75.5,112.1L77.8,113.2L80,114.4L82.1,115.7L84.2,117.2L86.2,118.7L88.1,120.3L89.9,122.1L91.7,123.9L93.3,125.8L94.8,127.8L96.3,129.9L97.6,132L98.8,134.2L99.9,136.5L100.8,138.8L101.7,141.2L102.4,143.6L103,146L103.4,148.5L103.7,151L103.9,153.5L104,156L103.9,158.5L103.7,161L103.4,163.5L103,166L102.4,168.4L101.7,170.8L100.8,173.2L99.9,175.5L98.8,177.8L97.6,180L96.3,182.1L94.8,184.2L93.3,186.2L91.7,188.1L89.9,189.9L88.1,191.7L86.2,193.3L84.2,194.8L82.1,196.3L80,197.6L77.8,198.8L75.5,199.9L73.2,200.8L70.8,201.7L68.4,202.4L66,203L63.5,203.4L61,203.7L58.5,203.9L56,204" stroke-width="0.9"/><path class="u" d="M56,84L59.8,84.1L63.5,84.4L67.3,84.9L71,85.6L74.6,86.5L78.2,87.5L81.8,88.8L85.3,90.2L88.7,91.8L92,93.6L95.2,95.6L98.3,97.8L101.3,100L104.2,102.5L106.9,105.1L109.5,107.8L112,110.7L114.2,113.7L116.4,116.8L118.4,120L120.2,123.3L121.8,126.7L123.2,130.2L124.5,133.8L125.5,137.4L126.4,141L127.1,144.7L127.6,148.5L127.9,152.2L128,156L127.9,159.8L127.6,163.5L127.1,167.3L126.4,171L125.5,174.6L124.5,178.2L123.2,181.8L121.8,185.3L120.2,188.7L118.4,192L116.4,195.2L114.2,198.3L112,201.3L109.5,204.2L106.9,206.9L104.2,209.5L101.3,212L98.3,214.2L95.2,216.4L92,218.4L88.7,220.2L85.3,221.8L81.8,223.2L78.2,224.5L74.6,225.5L71,226.4L67.3,227.1L63.5,227.6L59.8,227.9L56,228" stroke-width="0.9"/><path class="u" d="M56,60L61,60.1L66,60.5L71,61.2L76,62.1L80.8,63.3L85.7,64.7L90.4,66.4L95,68.3L99.6,70.5L104,72.9L108.3,75.5L112.4,78.3L116.4,81.4L120.2,84.7L123.9,88.1L127.3,91.8L130.6,95.6L133.7,99.6L136.5,103.7L139.1,108L141.5,112.4L143.7,117L145.6,121.6L147.3,126.3L148.7,131.2L149.9,136L150.8,141L151.5,146L151.9,151L152,156L151.9,161L151.5,166L150.8,171L149.9,176L148.7,180.8L147.3,185.7L145.6,190.4L143.7,195L141.5,199.6L139.1,204L136.5,208.3L133.7,212.4L130.6,216.4L127.3,220.2L123.9,223.9L120.2,227.3L116.4,230.6L112.4,233.7L108.3,236.5L104,239.1L99.6,241.5" stroke-width="0.9"/><path class="u" d="M56,36L62.3,36.2L68.5,36.7L74.8,37.5L80.9,38.6L87.1,40.1L93.1,41.9L99,44L104.8,46.4L110.5,49.1L116,52.1L121.4,55.4L126.5,58.9L131.5,62.7L136.3,66.8L140.9,71.1L145.2,75.7L149.3,80.5L153.1,85.5L156.6,90.6L159.9,96L162.9,101.5L165.6,107.2L168,113L170.1,118.9L171.9,124.9L173.4,131.1L174.5,137.2L175.3,143.5L175.8,149.7L176,156L175.8,162.3L175.3,168.5L174.5,174.8L173.4,180.9L171.9,187.1L170.1,193.1L168,199L165.6,204.8L162.9,210.5L159.9,216L156.6,221.4L153.1,226.5L149.3,231.5L145.2,236.3L140.9,240.9" stroke-width="0.9"/><path class="u" d="M56,12L63.5,12.2L71.1,12.8L78.5,13.8L85.9,15.1L93.3,16.9L100.5,19L107.6,21.6L114.6,24.4L121.4,27.7L128,31.3L134.4,35.2L140.6,39.5L146.6,44.1L152.4,49L157.8,54.2L163,59.6L167.9,65.4L172.5,71.4L176.8,77.6L180.7,84L184.3,90.6L187.6,97.4L190.4,104.4L193,111.5L195.1,118.7L196.9,126.1L198.2,133.5L199.2,140.9L199.8,148.5L200,156L199.8,163.5L199.2,171.1L198.2,178.5L196.9,185.9L195.1,193.3L193,200.5L190.4,207.6L187.6,214.6L184.3,221.4L180.7,228L176.8,234.4L172.5,240.6" stroke-width="0.9"/><path class="u" d="M140,10.5L147.5,15.1L154.7,20.1L161.7,25.4L168.4,31.2L174.8,37.2L180.8,43.6L186.6,50.3L191.9,57.3L196.9,64.5L201.5,72L205.7,79.7L209.5,87.7L212.8,95.8L215.8,104.1L218.3,112.5L220.3,121.1L221.9,129.7L223.1,138.4L223.8,147.2L224,156L223.8,164.8L223.1,173.6L221.9,182.3L220.3,190.9L218.3,199.5L215.8,207.9L212.8,216.2L209.5,224.3L205.7,232.3L201.5,240" stroke-width="0.9"/><path class="u" d="M184.5,13.3L191.8,20.2L198.7,27.5L205.2,35.2L211.3,43.1L217,51.4L222.3,60L227.1,68.8L231.4,77.9L235.2,87.2L238.6,96.7L241.5,106.3L243.8,116.1L245.6,126L246.9,135.9L247.7,146L248,156L247.7,166L246.9,176.1L245.6,186L243.8,195.9L241.5,205.7L238.6,215.3L235.2,224.8L231.4,234.1" stroke-width="0.9"/><path class="u" d="M216.5,11.5L223.9,20.1L230.7,29L237.2,38.4L243.1,48L248.5,57.9L253.3,68.1L257.7,78.6L261.4,89.3L264.6,100.1L267.3,111.1L269.3,122.2L270.8,133.4L271.7,144.7L272,156L271.7,167.3L270.8,178.6L269.3,189.8L267.3,200.9L264.6,211.9L261.4,222.7L257.7,233.4" stroke-width="0.9"/><path class="u" d="M250.2,14.9L257.3,25.3L263.8,36L269.8,47L275.3,58.4L280.1,70L284.3,81.8L287.8,93.9L290.8,106.1L293,118.5L294.7,130.9L295.7,143.4L296,156L295.7,168.6L294.7,181.1L293,193.5L290.8,205.9L287.8,218.1L284.3,230.2" stroke-width="0.9"/><path d="M56,126L300,126" stroke="#E0B400" stroke-width="2.8"/><path d="M56,138L57.4,138L58.8,138.1L60.1,138.1L61.5,138.2L62.9,138.4L64.4,138.5L65.8,138.7L67.3,139L68.8,139.2L70.3,139.5L71.9,139.9L73.5,140.2L75.2,140.6L76.9,141.1L78.6,141.5L80.4,142L82.3,142.6L84.2,143.2L86.2,143.8L88.3,144.5L90.5,145.2L92.7,146L95.1,146.8L97.5,147.7L100,148.7L102.7,149.7L105.5,150.7L108.4,151.8L111.4,153L114.5,154.2L117.9,155.5L121.3,156.9L124.9,158.4L128.7,159.9L132.7,161.6L136.9,163.3L141.3,165.1L145.9,167L150.7,169L155.7,171.1L161,173.4L166.6,175.7L172.4,178.2L178.6,180.8L185,183.6L191.7,186.4L198.8,189.5L206.3,192.7L214.1,196L222.4,199.6L231,203.3L240.1,207.2L249.6,211.3L259.6,215.7L270.2,220.2L281.2,225L292.9,230.1" stroke="#E0B400" stroke-width="2.8"/><path d="M56,114L57.4,114L58.8,113.9L60.1,113.9L61.5,113.8L62.9,113.6L64.4,113.5L65.8,113.3L67.3,113L68.8,112.8L70.3,112.5L71.9,112.1L73.5,111.8L75.2,111.4L76.9,110.9L78.6,110.5L80.4,110L82.3,109.4L84.2,108.8L86.2,108.2L88.3,107.5L90.5,106.8L92.7,106L95.1,105.2L97.5,104.3L100,103.3L102.7,102.3L105.5,101.3L108.4,100.2L111.4,99L114.5,97.8L117.9,96.5L121.3,95.1L124.9,93.6L128.7,92.1L132.7,90.4L136.9,88.7L141.3,86.9L145.9,85L150.7,83L155.7,80.9L161,78.6L166.6,76.3L172.4,73.8L178.6,71.2L185,68.4L191.7,65.6L198.8,62.5L206.3,59.3L214.1,56L222.4,52.4L231,48.7L240.1,44.8L249.6,40.7L259.6,36.3L270.2,31.8L281.2,27L292.9,21.9" stroke="#E0B400" stroke-width="2.8"/><path d="M56,150L56.9,150L57.8,150.1L58.7,150.3L59.6,150.5L60.5,150.8L61.5,151.1L62.4,151.5L63.4,151.9L64.4,152.5L65.4,153.1L66.4,153.7L67.5,154.5L68.5,155.3L69.7,156.1L70.8,157.1L72,158.1L73.2,159.2L74.5,160.4L75.8,161.7L77.2,163L78.6,164.5L80,166L81.6,167.7L83.2,169.5L84.8,171.3L86.6,173.3L88.4,175.4L90.3,177.6L92.3,180L94.3,182.5L96.5,185.1L98.8,187.9L101.1,190.8L103.6,193.9L106.2,197.1L109,200.6L111.8,204.2L114.8,208L118,212.1L121.3,216.3L124.8,220.8L128.4,225.5L132.2,230.4L136.2,235.6L140.4,241.1" stroke="#E0B400" stroke-width="2.8"/><path d="M56,102L56.9,102L57.8,101.9L58.7,101.7L59.6,101.5L60.5,101.2L61.5,100.9L62.4,100.5L63.4,100.1L64.4,99.5L65.4,98.9L66.4,98.3L67.5,97.5L68.5,96.7L69.7,95.9L70.8,94.9L72,93.9L73.2,92.8L74.5,91.6L75.8,90.3L77.2,89L78.6,87.5L80,86L81.6,84.3L83.2,82.5L84.8,80.7L86.6,78.7L88.4,76.6L90.3,74.4L92.3,72L94.3,69.5L96.5,66.9L98.8,64.1L101.1,61.2L103.6,58.1L106.2,54.9L109,51.4L111.8,47.8L114.8,44L118,39.9L121.3,35.7L124.8,31.2L128.4,26.5L132.2,21.6L136.2,16.4L140.4,10.9" stroke="#E0B400" stroke-width="2.8"/><path d="M56,132L57.5,132L58.9,132L60.4,132.1L61.9,132.1L63.4,132.2L65,132.3L66.5,132.4L68.1,132.5L69.7,132.6L71.3,132.8L73,132.9L74.7,133.1L76.5,133.3L78.3,133.5L80.2,133.8L82.1,134L84.1,134.3L86.2,134.6L88.3,134.9L90.5,135.3L92.9,135.6L95.3,136L97.8,136.4L100.4,136.9L103.1,137.3L105.9,137.8L108.9,138.3L112,138.9L115.2,139.5L118.6,140.1L122.1,140.8L125.8,141.5L129.7,142.2L133.8,143L138,143.8L142.5,144.6L147.2,145.6L152.1,146.5L157.2,147.5L162.6,148.6L168.3,149.7L174.2,150.9L180.5,152.1L187,153.4L193.9,154.8L201.1,156.2L208.7,157.7L216.7,159.3L225,161L233.8,162.8L243.1,164.7L252.8,166.6L263,168.7L273.7,170.8L285,173.1L296.8,175.5" stroke-width="1.8" stroke-dasharray="6 5"/><path d="M56,120L57.5,120L58.9,120L60.4,119.9L61.9,119.9L63.4,119.8L65,119.7L66.5,119.6L68.1,119.5L69.7,119.4L71.3,119.2L73,119.1L74.7,118.9L76.5,118.7L78.3,118.5L80.2,118.2L82.1,118L84.1,117.7L86.2,117.4L88.3,117.1L90.5,116.7L92.9,116.4L95.3,116L97.8,115.6L100.4,115.1L103.1,114.7L105.9,114.2L108.9,113.7L112,113.1L115.2,112.5L118.6,111.9L122.1,111.2L125.8,110.5L129.7,109.8L133.8,109L138,108.2L142.5,107.4L147.2,106.4L152.1,105.5L157.2,104.5L162.6,103.4L168.3,102.3L174.2,101.1L180.5,99.9L187,98.6L193.9,97.2L201.1,95.8L208.7,94.3L216.7,92.7L225,91L233.8,89.2L243.1,87.3L252.8,85.4L263,83.3L273.7,81.2L285,78.9L296.8,76.5" stroke-width="1.8" stroke-dasharray="6 5"/><path d="M56,144L57.2,144L58.4,144.1L59.6,144.2L60.8,144.4L62.1,144.6L63.3,144.8L64.6,145.1L65.9,145.5L67.2,145.9L68.5,146.3L69.9,146.8L71.3,147.3L72.7,147.9L74.2,148.6L75.7,149.3L77.3,150.1L78.9,150.9L80.6,151.8L82.4,152.8L84.2,153.8L86.1,154.9L88.1,156L90.1,157.3L92.2,158.6L94.4,160L96.8,161.5L99.2,163L101.7,164.7L104.3,166.5L107.1,168.3L110,170.3L113,172.4L116.2,174.6L119.5,176.9L123,179.4L126.6,181.9L130.4,184.7L134.4,187.5L138.6,190.5L143,193.7L147.7,197.1L152.5,200.6L157.6,204.3L163,208.2L168.6,212.3L174.5,216.7L180.7,221.2L187.2,226L194,231.1L201.2,236.4L208.7,242" stroke-width="1.8" stroke-dasharray="6 5"/><path d="M56,108L57.2,108L58.4,107.9L59.6,107.8L60.8,107.6L62.1,107.4L63.3,107.2L64.6,106.9L65.9,106.5L67.2,106.1L68.5,105.7L69.9,105.2L71.3,104.7L72.7,104.1L74.2,103.4L75.7,102.7L77.3,101.9L78.9,101.1L80.6,100.2L82.4,99.2L84.2,98.2L86.1,97.1L88.1,96L90.1,94.7L92.2,93.4L94.4,92L96.8,90.5L99.2,89L101.7,87.3L104.3,85.5L107.1,83.7L110,81.7L113,79.6L116.2,77.4L119.5,75.1L123,72.6L126.6,70.1L130.4,67.3L134.4,64.5L138.6,61.5L143,58.3L147.7,54.9L152.5,51.4L157.6,47.7L163,43.8L168.6,39.7L174.5,35.3L180.7,30.8L187.2,26L194,20.9L201.2,15.6L208.7,10" stroke-width="1.8" stroke-dasharray="6 5"/><circle cx="56" cy="96" r="4" fill="currentColor" stroke="none"/><circle cx="56" cy="156" r="4" fill="currentColor" stroke="none"/><text x="34" y="100" text-anchor="middle" fill="currentColor" stroke="none">S₁</text><text x="34" y="160" text-anchor="middle" fill="currentColor" stroke="none">S₂</text><text x="308" y="130" text-anchor="start" fill="currentColor" stroke="none">0</text><text x="308" y="179.5" text-anchor="start" fill="currentColor" stroke="none">½λ</text><text x="308" y="234.1" text-anchor="start" fill="currentColor" stroke="none">λ</text><text x="308" y="80.5" text-anchor="start" fill="currentColor" stroke="none">½λ</text><text x="308" y="25.9" text-anchor="start" fill="currentColor" stroke="none">λ</text></svg>
caption: Thin arcs are crests. On the gold lines the two waves arrive in step and add; on the dashed lines crest meets trough and the water is still. The numbers are path differences.
part: 56, 96 | Source S₁ | Moves in step with S₂.
part: 200, 126 | Central line | Equal distances: the waves add.
part: 230, 160 | Still water | One wave is half a wavelength late.
part: 240, 74 | First side line | One wave is a whole wavelength late, and in step again.
```

What decides between the two is the **[[path difference|path-difference]]** $\Delta x$, how much farther one wave has come. It sets the [[phase difference|phase-difference]] $\phi$.

- A whole number of wavelengths late is not late at all: **[[constructive interference|constructive-interference]]**, bright.
- Half a wavelength more puts crest on trough: **[[destructive interference|destructive-interference]]**, dark.

:::formula Conditions for interference
Phase difference $\phi=\dfrac{2\pi}{\lambda}\Delta x$

Constructive (bright): $\Delta x=n\lambda$, $\phi=2n\pi$

Destructive (dark): $\Delta x=\left(n+\tfrac12\right)\lambda$, $\phi=(2n+1)\pi$
:::

The lines stay where they are only if $\phi$ at each point does not change with time. Sources that keep a **constant phase difference** are **[[coherent|coherent-sources]]**.

```ng-fill
id: bright-or-dark
title: Bright or dark?
cols: Path difference | Phase difference | At that point
row: $2\lambda$ | [[$4\pi$]] | [[bright]]
row: $2.5\lambda$ | [[$5\pi$]] | [[dark]]
row: $\lambda/2$ | [[$\pi$]] | [[dark]]
row: $0$ | [[$0$]] | [[bright]]
```

**In one breath:** Waves add: a path difference of $n\lambda$ gives bright, $(n+\frac12)\lambda$ gives dark; the pattern stands still only when the sources are coherent.

## Between bright and dark: the cos² rule

*NCERT 10.4 · Equation 10.11 · Exercise Q10.5*

Most points are neither fully bright nor fully dark. Let the two waves at a point be $y_1=a\cos\omega t$ and $y_2=a\cos(\omega t+\phi)$. Their sum is

$$y=2a\cos\frac\phi2\,\cos\!\left(\omega t+\frac\phi2\right)$$

The new amplitude is $2a\cos(\phi/2)$, and intensity goes as amplitude squared:

:::formula Resultant intensity
Equal waves: $I=4I_0\cos^2\dfrac\phi2$

Unequal waves: $I=I_1+I_2+2\sqrt{I_1I_2}\cos\phi$
:::

```ng-figure
id: ch10-cos2
title: Four easy steps down
svg:
<svg viewBox="0 0 344 210" role="img" aria-label="Intensity against path difference: 4, 3, 2, 1 and 0 times I0 at path differences 0, a sixth, a quarter, a third and a half of a wavelength" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,170L328,170"/><path d="M336,170L328,173.4L328,166.6Z" fill="currentColor" stroke="none"/><path d="M40,170L40,22"/><path d="M40,14L43.4,22L36.6,22Z" fill="currentColor" stroke="none"/><path class="u" d="M40,34L44.7,34.1L49.3,34.4L54,34.8L58.7,35.5L63.3,36.3L68,37.3L72.7,38.5L77.3,39.9L82,41.4L86.7,43.1L91.3,45L96,47L100.7,49.2L105.3,51.5L110,53.9L114.7,56.5L119.3,59.2L124,62L128.7,65L133.3,68L138,71.1L142.7,74.3L147.3,77.6L152,81L156.7,84.4L161.3,87.9L166,91.4L170.7,94.9L175.3,98.4L180,102L184.7,105.6L189.3,109.1L194,112.6L198.7,116.1L203.3,119.6L208,123L212.7,126.4L217.3,129.7L222,132.9L226.7,136L231.3,139L236,142L240.7,144.8L245.3,147.5L250,150.1L254.7,152.5L259.3,154.8L264,157L268.7,159L273.3,160.9L278,162.6L282.7,164.1L287.3,165.5L292,166.7L296.7,167.7L301.3,168.5L306,169.2L310.7,169.6L315.3,169.9L320,170" stroke-width="2.6"/><circle cx="40" cy="34" r="4.6" fill="#E0B400" stroke="none"/><text x="40" y="187" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="34" y="38" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M40,68L133.3,68" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M133.3,68L133.3,170" stroke-width="0.9" stroke-dasharray="4 3"/><circle cx="133.3" cy="68" r="4.6" fill="#E0B400" stroke="none"/><text x="133.3" y="187" text-anchor="middle" fill="currentColor" stroke="none">λ/6</text><text x="34" y="72" text-anchor="end" fill="currentColor" stroke="none">3</text><path d="M40,102L180,102" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M180,102L180,170" stroke-width="0.9" stroke-dasharray="4 3"/><circle cx="180" cy="102" r="4.6" fill="#E0B400" stroke="none"/><text x="180" y="187" text-anchor="middle" fill="currentColor" stroke="none">λ/4</text><text x="34" y="106" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M40,136L226.7,136" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M226.7,136L226.7,170" stroke-width="0.9" stroke-dasharray="4 3"/><circle cx="226.7" cy="136" r="4.6" fill="#E0B400" stroke="none"/><text x="226.7" y="187" text-anchor="middle" fill="currentColor" stroke="none">λ/3</text><text x="34" y="140" text-anchor="end" fill="currentColor" stroke="none">1</text><circle cx="320" cy="170" r="4.6" fill="#E0B400" stroke="none"/><text x="320" y="187" text-anchor="middle" fill="currentColor" stroke="none">λ/2</text><text x="50" y="20" text-anchor="start" fill="currentColor" stroke="none">I ÷ I₀</text><text x="190" y="204" text-anchor="middle" fill="currentColor" stroke="none">path difference</text></svg>
caption: Two equal waves of intensity I₀. At path differences 0, λ/6, λ/4, λ/3 and λ/2 the intensity is 4, 3, 2, 1 and 0 times I₀.
part: 80, 41 | In step | Amplitude doubles, so intensity is four times.
part: 180, 102 | A quarter wavelength late | Half of the maximum.
part: 318, 158 | Half a wavelength late | Dark.
```

Learn the ladder **4, 3, 2, 1, 0** for $0,\ \lambda/6,\ \lambda/4,\ \lambda/3,\ \lambda/2$: board questions use these path differences again and again.

:::tip Half the angle, then square
First turn path into phase, $\phi=2\pi\Delta x/\lambda$. Then halve it. For $\Delta x=\lambda/4$, $\phi=90^\circ$ but the cosine is of $45^\circ$.
:::

```ng-numerical
id: resultant-intensity
title: Intensity where two equal waves meet
question: Two coherent waves, each of intensity $I_0$, meet with a path difference of $\lambda/{{k}}$. Find the resultant intensity as a multiple of $I_0$.
var: k | 3 | 8 | 1
let: phi = 2*pi/k
answer: 4*cos(phi/2)^2
unit: × I₀
dp: 2
step: $\phi=\dfrac{2\pi}{\lambda}\cdot\dfrac{\lambda}{ {{k}} }={{phi:3}}$ rad
step: $I=4I_0\cos^2\dfrac{\phi}{2}=$ **{{4*cos(phi/2)^2:2}} $I_0$**
```

```ng-graph
id: two-beam-intensity
title: When the two waves are not equal
x: phase difference ÷ π | 0 | 4
y: intensity | 0 | 10
curve: two slits together | p + q + 2*sqrt(p*q)*cos(pi*x)
curve: average | p + q
slider: p | $I_1$ | 0 | 2.5 | 0.25 | 2
slider: q | $I_2$ | 0 | 2.5 | 0.25 | 2
preset: equal | p=2, q=2
preset: one is weak | p=2, q=0.25
preset: one slit covered | p=2, q=0
note: Dark is truly dark only when the two are equal. Cover one slit and the fringes vanish. The average is always $I_1+I_2$.
```

```ng-video
id: watch-coherence-examples
title: Worked examples: Coherence and Interference | Wave optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=N9dPM-XEdp8
channel: Khan Academy India - English
note: Pause before each answer and work it out on paper: path difference first, then phase, then intensity.
```

**In one breath:** Add the waves, not the intensities: $I=4I_0\cos^2(\phi/2)$, which falls 4, 3, 2, 1, 0 as the path difference goes from 0 to $\lambda/2$.

## Why two lamps never make fringes

*NCERT 10.4, 10.5 · Figure 10.11 · Equation 10.12*

Two lamps light one wall, and no stripes appear. The light of a lamp comes from billions of atoms, each sending a short burst and then starting again at a random moment. The phase of the light jumps every $10^{-10}$ s or so. Two lamps jump at different moments, so $\phi$ at any point keeps changing, and bright and dark places change over far faster than an eye can follow. We see only the average.

:::formula Incoherent sources
The average of $\cos^2$ is ½, so $I=4I_0\times\tfrac12=2I_0$ everywhere: the intensities simply add.
:::

```ng-figure
id: ch10-lamps
title: Two lamps, or one lamp and two slits
svg:
<svg viewBox="0 0 344 228" role="img" aria-label="Wave trains from two lamps jump in phase at different moments; the waves at two slits lit by one source jump together" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M78,32L80,25L82,20.2L84,19.1L86,22.2L88,28.3L90,35.7L92,41.8L94,44.9L96,43.8L98,39L100,32L102,25L104,20.2L106,19.1L108,22.2L110,28.3L112,35.7L114,41.8L116,44.9L118,43.8L120,39L122,32L124,25L126,20.2L128,19.1L130,22.2L132,28.3L134,35.7L136,41.8L138,44.9L140,19.6L142,19.4L144,23.2L146,29.8L148,37.1L150,42.7L152,45L154,43.1L156,37.7L158,30.5L160,23.8L162,19.6L164,19.4L166,23.2L168,29.8L170,37.1L172,42.7L174,45L176,43.1L178,37.7L180,30.5L182,23.8L184,19.6L186,19.4L188,23.2L190,29.8L192,37.1L194,42.7L196,45L198,43.1L200,37.7L202,30.5L204,23.8L206,19.6L208,19.4L210,23.2L212,29.8L214,37.1L216,42.7L218,45L220,43.1L222,37.7L224,30.5L226,23.8L228,19.6L230,19.4L232,44.4L234,44.6L236,40.8L238,34.2L240,26.9L242,21.3L244,19L246,20.9L248,26.3L250,33.5L252,40.2L254,44.4L256,44.6L258,40.8L260,34.2L262,26.9L264,21.3L266,19L268,20.9L270,26.3L272,33.5L274,40.2L276,44.4L278,44.6L280,40.8L282,34.2L284,26.9L286,21.3L288,19L290,20.9L292,26.3L294,33.5L296,40.2L298,44.4L300,44.6L302,40.8L304,34.2L306,26.9L308,21.3L310,19L312,20.9L314,26.3L316,33.5L318,40.2L320,44.4L322,44.6L324,40.8L326,34.2L328,26.9L330,21.3" stroke-width="1.8"/><path d="M140,12L140,52" stroke="#E0B400" stroke-width="2.2"/><path d="M232,12L232,52" stroke="#E0B400" stroke-width="2.2"/><path class="u" d="M78,70.4L80,69.1L82,71.8L84,77.8L86,85.1L88,91.5L90,94.8L92,94L94,89.5L96,82.6L98,75.4L100,70.4L102,69.1L104,71.8L106,77.8L108,85.1L110,91.5L112,94.8L114,94L116,89.5L118,82.6L120,75.4L122,70.4L124,69.1L126,71.8L128,77.8L130,85.1L132,91.5L134,94.8L136,94L138,89.5L140,82.6L142,75.4L144,70.4L146,69.1L148,71.8L150,77.8L152,85.1L154,91.5L156,94.8L158,94L160,89.5L162,82.6L164,75.4L166,70.4L168,69.1L170,71.8L172,77.8L174,85.1L176,91.5L178,94.8L180,94L182,75.1L184,82.2L186,89.2L188,93.9L190,94.8L192,91.7L194,85.5L196,78.1L198,72L200,69.1L202,70.3L204,75.1L206,82.2L208,89.2L210,93.9L212,94.8L214,91.7L216,85.5L218,78.1L220,72L222,69.1L224,70.3L226,75.1L228,82.2L230,89.2L232,93.9L234,94.8L236,91.7L238,85.5L240,78.1L242,72L244,69.1L246,70.3L248,75.1L250,82.2L252,89.2L254,93.9L256,94.8L258,91.7L260,85.5L262,78.1L264,72L266,69.1L268,70.3L270,75.1L272,82.2L274,89.2L276,93.9L278,94.8L280,91.7L282,85.5L284,94.7L286,94.2L288,89.9L290,83.1L292,75.9L294,70.7L296,69L298,71.5L300,77.3L302,84.6L304,91.1L306,94.7L308,94.2L310,89.9L312,83.1L314,75.9L316,70.7L318,69L320,71.5L322,77.3L324,84.6L326,91.1L328,94.7L330,94.2" stroke-width="1.8"/><path d="M182,62L182,102" stroke="#E0B400" stroke-width="2.2"/><path d="M284,62L284,102" stroke="#E0B400" stroke-width="2.2"/><path class="u" d="M78,150L80,143L82,138.2L84,137.1L86,140.2L88,146.3L90,153.7L92,159.8L94,162.9L96,161.8L98,157L100,150L102,143L104,138.2L106,137.1L108,140.2L110,146.3L112,153.7L114,159.8L116,162.9L118,161.8L120,157L122,150L124,143L126,138.2L128,137.1L130,140.2L132,146.3L134,153.7L136,159.8L138,162.9L140,137.6L142,137.4L144,141.2L146,147.8L148,155.1L150,160.7L152,163L154,161.1L156,155.7L158,148.5L160,141.8L162,137.6L164,137.4L166,141.2L168,147.8L170,155.1L172,160.7L174,163L176,161.1L178,155.7L180,148.5L182,141.8L184,137.6L186,137.4L188,141.2L190,147.8L192,155.1L194,160.7L196,163L198,161.1L200,155.7L202,148.5L204,141.8L206,137.6L208,137.4L210,141.2L212,147.8L214,155.1L216,160.7L218,163L220,161.1L222,155.7L224,148.5L226,141.8L228,137.6L230,137.4L232,162.4L234,162.6L236,158.8L238,152.2L240,144.9L242,139.3L244,137L246,138.9L248,144.3L250,151.5L252,158.2L254,162.4L256,162.6L258,158.8L260,152.2L262,144.9L264,139.3L266,137L268,138.9L270,144.3L272,151.5L274,158.2L276,162.4L278,162.6L280,158.8L282,152.2L284,144.9L286,139.3L288,137L290,138.9L292,144.3L294,151.5L296,158.2L298,162.4L300,162.6L302,158.8L304,152.2L306,144.9L308,139.3L310,137L312,138.9L314,144.3L316,151.5L318,158.2L320,162.4L322,162.6L324,158.8L326,152.2L328,144.9L330,139.3" stroke-width="1.8"/><path d="M140,130L140,170" stroke="#E0B400" stroke-width="2.2"/><path d="M232,130L232,170" stroke="#E0B400" stroke-width="2.2"/><path class="u" d="M78,200L80,193L82,188.2L84,187.1L86,190.2L88,196.3L90,203.7L92,209.8L94,212.9L96,211.8L98,207L100,200L102,193L104,188.2L106,187.1L108,190.2L110,196.3L112,203.7L114,209.8L116,212.9L118,211.8L120,207L122,200L124,193L126,188.2L128,187.1L130,190.2L132,196.3L134,203.7L136,209.8L138,212.9L140,187.6L142,187.4L144,191.2L146,197.8L148,205.1L150,210.7L152,213L154,211.1L156,205.7L158,198.5L160,191.8L162,187.6L164,187.4L166,191.2L168,197.8L170,205.1L172,210.7L174,213L176,211.1L178,205.7L180,198.5L182,191.8L184,187.6L186,187.4L188,191.2L190,197.8L192,205.1L194,210.7L196,213L198,211.1L200,205.7L202,198.5L204,191.8L206,187.6L208,187.4L210,191.2L212,197.8L214,205.1L216,210.7L218,213L220,211.1L222,205.7L224,198.5L226,191.8L228,187.6L230,187.4L232,212.4L234,212.6L236,208.8L238,202.2L240,194.9L242,189.3L244,187L246,188.9L248,194.3L250,201.5L252,208.2L254,212.4L256,212.6L258,208.8L260,202.2L262,194.9L264,189.3L266,187L268,188.9L270,194.3L272,201.5L274,208.2L276,212.4L278,212.6L280,208.8L282,202.2L284,194.9L286,189.3L288,187L290,188.9L292,194.3L294,201.5L296,208.2L298,212.4L300,212.6L302,208.8L304,202.2L306,194.9L308,189.3L310,187L312,188.9L314,194.3L316,201.5L318,208.2L320,212.4L322,212.6L324,208.8L326,202.2L328,194.9L330,189.3" stroke-width="1.8"/><path d="M140,180L140,220" stroke="#E0B400" stroke-width="2.2"/><path d="M232,180L232,220" stroke="#E0B400" stroke-width="2.2"/><text x="8" y="36" text-anchor="start" fill="currentColor" stroke="none">lamp A</text><text x="8" y="86" text-anchor="start" fill="currentColor" stroke="none">lamp B</text><path d="M8,116L336,116" stroke-width="0.8" stroke-dasharray="4 3"/><text x="8" y="154" text-anchor="start" fill="currentColor" stroke="none">slit S₁</text><text x="8" y="204" text-anchor="start" fill="currentColor" stroke="none">slit S₂</text></svg>
caption: Gold marks are sudden jumps of phase. Two lamps jump at different moments. Two slits lit by one source jump together, so the difference between them never changes.
part: 140, 32 | Lamp A jumps | Lamp B does not, so φ changes.
part: 232, 150 | Slit S₁ jumps | At the same moment as S₂.
part: 232, 200 | Slit S₂ jumps | φ stays the same.
```

Young's trick was to take **both** waves from **one** source. The jumps are still there, but they reach both slits together, and the difference between the slits never changes.

For a pattern you can see, the sources should be:

- coherent, and of one wavelength;
- of nearly equal [[amplitude]], so that dark is really dark;
- narrow and close together, so that the fringes are wide enough.

```ng-explain
id: explain-coherent
prompt: In three lines, explain why two separate bulbs cannot produce a steady interference pattern.
lines: 3
answer: Light from each bulb comes from billions of atoms emitting at random, so the phase difference between the two bulbs keeps jumping, within about $10^{-10}$ s. The bright and dark positions shift so fast that the eye sees only uniform brightness. Coherent sources need a constant phase difference.
```

<aside class="side-note"><b>Side note:</b> Eye clinics scan the retina with interference. Optical coherence tomography splits low-coherence infrared light into two beams, one into the eye and one to a mirror; fringes appear only when the two paths match to within a few micrometres, so the machine maps the retina's layers depth by depth, without a cut.</aside>

**In one breath:** Light from two lamps jumps in phase at random, so intensities add to $2I_0$ everywhere; two slits fed by one source jump together and stay coherent.

## Young's double-slit experiment

*NCERT 10.5 · Figure 10.12*

Young passed light from one slit S through two narrow slits S₁ and S₂, a small distance $d$ apart, onto a screen a distance $D$ away. The two slits act as coherent sources, and the screen shows alternate bright and dark bands ([[fringes|fringe-width]]). Sharp fringes need [[monochromatic]] light.

```ng-figure
id: ch10-ydse
title: Young's double slit
svg:
<svg viewBox="0 0 380 210" role="img" aria-label="Young's double-slit set-up" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="30" cy="100" r="2.2" fill="currentColor"/><path d="M90,20L90,88" stroke-width="2.4"/><path d="M90,96L90,104" stroke-width="2.4"/><path d="M90,112L90,180" stroke-width="2.4"/><path class="u" d="M41.2,91.6 A14,14 0 0 1 41.2,108.4" stroke-width="1"/><path class="u" d="M54.0,82.0 A30,30 0 0 1 54.0,118.0" stroke-width="1"/><path class="u" d="M66.80000000000001,72.4 A46,46 0 0 1 66.80000000000001,127.6" stroke-width="1"/><path d="M300,20L300,180" stroke-width="2.4"/><path d="M300,32L312,32L312,40L300,40Z" fill="#E0B400" stroke="none"/><path d="M300,48L312,48L312,56L300,56Z" fill="#E0B400" stroke="none"/><path d="M300,64L312,64L312,72L300,72Z" fill="#E0B400" stroke="none"/><path d="M300,80L312,80L312,88L300,88Z" fill="#E0B400" stroke="none"/><path d="M300,96L312,96L312,104L300,104Z" fill="#E0B400" stroke="none"/><path d="M300,112L312,112L312,120L300,120Z" fill="#E0B400" stroke="none"/><path d="M300,128L312,128L312,136L300,136Z" fill="#E0B400" stroke="none"/><path d="M300,144L312,144L312,152L300,152Z" fill="#E0B400" stroke="none"/><path d="M300,160L312,160L312,168L300,168Z" fill="#E0B400" stroke="none"/><path d="M90,92L300,68" stroke-width="1"/><path d="M90,108L300,68" stroke-width="1"/><path d="M90,100L300,100" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M90,192L300,192"/><path d="M300,192L296.3,193.6L296.3,190.4Z" fill="currentColor" stroke="none"/><path d="M90,192L93.7,190.4L93.7,193.6Z" fill="currentColor" stroke="none"/><path d="M78,92L78,108" stroke-width="0.8"/><path d="M330,92L330,108"/><path d="M330,108L328.8,105.3L331.2,105.3Z" fill="currentColor" stroke="none"/><path d="M330,92L331.2,94.7L328.8,94.7Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="30" y="116">S</text><text x="98" y="90" text-anchor="start" font-size="12.5">S₁</text><text x="98" y="120" text-anchor="start" font-size="12.5">S₂</text><text x="306" y="186" text-anchor="start" font-size="12.5">screen</text><text x="318" y="64" text-anchor="start" font-size="12.5">P</text><text x="195" y="204" font-style="italic">D</text><text x="74" y="104" text-anchor="end" font-style="italic">d</text><text x="345" y="104" font-style="italic" font-weight="bold">β</text></g></svg>
caption: Young's experiment: two narrow slits S₁ and S₂, a distance d apart, lit by the same source, act as coherent sources. Bright and dark fringes of equal width β appear on a screen at distance D.
part: 30, 100 | Source S | One source split into two coherent ones.
part: 90, 146 | Slits S₁ and S₂ | Separation d.
part: 300, 68 | Point P on the screen | Path difference yd/D.
part: 306, 100 | Central bright fringe | Zero path difference; fringe width λD/d.
```

```ng-draw
id: draw-ydse
title: Draw the set-up of Young's double-slit experiment
svg: ref: notes#ch10-ydse
time: 3
```

```ng-video
id: watch-original-double-slit
title: The Original Double Slit Experiment
youtube: https://www.youtube.com/watch?v=Iuv6hY6zsd0
channel: Veritasium
note: Then draw what you would expect on the screen if light were tiny bullets, and beside it what is really seen.
```

Where does the light of the dark fringes go? Into the bright ones. At a bright fringe the intensity is $4I_0$, not $2I_0$; at a dark one it is zero. The average is $2I_0$, exactly what the two slits send. [[Interference]] moves energy about; it neither makes nor destroys it.

```ng-fill
id: young-energy
title: Follow the energy: each slit alone gives I₀
cols: Place on the screen | Intensity
row: Centre of a bright fringe | [[4I₀]]
row: Centre of a dark fringe | [[0]]
row: Average over the pattern | [[2I₀]]
row: Anywhere, one slit covered | [[I₀, no fringes]]
```

**In one breath:** One source feeds two close slits, which act as coherent sources; the screen shows bright fringes of $4I_0$ and dark ones of zero, with the total energy unchanged.

## Where the fringes fall

*NCERT 10.5 · Figure 10.13 · Equations 10.13, 10.14 · Exercise Q10.4*

The screen is very far away compared with $d$, so the two rays to a point P are almost parallel. Drop a perpendicular S₁N on the lower ray. Beyond it both rays have equal lengths left. The extra path is the short piece S₂N.

```ng-figure
id: ch10-path
title: The extra path
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="Two parallel rays from the slits to a far point P; the extra path of the lower ray is d sin theta" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,60L70,84" stroke-width="3"/><path d="M70,100L70,184" stroke-width="3"/><path d="M70,200L70,232" stroke-width="3"/><path d="M70,142L300,142" stroke-width="1" stroke-dasharray="4 3"/><path d="M70,92L238.7,23.8"/><path d="M246.2,20.8L240,27L237.5,20.7Z" fill="currentColor" stroke="none"/><path d="M70,192L275.8,108.8"/><path d="M283.3,105.8L277.1,112L274.6,105.7Z" fill="currentColor" stroke="none"/><path d="M70,142L269.3,61.5" stroke-width="1" stroke-dasharray="4 3"/><path class="u" d="M70,92L104.7,178" stroke-width="2"/><path d="M70,192L104.7,178" stroke="#E0B400" stroke-width="4"/><path d="M129.3,118L130.3,120.6L131.2,123.2L131.9,125.8L132.5,128.5L133.1,131.1L133.5,133.8L133.8,136.5L133.9,139.3L134,142"/><path d="M82.7,123.5L81.2,124.1L79.7,124.6L78.1,125L76.5,125.4L74.9,125.6L73.3,125.8L71.6,126L70,126"/><path d="M102.1,171.5L108.6,168.9L111.2,175.3" stroke-width="1"/><text x="56" y="96" text-anchor="end" fill="currentColor" stroke="none">S₁</text><text x="56" y="196" text-anchor="end" fill="currentColor" stroke="none">S₂</text><text x="146" y="132" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">θ</text><text x="106.7" y="196" text-anchor="start" fill="currentColor" stroke="none">N</text><text x="272" y="18" text-anchor="start" fill="currentColor" stroke="none">to P</text><text x="294" y="164" text-anchor="middle" fill="currentColor" stroke="none">axis</text><text x="120" y="212" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">d sin θ</text><path d="M116,206L92,190" stroke-width="0.8"/><text x="24" y="146" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">d</text><path d="M36,142L36,102"/><path d="M36,94L39.4,102L32.6,102Z" fill="currentColor" stroke="none"/><path d="M36,142L36,182"/><path d="M36,190L32.6,182L39.4,182Z" fill="currentColor" stroke="none"/></svg>
caption: The gold piece S₂N is the path difference: d sin θ. The angle between S₁S₂ and S₁N is also θ.
part: 87, 185 | S₂N = d sin θ | How much farther the lower wave travels.
part: 90, 142 | S₁N | Perpendicular to both rays.
part: 200, 89 | Direction of P | At angle θ from the axis.
```

For a point P at height $y$, $\sin\theta\approx\tan\theta=y/D$, so the path difference is $\dfrac{yd}{D}$. Put it equal to $n\lambda$ for bright and $(n+\frac12)\lambda$ for dark:

:::formula Young's double slit
Fringe width $\beta=\dfrac{\lambda D}{d}$

Bright: $y_n=\dfrac{n\lambda D}{d}$

Dark: $y_n=\left(n+\tfrac12\right)\dfrac{\lambda D}{d}$

Angular fringe width $\theta=\dfrac{\lambda}{d}$
:::

The **fringe width** is the distance from one bright fringe to the next. It is the same everywhere near the centre.

:::skeleton Worked example: find the wavelength
*The slits are 0.40 mm apart and the screen is 1.6 m away. The fourth bright fringe is 8.8 mm from the centre. Find the wavelength.*

$\beta=\dfrac{8.8}{4}=2.2$ mm [½]

$\lambda=\dfrac{\beta d}{D}=\dfrac{2.2\times10^{-3}\times0.40\times10^{-3}}{1.6}$ [1]

**$\lambda=5.5\times10^{-7}$ m = 550 nm** [½]
:::

:::tip YDSE is final expression only
The 2026–27 board syllabus asks for the fringe-width expression, not its derivation. Know $\beta=\lambda D/d$ and how $\beta$ changes when $\lambda$, $D$, $d$ or the medium changes. The derivation is in **Sheets** for those who want it.
:::

:::tip Fourth bright, fourth dark
The 4th bright fringe is at $4\beta$, but the 4th dark fringe is at $3.5\beta$: the first dark one is only half a fringe from the centre.
:::

```ng-video
id: watch-ydse
title: Young's double slit equation | Grade 12 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=9qO1naumCWA
channel: Khan Academy India - English
note: Then derive the path difference $d\,y/D$ on paper and write the fringe width $\beta=\lambda D/d$.
```

```ng-numerical
id: fringe-width
title: Fringe width with fresh numbers
question: In Young's experiment, light of wavelength {{lam}} nm falls on slits {{d}} mm apart; the screen is {{D}} m away. Find the fringe width.
var: lam | 400 | 700 | 50
var: d | 0.2 | 1 | 0.1
var: D | 0.5 | 2 | 0.5
answer: lam*1e-9*D/(d*1e-3)*1000
unit: mm
step: $\beta=\dfrac{\lambda D}{d}=\dfrac{ {{lam}}\times10^{-9}\times{{D}} }{ {{d}}\times10^{-3} }$ m
step: $\beta=$ **{{lam*1e-9*D/(d*1e-3)*1000}} mm**
```

**In one breath:** The path difference is $yd/D$; bright fringes sit at $n\lambda D/d$, dark ones half a step further, all $\beta=\lambda D/d$ apart.

## Changing the experiment, and two colours at once

*NCERT 10.5 · Exercise Q10.6*

Read every "what happens if" from $\beta=\lambda D/d$: longer $\lambda$ or larger $D$, wider fringes; larger $d$, narrower fringes. In a medium of [[refractive index]] $n$ the wavelength becomes $\lambda/n$, so $\beta$ becomes $\beta/n$. With white light the centre is white, because every colour has zero path difference there; the side fringes are coloured.

```ng-graph
id: ydse-pattern
title: Young's fringes: change λ, d and D
x: y on the screen (mm) | -6 | 6
y: I / I₀ | 0 | 4.2
curve: I = 4I₀ cos²(πyd/λD) | 4*cos(pi*x*d*1e3/(lam*D))^2
slider: lam | $\lambda$ (nm) | 400 | 700 | 10 | 600
slider: d | $d$ (mm) | 0.2 | 1 | 0.05 | 0.5
slider: D | $D$ (m) | 0.5 | 2 | 0.1 | 1
note: Fringe width $\beta=\lambda D/d$: 600 nm, 0.5 mm and 1 m give 1.2 mm. Increase $d$ and the fringes crowd together.
```

```ng-mnemonic
id: beta-lambda-d
title: Fringe width in YDSE
trick: **"β = λD/d: λ aur D upar, chhota d neeche"** (λ and D on top, small d below)
meaning: Longer wavelength or farther screen → wider fringes; slits farther apart → narrower fringes.
meaning: In a medium of index $n$: $\beta'=\beta/n$.
prompt: Write the fringe width in YDSE and say how it changes with $\lambda$, $D$ and $d$.
```

Now send in two wavelengths together. Each makes its own fringes, with its own width. They agree at the centre, drift apart, and agree again where a whole number of one equals a whole number of the other:

$$n_1\lambda_1=n_2\lambda_2$$

```ng-figure
id: ch10-coincide
title: When do two colours agree again?
svg:
<svg viewBox="0 0 344 172" role="img" aria-label="Bright fringes of 600 nm and 450 nm light: the third of one falls on the fourth of the other at 9 mm" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M28,60L318,60" stroke-width="0.9"/><rect x="30" y="28" width="12" height="32" rx="2" fill="#E0B400" stroke="none"/><text x="47" y="75" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="120" y="28" width="12" height="32" rx="2" class="uf" fill-opacity="0.55" stroke="none"/><text x="126" y="75" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="210" y="28" width="12" height="32" rx="2" class="uf" fill-opacity="0.55" stroke="none"/><text x="216" y="75" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="300" y="28" width="12" height="32" rx="2" fill="#E0B400" stroke="none"/><text x="317" y="75" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M28,120L318,120" stroke-width="0.9"/><rect x="30" y="88" width="12" height="32" rx="2" fill="#E0B400" stroke="none"/><text x="47" y="135" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="97.5" y="88" width="12" height="32" rx="2" class="uf" fill-opacity="0.55" stroke="none"/><text x="103.5" y="135" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="165" y="88" width="12" height="32" rx="2" class="uf" fill-opacity="0.55" stroke="none"/><text x="171" y="135" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="232.5" y="88" width="12" height="32" rx="2" class="uf" fill-opacity="0.55" stroke="none"/><text x="238.5" y="135" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="300" y="88" width="12" height="32" rx="2" fill="#E0B400" stroke="none"/><text x="317" y="135" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M36,4L36,148" stroke-width="1" stroke-dasharray="4 3"/><path d="M306,4L306,148" stroke-width="1" stroke-dasharray="4 3"/><text x="171" y="20" text-anchor="middle" fill="currentColor" stroke="none">600 nm · β = 3 mm</text><text x="171" y="164" text-anchor="middle" fill="currentColor" stroke="none">450 nm · β = 2.25 mm</text><text x="306" y="164" text-anchor="middle" fill="currentColor" stroke="none">9 mm</text></svg>
caption: Three fringes of 600 nm cover the same distance as four of 450 nm. The slits are 0.3 mm apart and the screen is 1.5 m away.
part: 36, 44 | Centre | Bright for every colour.
part: 306, 44 | 3rd fringe of 600 nm | At 9 mm.
part: 306, 104 | 4th fringe of 450 nm | Also at 9 mm.
```

For 600 nm and 450 nm, $\dfrac{n_1}{n_2}=\dfrac{450}{600}=\dfrac34$. The smallest pair is 3 and 4, and the distance is $3\times3$ mm $=9$ mm. Always reduce the ratio to its lowest terms first.

```ng-fill
id: smallest-orders
title: Smallest orders that coincide
cols: Wavelengths (nm) | n₁ and n₂
row: 600 and 400 | [[2 and 3]]
row: 700 and 500 | [[5 and 7]]
row: 650 and 520 | [[4 and 5]]
row: 600 and 500 | [[5 and 6]]
```

**In one breath:** $\beta$ grows with $\lambda$ and $D$, shrinks with $d$ and in a medium becomes $\beta/n$; two colours coincide where $n_1\lambda_1=n_2\lambda_2$ with the smallest whole numbers.

## Waves spread at every gap

*NCERT 10.6 · Points to Ponder 1, 3*

You can hear someone round a corner but not see them. Both sound and light are waves, and waves bend round edges into the shadow. This is **[[diffraction]]**. How much they bend depends on the size of the gap compared with the wavelength.

```ng-figure
id: ch10-gap
title: A wide gap and a narrow one
svg:
<svg viewBox="0 0 344 238" role="img" aria-label="Waves through a gap five wavelengths wide go nearly straight on; through a gap one wavelength wide they spread in all directions" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M20,14L20,104" stroke-width="1.5"/><path class="u" d="M34,14L34,104" stroke-width="1.5"/><path class="u" d="M48,14L48,104" stroke-width="1.5"/><path class="u" d="M62,14L62,104" stroke-width="1.5"/><path class="u" d="M76,14L76,104" stroke-width="1.5"/><path class="u" d="M90,14L90,104" stroke-width="1.5"/><path class="u" d="M104,14L104,104" stroke-width="1.5"/><path d="M112,6L112,24" stroke-width="4"/><path d="M112,94L112,112" stroke-width="4"/><path class="u" d="M125.9,22.1L126,23L126,24L126,94L126,95L125.9,95.9" stroke-width="1.5"/><path class="u" d="M139.7,20.1L139.9,22L140,24L140,94L139.9,96L139.7,97.9" stroke-width="1.5"/><path class="u" d="M153.6,18.2L153.9,21.1L154,24L154,94L153.9,96.9L153.6,99.8" stroke-width="1.5"/><path class="u" d="M167.5,16.2L167.9,20.1L168,24L168,94L167.9,97.9L167.5,101.8" stroke-width="1.5"/><path class="u" d="M181.3,14.3L181.8,19.1L182,24L182,94L181.8,98.9L181.3,103.7" stroke-width="1.5"/><path class="u" d="M195.2,12.3L195.8,18.1L196,24L196,94L195.8,99.9L195.2,105.7" stroke-width="1.5"/><path class="u" d="M209,10.4L209.8,17.2L210,24L210,94L209.8,100.8L209,107.6" stroke-width="1.5"/><path class="u" d="M222.9,8.4L223.7,16.2L224,24L224,94L223.7,101.8L222.9,109.6" stroke-width="1.5"/><path class="u" d="M236.8,6.5L237.7,15.2L238,24L238,94L237.7,102.8L236.8,111.5" stroke-width="1.5"/><path class="u" d="M250.6,4.5L251.7,14.2L252,24L252,94L251.7,103.8L250.6,113.5" stroke-width="1.5"/><path class="u" d="M20,135L20,225" stroke-width="1.5"/><path class="u" d="M34,135L34,225" stroke-width="1.5"/><path class="u" d="M48,135L48,225" stroke-width="1.5"/><path class="u" d="M62,135L62,225" stroke-width="1.5"/><path class="u" d="M76,135L76,225" stroke-width="1.5"/><path class="u" d="M90,135L90,225" stroke-width="1.5"/><path class="u" d="M104,135L104,225" stroke-width="1.5"/><path d="M112,128L112,173" stroke-width="4"/><path d="M112,187L112,232" stroke-width="4"/><path class="u" d="M114.4,166.2L117.5,167.1L120.4,168.8L122.7,171L124.5,173.7L125.6,176.8L126,180L125.6,183.2L124.5,186.3L122.7,189L120.4,191.2L117.5,192.9L114.4,193.8" stroke-width="1.5"/><path class="u" d="M116.9,152.4L121.1,153.5L125,155.2L128.7,157.5L132,160.4L134.8,163.7L137,167.4L138.7,171.5L139.7,175.7L140,180L139.7,184.3L138.7,188.5L137,192.6L134.8,196.3L132,199.6L128.7,202.5L125,204.8L121.1,206.5L116.9,207.6" stroke-width="1.5"/><path class="u" d="M119.3,138.6L124,139.8L128.6,141.4L133,143.6L137.1,146.3L140.8,149.5L144.2,153L147.1,156.9L149.5,161.2L151.5,165.6L152.9,170.3L153.7,175.1L154,180L153.7,184.9L152.9,189.7L151.5,194.4L149.5,198.8L147.1,203.1L144.2,207L140.8,210.5L137.1,213.7L133,216.4L128.6,218.6L124,220.2L119.3,221.4" stroke-width="1.5"/><path class="u" d="M132.8,128L137.3,130L141.6,132.5L145.7,135.2L149.5,138.4L153,141.8L156.2,145.6L159,149.6L161.5,153.9L163.6,158.4L165.4,163L166.6,167.8L167.5,172.6L167.9,177.5L167.9,182.5L167.5,187.4L166.6,192.2L165.4,197L163.6,201.6L161.5,206.1L159,210.4L156.2,214.4L153,218.2L149.5,221.6L145.7,224.8L141.6,227.5L137.3,230L132.8,232" stroke-width="1.5"/><path class="u" d="M158.9,128L162.4,131.4L165.6,135L168.6,138.9L171.4,142.9L173.8,147.2L176,151.5L177.8,156.1L179.3,160.7L180.5,165.5L181.3,170.3L181.8,175.1L182,180L181.8,184.9L181.3,189.7L180.5,194.5L179.3,199.3L177.8,203.9L176,208.5L173.8,212.8L171.4,217.1L168.6,221.1L165.6,225L162.4,228.6L158.9,232" stroke-width="1.5"/><path class="u" d="M178,128L180.9,131.9L183.5,136L186,140.2L188.2,144.6L190.1,149.1L191.8,153.6L193.2,158.3L194.3,163.1L195.1,167.9L195.7,172.7L196,177.6L196,182.4L195.7,187.3L195.1,192.1L194.3,196.9L193.2,201.7L191.8,206.4L190.1,210.9L188.2,215.4L186,219.8L183.5,224L180.9,228.1L178,232" stroke-width="1.5"/><path class="u" d="M195.1,128L197.5,132.1L199.7,136.3L201.7,140.6L203.6,145L205.1,149.5L206.5,154.1L207.7,158.7L208.6,163.4L209.3,168.1L209.7,172.9L210,177.6L210,182.4L209.7,187.1L209.3,191.9L208.6,196.6L207.7,201.3L206.5,205.9L205.1,210.5L203.6,215L201.7,219.4L199.7,223.7L197.5,227.9L195.1,232" stroke-width="1.5"/><path class="u" d="M211.2,128L213.3,132.2L215.2,136.5L216.9,140.9L218.5,145.3L219.9,149.8L221,154.4L222,159L222.8,163.6L223.4,168.3L223.8,173L224,177.6L224,182.4L223.8,187L223.4,191.7L222.8,196.4L222,201L221,205.6L219.9,210.2L218.5,214.7L216.9,219.1L215.2,223.5L213.3,227.8L211.2,232" stroke-width="1.5"/><path class="u" d="M226.8,128L228.6,132.3L230.3,136.6L231.8,141L233.2,145.5L234.4,150L235.4,154.5L236.3,159.1L236.9,163.7L237.5,168.4L237.8,173L238,177.7L238,182.3L237.8,187L237.5,191.6L236.9,196.3L236.3,200.9L235.4,205.5L234.4,210L233.2,214.5L231.8,219L230.3,223.4L228.6,227.7L226.8,232" stroke-width="1.5"/><path class="u" d="M242,128L243.7,132.5L245.3,137.1L246.7,141.7L247.9,146.4L249,151.1L249.9,155.9L250.7,160.7L251.2,165.5L251.7,170.3L251.9,175.2L252,180L251.9,184.8L251.7,189.7L251.2,194.5L250.7,199.3L249.9,204.1L249,208.9L247.9,213.6L246.7,218.3L245.3,222.9L243.7,227.5L242,232" stroke-width="1.5"/><text x="268" y="56" text-anchor="start" fill="currentColor" stroke="none">gap = 5λ</text><text x="268" y="185" text-anchor="start" fill="currentColor" stroke="none">gap = λ</text></svg>
caption: The same waves, two gaps. Through a wide gap they go nearly straight on. Through a gap one wavelength wide they spread almost everywhere.
part: 180, 59 | Behind a wide gap | Nearly plane, with a little bending at the ends.
part: 180, 180 | Behind a narrow gap | Almost semicircular.
```

Sound of 1 kHz has a wavelength of about 34 cm, close to the width of a doorway, so it spreads. Light has a wavelength of about half a thousandth of a millimetre. Beside a doorway that is nothing, so light seems to travel in straight lines. **[[Geometrical optics|geometrical-optics]]**, the ray diagrams of Ch 9, is what wave optics becomes when $\lambda$ is tiny beside everything else.

<aside class="side-note"><b>Side note:</b> The rainbow colours on a CD come from this. Its tracks are 1.6 µm apart, only about three wavelengths of light, so each colour is sent off in its own direction.</aside>

```ng-numerical
id: spread-of-beam
title: How far does a beam spread?
question: Waves of wavelength {{lam}} cm pass through a gap {{a}} cm wide. The edge of the main beam is where $\sin\theta=\lambda/a$. Find $\sin\theta$.
var: lam | 1 | 4 | 0.5
var: a | 5 | 40 | 5
answer: lam/a
dp: 3
step: $\sin\theta=\dfrac{\lambda}{a}=\dfrac{ {{lam}} }{ {{a}} }=$ **{{lam/a:3}}**
step: Small means a narrow beam. For light through a 1 mm hole it is only about 0.0005.
```

**In one breath:** All waves bend round edges, strongly when the gap is about as wide as the wavelength; light hardly seems to, because its wavelength is so small.

## Diffraction at a single slit

*NCERT 10.6.1 · Figures 10.14, 10.15*

Light through one narrow slit makes a broad bright central band with weaker bands on either side. Huygens' principle explains it. Treat every point of the slit (width $a$) as a source of wavelets, all in step.

- **At the centre** they all arrive in phase: brightest.
- **In a direction where the two edges differ by one whole $\lambda$**, split the slit into two halves. Every point in the upper half has a partner $a/2$ below it whose wavelet is exactly $\lambda/2$ behind. Each pair cancels, so the screen is dark.

```ng-figure
id: ch10-halves
title: Why a whole wavelength gives dark
svg:
<svg viewBox="0 0 344 268" role="img" aria-label="A slit split into two equal halves; in the direction of the first minimum each point in the upper half has a partner half a wavelength behind" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,40L70,66" stroke-width="3.4"/><path d="M70,238L70,262" stroke-width="3.4"/><path d="M70,72L203.4,23.4" stroke-width="2"/><path d="M211,20.7L204.6,26.6L202.3,20.2Z" fill="currentColor" stroke="none"/><path d="M70,152L250.4,86.3" stroke-width="2"/><path d="M257.9,83.6L251.6,89.5L249.3,83.1Z" fill="currentColor" stroke="none"/><path d="M70,232L288,152.7"/><path d="M295.5,149.9L289.2,155.8L286.8,149.5Z" fill="currentColor" stroke="none"/><path d="M70,112L229.7,53.9" stroke-width="1" stroke-dasharray="4 3"/><path d="M237.3,51.1L230.9,57.1L228.6,50.7Z" fill="currentColor" stroke="none"/><path d="M70,192L271.1,118.8" stroke-width="1" stroke-dasharray="4 3"/><path d="M278.6,116.1L272.3,122L269.9,115.6Z" fill="currentColor" stroke="none"/><path class="u" d="M70,72L121.4,213.3" stroke-width="2"/><path d="M70,152L95.7,142.6" stroke="#E0B400" stroke-width="4"/><path d="M70,232L121.4,213.3" stroke="#E0B400" stroke-width="4"/><circle cx="70" cy="72" r="3" fill="currentColor" stroke="none"/><circle cx="70" cy="152" r="3" fill="currentColor" stroke="none"/><circle cx="70" cy="232" r="3" fill="currentColor" stroke="none"/><circle cx="70" cy="112" r="3" fill="currentColor" stroke="none"/><circle cx="70" cy="192" r="3" fill="currentColor" stroke="none"/><text x="56" y="76" text-anchor="end" fill="currentColor" stroke="none">L</text><text x="56" y="156" text-anchor="end" fill="currentColor" stroke="none">M</text><text x="56" y="236" text-anchor="end" fill="currentColor" stroke="none">N</text><text x="112" y="166" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">λ/2</text><text x="134" y="234" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">λ</text><text x="28" y="120" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">a/2</text><text x="28" y="200" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">a/2</text><text x="262" y="40" text-anchor="start" fill="currentColor" stroke="none">to P</text></svg>
caption: Edge to edge the path differs by λ, so L and M differ by λ/2 and cancel. The next point below L cancels the next below M, and so on down the slit.
part: 102, 60 | From the top edge L | Partner of M.
part: 80, 148 | Half a wavelength | M is λ/2 behind L.
part: 92, 224 | A whole wavelength | The bottom edge N is λ behind L.
part: 70, 112 | Any point in the upper half | Its partner is a/2 below.
```

For $2\lambda$, split the slit into four quarters and cancel them in pairs, and so on:

:::formula Single-slit diffraction
Minima (dark): $a\sin\theta=n\lambda$ ($n=\pm1,\pm2,\dots$)

Central maximum: angular width $\dfrac{2\lambda}{a}$; linear width on a screen at distance $D$: $\dfrac{2\lambda D}{a}$
:::

:::tip The rule that looks upside down
In Young's experiment a path difference of $\lambda$ means **bright**. Here $a\sin\theta=\lambda$ means **dark**. It is not a contradiction: Young's $\lambda$ is between two sources, this $\lambda$ is between the two **edges** of a slit full of sources.
:::

A narrower slit gives a **wider** [[central maximum]]: squeeze the light and it spreads.

```ng-numerical
id: central-maximum
title: Width of the central maximum
question: Light of wavelength {{lam}} nm falls on a slit of width {{a}} mm; the screen is {{D}} m away. Find the width of the central maximum.
var: lam | 400 | 700 | 50
var: a | 0.1 | 0.5 | 0.05
var: D | 1 | 3 | 0.5
answer: 2*lam*1e-9*D/(a*1e-3)*1000
unit: mm
step: Width $=\dfrac{2\lambda D}{a}=\dfrac{2\times{{lam}}\times10^{-9}\times{{D}} }{ {{a}}\times10^{-3} }$ m
step: Width $=$ **{{2*lam*1e-9*D/(a*1e-3)*1000}} mm**
```

```ng-graph
id: single-slit-pattern
title: Single-slit pattern: change the slit width
x: y on the screen (mm) | -12 | 12.1
y: I / I₀ | 0 | 1.05
curve: I = I₀(sin u / u)² | (sin(pi*a*x*1000/(lam*D))/(pi*a*x*1000/(lam*D)))^2
slider: a | $a$ (mm) | 0.1 | 0.6 | 0.05 | 0.2
slider: lam | $\lambda$ (nm) | 400 | 700 | 10 | 600
slider: D | $D$ (m) | 1 | 3 | 0.5 | 2
note: The first minima sit at $y=\pm\lambda D/a$; a narrower slit spreads the central maximum. Defaults: 600 nm, 0.2 mm, 2 m give a central maximum 12 mm wide.
```

```ng-video
id: watch-central-maximum
title: Worked example: Size and Intensity of central maximum | Wave Optics | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=LjQKxEcAEOA
channel: Khan Academy India - English
note: Then, on paper, find the width of the central maximum for a 0.2 mm slit, 600 nm light and a screen 2 m away, and say what happens if the slit is halved.
```

<aside class="side-note"><b>Side note:</b> Your pupil is a small round opening, so even a perfect eye spreads a point of light into a tiny disc. With a 3 mm pupil and 550 nm light, $\lambda/a\approx2\times10^{-4}$ rad, under one minute of arc: close to the finest detail healthy eyes resolve. Diffraction sets a limit no lens can beat; only a wider opening, like a bigger telescope mirror, sees finer detail.</aside>

**In one breath:** When the edges of the slit differ by $\lambda$, the two halves cancel in pairs: dark at $a\sin\theta=n\lambda$, with a central maximum $2\lambda D/a$ wide between the first two.

## Why the side bands are weak, and real double slits

*NCERT 10.6.1 · Figure 10.15*

Between two dark places lies a weaker bright band, a [[secondary maximum|secondary-maximum]], at about $a\sin\theta=\left(n+\frac12\right)\lambda$. For the first one, the edges differ by $1\frac12\lambda$. Split the slit into **three** equal parts. Two of them cancel each other. Only one third is left to light the screen, and even its own wavelets are partly out of step, so the band has less than 5 % of the central brightness. The next has one fifth of the slit, and so on.

Real double slits have a width too. Each slit makes its own single-slit pattern, and Young's fringes appear **inside** it.

```ng-figure
id: ch10-envelope
title: Young’s fringes inside the single-slit pattern
svg:
<svg viewBox="0 0 344 178" role="img" aria-label="Double-slit fringes inside the single-slit pattern; the fourth bright fringe on each side is missing" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,150L336,150" stroke-width="1"/><path d="M12,144.8L14,144.6L16,144.4L18,144.3L20,144.2L22,144.2L24,144.2L26,144.2L28,144.3L30,144.4L32,144.6L34,144.8L36,145L38,145.3L40,145.6L42,146L44,146.4L46,146.7L48,147.1L50,147.6L52,148L54,148.4L56,148.7L58,149.1L60,149.4L62,149.6L64,149.8L66,150L68,150L70,150L72,149.8L74,149.5L76,149.2L78,148.6L80,148L82,147.2L84,146.2L86,145.1L88,143.8L90,142.3L92,140.7L94,138.8L96,136.8L98,134.6L100,132.2L102,129.7L104,127L106,124.1L108,121L110,117.8L112,114.4L114,110.9L116,107.3L118,103.6L120,99.7L122,95.8L124,91.9L126,87.9L128,83.8L130,79.8L132,75.7L134,71.7L136,67.8L138,63.9L140,60.1L142,56.4L144,52.9L146,49.5L148,46.3L150,43.2L152,40.4L154,37.7L156,35.4L158,33.2L160,31.3L162,29.7L164,28.4L166,27.4L168,26.6L170,26.2L172,26L174,26.2L176,26.6L178,27.4L180,28.4L182,29.7L184,31.3L186,33.2L188,35.4L190,37.7L192,40.4L194,43.2L196,46.3L198,49.5L200,52.9L202,56.4L204,60.1L206,63.9L208,67.8L210,71.7L212,75.7L214,79.8L216,83.8L218,87.9L220,91.9L222,95.8L224,99.7L226,103.6L228,107.3L230,110.9L232,114.4L234,117.8L236,121L238,124.1L240,127L242,129.7L244,132.2L246,134.6L248,136.8L250,138.8L252,140.7L254,142.3L256,143.8L258,145.1L260,146.2L262,147.2L264,148L266,148.6L268,149.2L270,149.5L272,149.8L274,150L276,150L278,150L280,149.8L282,149.6L284,149.4L286,149.1L288,148.7L290,148.4L292,148L294,147.6L296,147.1L298,146.7L300,146.4L302,146L304,145.6L306,145.3L308,145L310,144.8L312,144.6L314,144.4L316,144.3L318,144.2L320,144.2L322,144.2L324,144.2L326,144.3L328,144.4L330,144.6L332,144.8" stroke-width="1.5" stroke-dasharray="5 4"/><path class="u" d="M12,145.9L13,145.3L14,144.9L15,144.6L16,144.4L17,144.4L18,144.6L19,145L20,145.5L21,146.1L22,146.7L23,147.4L24,148.1L25,148.7L26,149.3L27,149.7L28,149.9L29,150L30,149.9L31,149.7L32,149.3L33,148.8L34,148.3L35,147.8L36,147.2L37,146.7L38,146.3L39,146L40,145.9L41,145.9L42,146L43,146.2L44,146.6L45,147L46,147.4L47,147.9L48,148.4L49,148.8L50,149.2L51,149.5L52,149.7L53,149.9L54,150L55,150L56,150L57,149.9L58,149.9L59,149.8L60,149.8L61,149.8L62,149.8L63,149.8L64,149.9L65,149.9L66,150L67,150L68,150L69,150L70,150L71,149.9L72,149.8L73,149.8L74,149.7L75,149.7L76,149.7L77,149.8L78,149.8L79,149.9L80,150L81,150L82,150L83,149.8L84,149.5L85,149.1L86,148.4L87,147.6L88,146.5L89,145.3L90,144L91,142.6L92,141.2L93,139.9L94,138.8L95,138L96,137.6L97,137.5L98,137.9L99,138.8L100,140.1L101,141.6L102,143.4L103,145.3L104,147.1L105,148.6L106,149.6L107,150L108,149.6L109,148.2L110,145.9L111,142.7L112,138.5L113,133.6L114,128.1L115,122.3L116,116.5L117,111L118,106.2L119,102.4L120,99.7L121,98.6L122,98.9L123,100.9L124,104.4L125,109.3L126,115.2L127,121.8L128,128.6L129,135.3L130,141.2L131,145.9L132,148.9L133,150L134,148.9L135,145.4L136,139.7L137,131.8L138,122.2L139,111.3L140,99.6L141,87.9L142,76.6L143,66.6L144,58.5L145,52.6L146,49.5L147,49.3L148,52.2L149,58L150,66.3L151,76.7L152,88.6L153,101.2L154,113.8L155,125.5L156,135.6L157,143.4L158,148.3L159,150L160,148.3L161,143.2L162,134.9L163,123.9L164,110.8L165,96.3L166,81.3L167,66.7L168,53.3L169,41.9L170,33.2L171,27.8L172,26L173,27.8L174,33.2L175,41.9L176,53.3L177,66.7L178,81.3L179,96.3L180,110.8L181,123.9L182,134.9L183,143.2L184,148.3L185,150L186,148.3L187,143.4L188,135.6L189,125.5L190,113.8L191,101.2L192,88.6L193,76.7L194,66.3L195,58L196,52.2L197,49.3L198,49.5L199,52.6L200,58.5L201,66.6L202,76.6L203,87.9L204,99.6L205,111.3L206,122.2L207,131.8L208,139.7L209,145.4L210,148.9L211,150L212,148.9L213,145.9L214,141.2L215,135.3L216,128.6L217,121.8L218,115.2L219,109.3L220,104.4L221,100.9L222,98.9L223,98.6L224,99.7L225,102.4L226,106.2L227,111L228,116.5L229,122.3L230,128.1L231,133.6L232,138.5L233,142.7L234,145.9L235,148.2L236,149.6L237,150L238,149.6L239,148.6L240,147.1L241,145.3L242,143.4L243,141.6L244,140.1L245,138.8L246,137.9L247,137.5L248,137.6L249,138L250,138.8L251,139.9L252,141.2L253,142.6L254,144L255,145.3L256,146.5L257,147.6L258,148.4L259,149.1L260,149.5L261,149.8L262,150L263,150L264,150L265,149.9L266,149.8L267,149.8L268,149.7L269,149.7L270,149.7L271,149.8L272,149.8L273,149.9L274,150L275,150L276,150L277,150L278,150L279,149.9L280,149.9L281,149.8L282,149.8L283,149.8L284,149.8L285,149.8L286,149.9L287,149.9L288,150L289,150L290,150L291,149.9L292,149.7L293,149.5L294,149.2L295,148.8L296,148.4L297,147.9L298,147.4L299,147L300,146.6L301,146.2L302,146L303,145.9L304,145.9L305,146L306,146.3L307,146.7L308,147.2L309,147.8L310,148.3L311,148.8L312,149.3L313,149.7L314,149.9L315,150L316,149.9L317,149.7L318,149.3L319,148.7L320,148.1L321,147.4L322,146.7L323,146.1L324,145.5L325,145L326,144.6L327,144.4L328,144.4L329,144.6L330,144.9L331,145.3L332,145.9" stroke-width="1.7"/><circle cx="68" cy="150" r="4.6" fill="#E0B400" stroke="none"/><circle cx="276" cy="150" r="4.6" fill="#E0B400" stroke="none"/><text x="68" y="170" text-anchor="middle" fill="currentColor" stroke="none">−4</text><text x="276" y="170" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="172" y="170" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="198" y="170" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="224" y="170" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="250" y="170" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="146" y="170" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="120" y="170" text-anchor="middle" fill="currentColor" stroke="none">−2</text><text x="94" y="170" text-anchor="middle" fill="currentColor" stroke="none">−3</text></svg>
caption: Slits of width a, a distance d = 4a apart. Dashed: the single-slit pattern. The 4th bright fringe falls exactly on its first dark place and is missing.
part: 172, 26 | Central fringe | Brightest.
part: 198, 47 | First bright fringe | A little weaker: the slit pattern is falling.
part: 276, 131 | Missing 4th fringe | Young says bright, the single slit sends no light there.
```

The central maximum is $\dfrac{2\lambda D}{a}$ wide and each fringe takes $\dfrac{\lambda D}{d}$, so it has room for $\dfrac{2d}{a}$ fringe widths. For $d=4a$ that is 8 widths, holding the central fringe and three on each side: 7 bright fringes.

```ng-numerical
id: fringes-in-centre
title: How many fringe widths fit in the central maximum?
question: Two slits, each {{a}} mm wide, are {{d}} mm apart. How many fringe widths of the two-slit pattern fit inside the central maximum of the single-slit pattern?
var: a | 0.02 | 0.1 | 0.02
var: d | 0.2 | 0.6 | 0.1
answer: 2*d/a
dp: 1
step: Central maximum $=\dfrac{2\lambda D}{a}$; fringe width $\beta=\dfrac{\lambda D}{d}$
step: Number $=\dfrac{2d}{a}=\dfrac{2\times{{d}} }{ {{a}} }=$ **{{2*d/a:1}}**. $\lambda$ and $D$ cancel.
```

**In one breath:** A side band is lit by only a third (then a fifth) of the slit, so it is weak; real double-slit fringes sit inside this single-slit pattern, $2d/a$ widths across the centre.

## Interference or diffraction?

*NCERT 10.6.1, 10.6.2 · Figure 10.16*

There is no deep difference: both are the adding up of waves. Feynman remarked that it is a matter of usage. With a few sources we say interference; with very many, diffraction. The two **patterns** do differ, and that is what boards ask.

```ng-figure
id: ch10-patterns
title: Double slit vs single slit pattern
svg:
<svg viewBox="0 0 400 104" role="img" aria-label="Intensity patterns: double slit versus single slit" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,80L190,80" stroke-width="0.8"/><path class="u" d="M20,25L21.4,28.7L22.8,38.8L24.2,52.5L25.7,66.3L27.1,76.3L28.5,80L29.9,76.3L31.3,66.2L32.8,52.5L34.2,38.7L35.6,28.7L37,25L38.4,28.7L39.8,38.7L41.2,52.5L42.7,66.3L44.1,76.3L45.5,80L46.9,76.3L48.3,66.3L49.8,52.5L51.2,38.7L52.6,28.7L54,25L55.4,28.7L56.8,38.8L58.2,52.5L59.7,66.2L61.1,76.3L62.5,80L63.9,76.3L65.3,66.2L66.8,52.5L68.2,38.8L69.6,28.7L71,25L72.4,28.7L73.8,38.8L75.2,52.5L76.7,66.2L78.1,76.3L79.5,80L80.9,76.3L82.3,66.2L83.8,52.5L85.2,38.7L86.6,28.7L88,25L89.4,28.7L90.8,38.7L92.2,52.5L93.7,66.3L95.1,76.3L96.5,80L97.9,76.3L99.3,66.3L100.8,52.5L102.2,38.7L103.6,28.7L105,25L106.4,28.7L107.8,38.7L109.2,52.5L110.7,66.3L112.1,76.3L113.5,80L114.9,76.3L116.3,66.3L117.8,52.5L119.2,38.7L120.6,28.7L122,25L123.4,28.7L124.8,38.7L126.2,52.5L127.7,66.3L129.1,76.3L130.5,80L131.9,76.3L133.3,66.3L134.8,52.5L136.2,38.7L137.6,28.7L139,25L140.4,28.7L141.8,38.7L143.2,52.5L144.7,66.3L146.1,76.3L147.5,80L148.9,76.3L150.3,66.2L151.8,52.5L153.2,38.8L154.6,28.7L156,25L157.4,28.7L158.8,38.8L160.2,52.5L161.7,66.2L163.1,76.3L164.5,80L165.9,76.3L167.3,66.2L168.8,52.5L170.2,38.8L171.6,28.7L173,25L174.4,28.7L175.8,38.8L177.2,52.5L178.7,66.2L180.1,76.3L181.5,80L182.9,76.3L184.3,66.2L185.8,52.5L187.2,38.8L188.6,28.7L190,25" stroke-width="1.8"/><path d="M210,80L380,80" stroke-width="0.8"/><path class="u" d="M210,79.9L211.1,79.9L212.3,79.8L213.4,79.7L214.5,79.6L215.7,79.6L216.8,79.5L217.9,79.5L219.1,79.5L220.2,79.5L221.3,79.6L222.5,79.6L223.6,79.7L224.7,79.8L225.9,79.9L227,79.9L228.1,80L229.3,80L230.4,80L231.5,79.9L232.7,79.8L233.8,79.7L234.9,79.5L236.1,79.4L237.2,79.2L238.3,79.1L239.5,79L240.6,79L241.7,79L242.9,79.1L244,79.2L245.1,79.3L246.3,79.5L247.4,79.7L248.5,79.8L249.7,79.9L250.8,80L251.9,80L253.1,79.9L254.2,79.6L255.3,79.3L256.5,79L257.6,78.6L258.7,78.2L259.9,77.8L261,77.4L262.1,77.2L263.3,77.1L264.4,77.1L265.5,77.3L266.7,77.7L267.8,78.1L268.9,78.7L270.1,79.2L271.2,79.7L272.3,79.9L273.5,80L274.6,79.6L275.7,78.8L276.9,77.5L278,75.5L279.1,72.9L280.3,69.6L281.4,65.7L282.5,61.3L283.7,56.4L284.8,51.2L285.9,45.8L287.1,40.4L288.2,35.2L289.3,30.4L290.5,26.2L291.6,22.7L292.7,20.1L293.9,18.5L295,18L296.1,18.5L297.3,20.1L298.4,22.7L299.5,26.2L300.7,30.4L301.8,35.2L302.9,40.4L304.1,45.8L305.2,51.2L306.3,56.4L307.5,61.3L308.6,65.7L309.7,69.6L310.9,72.9L312,75.5L313.1,77.5L314.3,78.8L315.4,79.6L316.5,80L317.7,79.9L318.8,79.7L319.9,79.2L321.1,78.7L322.2,78.1L323.3,77.7L324.5,77.3L325.6,77.1L326.7,77.1L327.9,77.2L329,77.4L330.1,77.8L331.3,78.2L332.4,78.6L333.5,79L334.7,79.3L335.8,79.6L336.9,79.9L338.1,80L339.2,80L340.3,79.9L341.5,79.8L342.6,79.7L343.7,79.5L344.9,79.3L346,79.2L347.1,79.1L348.3,79L349.4,79L350.5,79L351.7,79.1L352.8,79.2L353.9,79.4L355.1,79.5L356.2,79.7L357.3,79.8L358.5,79.9L359.6,80L360.7,80L361.9,80L363,79.9L364.1,79.9L365.3,79.8L366.4,79.7L367.5,79.6L368.7,79.6L369.8,79.5L370.9,79.5L372.1,79.5L373.2,79.5L374.3,79.6L375.5,79.6L376.6,79.7L377.7,79.8L378.9,79.9L380,79.9" stroke-width="1.8"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="105" y="96" font-size="12.5">double slit: equal fringes</text><text x="295" y="96" font-size="12.5">single slit: wide central max</text></g></svg>
caption: Interference (two slits): many fringes of equal width and equal brightness. Diffraction (one slit): a central maximum twice as wide as the others, with much fainter secondary maxima.
part: 105, 25 | Double-slit fringes | Equal width and equal brightness.
part: 295, 18 | Single-slit central maximum | Twice as wide as the others; width 2λD/a.
```

```ng-compare
id: interference-vs-diffraction
title: Interference vs diffraction
cols: Interference (double slit) | Diffraction (single slit)
row: Cause | superposition of waves from two coherent sources | superposition of wavelets from different parts of one wavefront
row: Fringe width | all equal | central maximum twice the others
row: Intensity | all bright fringes equally bright | falls off rapidly away from the centre
row: Dark places | path difference $(n+\frac12)\lambda$ | $a\sin\theta=n\lambda$ ($n\neq0$)
```

```ng-draw
id: draw-patterns
title: Draw the two intensity graphs
svg: ref: notes#ch10-patterns
time: 3
```

```ng-mnemonic
id: inter-vs-di
title: Interference or diffraction?
trick: **"Inter = do (two) sources ke beech; Di-ffraction = ek (one) slit ka mudna"**
meaning: Interference: waves from **two** coherent sources.
meaning: Diffraction: wavelets from **one** wavefront bending round an edge.
prompt: What is the basic difference between interference and diffraction?
```

**See it yourself.** Hold two pencils side by side with a hair-thin gap between them, close to one eye, and look at a small lamp across a dark room. The lamp spreads into a streak with fine dark lines across it. Close the gap and the streak grows longer. Never do this with the Sun or a laser: both can burn the retina.

<aside class="side-note"><b>Side note:</b> The book ends with polarisation (10.7), which shows that light waves are transverse. It is not in the 2026–27 board syllabus, so it is left out here.</aside>

```ng-explain
id: two-pencils
prompt: In three lines, say what happens to the streak of light when the gap between the pencils is made narrower, and why.
lines: 3
answer: The streak grows longer. The central maximum has an angular width 2λ/a, so a smaller gap a spreads the light more. Less light gets through as well, so the streak is also dimmer.
```

**In one breath:** Both patterns come from waves adding; two slits give equal fringes of equal brightness, one slit gives a central band twice as wide as the rest and quickly fading sides.
