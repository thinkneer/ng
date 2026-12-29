# Ch 11 · Organisms and Populations — sheets

## Derivation sheet: From dN/dt = rN to the J-curve

*About 8 lines · 7 minutes · uses integration from Class 12 Maths.*

**To prove:** $N_t=N_0e^{rt}$, and that the doubling time does not depend on $N_0$.

<figure class="fig" id="sheet-doubling">
<svg viewBox="0 0 360 176" role="img" aria-label="Exponential curve; equal steps of time double the number each time" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,14V150H340" stroke-width="1.4"/><path d="M40,136L45,135.3L50,134.5L55,133.8L60,132.9L65,132.1L70,131.2L75,130.2L80,129.2L85,128.1L90,127L95,125.9L100,124.6L105,123.4L110,122L115,120.6L120,119.1L125,117.5L130,115.9L135,114.1L140,112.3L145,110.4L150,108.4L155,106.3L160,104.1L165,101.7L170,99.3L175,96.7L180,94L185,91.2L190,88.2L195,85L200,81.7L205,78.3L210,74.6L215,70.8L220,66.8L225,62.6L230,58.1L235,53.5L240,48.6L245,43.4L250,38L255,32.3L260,26.3L265,20.1" class="u" stroke-width="2.4"/><path d="M40,136V150" stroke-dasharray="3 3" stroke-width="1"/><circle cx="40" cy="136" r="4" fill="#E0B400" stroke-width="1"/><path d="M110,122V150" stroke-dasharray="3 3" stroke-width="1"/><circle cx="110" cy="122" r="4" fill="#E0B400" stroke-width="1"/><path d="M180,94V150" stroke-dasharray="3 3" stroke-width="1"/><circle cx="180" cy="94" r="4" fill="#E0B400" stroke-width="1"/><path d="M250,38V150" stroke-dasharray="3 3" stroke-width="1"/><circle cx="250" cy="38" r="4" fill="#E0B400" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="40" y="166" text-anchor="middle">0</text><text x="46" y="130">N₀</text><text x="110" y="166" text-anchor="middle">t₂</text><text x="104" y="116" text-anchor="end">2N₀</text><text x="180" y="166" text-anchor="middle">2t₂</text><text x="174" y="88" text-anchor="end">4N₀</text><text x="250" y="166" text-anchor="middle">3t₂</text><text x="244" y="32" text-anchor="end">8N₀</text><text x="330" y="166" text-anchor="middle">time</text></g>
</svg>
<figcaption>Equal steps of time, each one a doubling.</figcaption>
</figure>

1. With unlimited resources each member adds $r=b-d$ in unit time, so

$$\frac{dN}{dt}=rN$$

2. Bring $N$ to one side:

$$\frac{dN}{N}=r\,dt$$

3. Integrate from time 0, when the density is $N_0$, to time $t$:

$$\ln N_t-\ln N_0=rt$$

4. Take the exponential of both sides:

$$\boxed{N_t=N_0\,e^{rt}}$$

5. For one doubling put $N_t=2N_0$. Then $N_0$ cancels: $2=e^{rt_2}$, so

$$\boxed{t_2=\frac{\ln 2}{r}=\frac{0.693}{r}}$$

**Check:** at $t=0$, $e^0=1$ and $N_t=N_0$. If $r<0$ the number falls, as it should when deaths exceed births.

**Marks examiners look for:** meaning of $r$, both equations, "unlimited resources", J-shape named.

## Famous problem: Darwin's elephants

Darwin wanted the slowest breeder he could think of. He supposed that a pair of elephants begins to breed at 30, goes on to 90 and has six young in all, and that each lives to 100. After about 745 years, he wrote, nearly **19 million** elephants would be alive from that first pair.

What $r$ is hidden in his numbers? How long is one doubling? And when would the elephants weigh as much as the Earth ($6\times10^{24}$ kg, at 4,000 kg each)?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-elephants">
<svg viewBox="0 0 360 156" role="img" aria-label="Elephants alive after 0, 150, 300, 450, 600 and 745 years, on a scale where each equal step is ten times more" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,120H346" stroke-width="1.4"/><rect x="25" y="116.4" width="22" height="3.6" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><rect x="82" y="99.5" width="22" height="20.5" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><rect x="139" y="82.7" width="22" height="37.3" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><rect x="196" y="65.8" width="22" height="54.2" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><rect x="253" y="49" width="22" height="71" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><rect x="308.1" y="32.7" width="22" height="87.3" rx="2" fill="#E0B400" fill-opacity="0.6" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="36" y="110.4" text-anchor="middle">2</text><text x="36" y="134" text-anchor="middle">0</text><text x="93" y="93.5" text-anchor="middle">50</text><text x="93" y="134" text-anchor="middle">150</text><text x="150" y="76.7" text-anchor="middle">1,300</text><text x="150" y="134" text-anchor="middle">300</text><text x="207" y="59.8" text-anchor="middle">33,000</text><text x="207" y="134" text-anchor="middle">450</text><text x="264" y="43" text-anchor="middle">8 lakh</text><text x="264" y="134" text-anchor="middle">600</text><text x="319.1" y="26.7" text-anchor="middle">1.9 crore</text><text x="319.1" y="134" text-anchor="middle">745</text><text x="180" y="150" text-anchor="middle">years</text></g>
</svg>
<figcaption>Each equal step up is the same number of times more, so steady doubling climbs like a staircase.</figcaption>
</figure>

1. From $N_t=N_0e^{rt}$ with $N_0=2$:

$$e^{745r}=\frac{1.9\times10^7}{2}=9.5\times10^6$$

2. $745r=\ln(9.5\times10^6)=16.07$, so

$$\boxed{r=0.0216\ \text{per year}}$$

3. Doubling time $=\dfrac{0.693}{0.0216}=\boxed{32\ \text{years}}$.
4. Now the Earth. It weighs as much as $\dfrac{6\times10^{24}}{4000}=1.5\times10^{21}$ elephants:

$$t=\frac{\ln(7.5\times10^{20})}{0.0216}=\frac{48.07}{0.0216}\approx\boxed{2{,}200\ \text{years}}$$

5. Slow breeding does not save a species from this sum. Only **death and shortage** do. That is the struggle for existence.

**Look again at step 2.** India's people grew at $r=0.0205$ in 1981: almost exactly the pace of Darwin's unchecked elephants.

</details>

## Famous problem: How many fish are in the lake?

You cannot count them. So you net **60** fish, clip a tiny mark on a fin and put them back. A week later you net **80** fish, and **12** carry the mark. How many fish live in the lake? And if a quarter of the marks had healed over in that week, would your answer be too high or too low?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-lake">
<svg viewBox="0 0 360 150" role="img" aria-label="A lake in which some fish carry a mark; a net takes a sample" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,70Q20,16 110,18Q200,8 280,20Q344,30 340,72Q338,124 240,124Q140,134 80,122Q20,116 20,70Z" class="uf" fill-opacity="0.08"/><g transform="translate(213.4 88.4) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(300.3 88.2) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(51.9 67.4) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(220.5 100.5) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(171.6 50.7) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(200.1 33) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(120 101.6) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(87.4 92.6) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(211.9 41.6) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(101 48.4) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(281.3 54) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(142.2 44.6) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(61.7 54.9) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(44.9 83.5) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(174.9 85.6) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(309.2 33.7) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(273.8 33.4) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(143.6 76) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(249.6 102.7) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(137.7 59) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(295.4 73.4) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(59.2 101.6) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(167.3 107.9) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(254.8 84.8) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(250.6 59.6) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(309.5 104.7) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(240 34.1) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(58.7 42.1) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(82.7 77.3) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(308.5 60.9) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(179 63.6) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="#E0B400" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(209.4 68.1) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(174.8 89.8) scale(0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><g transform="translate(129.4 89.2) scale(-0.65 0.65)"><path d="M-12,0Q0,-9 12,0Q0,9 -12,0ZM-12,0l-7,-5v10Z" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><circle cx="7" cy="-1" r="1" fill="currentColor" stroke="none"/></g><rect x="190" y="26" width="116" height="84" rx="6" stroke-dasharray="5 4"/><g fill="currentColor" stroke="none" font-size="11"><text x="248" y="143" text-anchor="middle">second catch</text><text x="90" y="143" text-anchor="middle">gold: marked fish</text></g>
</svg>
<figcaption>The second net should hold the same share of marked fish as the whole lake.</figcaption>
</figure>

1. If the marked fish mix well, the share of marks in the net equals the share in the lake:

$$\frac{12}{80}=\frac{60}{N}$$

2. So

$$\boxed{N=\frac{60\times80}{12}=400\ \text{fish}}$$

3. **Lost marks:** if a quarter had healed, the 12 you saw were three-quarters of the true number, 16. Then $N=\dfrac{60\times80}{16}=300$. Our 400 was **too high**.
4. The method also assumes that few fish are born, die, arrive or leave in the week: all four doors nearly shut. And a marked fish must be no easier and no harder to catch.

This is an absolute density got without a full count. The fish-per-trap figure of the textbook is only a relative one.

</details>

## Famous problem: How many fish may we take each year?

A lake can hold $K=2{,}000$ fish, with $r=0.4$ per year. At what number does the population grow fastest? What is the largest catch it can replace each year? What happens if the village takes 240 a year?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-harvest">
<svg viewBox="0 0 360 170" role="img" aria-label="Growth added each year against population: zero at 0 and at K, greatest at half of K" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,14V140H344" stroke-width="1.4"/><path d="M44,140L49.6,131.8L55.2,124L60.8,116.5L66.4,109.4L72,102.6L77.6,96.1L83.2,89.9L88.8,84.1L94.4,78.6L100,73.4L105.6,68.6L111.2,64.1L116.8,60L122.4,56.1L128,52.6L133.6,49.5L139.2,46.6L144.8,44.2L150.4,42L156,40.2L161.6,38.7L167.2,37.5L172.8,36.7L178.4,36.2L184,36L189.6,36.2L195.2,36.7L200.8,37.5L206.4,38.7L212,40.2L217.6,42L223.2,44.2L228.8,46.6L234.4,49.5L240,52.6L245.6,56.1L251.2,60L256.8,64.1L262.4,68.6L268,73.4L273.6,78.6L279.2,84.1L284.8,89.9L290.4,96.1L296,102.6L301.6,109.4L307.2,116.5L312.8,124L318.4,131.8L324,140" class="u" stroke-width="2.4"/><path d="M184,36V140" stroke-dasharray="4 3" stroke-width="1"/><circle cx="184" cy="36" r="4.5" fill="#E0B400" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="184" y="156" text-anchor="middle">K/2</text><text x="324" y="156" text-anchor="middle">K</text><text x="44" y="156" text-anchor="middle">0</text><text x="194" y="28">rK/4</text><text x="254" y="156" text-anchor="middle">population N</text><text x="26" y="80" text-anchor="middle" transform="rotate(-90 26 80)">added per year</text></g>
</svg>
<figcaption>No parents at one end, no room at the other.</figcaption>
</figure>

1. Write the logistic growth as

$$\frac{dN}{dt}=\frac rK\,N(K-N)$$

2. $N$ and $K-N$ add up to a fixed $K$. A product of two numbers with a fixed sum is greatest when they are equal:

$$\boxed{N=\frac K2=1{,}000}$$

3. The greatest growth is

$$\boxed{\frac{rK}{4}=\frac{0.4\times2000}{4}=200\ \text{fish a year}}$$

4. **Taking 240 a year:** no value of $N$ adds more than 200, so the lake loses at least 40 every year, whatever it starts with. The number falls, then growth falls too, and the loss speeds up until no fish are left.
5. Even 200 is risky. One bad year pushes $N$ below $K/2$, where growth is smaller. Wise fishing stays well below the maximum.

</details>
