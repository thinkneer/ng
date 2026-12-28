# Ch 3 · Matrices — sheets

## Derivation sheet: One inverse, and the order it reverses

*About 12 lines · 7 minutes · two short proofs that use only the bracket law.*

**To prove:** (a) a square matrix has at most one inverse; (b) $(AB)^{-1}=B^{-1}A^{-1}$.

<figure class="fig">
<svg viewBox="0 0 332 132" role="img" aria-label="v goes to Bv and then ABv; the way back is A inverse first, then B inverse" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="36" cy="64" r="24" stroke-width="1.6"/><text x="36" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">v</text><circle cx="166" cy="64" r="24" stroke-width="1.6"/><text x="166" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">Bv</text><circle cx="296" cy="64" r="24" stroke-width="1.6"/><text x="296" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">ABv</text><path d="M54,44Q101,10 146,43M136,41L146,43L143,33" class="u" stroke-width="2"/><path d="M184,44Q231,10 276,43M266,41L276,43L273,33" class="u" stroke-width="2"/><path d="M276,85Q231,118 186,85M196,87L186,85L189,95" stroke="#E0B400" stroke-width="3"/><path d="M146,85Q101,118 56,85M66,87L56,85L59,95" stroke="#E0B400" stroke-width="3"/><text x="101" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B: socks on</text><text x="231" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A: shoes on</text><text x="231" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A⁻¹: shoes off</text><text x="101" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B⁻¹: socks off</text></svg>
<figcaption>The picture to keep in mind for part (b): undo the last step first.</figcaption>
</figure>

1. Suppose $B$ and $C$ are both inverses of $A$. Then
$$AB=BA=I,\qquad AC=CA=I$$
2. Look at the product $BAC$ and bracket it in two ways:
$$\begin{gathered}B(AC)=BI=B\\(BA)C=IC=C\end{gathered}$$
3. Brackets do not matter, so the two are equal:
$$\boxed{B=C}$$
4. For part (b), let $A$ and $B$ be invertible and of the same order. Test the matrix $B^{-1}A^{-1}$ on the right of $AB$:
$$\begin{aligned}(AB)(B^{-1}A^{-1})&=A(BB^{-1})A^{-1}\\&=AIA^{-1}=I\end{aligned}$$
5. Test it on the left:
$$\begin{aligned}(B^{-1}A^{-1})(AB)&=B^{-1}(A^{-1}A)B\\&=B^{-1}IB=I\end{aligned}$$
6. So $B^{-1}A^{-1}$ is an inverse of $AB$. By part (a) it is the only one:
$$\boxed{(AB)^{-1}=B^{-1}A^{-1}}$$

**Marks examiners look for:** both products $AB$ and $BA$ equal to $I$ in step 1 · the regrouping in step 2 · both tests in steps 4 and 5.

**What to notice:** at no point did we change the order of two letters. Now prove $(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$ in two lines, using (b) twice.

## Derivation sheet: Only one way to split a matrix

*About 9 lines · 5 minutes · the part of Theorem 2 that books often leave out.*

**To prove:** a square matrix $A$ is the sum of a symmetric and a skew-symmetric matrix in exactly one way.

<figure class="fig">
<svg viewBox="0 0 330 120" role="img" aria-label="On a number line, 1 and 7 are 3 below and 3 above their middle, 4" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,70L316,70" /><path d="M30,66L30,74" /><text x="30" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0</text><path d="M64,66L64,74" /><text x="64" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><path d="M98,66L98,74" /><text x="98" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><path d="M132,66L132,74" /><text x="132" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><path d="M166,66L166,74" /><text x="166" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><path d="M200,66L200,74" /><text x="200" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><path d="M234,66L234,74" /><text x="234" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><path d="M268,66L268,74" /><text x="268" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">7</text><path d="M302,66L302,74" /><text x="302" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">8</text><circle cx="64" cy="70" r="5" class="uf" stroke="none"/><circle cx="268" cy="70" r="5" class="uf" stroke="none"/><circle cx="166" cy="70" r="6" fill="#E0B400" stroke="none"/><path d="M157.0,48.0L64.0,48.0M70.3,51.0L64.0,48.0L70.3,45.0" /><path d="M175.0,48.0L268.0,48.0M261.7,45.0L268.0,48.0L261.7,51.0" /><text x="115" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−3</text><text x="217" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">+3</text><text x="166" y="26" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">middle 4</text><text x="64" y="112" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 2, col 1</text><text x="268" y="112" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 1, col 2</text></svg>
<figcaption>A mirror pair has one middle, and one step from the middle to each end.</figcaption>
</figure>

1. Suppose $A=P+Q$ with $P'=P$ and $Q'=-Q$.
2. Take the transpose of both sides:
$$A'=P'+Q'=P-Q$$
3. Now we have two equations for two unknown matrices:
$$A=P+Q,\qquad A'=P-Q$$
4. Add them, then subtract them:
$$A+A'=2P,\qquad A-A'=2Q$$
5. So $P$ and $Q$ have no freedom left:
$$\boxed{P=\tfrac12(A+A'),\ \ Q=\tfrac12(A-A')}$$
6. These two do work: $P'=P$, $Q'=-Q$ and $P+Q=A$. So the split exists, and it is the only one.

**Marks examiners look for:** $P'=P$ and $Q'=-Q$, each with its reason · $P+Q=A$ written at the end.

**What to notice:** steps 1 to 5 *find* the formula, so you never have to memorise it.

## Famous problem: How many ways in two trips?

Four towns are joined by four roads. How many journeys use exactly two roads? You may come back along the same road. Counting by hand is easy here and hopeless for forty towns. Matrices count for you.

<figure class="fig">
<svg viewBox="0 0 260 144" role="img" aria-label="Four towns: roads join A to B, A to C, B to C and C to D" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,30L40,120" class="u" stroke-width="2.4"/><path d="M40,30L130,75" class="u" stroke-width="2.4"/><path d="M40,120L130,75" class="u" stroke-width="2.4"/><path d="M130,75L220,75" class="u" stroke-width="2.4"/><circle cx="40" cy="30" r="5" fill="currentColor" stroke="none"/><circle cx="40" cy="120" r="5" fill="currentColor" stroke="none"/><circle cx="130" cy="75" r="5" fill="currentColor" stroke="none"/><circle cx="220" cy="75" r="5" fill="currentColor" stroke="none"/><text x="26" y="30" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="26" y="130" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="134" y="62" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">C</text><text x="234" y="80" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">D</text></svg>
<figcaption>Put 1 in row P, column Q if a road joins P to Q, and 0 if not.</figcaption>
</figure>

**Try it on paper.** (a) Write the $4\times4$ matrix $M$ of the map, in the order A, B, C, D. Why is it symmetric? (b) Work out $M^2$. (c) What do its entries count? Look at the diagonal first. (d) How many different journeys of exactly two roads start at A?

<details><summary>Our worked solution</summary>

**(a)** A road from P to Q is also a road from Q to P, so $M'=M$:

$$M=\begin{bmatrix}0&1&1&0\\1&0&1&0\\1&1&0&1\\0&0&1&0\end{bmatrix}$$

**(b)** Row times column, sixteen times (or ten times, since $M^2$ is symmetric too):

$$M^2=\begin{bmatrix}2&1&1&1\\1&2&1&1\\1&1&3&0\\1&1&0&1\end{bmatrix}$$

**(c)** Take row A, column D. The sum runs over a middle town:

$$\begin{aligned}&m_{AA}m_{AD}+m_{AB}m_{BD}\\&+m_{AC}m_{CD}+m_{AD}m_{DD}\end{aligned}$$

A term is 1 only when *both* roads exist: from A to the middle town, and from there to D. So the sum **counts the journeys of two roads** from A to D. There is one, through C.

The diagonal counts "there and back". For C it is 3, because three roads leave C.

**(d)** Add row A of $M^2$: $2+1+1+1=\boxed{5}$.

**Check by hand:** A–B–A, A–C–A, A–C–B, A–B–C, A–C–D. Five.

**The idea:** "row times column" adds over a middle. In a bill the middle is the food; on a map it is the town you pass through. $M^3$ counts journeys of three roads, and so on.

</details>

## Famous problem: A message locked by a matrix

In 1929 Lester Hill, a mathematics teacher in New York, published a way to hide messages with matrices. Here is the idea, made simpler. Letters become numbers: A = 1, B = 2, and so on up to Z = 26. Take the message two letters at a time, write each pair as a column, and multiply by a secret key

$$K=\begin{bmatrix}3&2\\1&1\end{bmatrix}$$

For example HI is $\begin{bmatrix}8\\9\end{bmatrix}$, and $K\begin{bmatrix}8\\9\end{bmatrix}=\begin{bmatrix}42\\17\end{bmatrix}$. Send 42, 17.

**Try it on paper.** (a) Find a matrix that undoes $K$. (b) A friend sends 41, 14, 76, 28. Read the message. (c) Another friend picks the key $L=\begin{bmatrix}2&4\\1&2\end{bmatrix}$. Show that DA and BB give the same code, and say what is wrong with $L$.

<details><summary>Our worked solution</summary>

**(a)** We need $\begin{bmatrix}p&q\\r&s\end{bmatrix}\begin{bmatrix}3&2\\1&1\end{bmatrix}=I$. Comparing entries:

$$\begin{aligned}3p+q&=1,&2p+q&=0\\3r+s&=0,&2r+s&=1\end{aligned}$$

So $p=1$, $q=-2$, $r=-1$, $s=3$:

$$K^{-1}=\begin{bmatrix}1&-2\\-1&3\end{bmatrix}$$

**Check:** $K^{-1}\begin{bmatrix}42\\17\end{bmatrix}=\begin{bmatrix}8\\9\end{bmatrix}$, which is HI again.

**(b)** $K^{-1}\begin{bmatrix}41\\14\end{bmatrix}=\begin{bmatrix}13\\1\end{bmatrix}$ gives M, A. $K^{-1}\begin{bmatrix}76\\28\end{bmatrix}=\begin{bmatrix}20\\8\end{bmatrix}$ gives T, H. The message is **MATH**.

**(c)** DA is $\begin{bmatrix}4\\1\end{bmatrix}$ and BB is $\begin{bmatrix}2\\2\end{bmatrix}$:

$$L\begin{bmatrix}4\\1\end{bmatrix}=\begin{bmatrix}12\\6\end{bmatrix}=L\begin{bmatrix}2\\2\end{bmatrix}$$

Two messages, one code. Nobody can tell which was sent, so nothing can undo $L$: it has **no inverse**.

**The idea:** a matrix has an inverse exactly when it never sends two different columns to the same place. The next chapter finds a single number, the determinant, that tells you at once. (Hill's real system also keeps every number between 0 and 25 by working with remainders after division by 26. It was broken long ago; it is a lesson, not a lock.)

</details>
