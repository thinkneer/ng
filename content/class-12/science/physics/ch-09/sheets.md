## Derivation sheet: Mirror formula

*About 8 lines and one figure · 5 minutes · usually asked for 3 marks.*

**To prove:** for a concave mirror,
$$\frac1v+\frac1u=\frac1f$$

<figure class="fig">
<svg viewBox="0 0 320 180" role="img" aria-label="Concave mirror forming a real inverted image of an object placed beyond C" fill="none" stroke="currentColor">
<path d="M274,50 Q294,110 274,170" stroke-width="2.4" class="u"/>
<line x1="10" y1="110" x2="300" y2="110" stroke-dasharray="3 3" stroke-width="1"/>
<line x1="70" y1="110" x2="70" y2="74" stroke-width="2.4"/><path d="M65,80 L70,70 L75,80" stroke-width="2"/>
<line x1="150.8" y1="110" x2="150.8" y2="129" stroke-width="2.4"/><path d="M145.8,128.6 L150.8,134.6 L155.8,128.6" stroke-width="2"/>
<path d="M70,70 L280,70 L150.8,134.6" stroke="#E0B400" stroke-width="1.6"/>
<path d="M70,70 L284,110 L150.8,134.6" stroke="#E0B400" stroke-width="1.6"/>
<line x1="280" y1="70" x2="280" y2="110" stroke-dasharray="2 2" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="64" y="64">A</text><text x="64" y="124">B</text>
<text x="154" y="148">A′</text><text x="138" y="104">B′</text>
<text x="196" y="124">F</text><text x="116" y="124">C</text>
<text x="289" y="114">P</text><text x="286" y="66">M</text>
</g>
</svg>
<figcaption>Object AB beyond C; real, inverted image A′B′ between C and F. MP is drawn perpendicular to the axis (paraxial rays).</figcaption>
</figure>

1. Ray AM runs parallel to the axis and reflects through F. Ray AP strikes the pole and reflects at an equal angle. They meet at A′.
2. $\triangle A'B'F \sim \triangle MPF$ (paraxial rays, so $MP\approx AB$): $\dfrac{B'A'}{BA}=\dfrac{B'F}{FP}$.
3. $\triangle A'B'P \sim \triangle ABP$ (equal angles at P): $\dfrac{B'A'}{BA}=\dfrac{B'P}{BP}$.
4. So $\dfrac{B'F}{FP}=\dfrac{B'P}{BP}$, where $B'F=B'P-FP$.
5. Put in New Cartesian signs: $B'P=-v$, $FP=-f$, $BP=-u$:
$$\frac{-v+f}{-f}=\frac{-v}{-u}$$
6. Cross-multiply: $-uv+uf=-vf$. Divide every term by $uvf$:
$$\boxed{\frac1v+\frac1u=\frac1f}$$

**Marks examiners look for:** the ray diagram with arrows · both pairs of similar triangles · the sign convention stated before substituting · the boxed result.

## Derivation sheet: Refraction at one curved surface

*About 9 lines and one figure · 6 minutes · usually 3 marks.*

**To prove:** for light going from a medium $n_1$ into $n_2$ through a surface of radius $R$,
$$\frac{n_2}v-\frac{n_1}u=\frac{n_2-n_1}R$$

<figure class="fig">
<svg viewBox="0 0 370 176" role="img" aria-label="A ray from O in air meets a convex glass surface at N and bends towards the normal through C, reaching the axis at I" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,110L362,110" stroke-width="0.8"/><path class="uf" d="M181.8,163.0L178.2,160.9L174.7,158.5L171.4,156.0L168.3,153.2L165.4,150.1L162.7,146.9L160.3,143.6L158.0,140.0L156.1,136.3L154.4,132.5L152.9,128.5L151.8,124.5L150.9,120.4L150.3,116.3L150.0,112.1L150.0,107.9L150.3,103.7L150.9,99.6L151.8,95.5L152.9,91.5L154.4,87.5L156.1,83.7L158.0,80.0L160.3,76.4L162.7,73.1L165.4,69.9L168.3,66.8L171.4,64.0L174.7,61.5L178.2,59.1L181.8,57.0L362,57L362,163Z" fill-opacity=".1" stroke="none"/><path class="u" d="M181.8,163L178.2,160.9L174.7,158.5L171.4,156L168.3,153.2L165.4,150.1L162.7,146.9L160.3,143.6L158,140L156.1,136.3L154.4,132.5L152.9,128.5L151.8,124.5L150.9,120.4L150.3,116.3L150,112.1L150,107.9L150.3,103.7L150.9,99.6L151.8,95.5L152.9,91.5L154.4,87.5L156.1,83.7L158,80L160.3,76.4L162.7,73.1L165.4,69.9L168.3,66.8L171.4,64L174.7,61.5L178.2,59.1L181.8,57" stroke-width="2.2"/><path d="M14,110L160.9,75.6" stroke="#E0B400" stroke-width="1.5"/><path d="M94.8,91.1L89.7,94.9L88.6,89.9Z" fill="#E0B400" stroke="none"/><path d="M160.9,75.6L308.5,110" stroke="#E0B400" stroke-width="1.5"/><path d="M242.1,94.5L235.9,95.7L237,90.7Z" fill="#E0B400" stroke="none"/><path d="M210,110L124,49.8" stroke-width="1" stroke-dasharray="4 3"/><path d="M137.5,81.1L137.2,79.7L137,78.2L136.9,76.8L136.9,75.3L136.9,73.9L137.1,72.5L137.3,71L137.6,69.6L138,68.3L138.5,66.9L139,65.6L139.7,64.3L140.4,63L141.2,61.8" stroke="#E0B400" stroke-width="1.4"/><path d="M195.9,83.7L195.7,84.7L195.4,85.6L195.1,86.6L194.8,87.5L194.5,88.4L194.1,89.4L193.7,90.3L193.3,91.1L192.9,92L192.4,92.9L191.9,93.8L191.4,94.6L190.9,95.4L190.3,96.2" stroke="#E0B400" stroke-width="1.4"/><circle cx="14" cy="110" r="2.4" fill="currentColor" stroke="none"/><circle cx="210" cy="110" r="2.4" fill="currentColor" stroke="none"/><circle cx="308.5" cy="110" r="2.4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="14" y="128">O</text><text x="143" y="128" text-anchor="end">P</text><text x="210" y="128">C</text><text x="308.5" y="128">I</text><text x="124" y="71" text-anchor="end" font-style="italic">i</text><text x="208" y="99" text-anchor="middle" font-style="italic">r</text><text x="158" y="60">N</text><text x="40" y="40" text-anchor="start">air, n₁</text><text x="330" y="82" text-anchor="end">glass, n₂</text></g></svg>
<figcaption>C is the centre of the surface. M is the foot of the perpendicular from N to the axis.</figcaption>
</figure>

1. The rays stay close to the axis, so every angle is small and equal to its tangent. M is almost at P.
2. In triangle NOC, $i$ is the outside angle:
$$i=\frac{NM}{OP}+\frac{NM}{PC}$$
3. In triangle NCI, the angle at C is the outside angle, so
$$r=\frac{NM}{PC}-\frac{NM}{PI}$$
4. Snell's law for small angles: $n_1i=n_2r$.
5. Put in $i$ and $r$ and cancel $NM$:
$$\frac{n_1}{OP}+\frac{n_2}{PI}=\frac{n_2-n_1}{PC}$$
6. Signs: $OP=-u$, $PI=+v$, $PC=+R$.
$$\boxed{\frac{n_2}v-\frac{n_1}u=\frac{n_2-n_1}R}$$

**Marks examiners look for:** the figure with N, C and both angles · the two angle relations · $n_1i=n_2r$ · signs put in once, at the end.

## Derivation sheet: Lens maker's formula

*About 10 lines and one figure · 6 minutes · a 3- or 5-mark favourite.*

**To prove:** for a thin lens of refractive index $n_2$ in a medium $n_1$,
$$\frac1f=\left(\frac{n_2}{n_1}-1\right)\left(\frac1{R_1}-\frac1{R_2}\right)$$

<figure class="fig">
<svg viewBox="0 0 320 160" role="img" aria-label="Thin biconvex lens: a point object O, the image I1 from the first surface alone, and the final image I" fill="none" stroke="currentColor">
<line x1="10" y1="90" x2="310" y2="90" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M160,20 Q178,90 160,160 Q142,90 160,20 Z" class="u" stroke-width="1.6"/>
<path d="M40,90 L154,52 L240,90" stroke="#E0B400" stroke-width="1.6"/>
<path d="M154,52 L300,90" stroke="#E0B400" stroke-width="1.1" stroke-dasharray="4 3"/>
<g fill="currentColor" stroke="none" font-size="11">
<circle cx="40" cy="90" r="2.5"/><circle cx="240" cy="90" r="2.5"/><circle cx="300" cy="90" r="2.5"/>
<text x="34" y="106">O</text><text x="236" y="106">I</text><text x="292" y="106">I₁</text>
<text x="128" y="40">surface 1 (R₁)</text><text x="168" y="152">surface 2 (R₂)</text>
<text x="70" y="64">n₁</text><text x="150" y="96">n₂</text><text x="262" y="64">n₁</text>
</g>
</svg>
<figcaption>Surface 1 alone would form the image I₁; I₁ is the object for surface 2, which forms the final image I.</figcaption>
</figure>

1. Refraction at a spherical surface: $\dfrac{n_2}{v}-\dfrac{n_1}{u}=\dfrac{n_2-n_1}{R}$.
2. Surface 1 (object O at $u$, image I₁ at $v_1$):
$$\frac{n_2}{v_1}-\frac{n_1}{u}=\frac{n_2-n_1}{R_1}$$
3. Surface 2 (I₁ is its object, I at $v$; light goes from $n_2$ back to $n_1$; the lens is thin, so distances are from one point):
$$\frac{n_1}{v}-\frac{n_2}{v_1}=\frac{n_1-n_2}{R_2}$$
4. Add the two equations: the $n_2/v_1$ terms cancel.
$$\begin{aligned}&n_1\left(\frac1v-\frac1u\right)\\&=(n_2-n_1)\left(\frac1{R_1}-\frac1{R_2}\right)\end{aligned}$$
5. Divide by $n_1$ and write $n_{21}=n_2/n_1$.
6. For an object at infinity ($u=-\infty$) the image is at F ($v=f$):
$$\boxed{\frac1f=(n_{21}-1)\left(\frac1{R_1}-\frac1{R_2}\right)}$$
7. Comparing with step 5 gives the thin lens formula $\dfrac1v-\dfrac1u=\dfrac1f$.

**Marks examiners look for:** the figure with I₁ marked · the two surface equations · "add" and the cancelling term · $u=-\infty$, $v=f$ · the boxed formula.

## Derivation sheet: Refractive index from the prism

*About 7 lines and one figure · 5 minutes · 3 marks.*

**To prove:** with $D_m$ the angle of minimum deviation,
$$n=\frac{\sin\frac{A+D_m}{2}}{\sin\frac A2}$$

<figure class="fig">
<svg viewBox="0 0 320 175" role="img" aria-label="Ray through a triangular prism at minimum deviation, travelling parallel to the base inside" fill="none" stroke="currentColor">
<path d="M160,20 L80,160 L240,160 Z" class="u" stroke-width="1.6"/>
<path d="M40,135 L114.3,100 L205.7,100 L280,135" stroke="#E0B400" stroke-width="1.8"/>
<path d="M114.3,100 L160,78.5 L205.7,100" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="88.3" y1="85.1" x2="140.3" y2="114.9" stroke-width="1" stroke-dasharray="2 2"/>
<line x1="179.7" y1="114.9" x2="231.7" y2="85.1" stroke-width="1" stroke-dasharray="2 2"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="156" y="14">A</text><text x="84" y="110">i</text><text x="226" y="110">e</text>
<text x="124" y="96">r₁</text><text x="182" y="96">r₂</text><text x="153" y="72">δ</text>
</g>
</svg>
<figcaption>At minimum deviation the ray inside runs parallel to the base: $i=e$ and $r_1=r_2$.</figcaption>
</figure>

1. Geometry of the prism: $r_1+r_2=A$.
2. Deviation: $\delta=(i-r_1)+(e-r_2)=i+e-A$.
3. At minimum deviation the path is symmetric: $i=e$, $r_1=r_2=r$.
4. So $2r=A$, giving $r=\dfrac A2$; and $D_m=2i-A$, giving $i=\dfrac{A+D_m}{2}$.
5. Snell's law at the first face, $n=\dfrac{\sin i}{\sin r}$:
$$\boxed{n=\frac{\sin\frac{A+D_m}{2}}{\sin\frac A2}}$$

**Marks examiners look for:** $r_1+r_2=A$ and $\delta=i+e-A$ · the symmetry statement at $D_m$ · the boxed result.

## Derivation sheet: Magnifying power of a compound microscope

*About 9 lines and one figure · 7 minutes · 3 or 5 marks.*

**To prove:** with the final image at the near point $D$,
$$m=\frac L{f_o}\left(1+\frac D{f_e}\right)$$

<figure class="fig">
<svg viewBox="0 0 344 184" role="img" aria-label="Compound microscope with the final image at the near point: the objective makes a real inverted image inside the focus of the eyepiece, which makes a large virtual image on the object side" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,76L336,76" stroke-width="0.8"/><path class="u" d="M72,50Q80,76 72,102Q64,76 72,50Z" stroke-width="1.8"/><path class="u" d="M190.66666666666666,32Q202.66666666666666,76 190.66666666666666,120Q178.66666666666666,76 190.66666666666666,32Z" stroke-width="1.8"/><path d="M46,76L46,67" stroke-width="2"/><path d="M46,67L48.8,73.3L43.2,73.3Z" fill="currentColor" stroke="none"/><path class="u" d="M158.7,76L158.7,106" stroke-width="2"/><path class="uf" d="M158.7,106L155.8,99.7L161.5,99.7Z" fill="currentColor" stroke="none"/><path class="u" d="M101.8,76L101.8,159.3" stroke-width="2" stroke-dasharray="4 3"/><path class="uf" d="M101.8,159.3L99,153L104.6,153Z" fill="currentColor" stroke="none"/><path d="M46,67L72,76" stroke-width="1.4"/><path d="M64.2,73.3L57.9,73.9L59.6,69Z" fill="currentColor" stroke="none"/><path d="M72,76L190.7,117.1" stroke-width="1.4"/><path d="M125.4,94.5L119.1,95L120.8,90.2Z" fill="currentColor" stroke="none"/><path d="M190.7,117.1L312,59.4" stroke-width="1.4"/><path d="M263.5,82.5L259.4,87.3L257.1,82.6Z" fill="currentColor" stroke="none"/><path d="M190.7,117.1L101.8,159.3" stroke-width="0.9" stroke-dasharray="4 3"/><path d="M46,67L72,67" stroke="#E0B400" stroke-width="1.4"/><path d="M64.2,67L58.4,69.6L58.4,64.4Z" fill="#E0B400" stroke="none"/><path d="M72,67L190.7,120.4" stroke="#E0B400" stroke-width="1.4"/><path d="M125.4,91L119.1,91L121.2,86.3Z" fill="#E0B400" stroke="none"/><path d="M190.7,120.4L312,67.3" stroke="#E0B400" stroke-width="1.4"/><path d="M263.5,88.5L259.2,93.2L257.1,88.5Z" fill="#E0B400" stroke="none"/><path d="M190.7,120.4L101.8,159.3" stroke="#E0B400" stroke-width="0.9" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="72" y="40">objective</text><text x="190.7" y="22">eyepiece</text><text x="42" y="60" text-anchor="end">A</text><text x="148" y="69">first image</text><text x="101.8" y="174.3">final image, 25 cm from the eye</text><text x="326" y="44" text-anchor="end">eye</text></g></svg>
<figcaption>The first image lies just inside the focus of the eyepiece; the final image is 25 cm from the eye.</figcaption>
</figure>

1. Magnifying power is angle over angle, and it is the product of what the two lenses do: $m=m_o\,m_e$.
2. **Objective.** The ray that enters parallel to the axis passes through its second focus. It makes the same angle there with the object height $h$ and the first image height $h'$:
$$\frac h{f_o}=\frac{h'}L$$
3. Here $L$ is the **tube length**: from the second focus of the objective to the first focus of the eyepiece. So
$$m_o=\frac{h'}h=\frac L{f_o}$$
4. **Eyepiece.** It is a simple microscope. With $v=-D$,
$$\frac1{|u_e|}=\frac1D+\frac1{f_e}$$
$$m_e=\frac D{|u_e|}=1+\frac D{f_e}$$
5. Multiply:
$$\boxed{m=\frac L{f_o}\left(1+\frac D{f_e}\right)}$$
6. For a final image at infinity, $m_e=D/f_e$ and $m=\dfrac L{f_o}\cdot\dfrac D{f_e}$.

**Marks examiners look for:** the ray diagram with arrows · what $L$ means · $m_o$ from similar triangles · $m_e$ from the lens formula · the product.

## Famous problem: Snell's window

A fish looks up from a depth $h$ in a still pond. However it turns, it sees the whole sky squeezed into one bright circle on the surface, and outside that circle the surface acts like a mirror. Find the radius of the circle for $h=2.0$ m and $n=\frac43$. Why is the sky squeezed into it?

*Try it on paper first: draw the fish, the surface and the ray that just grazes the water.*

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 320 170" role="img" aria-label="Fish under water seeing the sky through a circle; the edge rays meet the surface at the critical angle" fill="none" stroke="currentColor">
<line x1="0" y1="40" x2="320" y2="40" class="u" stroke-width="2"/>
<path d="M35.3,40 L160,150 L284.7,40" stroke="#E0B400" stroke-width="1.6"/>
<path d="M2,37 L35.3,40 M318,37 L284.7,40" stroke="#E0B400" stroke-width="1.6"/>
<line x1="160" y1="40" x2="160" y2="150" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M150,128 Q160,122 170,128" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="11">
<ellipse cx="160" cy="154" rx="9" ry="4"/>
<text x="164" y="120">c</text><text x="166" y="98">h</text>
<text x="80" y="34">r</text><text x="232" y="34">r</text>
<text x="4" y="92">mirror-like</text><text x="256" y="92">mirror-like</text>
</g>
</svg>
<figcaption>Light that skims the surface from the horizon enters at the critical angle $c$: that ray marks the edge of the circle.</figcaption>
</figure>

**Given:** $h=2.0$ m, $n=\frac43$.<br>**To find:** radius $r$ of the bright circle.

**Idea:** light from the horizon arrives at grazing incidence ($90^\circ$). It enters the water at the largest possible angle of refraction, the critical angle $c$. Every other ray from the sky enters closer to the vertical, so the whole sky fits inside a cone of half-angle $c$.

$$\sin c=\frac1n=\frac34$$

$$\tan c=\frac{\sin c}{\sqrt{1-\sin^2c}}=\frac{3/4}{\sqrt7/4}=\frac{3}{\sqrt7}$$

$$r=h\tan c=2.0\times\frac{3}{\sqrt7}$$

$$\boxed{r\approx2.27\ \text{m}}$$

Outside the circle, light from the pond floor meets the surface beyond the critical angle and is totally reflected, so the fish sees a mirror. A neat general result: $r=\dfrac{h}{\sqrt{n^2-1}}$.

</details>

## Famous problem: The lifeguard and the law of refraction

A lifeguard stands on the sand. A swimmer is in trouble out in the water, further along the beach. She runs faster than she swims. Which path to the swimmer takes the least time? Show that it obeys the same rule as a ray of light at a surface. (Richard Feynman uses this puzzle in his lecture on the principle of least time; the solution below is ours.)

*Try it on paper first: is the straight line the fastest? Should she run further along the sand before she dives in?*

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 320 180" role="img" aria-label="Lifeguard on sand and swimmer in water; the fastest path bends at the shoreline, closer to the normal in the water" fill="none" stroke="currentColor">
<line x1="0" y1="90" x2="320" y2="90" class="u" stroke-width="2"/>
<path d="M40,25 L150,90 L280,165" stroke="#E0B400" stroke-width="1.8"/>
<line x1="40" y1="25" x2="280" y2="165" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="150" y1="30" x2="150" y2="170" stroke-width="1" stroke-dasharray="2 2"/>
<g fill="currentColor" stroke="none" font-size="11">
<circle cx="40" cy="25" r="3"/><circle cx="280" cy="165" r="3"/><circle cx="150" cy="90" r="2.5"/>
<text x="20" y="20">L</text><text x="286" y="170">S</text><text x="154" y="104">X</text>
<text x="128" y="62">θ₁</text><text x="158" y="128">θ₂</text>
<text x="8" y="80">sand: speed v₁</text><text x="196" y="108">water: speed v₂</text>
</g>
</svg>
<figcaption>The fastest path L → X → S bends at the shoreline. The straight dashed line is shorter but slower.</figcaption>
</figure>

**Set-up:** L is a distance $a$ from the shoreline, S is $b$ from it, and they are $d$ apart along the shore. She enters the water at X, a distance $x$ along the shore.

$$t(x)=\frac{\sqrt{a^2+x^2}}{v_1}+\frac{\sqrt{b^2+(d-x)^2}}{v_2}$$

**Least time:** set $\dfrac{dt}{dx}=0$.

$$\frac{x}{v_1\sqrt{a^2+x^2}}=\frac{d-x}{v_2\sqrt{b^2+(d-x)^2}}$$

From the figure, the left fraction's $\dfrac{x}{\sqrt{a^2+x^2}}$ is $\sin\theta_1$ and the right one's is $\sin\theta_2$ (angles from the normal at X):

$$\boxed{\frac{\sin\theta_1}{v_1}=\frac{\sin\theta_2}{v_2}}$$

**The link to light:** with $v=c/n$ this becomes $n_1\sin\theta_1=n_2\sin\theta_2$, which is Snell's law. Light crossing from air into glass takes the path of least time, just like a sensible lifeguard: it bends towards the normal in the slower medium. (This is Fermat's principle of least time.)

</details>
