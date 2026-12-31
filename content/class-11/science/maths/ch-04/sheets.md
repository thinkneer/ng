# Ch 4 · Complex Numbers and Quadratic Equations — sheets

## Derivation sheet: The modulus of a product

*About 9 lines · 8 minutes · the shortest proof of the rule, with conjugates.*

**To prove:** $|zw|=|z|\,|w|$ for all complex numbers $z$ and $w.$

1. Start from the key of the chapter, used for the number $zw{:}$
$$|zw|^2=zw\cdot\overline{zw}$$
2. The conjugate goes through products: $\overline{zw}=\bar z\,\bar w.$
3. Multiplication is commutative, so sort the factors:
$$|zw|^2=(z\bar z)(w\bar w)$$
4. Use the key twice more:
$$|zw|^2=|z|^2\,|w|^2$$
5. Moduli are never negative, so the square roots are equal:
$$\boxed{|zw|=|z|\,|w|}$$

**Marks examiners look for:** $z\bar z=|z|^2$ named · the conjugate of a product · the sorting of the factors · the reason why the root may be taken.

**In real numbers:** with $z=a+ib{,}$ $w=c+id$ line 4 reads

$$\begin{aligned}&(ac-bd)^2+(ad+bc)^2\\&=(a^2+b^2)(c^2+d^2)\end{aligned}$$

Diophantus used such number tricks, and in 628 Brahmagupta stated a more general rule of this kind, long before anyone wrote an $i.$

## Derivation sheet: Times i is a quarter turn

*About 8 lines and a figure · 7 minutes · school geometry only.*

**To prove:** the arrow of $iz$ is as long as the arrow of $z$ and stands at right angles to it, turned anticlockwise.

<figure class="fig">
<svg viewBox="0 0 330 204" role="img" aria-label="3 + i becomes −1 + 3i after a quarter turn" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M36,170L36,38" stroke-width="1" stroke-opacity="0.13"/><path d="M80,170L80,38" stroke-width="1" stroke-opacity="0.13"/><path d="M124,170L124,38" stroke-width="1" stroke-opacity="0.13"/><path d="M168,170L168,38" stroke-width="1" stroke-opacity="0.13"/><path d="M212,170L212,38" stroke-width="1" stroke-opacity="0.13"/><path d="M256,170L256,38" stroke-width="1" stroke-opacity="0.13"/><path d="M300,170L300,38" stroke-width="1" stroke-opacity="0.13"/><path d="M36,170L300,170" stroke-width="1" stroke-opacity="0.13"/><path d="M36,126L300,126" stroke-width="1" stroke-opacity="0.13"/><path d="M36,82L300,82" stroke-width="1" stroke-opacity="0.13"/><path d="M36,38L300,38" stroke-width="1" stroke-opacity="0.13"/><path d="M36,170L313.5,170" stroke-opacity="0.55"/><path d="M308,167.6L313.5,170L308,172.4" stroke-opacity="0.55"/><path d="M124,170L124,24.5" stroke-opacity="0.55"/><path d="M121.6,30L124,24.5L126.4,30" stroke-opacity="0.55"/><text x="315.5" y="185" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="117" y="32.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M124,170L256,170L256,126Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M124,170L124,38L80,38Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M124,170L256,126" class="u" stroke-width="3"/><path d="M248,125.2L256,126L250.1,131.4" class="u" stroke-width="3"/><path d="M124,170L80,38" stroke="#E0B400" stroke-width="3"/><path d="M79.2,46L80,38L85.4,43.9" stroke="#E0B400" stroke-width="3"/><path d="M187.9,141.5L184.6,135L180.6,128.9L176,123.2L170.8,118L165.1,113.4L159,109.4L152.5,106.1L145.6,103.4L138.6,101.5L131.3,100.4L124,100L116.7,100.4L109.4,101.5" stroke-width="1.5"/><path d="M116.2,103.5L109.4,101.5L115.2,97.5" stroke-width="1.5"/><text x="262" y="120" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">z = 3 + i</text><text x="66" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">iz = −1 + 3i</text><text x="190" y="186" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="264" y="152" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="130" y="82" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3</text><text x="103" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="186" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">× i</text></svg>
<figcaption>The two shaded triangles have the same sides.</figcaption>
</figure>

1. Let $z=a+ib$ with $a,b>0{,}$ the point $P(a,b).$
2. Then $iz=ia+i^2b=-b+ia{,}$ the point $Q(-b,a).$
3. **Length:** $OQ^2=(-b)^2+a^2=OP^2{,}$ so $OQ=OP.$
4. **Angle:** the distance $PQ$ gives
$$\begin{aligned}PQ^2&=(a+b)^2+(b-a)^2\\&=2a^2+2b^2\\&=OP^2+OQ^2\end{aligned}$$
5. By the converse of the Pythagoras theorem $\angle POQ=\boxed{90^\circ}.$
6. **Direction:** $P$ lies in quadrant I and $Q$ in quadrant II, so the turn is anticlockwise.

**Marks examiners look for:** the point $(-b,a)$ · equal lengths · the converse of Pythagoras named · the direction.

**Go on:** steps 3 to 5 did not use $a,b>0.$ Check step 6 for a $z$ in quadrant II.

## Famous problem: The treasure and the lost gallows

George Gamow told this story in 1947. An old paper says: *On the island stand an oak, a pine and a gallows. Walk from the gallows to the oak and count your steps. Turn right by a right angle, walk as many steps again, put a spike in the ground. Go back to the gallows. Walk to the pine and count. Turn left by a right angle, walk as many steps, put a second spike. Dig half way between the spikes.* A young man finds the island, the oak and the pine. The gallows has rotted away without a trace. He digs at random and leaves with nothing.

**Try on paper:** draw an oak and a pine, choose a gallows anywhere and follow the instructions with a set square. Then choose a second gallows. What do you notice? Can you prove it?

<figure class="fig">
<svg viewBox="0 0 330 226" role="img" aria-label="Oak at −1, pine at 1, a guessed gallows, two spikes and the treasure half way between them at i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56,198L56,42" stroke-width="1" stroke-opacity="0.13"/><path d="M108,198L108,42" stroke-width="1" stroke-opacity="0.13"/><path d="M160,198L160,42" stroke-width="1" stroke-opacity="0.13"/><path d="M212,198L212,42" stroke-width="1" stroke-opacity="0.13"/><path d="M264,198L264,42" stroke-width="1" stroke-opacity="0.13"/><path d="M56,198L264,198" stroke-width="1" stroke-opacity="0.13"/><path d="M56,146L264,146" stroke-width="1" stroke-opacity="0.13"/><path d="M56,94L264,94" stroke-width="1" stroke-opacity="0.13"/><path d="M56,42L264,42" stroke-width="1" stroke-opacity="0.13"/><path d="M56,146L277.5,146" stroke-opacity="0.55"/><path d="M272,143.6L277.5,146L272,148.4" stroke-opacity="0.55"/><path d="M160,198L160,28.5" stroke-opacity="0.55"/><path d="M157.6,34L160,28.5L162.4,34" stroke-opacity="0.55"/><text x="279.5" y="161" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="153" y="36.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M191.2,120L108,146L82,62.8" class="u" stroke-width="2"/><path d="M191.2,120L212,146L238,125.2" class="u" stroke-width="2" stroke-dasharray="6 4"/><path d="M82,62.8L238,125.2" stroke-opacity="0.6"/><circle cx="108" cy="146" r="5" fill="currentColor" stroke="none"/><circle cx="212" cy="146" r="5" fill="currentColor" stroke="none"/><circle cx="191.2" cy="120" r="5" fill="currentColor" stroke="none"/><circle cx="82" cy="62.8" r="5" class="uf" stroke="none"/><circle cx="238" cy="125.2" r="5" class="uf" stroke="none"/><circle cx="160" cy="94" r="7" fill="#E0B400" stroke="none"/><text x="108" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">oak −1</text><text x="212" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">pine 1</text><text x="182.2" y="118" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">gallows g</text><text x="91" y="64.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">spike 1</text><text x="247" y="127.2" font-size="12" text-anchor="start" fill="currentColor" stroke="none">spike 2</text><text x="170" y="82" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">treasure</text></svg>
<figcaption>One guess for the gallows. Full lines: by way of the oak. Dashed: by way of the pine.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

**Set up.** Put the oak at $-1{,}$ the pine at $1{,}$ and the gallows at an unknown complex number $g.$

**Oak.** The walk is the arrow $-1-g.$ A right turn is a multiplication by $-i.$ So the first spike is at

$$\begin{aligned}s_1&=-1-i(-1-g)\\&=-1+i+ig\end{aligned}$$

**Pine.** The walk is $1-g{,}$ a left turn is $\times\,i{:}$

$$s_2=1+i(1-g)=1+i-ig$$

**Half way:**

$$\frac{s_1+s_2}2=\frac{2i}2=\boxed{i}$$

**The unknown $g$ has cancelled.** The gallows does not matter! The treasure lies at $i{:}$ start half way between the trees, turn at right angles to the line oak–pine and go half the distance of the trees.

**What it shows.** Two multiplications by $\pm i$ replace a page of geometry. Had he known them, the young man could have started from any point he liked.

</details>

## Famous problem: Bombelli's bridge over the impossible

The cubic $x^3=15x+4$ has the root 4: $64=60+4.$ But the famous formula for cubic equations, printed by Cardano in 1545, gives

$$\begin{aligned}x=\ &\sqrt[3]{2+\sqrt{-121}}\\&+\sqrt[3]{2-\sqrt{-121}}\end{aligned}$$

<figure class="fig">
<svg viewBox="0 0 320 210" role="img" aria-label="The curve x cubed and the line 15x + 4 meet at x = 4" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,112L306,112" stroke-opacity="0.55"/><path d="M300.5,109.6L306,112L300.5,114.4" stroke-opacity="0.55"/><path d="M150,204L150,8" stroke-opacity="0.55"/><path d="M147.6,13.5L150,8L152.4,13.5" stroke-opacity="0.55"/><path d="M22,198.4L25.2,192.1L28.4,186.1L31.6,180.4L34.8,175L38,169.9L41.2,165.1L44.4,160.5L47.6,156.2L50.8,152.2L54,148.4L57.2,144.9L60.4,141.6L63.6,138.6L66.8,135.7L70,133.1L73.2,130.7L76.4,128.4L79.6,126.4L82.8,124.5L86,122.8L89.2,121.3L92.4,119.9L95.6,118.6L98.8,117.5L102,116.6L105.2,115.7L108.4,115L111.6,114.3L114.8,113.8L118,113.3L121.2,113L124.4,112.7L127.6,112.5L130.8,112.3L134,112.2L137.2,112.1L140.4,112L143.6,112L146.8,112L150,112L153.2,112L156.4,112L159.6,112L162.8,111.9L166,111.8L169.2,111.7L172.4,111.5L175.6,111.3L178.8,111L182,110.7L185.2,110.2L188.4,109.7L191.6,109L194.8,108.3L198,107.4L201.2,106.5L204.4,105.4L207.6,104.1L210.8,102.7L214,101.2L217.2,99.5L220.4,97.6L223.6,95.6L226.8,93.3L230,90.9L233.2,88.3L236.4,85.4L239.6,82.4L242.8,79.1L246,75.5L249.2,71.8L252.4,67.8L255.6,63.5L258.8,58.9L262,54.1L265.2,49L268.4,43.6L271.6,37.9L274.8,31.9L278,25.6L281.2,19L284.4,12" class="u" stroke-width="3"/><path d="M15.6,191.7L297.2,13.4" stroke-width="1.8"/><circle cx="278" cy="25.6" r="6" fill="#E0B400" stroke="none"/><path d="M278,25.6L278,112" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="278" y="128" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="196" y="56" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">15x + 4</text><text x="262" y="82" font-size="14" text-anchor="end" fill="currentColor" stroke="none">x³</text><circle cx="30.6" cy="182.2" r="4" fill="currentColor" stroke="none"/><circle cx="141.4" cy="112" r="4" fill="currentColor" stroke="none"/></svg>
<figcaption>Curve and line meet three times, so all three roots are real. (The height is drawn smaller than the width.)</figcaption>
</figure>

A true equation, a real root, and roots of negative numbers on the way to it. **Try on paper:** find a complex number of the form $2+bi$ whose cube is $2+11i.$ What happens in the sum?

<details><summary>Our worked solution</summary>

**The roots.** $\sqrt{-121}=11i.$ Look for $(2+bi)^3=2+11i.$

$$\begin{aligned}(2+bi)^3=\ &8-6b^2\\&+i(12b-b^3)\end{aligned}$$

Real parts: $8-6b^2=2$ gives $b=\pm1.$ Imaginary parts: $b=1$ gives $12-1=11.$ It fits, so

$$(2+i)^3=2+11i$$

**The other one.** Change every $i$ into $-i{:}$ $(2-i)^3=2-11i.$

**The sum.**

$$x=(2+i)+(2-i)=\boxed4$$

The imaginary parts cancel. They were a bridge: you walk over it and arrive on real ground.

**What it shows.** Quadratics alone never forced anyone to accept $\sqrt{-1}{:}$ one could say “no solution”. Here there **is** a solution, and the formula cannot reach it without complex numbers. Bombelli published the rules for them in 1572.

</details>

## Famous problem: Which numbers are sums of two squares?

$5=1+4{,}$ $13=4+9{,}$ $17=1+16.$ But 3, 7 and 11 are not sums of two squares.

**Try on paper:** (a) Write 65 as a sum of two squares in two ways, with complex numbers. (b) Do the same for 1105 = 5 × 13 × 17, in four ways. (c) Why can a number like 1003 never be one?

<figure class="fig">
<svg viewBox="0 0 320 230" role="img" aria-label="Quarter circle of radius root 65 through the points 1 8, 4 7, 7 4 and 8 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50,206L50,38" stroke-width="1" stroke-opacity="0.13"/><path d="M71,206L71,38" stroke-width="1" stroke-opacity="0.13"/><path d="M92,206L92,38" stroke-width="1" stroke-opacity="0.13"/><path d="M113,206L113,38" stroke-width="1" stroke-opacity="0.13"/><path d="M134,206L134,38" stroke-width="1" stroke-opacity="0.13"/><path d="M155,206L155,38" stroke-width="1" stroke-opacity="0.13"/><path d="M176,206L176,38" stroke-width="1" stroke-opacity="0.13"/><path d="M197,206L197,38" stroke-width="1" stroke-opacity="0.13"/><path d="M218,206L218,38" stroke-width="1" stroke-opacity="0.13"/><path d="M239,206L239,38" stroke-width="1" stroke-opacity="0.13"/><path d="M50,206L239,206" stroke-width="1" stroke-opacity="0.13"/><path d="M50,185L239,185" stroke-width="1" stroke-opacity="0.13"/><path d="M50,164L239,164" stroke-width="1" stroke-opacity="0.13"/><path d="M50,143L239,143" stroke-width="1" stroke-opacity="0.13"/><path d="M50,122L239,122" stroke-width="1" stroke-opacity="0.13"/><path d="M50,101L239,101" stroke-width="1" stroke-opacity="0.13"/><path d="M50,80L239,80" stroke-width="1" stroke-opacity="0.13"/><path d="M50,59L239,59" stroke-width="1" stroke-opacity="0.13"/><path d="M50,38L239,38" stroke-width="1" stroke-opacity="0.13"/><path d="M50,206L249.5,206" stroke-opacity="0.55"/><path d="M244,203.6L249.5,206L244,208.4" stroke-opacity="0.55"/><path d="M50,206L50,27.5" stroke-opacity="0.55"/><path d="M47.6,33L50,27.5L52.4,33" stroke-opacity="0.55"/><text x="251.5" y="221" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="43" y="35.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M219.3,206L218.4,188.3L215.6,170.8L211,153.7L204.7,137.1L196.6,121.3L187,106.5L175.8,92.7L163.3,80.2L149.5,69L134.7,59.4L118.9,51.3L102.3,45L85.2,40.4L67.7,37.6L50,36.7" stroke="#E0B400" stroke-width="3"/><path d="M50,206L71,38" stroke-width="1" stroke-opacity="0.35"/><circle cx="71" cy="38" r="5" class="uf" stroke="none"/><text x="80" y="35" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1, 8</text><path d="M50,206L134,59" stroke-width="1" stroke-opacity="0.35"/><circle cx="134" cy="59" r="5" class="uf" stroke="none"/><text x="143" y="56" font-size="12" text-anchor="start" fill="currentColor" stroke="none">4, 7</text><path d="M50,206L197,122" stroke-width="1" stroke-opacity="0.35"/><circle cx="197" cy="122" r="5" class="uf" stroke="none"/><text x="206" y="119" font-size="12" text-anchor="start" fill="currentColor" stroke="none">7, 4</text><path d="M50,206L218,185" stroke-width="1" stroke-opacity="0.35"/><circle cx="218" cy="185" r="5" class="uf" stroke="none"/><text x="227" y="182" font-size="12" text-anchor="start" fill="currentColor" stroke="none">8, 1</text></svg>
<figcaption>Points with whole coordinates at the distance √65 from 0.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

**(a)** $5=|1+2i|^2{,}$ $13=|2+3i|^2.$

$(1+2i)(2+3i)=-4+7i{,}$ so $65=4^2+7^2.$

$(1-2i)(2+3i)=8-i{,}$ so $65=8^2+1^2.$

**(b)** Multiply each of the two results by $4+i$ and by $4-i{,}$ since $17=|4\pm i|^2{:}$

$$\begin{aligned}(-4+7i)(4+i)&=-23+24i\\(-4+7i)(4-i)&=-9+32i\\(8-i)(4+i)&=33+4i\\(8-i)(4-i)&=31-12i\end{aligned}$$

So

$$\boxed{\begin{aligned}1105&=23^2+24^2\\&=9^2+32^2\\&=4^2+33^2\\&=12^2+31^2\end{aligned}}$$

**(c)** An even square leaves the rest 0 when divided by 4, an odd one the rest 1. A sum of two squares leaves 0, 1 or 2, never 3. But $1003=4\times250+3.$

**What it shows.** A question about whole numbers is answered by a walk through the complex plane.

</details>
