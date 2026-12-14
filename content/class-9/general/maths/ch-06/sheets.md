## Derivation sheet: the area of a circle is πr²

*About 10 lines · 6 minutes · the reason behind the formula, often asked as a 2–3 mark "show that".*

**To prove:** a circle of radius $r$ has area $\pi r^2$.

<figure class="fig">
<svg viewBox="0 0 320 244" role="img" aria-label="A circle cut into 12 equal slices; the slices laid head to tail make a shape close to a parallelogram" fill="none" stroke="currentColor" stroke-width="1.5"><g><path d="M160,62 L210,62 A50,50 0 0 0 203.3,37 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L203.3,37 A50,50 0 0 0 185,18.7 Z" stroke-width="1"/><path d="M160,62 L185,18.7 A50,50 0 0 0 160,12 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L160,12 A50,50 0 0 0 135,18.7 Z" stroke-width="1"/><path d="M160,62 L135,18.7 A50,50 0 0 0 116.7,37 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L116.7,37 A50,50 0 0 0 110,62 Z" stroke-width="1"/><path d="M160,62 L110,62 A50,50 0 0 0 116.7,87 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L116.7,87 A50,50 0 0 0 135,105.3 Z" stroke-width="1"/><path d="M160,62 L135,105.3 A50,50 0 0 0 160,112 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L160,112 A50,50 0 0 0 185,105.3 Z" stroke-width="1"/><path d="M160,62 L185,105.3 A50,50 0 0 0 203.3,87 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L203.3,87 A50,50 0 0 0 210,62 Z" stroke-width="1"/><circle cx="160" cy="62" r="50" class="u" stroke-width="2"/></g><g><path d="M82.9,135 L70,183.3 A50,50 0 0 0 95.9,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M95.9,185 L82.9,136.7 A50,50 0 0 1 108.8,136.7 Z" stroke-width="1"/><path d="M108.8,135 L95.9,183.3 A50,50 0 0 0 121.8,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M121.8,185 L108.8,136.7 A50,50 0 0 1 134.7,136.7 Z" stroke-width="1"/><path d="M134.7,135 L121.8,183.3 A50,50 0 0 0 147.6,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M147.6,185 L134.7,136.7 A50,50 0 0 1 160.6,136.7 Z" stroke-width="1"/><path d="M160.6,135 L147.6,183.3 A50,50 0 0 0 173.5,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M173.5,185 L160.6,136.7 A50,50 0 0 1 186.5,136.7 Z" stroke-width="1"/><path d="M186.5,135 L173.5,183.3 A50,50 0 0 0 199.4,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M199.4,185 L186.5,136.7 A50,50 0 0 1 212.4,136.7 Z" stroke-width="1"/><path d="M212.4,135 L199.4,183.3 A50,50 0 0 0 225.3,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M225.3,185 L212.4,136.7 A50,50 0 0 1 238.2,136.7 Z" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="64" y="165" text-anchor="end">r</text><text x="154.1" y="203">base ≈ half of 2πr = πr</text></g></g><g><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="160" y="232">area ≈ base × height = πr × r = πr²</text></g></g></svg>
<figcaption>Twelve equal slices laid head to tail: base about πr, height r.</figcaption>
</figure>

1. **Cut** the circle into $n$ equal slices (sectors), $n$ even.
2. **Lay them head to tail**, alternate slices pointing up and down. Half the arcs make the top edge and half the bottom edge.
3. **The edges.** Each edge is half the circumference: $\tfrac12\times2\pi r=\pi r$. The slanting sides are radii, so the height is close to $r$.
4. **Thinner slices.** As $n$ grows, the arcs flatten and the slant straightens: the shape becomes a parallelogram.
5. **Area of the parallelogram.**
$$\text{base}\times\text{height}=\pi r\times r$$
$$\boxed{A=\pi r^2}$$
6. **Archimedes' form.** The same area is a right triangle with legs $r$ and $C$: $\tfrac12\times C\times r=\tfrac12\times2\pi r\times r=\pi r^2$.

**Marks examiners look for:** the figure of slices; each long edge $=\pi r$ with the reason (half the circumference); height $r$; base × height; the boxed result.

## Famous problem: A rope round the Earth

A rope is tied tightly round the Earth's equator, about 40 000 km long. Now make it just **1 metre longer** and lift it evenly all round, so it floats above the ground at the same height everywhere. Could a cat crawl under it? Guess first, then work it out on paper.

<details><summary>Our worked solution</summary>

Let the Earth's radius be $R$ and the new radius $R+h$. The rope's length goes from $2\pi R$ to $2\pi(R+h)$, so

$$2\pi(R+h)-2\pi R=1\text{ m}$$
$$2\pi h=1$$
$$h=\frac{1}{2\pi}\approx0.16\text{ m}$$

A gap of about **16 cm**, enough for a cat. The surprise is that $R$ has **cancelled**: the answer is the same for a football, the Earth or the Sun. This is exactly why the stagger on a running track does not depend on the radius of the bend: one lane further out adds $2\pi w$ per full circle, whatever the circle.

</details>

## Famous problem: The stagger on a small school track

A school has room only for a 200 m track, with bends much tighter than an Olympic track. Lanes are 1.22 m wide. Does a 200 m race there need a **smaller** stagger between neighbouring lanes than on a 400 m track? And a 400 m race?

<figure class="fig">
<svg viewBox="0 0 320 176" role="img" aria-label="A running track with four lanes; the starting marks on the bend are staggered, the finish line is common" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M110,50 H210 A34,34 0 0 1 210,118 H110 A34,34 0 0 1 110,50 Z" class="u" stroke-width="2"/><path d="M110,40 H210 A44,44 0 0 1 210,128 H110 A44,44 0 0 1 110,40 Z" stroke-width="1"/><path d="M110,30 H210 A54,54 0 0 1 210,138 H110 A54,54 0 0 1 110,30 Z" stroke-width="1"/><path d="M110,20 H210 A64,64 0 0 1 210,148 H110 A64,64 0 0 1 110,20 Z" stroke-width="1"/><path d="M110,10 H210 A74,74 0 0 1 210,158 H110 A74,74 0 0 1 110,10 Z" class="u" stroke-width="2"/><path d="M210,118 V158" stroke="#E0B400" stroke-width="3"/><path d="M80.6,67 L71.9,62" stroke="#E0B400" stroke-width="2.5"/><path d="M66.4,77.9 L56.5,76.5" stroke="#E0B400" stroke-width="2.5"/><path d="M57.6,97.1 L47.9,99.5" stroke="#E0B400" stroke-width="2.5"/><path d="M58.2,121.6 L50.1,127.5" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="160" y="82">finish line</text><text x="160" y="96">is the same for all</text><text x="232" y="152" text-anchor="start">finish</text><text x="8" y="150" text-anchor="start">staggered</text><text x="8" y="164" text-anchor="start">starts</text><text x="160" y="26">one lap of the inside lane = 400 m</text></g></svg>
<figcaption>Starts move forward lane by lane; the finish line is common.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

A semicircular bend of radius $r$ is $\pi r$ long. One lane further out it is $\pi(r+w)$. The extra is

$$\pi(r+w)-\pi r=\pi w$$
$$\approx3.14\times1.22\approx3.83\text{ m}$$

and $r$ has cancelled: **every bend adds about 3.83 m per lane**, on a tight track or a wide one. So the stagger is not smaller.

- 200 m race on the 400 m track: one bend, stagger 3.83 m per lane.
- 200 m race on the 200 m track: one lap, two bends, stagger 7.67 m per lane.
- 400 m race on the 200 m track: two laps, four bends, stagger about 15.3 m per lane: **bigger**, not smaller.

Tight bends do not change the extra length per bend; only the **number** of bends does.

</details>
