# Ch 4 · Determinants — sheets

## Derivation sheet: The triangle formula, from three trapeziums

*About 12 lines · 6 minutes · shows where the column of ones comes from.*

**To prove:** the area of the triangle $P(x_1,y_1)$, $Q(x_2,y_2)$, $R(x_3,y_3)$ is half of a determinant.

<figure class="fig">
<svg viewBox="0 0 330 182" role="img" aria-label="Triangle PQR with a vertical line dropped from each corner to the x-axis" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M13.8,160L309.6,160" stroke-opacity="0.7"/><path d="M24,166.8L24,3.6" stroke-opacity="0.7"/><path d="M58,126L126,24L262,92Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M58,126L126,24L262,92Z" class="u" stroke-width="2.4"/><path d="M58,126L58,160" stroke-dasharray="4 4"/><path d="M262,92L262,160" stroke-dasharray="4 4"/><path d="M126,24L126,160" stroke-dasharray="4 4"/><circle cx="58" cy="126" r="4" fill="currentColor" stroke="none"/><circle cx="262" cy="92" r="4" fill="currentColor" stroke="none"/><circle cx="126" cy="24" r="4" fill="currentColor" stroke="none"/><text x="54" y="117" text-anchor="end" font-size="13" fill="currentColor" stroke="none">P</text><text x="126" y="15" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R</text><text x="271" y="96" text-anchor="start" font-size="13" fill="currentColor" stroke="none">Q</text><text x="58" y="177" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x₁</text><text x="126" y="177" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x₃</text><text x="262" y="177" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x₂</text></svg>
<figcaption>Drop a line from each corner. The triangle is what lies under P–R–Q but not under P–Q.</figcaption>
</figure>

1. Area under $PR$ (a trapezium): $\frac12(y_1+y_3)(x_3-x_1)$.
2. Area under $RQ$: $\frac12(y_3+y_2)(x_2-x_3)$.
3. Area under $PQ$: $\frac12(y_1+y_2)(x_2-x_1)$.
4. Triangle = (1) + (2) − (3). Open the brackets. Every $x_1y_1$, $x_2y_2$, $x_3y_3$ cancels, and what is left is
$$\begin{aligned}2\Delta&=x_1(y_2-y_3)\\&\quad+x_2(y_3-y_1)\\&\quad+x_3(y_1-y_2)\end{aligned}$$
5. Now expand this determinant along column 1:
$$\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}$$
Its three terms are exactly the three terms of step 4.
6. If the corners are named the other way round, every sign changes. So take the absolute value:
$$\boxed{\Delta=\tfrac12\left|\,\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}\,\right|}$$

**Marks examiners look for:** three trapezium areas · the subtraction · the match with the expansion · the absolute value.

**What to notice:** test it with the corners in the drawing, $(1,1)$, $(7,2)$, $(3,4)$. The trapeziums give $5+12-9=8$. The determinant is 16.

## Derivation sheet: Invertible means determinant not zero

*About 12 lines · 7 minutes · two directions and one bonus.*

**To prove:** a square matrix $A$ is invertible if and only if $|A|\ne0$. Bonus: $|\operatorname{adj}A|=|A|^2$ for order 3.

<figure class="fig">
<svg viewBox="0 0 330 232" role="img" aria-label="M times adj M: each row meets its own cofactors on the diagonal, giving 6, and foreign cofactors elsewhere, giving 0" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="148" width="90" height="26" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="128" y="14" width="40" height="78" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="168" y="14" width="40" height="78" class="uf" fill-opacity="0.18" stroke="none"/><path d="M19,122H14V200H19M99,122H104V200H99" stroke-width="1.6"/><text x="29" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="59" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="89" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="29" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="59" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="89" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="29" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="59" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="89" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><path d="M133,14H128V92H133M243,14H248V92H243" stroke-width="1.6"/><text x="148" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−4</text><text x="188" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="228" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="148" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="188" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−3</text><text x="228" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−3</text><text x="148" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−2</text><text x="188" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="228" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><path d="M133,122H128V200H133M243,122H248V200H243" stroke-width="1.6"/><text x="148" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="188" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="228" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="148" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="188" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="228" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="148" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="188" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="228" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><rect x="128" y="148" width="40" height="26" stroke="#E0B400" stroke-width="3"/><rect x="168" y="148" width="40" height="26" class="u" stroke-width="2.4"/><text x="258" y="38" text-anchor="start" font-size="12" fill="currentColor" stroke="none">adj M:</text><text x="258" y="54" text-anchor="start" font-size="12" fill="currentColor" stroke="none">cofactors,</text><text x="258" y="70" text-anchor="start" font-size="12" fill="currentColor" stroke="none">turned</text><text x="59" y="112" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">M</text><text x="59" y="222" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 2 of M</text><text x="188" y="222" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6 on the diagonal, 0 elsewhere</text></svg>
<figcaption>The identity that carries the proof, with the numbers of the chapter's matrix M.</figcaption>
</figure>

1. **Only if.** Let $A$ be invertible. Then some $B$ has $AB=I$.
2. Take determinants: $|A|\,|B|=1$.
3. If $|A|$ were 0, the left side would be 0. So
$$\boxed{|A|\ne0}$$
4. **If.** Let $|A|\ne0$. Start from the identity
$$A(\operatorname{adj}A)=(\operatorname{adj}A)A=|A|\,I$$
5. $|A|$ is a non-zero number, so divide by it. With $B=\dfrac{1}{|A|}\operatorname{adj}A$,
$$AB=BA=I$$
6. So $A$ is invertible, and
$$\boxed{A^{-1}=\frac{1}{|A|}\operatorname{adj}A}$$
7. **Bonus.** Take determinants in step 4, order 3:
$$\begin{aligned}|A|\,|\operatorname{adj}A|&=\begin{vmatrix}|A|&0&0\\0&|A|&0\\0&0&|A|\end{vmatrix}\\&=|A|^3\end{aligned}$$
8. Divide by $|A|$:
$$\boxed{|\operatorname{adj}A|=|A|^2}$$

**Marks examiners look for:** both directions, each under its own heading · $|AB|=|A||B|$ named · the reason $|A|\ne0$ given before dividing.

**What to notice:** why is the bonus true for order $n$ with the power $n-1$? Count the $|A|$'s on the diagonal.

## Famous problem: Why a scanner must go round you

A CT scanner cannot see inside a body directly. Each X-ray beam reports only one number: how much was absorbed *in total* along its path. The picture is worked out from the totals. In his Nobel lecture (1979) its inventor Godfrey Hounsfield described the task as a huge set of simultaneous equations. Here is the smallest scanner in the world: four cells.

<figure class="fig">
<svg viewBox="0 0 330 158" role="img" aria-label="A two by two grid of unknown cells crossed by rays; each ray reports the total along its path" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="40" width="40" height="40" class="uf" fill-opacity="0.18" stroke="none"/><rect x="86" y="80" width="40" height="40" class="uf" fill-opacity="0.18" stroke="none"/><rect x="46" y="40" width="80" height="80" stroke-width="1.6"/><path d="M86,40L86,120" /><path d="M46,80L126,80" /><text x="55.6" y="54.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">x</text><text x="95.6" y="54.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">y</text><text x="55.6" y="94.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">z</text><text x="95.6" y="94.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">w</text><path d="M34,66L138,66M129.8,62.3L138,66L129.8,69.7" stroke-dasharray="4 4"/><path d="M34,106L138,106M129.8,102.3L138,106L129.8,109.7" stroke-dasharray="4 4"/><path d="M70,30L70,132M73.7,123.8L70,132L66.3,123.8" stroke-dasharray="4 4"/><path d="M110,30L110,132M113.7,123.8L110,132L106.3,123.8" stroke-dasharray="4 4"/><text x="144" y="71" text-anchor="start" font-size="15" fill="currentColor" stroke="none">3</text><text x="144" y="111" text-anchor="start" font-size="15" fill="currentColor" stroke="none">7</text><text x="70" y="149" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">4</text><text x="110" y="149" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><rect x="214" y="40" width="40" height="40" class="uf" fill-opacity="0.18" stroke="none"/><rect x="254" y="80" width="40" height="40" class="uf" fill-opacity="0.18" stroke="none"/><rect x="214" y="40" width="80" height="80" stroke-width="1.6"/><path d="M254,40L254,120" /><path d="M214,80L294,80" /><text x="223.6" y="54.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">x</text><text x="263.6" y="54.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">y</text><text x="223.6" y="94.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">z</text><text x="263.6" y="94.4" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">w</text><path d="M302,32L200,134M208.4,130.8L200,134L203.2,125.6" stroke="#E0B400" stroke-width="2.4"/><text x="194" y="150" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="86" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">four straight rays</text><text x="254" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">one slanting ray</text></svg>
<figcaption>Each ray adds up the cells it passes through.</figcaption>
</figure>

**Try it on paper.** (a) Using only the four straight rays, find *two* different fillings of the cells. (b) Why can the straight rays never settle it, although there are four equations for four unknowns? (c) Now use the slanting ray, $y+z=5$, with $x+y=3$ and $x+z=4$. Find the determinant and the picture.

<details><summary>Our worked solution</summary>

**(a)** Both of these give rows 3, 7 and columns 4, 6:

$$\begin{matrix}1&2\\3&4\end{matrix}\qquad\text{and}\qquad\begin{matrix}2&1\\2&5\end{matrix}$$

In fact add $t$ to $x$ and $w$ and take $t$ from $y$ and $z$: no straight ray notices.

**(b)** The two rows add up to the whole, and so do the two columns: $3+7=4+6$. So the fourth reading was already known from the other three. Four equations, but only three pieces of news.

**(c)** The system is

$$\begin{bmatrix}1&1&0\\1&0&1\\0&1&1\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}3\\4\\5\end{bmatrix}$$

$|A|=1(0-1)-1(1-0)+0=-2\ne0$, so the answer is unique. Adding the three equations, $2(x+y+z)=12$, so $x+y+z=6$. Hence

$$\boxed{x=1,\ y=2,\ z=3}$$

and $w=7-3=4$.

**The idea:** more readings from the same direction may tell you nothing new. A reading from a **new direction** does. That is why the machine turns round the patient.

</details>

## Famous problem: The answer that runs away

Two measurements give $x+y=2$ and $x+1.01y=2.01$. The solution is $x=1$, $y=1$. Then someone notices that the last number should have been 2.02, a change of half a per cent.

<figure class="fig">
<svg viewBox="0 0 300 192" role="img" aria-label="Two lines that are almost parallel" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M35.2,170L239.8,170" stroke-opacity="0.7"/><path d="M60,188.6L60,15" stroke-opacity="0.7"/><path d="M41.4,27.4L202.6,188.6" class="u" stroke-width="2.4"/><path d="M41.4,36.7L221.2,188.6" stroke-width="2"/><text x="134.4" y="86.3" text-anchor="start" font-size="12" fill="currentColor" stroke="none">nearly the same line</text><text x="134.4" y="100.56" text-anchor="start" font-size="12" fill="currentColor" stroke="none">where do they cross?</text></svg>
<figcaption>Two lines at a tiny angle (drawn larger than life). Move one a hair's breadth and the crossing point runs.</figcaption>
</figure>

**Try it on paper.** (a) Find the determinant. (b) Solve the system again with 2.02. (c) And with 2.00. (d) Repeat the experiment with $x+y=2$, $x-y=0$, changing the 0 to 0.01. What is different?

<details><summary>Our worked solution</summary>

**(a)** $|A|=1\times1.01-1\times1=0.01$. Not zero, but very nearly.

**(b)** Subtract the equations: $0.01y=0.02$, so $y=2$ and

$$\boxed{x=0,\ y=2}$$

**(c)** $0.01y=0$, so $y=0$ and $x=2$.

A change in the *third* figure of one reading has moved the answer from $(0,2)$ to $(2,0)$.

**(d)** Here $|A|=-1-1=-2$. The solution moves from $(1,1)$ to $(1.005,\ 0.995)$. Nothing dramatic.

**The idea:** the inverse divides by the determinant. Dividing by $0.01$ multiplies every small error by 100. In an exam the only question is "is it zero?". With real measurements the better question is "is it *small*?", compared with the numbers in the matrix. Engineers call such a system **ill-conditioned**, and they look for a better measurement, not a better calculator.

</details>
