# Ch 5 · Thermodynamics

Burn a match, chew bread, freeze water: energy moves, and the change runs one way only. So this chapter asks two questions. **How much energy crosses the wall? And which way will it go by itself?**

:::tip You need from earlier
- **Mole, molar mass, balanced equations** (Class 11 Chemistry, ch 1).
- **Gas equation pV = nRT.**
- **Lattice enthalpy, bond enthalpy** (Class 11 Chemistry, ch 4); **ionisation and electron gain enthalpy** (ch 3).
- **Work = force × distance** (Class 9 Science).
:::

*Read alongside [NCERT Chemistry Part I, Unit 5](https://ncert.nic.in/textbook/pdf/kech105.pdf). Gold in the drawings is energy on the move.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 234" role="img" aria-label="Six puzzles: a bicycle pump, a kettle’s steam, a biscuit, a cold pack, a diamond ring and a lime kiln" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="6" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><g transform="translate(6,6)"><rect x="42" y="40" width="20" height="42" rx="2" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><rect x="43" y="58" width="18" height="23" rx="0" fill="#E0B400" stroke="none"/><path d="M43,58L61,58" stroke-width="3"/><path d="M52,58L52,24" stroke-width="2"/><path d="M40,24L64,24" stroke-width="3"/><path d="M62,80C76,80 72,66 84,64" stroke-width="1.6"/><path d="M36,83L68,83" stroke-width="2"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">pump gets hot</text></g><rect x="118" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="118" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><g transform="translate(118,6)"><rect x="24" y="54" width="40" height="30" rx="6" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.2"/><path d="M64,60L78,48L82,51L66,72" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor"/><path d="M36,54L52,54" stroke-width="2.6"/><path d="M44,54L44,49" stroke-width="2"/><path d="M77,44C73,38 81,34 77,26" stroke-width="1.8" stroke="#E0B400"/><path d="M85,44C81,38 89,34 85,26" stroke-width="1.8" stroke="#E0B400"/><path d="M93,44C89,38 97,34 93,26" stroke-width="1.8" stroke="#E0B400"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">steam burns more</text></g><rect x="230" y="6" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="230" y="6" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><g transform="translate(230,6)"><circle cx="52" cy="54" r="25" fill="var(--surface, #fff)" stroke="none"/><circle cx="52" cy="54" r="25" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1"/><circle cx="52" cy="54" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="52" cy="54" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="42" cy="46" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="42" cy="46" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="62" cy="46" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="62" cy="46" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="42" cy="62" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="42" cy="62" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="62" cy="62" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="62" cy="62" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="52" cy="39" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="52" cy="39" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="52" cy="69" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="52" cy="69" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="36" cy="54" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="36" cy="54" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="68" cy="54" r="1.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="68" cy="54" r="1.6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><g transform="translate(82,82) scale(0.8)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2000 kJ a packet</text></g><rect x="6" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="6" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="133" r="9" fill="currentColor" stroke="none"/><text x="19" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><g transform="translate(6,120)"><rect x="24" y="34" width="56" height="48" rx="6" class="uf" fill="currentColor" fill-opacity="0.15" stroke="currentColor" stroke-width="1.2"/><path d="M37,58L67,58" stroke-width="1.8"/><path d="M44.5,45.01L59.5,70.99" stroke-width="1.8"/><path d="M59.5,45.01L44.5,70.99" stroke-width="1.8"/><g stroke="#E0B400"><path d="M14,44L23.14,49.49" stroke-width="1.8"/><path d="M20.96,44.82L24,50L18,49.76" stroke-width="1.8"/></g><g stroke="#E0B400"><path d="M14,72L23.07,68.37" stroke-width="1.8"/><path d="M18.04,67.28L24,68L20.18,72.63" stroke-width="1.8"/></g><g stroke="#E0B400"><path d="M90,44L80.86,49.49" stroke-width="1.8"/><path d="M86,49.76L80,50L83.04,44.82" stroke-width="1.8"/></g><g stroke="#E0B400"><path d="M90,72L80.93,68.37" stroke-width="1.8"/><path d="M83.82,72.63L80,68L85.96,67.28" stroke-width="1.8"/></g><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">cold by itself</text></g><rect x="118" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="118" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="133" r="9" fill="currentColor" stroke="none"/><text x="131" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><g transform="translate(118,120)"><circle cx="52" cy="66" r="18"  stroke="currentColor" stroke-width="1"/><circle cx="52" cy="66" r="14.5"  stroke="currentColor" stroke-width="1"/><path d="M38,36L44,28H60L66,36L52,50Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor"/><path d="M38,36H66M44,28L48,36L52,50L56,36L60,28" stroke-width="0.9"/><path d="M70,24L76,18M74,34H82" stroke-width="1.6" stroke="#E0B400"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">should be graphite</text></g><rect x="230" y="120" width="104" height="108" rx="8" fill="var(--surface, #fff)" stroke="none"/><rect x="230" y="120" width="104" height="108" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="133" r="9" fill="currentColor" stroke="none"/><text x="243" y="137" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><g transform="translate(230,120)"><path d="M34,84L40,36H64L70,84Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor"/><path d="M44,84V72A8,8 0 0 1 60,72V84Z" stroke-width="1" fill="var(--surface, #fff)"/><g transform="translate(52,84) scale(0.75)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><path d="M52,32C46,28 58,24 52,18" stroke-width="1.4"/><circle cx="20" cy="80" r="5" fill="var(--surface, #fff)" stroke="none"/><circle cx="20" cy="80" r="5" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1"/><circle cx="28" cy="74" r="5" fill="var(--surface, #fff)" stroke="none"/><circle cx="28" cy="74" r="5" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1"/><circle cx="82" cy="78" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="82" cy="78" r="4" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1"/><text x="52" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">rock falls apart</text></g>
</svg>
<figcaption>Six puzzles. Gold is energy on the move, all through this chapter.</figcaption>
</figure>

1. A **bicycle pump** gets hot while you use it. Where does the heat come from, without a flame?
2. **Steam** at 100 °C burns far worse than water at 100 °C. Why, at the same temperature?
3. A biscuit packet says **2000 kJ in 100 g**. Who measured that, and how?
4. Squeeze a **cold pack**: the crystals dissolve and it turns icy. Why does it go by itself?
5. By the tables, a **diamond** should turn into graphite. Why is every ring safe?
6. **Limestone** cliffs stand for millions of years. Why does the rock fall apart in a kiln?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave space for a better answer.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” goes through all of them.
```

**In one breath:** How much energy crosses, and which way does it go?

## Draw the wall first

[[Thermodynamics|thermodynamics]] follows energy in things big enough to weigh. First draw a wall.

- **[[System|system]]:** the part we study, for example the mixture in a beaker.
- **[[Surroundings|surroundings]]:** the rest of the universe.
- **Boundary:** the wall between them, real or imagined.

<figure class="fig" id="walls">
<svg viewBox="0 0 340 140" role="img" aria-label="Three kinds of system: open beaker, closed vessel, isolated flask" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M35.0,66H81.0V96H35.0Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M35.0,46V96H81.0V46" stroke-width="1.5"/><path d="M35,66L81,66" stroke-width="0.8"/><circle cx="46" cy="82" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="46" cy="82" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="54" cy="76" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="54" cy="76" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="63" cy="84" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="63" cy="84" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="70" cy="77" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="70" cy="77" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="51" cy="90" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="51" cy="90" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="66" cy="92" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="66" cy="92" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><g stroke="currentColor"><path d="M58,62L58,35" stroke-width="1.6"/><path d="M55.12,39.27L58,34L60.88,39.27" stroke-width="1.6"/></g><circle cx="66" cy="46" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="66" cy="46" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="50" cy="38" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="50" cy="38" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><g stroke="#E0B400"><path d="M83,80L101,80" stroke-width="2"/><path d="M96.73,77.12L102,80L96.73,82.88" stroke-width="2"/></g><text x="58" y="116" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">open</text><text x="58" y="131" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">matter, energy</text><path d="M147.0,66H193.0V96H147.0Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M147.0,46V96H193.0V46" stroke-width="1.5"/><path d="M147,66L193,66" stroke-width="0.8"/><rect x="144" y="42" width="52" height="6" rx="2" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><circle cx="158" cy="82" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="158" cy="82" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="166" cy="76" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="166" cy="76" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="175" cy="84" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="175" cy="84" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="182" cy="77" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="182" cy="77" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="163" cy="90" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="163" cy="90" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="178" cy="92" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="178" cy="92" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><g stroke="#E0B400"><path d="M195,80L213,80" stroke-width="2"/><path d="M208.73,77.12L214,80L208.73,82.88" stroke-width="2"/></g><text x="170" y="116" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">closed</text><text x="170" y="131" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">energy only</text><rect x="251" y="38" width="62" height="62" rx="8" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><rect x="258" y="46" width="48" height="48" rx="5" fill="var(--surface, #fff)" stroke="none"/><rect x="258" y="46" width="48" height="48" rx="5"  stroke="currentColor" stroke-width="1.2"/><path d="M258,68H306V89A5,5 0 0 1 301,94H263A5,5 0 0 1 258,89Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><circle cx="270" cy="79" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="270" cy="79" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="278" cy="73" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="278" cy="73" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="287" cy="81" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="287" cy="81" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="294" cy="74" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="294" cy="74" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="275" cy="87" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="275" cy="87" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><circle cx="290" cy="89" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="290" cy="89" r="2.6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.5"/><text x="282" y="116" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">isolated</text><text x="282" y="131" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">nothing</text><text x="170" y="16" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">What may cross the wall?</text>
</svg>
<figcaption>Black arrow and dots: matter. Gold: energy.</figcaption>
</figure>

An **open** system exchanges matter and energy, a **closed** one energy only, an **isolated** one neither.

```ng-fill
id: walls-fill
title: Quick check: open, closed or isolated?
cols: System | Kind
row: tea in an open cup | [[open]]
row: gas in a sealed steel cylinder | [[closed]]
row: hot milk in a perfect flask | [[isolated]]
row: your own body | [[open: food, air, water, heat]]
row: a pressure cooker letting out steam | [[open]]
```

**In one breath:** First decide what is inside; then watch the wall.

## The state, not the story

Pressure, volume, temperature and amount describe the **state** of a gas. Fix a few and the others follow.

<figure class="fig" id="hill">
<svg viewBox="0 0 344 146" role="img" aria-label="A hill with two paths from A to B and one height" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,129.65L25,129.52L30,129.34L35,129.11L40,128.8L45,128.41L50,127.9L55,127.26L60,126.47L65,125.48L70,124.28L75,122.82L80,121.09L85,119.03L90,116.63L95,113.87L100,110.72L105,107.17L110,103.23L115,98.92L120,94.25L125,89.28L130,84.06L135,78.67L140,73.2L145,67.75L150,62.43L155,57.36L160,52.66L165,48.45L170,44.83L175,41.91L180,39.76L185,38.44L190,38L195,38.44L200,39.76L205,41.91L210,44.83L215,48.45L220,52.66L225,57.36L230,62.43L235,67.75L240,73.2L245,78.67L250,84.06L255,89.28L260,94.25L265,98.92L270,103.23L275,107.17L280,110.72L285,113.87L290,116.63L295,119.03L300,121.09L305,122.82L310,124.28L315,125.48L320,126.47L325,127.26L330,127.9L330,140L20,140Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor"/><path d="M50,127C90,122 118,96 142,69C160,50 172,42 188,38" stroke-width="2" stroke-dasharray="5 4"/><path d="M50,127C80,133 120,118 176,122C226,124 246,104 206,92C176,84 236,70 190,38" stroke-width="2" stroke-dasharray="1.5 5"/><circle cx="50" cy="127" r="5" fill="var(--surface, #fff)" stroke="none"/><circle cx="50" cy="127" r="5" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="190" cy="38" r="5" fill="var(--surface, #fff)" stroke="none"/><circle cx="190" cy="38" r="5" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><text x="50" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="190" y="26" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B</text><path d="M296,130L296,38" stroke-width="0.8" stroke-dasharray="3 3"/><g stroke="#E0B400"><path d="M300,130L300,40" stroke-width="2.2"/><path d="M297.12,44.27L300,39L302.88,44.27" stroke-width="2.2"/></g><path d="M196,38L306,38" stroke-width="0.8" stroke-dasharray="3 3"/><text x="308" y="82" font-size="11" text-anchor="start" fill="currentColor" stroke="none">same</text><text x="308" y="96" font-size="11" text-anchor="start" fill="currentColor" stroke="none">rise</text>
</svg>
<figcaption>Two paths, two lengths, one height. Height is a state function; the walk is not.</figcaption>
</figure>

A quantity that depends only on the state, not on how it was reached, is a [[state function|state-function]]: p, V, T, and soon U, H, S and G. Its change is always *final − initial*.

Heat and work belong to the **path**, like the length of the walk. A system never *has* heat or work.

```ng-explain
id: state-check
prompt: Water goes from 25 °C to 35 °C. One student warms it straight up; another cools it to 5 °C first. Compare ΔT and the heat supplied.
lines: 2
answer: ΔT is +10 °C for both: T is a state function. The heat supplied by the burner is larger for the second student: it depends on the path.
```

**In one breath:** State functions ask where you are, never how you came.

## Two ways in

All the energy inside a system, of every kind, is its [[internal energy|internal-energy]] U. We cannot know U itself; we can measure its **change**.

<figure class="fig" id="heatwork">
<svg viewBox="0 0 340 146" role="img" aria-label="Water warmed by turning paddles and by a flame, with the same rise of temperature" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44.0,56.8H116.0V100H44.0Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M44.0,40V100H116.0V40" stroke-width="1.5"/><path d="M44,56.8L116,56.8" stroke-width="0.8"/><path d="M80,24L80,74" stroke-width="1.8"/><path d="M64,68H96V82H64Z" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor"/><path d="M68,26A12,4 0 1 0 92,26" stroke-width="1.8" stroke="#E0B400"/><g stroke="#E0B400"><path d="M91,28L92.15,24.94" stroke-width="1.8"/><path d="M88.71,27.27L92.5,24L93.2,28.95" stroke-width="1.8"/></g><rect x="101.4" y="34" width="5.2" height="56" rx="2.6" fill="var(--surface, #fff)" stroke="none"/><rect x="101.4" y="34" width="5.2" height="56" rx="2.6"  stroke="currentColor" stroke-width="0.9"/><path d="M104,90L104,56.4" stroke-width="2.4" stroke="#E0B400"/><circle cx="104" cy="90" r="4.4" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><text x="80" y="120" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">work</text><text x="80" y="135" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">paddles turn</text><path d="M214.0,46.44H286.0V86H214.0Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M214.0,40V86H286.0V40" stroke-width="1.5"/><path d="M214,46.44L286,46.44" stroke-width="0.8"/><rect x="271.4" y="32" width="5.2" height="46" rx="2.6" fill="var(--surface, #fff)" stroke="none"/><rect x="271.4" y="32" width="5.2" height="46" rx="2.6"  stroke="currentColor" stroke-width="0.9"/><path d="M274,78L274,50.4" stroke-width="2.4" stroke="#E0B400"/><circle cx="274" cy="78" r="4.4" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><g transform="translate(236,110) scale(0.95)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><g transform="translate(252,110) scale(0.95)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><g transform="translate(268,110) scale(0.95)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><text x="250" y="124" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heat</text><text x="250" y="139" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a flame below</text><text x="165" y="62" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same ΔT</text><text x="165" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">same ΔU</text>
</svg>
<figcaption>After it is over, the water cannot tell you which it was.</figcaption>
</figure>

- **Heat, q:** because of a difference in temperature.
- **Work, w:** by a push, a turning paddle, a current.

<aside class="side-note"><b>Side note:</b> around 1845 James Joule warmed water with paddles turned by falling weights. The same work always gave the same rise, however it was done.</aside>

A wall that lets no heat through is **[[adiabatic]]**. Then ΔU = w.

```ng-fill
id: ways-fill
title: Quick check: heat or work?
cols: Energy crosses by | Heat or work
row: a pan on a flame | [[heat]]
row: an immersion rod’s current | [[work (electrical)]]
row: rubbing your hands | [[work]]
row: ice pack on a sprain | [[heat, out of the skin]]
```

**In one breath:** Heat and work are two doors to the same store.

## One rule for signs

<figure class="fig" id="signs">
<svg viewBox="0 0 340 118" role="img" aria-label="A box with heat and work going in as plus and out as minus" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="110" y="34" width="120" height="72" rx="8" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="170" y="66" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">system</text><text x="170" y="84" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">+ in   − out</text><g stroke="#E0B400"><path d="M40,52L105,52" stroke-width="2.6"/><path d="M98.98,48.16L106,52L98.98,55.84" stroke-width="2.6"/></g><text x="66" y="42" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">heat in, q +</text><g stroke="#E0B400"><path d="M106,90L41,90" stroke-width="2.6"/><path d="M47.02,93.84L40,90L47.02,86.16" stroke-width="2.6"/></g><text x="66" y="108" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">heat out, q −</text><g stroke="#E0B400"><path d="M300,52L235,52" stroke-width="2.6"/><path d="M241.02,55.84L234,52L241.02,48.16" stroke-width="2.6"/></g><text x="276" y="42" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">work on it, w +</text><g stroke="#E0B400"><path d="M234,90L299,90" stroke-width="2.6"/><path d="M292.98,86.16L300,90L292.98,93.84" stroke-width="2.6"/></g><text x="276" y="108" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">work by it, w −</text>
</svg>
<figcaption>Stand inside the system. What comes in is plus.</figcaption>
</figure>

Stand **inside the system**. In is plus, out is minus, for q and for w.

```ng-mnemonic
id: wallet
title: Sign of q and w
trick: The system is **your wallet**
meaning: Money in is plus, money out is minus, whoever hands it over.
prompt: How do you decide the sign of heat and work?
```

<aside class="side-note"><b>Side note:</b> physics books often take work done <i>by</i> the gas as plus and write ΔU = q − w. In chemistry w is work done <i>on</i> the system.</aside>

```ng-fill
id: sign-fill
title: Quick check: which signs?
cols: What happens | q | w
row: gas heated in a rigid can | [[plus]] | [[zero]]
row: gas squeezed in a cooled pump | [[minus]] | [[plus]]
row: hot gas pushes a piston, wall lets no heat through | [[zero]] | [[minus]]
```

**In one breath:** In is plus, out is minus.

## The first law

:::formula First law of thermodynamics
ΔU = q + w
:::

The [[first law|first-law-of-thermodynamics]] says energy is neither created nor destroyed. For an **isolated** system q = 0 and w = 0, so ΔU = 0: its energy is constant.

q and w may each change with the path. Their **sum** cannot.

```ng-fill
id: law-fill
title: Quick check: fill the energy account (J)
cols: q | w | ΔU
row: +300 | −120 | [[+180]]
row: −250 | +400 | [[+150]]
row: [[+90]] | −90 | 0
row: 0 | [[−75]] | −75
```

**In one breath:** What came in as heat plus what came in as work is what was gained.

## Pushing back the air

<figure class="fig" id="piston">
<svg viewBox="0 0 340 146" role="img" aria-label="A gas pushes a piston up by a length l against the external pressure" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,86H100V120H40Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><path d="M40,20V120H100V20" stroke-width="1.8"/><rect x="41" y="78" width="58" height="8" rx="1" class="uf" fill="currentColor" fill-opacity="0.55" stroke="currentColor" stroke-width="1.2"/><path d="M196,52H256V120H196Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.15" stroke="none"/><path d="M196,20V120H256V20" stroke-width="1.8"/><rect x="197" y="44" width="58" height="8" rx="1" class="uf" fill="currentColor" fill-opacity="0.55" stroke="currentColor" stroke-width="1.2"/><circle cx="50" cy="112" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="50" cy="112" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="64" cy="100" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="64" cy="100" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="78" cy="110" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="78" cy="110" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="90" cy="96" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="90" cy="96" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="56" cy="94" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="56" cy="94" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="86" cy="114" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="86" cy="114" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="206" cy="112" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="206" cy="112" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="220" cy="80" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="220" cy="80" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="234" cy="104" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="234" cy="104" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="246" cy="66" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="246" cy="66" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="210" cy="62" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="210" cy="62" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><circle cx="242" cy="90" r="2.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="242" cy="90" r="2.4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="0.5"/><g stroke="currentColor"><path d="M56,54L56,73" stroke-width="1.4"/><path d="M58.88,68.73L56,74L53.12,68.73" stroke-width="1.4"/></g><g stroke="currentColor"><path d="M70,54L70,73" stroke-width="1.4"/><path d="M72.88,68.73L70,74L67.12,68.73" stroke-width="1.4"/></g><g stroke="currentColor"><path d="M84,54L84,73" stroke-width="1.4"/><path d="M86.88,68.73L84,74L81.12,68.73" stroke-width="1.4"/></g><g stroke="currentColor"><path d="M212,20L212,39" stroke-width="1.4"/><path d="M214.88,34.73L212,40L209.12,34.73" stroke-width="1.4"/></g><g stroke="currentColor"><path d="M226,20L226,39" stroke-width="1.4"/><path d="M228.88,34.73L226,40L223.12,34.73" stroke-width="1.4"/></g><g stroke="currentColor"><path d="M240,20L240,39" stroke-width="1.4"/><path d="M242.88,34.73L240,40L237.12,34.73" stroke-width="1.4"/></g><text x="108" y="64" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">p</text><text x="115.5" y="67" font-size="9.5" text-anchor="start" fill="currentColor" stroke="none">ex</text><g stroke="#E0B400"><path d="M268,86L268,54" stroke-width="2.2"/><path d="M265.12,58.27L268,53L270.88,58.27" stroke-width="2.2"/></g><path d="M256,86L276,86" stroke-width="0.8" stroke-dasharray="3 3"/><text x="276" y="74" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">l</text><g stroke="currentColor"><path d="M120,96L179,96" stroke-width="1.6"/><path d="M174.73,93.12L180,96L174.73,98.88" stroke-width="1.6"/></g><text x="70" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">V initial</text><text x="226" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">V final</text><text x="292" y="110" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">area A</text>
</svg>
<figcaption>The gas lifts the piston by l against the outside pressure.</figcaption>
</figure>

A gas that expands must lift the piston or the air. Work is force × distance, force is p<sub>ex</sub> × A, and A × l is ΔV.

:::formula Work against a constant pressure
w = − p<sub>ex</sub> ΔV
:::

Expansion: ΔV plus, w minus. 1 L bar = 100 J, and 1 L atm = 101.3 J.

:::skeleton Worked example: 3 L to 8 L against 2 bar
**Given:** ΔV = 8 − 3 = 5 L, p<sub>ex</sub> = 2 bar

**Formula:** w = − p<sub>ex</sub> ΔV [1]

**Solution:** w = −2 × 5 = −10 L bar = **−1000 J** [1]
:::

```ng-explain
id: push-check
prompt: A balloon is blown up from 0 to 2 L against air at 1 bar. How much work is done on the air? And into empty space?
lines: 2
answer: 1 bar × 2 L = 2 L bar = 200 J. Into empty space the outside pressure is zero, so no work at all.
```

**In one breath:** Work of expansion is outside pressure times change in volume, with a minus.

## The most work a gas can do

Let the same gas expand in more and more steps, lowering the outside pressure each time.

<figure class="fig" id="steps">
<svg viewBox="0 0 340 148" role="img" aria-label="Three pressure volume plots of the same expansion in one step, three steps and reversibly" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="38.91" y="90.75" width="62.73" height="21.25" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><path d="M38.91,27.01L41,34.74L43.09,41.18L45.18,46.62L47.27,51.29L49.36,55.34L51.45,58.88L53.55,62.01L55.64,64.78L57.73,67.27L59.82,69.51L61.91,71.53L64,73.37L66.09,75.05L68.18,76.59L70.27,78L72.36,79.31L74.45,80.52L76.55,81.65L78.64,82.69L80.73,83.67L82.82,84.58L84.91,85.44L87,86.25L89.09,87L91.18,87.72L93.27,88.39L95.36,89.03L97.45,89.63L99.55,90.21L101.64,90.75" stroke-width="1.8"/><circle cx="38.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="38.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="101.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="101.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M18,20V112H110" stroke-width="1.2"/><text x="15" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="110" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><rect x="148.91" y="69.51" width="20.91" height="42.49" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><rect x="169.82" y="83.67" width="20.91" height="28.33" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><rect x="190.73" y="90.75" width="20.91" height="21.25" fill="#E0B400" fill-opacity=".55" stroke="#E0B400" stroke-width=".8"/><path d="M148.91,27.01L151,34.74L153.09,41.18L155.18,46.62L157.27,51.29L159.36,55.34L161.45,58.88L163.55,62.01L165.64,64.78L167.73,67.27L169.82,69.51L171.91,71.53L174,73.37L176.09,75.05L178.18,76.59L180.27,78L182.36,79.31L184.45,80.52L186.55,81.65L188.64,82.69L190.73,83.67L192.82,84.58L194.91,85.44L197,86.25L199.09,87L201.18,87.72L203.27,88.39L205.36,89.03L207.45,89.63L209.55,90.21L211.64,90.75" stroke-width="1.8"/><circle cx="148.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="148.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="211.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="211.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M128,20V112H220" stroke-width="1.2"/><text x="125" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="220" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><path d="M258.91,27.01L261,34.74L263.09,41.18L265.18,46.62L267.27,51.29L269.36,55.34L271.45,58.88L273.55,62.01L275.64,64.78L277.73,67.27L279.82,69.51L281.91,71.53L284,73.37L286.09,75.05L288.18,76.59L290.27,78L292.36,79.31L294.45,80.52L296.55,81.65L298.64,82.69L300.73,83.67L302.82,84.58L304.91,85.44L307,86.25L309.09,87L311.18,87.72L313.27,88.39L315.36,89.03L317.45,89.63L319.55,90.21L321.64,90.75L321.64,112L258.91,112Z" fill="#E0B400" fill-opacity=".55" stroke="none"/><path d="M258.91,27.01L261,34.74L263.09,41.18L265.18,46.62L267.27,51.29L269.36,55.34L271.45,58.88L273.55,62.01L275.64,64.78L277.73,67.27L279.82,69.51L281.91,71.53L284,73.37L286.09,75.05L288.18,76.59L290.27,78L292.36,79.31L294.45,80.52L296.55,81.65L298.64,82.69L300.73,83.67L302.82,84.58L304.91,85.44L307,86.25L309.09,87L311.18,87.72L313.27,88.39L315.36,89.03L317.45,89.63L319.55,90.21L321.64,90.75" stroke-width="1.8"/><circle cx="258.91" cy="27.01" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="258.91" cy="27.01" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><circle cx="321.64" cy="90.75" r="2.6" fill="var(--surface, #fff)" stroke="none"/><circle cx="321.64" cy="90.75" r="2.6" class="uf" fill="currentColor" fill-opacity="0.9" stroke="currentColor" stroke-width="1"/><path d="M238,20V112H330" stroke-width="1.2"/><text x="235" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">p</text><text x="330" y="125" font-size="11" text-anchor="end" fill="currentColor" stroke="none">V</text><text x="64" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one step</text><text x="174" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">three steps</text><text x="284" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">reversible</text><text x="60" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1.87 kJ</text><text x="170" y="140" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2.70 kJ</text><text x="280" y="140" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3.46 kJ</text>
</svg>
<figcaption>1 mol at 300 K, from 5 L to 20 L. The gold area is the work the gas does.</figcaption>
</figure>

More steps, more work. In the limit the outside pressure is only a hair below the inside one, and a tiny change could turn the process round: a [[reversible process|reversible-process]]. It gives the **greatest** work.

At constant temperature ([[isothermal]]) the strips add up to

:::formula Reversible isothermal work
$$w=-2.303\,nRT\log\frac{V_f}{V_i}$$
:::

The derivation is on the *Sheets* page.

```ng-numerical
id: rev-work
title: Reversible work with fresh numbers
question: {{n}} mol of an ideal gas expands reversibly at {{T}} K to {{r}} times its volume. How much work is done on the gas, with sign? (R = 8.314 J K⁻¹ mol⁻¹)
var: n | 2 | 5 | 0.5
var: T | 290 | 350 | 10
var: r | 2 | 10 | 1
answer: -2.303*n*8.314*T*log(r)/1000
unit: kJ
dp: 2
tol: 2
step: log({{r}}) = {{log(r):4}}
step: w = −2.303 × {{n}} × 8.314 × {{T}} × {{log(r):4}} J
step: w = **{{-2.303*n*8.314*T*log(r)/1000:2}} kJ**. Minus: the gas does the work.
```

**In one breath:** The slower and gentler the push, the more work you get.

## Four special journeys

For an ideal gas U depends on temperature alone. That settles most cases at once.

```ng-fill
id: journey-fill
title: Quick check: first law, four times
cols: Process | What is zero | So
row: isothermal, ideal gas | [[ΔU]] | [[q = −w]]
row: adiabatic | [[q]] | [[ΔU = w]]
row: constant volume | [[w]] | [[ΔU = q]]
row: free expansion, isothermal | [[p outside, so w; also ΔU]] | [[q = 0]]
```

**Free expansion** is expansion into a vacuum. Nothing pushes back, so no work is done.

:::tip Isothermal is not “no heat”
In an isothermal expansion heat flows **in** all the time and pays for the work. “No heat” is adiabatic, and then the gas cools.
:::

**In one breath:** Ask first: what is zero here?

## Why we need enthalpy

Most reactions run in open vessels, at constant **pressure**, and part of the heat goes into pushing the air. So define [[enthalpy]]:

:::formula Enthalpy
H = U + pV

At constant pressure: ΔH = ΔU + pΔV = q<sub>p</sub>
:::

So **ΔH is simply the heat taken in at constant pressure**, and ΔU is the heat taken in at constant volume, q<sub>V</sub>. H is a state function too.

<figure class="fig" id="exo">
<svg viewBox="0 0 340 156" role="img" aria-label="Enthalpy diagrams of an exothermic and an endothermic reaction" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M18,24V132H158" stroke-width="1.2"/><text x="14" y="30" font-size="11" text-anchor="end" fill="currentColor" stroke="none">H</text><path d="M30,44L80,44" stroke-width="2.4"/><path d="M96,98L150,98" stroke-width="2.4"/><text x="55" y="37" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">N₂, 3 H₂</text><text x="123" y="113" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2 NH₃</text><path d="M80,44L122,44" stroke-width="0.8" stroke-dasharray="3 3"/><g stroke="#E0B400"><path d="M88,44L88,96" stroke-width="2.8"/><path d="M91.36,90.86L88,97L84.64,90.86" stroke-width="2.8"/></g><text x="88" y="148" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH = −92 kJ</text><text x="88" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">exothermic</text><path d="M188,24V132H328" stroke-width="1.2"/><text x="184" y="30" font-size="11" text-anchor="end" fill="currentColor" stroke="none">H</text><path d="M200,104L250,104" stroke-width="2.4"/><path d="M266,50L320,50" stroke-width="2.4"/><text x="225" y="119" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2 NH₃</text><text x="293" y="43" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">N₂, 3 H₂</text><path d="M250,104L292,104" stroke-width="0.8" stroke-dasharray="3 3"/><g stroke="#E0B400"><path d="M258,104L258,52" stroke-width="2.8"/><path d="M254.64,57.14L258,51L261.36,57.14" stroke-width="2.8"/></g><text x="258" y="148" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH = +92 kJ</text><text x="258" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">endothermic</text>
</svg>
<figcaption>The same step down or up: turn the reaction round and only the sign changes.</figcaption>
</figure>

**[[Exothermic|exothermic]]:** ΔH negative, heat goes out. **[[Endothermic|endothermic]]:** ΔH positive, heat comes in.

```ng-video
id: vid-enthalpy
title: Enthalpy | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=esj6CZvVwtg
channel: Khan Academy India - English
note: Then write from memory why q at constant pressure equals ΔH.
```

```ng-explain
id: h-check
prompt: A reaction in an open flask makes the flask cold. Give the sign of ΔH, and say where the heat comes from.
lines: 2
answer: Positive. The mixture takes heat from the flask, the air and your hand.
```

**In one breath:** ΔH is the heat at constant pressure, the one you feel.

## Count the gas

Solids and liquids hardly change their volume, so there ΔH ≈ ΔU. Gases do. With pV = nRT, at constant p and T,

:::formula Enthalpy and internal energy
ΔH = ΔU + Δn<sub>g</sub>RT

Δn<sub>g</sub> = moles of **gas** in products − moles of **gas** in reactants
:::

:::skeleton Worked example: burning ethene
C₂H₄ (g) + 3 O₂ (g) → 2 CO₂ (g) + 2 H₂O (l), ΔU = −1406 kJ mol⁻¹ at 298 K. Find ΔH.

**Δn<sub>g</sub>** = 2 − (1 + 3) = −2 [1]

**RT** = 8.314 × 298 = 2478 J = 2.478 kJ mol⁻¹

**ΔH** = −1406 + (−2)(2.478) [1]

= **−1411 kJ mol⁻¹** [1]
:::

```ng-numerical
id: dng
title: From ΔH to ΔU
question: C₃H₈ (g) + 5 O₂ (g) → 3 CO₂ (g) + 4 H₂O (l). At {{T}} K, {{n}} mol of propane gives out {{H}} kJ at constant pressure. Find ΔU for this amount. (R = 8.314 J K⁻¹ mol⁻¹)
var: T | 290 | 310 | 2
var: n | 2 | 6 | 1
let: H = 2220*n
let: d = -3*n
answer: -H + 3*n*8.314*T/1000
unit: kJ
dp: 1
tol: 0.1
step: Gas: 3 − (1 + 5) = −3 for one mole, so Δn = {{d}}.
step: ΔnRT = {{d}} × 8.314 × {{T}} J = {{d*8.314*T/1000:1}} kJ
step: ΔU = ΔH − ΔnRT = −{{H}} − ({{d*8.314*T/1000:1}}) = **{{-H+3*n*8.314*T/1000:1}} kJ**
```

:::tip Only the gases
Water at 298 K is a **liquid**: it does not count in Δn<sub>g</sub>. And turn RT into kJ.
:::

**In one breath:** ΔH and ΔU differ by the gas that is made or lost.

## How much, or how strong?

Halve a glass of warm water. Mass, volume, U and H are halved: **[[extensive|extensive-property]]**. Temperature, density and pressure stay: **[[intensive|intensive-property]]**. One extensive property divided by another is intensive: mass ÷ volume = density.

```ng-fill
id: ext-fill
title: Quick check: extensive or intensive?
cols: Property | Kind
row: heat capacity of a pan | [[extensive]]
row: specific heat of iron | [[intensive]]
row: enthalpy | [[extensive]]
row: molar enthalpy | [[intensive]]
row: boiling point | [[intensive]]
```

**In one breath:** Extensive adds up; intensive does not.

## Heat for one degree

The [[heat capacity|heat-capacity]] C is the heat that raises a body by one kelvin. For one gram it is the **specific** heat c, for one mole the **molar** heat capacity C<sub>m</sub>.

:::formula Heat and rise of temperature
q = C ΔT = m c ΔT = n C<sub>m</sub> ΔT
:::

<aside class="side-note"><b>Side note:</b> water needs 4.18 J for each gram and kelvin, about ten times as much as copper. Your body is mostly water, which helps to keep it near 37 °C.</aside>

A gas warmed at constant pressure also does work, so **C<sub>p</sub> is larger than C<sub>V</sub>**. For one mole of an ideal gas:

:::formula Two heat capacities of a gas
C<sub>p</sub> − C<sub>V</sub> = R
:::

```ng-numerical
id: warm-copper
title: Warming a copper pan
question: How much heat warms {{m}} g of copper from {{a}} °C to {{b}} °C? (Cm = 24.5 J K⁻¹ mol⁻¹, Cu = 63.5 g mol⁻¹)
var: m | 200 | 900 | 50
var: a | 20 | 30 | 1
var: b | 60 | 100 | 5
answer: m/63.5*24.5*(b-a)/1000
unit: kJ
dp: 2
tol: 2
step: n = {{m}} ÷ 63.5 = {{m/63.5:2}} mol
step: q = n × 24.5 × {{b-a}} = **{{m/63.5*24.5*(b-a)/1000:2}} kJ**
```

**In one breath:** Big heat capacity, small rise.

## The bomb: heat at constant volume

How do you catch the energy of a biscuit? Burn it under water.

```ng-figure
id: bomb
title: Bomb calorimeter
svg:
<svg viewBox="36 12 180 176" role="img" aria-label="Cut-away bomb calorimeter" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="50" y="30" width="150" height="150" rx="8" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor" stroke-width="1.2"/><path d="M58,62H192V172H58Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.16" stroke="none"/><path d="M58,62L192,62" stroke-width="0.8"/><rect x="92" y="86" width="66" height="72" rx="10" fill="var(--surface, #fff)" stroke="none"/><rect x="92" y="86" width="66" height="72" rx="10" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><rect x="99" y="93" width="52" height="58" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="99" y="93" width="52" height="58" rx="6"  stroke="currentColor" stroke-width="1.2"/><rect x="88" y="78" width="74" height="10" rx="3" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><path d="M112,40L112,128" stroke-width="1.4"/><path d="M138,40L138,128" stroke-width="1.4"/><path d="M112,128C118,120 122,136 126,128C130,120 134,136 138,128" stroke-width="1.4"/><path d="M116,134H134L131,141H119Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor"/><g transform="translate(125,131) scale(0.6)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><path d="M174,24L174,120" stroke-width="2"/><path d="M167,120H181M167,126H181M174,120V126" stroke-width="2"/><rect x="71.4" y="30" width="5.2" height="100" rx="2.6" fill="var(--surface, #fff)" stroke="none"/><rect x="71.4" y="30" width="5.2" height="100" rx="2.6"  stroke="currentColor" stroke-width="0.9"/><path d="M74,130L74,75" stroke-width="2.4" stroke="#E0B400"/><circle cx="74" cy="130" r="4.4" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/>
</svg>
caption: The sample burns in oxygen inside a closed steel vessel; the water around it warms up.
part: 48, 100 | Thermometer | Reads the small rise of temperature.
part: 188, 28 | Stirrer | Keeps the water at one temperature.
part: 102, 70 | Tight lid | The volume cannot change, so no work is done.
part: 125, 106 | Oxygen under pressure | Enough to burn the sample completely.
part: 125, 149 | Sample in a dish | Lit by a hot wire.
part: 164, 128 | Steel bomb | Passes the heat on to the water.
part: 182, 164 | Water bath | Takes up the heat.
```

The volume is fixed, so w = 0 and the heat is **ΔU**. The [[bomb calorimeter|bomb-calorimeter]] gains what the reaction loses:

:::formula Bomb calorimeter
ΔU = q<sub>V</sub> = − C<sub>cal</sub> ΔT, for the amount burnt
:::

```ng-draw
id: draw-bomb
title: Bomb calorimeter, labelled
svg:
<svg viewBox="0 0 300 188" role="img" aria-label="Bomb calorimeter with labels" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="50" y="30" width="150" height="150" rx="8" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor" stroke-width="1.2"/><path d="M58,62H192V172H58Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.16" stroke="none"/><path d="M58,62L192,62" stroke-width="0.8"/><rect x="92" y="86" width="66" height="72" rx="10" fill="var(--surface, #fff)" stroke="none"/><rect x="92" y="86" width="66" height="72" rx="10" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><rect x="99" y="93" width="52" height="58" rx="6" fill="var(--surface, #fff)" stroke="none"/><rect x="99" y="93" width="52" height="58" rx="6"  stroke="currentColor" stroke-width="1.2"/><rect x="88" y="78" width="74" height="10" rx="3" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><path d="M112,40L112,128" stroke-width="1.4"/><path d="M138,40L138,128" stroke-width="1.4"/><path d="M112,128C118,120 122,136 126,128C130,120 134,136 138,128" stroke-width="1.4"/><path d="M116,134H134L131,141H119Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor"/><g transform="translate(125,131) scale(0.6)"><path d="M0,-22C9,-11 9,0 0,0C-9,0 -9,-11 0,-22Z" fill="#E0B400" stroke="none"/></g><path d="M174,24L174,120" stroke-width="2"/><path d="M167,120H181M167,126H181M174,120V126" stroke-width="2"/><rect x="71.4" y="30" width="5.2" height="100" rx="2.6" fill="var(--surface, #fff)" stroke="none"/><rect x="71.4" y="30" width="5.2" height="100" rx="2.6"  stroke="currentColor" stroke-width="0.9"/><path d="M74,130L74,75" stroke-width="2.4" stroke="#E0B400"/><circle cx="74" cy="130" r="4.4" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><path d="M177,40L210,38.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="42" font-size="11" text-anchor="start" fill="currentColor" stroke="none">stirrer</text><path d="M165,83L210,62.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="66" font-size="11" text-anchor="start" fill="currentColor" stroke="none">lid, tight</text><path d="M153,100L210,86.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="90" font-size="11" text-anchor="start" fill="currentColor" stroke="none">oxygen</text><path d="M137,137L210,110.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="114" font-size="11" text-anchor="start" fill="currentColor" stroke="none">sample</text><path d="M157,146L210,134.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="138" font-size="11" text-anchor="start" fill="currentColor" stroke="none">steel bomb</text><path d="M189,164L210,158.5" stroke-width="0.8" stroke-dasharray="2 2"/><text x="214" y="162" font-size="11" text-anchor="start" fill="currentColor" stroke="none">water</text><text x="66" y="22" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">thermometer</text>
</svg>
time: 5
```

```ng-numerical
id: bomb-num
title: From a small rise to one mole
question: {{m}} g of a solid fuel (molar mass {{M}} g mol⁻¹) burns in a bomb calorimeter of heat capacity {{C}} kJ K⁻¹. The temperature rises by {{dT}} K. Find ΔU of combustion.
var: m | 0.5 | 1.5 | 0.1
var: M | 80 | 180 | 10
var: C | 8 | 12 | 0.5
var: dT | 1.2 | 3 | 0.1
answer: -C*dT/m*M
unit: kJ mol⁻¹
dp: 0
tol: 2
step: Heat for {{m}} g: {{C}} × {{dT}} = {{C*dT:2}} kJ
step: For {{M}} g: {{C*dT:2}} ÷ {{m}} × {{M}} = {{C*dT/m*M:0}} kJ
step: Given out, so ΔU = **−{{C*dT/m*M:0}} kJ mol⁻¹**
```

```ng-video
id: vid-bomb
title: Constant-volume calorimetry | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=1c5Na58EhHs
channel: Khan Academy India - English
note: Pause before the answer and finish the sum on paper.
```

<aside class="side-note"><b>Side note:</b> In the book’s Problem 5.6 one gram of graphite gives 20.7 kJ, so 248 kJ for a mole. Real graphite gives 32.8 kJ per gram, 393.5 kJ per mole. The method is right; the reading was invented.</aside>

**In one breath:** Fixed volume, no work: the water’s warming is ΔU.

## The cup: heat at constant pressure

```ng-figure
id: cup
title: A calorimeter for constant pressure
svg:
<svg viewBox="20 8 180 160" role="img" aria-label="Cut-away foam cup calorimeter" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,52L70,160H150L160,52Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor"/><path d="M70,58L78,152H142L150,58Z" stroke-width="1.2" fill="var(--surface, #fff)"/><path d="M73,88L78,152H142L147,88Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M73,88L147,88" stroke-width="0.8"/><rect x="54" y="42" width="112" height="10" rx="3" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><rect x="91.4" y="18" width="5.2" height="120" rx="2.6" fill="var(--surface, #fff)" stroke="none"/><rect x="91.4" y="18" width="5.2" height="120" rx="2.6"  stroke="currentColor" stroke-width="0.9"/><path d="M94,138L94,78" stroke-width="2.4" stroke="#E0B400"/><circle cx="94" cy="138" r="4.4" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><path d="M128,22L128,140" stroke-width="1.6"/><path d="M120,140H136" stroke-width="2.4"/>
</svg>
caption: Two liquids react in a foam cup. The lid is not tight, so the pressure stays that of the air.
part: 78, 24 | Thermometer | Start, then the highest reading.
part: 142, 28 | Stirrer | Mixes the liquids.
part: 176, 47 | Loose lid | Air pressure inside and outside.
part: 111, 112 | Reacting solution | It takes up the heat.
part: 164, 128 | Foam walls | Let hardly any heat out.
```

A [[calorimeter]] open to the air gives q<sub>p</sub>, which is **ΔH**. For watery solutions take 1 g mL⁻¹ and 4.18 J g⁻¹ K⁻¹.

```ng-numerical
id: cup-num
title: Acid and base in a cup
question: 100 mL of 1.0 mol L⁻¹ HCl and 100 mL of 1.0 mol L⁻¹ NaOH are mixed. The temperature rises by {{dT}} K. Find ΔH for one mole of water formed. (4.18 J g⁻¹ K⁻¹)
var: dT | 6.0 | 6.9 | 0.1
answer: -200*4.18*dT/100
unit: kJ mol⁻¹
dp: 1
tol: 2
step: q = 200 × 4.18 × {{dT}} = {{200*4.18*dT:0}} J
step: Water formed: 0.10 mol
step: ΔH = −{{200*4.18*dT/1000:2}} ÷ 0.10 = **{{-200*4.18*dT/100:1}} kJ mol⁻¹**
```

**In one breath:** Bomb gives ΔU, cup gives ΔH.

## What the number belongs to

A balanced equation with states and its Δ<sub>r</sub>H is a **thermochemical equation**. The value belongs to the equation as written:

½ N₂ (g) + 3/2 H₂ (g) → NH₃ (g), Δ<sub>r</sub>H° = −46.1 kJ mol⁻¹

- **Double** the equation: double the value, −92.2.
- **Reverse** it: change the sign, +46.1.
- **Change a state:** another value.

The little circle (the book prints ⊖) means **[[standard state|standard-state]]**: each substance pure, at 1 bar, at the stated temperature, usually 298 K.

```ng-fill
id: eq-fill
title: Quick check: H₂ + ½ O₂ → H₂O (l) gives −286 kJ
cols: Equation | ΔH (kJ)
row: 2 H₂ + O₂ → 2 H₂O (l) | [[−572]]
row: H₂O (l) → H₂ + ½ O₂ | [[+286]]
row: H₂ + ½ O₂ → H₂O (g) | [[−242]]
```

**In one breath:** No equation, no value; new equation, new value.

## Heat that hides

<figure class="fig" id="stairs">
<svg viewBox="0 0 340 162" role="img" aria-label="Heating one mole of ice: 6 kJ to melt, 7.5 to warm, 40.8 to boil" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,26V140H334" stroke-width="1.2"/><text x="38" y="136" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="38" y="49.04" font-size="11" text-anchor="end" fill="currentColor" stroke="none">100</text><text x="38" y="20" font-size="11" text-anchor="end" fill="currentColor" stroke="none">°C</text><text x="330" y="155" font-size="11" text-anchor="end" fill="currentColor" stroke="none">heat (kJ for 1 mol)</text><path d="M44,45.04L110.32,45.04" stroke-width="0.7" stroke-dasharray="3 3"/><path d="M44,132L73.47,132" stroke-width="3.4" stroke="#E0B400"/><path d="M73.47,132L110.32,45.04" stroke-width="2"/><path d="M110.32,45.04L310.74,45.04" stroke-width="3.4" stroke="#E0B400"/><text x="47" y="124" font-size="11" text-anchor="start" fill="currentColor" stroke="none">melts</text><text x="101.14" y="92.52" font-size="11" text-anchor="start" fill="currentColor" stroke="none">warms, 7.5</text><text x="211.02" y="36.04" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">boils: 40.8</text><text x="81.47" y="133" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">6.0</text><text x="211.02" y="65.04" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">five times as much as warming</text><text x="211.02" y="80.04" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">from 0 to 100 °C</text>
</svg>
<figcaption>One mole (18 g) of water. On the gold parts heat goes in and the temperature stays.</figcaption>
</figure>

While ice melts or water boils, the heat pulls molecules apart and the temperature stands still.

- **Fusion** (melting): Δ<sub>fus</sub>H° = 6.00 kJ mol⁻¹ for ice
- **Vaporisation:** Δ<sub>vap</sub>H° = 40.79 kJ mol⁻¹ for water at 100 °C
- **[[Sublimation|sublimation]]:** solid straight to gas; for dry ice 25.2 kJ mol⁻¹

All three are positive. Freezing and condensing give the same heat **out**. Stronger forces between molecules, bigger value: water needs more than acetone.

```ng-numerical
id: sweat
title: Cooling by sweat
question: {{m}} g of sweat evaporates from the skin. How much heat does it take with it? (ΔvapH = 43.5 kJ mol⁻¹ near skin temperature, treat sweat as water)
var: m | 100 | 900 | 50
answer: m/18*43.5
unit: kJ
dp: 0
tol: 2
step: n = {{m}} ÷ 18 = {{m/18:1}} mol
step: q = {{m/18:1}} × 43.5 = **{{m/18*43.5:0}} kJ**
```

<aside class="side-note"><b>Burnt by steam or hot water?</b> Hold the skin under cool running tap water for 20 minutes, take off rings, use no ice and no toothpaste. Large or deep burns, or burns of the face, need a hospital.</aside>

**In one breath:** At a change of state heat goes in, temperature stays.

## Measured from the elements

H itself cannot be measured, only differences. So chemists agree on a ground floor: **every element in its most stable form at 298 K and 1 bar has Δ<sub>f</sub>H° = 0**. That form is its reference state: H₂ gas, O₂ gas, graphite, rhombic sulphur.

<figure class="fig" id="zero">
<svg viewBox="0 0 344 190" role="img" aria-label="Enthalpies of formation measured from a zero line of the elements" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,70L334,70" stroke-width="1.6"/><text x="334" y="63" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">elements: 0</text><g stroke="#E0B400"><path d="M56,70L56,22.06" stroke-width="2.2"/><path d="M53.12,26.33L56,21.06L58.88,26.33" stroke-width="2.2"/></g><path d="M39,20.06L73,20.06" stroke-width="2.4"/><text x="80" y="21.06" font-size="11" text-anchor="start" fill="currentColor" stroke="none">C₂H₂, +227</text><g stroke="#E0B400"><path d="M114,70L114,84.5" stroke-width="2.2"/><path d="M116.88,80.23L114,85.5L111.12,80.23" stroke-width="2.2"/></g><path d="M97,86.5L131,86.5" stroke-width="2.4"/><text x="114" y="100.5" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">CH₄</text><text x="114" y="114.5" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−75</text><g stroke="#E0B400"><path d="M172,70L172,92.42" stroke-width="2.2"/><path d="M174.88,88.15L172,93.42L169.12,88.15" stroke-width="2.2"/></g><path d="M155,94.42L189,94.42" stroke-width="2.4"/><text x="172" y="108.42" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">CO</text><text x="172" y="122.42" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−111</text><g stroke="#E0B400"><path d="M230,70L230,130.92" stroke-width="2.2"/><path d="M232.88,126.65L230,131.92L227.12,126.65" stroke-width="2.2"/></g><path d="M213,132.92L247,132.92" stroke-width="2.4"/><text x="230" y="146.92" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H₂O (l)</text><text x="230" y="160.92" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−286</text><g stroke="#E0B400"><path d="M288,70L288,154.68" stroke-width="2.2"/><path d="M290.88,150.41L288,155.68L285.12,150.41" stroke-width="2.2"/></g><path d="M271,156.68L305,156.68" stroke-width="2.4"/><text x="288" y="170.68" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">CO₂</text><text x="288" y="184.68" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−394</text>
</svg>
<figcaption>kJ mol⁻¹, to scale. Below the line: heat was given out when the compound formed.</figcaption>
</figure>

The standard [[enthalpy of formation|enthalpy-of-formation]] is the enthalpy change when **one mole** of a compound forms from its **elements in their reference states**.

```ng-fill
id: form-fill
title: Quick check: is ΔH here an enthalpy of formation?
cols: Equation | Yes or no
row: C (graphite) + 2 H₂ → CH₄ | [[yes]]
row: H₂ + Br₂ (l) → 2 HBr | [[no: two moles]]
row: CaO + CO₂ → CaCO₃ | [[no: from compounds]]
row: C (diamond) + O₂ → CO₂ | [[no: not graphite]]
row: ½ N₂ + ½ O₂ → NO | [[yes]]
```

<aside class="side-note"><b>Side note:</b> the reprint gives −178.3 kJ mol⁻¹ for H₂ + Br₂ → 2 HBr. That number slipped in from the line above it. Twice −36.4 is −72.8 kJ mol⁻¹.</aside>

**In one breath:** One mole, from the elements, each in its usual form.

## Products minus reactants

With one ground floor for everything, any reaction is a difference of heights:

:::formula Reaction enthalpy from formation
Δ<sub>r</sub>H° = Σ Δ<sub>f</sub>H° (products) − Σ Δ<sub>f</sub>H° (reactants)

Multiply each value by its coefficient.
:::

:::skeleton Worked example: ammonia burns to nitric oxide
4 NH₃ (g) + 5 O₂ (g) → 4 NO (g) + 6 H₂O (g)

**Given** (kJ mol⁻¹): NH₃ −46.1, NO +90.3, H₂O (g) −241.8

**Products:** 4(90.3) + 6(−241.8) = −1089.6 [1]

**Reactants:** 4(−46.1) + 0 = −184.4 [1]

**Δ<sub>r</sub>H°** = −1089.6 − (−184.4) = **−905.2 kJ mol⁻¹** [1]
:::

```ng-explain
id: pmr-check
prompt: CaCO₃ → CaO + CO₂. Values of formation: −1206.9, −635.1, −393.5 kJ mol⁻¹. Find ΔH and say what a kiln must do.
lines: 3
answer: (−635.1 − 393.5) − (−1206.9) = +178.3 kJ mol⁻¹. Endothermic: the kiln must supply heat all the time.
```

**In one breath:** Products minus reactants, each times its coefficient.

## Two roads, one height

Carbon never burns to carbon **monoxide** alone: some CO₂ always forms. Yet the enthalpy is known.

<figure class="fig" id="hess">
<svg viewBox="0 0 320 162" role="img" aria-label="Carbon to carbon dioxide directly or by way of carbon monoxide" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,20L150,20" stroke-width="2"/><text x="83" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C + O₂</text><path d="M150,53.15L300,53.15" stroke-width="2"/><text x="240" y="47.15" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">CO + ½ O₂</text><path d="M16,138.05L300,138.05" stroke-width="2"/><text x="158" y="154.05" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">CO₂</text><g stroke="#E0B400"><path d="M50,21L50,135.05" stroke-width="2.6"/><path d="M53.84,129.03L50,136.05L46.16,129.03" stroke-width="2.6"/></g><text x="58" y="83.03" font-size="12" text-anchor="start" fill="currentColor" stroke="none">−393.5</text><g stroke="currentColor"><path d="M140,21L165.35,50.39" stroke-width="2.2"/><path d="M164.74,45.28L166,51.15L160.38,49.04" stroke-width="2.2"/></g><text x="158" y="32" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">−110.5: ?</text><g stroke="#E0B400"><path d="M220,54.15L220,135.05" stroke-width="2.6"/><path d="M223.84,129.03L220,136.05L216.16,129.03" stroke-width="2.6"/></g><text x="228" y="99.6" font-size="12" text-anchor="start" fill="currentColor" stroke="none">−283.0</text>
</svg>
<figcaption>To scale, kJ mol⁻¹. Two gold arrows can be measured; the third follows.</figcaption>
</figure>

−393.5 = x + (−283.0), so x = **−110.5 kJ mol⁻¹**.

:::formula Hess’s law
Δ<sub>r</sub>H = Δ<sub>r</sub>H₁ + Δ<sub>r</sub>H₂ + Δ<sub>r</sub>H₃ + …

The enthalpy change is the same in one step or in many.
:::

[[Hess’s law|hess-law]] (1840) is simply the hill again: H is a state function.

```ng-explain
id: hess-check
prompt: Why would Hess’s law fail if H depended on the path? Think of going up one road and down the other.
lines: 2
answer: Going round once, you would come back to the start with energy left over: energy from nothing. The first law forbids it.
```

**In one breath:** Start and finish decide; the road does not.

## Adding equations

Treat equations like algebra: multiply, reverse, add, cancel. Do the same to each ΔH.

:::skeleton Worked example: enthalpy of formation of ethyne
**Wanted:** 2 C + H₂ → C₂H₂

**Given** (kJ mol⁻¹): (1) C + O₂ → CO₂, −393.5 · (2) H₂ + ½ O₂ → H₂O, −285.8 · (3) C₂H₂ + 5/2 O₂ → 2 CO₂ + H₂O, −1300

**Plan:** 2 × (1) + (2) − (3) [1]

2(−393.5) + (−285.8) + 1300 [1]

Δ<sub>f</sub>H° = **+227 kJ mol⁻¹** [1]
:::

```ng-mnemonic
id: hess-trick
title: Adding equations the safe way
trick: **W**rite, **M**atch, **F**lip, **A**dd: **W**hy **M**ake **F**alse **A**nswers?
meaning: **Write** what is wanted, **match** the coefficients, **flip** (and change the sign) what stands on the wrong side, **add** and cancel.
prompt: Which four steps combine equations by Hess’s law?
```

```ng-fill
id: add-fill
title: Quick check: given A → B, −50 and C → B, +20
cols: Wanted | ΔH
row: B → C | [[−20]]
row: A → C | [[−70]]
row: 2 C → 2 A | [[+140]]
```

```ng-video
id: vid-hess
title: Hess's law and reaction enthalpy change | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=C2qEbAeuCDw
channel: Khan Academy India - English
note: Then find the enthalpy of formation of ethyne again without looking.
```

**In one breath:** What you do to the equation, do to its ΔH.

## Burning, in a flame and in a cell

The [[enthalpy of combustion|enthalpy-of-combustion]] Δ<sub>c</sub>H° is for **one mole** burnt completely in oxygen, all in standard states. It is always negative.

C₆H₁₂O₆ (s) + 6 O₂ → 6 CO₂ + 6 H₂O (l), Δ<sub>c</sub>H° = −2802 kJ mol⁻¹

That is 15.6 kJ for each gram of glucose. Your cells reach the same CO₂ and water in many small steps, at 37 °C. By Hess’s law the **total** is the same, so a bomb calorimeter can speak for a biscuit.

```ng-fill
id: fuel-fill
title: Quick check: which fuel gives most for each gram?
cols: Fuel (kJ mol⁻¹) | kJ for 1 g
row: hydrogen, 286 | [[143]]
row: methane, 890 | [[55.6]]
row: ethanol, 1367 | [[29.7]]
row: glucose, 2802 | [[15.6]]
```

<aside class="side-note"><b>Side note:</b> for butane the book gives 2658 kJ mol⁻¹ with liquid water. The usual value is 2878; 2658 fits when the water leaves as steam (5 × 44 = 220 less). In an exam use the value printed in the question.</aside>

**In one breath:** Flame or cell, the total is the same.

## Taking molecules apart

The [[enthalpy of atomisation|enthalpy-of-atomisation]] turns one mole of a substance completely into gaseous atoms: CH₄ → C + 4 H costs 1665 kJ mol⁻¹. For a metal such as sodium it equals the enthalpy of sublimation.

For H₂ it is the [[bond enthalpy|bond-enthalpy]] of H–H, 435 kJ mol⁻¹. In CH₄ the four bonds do **not** break at the same price: 427, 439, 452, 347. So we use the **mean**: 1665 ÷ 4 = 416 kJ mol⁻¹.

```ng-explain
id: mean-check
prompt: H₂O (g) → 2 H + O costs 927 kJ mol⁻¹. The first O–H costs 502. Find the second, and the mean bond enthalpy.
lines: 2
answer: Second: 927 − 502 = 425. Mean: 927 ÷ 2 = 463.5 kJ mol⁻¹.
```

**In one breath:** First bond, second bond, mean bond: three different numbers.

## Broken minus made

In a reaction of gases old bonds break (pay) and new ones form (get back).

<figure class="fig" id="bonds">
<svg viewBox="0 0 320 162" role="img" aria-label="Bars of bonds broken, 657, and bonds made, 761" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="40" y="79.97" width="64" height="60.03" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="40" y="79.97" width="64" height="60.03" rx="0" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="72" y="113.98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">C–H 414</text><rect x="40" y="44.73" width="64" height="35.23" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="40" y="44.73" width="64" height="35.23" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1.2"/><text x="72" y="66.35" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Cl–Cl 243</text><rect x="150" y="92.15" width="64" height="47.85" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="150" y="92.15" width="64" height="47.85" rx="0" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="182" y="120.08" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">C–Cl 330</text><rect x="150" y="29.66" width="64" height="62.49" rx="0" fill="var(--surface, #fff)" stroke="none"/><rect x="150" y="29.66" width="64" height="62.49" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1.2"/><text x="182" y="64.9" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">H–Cl 431</text><path d="M20,140L300,140" stroke-width="1.4"/><text x="72" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">broken: pay</text><text x="182" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">made: get back</text><text x="72" y="38.73" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">657</text><text x="182" y="23.66" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">761</text><path d="M104,44.73L240,44.73" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M214,29.66L240,29.66" stroke-width="0.8" stroke-dasharray="3 3"/><g stroke="#E0B400"><path d="M236,44.73L236,31.16" stroke-width="2.6"/><path d="M233.12,35.42L236,30.16L238.88,35.42" stroke-width="2.6"/></g><text x="246" y="38.2" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−104</text><text x="246" y="53.2" font-size="11" text-anchor="start" fill="currentColor" stroke="none">given out</text>
</svg>
<figcaption>CH₄ + Cl₂ → CH₃Cl + HCl, kJ mol⁻¹. More comes back than was paid.</figcaption>
</figure>

:::formula Reaction enthalpy from bonds
Δ<sub>r</sub>H = Σ bond enthalpies **broken** (reactants) − Σ bond enthalpies **made** (products)
:::

657 − 761 = **−104 kJ mol⁻¹**. An estimate, with mean values, for **gases** only.

```ng-fill
id: bond-fill
title: Quick check: H₂ + Br₂ (g) → 2 HBr (436, 192, 368 kJ mol⁻¹)
cols: Step | Value
row: broken | [[436 + 192 = 628]]
row: made | [[2 × 368 = 736]]
row: ΔH | [[−108]]
```

:::tip The order is turned round
Formation: **products − reactants**. Bonds: **reactants − products**.
:::

```ng-video
id: vid-bonds
title: Bond enthalpy and enthalpy of reaction | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=xE1gdQZcR-o
channel: Khan Academy
note: Then do CH₄ + Cl₂ from the drawing above, on paper.
```

**In one breath:** Pay for the old bonds, get paid for the new.

## Round the salt crystal

Nobody can pull a salt crystal apart into gaseous ions and measure the [[lattice enthalpy|lattice-enthalpy]]. So **Born** and **Haber** walked round it.

```ng-steps
id: born
title: Born–Haber cycle of NaCl
svg:
<svg viewBox="0 0 340 238" role="img" aria-label="Born–Haber cycle of sodium chloride, to scale" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M12,150L120,150" stroke-width="2"/><text x="14" y="163" font-size="11" text-anchor="start" fill="currentColor" stroke="none">Na (s) + ½ Cl₂ (g)</text><path d="M200,217.85L328,217.85" stroke-width="2.6"/><text x="264" y="231.85" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Na⁺Cl⁻ (s)</text><g stroke="currentColor"><path d="M100,167L197.11,215.4" stroke-width="1.6"/><path d="M194.57,210.92L198,215.85L192,216.07" stroke-width="1.6"/></g><text x="134" y="197.25" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−411.2</text></g><g data-step="2"><g stroke="currentColor"><path d="M26,150L26,134.11" stroke-width="2"/><path d="M23.12,138.38L26,133.11L28.88,138.38" stroke-width="2"/></g><path d="M12,132.11L120,132.11" stroke-width="2"/><text x="34" y="144.11" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">+108.4  Na (g)</text></g><g data-step="3"><g stroke="currentColor"><path d="M100,132.11L100,114.15" stroke-width="2"/><path d="M97.12,118.41L100,113.15L102.88,118.41" stroke-width="2"/></g><path d="M12,112.15L120,112.15" stroke-width="2"/><text x="92" y="125.15" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">+121  2 atoms</text></g><g data-step="4"><g stroke="currentColor"><path d="M60,112.15L60,32.31" stroke-width="2"/><path d="M57.12,36.57L60,31.31L62.88,36.57" stroke-width="2"/></g><path d="M12,30.31L150,30.31" stroke-width="2"/><text x="66" y="74.8" font-size="11" text-anchor="start" fill="currentColor" stroke="none">+496</text><text x="16" y="24.31" font-size="11" text-anchor="start" fill="currentColor" stroke="none">Na⁺ (g) + Cl (g) + e⁻</text></g><g data-step="5"><g stroke="currentColor"><path d="M140,30.31L159.67,85.89" stroke-width="2"/><path d="M160.96,80.9L160,86.83L155.53,82.82" stroke-width="2"/></g><path d="M136,87.83L328,87.83" stroke-width="2"/><text x="160" y="59.6" font-size="11" text-anchor="start" fill="currentColor" stroke="none">−348.6</text><text x="326" y="81.83" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Na⁺ (g) + Cl⁻ (g)</text></g><g data-step="6"><g stroke="#E0B400"><path d="M262,87.83L262,214.85" stroke-width="3"/><path d="M266.31,207.95L262,215.85L257.69,207.95" stroke-width="3"/></g><text x="272" y="150" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−788</text><text x="272" y="165" font-size="11" text-anchor="start" fill="currentColor" stroke="none">lattice</text></g>
</svg>
step: Start with the elements. Sodium burns in chlorine: **−411.2**, measured.
step: The other road. Sodium becomes a gas: **+108.4**.
step: Half a mole of Cl₂ is split: ½ × 242 = **+121**.
step: Sodium loses its electron: **+496**.
step: Chlorine takes it: **−348.6**.
step: Down to the crystal: the only unknown. **−788**, so the lattice enthalpy is +788.
```

The sum round a closed cycle is zero:

411.2 + 108.4 + 121 + 496 − 348.6 = **788 kJ mol⁻¹**

```ng-draw
id: draw-born
title: Born–Haber cycle of NaCl with all six values
svg: ref: notes#born
time: 7
```

```ng-explain
id: born-check
prompt: For KCl: formation −437, sublimation of K 89, ionisation 419, half of Cl₂ 121, electron gain −349 (kJ mol⁻¹). Find the lattice enthalpy. Why is it smaller than for NaCl?
lines: 3
answer: 437 + 89 + 419 + 121 − 349 = 717 kJ mol⁻¹. K⁺ is larger than Na⁺, so the charges stay farther apart.
```

<aside class="side-note"><b>Side note:</b> ionisation <i>energy</i> is defined at 0 K, ionisation <i>enthalpy</i> at the working temperature. They differ by only 5/2 RT, about 6 kJ mol⁻¹ at 298 K.</aside>

**In one breath:** Walk round the unknown step; the circle adds up to zero.

## Dissolving and diluting

When salt dissolves, the lattice must be opened (+788) and water molecules crowd round the ions (−784, [[hydration enthalpy|hydration-enthalpy]]):

:::formula Enthalpy of solution
Δ<sub>sol</sub>H° = Δ<sub>lattice</sub>H° + Δ<sub>hyd</sub>H°
:::

For NaCl that leaves +4 kJ mol⁻¹: you feel nothing. Ammonium nitrate leaves **+25.7**: a cold pack. Calcium chloride leaves about **−81**: a hot one.

More water, another value: 1 mol HCl in 25 mol of water gives −72.03, in 40 mol −72.79 kJ. The difference, **−0.76 kJ**, is the **enthalpy of dilution**. In endless water it settles at −74.85.

```ng-explain
id: dissolve-check
prompt: A salt has lattice enthalpy 700 and hydration enthalpy −730 kJ mol⁻¹. Does its solution warm or cool? What if the lattice enthalpy were 900?
lines: 2
answer: 700 − 730 = −30: it warms. 900 − 730 = +170: very endothermic, so it will hardly dissolve.
```

<aside class="side-note"><b>Side note:</b> the book calls the −0.76 kJ heat “withdrawn from the surroundings”. The minus sign says the opposite: it is given out.</aside>

**In one breath:** Open the lattice, wrap the ions; the difference is what you feel.

## Which way by itself?

The first law would allow cold tea to heat itself from the air. It never does. A change that runs without outside help is [[spontaneous]].

<figure class="fig" id="diamond">
<svg viewBox="0 0 340 114" role="img" aria-label="Diamond on a shelf, a high wall, graphite a little lower" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,58H78C110,58 116,14 150,14C184,14 192,86 226,86H320" stroke-width="2.4"/><text x="50" y="50" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">diamond</text><text x="260" y="78" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">graphite</text><path d="M78,58L300,58" stroke-width="0.8" stroke-dasharray="3 3"/><g stroke="#E0B400"><path d="M300,58L300,84" stroke-width="2.6"/><path d="M303.36,78.86L300,85L296.64,78.86" stroke-width="2.6"/></g><text x="304" y="106" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">ΔG = −2.9 kJ</text><text x="150" y="40" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">the wall</text><text x="150" y="54" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">of bonds</text>
</svg>
<figcaption>Not to scale: the drop is tiny, the wall huge. ΔG sees the drop, never the wall.</figcaption>
</figure>

**Spontaneous does not mean fast.** Diamond → graphite is spontaneous too, but strong bonds must break first.

```ng-fill
id: spont-fill
title: Quick check: spontaneous at room conditions?
cols: Change | Spontaneous?
row: sugar dissolves in tea | [[yes]]
row: water splits into H₂ and O₂ | [[no: needs a current]]
row: iron rusts | [[yes, slowly]]
row: heat flows from ice to warm hand | [[no: the other way]]
```

**In one breath:** Spontaneous means it can go by itself, not that it hurries.

## Is downhill enough?

Stones fall, and most spontaneous reactions are exothermic. Is a falling H the rule? **No.** These take heat in and still go:

- ice melts at 25 °C, +6 kJ mol⁻¹
- ammonium nitrate dissolves, +25.7 kJ mol⁻¹
- water evaporates from wet skin, +44 kJ mol⁻¹

And two gases mix with ΔH = 0. Something else is at work.

```ng-explain
id: downhill-check
prompt: What do melting, dissolving, evaporating and mixing have in common? Look at the particles.
lines: 2
answer: Afterwards the particles, and the energy they carry, are spread over more places and more ways.
```

<aside class="side-note"><b>Side note:</b> the book’s examples here are the formation of NO₂ and CS₂. In an exam you may quote them as endothermic reactions, but at 298 K and 1 bar neither goes by itself (ΔG° is +51 and +65 kJ mol⁻¹). Melting ice is the safer example.</aside>

**In one breath:** ΔH < 0 helps, but does not decide.

## Counting the ways

Four particles fly about in a box. How often are all four on the left?

<figure class="fig" id="ways">
<svg viewBox="0 0 340 154" role="img" aria-label="Four particles in a box of two halves: 1, 4, 6, 4, 1 ways" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="10" y="20" width="54" height="34" rx="3" class="uf" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.2"/><path d="M37,20L37,54" stroke-width="0.9" stroke-dasharray="3 3"/><circle cx="18" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="18" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="29" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="29" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="18" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="18" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="29" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="29" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="24" y="122.5" width="26" height="9.5" fill="#E0B400" stroke="currentColor" stroke-width=".9"/><text x="37" y="117.5" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="37" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4 : 0</text><rect x="76" y="20" width="54" height="34" rx="3" class="uf" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.2"/><path d="M103,20L103,54" stroke-width="0.9" stroke-dasharray="3 3"/><circle cx="84" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="84" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="95" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="95" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="84" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="84" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="111" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="111" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="90" y="94" width="26" height="38" fill="#E0B400" stroke="currentColor" stroke-width=".9"/><text x="103" y="89" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><text x="103" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3 : 1</text><rect x="142" y="20" width="54" height="34" rx="3" class="uf" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.2"/><path d="M169,20L169,54" stroke-width="0.9" stroke-dasharray="3 3"/><circle cx="150" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="150" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="161" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="161" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="177" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="177" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="188" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="188" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="156" y="75" width="26" height="57" fill="#E0B400" stroke="currentColor" stroke-width=".9"/><text x="169" y="70" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6</text><text x="169" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2 : 2</text><rect x="208" y="20" width="54" height="34" rx="3" class="uf" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.2"/><path d="M235,20L235,54" stroke-width="0.9" stroke-dasharray="3 3"/><circle cx="216" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="216" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="243" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="243" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="254" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="254" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="243" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="243" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="222" y="94" width="26" height="38" fill="#E0B400" stroke="currentColor" stroke-width=".9"/><text x="235" y="89" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><text x="235" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1 : 3</text><rect x="274" y="20" width="54" height="34" rx="3" class="uf" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.2"/><path d="M301,20L301,54" stroke-width="0.9" stroke-dasharray="3 3"/><circle cx="309" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="309" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="320" cy="29" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="320" cy="29" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="309" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="309" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="320" cy="44" r="4" fill="var(--surface, #fff)" stroke="none"/><circle cx="320" cy="44" r="4" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="288" y="122.5" width="26" height="9.5" fill="#E0B400" stroke="currentColor" stroke-width=".9"/><text x="301" y="117.5" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="301" y="146" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0 : 4</text><path d="M6,132L334,132" stroke-width="1.2"/><text x="170" y="12" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">where are the four?</text>
</svg>
<figcaption>Sixteen arrangements, all equally likely. Six of them are “evenly spread”.</figcaption>
</figure>

One way in sixteen. With 100 particles, 1 in 10³⁰: never. A gas spreads because there are so many more ways of being spread.

[[Entropy|entropy]] S measures this spreading, of particles and of energy. The exam word is **disorder** or **randomness**.

<figure class="fig" id="order">
<svg viewBox="0 0 340 122" role="img" aria-label="Particles in ice, water and steam with entropies" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="10" y="22" width="96" height="76" rx="6" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><text x="58" y="15" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ice</text><text x="58" y="114" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">≈ 45</text><rect x="122" y="22" width="96" height="76" rx="6" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><text x="170" y="15" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water</text><text x="170" y="114" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">70</text><rect x="234" y="22" width="96" height="76" rx="6" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><text x="282" y="15" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steam</text><text x="282" y="114" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">189</text><circle cx="22" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="22" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="22" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="22" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="22" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="22" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="22" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="22" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="36.5" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="36.5" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="36.5" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="36.5" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="36.5" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="36.5" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="36.5" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="36.5" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="51" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="51" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="51" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="51" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="51" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="51" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="51" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="51" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="65.5" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="65.5" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="65.5" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="65.5" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="65.5" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="65.5" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="65.5" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="65.5" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="80" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="80" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="80" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="80" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="80" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="80" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="80" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="80" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="94.5" cy="34" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="94.5" cy="34" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="94.5" cy="51" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="94.5" cy="51" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="94.5" cy="68" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="94.5" cy="68" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="94.5" cy="85" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="94.5" cy="85" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="148.88" cy="56.02" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="148.88" cy="56.02" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="161.68" cy="58.04" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="161.68" cy="58.04" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="135.32" cy="67.66" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="135.32" cy="67.66" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="203.44" cy="83.22" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="203.44" cy="83.22" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="191.21" cy="60.66" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="191.21" cy="60.66" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="172.93" cy="62.79" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="172.93" cy="62.79" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="147.15" cy="88.17" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="147.15" cy="88.17" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="154.79" cy="76.45" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="154.79" cy="76.45" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="188.55" cy="85.33" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="188.55" cy="85.33" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="200.4" cy="55.38" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="200.4" cy="55.38" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="178.47" cy="78.2" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="178.47" cy="78.2" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="209.78" cy="59.63" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="209.78" cy="59.63" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="191.21" cy="76" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="191.21" cy="76" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="133.42" cy="79.19" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="133.42" cy="79.19" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="162.83" cy="88.79" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="162.83" cy="88.79" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="209.01" cy="70.63" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="209.01" cy="70.63" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="149.35" cy="68.01" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="149.35" cy="68.01" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="183.47" cy="53.74" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="183.47" cy="53.74" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="167.72" cy="72.53" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="167.72" cy="72.53" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="132.11" cy="53.33" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="132.11" cy="53.33" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="173.35" cy="87.26" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="173.35" cy="87.26" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="144.37" cy="77.52" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="144.37" cy="77.52" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><circle cx="250" cy="40" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="250" cy="40" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><g stroke="#E0B400"><path d="M255.4,43.6L265.37,50.25" stroke-width="1.8"/><path d="M264.11,46.81L266.2,50.8L261.72,50.4" stroke-width="1.8"/></g><circle cx="286" cy="60" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="286" cy="60" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><g stroke="#E0B400"><path d="M292.3,56.4L304.03,49.7" stroke-width="1.8"/><path d="M300.4,49.29L304.9,49.2L302.54,53.03" stroke-width="1.8"/></g><circle cx="312" cy="86" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="312" cy="86" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><g stroke="#E0B400"><path d="M306.6,81.5L296.57,73.14" stroke-width="1.8"/><path d="M297.45,76.69L295.8,72.5L300.21,73.37" stroke-width="1.8"/></g><circle cx="262" cy="84" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="262" cy="84" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><g stroke="#E0B400"><path d="M266.5,79.5L274.79,71.21" stroke-width="1.8"/><path d="M271.18,71.77L275.5,70.5L274.23,74.82" stroke-width="1.8"/></g><circle cx="314" cy="38" r="4.4" fill="var(--surface, #fff)" stroke="none"/><circle cx="314" cy="38" r="4.4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1"/><g stroke="#E0B400"><path d="M312.2,44.3L308.87,55.94" stroke-width="1.8"/><path d="M311.76,53.7L308.6,56.9L307.61,52.51" stroke-width="1.8"/></g>
</svg>
<figcaption>Entropy of one mole in J K⁻¹ mol⁻¹. The gas is far ahead.</figcaption>
</figure>

**Entropy rises** when a solid melts, a liquid boils, a substance is warmed, a crystal dissolves, or a reaction makes **more gas**.

```ng-fill
id: s-fill
title: Quick check: does the entropy of the system rise?
cols: Change | ΔS
row: steam condenses | [[falls]]
row: 2 NaHCO₃ (s) → Na₂CO₃ + CO₂ + H₂O (g) | [[rises: gas]]
row: N₂ + 3 H₂ → 2 NH₃ | [[falls: 4 gas → 2]]
row: H₂ → 2 H | [[rises]]
```

```ng-video
id: vid-entropy
title: What is entropy? - Jeff Phillips
youtube: https://www.youtube.com/watch?v=YM-uykVfq_E
channel: TED-Ed
note: Then draw the sixteen arrangements of four particles in two halves.
```

**In one breath:** More ways means more entropy; gas has the most.

## Heat over temperature

A cough is lost in a market, but not in a silent library. Heat does more to a **cold** body than to a hot one.

:::formula Entropy change
$$\Delta S=\frac{q_{rev}}{T}$$

unit: J K⁻¹ mol⁻¹
:::

:::skeleton Worked example: ice melts at 0 °C
**Given:** Δ<sub>fus</sub>H = 6.00 kJ mol⁻¹, T = 273 K

**ΔS** = 6000 J mol⁻¹ ÷ 273 K [1]

= **+22.0 J K⁻¹ mol⁻¹** [1]
:::

```ng-numerical
id: ds-num
title: Entropy of vaporisation
question: A liquid boils at {{T}} K with an enthalpy of vaporisation of {{H}} kJ mol⁻¹. Find the entropy change for one mole.
var: T | 300 | 400 | 5
var: H | 25 | 42 | 0.5
answer: H*1000/T
unit: J K⁻¹ mol⁻¹
dp: 1
tol: 2
step: ΔS = {{H*1000}} J mol⁻¹ ÷ {{T}} K
step: ΔS = **+{{H*1000/T:1}} J K⁻¹ mol⁻¹**
```

**In one breath:** Entropy is heat divided by temperature.

## The universe keeps the count

Water freezes, and its entropy **falls**. Count the surroundings too: they receive the heat.

:::formula Second law of thermodynamics
ΔS<sub>total</sub> = ΔS<sub>system</sub> + ΔS<sub>surroundings</sub> > 0 for a spontaneous change

ΔS<sub>surroundings</sub> = −Δ<sub>r</sub>H / T
:::

```ng-fill
id: freeze-fill
title: One mole of water freezes (J K⁻¹ mol⁻¹)
cols: Outside | System + surroundings | Total
row: −10 °C, 263 K | −22.0 + 22.8 | [[+0.8: it freezes]]
row: 0 °C, 273 K | −22.0 + 22.0 | [[0: equilibrium]]
row: +10 °C, 283 K | −22.0 + 21.2 | [[−0.8: it does not]]
```

By the [[second law|second-law-of-thermodynamics]], exothermic reactions are often spontaneous: their heat stirs up the surroundings.

```ng-explain
id: life-check
prompt: A child grows from food into highly ordered cells. Does life break the second law?
lines: 3
answer: No. The body is an open system. It gives out heat, CO₂ and water all day, and the entropy of the surroundings rises by more than the body’s falls.
```

**In one breath:** The total entropy always rises; a part may fall if the rest rises more.

## The zero of entropy

Cool a perfect crystal towards 0 K: every particle is in its place, only **one** way is left.

:::formula Third law of thermodynamics
S → 0 for a pure, perfect crystal as T → 0 K
:::

Adding up q<sub>rev</sub>/T from there gives **absolute** entropies S°. So elements have Δ<sub>f</sub>H° = 0 but **not** S° = 0.

Δ<sub>r</sub>S° = Σ S° (products) − Σ S° (reactants)

```ng-explain
id: third-check
prompt: CaCO₃ → CaO + CO₂. S° is 92.9, 39.8 and 213.7 J K⁻¹ mol⁻¹. Find ΔS°. Which substance decides the sign?
lines: 2
answer: 39.8 + 213.7 − 92.9 = +160.6 J K⁻¹ mol⁻¹. The gas, CO₂.
```

**In one breath:** At absolute zero a perfect crystal has one way to be, so S = 0.

## One number for the system

**Gibbs** packed the whole count into one property of the system, the [[Gibbs energy|gibbs-energy]] **G = H − TS**.

:::formula Gibbs equation
ΔG = ΔH − TΔS (constant T and p)
:::

```ng-derive
id: derive-gibbs
title: From the second law to ΔG < 0
prompt: Start from the total entropy change. Show that at constant T and p a spontaneous change has ΔG < 0.
time: 6
check: $\Delta S_{total}=\Delta S_{sys}+\Delta S_{surr}$ and it is greater than 0 | 1
check: The surroundings gain what the system loses: $\Delta S_{surr}=-\Delta H_{sys}/T$ | 1
check: Multiply by T: $T\Delta S_{total}=T\Delta S_{sys}-\Delta H_{sys}>0$ | 1
check: Change all signs: $\Delta H-T\Delta S<0$ | 1
check: From G = H − TS at constant T: $\Delta G=\Delta H-T\Delta S$, so ΔG < 0 | 1
```

- **ΔG < 0:** spontaneous
- **ΔG = 0:** equilibrium
- **ΔG > 0:** not spontaneous; the reverse is

−ΔG is the **most useful work** the change can do. Hence *free* energy.

```ng-explain
id: g-check
prompt: Cold pack: ΔH = +25.7 kJ mol⁻¹, ΔS = +108.7 J K⁻¹ mol⁻¹, 298 K. Find ΔG. What is the common slip?
lines: 2
answer: TΔS = 298 × 0.1087 = 32.4. ΔG = 25.7 − 32.4 = −6.7 kJ mol⁻¹: it dissolves by itself. The slip: ΔS left in joules.
```

```ng-video
id: vid-gibbs
title: Gibbs free energy and spontaneity | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=c20dxO0tBAU
channel: Khan Academy India - English
note: Then write the four combinations of signs from memory.
```

**In one breath:** ΔG below zero means the universe gains entropy.

## Hot, cold, always, never

Against T, ΔG = ΔH − TΔS is a straight line.

<figure class="fig" id="four">
<svg viewBox="0 0 340 236" role="img" aria-label="Four graphs of Gibbs energy change against temperature" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,26V98" stroke-width="1.1"/><path d="M30,62L148,62" stroke-width="1.1"/><text x="26" y="34" font-size="11" text-anchor="end" fill="currentColor" stroke="none">+</text><text x="26" y="66" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="26" y="98" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−</text><path d="M30,72L146,92" stroke-width="2.4"/><text x="90" y="20" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH −, ΔS +</text><text x="148" y="57" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T</text><path d="M30,72L146,92" stroke-width="2.8" stroke="#E0B400"/><text x="90" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">always</text><path d="M202,26V98" stroke-width="1.1"/><path d="M202,62L320,62" stroke-width="1.1"/><text x="198" y="34" font-size="11" text-anchor="end" fill="currentColor" stroke="none">+</text><text x="198" y="66" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="198" y="98" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−</text><path d="M202,40L318,92" stroke-width="2.4"/><text x="262" y="20" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH +, ΔS +</text><text x="320" y="57" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T</text><path d="M251.08,62L318,92" stroke-width="2.8" stroke="#E0B400"/><text x="262" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">only when hot</text><path d="M30,142V214" stroke-width="1.1"/><path d="M30,178L148,178" stroke-width="1.1"/><text x="26" y="150" font-size="11" text-anchor="end" fill="currentColor" stroke="none">+</text><text x="26" y="182" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="26" y="214" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−</text><path d="M30,206L146,154" stroke-width="2.4"/><text x="90" y="136" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH −, ΔS −</text><text x="148" y="190" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T</text><path d="M30,206L92.46,178" stroke-width="2.8" stroke="#E0B400"/><text x="90" y="228" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">only when cold</text><path d="M202,142V214" stroke-width="1.1"/><path d="M202,178L320,178" stroke-width="1.1"/><text x="198" y="150" font-size="11" text-anchor="end" fill="currentColor" stroke="none">+</text><text x="198" y="182" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="198" y="214" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−</text><path d="M202,168L318,148" stroke-width="2.4"/><text x="262" y="136" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔH +, ΔS −</text><text x="320" y="190" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T</text><text x="262" y="228" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">never</text>
</svg>
<figcaption>ΔG against T. Gold: ΔG below zero, so the change goes by itself.</figcaption>
</figure>

When ΔH and ΔS have the **same** sign, temperature decides. The line crosses zero at

:::formula Turning temperature
$$T=\frac{\Delta H}{\Delta S}$$
:::

```ng-graph
id: g-line
title: Move ΔH and ΔS, find the crossing
x: temperature (K) | 0 | 1500
y: ΔG (kJ/mol) | -200 | 250
curve: Gibbs energy change | H - x*S/1000
curve: zero line | 0*x
slider: H | ΔH (kJ/mol) | -180 | 180 | 1 | 178
slider: S | ΔS (J/K mol) | -250 | 250 | 1 | 161
preset: Limestone | H=178, S=161
preset: Making ammonia | H=-92, S=-199
preset: Cold pack | H=26, S=109
note: Limestone crosses zero near 1110 K, about 840 °C: that is why kilns are kept at 900 °C or more. ΔH and ΔS are taken as constant.
```

```ng-numerical
id: turn-num
title: When does it start to go?
question: A decomposition has ΔH = +{{H}} kJ mol⁻¹ and ΔS = +{{S}} J K⁻¹ mol⁻¹, both constant. Above which temperature is it spontaneous?
var: H | 60 | 240 | 10
var: S | 120 | 200 | 5
answer: H*1000/S
unit: K
dp: 0
tol: 1
step: At the turning point ΔG = 0, so T = ΔH/ΔS.
step: T = {{H*1000}} ÷ {{S}} = **{{H*1000/S:0}} K**
```

```ng-mnemonic
id: signs-same
title: When does temperature decide?
trick: **Same signs, ask the thermometer**
meaning: Both plus: goes when hot. Both minus: goes when cold. Different signs: always or never.
prompt: For which signs of ΔH and ΔS does temperature decide?
```

**In one breath:** Same signs, temperature decides; different signs, always or never.

## How far it goes

Mixing lowers G, so G has a **lowest point** between reactants and products.

<figure class="fig" id="valley">
<svg viewBox="0 0 340 158" role="img" aria-label="Gibbs energy against the mixture for K below, equal to and above one" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,18V122H112" stroke-width="1.1"/><path d="M20,46L20.35,46.41L20.88,46.84L21.76,47.4L22.64,47.85L24.4,48.57L26.6,49.23L28.8,49.7L31,50.04L33.2,50.25L35.4,50.37L37.6,50.41L39.8,50.36L42,50.25L44.2,50.06L46.4,49.82L48.6,49.51L50.8,49.15L53,48.73L55.2,48.26L57.4,47.74L59.6,47.16L61.8,46.54L64,45.86L66.2,45.14L68.4,44.36L70.6,43.54L72.8,42.66L75,41.73L77.2,40.75L79.4,39.71L81.6,38.62L83.8,37.46L86,36.25L88.2,34.96L90.4,33.61L92.6,32.17L94.8,30.65L97,29.04L99.2,27.3L101.4,25.43L103.6,23.37L105.36,21.53L106.24,20.52L107.12,19.4L107.65,18.63L108,18" stroke-width="2"/><circle cx="37.41" cy="50.41" r="4.6" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="64" y="12" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔG° +</text><text x="20" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="108" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B</text><text x="64" y="151" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">K &lt; 1</text><path d="M130,18V122H222" stroke-width="1.1"/><path d="M130,46L130.35,46.52L130.88,47.12L131.76,47.96L132.64,48.69L134.4,49.97L136.6,51.33L138.8,52.5L141,53.54L143.2,54.45L145.4,55.27L147.6,56.01L149.8,56.66L152,57.25L154.2,57.76L156.4,58.22L158.6,58.61L160.8,58.95L163,59.23L165.2,59.46L167.4,59.64L169.6,59.76L171.8,59.84L174,59.86L176.2,59.84L178.4,59.76L180.6,59.64L182.8,59.46L185,59.23L187.2,58.95L189.4,58.61L191.6,58.22L193.8,57.76L196,57.25L198.2,56.66L200.4,56.01L202.6,55.27L204.8,54.45L207,53.54L209.2,52.5L211.4,51.33L213.6,49.97L215.36,48.69L216.24,47.96L217.12,47.12L217.65,46.52L218,46" stroke-width="2"/><circle cx="174" cy="59.86" r="4.6" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="174" y="12" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔG° = 0</text><text x="130" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="218" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B</text><text x="174" y="151" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">K = 1</text><path d="M240,18V122H332" stroke-width="1.1"/><path d="M240,46L240.35,46.63L240.88,47.4L241.76,48.52L242.64,49.53L244.4,51.37L246.6,53.43L248.8,55.3L251,57.04L253.2,58.65L255.4,60.17L257.6,61.61L259.8,62.96L262,64.25L264.2,65.46L266.4,66.62L268.6,67.71L270.8,68.75L273,69.73L275.2,70.66L277.4,71.54L279.6,72.36L281.8,73.14L284,73.86L286.2,74.54L288.4,75.16L290.6,75.74L292.8,76.26L295,76.73L297.2,77.15L299.4,77.51L301.6,77.82L303.8,78.06L306,78.25L308.2,78.36L310.4,78.41L312.6,78.37L314.8,78.25L317,78.04L319.2,77.7L321.4,77.23L323.6,76.57L325.36,75.85L326.24,75.4L327.12,74.84L327.65,74.41L328,74" stroke-width="2"/><circle cx="310.59" cy="78.41" r="4.6" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="284" y="12" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ΔG° −</text><text x="240" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="328" y="136" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B</text><text x="284" y="151" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">K &gt; 1</text><text x="15" y="28" font-size="11" text-anchor="end" fill="currentColor" stroke="none">G</text>
</svg>
<figcaption>From pure A to pure B. The mixture rolls to the lowest point: equilibrium.</figcaption>
</figure>

There Δ<sub>r</sub>G = 0: equilibrium. The [[equilibrium constant|equilibrium-constant]] K tells where it lies, large when products win.

:::formula Gibbs energy and equilibrium
Δ<sub>r</sub>G° = −2.303 RT log K
:::

At 298 K, 2.303 RT = 5.71 kJ mol⁻¹: **each 5.7 kJ changes K ten times**.

```ng-numerical
id: k-num
title: From ΔG° to K
question: At 298 K a reaction has ΔG° = −{{g}} kJ mol⁻¹. Find log K. (R = 8.314 J K⁻¹ mol⁻¹)
var: g | 6 | 60 | 2
answer: g*1000/(2.303*8.314*298)
dp: 2
tol: 2
step: log K = −ΔG° ÷ (2.303 RT) = {{g*1000}} ÷ 5706
step: log K = **{{g*1000/(2.303*8.314*298):2}}**, so K is about 10 to this power.
```

:::tip ΔG and ΔG° are not the same
ΔG° compares standard states and fixes K. **ΔG** is for the mixture you have now; it is zero at equilibrium.
:::

**In one breath:** ΔG° tells where the valley lies; at its bottom ΔG = 0.

## Borrowing a downhill

How does a cell build what will not form by itself?

<figure class="fig" id="atp">
<svg viewBox="0 0 340 166" role="img" aria-label="Free energy steps: plus 13.8, minus 30.5, together minus 16.7" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,70L326,70" stroke-width="1" stroke-dasharray="4 3"/><text x="12" y="64" font-size="11" text-anchor="start" fill="currentColor" stroke="none">0</text><g stroke="currentColor"><path d="M70,70L70,38.88" stroke-width="3"/><path d="M66.16,44.9L70,37.88L73.84,44.9" stroke-width="3"/></g><text x="80" y="57.44" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">+13.8</text><text x="70" y="29.88" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">glucose + phosphate</text><g stroke="currentColor"><path d="M170,70L170,141.2" stroke-width="3"/><path d="M173.84,135.18L170,142.2L166.16,135.18" stroke-width="3"/></g><text x="180" y="110.6" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−30.5</text><text x="170" y="158.2" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">ATP splits</text><g stroke="#E0B400"><path d="M270,70L270,108.08" stroke-width="3"/><path d="M273.84,102.06L270,109.08L266.16,102.06" stroke-width="3"/></g><text x="280" y="94.04" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−16.7</text><text x="270" y="125.08" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">both together</text>
</svg>
<figcaption>kJ mol⁻¹. A step that will not go is tied to one that will.</figcaption>
</figure>

Joining phosphate to glucose needs +13.8 kJ mol⁻¹. Splitting [[ATP|atp]] gives −30.5. An enzyme does both in **one** act, and the sum is −16.7: it goes. Every cell begins on glucose this way.

```ng-explain
id: atp-check
prompt: Iron oxide → iron is uphill by about +742 kJ mol⁻¹ of Fe₂O₃ at 298 K. 3 CO → 3 CO₂ (with oxygen) is downhill by −772. What does a blast furnace do?
lines: 2
answer: It ties the two together: +742 − 772 = −30 kJ mol⁻¹. Carbon monoxide pulls the oxygen away.
```

**In one breath:** An uphill step goes when it is tied to a steeper downhill one.

## Drawings to have ready

Cover the page and draw.

```ng-draw
id: draw-four
title: ΔG against T for the four combinations of signs
svg: ref: notes#four
time: 5
```

```ng-draw
id: draw-steps
title: Work in one step, in three steps and reversibly
svg: ref: notes#steps
time: 4
```

```ng-draw
id: draw-exo
title: Enthalpy diagrams, exothermic and endothermic
svg: ref: notes#exo
time: 3
```

```ng-fill
id: draw-check
title: Quick check: what must be on the drawing?
cols: Drawing | Do not forget
row: pV plots | [[axes, both volumes, shaded area]]
row: enthalpy diagram | [[H axis, arrow, sign of ΔH]]
row: ΔG against T | [[the zero line and the crossing]]
```

**In one breath:** Axes, arrows and signs earn the marks.

## The six puzzles, answered

1. **Pump:** you do work on the air. w is plus, so U and the temperature rise.
2. **Steam:** each gram condenses on the skin and gives 2.3 kJ; cooling to 37 °C gives only 0.26 more.
3. **Biscuit:** burnt in a bomb calorimeter. Hess’s law carries the value over to your cells.
4. **Cold pack:** ΔH is plus, but TΔS is larger. ΔG = −6.7 kJ mol⁻¹.
5. **Diamond:** ΔG = −2.9 kJ mol⁻¹ says it may; the wall of bonds is too high.
6. **Limestone:** +178.3 kJ against +160.6 J K⁻¹. Below about 1110 K ΔG is plus, above it minus.

```ng-explain
id: six-again
prompt: Take your page with six guesses. Beside each, write the better answer with one symbol from this chapter (w, ΔvapH, ΔU, ΔS, ΔG, T).
lines: 3
answer: 1 w · 2 ΔvapH · 3 ΔU · 4 ΔS · 5 ΔG (and not speed) · 6 T
```

**In one breath:** q and w tell how much; ΔG tells which way.
