# Ch 6 · Equilibrium

A closed bottle of soda looks dead still. Inside, gas leaves the water and comes back, every moment. **Which way will it go from here, and where does it balance?** One comparison answers for gases, blood and teeth: **Q against K**.

:::tip You need from earlier
- **Mole, molarity, limiting reagent** (Class 11 Chemistry, ch 1).
- **ΔH, ΔG and ΔG° = −2.303 RT log K** (ch 5).
- **pV = nRT**, so pressure = concentration × RT.
- **Logarithms:** log (a × 10ⁿ) = n + log a.
:::

*Read alongside [NCERT Chemistry Part I, Unit 6](https://ncert.nic.in/textbook/pdf/kech106.pdf). Gold in the drawings is the right-hand side of the equation, the products; for acids that is H⁺.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 234" role="img" aria-label="Six puzzles: a closed soda bottle, carbon monoxide in blood, an ammonia plant, two acids, a runner and a tooth" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="6" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><g transform="translate(6,6)"><path d="M40,84V46C40,40 46,38 46,30V22H58V30C58,38 64,40 64,46V84Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor"/><rect x="44.5" y="14" width="15" height="7" rx="2" fill="var(--surface, #fff)" stroke="none"/><rect x="44.5" y="14" width="15" height="7" rx="2" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1.2"/><circle cx="46" cy="76" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="52" cy="66" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="58" cy="74" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="49" cy="55" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="57" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="52" cy="44" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">fizz stays in</text></g><rect x="118" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="118" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><g transform="translate(118,6)"><circle cx="50" cy="58" r="25" fill="var(--surface, #fff)" stroke="none"/><circle cx="50" cy="58" r="25" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.3"/><circle cx="46" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="46" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="54" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="54" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="0.8"/><text x="76" y="34" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">CO</text><path d="M74,38L62,50" stroke-width="1.4"/><path d="M67.8,48.3L62,50L63.7,44.2" stroke-width="1.4"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">gas that sticks</text></g><rect x="230" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="230" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><g transform="translate(230,6)"><rect x="28" y="30" width="18" height="52" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="28" y="30" width="18" height="52" rx="8" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.2"/><rect x="60" y="44" width="22" height="38" rx="4" fill="var(--surface, #fff)" stroke="none"/><rect x="60" y="44" width="22" height="38" rx="4" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.2"/><path d="M46,38H71V44" stroke-width="2"/><circle cx="71" cy="68" r="7" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="37" y="60" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">N</text><path d="M34,24C30,18 40,16 36,10" stroke-width="1.4"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">not too hot</text></g><rect x="6" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="6" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="133" r="9" fill="currentColor" stroke="none"/><text x="19" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><g transform="translate(6,120)"><path d="M22,52H48V82H22Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.18"/><path d="M22,36V82H48V36" stroke-width="1.5"/><path d="M22,52L48,52" stroke-width="0.8"/><path d="M58,52H84V82H58Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.18"/><path d="M58,36V82H84V36" stroke-width="1.5"/><path d="M58,52L84,52" stroke-width="0.8"/><text x="35" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">HCl</text><text x="71" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">HAc</text><circle cx="27" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="33" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="39" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="44" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="71" cy="58" r="2.4" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">same strength?</text></g><rect x="118" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="118" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="133" r="9" fill="currentColor" stroke="none"/><text x="131" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><g transform="translate(118,120)"><circle cx="58" cy="24" r="7" fill="var(--surface, #fff)" stroke="none"/><circle cx="58" cy="24" r="7" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="0.8"/><path d="M56,32L48,54L60,66L52,84M48,54L34,64L24,60M54,38L68,48L78,42M54,38L42,44L38,52" stroke-width="3"/><path d="M14,36H28M10,46H24" stroke-width="1.4"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">blood at 7.4</text></g><rect x="230" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="230" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="133" r="9" fill="currentColor" stroke="none"/><text x="243" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><g transform="translate(230,120)"><path d="M32,34C30,22 46,20 52,26C58,20 74,22 72,34C72,50 66,52 64,82C60,86 56,66 52,64C48,66 44,86 40,82C38,52 32,50 32,34Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor"/><path d="M40,30C44,27 48,28 50,31" stroke-width="2" stroke="#E0B400"/><circle cx="82" cy="30" r="3" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="88" cy="44" r="3" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><circle cx="80" cy="54" r="3" fill="#E0B400" stroke="currentColor" stroke-width="0.5"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">cola and teeth</text></g>
</svg>
<figcaption>Six puzzles. One comparison solves them all.</figcaption>
</figure>

1. A closed **soda** keeps its fizz for months; opened, it goes flat in an hour. Why?
2. **Carbon monoxide** holds on to haemoglobin over 200 times better than oxygen. How can plain oxygen still drive it out?
3. Heat makes reactions faster. Why is an **ammonia** plant not run as hot as possible?
4. Vinegar’s acid and hydrochloric acid, both 0.1 mol L⁻¹. Why is one on your **salad** and the other not?
5. Hard running pours acid into the **blood**. Why does its pH stay near 7.4?
6. Enamel does not dissolve in water. Why does it dissolve in **cola**?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave space for a better answer.
lines: 3
answer: Keep the page. The last section goes through all six.
```

**In one breath:** Which way from here, and where does it balance?

## Two crowds, one level

Water in a closed box: molecules leave at a steady rate. The more vapour, the more comes back, until **as many return as leave**.

<figure class="fig" id="rates">
<svg viewBox="0 0 340 176" role="img" aria-label="Rate of evaporation constant, rate of condensation rising until both are equal" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,146L326,146" stroke-width="1.2"/><path d="M320.7,143.1L326,146L320.7,148.9" stroke-width="1.2"/><path d="M30,146L30,16" stroke-width="1.2"/><path d="M27.1,21.3L30,16L32.9,21.3" stroke-width="1.2"/><text x="324" y="161" font-size="11" text-anchor="end" fill="currentColor" stroke="none">time</text><text x="36" y="22" font-size="11" text-anchor="start" fill="currentColor" stroke="none">rate</text><path d="M30,60L316,60" stroke-width="2" stroke-dasharray="6 4"/><path d="M30.0,146.0L37.1,134.1L44.3,123.8L51.5,115.0L58.6,107.4L65.8,100.8L72.9,95.2L80.0,90.3L87.2,86.1L94.3,82.5L101.5,79.4L108.7,76.7L115.8,74.4L123.0,72.4L130.1,70.7L137.2,69.2L144.4,67.9L151.6,66.8L158.7,65.9L165.8,65.1L173.0,64.4L180.2,63.8L187.3,63.2L194.4,62.8L201.6,62.4L208.8,62.1L215.9,61.8L223.1,61.5L230.2,61.3L237.3,61.1L244.5,61.0L251.7,60.8L258.8,60.7L265.9,60.6L273.1,60.5L280.2,60.5L287.4,60.4L294.6,60.3L301.7,60.3L308.9,60.3L316.0,60.2" stroke-width="2.4" stroke="#E0B400"/><text x="180" y="50" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">evaporation: steady</text><text x="128" y="112" font-size="11" text-anchor="start" fill="currentColor" stroke="none">condensation: grows</text><path d="M230,60L230,146" stroke-width="0.9" stroke-dasharray="3 3"/><text x="236" y="140" font-size="11" text-anchor="start" fill="currentColor" stroke="none">equal from here</text>
</svg>
<figcaption>The level stops changing. The traffic does not.</figcaption>
</figure>

That is a [[dynamic equilibrium|dynamic-equilibrium]]: both changes go on at equal rates, so nothing we measure changes. The steady pressure of the vapour is the [[vapour pressure|vapour-pressure]]. In an **open** dish the vapour drifts away, so there is no equilibrium and the dish dries.

Carry coloured water both ways with two glass tubes, again and again:

```ng-graph
id: two-tubes
title: Two jars, two tubes
x: rounds of carrying | 0 | 25
y: mL in the jar | 0 | 100
curve: Jar 1 | 100*(b/(a+b)+a/(a+b)*(1-a-b)^x)
curve: Jar 2 | 100-100*(b/(a+b)+a/(a+b)*(1-a-b)^x)
slider: a | tube 1 takes | 0.05 | 0.4 | 0.05 | 0.2
slider: b | tube 2 takes | 0.05 | 0.4 | 0.05 | 0.1
preset: Equal tubes | a=0.2, b=0.2
preset: Tube 1 wider | a=0.3, b=0.1
note: Each tube carries a fixed share of its jar. The levels stop changing although the carrying goes on. They need not be equal.
```

:::tip Equal rates, not equal amounts
At equilibrium the two **rates** are equal. The two amounts almost never are.
:::

```ng-video
id: vid-eq
title: What is chemical equilibrium? - George Zaidan and Charles Morton
youtube: https://www.youtube.com/watch?v=dUMmoPdwBy4
channel: TED-Ed
note: Then draw the two rates against time from memory.
```

```ng-explain
id: dyn-check
prompt: Water stands in a closed bottle at a constant level. A friend says, “Nothing is happening.” Correct the friend.
lines: 2
answer: Molecules keep evaporating and condensing. The two rates are equal, so the level and the pressure stay constant.
```

**In one breath:** Both ways, equally fast, in a closed vessel.

## Four quiet balances

Each physical equilibrium keeps one thing fixed at a given temperature.

```ng-fill
id: phys-fill
title: What stays constant?
cols: Balance | Fixed quantity
row: ice ⇌ water, 1 atm | [[the temperature, 273 K]]
row: water ⇌ vapour | [[the vapour pressure]]
row: sugar ⇌ sugar in solution | [[the solubility]]
row: CO₂ gas ⇌ CO₂ dissolved | [[the ratio dissolved : gas]]
```

Solid iodine and its violet vapour behave like water and steam. In a [[saturated solution|saturated-solution]] crystals dissolve and form equally fast: add radioactive sugar, and soon crystals and solution are both radioactive.

For gases, [[Henry’s law|henrys-law]]: the mass dissolved is proportional to the pressure of that gas above the liquid. Open the soda, and the CO₂ above it falls from several bar to 0.0004 bar.

```ng-explain
id: phys-check
prompt: Ice and water stand in a perfect thermos flask at 273 K. What happens to the mass of ice in an hour? What if a little heat leaks in?
lines: 2
answer: It stays the same: melting and freezing are equally fast. With a leak some ice melts, but the temperature stays 273 K while both are present.
```

**In one breath:** Closed vessel, fixed temperature, one constant number.

## Reactions that run both ways

Many reactions are [[reversible|reversible-reaction]]. As the reactants are used up, the forward reaction slows; as products collect, the reverse one speeds up, until the rates are equal.

<figure class="fig" id="either">
<svg viewBox="0 0 340 170" role="img" aria-label="Concentrations against time, starting from hydrogen and iodine or from hydrogen iodide, ending the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,146L160,146" stroke-width="1.2"/><path d="M154.7,143.1L160,146L154.7,148.9" stroke-width="1.2"/><path d="M20,146L20,22" stroke-width="1.2"/><path d="M17.1,27.3L20,22L22.9,27.3" stroke-width="1.2"/><text x="158" y="161" font-size="11" text-anchor="end" fill="currentColor" stroke="none">time</text><text x="26" y="28" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><text x="88" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">start: H₂ + I₂</text><path d="M20.0,146.0L23.2,134.1L26.4,123.8L29.6,114.9L32.8,107.2L36.0,100.5L39.2,94.8L42.4,89.8L45.6,85.5L48.8,81.8L52.0,78.6L55.2,75.8L58.4,73.4L61.6,71.3L64.8,69.5L68.0,68.0L71.2,66.6L74.4,65.4L77.6,64.4L80.8,63.6L84.0,62.8L87.2,62.2L90.4,61.6L93.6,61.1L96.8,60.7L100.0,60.3L103.2,60.0L106.4,59.8L109.6,59.5L112.8,59.3L116.0,59.1L119.2,59.0L122.4,58.9L125.6,58.7L128.8,58.7L132.0,58.6L135.2,58.5L138.4,58.4L141.6,58.4L144.8,58.3L148.0,58.3" stroke-width="2.6" stroke="#E0B400"/><path d="M20.0,90.0L23.2,96.0L26.4,101.1L29.6,105.6L32.8,109.4L36.0,112.7L39.2,115.6L42.4,118.1L45.6,120.3L48.8,122.1L52.0,123.7L55.2,125.1L58.4,126.3L61.6,127.4L64.8,128.3L68.0,129.0L71.2,129.7L74.4,130.3L77.6,130.8L80.8,131.2L84.0,131.6L87.2,131.9L90.4,132.2L93.6,132.5L96.8,132.7L100.0,132.9L103.2,133.0L106.4,133.1L109.6,133.3L112.8,133.4L116.0,133.5L119.2,133.5L122.4,133.6L125.6,133.7L128.8,133.7L132.0,133.7L135.2,133.8L138.4,133.8L141.6,133.8L144.8,133.9L148.0,133.9" stroke-width="2"/><text x="112" y="49.024" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">HI 1.57</text><text x="112" y="125.016" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂, I₂ 0.21</text><path d="M188,146L328,146" stroke-width="1.2"/><path d="M322.7,143.1L328,146L322.7,148.9" stroke-width="1.2"/><path d="M188,146L188,22" stroke-width="1.2"/><path d="M185.1,27.3L188,22L190.9,27.3" stroke-width="1.2"/><text x="326" y="161" font-size="11" text-anchor="end" fill="currentColor" stroke="none">time</text><text x="194" y="28" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><text x="256" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">start: HI</text><path d="M188.0,34.0L191.2,37.3L194.4,40.1L197.6,42.5L200.8,44.6L204.0,46.4L207.2,48.0L210.4,49.3L213.6,50.5L216.8,51.5L220.0,52.4L223.2,53.2L226.4,53.8L229.6,54.4L232.8,54.9L236.0,55.3L239.2,55.7L242.4,56.0L245.6,56.3L248.8,56.5L252.0,56.7L255.2,56.9L258.4,57.0L261.6,57.2L264.8,57.3L268.0,57.4L271.2,57.5L274.4,57.6L277.6,57.6L280.8,57.7L284.0,57.7L287.2,57.8L290.4,57.8L293.6,57.8L296.8,57.9L300.0,57.9L303.2,57.9L306.4,57.9L309.6,57.9L312.8,57.9L316.0,58.0" stroke-width="2.6" stroke="#E0B400"/><path d="M188.0,146.0L191.2,144.4L194.4,143.0L197.6,141.8L200.8,140.7L204.0,139.8L207.2,139.0L210.4,138.3L213.6,137.8L216.8,137.3L220.0,136.8L223.2,136.4L226.4,136.1L229.6,135.8L232.8,135.6L236.0,135.4L239.2,135.2L242.4,135.0L245.6,134.9L248.8,134.8L252.0,134.7L255.2,134.6L258.4,134.5L261.6,134.4L264.8,134.4L268.0,134.3L271.2,134.3L274.4,134.3L277.6,134.2L280.8,134.2L284.0,134.2L287.2,134.1L290.4,134.1L293.6,134.1L296.8,134.1L300.0,134.1L303.2,134.1L306.4,134.1L309.6,134.1L312.8,134.1L316.0,134.1" stroke-width="2"/><text x="280" y="76.024" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">HI 1.57</text><text x="280" y="125.016" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂, I₂ 0.21</text>
</svg>
<figcaption>H₂ + I₂ ⇌ 2 HI at about 700 K, mol L⁻¹. Two starts with the same atoms, one finish.</figcaption>
</figure>

You may start from **either side**.

How do we know it still runs? Make ammonia with H₂, and separately with heavy hydrogen, D₂. Let both settle, then mix. The amount of ammonia stays, but soon NH₂D and HD appear. So **both reactions were still going**.

```ng-draw
id: draw-either
title: Reaching equilibrium from both sides
svg: ref: notes#either
time: 5
```

```ng-explain
id: iso-check
prompt: What would the D₂ experiment have shown if the reactions had stopped at equilibrium?
lines: 2
answer: Only NH₃, ND₃, H₂, D₂ and N₂. No mixed molecules such as NH₂D or HD.
```

**In one breath:** Either side in, the same mixture out, still running.

## The number that stays

Three mixtures of H₂ and I₂ after waiting, same temperature, mol L⁻¹:

```ng-fill
id: k-table
title: Which expression is constant?
cols: [H₂], [I₂], [HI] | [HI] ÷ [H₂][I₂] | [HI]² ÷ [H₂][I₂]
row: 0.020, 0.020, 0.147 | [[368]] | [[54]]
row: 0.010, 0.030, 0.127 | [[423]] | [[54]]
row: 0.050, 0.005, 0.116 | [[464]] | [[54]]
```

Only the **square** gives one number, and 2 is the coefficient of HI. This is Guldberg and Waage’s [[law of mass action|law-of-mass-action]].

:::formula Law of chemical equilibrium
For aA + bB ⇌ cC + dD at a fixed temperature

$$K_c=\frac{[C]^c[D]^d}{[A]^a[B]^b}$$

Products on top, each to the power of its coefficient; **equilibrium** values only.
:::

The [[equilibrium constant|equilibrium-constant]] does not care how you started.

:::skeleton Worked example: K for ammonia
**Given:** N₂ + 3 H₂ ⇌ 2 NH₃; at equilibrium 0.020, 0.030 and 0.012 mol L⁻¹

$$K_c=\frac{[NH_3]^2}{[N_2][H_2]^3}$$ [1]

$$=\frac{(0.012)^2}{0.020\times(0.030)^3}$$ [1]

= 1.44 × 10⁻⁴ ÷ 5.4 × 10⁻⁷ = **267 L² mol⁻²** [1]
:::

**In one breath:** Products over reactants, powers from the equation.

## Turn it, halve it, add it

K belongs to the equation **as written**.

```ng-fill
id: rule-fill
title: H₂ + I₂ ⇌ 2 HI has K = 49
cols: Change | New K
row: reversed: 2 HI ⇌ H₂ + I₂ | [[1/49 = 0.020]]
row: halved: ½ H₂ + ½ I₂ ⇌ HI | [[√49 = 7]]
row: doubled | [[49² = 2401]]
row: added to a reaction with K = 2 | [[49 × 2 = 98]]
```

:::formula Rules for K
reverse: 1/K · multiply by n: Kⁿ · add equations: K₁ × K₂
:::

```ng-explain
id: rule-check
prompt: A ⇌ B has K = 100 and C ⇌ B has K = 4. Find K for A ⇌ C.
lines: 2
answer: Turn the second round: B ⇌ C, K = 1/4. Add: K = 100 × 1/4 = 25.
```

**In one breath:** ΔH values add; K values multiply.

## The same law in pressures

As p = (n/V)RT, every gas pressure is [gas] × RT.

:::formula Kp and Kc
$$K_p=K_c(RT)^{\Delta n}$$

Δn = moles of **gas** in products − moles of **gas** in reactants; p in bar, R = 0.0831 L bar K⁻¹ mol⁻¹
:::

- H₂ + I₂ ⇌ 2 HI: Δn = 0, so K<sub>p</sub> = K<sub>c</sub>
- N₂ + 3 H₂ ⇌ 2 NH₃: Δn = −2
- N₂O₄ ⇌ 2 NO₂: Δn = +1

```ng-derive
id: derive-kp
title: Derive Kp = Kc(RT)^Δn
prompt: For aA + bB ⇌ cC + dD, all ideal gases, derive the relation between Kp and Kc.
time: 5
check: Kp written with partial pressures | 1
check: p = (n/V)RT = [gas]RT for each gas | 1
check: RT collected to the power (c + d) − (a + b), named Δn | 1
```

```ng-numerical
id: kp-num
title: From Kc to Kp
question: 2 SO₃ (g) ⇌ 2 SO₂ (g) + O₂ (g) has Kc = {{k}} × 10⁻³ mol L⁻¹ at {{T}} K. Find Kp in bar. (R = 0.0831 L bar K⁻¹ mol⁻¹)
var: k | 2 | 9 | 0.5
var: T | 900 | 1100 | 20
answer: k/1000*0.0831*T
unit: bar
dp: 3
tol: 2
step: Δn = 3 − 2 = 1
step: RT = 0.0831 × {{T}} = {{0.0831*T:1}}
step: Kp = {{k}} × 10⁻³ × {{0.0831*T:1}} = **{{k/1000*0.0831*T:3}} bar**
```

<aside class="side-note"><b>Units:</b> K<sub>c</sub> can carry (mol L⁻¹)<sup>Δn</sup> and K<sub>p</sub> bar<sup>Δn</sup>. Measured against the standard state (1 mol L⁻¹ or 1 bar) both are pure numbers. In a sum, follow the question.</aside>

**In one breath:** Count the gas; each extra mole brings one RT.

## What stays out of K

All in one phase: the equilibrium is [[homogeneous|homogeneous-equilibrium]]; more phases: [[heterogeneous|heterogeneous-equilibrium]].

A **pure solid or pure liquid** has a fixed concentration, however much there is. So it is left out:

CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), so **K<sub>p</sub> = p(CO₂)**

Near 900 °C it reaches 1 bar, over a pinch of chalk or a tonne. But some solid must be there.

```ng-fill
id: het-fill
title: Quick check: write K
cols: Reaction | K
row: H₂O (l) ⇌ H₂O (g) | [[Kp = p(H₂O)]]
row: C (s) + CO₂ (g) ⇌ 2 CO (g) | [[Kp = p(CO)² ÷ p(CO₂)]]
row: Ni (s) + 4 CO (g) ⇌ Ni(CO)₄ (g) | [[Kc = [Ni(CO)₄] ÷ [CO]⁴]]
```

:::tip Water is not always out
As the **solvent**, water is left out. As a vapour, or in a mixture such as acid + alcohol ⇌ ester + water, it stays **in**.
:::

**In one breath:** Pure solids and liquids are present, not counted.

## How far does it go?

<figure class="fig" id="kscale">
<svg viewBox="0 0 340 150" role="img" aria-label="Scale of equilibrium constants from very small to very large" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="56" y="13" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">mostly reactants</text><text x="170" y="13" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">both</text><text x="284" y="13" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">mostly products</text><rect x="34" y="20" width="44" height="18" rx="3" fill="var(--surface, #fff)" stroke="none"/><rect x="34" y="20" width="44" height="18" rx="3" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><rect x="75.32" y="21" width="1.68" height="16" rx="0" fill="#E0B400" fill-opacity="1" stroke="none"/><rect x="148" y="20" width="44" height="18" rx="3" fill="var(--surface, #fff)" stroke="none"/><rect x="148" y="20" width="44" height="18" rx="3" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><rect x="170" y="21" width="21" height="16" rx="0" fill="#E0B400" fill-opacity="1" stroke="none"/><rect x="262" y="20" width="44" height="18" rx="3" fill="var(--surface, #fff)" stroke="none"/><rect x="262" y="20" width="44" height="18" rx="3" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><rect x="264.26" y="21" width="40.74" height="16" rx="0" fill="#E0B400" fill-opacity="1" stroke="none"/><path d="M18,84L322,84" stroke-width="1.6"/><rect x="157.4" y="79" width="25.2" height="10" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M157.4,74L157.4,94" stroke-width="1.3"/><path d="M182.6,74L182.6,94" stroke-width="1.3"/><text x="154.4" y="68" font-size="11" text-anchor="end" fill="currentColor" stroke="none">10⁻³</text><text x="185.6" y="68" font-size="11" text-anchor="start" fill="currentColor" stroke="none">10³</text><circle cx="42.74" cy="84" r="3.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="42.74" cy="84" r="3.6" class="uf" fill="currentColor" fill-opacity="0.8" stroke="currentColor" stroke-width="0.8"/><circle cx="248.54" cy="84" r="3.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="248.54" cy="84" r="3.6" class="uf" fill="currentColor" fill-opacity="0.8" stroke="currentColor" stroke-width="0.8"/><circle cx="302.72" cy="84" r="3.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="302.72" cy="84" r="3.6" class="uf" fill="currentColor" fill-opacity="0.8" stroke="currentColor" stroke-width="0.8"/><circle cx="177.392" cy="84" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="50.74" y="108" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">N₂ + O₂ ⇌ 2 NO</text><text x="50.74" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10⁻³¹</text><text x="170" y="108" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂ + I₂</text><text x="170" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">57</text><text x="288.72" y="108" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂ + Cl₂</text><text x="288.72" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10³¹</text><text x="170" y="144" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">K, powers of ten</text>
</svg>
<figcaption>Gold: the share of products. Between 10⁻³ and 10³ both sides are really there.</figcaption>
</figure>

- **K above 10³:** nearly complete.
- **K below 10⁻³:** hardly starts.
- **Between:** a real mixture.

Air holds N₂ and O₂ side by side because K for 2 NO is about 10⁻³¹.

:::tip K says how far, not how fast
H₂ and O₂ have a huge K (about 10⁴⁷ at 500 K), yet a cold mixture waits for ever without a spark.
:::

```ng-explain
id: far-check
prompt: Cl₂ + 2 NO₂ ⇌ 2 NO₂Cl has K = 1.8; Cl₂ ⇌ 2 Cl has 5 × 10⁻³⁹. In which vessel do you find plenty of both sides?
lines: 2
answer: In the first: 1.8 lies between 10⁻³ and 10³. In the second there is practically only Cl₂.
```

**In one breath:** Big K, products; small K, reactants.

## Which way from here?

Put the concentrations of **any** moment into the expression for K, and call the result the [[reaction quotient|reaction-quotient]] **Q**.

<figure class="fig" id="qline">
<svg viewBox="0 0 340 150" role="img" aria-label="Three cases of Q compared with K" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="170" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><path d="M60,36L280,36" stroke-width="1.2"/><rect x="170" y="33" width="110" height="6" rx="0" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M170,23L170,49" stroke-width="2"/><path d="M84,36L156,36" stroke-width="2.2"/><path d="M150.7,33.1L156,36L150.7,38.9" stroke-width="2.2"/><circle cx="84" cy="36" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="84" cy="36" r="6" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><text x="10" y="40" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q &lt; K</text><text x="334" y="40" font-size="11" text-anchor="end" fill="currentColor" stroke="none">forward</text><path d="M60,80L280,80" stroke-width="1.2"/><rect x="170" y="77" width="110" height="6" rx="0" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M170,67L170,93" stroke-width="2"/><circle cx="170" cy="80" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="170" cy="80" r="6" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><text x="10" y="84" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q = K</text><text x="334" y="84" font-size="11" text-anchor="end" fill="currentColor" stroke="none">rest</text><path d="M60,124L280,124" stroke-width="1.2"/><rect x="170" y="121" width="110" height="6" rx="0" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M170,111L170,137" stroke-width="2"/><path d="M256,124L184,124" stroke-width="2.2"/><path d="M189.3,126.9L184,124L189.3,121.1" stroke-width="2.2"/><circle cx="256" cy="124" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="256" cy="124" r="6" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><text x="10" y="128" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q &gt; K</text><text x="334" y="128" font-size="11" text-anchor="end" fill="currentColor" stroke="none">reverse</text>
</svg>
<figcaption>Q always walks towards K.</figcaption>
</figure>

:::formula Q against K
Q < K: forward · Q = K: equilibrium · Q > K: reverse
:::

:::skeleton Worked example: is it balanced?
H₂ + I₂ ⇌ 2 HI, K<sub>c</sub> = 57. Now: 0.20, 0.10 and 0.60 mol L⁻¹.

$$Q_c=\frac{(0.60)^2}{0.20\times0.10}=18$$ [1]

18 < 57, so it goes **forward**: more HI forms. [1]
:::

```ng-video
id: vid-q
title: Using the reaction quotient | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=9nv0eoWXZgQ
channel: Khan Academy India - English
note: Pause before each answer and decide on paper: forward or reverse?
```

```ng-mnemonic
id: q-trick
title: Q and K as an arrow
trick: **Q** always chases **K**.
meaning: Q **smaller** than K: more **products** must form. Q **greater**: too many products, go **back**.
prompt: Q is smaller than K. Which way does the reaction go?
```

**In one breath:** Q is where you are, K is where you rest.

## Start, change, end

:::skeleton Worked example: H₂ and I₂, 1.00 mol L⁻¹ each, K = 54
$$\begin{array}{lccc} & \ce{H2} & \ce{I2} & \ce{2 HI} \\ \hline \text{start} & 1.00 & 1.00 & 0 \\ \text{change} & -x & -x & +2x \\ \text{end} & 1.00 - x & 1.00 - x & 2x\end{array}$$

[1]

$$54=\frac{(2x)^2}{(1.00-x)^2}$$

Take the root: 7.35 = 2x ÷ (1.00 − x) [1]

x = 7.35 ÷ 9.35 = 0.786

[HI] = **1.57**, [H₂] = [I₂] = **0.21 mol L⁻¹** [1]
:::

```ng-numerical
id: ice-num
title: The perfect square, with fresh numbers
question: CO (g) + H₂O (g) ⇌ CO₂ (g) + H₂ (g) has Kc = {{r*r:2}}. You start with {{c}} mol L⁻¹ each of CO and H₂O. Find [H₂] at equilibrium.
var: r | 1.5 | 4 | 0.5
var: c | 0.1 | 0.9 | 0.1
answer: c*r/(1+r)
unit: mol L⁻¹
dp: 3
tol: 2
step: K = x² ÷ ({{c}} − x)², so take the root: {{r}} = x ÷ ({{c}} − x)
step: x = {{r}} × {{c}} ÷ (1 + {{r}}) = **{{c*r/(1+r):3}} mol L⁻¹**
```

:::tip Changes follow the coefficients
If H₂ falls by x, HI rises by **2x**. Check in K.
:::

**In one breath:** Start, change, end, then K, then check.

## When a square will not help

PCl₅ ⇌ PCl₃ + Cl₂, start 1.0 mol L⁻¹, K<sub>c</sub> = 0.25:

x² = 0.25 (1.0 − x), so x² + 0.25x − 0.25 = 0

x = **0.39**; the other root, −0.64, has no meaning.

A **total pressure** often saves the quadratic.

:::skeleton Worked example: K from the total pressure
N₂O₄ ⇌ 2 NO₂. Start 1.0 bar; at equilibrium the total is 1.4 bar.

End: (1.0 − x) and 2x; total 1.0 + x = 1.4, so x = 0.4 [1]

p(N₂O₄) = 0.6 bar, p(NO₂) = 0.8 bar [1]

K<sub>p</sub> = (0.8)² ÷ 0.6 = **1.07 bar** [1]
:::

```ng-explain
id: total-check
prompt: PCl₅ starts at 2.0 bar in a fixed vessel and the pressure rises to 3.2 bar. Find the three partial pressures and Kp.
lines: 3
answer: x = 1.2. PCl₅ 0.8 bar, PCl₃ and Cl₂ 1.2 bar each. Kp = 1.44 ÷ 0.8 = 1.8 bar.
```

**In one breath:** Write every pressure with x; the total gives you x.

## K and Gibbs energy

:::formula Gibbs energy and Q
ΔG = ΔG° + 2.303 RT log Q

At equilibrium ΔG = 0 and Q = K, so ΔG° = −2.303 RT log K
:::

ΔG° negative means K > 1. In your cells, fixing phosphate on to glucose has ΔG° = +13.8 kJ mol⁻¹, so **K = 3.8 × 10⁻³**. Alone it hardly goes. Cells couple it to ATP: coupled K values multiply.

```ng-numerical
id: dg-num
title: K from ΔG°
question: ΔG° of a reaction is −{{g}} kJ mol⁻¹ at 298 K. Find log K. (2.303 RT = 5.706 kJ mol⁻¹)
var: g | 3 | 40 | 1
answer: g/5.706
dp: 2
tol: 1
step: log K = −ΔG° ÷ (2.303 RT)
step: log K = {{g}} ÷ 5.706 = **{{g/5.706:2}}**
```

**In one breath:** Q < K and ΔG < 0 say the same thing.

## Push it, and it pushes back

:::formula Le Chatelier’s principle
If a condition of a system at equilibrium is changed, the system shifts so as to **reduce the effect** of the change.
:::

[[Le Chatelier’s principle|le-chatelier-principle]] is the quick rule, Q against K the reason. **Add H₂** to H₂ + I₂ ⇌ 2 HI: Q drops below K, so it runs forward.

<figure class="fig" id="jump">
<svg viewBox="0 0 340 180" role="img" aria-label="Hydrogen is added at one moment; hydrogen falls again, iodine falls, hydrogen iodide rises to a new level" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,150L328,150" stroke-width="1.2"/><path d="M322.7,147.1L328,150L322.7,152.9" stroke-width="1.2"/><path d="M30,150L30,18" stroke-width="1.2"/><path d="M27.1,23.3L30,18L32.9,23.3" stroke-width="1.2"/><text x="326" y="165" font-size="11" text-anchor="end" fill="currentColor" stroke="none">time</text><text x="36" y="24" font-size="11" text-anchor="start" fill="currentColor" stroke="none">mol L⁻¹</text><path d="M30,52.6L120,52.6L120.0,52.6L124.9,49.8L129.8,47.4L134.7,45.5L139.6,43.8L144.5,42.4L149.4,41.2L154.3,40.3L159.2,39.4L164.1,38.7L169.0,38.2L173.9,37.7L178.8,37.3L183.7,36.9L188.6,36.6L193.5,36.4L198.4,36.2L203.3,36.0L208.2,35.9L213.1,35.7L218.0,35.6L222.9,35.6L227.8,35.5L232.7,35.4L237.6,35.4L242.5,35.3L247.4,35.3L252.3,35.3L257.2,35.2L262.1,35.2L267.0,35.2L271.9,35.2L276.8,35.2L281.7,35.2L286.6,35.2L291.5,35.2L296.4,35.1L301.3,35.1L306.2,35.1L311.1,35.1L316.0,35.1" stroke-width="2.6" stroke="#E0B400"/><path d="M30,136.7L120,136.7L120.0,87.1L124.9,88.5L129.8,89.7L134.7,90.7L139.6,91.5L144.5,92.2L149.4,92.8L154.3,93.3L159.2,93.7L164.1,94.1L169.0,94.4L173.9,94.6L178.8,94.8L183.7,95.0L188.6,95.1L193.5,95.2L198.4,95.3L203.3,95.4L208.2,95.5L213.1,95.6L218.0,95.6L222.9,95.7L227.8,95.7L232.7,95.7L237.6,95.7L242.5,95.8L247.4,95.8L252.3,95.8L257.2,95.8L262.1,95.8L267.0,95.8L271.9,95.8L276.8,95.8L281.7,95.8L286.6,95.9L291.5,95.9L296.4,95.9L301.3,95.9L306.2,95.9L311.1,95.9L316.0,95.9" stroke-width="2"/><path d="M30,136.7L120,136.7L120.0,136.7L124.9,138.1L129.8,139.3L134.7,140.3L139.6,141.1L144.5,141.8L149.4,142.4L154.3,142.9L159.2,143.3L164.1,143.7L169.0,144.0L173.9,144.2L178.8,144.4L183.7,144.6L188.6,144.7L193.5,144.8L198.4,144.9L203.3,145.0L208.2,145.1L213.1,145.2L218.0,145.2L222.9,145.3L227.8,145.3L232.7,145.3L237.6,145.3L242.5,145.4L247.4,145.4L252.3,145.4L257.2,145.4L262.1,145.4L267.0,145.4L271.9,145.4L276.8,145.4L281.7,145.4L286.6,145.5L291.5,145.5L296.4,145.5L301.3,145.5L306.2,145.5L311.1,145.5L316.0,145.5" stroke-width="2" stroke-dasharray="5 4"/><path d="M120,34L120,150" stroke-width="0.8" stroke-dasharray="3 3"/><text x="126" y="30" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">H₂ added</text><text x="270" y="28" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">HI</text><text x="270" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂</text><text x="270" y="124" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">I₂</text>
</svg>
<figcaption>After the push: less H₂ than just after the addition, but more than before. K is the same.</figcaption>
</figure>

**Take a product away** and Q stays below K. That is why CO₂ is drawn out of a lime kiln.

In a test tube: yellow Fe³⁺ + colourless SCN⁻ ⇌ **deep red** [Fe(SCN)]²⁺.

```ng-fill
id: fe-fill
title: Quick check: what happens to the red?
cols: You add | Red colour
row: KSCN | [[deeper: more SCN⁻]]
row: oxalic acid (binds Fe³⁺) | [[paler]]
row: HgCl₂ (binds SCN⁻) | [[paler]]
```

```ng-draw
id: draw-jump
title: H₂ is added at one moment
svg: ref: notes#jump
time: 5
```

```ng-video
id: vid-lc
title: Le Chatelier's principle | Chemical equilibrium | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=4-fEvpVNTlE
channel: Khan Academy
note: Then list for ammonia: more N₂, more pressure, more heat. Which way each time?
```

**In one breath:** Add it, and it is used; remove it, and it is made.

## Squeeze it

Halve the volume, and the system answers with **fewer gas molecules**.

<figure class="fig" id="piston">
<svg viewBox="0 0 340 168" role="img" aria-label="Dinitrogen tetroxide and nitrogen dioxide in a cylinder, before and after the volume is halved" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="36" y="30" width="110" height="114" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="36" y="30" width="110" height="114" rx="0" class="uf" fill="currentColor" fill-opacity="0.0" stroke="currentColor" stroke-width="1.4"/><rect x="36" y="48" width="110" height="96" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="37" y="39" width="108" height="9" rx="1" fill="var(--surface, #fff)" stroke="none"/><rect x="37" y="39" width="108" height="9" rx="1" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><rect x="86" y="14" width="10" height="25" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="86" y="14" width="10" height="25" rx="0" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1.2"/><circle cx="52" cy="70" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="52" cy="70" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="60" cy="70" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="60" cy="70" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="112" cy="64" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="112" cy="64" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="120" cy="64" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="120" cy="64" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="82" cy="102" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="82" cy="102" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="90" cy="102" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="90" cy="102" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="54" cy="130" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="54" cy="130" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="62" cy="130" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="62" cy="130" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="84" cy="66" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="130" cy="90" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="60" cy="98" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="118" cy="116" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="92" cy="132" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="132" cy="134" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="91" y="160" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6 single, 4 pairs</text><path d="M156,90L184,90" stroke-width="2"/><path d="M178.7,87.1L184,90L178.7,92.9" stroke-width="2"/><text x="170" y="80" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">squeeze</text><rect x="194" y="30" width="110" height="114" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="194" y="30" width="110" height="114" rx="0" class="uf" fill="currentColor" fill-opacity="0.0" stroke="currentColor" stroke-width="1.4"/><rect x="194" y="97" width="110" height="47" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="195" y="88" width="108" height="9" rx="1" fill="var(--surface, #fff)" stroke="none"/><rect x="195" y="88" width="108" height="9" rx="1" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><rect x="244" y="14" width="10" height="74" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="244" y="14" width="10" height="74" rx="0" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1.2"/><circle cx="208" cy="108" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="208" cy="108" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="216" cy="108" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="216" cy="108" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="236" cy="120" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="236" cy="120" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="244" cy="120" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="244" cy="120" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="266" cy="108" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="266" cy="108" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="274" cy="108" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="274" cy="108" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="284" cy="124" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="284" cy="124" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="292" cy="124" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="292" cy="124" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="210" cy="134" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="210" cy="134" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="218" cy="134" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="218" cy="134" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="256" cy="135" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="256" cy="135" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="264" cy="135" r="4.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="264" cy="135" r="4.2" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="250" cy="106" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="286" cy="138" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="249" y="160" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2 single, 6 pairs</text>
</svg>
<figcaption>N₂O₄ (pairs) ⇌ 2 NO₂ (gold, single). Fourteen N atoms in both pictures.</figcaption>
</figure>

- **More pressure:** towards fewer moles of gas.
- **Same moles on both sides** (H₂ + I₂ ⇌ 2 HI): no shift.
- **Solids and liquids** do not count.

An [[inert gas|inert-gas]] pumped in at **constant volume** changes no partial pressure, so nothing shifts.

```ng-fill
id: press-fill
title: Quick check: pressure is increased
cols: Reaction | Shift
row: CO + 3 H₂ ⇌ CH₄ + H₂O (g) | [[forward: 4 → 2]]
row: C (s) + CO₂ ⇌ 2 CO | [[back: 2 → 1]]
row: H₂ + Br₂ (g) ⇌ 2 HBr | [[none: 2 and 2]]
row: PCl₅ ⇌ PCl₃ + Cl₂ | [[back]]
```

<aside class="side-note"><b>Side note:</b> the book prints the first reaction the wrong way round (CH₄ + H₂O on the left) and then discusses CO + 3 H₂ as the reactants. Read it as in our table. And if an inert gas is added at constant <i>pressure</i>, the vessel grows and the shift is towards more moles of gas.</aside>

**In one breath:** Squeezed, it chooses fewer molecules.

## Heat it, and K itself moves

Concentration and pressure move Q. **Temperature changes K.** Treat heat as a substance in the equation:

N₂O₄ (colourless) + heat ⇌ 2 NO₂ (brown)

<figure class="fig" id="tubes">
<svg viewBox="0 0 340 166" role="img" aria-label="Three sealed tubes of the brown gas in ice, at room temperature and in hot water" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,72H100V126H16Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M16,56V126H100V56" stroke-width="1.5"/><path d="M16,72L100,72" stroke-width="0.8"/><path d="M46,30V104A12,12 0 0 0 70,104V30Z" stroke-width="1.3" fill="var(--surface, #fff)"/><path d="M47,36V104A11,11 0 0 0 69,104V36Z" stroke-width="0" stroke="none" fill="#E0B400" fill-opacity="0.12"/><rect x="43" y="22" width="30" height="9" rx="2" fill="var(--surface, #fff)" stroke="none"/><rect x="43" y="22" width="30" height="9" rx="2" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><text x="58" y="144" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ice</text><text x="58" y="159" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">pale</text><path d="M128,72H212V126H128Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M128,56V126H212V56" stroke-width="1.5"/><path d="M128,72L212,72" stroke-width="0.8"/><path d="M158,30V104A12,12 0 0 0 182,104V30Z" stroke-width="1.3" fill="var(--surface, #fff)"/><path d="M159,36V104A11,11 0 0 0 181,104V36Z" stroke-width="0" stroke="none" fill="#E0B400" fill-opacity="0.45"/><rect x="155" y="22" width="30" height="9" rx="2" fill="var(--surface, #fff)" stroke="none"/><rect x="155" y="22" width="30" height="9" rx="2" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><text x="170" y="144" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">room</text><text x="170" y="159" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">brown</text><path d="M240,72H324V126H240Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M240,56V126H324V56" stroke-width="1.5"/><path d="M240,72L324,72" stroke-width="0.8"/><path d="M270,30V104A12,12 0 0 0 294,104V30Z" stroke-width="1.3" fill="var(--surface, #fff)"/><path d="M271,36V104A11,11 0 0 0 293,104V36Z" stroke-width="0" stroke="none" fill="#E0B400" fill-opacity="0.95"/><rect x="267" y="22" width="30" height="9" rx="2" fill="var(--surface, #fff)" stroke="none"/><rect x="267" y="22" width="30" height="9" rx="2" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><text x="282" y="144" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">90 °C</text><text x="282" y="159" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">deep brown</text>
</svg>
<figcaption>The same sealed gas in three baths.</figcaption>
</figure>

- **Endothermic:** heating raises K.
- **Exothermic:** heating lowers K.

Pink [Co(H₂O)₆]²⁺ + 4 Cl⁻ ⇌ blue [CoCl₄]²⁻ turns blue when warm and pink in ice. So which way takes in heat? Forward.

```ng-explain
id: heat-check
prompt: K of a reaction is 50 at 400 K and 2 at 600 K. Is it exothermic? What happens to the product if you cool the vessel?
lines: 2
answer: K falls on heating, so it is exothermic. Cooling raises K: more product, though more slowly.
```

<aside class="side-note"><b>Side note:</b> the book writes the cobalt ion with 3+. The charges only balance with <b>Co²⁺</b>: +2 − 4 = −2.</aside>

**In one breath:** Only temperature can change K.

## The ammonia bargain

N₂ + 3 H₂ ⇌ 2 NH₃, ΔH = −92 kJ mol⁻¹. Cold gives more, but takes for ever. Hot is fast, but gives little.

```ng-graph
id: nh3-graph
title: How much ammonia at equilibrium?
x: temperature (°C) | 300 | 700
y: ammonia (% of the gas) | 0 | 80
curve: At your pressure | 100*((2*0.3248*P*10^(2001.6/(x+273)-2.691122*log(x+273)+2.6899)+1)-sqrt(4*0.3248*P*10^(2001.6/(x+273)-2.691122*log(x+273)+2.6899)+1))/(2*0.3248*P*10^(2001.6/(x+273)-2.691122*log(x+273)+2.6899))
slider: P | pressure (bar) | 10 | 300 | 10 | 200
preset: Low pressure | P=10
preset: A real plant | P=200
note: N₂ and H₂ mixed 1 : 3, treated as ideal gases. At 500 °C and 200 bar only about 17 % is ammonia, and yet the plant pays: see the next drawing.
```

A [[catalyst]] (iron) speeds **both** directions equally. It does not change K or the yield; it lets you work at 450–500 °C instead of hotter. High pressure, about 200 bar, helps the yield.

```ng-steps
id: haber
title: Never wait for equilibrium: the Haber loop
svg:
<svg viewBox="0 0 340 172" role="img" aria-label="Ammonia plant: pump, reactor with iron, cooler and return pipe" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="116" y="40" width="62" height="86" rx="14" fill="var(--surface, #fff)" stroke="none"/><rect x="116" y="40" width="62" height="86" rx="14" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="147" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">iron</text><text x="147" y="92" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">450 °C</text><rect x="226" y="40" width="62" height="60" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="226" y="40" width="62" height="60" rx="8" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="257" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">cooler</text><path d="M8,110H46" stroke-width="2.4"/><rect x="46" y="92" width="40" height="36" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="46" y="92" width="40" height="36" rx="6" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="66" y="114" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">pump</text><g data-step="1"><text x="28" y="80" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">N₂</text><text x="28" y="96" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3 H₂</text><path d="M10,110L44,110" stroke-width="2"/><path d="M38.7,107.1L44,110L38.7,112.9" stroke-width="2"/><path d="M87,110L114,110" stroke-width="2"/><path d="M108.7,107.1L114,110L108.7,112.9" stroke-width="2"/><text x="66" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">200 bar</text></g><g data-step="2"><circle cx="130" cy="56" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="130" cy="56" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="142" cy="52" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="142" cy="52" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="156" cy="56" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="156" cy="56" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="166" cy="64" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="166" cy="64" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="130" cy="108" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="130" cy="108" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="166" cy="106" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="166" cy="106" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="142" cy="114" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="142" cy="114" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.8"/><circle cx="154" cy="112" r="5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><path d="M180,70L224,70" stroke-width="2"/><path d="M218.7,67.1L224,70L218.7,72.9" stroke-width="2"/></g><g data-step="3"><path d="M257,101L257,148" stroke-width="2.4" stroke="#E0B400"/><path d="M259.9,142.7L257,148L254.1,142.7" stroke-width="2.4" stroke="#E0B400"/><circle cx="240" cy="88" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="252" cy="90" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="264" cy="88" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="275" cy="90" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="257" y="164" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">liquid NH₃</text></g><g data-step="4"><path d="M257,38V18H66V90" stroke-width="2" stroke-dasharray="6 4"/><path d="M66,60L66,89" stroke-width="2"/><path d="M68.9,83.7L66,89L63.1,83.7" stroke-width="2"/><text x="162" y="12" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">unused N₂ and H₂ go round again</text></g>
</svg>
step: Nitrogen and hydrogen, 1 : 3, are squeezed to about **200 bar**.
step: Over hot iron some of it becomes ammonia, about **one part in six**.
step: The gas is cooled. Ammonia turns **liquid** and leaves: Q stays below K.
step: What did not react goes **round again**. In the end nearly all of it is used.
```

```ng-explain
id: haber-check
prompt: The plant manager wants a hotter reactor “for more ammonia”. Answer in two lines.
lines: 2
answer: Hotter is faster, but the reaction is exothermic, so K and the yield fall. A better catalyst is the right wish.
```

**In one breath:** Warm enough to be quick, cool enough to be worth it.

## Ions in water

Sugar water does not conduct; salt water does. An [[electrolyte]] gives ions.

<figure class="fig" id="strong">
<svg viewBox="0 0 340 164" role="img" aria-label="Ten molecules of a strong acid all split, ten of a weak acid with one split" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,40H150V122H20Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M20,26V122H150V26" stroke-width="1.5"/><path d="M20,40L150,40" stroke-width="0.8"/><circle cx="33" cy="60" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="33" cy="60" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="43" cy="49" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="56" cy="60" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="56" cy="60" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="66" cy="49" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="79" cy="60" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="79" cy="60" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="89" cy="49" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="102" cy="60" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="102" cy="60" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="112" cy="49" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="125" cy="60" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="125" cy="60" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="135" cy="49" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="37" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="37" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="47" cy="75" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="60" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="60" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="70" cy="75" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="83" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="83" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="93" cy="75" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="106" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="106" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="116" cy="75" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="129" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="129" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="139" cy="75" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><path d="M190,40H320V122H190Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M190,26V122H320V26" stroke-width="1.5"/><path d="M190,40L320,40" stroke-width="0.8"/><circle cx="203" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="203" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="209" cy="51" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="226" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="226" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="232" cy="51" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="249" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="249" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="255" cy="51" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="272" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="272" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="278" cy="51" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="295" cy="56" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="295" cy="56" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="301" cy="51" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="207" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="207" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="213" cy="77" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="230" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="230" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="236" cy="77" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="252" cy="86" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="252" cy="86" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="264" cy="100" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="276" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="276" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="282" cy="77" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="299" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="299" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="305" cy="77" r="3.6" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="85" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">strong acid</text><text x="255" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">weak acid</text><text x="85" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">all apart</text><text x="85" y="153" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">conducts well</text><text x="255" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">very few apart</text><text x="255" y="153" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">conducts poorly</text>
</svg>
<figcaption>One in ten is drawn apart on the right; in 0.1 mol L⁻¹ ethanoic acid it is about one in a hundred.</figcaption>
</figure>

- **Strong electrolyte:** practically all ions. HCl, NaOH, NaCl.
- **[[Weak electrolyte|weak-electrolyte]]:** few ions, in **equilibrium** with whole molecules. Ethanoic acid, ammonia.

Water weakens the pull between ions about 80 times (its dielectric constant) and wraps each one.

```ng-fill
id: elec-fill
title: Quick check: strong, weak or none?
cols: In water | Electrolyte
row: glucose | [[none]]
row: KNO₃ | [[strong]]
row: HF | [[weak]]
row: HNO₃ | [[strong]]
```

:::tip Weak is not dilute
**Weak** tells the share that splits; **dilute** tells how little was put in. 0.001 mol L⁻¹ HCl is strong and dilute.
:::

**In one breath:** Strong is all apart; weak is a balance.

## Three ideas of an acid

Each idea is wider than the one before.

```ng-compare
id: three-acids
title: Acid and base, three times
cols: Acid | Base
row: Arrhenius | gives H⁺ in water | gives OH⁻ in water
row: Brønsted–Lowry | gives a proton | takes a proton
row: Lewis | takes an electron pair | gives an electron pair
```

Ammonia has no OH, but it **takes** a proton from water: a base for Brønsted and Lowry. For Lewis no proton is needed:

<figure class="fig" id="lewis">
<svg viewBox="0 0 340 124" role="img" aria-label="Ammonia hands its lone pair to boron trifluoride" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="66" cy="54" r="17" fill="var(--surface, #fff)" stroke="none"/><circle cx="66" cy="54" r="17" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="0.8"/><text x="66" y="59" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><path d="M53.9792,66.0208L44.7868,75.2132" stroke-width="1.6"/><text x="37.7157" y="86.2843" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H</text><path d="M49,54L36,54" stroke-width="1.6"/><text x="26" y="58" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H</text><path d="M53.9792,41.9792L44.7868,32.7868" stroke-width="1.6"/><text x="37.7157" y="29.7157" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H</text><circle cx="90" cy="50" r="2.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="90" cy="50" r="2.2" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><circle cx="90" cy="58" r="2.2" fill="var(--surface, #fff)" stroke="none"/><circle cx="90" cy="58" r="2.2" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><circle cx="150" cy="54" r="17" fill="var(--surface, #fff)" stroke="none"/><circle cx="150" cy="54" r="17" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="0.8"/><text x="150" y="59" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M159.992,67.7533L167.634,78.2705" stroke-width="1.6"/><text x="173.511" y="90.3607" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">F</text><path d="M167,54L180,54" stroke-width="1.6"/><text x="190" y="58" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">F</text><path d="M159.992,40.2467L167.634,29.7295" stroke-width="1.6"/><text x="173.511" y="25.6393" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">F</text><path d="M94,50C104,38 116,38 128,46" stroke-width="1.4"/><path d="M204,54L222,54" stroke-width="1.8"/><path d="M216.7,51.1L222,54L216.7,56.9" stroke-width="1.8"/><circle cx="262" cy="54" r="15" fill="var(--surface, #fff)" stroke="none"/><circle cx="262" cy="54" r="15" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="0.8"/><text x="262" y="59" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><circle cx="304" cy="54" r="15" fill="var(--surface, #fff)" stroke="none"/><circle cx="304" cy="54" r="15" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="0.8"/><text x="304" y="59" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M277,54L289,54" stroke-width="4" stroke="#E0B400"/><text x="58" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">base: gives a pair</text><text x="170" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">acid: takes it</text><text x="283" y="96" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₃N–BF₃</text>
</svg>
<figcaption>A [[Lewis acid|lewis-acid]] has room for a pair: BF₃, AlCl₃, H⁺, Mg²⁺.</figcaption>
</figure>

A proton in water sits on a molecule as the [[hydronium ion|hydronium-ion]] H₃O⁺; H⁺ (aq) is short for that.

```ng-explain
id: lewis-check
prompt: Sort into Lewis acids and bases, with a reason: F⁻, BCl₃, H⁺, NH₃.
lines: 2
answer: Acids: BCl₃ (six electrons round B) and H⁺ (empty 1s). Bases: F⁻ and NH₃, which have lone pairs.
```

**In one breath:** OH⁻, proton, electron pair: the net gets wider.

## Partners that differ by one proton

<figure class="fig" id="pairs">
<svg viewBox="0 0 340 150" role="img" aria-label="Ammonia takes a proton from water; the two conjugate pairs are joined by brackets" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="12" y="60" width="58" height="28" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="12" y="60" width="58" height="28" rx="6" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="41" y="78" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">NH₃</text><rect x="96" y="60" width="58" height="28" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="96" y="60" width="58" height="28" rx="6" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="125" y="78" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">H₂O</text><rect x="186" y="60" width="58" height="28" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="186" y="60" width="58" height="28" rx="6" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="215" y="78" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">NH₄⁺</text><rect x="270" y="60" width="58" height="28" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="270" y="60" width="58" height="28" rx="6" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="299" y="78" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">OH⁻</text><text x="83" y="79" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="170" y="79" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">⇌</text><text x="257" y="79" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">+</text><path d="M118,58C112,44 74,42 52,56" stroke-width="1.8" stroke="#E0B400"/><path d="M59,56L52,56L56,50" stroke-width="1.8" stroke="#E0B400"/><circle cx="88" cy="46" r="5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><path d="M41,58V24H215V58" stroke-width="1.2"/><text x="128" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">base → its conjugate acid (one H⁺ more)</text><path d="M125,92V122H299V92" stroke-width="1.2"/><text x="212" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">acid → its conjugate base (one H⁺ less)</text>
</svg>
<figcaption>The gold proton moves. Each bracket joins a conjugate pair.</figcaption>
</figure>

An acid without its proton is its **conjugate base**; the two are a [[conjugate pair|conjugate-pair]]. Water is the base with HCl and the acid with NH₃: it is [[amphoteric]].

**The stronger the acid, the weaker its conjugate base.** Every balance leans to the side of the **weaker** acid and base.

```ng-fill
id: conj-fill
title: Quick check: give the partner
cols: Species | Conjugate acid | Conjugate base
row: H₂O | [[H₃O⁺]] | [[OH⁻]]
row: HCO₃⁻ | [[H₂CO₃]] | [[CO₃²⁻]]
row: HSO₄⁻ | [[H₂SO₄]] | [[SO₄²⁻]]
row: NH₃ | [[NH₄⁺]] | [[NH₂⁻]]
```

```ng-draw
id: draw-pairs
title: Ammonia in water, with both pairs
svg: ref: notes#pairs
time: 3
```

**In one breath:** One proton apart, strong with weak.

## Water against itself

H₂O + H₂O ⇌ H₃O⁺ + OH⁻. Even pure water has a few ions.

:::formula Ionic product of water
K<sub>w</sub> = [H⁺][OH⁻] = 1.0 × 10⁻¹⁴ at 298 K

pure water: [H⁺] = [OH⁻] = 10⁻⁷ mol L⁻¹
:::

The [[ionic product|ionic-product]] holds in **every** watery solution. Raise H⁺ ten times, and OH⁻ falls ten times. Only two molecules in a thousand million are split.

The split takes in heat, so K<sub>w</sub> grows when water is warmed. At 37 °C it is 2.7 × 10⁻¹⁴.

```ng-explain
id: kw-check
prompt: Find the pH of pure water at 37 °C. Is it acidic?
lines: 2
answer: [H⁺] = √(2.7 × 10⁻¹⁴) = 1.64 × 10⁻⁷, pH 6.78. Not acidic: [OH⁻] is just as large. Neutral means equal, not 7.
```

**In one breath:** H⁺ times OH⁻ never changes, at one temperature.

## The scale of tens

:::formula pH
pH = −log [H⁺] · pOH = −log [OH⁻]

pH + pOH = 14 at 298 K
:::

```ng-figure
id: ph
title: The pH scale
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="The pH scale from 0 to 14 with six liquids" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="24" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.95" stroke="none"/><rect x="45" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.8819999999999999" stroke="none"/><rect x="66" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.814" stroke="none"/><rect x="87" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.746" stroke="none"/><rect x="108" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.6779999999999999" stroke="none"/><rect x="129" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.6099999999999999" stroke="none"/><rect x="150" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.5419999999999999" stroke="none"/><rect x="171" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.4739999999999999" stroke="none"/><rect x="192" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.4059999999999999" stroke="none"/><rect x="213" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.33799999999999986" stroke="none"/><rect x="234" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.2699999999999999" stroke="none"/><rect x="255" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.20199999999999996" stroke="none"/><rect x="276" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.1339999999999999" stroke="none"/><rect x="297" y="112" width="21" height="22" rx="0" fill="#E0B400" fill-opacity="0.06599999999999984" stroke="none"/><rect x="24" y="112" width="294" height="22" stroke-width="1.3"/><path d="M24,134L24,139" stroke-width="1"/><text x="24" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M45,134L45,139" stroke-width="1"/><path d="M66,134L66,139" stroke-width="1"/><text x="66" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M87,134L87,139" stroke-width="1"/><path d="M108,134L108,139" stroke-width="1"/><text x="108" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M129,134L129,139" stroke-width="1"/><path d="M150,134L150,139" stroke-width="1"/><text x="150" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M171,134L171,139" stroke-width="1"/><text x="171" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">7</text><path d="M192,134L192,139" stroke-width="1"/><text x="192" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M213,134L213,139" stroke-width="1"/><path d="M234,134L234,139" stroke-width="1"/><text x="234" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M255,134L255,139" stroke-width="1"/><path d="M276,134L276,139" stroke-width="1"/><text x="276" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M297,134L297,139" stroke-width="1"/><path d="M318,134L318,139" stroke-width="1"/><text x="318" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M49.2,112L49.2,36" stroke-width="1.2"/><circle cx="49.2" cy="36" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="49.2" cy="36" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><path d="M70.2,112L70.2,76" stroke-width="1.2"/><circle cx="70.2" cy="76" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="70.2" cy="76" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><path d="M166.8,112L166.8,80" stroke-width="1.2"/><circle cx="166.8" cy="80" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="166.8" cy="80" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><path d="M179.4,112L179.4,36" stroke-width="1.2"/><circle cx="179.4" cy="36" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="179.4" cy="36" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><path d="M234,112L234,64" stroke-width="1.2"/><circle cx="234" cy="64" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="234" cy="64" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><path d="M297,112L297,36" stroke-width="1.2"/><circle cx="297" cy="36" r="2.5" fill="var(--surface, #fff)" stroke="none"/><circle cx="297" cy="36" r="2.5" class="uf" fill="currentColor" fill-opacity="1" stroke="currentColor" stroke-width="0.8"/><text x="98" y="178" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">acidic: more H⁺</text><text x="171" y="178" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">neutral</text><text x="256" y="178" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">basic: more OH⁻</text>
</svg>
caption: Each step to the left means ten times more H⁺. Tap the six liquids.
part: 49, 36 | Stomach juice, pH 1.2 | 0.06 mol L⁻¹ of H⁺; a layer of mucus protects the wall.
part: 70, 76 | Lemon juice, pH 2.2 | Citric and ascorbic acid.
part: 167, 80 | Milk, pH 6.8 | Falls as milk turns sour.
part: 179, 36 | Blood, pH 7.4 | Healthy range 7.35 to 7.45.
part: 234, 64 | Milk of magnesia, pH 10 | Mg(OH)₂, an antacid.
part: 297, 36 | 0.1 mol L⁻¹ NaOH, pH 13 | Burns skin and eyes.
```

The [[pH scale|ph-scale]] is logarithmic: pH 3 has **100** times the H⁺ of pH 5. pH paper reads to about half a unit, a meter to a hundredth.

```ng-draw
id: draw-ph
title: pH scale with six liquids
svg: ref: notes#ph
time: 4
```

```ng-numerical
id: ph-num
title: From concentration to pH
question: A drink has [H⁺] = {{m}} × 10⁻⁴ mol L⁻¹. Find its pH.
var: m | 1.5 | 9.5 | 0.5
answer: 4-log(m)
dp: 2
tol: 1
step: pH = −log ({{m}} × 10⁻⁴) = 4 − log {{m}}
step: pH = 4 − {{log(m):2}} = **{{4-log(m):2}}**
```

**In one breath:** One unit is ten times; low pH is much H⁺.

## Strong acids: just count

A strong acid is all apart: [H⁺] is its concentration times the protons it gives. For a base find OH⁻ first.

:::skeleton Worked example: a leftover acid
50 mL of 0.10 mol L⁻¹ HCl + 50 mL of 0.08 mol L⁻¹ NaOH

H⁺: 5.0 mmol, OH⁻: 4.0 mmol, left 1.0 mmol H⁺ [1]

Volume 100 mL: [H⁺] = 0.010 mol L⁻¹, **pH = 2.0** [1]
:::

:::tip Very dilute acid
10⁻⁸ mol L⁻¹ HCl is **not** pH 8! Water’s own H⁺ now counts: [H⁺] = 1.05 × 10⁻⁷, pH **6.98**.
:::

```ng-numerical
id: base-num
title: pH of a strong base
question: {{m}} mmol of Ca(OH)₂ is dissolved to make 1 L of solution. Find the pH at 298 K.
var: m | 1 | 9 | 1
answer: 14-(3-log(2*m))
dp: 2
tol: 0.5
step: Two OH⁻ from each: [OH⁻] = {{2*m}} × 10⁻³ mol L⁻¹
step: pOH = 3 − log {{2*m}} = {{3-log(2*m):2}}
step: pH = 14 − {{3-log(2*m):2}} = **{{14-(3-log(2*m)):2}}**
```

**In one breath:** Count the ions, then take the log.

## Weak acids: a balance again

HA ⇌ H⁺ + A⁻. Of c mol L⁻¹ only the share α splits: the [[degree of ionisation|degree-of-ionisation]].

:::formula Ionisation constant of a weak acid
$$K_a=\frac{[H^+][A^-]}{[HA]}=\frac{c\,\alpha^2}{1-\alpha}$$

If α is small (below about 5 %): α = √(K<sub>a</sub>/c), [H⁺] = √(K<sub>a</sub> c)
:::

The larger the [[ionisation constant|ionisation-constant]], the stronger the acid. **pK<sub>a</sub>** = −log K<sub>a</sub>, so strong means **small** pK<sub>a</sub>.

```ng-fill
id: ka-table
title: How strong are they? (298 K)
cols: Acid | Kₐ | pKₐ
row: HF | 3.5 × 10⁻⁴ | [[3.46]]
row: benzoic acid | 6.5 × 10⁻⁵ | [[4.19]]
row: ethanoic acid | 1.74 × 10⁻⁵ | [[4.76]]
row: HCN | 4.9 × 10⁻¹⁰ | [[9.31]]
```

Dilute a weak acid, and a **larger share** splits, though the H⁺ per litre falls.

```ng-derive
id: derive-ka
title: Ka from the degree of ionisation
prompt: Derive Kₐ = cα²/(1 − α) for a weak acid HA of concentration c, and the short form for small α. What happens to α on dilution?
time: 5
check: Start c, 0, 0 and end c(1 − α), cα, cα | 1
check: Kₐ = cα²/(1 − α) | 1
check: α = √(Kₐ/c), so α grows when c falls | 1
```

```ng-video
id: vid-acids
title: The strengths and weaknesses of acids and bases - George Zaidan and Charles Morton
youtube: https://www.youtube.com/watch?v=DupXDD87oHc
channel: TED-Ed
note: Then explain with α why vinegar is safe on food.
```

```ng-fill
id: weak-fill
title: Quick check: 0.1 mol L⁻¹ HCl against ethanoic acid
cols: | HCl | CH₃COOH
row: share split | [[100 %]] | [[1.3 %]]
row: pH | [[1.0]] | [[2.9]]
row: NaOH needed for 10 mL | [[10 mL]] | [[10 mL: the same]]
```

**In one breath:** Kₐ is the acid’s own number; α also depends on c.

## Weak acid sums, step by step

:::skeleton Worked example: 0.20 mol L⁻¹ ethanoic acid
**Given:** c = 0.20, K<sub>a</sub> = 1.74 × 10⁻⁵

**Formula:** [H⁺] = √(K<sub>a</sub> c) [1]

**Solution:** √(3.48 × 10⁻⁶) = 1.87 × 10⁻³ mol L⁻¹ [1]

**pH** = 3 − log 1.87 = **2.73** [1]

**Check:** α = 1.87 × 10⁻³ ÷ 0.20 = 0.93 %, below 5 %.
:::

Backwards: a 0.10 mol L⁻¹ acid of pH 4.5 has K<sub>a</sub> = (3.2 × 10⁻⁵)² ÷ 0.10 = 1 × 10⁻⁸.

```ng-numerical
id: weak-num
title: pH of a weak acid
question: Find the pH of {{c}} mol L⁻¹ lactic acid. (Kₐ = 1.4 × 10⁻⁴; use the short formula)
var: c | 0.1 | 0.9 | 0.05
answer: -log(sqrt(0.00014*c))
dp: 2
tol: 1
step: [H⁺] = √(1.4 × 10⁻⁴ × {{c}}) = {{sqrt(1.4*c)*10:2}} × 10⁻³ mol L⁻¹
step: pH = 3 − log {{sqrt(1.4*c)*10:2}} = **{{-log(sqrt(0.00014*c)):2}}**
```

**In one breath:** Root of Kₐc, log, then check that α is small.

## Weak bases, and the pair’s product

NH₃ + H₂O ⇌ NH₄⁺ + OH⁻, with K<sub>b</sub> = 1.77 × 10⁻⁵. The same formulas give **OH⁻**: [OH⁻] = √(K<sub>b</sub>c). For 0.1 mol L⁻¹: 1.33 × 10⁻³, pOH 2.88, **pH 11.12**.

Add the reactions of an acid and its conjugate base, and only water’s own split is left:

:::formula Conjugate pair
K<sub>a</sub> × K<sub>b</sub> = K<sub>w</sub> · pK<sub>a</sub> + pK<sub>b</sub> = 14 at 298 K
:::

Many medicines are weak bases, such as codeine and quinine. In the acid stomach they become ions, which cross a cell’s fatty wall poorly; in the gut more stays neutral and gets in.

```ng-explain
id: kb-check
prompt: Kb of ammonia is 1.77 × 10⁻⁵. Find Kₐ of NH₄⁺. Is NH₄⁺ a strong acid?
lines: 2
answer: Kₐ = 10⁻¹⁴ ÷ 1.77 × 10⁻⁵ = 5.6 × 10⁻¹⁰. Very weak, but not nothing.
```

**In one breath:** Know one of the pair, and you know the other.

## Three protons, three prices

<figure class="fig" id="steps3">
<svg viewBox="0 0 340 176" role="img" aria-label="Phosphoric acid gives three protons, each harder than the last" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,34L64,34" stroke-width="2.4"/><text x="36" y="26" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">H₃PO₄</text><path d="M84,76L140,76" stroke-width="2.4"/><text x="112" y="68" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">H₂PO₄⁻</text><path d="M160,118L216,118" stroke-width="2.4"/><text x="188" y="110" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">HPO₄²⁻</text><path d="M236,160L292,160" stroke-width="2.4"/><text x="264" y="152" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">PO₄³⁻</text><path d="M66,38L82,64" stroke-width="1.4"/><path d="M81.7,58.0L82,64L76.8,61.0" stroke-width="1.4"/><circle cx="80" cy="32" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="90" y="36" font-size="11" text-anchor="start" fill="currentColor" stroke="none">K₁ 7.5 × 10⁻³</text><path d="M142,80L158,106" stroke-width="1.4"/><path d="M157.7,100.0L158,106L152.8,103.0" stroke-width="1.4"/><circle cx="156" cy="74" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="166" y="78" font-size="11" text-anchor="start" fill="currentColor" stroke="none">K₂ 6.2 × 10⁻⁸</text><path d="M218,122L234,148" stroke-width="1.4"/><path d="M233.7,142.0L234,148L228.8,145.0" stroke-width="1.4"/><circle cx="232" cy="116" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="242" y="120" font-size="11" text-anchor="start" fill="currentColor" stroke="none">K₃ 4 × 10⁻¹³</text>
</svg>
<figcaption>Each proton must leave an ion that is more negative, so each K is far smaller.</figcaption>
</figure>

A [[polyprotic acid|polyprotic-acid]] gives its protons one at a time. Nearly all H⁺ comes from the **first** step.

Why is one acid stronger than another? Look at the H–A bond.

- **Down a group: bond strength decides.** The bond gets longer and weaker: HF ≪ HCl < HBr < HI.
- **Along a period: polarity decides.** CH₄ < NH₃ < H₂O < HF.

```ng-explain
id: poly-check
prompt: Which is the stronger acid, and why: H₂S or H₂O? H₂CO₃ or HCO₃⁻?
lines: 3
answer: H₂S: same group, longer and weaker bond. H₂CO₃: a proton leaves a neutral molecule more easily than a negative ion.
```

**In one breath:** First proton cheap, next ones dear.

## A crowd of the same ion

Sodium ethanoate added to ethanoic acid pushes CH₃COOH ⇌ CH₃COO⁻ + H⁺ **back**: fewer H⁺, higher pH. This is the [[common ion effect|common-ion-effect]], Le Chatelier once more.

```ng-graph
id: common-graph
title: Add the salt, watch the pH
x: added ethanoate (mol/L) | 0 | 0.1
y: pH | 2 | 6
curve: Acid plus salt | -log((-(x+0.0000174)+sqrt((x+0.0000174)^2+4*0.0000174*c))/2)
slider: c | acid (mol/L) | 0.01 | 0.2 | 0.01 | 0.05
note: With 0.05 mol L⁻¹ acid the pH jumps from 3.0 to 4.76 when as much salt as acid is present: there [H⁺] = Kₐ.
```

:::skeleton Worked example: 0.05 mol L⁻¹ acid + 0.05 mol L⁻¹ salt
K<sub>a</sub> = x (0.05 + x) ÷ (0.05 − x) ≈ x [1]

[H⁺] = 1.74 × 10⁻⁵, **pH = 4.76** [1]
:::

```ng-explain
id: common-check
prompt: NH₄Cl is added to ammonia solution. What happens to [OH⁻], the pH and α?
lines: 2
answer: Extra NH₄⁺ pushes the balance back: [OH⁻], pH and α all fall. Kb stays the same.
```

**In one breath:** Same ion in, balance back, K unchanged.

## Salts that are not neutral

A salt’s ions may react with water: [[hydrolysis]]. Ask who the parents were; **the stronger parent wins**.

```ng-fill
id: salt-fill
title: Parents and pH
cols: Salt | Parents | Solution
row: NaCl | [[strong, strong]] | [[neutral]]
row: CH₃COONa | [[weak acid, strong base]] | [[basic, pH > 7]]
row: NH₄Cl | [[strong acid, weak base]] | [[acidic, pH < 7]]
row: CH₃COONH₄ | [[weak, weak]] | [[about neutral]]
```

CH₃COO⁻ + H₂O ⇌ CH₃COOH + **OH⁻**. Na⁺ and Cl⁻ only watch.

:::formula Salt of weak acid and weak base
pH = 7 + ½ (pK<sub>a</sub> − pK<sub>b</sub>), whatever the concentration
:::

```ng-mnemonic
id: parent-trick
title: Which way does the salt lean?
trick: **The strong parent names the child.**
meaning: Strong base + weak acid: **basic**. Strong acid + weak base: **acidic**. Both strong: **neutral**.
prompt: Is a solution of sodium carbonate acidic or basic, and why?
```

```ng-explain
id: salt-check
prompt: Why do you need no indicator to know that KNO₃ is neutral, but washing soda (Na₂CO₃) feels soapy?
lines: 2
answer: KNO₃ comes from a strong acid and a strong base. CO₃²⁻ is the base of a weak acid: it takes H⁺ from water and leaves OH⁻.
```

**In one breath:** Weak parents’ ions talk to water.

## A solution that holds its pH

Mix a weak acid with **plenty of its salt**. Now there are two stores.

<figure class="fig" id="buffer">
<svg viewBox="0 0 340 190" role="img" aria-label="A buffer with a store of weak acid and a store of its salt" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="60" width="92" height="78" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="20" y="60" width="92" height="78" rx="8" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><rect x="228" y="60" width="92" height="78" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="228" y="60" width="92" height="78" rx="8" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><circle cx="40" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="40" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="46" cy="77" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="40" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="40" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="46" cy="101" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="66" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="66" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="72" cy="77" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="66" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="66" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="72" cy="101" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="92" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="92" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="98" cy="77" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="92" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="92" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="98" cy="101" r="3.4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="248" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="248" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="248" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="248" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="274" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="274" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="274" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="274" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="300" cy="82" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="300" cy="82" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><circle cx="300" cy="106" r="6" fill="var(--surface, #fff)" stroke="none"/><circle cx="300" cy="106" r="6" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.8"/><text x="66" y="132" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">HA</text><text x="274" y="132" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A⁻</text><path d="M250,54C220,26 120,26 92,52" stroke-width="1.8"/><path d="M98.5,49L92,52L93.5,45" stroke-width="1.8"/><circle cx="170" cy="33" r="5" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="170" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">acid comes: A⁻ catches H⁺</text><path d="M92,144C120,170 220,170 250,146" stroke-width="1.8"/><path d="M243,147L250,146L249,153" stroke-width="1.8"/><text x="170" y="184" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">base comes: HA gives H⁺</text><text x="170" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">both stores</text><text x="170" y="110" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">large</text>
</svg>
<figcaption>A⁻ catches added H⁺; HA supplies H⁺ when a base takes it away.</figcaption>
</figure>

A [[buffer solution|buffer-solution]] resists a change of pH when a little acid or base is added, or when it is diluted.

```ng-graph
id: buffer-graph
title: Acid drips in: water against buffer
x: strong acid added (mmol) | 0 | 9
y: pH | 0 | 8
curve: 100 mL of buffer | 4.76+log((n-x)/(n+x))
curve: 100 mL of pure water | -log(x/100+0.0000001)
slider: n | each store (mmol) | 10 | 40 | 2 | 10
note: The first drops send water down to pH 3, then 2. The buffer hardly moves until its store of A⁻ is nearly used up.
```

- **Acidic buffer:** ethanoic acid + sodium ethanoate, near pH 4.76.
- **Basic buffer:** ammonia + ammonium chloride, near pH 9.25.

```ng-draw
id: draw-buffer
title: How a buffer works
svg: ref: notes#buffer
time: 5
```

```ng-explain
id: buf-check
prompt: Is a mixture of HCl and NaCl a buffer? Say why.
lines: 2
answer: No. HCl is fully split and Cl⁻ does not catch H⁺. There is no store of whole acid and no proton catcher.
```

**In one breath:** One store catches H⁺, one store gives it.

## Setting the pH

:::formula Henderson–Hasselbalch equation
$$pH=pK_a+\log\frac{[salt]}{[acid]}$$

basic buffer: pOH = pK<sub>b</sub> + log [salt]/[base]
:::

Equal amounts give pH = pK<sub>a</sub>. So **choose an acid whose pK<sub>a</sub> is near the pH you want**, then adjust the ratio.

```ng-derive
id: derive-hh
title: Derive the Henderson equation
prompt: From the expression for Kₐ of a weak acid HA, derive the pH of a mixture of HA and its sodium salt.
time: 5
check: Kₐ = [H⁺][A⁻]/[HA], solved for [H⁺] | 1
check: Negative logarithm of both sides | 1
check: [A⁻] = salt and [HA] = acid, with the reason | 1
```

```ng-numerical
id: hh-num
title: A buffer with fresh numbers
question: A buffer holds {{a}} mol of ethanoic acid and {{s}} mol of sodium ethanoate in one litre. Find its pH. (pKₐ = 4.76)
var: a | 0.1 | 0.5 | 0.05
var: s | 0.1 | 0.5 | 0.05
answer: 4.76+log(s/a)
dp: 2
tol: 0.5
step: ratio = {{s}} ÷ {{a}} = {{s/a:2}}, log = {{log(s/a):2}}
step: pH = 4.76 + ({{log(s/a):2}}) = **{{4.76+log(s/a):2}}**
```

<aside class="side-note"><b>Careful with equation 6.42:</b> for a basic buffer the book prints pH = pK<sub>a</sub> + log [BH⁺]/[B]. The fraction is upside down. It must be <b>[B]/[BH⁺]</b>: more ammonia, higher pH. The book’s own Problem 6.22 shows it (0.1 NH₃ and 0.2 NH₄Cl: 9.25 + log ½ = 8.95).</aside>

```ng-video
id: vid-buffer
title: Properties of buffers | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=BdOVDtHl1Xs
channel: Khan Academy India - English
note: Then say which store works when HCl is added, and which when NaOH is added.
```

Blood runs on HCO₃⁻ and dissolved CO₂: 24 and 1.2 mmol L⁻¹, pK<sub>a</sub> 6.1, so pH = 6.1 + log 20 = **7.4**. The lungs blow off the acid store; the kidneys refill the other.

**In one breath:** pKₐ sets the place, the ratio does the fine tuning.

## Solids that barely dissolve

BaSO₄ (s) ⇌ Ba²⁺ + SO₄²⁻. The solid stays out of K, so only ions are left:

:::formula Solubility product
K<sub>sp</sub> = [M]ˣ[X]ʸ for a salt MₓXᵧ in a **saturated** solution
:::

Let S mol L⁻¹ dissolve.

```ng-fill
id: ksp-fill
title: From S to Ksp
cols: Salt | Ions | Ksp
row: AgCl | [[S, S]] | [[S²]]
row: CaF₂, Ag₂CrO₄ | [[S, 2S]] | [[4S³]]
row: Al(OH)₃ | [[S, 3S]] | [[27S⁴]]
row: A₂X₃ | [[2S, 3S]] | [[108S⁵]]
```

For BaSO₄ the [[solubility product|solubility-product]] is 1.1 × 10⁻¹⁰, so S = 1.05 × 10⁻⁵ mol L⁻¹. Ba²⁺ is poisonous, yet patients drink BaSO₄ paste before a gut X-ray: almost no Ba²⁺ is set free.

```ng-numerical
id: ksp-num
title: Solubility of an MX₂ salt
question: Ksp of MX₂ is {{m}} × 10⁻¹². Find its solubility S in units of 10⁻⁴ mol L⁻¹.
var: m | 5 | 95 | 5
answer: (m/4)^(1/3)
unit: × 10⁻⁴ mol L⁻¹
dp: 2
tol: 2
step: Ksp = S × (2S)² = 4S³
step: S³ = {{m}} × 10⁻¹² ÷ 4 = {{m/4:2}} × 10⁻¹²
step: S = **{{(m/4)^(1/3):2}} × 10⁻⁴ mol L⁻¹**
```

:::tip Smaller Ksp, less soluble? Not always
AgCl: K<sub>sp</sub> 1.8 × 10⁻¹⁰, S = 1.3 × 10⁻⁵. Ag₂CrO₄: 1.1 × 10⁻¹², S = 6.5 × 10⁻⁵, **more** soluble. Compare K<sub>sp</sub> directly only for salts of the same type.
:::

**In one breath:** Write the ions in S, then multiply.

## Will a solid fall out?

<figure class="fig" id="ksp">
<svg viewBox="0 0 340 154" role="img" aria-label="Three beakers: more can dissolve, saturated, and a precipitate falling" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,38H100V114H12Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M12,26V114H100V26" stroke-width="1.5"/><path d="M12,38L100,38" stroke-width="0.8"/><circle cx="25" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="45.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="66" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="86.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><text x="56" y="132" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q &lt; Ksp</text><text x="56" y="147" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">more dissolves</text><path d="M126,38H214V114H126Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M126,26V114H214V26" stroke-width="1.5"/><path d="M126,38L214,38" stroke-width="0.8"/><circle cx="139" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="159.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="180" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="200.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="139" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="159.5" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="180" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="200.5" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="150" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="150" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="158" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="158" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="166" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="166" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="174" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="174" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="182" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="182" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="190" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="190" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><text x="170" y="132" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q = Ksp</text><text x="170" y="147" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">saturated</text><path d="M240,38H328V114H240Z" stroke-width="0" stroke="none" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M240,26V114H328V26" stroke-width="1.5"/><path d="M240,38L328,38" stroke-width="0.8"/><circle cx="253" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="273.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="294" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="314.5" cy="50" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="253" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="273.5" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="294" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="314.5" cy="67" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="253" cy="84" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="273.5" cy="84" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="294" cy="84" r="4" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="264" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="264" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="272" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="272" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="280" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="280" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="288" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="288" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="296" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="296" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="304" cy="109" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="304" cy="109" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="264" cy="101" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="264" cy="101" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="272" cy="101" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="272" cy="101" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="280" cy="101" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="280" cy="101" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="288" cy="101" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="288" cy="101" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><circle cx="296" cy="101" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="296" cy="101" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="0.8"/><path d="M320,58L320,90" stroke-width="1.6"/><path d="M322.9,84.7L320,90L317.1,84.7" stroke-width="1.6"/><text x="284" y="132" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q &gt; Ksp</text><text x="284" y="147" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">solid falls</text>
</svg>
<figcaption>Gold: dissolved ions. The same Q walks towards the same kind of K.</figcaption>
</figure>

:::skeleton Worked example: kidney stone salt
Equal volumes of 0.002 mol L⁻¹ CaCl₂ and Na₂C₂O₄ are mixed. K<sub>sp</sub> (CaC₂O₄) = 4.0 × 10⁻⁹.

After mixing each ion is **0.001** mol L⁻¹ [1]

Q = 10⁻³ × 10⁻³ = 10⁻⁶ [1]

Q > K<sub>sp</sub>: calcium oxalate **precipitates** [1]
:::

Most kidney stones are this salt. Drinking enough water keeps Q low.

A **common ion** lowers solubility: BaSO₄ in 0.10 mol L⁻¹ Na₂SO₄ dissolves only 1.1 × 10⁻¹⁰ ÷ 0.10 = 1.1 × 10⁻⁹ mol L⁻¹, ten thousand times less.

```ng-video
id: vid-ksp
title: Introduction to solubility equilibria | Equilibrium | AP Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=N9a2r01ToZk
channel: Khan Academy
note: Then write Ksp for AgCl, CaF₂ and Al(OH)₃ without looking.
```

```ng-explain
id: ppt-check
prompt: Why must you halve the concentrations when equal volumes are mixed? What would the answer be if you forgot?
lines: 2
answer: Each solution is diluted by the other. Forgetting makes Q four times too large for a 1 : 1 salt.
```

**In one breath:** Dilute first, then Q against Ksp.

## Acid opens the crystal

Enamel is mostly hydroxyapatite, Ca₅(PO₄)₃OH. Its ions PO₄³⁻ and OH⁻ both catch H⁺. In acid they are taken away, Q falls below K<sub>sp</sub>, and the solid dissolves.

<figure class="fig" id="enamel">
<svg viewBox="0 0 340 186" role="img" aria-label="pH on a tooth after one sweet drink, falling below 5.5 and slowly returning" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,150L330,150" stroke-width="1.2"/><path d="M324.7,147.1L330,150L324.7,152.9" stroke-width="1.2"/><path d="M36,150L36,18" stroke-width="1.2"/><path d="M33.1,23.3L36,18L38.9,23.3" stroke-width="1.2"/><text x="328" y="165" font-size="11" text-anchor="end" fill="currentColor" stroke="none">minutes</text><text x="42" y="24" font-size="11" text-anchor="start" fill="currentColor" stroke="none">pH on the tooth</text><path d="M32,150L36,150" stroke-width="1"/><text x="28" y="154" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M32,108L36,108" stroke-width="1"/><text x="28" y="112" font-size="11" text-anchor="end" fill="currentColor" stroke="none">5</text><path d="M32,66L36,66" stroke-width="1"/><text x="28" y="70" font-size="11" text-anchor="end" fill="currentColor" stroke="none">6</text><path d="M32,24L36,24" stroke-width="1"/><text x="28" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">7</text><path d="M36,150L36,154" stroke-width="1"/><text x="36" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M92,150L92,154" stroke-width="1"/><text x="92" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M148,150L148,154" stroke-width="1"/><text x="148" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M204,150L204,154" stroke-width="1"/><text x="204" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">30</text><rect x="37" y="87" width="285" height="63" rx="0" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M36,87L322,87" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M36.0,28.2L40.1,55.3L44.1,74.8L48.2,88.8L52.2,98.9L56.3,106.2L60.3,109.2L64.4,108.3L68.5,106.3L72.5,103.7L76.6,100.7L80.6,97.5L84.7,94.2L88.7,91.0L92.8,87.8L96.9,84.8L100.9,81.8L105.0,79.0L109.0,76.3L113.1,73.7L117.1,71.2L121.2,68.9L125.3,66.7L129.3,64.7L133.4,62.7L137.4,60.8L141.5,59.0L145.5,57.4L149.6,55.8L153.7,54.3L157.7,52.9L161.8,51.6L165.8,50.3L169.9,49.1L173.9,48.0L178.0,46.9L182.1,45.9L186.1,44.9L190.2,44.0L194.2,43.2L198.3,42.3L202.3,41.6L206.4,40.8L210.5,40.2L214.5,39.5L218.6,38.9L222.6,38.3L226.7,37.8L230.7,37.3L234.8,36.8L238.9,36.3L242.9,35.9L247.0,35.4L251.0,35.1L255.1,34.7L259.1,34.3L263.2,34.0L267.3,33.7L271.3,33.4L275.4,33.1L279.4,32.8L283.5,32.6L287.5,32.3L291.6,32.1L295.7,31.9L299.7,31.7L303.8,31.5L307.8,31.3L311.9,31.2L315.9,31.0L320.0,30.9" stroke-width="2.4"/><text x="318" y="81" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">5.5</text><text x="214" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">enamel dissolves</text><text x="250" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">enamel is rebuilt</text>
</svg>
<figcaption>After one sweet drink (typical shape). Below about 5.5 enamel dissolves; saliva brings it back.</figcaption>
</figure>

Bacteria turn sugar into acid, and cola brings its own. **How often** you sip matters more than how much.

Salts of **weak** acids (phosphates, carbonates, fluorides) dissolve better at low pH. AgCl does not care: Cl⁻ never takes H⁺.

```ng-explain
id: acid-check
prompt: Chalk (CaCO₃) dissolves in vinegar, silver chloride does not. Explain with Q and Ksp.
lines: 3
answer: H⁺ turns CO₃²⁻ into HCO₃⁻ and CO₂, so [CO₃²⁻] and Q fall and more chalk dissolves. Cl⁻ is the base of a strong acid and is not removed.
```

**In one breath:** Take away an ion, and the solid gives more.

## The six puzzles, answered

1. **Soda:** closed, CO₂ leaves and returns equally fast. Open, the pressure above is gone, so Q never reaches K.
2. **Carbon monoxide:** Hb–CO + O₂ ⇌ Hb–O₂ + CO. Pure oxygen in great excess pushes it to the right.
3. **Ammonia:** exothermic, so heating lowers K. 450–500 °C with iron is the bargain.
4. **Vinegar:** weak. About 1 in 100 molecules is split: pH 2.9 against 1.0.
5. **Blood:** a buffer. HCO₃⁻ catches H⁺, and the lungs carry off the CO₂.
6. **Teeth:** H⁺ removes PO₄³⁻ and OH⁻. Q falls below K<sub>sp</sub>.

<aside class="side-note"><b>Carbon monoxide has no smell.</b> A heater, a brazier or an engine in a closed room can kill. Headache and dizziness in several people at once: everybody out into fresh air, then call 112.</aside>

```ng-explain
id: six-again
prompt: Take your page with six guesses. Beside each, write what was pushed, and whether Q went below or above K.
lines: 3
answer: 1 CO₂ lost, below · 2 O₂ added, below · 3 K itself fell, so Q is above · 4 K is small from the start · 5 H⁺ added to H⁺ + HCO₃⁻ ⇌ CO₂ + H₂O, below · 6 ions removed, below
```

**In one breath:** Find Q, compare with K, and you know the way.
