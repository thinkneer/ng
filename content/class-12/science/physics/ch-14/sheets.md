# Ch 14 · Semiconductor Electronics — sheets

## Derivation sheet: How many holes are left after doping?

*About 8 lines · 5 minutes · 2 or 3 marks.*

**To prove:** when silicon is doped with $N_D$ donor atoms per m³, and $N_D$ is much larger than $n_i$, then $n_e\approx N_D$ and $n_h\approx\dfrac{n_i^2}{N_D}$.

<figure class="fig">
<svg viewBox="0 0 344 188" role="img" aria-label="Energy bands of n-type and p-type silicon with the donor and acceptor levels" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="42" y="20" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><rect x="42" y="124" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M42,54L154,54" stroke-width="1.8"/><path d="M42,124L154,124" stroke-width="1.8"/><text x="36" y="58" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="36" y="128" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">V</tspan><tspan dy="-3">&#8203;</tspan></text><text x="98" y="180" text-anchor="middle" fill="currentColor" stroke="none">n-type</text><path d="M42,68L154,68" stroke-width="2" stroke="#E0B400" stroke-dasharray="7 5"/><circle cx="54" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="72" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="90" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="108" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="126" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="144" cy="44" r="3.6" fill="currentColor" stroke="none"/><circle cx="98" cy="136" r="3.8" stroke-width="1.6"/><text x="36" y="80" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">D</tspan><tspan dy="-3">&#8203;</tspan></text><rect x="214" y="20" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><rect x="214" y="124" width="112" height="34" class="uf" fill="currentColor" fill-opacity="0.32" stroke="none"/><path d="M214,54L326,54" stroke-width="1.8"/><path d="M214,124L326,124" stroke-width="1.8"/><text x="208" y="58" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="208" y="128" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">V</tspan><tspan dy="-3">&#8203;</tspan></text><text x="270" y="180" text-anchor="middle" fill="currentColor" stroke="none">p-type</text><path d="M214,110L326,110" stroke-width="2" stroke="#E0B400" stroke-dasharray="7 5"/><circle cx="226" cy="136" r="3.8" stroke-width="1.6"/><circle cx="244" cy="136" r="3.8" stroke-width="1.6"/><circle cx="262" cy="136" r="3.8" stroke-width="1.6"/><circle cx="280" cy="136" r="3.8" stroke-width="1.6"/><circle cx="298" cy="136" r="3.8" stroke-width="1.6"/><circle cx="316" cy="136" r="3.8" stroke-width="1.6"/><circle cx="270" cy="44" r="3.6" fill="currentColor" stroke="none"/><text x="208" y="106" text-anchor="end" fill="currentColor" stroke="none">E<tspan font-size="10" dy="3">A</tspan><tspan dy="-3">&#8203;</tspan></text><text x="98" y="14" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">conduction band</text><text x="270" y="14" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">conduction band</text><text x="98" y="153" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">valence band</text><text x="270" y="153" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">valence band</text></svg>
<figcaption>Left: electrons come up from the donor level in great numbers. The few holes are made by heat alone.</figcaption>
</figure>

1. The crystal is neutral. Negative charge: electrons. Positive charge: holes and donor ions.
$$n_e=n_h+N_D$$
2. At a steady temperature, pairs form at a constant rate. They recombine at a rate proportional to $n_en_h$, since an electron must meet a hole. The two rates are equal, so the product is fixed. In pure silicon it is $n_i\times n_i$:
$$n_en_h=n_i^2$$
3. Put $n_h=\dfrac{n_i^2}{n_e}$ into step 1:
$$n_e=N_D+\frac{n_i^2}{n_e}$$
4. Test the last term with real numbers: $N_D=5\times10^{21}$, $n_i=1.5\times10^{16}$.
$$\frac{n_i^2}{n_e}\approx4.5\times10^{10}$$
5. That is a hundred thousand million times smaller than $N_D$, so drop it:
$$\boxed{n_e\approx N_D}$$
6. And from step 2:
$$\boxed{n_h\approx\frac{n_i^2}{N_D}}$$

**Marks examiners look for:** the law $n_en_h=n_i^2$ · one line on why electrons made by heat can be ignored · the final numbers with m⁻³ · the type named.

## Derivation sheet: How big a capacitor does a charger need?

*About 7 lines · 5 minutes · not asked as a proof; good practice with $Q=CV$ and $Q=It$.*

**To show:** the ripple of a full-wave rectifier is about $\Delta V=\dfrac{I}{2fC}$.

<figure class="fig">
<svg viewBox="0 0 344 144" role="img" aria-label="Pulses of a full-wave rectifier, dashed, and the nearly steady output when a capacitor is added" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,120L331,120" stroke-width="1.6"/><path d="M338,120L331,123.3L331,116.7Z" fill="currentColor" stroke="none"/><path d="M34,120L34,25" stroke-width="1.6"/><path d="M34,18L37.3,25L30.7,25Z" fill="currentColor" stroke="none"/><text x="40" y="24" text-anchor="start" fill="currentColor" stroke="none">output voltage</text><text x="338" y="137" text-anchor="end" fill="currentColor" stroke="none">time</text><path d="M34,120L36,114.1L38,108.2L40,102.4L42,96.7L44,91.2L46,85.9L48,80.8L50,76L52,71.6L54,67.5L56,63.7L58,60.4L60,57.5L62,55L64,53.1L66,51.6L68,50.6L70,50.1L72,50.1L74,50.6L76,51.6L78,53.1L80,55L82,57.5L84,60.4L86,63.7L88,67.5L90,71.6L92,76L94,80.8L96,85.9L98,91.2L100,96.7L102,102.4L104,108.2L106,114.1L108,120L110,114.1L112,108.2L114,102.4L116,96.7L118,91.2L120,85.9L122,80.8L124,76L126,71.6L128,67.5L130,63.7L132,60.4L134,57.5L136,55L138,53.1L140,51.6L142,50.6L144,50.1L146,50.1L148,50.6L150,51.6L152,53.1L154,55L156,57.5L158,60.4L160,63.7L162,67.5L164,71.6L166,76L168,80.8L170,85.9L172,91.2L174,96.7L176,102.4L178,108.2L180,114.1L182,120L184,114.1L186,108.2L188,102.4L190,96.7L192,91.2L194,85.9L196,80.8L198,76L200,71.6L202,67.5L204,63.7L206,60.4L208,57.5L210,55L212,53.1L214,51.6L216,50.6L218,50.1L220,50.1L222,50.6L224,51.6L226,53.1L228,55L230,57.5L232,60.4L234,63.7L236,67.5L238,71.6L240,76L242,80.8L244,85.9L246,91.2L248,96.7L250,102.4L252,108.2L254,114.1L256,120L258,114.1L260,108.2L262,102.4L264,96.7L266,91.2L268,85.9L270,80.8L272,76L274,71.6L276,67.5L278,63.7L280,60.4L282,57.5L284,55L286,53.1L288,51.6L290,50.6L292,50.1L294,50.1L296,50.6L298,51.6L300,53.1L302,55L304,57.5L306,60.4L308,63.7L310,67.5L312,71.6L314,76L316,80.8L318,85.9L320,91.2L322,96.7L324,102.4L326,108.2L328,114.1L330,120" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M72,50.1L74,50.6L76,51.6L78,52.9L80,53.8L82,54.6L84,55.4L86,56.2L88,56.9L90,57.7L92,58.5L94,59.2L96,60L98,60.7L100,61.4L102,62.1L104,62.8L106,63.5L108,64.2L110,64.9L112,65.6L114,66.2L116,66.9L118,67.6L120,68.2L122,68.8L124,69.5L126,70.1L128,67.5L130,63.7L132,60.4L134,57.5L136,55L138,53.1L140,51.6L142,50.6L144,50.1L146,50.1L148,50.6L150,51.6L152,52.9L154,53.8L156,54.6L158,55.4L160,56.2L162,56.9L164,57.7L166,58.5L168,59.2L170,60L172,60.7L174,61.4L176,62.1L178,62.8L180,63.5L182,64.2L184,64.9L186,65.6L188,66.2L190,66.9L192,67.6L194,68.2L196,68.8L198,69.5L200,70.1L202,67.5L204,63.7L206,60.4L208,57.5L210,55L212,53.1L214,51.6L216,50.6L218,50.1L220,50.1L222,50.6L224,51.6L226,52.9L228,53.8L230,54.6L232,55.4L234,56.2L236,56.9L238,57.7L240,58.5L242,59.2L244,60L246,60.7L248,61.4L250,62.1L252,62.8L254,63.5L256,64.2L258,64.9L260,65.6L262,66.2L264,66.9L266,67.6L268,68.2L270,68.8L272,69.5L274,70.1L276,67.5L278,63.7L280,60.4L282,57.5L284,55L286,53.1L288,51.6L290,50.6L292,50.1L294,50.1L296,50.6L298,51.6L300,52.9L302,53.8L304,54.6L306,55.4L308,56.2L310,56.9L312,57.7L314,58.5L316,59.2L318,60L320,60.7L322,61.4L324,62.1L326,62.8L328,63.5L330,64.2" class="u" stroke-width="2.6"/><path d="M71,50L326.3,50" stroke-width="0.8" stroke-dasharray="2 4"/></svg>
<figcaption>The ripple is the small drop between one peak and the next pulse.</figcaption>
</figure>

1. Between peaks the diodes are off, and the capacitor alone supplies the load current $I$.
2. The pulses come $2f$ times a second, so it must do this for at most
$$t=\frac{1}{2f}$$
3. Charge given out in that time:
$$\Delta Q=It=\frac{I}{2f}$$
4. For a capacitor $\Delta Q=C\,\Delta V$, so
$$\boxed{\Delta V=\frac{I}{2fC}}$$
5. A load of 0.5 A at 50 Hz, with a ripple of 1 V allowed:
$$C=\frac{0.5}{100\times1}$$
$$\boxed{C=5\times10^{-3}\ \text{F}}$$
6. That is 5000 µF, a capacitor as big as a thumb. Real phone chargers first turn the mains into pulses at tens of thousands of hertz. With $f$ that large, a tiny capacitor will do.

**What to keep:** double the frequency, half the ripple. This is why full-wave beats half-wave.

## Famous problem: The battery that is not there

Inside every silicon junction there is a barrier of about 0.7 V, all day and for ever, with no battery. So join a wire from the p end to the n end, put a small bulb in it, and the bulb should glow for nothing. It does not. Even a voltmeter joined to the two ends reads **zero**.

<figure class="fig">
<svg viewBox="0 0 344 160" role="img" aria-label="A voltmeter joined to the two metal ends of a junction reads zero" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="112" y="16" width="120" height="44"/><rect x="156" y="16" width="32" height="44" fill="#E0B400" fill-opacity="0.25" stroke="none"/><path d="M172,16L172,60" stroke-width="1" stroke-dasharray="3 3"/><text x="134" y="43" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">p</text><text x="210" y="43" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">n</text><path d="M112,38L84,38"/><path d="M232,38L260,38"/><rect x="100" y="28" width="12" height="20" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="232" y="28" width="12" height="20" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M84,38L50,38L50,120L156,120"/><path d="M260,38L294,38L294,120L188,120"/><circle cx="172" cy="120" r="16" stroke-width="1.6"/><text x="172" y="125" text-anchor="middle" fill="currentColor" stroke="none">V</text><text x="172" y="152" text-anchor="middle" fill="currentColor" stroke="none">reads 0</text></svg>
<figcaption>The barrier is there, yet the meter shows nothing.</figcaption>
</figure>

**Try it on paper first.** Is the barrier not real? Or is something else in the loop? Follow the potential all the way round: p side, junction, n side, metal wire, and back to the p side.

<details><summary>Our worked solution</summary>

**Energy first.** If the bulb glowed, energy would leave the crystal for ever while nothing in it was used up. So the current must be zero, whatever is inside.

**Where the 0.7 V goes.** The loop has *three* contacts, not one: the p-n junction, metal to p, and n to metal. At each of them carriers spread from one material to the other until a small barrier forms, just as at the junction. Going round the loop, the steps add to zero:

$$V_\text{pn}+V_\text{n-metal}+V_\text{metal-p}=0$$

**Compare a mountain.** You may climb 700 m on one path. Walk any closed loop and you still end at the height you began. A hill is not a source of energy, and neither is a barrier.

**So how do we know it exists?** From the diode's behaviour: a forward battery must supply about 0.7 V before much current flows.

**When can a junction drive a current?** When something feeds energy in. In 1940 Russell Ohl shone light on a cracked piece of silicon and a voltmeter moved. The energy came from the light.

</details>

## Famous problem: Four diodes and no centre tap

A centre-tap transformer uses only half its secondary at a time. Can both halves of the AC be used *without* a centre tap? Yes, with four diodes in a square. It is the circuit inside most chargers.

<figure class="fig">
<svg viewBox="0 0 344 206" role="img" aria-label="Four diodes in a square between an alternating supply and a load" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M150,24L179.3,53.3"/><path d="M190.7,64.7L220,94"/><path d="M185,47.7L173.7,59L190.7,64.7Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M196.3,59L185,70.3" stroke-width="2.4"/><path d="M150,164L179.3,134.7"/><path d="M190.7,123.3L220,94"/><path d="M173.7,129L185,140.3L190.7,123.3Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M185,117.7L196.3,129" stroke-width="2.4"/><path d="M80,94L109.3,64.7"/><path d="M120.7,53.3L150,24"/><path d="M103.7,59L115,70.3L120.7,53.3Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M115,47.7L126.3,59" stroke-width="2.4"/><path d="M80,94L109.3,123.3"/><path d="M120.7,134.7L150,164"/><path d="M115,117.7L103.7,129L120.7,134.7Z" stroke-width="1.6" fill="currentColor" fill-opacity="0.15"/><path d="M126.3,129L115,140.3" stroke-width="2.4"/><text x="196" y="48" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="196" y="150" text-anchor="start" fill="currentColor" stroke="none">2</text><text x="104" y="48" text-anchor="end" fill="currentColor" stroke="none">3</text><text x="104" y="150" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M150,24L150,10L30,10L30,84"/><path d="M150,164L150,180L30,180L30,104"/><circle cx="30" cy="94" r="10" stroke-width="1.6"/><path d="M24,94q3,-6 6,0t6,0" stroke-width="1.4"/><text x="14" y="70" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="14" y="126" text-anchor="middle" fill="currentColor" stroke="none">B</text><path d="M220,94L300,94L300,112"/><path d="M300,112L294,115L306,121L294,127L306,133L294,139L300,142L300,196L60,196L60,94L80,94"/><text x="286" y="132" text-anchor="end" fill="currentColor" stroke="none">R<tspan font-size="10" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><circle cx="150" cy="24" r="2.6" fill="currentColor" stroke="none"/><circle cx="150" cy="164" r="2.6" fill="currentColor" stroke="none"/><circle cx="80" cy="94" r="2.6" fill="currentColor" stroke="none"/><circle cx="220" cy="94" r="2.6" fill="currentColor" stroke="none"/></svg>
<figcaption>The alternating supply joins the top and bottom corners, the load the right and left corners.</figcaption>
</figure>

**Try it on paper first.** Copy the circuit twice. In the first copy let A be positive. Starting at A, follow the current through one diode, the load, another diode, and back to B. Mark the two diodes that conduct. In the second copy let B be positive and do it again. Which way does the current go through $R_L$ each time?

<details><summary>Our worked solution</summary>

**A positive.** Current enters at the top corner. Diode 1 points away from it, so current goes through **1** to the right corner. Then down through the load, round to the left corner, and through **4** to the bottom corner and B. Diodes 2 and 3 are reverse biased.

**B positive.** Current enters at the bottom corner, goes through **2** to the right corner, down through the load, to the left corner, and through **3** to the top corner and A.

**The load.** Both times the current reaches it from the right corner and leaves towards the left corner: the same direction. The output is full-wave, 100 Hz from 50 Hz.

**The price.** Two diodes are always in the path, so with silicon the load loses

$$2\times0.7=1.4\ \text{V}$$

instead of 0.7 V. For a supply with a peak of 17 V the load gets 15.6 V.

**The gain.** The whole secondary works all the time, and no centre tap is needed.

</details>
