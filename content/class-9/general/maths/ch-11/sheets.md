## Derivation sheet: why gcd(m, n) = gcd(n, m mod n)

*About 8 lines · 6 minutes · the reason behind Euclid's algorithm with remainders.*

**To prove:** for natural numbers $m$ and $n$, with $m=qn+r$ and $0\le r<n$, the pairs $(m,n)$ and $(n,r)$ have the same common divisors, so $\gcd(m,n)=\gcd(n,r)$.

<figure class="fig">
<svg viewBox="0 0 330 110" role="img" aria-label="A bar m made of q copies of n followed by a shorter piece r" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,40 h80 v24 h-80 z M100,40 h80 v24 h-80 z M180,40 h80 v24 h-80 z" class="u" stroke-width="2"/><path d="M260,40 h50 v24 h-50 z" stroke="#E0B400" stroke-width="2.5"/><path d="M20,26 H310 M20,22 V30 M310,22 V30"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="165" y="18">m</text><text x="60" y="56">n</text><text x="140" y="56">n</text><text x="220" y="56">n</text><text x="285" y="56">r</text><text x="140" y="88">q copies of n</text><text x="285" y="88">r &lt; n</text></g></svg>
<figcaption>m is q copies of n and a shorter piece r. Blocks that tile m and n also tile r, and back.</figcaption>
</figure>

1. **Divide.** Write
$$m=qn+r,\qquad 0\le r<n$$
2. **Forward.** Let $d$ divide $m$ and $n$: $m=ad$, $n=bd$. Then
$$r=m-qn=ad-qbd=(a-qb)d$$
so $d$ divides $r$.
3. **Back.** Let $d$ divide $n$ and $r$: $n=xd$, $r=yd$. Then
$$m=qn+r=(qx+y)d$$
so $d$ divides $m$.
4. **Conclude.** Both pairs have exactly the same common divisors, so the largest is the same:
$$\boxed{\gcd(m,n)=\gcd(n,\ m \bmod n)}$$
5. **Stop rule.** Every number divides 0, so the common divisors of $m$ and 0 are the divisors of $m$: $\gcd(m,0)=m$.

**Marks examiners look for:** $m=qn+r$ written; both directions shown with $d$; "same common divisors" stated; the stop rule.

## Famous problem: which pair makes Euclid work hardest?

Euclid's division finds gcd(120, 84) in 3 lines and gcd(99, 2) in 2. Among all pairs of numbers below 100, which pair needs the **most** division lines, and how many? Hint: the work is greatest when every quotient is 1, so each remainder is as big as it can be. Try a few pairs on paper before you open the solution.

<details><summary>Our worked solution</summary>

If every quotient is 1, each number is the sum of the next two. Run that backwards from the end, $2=2\times1+0$, and the numbers are $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$: the sequence from Chapter 8 in which each term is the sum of the two before it.

The largest such pair below 100 is (89, 55):
$$89=1\times55+34$$
$$55=1\times34+21$$
$$34=1\times21+13$$
$$21=1\times13+8$$
$$13=1\times8+5$$
$$8=1\times5+3$$
$$5=1\times3+2$$
$$3=1\times2+1$$
$$2=2\times1+0$$

**Nine lines, the most for any pair below 100**, and the gcd is 1. Gabriel Lamé proved in 1844 that the number of lines is never more than five times the number of digits of the smaller number: here 55 has 2 digits and $9\le10$. That is why Euclid's method stays fast even for numbers with hundreds of digits, the kind used to keep bank messages secret.

</details>

## Famous problem: cancelling a fraction by subtraction

The Chinese classic *Nine Chapters on the Mathematical Art* (compiled about 2 000 years ago) cancels a fraction by subtracting the smaller number from the larger again and again until the two are equal; that number divides top and bottom. Use only subtraction to write $\dfrac{84}{120}$ in lowest terms. Try it on paper first.

<details><summary>Our worked solution</summary>

Subtract the smaller from the larger each time:
$$(84,120)\to(84,36)\to(48,36)\to(12,36)$$
$$(12,24)\to(12,12)$$
The two numbers are now equal: 12. It is the gcd, so divide top and bottom by 12:
$$\frac{84}{120}=\frac{84\div12}{120\div12}=\boxed{\frac{7}{10}}$$
This is Euclid's subtraction method found independently: five subtractions here, three divisions with Āryabhaṭa's form.

</details>
