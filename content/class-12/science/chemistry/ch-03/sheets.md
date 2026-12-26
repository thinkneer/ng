# Ch 3 · Chemical Kinetics — sheets

## Derivation sheet: A rate constant from a pressure gauge

*About 8 lines · 6 minutes · 3 marks.*

**To prove:** for the first-order reaction $\ce{A(g) -> B(g) + C(g)}$ at constant volume and temperature, $k=\dfrac{2.303}{t}\log\dfrac{p_i}{2p_i-p_t}$.

<figure class="fig">
<svg viewBox="0 0 344 206" role="img" aria-label="Partial pressures of A, B and C at the start and at time t, stacked as bars" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,170L324,170"/><rect x="50" y="60" width="56" height="110" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="78" y="120" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="78" y="52" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">pᵢ</text><rect x="190" y="100" width="56" height="70" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="218" y="140" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="190" y="60" width="56" height="40" fill="#E0B400" fill-opacity="0.75" stroke="none"/><text x="218" y="85" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="190" y="20" width="56" height="40" fill="#E0B400" fill-opacity="0.4" stroke="none"/><text x="218" y="45" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="254" y="140" text-anchor="start" fill="currentColor" stroke="none">pᵢ − x</text><text x="254" y="85" text-anchor="start" fill="currentColor" stroke="none">x</text><text x="254" y="45" text-anchor="start" fill="currentColor" stroke="none">x</text><text x="182" y="24" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">pₜ</text><path d="M108,60L186,60" stroke-width="1" stroke-dasharray="3 3"/><text x="78" y="190" text-anchor="middle" fill="currentColor" stroke="none">start</text><text x="218" y="190" text-anchor="middle" fill="currentColor" stroke="none">time t</text></svg>
<figcaption>A loses x while B and C gain x each, so the total rises by x.</figcaption>
</figure>

1. At constant volume and temperature, pressure is proportional to concentration. So $\dfrac{[\ce A]_0}{[\ce A]}=\dfrac{p_i}{p_A}$.
2. Let the pressure of A fall by $x$ in time $t$. Then $p_A=p_i-x$, $p_B=x$ and $p_C=x$.
3. The gauge shows the sum: $p_t=(p_i-x)+x+x=p_i+x$.
4. So $x=p_t-p_i$.
5. What is left of A: $p_A=p_i-(p_t-p_i)=2p_i-p_t$.
6. First order: $k=\dfrac{2.303}{t}\log\dfrac{p_i}{p_A}$.
7. $\boxed{k=\dfrac{2.303}{t}\log\dfrac{p_i}{2p_i-p_t}}$

**Marks examiners look for:** the three pressures at time $t$, the step from $p_t$ to $x$, and the final form.

## Derivation sheet: The Arrhenius equation at two temperatures

*About 7 lines · 5 minutes · 3 marks.*

**To prove:** $\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303\,R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$.

<figure class="fig">
<svg viewBox="0 0 250 148" role="img" aria-label="Arrhenius plot of ln k against 1 over T: a falling straight line" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,118L70,19"/><path d="M70.0,12.0L73.6,20.0L66.4,20.0Z" fill="currentColor" stroke="none"/><path d="M70,118L185,118"/><path d="M192.0,118.0L184.0,121.6L184.0,114.4Z" fill="currentColor" stroke="none"/><path d="M70,30L174,100" stroke-width="2.6" stroke="#E0B400"/><text x="132" y="140" text-anchor="middle" fill="currentColor" stroke="none">1/T</text><text x="54" y="68" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 54 68)">ln k</text><text x="190" y="46" text-anchor="end" fill="currentColor" stroke="none">slope −E<tspan dy="3" font-size="10">a</tspan><tspan dy="-3">/R</tspan></text><text x="78" y="24" text-anchor="start" fill="currentColor" stroke="none">ln A</text></svg>
<figcaption>The two temperatures are two points on this line. The derivation finds the slope between them.</figcaption>
</figure>

1. Arrhenius equation: $k=A\,e^{-E_a/RT}$. Take logs: $\ln k=\ln A-\dfrac{E_a}{RT}$.
2. At $T_1$: $\ln k_1=\ln A-\dfrac{E_a}{RT_1}$.
3. At $T_2$: $\ln k_2=\ln A-\dfrac{E_a}{RT_2}$. ($A$ and $E_a$ are taken as constant.)
4. Subtract: $\ln A$ cancels, and $\ln\dfrac{k_2}{k_1}=\dfrac{E_a}{R}\left(\dfrac{1}{T_1}-\dfrac{1}{T_2}\right)$.
5. Put the bracket over one denominator: $\dfrac{1}{T_1}-\dfrac{1}{T_2}=\dfrac{T_2-T_1}{T_1T_2}$.
6. Change to base 10: $\ln x=2.303\log x$.
7. $\boxed{\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303\,R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)}$

**Marks examiners look for:** the equation written at both temperatures, $\ln A$ cancelling, and 2.303 in the right place.

## Famous problem: Why dal will not cook in Leh

In an open pot at sea level, dal cooks in 60 minutes. In a pressure cooker, where water boils at about 120 °C, the same dal takes 10 minutes. In Leh, 3500 m up, water boils at about 88 °C. How long will the open pot take there? (The cooking times are round figures of our own.)

<figure class="fig">
<svg viewBox="0 0 344 190" role="img" aria-label="Cooking time of dal at three temperatures: about 190 minutes in Leh, 60 at sea level, 10 in a pressure cooker" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M100,20L100,160"/><rect x="100" y="30" width="190" height="28" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="100" y="76" width="60" height="28" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="100" y="122" width="10" height="28" fill="#E0B400" fill-opacity="0.8" stroke="none"/><text x="92" y="49" text-anchor="end" fill="currentColor" stroke="none" font-size="12">Leh, 88 °C</text><text x="92" y="95" text-anchor="end" fill="currentColor" stroke="none" font-size="12">pot, 100 °C</text><text x="92" y="141" text-anchor="end" fill="currentColor" stroke="none" font-size="12">cooker, 120 °C</text><text x="298" y="49" text-anchor="start" fill="currentColor" stroke="none">? min</text><text x="168" y="95" text-anchor="start" fill="currentColor" stroke="none">60 min</text><text x="118" y="141" text-anchor="start" fill="currentColor" stroke="none">10 min</text><text x="200" y="182" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">time to cook the same dal</text></svg>
<figcaption>Each bar is the time for the same amount of cooking.</figcaption>
</figure>

**Try it on paper first.** The same amount of cooking means $k$ is inversely proportional to the time. Find $E_a$ from the pot and the cooker, then use it for Leh. ($\log6=0.778$)

<details><summary>Our worked solution</summary>

**The barrier.** Between 373 K and 393 K the rate goes up 6 times.

$$0.778=\frac{E_a}{2.303\times8.314}\cdot\frac{20}{373\times393}$$

$$E_a=1.09\times10^5\ \text{J mol}^{-1}$$

That is about 109 kJ mol⁻¹, a high hill, so the cooking is very sensitive to temperature.

**From 361 K to 373 K.**

$$\log\frac{k_{373}}{k_{361}}=\frac{1.09\times10^5}{19.15}\cdot\frac{12}{361\times373}$$

$$=0.507$$

The antilog is 3.2, so the pot in Leh is 3.2 times slower.

$$t=60\times3.2\approx190\ \text{minutes}$$

More than three hours.

**The big idea.** A bigger flame does not help: the water still boils at 88 °C. Only a lid that holds the pressure raises the temperature. A pressure cooker is the Arrhenius equation at work in the kitchen.

</details>

## Famous problem: The cricket that knows the temperature

In 1897 the American physicist Amos Dolbear noticed that crickets on a warm evening chirp faster in step with the thermometer. His rule gives about 76 chirps a minute at 15 °C and 148 at 25 °C. A cricket is cold-blooded: its muscles run at the temperature of the air. If one chemical reaction sets its pace, what is the activation energy?

<figure class="fig">
<svg viewBox="0 0 344 196" role="img" aria-label="Chirps per minute against temperature: 76 at 15 degrees and 148 at 25 degrees, joined by a gently rising curve" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M48,160L48,21"/><path d="M48.0,14.0L51.6,22.0L44.4,22.0Z" fill="currentColor" stroke="none"/><path d="M48,160L323,160"/><path d="M330.0,160.0L322.0,163.6L322.0,156.4Z" fill="currentColor" stroke="none"/><path d="M48.0,121.5L54.3,120.1L60.7,118.7L67.0,117.2L73.3,115.7L79.7,114.2L86.0,112.6L92.4,111.0L98.7,109.3L105.0,107.5L111.4,105.7L117.7,103.9L124.0,102.0L130.4,100.0L136.7,98.0L143.1,95.9L149.4,93.8L155.7,91.5L162.1,89.3L168.4,86.9L174.8,84.5L181.1,82.0L187.4,79.4L193.8,76.8L200.1,74.1L206.4,71.3L212.8,68.4L219.1,65.5L225.4,62.4L231.8,59.3L238.1,56.1L244.5,52.8L250.8,49.3L257.1,45.8L263.5,42.2L269.8,38.5L276.1,34.7L282.5,30.8L288.8,26.8L295.2,22.6L301.5,18.4" stroke-width="2.4" class="u"/><circle cx="113" cy="105.28" r="5" fill="#E0B400" stroke="none"/><circle cx="243" cy="53.44" r="5" fill="#E0B400" stroke="none"/><text x="113" y="178" text-anchor="middle" fill="currentColor" stroke="none">15</text><text x="178" y="178" text-anchor="middle" fill="currentColor" stroke="none">20</text><text x="243" y="178" text-anchor="middle" fill="currentColor" stroke="none">25</text><text x="190" y="194" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">temperature (°C)</text><text x="42" y="110" text-anchor="end" fill="currentColor" stroke="none">76</text><text x="42" y="58" text-anchor="end" fill="currentColor" stroke="none">148</text><path d="M48,105.3L113,105.3" stroke-width="1" stroke-dasharray="2 3"/><path d="M48,53.4L243,53.4" stroke-width="1" stroke-dasharray="2 3"/><text x="12" y="90" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 12 90)">chirps a minute</text></svg>
<figcaption>Two points fix the curve. What does it say at 20 °C?</figcaption>
</figure>

**Try it on paper first.** Treat chirps per minute as a rate constant. Then use your $E_a$ to predict the chirps at 20 °C. ($\log1.947=0.2895$)

<details><summary>Our worked solution</summary>

**Activation energy.** $T_1=288$ K and $T_2=298$ K.

$$0.2895=\frac{E_a}{2.303\times8.314}\cdot\frac{10}{288\times298}$$

$$E_a=4.76\times10^4\ \text{J mol}^{-1}$$

About 48 kJ mol⁻¹: just what is expected of a reaction run by an enzyme.

**Prediction at 293 K.**

$$\log\frac{N}{76}=\frac{4.76\times10^4}{19.15}\cdot\frac{5}{288\times293}$$

$$=0.147$$

$$N=76\times1.40\approx107$$

Dolbear's own straight-line rule gives 112, close to this.

**The big idea.** An insect's song, the souring of milk and the ripening of fruit all follow the same exponential law. A warm-blooded animal avoids this by keeping its reactions at one temperature all the time.

</details>
