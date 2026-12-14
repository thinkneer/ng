## Derivation sheet: the angle at the centre is double

*About 12 lines · 7 minutes · the proof school papers ask most often in this chapter (5 marks).*

**To prove:** an arc AB subtends at the centre O twice the angle it subtends at any point D on the rest of the circle: $\angle AOB=2\angle ADB$.

<figure class="fig">
<svg viewBox="0 0 300 214" role="img" aria-label="Arc AB subtends angle 2 theta at the centre O and theta at D on the circle; DO extended meets the arc at E" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="105" r="82" class="u" stroke-width="2"/><path d="M82.8,152.0 L142.9,23.3 L217.2,152.0" stroke-width="2"/><path d="M82.8,152.0 L150,105 L217.2,152.0" stroke="#E0B400" stroke-width="2.2"/><path d="M142.9,23.3 L157.1,186.7" stroke-dasharray="5 4"/><path d="M151.9,38.9 A18,18 0 0 1 135.3,39.6"/><path d="M162.3,113.6 A15,15 0 0 1 137.7,113.6"/><circle cx="150" cy="105" r="2.5" fill="currentColor" stroke="none"/><circle cx="157.1" cy="186.7" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="72.2" y="163.5">A</text><text x="227.8" y="163.5">B</text><text x="141.7" y="14.4">D</text><text x="158.3" y="203.6">E</text><text x="164" y="99">O</text><text x="139.9" y="57.3">θ</text><text x="130" y="133">2θ</text></g></svg>
<figcaption>Join D to O and extend it to E. OA = OB = OD.</figcaption>
</figure>

1. **Construction.** Join DO and extend it to meet the circle at E.
2. **Two isosceles triangles.** OA = OD (radii), so $\angle OAD=\angle ODA$. OB = OD, so $\angle OBD=\angle ODB$.
3. **Exterior angle of △OAD.** $\angle AOE=\angle OAD+\angle ODA=2\angle ODA$.
4. **Exterior angle of △OBD.** $\angle BOE=\angle OBD+\angle ODB=2\angle ODB$.
5. **Add (E on arc AB).**
$$\angle AOB=2(\angle ODA+\angle ODB)$$
$$\boxed{\angle AOB=2\angle ADB}$$
6. **Other case (E outside arc AB).** Steps 3 and 4 still hold; subtract instead: $\angle AOB=\angle AOE-\angle BOE=2(\angle ADE-\angle BDE)=2\angle ADB$.
7. **Two corollaries.** Every point of the same segment sees AB at $\tfrac12\angle AOB$, so angles in the same segment are equal. If AB is a diameter, $\angle AOB=180^\circ$ and $\angle ADB=90^\circ$.

**Marks examiners look for:** the figure with DO extended; OA = OB = OD stated as radii; the exterior-angle step in both triangles; adding (or subtracting) the two parts; the final statement.

## Famous problem: Find the centre of a broken plate

An archaeologist digs up a curved piece of a round clay plate and wants to know how big the whole plate was. **With a ruler, find the plate's radius from the piece alone.**

**Try it on paper first:** draw a chord across the piece. Which line through it must pass through the centre?

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 300 232" role="img" aria-label="A broken piece of a round plate: chord AB across it, the midpoint M, and the perpendicular MT up to the rim of height h" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M64.0,77.1 A150,150 0 0 1 236.0,77.1" class="u" stroke-width="3"/><path d="M64.0,77.1 L236.0,77.1" stroke-width="2"/><path d="M150.0,50.0 L150,215" stroke-dasharray="5 4"/><path d="M150.0,77.1 L150.0,50.0" stroke="#E0B400" stroke-width="2.5"/><path d="M157.0,77.1 L157.0,70.1 L150.0,70.1" stroke-width="1"/><circle cx="64.0" cy="77.1" r="2.5" fill="currentColor" stroke="none"/><circle cx="236.0" cy="77.1" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="54.0" y="81.1">A</text><text x="246.0" y="81.1">B</text><text x="160" y="91.1" font-size="11">M</text><text x="160" y="44.0" font-size="11">T</text><text x="162" y="65.1">h</text><text x="150" y="222" font-size="10">centre lies on this line</text></g></svg>
<figcaption>The perpendicular bisector of any chord passes through the centre.</figcaption>
</figure>

**Where the centre is.** Draw any chord AB across the piece and its perpendicular bisector: the centre is on that line (the perpendicular bisector of a chord passes through the centre). A second chord and its bisector cross the first bisector at the centre.

**The radius by measuring.** Let the chord be $c$ and the height of the arc above its midpoint be $h$ (MT in the figure). The centre is $r-h$ below M, so in the right triangle with hypotenuse $r$:
$$r^2=(r-h)^2+\left(\tfrac c2\right)^2$$
$$0=-2rh+h^2+\tfrac{c^2}4$$
$$\boxed{r=\dfrac{h^2+(c/2)^2}{2h}}$$

**Example.** A chord of 24 cm with the rim 6 cm above its midpoint: $r=\dfrac{36+144}{12}=15$ cm, so the plate was 30 cm across.

**What it teaches:** the theorem "the perpendicular bisector of a chord passes through the centre" is how wheels, plates, arches and pipes are measured from a part. Engineers call $h$ the *sagitta*, Latin for arrow.
</details>

## Famous problem: Brahmagupta's quadrilateral in a circle

In 628 CE Brahmagupta gave a rule for the area of a quadrilateral whose corners lie on a circle. **A cyclic quadrilateral has sides 6, 8, 8 and 6 cm in order. Find its area, first using only this chapter, then by his rule.**

**Try it on paper first:** the quadrilateral is a kite. Which two angles are equal, and what must they add up to?

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 300 215" role="img" aria-label="A kite ABCD with sides 6, 8, 8, 6 drawn in a circle; diagonal AC is a diameter and the angles at B and D are right angles" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="110" r="80" class="u" stroke-width="2"/><path d="M70.0,110.0 L127.6,33.2 L230.0,110.0 L127.6,186.8 Z" stroke-width="2"/><path d="M70.0,110.0 L230.0,110.0" stroke-dasharray="5 4"/><path d="M122.8,39.6 L129.2,44.4 L134.0,38.0" stroke-width="1"/><path d="M122.8,180.4 L129.2,175.6 L134.0,182.0" stroke-width="1"/><circle cx="150" cy="110" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="58.0" y="114.0">A</text><text x="242.0" y="114.0">C</text><text x="121.6" y="25.200000000000003">B</text><text x="121.6" y="202.8">D</text><text x="84.0" y="51.2" font-size="11">6</text><text x="200.0" y="51.2" font-size="11">8</text><text x="150" y="104" font-size="11">10</text></g></svg>
<figcaption>AB = AD = 6 cm, CB = CD = 8 cm. Diagonal AC is a diameter.</figcaption>
</figure>

**This chapter alone.** Triangles ABC and ADC are congruent (SSS: 6, 8 and AC common), so $\angle B=\angle D$. In a cyclic quadrilateral $\angle B+\angle D=180^\circ$, so each is $90^\circ$, and AC is a diameter (angle in a semicircle). Then
$$AC=\sqrt{6^2+8^2}=10\text{ cm}$$
$$\text{Area}=2\times\tfrac12\times6\times8=\boxed{48\text{ cm}^2}$$

**Brahmagupta's rule.** With $s$ = half the perimeter, area $=\sqrt{(s-a)(s-b)(s-c)(s-d)}$. Here $s=14$:
$$\sqrt{8\times6\times6\times8}=\sqrt{2304}=48\text{ cm}^2$$
The two answers agree.

**What it teaches:** the cyclic-quadrilateral rule turned an unknown shape into two right triangles. Brahmagupta's rule (not in your syllabus) works only for quadrilaterals that are cyclic; Heron's formula for triangles is its special case with one side zero.
</details>
