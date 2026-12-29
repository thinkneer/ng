# Ch 10 · Vector Algebra — sheets

## Derivation sheet: The three medians meet at one point

*About 12 lines · 7 minutes · one figure.*

**To prove:** in any triangle $ABC$, the three medians pass through one point $G$, which divides each of them in the ratio $2:1$ from the vertex.

<figure class="fig">
<svg viewBox="0 0 320 196" role="img" aria-label="Triangle A B C with its three medians meeting at G" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M150,18L26,170" class="u" stroke-width="2.4"/><path d="M26,170L290,170" class="u" stroke-width="2.4"/><path d="M290,170L150,18" class="u" stroke-width="2.4"/><path d="M150,18L158,170" stroke-width="1.4"/><circle cx="158" cy="170" r="3" fill="currentColor" stroke="none"/><path d="M26,170L220,94" stroke-width="1.4"/><circle cx="220" cy="94" r="3" fill="currentColor" stroke="none"/><path d="M290,170L88,94" stroke-width="1.4"/><circle cx="88" cy="94" r="3" fill="currentColor" stroke="none"/><circle cx="155.3" cy="119.3" r="5.5" fill="#E0B400" stroke="none"/><text x="164" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="14" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="304" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">C</text><text x="158" y="188" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">D</text><text x="171.3" y="111.3" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">G</text></svg>
<figcaption>D is the mid-point of BC. G is claimed to lie on all three medians.</figcaption>
</figure>

1. Take any origin. Let $\vec a,\vec b,\vec c$ be the position vectors of $A,B,C$.
2. $D$ is the mid-point of $BC$:
$$\vec d=\frac{\vec b+\vec c}{2}$$
3. Let $G$ divide $AD$ internally in the ratio $2:1$. By the section formula
$$\vec g=\frac{2\vec d+\vec a}{3}$$
4. Put in $\vec d$:
$$\boxed{\vec g=\frac{\vec a+\vec b+\vec c}{3}}$$
5. This answer treats $a,b,c$ alike. Start from $B$ or from $C$ instead, and the same point comes out.
6. So $G$ lies on all three medians, and cuts each in the ratio $2:1$.

**Marks examiners look for:** the mid-point · the section formula with the ratio stated · the symmetric result · the sentence in line 5.

**What to notice:** no coordinates, no special triangle, no angle. A result that does not change when you swap the letters needs to be proved only once.

## Derivation sheet: Two inequalities, one cosine

*About 10 lines · 6 minutes · no figure needed.*

**To prove:** for any two vectors, (i) $|\vec a\cdot\vec b|\le|\vec a||\vec b|$ and (ii) $|\vec a+\vec b|\le|\vec a|+|\vec b|$.

1. If either vector is $\vec0$, both sides agree at once. So let both be non-zero.
2. For (i):
$$|\vec a\cdot\vec b|=|\vec a||\vec b||\cos\theta|$$
3. Since $|\cos\theta|\le1$:
$$\boxed{|\vec a\cdot\vec b|\le|\vec a||\vec b|}$$
4. For (ii), square the length of the sum:
$$|\vec a+\vec b|^2=|\vec a|^2+2\,\vec a\cdot\vec b+|\vec b|^2$$
5. A number is never more than its modulus, so use (i):
$$\vec a\cdot\vec b\le|\vec a\cdot\vec b|\le|\vec a||\vec b|$$
6. Then
$$|\vec a+\vec b|^2\le\left(|\vec a|+|\vec b|\right)^2$$
7. Both lengths are non-negative, so take roots:
$$\boxed{|\vec a+\vec b|\le|\vec a|+|\vec b|}$$

**Marks examiners look for:** the zero case · $|\cos\theta|\le1$ · the squared sum opened · the reason the roots may be taken.

**What to notice:** (i) is named after Cauchy and Schwarz, (ii) is the triangle inequality. Equality in (ii) needs $\cos\theta=1$: both arrows point the same way, and $A,B,C$ are on one line.

## Famous problem: The treasure and the missing gallows

The physicist George Gamow told this puzzle in *One Two Three … Infinity* (1947).

*An old map says: on the island stand an oak, a pine and a gallows. Start at the gallows and walk to the oak, counting your steps. At the oak turn right through a right angle, walk the same number of steps, and drive in a spike. Go back to the gallows and walk to the pine, counting. At the pine turn left through a right angle, walk that many steps, and drive in a second spike. Dig half-way between the spikes. You reach the island. The oak and the pine are there. The gallows has rotted away without a trace. Can you still find the treasure?*

<figure class="fig">
<svg viewBox="0 0 330 136" role="img" aria-label="Oak and pine with the lost gallows; two spikes found by right-angle turns, and the treasure midway between them" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M144.8,64L104.9,106.7" stroke-width="1.6"/><path d="M100,112L103.2,102.7L109.1,108.2Z" fill="currentColor" stroke="none"/><path d="M144.8,64L221.8,108.4" stroke-width="1.6"/><path d="M228,112L218.2,111L222.2,104Z" fill="currentColor" stroke="none"/><path d="M100,112L58.4,73.2" class="u" stroke-width="2.6"/><path d="M52,67.2L63.4,71.1L56.7,78.3Z" class="uf" stroke="none"/><path d="M228,112L271.6,36.4" class="u" stroke-width="2.6"/><path d="M276,28.8L274.8,40.8L266.2,35.9Z" class="uf" stroke="none"/><path d="M52,67.2L276,28.8" stroke-width="1.4" stroke-dasharray="4 4"/><circle cx="100" cy="112" r="3.5" fill="currentColor" stroke="none"/><circle cx="228" cy="112" r="3.5" fill="currentColor" stroke="none"/><circle cx="144.8" cy="64" r="4" class="uf" stroke="none"/><circle cx="164" cy="48" r="6" fill="#E0B400" stroke="none"/><text x="100" y="130" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">oak</text><text x="228" y="130" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">pine</text><text x="150.8" y="92" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">gallows</text><text x="52" y="59.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">spike 1</text><text x="280" y="20.8" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">spike 2</text><text x="164" y="36" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">treasure</text></svg>
<figcaption>One possible place for the gallows. Try another on paper and see what the treasure does.</figcaption>
</figure>

**Try it on paper first:** mark an oak and a pine 8 cm apart. Choose any gallows, find the treasure, then choose another.

<details><summary>Our worked solution</summary>

Let $\vec a,\vec b,\vec g$ be the position vectors of the oak, the pine and the gallows. Write $R$ for "turn right through $90°$". Turning left is $-R$. Turning a sum is the same as turning each part.

You arrive at the oak along $\vec a-\vec g$. Turn right and walk on:

$$\vec s_1=\vec a+R(\vec a-\vec g)$$

You arrive at the pine along $\vec b-\vec g$. Turn left:

$$\vec s_2=\vec b-R(\vec b-\vec g)$$

The treasure is at the mid-point. Add the two and watch $\vec g$:

$$\boxed{\vec t=\frac{\vec a+\vec b}{2}+\frac12R(\vec a-\vec b)}$$

The gallows has cancelled. Start *anywhere* on the island and the same spot appears.

**Where to dig:** stand half-way between the trees, face from the pine towards the oak, turn right, and walk half the distance between them.

**What to notice:** calling the unknown point $\vec g$ and calculating as if you knew it is the whole trick. If a quantity does not matter, the algebra says so by itself.

</details>

## Famous problem: The angle inside methane

*A methane molecule has one carbon atom and four hydrogen atoms. The four bonds are equal and spread out as evenly as space allows. Chemistry books give the angle between any two bonds as $109.5°$. Where does that number come from?*

<figure class="fig">
<svg viewBox="0 0 300 226" role="img" aria-label="A cube with carbon at its centre and four hydrogens at alternate corners; two bonds make an angle of 109.5 degrees" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M116.4,152.6L116.4,36.6" stroke-width="1" stroke-opacity="0.45"/><path d="M116.4,152.6L232.4,152.6" stroke-width="1" stroke-opacity="0.45"/><path d="M116.4,152.6L67.6,187.4" stroke-width="1" stroke-opacity="0.45"/><path d="M116.4,36.6L232.4,36.6" stroke-width="1" stroke-opacity="0.45"/><path d="M116.4,36.6L67.6,71.4" stroke-width="1" stroke-opacity="0.45"/><path d="M232.4,152.6L232.4,36.6" stroke-width="1" stroke-opacity="0.45"/><path d="M232.4,152.6L183.6,187.4" stroke-width="1" stroke-opacity="0.45"/><path d="M232.4,36.6L183.6,71.4" stroke-width="1" stroke-opacity="0.45"/><path d="M67.6,187.4L67.6,71.4" stroke-width="1" stroke-opacity="0.45"/><path d="M67.6,187.4L183.6,187.4" stroke-width="1" stroke-opacity="0.45"/><path d="M67.6,71.4L183.6,71.4" stroke-width="1" stroke-opacity="0.45"/><path d="M183.6,187.4L183.6,71.4" stroke-width="1" stroke-opacity="0.45"/><path d="M150,112L183.6,71.4" stroke="#E0B400" stroke-width="3"/><path d="M150,112L67.6,187.4" class="u" stroke-width="3"/><path d="M150,112L232.4,152.6" class="u" stroke-width="3"/><path d="M150,112L116.4,36.6" stroke="#E0B400" stroke-width="3"/><circle cx="183.6" cy="71.4" r="7" class="uf" stroke="none"/><circle cx="67.6" cy="187.4" r="7" class="uf" stroke="none"/><circle cx="232.4" cy="152.6" r="7" class="uf" stroke="none"/><circle cx="116.4" cy="36.6" r="7" class="uf" stroke="none"/><circle cx="150" cy="112" r="9" fill="currentColor" stroke="none"/><text x="172" y="120" text-anchor="start" font-size="13" fill="currentColor" stroke="none">C</text><text x="195.6" y="76.4" text-anchor="start" font-size="13" fill="currentColor" stroke="none">H</text><text x="104.4" y="41.6" text-anchor="end" font-size="13" fill="currentColor" stroke="none">H</text><text x="55.6" y="192.4" text-anchor="end" font-size="13" fill="currentColor" stroke="none">H</text><text x="244.4" y="157.6" text-anchor="start" font-size="13" fill="currentColor" stroke="none">H</text><text x="145" y="84" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text></svg>
<figcaption>Put the carbon at the centre of a cube and a hydrogen at every other corner.</figcaption>
</figure>

**Try it on paper first:** give the cube side 2 and put the carbon at the origin. Write the position vectors of the four hydrogens. No protractor is needed.

<details><summary>Our worked solution</summary>

The corners are at $(\pm1,\pm1,\pm1)$. Take every other one:

$$\begin{aligned}\vec h_1&=\hat i+\hat j+\hat k\\ \vec h_2&=\hat i-\hat j-\hat k\\ \vec h_3&=-\hat i+\hat j-\hat k\\ \vec h_4&=-\hat i-\hat j+\hat k\end{aligned}$$

Each has length $\sqrt3$. Any two have the same dot product, for example

$$\vec h_1\cdot\vec h_2=1-1-1=-1$$

So

$$\cos\theta=\frac{-1}{\sqrt3\,\sqrt3}=-\frac13$$

$$\boxed{\theta=\cos^{-1}\left(-\frac13\right)\approx109.5°}$$

**A second way, without the cube.** Four equal bonds spread evenly balance: $\vec h_1+\vec h_2+\vec h_3+\vec h_4=\vec0$. Dot this with $\vec h_1$, taking unit lengths: $1+3\cos\theta=0$. The same $-\dfrac13$ falls out in one line.

**What to notice:** three arrows spread evenly in a plane give $1+2\cos\theta=0$, that is $120°$. The same angle is near every carbon in your body that holds four single bonds.

</details>
