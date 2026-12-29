# Ch 5 · Continuity and Differentiability

Put a graph under a magnifying glass and go closer and closer to one point. What do you see? This whole chapter is that one question, asked in three steps: ***is it joined, is it straight, and how steep is it?*** Joined is **[[continuity]]**. Straight under the glass is **[[differentiability]]**. How steep is the **[[derivative]]**. The rules that follow, for functions inside functions, tangled curves, inverse functions and logs, are ways to answer "how steep?" when the formula is awkward.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 5](https://ncert.nic.in/textbook.php?lemh1=5-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Limits and the standard limits** such as $\dfrac{\sin x}{x}\to1$ (Class 11, Limits and Derivatives).
- **Derivatives of $x^n$, $\sin x$, $\cos x$** and the product and quotient rules (Class 11, Limits and Derivatives).
- **Inverse trigonometric functions** and their principal values (Class 12 Ch 2).
- **Trigonometric identities** such as $1-\cos2\theta=2\sin^2\theta$ (Class 11, Trigonometric Functions).
:::

## Zoom in on one point

*NCERT 5.1, 5.2 · Definition 1 · Examples 1 to 4 · Exercise 5.1, Q 1, 2*

```ng-figure
id: ch05-zoom
title: One graph under the lens
svg:
<svg viewBox="0 0 330 226" role="img" aria-label="One graph under a lens at three places: a straight line, a corner and a break" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,100L322,100" stroke-opacity="0.6"/><path d="M14,74L16,72.1L18,70.2L20,68.2L22,66.3L24,64.4L26,62.6L28,60.7L30,58.9L32,57.1L34,55.3L36,53.5L38,51.8L40,50.2L42,48.5L44,47L46,45.4L48,43.9L50,42.5L52,41.1L54,39.8L56,38.6L58,37.4L60,36.2L62,35.2L64,34.2L66,33.2L68,32.4L70,31.6L72,30.9L74,30.3L76,29.7L78,29.2L80,28.8L82,28.5L84,28.3L86,28.1L88,28L90,28L92,28.1L94,28.3L96,28.5L98,28.8L100,29.2L102,29.7L104,30.3L106,30.9L108,31.6L110,32.4L112,33.2L114,34.2L116,35.2L118,36.2L120,37.4" class="u" stroke-width="2.4"/><path d="M120,37.4L166,84L214,34L250,30" class="u" stroke-width="2.4"/><path d="M250,74L276,62L318,56" class="u" stroke-width="2.4"/><circle cx="250" cy="30" r="4" fill="currentColor" class="u"/><circle cx="250" cy="74" r="4" class="u" stroke-width="2"/><circle cx="52" cy="41.1" r="8" stroke="#E0B400" stroke-width="2"/><path d="M52,50.1L56,127" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="56" cy="164" r="37" stroke-width="2"/><circle cx="166" cy="84" r="8" stroke="#E0B400" stroke-width="2"/><path d="M166,93L166,127" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="166" cy="164" r="37" stroke-width="2"/><circle cx="250" cy="52" r="9" stroke="#E0B400" stroke-width="2"/><path d="M250,61L274,127" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="274" cy="164" r="37" stroke-width="2"/><path d="M23,179.6L89,148.4" class="u" stroke-width="2.4"/><path d="M140,140L166,174L191,139" class="u" stroke-width="2.4"/><path d="M239,150L274,148" class="u" stroke-width="2.4"/><path d="M274,180L307,172" class="u" stroke-width="2.4"/><circle cx="274" cy="148" r="4" fill="currentColor" class="u"/><circle cx="274" cy="180" r="4" class="u" stroke-width="2"/><text x="56" y="219" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">straight</text><text x="166" y="219" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a corner</text><text x="274" y="219" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a break</text></svg>
caption: Go close enough and a point shows its true nature.
part: 66, 184 | Joined and straight | Continuous, and it has one clear slope.
part: 166, 152 | Joined, but a corner | Continuous, but two slopes meet, so no derivative.
part: 256, 164 | Broken | Not continuous. Asking for a slope here makes no sense.
```

Start with *joined*. Three numbers have to agree: what the [[function]] approaches from the left, what it approaches from the right, and what it actually *is* at the point.

:::formula Continuity at a point
$$\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)$$
:::

The first two are the [[left-hand limit]] (LHL) and the right-hand limit (RHL). For $f(x)=x^2+1$ at $x=2$ all three are 5: continuous. Now change just one value, $f(2)=9$. Both [[limits|limit]] are still 5, but the point has left the curve.

:::tip Compare with the value too
LHL = RHL is not enough. The common value must also equal $f(a)$. Write all three lines; each one carries marks.
:::

```ng-mnemonic
id: three-way-handshake
title: Continuity at x = a
trick: A **three-way handshake**: left, right and the point itself
meaning: Left-hand limit = right-hand limit = $f(a)$. All three must be the same number.
meaning: In a "find $k$" question, write the three values and equate them.
prompt: Which three values must be equal for f to be continuous at x = a?
```

```ng-fill
id: fill-three-numbers
title: Three numbers at the point
cols: Function | LHL, RHL, value | Joined?
row: $3x-1$ at $x=2$ | [[5, 5, 5]] | [[yes]]
row: $\lvert x\rvert+2$ at $x=0$ | [[2, 2, 2]] | [[yes]]
row: $x+4$ for $x\ne1$, with $f(1)=0$ | [[5, 5, 0]] | [[no]]
```

**In one breath:** Continuous at a point means left limit = right limit = value there. Three numbers, one answer.

## Four ways to break

*NCERT 5.2, Figures 5.1 to 5.3 · Tables 5.1, 5.2*

A point where $f$ is not continuous is a **point of [[discontinuity]]**. Under the glass there are only a few things you can meet.

<figure class="fig" id="ch05-breaks">
<svg viewBox="0 0 330 262" role="img" aria-label="Four ways to break at a point: a hole, a jump, running away, endless wiggling" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12,104L152,104" stroke-opacity="0.6"/><path d="M82,108L82,8" stroke-opacity="0.35" stroke-dasharray="3 4"/><path d="M16,84L77.5,52" class="u" stroke-width="2.4"/><path d="M86,49L148,18" class="u" stroke-width="2.4"/><circle cx="82" cy="51" r="4" class="u" stroke-width="2"/><circle cx="82" cy="82" r="4.5" fill="#E0B400" stroke="none"/><path d="M178,104L318,104" stroke-opacity="0.6"/><path d="M248,108L248,8" stroke-opacity="0.35" stroke-dasharray="3 4"/><path d="M182,78L248,78" class="u" stroke-width="2.4"/><path d="M252,36L316,36" class="u" stroke-width="2.4"/><circle cx="248" cy="78" r="4.5" fill="#E0B400" stroke="none"/><circle cx="248" cy="36" r="4" class="u" stroke-width="2"/><path d="M12,228L152,228" stroke-opacity="0.6"/><path d="M82,232L82,132" stroke-opacity="0.35" stroke-dasharray="3 4"/><path d="M18,225.6L27.6,224.7L37.2,223.2L45.2,220.9L51.6,217.5L56.4,213.2L59.6,208.7L62.5,202.6L64.4,196.8L65.7,191.7L66.6,187L67.6,181.3L68.6,174.4L69.7,164.2L70.8,150.9L71.8,135.7" class="u" stroke-width="2.4"/><path d="M146,225.6L136.4,224.7L126.8,223.2L118.8,220.9L112.4,217.5L107.6,213.2L104.4,208.7L101.5,202.6L99.6,196.8L98.3,191.7L97.4,187L96.4,181.3L95.4,174.4L94.3,164.2L93.2,150.9L92.2,135.7" class="u" stroke-width="2.4"/><path d="M178,184L318,184" stroke-opacity="0.6"/><path d="M248,232L248,136" stroke-opacity="0.35" stroke-dasharray="3 4"/><path d="M315.1,148L306.8,148.7L300.3,151.1L295.1,155.1L290.8,160.5L287.2,167L284.2,174.3L281.7,182.1L279.4,190L277.5,197.6L275.7,204.6L274.2,210.5L272.8,215.2L271.6,218.4L270.5,219.9L269.4,219.7L268.5,217.7L267.7,214.2L266.9,209.1L266.2,202.9L265.5,195.8L264.9,188.1L264.3,180.2L263.7,172.4L263.2,165.3L262.8,159L262.3,154L261.9,150.4L261.5,148.4L261.1,148.1L260.8,149.6L260.3,154.2L259.9,161.5L259.5,170.8L259.1,181.3L258.8,192L258.5,202.1L258.1,210.4L257.9,216.5L257.6,219.6L257.3,219.6L257.1,216.3L256.9,210.2L256.6,201.8L256.4,191.7L256.2,181L256,170.5L255.8,161.3L255.7,154L255.5,149.5L255.3,148L255.2,149.7L255.1,154.6L254.9,162L254.8,171.4L254.6,181.9L254.5,192.6L254.4,202.6L254.3,210.9L254.2,216.7L254.1,219.7L254,219.5L253.9,216.1L253.8,209.8L253.7,201.2L253.6,191.1L253.5,180.4L253.4,170L253.3,160.8L253.2,153.7L253.2,149.3L253.1,148L253,149.9L252.9,154.9L252.9,162.5L252.8,172L252.7,182.5L252.7,193.2L252.6,203.1L252.6,211.3L252.5,217L252.4,219.8L252.4,219.4L252.3,215.8L252.3,209.4L252.2,200.7L252.2,190.5L252.1,179.8L252.1,169.4L252,160.3L252,153.4L251.9,149.2L251.9,148L251.8,150.1L251.8,155.3L251.8,163L251.7,172.5L251.7,183.1L251.6,193.8L251.6,203.6L251.6,211.6L251.5,217.2L251.5,219.8L251.5,219.2L251.4,215.5L251.4,209L251.4,200.2L251.3,189.9L251.3,179.2L251.3,168.9L251.2,159.9L251.2,153.1L251.2,149L251.1,148.1L251.1,150.3L251.1,155.6L251.1,163.5L251,173.1L251,183.7L251,194.4L251,204.1L250.9,212L250.9,217.5L250.9,219.9L250.9,219.1L250.8,215.2L250.8,208.5L250.8,199.6L250.8,189.3L250.7,178.6L250.7,168.3L250.7,159.4L250.7,152.8L250.7,148.9L250.6,148.1L250.6,150.6L250.6,156L250.6,163.9L250.6,173.7L250.5,184.3" class="u" stroke-width="1.6"/><path d="M180.9,220L189.2,219.3L195.7,216.9L200.9,212.9L205.2,207.5L208.8,201L211.8,193.7L214.3,185.9L216.6,178L218.5,170.4L220.3,163.4L221.8,157.5L223.2,152.8L224.4,149.6L225.5,148.1L226.6,148.3L227.5,150.3L228.3,153.8L229.1,158.9L229.8,165.1L230.5,172.2L231.1,179.9L231.7,187.8L232.3,195.6L232.8,202.7L233.2,209L233.7,214L234.1,217.6L234.5,219.6L234.9,219.9L235.2,218.4L235.7,213.8L236.1,206.5L236.5,197.2L236.9,186.7L237.2,176L237.5,165.9L237.9,157.6L238.1,151.5L238.4,148.4L238.7,148.4L238.9,151.7L239.1,157.8L239.4,166.2L239.6,176.3L239.8,187L240,197.5L240.2,206.7L240.3,214L240.5,218.5L240.7,220L240.8,218.3L240.9,213.4L241.1,206L241.2,196.6L241.4,186.1L241.5,175.4L241.6,165.4L241.7,157.1L241.8,151.3L241.9,148.3L242,148.5L242.1,151.9L242.2,158.2L242.3,166.8L242.4,176.9L242.5,187.6L242.6,198L242.7,207.2L242.8,214.3L242.8,218.7L242.9,220L243,218.1L243.1,213.1L243.1,205.5L243.2,196L243.3,185.5L243.3,174.8L243.4,164.9L243.4,156.7L243.5,151L243.6,148.2L243.6,148.6L243.7,152.2L243.7,158.6L243.8,167.3L243.8,177.5L243.9,188.2L243.9,198.6L244,207.7L244,214.6L244.1,218.8L244.1,220L244.2,217.9L244.2,212.7L244.2,205L244.3,195.5L244.3,184.9L244.4,174.2L244.4,164.4L244.4,156.4L244.5,150.8L244.5,148.2L244.5,148.8L244.6,152.5L244.6,159L244.6,167.8L244.7,178.1L244.7,188.8L244.7,199.1L244.8,208.1L244.8,214.9L244.8,219L244.9,219.9L244.9,217.7L244.9,212.4L244.9,204.5L245,194.9L245,184.3L245,173.6L245,163.9L245.1,156L245.1,150.5L245.1,148.1L245.1,148.9L245.2,152.8L245.2,159.5L245.2,168.4L245.2,178.7L245.3,189.4L245.3,199.7L245.3,208.6L245.3,215.2L245.3,219.1L245.4,219.9L245.4,217.4L245.4,212L245.4,204.1L245.4,194.3L245.5,183.7" class="u" stroke-width="1.6"/><text x="82" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a hole</text><text x="248" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a jump</text><text x="82" y="252" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">runs away</text><text x="248" y="252" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">never settles</text></svg>
<figcaption>Four breaks. Gold dot: the value at the point. Open ring: a place the curve only approaches.</figcaption>
</figure>

- **A hole:** the two limits agree, but the value is missing or somewhere else.
- **A jump:** the two limits are different numbers.
- **It runs away:** near 0, $\dfrac1x$ passes every number you name. We write $\dfrac1x\to+\infty$ as $x\to0^+$.
- **It never settles:** $\sin\dfrac1x$ swings between $-1$ and $1$ faster and faster, so there is no limit at all.

Only a hole can be repaired by choosing one value well.

:::tip Infinity is not a number
Writing $+\infty$ says *how* the limit fails. It does not say that the limit exists.
:::

```ng-fill
id: fill-name-the-break
title: Name the break
cols: Function, near | What happens there
row: $\dfrac{x^2-16}{x-4}$, near 4 | [[a hole: the limit is 8]]
row: $\dfrac{\lvert x\rvert}{x}$, near 0 | [[a jump from $-1$ to $1$]]
row: $\dfrac{1}{x-2}$, near 2 | [[runs away on both sides]]
row: $\cos\dfrac1x$, near 0 | [[never settles]]
```

**In one breath:** Hole, jump, runaway, wiggle. Only the hole can be filled with one good value.

## Continuous where it lives

*NCERT Definition 2 · Examples 5 to 9, 12 · Exercise 5.1, Q 3, 14*

A function is called *continuous* when it is continuous at every point **of its [[domain]]**. So is $\dfrac1x$ continuous? Yes. Its graph is in two pieces, but the gap is at $x=0$, where the function does not live. Nobody can be blamed for not being at home in a house they do not own.

On a [[closed interval|closed-interval]] $[a,b]$ the ends have a neighbour on one side only. At $a$ you check the right-hand limit alone, at $b$ the left-hand limit alone.

:::tip Say it exactly
"$\dfrac1x$ is discontinuous at 0" is not how the book speaks. Say: "it is not defined at 0, and it is continuous at every point of its domain."
:::

```ng-explain
id: explain-where-it-lives
prompt: Is $f(x)=\dfrac{1}{x^2-9}$ a continuous function? Answer in two lines, using the word *domain*.
lines: 2
answer: The domain is all real numbers except 3 and −3. f is continuous at every point of that domain, so it is a continuous function.
```

**In one breath:** Judge a function only at points of its domain. At the end of a closed interval, one side is enough.

## Look only at the joints

*NCERT Examples 10, 11, 13, 15 · Exercise 5.1, Q 5 to 16, 19*

[[Polynomials|polynomial]], $\sin x$, $\cos x$, $e^x$ and $|x|$ never break. So when a function is built from such pieces, only the places where the rule *changes* can be guilty.

:::skeleton Worked example: find every point of discontinuity (3 marks)
*$f(x)=\begin{cases}x+4,&x\le-1\\ 3x^2,&-1<x<2\\ 5x+1,&x\ge2\end{cases}$*

Each piece is a polynomial, so $f$ is continuous except possibly at $-1$ and $2$ [1]

At $x=-1$: LHL $=f(-1)=3$, RHL $=3(-1)^2=3$. Continuous [1]

At $x=2$: LHL $=12$, RHL $=11$, not equal [½]

$\boxed{x=2}$ is the only point of discontinuity [½]
:::

The [[greatest integer function|greatest-integer-function]] $[x]$ has a joint at every integer, and every one of them is broken.

```ng-figure
id: ch05-stairs
title: The staircase y = [x]
svg:
<svg viewBox="0 0 330 236" role="img" aria-label="Graph of the greatest integer function from minus 1 to 4, a staircase with filled left ends and open right ends" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18,176L318,176" stroke-opacity="0.6"/><path d="M78,226L78,12" stroke-opacity="0.6"/><path d="M28,214L74,214" class="u" stroke-width="2.4"/><circle cx="28" cy="214" r="4.5" fill="#E0B400" stroke="none"/><circle cx="78" cy="214" r="4" class="u" stroke-width="2"/><path d="M78,176L124,176" class="u" stroke-width="2.4"/><path d="M78,176L78,210" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="78" cy="176" r="4.5" fill="#E0B400" stroke="none"/><circle cx="128" cy="176" r="4" class="u" stroke-width="2"/><path d="M128,138L174,138" class="u" stroke-width="2.4"/><path d="M128,138L128,172" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="128" cy="138" r="4.5" fill="#E0B400" stroke="none"/><circle cx="178" cy="138" r="4" class="u" stroke-width="2"/><path d="M178,100L224,100" class="u" stroke-width="2.4"/><path d="M178,100L178,134" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="178" cy="100" r="4.5" fill="#E0B400" stroke="none"/><circle cx="228" cy="100" r="4" class="u" stroke-width="2"/><path d="M228,62L274,62" class="u" stroke-width="2.4"/><path d="M228,62L228,96" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="228" cy="62" r="4.5" fill="#E0B400" stroke="none"/><circle cx="278" cy="62" r="4" class="u" stroke-width="2"/><text x="128" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="178" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="228" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="278" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="68" y="142" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1</text><text x="68" y="104" text-anchor="end" font-size="13" fill="currentColor" stroke="none">2</text><text x="68" y="66" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="90" y="219" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−1</text><text x="316" y="168" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="88" y="20" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y</text></svg>
caption: Filled dot: the value. Open ring: not reached.
part: 178, 78 | The value at 2 | At x = 2 the greatest integer is 2. The right-hand limit is 2 as well.
part: 202, 138 | The limit from the left | Just before 2 the value is still 1, so LHL = 1.
```

```ng-draw
id: draw-staircase
title: Draw y = [x] from −1 to 4
svg: ref: notes#ch05-stairs
time: 3
```

At an integer $c$ the LHL is $c-1$, but the RHL and the value are both $c$. Everywhere else the graph is flat, so it is continuous.

```ng-fill
id: fill-which-joints
title: Which joints are broken?
cols: Function | Broken at
row: $x+1$ for $x\le1$; $x^2+1$ for $x>1$ | [[nowhere: 2 and 2]]
row: $2x$ for $x<0$; $5$ for $x\ge0$ | [[$x=0$: 0 against 5]]
row: $[x]$ for $0.5<x<3.5$ | [[$x=1,2,3$]]
row: $x-[x]$ | [[every integer: 1 against 0]]
```

**In one breath:** The pieces are safe. Test the joints, one by one, with three numbers each.

## Find the missing constant

*NCERT Exercise 5.1, Q 17, 18, 26 to 30*

This is the most common board question of the chapter. Make the three numbers equal and solve. Keep four standard limits ready.

:::formula Limits as x goes to 0
$\dfrac{\sin x}{x}\to1,\quad\dfrac{1-\cos x}{x^2}\to\dfrac12$

$\dfrac{e^x-1}{x}\to1,\quad\dfrac{\log(1+x)}{x}\to1$
:::

:::skeleton Worked example: one constant (2 marks)
*$f(x)=\dfrac{1-\cos4x}{8x^2}$ for $x\ne0$ and $f(0)=k$. Find $k$ if $f$ is continuous at $x=0$.*

$f$ is continuous at $0$, so $\displaystyle\lim_{x\to0}f(x)=f(0)=k$ [½]

$$\begin{aligned}\lim_{x\to0}\frac{1-\cos4x}{8x^2}&=\lim_{x\to0}\frac{2\sin^22x}{8x^2}\\&=\lim_{x\to0}\left(\frac{\sin2x}{2x}\right)^2=1\end{aligned}$$ [1]

So $\boxed{k=1}$ [½]
:::

:::skeleton Worked example: two constants (3 marks)
*$f(x)=4$ for $x\le1$, $\;ax+b$ for $1<x<4$, $\;13$ for $x\ge4$. Find $a$ and $b$ if $f$ is continuous.*

At $x=1$: LHL $=4=f(1)$ and RHL $=a+b$. So $a+b=4$ [1]

At $x=4$: LHL $=4a+b$, RHL $=13=f(4)$, so $4a+b=13$ [1]

Subtracting: $3a=9$, so $\boxed{a=3,\ b=1}$ [1]
:::

```ng-numerical
id: num-k-for-continuity
title: Find k for continuity
question: $f(x)=kx^2$ for $x\le{{a}}$ and $f(x)={{c}}$ beyond that. Find $k$ so that $f$ is continuous at $x={{a}}$.
var: a | 2 | 5 | 1
var: c | 3 | 12 | 3
answer: c/a^2
dp: 3
step: LHL $=\lim\limits_{x\to{{a}}^-}kx^2={{a^2:0}}k$, and $f({{a}})={{a^2:0}}k$.
step: RHL $=\lim\limits_{x\to{{a}}^+}{{c}}={{c}}$.
step: Continuous at $x={{a}}$: ${{a^2:0}}k={{c}}$, so $k=$ **{{c/a^2:3}}**
```

**In one breath:** Write LHL, RHL and the value, equate them, solve. Two joints give two equations.

## Building without breaking

*NCERT 5.2.1 · Theorems 1, 2 · Examples 14, 16 to 20 · Exercise 5.1, Q 20 to 22, 31 to 34*

Glue two joined curves together and the result is joined. If $f$ and $g$ are continuous at $c$, so are $f+g$, $f-g$, $fg$, and $\dfrac fg$ provided $g(c)\ne0$. The reason is one line, because limits add:

$$\begin{aligned}\lim_{x\to c}(f+g)(x)&=\lim_{x\to c}f(x)+\lim_{x\to c}g(x)\\&=f(c)+g(c)\end{aligned}$$

One function *inside* another is safe too. If $g$ is continuous at $c$ and $f$ is continuous at $g(c)$, then the [[composite function|composite-function]] $f(g(x))$ is continuous at $c$.

So $|\cos x|$ needs no limits at all: it is $\cos x$ put inside $|x|$, and both are continuous. A [[rational function|rational-function]] is continuous wherever its denominator is not zero, and $\tan x$ wherever $\cos x\ne0$.

```ng-fill
id: fill-built-from
title: Say why it is continuous
cols: Function | Reason
row: $x^2-\sin x+5$ | [[sum of continuous functions]]
row: $\cos(x^3)$ | [[composite: $x^3$ inside cosine]]
row: $\lvert 3+x-\lvert x\rvert\rvert$ | [[a sum inside a modulus]]
row: $\sec x$, where $\cos x\ne0$ | [[quotient $1/\cos x$]]
```

**In one breath:** Sums, products, quotients (denominator not zero) and composites of continuous functions are continuous. Name the pieces and you are done.

## Squeezed to a point

*NCERT Exercise 5.1, Q 24, with one more step*

$\sin\dfrac1x$ never settles near 0. Multiply it by $x$ and the swings are trapped between two lines that close like scissors.

<figure class="fig" id="ch05-squeeze">
<svg viewBox="0 0 330 196" role="img" aria-label="The graph of x sine of 1 over x squeezed between the lines y = x and y = minus x" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,98L320,98" stroke-opacity="0.6"/><path d="M165,188L165,8" stroke-opacity="0.6"/><path d="M15,184L315,12" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M15,12L315,184" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M312.1,26.2L292.1,30.6L276.9,35.5L265,40.8L255.4,46.4L247.4,52.2L240.8,58.2L235.1,64.1L230.2,70.1L226,76L222.3,81.6L219,87.1L216,92.1L213.4,96.8L211,101.1L208.9,104.9L206.9,108.2L205.1,111L203.5,113.2L201.9,114.8L200.5,116L199.2,116.6L198,116.7L196.9,116.3L195.9,115.5L194.9,114.3L194,112.8L193.1,111L192.3,109L191.5,106.9L190.8,104.6L190.1,102.3L189.4,100L188.8,97.8L188.2,95.7L187.7,93.7L187.1,92L186.6,90.4L186.1,89.2L185.7,88.2L185.2,87.5L184.8,87.1L184.4,87L184,87.1L183.6,87.6L183.2,88.2L182.9,89.1L182.6,90.2L182.2,91.4L181.9,92.8L181.6,94.2L181.1,97.2L180.5,100.1L180,102.5L179.6,104.4L179.1,105.5L178.7,105.8L178.3,105.4L178,104.2L177.6,102.5L177.3,100.4L177,98.2L176.7,96.1L176.4,94.2L176.1,92.9L175.9,92.1L175.6,91.9L175.4,92.4L175.1,93.3L174.9,94.7L174.7,96.4L174.5,98.2L174.3,99.8L174.2,101.3L174,102.3L173.8,102.9L173.7,103L173.5,102.5L173.3,101.7L173.2,100.5L173.1,99.1L172.9,97.6L172.8,96.2L172.7,95.1L172.5,94.3L172.4,93.8L172.3,93.8L172.2,94.3L172.1,95.1L172,96.1L171.9,97.3L171.8,98.6L171.7,99.7L171.6,100.7L171.5,101.3L171.4,101.6L171.3,101.6L171.2,101.1L171.2,100.4L171.1,99.5L171,98.4L170.9,97.3L170.8,96.3L170.8,95.5L170.7,95L170.6,94.8L170.6,94.9L170.5,95.3L170.4,96L170.4,96.9L170.3,97.8L170.3,98.8L170.2,99.6L170.1,100.3L170.1,100.7L170,100.9L170,100.7L169.9,100.3L169.9,99.7L169.8,98.9L169.8,98L169.7,97.1L169.7,96.4L169.6,95.8L169.6,95.5L169.5,95.4L169.5,95.6L169.5,96L169.4,96.6L169.4,97.4L169.3,98.2L169.3,98.9L169.3,99.6L169.2,100.1L169.2,100.3L169.1,100.4L169.1,100.2L169.1,99.7L169,99.1L169,98.5L169,97.7L168.9,97L168.9,96.5L168.9,96L168.8,95.8L168.8,95.8L168.8,96.1L168.7,96.5L168.7,97.1L168.7,97.7L168.7,98.4L168.6,99L168.6,99.5L168.6,99.9L168.5,100L168.5,100L168.5,99.7L168.5,99.3L168.4,98.8L168.4,98.2L168.4,97.5L168.4,97L168.3,96.5L168.3,96.2L168.3,96.1L168.3,96.2L168.3,96.4L168.2,96.9L168.2,97.4L168.2,98L168.2,98.5L168.1,99L168.1,99.4L168.1,99.7L168.1,99.8L168.1,99.7L168,99.4L168,99L168,98.5L168,97.9L168,97.4L167.9,96.9L167.9,96.6L167.9,96.4L167.9,96.3L167.9,96.5L167.9,96.8L167.8,97.2L167.8,97.6L167.8,98.1L167.8,98.6L167.8,99.1L167.8,99.4L167.7,99.5L167.7,99.5L167.7,99.4L167.7,99.1L167.7,98.7L167.7,98.3L167.6,97.8L167.6,97.3L167.6,96.9L167.6,96.7L167.6,96.5L167.6,96.5L167.6,96.7L167.5,97L167.5,97.4L167.5,97.8L167.5,98.3L165,98" class="u" stroke-width="2"/><path d="M17.9,26.2L37.9,30.6L53.1,35.5L65,40.8L74.6,46.4L82.6,52.2L89.2,58.2L94.9,64.1L99.8,70.1L104,76L107.7,81.6L111,87.1L114,92.1L116.6,96.8L119,101.1L121.1,104.9L123.1,108.2L124.9,111L126.5,113.2L128.1,114.8L129.5,116L130.8,116.6L132,116.7L133.1,116.3L134.1,115.5L135.1,114.3L136,112.8L136.9,111L137.7,109L138.5,106.9L139.2,104.6L139.9,102.3L140.6,100L141.2,97.8L141.8,95.7L142.3,93.7L142.9,92L143.4,90.4L143.9,89.2L144.3,88.2L144.8,87.5L145.2,87.1L145.6,87L146,87.1L146.4,87.6L146.8,88.2L147.1,89.1L147.4,90.2L147.8,91.4L148.1,92.8L148.4,94.2L148.9,97.2L149.5,100.1L150,102.5L150.4,104.4L150.9,105.5L151.3,105.8L151.7,105.4L152,104.2L152.4,102.5L152.7,100.4L153,98.2L153.3,96.1L153.6,94.2L153.9,92.9L154.1,92.1L154.4,91.9L154.6,92.4L154.9,93.3L155.1,94.7L155.3,96.4L155.5,98.2L155.7,99.8L155.8,101.3L156,102.3L156.2,102.9L156.3,103L156.5,102.5L156.7,101.7L156.8,100.5L156.9,99.1L157.1,97.6L157.2,96.2L157.3,95.1L157.5,94.3L157.6,93.8L157.7,93.8L157.8,94.3L157.9,95.1L158,96.1L158.1,97.3L158.2,98.6L158.3,99.7L158.4,100.7L158.5,101.3L158.6,101.6L158.7,101.6L158.8,101.1L158.8,100.4L158.9,99.5L159,98.4L159.1,97.3L159.2,96.3L159.2,95.5L159.3,95L159.4,94.8L159.4,94.9L159.5,95.3L159.6,96L159.6,96.9L159.7,97.8L159.7,98.8L159.8,99.6L159.9,100.3L159.9,100.7L160,100.9L160,100.7L160.1,100.3L160.1,99.7L160.2,98.9L160.2,98L160.3,97.1L160.3,96.4L160.4,95.8L160.4,95.5L160.5,95.4L160.5,95.6L160.5,96L160.6,96.6L160.6,97.4L160.7,98.2L160.7,98.9L160.7,99.6L160.8,100.1L160.8,100.3L160.9,100.4L160.9,100.2L160.9,99.7L161,99.1L161,98.5L161,97.7L161.1,97L161.1,96.5L161.1,96L161.2,95.8L161.2,95.8L161.2,96.1L161.3,96.5L161.3,97.1L161.3,97.7L161.3,98.4L161.4,99L161.4,99.5L161.4,99.9L161.5,100L161.5,100L161.5,99.7L161.5,99.3L161.6,98.8L161.6,98.2L161.6,97.5L161.6,97L161.7,96.5L161.7,96.2L161.7,96.1L161.7,96.2L161.7,96.4L161.8,96.9L161.8,97.4L161.8,98L161.8,98.5L161.9,99L161.9,99.4L161.9,99.7L161.9,99.8L161.9,99.7L162,99.4L162,99L162,98.5L162,97.9L162,97.4L162.1,96.9L162.1,96.6L162.1,96.4L162.1,96.3L162.1,96.5L162.1,96.8L162.2,97.2L162.2,97.6L162.2,98.1L162.2,98.6L162.2,99.1L162.2,99.4L162.3,99.5L162.3,99.5L162.3,99.4L162.3,99.1L162.3,98.7L162.3,98.3L162.4,97.8L162.4,97.3L162.4,96.9L162.4,96.7L162.4,96.5L162.4,96.5L162.4,96.7L162.5,97L162.5,97.4L162.5,97.8L162.5,98.3L165,98" class="u" stroke-width="2"/><circle cx="165" cy="98" r="4.5" fill="#E0B400" stroke="none"/><text x="272" y="22" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = x</text><text x="272" y="186" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = −x</text></svg>
<figcaption>y = x sin(1/x), trapped between y = x and y = −x.</figcaption>
</figure>

Since $\left|\sin\dfrac1x\right|\le1$, we have $\left|x\sin\dfrac1x\right|\le|x|$, and $|x|\to0$. So the limit at 0 is 0. With $f(0)=0$, the function is continuous there.

You cannot draw this curve through 0 with a pen: it has endlessly many swings. So "without lifting the pen" is a picture, and the three equal numbers are the definition.

```ng-fill
id: fill-squeezed
title: Three cousins at x = 0, each with f(0) = 0
cols: Function | Continuous? | Slope at 0?
row: $\sin\frac1x$ | [[no]] | [[no]]
row: $x\sin\frac1x$ | [[yes]] | [[no: the chord slope is $\sin\frac1h$]]
row: $x^2\sin\frac1x$ | [[yes]] | [[yes, 0: the chord slope is $h\sin\frac1h$]]
```

**In one breath:** Something bounded times something that goes to 0 goes to 0. That is the squeeze.

## Slopes from the two sides

*NCERT 5.3 · Table 5.3 · Exercise 5.2, Q 9, 10*

Now the second step: *is it straight under the glass?* Join the point to a neighbour by a [[chord]] and let the neighbour come closer. The [[slope]] of the chord is $\dfrac{f(c+h)-f(c)}{h}$. Negative $h$ gives the left-hand derivative (LHD); positive $h$ gives the right-hand derivative (RHD).

:::formula Differentiability at a point
LHD = RHD, and both finite
:::

<figure class="fig" id="ch05-mod-corner">
<svg viewBox="0 0 320 170" role="img" aria-label="Graph of y equals mod of x minus 1, a V shape with its corner at x equals 1">
<line x1="20" y1="140" x2="300" y2="140" stroke="currentColor" stroke-width="1"/>
<line x1="60" y1="20" x2="60" y2="155" stroke="currentColor" stroke-width="1"/>
<polyline points="20,60 140,140 260,60" fill="none" stroke="#6A3FA0" stroke-width="2.5"/>
<circle cx="140" cy="140" r="4" fill="#E0B400"/>
<text x="134" y="158" font-size="12" fill="currentColor">1</text>
<text x="292" y="156" font-size="12" fill="currentColor">x</text>
<text x="46" y="28" font-size="12" fill="currentColor">y</text>
<text x="92" y="66" font-size="12" fill="currentColor">slope −1</text>
<text x="224" y="104" font-size="12" fill="currentColor">slope +1</text>
<text x="122" y="100" font-size="12" fill="currentColor">corner</text>
</svg>
<figcaption>y = |x − 1|: no break at x = 1 (continuous) but two different slopes meet there (not differentiable).</figcaption>
</figure>

:::skeleton Worked example: a corner, proved (2 marks)
$f(3)=0$ and $f(3+h)=|2h|$.

LHD $=\displaystyle\lim_{h\to0^-}\frac{|2h|}{h}=\lim_{h\to0^-}\frac{-2h}{h}=-2$ [1]

RHD $=\displaystyle\lim_{h\to0^+}\frac{|2h|}{h}=\lim_{h\to0^+}\frac{2h}{h}=2$ [½]

LHD $\ne$ RHD, so $f$ is **not differentiable** at $x=3$ [½]
:::

```ng-draw
id: draw-mod-corner
title: Sketch y = |x − 1|
svg: ref: notes#ch05-mod-corner
time: 2
```

```ng-graph
id: graph-zoom
title: Turn up the magnification
x: distance from the point | -2 | 2
y: height, same scale | -2.5 | 5
curve: smooth: y = x² near x = 1 | z*((1+x/z)^2-1)
curve: corner: y = mod x near 0 | z*abs(x/z)
slider: z | magnification | 1 | 40 | 1 | 1
preset: naked eye | z=1
preset: 5 times | z=5
preset: 40 times | z=40
note: Both graphs are enlarged equally in height and width. The parabola becomes a straight line of slope 2, which is its derivative at 1. The corner stays a corner at every magnification.
```

```ng-graph
id: graph-mod-corner
title: A corner you can move
x: x | -4 | 6
y: height y | -1 | 6
curve: y = mod(x − a) | abs(x-a)
slider: a | corner at $x=a$ | -2 | 4 | 0.5 | 1
preset: corner at x = 1 | a=1
preset: corner at x = 0 | a=0
note: The graph has no break, so the function is continuous everywhere. At the corner the slope jumps from $-1$ to $+1$, so it is not differentiable there.
```

```ng-video
id: video-differentiability-graphical
title: Differentiability at a point, read from the graph
youtube: https://www.youtube.com/watch?v=pwh1dK3vTkM
channel: Khan Academy
note: Watch how corners, jumps and vertical tangents each break differentiability. Then sketch on paper one graph of each kind and write beside it "continuous?" and "differentiable?".
```

```ng-fill
id: fill-continuous-differentiable
title: Continuous? Differentiable? At x = 0
cols: Function | Continuous at 0 | Differentiable at 0
row: $x^2$ | [[yes]] | [[yes: LHD = RHD = 0]]
row: $\lvert x\rvert$ | [[yes]] | [[no: corner, LHD $=-1$, RHD $=1$]]
row: $x\lvert x\rvert$ | [[yes]] | [[yes: LHD = RHD = 0]]
row: greatest integer $\lfloor x\rfloor$ | [[no: jump from $-1$ to $0$]] | [[no: not even continuous]]
```

```ng-compare
id: continuity-vs-differentiability
title: Continuous vs differentiable at x = a
cols: Continuous | Differentiable
row: Test | LHL = RHL = $f(a)$ | LHD = RHD (both finite)
row: Graph | no break or jump | no break and no corner
row: Link | does not guarantee differentiability | always implies continuity
row: $\lvert x-1\rvert$ at $x=1$ | yes | no: LHD $=-1$, RHD $=1$
```

**In one breath:** Slope from the left must equal slope from the right. A corner has two slopes, so it has no derivative.

## A slope needs a joined curve

*NCERT Theorem 3 and its Corollary · Miscellaneous, Q 18, 20*

Can a curve have a slope where it is broken? No. If the height jumps, the chord to a point across the jump gets steeper without end. The proof is a clever way of multiplying by 1:

$$f(x)-f(c)=\frac{f(x)-f(c)}{x-c}\cdot(x-c)$$

As $x\to c$, the first factor goes to $f'(c)$, a fixed number, and the second goes to 0. The product goes to 0, so $f(x)\to f(c)$: continuous.

```ng-derive
id: derive-diff-continuous
title: Differentiable means continuous
prompt: Prove that a function which is differentiable at $x=c$ is continuous at $x=c$. Then show with one example that the converse is false.
time: 6
check: Write $f(x)-f(c)=\dfrac{f(x)-f(c)}{x-c}\cdot(x-c)$ for $x\ne c$ | 1
check: Take the limit: $f'(c)\times0=0$ | 1
check: So $\lim\limits_{x\to c}f(x)=f(c)$: continuous | 1
check: Example: $\lvert x\rvert$ at 0, LHL = RHL = value = 0, but LHD $=-1$ and RHD $=1$ | 2
```

The [[converse]] fails at every corner. And a corner can be ironed out: $x|x|$ is $-x^2$ on the left and $x^2$ on the right, so both slopes at 0 are 0.

**In one breath:** Differentiable, so continuous. Continuous, but perhaps with a corner.

## Joining without a jerk

*Uses NCERT 5.2 and 5.3 together · a favourite case study*

A road, a ramp or a slide must not only meet; it must meet at the same slope.

<figure class="fig" id="ch05-join">
<svg viewBox="0 0 330 206" role="img" aria-label="The parabola y = x squared up to x = 2, continued by a line of the same slope and by a line of a different slope" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,184L320,184" stroke-opacity="0.6"/><path d="M24,196L24,10" stroke-opacity="0.6"/><path d="M24,184L26.6,184L29.2,183.9L31.8,183.8L34.4,183.7L37,183.5L39.6,183.3L42.2,183.1L44.8,182.8L47.4,182.5L50,182.1L52.6,181.7L55.2,181.3L57.8,180.8L60.4,180.3L63,179.8L65.6,179.2L68.2,178.5L70.8,177.9L73.4,177.2L76,176.4L78.6,175.7L81.2,174.9L83.8,174L86.4,173.1L89,172.2L91.6,171.2L94.2,170.2L96.8,169.2L99.4,168.1L102,167L104.6,165.8L107.2,164.7L109.8,163.4L112.4,162.2L115,160.9L117.6,159.5L120.2,158.1L122.8,156.7L125.4,155.3L128,153.8L130.6,152.2L133.2,150.7L135.8,149.1L138.4,147.4L141,145.8L143.6,144L146.2,142.3L148.8,140.5L151.4,138.6L154,136.8L156.6,134.9L159.2,132.9L161.8,130.9L164.4,128.9L167,126.9L169.6,124.8L172.2,122.6L174.8,120.5L177.4,118.2L180,116" class="u" stroke-width="2.4"/><path d="M180,116L290.8,19.4" stroke="#E0B400" stroke-width="3"/><path d="M180,116L297,90.5" stroke-width="2" stroke-dasharray="6 5"/><circle cx="180" cy="116" r="4.5" fill="currentColor" stroke="none"/><path d="M180,116L180,184" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="180" y="200" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="224" y="36" text-anchor="end" font-size="13" fill="currentColor" stroke="none">same slope: smooth</text><path d="M228,32L261.9,45.3" stroke-opacity="0.6"/><text x="322" y="134" text-anchor="end" font-size="13" fill="currentColor" stroke="none">other slope: corner</text><text x="94" y="150" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = x²</text></svg>
<figcaption>Both lines continue the curve without a gap. Only the gold one continues its slope.</figcaption>
</figure>

:::skeleton Worked example: a smooth joint (3 marks)
*$f(x)=x^2$ for $x\le2$ and $f(x)=mx+c$ for $x>2$. Find $m$ and $c$ so that $f$ is differentiable at $x=2$.*

Differentiable, so continuous: $4=2m+c$ [1]

LHD $=2x$ at $x=2$, that is $4$. RHD $=m$ [1]

So $m=4$, and $c=4-8$. $\boxed{m=4,\ c=-4}$ [1]
:::

:::tip Two conditions, not one
Matching the slopes alone leaves a jump. Write the continuity equation first, then the slope equation.
:::

```ng-numerical
id: num-smooth-joint
title: Join them smoothly
question: $f(x)={{k}}x^2$ for $x\le{{a}}$ and $f(x)=mx+c$ for $x>{{a}}$. Find $c$ if $f$ is differentiable at $x={{a}}$.
var: k | 1 | 4 | 1
var: a | 1 | 5 | 1
answer: -k*a^2
dp: 0
tol: 0.01
step: Slopes: $m=2\times{{k}}\times{{a}}={{2*k*a:0}}$.
step: Heights: ${{k*a^2:0}}={{2*k*a:0}}\times{{a}}+c$.
step: $c={{k*a^2:0}}-{{2*k*a^2:0}}=$ **{{-k*a^2:0}}**
```

**In one breath:** Same height gives one equation, same slope gives the other.

## The chain rule: steps multiply

*NCERT 5.3.1 · Theorem 4*

Think of a derivative as a stretch: near $x=1$ the function $x^2$ makes every tiny step 2 times as long. Then $u^3$, near $u=1$, makes that step 3 times longer again.

<figure class="fig" id="ch05-chain">
<svg viewBox="0 0 330 200" role="img" aria-label="A step in x becomes a step twice as long in u and six times as long in y" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M96,34L320,34" stroke-opacity="0.6"/><path d="M110,34L136,34" class="u" stroke-width="9" stroke-linecap="butt"/><path d="M110,25L110,43"/><path d="M136,25L136,43"/><text x="84" y="39" text-anchor="end" font-size="14" fill="currentColor" stroke="none">x</text><path d="M96,96L320,96" stroke-opacity="0.6"/><path d="M110,96L162,96" class="u" stroke-width="9" stroke-linecap="butt"/><path d="M110,87L110,105"/><path d="M162,87L162,105"/><text x="84" y="101" text-anchor="end" font-size="14" fill="currentColor" stroke="none">u = x²</text><path d="M96,158L320,158" stroke-opacity="0.6"/><path d="M110,158L266,158" class="u" stroke-width="9" stroke-linecap="butt"/><path d="M110,149L110,167"/><path d="M266,149L266,167"/><text x="84" y="163" text-anchor="end" font-size="14" fill="currentColor" stroke="none">y = u³</text><text x="146" y="28" text-anchor="start" font-size="12" fill="currentColor" stroke="none">one small step</text><text x="172" y="90" text-anchor="start" font-size="12" fill="currentColor" stroke="none">2 times as long</text><text x="226" y="116" text-anchor="start" font-size="12" fill="currentColor" stroke="none">3 times that</text><path d="M110,46L110,84" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M136,46L162,84" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M110,108L110,146" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M162,108L266,146" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="188" y="192" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">2 × 3 = 6</text></svg>
<figcaption>At x = 1. Read down: one small step, doubled, then tripled.</figcaption>
</figure>

Altogether 6 times. Check: $(x^2)^3=x^6$, whose slope at 1 is 6. Stretches in a row multiply.

:::formula Chain rule
$$\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$$
Example: $\dfrac{d}{dx}\sin(x^2)=\cos(x^2)\cdot2x$
:::

```ng-video
id: video-chain-visual
title: Visualizing the chain rule and product rule | Chapter 4, Essence of calculus
youtube: https://www.youtube.com/watch?v=YG15m2VwSjA
channel: 3Blue1Brown
note: Watch for the part on a function inside a function, where one small nudge causes the next. Then draw the three number lines yourself for $y=(x^2)^2$ at $x=1$ (steps 1, 2, 4).
```

```ng-numerical
id: num-chain-power
title: Chain rule with fresh numbers
question: $y=({{a}}x^2+{{b}})^3$. Find $\dfrac{dy}{dx}$ at $x=1$.
var: a | 1 | 3 | 1
var: b | 1 | 4 | 1
answer: 6*a*(a+b)^2
dp: 0
step: Outside: $3({{a}}x^2+{{b}})^2$; inside: ${{2*a:0}}x$.
step: $\dfrac{dy}{dx}=3({{a}}x^2+{{b}})^2\cdot{{2*a:0}}x$
step: At $x=1$: $3\times{{(a+b)^2:0}}\times{{2*a:0}}=$ **{{6*a*(a+b)^2:0}}**
```

**In one breath:** Each function in the [[chain|chain-rule]] stretches a small step. Multiply the stretches.

## Peel the layers

*NCERT Example 21 · Exercise 5.2, Q 1 to 8 · Miscellaneous, Q 1, 2, 8*

In practice: differentiate the outside and leave the inside untouched. Then multiply by the derivative of the inside. Repeat until you reach plain $x$.

:::skeleton Worked example: three layers (2 marks)
*Differentiate $y=\sin^2(x^3)$.*

Layers: square, then sine, then cube [½]

$\dfrac{dy}{dx}=2\sin(x^3)\cdot\cos(x^3)\cdot3x^2$ [1]

$\boxed{\dfrac{dy}{dx}=3x^2\sin(2x^3)}$ [½]
:::

```ng-mnemonic
id: peel-the-onion
title: Chain rule
trick: **Peel the onion**: outside layer first, then the next, and multiply
meaning: $\dfrac{d}{dx}\sin(x^2)$: outside $\sin(\ )\to\cos(x^2)$, inside $x^2\to2x$. Answer $2x\cos(x^2)$. Keep going until you have differentiated the innermost $x$.
prompt: How do you differentiate a function of a function?
```

```ng-video
id: video-chain-rule
title: The chain rule
youtube: https://www.youtube.com/watch?v=0T0QrHO56qg
channel: Khan Academy
note: Pause after each example and say which function is outside and which is inside. Then differentiate $\cos(x^3)$ and $(2x+1)^5$ on paper, peeling one layer per line.
```

:::tip Square of a sine, sine of a square
$\sin^2x$ means $(\sin x)^2$: the *square* is outside. In $\sin(x^2)$ the *sine* is outside. Name the outermost layer before you write anything.
:::

```ng-fill
id: fill-peel
title: Peel these
cols: Function | Derivative
row: $\sin(5x-2)$ | [[$5\cos(5x-2)$]]
row: $\cos(\sin x)$ | [[$-\sin(\sin x)\cos x$]]
row: $\sqrt{x^2+1}$ | [[$\dfrac{x}{\sqrt{x^2+1}}$]]
row: $\tan^3x$ | [[$3\tan^2x\sec^2x$]]
```

**In one breath:** Outside first, inside untouched, multiply by the inside's derivative, and go on inwards.

## When y is tangled with x

*NCERT 5.3.2 · Examples 22, 23 · Exercise 5.3, Q 1 to 8 · Miscellaneous, Q 14 to 16*

A [[circle]] $x^2+y^2=25$ clearly has a slope at $(3,4)$, yet it is not of the form "$y=$ something". It is an **[[implicit function]]**; $y=x^2$ is an **[[explicit|explicit-function]]** one. Differentiate the equation as it stands. Since $y$ is itself a function of $x$, the chain rule puts a $\dfrac{dy}{dx}$ on every $y$-term:

$$2x+2y\frac{dy}{dx}=0\ \Rightarrow\ \frac{dy}{dx}=-\frac xy$$

```ng-figure
id: ch05-circle
title: The slope at two points of a circle
svg:
<svg viewBox="0 0 330 236" role="img" aria-label="Circle x squared plus y squared = 25 with tangents at (3, 4) and (−4, 3), each at right angles to its radius" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,126L268,126" stroke-opacity="0.6"/><path d="M140,232L140,12" stroke-opacity="0.6"/><circle cx="140" cy="126" r="95" class="u" stroke-width="2.4"/><path d="M144.6,10.7L249.4,89.3" stroke="#E0B400" stroke-width="3"/><path d="M140,126L197,50" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="197" cy="50" r="4.5" fill="currentColor" stroke="none"/><path d="M24.7,121.4L103.3,16.6" stroke="#E0B400" stroke-width="3"/><path d="M140,126L64,69" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="64" cy="69" r="4.5" fill="currentColor" stroke="none"/><text x="209" y="44" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(3, 4), slope −¾</text><text x="56" y="60" text-anchor="end" font-size="13" fill="currentColor" stroke="none">(−4, 3)</text><text x="278" y="131" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x</text><text x="132" y="20" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y</text></svg>
caption: x² + y² = 25. The slope is −x/y at every point.
part: 172, 92 | A radius | Its slope at (3, 4) is 4/3. Multiply by −3/4 and you get −1: the tangent is perpendicular.
part: 104, 214 | The lower half | Here y is negative, so −x/y changes sign with it. One formula serves the whole circle.
part: 80, 43 | Slope at (−4, 3) | −(−4)/3 = 4/3: rising, as the drawing shows.
```

:::skeleton Worked example: a product inside (2 marks)
*Find $\dfrac{dy}{dx}$ at $(1,2)$ if $x^2+3xy+y^2=11$.*

$2x+3\left(x\dfrac{dy}{dx}+y\right)+2y\dfrac{dy}{dx}=0$ [1]

$\dfrac{dy}{dx}=-\dfrac{2x+3y}{3x+2y}$. At $(1,2)$: $\boxed{-\dfrac87}$ [1]
:::

:::tip The product of x and y
$\dfrac{d}{dx}(xy)$ is $x\dfrac{dy}{dx}+y$, not $\dfrac{dy}{dx}$. Treat $xy$ as a product of two functions of $x$.
:::

```ng-video
id: video-implicit-differentiation
title: Implicit differentiation
youtube: https://www.youtube.com/watch?v=mSVrqKZDRF4
channel: Khan Academy
note: Watch where each $\dfrac{dy}{dx}$ appears and why. Then find $\dfrac{dy}{dx}$ for $x^2+y^2=25$ on paper and check that the slope at $(3,4)$ is $-\tfrac34$.
```

```ng-numerical
id: num-implicit-slope
title: Slope of an implicit curve
question: The curve $x^2+xy+y^2={{p^2+p*q+q^2:0}}$ passes through $({{p}},{{q}})$. Find $\dfrac{dy}{dx}$ there.
var: p | 1 | 5 | 1
var: q | 1 | 5 | 1
answer: -(2*p+q)/(p+2*q)
dp: 3
step: Differentiate: $2x+x\dfrac{dy}{dx}+y+2y\dfrac{dy}{dx}=0$
step: $\dfrac{dy}{dx}=-\dfrac{2x+y}{x+2y}$
step: At $({{p}},{{q}})$: $-\dfrac{ {{2*p+q:0}} }{ {{p+2*q:0}} }=$ **{{-(2*p+q)/(p+2*q):3}}**
```

**In one breath:** Differentiate every term, put dy/dx on each y-term, collect, solve.

## Slopes of the inverse functions

*NCERT 5.3.3 · Example 24*

If $y=\sin^{-1}x$, then $\sin y=x$. That is an implicit equation, so differentiate it: $\cos y\,\dfrac{dy}{dx}=1$. The slope is $\dfrac{1}{\cos y}$, and a triangle turns $\cos y$ back into $x$.

<figure class="fig" id="ch05-tri">
<svg viewBox="0 0 300 178" role="img" aria-label="Right triangle with angle y, hypotenuse 1, opposite side x and adjacent side root of 1 minus x squared" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,146L222,146L222,28L40,146" class="u" stroke-width="2.4"/><path d="M210,146L210,134L222,134"/><path d="M76,146L75.9,143.9L75.8,141.9L75.5,139.8L75.1,137.8L74.5,135.8L73.9,133.8L73.1,131.9L72.3,130L71.3,128.2L70.2,126.4" stroke="#E0B400" stroke-width="3"/><text x="90" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text><text x="122" y="76" text-anchor="end" font-size="15" fill="currentColor" stroke="none">1</text><text x="232" y="92" text-anchor="start" font-size="15" fill="currentColor" stroke="none">x</text><text x="131" y="168" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">√(1 − x²)</text></svg>
<figcaption>sin y = x/1, so the third side is √(1 − x²), and that is cos y.</figcaption>
</figure>

:::formula Three derivatives to know cold
$\dfrac{d}{dx}\sin^{-1}x=\dfrac{1}{\sqrt{1-x^2}}$

$\dfrac{d}{dx}\cos^{-1}x=\dfrac{-1}{\sqrt{1-x^2}}$

$\dfrac{d}{dx}\tan^{-1}x=\dfrac{1}{1+x^2}$
:::

Why the plus root? On the [[principal branch]] of $\sin^{-1}$, $y$ runs from $-\dfrac\pi2$ to $\dfrac\pi2$. Cosine is not negative there. And why only $-1<x<1$? At the ends the graph stands upright, so there is no finite slope. The first two add up to 0, as they must: $\sin^{-1}x+\cos^{-1}x$ is the constant $\dfrac\pi2$.

```ng-derive
id: derive-arcsin
title: The slope of the inverse sine
prompt: Find the derivative of $\sin^{-1}x$ for $-1<x<1$, starting from $x=\sin y$. Give the reason for the sign of the root.
time: 5
check: $x=\sin y$, so $1=\cos y\,\dfrac{dy}{dx}$ | 1
check: $\cos y=\pm\sqrt{1-x^2}$ | 0.5
check: $y\in\left(-\dfrac\pi2,\dfrac\pi2\right)$, so $\cos y>0$ | 1
check: $\dfrac{dy}{dx}=\dfrac{1}{\sqrt{1-x^2}}$ | 0.5
```

```ng-numerical
id: num-arctan-slope
title: Inverse tangent with a chain
question: Find the slope of $y=\tan^{-1}({{a}}x)$ at $x={{b}}$.
var: a | 2 | 5 | 1
var: b | 1 | 3 | 1
answer: a/(1+a^2*b^2)
dp: 3
step: Outside: $\dfrac{1}{1+({{a}}x)^2}$; inside: ${{a}}$.
step: At $x={{b}}$: $\dfrac{ {{a}} }{1+{{a^2*b^2:0}}}=$ **{{a/(1+a^2*b^2):3}}**
```

**In one breath:** Turn the inverse round, differentiate, and use a triangle to write the answer in x.

## Tidy first, then differentiate

*NCERT Exercise 5.3, Q 9 to 15 · Example 40 · Miscellaneous, Q 5, 6, 13*

An [[inverse trigonometric function]] with an ugly inside is usually a simple angle in disguise. Substitute, let the inside collapse, and only then differentiate.

:::skeleton Worked example: simplify, then differentiate (3 marks)
*Differentiate $y=\tan^{-1}\dfrac{\sqrt{1+x^2}-1}{x}$, $x\ne0$.*

Put $x=\tan\theta$, so $\sqrt{1+x^2}=\sec\theta$ [½]

$$\begin{aligned}\frac{\sec\theta-1}{\tan\theta}&=\frac{1-\cos\theta}{\sin\theta}\\&=\tan\frac\theta2\end{aligned}$$ [1]

So $y=\dfrac\theta2=\dfrac12\tan^{-1}x$ [½]

$\boxed{\dfrac{dy}{dx}=\dfrac{1}{2(1+x^2)}}$ [1]
:::

```ng-fill
id: fill-disguise
title: What to put, what you get
cols: You see | Put, and it becomes
row: $\sin^{-1}(2x\sqrt{1-x^2})$ | [[$x=\sin\theta$: $\ 2\sin^{-1}x$]]
row: $\cos^{-1}\frac{1-x^2}{1+x^2}$ | [[$x=\tan\theta$: $\ 2\tan^{-1}x$]]
row: $\tan^{-1}\frac{3x-x^3}{1-3x^2}$ | [[$x=\tan\theta$: $\ 3\tan^{-1}x$]]
```

:::tip Is the angle at home?
Each line holds only on an [[interval]]. For $x>1$, $\sin^{-1}\dfrac{2x}{1+x^2}$ equals $\pi-2\tan^{-1}x$. Its slope is $-\dfrac{2}{1+x^2}$: the sign has changed. So copy the given condition into your answer.
:::

**In one breath:** Substitute, simplify to a plain angle, check the interval, then differentiate one easy line.

## Faster than any power

*NCERT 5.4 · Definitions 3, 4 · Example 25*

In $x^3$ the base changes; in $2^x$ the *power* changes. That is an **[[exponential function|exponential-function]]**. At first it looks slow.

```ng-fill
id: fill-growth-race
title: The race between a cube and a doubling
cols: $x$ | $x^3$ | $2^x$
row: 5 | [[125]] | [[32]]
row: 10 | [[1,000]] | [[1,024]]
row: 20 | [[8,000]] | [[10,48,576]]
```

It overtakes just before 10 and never looks back. For any base $b>1$: the domain is all of ℝ, the values are positive, it passes through $(0,1)$ and it always rises. Turn the graph over in the line $y=x$ and you get its [[inverse|inverse-function]], the **[[logarithm]]**: $\log_ba=x$ means $b^x=a$.

```ng-figure
id: ch05-exp
title: Two mirror images
svg:
<svg viewBox="0 0 330 250" role="img" aria-label="The curves e to the x and log x are mirror images in the line y = x" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12,140L322,140" stroke-opacity="0.6"/><path d="M128,244L128,8" stroke-opacity="0.6"/><path d="M30.8,237.2L254,14" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M16.4,138.4L19,138.3L21.6,138.1L24.3,138L26.9,137.8L29.5,137.7L32.1,137.5L34.8,137.3L37.4,137.1L40,136.9L42.6,136.6L45.2,136.4L47.9,136.1L50.5,135.8L53.1,135.5L55.7,135.2L58.4,134.8L61,134.4L63.6,134L66.2,133.5L68.8,133L71.5,132.5L74.1,131.9L76.7,131.3L79.3,130.7L81.9,130L84.6,129.2L87.2,128.4L89.8,127.5L92.4,126.6L95.1,125.6L97.7,124.5L100.3,123.3L102.9,122.1L105.5,120.7L108.2,119.2L110.8,117.7L113.4,116L116,114.2L118.7,112.2L121.3,110.1L123.9,107.9L126.5,105.4L129.1,102.8L131.8,100L134.4,97L137,93.8L139.6,90.3L142.3,86.5L144.9,82.5L147.5,78.1L150.1,73.4L152.7,68.4L155.4,63L158,57.2L160.6,50.9L163.2,44.2L165.9,37L168.5,29.2L171.1,20.8L173.7,11.8" class="u" stroke-width="2.4"/><path d="M130.2,240.8L130.4,237.2L130.7,233.6L131,230L131.3,226.4L131.6,222.8L132,219.2L132.4,215.6L132.9,212L133.4,208.4L134,204.8L134.6,201.2L135.3,197.6L136,194L136.9,190.4L137.8,186.8L138.8,183.2L140,179.6L141.2,176L142.6,172.4L144.2,168.8L145.9,165.2L147.8,161.6L149.8,158L152.1,154.4L154.7,150.8L157.5,147.2L160.6,143.6L164,140L167.8,136.4L172,132.8L176.6,129.2L181.7,125.6L187.4,122L193.6,118.4L200.5,114.8L208.1,111.2L216.5,107.6L225.9,104L236.1,100.4L247.5,96.8L260.1,93.2L274,89.6L289.3,86L306.3,82.4" stroke-width="2.4"/><circle cx="128" cy="104" r="4.5" fill="#E0B400" stroke="none"/><circle cx="164" cy="140" r="4.5" fill="#E0B400" stroke="none"/><path d="M128,104L164,140" stroke="#E0B400" stroke-width="2" stroke-dasharray="3 3"/><text x="120" y="108" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1</text><text x="170" y="156" text-anchor="start" font-size="13" fill="currentColor" stroke="none">1</text><text x="166" y="22" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = eˣ</text><text x="316" y="70" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = log x</text><text x="258" y="24" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = x</text></svg>
caption: Swap the two coordinates and (0, 1) becomes (1, 0).
part: 67, 120 | Close to the x-axis | eˣ is never 0 and never negative.
part: 136, 212 | Close to the y-axis | log x falls below every number as x goes to 0. It has no values for x ≤ 0.
part: 198, 70 | The mirror | The line y = x.
```

:::formula Laws of logs
$\log(pq)=\log p+\log q$

$\log\dfrac pq=\log p-\log q$

$\log p^n=n\log p$

$\log_ap=\dfrac{\log p}{\log a}$
:::

In this course $\log$ with no base means base $e$. Logs exist only for positive numbers, so $e^{\log x}=x$ holds only for $x>0$.

```ng-draw
id: draw-exp-log
title: eˣ and log x on one pair of axes
svg: ref: notes#ch05-exp
time: 4
```

**In one breath:** An exponential beats every power in the end. The log is its mirror image and turns products into sums.

## The curve that is its own slope

*NCERT Theorem 5 · Examples 26, 28, 39 · Exercise 5.4*

Every curve $b^x$ passes through $(0,1)$. How steeply? For $b=2$ the slope there is about 0.69, for $b=3$ about 1.10. Somewhere between them is a base whose slope is exactly 1. That base is $e\approx2.718$.

```ng-graph
id: graph-base-e
title: Find the base with slope 1
x: x value | -2 | 2
y: y value | 0 | 6
curve: b to the power x | b^x
curve: line of slope 1 | 1+x
slider: b | base $b$ | 1.5 | 4 | 0.002 | 2
preset: base 2 | b=2
preset: base e | b=2.718
preset: base 4 | b=4
note: Slide until the curve only touches the line at $(0,1)$ and does not cross it. The slope of the curve there is $\log b$, and $\log e=1$.
```

From $e^{x+h}=e^x\cdot e^h$ it follows that the slope *everywhere* equals the height: the curve is its own derivative.

:::formula Exponentials and logs
$\dfrac{d}{dx}e^x=e^x$

$\dfrac{d}{dx}a^x=a^x\log a$

$\dfrac{d}{dx}\log x=\dfrac1x,\ x>0$

$\dfrac{d}{dx}\log_ax=\dfrac{1}{x\log a}$
:::

This is why $e$ appears wherever something changes in proportion to what is there: a medicine leaving the blood, a population growing, a hot cup cooling.

```ng-video
id: video-number-e
title: What's so special about Euler's number e? | Chapter 5, Essence of calculus
youtube: https://www.youtube.com/watch?v=m2MIpDrF7Es
channel: 3Blue1Brown
note: Watch the constants for bases 2, 3 and 8. Then explain on paper why $2^x=e^{x\log2}$ gives the derivative $2^x\log2$.
```

```ng-fill
id: fill-exp-log
title: Differentiate
cols: Function | Derivative
row: $e^{-3x}$ | [[$-3e^{-3x}$]]
row: $5^x$ | [[$5^x\log5$]]
row: $\log(7x)$, $x>0$ | [[$\dfrac1x$: the 7 only lifts the graph]]
row: $\log_2(x^2+1)$ | [[$\dfrac{2x}{(x^2+1)\log2}$]]
```

**In one breath:** The derivative of e to the x is itself. Any other base brings a factor log a.

## Long products: let logs split them

*NCERT 5.5 · Example 27 · Exercise 5.5, Q 1, 2, 5, 16 to 18*

Many factors, or a root over a fraction? The product rule would fill a page. A log turns the product into a sum, and sums are easy.

:::skeleton Worked example: a root of a fraction (3 marks)
*Differentiate $y=\sqrt{\dfrac{(x+1)(x^2+2)}{3x+1}}$, $x>0$.*

$\log y=\dfrac12\big[\log(x+1)+\log(x^2+2)$<br>
$\qquad-\log(3x+1)\big]$ [1]

$\dfrac1y\dfrac{dy}{dx}=\dfrac12\left[\dfrac{1}{x+1}+\dfrac{2x}{x^2+2}-\dfrac{3}{3x+1}\right]$ [1]

$\dfrac{dy}{dx}=\dfrac y2\left[\dfrac{1}{x+1}+\dfrac{2x}{x^2+2}-\dfrac{3}{3x+1}\right]$, with $y$ as given [1]
:::

The left side, $\dfrac1y\dfrac{dy}{dx}$, is the *relative* rate: growth as a fraction of the size. For a product, relative rates simply add.

```ng-numerical
id: num-log-product
title: Slope of a product through logs
question: $y=(x+{{a}})^2(x+{{b}})^3$. Find $\dfrac{dy}{dx}$ at $x=0$.
var: a | 1 | 4 | 1
var: b | 1 | 3 | 1
answer: 2*a*b^3+3*a^2*b^2
dp: 0
tol: 0.01
step: $\dfrac1y\dfrac{dy}{dx}=\dfrac{2}{x+{{a}}}+\dfrac{3}{x+{{b}}}$
step: At $x=0$: $y={{a^2:0}}\times{{b^3:0}}={{a^2*b^3:0}}$
step: $\dfrac{dy}{dx}={{a^2*b^3:0}}\left(\dfrac{2}{ {{a}} }+\dfrac{3}{ {{b}} }\right)=$ **{{2*a*b^3+3*a^2*b^2:0}}**
```

**In one breath:** Take logs, differentiate the sum, multiply back by y.

## A variable in the power

*NCERT Examples 29, 30, 41 · Exercise 5.5, Q 3, 4, 6 to 15 · Miscellaneous, Q 7, 9 to 11*

The rule for $x^n$ needs a constant power. The rule for $a^x$ needs a constant base. In $x^x$ neither is constant, so neither rule applies. **[[Logarithmic differentiation|logarithmic-differentiation]]** brings the power down.

```ng-steps
id: steps-log-differentiation
title: Logarithmic differentiation, step by step
step: Variable in the base *and* in the power: $y=x^{\sqrt x}$, with $x>0$.
step: Take logs: $\log y=\sqrt x\,\log x$. The power has come down.
step: Differentiate both sides: $\dfrac1y\dfrac{dy}{dx}=\dfrac{\log x}{2\sqrt x}+\dfrac{\sqrt x}{x}$.
step: Tidy: $\dfrac{\sqrt x}{x}=\dfrac{1}{\sqrt x}$, so the right side is $\dfrac{2+\log x}{2\sqrt x}$.
step: Multiply by $y$ and put its value back: $\dfrac{dy}{dx}=x^{\sqrt x}\cdot\dfrac{2+\log x}{2\sqrt x}$.
```

:::skeleton Worked example: a sum of two such terms (3 marks)
*Find $\dfrac{dy}{dx}$ if $y=x^{\cos x}+(\cos x)^x$, $0<x<\dfrac\pi2$.*

Let $u=x^{\cos x}$, $v=(\cos x)^x$. Then $\dfrac{dy}{dx}=\dfrac{du}{dx}+\dfrac{dv}{dx}$ [½]

$\log u=\cos x\log x$, so $\dfrac{du}{dx}=x^{\cos x}\left[\dfrac{\cos x}{x}-\sin x\log x\right]$ [1]

$\log v=x\log\cos x$, so $\dfrac{dv}{dx}=(\cos x)^x\left[\log\cos x-x\tan x\right]$ [1]

Add the two for $\dfrac{dy}{dx}$ [½]
:::

:::tip Log of a sum
$\log(u+v)$ is not $\log u+\log v$. Split a sum *before* taking logs.
:::

When $y$ is in the power too, as in $x^y=y^x$, take logs of both sides, $y\log x=x\log y$, and go on as in implicit differentiation.

```ng-numerical
id: num-x-to-the-x
title: Slope of y = xˣ
question: $y=x^x$. Find $\dfrac{dy}{dx}$ at $x={{a}}$.
var: a | 1 | 4 | 1
answer: a^a*(1+ln(a))
dp: 2
step: $\log y=x\log x\Rightarrow\dfrac1y\dfrac{dy}{dx}=1+\log x$
step: $\dfrac{dy}{dx}=x^x(1+\log x)$
step: At $x={{a}}$: ${{a^a:0}}\,(1+\log{{a}})=$ **{{a^a*(1+ln(a)):2}}**
```

**In one breath:** Variable in the power? Logs first. In a sum, treat each term alone.

## A point on the move

*NCERT 5.6 · Examples 31 to 34, 42 · Exercise 5.6 · Miscellaneous, Q 12*

A chalk mark on a rolling wheel. Its $x$ and its $y$ both depend on the angle $\theta$ turned; $\theta$ is the [[parameter]]. The curve it draws is a **[[cycloid]]**.

<figure class="fig" id="ch05-cyc">
<svg viewBox="0 0 330 176" role="img" aria-label="A point on the rim of a rolling wheel draws a row of arches; at a quarter turn it moves right and up equally fast" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,136L322,136" stroke-width="1.6"/><path d="M26,136L26,135.8L26,135.3L26.2,134.4L26.4,133.2L26.7,131.6L27.3,129.7L28,127.5L29,125.1L30.2,122.4L31.7,119.5L33.5,116.3L35.6,113L38.1,109.6L40.9,106.1L44.1,102.5L47.6,98.9L51.5,95.4L55.7,91.8L60.3,88.4L65.3,85L70.5,81.8L76.1,78.8L82,76L88.1,73.5L94.5,71.2L101,69.2L107.8,67.5L114.7,66.1L121.8,65L128.9,64.4L136.1,64L143.3,64.1L150.5,64.5L157.6,65.2L164.6,66.3L171.5,67.7L178.3,69.5L184.8,71.5L191.2,73.9L197.2,76.5L203.1,79.3L208.6,82.4L213.8,85.6L218.7,88.9L223.2,92.4L227.4,96L231.2,99.6L234.7,103.1L237.8,106.7L240.5,110.2L242.9,113.6L245,116.9L246.8,120L248.2,122.8L249.4,125.5L250.3,127.9L251,130L251.5,131.9L251.9,133.4L252.1,134.6L252.2,135.4L252.2,135.9L252.2,136" class="u" stroke-width="2.4"/><path d="M252.2,136L252.2,135.8L252.3,135.2L252.4,134.2L252.6,132.9L253,131.3L253.6,129.4L254.3,127.1L255.4,124.6L256.6,121.9L258.2,118.9L260,115.8L262.2,112.5L264.8,109L267.6,105.5L270.9,101.9L274.4,98.3" class="u" stroke-width="2.4"/><circle cx="82.5" cy="100" r="36" stroke-opacity="0.55"/><path d="M82.5,100L46.5,100" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="82.5" cy="100" r="2.5" fill="currentColor" stroke="none"/><path d="M46.5,100L86.5,100M79.3,96.5L86.5,100L79.3,103.5" stroke-width="2.2"/><path d="M46.5,100L46.5,60M43.1,67.2L46.5,60L50,67.2" stroke-width="2.2"/><path d="M46.5,100L86.5,60M79,62.6L86.5,60L83.9,67.6" stroke="#E0B400" stroke-width="3"/><circle cx="46.5" cy="100" r="4.5" fill="currentColor" stroke="none"/><text x="8" y="56" text-anchor="start" font-size="12" fill="currentColor" stroke="none">dy/dθ</text><text x="8" y="160" text-anchor="start" font-size="12" fill="currentColor" stroke="none">quarter turn: both speeds equal a, slope 1</text><text x="92" y="86" text-anchor="start" font-size="12" fill="currentColor" stroke="none"></text></svg>
<figcaption>A mark on the rim. Black arrows: the speeds dx/dθ and dy/dθ. Gold: where the mark is heading.</figcaption>
</figure>

The slope of the path compares the two speeds: how fast up, against how fast across.

:::formula Parametric derivative
$$\frac{dy}{dx}=\frac{dy/d\theta}{dx/d\theta},\quad \frac{dx}{d\theta}\ne0$$
:::

:::skeleton Worked example: the rolling wheel (2 marks)
*$x=a(\theta-\sin\theta)$, $y=a(1-\cos\theta)$. Find $\dfrac{dy}{dx}$.*

$\dfrac{dx}{d\theta}=a(1-\cos\theta)$, $\ \dfrac{dy}{d\theta}=a\sin\theta$ [1]

$\dfrac{dy}{dx}=\dfrac{\sin\theta}{1-\cos\theta}=\dfrac{2\sin\frac\theta2\cos\frac\theta2}{2\sin^2\frac\theta2}=\boxed{\cot\dfrac\theta2}$ [1]
:::

At a quarter turn, $\theta=\dfrac\pi2$, the slope is $\cot\dfrac\pi4=1$: up and across equally fast, as in the drawing. You may leave the answer in $\theta$.

```ng-numerical
id: num-parametric-slope
title: Parametric slope with fresh numbers
question: $x=t^2+1$, $y=t^3-{{q}}t$. Find $\dfrac{dy}{dx}$ at $t={{t}}$.
var: t | 1 | 4 | 1
var: q | 4 | 8 | 2
answer: (3*t^2-q)/(2*t)
dp: 3
step: $\dfrac{dx}{dt}=2t$, $\;\dfrac{dy}{dt}=3t^2-{{q}}$
step: $\dfrac{dy}{dx}=\dfrac{3t^2-{{q}}}{2t}$
step: At $t={{t}}$: $\dfrac{ {{3*t^2-q:0}} }{ {{2*t:0}} }=$ **{{(3*t^2-q)/(2*t):3}}**
```

**In one breath:** Two derivatives with respect to the parameter, then divide: y over x.

## One function against another

*NCERT Example 43 · Miscellaneous, Q 13*

"Differentiate $u$ with respect to $v$" when both depend on $x$. It is the last section again, with $x$ as the parameter:

$$\frac{du}{dv}=\frac{du/dx}{dv/dx}$$

:::skeleton Worked example: tidy, then compare (2 marks)
*Differentiate $\cos^{-1}\dfrac{1-x^2}{1+x^2}$ with respect to $\tan^{-1}x$, for $x>0$.*

Put $x=\tan\theta$: $\ u=\cos^{-1}(\cos2\theta)=2\theta$ [1]

$v=\tan^{-1}x=\theta$, so $u=2v$ and $\boxed{\dfrac{du}{dv}=2}$ [1]
:::

```ng-numerical
id: num-one-against-another
title: Powers against powers
question: Differentiate $x^4$ with respect to $x^2$ and find the value at $x={{a}}$.
var: a | 1 | 9 | 1
answer: 2*a^2
dp: 0
tol: 0.01
step: $\dfrac{4x^3}{2x}=2x^2$
step: At $x={{a}}$: $2\times{{a^2:0}}=$ **{{2*a^2:0}}**
step: Or call $x^2=v$: then $x^4=v^2$, whose derivative is $2v$.
```

**In one breath:** Differentiate both with respect to x and divide. Look first for a shortcut: is one a multiple of the other?

## The slope of the slope

*NCERT 5.7 · Example 35 · Exercise 5.7, Q 1 to 10, 12 · Miscellaneous, Q 17, 18*

Walk along the curve and watch its slope. The rate at which the slope itself changes is the **[[second derivative]]**, $\dfrac{d^2y}{dx^2}$ or $y_2$.

<figure class="fig" id="ch05-bend">
<svg viewBox="0 0 330 160" role="img" aria-label="Left: a cup, slopes going up from negative to positive. Right: a cap, slopes going down" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M23.2,29.8L26,38L28.8,45.8L31.6,53.2L34.4,60.2L37.2,66.8L40,73L42.8,78.8L45.6,84.2L48.4,89.2L51.2,93.8L54,98L56.8,101.8L59.6,105.2L62.4,108.2L65.2,110.8L68,113L70.8,114.8L73.6,116.2L76.4,117.2L79.2,117.8L82,118L84.8,117.8L87.6,117.2L90.4,116.2L93.2,114.8L96,113L98.8,110.8L101.6,108.2L104.4,105.2L107.2,101.8L110,98L112.8,93.8L115.6,89.2L118.4,84.2L121.2,78.8L124,73L126.8,66.8L129.6,60.2L132.4,53.2L135.2,45.8L138,38L140.8,29.8" class="u" stroke-width="2.4"/><path d="M31.5,54.9L48.5,91.1" stroke="#E0B400" stroke-width="3"/><circle cx="40" cy="73" r="3" fill="currentColor" stroke="none"/><path d="M62,118L102,118" stroke="#E0B400" stroke-width="3"/><circle cx="82" cy="118" r="3" fill="currentColor" stroke="none"/><path d="M115.5,91.1L132.5,54.9" stroke="#E0B400" stroke-width="3"/><circle cx="124" cy="73" r="3" fill="currentColor" stroke="none"/><text x="82" y="150" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y₂ &gt; 0: slopes rise</text><path d="M189.2,118.2L192,110L194.8,102.2L197.6,94.8L200.4,87.8L203.2,81.2L206,75L208.8,69.2L211.6,63.8L214.4,58.8L217.2,54.2L220,50L222.8,46.2L225.6,42.8L228.4,39.8L231.2,37.2L234,35L236.8,33.2L239.6,31.8L242.4,30.8L245.2,30.2L248,30L250.8,30.2L253.6,30.8L256.4,31.8L259.2,33.2L262,35L264.8,37.2L267.6,39.8L270.4,42.8L273.2,46.2L276,50L278.8,54.2L281.6,58.8L284.4,63.8L287.2,69.2L290,75L292.8,81.2L295.6,87.8L298.4,94.8L301.2,102.2L304,110L306.8,118.2" class="u" stroke-width="2.4"/><path d="M197.5,93.1L214.5,56.9" stroke="#E0B400" stroke-width="3"/><circle cx="206" cy="75" r="3" fill="currentColor" stroke="none"/><path d="M228,30L268,30" stroke="#E0B400" stroke-width="3"/><circle cx="248" cy="30" r="3" fill="currentColor" stroke="none"/><path d="M281.5,56.9L298.5,93.1" stroke="#E0B400" stroke-width="3"/><circle cx="290" cy="75" r="3" fill="currentColor" stroke="none"/><text x="248" y="150" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y₂ &lt; 0: slopes fall</text></svg>
<figcaption>Gold: the tangents. Read them from left to right and watch the slope change.</figcaption>
</figure>

For a moving object, position gives [[velocity]], and velocity gives [[acceleration]]: the second derivative is what you feel in a braking bus.

In parametric form, $\dfrac{dy}{dx}$ comes out in $\theta$. Differentiate with respect to $\theta$, then multiply by $\dfrac{d\theta}{dx}$. That last factor is the chain rule at work.

:::skeleton Worked example: the wheel again (2 marks)
*For the cycloid, $\dfrac{dy}{dx}=\cot\dfrac\theta2$. Find $\dfrac{d^2y}{dx^2}$ at $\theta=\dfrac\pi2$.*

$\dfrac{d^2y}{dx^2}=-\dfrac12\operatorname{cosec}^2\dfrac\theta2\cdot\dfrac{1}{a(1-\cos\theta)}$ [1]

At $\theta=\dfrac\pi2$: $-\dfrac12\cdot2\cdot\dfrac1a=\boxed{-\dfrac1a}$ [1]
:::

:::tip Second derivative in parametric form
$\dfrac{d^2y}{dx^2}$ is **not** $\dfrac{d^2y/dt^2}{d^2x/dt^2}$. Do not forget the factor $\dfrac{dt}{dx}$.
:::

```ng-video
id: video-second-parametric
title: Second derivatives (parametric functions) | Advanced derivatives | AP Calculus BC | Khan Academy
youtube: https://www.youtube.com/watch?v=iHNa1fhV7IA
channel: Khan Academy
note: Watch the last division, the one everybody forgets. Then find $\dfrac{d^2y}{dx^2}$ for $x=t^2$, $y=t^3$ on paper (answer $\dfrac{3}{4t}$).
```

```ng-numerical
id: num-second-derivative
title: Differentiate twice
question: $y={{a}}x^3-{{b}}x^2$. Find $\dfrac{d^2y}{dx^2}$ at $x=2$.
var: a | 1 | 5 | 1
var: b | 1 | 6 | 1
answer: 12*a-2*b
dp: 0
tol: 0.01
step: $y_1={{3*a:0}}x^2-{{2*b:0}}x$
step: $y_2={{6*a:0}}x-{{2*b:0}}$
step: At $x=2$: ${{12*a:0}}-{{2*b:0}}=$ **{{12*a-2*b:0}}**
```

**In one breath:** Differentiate twice. In parametric form, the second time needs the extra factor from the chain rule.

## Clear the fraction, then go again

*NCERT Examples 36 to 38 · Exercise 5.7, Q 11, 13 to 17 · Miscellaneous, Q 15, 22*

"If $y=\dots$, prove that…" is worth 3 or 5 marks nearly every year. After finding $y_1$, get rid of the fraction or the root *before* the second differentiation.

:::skeleton Worked example: prove a relation (3 marks)
*If $y=(\sin^{-1}x)^2$, show that $(1-x^2)y_2-xy_1=2$.*

$y_1=\dfrac{2\sin^{-1}x}{\sqrt{1-x^2}}$, so $\sqrt{1-x^2}\;y_1=2\sin^{-1}x$ [1]

Differentiate: $\sqrt{1-x^2}\;y_2-\dfrac{x}{\sqrt{1-x^2}}\,y_1=\dfrac{2}{\sqrt{1-x^2}}$ [1]

Multiply by $\sqrt{1-x^2}$: $\ (1-x^2)y_2-xy_1=2$. Hence proved [1]
:::

If $y$ itself comes back on the right, as with $y=e^{a\cos^{-1}x}$, square first. Differentiate $(1-x^2)y_1^2=a^2y^2$ and divide by $2y_1$.

```ng-derive
id: derive-second-order-log
title: A standard "prove that"
prompt: If $y=5\cos(\log x)-2\sin(\log x)$, show that $x^2y_2+xy_1+y=0$.
time: 5
check: $y_1=\dfrac{-5\sin(\log x)-2\cos(\log x)}{x}$ | 1
check: Cross-multiply before differentiating again: $xy_1=-5\sin(\log x)-2\cos(\log x)$ | 0.5
check: Differentiate: $xy_2+y_1=\dfrac{-5\cos(\log x)+2\sin(\log x)}{x}$ | 1
check: Multiply by $x$: $x^2y_2+xy_1=-y$, hence the result | 0.5
```

```ng-explain
id: explain-clear-fraction
prompt: In three lines, explain why you clear the fraction or square root in $y_1$ before differentiating a second time.
lines: 3
```

Not in boards 2026–27: Rolle's theorem and the mean value theorem.

```ng-video
id: video-implicit-deeper
title: Implicit differentiation, what's going on here? | Chapter 6, Essence of calculus
youtube: https://www.youtube.com/watch?v=qb40J4N1fa4
channel: 3Blue1Brown
audience: admin
note: Why it is fair to differentiate a whole equation, seen as two small changes that must balance.
```

**In one breath:** Find the first derivative, clear the fraction or root, differentiate once more, rearrange. End with "Hence proved".
