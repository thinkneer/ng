## Derivation sheet: the curved surface of a cone, two ways

*About 12 lines and a figure · 8 minutes · the proof behind every cone question (2–5 marks).*

**To prove:** a right circular cone of base radius $r$ and slant height $l$ has curved surface area $\pi rl$, and total surface area $\pi r(l+r)$.

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="A right circular cone with height h, slant height l and radius r, and its curved surface unrolled into a sector of radius l whose arc is 2πr" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,150 L70,22 L120,150"/><path d="M20,150 A50,12 0 0 0 120,150"/><path d="M20,150 A50,12 0 0 1 120,150" stroke-dasharray="3 3" stroke-width="1"/><path d="M70,22 V150 H120" stroke-dasharray="4 3" stroke-width="1"/><path d="M70,142 H78 V150" stroke-width="1"/><path d="M70,22 L120,150" class="u" stroke-width="2.5"/><path d="M245,24 L325.4,54.5 A86,86 0 0 1 164.6,54.5 Z" class="uf" fill-opacity="0.15"/><path d="M325.4,54.5 A86,86 0 0 1 164.6,54.5" stroke="#E0B400" stroke-width="2.5"/><path d="M245,24 L164.6,54.5" class="u" stroke-width="2.5"/><path d="M260.0,29.7 A16,16 0 0 1 230.0,29.7" stroke-width="1"/><path d="M134,90 H156 M150,85 L156,90 L150,95" stroke-width="1.2"/><g fill="currentColor" stroke="none"><text x="76" y="92" font-size="12" text-anchor="start" font-style="italic">h</text><text x="108" y="80" font-size="12" text-anchor="start" font-style="italic">l</text><text x="96" y="146" font-size="12" text-anchor="middle" font-style="italic">r</text><text x="245" y="54" font-size="11" text-anchor="middle">θ</text><text x="195" y="39" font-size="12" text-anchor="end" font-style="italic">l</text><text x="245" y="128" font-size="10" text-anchor="middle">arc = 2πr</text><text x="144" y="80" font-size="9" text-anchor="middle">unroll</text></g></svg>
<figcaption>Cut along a slant edge: the curved surface opens into a sector of radius $l$ whose arc is the base rim $2\pi r$.</figcaption>
</figure>

1. **Unroll.** Cut along one slant edge and flatten: a sector of a circle of radius $l$. Its arc was the rim of the base, so the arc length is $2\pi r$.
2. **Way 1, thin triangles.** Cut the sector into $n$ thin slices. Each is almost a triangle of height $l$ and base $b_k$, area $\tfrac12b_kl$.
3. Add them: $\tfrac12(b_1+b_2+\dots+b_n)\,l$. The bases together make the arc, $2\pi r$:
$$\text{CSA}=\tfrac12(2\pi r)\,l=\pi rl$$
4. **Way 2, the sector formula.** If the sector's angle is $\theta$, its arc is $\tfrac{\theta}{360}\times2\pi l$. Setting this equal to $2\pi r$ gives $\tfrac{\theta}{360}=\tfrac rl$.
5. The sector's area is $\tfrac{\theta}{360}\times\pi l^2=\tfrac rl\times\pi l^2=\pi rl$, the same answer.
6. **Total surface.** Add the base circle: $\pi rl+\pi r^2=\pi r(l+r)$.
$$\boxed{\text{CSA}=\pi rl,\ \text{TSA}=\pi r(l+r)}$$
7. **Bonus:** the sector's angle is $\theta=\tfrac rl\times360°$. A cone with $r=5$, $l=13$ unrolls into a sector of about $138°$.

**Marks examiners look for:** the sector's arc equal to $2\pi r$ · the thin-triangle sum or the sector-area step · $l$, not $h$, in the result · the base added only for the total surface.

## Famous problem: the can that uses the least metal

A drinks company wants a closed can holding $330\ \text{cm}^3$ and wants to spend as little metal as possible. Should the can be tall and thin, or short and wide?

*Try it on paper first: for radii 2, 3, 4, 5 and 6 cm, find the height that gives 330 cm³ and the total surface.*

<details><summary>Our worked solution</summary>

For a radius $r$, the height is $h=\dfrac{330}{\pi r^2}$, and the metal is
$$S=2\pi r^2+\frac{660}{r}$$

| radius (cm) | height (cm) | metal (cm²) |
|---|---|---|
| 2 | 26.3 | 355 |
| 3 | 11.7 | 277 |
| 4 | 6.6 | 266 |
| 5 | 4.2 | 289 |
| 6 | 2.9 | 336 |

The metal falls and then rises: thin cans waste metal on the long side, wide cans on the big ends. The least is near $r=3.7$ cm, where $h\approx7.5$ cm: **the height equals the diameter**, and $S\approx264\ \text{cm}^2$. (Proving that $h=2r$ is exactly best needs a little more algebra, met in Class 11.)

Real drink cans are taller than this, about 12 cm, because the ends are made of thicker metal, the can must fit a hand and a machine, and the top is narrowed. Mathematics finds the ideal; engineering adds the real costs. Slide the volume in the *best can* graph of the notes and watch the lowest point move.

</details>

## Famous problem: Kepler's oranges

In 1611 Johannes Kepler wondered how tightly balls can be packed. A greengrocer stacks oranges in staggered layers. Before trying that, answer a simpler question: **if balls are stacked in a plain grid, each sitting on the one below, what fraction of the box do they fill, whatever their size?**

*Try it on paper first: draw one ball inside the smallest cube that holds it.*

<details><summary>Our worked solution</summary>

In a grid, every ball of radius $r$ has its own cube of side $2r$. So the fraction of the box filled is the same as for one ball in its cube:
$$\frac{\tfrac43\pi r^3}{(2r)^3}=\frac{\pi}{6}\approx0.524$$

**About 52%, for marbles, oranges or planets alike**: the radius cancels. Almost half of a grid-packed box is air.

Staggered layers, each ball in a dip of the layer below, fill about 74% ($\pi/\sqrt{18}$). Kepler guessed nothing beats that. Thomas Hales proved him right in 1998 (published 2005), and a computer-checked proof was finished in 2014, more than 400 years after the question. So 1 000 oranges in a grid need a box about $1000\div0.52\approx1900$ orange-volumes big; staggered, only about 1 350.

</details>
