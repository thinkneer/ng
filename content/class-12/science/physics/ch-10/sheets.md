## Derivation sheet: The law of reflection from Huygens' principle

*About 8 lines and one figure · 5 minutes · 2 or 3 marks.*

**To prove:** a plane wavefront is reflected by a plane surface so that $i=r$.

<figure class="fig">
<svg viewBox="0 0 344 196" role="img" aria-label="Huygens construction for reflection: incident wavefront AB and reflected wavefront CE with equal wavelet radius and equal BC" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,160L324,160" stroke-width="2.2"/><path d="M30,160L22,169" stroke-width="0.9"/><path d="M44,160L36,169" stroke-width="0.9"/><path d="M58,160L50,169" stroke-width="0.9"/><path d="M72,160L64,169" stroke-width="0.9"/><path d="M86,160L78,169" stroke-width="0.9"/><path d="M100,160L92,169" stroke-width="0.9"/><path d="M114,160L106,169" stroke-width="0.9"/><path d="M128,160L120,169" stroke-width="0.9"/><path d="M142,160L134,169" stroke-width="0.9"/><path d="M156,160L148,169" stroke-width="0.9"/><path d="M170,160L162,169" stroke-width="0.9"/><path d="M184,160L176,169" stroke-width="0.9"/><path d="M198,160L190,169" stroke-width="0.9"/><path d="M212,160L204,169" stroke-width="0.9"/><path d="M226,160L218,169" stroke-width="0.9"/><path d="M240,160L232,169" stroke-width="0.9"/><path d="M254,160L246,169" stroke-width="0.9"/><path d="M268,160L260,169" stroke-width="0.9"/><path d="M282,160L274,169" stroke-width="0.9"/><path d="M296,160L288,169" stroke-width="0.9"/><path d="M310,160L302,169" stroke-width="0.9"/><path d="M324,160L316,169" stroke-width="0.9"/><path d="M33.4,92.6L59.4,123.5"/><path d="M64.5,129.7L56.8,125.7L62,121.4Z" fill="currentColor" stroke="none"/><path d="M63.9,128.9L90,160"/><path d="M141.5,30.7L159.7,52.3"/><path d="M164.8,58.5L157.1,54.5L162.3,50.2Z" fill="currentColor" stroke="none"/><path d="M164.2,57.7L183.9,81.2"/><path d="M183.9,81.2L215.1,118.4"/><path d="M220.3,124.5L212.5,120.6L217.7,116.2Z" fill="currentColor" stroke="none"/><path d="M219.6,123.8L250,160"/><path d="M90,160L114.6,130.7"/><path d="M119.7,124.5L117.2,132.9L112,128.5Z" fill="currentColor" stroke="none"/><path d="M119.1,125.3L156.1,81.2"/><path d="M156.1,81.2L189.5,41.4"/><path d="M194.7,35.3L192.1,43.6L186.9,39.2Z" fill="currentColor" stroke="none"/><path d="M250,160L301.4,98.7"/><path d="M306.6,92.6L304,100.9L298.8,96.5Z" fill="currentColor" stroke="none"/><path class="u" d="M90,160L183.9,81.2" stroke-width="2.4"/><path d="M250,160L156.1,81.2" stroke="#E0B400" stroke-width="3"/><path d="M93.6,57.2L98.6,57.5L103.7,58.1L108.6,58.9L113.6,59.9L118.5,61.2L123.3,62.7L128,64.4L132.7,66.4L137.2,68.6L141.7,71.1L146,73.7L150.1,76.6L154.2,79.6L158,82.9L161.7,86.3L165.3,89.9L168.6,93.7L171.8,97.6L174.7,101.7L177.5,106L180,110.3L182.4,114.8L184.5,119.4L186.4,124.1L188,128.9L189.4,133.7L190.6,138.6" stroke-dasharray="4 3"/><text x="86" y="188" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="252" y="188" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="195.9" y="84.2" text-anchor="start" fill="currentColor" stroke="none">B</text><text x="144.1" y="84.2" text-anchor="end" fill="currentColor" stroke="none">E</text><text x="126" y="152" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">i</text><text x="213" y="152" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text></svg>
<figcaption>AB: incident wavefront. CE: reflected wavefront. The dashed arc is the wavelet from A.</figcaption>
</figure>

1. A plane wavefront AB meets the mirror at angle $i$. End A touches it first.
2. Let B reach the mirror at C after a time $\tau$. Then
$$BC=v\tau$$
3. In the same time the wavelet from A spreads in the **same medium** to a radius
$$AE=v\tau$$
4. Draw the tangent CE from C to this wavelet. By Huygens' principle CE is the reflected wavefront.
5. In triangles ABC and AEC: $AE=BC=v\tau$; AC is common; $\angle B=\angle E=90^\circ$.
6. The triangles are congruent (RHS), so $\angle BAC=\angle ECA$:
$$\boxed{i=r}$$
7. The incident ray, the reflected ray and the normal all lie in the plane of the figure.

**Marks examiners look for:** the figure with both wavefronts and the wavelet · $AE=BC=v\tau$ · congruent triangles with the reason · $i=r$.

## Derivation sheet: Intensity where two equal waves meet

*About 8 lines · 4 minutes · 2 marks.*

**To prove:** two coherent waves, each of intensity $I_0$, with a phase difference $\phi$ give
$$I=4I_0\cos^2\frac\phi2$$

1. At the point, let
$$y_1=a\cos\omega t$$
$$y_2=a\cos(\omega t+\phi)$$
2. By superposition $y=y_1+y_2$. Use $\cos A+\cos B=2\cos\frac{A-B}2\cos\frac{A+B}2$:
$$y=2a\cos\frac\phi2\cos\!\left(\omega t+\frac\phi2\right)$$
3. This is a wave of the same frequency with amplitude
$$A=2a\cos\frac\phi2$$
4. Intensity is proportional to amplitude squared: $I_0=ka^2$ and $I=kA^2$. So
$$\boxed{I=4I_0\cos^2\frac\phi2}$$
5. **Check:** $\phi=0$ gives $4I_0$, $\phi=\pi$ gives 0, and the average over all $\phi$ is $2I_0$, the energy sent by the two sources.

**Marks examiners look for:** superposition written · the new amplitude · intensity ∝ (amplitude)² · the final formula with half the phase.

## Derivation sheet: Fringe width in Young's experiment

*About 10 lines and one figure · 6 minutes. The 2026–27 syllabus asks only for the final expression; this is for understanding it.*

**To prove:** $\beta=\dfrac{\lambda D}{d}$.

<figure class="fig">
<svg viewBox="0 0 344 240" role="img" aria-label="Two parallel rays from the slits to a far point P; the extra path of the lower ray is d sin theta" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,60L70,84" stroke-width="3"/><path d="M70,100L70,184" stroke-width="3"/><path d="M70,200L70,232" stroke-width="3"/><path d="M70,142L300,142" stroke-width="1" stroke-dasharray="4 3"/><path d="M70,92L238.7,23.8"/><path d="M246.2,20.8L240,27L237.5,20.7Z" fill="currentColor" stroke="none"/><path d="M70,192L275.8,108.8"/><path d="M283.3,105.8L277.1,112L274.6,105.7Z" fill="currentColor" stroke="none"/><path d="M70,142L269.3,61.5" stroke-width="1" stroke-dasharray="4 3"/><path class="u" d="M70,92L104.7,178" stroke-width="2"/><path d="M70,192L104.7,178" stroke="#E0B400" stroke-width="4"/><path d="M129.3,118L130.3,120.6L131.2,123.2L131.9,125.8L132.5,128.5L133.1,131.1L133.5,133.8L133.8,136.5L133.9,139.3L134,142"/><path d="M82.7,123.5L81.2,124.1L79.7,124.6L78.1,125L76.5,125.4L74.9,125.6L73.3,125.8L71.6,126L70,126"/><path d="M102.1,171.5L108.6,168.9L111.2,175.3" stroke-width="1"/><text x="56" y="96" text-anchor="end" fill="currentColor" stroke="none">S₁</text><text x="56" y="196" text-anchor="end" fill="currentColor" stroke="none">S₂</text><text x="146" y="132" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">θ</text><text x="106.7" y="196" text-anchor="start" fill="currentColor" stroke="none">N</text><text x="272" y="18" text-anchor="start" fill="currentColor" stroke="none">to P</text><text x="294" y="164" text-anchor="middle" fill="currentColor" stroke="none">axis</text><text x="120" y="212" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">d sin θ</text><path d="M116,206L92,190" stroke-width="0.8"/><text x="24" y="146" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">d</text><path d="M36,142L36,102"/><path d="M36,94L39.4,102L32.6,102Z" fill="currentColor" stroke="none"/><path d="M36,142L36,182"/><path d="M36,190L32.6,182L39.4,182Z" fill="currentColor" stroke="none"/></svg>
<figcaption>P is so far away that the two rays are almost parallel.</figcaption>
</figure>

1. Drop S₁N perpendicular to the lower ray. The path difference is
$$S_2N=d\sin\theta$$
2. P is at height $y$ on a screen at distance $D$. The angle is small, so
$$\sin\theta\approx\tan\theta=\frac yD$$
$$\Delta x=\frac{yd}{D}$$
3. Bright fringes: $\Delta x=n\lambda$, so
$$y_n=\frac{n\lambda D}{d}$$
4. Dark fringes: $\Delta x=\left(n+\frac12\right)\lambda$, so
$$y_n=\left(n+\tfrac12\right)\frac{\lambda D}{d}$$
5. The gap between neighbours is
$$\boxed{\beta=y_{n+1}-y_n=\frac{\lambda D}{d}}$$

**What was assumed:** $D$ much larger than $d$, and $\theta$ small. Far from the centre the fringes are no longer exactly equal.

## Famous problem: The bright spot that should not be there

In 1818 the French Academy offered a prize for explaining diffraction. Augustin Fresnel, a young road engineer, entered with a wave theory. Siméon Poisson, one of the judges, did not believe in waves. He worked out what the theory said about the shadow of a small round disc and found something absurd: a **bright spot at the very centre of the shadow**, where no ray can go. Surely this killed the theory?

Is Poisson's result right? And if so, why had hardly anyone noticed the spot?

**Try it on paper first:** draw the disc from the side and the centre of its shadow on a screen. Compare the distances from points on the edge of the disc to that centre.

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 344 176" role="img" aria-label="Plane waves meet a round disc; wavelets from every point of its edge travel equal distances to the centre of the shadow" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,18L24,142" class="u"/><path d="M40,18L40,142" class="u"/><path d="M56,18L56,142" class="u"/><path d="M72,18L72,142" class="u"/><path d="M96,48L96,112" stroke-width="5"/><path d="M96,48L300,80M96,112L300,80" stroke-width="1.6"/><path d="M96,80L300,80" stroke-dasharray="4 3" stroke-width="1"/><path d="M304,10L304,150" stroke-width="2.4"/><circle cx="304" cy="80" r="5" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="96" y="136" text-anchor="middle">disc</text><text x="86" y="84" text-anchor="end">R</text><text x="140" y="75" text-anchor="middle" font-style="italic">D</text><text x="314" y="84">spot</text><text x="304" y="168" text-anchor="middle">screen</text></g></svg>
<figcaption>Every point of the round edge is at the same distance from the centre of the shadow.</figcaption>
</figure>

**Why there is a spot.** Light passes the edge of the disc all the way round. By Huygens' principle every point of the edge sends wavelets into the shadow. The centre of the shadow is **equally far from every point of a circle**. So all these wavelets arrive there in step, and add. Anywhere else in the shadow the distances differ, and the wavelets largely cancel.

**Why it is easy to miss.** The edge must be a very good circle. Take a disc of radius $R=2$ mm, a screen at $D=1$ m and light of 600 nm. The path from the edge is
$$\sqrt{D^2+R^2}\approx D+\frac{R^2}{2D}$$
A bump of height $h$ on the edge changes it by about
$$\frac{Rh}{D}$$
For the wavelets to stay in step this must be well below $\lambda/4$:
$$h<\frac{\lambda D}{4R}$$
$$h<\frac{600\times10^{-9}\times1}{4\times2\times10^{-3}}$$
$$\boxed{h<75\ \mu\text{m}}$$
A bump as thick as a hair is enough to spoil it. The light must also come from a very small source, or the spots of its different parts blur together.

**What happened.** François Arago, another of the judges, tried it with a 2 mm metal disc. The spot was there. Fresnel won the prize. The absurd prediction became the best evidence for waves, and the spot is now named after Poisson, or Arago, or both.

**What if?** Suppose the obstacle is a square plate. Its edge points are at different distances from the centre, so there is no single place where all of them agree, and no such bright central point.

</details>
