# Ch 11 · Three Dimensional Geometry — sheets

## Derivation sheet: The shortest distance between two skew lines

*About 14 lines · 8 minutes · one figure.*

**To prove:** for the skew lines $\vec r=\vec a_1+\lambda\vec b_1$ and $\vec r=\vec a_2+\mu\vec b_2$,

$$d=\left|\frac{(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)}{|\vec b_1\times\vec b_2|}\right|$$

<figure class="fig">
<svg viewBox="0 0 330 184" role="img" aria-label="Two skew lines with given points S and T, the dashed join ST and the shortest segment PQ" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,140L300,158" class="u" stroke-width="2.8"/><path d="M40,62L300,20" stroke-width="2.8"/><path d="M60,142.6L250,28.1" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M160,149L160,42.6" stroke="#E0B400" stroke-width="4"/><circle cx="60" cy="142.6" r="4" fill="currentColor" stroke="none"/><circle cx="250" cy="28.1" r="4" fill="currentColor" stroke="none"/><circle cx="160" cy="149" r="4" fill="currentColor" stroke="none"/><circle cx="160" cy="42.6" r="4" fill="currentColor" stroke="none"/><text x="60" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">S</text><text x="258" y="50" text-anchor="start" font-size="13" fill="currentColor" stroke="none">T</text><text x="160" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">P</text><text x="160" y="32" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Q</text><text x="300" y="178" text-anchor="end" font-size="13" fill="currentColor" stroke="none">direction b₁</text><text x="30" y="46" text-anchor="start" font-size="13" fill="currentColor" stroke="none">direction b₂</text></svg>
<figcaption>S and T are the given points. PQ is the segment we want.</figcaption>
</figure>

1. Let $S$ (position vector $\vec a_1$) be on the first line and $T$ (position vector $\vec a_2$) on the second.
2. Let $PQ$ be the shortest segment, $P$ on the first line and $Q$ on the second. It is perpendicular to both lines. If it were not, moving one end along its line would shorten it.
3. So $PQ$ is parallel to $\vec b_1\times\vec b_2$. This is not $\vec0$, because the lines are not parallel. A unit vector along $PQ$ is
$$\hat n=\frac{\vec b_1\times\vec b_2}{|\vec b_1\times\vec b_2|}$$
4. Go from $S$ to $T$ the long way: 
$$\overrightarrow{ST}=\overrightarrow{SP}+\overrightarrow{PQ}+\overrightarrow{QT}$$
5. Take the dot product with $\hat n$. $SP$ lies along $\vec b_1$ and $QT$ along $\vec b_2$, so both of those products are zero:
$$\overrightarrow{ST}\cdot\hat n=\overrightarrow{PQ}\cdot\hat n=\pm d$$
6. Put in $\overrightarrow{ST}=\vec a_2-\vec a_1$ and take the modulus:
$$\boxed{d=\left|\frac{(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)}{|\vec b_1\times\vec b_2|}\right|}$$

**Marks examiners look for:** the figure · why $PQ$ is perpendicular to both · the unit vector · the projection · the modulus.

**What to notice:** steps 4 and 5 never ask where $P$ and $Q$ are. The unknown parts are at right angles to $\hat n$, so they vanish by themselves.

## Derivation sheet: One line, four diagonals of a cube

*About 10 lines · 7 minutes · one figure.*

**To prove:** if a line makes angles $\alpha,\beta,\gamma,\delta$ with the four diagonals of a cube, then

$$\cos^2\alpha+\cos^2\beta+\cos^2\gamma+\cos^2\delta=\frac43$$

<figure class="fig">
<svg viewBox="0 0 260 196" role="img" aria-label="A cube with its four space diagonals and one more line through a corner" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M100,150L100,54" stroke-width="1.1"/><path d="M100,150L196,150" stroke-width="1.1"/><path d="M100,150L58,182" stroke-width="1.1"/><path d="M100,54L196,54" stroke-width="1.1"/><path d="M100,54L58,86" stroke-width="1.1"/><path d="M196,150L196,54" stroke-width="1.1"/><path d="M196,150L154,182" stroke-width="1.1"/><path d="M196,54L154,86" stroke-width="1.1"/><path d="M58,182L58,86" stroke-width="1.1"/><path d="M58,182L154,182" stroke-width="1.1"/><path d="M58,86L154,86" stroke-width="1.1"/><path d="M154,182L154,86" stroke-width="1.1"/><path d="M100,150L154,86" class="u" stroke-width="2.6"/><path d="M58,182L196,54" class="u" stroke-width="2.6"/><path d="M196,150L58,86" class="u" stroke-width="2.6"/><path d="M100,54L154,182" class="u" stroke-width="2.6"/><path d="M100,150L149.2,38.2" stroke="#E0B400" stroke-width="2.6"/><path d="M152.8,30L153.3,41.2L144.2,37.1Z" fill="#E0B400" stroke="none"/><circle cx="100" cy="150" r="4" fill="currentColor" stroke="none"/><text x="96" y="140" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="160.8" y="38" text-anchor="start" font-size="13" fill="currentColor" stroke="none">l, m, n</text></svg>
<figcaption>The four long diagonals of a cube, and any line you like (gold).</figcaption>
</figure>

1. Put one corner at $O$ with the edges, of length $a$, along the axes.
2. The four diagonals have direction ratios $1,1,1$; $\ -1,1,1$; $\ 1,-1,1$; $\ 1,1,-1$. Each set has length $\sqrt3$.
3. Let the line have direction cosines $l,m,n$. Then
$$\begin{aligned}\cos^2\alpha&=\tfrac13(l+m+n)^2\\ \cos^2\beta&=\tfrac13(-l+m+n)^2\\ \cos^2\gamma&=\tfrac13(l-m+n)^2\\ \cos^2\delta&=\tfrac13(l+m-n)^2\end{aligned}$$
4. Open the squares and add. Each of $l^2,m^2,n^2$ comes four times. The term $2lm$ comes twice with $+$ and twice with $-$, and so do $2mn$ and $2nl$. They cancel.
5. So the sum is
$$\frac43\left(l^2+m^2+n^2\right)$$
6. And $l^2+m^2+n^2=1$:
$$\boxed{\begin{aligned}\cos^2\alpha&+\cos^2\beta+\cos^2\gamma\\&+\cos^2\delta=\frac43\end{aligned}}$$

**Marks examiners look for:** the four sets of ratios · the four cosines · the cancelling said clearly · the use of $l^2+m^2+n^2=1$.

**What to notice:** for three axes the sum is 1; for four diagonals it is $\frac43$. In both, it is the number of lines divided by 3. Lines spread evenly in space share out a direction fairly.

## Famous problem: The spider and the fly

The puzzle maker Henry Dudeney printed this in an English newspaper, the *Weekly Dispatch*, in June 1903.

*A room is 30 feet long, 12 feet wide and 12 feet high. A spider sits in the middle of one end wall, 1 foot from the ceiling. A fly sits in the middle of the opposite end wall, 1 foot from the floor, and does not move. The spider can only crawl. What is the shortest way to the fly?*

**Try it on paper first:** straight up, along the ceiling and down gives $1+30+11=42$ feet. You can do better. Unfold the room like a cardboard box.

<details><summary>Our worked solution</summary>

A shortest path over flat walls becomes a *straight line* when the walls are laid flat. But a box can be unfolded in several ways, and each gives a different straight line. The best one is this:

<figure class="fig">
<svg viewBox="0 0 312 204" role="img" aria-label="The room unfolded: end wall, ceiling, side wall, floor and other end wall, with one straight gold line from spider to fly" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="8" width="62.4" height="62.4" stroke-width="1.1"/><rect x="76.4" y="8" width="156" height="62.4" stroke-width="1.1"/><rect x="76.4" y="70.4" width="156" height="62.4" stroke-width="1.1"/><rect x="76.4" y="132.8" width="156" height="62.4" stroke-width="1.1"/><rect x="232.4" y="132.8" width="62.4" height="62.4" stroke-width="1.1"/><path d="M71.2,39.2L237.6,164" stroke="#E0B400" stroke-width="3"/><circle cx="71.2" cy="39.2" r="4.5" class="uf" stroke="none"/><circle cx="237.6" cy="164" r="4.5" fill="currentColor" stroke="none"/><text x="42.6" y="62.6" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">end wall</text><text x="180.4" y="23.6" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">ceiling</text><text x="190.8" y="91.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">side wall</text><text x="123.2" y="174.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">floor</text><text x="265.7" y="190" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">end wall</text><text x="50.4" y="31.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">spider</text><text x="261" y="153.6" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">fly</text></svg>
<figcaption>End wall, ceiling, side wall, floor, end wall: the path touches five of the six faces.</figcaption>
</figure>

Count in feet on the flat drawing.

- Along the room: $1$ on the first wall, $30$ for the length, $1$ on the last wall. That is $32$.
- Across: $6$ from the middle of the ceiling to its edge, $12$ down the side wall, $6$ to the middle of the floor. That is $24$.

$$\sqrt{32^2+24^2}=\sqrt{1600}$$

$$\boxed{40\text{ feet}}$$

Unfolding only four faces gives $\sqrt{37^2+17^2}=\sqrt{1658}\approx40.7$ feet, a little longer.

**And if the spider could fly?** Then it would use this chapter: steps of $30$, $0$ and $10$ give $\sqrt{900+100}\approx31.6$ feet.

**What to notice:** "shortest" depends on where you are allowed to go. Through the air it is one line, with one point and one direction. On the walls you must first find the right flat picture.

</details>

## Famous problem: Two paths cross, so do the planes collide?

*Two aircraft fly level at 10 km a minute. On the map their paths cross. In kilometres, with $t$ in minutes,*

$$\begin{aligned}A&=(8t,\ 6t,\ 10)\\ B&=(-16+8t,\ 48-6t,\ 10.3)\end{aligned}$$

*(a) What is the shortest distance between the two paths? (b) How close do the two aircraft come?*

<figure class="fig">
<svg viewBox="0 0 330 214" role="img" aria-label="Two flight paths crossing on a map, with the positions of both aircraft each minute; when one is at the crossing the other is far away" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M110,196L318,88" class="u" stroke-width="2.4"/><path d="M26.8,23.2L318,174.4" stroke-width="2.4"/><circle cx="110" cy="196" r="4" class="uf" stroke="none"/><circle cx="151.6" cy="174.4" r="4" class="uf" stroke="none"/><circle cx="193.2" cy="152.8" r="4" class="uf" stroke="none"/><circle cx="234.8" cy="131.2" r="4" class="uf" stroke="none"/><circle cx="276.4" cy="109.6" r="4" class="uf" stroke="none"/><circle cx="318" cy="88" r="4" class="uf" stroke="none"/><circle cx="26.8" cy="23.2" r="4" fill="currentColor" stroke="none"/><circle cx="68.4" cy="44.8" r="4" fill="currentColor" stroke="none"/><circle cx="110" cy="66.4" r="4" fill="currentColor" stroke="none"/><circle cx="151.6" cy="88" r="4" fill="currentColor" stroke="none"/><circle cx="193.2" cy="109.6" r="4" fill="currentColor" stroke="none"/><circle cx="234.8" cy="131.2" r="4" fill="currentColor" stroke="none"/><path d="M276.4,109.6L193.2,109.6" stroke="#E0B400" stroke-width="2.6" stroke-dasharray="5 4"/><text x="100" y="200" text-anchor="end" font-size="13" fill="currentColor" stroke="none">A</text><text x="28.8" y="15.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="234.8" y="101.6" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">16 km</text><text x="284.4" y="127.6" text-anchor="start" font-size="13" fill="currentColor" stroke="none">t = 4</text><text x="183.2" y="125.6" text-anchor="end" font-size="13" fill="currentColor" stroke="none">t = 4</text></svg>
<figcaption>The map, with a dot for every minute. At t = 4 the two are level, 16 km apart.</figcaption>
</figure>

**Try it on paper first:** guess whether the two answers are the same.

<details><summary>Our worked solution</summary>

**(a) The paths.** Directions $8,6,0$ and $8,-6,0$. Both are level, so the common perpendicular is vertical. One path is at height 10 km and the other at 10.3 km:

$$\boxed{d=0.3\text{ km}}$$

On the map they cross at $(24,18)$.

**(b) The aircraft.** Now both must be taken at the *same* time $t$. The step from $A$ to $B$ is

$$(-16,\ 48-12t,\ 0.3)$$

Its square is $256+(48-12t)^2+0.09$. This is least when $48-12t=0$, at $t=4$:

$$\boxed{\sqrt{256.09}\approx16.0\text{ km}}$$

$A$ passes the crossing at $t=3$. $B$ passes it at $t=5$. Two minutes is 20 km of flying.

**What to notice:** for the paths we used two letters, $\lambda$ and $\mu$, because each may be stopped anywhere. For the aircraft there is one clock, so one letter. That is exactly why, in this chapter, two *lines* need two parameters. If $B$ set out two minutes earlier, only the 0.3 km of height would keep them apart. That is why controllers give crossing aircraft different heights.

</details>
