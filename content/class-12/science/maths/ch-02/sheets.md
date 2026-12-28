# Ch 2 · Inverse Trigonometric Functions — sheets

## Derivation sheet: The sine inverse and the cosine inverse add up to a right angle

*About 8 lines · 5 minutes · true for negative numbers too, where no triangle can be drawn.*

**To prove:** $\sin^{-1}x+\cos^{-1}x=\dfrac\pi2$ for every $x\in[-1,1]$.

<figure class="fig">
<svg viewBox="0 0 324 220" role="img" aria-label="Inverse sine and inverse cosine on one pair of axes; at every x their heights add up to pi by 2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,142L262,142" stroke-width="1"/><path d="M140,4L140,216" stroke-width="1"/><path d="M52,76L228,76" stroke="#E0B400" stroke-width="3"/><path d="M52,208L52.2,205.3L52.7,202.7L53.6,200.1L54.8,197.4L56.3,194.8L58.2,192.1L60.4,189.5L62.9,186.9L65.7,184.2L68.8,181.6L72.2,178.9L75.9,176.3L79.8,173.7L83.9,171L88.3,168.4L92.8,165.8L97.6,163.1L102.5,160.5L107.6,157.8L112.8,155.2L118.1,152.6L123.5,149.9L129,147.3L134.5,144.6L140,142L145.5,139.4L151,136.7L156.5,134.1L161.9,131.4L167.2,128.8L172.4,126.2L177.5,123.5L182.4,120.9L187.2,118.2L191.7,115.6L196.1,113L200.2,110.3L204.1,107.7L207.8,105.1L211.2,102.4L214.3,99.8L217.1,97.1L219.6,94.5L221.8,91.9L223.7,89.2L225.2,86.6L226.4,83.9L227.3,81.3L227.8,78.7L228,76" class="u" stroke-width="2.4"/><path d="M228,142L227.8,139.4L227.3,136.7L226.4,134.1L225.2,131.4L223.7,128.8L221.8,126.2L219.6,123.5L217.1,120.9L214.3,118.2L211.2,115.6L207.8,113L204.1,110.3L200.2,107.7L196.1,105.1L191.7,102.4L187.2,99.8L182.4,97.1L177.5,94.5L172.4,91.9L167.2,89.2L161.9,86.6L156.5,83.9L151,81.3L145.5,78.7L140,76L134.5,73.4L129,70.7L123.5,68.1L118.1,65.5L112.8,62.8L107.6,60.2L102.5,57.6L97.6,54.9L92.8,52.3L88.3,49.6L83.9,47L79.8,44.4L75.9,41.7L72.2,39.1L68.8,36.4L65.7,33.8L62.9,31.2L60.4,28.5L58.2,25.9L56.3,23.2L54.8,20.6L53.6,18L52.7,15.3L52.2,12.7L52,10.1" stroke-width="2"/><path d="M192.8,142L192.8,76" stroke-width="1" stroke-dasharray="4 3"/><circle cx="192.8" cy="115" r="3.6" fill="currentColor" stroke="none"/><circle cx="192.8" cy="103.1" r="3.6" fill="currentColor" stroke="none"/><text x="236" y="80" text-anchor="start" font-size="13" fill="currentColor" stroke="none">sum = π/2</text><text x="50" y="30.1" text-anchor="end" font-size="14" fill="currentColor" stroke="none">cos⁻¹x</text><text x="74" y="214" text-anchor="start" font-size="14" fill="currentColor" stroke="none">sin⁻¹x</text><text x="192.8" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="134" y="14.1" text-anchor="end" font-size="13" fill="currentColor" stroke="none">π</text><text x="232" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="48" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text></svg>
<figcaption>At every x the two heights add up to the same gold level. Where one curve rises, the other falls by as much.</figcaption>
</figure>

1. Let $\sin^{-1}x=\theta$. Then
$$\sin\theta=x,\qquad-\dfrac\pi2\le\theta\le\dfrac\pi2$$
2. The cosine of the complement is the sine of the angle:
$$\cos\left(\dfrac\pi2-\theta\right)=\sin\theta=x$$
3. Is this angle at home for $\cos^{-1}$? From step 1, multiply by $-1$ and add $\dfrac\pi2$:
$$0\le\dfrac\pi2-\theta\le\pi$$
4. So $\dfrac\pi2-\theta$ is in $[0,\pi]$ and has cosine $x$. That is exactly what $\cos^{-1}x$ means:
$$\cos^{-1}x=\dfrac\pi2-\theta=\dfrac\pi2-\sin^{-1}x$$
5. Therefore
$$\boxed{\sin^{-1}x+\cos^{-1}x=\dfrac\pi2}$$

**Marks examiners look for:** the range of $\theta$ in step 1 · step 3, which shows that the new angle is at home · the conclusion in terms of $x$.

**What to notice:** steps 1, 2, 3 and 4 are the plan of every proof in this chapter: name the angle, use an identity, check the home, go back to $x$. Repeat them for $\tan^{-1}x+\cot^{-1}x$.

## Famous problem: Where should you stand?

In 1471 the astronomer Regiomontanus asked where a thing hung high up looks largest. Stand too far away and it looks small. Stand too close and you see it at a slant. Somewhere between is the best place.

<figure class="fig">
<svg viewBox="0 0 340 178" role="img" aria-label="An eye at distance x looks up at a picture whose lower edge is a and upper edge is b above eye level" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,150L310,150" stroke-width="1" stroke-dasharray="4 3"/><path d="M250,150L250,24" stroke-width="1"/><path d="M250,102L250,30" stroke="#E0B400" stroke-width="7"/><path d="M40,150L250,102" class="u" stroke-width="2.4"/><path d="M40,150L250,30" class="u" stroke-width="2.4"/><circle cx="40" cy="150" r="3.6" fill="currentColor" stroke="none"/><path d="M100.4,136.2L100.3,135.4L100.1,134.7L99.9,134L99.7,133.2L99.5,132.5L99.3,131.8L99,131.1L98.8,130.3L98.6,129.6L98.3,128.9L98,128.2L97.8,127.5L97.5,126.8L97.2,126.1L96.9,125.4L96.6,124.7L96.3,124L95.9,123.3L95.6,122.6L95.3,121.9L94.9,121.2L94.6,120.6L94.2,119.9L93.8,119.2" stroke="#E0B400" stroke-width="3"/><text x="121" y="125" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">θ</text><text x="40" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">eye</text><text x="145" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="258" y="71" text-anchor="start" font-size="13" fill="currentColor" stroke="none">picture</text><path d="M300,150L300,150" /><text x="258" y="130" text-anchor="start" font-size="15" fill="currentColor" stroke="none">a</text><text x="322" y="96" text-anchor="start" font-size="15" fill="currentColor" stroke="none">b</text><path d="M314,30L314,150" stroke-width="1"/><path d="M309,30L319,30" stroke-width="1"/><path d="M309,150L319,150" stroke-width="1"/></svg>
<figcaption>The lower edge is a metres above your eye and the upper edge b metres above it. You stand x metres from the wall.</figcaption>
</figure>

**Try it on paper.** (a) Write $\theta$ as a difference of two inverse tangents. (b) Find $\tan\theta$ in terms of $x$, $a$ and $b$. (c) Without calculus, find the $x$ that makes $\theta$ largest. (d) A picture's edges are 0.9 m and 2.5 m above your eye. Where do you stand?

<details><summary>Our worked solution</summary>

**(a)** The two lines of sight make angles with the horizontal whose tangents are $\dfrac bx$ and $\dfrac ax$. So

$$\theta=\tan^{-1}\dfrac bx-\tan^{-1}\dfrac ax$$

**(b)** Use $\tan(A-B)$ and multiply top and bottom by $x$:

$$\tan\theta=\dfrac{\frac bx-\frac ax}{1+\frac{ab}{x^2}}=\dfrac{b-a}{x+\frac{ab}x}$$

**(c)** $\theta$ is acute, and $\tan$ rises on the acute angles. So $\theta$ is largest when the bottom, $x+\dfrac{ab}x$, is smallest. Now

$$x+\dfrac{ab}x=\left(\sqrt x-\sqrt{\dfrac{ab}x}\right)^2+2\sqrt{ab}$$

The square is never negative, and it is 0 when $x^2=ab$. So

$$\boxed{x=\sqrt{ab}}$$

**(d)** $x=\sqrt{0.9\times2.5}=\sqrt{2.25}=1.5$ m. There $\tan\theta=\dfrac{1.6}{3}$, so $\theta$ is about 28°.

**Check:** at 0.75 m or at 3 m the bottom is 3.75, not 3. Then $\tan\theta=\dfrac{1.6}{3.75}$, and $\theta$ is only about 23°.

**The idea:** an angle that depends on a distance is an inverse tangent. You will meet this problem again in Application of Derivatives.

</details>

## Famous problem: Three squares and a right angle

Three equal squares stand in a row. From one top corner, lines run to three bottom corners. They make the angles $\alpha$, $\beta$ and $\gamma$ with the base. Martin Gardner made this puzzle famous in his column on mathematical games.

<figure class="fig">
<svg viewBox="0 0 342 146" role="img" aria-label="Left: three squares with lines to three corners making angles alpha, beta and gamma. Right: a right isosceles triangle on a grid shows that beta plus gamma is 45 degrees" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="30" width="56" height="56" stroke-width="1"/><rect x="76" y="30" width="56" height="56" stroke-width="1"/><rect x="132" y="30" width="56" height="56" stroke-width="1"/><path d="M188,30L132,86" class="u" stroke-width="2.4"/><path d="M188,30L76,86" class="u" stroke-width="1.6"/><path d="M188,30L20,86" stroke="#E0B400" stroke-width="3"/><text x="136" y="104" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">α</text><text x="80" y="104" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">β</text><text x="24" y="104" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">γ</text><text x="104" y="20" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">three equal squares</text><path d="M214,30L214,132" stroke-width="0.7" stroke-opacity="0.5"/><path d="M248,30L248,132" stroke-width="0.7" stroke-opacity="0.5"/><path d="M282,30L282,132" stroke-width="0.7" stroke-opacity="0.5"/><path d="M316,30L316,132" stroke-width="0.7" stroke-opacity="0.5"/><path d="M214,30L316,30" stroke-width="0.7" stroke-opacity="0.5"/><path d="M214,64L316,64" stroke-width="0.7" stroke-opacity="0.5"/><path d="M214,98L316,98" stroke-width="0.7" stroke-opacity="0.5"/><path d="M214,132L316,132" stroke-width="0.7" stroke-opacity="0.5"/><path d="M214,98L282,64L316,132L214,98" class="u" stroke-width="2.4"/><path d="M272.2,68.9L277.1,78.8L286.9,73.8" /><path d="M244,98L244,97.4L244,96.8L243.9,96.3L243.9,95.7L243.9,95.1L243.8,94.5L243.7,94L243.6,93.4L243.5,92.8L243.4,92.2L243.3,91.7L243.2,91.1L243.1,90.5L242.9,90L242.7,89.4L242.6,88.9L242.4,88.3L242.2,87.8L242,87.2L241.8,86.7L241.6,86.2L241.3,85.6L241.1,85.1L240.8,84.6" stroke-width="2.4"/><path d="M248.2,109.4L248.3,108.9L248.4,108.5L248.6,108L248.7,107.5L248.8,107.1L249,106.6L249.1,106.1L249.2,105.7L249.3,105.2L249.4,104.7L249.5,104.2L249.5,103.8L249.6,103.3L249.7,102.8L249.7,102.3L249.8,101.9L249.8,101.4L249.9,100.9L249.9,100.4L249.9,99.9L250,99.4L250,99L250,98.5L250,98" stroke="#E0B400" stroke-width="3"/><text x="256" y="92" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">β</text><text x="262" y="111" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">γ</text><text x="206" y="102" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="280" y="57" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="324" y="136" text-anchor="start" font-size="13" fill="currentColor" stroke="none">C</text></svg>
<figcaption>Left: the puzzle. Right: the second solution, on squared paper.</figcaption>
</figure>

**Try it on paper.** (a) Write $\alpha$, $\beta$ and $\gamma$ as inverse tangents. (b) Show that $\alpha+\beta+\gamma=\dfrac\pi2$. (c) Show it again with the grid on the right, using no trigonometry.

<details><summary>Our worked solution</summary>

**(a)** The height is one square, and the bases are one, two and three squares. So

$$\alpha=\tan^{-1}1,\ \ \beta=\tan^{-1}\tfrac12,\ \ \gamma=\tan^{-1}\tfrac13$$

**(b)** $\alpha=\dfrac\pi4$. For the other two,

$$\tan(\beta+\gamma)=\dfrac{\frac12+\frac13}{1-\frac16}=1$$

$\beta$ and $\gamma$ are each less than $\dfrac\pi4$, so their sum is between 0 and $\dfrac\pi2$. Hence $\beta+\gamma=\dfrac\pi4$, and all three make $\dfrac\pi2$.

**(c)** On the grid, $OA$ goes 2 across and 1 up, so it makes $\beta$ with the level line. $OC$ goes 3 across and 1 down, so it makes $\gamma$. The angle $AOC$ is $\beta+\gamma$.

By Pythagoras, $OA^2=2^2+1^2=5$, $AC^2=1^2+2^2=5$ and $OC^2=3^2+1^2=10$. Two sides are equal, and $5+5=10$. So the triangle is right-angled at $A$ and isosceles, and angle $AOC$ is half a right angle.

**The idea:** a sum of inverse tangents can often be *seen* on squared paper. The formula and the picture must agree.

</details>
