# Ch 13 · Oscillations — sheets

## Derivation sheet: A circle seen from the side

*Length: one page · 9 minutes*

**To prove:** the projection of uniform circular motion on a diameter is SHM, with v = −ωA sin (ωt + φ) and a = −ω²x.

<figure class="fig">
<svg viewBox="0 0 340 202" role="img" aria-label="A peg P on a turning wheel and its shadow P dash on a line below: x is A cos omega t" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="92" cy="82" r="56" stroke-width="1.6"/><path d="M18,82L170,82" stroke-width="1"/><path d="M92,82L128,39.1" stroke-width="1.6"/><circle cx="128" cy="39.1" r="6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><circle cx="128" cy="39.1" r="6" stroke-width="1.4"/><text x="137" y="35.1" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P</text><path d="M110,82L110,81.5L110,81L109.9,80.4L109.9,79.9L109.8,79.4L109.7,78.9L109.6,78.4L109.5,77.8L109.4,77.3L109.2,76.8L109.1,76.3L108.9,75.8L108.7,75.4L108.5,74.9L108.3,74.4L108.1,73.9L107.8,73.5L107.6,73L107.3,72.6L107,72.1L106.7,71.7L106.4,71.3L106.1,70.8L105.8,70.4L105.4,70L105.1,69.6L104.7,69.3L104.4,68.9L104,68.6L103.6,68.2" stroke-width="1.4"/><text x="114" y="75" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">ωt</text><path d="M128,46.1L128,170" stroke-width="1" stroke-dasharray="3 3"/><path d="M26,176L160,176" stroke-width="2"/><path d="M92,170L92,182" stroke-width="1.4"/><path d="M92,166L121,166" stroke-width="2.4" stroke="#E0B400"/><path d="M128,166L121,169.5L121,162.5Z" fill="#E0B400" stroke="none"/><circle cx="128" cy="176" r="4.5" fill="currentColor" stroke="none"/><text x="110" y="161" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="136" y="190" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P′</text><text x="92" y="196" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text><path d="M80.5,17L79,17.3L77.5,17.6L76,18L74.5,18.3L73.1,18.8L71.6,19.2L70.1,19.7L68.7,20.2L67.3,20.8L65.9,21.4L64.5,22L63.1,22.7L61.7,23.4L60.3,24.1L59,24.8L57.7,25.6L56.4,26.4L55.1,27.3L53.8,28.2L52.6,29.1L51.4,30L50.2,31L49,31.9L47.8,33L46.7,34L45.6,35.1L44.5,36.2L43.5,37.3L42.4,38.4L41.4,39.6" stroke-width="1.4"/><path d="M43,37.8L41,40.4" stroke-width="1.4"/><path d="M37.3,45.1L38.6,38.5L43.3,42.2Z" fill="currentColor" stroke="none"/><text x="196" y="44" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P goes round</text><text x="196" y="60" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">at a steady ω.</text><text x="196" y="92" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Its shadow P′</text><text x="196" y="108" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">goes to and fro:</text><text x="196" y="132" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x = A cos ωt</text>
</svg>
<figcaption>A peg goes round, its shadow goes to and fro.</figcaption>
</figure>

1. P moves on a circle of radius A with the angular speed ω. At t = 0 its radius makes the angle φ with the x-axis, at t the angle ωt + φ. The foot of the perpendicular from P on the diameter is at

$$x=A\cos(\omega t+\phi)$$

2. P has the speed ωA along the tangent. The part along the diameter points towards −x when P is on the upper half:

$$v=-\omega A\sin(\omega t+\phi)$$

3. P has the acceleration ω²A towards the centre. Its part along the diameter:

$$a=-\omega^2A\cos(\omega t+\phi)$$

4. Compare with step 1:

$$\boxed{a=-\omega^2x}$$

The acceleration is in step with x and always points to the centre: simple harmonic motion.

**Marks examiners look for:** the figure with P and its foot · both minus signs · the sentence “proportional to the displacement and directed towards the mean position”.

**Test it:** ω = 10 rad/s, A = 0.10 m, x = 0.06 m: P is at 53°, v = 1 × sin 53° = 0.8 m/s, and ω√(A² − x²) = 10 × 0.08 gives the same.

## Derivation sheet: The simple pendulum

*Length: one page · 8 minutes*

**To prove:** for small angles a simple pendulum makes SHM with T = 2π√(L/g).

<figure class="fig">
<svg viewBox="0 0 340 220" role="img" aria-label="Forces on a pendulum bob: tension along the string, weight split into mg cos theta along the string and mg sin theta towards home" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M90,18L150,18" stroke-width="2"/><path d="M93,18L98,12" stroke-width="0.9"/><path d="M101,18L106,12" stroke-width="0.9"/><path d="M109,18L114,12" stroke-width="0.9"/><path d="M117,18L122,12" stroke-width="0.9"/><path d="M125,18L130,12" stroke-width="0.9"/><path d="M133,18L138,12" stroke-width="0.9"/><path d="M141,18L146,12" stroke-width="0.9"/><path d="M120,18L120,162" stroke-width="1" stroke-dasharray="4 3"/><path d="M120,18L181,132.8" stroke-width="1.6"/><path d="M47.3,125.8L51.6,128.6L56.1,131.2L60.6,133.6L65.2,135.9L69.9,138L74.7,139.8L79.5,141.5L84.5,143L89.4,144.4L94.5,145.5L99.5,146.4L104.6,147.1L109.7,147.6L114.9,147.9L120,148L125.1,147.9L130.3,147.6L135.4,147.1L140.5,146.4L145.5,145.5L150.6,144.4L155.5,143L160.5,141.5L165.3,139.8L170.1,138L174.8,135.9L179.4,133.6L183.9,131.2L188.4,128.6L192.7,125.8" stroke-width="0.9" stroke-dasharray="2 4"/><circle cx="181" cy="132.8" r="9" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><circle cx="181" cy="132.8" r="9" stroke-width="1.4"/><path d="M120,52L120.6,52L121.1,52L121.7,52L122.2,51.9L122.8,51.9L123.3,51.8L123.9,51.8L124.4,51.7L125,51.6L125.5,51.5L126.1,51.5L126.6,51.4L127.1,51.2L127.7,51.1L128.2,51L128.8,50.9L129.3,50.7L129.8,50.5L130.4,50.4L130.9,50.2L131.4,50L131.9,49.8L132.4,49.6L133,49.4L133.5,49.2L134,49L134.5,48.8L135,48.5L135.5,48.3L136,48" stroke-width="1.4"/><text x="129" y="68" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">θ</text><path d="M181,132.8L181,183.8" stroke-width="2.4"/><path d="M181,190.8L177.5,183.8L184.5,183.8Z" fill="currentColor" stroke="none"/><text x="185" y="200.8" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M181,132.8L160.8,94.8" stroke-width="2.2"/><path d="M157.6,88.6L163.9,93.2L157.8,96.5Z" fill="currentColor" stroke="none"/><text x="167.6" y="92.6" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M181,132.8L163.2,142.3" stroke-width="2.6"/><path d="M157,145.6L161.5,139.2L164.8,145.4Z" fill="currentColor" stroke="none"/><path d="M181,132.8L201.8,171.8" stroke-width="1.8" stroke-dasharray="4 3"/><path d="M205.1,178L198.7,173.5L204.9,170.2Z" fill="currentColor" stroke="none"/><text x="151" y="171.6" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">mg sin θ</text><text x="211.1" y="181" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg cos θ</text><text x="148" y="48" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>Only mg sin θ has a torque about the support.</figcaption>
</figure>

1. Tension and mg cos θ pass through the point of support: no torque. The rest gives

$$\tau=-mgL\sin\theta$$

2. Second law for rotation, I = mL² for a small bob on a light string:

$$mL^2\alpha=-mgL\sin\theta$$

$$\alpha=-\frac gL\sin\theta$$

3. For small θ in radians sin θ ≈ θ:

$$\alpha=-\frac gL\,\theta$$

4. This is a = −ω²x with an angle: SHM, and ω² = g/L.

$$\boxed{T=2\pi\sqrt{\frac Lg}}$$

**Marks examiners look for:** mg split into two parts · the minus sign · I = mL² · “small angle” · the comparison with a = −ω²x.

**Test it:** L = 1 m gives 2.0 s, L = 25 cm gives 1.0 s. A thread and a key will show it.

## Famous problem: The clock that went wrong in Cayenne

In 1672 the French astronomer Jean Richer took a good pendulum clock from Paris to Cayenne, near the equator. There it lost about 2½ minutes a day. The clock was not broken. He had to shorten the pendulum by a few millimetres to put it right.

**Try it on paper:** what does the clock say about g in Cayenne? Take g = 9.81 m s⁻² in Paris. By how many millimetres must a seconds pendulum of 994 mm be shortened?

<details><summary>Our worked solution</summary>

**The period is longer by**

$$\frac{\Delta T}T=\frac{150}{86400}=0.0017$$

**T ∝ 1/√g,** so g is smaller by twice this share:

$$\frac{\Delta g}g=2\times0.0017=0.0035$$

$$\Delta g=0.0035\times9.81=0.034$$

$$\boxed{g\approx9.78\ \text{m s}^{-2}}$$

That is what we measure there today.

**The pendulum.** For the same T the length must go down in step with g:

$$0.0035\times994=3.4\ \text{mm}$$

Richer’s own figure was a little under 3 mm. Isaac Newton used the slow clock as evidence: the Earth turns, bulges at the equator, and pulls less there. A clock had measured the shape of the Earth.

</details>

## Famous problem: Weighing the bond in the air you breathe

<figure class="fig">
<svg viewBox="0 0 340 106" role="img" aria-label="Two equal blocks on one spring: the middle stays at rest, each block has half a spring" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,70L326,70" stroke-width="1.8"/><path d="M19,70L14,75" stroke-width="0.8"/><path d="M28,70L23,75" stroke-width="0.8"/><path d="M37,70L32,75" stroke-width="0.8"/><path d="M46,70L41,75" stroke-width="0.8"/><path d="M55,70L50,75" stroke-width="0.8"/><path d="M64,70L59,75" stroke-width="0.8"/><path d="M73,70L68,75" stroke-width="0.8"/><path d="M82,70L77,75" stroke-width="0.8"/><path d="M91,70L86,75" stroke-width="0.8"/><path d="M100,70L95,75" stroke-width="0.8"/><path d="M109,70L104,75" stroke-width="0.8"/><path d="M118,70L113,75" stroke-width="0.8"/><path d="M127,70L122,75" stroke-width="0.8"/><path d="M136,70L131,75" stroke-width="0.8"/><path d="M145,70L140,75" stroke-width="0.8"/><path d="M154,70L149,75" stroke-width="0.8"/><path d="M163,70L158,75" stroke-width="0.8"/><path d="M172,70L167,75" stroke-width="0.8"/><path d="M181,70L176,75" stroke-width="0.8"/><path d="M190,70L185,75" stroke-width="0.8"/><path d="M199,70L194,75" stroke-width="0.8"/><path d="M208,70L203,75" stroke-width="0.8"/><path d="M217,70L212,75" stroke-width="0.8"/><path d="M226,70L221,75" stroke-width="0.8"/><path d="M235,70L230,75" stroke-width="0.8"/><path d="M244,70L239,75" stroke-width="0.8"/><path d="M253,70L248,75" stroke-width="0.8"/><path d="M262,70L257,75" stroke-width="0.8"/><path d="M271,70L266,75" stroke-width="0.8"/><path d="M280,70L275,75" stroke-width="0.8"/><path d="M289,70L284,75" stroke-width="0.8"/><path d="M298,70L293,75" stroke-width="0.8"/><path d="M307,70L302,75" stroke-width="0.8"/><path d="M316,70L311,75" stroke-width="0.8"/><path d="M325,70L320,75" stroke-width="0.8"/><rect x="60" y="42" width="28" height="28" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="60" y="42" width="28" height="28" rx="0" stroke-width="1.4"/><rect x="252" y="42" width="28" height="28" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="252" y="42" width="28" height="28" rx="0" stroke-width="1.4"/><path d="M88,56L94,56L96.7,49L102.1,63L107.6,49L113,63L118.4,49L123.9,63L129.3,49L134.7,63L140.1,49L145.6,63L151,49L156.4,63L161.9,49L167.3,63L172.7,49L178.1,63L183.6,49L189,63L194.4,49L199.9,63L205.3,49L210.7,63L216.1,49L221.6,63L227,49L232.4,63L237.9,49L243.3,63L246,56L252,56" stroke-width="1.4"/><path d="M170,24L170,84" stroke-width="1.2" stroke-dasharray="4 3"/><text x="170" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">centre: stays at rest</text><text x="74" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><text x="266" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><path d="M56,30L43,30" stroke-width="2.4" stroke="#E0B400"/><path d="M36,30L43,26.5L43,33.5Z" fill="#E0B400" stroke="none"/><path d="M284,30L297,30" stroke-width="2.4" stroke="#E0B400"/><path d="M304,30L297,33.5L297,26.5Z" fill="#E0B400" stroke="none"/><text x="118" y="98" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half spring: 2k</text><text x="222" y="98" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half spring: 2k</text>
</svg>
<figcaption>Two equal atoms, one spring, and a middle that rests.</figcaption>
</figure>

The two atoms of a nitrogen molecule swing against each other 7.07 × 10¹³ times a second; light scattered by the gas shows it. Treat the bond as a spring.

**Try it on paper:** one atom has the mass 2.33 × 10⁻²⁶ kg. How stiff is the bond? Compare it with the spring of a kitchen scale, about 2000 N/m.

<details><summary>Our worked solution</summary>

**The middle rests,** so each atom swings on half the bond, a spring of constant 2k:

$$\omega^2=\frac{2k}m$$

$$k=\tfrac12\,m\,\omega^2$$

**Numbers:**

$$\omega=2\pi\nu=4.44\times10^{14}\ \text{rad/s}$$

$$k=\tfrac12\times2.33\times10^{-26}\times(4.44\times10^{14})^2$$

$$\boxed{k\approx2300\ \text{N/m}}$$

About as stiff as the spring in a kitchen scale. The bond is not a super spring; the atoms are quick because they are so light. But this triple bond is also one of the hardest to break. That is why nitrogen passes through our lungs unchanged.

</details>

## Famous problem: The coin that jumps off

A coin lies on a board that swings up and down in SHM with an amplitude of 5 cm. Slowly the frequency is raised.

**Try it on paper:** at which frequency does the coin first leave the board, and at which point of the swing? Guess first: on the way up, at the top, in the middle, at the bottom?

<details><summary>Our worked solution</summary>

**What can move the coin downwards?** Only its weight. The board can push, it cannot pull. So the coin can follow only as long as the downward acceleration of the board is not more than g.

**Downward acceleration** is largest at the **top**: ω²A.

$$\omega^2A=g$$

$$\omega=\sqrt{\frac{9.8}{0.05}}=14\ \text{rad/s}$$

$$\boxed{\nu=2.2\ \text{Hz},\ \text{at the top}}$$

There the force between board and coin is zero. The mass of the coin plays no part. At the bottom the board pushes with mg + mω²A, twice the weight: a scale would show it.

</details>
