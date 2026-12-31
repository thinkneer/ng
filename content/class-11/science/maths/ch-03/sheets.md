# Ch 3 · Trigonometric Functions — sheets

## Derivation sheet: cos (x + y) from two equal chords

*About 10 lines and a figure · 8 minutes · all other formulas of the chapter follow from this one.*

**To prove:** $\cos(x+y)=\cos x\cos y-\sin x\sin y$ for all real $x$ and $y$.

<figure class="fig">
<svg viewBox="0 0 310 218" role="img" aria-label="Unit circle with four points. The chords P1P3 and P2P4 both span the angle x plus y" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,112L226,112" stroke-opacity="0.35"/><path d="M220.6,109.5L226,112L220.6,114.5"/><path d="M120,210L120,12" stroke-opacity="0.35"/><path d="M117.5,17.4L120,12L122.5,17.4"/><circle cx="120" cy="112" r="84" stroke-opacity="0.35"/><path d="M120,112L112.7,28.3L204,112Z" fill="#E0B400" fill-opacity="0.25" stroke="none"/><path d="M120,112L184.3,58L168.2,180.8Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M120,112L184.3,58"/><circle cx="184.3" cy="58" r="4" fill="currentColor" stroke="none"/><path d="M120,112L112.7,28.3"/><circle cx="112.7" cy="28.3" r="4" fill="currentColor" stroke="none"/><path d="M120,112L168.2,180.8"/><circle cx="168.2" cy="180.8" r="4" fill="currentColor" stroke="none"/><path d="M120,112L204,112"/><circle cx="204" cy="112" r="4" fill="currentColor" stroke="none"/><path d="M112.7,28.3L204,112" stroke="#E0B400" stroke-width="3"/><path d="M184.3,58L168.2,180.8" class="u" stroke-width="3"/><path d="M144,112L144,110.7L143.9,109.4L143.7,108.2L143.4,106.9L143.1,105.6L142.8,104.4L142.3,103.2L141.8,102L141.3,100.8L140.6,99.7L139.9,98.6L139.2,97.6L138.4,96.6"/><path d="M143,92.7L141.9,91.5L140.8,90.4L139.6,89.3L138.4,88.3L137.1,87.3L135.7,86.5L134.4,85.7L132.9,84.9L131.5,84.3L130,83.7L128.5,83.2L126.9,82.8L125.4,82.5L123.8,82.2L122.2,82.1L120.6,82L119,82L117.4,82.1"/><path d="M144,112L144,113.3L143.9,114.6L143.7,115.8L143.5,117.1L143.2,118.3L142.8,119.5L142.3,120.8L141.8,121.9L141.3,123.1L140.7,124.2L140,125.3L139.3,126.3L138.5,127.3L137.6,128.3L136.7,129.2L135.8,130.1L134.8,130.9L133.8,131.7"/><text x="153.8" y="103.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="135.7" y="78.1" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><text x="152.4" y="135.9" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">−y</text><text x="192.3" y="56" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₁ (cos x, sin x)</text><text x="103.7" y="26.3" font-size="12" text-anchor="end" fill="currentColor" stroke="none">P₂ at x + y</text><text x="176.2" y="190.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₃ (cos y, −sin y)</text><text x="211" y="105" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₄ (1, 0)</text></svg>
<figcaption>Both triangles have the angle x + y between two radii. So the two chords are equal.</figcaption>
</figure>

1. On the unit circle take
$$\begin{aligned}&P_1(\cos x,\sin x)\\&P_2(\cos(x+y),\sin(x+y))\\&P_3(\cos y,-\sin y)\\&P_4(1,0)\end{aligned}$$
2. The angle from $OP_3$ to $OP_1$ is $x-(-y)=x+y$. The angle from $OP_4$ to $OP_2$ is $x+y$, too.
3. All four radii are 1. So the triangles $P_1OP_3$ and $P_2OP_4$ are congruent, and $P_1P_3=P_2P_4$.
4. Distance formula:
$$\begin{aligned}P_1P_3^2=\ &(\cos x-\cos y)^2\\&+(\sin x+\sin y)^2\end{aligned}$$
5. Multiply out and use $\sin^2+\cos^2=1$ twice:
$$\begin{aligned}P_1P_3^2=2-2(&\cos x\cos y\\&-\sin x\sin y)\end{aligned}$$
6. In the same way
$$\begin{aligned}P_2P_4^2&=(\cos(x+y)-1)^2+\sin^2(x+y)\\&=2-2\cos(x+y)\end{aligned}$$
7. The two are equal:
$$\boxed{\begin{aligned}\cos(x+y)=\ &\cos x\cos y\\&-\sin x\sin y\end{aligned}}$$

**Marks examiners look for:** the four points with their coordinates · the reason why the chords are equal · both squares multiplied out · the last comparison.

**Next:** put $-y$ for $y$, then $\frac\pi2-x$ for $x$. Write all four formulas in four lines.

## Derivation sheet: The exact value of sin 18°

*About 9 lines · 7 minutes · Bhaskara II knew this value in the twelfth century.*

**To prove:** $\sin18^\circ=\dfrac{\sqrt5-1}4$.

1. Let $\theta=18^\circ$. Then $5\theta=90^\circ$, so 2θ = 90° − 3θ.
2. Take the sine on both sides: $\sin2\theta=\cos3\theta$.
3. Double and triple angle:
$$2\sin\theta\cos\theta=4\cos^3\theta-3\cos\theta$$
4. $\cos18^\circ\ne0$, so divide by $\cos\theta$:
$$2\sin\theta=4\cos^2\theta-3$$
5. Put $\cos^2\theta=1-\sin^2\theta$ and $s=\sin\theta$:
$$4s^2+2s-1=0$$
6. Quadratic formula: $s=\dfrac{-2\pm\sqrt{20}}8=\dfrac{-1\pm\sqrt5}4$.
7. $18^\circ$ is in quadrant I, so $s>0$:
$$\boxed{\sin18^\circ=\frac{\sqrt5-1}4}$$

**Marks examiners look for:** 2θ = 90° − 3θ · why you may divide by $\cos\theta$ · the quadratic in $\sin\theta$ · the reason for the plus sign.

**A check:** the value is about 0.309. Then $\cos36^\circ=1-2\sin^218^\circ=\dfrac{\sqrt5+1}4$, about 0.809. The two differ by exactly $\dfrac12$.

## Famous problem: How large is the Earth?

Over 2200 years ago Eratosthenes, librarian in Alexandria, heard that at noon on midsummer day the Sun stood straight above Syene in the south: it shone to the bottom of a well. At the same hour a pole in Alexandria threw a shadow. The Sun's rays made an angle of $\frac1{50}$ of a full turn with the pole. **Try on paper:** the two towns are about 800 km apart (a rounded modern figure). Find the angle in degrees and in radians, and then the radius of the Earth.

<figure class="fig">
<svg viewBox="0 0 270 206" role="img" aria-label="Parallel rays of the Sun on a round Earth: straight down at S, slanting at A by the angle at the centre" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="90" cy="130" r="70"/><circle cx="90" cy="130" r="3" fill="currentColor" stroke="none"/><path d="M90,130L90,36"/><path d="M90,130L143.9,53"/><path d="M130.2,72.7L126.9,70.5L123.5,68.6L120.1,66.8L116.5,65.2L112.9,63.8L109.2,62.7L105.4,61.7L101.6,61L97.8,60.4L93.9,60.1L90,60" stroke="#E0B400" stroke-width="5"/><path d="M100.3,115.3L99.5,114.7L98.6,114.2L97.7,113.7L96.8,113.3L95.9,113L94.9,112.7L94,112.4L93,112.2L92,112.1L91,112L90,112"/><text x="98" y="104" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">θ</text><path d="M90,4L90,30"/><path d="M92.5,24.6L90,30L87.5,24.6"/><path d="M143.9,4L143.9,30"/><path d="M146.5,24.6L143.9,30L141.4,24.6"/><text x="100" y="24" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">Sun</text><text x="64" y="58" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">S</text><text x="136" y="94" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="80" y="150" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><path d="M143.9,53L143.9,53"/><text x="112" y="54" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">l</text><path d="M143.9,30L143.9,94.7" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="151.9" y="60" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">the same θ here</text></svg>
<figcaption>Not to scale. At S the Sun is overhead, at A a pole throws a shadow.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

**The angle.** The rays are practically parallel. So the angle at the pole is equal to the angle at the centre of the Earth (alternate angles):

$$\theta=\frac{360^\circ}{50}=7.2^\circ=\frac{2\pi}{50}\text{ rad}$$

that is about 0.126 radian.

**The radius.** The road is an arc: $l=r\theta$, so

$$r=\frac l\theta=\frac{800\times50}{2\pi}\approx\boxed{6370\text{ km}}$$

The circumference is $50\times800=40\,000$ km.

**What it shows.** The mean radius is 6371 km. Our 800 km is rounded to fit, and how good his own figure was depends on the length of his unit, the stadion, which is disputed. The idea is beyond dispute: one shadow, one distance and $l=r\theta$ measure a planet.

**Go on:** how long would the shadow of a 2 m pole have been in Alexandria? $2\tan7.2^\circ\approx0.25$ m.

</details>

## Famous problem: Why Aryabhata's radius is 3438

Around 499 Aryabhata gave the differences of 24 half chords (jya) for steps of $3^\circ45'$. They begin

$$\begin{gathered}225,\ 224,\ 222,\ 219,\\215,\ 210,\ 205,\ 199,\dots\end{gathered}$$

<figure class="fig">
<svg viewBox="0 0 260 184" role="img" aria-label="A chord like a bowstring; its upper half is the jya" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M140.2,168.9L143.8,162.9L146.9,156.8L149.8,150.5L152.3,144.1L154.5,137.5L156.3,130.8L157.8,124.1L158.9,117.2L159.6,110.4L160,103.5L160,96.5L159.6,89.6L158.9,82.8L157.8,75.9L156.3,69.2L154.5,62.5L152.3,55.9L149.8,49.5L146.9,43.2L143.8,37.1L140.2,31.1"/><path d="M30,100L140.2,31.1"/><path d="M30,100L140.2,168.9"/><path d="M30,100L160,100" stroke-opacity="0.35"/><path d="M140.2,31.1L140.2,100" stroke="#E0B400" stroke-width="3"/><path d="M140.2,100L140.2,168.9"/><text x="135.2" y="88" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none">jyā</text><text x="66" y="94" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><path d="M54,100L54,98.7L53.9,97.3L53.7,96L53.4,94.7L53.1,93.4L52.7,92.1L52.2,90.9L51.6,89.6L51,88.4L50.4,87.3"/><text x="84" y="60" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">R</text><text x="182" y="60" font-size="12" text-anchor="start" fill="currentColor" stroke="none">chord</text><text x="182" y="76" font-size="11" text-anchor="start" fill="currentColor" stroke="none">(bowstring)</text><path d="M180,72L143.2,128" stroke-width="0.8" stroke-opacity="0.6"/></svg>
<figcaption>The Greeks used the whole string, the Indian astronomers half of it.</figcaption>
</figure>

The radius of his circle is 3438. **Try on paper:** (a) Add the first eight numbers. Which angle have you reached, and what should its jya be? (b) Where does the odd number 3438 come from? (c) Why is the first number exactly 225, although $3^\circ45'=225'$ is an **angle**?

<details><summary>Our worked solution</summary>

**(a)** $225+224+222+219=890$ and $215+210+205+199=829$, together 1719. Eight steps are $8\times3^\circ45'=30^\circ$, and

$$3438\,\sin30^\circ=1719$$

It fits exactly.

**(b)** He measured the circle in minutes of arc: $360\times60=21600$ units round. Then the radius is

$$\frac{21600}{2\pi}\approx3438$$

In other words, 3438 minutes are **one radian**: $57.3^\circ\times60$.

**(c)** Arc and radius now have the same unit, as in radian measure. For a small angle the half chord is almost as long as its arc. The arc is 225 units long, and

$$3438\,\sin3^\circ45'\approx224.86$$

rounded 225.

**What it shows.** Measuring lengths and angles with one unit is the idea of the radian. The table used it more than a thousand years before the word existed. In Chapter 12 the same fact returns: $\dfrac{\sin x}x$ comes close to 1 for small $x$.

</details>

## Famous problem: Three cosines and an eighth

$\cos20^\circ$, $\cos40^\circ$ and $\cos80^\circ$ have no simple exact values. Yet their product is exactly $\dfrac18$. Richard Feynman heard this as a boy from a friend called Morrie and never forgot it. **Try on paper:** first check it with decimals. Then find a proof, and a similar product with more factors.

<details><summary>Our worked solution</summary>

**Decimals:** $0.9397\times0.7660\times0.1736\approx0.1250$.

**Idea.** Each angle is twice the one before. $\sin x\cos x=\frac12\sin2x$ turns a cosine into the sine of the doubled angle. All that is missing is a sine at the start. So multiply the product $P$ by $\sin20^\circ$:

$$\begin{aligned}\sin20^\circ P&=\tfrac12\sin40^\circ\cos40^\circ\cos80^\circ\\&=\tfrac14\sin80^\circ\cos80^\circ\\&=\tfrac18\sin160^\circ\end{aligned}$$

And $\sin160^\circ=\sin20^\circ$. Hence $\boxed{P=\frac18}$.

**In general** the same steps give

$$\cos x\cos2x\cos4x=\frac{\sin8x}{8\sin x}$$

A clean number appears whenever $\sin8x=\pm\sin x$. For four factors take $x=24^\circ$: $16x=384^\circ=360^\circ+24^\circ$, so

$$\cos24^\circ\cos48^\circ\cos96^\circ\cos192^\circ=\frac1{16}$$

**What it shows:** the missing factor is often the key. Multiply by it, and the whole product folds up.

</details>
