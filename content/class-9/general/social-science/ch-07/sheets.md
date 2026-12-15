## Famous problem: Most votes, fewer seats

In the British general election of **1951**, the Labour Party won slightly **more votes** than the Conservative Party across the country, yet the Conservatives won **more seats** and formed the government. The same can happen in any first-past-the-post country.

Build your own case. A made-up country has **4 constituencies of 100 voters each** and two parties, X and Y.

*Try it on paper first: give each seat a vote split so that X wins 3 of the 4 seats while Y gets more votes in total. What is the smallest total X can get and still win 3 seats? Write one line on what this tells you about FPTP.*

<details><summary>Our worked solution</summary>

**Given:** 4 seats × 100 voters; a seat goes to whoever gets more votes.<br>**To find:** a split where X wins 3 seats with fewer votes overall.

**Win narrowly, lose heavily.** X must beat Y in three seats; the cheapest win is 51 to 49. In the fourth seat give Y everything:

| Seat | X | Y |
|---|---|---|
| 1 | 51 | 49 |
| 2 | 51 | 49 |
| 3 | 51 | 49 |
| 4 | 0 | 100 |

$$\text{X}=153,\quad\text{Y}=247$$

$$\boxed{\text{X: 3 seats with }153\text{ of }400\approx38\,\%\text{ of votes}}$$

**What it tells you:** under FPTP **where** votes fall matters as much as **how many**: a party that wins many seats narrowly can beat a party that piles up huge leads in a few. This is also why boundaries must be drawn fairly, by an independent Delimitation Commission. **Going further:** under proportional representation, how many of the 4 seats would X get with 38 % of the votes?

</details>

## Famous problem: Why does the quota have a "+1"?

In an STV election for **S** seats with **V** valid votes, the quota is

$$Q=\dfrac{V}{S+1}+1$$

(fraction dropped first). Why not simply $V \div S$?

*Try it on paper first: take V = 300 and S = 2. Work out V ÷ S and the STV quota. Could three candidates all reach each number? Then explain, in two lines, why the quota is the smallest number that only S candidates can reach.*

<details><summary>Our worked solution</summary>

**Given:** V = 300 valid votes, S = 2 seats.<br>**To find:** whether 3 candidates can reach each quota.

**With $V \div S = 150$:** at most two candidates can reach 150 (two × 150 = 300), but this demands far more votes than needed.

**With the STV quota:**
$$Q=\dfrac{300}{2+1}+1=101$$
Can three candidates reach 101?
$$3\times101=303>300$$
No: only **two** can. Could the quota be 100? Three candidates with 100 each use exactly 300 votes, so three could tie, which is too many winners.

$$\boxed{Q=101\text{ is the smallest number only 2 candidates can reach}}$$

**What it tells you:** with S seats, S + 1 candidates can never all reach $\frac{V}{S+1}+1$, because together they would need more than V votes. So the quota guarantees no more winners than seats while wasting as few votes as possible. This rule is called the **Droop quota**, after the English lawyer Henry Droop, who proposed it in 1868. **Going further:** with V = 1 000 and S = 4, find the quota and check that five candidates cannot all reach it.

</details>
