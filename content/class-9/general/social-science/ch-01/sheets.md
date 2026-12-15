## Famous problem: Which pump is to blame?

In our own made-up town, an illness breaks out. A survey finds which pump each family drinks from:

- **Pump A:** 300 people use it; **45** fell ill.
- **Pump B:** 1,000 people use it; **10** fell ill.
- **Pump C:** 3,000 people use it; **60** fell ill.

A councillor says: "Pump C has the most cases, so close Pump C."

*Try it on paper first: is the councillor right? Decide before you calculate.*

<details><summary>Our worked solution</summary>

**Given:** users and cases for three pumps.<br>**To find:** which pump carries the highest risk.

**Compare rates, not totals.** Cases per 1,000 users $=\dfrac{\text{cases}}{\text{users}}\times1000$:

Pump A: $\dfrac{45}{300}\times1000=150$

Pump B: $\dfrac{10}{1000}\times1000=10$

Pump C: $\dfrac{60}{3000}\times1000=20$

$$\boxed{\text{Pump A: 150 cases per 1,000 users}}$$

**What it tells you:** Pump C has the most cases only because the most people use it. A user of Pump A is about seven times as likely to fall ill as a user of Pump C. This is how John Snow argued in London in 1854: he compared the people who drank from one pump with those who did not. **Going further:** what else would you check before closing Pump A (for example, do its users also share one market or one school)?

</details>

## Famous problem: How old is the hearth?

Archaeologists dig up charcoal from an ancient cooking fire. A laboratory finds it has **12.5 %** of the carbon-14 that living wood has. Carbon-14 halves about every **5,730 years**.

*Try it on paper first: guess the age, then count the halvings.*

<details><summary>Our worked solution</summary>

**Given:** carbon-14 left $=12.5\%$; half-life $\approx5730$ years.<br>**To find:** age.

**Count halvings:**

$$100\%\to50\%\to25\%\to12.5\%$$

That is **3 halvings**.

$$\text{age}\approx3\times5730$$

$$\boxed{\approx17{,}190\ \text{years}}$$

**Limits:** after about 9 halvings only $0.5^9\approx0.2\%$ is left, too little to measure well, so the method works up to about 50,000 years. Real laboratories also correct ("calibrate") the answer using tree rings. **Going further:** why can this method date a cooking fire but not a stone tool by itself?

</details>
