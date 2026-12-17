# Chapter 2 · Vectors, Inner Products and the Geometry of Meaning

Chapter 1 ended with a picture: all $n$ measurements as one point in $n$-dimensional space, and the best fit as its shadow on a plane. That picture was not a decoration. Modern AI stores everything it knows as lists of numbers: an image, a sentence, a word, the state of a chiller plant, the hidden state of a language model. Once something is a vector, three questions decide almost everything: how long is it, how alike are two of them, and how much of one lies along another. One operation answers all three, the **inner product**. This chapter builds it from the ground up, proves the one inequality that makes "angle" meaningful in a thousand dimensions, and then shows you why your three-dimensional intuition fails there.

:::tip You need from earlier
- Vectors, components and the dot product $\mathbf a\cdot\mathbf b=\lvert\mathbf a\rvert\lvert\mathbf b\rvert\cos\theta$ (Class 12 Maths, Vector Algebra)
- The cosine rule for a triangle (Class 11 Maths, Trigonometric Functions)
- Mean, variance and the normal distribution (Class 11–12 Maths, Statistics and Probability)
- Least squares as a perpendicular drop, and NumPy arrays (Chapter 1)
:::

## What a vector is, and why AI turns everything into one

A **vector** is anything you can add and scale, with the usual rules: $\mathbf a+\mathbf b=\mathbf b+\mathbf a$, $c(\mathbf a+\mathbf b)=c\mathbf a+c\mathbf b$, and so on. Arrows in a plane are vectors. So are lists of $d$ numbers, $\mathbb R^d$, which is what a computer stores. So are functions: two airflow profiles over a day add point by point. The rules are what matter, not the picture.

Why should a word, or an image, be a vector? Because the two operations then mean something. **Adding** combines evidence: the readings of three sensors stacked together. **Scaling** turns a feature up or down. And a weighted sum $c_1\mathbf a_1+\dots+c_k\mathbf a_k$, a **linear combination**, is exactly what a linear model computes (Chapter 1). If a representation is good, simple arithmetic on it does useful work. The whole bet of representation learning is to find coordinates in which it does.

<aside class="discovery"><span class="discovery__kicker">Discovery · Stettin, 1844</span><b class="discovery__title">A school teacher invents n-dimensional space</b><p>Hermann Grassmann, a teacher at a secondary school in Stettin, published <i>Die lineale Ausdehnungslehre</i> in 1844: a calculus of quantities with any number of components that can be added and scaled, independent of coordinates. Almost nobody read it; he went on to fame as a scholar of Sanskrit. Decades later his ideas became the vector spaces every mathematician uses.</p><p class="discovery__why"><b>Why it matters here:</b> the abstraction that lets a word and a fan curve be "the same kind of thing" began as one man's ignored book.</p></aside>

```ng-fill
id: c02-what-is-a-vector
title: Vector or not?
cols: Object | Vector? | Why
row: The 768 numbers a model stores for a word | [[yes]] | lists of numbers add and scale
row: Hourly chiller kW over one day | [[yes]] | two days' profiles add hour by hour
row: The set of words in a sentence | [[no, not as it stands]] | "adding" two sets has no scaling; count them first (a bag of words)
```

```ng-video
id: watch-vectors
title: Vectors | Chapter 1, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=fNk_zzaMoSs
channel: 3Blue1Brown
note: The three views of a vector (arrow, list, anything you can add and scale). Afterwards, write one example of each from AI on paper.
```

**In one breath:** a vector is anything you can add and scale. AI turns data into vectors so that simple arithmetic on them, weighted sums above all, does useful work.

## The inner product: length, angle and shadow in one number

For $\mathbf a,\mathbf b\in\mathbb R^d$ the **inner product** (dot product) multiplies matching components and adds:

:::formula Inner product and norm
$$\langle\mathbf a,\mathbf b\rangle=\mathbf a\cdot\mathbf b=\sum_{i=1}^d a_ib_i$$

$$\lVert\mathbf a\rVert=\sqrt{\mathbf a\cdot\mathbf a}$$

Symmetric, linear in each argument, and $\mathbf a\cdot\mathbf a>0$ unless $\mathbf a=\mathbf 0$. Any operation with these three properties is an inner product.
:::

Why does this algebra have anything to do with angles? Expand a length using only the three properties:

$$\lVert\mathbf a-\mathbf b\rVert^2=\lVert\mathbf a\rVert^2+\lVert\mathbf b\rVert^2-2\,\mathbf a\cdot\mathbf b$$

The cosine rule for the triangle with sides $\mathbf a$, $\mathbf b$, $\mathbf a-\mathbf b$ says the same thing with $2\lVert\mathbf a\rVert\lVert\mathbf b\rVert\cos\theta$ in the last place. Match the two and

:::formula Cosine similarity
$$\cos\theta=\frac{\mathbf a\cdot\mathbf b}{\lVert\mathbf a\rVert\,\lVert\mathbf b\rVert}$$

1 = same direction, 0 = perpendicular (orthogonal), −1 = opposite. Blind to length.
:::

In two or three dimensions this is a fact about triangles. In 768 dimensions nobody can draw the triangle, so we turn it round and **define** the angle by this formula. That is only legitimate if the right side always lies between −1 and 1. Proving that is the next section's job.

The third reading is the **shadow**. If $\mathbf u$ is a unit vector, $\mathbf a\cdot\mathbf u$ is how far $\mathbf a$ reaches along $\mathbf u$. A linear model's score $\mathbf w\cdot\mathbf x$ is therefore "how much of $\mathbf x$ points along $\mathbf w$", times $\lVert\mathbf w\rVert$.

:::skeleton Worked example: angle and shadow by hand
**Given:** $\mathbf a=(3,4,0)$, $\mathbf b=(4,0,3)$.

**Solution:** $\mathbf a\cdot\mathbf b=12$, $\lVert\mathbf a\rVert=\lVert\mathbf b\rVert=5$.

$\cos\theta=12/25=0.48$, so $\theta=61.3^\circ$.

Shadow of $\mathbf a$ along $\mathbf b$: $12/5=2.4$; as a vector, $\frac{12}{25}\mathbf b=(1.92,\,0,\,1.44)$.

$$\boxed{\cos\theta=0.48,\ \theta\approx61.3^\circ}$$

**Check:** the leftover $\mathbf a-(1.92,0,1.44)=(1.08,4,-1.44)$ has dot product $4.32-4.32=0$ with $\mathbf b$.
:::

```ng-numerical
id: c02-cosine
title: Cosine similarity with fresh numbers
question: Find $\cos\theta$ between $\mathbf a=({{p}},{{q}})$ and $\mathbf b=({{r}},{{s}})$.
var: p | 1 | 6 | 1
var: q | -3 | 4 | 1
var: r | 1 | 5 | 1
var: s | 1 | 6 | 1
answer: (p*r+q*s)/(sqrt(p^2+q^2)*sqrt(r^2+s^2))
dp: 3
step: $\mathbf a\cdot\mathbf b={{p}}\cdot{{r}}+({{q}})\cdot{{s}}={{p*r+q*s}}$
step: $\lVert\mathbf a\rVert={{sqrt(p^2+q^2):3}}$, $\lVert\mathbf b\rVert={{sqrt(r^2+s^2):3}}$
step: $\cos\theta=$ **{{(p*r+q*s)/(sqrt(p^2+q^2)*sqrt(r^2+s^2)):3}}**
```

```ng-video
id: watch-dot-products
title: Dot products and duality | Chapter 9, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=LyGKycYT2v0
channel: 3Blue1Brown
note: Why the dot product is a shadow times a length. Afterwards, prove $u\cdot v=\lVert u\rVert\lVert v\rVert\cos\theta$ in 2D from the law of cosines.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/3blue1brown/status/768540725390614529">Dot products and duality</a> · Grant Sanderson (@3blue1brown), 2016. His post shares the animated lesson that shows why multiplying and adding matching components is the same as taking a shadow. Watch it after this section, then redo the shadow example on paper without looking. <i>Opens X in a new tab.</i></aside>

**In one breath:** the inner product gives length (with itself), angle (divided by both lengths) and shadow (with a unit vector). In high dimensions the angle is defined by the formula, which needs a proof that it makes sense.

## Cauchy–Schwarz: why angles exist in any dimension

:::formula Cauchy–Schwarz inequality
$$\lvert\mathbf a\cdot\mathbf b\rvert\le\lVert\mathbf a\rVert\,\lVert\mathbf b\rVert$$

Equality exactly when one vector is a multiple of the other.
:::

**Proof from one quadratic.** If $\mathbf b=\mathbf 0$ both sides are 0. Otherwise, for every real $t$, a squared length cannot be negative:

$$\begin{aligned}0&\le\lVert\mathbf a-t\mathbf b\rVert^2\\&=\lVert\mathbf a\rVert^2-2t\,\mathbf a\cdot\mathbf b+t^2\lVert\mathbf b\rVert^2\end{aligned}$$

Choose the best $t$, the one that makes the right side smallest: setting its derivative to zero gives $t^\ast=\mathbf a\cdot\mathbf b/\lVert\mathbf b\rVert^2$. Substitute:

$$0\le\lVert\mathbf a\rVert^2-\frac{(\mathbf a\cdot\mathbf b)^2}{\lVert\mathbf b\rVert^2}$$

Multiply by $\lVert\mathbf b\rVert^2$ and take square roots. Equality needs $\lVert\mathbf a-t^\ast\mathbf b\rVert=0$, so $\mathbf a=t^\ast\mathbf b$. ∎

Look at what $t^\ast\mathbf b$ is: the shadow of $\mathbf a$ on $\mathbf b$. The inequality just says **a shadow is never longer than the thing casting it**: Pythagoras, $\lVert\mathbf a\rVert^2=\lVert\text{shadow}\rVert^2+\lVert\text{leftover}\rVert^2$. Only the three properties were used, so it holds for every inner product, including $\int f(t)g(t)\,dt$ on functions.

Three consequences you will use constantly:
- **Angles are well defined:** $-1\le\cos\theta\le1$ in any dimension.
- **Triangle inequality:** $\lVert\mathbf a+\mathbf b\rVert\le\lVert\mathbf a\rVert+\lVert\mathbf b\rVert$ (expand the square and apply the inequality to the cross term), so $\lVert\mathbf a-\mathbf b\rVert$ is a true distance.
- **Correlation is a cosine:** subtract the means from two data columns and Pearson's $r$ is exactly the cosine between them. $\lvert r\rvert\le1$ is Cauchy–Schwarz.

```ng-mnemonic
id: c02-shadow
title: What does Cauchy–Schwarz say in pictures?
trick: **A shadow is never longer than the stick**
meaning: $\lvert\mathbf a\cdot\mathbf u\rvert\le\lVert\mathbf a\rVert$ for a unit $\mathbf u$; equal only when the stick lies along the ground.
prompt: State Cauchy–Schwarz as a statement about shadows.
```

```ng-derive
id: c02-derive-cs
title: Prove Cauchy–Schwarz and its equality case
prompt: Using only symmetry, linearity and positivity of an inner product, prove $\lvert\langle\mathbf a,\mathbf b\rangle\rvert\le\lVert\mathbf a\rVert\lVert\mathbf b\rVert$, find when equality holds, and deduce the triangle inequality.
time: 10
check: Start from $0\le\lVert\mathbf a-t\mathbf b\rVert^2$ and expand by linearity | 1
check: Minimising $t^\ast=\langle\mathbf a,\mathbf b\rangle/\lVert\mathbf b\rVert^2$ (or the discriminant $\le0$) | 1
check: Equality iff $\mathbf a=t^\ast\mathbf b$, i.e. the vectors are parallel | 1
check: $\lVert\mathbf a+\mathbf b\rVert^2\le(\lVert\mathbf a\rVert+\lVert\mathbf b\rVert)^2$ via the cross term | 1
```

```ng-explain
id: c02-why-cs-matters
prompt: Explain why we needed a proof before we could talk about "the angle between two 768-dimensional word vectors".
lines: 3
answer: In high dimensions we cannot draw the triangle, so the angle is defined as the arc-cosine of the dot product divided by both lengths. That only names an angle if the ratio lies between −1 and 1, and Cauchy–Schwarz guarantees exactly that, in every dimension.
```

**In one breath:** Cauchy–Schwarz follows from one non-negative quadratic and says a shadow is never longer than its vector. It makes angles, distances and correlations meaningful in any dimension.

## Projection, orthogonality and Gram–Schmidt

The proof above already found the **projection** of $\mathbf a$ onto the line of $\mathbf b$: the point $t\mathbf b$ closest to $\mathbf a$.

:::formula Projection onto a line
$$\operatorname{proj}_{\mathbf b}\mathbf a=\frac{\mathbf a\cdot\mathbf b}{\mathbf b\cdot\mathbf b}\,\mathbf b$$

The leftover $\mathbf a-\operatorname{proj}_{\mathbf b}\mathbf a$ is orthogonal to $\mathbf b$. For a unit $\mathbf q$: $(\mathbf a\cdot\mathbf q)\,\mathbf q$, matrix $\mathbf q\mathbf q^\top$.
:::

```ng-figure
id: c02-projection
title: The shadow of a on b
svg:
<svg viewBox="0 0 320 190" role="img" aria-label="Two arrows from a common origin: a rising steeply, b long and nearly flat; a dashed perpendicular drops from the tip of a onto b; the foot marks the projection" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,160 L290,110" stroke-width="2"/>
<path d="M280,109 l10,1 l-7,7" stroke-width="2"/>
<path d="M40,160 L170,40" stroke-width="2"/>
<path d="M160,42 l10,-2 l-3,10" stroke-width="2"/>
<path d="M40,160 L188,130" class="u" stroke-width="4"/>
<path d="M188,130 L170,40" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/>
<path d="M178,132 L176,122 L186,120" stroke-width="1"/>
<path d="M70,154 A31,31 0 0 0 63,139" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<circle cx="40" cy="160" r="3"/>
<text x="26" y="178">O</text>
<text x="176" y="34">a</text>
<text x="296" y="112">b</text>
<text x="76" y="146">θ</text>
<text x="200" y="152">proj = (a·b / b·b) b</text>
<text x="196" y="74">a − proj</text>
</g>
</svg>
caption: Drop a perpendicular from the tip of a onto the line of b. The foot is the projection; what is left over is at right angles to b.
part: 105, 100 | Vector a | The vector being explained.
part: 250, 118 | Vector b | The direction we explain it along.
part: 120, 144 | Projection | Length $\lVert\mathbf a\rVert\cos\theta$ along b: the part of a that b can account for.
part: 182, 102 | Leftover | $\mathbf a-\text{proj}$, orthogonal to b: what b cannot explain.
```

```ng-draw
id: c02-draw-projection
title: Draw the projection from memory
svg: ref: notes#c02-projection
time: 3
```

A set of unit vectors that are pairwise orthogonal is **orthonormal**. With an orthonormal basis $\mathbf q_1,\dots,\mathbf q_d$ every vector splits into independent shadows, $\mathbf a=\sum_i(\mathbf a\cdot\mathbf q_i)\,\mathbf q_i$, and nothing needs solving. This is why Chapter 1's least squares becomes trivial when the columns are orthonormal ($Q$): the normal equations $Q^\top Q\mathbf w=Q^\top\mathbf y$ collapse to $\mathbf w=Q^\top\mathbf y$. It is also why a Fourier spectrum (a fan's vibration, a building's daily load cycle) is just a list of shadows on sines.

How do we get an orthonormal basis from an arbitrary one? Strip each new vector of its shadows on the ones already done.

```ng-steps
id: c02-gram-schmidt
title: Gram–Schmidt in two dimensions
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Two vectors v1 along the ground and v2 leaning up; v2's shadow on v1 is removed, leaving a vertical vector, which is scaled to unit length" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,170 L270,170" stroke-width="2"/><path d="M260,165 l10,5 l-10,5" stroke-width="2"/>
<path d="M60,170 L190,50" stroke-width="2"/><path d="M180,52 l10,-2 l-3,10" stroke-width="2"/>
<g fill="currentColor" stroke="none"><text x="274" y="186">v₁</text><text x="196" y="46">v₂</text></g>
<g data-step="1"><path d="M60,170 L120,170" stroke="#E0B400" stroke-width="4"/><text x="80" y="190" fill="currentColor" stroke="none">q₁</text></g>
<g data-step="2"><path d="M190,50 L190,170" stroke-dasharray="5 3"/><path class="u" d="M60,170 L190,170" stroke-width="3"/><text x="132" y="160" fill="currentColor" stroke="none">shadow</text></g>
<g data-step="3"><path class="flow u" d="M60,170 L60,50" stroke-width="2"/><path d="M60,182 L60,170" stroke-width="1"/><text x="20" y="60" fill="currentColor" stroke="none">u₂</text></g>
<g data-step="4"><path d="M60,170 L60,110" stroke="#E0B400" stroke-width="4"/><text x="34" y="118" fill="currentColor" stroke="none">q₂</text><path d="M60,160 L70,160 L70,170" stroke-width="1"/></g>
</svg>
step: **Normalise the first vector:** $\mathbf q_1=\mathbf v_1/\lVert\mathbf v_1\rVert$.
step: **Find the shadow** of $\mathbf v_2$ on $\mathbf q_1$: $(\mathbf v_2\cdot\mathbf q_1)\,\mathbf q_1$.
step: **Subtract it:** $\mathbf u_2=\mathbf v_2-(\mathbf v_2\cdot\mathbf q_1)\mathbf q_1$ is orthogonal to $\mathbf q_1$.
step: **Normalise:** $\mathbf q_2=\mathbf u_2/\lVert\mathbf u_2\rVert$. For $\mathbf v_3$, subtract its shadows on $\mathbf q_1$ and $\mathbf q_2$, and so on; a zero leftover means $\mathbf v_k$ was dependent.
```

```ng-mnemonic
id: c02-subtract-shadow
title: The one move of Gram–Schmidt
trick: **Subtract the shadows, keep the rest, rescale**
meaning: Each new vector loses its projections on the finished $\mathbf q$'s; what remains is orthogonal to all of them.
prompt: What is the single repeated move of Gram–Schmidt?
```

Here it is in NumPy, with the projection example from the worked example first:

```python
import numpy as np
a = np.array([3., 4., 0.])
b = np.array([4., 0., 3.])
cos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(a @ b, cos, np.degrees(np.arccos(cos)))
p = (a @ b) / (b @ b) * b          # projection of a on b
print("proj:", p, "residual . b:", (a - p) @ b)

def gram_schmidt(A, tol=1e-10):
    Q = []
    for v in A.T:                  # columns, in order
        for q in Q:
            v = v - (q @ v) * q    # remove the part along q
        n = np.linalg.norm(v)
        if n > tol:                # skip dependent columns
            Q.append(v / n)
    return np.array(Q).T

A = np.array([[1., 1., 0.],
              [1., 0., 1.],
              [0., 1., 1.]])
Q = gram_schmidt(A)
print(np.round(Q, 3))
print("Q^T Q = I:", np.allclose(Q.T @ Q, np.eye(3)))
```

It prints $12$, $0.48$, $61.3^\circ$, the projection $(1.92, 0, 1.44)$ with a residual dot product of about $4\times10^{-16}$ (rounding, not an error), and an orthonormal $Q$ whose first column is $(0.707, 0.707, 0)$. Note the inner line uses the *updated* `v`: that is **modified** Gram–Schmidt. The classical version, which projects the *original* vector, is algebraically identical and numerically treacherous (Problem 17 shows it losing orthogonality completely).

```ng-numerical
id: c02-shadow-length
title: The shadow on a unit direction
question: Find the length of the shadow of $\mathbf a=({{p}},{{q}})$ on the direction of $(3,4)$, and the length of the leftover.
var: p | 1 | 9 | 1
var: q | -4 | 6 | 1
let: s = (3*p+4*q)/5
answer: sqrt(p^2+q^2-s^2)
dp: 3
step: Unit direction $\mathbf u=(0.6,0.8)$; shadow $\mathbf a\cdot\mathbf u={{s:3}}$
step: Pythagoras: leftover $=\sqrt{\lVert\mathbf a\rVert^2-{{s:3}}^2}=$ **{{sqrt(p^2+q^2-s^2):3}}**
```

```ng-video
id: watch-gram-schmidt
title: 17. Orthogonal Matrices and Gram-Schmidt
youtube: https://www.youtube.com/watch?v=0MtwqhIwdrI
channel: MIT OpenCourseWare
note: Gilbert Strang runs Gram–Schmidt on the board. Afterwards, orthogonalise three vectors of your own by hand and check every pair has dot product zero.
```

**In one breath:** projection keeps the part of a vector along a direction and leaves an orthogonal remainder. Gram–Schmidt repeats that move to build an orthonormal basis, in which every coordinate is just a shadow.

## Similarity and the geometry of meaning

Search engines, recommenders, retrieval for language models and every attention layer rank things by an inner product. Three choices look alike and are not:

```ng-compare
id: c02-similarity-measures
title: Three ways to say "these are alike"
cols: Cares about length? | Typical use
row: Dot product $\mathbf a\cdot\mathbf b$ | yes | attention, linear models
row: Cosine | no | text and embedding search
row: Distance $\lVert\mathbf a-\mathbf b\rVert$ | yes | neighbours, clustering
```

For **unit** vectors they agree: $\lVert\mathbf a-\mathbf b\rVert^2=2-2\cos\theta$, so ranking by cosine and by distance give the same order. For unnormalised vectors the dot product rewards length: a long document, or a very common word, looks similar to everything.

Where do the vectors for words come from? Zellig Harris proposed in 1954 that words with similar meanings occur in similar contexts (the **distributional hypothesis**). So describe each word by the counts of its neighbours. Here is a ten-sentence corpus about a plant room and the idea in full:

```python
corpus = """the chiller cools the water
the chiller cools the loop
the tower cools the water
the tower rejects the heat
the pump moves the water
the pump moves the loop
the fan moves the air
the fan moves the supply
the coil cools the air
the coil cools the supply""".split("\n")
words = sorted({w for s in corpus for w in s.split()})
ix = {w: i for i, w in enumerate(words)}
C = np.zeros((len(words), len(words)))
for s in corpus:
    t = [ix[w] for w in s.split()]
    for i, w in enumerate(t):        # one word each side
        for c in t[max(0, i - 1):i] + t[i + 1:i + 2]:
            C[w, c] += 1

def neighbours(M, w, k=3):
    U = M / np.linalg.norm(M, axis=1, keepdims=True)
    s = U @ U[ix[w]]                 # cosine with every word
    order = [j for j in np.argsort(-s) if j != ix[w]]
    return [(words[j], round(float(s[j]), 2))
            for j in order[:k]]

print("raw: ", neighbours(C, "chiller"), neighbours(C, "fan"))
P = C / C.sum()                      # joint probabilities
pw = P.sum(1, keepdims=True)
with np.errstate(divide="ignore"):
    pmi = np.log(P / (pw * pw.T))
ppmi = np.maximum(pmi, 0)            # keep only surprises
print("ppmi:", neighbours(ppmi, "chiller"),
      neighbours(ppmi, "fan"))
```

Nobody told the program what a chiller is. From the company it keeps, its nearest word is *coil* (cosine 1.0: both "cool"), and *fan*'s is *pump* (both "move"). But the raw counts also put *heat* at 0.71 from *fan*, only because both sit next to *the*. **PPMI** (positive pointwise mutual information, $\max(0,\log\frac{p(w,c)}{p(w)p(c)})$) keeps only co-occurrences that are more frequent than chance, and *heat* drops to 0.18. Very common context words carry almost no meaning; weighting them down is half the art. In 2014 Levy and Goldberg showed that the famous word2vec method is, in effect, factorising a shifted version of exactly this PMI matrix (the third sheet derives it).

<aside class="side-note"><b>Research digest: Levy and Goldberg (2014).</b> <b>Established:</b> if the vectors have enough dimensions, the best word2vec scores are $\mathbf w\cdot\mathbf c=\text{PMI}-\log k$, $k$ the number of noise samples. <b>What it assumes:</b> every score can be set freely; at 300 dimensions it cannot, so training is a weighted low-rank fit, not an SVD. <b>The follow-up</b> (Levy, Goldberg and Dagan, 2015): tuned alike, counting and neural methods come much closer than earlier papers reported. <b>Open:</b> why the low-rank fit generalises as well as it does. On paper: Problems 25–28.</aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · Cornell, 1975</span><b class="discovery__title">Documents become vectors</b><p>Gerard Salton, A. Wong and C. S. Yang described the <i>vector space model</i> for automatic indexing in 1975: each document a vector of term weights, relevance measured by the cosine between a query and a document. Search engines ran on that idea for decades, and retrieval for language models still ranks by an inner product.</p><p class="discovery__why"><b>Why it matters here:</b> "meaning as a direction" was an engineering decision in information retrieval long before neural networks.</p></aside>

Word2vec (Mikolov and colleagues, 2013) learned dense vectors and reported that $\text{king}-\text{man}+\text{woman}$ lands nearest to *queen*. Read that claim critically: the evaluation excluded the three input words from the possible answers, and without that rule the nearest vector is often *king* itself (Nissim, van Noord and van der Goot, 2020). Some linear structure is real; how much, and what it means, is argued over (Problem 19).

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/goodfellow_ian/status/1133528189651677184">The king − man + woman result was misleading</a> · Ian Goodfellow (@goodfellow_ian), 2019. The inventor of GANs on the same evaluation trap as the paragraph above: the famous analogy works only because the answer may not be one of the input words. <i>Opens X in a new tab.</i></aside>

**Before you read on.** Take two vectors with 768 random components each, like two untrained word embeddings. Guess the angle between them: closer to 0°, 45° or 90°, and how close? Write the guess down; the next section answers it.

```ng-fill
id: c02-which-measure
title: Which similarity fits?
cols: Situation | Measure
row: Ranking documents of very different lengths by topic | [[cosine]]
row: Unit-length embeddings, nearest neighbours | [[cosine or distance: same order]]
row: A model where a larger vector should mean a stronger match | [[dot product]]
```

```ng-video
id: watch-word-embeddings
title: Transformers, the tech behind LLMs | Deep Learning Chapter 5
youtube: https://www.youtube.com/watch?v=wjZofJX0v4M
channel: 3Blue1Brown
start: 12:27
end: 18:25
note: Only the part on word embeddings: directions that carry meaning, and the dot product as similarity. Afterwards, write which claims in it are measured and which are only a helpful picture.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/helloiamleonie/status/1917585904321061052">When is the dot product the same as cosine?</a> · Leonie Monigatti (@helloiamleonie), 2025. A vector-search practitioner on the choice in the table above: when the dot product and cosine agree, and which one costs less. Before you open it, write on paper why unit length makes them agree. <i>Opens X in a new tab.</i></aside>

**In one breath:** words become vectors by counting the company they keep, and similarity becomes a cosine. Weighting by surprise (PMI) matters, and famous analogy results depend on how they were evaluated.

## High dimensions break your intuition

Run the experiment before believing anything. Draw points with independent standard normal components and measure three things: the length of each point, the cosine between random pairs, and the ratio of the farthest to the nearest neighbour of one point.

```python
rng = np.random.default_rng(0)
print("d  norm/sqrt(d)  sd(norm)  sd(cos)*sqrt(d)  far/near")
for d in [3, 30, 300, 3000]:
    X = rng.normal(size=(2000, d))       # 2000 random points
    r = np.linalg.norm(X, axis=1)
    U = X / r[:, None]                   # unit vectors
    cos = (U[:1000] * U[1000:]).sum(1)   # 1000 random pairs
    D = np.linalg.norm(X[1:] - X[0], axis=1)
    print(d, round(r.mean() / np.sqrt(d), 3),
          round(r.std(), 3), round(cos.std() * np.sqrt(d), 3),
          round(D.max() / D.min(), 2))
```

Our run gave:

| $d$ | sd(cos) × $\sqrt d$ | farthest / nearest |
|---|---|---|
| 3 | 0.995 | 35.5 |
| 30 | 1.000 | 2.33 |
| 300 | 0.980 | 1.25 |
| 3000 | 1.031 | 1.08 |

The mean length divided by $\sqrt d$ came out 0.921, 0.992, 1.000 and 0.999, and the spread of the length 0.654, 0.686, 0.677 and 0.709.

Three surprises, each with a short proof.

**1. Random directions are nearly orthogonal.** Let $\mathbf u$ be a random unit vector. By symmetry every $u_i^2$ has the same mean, and they add to 1, so $\mathbb E[u_1^2]=1/d$. The cosine with any fixed unit vector (rotate it to $\mathbf e_1$) is $u_1$, so

:::formula Random directions in d dimensions
$$\mathbb E[\cos\theta]=0,\qquad\mathbb E[\cos^2\theta]=\frac1d$$

Typical $\lvert\cos\theta\rvert\approx1/\sqrt d$: at $d=768$, about $0.036$, an angle within about $2^\circ$ of $90^\circ$.
:::

That answers the question before this section: 90°, give or take about two degrees. The middle column of the table confirms $\text{sd}(\cos)\sqrt d\approx1$ at every $d$.

**2. Lengths concentrate.** $\lVert\mathbf x\rVert^2=\sum x_i^2$ has mean $d$ and variance $2d$ (each $x_i^2$ has variance 2). So $\lVert\mathbf x\rVert\approx\sqrt d$ with a spread that stays near $1/\sqrt2\approx0.71$ however large $d$ gets: almost all the points sit on a thin shell. The run's lengths show it.

**3. Distances concentrate.** Two random points are about $\sqrt{2d}$ apart, all of them, so at $d=3000$ the farthest neighbour is only 8 % farther than the nearest. "Nearest neighbour" means little for random data. It only means something because real data is not random: it lies near low-dimensional structure (Chapter 4).

```ng-graph
id: c02-cos-density
title: How the angle between random directions concentrates
x: cosine between two random directions | -1 | 1
y: relative density | 0 | 1.05
curve: exact shape | pow(1 - x^2, (d - 3)/2)
curve: normal, sd 1/sqrt(d) | exp(-d*x^2/2)
slider: d | dimension $d$ | 3 | 800 | 1 | 10
preset: 3-D | d=3
preset: Small embedding | d=64
preset: BERT-size | d=768
note: The exact density of the cosine is proportional to $(1-c^2)^{(d-3)/2}$. At $d=3$ every cosine is equally likely; by $d=768$ it is a spike at 0 of width about $1/\sqrt d$.
```

The same arithmetic explains a line in every Transformer. An attention score is $\mathbf q\cdot\mathbf k$ with $d$ components of unit variance, so its variance is $d$. At $d=64$ the scores have spread 8, and a softmax over scores 8 apart gives odds of $e^8\approx2981$ to 1: the attention is saturated and its gradients vanish. Dividing by $\sqrt d$ restores unit spread. That is the $\sqrt{d_k}$ in "scaled dot-product attention" (Vaswani and colleagues, 2017; Chapter 24).

Near-orthogonality is also a resource. The last lines of our run pack 2 000 random unit vectors into 256 dimensions:

```python
U = rng.normal(size=(2000, 256))
U /= np.linalg.norm(U, axis=1, keepdims=True)
G = np.abs(U @ U.T - np.eye(2000))       # |cos| of every pair
print("2000 vectors in 256-d, largest |cos|:", G.max().round(3),
      "angle >=", np.degrees(np.arccos(G.max())).round(1))
```

Every one of the two million pairs is at least $72.3^\circ$ apart (largest $\lvert\cos\rvert$ 0.305). Allow a little interference and a space of dimension $d$ holds far more than $d$ almost-independent directions. The Johnson–Lindenstrauss lemma (1984) is the precise version: $n$ points can be mapped into about $\log n/\varepsilon^2$ dimensions while every distance changes by less than a factor $1\pm\varepsilon$.

<aside class="side-note"><b>Established:</b> concentration of norms, near-orthogonality of random directions and the Johnson–Lindenstrauss lemma are theorems. <b>Open:</b> the <i>superposition hypothesis</i>, that trained networks exploit this room by storing more features than they have neurons, each as a nearly orthogonal direction (Elhage and colleagues, 2022). It is demonstrated in toy models; how much of a large model works this way is not settled.</aside>

```ng-mnemonic
id: c02-strangers
title: Two random vectors in high dimensions are…
trick: **In a crowd of a thousand dimensions, everyone is a stranger**
meaning: Random directions are almost orthogonal ($\lvert\cos\rvert\approx1/\sqrt d$) and all about the same distance apart.
prompt: What angle do two random high-dimensional vectors make, and how close to it?
```

```ng-numerical
id: c02-typical-angle
title: How far from 90°?
question: Two random directions in $d={{d}}$ dimensions. Estimate the typical deviation of their angle from $90^\circ$, in degrees.
var: d | 64 | 4096 | 64
answer: 57.2958/sqrt(d)
dp: 2
step: Typical $\lvert\cos\theta\rvert\approx1/\sqrt{ {{d}} }={{1/sqrt(d):4}}$
step: Near $90^\circ$, $\cos\theta\approx$ (deviation in radians), so the deviation is about **{{57.2958/sqrt(d):2}}°**
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/rohanpaul_ai/status/1754190135359615327">Cosine similarity and high dimensions in text embeddings</a> · Rohan Paul (@rohanpaul_ai), 2024. A post on why embedding search uses cosine and what high dimension does to it. Read it after the simulation and mark which of its claims this section proved and which it only states. <i>Opens X in a new tab.</i></aside>

**In one breath:** in high dimensions random vectors are nearly orthogonal, have almost equal lengths and almost equal distances. That is why attention divides by $\sqrt d$, why nearest neighbours need structured data, and why a space can hold more near-independent directions than it has axes.

## Train your dragon: who keeps company with whom

The dragon table schedules no new model this chapter, but your egg can already teach this chapter's lesson. Describe each character of your corpus by what follows it and what precedes it, and ask which characters keep the same company. Save as `dragon/company.py` and run `python dragon/company.py dragon/corpus.txt`:

```python
import numpy as np, sys
text = open(sys.argv[1], encoding="utf-8").read().lower()
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
ids = np.array([ix[c] for c in text])
V = len(chars)
C = np.zeros((V, V))
np.add.at(C, (ids[:-1], ids[1:]), 1)  # C[a, b]: a, then b
M = np.hstack([C, C.T])               # what follows, what precedes
M /= np.linalg.norm(M, axis=1, keepdims=True) + 1e-12
S = M @ M.T                           # cosine of every pair
for c in "aet.5":
    if c in ix:
        top = [j for j in np.argsort(-S[ix[c]]) if j != ix[c]][:3]
        print(repr(c), [(chars[j], round(float(S[ix[c], j]), 2))
                        for j in top])
```

On the English rule file we tested it with, the nearest neighbours of *a* were *o* (0.81) and *i* (0.80); of *.* were *;*, *:* and *,* (0.84–0.86); of *5* were *7*, *3* and *8*. Vowels, punctuation and digits sort themselves into families with no labels at all. The matrix `C` is also your next dragon: normalise each row and it is a bigram model, which Chapter 6 trains properly. Write down which families appear in your own text, and one that surprises you.

```ng-explain
id: c02-dragon-families
prompt: In two lines, say why vowels end up with similar vectors in this program, using only the idea of "company".
lines: 2
answer: Vowels tend to sit between the same consonants, so their rows of "what comes before" and "what comes after" counts point in similar directions, and the cosine between them is high.
```

**In one breath:** describing each character by its neighbours, and comparing by cosine, already groups vowels, digits and punctuation in your own text. The count matrix is the seed of the bigram dragon.

## What is known, what is open

| Claim | Status |
|---|---|
| Cauchy–Schwarz, projection theorem | Established (proofs) |
| Random directions nearly orthogonal | Established (proofs) |
| Johnson–Lindenstrauss lemma | Established (1984) |
| word2vec ≈ factorising shifted PMI | Established for one variant |
| Analogies show linear structure | Partly: depends on scoring |
| Concepts in large models are directions | **Open** |
| Large models use superposition | **Open** (toy models only) |

<aside class="side-note"><b>Connections.</b> *Physics:* work, $W=\mathbf F\cdot\mathbf d$, was the first dot product; in quantum mechanics states are unit vectors and the squared inner product of two states is a probability, in a space Erhard Schmidt helped define. *Statistics:* correlation is a cosine, and regression is projection (Chapter 1). *Signal processing:* a Fourier coefficient is a shadow on a sine, and a matched filter detects a known waveform by an inner product. *Neuroscience:* a population of neurons firing is a vector of rates, and many models read out what it encodes with weighted sums. *Linguistics:* J. R. Firth (1957) and Harris (1954) argued that meaning shows in distribution; embeddings are that idea at scale, and whether distribution captures all of meaning is an old, unsettled argument.</aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris, St Petersburg and Berlin, 1821–1888</span><b class="discovery__title">One inequality, three names</b><p>Augustin-Louis Cauchy proved the inequality for finite sums in his 1821 analysis course. Viktor Bunyakovsky gave the version for integrals in 1859, and Hermann Schwarz, unaware of it, gave the integral version again with the modern quadratic proof in 1888. Gram–Schmidt has a similar story: Laplace used the modified form early in the 1800s, Gram published in 1883 and Schmidt in 1907.</p><p class="discovery__why"><b>Why it matters here:</b> the same proof works for sums and integrals because it only uses the three rules of an inner product.</p></aside>

**Read, critically.** Each adds something this chapter could not:
- [Mikolov et al., *Efficient Estimation of Word Representations in Vector Space* (2013)](https://arxiv.org/abs/1301.3781). Ask: which result depends on how the analogy test was scored?
- [Levy and Goldberg, *Neural Word Embedding as Implicit Matrix Factorization* (NeurIPS 2014)](https://proceedings.neurips.cc/paper/2014/hash/b78666971ceae55a8e87efb7cbfd9ad4-Abstract.html). Ask: what does a neural method buy over counting and PMI?
- [Levy, Goldberg and Dagan, *Improving Distributional Similarity with Lessons Learned from Word Embeddings* (TACL, 2015)](https://aclanthology.org/Q15-1016/). Ask: which of word2vec's gains belong to the algorithm, and which to its settings?
- [Nissim, van Noord and van der Goot, *Fair Is Better than Sensational* (Computational Linguistics, 2020)](https://aclanthology.org/2020.cl-2.7). Ask: what control would you have run in 2013?
- [Elhage et al., *Toy Models of Superposition* (2022)](https://arxiv.org/abs/2209.10652). Ask: which result would fail if features were not sparse?
- Book: [Vershynin, *High-Dimensional Probability* (Cambridge, 2018)](https://www.cambridge.org/core/books/highdimensional-probability/797C466DA29743D2C8213493BD2D2102), chapters 3 and 5, for concentration done properly.

```ng-fill
id: c02-known-open
title: Established or open?
cols: Claim | Status
row: $\lvert\cos\theta\rvert\le1$ in every dimension | [[established (Cauchy–Schwarz)]]
row: Random 768-dimensional directions are nearly orthogonal | [[established]]
row: Every concept in a large model is one direction | [[open]]
```

**In one breath:** the geometry of this chapter is proven mathematics; whether trained models really store meaning as directions, and how many, is an active research question.

## The mastery gate

Pass these on paper and in code without the notes, then tick **L**.

1. **Derive without notes.** Cauchy–Schwarz with its equality case; the projection formula and why the leftover is orthogonal; $\mathbb E[\cos^2\theta]=1/d$ for random directions.
2. **Rebuild from a blank file.** Modified Gram–Schmidt with a test that $Q^\top Q=I$, and cosine nearest neighbours over any small matrix of vectors.
3. **Find the failure.** A colleague's embedding search returns the same five words for every query. The vectors were never centred, and they share a large common component. Explain with an inner-product calculation why all cosines become high, and give the fix. (Problem 18 works it.)

```ng-derive
id: c02-derive-random
title: Why random directions are nearly orthogonal
prompt: For a uniformly random unit vector $\mathbf u\in\mathbb R^d$ and a fixed unit vector $\mathbf v$, show $\mathbb E[\mathbf u\cdot\mathbf v]=0$ and $\mathbb E[(\mathbf u\cdot\mathbf v)^2]=1/d$, and deduce the typical angle at $d=768$.
time: 8
check: Rotate so that $\mathbf v=\mathbf e_1$; then $\mathbf u\cdot\mathbf v=u_1$ | 1
check: Symmetry $u_1\to-u_1$ gives mean 0 | 1
check: All $\mathbb E[u_i^2]$ equal and add to 1, so each is $1/d$ | 1
check: $1/\sqrt{768}\approx0.036$: within about $2^\circ$ of $90^\circ$ | 1
```

**Mentor check.** Answer on paper. If you study with a mentor or teacher, send them a photo of your answers.

- Prove, in four lines, that Pearson's correlation coefficient lies between −1 and 1, and say exactly when it equals 1.
- **Predict before you run:** in the high-dimensional experiment, replace the normal components by uniform ones on $[-1,1]$. Which columns of the table change and which do not? Then run it and explain.
- Raw counts made *fan* look 0.71 similar to *heat*. Give one more weighting, other than PPMI, that would fix it, and say what it assumes.
- **Your own idea:** design a test of whether "vowel-ness" is a single direction in the character vectors of `dragon/company.py`. What result would prove the idea wrong?

```ng-explain
id: c02-explain-friend
prompt: Explain to a friend why two random arrows in a thousand-dimensional space are almost certainly at right angles, without using any symbols.
lines: 5
```

**In one breath:** the gate asks you to prove the inequality, rebuild the algorithm and diagnose a failure of similarity search. Your answers to the mentor check decide the next step.
