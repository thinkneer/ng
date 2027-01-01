# Ch 9 · Straight Lines — sheets

## Derivation sheet: Distance of a point from a line

*About 12 lines · 8 minutes · the proof of the book.*

**To prove:** the distance of ${P(x_1,y_1)}$ from ${Ax+By+C=0}$ is ${\dfrac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}}.$

<figure class="fig">
<svg viewBox="0 0 340 272" role="img" aria-label="Triangle P Q R: Q and R are the points where the line cuts the axes, d is the height from P" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M264,36 L292,232 L68,64 Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M40,232 L324,232" stroke-width="1.4" stroke-opacity="0.7"/><path d="M318.9,235.1 L324,232 L318.9,228.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M68,260 L68,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M71.1,9.1 L68,4 L64.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322" y="225" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="61" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M40,43 L320,253" class="u" stroke-width="2.6"/><path d="M264,36 L292,232" stroke-width="1.5"/><path d="M264,36 L68,64" stroke-width="1.5"/><path d="M264,36 L180,148" stroke="#E0B400" stroke-width="3.2"/><path d="M186,140 L194,146 L188,154" stroke-width="1.4"/><circle cx="264" cy="36" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="264" y="27" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P (x₁, y₁)</text><circle cx="292" cy="232" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="299" y="225" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q</text><circle cx="68" cy="64" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="61" y="80" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">R</text><circle cx="180" cy="148" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="175" y="165" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">M</text><text x="215" y="92" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">d</text></svg>
<figcaption>The same triangle measured twice: by coordinates and with the height d.</figcaption>
</figure>

1. Let A, B and C not be 0. The line cuts the axes at
$$Q\left(-\tfrac CA,\ 0\right),\quad R\left(0,\ -\tfrac CB\right)$$
2. Let M be the foot of the perpendicular from P, and ${PM=d}.$ Then
$$\text{area}(PQR)=\tfrac12\,QR\cdot d\quad(1)$$
3. The same area by coordinates:
$$\tfrac12\left|x_1\cdot\tfrac CB+\tfrac CA\,y_1+\tfrac{C^2}{AB}\right|$$
4. Take out the common factor:
$$\text{area}=\tfrac12\left|\tfrac C{AB}\right||Ax_1+By_1+C|\quad(2)$$
5. The side QR by the distance formula:
$$QR=\sqrt{\tfrac{C^2}{A^2}+\tfrac{C^2}{B^2}}=\left|\tfrac C{AB}\right|\sqrt{A^2+B^2}$$
6. Put it into (1) and compare with (2). The factor ${\left|\tfrac C{AB}\right|}$ cancels:
$$\boxed{d=\frac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}}$$

**Marks examiners look for:** the sketch with Q, R, M · the area in two ways · the length QR · the bars.

**If A, B or C is 0:** the triangle is missing, but the formula still holds. For ${By+C=0}$ it gives ${\left|y_1+\tfrac CB\right|}{,}$ the plain difference in height.

**Check it:** ${3x+4y=24}$ and ${P(7,7)}{:}$ area 25, ${QR=10}{,}$ so ${d=5}.$

## Derivation sheet: Angle between two lines

*About 8 lines · 5 minutes.*

**To prove:** the acute angle between lines of slopes ${m_1,\ m_2}$ has ${\tan\theta=\left|\dfrac{m_2-m_1}{1+m_1m_2}\right|}.$

<figure class="fig">
<svg viewBox="0 0 340 236" role="img" aria-label="Two lines with slopes one third and 2 cross at 45 degrees; the angle between them is the difference of the inclinations" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17,191.6 L327,191.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M321.9,194.7 L327,191.6 L321.9,188.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M51,225.6 L51,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M54.1,9.1 L51,4 L47.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="325" y="184.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="44" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M17,146.3 L323,44.3" class="u" stroke-width="2.4"/><path d="M119,225.6 L227.8,8" class="u" stroke-width="2.4"/><path d="M219.3,78.8 A34,34 0 0 0 202.2,59.2" stroke="#E0B400" stroke-width="2.4"/><text x="223" y="63.6" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">θ</text><path d="M156,191.6 A20,20 0 0 0 144.9,173.7" stroke-width="1.5"/><text x="158" y="182.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">α₂</text><text x="91.8" y="109.22" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">m₁ = ⅓</text><text x="196" y="19.6" font-size="13" text-anchor="end" class="uf" stroke="none" font-weight="700">m₂ = 2</text><circle cx="187" cy="89.6" r="4" fill="currentColor" stroke="none" stroke-width="1"/><path d="M187,89.6 L268.6,89.6" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M249,89.6 A62,62 0 0 0 245.8,70" stroke-width="1.5"/><text x="253" y="86.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">α₁</text></svg>
<figcaption>The dashed line is parallel to the x-axis, so α₁ appears there again.</figcaption>
</figure>

1. Let ${\alpha_1,\ \alpha_2}$ be the inclinations, neither of them 90°. Then
$$m_1=\tan\alpha_1,\quad m_2=\tan\alpha_2$$
2. In the sketch ${\alpha_2}$ is the outer angle of a triangle:
$$\theta=\alpha_2-\alpha_1$$
3. Take tan on both sides:
$$\tan\theta=\frac{\tan\alpha_2-\tan\alpha_1}{1+\tan\alpha_1\tan\alpha_2}$$
4. Put in the slopes, for ${1+m_1m_2\ne0}{:}$
$$\tan\theta=\frac{m_2-m_1}{1+m_1m_2}$$
5. The neighbouring angle ${180^\circ-\theta}$ has the opposite tan. One of the two is positive and belongs to the acute angle:
$$\boxed{\tan\theta=\left|\frac{m_2-m_1}{1+m_1m_2}\right|}$$
6. If ${1+m_1m_2=0}{,}$ there is no tan. Then the angle is 90°.

**Marks examiners look for:** inclinations named · the difference of angles · the tan formula · the condition · why the bars.

## Famous problem: Sixty-four is sixty-five

Cut a square of 8 by 8 into two triangles and two other pieces, as on the left. Lay the same four pieces as a rectangle of 5 by 13. The square has 64 small squares, the rectangle 65.

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="An 8 by 8 square in four pieces and the same pieces laid as a 13 by 5 rectangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8,20 L128,20 L8,65 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M8,20 L128,20 L8,65 Z" stroke-width="1.6"/><path d="M128,20 L128,65 L8,65 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M128,20 L128,65 L8,65 Z" stroke-width="1.6"/><path d="M8,65 L83,65 L53,140 L8,140 Z" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M8,65 L83,65 L53,140 L8,140 Z" stroke-width="1.6"/><path d="M83,65 L128,65 L128,140 L53,140 Z" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M83,65 L128,65 L128,140 L53,140 Z" stroke-width="1.6"/><text x="68" y="158" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8 × 8 = 64</text><path d="M136,42 L136,117 L211,117 L211,72 Z" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M136,42 L136,117 L211,117 L211,72 Z" stroke-width="1.6"/><path d="M211,117 L331,117 L211,72 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M211,117 L331,117 L211,72 Z" stroke-width="1.6"/><path d="M331,117 L331,42 L256,42 L256,87 Z" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M331,117 L331,42 L256,42 L256,87 Z" stroke-width="1.6"/><path d="M256,42 L136,42 L256,87 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M256,42 L136,42 L256,87 Z" stroke-width="1.6"/><text x="233" y="140" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">13 × 5 = 65 ?</text></svg>
<figcaption>The same four pieces, twice. Where does the extra square come from?</figcaption>
</figure>

**Try on paper:** do it with squared paper and scissors. Then find the slope of each piece along the “diagonal”.

<details><summary>Our worked solution</summary>

Put the corner of the rectangle at ${(0,0)}.$ On the way to the opposite corner ${(13,5)}$ the edges run through ${(8,3)}$ and through ${(5,2)}.$

Slope of the triangle: ${\dfrac38=0.375}.$ Slope of the other piece: ${\dfrac25=0.4}.$

**Two different slopes cannot make one straight line.** The edges leave a long thin gap. Its corners are ${(0,0),\ (5,2),\ (13,5),\ (8,3)}{,}$ a parallelogram. One half is the triangle ${(0,0),\ (8,3),\ (13,5)}{:}$

$$\tfrac12\,|8\cdot5-13\cdot3|=\tfrac12$$

$$\boxed{\text{gap}=2\cdot\tfrac12=1}$$

Exactly the extra square. The eye does not see it, because the angles 20.6° and 21.8° differ by little more than one degree.

**What it shows.** 3, 5, 8, 13 are Fibonacci numbers (Ch 8). ${5\cdot13}$ and ${8^2}$ always differ by 1 for such neighbours. And “it looks straight” is no proof: compare the slopes.

</details>

## Famous problem: The smallest triangle

A straight path must pass a well at ${(3,2)}$ and join two roads, the positive x-axis and the positive y-axis. Path and roads enclose a triangular field. Which path makes the field as small as possible?

<figure class="fig">
<svg viewBox="0 0 340 272" role="img" aria-label="Three lines through (3, 2); the golden one with intercepts 6 and 4 cuts off the smallest triangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M48,232 L216,232 L48,120 Z" fill="#E0B400" fill-opacity="0.28" stroke="none"/><path d="M20,232 L332,232" stroke-width="1.4" stroke-opacity="0.7"/><path d="M326.9,235.1 L332,232 L326.9,228.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M48,260 L48,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M51.1,9.1 L48,4 L44.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="330" y="225" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="41" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M132,229 L132,235"/><text x="132" y="248" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M216,229 L216,235"/><text x="216" y="248" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M45,176 L51,176"/><text x="42" y="180" font-size="12" text-anchor="end" fill="currentColor" stroke="none">2</text><text x="325.2" y="248" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="56" y="115" font-size="12" text-anchor="start" fill="currentColor" stroke="none">4</text><path d="M20,101.3 L258,260" stroke="#E0B400" stroke-width="3"/><path d="M48,8 L174,260" class="u" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M20,151.1 L328,219.6" class="u" stroke-width="1.8" stroke-dasharray="5 4"/><circle cx="132" cy="176" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="141" y="169" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(3, 2)</text></svg>
<figcaption>Flat or steep, both make large fields. Somewhere between lies the smallest.</figcaption>
</figure>

**Try on paper:** work out the area for the intercepts ${a=4}$ and ${a=12}.$ Then find the best.

<details><summary>Our worked solution</summary>

Line: ${\dfrac xa+\dfrac yb=1}.$ The well gives

$$\frac3a+\frac2b=1$$

Area: ${\dfrac12ab}.$ From Chapter 8: an arithmetic mean is never below the geometric mean. For the two positive numbers ${\dfrac3a}$ and ${\dfrac2b}{:}$

$$\frac12\left(\frac3a+\frac2b\right)\ge\sqrt{\frac6{ab}}$$

The left side is ${\frac12}.$ Square both sides:

$$\frac14\ge\frac6{ab},\qquad ab\ge24$$

$$\boxed{\text{smallest area}=12}$$

Equality only if ${\dfrac3a=\dfrac2b=\dfrac12}{,}$ so ${a=6,\ b=4}{:}$ the line ${2x+3y=12}.$

**Look at the well:** it is now exactly the middle of the path, because ${(3,2)}$ is half of ${(6,4)}.$

**Test:** ${a=4}$ gives ${b=8}$ and the area 16. ${a=12}$ gives ${b=\frac83}$ and also 16.

</details>

## Famous problem: The rider's two stops

A rider starts at ${(2,5)}{,}$ must first touch the y-axis (a wood), then the x-axis (a river), and ends at the tent ${(6,1)}.$ Which way is the shortest?

**Try on paper:** one stop needs one mirror. What do two stops need?

<details><summary>Our worked solution</summary>

Mirror the start in the y-axis: ${(-2,5)}.$ Mirror the tent in the x-axis: ${(6,-1)}.$ Every way start, wood, river, tent is as long as the way from ${(-2,5)}$ to ${(6,-1)}$ over the same two stops. The shortest is straight:

$$m=\frac{-1-5}{6+2}=-\frac34$$

$$y-5=-\frac34(x+2)$$

Meeting the y-axis: ${y=5-\frac32=3.5}.$ Meeting the x-axis: ${x+2=\frac{20}3}{,}$ so ${x=\frac{14}3}.$

$$\boxed{(0,\ 3.5)\ \text{ then }\ \left(\tfrac{14}3,\ 0\right)}$$

Length of the way:

$$\sqrt{8^2+6^2}=10$$

**What it shows.** Each mirror unfolds one corner. When all corners are gone, a straight line is left. Heron of Alexandria used the idea about 1950 years ago to explain why light is reflected at equal angles.

</details>
