## Derivation sheet: The distance formula

*About 8 lines and one figure · 5 minutes · the proof a 3- or 5-mark question asks for.*

**To prove:** the distance between $A(x_1,\,y_1)$ and $B(x_2,\,y_2)$ is
$$AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$

<figure class="fig">
<svg viewBox="0 0 300 200" role="img" aria-label="Points A and B on a coordinate plane; C is level with A and directly below B, making a right angle at C" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M30,180 H290 M40,190 V10" stroke-width="1"/>
<path d="M80,150 H240 V40" stroke-dasharray="5 4"/>
<path d="M228,150 V138 H240" stroke-width="1"/>
<path d="M80,150 L240,40" class="u" stroke-width="2"/>
<path d="M80,150 V180 M240,150 V180 M40,150 H80 M40,40 H240" stroke-dasharray="2 4" stroke-width="0.8"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="72" y="144" text-anchor="end">A(x₁, y₁)</text><text x="246" y="36">B(x₂, y₂)</text>
<text x="246" y="162">C(x₂, y₁)</text><text x="160" y="166" text-anchor="middle">x₂ − x₁</text>
<text x="248" y="100">y₂ − y₁</text><text x="80" y="194" text-anchor="middle">x₁</text>
<text x="240" y="194" text-anchor="middle">x₂</text><text x="32" y="154" text-anchor="end">y₁</text>
<text x="32" y="44" text-anchor="end">y₂</text><text x="286" y="194" text-anchor="end">x</text>
</g>
</svg>
<figcaption>C is level with A and directly below B, so angle ACB = 90°.</figcaption>
</figure>

1. **Make a right angle.** Draw a horizontal line through A and a vertical line through B; they meet at $C(x_2,\,y_1)$, and $\angle ACB=90^\circ$.
2. **Horizontal leg.** A and C have the same $y$, so $AC=|x_2-x_1|$.
3. **Vertical leg.** C and B have the same $x$, so $CB=|y_2-y_1|$.
4. **Baudhāyana–Pythagoras** in right triangle ACB:
$$AB^2=AC^2+CB^2$$
5. Squaring removes the absolute-value bars:
$$AB^2=(x_2-x_1)^2+(y_2-y_1)^2$$
6. A length is positive, so take the positive root:
$$\boxed{AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}}$$

**Marks examiners look for:** a figure with C and the right angle marked; both legs written as coordinate differences; the theorem named; the final formula boxed. Special case to state: from the origin, $\sqrt{x^2+y^2}$.

## Famous problem: Heron's walk to the river

A house stands at $A(1,\,3)$ and a water tank at $B(9,\,5)$; a straight river runs along the x-axis, and 1 unit is 100 m. Every morning someone walks from the house to the river, fills a bucket, and carries it to the tank. **Where on the bank should they fill the bucket so that the whole walk is as short as possible?**

Heron of Alexandria (about 60 CE) solved a puzzle of this kind while studying how light bounces off a mirror.

**Try it on paper first:** work out the total walk for P at (1, 0), (5, 0) and (9, 0). Which is shortest? Is there a better point?

<details><summary>Our worked solution</summary>

**Trial points.** For $P(1,0)$: $3+\sqrt{89}\approx12.43$. For $P(5,0)$: $5+\sqrt{41}\approx11.40$. For $P(9,0)$: $\sqrt{73}+5\approx13.54$. The middle is better, but is it best?

**The trick: reflect the tank.** Let $B'(9,\,-5)$ be the image of B in the river (the x-axis). Every point P on the river is the same distance from B and from B′, so
$$AP+PB=AP+PB'.$$

**Straight is shortest.** $AP+PB'$ is a path from A to B′ that touches the river. The shortest path between two points is a straight line, so the best P is where segment AB′ crosses the x-axis.

**Find P.** From $A(1,3)$ to $B'(9,-5)$ the line goes 8 across and 8 down, so 1 down for each 1 across. It drops 3 (to the river) after 3 across:
$$\boxed{P(4,\,0)}$$

**Shortest walk:**
$$AB'=\sqrt{8^2+8^2}=8\sqrt2\approx11.31\text{ units}\approx1131\text{ m}$$

Check: $AP=\sqrt{18}\approx4.24$ and $PB=\sqrt{50}\approx7.07$; the sum is 11.31, less than every trial.

**Why it matters:** at the best point the two paths make equal angles with the river, exactly like light reflecting off a mirror. Light "chooses" the shortest path too.

</details>
