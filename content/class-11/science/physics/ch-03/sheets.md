# Ch 3 · Motion in a Plane — sheets

## Derivation sheet: Everything about a projectile

*Length: one page · 10 minutes*

**To prove:** the path is a parabola, and $T_f=\dfrac{2v_0\sin\theta}{g}$, $h_m=\dfrac{v_0^2\sin^2\theta}{2g}$, $R=\dfrac{v_0^2\sin2\theta}{g}$.

<figure class="fig">
<svg viewBox="0 0 340 250" role="img" aria-label="A projectile at five moments: the horizontal velocity stays, the vertical one shrinks, vanishes and grows downwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,166L328,166" stroke-width="1.2"/><path d="M34,166L40.5,155.1L47,144.7L53.5,134.9L60,125.7L66.5,117L73,108.9L79.5,101.3L86,94.3L92.5,87.9L99,82L105.5,76.7L112,71.9L118.5,67.7L125,64.1L131.5,61L138,58.5L144.5,56.5L151,55.1L157.5,54.3L164,54L170.5,54.3L177,55.1L183.5,56.5L190,58.5L196.5,61L203,64.1L209.5,67.7L216,71.9L222.5,76.7L229,82L235.5,87.9L242,94.3L248.5,101.3L255,108.9L261.5,117L268,125.7L274.5,134.9L281,144.7L287.5,155.1L294,166" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M34,166L62.6,166" stroke-width="1.8" class="u"/><path d="M68,166L59,170.1L59,161.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M34,166L34,112.8" stroke-width="1.8"/><path d="M34,107.4L38,116.4L29.9,116.4Z" stroke="none" fill="currentColor"/><path d="M34,166L65.3,112.1" stroke-width="2.6" stroke="#E0B400"/><path d="M68,107.4L67,117.2L60,113.2Z" stroke="none" fill="#E0B400"/><circle cx="34" cy="166" r="3.6" fill="currentColor" stroke="none"/><path d="M99,82L127.6,82" stroke-width="1.8" class="u"/><path d="M133,82L124,86L124,78Z" stroke="none" class="uf" fill="currentColor"/><path d="M99,82L99,58.1" stroke-width="1.8"/><path d="M99,52.7L103,61.7L95,61.7Z" stroke="none" fill="currentColor"/><path d="M99,82L128.9,56.2" stroke-width="2.6" stroke="#E0B400"/><path d="M133,52.7L128.8,61.7L123.5,55.5Z" stroke="none" fill="#E0B400"/><circle cx="99" cy="82" r="3.6" fill="currentColor" stroke="none"/><path d="M164,54L192.6,54" stroke-width="1.8" class="u"/><path d="M198,54L189,58L189,50Z" stroke="none" class="uf" fill="currentColor"/><circle cx="164" cy="54" r="3.6" fill="currentColor" stroke="none"/><path d="M229,82L257.6,82" stroke-width="1.8" class="u"/><path d="M263,82L254,86L254,78Z" stroke="none" class="uf" fill="currentColor"/><path d="M229,82L229,105.9" stroke-width="1.8"/><path d="M229,111.3L224.9,102.3L233.1,102.3Z" stroke="none" fill="currentColor"/><path d="M229,82L258.9,107.8" stroke-width="2.6" stroke="#E0B400"/><path d="M263,111.3L253.5,108.5L258.8,102.3Z" stroke="none" fill="#E0B400"/><circle cx="229" cy="82" r="3.6" fill="currentColor" stroke="none"/><path d="M294,166L322.6,166" stroke-width="1.8" class="u"/><path d="M328,166L319,170.1L319,161.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M294,166L294,219.2" stroke-width="1.8"/><path d="M294,224.6L289.9,215.6L298.1,215.6Z" stroke="none" fill="currentColor"/><path d="M294,166L325.3,219.9" stroke-width="2.6" stroke="#E0B400"/><path d="M328,224.6L320,218.8L327,214.8Z" stroke="none" fill="#E0B400"/><circle cx="294" cy="166" r="3.6" fill="currentColor" stroke="none"/><text x="170" y="212" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">range R</text><path d="M140,208L43.4,208" stroke-width="1.2"/><path d="M38,208L47,203.9L47,212.1Z" stroke="none" fill="currentColor"/><path d="M200,208L278.6,208" stroke-width="1.2"/><path d="M284,208L275,212.1L275,203.9Z" stroke="none" fill="currentColor"/><path d="M164,166L164,62" stroke-width="1" stroke-dasharray="2 4"/><text x="172" y="120" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">hₘ</text><text x="206" y="42" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">only vₓ</text>
</svg>
<figcaption>Across: steady. Up and down: constant acceleration −g.</figcaption>
</figure>

1. Split the start velocity: $v_0\cos\theta$ across, $v_0\sin\theta$ up. Acceleration: 0 across, −g up.
2. Place after time t: $x=v_0\cos\theta\;t$ and $y=v_0\sin\theta\;t-\tfrac12gt^2$.
3. From x: $t=\dfrac{x}{v_0\cos\theta}$. Put it into y:

$$\boxed{y=x\tan\theta-\frac{gx^2}{2v_0^2\cos^2\theta}}$$

4. This has the form $y=ax-bx^2$: a parabola.
5. Back on the ground y = 0: $t\,(v_0\sin\theta-\tfrac12gt)=0$. The root t = 0 is the start.

$$\boxed{T_f=\frac{2v_0\sin\theta}{g}}$$

6. At the top $v_y=0$: $0=(v_0\sin\theta)^2-2gh_m$.

$$\boxed{h_m=\frac{v_0^2\sin^2\theta}{2g}}$$

7. Range = speed across × time: $R=v_0\cos\theta\times\dfrac{2v_0\sin\theta}{g}$.

$$\boxed{R=\frac{v_0^2\sin2\theta}{g}}$$

8. The largest sine is 1, at 2θ = 90°: θ = 45°, $R_m=\dfrac{v_0^2}{g}$.

**Marks examiners look for:** both components on the figure · acceleration zero across · the reason for each condition (y = 0, $v_y$ = 0) · “parabola” with its form.

**Test it:** $v_0=20$, θ = 30°, g = 10. T = 2 s, h = 5 m, R = 34.6 m. After 1 s: x = 17.3 m, y = 5 m, the top, half way. It fits.

## Derivation sheet: The acceleration on a circle

*Length: one page · 8 minutes*

**To prove:** at constant speed v on a circle of radius R, the acceleration is $\dfrac{v^2}{R}$, towards the centre.

<figure class="fig">
<svg viewBox="0 0 340 196" role="img" aria-label="Two similar triangles: radii with the displacement, velocities with the change of velocity" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M135.7,142.2A112,112 0 0 0 54.9,42.3" stroke-width="1.2"/><path d="M24,150L125.4,117.1" stroke-width="2.2"/><path d="M130.5,115.4L123.2,122L120.7,114.3Z" stroke="none" fill="currentColor"/><path d="M24,150L80.5,59.6" stroke-width="2.2"/><path d="M83.4,55L82,64.8L75.1,60.5Z" stroke="none" fill="currentColor"/><path d="M130.5,115.4L86.7,59.3" stroke-width="2.4" class="u"/><path d="M83.4,55L92.1,59.6L85.7,64.6Z" stroke="none" class="uf" fill="currentColor"/><circle cx="24" cy="150" r="3" fill="currentColor" stroke="none"/><path d="M48.7,142A26,26 0 0 0 37.8,128" stroke-width="1.2"/><text x="60" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δθ</text><text x="76" y="150" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="42" y="90" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="126" y="84" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Δr</text><text x="16" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="138.5" y="129.4" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><text x="81.4" y="45" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P′</text><path d="M300,160L269.5,66.2" stroke-width="2.2" class="u"/><path d="M267.9,61.1L274.5,68.4L266.8,70.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M300,160L216.4,107.7" stroke-width="2.2" class="u"/><path d="M211.8,104.9L221.6,106.2L217.3,113.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M267.9,61.1L216.1,101.6" stroke-width="3" stroke="#E0B400"/><path d="M211.8,104.9L216.4,96.2L221.4,102.5Z" stroke="none" fill="#E0B400"/><path d="M292,135.3A26,26 0 0 0 278,146.2" stroke-width="1.2"/><text x="276" y="128" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Δθ</text><text x="292" y="100" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="250" y="140" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">v′</text><text x="232" y="74" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Δv</text><text x="80" y="190" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">positions</text><text x="270" y="190" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">velocities</text>
</svg>
<figcaption>Left: two positions. Right: the two velocities from one point.</figcaption>
</figure>

1. From P to P′ in the time Δt the radius turns by Δθ.
2. The velocity is along the tangent, at 90° to the radius. So it turns by the same Δθ.
3. Both triangles have two equal sides with Δθ between them: they are **similar**.

$$\frac{\Delta v}{v}=\frac{\Delta r}{R}$$

4. Divide by Δt: $\dfrac{\Delta v}{\Delta t}=\dfrac{v}{R}\,\dfrac{\Delta r}{\Delta t}$.
5. Let Δt → 0. The chord Δr becomes the arc, so $\dfrac{\Delta r}{\Delta t}\to v$.

$$\boxed{a_c=\frac{v^2}{R}}$$

6. Direction: as Δθ → 0, the angles at the base of the velocity triangle go to 90°. So Δv is perpendicular to v and points to the **centre**.
7. With v = Rω: $a_c=\omega^2R$.

**Marks examiners look for:** v ⟂ r as the reason for equal angles · the word *similar* · the limit · the direction as a separate step.

**Test it:** the Moon: R = 3.84 × 10⁸ m, T = 27.3 days = 2.36 × 10⁶ s. ω = 2.66 × 10⁻⁶ rad s⁻¹, a = 0.0027 m s⁻², which is g ÷ 3600.

## Famous problem: The falling fruit

A boy with a slingshot aims **exactly** at a mango hanging 12 m away and 9 m above his hand. At the moment he lets go, the mango breaks off and falls. Must he have aimed lower, higher, or was he right?

<figure class="fig">
<svg viewBox="0 0 340 206" role="img" aria-label="The path is the straight line of aim with a free fall subtracted at every moment" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,186L328,186" stroke-width="1.2"/><path d="M34,186L234.3,5.6" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M34,186L40.8,180.1L47.5,174.4L54.3,169.1L61,164L67.8,159.2L74.5,154.8L81.3,150.6L88.1,146.7L94.8,143.1L101.6,139.8L108.3,136.8L115.1,134.1L121.8,131.7L128.6,129.6L135.4,127.7L142.1,126.2L148.9,125L155.6,124L162.4,123.4L169.2,123L175.9,122.9L182.7,123.1L189.4,123.7L196.2,124.5L202.9,125.6L209.7,127L216.5,128.7L223.2,130.6L230,132.9L236.7,135.5" stroke-width="2.2" class="u"/><circle cx="34" cy="186" r="2.6" fill="currentColor" stroke="none"/><circle cx="34" cy="186" r="4" fill="currentColor" stroke="none"/><path d="M80.1,144.5L80.1,146.6" stroke-width="1.8" stroke="#E0B400"/><path d="M80.1,147.3L79.5,146.1L80.6,146.1Z" stroke="none" fill="#E0B400"/><circle cx="80.1" cy="144.5" r="2.6" fill="currentColor" stroke="none"/><circle cx="80.1" cy="151.3" r="4" fill="currentColor" stroke="none"/><path d="M126.1,103L126.1,119.9" stroke-width="2.6" stroke="#E0B400"/><path d="M126.1,125.3L122.1,116.3L130.2,116.3Z" stroke="none" fill="#E0B400"/><circle cx="126.1" cy="103" r="2.6" fill="currentColor" stroke="none"/><circle cx="126.1" cy="130.3" r="4" fill="currentColor" stroke="none"/><path d="M172.2,61.5L172.2,112.5" stroke-width="2.6" stroke="#E0B400"/><path d="M172.2,117.9L168.2,108.9L176.3,108.9Z" stroke="none" fill="#E0B400"/><circle cx="172.2" cy="61.5" r="2.6" fill="currentColor" stroke="none"/><circle cx="172.2" cy="122.9" r="4" fill="currentColor" stroke="none"/><path d="M218.3,20.1L218.3,118.8" stroke-width="2.6" stroke="#E0B400"/><path d="M218.3,124.2L214.2,115.2L222.3,115.2Z" stroke="none" fill="#E0B400"/><circle cx="218.3" cy="20.1" r="2.6" fill="currentColor" stroke="none"/><circle cx="218.3" cy="129.2" r="4" fill="currentColor" stroke="none"/><text x="116" y="66" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">line of aim</text><text x="226.3" y="74.6" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">½gt²</text><text x="146.2" y="152.9" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">path</text>
</svg>
<figcaption>Below the line of aim by ½gt², at every moment.</figcaption>
</figure>

*Try it on paper first: let the stone leave at 25 m s⁻¹, g = 10 m s⁻². Where is each of them when the stone has gone 12 m across?*

<details><summary>Our worked solution</summary>

**The straight way** is √(12² + 9²) = 15 m, so cos θ = 0.8 and sin θ = 0.6.

**Stone:** across 25 × 0.8 = 20 m s⁻¹, so it needs t = 12 ÷ 20 = 0.6 s.

Height of the stone: $25\times0.6\times0.6-5\times0.6^2=9-1.8=7.2$ m

Height of the mango: $9-5\times0.6^2=7.2$ m

**They meet.** And not by luck: without gravity the stone would be at the mango after 0.6 s. Gravity takes ½gt² from **both**.

**A slower stone?** They still meet, only lower, as long as it gets there before the mango reaches the ground.

**The thought to keep:** fall together with the mango. Seen from it, there is no gravity, and the stone comes in a straight line.

</details>

## Famous problem: The best way over the river

A river is 60 m wide and flows at 3 m s⁻¹. You swim at 2 m s⁻¹, **slower** than the water. You cannot land straight opposite. How should you aim to be carried down as **little** as possible?

*Try it on paper first: draw the river arrow, then a circle with radius 2 round its head. Every point of the circle is one way to aim.*

<details><summary>Our worked solution</summary>

Your real velocity is the river arrow plus your own arrow. All possible ends lie on the circle. The least drift belongs to the **steepest** line from the start, and that line only touches the circle: a **tangent**.

At the touching point the radius is at right angles to the line. So your own velocity (2) is perpendicular to your real path, in a triangle with the long side 3:

$$\sin\beta=\frac23,\quad\beta=41.8^\circ$$

β is the angle of your real path with the bank.

**Drift:** $\dfrac{60}{\tan41.8^\circ}=67$ m

**Compare:** aiming straight across takes 30 s and drifts 3 × 30 = 90 m.

**Your aim:** at right angles to the real path, that is 41.8° **upstream** of straight across.

**The thought to keep:** a list of all possible arrows is a picture, and the best one is where a line just touches it.

</details>

## Famous problem: The bucket that does not spill

A bucket of water is swung in a vertical circle of radius 0.9 m, and no water falls out at the top. What is the slowest speed there?

*Try it on paper first: at the top, which way does gravity point, and which way must the acceleration point?*

<details><summary>Our worked solution</summary>

At the top both point **down**, to the centre. Water that is left alone would accelerate at g.

If the circle needs **more** than g, the bucket has to press the water down as well: the water stays in. If the circle needs less than g, the water falls faster than the bucket turns away, and it comes out.

The limit is $\dfrac{v^2}{R}=g$:

$$v=\sqrt{gR}=\sqrt{9.8\times0.9}=3.0\ \text{m s}^{-1}$$

One round at this speed would take 2π × 0.9 ÷ 3.0 = 1.9 s.

**The same sum, larger:** put R = the radius of the Earth, 6.4 × 10⁶ m. Then v = 7.9 km s⁻¹: a body so fast that it falls round the Earth and never comes down. A satellite is a projectile whose ground curves away.

**The thought to keep:** falling and circling are the same motion when v² = gR.

</details>
