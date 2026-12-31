# Ch 6 · Permutations and Combinations — formulas and key facts

:::formula Counting principles
and then: ${m\times n}$

or else (no overlap): ${m+n}$
:::

:::formula Factorial
$$n!=n\,(n-1)!$$
${0!=1}$
:::

:::formula Permutations without repetition
$${}^{n}P_{r}=\frac{n!}{(n-r)!}$$

${{}^{n}P_{n}=n!}$ and ${{}^{n}P_{0}=1}$
:::

:::formula Permutations with repetition
$$n^r$$
:::

:::formula Permutations with equal things
$$\frac{n!}{p_1!\,p_2!\cdots p_k!}$$
:::

:::formula Combinations
$${}^{n}C_{r}=\frac{{}^{n}P_{r}}{r!}=\frac{n!}{r!\,(n-r)!}$$

${{}^{n}C_{0}={}^{n}C_{n}=1}$ and ${{}^{n}C_{1}=n}$
:::

:::formula Symmetry
$${}^{n}C_{r}={}^{n}C_{n-r}$$

${{}^{n}C_{a}={}^{n}C_{b}}$ gives ${a=b}$ or ${a+b=n}$
:::

:::formula Pascal's rule
$${}^{n}C_{r}+{}^{n}C_{r-1}={}^{n+1}C_{r}$$
:::

:::formula All selections
$${}^{n}C_{0}+{}^{n}C_{1}+\dots+{}^{n}C_{n}=2^n$$
:::

:::formula Pairs and diagonals
$${}^{n}C_{2}=\frac{n(n-1)}2$$

diagonals: ${\dfrac{n(n-3)}2}$
:::

| Condition | Plan |
|---|---|
| a box has a rule | fill it first |
| always together | parcel × order inside |
| no two together | others first, then gaps |
| not all together | all − together |
| exactly k | choose from each group, multiply |
| at least k | add the cases, or all − rest |
| must be in | seat them, choose the rest |
