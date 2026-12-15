## Famous problem: The Harappan weight box

Harappan traders used cubical stone weights that **doubled**: 1, 2, 4, 8, 16, 32 units and so on. Suppose a trader carries just six of them, one each of 1, 2, 4, 8, 16 and 32. Which loads can he weigh, if he puts the goods in one pan and any of the weights in the other?

*Try it on paper first: make 45 units with these weights. Then find the heaviest load he can weigh, and check whether any whole load below it is impossible.*

<details><summary>Our worked solution</summary>

**Given:** weights $1, 2, 4, 8, 16, 32$, one of each.<br>**To find:** which loads can be weighed, and the heaviest.

**Making 45:** take the biggest weight that fits each time.
$$45=32+13$$
$$13=8+4+1$$
$$45=32+8+4+1$$

**The heaviest load:** all six weights together.
$$1+2+4+8+16+32=63$$

**Is every load from 1 to 63 possible?** Each weight is either *in* the pan or *out*: two choices, six times over.
$$2\times2\times2\times2\times2\times2=64\ \text{choices}$$
Leave out the empty pan and 63 choices remain, one for each load 1 to 63, and no two choices give the same total (it is exactly how we write numbers in base 2).

$$\boxed{\text{every whole load from 1 to 63 units}}$$

**What it tells you:** six small cubes did the work of sixty-three. Doubling gives the most loads from the fewest weights when weights go in one pan only, which is why the same idea runs every computer today (binary). **Going further:** in 1612 the French mathematician Bachet asked what happens if weights may go in *both* pans. Then weights of 1, 3, 9 and 27 weigh every load from 1 to 40: try making 14 (= 27 − 9 − 3 − 1).

</details>

## Famous problem: Cracking a script from two royal names

In 1822 Jean-François Champollion, building on Thomas Young's work, compared the oval frames of two royal names: *Ptolemy* on the Rosetta Stone, and *Cleopatra* on an obelisk from Philae. Both names were known from the Greek. Here is the same trick with a made-up script of our own.

Name 1, known from the Greek to be **PTOLEMY**: ■ ▲ ● ◆ ✚ ★ ♣

Name 2, known from the Greek to be **CLEOPATRA**: ♠ ◆ ✚ ● ■ ♥ ▲ ♦ ♥

*Try it on paper first: which signs do the two names share, and do they sit where the shared sounds should be? Then read this third word: ■ ✚ ▲ ♦ ♥.*

<details><summary>Our worked solution</summary>

**Given:** two names in an unknown script, each with its sound known.<br>**To find:** the sound of each sign, and the third word.

**Step 1: line up the shared letters.** PTOLEMY and CLEOPATRA share P, T, O, L and E.

**Step 2: test the guess.** In name 1, P is 1st, T 2nd, O 3rd, L 4th, E 5th: so ■ = P, ▲ = T, ● = O, ◆ = L, ✚ = E. In name 2 the same signs must turn up where CLEOPATRA has those letters: L 2nd (◆ ✓), E 3rd (✚ ✓), O 4th (● ✓), P 5th (■ ✓), T 7th (▲ ✓). Every check passes.

**Step 3: the new signs.** From the leftover places: ★ = M, ♣ = Y, ♠ = C, ♥ = A (it appears twice, at A's two places), ♦ = R.

**Step 4: read the third word.** ■ ✚ ▲ ♦ ♥ = P, E, T, R, A.

$$\boxed{\text{PETRA}}$$

**What it tells you:** the signs stand for **sounds**, and a sign must keep its sound in every word. A second name that shares letters is a built-in check. This is why the Harappan script is so hard: we have no bilingual inscription and no names we already know, and most Harappan texts are only about five signs long.

</details>
