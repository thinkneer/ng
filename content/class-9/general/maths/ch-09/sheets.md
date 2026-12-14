## Derivation sheet: the converse of the Baudhāyana–Pythagoras theorem

*About 8 lines · 6 minutes · the proof examiners ask for most in this chapter.*

**To prove:** in △ABC with $BC=a$, $CA=b$, $AB=c$, if $a^2+b^2=c^2$ then $\angle C=90^\circ$.

<figure class="fig">
<svg viewBox="0 0 330 190" role="img" aria-label="Left: triangle ABC with sides a, b, c and a question mark at C. Right: triangle XYZ with a right angle at Z and legs a and b" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,150 L140,150 L30,60 Z" class="u" stroke-width="2"/><path d="M190,150 L300,150 L190,60 Z" stroke-width="2"/><path d="M190,140 H200 V150" stroke-width="1.2"/><path d="M190,60 L300,150" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="13" text-anchor="middle"><text x="22" y="166">C</text><text x="148" y="166">A</text><text x="24" y="54">B</text><text x="182" y="166">Z</text><text x="308" y="166">X</text><text x="184" y="54">Y</text><text x="16" y="110">a</text><text x="85" y="168">b</text><text x="104" y="92">c</text><text x="176" y="110">a</text><text x="245" y="168">b</text><text x="60" y="142" font-size="12">?</text><text x="268" y="92" font-size="12">√(a²+b²)</text><text x="85" y="186" font-size="11">a² + b² = c²</text><text x="245" y="186" font-size="11">built with a right angle</text></g></svg>
<figcaption>△ABC is given; △XYZ is built with a right angle at Z and legs a and b.</figcaption>
</figure>

1. **Construct.** Draw △XYZ with $\angle Z=90^\circ$, $YZ=a$ and $ZX=b$.
2. **Use the theorem in △XYZ.** It is right-angled at Z, so
$$XY^2=a^2+b^2$$
3. **Use what is given.** $a^2+b^2=c^2$, so
$$XY^2=c^2,\qquad XY=c$$
4. **Compare.** △ABC has sides $a$, $b$, $c$; △YZX has sides $a$, $b$, $c$. By SSS,
$$\triangle ABC\cong\triangle YZX$$
5. **Conclude.** Matching angles are equal:
$$\boxed{\angle C=\angle Z=90^\circ}$$

**Marks examiners look for:** given, to prove and a figure of both triangles; the construction with the right angle at Z; $XY^2=a^2+b^2=c^2$; SSS named; the boxed angle.

## Famous problem: Fermat's fifth number and Euler's 641

Fermat guessed in 1640 that every number $2^{2^n}+1$ is prime: 3, 5, 17, 257 and 65 537 all are. The next is $2^{32}+1=4\,294\,967\,297$. Euler showed in 1732 that 641 divides it. Can you see why, using only identities from Chapter 4? Hint: $641=5\times2^7+1$ and also $641=5^4+2^4$. Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

Write $m=5\times2^7=640$, so $641=m+1$. From $641=5^4+2^4$,
$$2^4=641-5^4$$
Multiply both sides by $2^{28}$:
$$2^{32}=641\times2^{28}-5^4\times2^{28}=641\times2^{28}-(5\times2^7)^4=641\times2^{28}-m^4$$
So
$$2^{32}+1=641\times2^{28}+(1-m^4)$$
Now factorise with $a^2-b^2=(a-b)(a+b)$ twice:
$$1-m^4=(1-m^2)(1+m^2)=(1-m)(1+m)(1+m^2)$$
and $1+m=641$. Both parts on the right are multiples of 641, so **641 divides $2^{32}+1$**:
$$2^{32}+1=641\times6\,700\,417$$
Five examples had made Fermat's claim look certain; one counterexample was enough to end it.

</details>

## Famous problem: Euler's prime-making formula

Work out $n^2+n+41$ for $n=0,1,2,3,4$. Every answer is prime, and the pattern goes on for a long time. Is it prime for **every** whole number $n$? Find the first $n$ where it fails without testing forty numbers. Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

$n=0,1,2,3,4$ give $41, 43, 47, 53, 61$: all prime.

Look for an $n$ that makes every term share a factor. At $n=40$:
$$40^2+40+41=40(40+1)+41=40\times41+41=41\times41$$
So $n^2+n+41=1681=41^2$, which is **not prime**. (At $n=41$ each of the three terms is a multiple of 41 as well.)

In fact $n^2+n+41$ is prime for $n=0$ to $39$, forty values in a row, and still the claim is false. No list of examples, however long, proves "for every $n$".

</details>
