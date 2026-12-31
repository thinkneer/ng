# Ch 7 · Gravitation — sheets

## Derivation sheet: From the climb to the escape

*Length: one page · 9 minutes*

**To prove:** $V=-\dfrac{GMm}{r}$ with zero at infinity, and $v_e=\sqrt{2gR}$.

<figure class="fig">
<svg viewBox="0 0 340 192" role="img" aria-label="The pull falls with distance; the area under the curve between r1 and r2 is the work against gravity" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,166L326,166" stroke-width="1.4"/><path d="M334,166L326,169.6L326,162.4Z" stroke="none" fill="currentColor"/><path d="M44,166L44,24" stroke-width="1.4"/><path d="M44,16L47.6,24L40.4,24Z" stroke="none" fill="currentColor"/><path d="M139.2,99.7L142.6,104.2L146,108.2L149.4,111.9L152.8,115.2L156.2,118.2L159.6,121L163,123.6L166.4,125.9L169.8,128L173.2,130L176.6,131.8L180,133.5L183.4,135.1L186.8,136.5L190.2,137.9L193.6,139.1L197,140.3L200.4,141.4L203.8,142.5L207.2,143.4L210.6,144.3L214,145.2L217.4,146L220.8,146.8L220.8,166L139.2,166Z" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M112,36L115.4,48.1L118.8,58.6L122.2,67.7L125.6,75.7L129,82.8L132.4,89.1L135.8,94.7L139.2,99.7L142.6,104.2L146,108.2L149.4,111.9L152.8,115.2L156.2,118.2L159.6,121L163,123.6L166.4,125.9L169.8,128L173.2,130L176.6,131.8L180,133.5L183.4,135.1L186.8,136.5L190.2,137.9L193.6,139.1L197,140.3L200.4,141.4L203.8,142.5L207.2,143.4L210.6,144.3L214,145.2L217.4,146L220.8,146.8L224.2,147.5L227.6,148.2L231,148.8L234.4,149.4L237.8,150L241.2,150.5L244.6,151.1L248,151.6L251.4,152L254.8,152.5L258.2,152.9L261.6,153.3L265,153.7L268.4,154.1L271.8,154.4L275.2,154.8L278.6,155.1L282,155.4L285.4,155.7L288.8,156L292.2,156.2L295.6,156.5L299,156.8L302.4,157L305.8,157.2L309.2,157.5L312.6,157.7L316,157.9" stroke-width="2.4"/><text x="26" y="26" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="112" y="184" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="139.2" y="184" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r₁</text><text x="220.8" y="184" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r₂</text><text x="322" y="184" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="256" y="96" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area = work</text><path d="M222,102L184,146" stroke-width="0.9" stroke-dasharray="2 3"/>
</svg>
<figcaption>The force changes on the way, so the work is an area.</figcaption>
</figure>

1. Force on m at a distance r from the centre of the Earth: $F=\dfrac{GMm}{r^2}$, inwards.

2. Lift the body slowly from r₁ to r₂. The work is an area, because F changes:

$$W=\int_{r_1}^{r_2}\frac{GMm}{r^2}\,dr$$

3. Since the integral of 1/r² is −1/r:

$$W=GMm\left(\frac1{r_1}-\frac1{r_2}\right)$$

4. This work is stored: $W=V(r_2)-V(r_1)$. Choose V = 0 for r₂ → ∞:

$$\boxed{V(r)=-\frac{GMm}{r}}$$

5. A body leaves the ground with speed v and just gets away: far out K = 0 and V = 0. Energy is conserved:

$$\frac12mv_e^2-\frac{GMm}{R}=0$$

6. With $GM=gR^2$:

$$\boxed{v_e=\sqrt{\frac{2GM}{R}}=\sqrt{2gR}}$$

**Marks examiners look for:** the integral with limits · the choice of the zero, in words · total energy zero in the least case · mass m cancels.

**Test it:** g = 9.8 m s⁻², R = 6.4 × 10⁶ m gives 11.2 km/s.

## Derivation sheet: Everything about a circular orbit

*Length: one page · 8 minutes*

**To prove:** $v=\sqrt{\dfrac{GM}r}$, $T^2=\dfrac{4\pi^2r^3}{GM}$ and $E=-\dfrac{GMm}{2r}$.

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="A satellite on a circle: the velocity points along the circle, the pull of the Earth to the centre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="130" cy="100" r="78" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="130" cy="100" r="34" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M130,100L196.5,59.2" stroke-width="4" stroke="#E0B400"/><rect x="190.5" y="54.2" width="12" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M196.5,59.2L170.9,74.9" stroke-width="2.8"/><path d="M164.1,79.1L169,71.8L172.8,78Z" stroke="none" fill="currentColor"/><path d="M196.5,59.2L173.5,21.7" stroke-width="2.8" class="u"/><path d="M169.3,14.9L176.6,19.8L170.4,23.6Z" stroke="none" class="uf" fill="currentColor"/><text x="152" y="102" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="184.5" y="17.2" font-size="14.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="156" y="56" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><text x="194" y="96" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="130" y="124" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">M</text><text x="214" y="62" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><text x="276" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gravity is the</text><text x="276" y="136" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">centripetal force</text>
</svg>
<figcaption>One force only, and it points to the centre.</figcaption>
</figure>

1. The only force is gravity. It is the centripetal force:

$$\frac{mv^2}{r}=\frac{GMm}{r^2}$$

2. Multiply by r/m:

$$\boxed{v=\sqrt{\frac{GM}{r}}}$$

3. One round has the length 2πr. So $T=2\pi r/v$, and squared:

$$\boxed{T^2=\frac{4\pi^2}{GM}r^3}$$

4. Kinetic energy, from step 1 multiplied by r/2:

$$K=\frac{GMm}{2r}$$

5. Add $V=-\dfrac{GMm}{r}$:

$$\boxed{E=-\frac{GMm}{2r}}$$

6. E is negative: without new energy the satellite cannot leave.

**Marks examiners look for:** drawing with F towards the centre · “gravity provides the centripetal force” · r = R + h said once · the meaning of the minus sign.

**Test it:** r = 6800 km gives 7.7 km/s and 93 minutes.

## Famous problem: The shortest way to the other side

A straight tunnel runs through the centre of the Earth to the other side. No air, uniform Earth. You step in. How long until you look out on the other side?

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="A straight tunnel through the centre of the Earth beside a satellite just above the ground; the ball in the tunnel is always level with the satellite" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="150" cy="96" r="76" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="150" cy="96" r="82" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M146,20L146,172" stroke-width="1.2"/><path d="M154,20L154,172" stroke-width="1.2"/><path d="M150,96L150,31.8" stroke-width="4" stroke="#E0B400"/><circle cx="150" cy="31.8" r="5" fill="currentColor" stroke="none"/><rect x="195" y="26.8" width="12" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><path d="M155,31.8L194,31.8" stroke-width="1" stroke-dasharray="3 3"/><path d="M207,39.8L222.1,59.4" stroke-width="2" class="u"/><path d="M227,65.8L219.2,61.6L224.9,57.2Z" stroke="none" class="uf" fill="currentColor"/><text x="136" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="284" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">satellite</text><text x="118" y="40" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ball</text>
</svg>
<figcaption>The ball in the tunnel and the satellite outside stay level with each other.</figcaption>
</figure>

*Try it on paper first: how large is g at a distance x from the centre? Then compare with the satellite beside you.*

<details><summary>Our worked solution</summary>

Inside, g goes with the distance x from the centre:

$$a=\frac gR\,x$$

Now look at a satellite that skims the ground. Its acceleration is g, towards the centre. At the height x above the middle line the part of it **along the tunnel** is

$$g\cdot\frac xR$$

**The same.** Ball and satellite start level, both with no speed along the tunnel, and at every level they have the same acceleration along it. So they stay side by side all the way.

The satellite needs half a round to get to the other side:

$$t=\frac T2=\pi\sqrt{\frac Rg}$$

$$\boxed{t\approx42\ \text{minutes}}$$

**In the middle** you fly with the full speed of the satellite, 7.9 km/s, though g is zero there. Then you slow down and arrive at rest.

**Surprise:** a straight tunnel from Delhi to Mumbai would also take 42 minutes, only by falling. The pull along it is weaker, but the way is shorter.

**The thought to keep:** a hard motion can be the shadow of an easy one.

</details>

## Famous problem: Who rules the tides?

The Sun pulls the Earth 180 times as hard as the Moon does. Still the sea follows the Moon. Show it with numbers.

<figure class="fig">
<svg viewBox="0 0 340 152" role="img" aria-label="The Moon pulls the near side of the Earth more and the far side less than the centre; the sea bulges on both sides" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="110" cy="70" r="34" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><ellipse cx="110" cy="70" rx="52" ry="40" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="306" cy="70" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M144,70L182,70" stroke-width="2.6"/><path d="M190,70L182,73.6L182,66.4Z" stroke="none" fill="currentColor"/><path d="M110,70L124,70" stroke-width="2.6"/><path d="M132,70L124,73.6L124,66.4Z" stroke="none" fill="currentColor"/><path d="M76,70L80,70" stroke-width="2.6"/><path d="M87,70L80,73.2L80,66.8Z" stroke="none" fill="currentColor"/><text x="300" y="100" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Moon</text><text x="110" y="54" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Earth</text><text x="164" y="46" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">near: more</text><text x="56" y="28" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">far: less</text><text x="110" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">two bulges of water</text><text x="110" y="144" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(much exaggerated)</text>
</svg>
<figcaption>What counts is the difference of the pull across the Earth.</figcaption>
</figure>

*Try it on paper first: how much does GM/r² change when r grows by a small step?*

<details><summary>Our worked solution</summary>

**The pull itself** goes as M/r². The Sun has 2.7 × 10⁷ times the mass of the Moon and is 390 times as far:

$$\frac{2.7\times10^7}{390^2}\approx180$$

**The difference** between centre and near side, one Earth radius R closer:

$$\frac{GM}{(r-R)^2}-\frac{GM}{r^2}\approx\frac{2GMR}{r^3}$$

(It is the same step as 1 − 2h/R.) So tides go as M/r³:

$$\frac{\text{Moon}}{\text{Sun}}=\frac{390^3}{2.7\times10^7}$$

$$\boxed{\approx2.2}$$

**The Moon wins.** But the Sun is not nothing: when both pull in one line, at new and full moon, the tides are high (1 + 0.46). At half moon they work against each other (1 − 0.46).

**The thought to keep:** a pull that is the same everywhere moves a body; only a pull that differs can stretch it.

</details>

## Famous problem: Jump off a small world

On the Earth you can jump 0.5 m high. How large may an asteroid of rock (2700 kg m⁻³) be, so that you can jump off it and never come back?

<figure class="fig">
<svg viewBox="0 0 340 130" role="img" aria-label="A person jumps half a metre on the Earth and off a small asteroid" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,100L140,100" stroke-width="1.6"/><circle cx="76" cy="40" r="4.7" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M76,44.7L76,60.8" stroke-width="2"/><path d="M76,60.8L70.8,75.1" stroke-width="2"/><path d="M76,60.8L81.2,75.1" stroke-width="2"/><path d="M76,49.1L68.2,56.9" stroke-width="2"/><path d="M76,49.1L83.8,56.9" stroke-width="2"/><path d="M110,96L110,74" stroke-width="2"/><path d="M110,66L113.6,74L106.4,74Z" stroke="none" fill="currentColor"/><text x="126" y="86" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">0.5 m</text><text x="76" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Earth</text><circle cx="256" cy="96" r="28" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="256" cy="24" r="3.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M256,27.6L256,40" stroke-width="2"/><path d="M256,40L252,51" stroke-width="2"/><path d="M256,40L260,51" stroke-width="2"/><path d="M256,31L250,37" stroke-width="2"/><path d="M256,31L262,37" stroke-width="2"/><path d="M280,52L280,30" stroke-width="2"/><path d="M280,22L283.6,30L276.4,30Z" stroke="none" fill="currentColor"/><path d="M228,52L228,30" stroke-width="2"/><path d="M228,22L231.6,30L224.4,30Z" stroke="none" fill="currentColor"/><text x="312" y="100" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2.5 km</text>
</svg>
<figcaption>The same legs on two worlds.</figcaption>
</figure>

*Try it on paper first: your take-off speed, then the escape speed of a ball of radius R.*

<details><summary>Our worked solution</summary>

**Take-off speed**, the same legs everywhere:

$$v=\sqrt{2gh}=\sqrt{2(9.8)(0.5)}=3.1\ \text{m s}^{-1}$$

**Escape speed** of a ball of density ρ, with $M=\tfrac43\pi R^3\rho$:

$$v_e=\sqrt{\frac{2GM}{R}}=R\sqrt{\frac{8\pi G\rho}{3}}$$

It grows with R: a ball twice as large is twice as hard to leave. Put in ρ:

$$v_e=(1.23\times10^{-3}\ \text{s}^{-1})\,R$$

$$R=\frac{3.13}{1.23\times10^{-3}}$$

$$\boxed{R\approx2.5\ \text{km}}$$

A mountain-sized rock, and a strong hop is a journey for ever.

**One honest doubt:** there you weigh about 1/5000 of your weight. It would be hard even to stand, and harder to push off as well as on the Earth.

**The thought to keep:** for one density, escape speed goes with the radius.

</details>
