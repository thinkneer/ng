# Ch 2 · Electrochemistry

A torch cell turns a chemical reaction into electric current. A plating bath does the reverse. One question runs through both, and through rust, batteries and the voltage of a nerve: ***who pulls electrons harder?*** When a solution carries the current, ask a second: ***how many ions are there, and how freely do they move?***

*Read beside the book:* [NCERT Chemistry Part I, Unit 2](https://ncert.nic.in/textbook/pdf/lech102.pdf). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Oxidation and reduction as electron loss and gain** (Class 11, Redox Reactions).
- **Balancing redox half-equations** (Class 11, Redox Reactions).
- **Gibbs energy and spontaneity**: $\Delta G<0$ means the change can happen (Class 11, Thermodynamics).
- **Equilibrium constant $K$** (Class 11, Equilibrium).
:::

## The Daniell cell: catch the electrons on the way

*NCERT 2.1, 2.2 · Fig. 2.1*

Dip a zinc rod in copper sulphate solution and the blue fades while copper settles on the zinc. Zinc atoms hand electrons straight to copper [[ions|ion]]: $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$. The energy is wasted as heat.

<aside class="discovery discovery--story" id="story-volta"><span class="discovery__kicker">True story · Bologna and Pavia, 1780 to 1800</span><b class="discovery__title">Twitching frogs and the first battery</b>
<svg class="story__strip" viewBox="0 0 360 144" role="img" aria-label="Three panels: frog legs hanging from a metal hook; two scientists arguing; a stack of metal discs, the voltaic pile" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(4,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M20,14 H92 M56,14 V30 q0,8 -6,8" stroke-width="3"/><path d="M50,38 L38,62 L44,86 M50,38 L64,62 L58,86 M44,86 l-8,4 M58,86 l8,4" class="u"/><path d="M26,62 l-6,-4 M76,62 l6,-4 M28,72 l-6,0 M74,72 l6,0" stroke="#E0B400" stroke-width="2.5"/></g><text x="60.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1780s: frog legs</text><text x="60.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">twitch on metal</text><g transform="translate(123,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><circle cx="28" cy="46" r="7"/><path d="M28,54 V75 M28,75 L22,96 M28,75 L34,96"/><path d="M18,50 L28,59 L38,50"/><circle cx="86" cy="46" r="7"/><path d="M86,54 V75 M86,75 L80,96 M86,75 L92,96"/><path d="M76,50 L86,59 L96,50"/><path d="M12,6 H46 Q52,6 52,12 V18 Q52,24 46,24 H31 L24,31 L23,24 H12 Q6,24 6,18 V12 Q6,6 12,6 Z" stroke-width="1.5"/><text x="29.0" y="19" font-size="10" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Frog!</text><path d="M68,6 H102 Q108,6 108,12 V18 Q108,24 102,24 H89 L82,31 L81,24 H68 Q62,24 62,18 V12 Q62,6 68,6 Z" stroke-width="1.5"/><text x="85.0" y="19" font-size="10" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Metals!</text></g><text x="179.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Galvani or Volta:</text><text x="179.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">where from?</text><g transform="translate(242,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><rect x="34" y="20" width="46" height="6" rx="2" fill="#E0B400" stroke="currentColor"/><rect x="34" y="29" width="46" height="6" rx="2" class="uf" fill="currentColor" stroke="currentColor" opacity="0.5"/><rect x="34" y="38" width="46" height="6" rx="2" fill="#E0B400" stroke="currentColor"/><rect x="34" y="47" width="46" height="6" rx="2" class="uf" fill="currentColor" stroke="currentColor" opacity="0.5"/><rect x="34" y="56" width="46" height="6" rx="2" fill="#E0B400" stroke="currentColor"/><rect x="34" y="65" width="46" height="6" rx="2" class="uf" fill="currentColor" stroke="currentColor" opacity="0.5"/><rect x="34" y="74" width="46" height="6" rx="2" fill="#E0B400" stroke="currentColor"/><rect x="34" y="83" width="46" height="6" rx="2" class="uf" fill="currentColor" stroke="currentColor" opacity="0.5"/><path d="M34,26 H20 V96 M80,85 H96 V96" /><text x="20" y="18" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−</text><text x="98" y="80" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+</text></g><text x="298.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1800: the pile,</text><text x="298.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a first battery</text></svg>
<p>In the 1780s Luigi Galvani, an anatomy professor in Bologna, noticed that the legs of a dissected frog twitched when touched with metal. A brass hook through the spinal cord, pressed against an iron railing, made them jump even with no storm or machine nearby. In 1791 he announced that animals make their own "animal electricity".</p>
<p>Alessandro Volta in Pavia repeated the work and disagreed: the frog was only a detector, and the electricity came from two different metals joined through something moist. To prove it he left the frog out. He piled up discs of zinc and copper (or silver), with cardboard soaked in salt water between each pair, and got a steady current. He described this "pile" in 1800: the first battery. The unit of voltage, the volt, is named after him.</p>
<p class="story__myth"><b>Myth check:</b> Galvani was not simply wrong. Nerves and muscles really do work by electrical signals, the idea he defended all his life. Both men were half right, and both are remembered here: a galvanic cell is also called a voltaic cell.</p>
<p class="discovery__why"><b>Why it matters here:</b> Volta's two metals in a salt solution are the two half-cells of this section: one metal gives up electrons more readily than the other, and the difference drives a current through the wire.</p></aside>

Now put them in separate beakers. Join the metals by a wire and the solutions by a [[salt bridge|salt-bridge]]. The electrons must go through the wire, and that is a current you can use. This is the **Daniell cell**, a **galvanic** (voltaic) cell: it turns the chemical energy of a [[spontaneous]] redox reaction into electrical energy.

Each beaker is a **[[half-cell]]**. [[Oxidation|oxidation]] happens at the **[[anode]]**: $\ce{Zn -> Zn^2+ + 2e-}$. [[Reduction|reduction]] happens at the **[[cathode]]**: $\ce{Cu^2+ + 2e- -> Cu}$. Electrons are set free at the anode, so it is the *negative* terminal.

```ng-figure
id: daniell-cell
title: Daniell cell
svg:
<svg viewBox="0 0 350 236" role="img" aria-label="Daniell cell: zinc and copper half-cells joined by a wire and a salt bridge" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,105 V200 H140 V105"/><path d="M200,105 V200 H300 V105"/><path d="M40,125L140,125" stroke-width="1"/><path d="M200,125L300,125" stroke-width="1"/><rect x="62" y="60" width="14" height="125"/><rect x="264" y="60" width="14" height="125" stroke="#E0B400" stroke-width="2"/><path d="M118,185 V92 H222 V185" stroke-width="7" opacity="0.45"/><path d="M69,60 V34 H157"/><path d="M183,34 H271 V60"/><circle cx="170" cy="34" r="13"/><path d="M92,24L132,24" stroke-width="1"/><path d="M127.7,26.5L132,24L127.7,21.5" stroke-width="1"/><path d="M208,24L248,24" stroke-width="1"/><path d="M243.7,26.5L248,24L243.7,21.5" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="170" y="38" text-anchor="middle">V</text><text x="112" y="18" text-anchor="middle">e⁻</text><text x="228" y="18" text-anchor="middle">e⁻</text><text x="170" y="84" text-anchor="middle" font-size="9">salt bridge</text><text x="4" y="75">Zn</text><text x="4" y="88" font-size="9">anode (−)</text><text x="286" y="75">Cu</text><text x="286" y="88" font-size="9">cathode (+)</text><text x="90" y="214" text-anchor="middle">ZnSO<tspan dy="3" font-size="8">4</tspan><tspan dy="-3">(aq)</tspan></text><text x="250" y="214" text-anchor="middle">CuSO<tspan dy="3" font-size="8">4</tspan><tspan dy="-3">(aq)</tspan></text><text x="90" y="228" text-anchor="middle" font-size="11">Zn → Zn²⁺ + 2e⁻</text><text x="250" y="228" text-anchor="middle" font-size="11">Cu²⁺ + 2e⁻ → Cu</text></g>
</svg>
caption: Daniell cell: zinc anode (−) on the left, copper cathode (+) on the right; electrons flow from zinc to copper through the wire.
part: 69, 120 | Zinc rod: anode (−) | Oxidation happens here: Zn → Zn²⁺ + 2e⁻; the rod slowly wears away.
part: 271, 120 | Copper rod: cathode (+) | Reduction happens here: Cu²⁺ + 2e⁻ → Cu; copper builds up on it.
part: 118, 152 | Salt bridge | KCl or KNO₃ in agar; its ions move so that neither solution builds up charge.
part: 170, 34 | Voltmeter | Reads 1.10 V when all concentrations are 1 M and no current is drawn.
part: 69, 46 | Electron flow | Electrons go through the wire from zinc to copper.
part: 92, 186 | ZnSO₄ solution | Zn²⁺ ions build up here as the cell runs.
part: 246, 186 | CuSO₄ solution | Cu²⁺ ions are used up, so the blue colour fades.
```

```ng-steps
id: electron-ion-flow
title: What moves where in a Daniell cell
svg:
<svg viewBox="0 0 340 228" role="img" aria-label="Electron and ion flow in a Daniell cell" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,100 V200 H130 V100"/><path d="M210,100 V200 H310 V100"/><path d="M30,118 H130 M210,118 H310" stroke-width="1"/>
<rect x="52" y="62" width="14" height="118"/><rect x="274" y="62" width="14" height="118" stroke="#E0B400" stroke-width="2"/>
<path d="M59,62 V30 H159 M181,30 H281 V62"/><circle cx="170" cy="30" r="11"/>
<path d="M108,190 V84 H232 V190" stroke-width="8" opacity="0.3"/>
<g fill="currentColor" stroke="none"><text x="170" y="34" text-anchor="middle">V</text><text x="80" y="216" text-anchor="middle">Zn anode (−)</text><text x="260" y="216" text-anchor="middle">Cu cathode (+)</text></g>
<g data-step="1"><path d="M68,146 H84 M68,170 H84" class="u" stroke-width="1.5"/><path d="M80,143 L84,146 L80,149 M80,167 L84,170 L80,173" class="u" stroke-width="1.5"/><g fill="currentColor" stroke="none"><text x="88" y="150">Zn²⁺</text><text x="88" y="174">Zn²⁺</text><text x="70" y="78">2e⁻</text></g></g>
<g data-step="2"><path class="flow u" d="M59,58 V30 H159 M181,30 H281 V58" stroke-width="3"/><g fill="currentColor" stroke="none"><text x="112" y="22" text-anchor="middle">e⁻ →</text><text x="228" y="22" text-anchor="middle">e⁻ →</text></g></g>
<g data-step="3"><path d="M256,146 H270 M256,170 H270" class="u" stroke-width="1.5"/><path d="M266,143 L270,146 L266,149 M266,167 L270,170 L266,173" class="u" stroke-width="1.5"/><rect x="274" y="150" width="14" height="30" fill="#E0B400" fill-opacity="0.5" stroke="none"/><g fill="currentColor" stroke="none"><text x="252" y="150" text-anchor="end">Cu²⁺</text><text x="252" y="174" text-anchor="end">Cu²⁺</text></g></g>
<g data-step="4"><path class="flow" d="M196,96 H122" stroke-width="2"/><path class="flow" d="M144,108 H218" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="10"><text x="170" y="78" text-anchor="middle">← anions (Cl⁻)</text><text x="170" y="124" text-anchor="middle">cations (K⁺) →</text></g></g>
<g data-step="5"><rect x="96" y="44" width="148" height="22" rx="6" fill="#E0B400" fill-opacity="0.25" stroke="#E0B400"/><text x="170" y="59" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Zn dissolves · Cu deposits</text></g>
</svg>
step: **At the anode** zinc atoms give up electrons and go into solution: $\ce{Zn -> Zn^2+ + 2e-}$.
step: **Electrons travel through the wire** from zinc to copper. (Conventional current is taken the other way, copper to zinc.)
step: **At the cathode** $\ce{Cu^2+}$ ions take those electrons and deposit as copper: $\ce{Cu^2+ + 2e- -> Cu}$.
step: **The salt bridge** keeps both beakers neutral: anions drift towards the zinc side, cations towards the copper side.
step: Net result: zinc dissolves, copper deposits, and while all concentrations are 1 M the voltmeter reads 1.10 V.
```

The salt bridge is a tube of $\ce{KCl}$ or $\ce{KNO3}$ in agar jelly. Its ions move into each beaker so that neither gathers charge. The wire carries electrons; the solutions and the bridge carry ions.

```ng-draw
id: draw-daniell
title: Draw the Daniell cell
svg: ref: notes#daniell-cell
time: 4
```

```ng-video
id: watch-galvanic-cell
title: Electrodes and voltage of Galvanic cell | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=m0SFJt_0v28
channel: Khan Academy
note: Then draw the Daniell cell from memory: anode, cathode, salt bridge, the direction of electron flow, and the cell written in shorthand.
```

```ng-explain
id: why-salt-bridge
prompt: In three lines, explain what happens to a Daniell cell if the salt bridge is lifted out, and why.
lines: 3
answer: The current stops at once. Without the bridge, positive charge piles up around the zinc (more $\ce{Zn^2+}$) and negative charge around the copper (fewer $\ce{Cu^2+}$), and this charge build-up opposes any further electron flow. The bridge's ions move in to keep each half neutral and close the circuit.
```

**In one breath:** A galvanic cell keeps oxidation (anode, −) and reduction (cathode, +) apart, so the electrons must travel through a wire; the salt bridge keeps both halves neutral.

## Push back harder and the cell runs in reverse

*NCERT 2.1 · Fig. 2.2*

The Daniell cell gives 1.10 V. Push the other way with an outside source. Below 1.10 V the cell still wins. At exactly 1.10 V nothing happens. Above it the source wins: copper dissolves and zinc is deposited.

```ng-figure
id: push-back
title: Who wins the tug-of-war?
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="Current in a Daniell cell against the opposing voltage: it falls to zero at 1.10 volts and then reverses" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="22" width="187" height="78" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><rect x="233" y="100" width="80" height="62" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M46,172L46.0,19.0"/><path d="M46,12L49.4,19.0L42.6,19.0Z" fill="currentColor" stroke="none"/><path d="M46,100L323.0,100.0"/><path d="M330,100L323.0,103.4L323.0,96.6Z" fill="currentColor" stroke="none"/><path d="M46,25.2L301,127.2" class="u" stroke-width="2.6"/><path d="M233,22V162" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 4"/><text x="233" y="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1.10 V</text><text x="54" y="12" text-anchor="start" fill="currentColor" stroke="none">current</text><text x="150" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">opposing voltage →</text><text x="140" y="38" text-anchor="middle" fill="currentColor" stroke="none">cell wins</text><text x="276" y="152" text-anchor="middle" fill="currentColor" stroke="none">source wins</text><text x="40" y="104" text-anchor="end" fill="currentColor" stroke="none">0</text></svg>
caption: The current through a Daniell cell as an outside voltage opposes it. Where the line crosses zero, the opposing voltage equals the cell's own.
part: 100, 70 | Below 1.10 V | A galvanic cell. Electrons flow from zinc to copper; zinc dissolves.
part: 233, 100 | Exactly 1.10 V | No current and no reaction. This is how an emf is measured exactly.
part: 285, 121 | Above 1.10 V | An electrolytic cell. Electrons are pushed from copper to zinc; zinc is deposited.
```

The same beakers are now an **electrolytic cell**: electrical energy drives a reaction that would not go by itself.

<figure class="fig" id="electrolytic-cell">
<svg viewBox="0 0 320 205" role="img" aria-label="Electrolytic cell: a battery drives the electrolysis of molten sodium chloride" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M80,100 V198 H240 V100"/><path d="M80,118L240,118" stroke-width="1"/><rect x="108" y="58" width="12" height="125"/><rect x="200" y="58" width="12" height="125"/><path d="M114,58 V30 H153"/><path d="M167,30 H206 V58"/><path d="M153,16L153,44"/><path d="M167,22L167,38" stroke-width="3"/><path d="M128,22L146,22" stroke-width="1"/><path d="M141.7,24.5L146,22L141.7,19.5" stroke-width="1"/><path d="M174,22L192,22" stroke-width="1"/><path d="M187.7,24.5L192,22L187.7,19.5" stroke-width="1"/><path d="M185,140L128,140" stroke-width="1"/><path d="M132.3,137.5L128,140L132.3,142.5" stroke-width="1"/><path d="M135,165L192,165" stroke-width="1"/><path d="M187.7,167.5L192,165L187.7,162.5" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="148" y="14" text-anchor="end">+</text><text x="172" y="14">−</text><text x="160" y="58" text-anchor="middle" font-size="9">battery</text><text x="120" y="18" text-anchor="middle" font-size="9">e⁻</text><text x="200" y="18" text-anchor="middle" font-size="9">e⁻</text><text x="76" y="72" text-anchor="end">anode (+)</text><text x="76" y="85" text-anchor="end" font-size="9">oxidation</text><text x="244" y="72">cathode (−)</text><text x="244" y="85" font-size="9">reduction</text><text x="160" y="134" text-anchor="middle">Cl⁻</text><text x="160" y="159" text-anchor="middle">Na⁺</text><text x="160" y="190" text-anchor="middle" font-size="9">molten NaCl</text></g>
</svg>
<figcaption>Electrolytic cell (molten NaCl): the battery forces the change. Anode (+): chloride ions are oxidised to chlorine. Cathode (−): sodium ions are reduced to sodium.</figcaption>
</figure>

```ng-compare
id: galvanic-vs-electrolytic
title: Galvanic vs electrolytic cell
cols: Galvanic cell | Electrolytic cell
row: Energy change | chemical → electrical | electrical → chemical
row: Reaction | spontaneous, $\Delta G<0$ | non-spontaneous, driven by an outside source
row: Anode | negative (−); oxidation | positive (+); oxidation
row: Cathode | positive (+); reduction | negative (−); reduction
row: Set-up | two half-cells joined by a salt bridge | usually one vessel, no salt bridge
row: Example | Daniell cell, dry cell | electroplating, refining copper
```

:::tip Sign of the anode
Oxidation is always at the anode, in both kinds of cell. Only the sign changes: the anode is negative in a galvanic cell and positive in an electrolytic cell.
:::

```ng-mnemonic
id: an-ox-red-cat
title: Which electrode does what
trick: **AN OX** and a **RED CAT**
meaning: Oxidation at the **AN**ode, **RED**uction at the **CAT**hode, in galvanic and electrolytic cells alike.
prompt: Where does oxidation happen, and where does reduction happen?
```

```ng-mnemonic
id: leo-ger
title: Losing or gaining electrons?
trick: **LEO** the lion says **GER**
meaning: **L**ose **E**lectrons = **O**xidation; **G**ain **E**lectrons = **R**eduction.
prompt: Is losing electrons oxidation or reduction?
```

```ng-fill
id: opposing-voltage
title: A Daniell cell (1.10 V) meets an outside voltage
cols: Opposing voltage | What happens
row: 0.60 V | [[zinc dissolves; the cell drives the current]]
row: 1.10 V | [[no current, no reaction]]
row: 1.50 V | [[copper dissolves; zinc is deposited]]
```

**In one breath:** Oppose a cell with less than its emf and it still runs forward; with more, it is driven backwards as an electrolytic cell.

## A whole cell written in one line

*NCERT 2.2 · Exercise 2.3*

The anode half goes on the left and the cathode half on the right. A single line is a boundary between phases; the double line is the salt bridge. The Daniell cell is

$$\ce{Zn(s) | Zn^2+(aq) || Cu^2+(aq) | Cu(s)}$$

Some half-cells have no metal of their own, such as $\ce{H+}$ with $\ce{H2}$. Then a platinum or gold wire carries the electrons and takes no part in the reaction. It is an **[[inert]] electrode**, written at the outer end: $\ce{Pt(s) | H2(g) | H+(aq)}$.

To go from a reaction to a cell, ask what is oxidised. In $\ce{Cu + 2Ag+ -> Cu^2+ + 2Ag}$ copper loses electrons, so copper goes on the left.

```ng-fill
id: write-the-cell
title: From reaction to cell
cols: Reaction | Left (anode) | Right (cathode)
row: $\ce{Cu + 2Ag+}$ → | [[Cu, Cu²⁺]] | [[Ag⁺, Ag]]
row: $\ce{Fe + 2H+}$ → | [[Fe, Fe²⁺]] | [[H⁺, H₂, Pt]]
row: $\ce{H2 + Cu^2+}$ → | [[Pt, H₂, H⁺]] | [[Cu²⁺, Cu]]
row: $\ce{Ni + Br2}$ → | [[Ni, Ni²⁺]] | [[Br₂, Br⁻, Pt]]
```

**In one breath:** Anode on the left, cathode on the right, double line for the salt bridge; use platinum where a half-cell has no metal.

## Where an electrode's voltage comes from

*NCERT 2.2*

Metal atoms tend to leave as ions and leave their electrons behind. Ions in the solution tend to come back and settle. The two soon balance and the rod keeps a small charge. Zinc ends up more negative than copper, because zinc leaves more readily.

```ng-figure
id: metal-surface
title: Two rods, two habits
svg:
<svg viewBox="0 0 344 206" role="img" aria-label="Zinc atoms leave a zinc rod as ions and leave electrons behind; copper ions settle on a copper rod" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="34" y="40" width="34" height="120" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M10,70V160H144V70"/><path d="M68,84H144" stroke-width="1"/><path d="M10,84H34" stroke-width="1"/><circle cx="60" cy="98" r="6" fill="#E0B400" stroke="none"/><path d="M57,98H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="60" cy="114" r="6" fill="#E0B400" stroke="none"/><path d="M57,114H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="60" cy="130" r="6" fill="#E0B400" stroke="none"/><path d="M57,130H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="60" cy="146" r="6" fill="#E0B400" stroke="none"/><path d="M57,146H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="103" cy="105" r="14" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1"/><text x="103" y="109" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Zn²⁺</text><circle cx="103" cy="140" r="14" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1"/><text x="103" y="144" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Zn²⁺</text><path d="M70,106L80.0,106.0"/><path d="M87,106L80.0,109.4L80.0,102.6Z" fill="currentColor" stroke="none"/><path d="M70,140L80.0,140.0"/><path d="M87,140L80.0,143.4L80.0,136.6Z" fill="currentColor" stroke="none"/><rect x="210" y="40" width="34" height="120" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M186,70V160H320V70"/><path d="M244,84H320" stroke-width="1"/><path d="M186,84H210" stroke-width="1"/><path d="M232,98H240M236,94V102"/><path d="M232,114H240M236,110V118"/><path d="M232,130H240M236,126V134"/><path d="M232,146H240M236,142V150"/><circle cx="282" cy="106" r="14" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1"/><text x="282" y="110" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cu²⁺</text><circle cx="282" cy="140" r="14" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1"/><text x="282" y="144" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cu²⁺</text><path d="M268,106L255.0,106.0"/><path d="M248,106L255.0,102.6L255.0,109.4Z" fill="currentColor" stroke="none"/><path d="M268,140L255.0,140.0"/><path d="M248,140L255.0,136.6L255.0,143.4Z" fill="currentColor" stroke="none"/><text x="51" y="30" text-anchor="middle" fill="currentColor" stroke="none">zinc</text><text x="227" y="30" text-anchor="middle" fill="currentColor" stroke="none">copper</text><text x="77" y="180" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ions leave</text><text x="253" y="180" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ions settle</text><text x="77" y="197" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">rod gains electrons</text><text x="253" y="197" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">rod loses electrons</text></svg>
caption: Zinc tends to go into solution and leaves electrons on the rod. Copper ions tend to settle and use electrons up.
part: 51, 60 | Zinc rod | Ions leave, electrons stay: the rod is negative compared with the solution.
part: 227, 60 | Copper rod | Ions arrive and take electrons: the rod is positive compared with the solution.
```

This difference between metal and solution is the **[[electrode]] potential**. With every species at unit concentration (1 M, gases at 1 bar) it is the **standard electrode potential**, $E^\circ$. We always quote it for *reduction*, so $E^\circ$ measures how hard a half-cell **pulls** electrons.

No single electrode potential can be measured by itself: a voltmeter reads only differences.

```ng-explain
id: why-not-one-electrode
prompt: In two lines, explain why the potential of a single electrode cannot be measured.
lines: 2
answer: A half-cell cannot pass electrons unless another half-cell takes them, so no reaction runs on its own. A voltmeter reads only the difference between two electrodes, so one of them must be a reference.
```

**In one breath:** A metal and its ions reach a balance that leaves the metal charged; the potential is quoted for reduction, and only differences can be measured.

## Measuring against hydrogen

*NCERT 2.2.1 · Fig. 2.3 · Intext 2.1*

As mountains are measured from sea level, electrodes are measured from the **[[standard hydrogen electrode|standard-hydrogen-electrode]]** (SHE), whose potential is taken as zero at every temperature:

$$\ce{H+(aq, 1 M) + e- -> 1/2H2(g, 1 bar)}$$

```ng-figure
id: she-parts
title: Standard hydrogen electrode
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="Standard hydrogen electrode: hydrogen gas bubbling over a platinum foil in one molar acid" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,96V206H210V96"/><rect x="61" y="116" width="148" height="89" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M60,116H210" stroke-width="1"/><path d="M112,30V178M150,60V178" stroke-width="1.6"/><path d="M150,60H176M150,48H176"/><path d="M112,30H150V48"/><path d="M131,14V148" stroke-width="2"/><rect x="119" y="148" width="24" height="34" fill="currentColor" fill-opacity="0.75" stroke="none"/><circle cx="118" cy="140" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="144" cy="136" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="120" cy="122" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="143" cy="120" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="108" cy="186" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="154" cy="188" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="100" cy="170" r="3" stroke="#E0B400" stroke-width="1.6"/><circle cx="162" cy="168" r="3" stroke="#E0B400" stroke-width="1.6"/><path d="M232,54L193.0,54.0"/><path d="M186,54L193.0,50.6L193.0,57.4Z" fill="currentColor" stroke="none"/><text x="238" y="58" text-anchor="start" fill="currentColor" stroke="none">H₂ gas, 1 bar</text><path d="M143,166L232,166" stroke-dasharray="2 3" stroke-width="1"/><text x="238" y="163" text-anchor="start" fill="currentColor" stroke="none">platinum foil,</text><text x="238" y="180" text-anchor="start" fill="currentColor" stroke="none">platinum black</text><path d="M196,130L232,126" stroke-dasharray="2 3" stroke-width="1"/><text x="238" y="130" text-anchor="start" fill="currentColor" stroke="none">H⁺, 1 M</text><text x="140" y="18" text-anchor="start" fill="currentColor" stroke="none">wire to the voltmeter</text></svg>
caption: Pure hydrogen at 1 bar bubbles over platinum coated with platinum black, in acid that is 1 M in H⁺.
part: 164, 54 | Hydrogen inlet | Pure H₂ at 1 bar.
part: 131, 104 | Platinum wire | Carries electrons; platinum itself does not react.
part: 131, 192 | Coated foil | The rough black coat gives H₂ and H⁺ a large surface to meet on.
part: 80, 150 | Acid | H⁺ at 1 M, 298 K.
```

Put the SHE on the left and the unknown on the right. The reading is the unknown's $E^\circ$. With copper it is +0.34 V: $\ce{Cu^2+}$ pulls electrons harder than $\ce{H+}$ does. With zinc it is −0.76 V: zinc pulls less, so electrons really flow from zinc to hydrogen.

```ng-fill
id: she-readings
title: Read the voltmeter: SHE on the left
cols: Reading | Which way do electrons flow?
row: +0.80 V (silver) | [[from hydrogen to silver]]
row: −0.44 V (iron) | [[from iron to hydrogen]]
row: −2.36 V (magnesium) | [[from magnesium to hydrogen]]
row: 0.00 V (another SHE) | [[no flow]]
```

**In one breath:** The SHE is called zero; an electrode that pulls electrons harder has a positive $E^\circ$, one that gives them up has a negative $E^\circ$.

## The electrochemical series: a ladder of pull

*NCERT 2.2.1, Table 2.1 · Intext 2.2, 2.3 · Exercises 2.1, 2.2*

Put the half-cells in order of $E^\circ$ and you have the **[[electrochemical series|electrochemical-series]]**.

```ng-figure
id: pull-ladder
title: Who pulls electrons harder?
svg:
<svg viewBox="0 0 344 372" role="img" aria-label="Standard electrode potentials drawn to scale as a ladder from lithium at the bottom to fluorine at the top" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,356L60.0,21.0"/><path d="M60,14L63.4,21.0L56.6,21.0Z" fill="currentColor" stroke="none"/><path d="M54,36.2H150" stroke-width="1"/><text x="48" y="40.74" text-anchor="end" fill="currentColor" stroke="none">+2.87</text><text x="156" y="40.74" text-anchor="start" fill="currentColor" stroke="none">F₂ → F⁻</text><path d="M54,116.3H150" stroke-width="1"/><text x="48" y="120.77" text-anchor="end" fill="currentColor" stroke="none">+1.36</text><text x="156" y="120.77" text-anchor="start" fill="currentColor" stroke="none">Cl₂ → Cl⁻</text><path d="M54,146.0H150" stroke-width="1"/><text x="48" y="150.45" text-anchor="end" fill="currentColor" stroke="none">+0.80</text><text x="156" y="150.45" text-anchor="start" fill="currentColor" stroke="none">Ag⁺ → Ag</text><path d="M54,170.3H150" class="u" stroke-width="2"/><text x="48" y="174.83" text-anchor="end" fill="currentColor" stroke="none">+0.34</text><text x="156" y="174.83" text-anchor="start" fill="currentColor" stroke="none">Cu²⁺ → Cu</text><path d="M54,188.4H150" stroke-width="1"/><text x="48" y="192.85" text-anchor="end" fill="currentColor" stroke="none">0.00</text><text x="156" y="192.85" text-anchor="start" fill="currentColor" stroke="none">H⁺ → H₂</text><path d="M54,211.7H150" stroke-width="1"/><text x="48" y="216.17" text-anchor="end" fill="currentColor" stroke="none">−0.44</text><text x="156" y="216.17" text-anchor="start" fill="currentColor" stroke="none">Fe²⁺ → Fe</text><path d="M54,228.6H150" class="u" stroke-width="2"/><text x="48" y="233.13" text-anchor="end" fill="currentColor" stroke="none">−0.76</text><text x="156" y="233.13" text-anchor="start" fill="currentColor" stroke="none">Zn²⁺ → Zn</text><path d="M54,276.3H150" stroke-width="1"/><text x="48" y="280.83" text-anchor="end" fill="currentColor" stroke="none">−1.66</text><text x="156" y="280.83" text-anchor="start" fill="currentColor" stroke="none">Al³⁺ → Al</text><path d="M54,313.4H150" stroke-width="1"/><text x="48" y="317.93" text-anchor="end" fill="currentColor" stroke="none">−2.36</text><text x="156" y="317.93" text-anchor="start" fill="currentColor" stroke="none">Mg²⁺ → Mg</text><path d="M54,350.0H150" stroke-width="1"/><text x="48" y="354.5" text-anchor="end" fill="currentColor" stroke="none">−3.05</text><text x="156" y="354.5" text-anchor="start" fill="currentColor" stroke="none">Li⁺ → Li</text><path d="M238,228.6H262M238,170.3H262"/><path d="M262,228.63L262.0,177.3" stroke="#E0B400" stroke-width="2.6"/><path d="M262,170.33L265.4,177.3L258.6,177.3Z" fill="#E0B400" stroke="none"/><text x="270" y="204.48" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1.10 V</text><text x="236" y="40.24" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">pulls hardest</text><text x="236" y="354" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">gives easiest</text><text x="68" y="16" text-anchor="start" fill="currentColor" stroke="none">E° (volts)</text></svg>
caption: Reduction potentials drawn to scale. Electrons go from a lower rung to a higher one, and the gap is the voltage.
part: 140, 32 | Top rung | F₂ takes electrons from almost anything: the strongest oxidising agent.
part: 128, 188 | The zero rung | Metals below it give H₂ with dilute acids. Copper and silver, above it, do not.
part: 140, 350 | Bottom rung | Lithium metal gives electrons most easily: the strongest reducing agent in water.
```

**A metal pushes out any metal above it on the ladder.** Order of displacing power: $\ce{Mg > Al > Zn > Fe > Cu}$.

So copper sulphate cannot be kept in a zinc pot: the pot dissolves.

<aside class="side-note"><b>Side note:</b> Copper does not dissolve in hydrochloric acid, but it does in nitric acid. There the nitrate ion (E° = 0.97 V) takes the electrons, not H⁺.</aside>

```ng-fill
id: standard-potentials
title: Standard reduction potentials worth knowing
cols: Couple | $E^\circ$ (V) | What it tells you
row: $\ce{F2/F-}$ | [[+2.87]] | [[strongest oxidising agent]]
row: $\ce{Cu^2+/Cu}$ | [[+0.34]] | copper does not give $\ce{H2}$ with dilute acids
row: $\ce{H+/H2}$ (SHE) | [[0.00]] | the reference electrode
row: $\ce{Zn^2+/Zn}$ | [[−0.76]] | zinc displaces copper from $\ce{CuSO4}$
row: $\ce{Li+/Li}$ | [[−3.05]] | [[strongest reducing agent]]
```

**In one breath:** The higher the reduction potential, the harder the pull on electrons; a lower metal displaces a higher one, and only metals below hydrogen free it from acids.

## Cell voltage is the gap between two rungs

*NCERT 2.2, 2.2.1 · Exercises 2.4, 2.17*

:::formula Standard cell potential
$E^\circ_\text{cell}=E^\circ_\text{cathode}-E^\circ_\text{anode}$ (both as reduction potentials; right minus left in the cell notation)

Daniell cell: $0.34-(-0.76)=1.10$ V
:::

This gap, with no current drawn, is the **[[emf]]** of the cell.

:::skeleton Worked example: standard cell potential
*Write the cell reaction and find $E^\circ_\text{cell}$ for a cell made from zinc and silver electrodes. ($E^\circ_{\ce{Zn^2+/Zn}}=-0.76$ V, $E^\circ_{\ce{Ag+/Ag}}=+0.80$ V)*

Zinc has the lower $E^\circ$, so it is the anode: $\ce{Zn + 2Ag+ -> Zn^2+ + 2Ag}$ [1]

$E^\circ_\text{cell}=0.80-(-0.76)=$ **1.56 V** [1]
:::

:::tip Never multiply E°
The silver half-reaction is doubled to balance electrons, but its $E^\circ$ stays 0.80 V. A ladder rung does not move when more people stand on it.
:::

**Will it react?** Take the species that would gain electrons as the cathode. If $E^\circ_\text{cell}$ is positive, it can go.

```ng-fill
id: will-it-react
title: Will it react? (E°: Fe³⁺/Fe²⁺ 0.77 V, I₂/I⁻ 0.54 V, Br₂/Br⁻ 1.09 V)
cols: Mixed | Gap (V) | Reaction?
row: $\ce{Fe^3+}$ with $\ce{I-}$ | [[0.23]] | [[yes]]
row: $\ce{Fe^3+}$ with $\ce{Br-}$ | [[−0.32]] | [[no]]
row: $\ce{Br2}$ with $\ce{Fe^2+}$ | [[0.32]] | [[yes]]
row: $\ce{Ag+}$ (0.80) with Cu (0.34) | [[0.46]] | [[yes]]
row: $\ce{Fe^3+}$ with Ag (0.80) | [[−0.03]] | [[no]]
```

**In one breath:** Cell voltage is cathode minus anode, both as reduction potentials; a positive answer means the reaction can go.

## Concentration changes the pull

*NCERT 2.3 · Eq. 2.8 · Intext 2.4*

More $\ce{Cu^2+}$ ions means more chances for one to land, so the electrode pulls harder. Dilute them and the pull weakens. Nernst found by how much.

:::formula Nernst equation for one electrode
For $\ce{M^n+ + ne- -> M}$ at 298 K: $E=E^\circ-\dfrac{0.059}{n}\log\dfrac{1}{[\ce{M^n+}]}$
:::

Ten times fewer ions costs only $\dfrac{59}{n}$ millivolts.

A hydrogen electrode shows it best. With $\ce{H2}$ at 1 bar, $\log\dfrac{1}{[\ce{H+}]}$ is simply the pH:

$$E=-0.059\times\text{pH}$$

At pH 10 the potential is −0.59 V. So a voltmeter can read pH.

```ng-fill
id: hydrogen-electrode-ph
title: A hydrogen electrode in different solutions
cols: Solution | E (V)
row: 1 M acid, pH 0 | [[0.00]]
row: Lemon juice, pH 2 | [[−0.12]]
row: Pure water, pH 7 | [[−0.41]]
row: 0.01 M NaOH, pH 12 | [[−0.71]]
```

**In one breath:** An electrode pulls less when its ions are dilute, by 0.059/n volt for each factor of ten.

## The Nernst equation for the whole cell

*NCERT 2.3 · Example 2.1 · Intext 2.5 · Exercise 2.5*

As a Daniell cell runs, $\ce{Zn^2+}$ builds up and $\ce{Cu^2+}$ is used up, so the gap shrinks. Subtract the two electrode equations and you get one line.

:::formula Nernst equation
For a cell reaction with $n$ electrons transferred, at 298 K:

$E_\text{cell}=E^\circ_\text{cell}-\dfrac{0.059}{n}\log Q$ , where $Q=\dfrac{[\text{products}]}{[\text{reactants}]}$ with each concentration raised to its coefficient

General form: $E_\text{cell}=E^\circ_\text{cell}-\dfrac{RT}{nF}\ln Q$
:::

Pure solids and liquids are left out of $Q$. Gases enter as pressures in bar. The 0.059 is $\dfrac{2.303RT}{F}$ at 298 K.

```ng-graph
id: nernst-graph
title: How the voltage falls as Q grows
x: log Q | -6 | 6
y: E (V) | 0.8 | 1.4
curve: E | E0 - 0.059/n*x
slider: E0 | $E^\circ_\text{cell}$ (V) | 1.00 | 1.20 | 0.01 | 1.10
slider: n | $n$ | 1 | 3 | 1 | 2
preset: Daniell cell | E0=1.10, n=2
preset: One-electron cell | n=1
note: A straight line of slope $-0.059/n$ that crosses $E^\circ$ at $\log Q=0$ ($Q=1$). Products piling up push $\log Q$ up and the voltage down; a bigger $n$ makes the fall gentler.
```

:::skeleton Worked example: Nernst equation
*Find the emf at 298 K of $\begin{gathered}\ce{Zn(s) | Zn^2+(0.10 M)}\\ \ce{|| Ag+(0.010 M) | Ag(s)}\end{gathered}$, given $E^\circ_\text{cell}=1.56$ V.*

Cell reaction: $\ce{Zn + 2Ag+ -> Zn^2+ + 2Ag}$, so $n=2$ [½]

$E_\text{cell}=E^\circ_\text{cell}-\dfrac{0.059}{2}\log\dfrac{[\ce{Zn^2+}]}{[\ce{Ag+}]^2}$ [1]

$=1.56-0.0295\log\dfrac{0.10}{(0.010)^2}=1.56-0.0295\log10^{3}$ [1]

$=1.56-0.0885=$ **1.47 V** [½]
:::

:::tip Two slips in Q
Forgetting to square $[\ce{Ag+}]$ (the coefficient becomes the power), and writing $Q$ upside down. Write the balanced reaction first and read $Q$ and $n$ off it.
:::

```ng-video
id: watch-nernst
title: The Nernst equation | Applications of thermodynamics | AP Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=PemB4mY4Jfk
channel: Khan Academy
note: The video uses $Q$ and natural logs; write the board form at 298 K, $E=E^\circ-\dfrac{0.059}{n}\log Q$, and use it for one Daniell cell with fresh concentrations.
```

```ng-numerical
id: nernst-emf
title: Nernst equation with fresh numbers
question: Find the emf at 298 K of $\begin{gathered}\ce{Zn(s) | Zn^2+({{c1}} M)}\\ \ce{|| Ag+({{c2}} M) | Ag(s)}\end{gathered}$, given $E^\circ_\text{cell}=1.56$ V.
var: c1 | 0.05 | 0.50 | 0.05
var: c2 | 0.001 | 0.020 | 0.001
let: Q = c1/c2^2
answer: 1.56 - 0.059/2*log(Q)
unit: V
dp: 2
tol: 1
step: Cell reaction $\ce{Zn + 2Ag+ -> Zn^2+ + 2Ag}$, so $n=2$.
step: $Q=\dfrac{[\ce{Zn^2+}]}{[\ce{Ag+}]^2}=\dfrac{ {{c1}} }{({{c2}})^2}={{Q}}$
step: $E_\text{cell}=1.56-\dfrac{0.059}{2}\log({{Q}})=1.56-0.0295\times{{log(Q):3}}$
step: $E_\text{cell}=$ **{{1.56 - 0.0295*log(Q):2}} V** (box it, with the unit)
```

```ng-explain
id: why-voltage-falls
prompt: In three lines, explain why the voltage of a Daniell cell falls as it runs.
lines: 3
```

<aside class="side-note"><b>Side note:</b> Every nerve cell is a small concentration cell. Potassium ions are about 140 mM inside and 5 mM outside, so the Nernst equation at body temperature (310 K) gives about −89 mV across the membrane, close to the resting voltage measured in nerve and muscle. Change the potassium outside, as kidney failure can, and the heart's rhythm changes with it.</aside>

**In one breath:** Cell voltage falls as products build up: E = E° − (0.059/n) log Q at 298 K, with solids left out of Q.

## A flat battery is a reaction at equilibrium

*NCERT 2.3.1 · Example 2.2*

Keep drawing current and the voltage falls to zero. The cell is dead: the two pulls are equal and the reaction is at equilibrium. Now $Q$ is $K_c$, so put $E_\text{cell}=0$ in the Nernst equation.

:::formula Equilibrium constant from cell potential
$\log K_c=\dfrac{nE^\circ_\text{cell}}{0.059}$ at 298 K
:::

For the Daniell cell $\log K_c=\dfrac{2\times1.10}{0.059}=37.3$. The voltage reaches zero only when practically every $\ce{Cu^2+}$ ion has gone.

```ng-figure
id: dying-cell
title: Why a cell dies suddenly
svg:
<svg viewBox="0 0 344 212" role="img" aria-label="Voltage of a Daniell cell against the number of powers of ten by which the copper ions have fallen" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M46,172L46.0,23.0"/><path d="M46,16L49.4,23.0L42.6,23.0Z" fill="currentColor" stroke="none"/><path d="M46,172L327.0,172.0"/><path d="M334,172L327.0,175.4L327.0,168.6Z" fill="currentColor" stroke="none"/><path d="M46,40.0L67,51.7L305,172" class="u" stroke-width="2.6"/><path d="M46,172V177"/><text x="46" y="190" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M116,172V177"/><text x="116" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻¹⁰</text><path d="M186,172V177"/><text x="186" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻²⁰</text><path d="M256,172V177"/><text x="256" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻³⁰</text><text x="42" y="45" text-anchor="end" fill="currentColor" stroke="none">1.1</text><text x="42" y="176" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="54" y="24" text-anchor="start" fill="currentColor" stroke="none">voltage (V)</text><text x="200" y="207" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cu²⁺ left (mol per litre)</text><path d="M67,52L67,172" stroke-dasharray="2 3" stroke-width="1"/><text x="130" y="48" text-anchor="start" fill="currentColor" stroke="none">99.9% used up:</text><text x="130" y="64" text-anchor="start" fill="currentColor" stroke="none">still 1.00 V</text><path d="M126,54L72,51" stroke-dasharray="2 3" stroke-width="1"/><circle cx="305" cy="172" r="5" fill="#E0B400" stroke="none"/><text x="334" y="98" text-anchor="end" fill="currentColor" stroke="none">dead: Q = K</text><path d="M305,104L305,164" stroke-dasharray="2 3" stroke-width="1"/></svg>
caption: Each step to the right is ten times less Cu²⁺. Almost all the copper is gone before the voltage falls much, so a cell seems strong and then fails.
part: 46, 74 | Fresh cell | Both ions at 1 M: 1.10 V.
part: 67, 134 | 99.9% used | Only 0.1 V has been lost.
part: 305, 135 | Equilibrium | E = 0 and Q = K, about 10³⁷.
```

```ng-numerical
id: k-from-e
title: Equilibrium constant from E°, fresh numbers
question: A cell reaction transfers $n={{n}}$ electrons and has $E^\circ_\text{cell}={{E}}$ V at 298 K. Find $\log K_c$.
var: n | 1 | 3 | 1
var: E | 0.10 | 0.60 | 0.05
answer: n*E/0.059
dp: 2
tol: 2
step: $\log K_c=\dfrac{nE^\circ_\text{cell}}{0.059}=\dfrac{ {{n}}\times{{E}} }{0.059}$
step: $\log K_c=$ **{{n*E/0.059:2}}**, so $K_c=10^{ {{n*E/0.059:2}} }$
step: Also $\Delta_rG^\circ=-nFE^\circ=$ {{-n*96.5*E:1}} kJ mol⁻¹ (negative: the reaction goes forward)
```

**In one breath:** At equilibrium the voltage is zero and Q equals K, so log K = nE°/0.059: a small voltage already means a huge K.

## Voltage and Gibbs energy: the same fact in two units

*NCERT 2.3.2 · Example 2.3 · Intext 2.6 · Exercises 2.4, 2.6*

Electrical work is charge times voltage. For one mole of reaction the charge is $nF$, so a cell can do at most $nFE$ of work. The most useful work it can do is the fall in Gibbs energy.

:::formula Gibbs energy and cell potential
$\Delta_rG=-nFE_\text{cell}$ and $\Delta_rG^\circ=-nFE^\circ_\text{cell}$ ($F=96487\approx96500$ C mol$^{-1}$; answer in joules)

$\Delta_rG^\circ=-2.303RT\log K_c$
:::

<figure class="fig" id="three-ways">
<svg viewBox="0 0 344 196" role="img" aria-label="Triangle joining the cell potential, Gibbs energy and equilibrium constant" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="122" y="14" width="100" height="34" rx="8" stroke="#E0B400" stroke-width="2.4"/><text x="172" y="36" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E° of cell</text><rect x="14" y="146" width="92" height="34" rx="8"/><text x="60" y="168" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ΔG°</text><rect x="238" y="146" width="92" height="34" rx="8"/><text x="284" y="168" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">K</text><path d="M140,50L76.2,136.4"/><path d="M72,142L73.4,134.3L78.9,138.4Z" fill="currentColor" stroke="none"/><path d="M204,50L267.8,136.4"/><path d="M272,142L265.1,138.4L270.6,134.3Z" fill="currentColor" stroke="none"/><path d="M110,163L227.0,163.0"/><path d="M234,163L227.0,166.4L227.0,159.6Z" fill="currentColor" stroke="none"/><text x="96" y="88" text-anchor="end" fill="currentColor" stroke="none">ΔG° = −nFE°</text><text x="250" y="82" text-anchor="start" fill="currentColor" stroke="none">log K</text><text x="250" y="99" text-anchor="start" fill="currentColor" stroke="none">= nE°/0.059</text><text x="172" y="136" text-anchor="middle" fill="currentColor" stroke="none">ΔG° =</text><text x="172" y="153" text-anchor="middle" fill="currentColor" stroke="none">−2.303RT log K</text><text x="172" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">volts, joules or a number</text></svg>
<figcaption>Know one corner and you know all three. A positive E° means a negative ΔG° and a K greater than 1.</figcaption>
</figure>

Double the equation and $n$ doubles, so $\Delta_rG^\circ$ doubles. The voltage does not: it is an **[[intensive property|intensive-property]]**, like temperature.

```ng-derive
id: derive-nernst
title: Derive the Nernst equation
prompt: Starting from $\Delta_rG=\Delta_rG^\circ+RT\ln Q$, derive the Nernst equation and write its form at 298 K.
time: 6
check: Start from $\Delta_rG=\Delta_rG^\circ+RT\ln Q$ | 1
check: Substitute $\Delta_rG=-nFE_\text{cell}$ and $\Delta_rG^\circ=-nFE^\circ_\text{cell}$ | 1
check: Divide by $-nF$: $E_\text{cell}=E^\circ_\text{cell}-\dfrac{RT}{nF}\ln Q$ | 1
check: Change to base-10 logs: $E_\text{cell}=E^\circ_\text{cell}-\dfrac{2.303RT}{nF}\log Q$ | 1
check: Put $R=8.314$, $T=298$ K, $F=96500$: $\dfrac{2.303RT}{F}=0.059$ V, so $E_\text{cell}=E^\circ_\text{cell}-\dfrac{0.059}{n}\log Q$ | 1
```

:::skeleton Worked example: Gibbs energy and equilibrium constant
*For $\ce{Zn + 2Ag+ -> Zn^2+ + 2Ag}$, $E^\circ_\text{cell}=1.56$ V. Find $\Delta_rG^\circ$ and $K_c$ at 298 K.*

$\Delta_rG^\circ=-nFE^\circ_\text{cell}=-2\times96500\times1.56$ [1]

$=-301080$ J mol$^{-1}=$ **−301.1 kJ mol$^{-1}$** [½]

$\log K_c=\dfrac{nE^\circ_\text{cell}}{0.059}=\dfrac{2\times1.56}{0.059}=52.88$ [1]

$K_c=$ **$7.6\times10^{52}$** (the reaction goes practically to completion) [½]
:::

```ng-fill
id: double-the-equation
title: Double every coefficient in the cell reaction
cols: Quantity | What happens
row: $n$ | [[doubles]]
row: $E^\circ_\text{cell}$ | [[stays the same]]
row: $\Delta_rG^\circ$ | [[doubles]]
row: $\log K_c$ | [[doubles, so K is squared]]
```

**In one breath:** ΔG° = −nFE°: a positive voltage is a negative Gibbs energy; double the equation and ΔG° doubles while E° stays.

## Ions instead of electrons: how a solution conducts

*NCERT 2.4 · Table 2.2*

Now the second question: how many carriers, and how free are they? A metal has a sea of free electrons. Pure water has almost no ions and hardly conducts. Dissolve an [[electrolyte]] and its ions carry charge both ways, positive ions towards the cathode and negative ions towards the anode.

```ng-compare
id: metal-vs-solution
title: Metal and solution
cols: Metal | Solution
row: Carriers | electrons | ions
row: Is matter moved? | no | yes, and DC changes it
row: When heated | conducts less | conducts more
```

The conductivity of a solution depends on the electrolyte, the size of its ions and their [[solvation]], the solvent and its [[viscosity]], the concentration and the temperature.

<aside class="side-note"><b>Side note:</b> Small ions are not always fast. Li⁺ holds a large coat of water and drags it along, so it moves more slowly than K⁺.</aside>

```ng-explain
id: metal-hot-solution-hot
prompt: In three lines, explain why heating lowers the conductivity of a copper wire but raises that of salt water.
lines: 3
answer: In copper the carriers are electrons; on heating, the metal ions vibrate more and scatter them, so conductivity falls. In salt water the carriers are ions; on heating, the water becomes less viscous and the ions move faster, so conductivity rises.
```

**In one breath:** Metals conduct by electrons and worsen on heating; solutions conduct by ions, improve on heating, and are changed by direct current.

## Conductivity and the cell constant

*NCERT 2.4, 2.4.1 · Figs. 2.4, 2.5 · Table 2.3 · Example 2.5 · Exercise 2.9*

For a wire, $R=\rho\,\dfrac{l}{A}$, where $\rho$ is the [[resistivity]]. Chemists prefer the inverses: **conductance** $G=\dfrac1R$, in siemens (S), and **[[conductivity]]** $\kappa=\dfrac1\rho$. It is the conductance of a column of unit length and unit area.

Direct current would electrolyse a solution, so we use AC. The solution is held between two platinum plates in a **conductivity cell**, one arm of a Wheatstone bridge.

```ng-figure
id: conductivity-cell
title: A conductivity cell
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Conductivity cell: two platinum plates of area A a distance l apart in the solution" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,60V196H250V60"/><rect x="71" y="84" width="178" height="111" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M70,84H250" stroke-width="1"/><rect x="108" y="108" width="7" height="60" fill="currentColor" fill-opacity="0.75" stroke="none"/><rect x="205" y="108" width="7" height="60" fill="currentColor" fill-opacity="0.75" stroke="none"/><rect x="116" y="108" width="88" height="60" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M111,108V24H142M209,108V24H178"/><circle cx="160" cy="24" r="18"/><path d="M150,24q5,-9 10,0t10,0"/><path d="M140,180L124.0,180.0"/><path d="M117,180L124.0,176.6L124.0,183.4Z" fill="currentColor" stroke="none"/><path d="M180,180L196.0,180.0"/><path d="M203,180L196.0,183.4L196.0,176.6Z" fill="currentColor" stroke="none"/><text x="160" y="185" text-anchor="middle" fill="currentColor" stroke="none">l</text><text x="226" y="30" text-anchor="start" fill="currentColor" stroke="none">AC source and</text><text x="226" y="47" text-anchor="start" fill="currentColor" stroke="none">bridge</text><path d="M216,138L262,138" stroke-dasharray="2 3" stroke-width="1"/><text x="266" y="134" text-anchor="start" fill="currentColor" stroke="none">plate of</text><text x="266" y="151" text-anchor="start" fill="currentColor" stroke="none">area A</text><text x="160" y="132" text-anchor="middle" fill="currentColor" stroke="none">column of</text><text x="160" y="149" text-anchor="middle" fill="currentColor" stroke="none">solution</text></svg>
caption: The column of solution between the plates acts as the wire: length l, area A.
part: 111, 60 | Lead wires | To the bridge, which is fed with alternating current.
part: 230, 172 | Platinised plate | Platinum coated with platinum black.
part: 90, 140 | Solution outside | Hardly counts: the current runs between the plates.
```

Measuring $l$ and $A$ is unreliable. So we find $\dfrac lA$, the **[[cell constant|cell-constant]]** $G^*$, from a KCl solution whose $\kappa$ is known.

:::formula Conductivity and cell constant
$G^*=\dfrac{l}{A}=R\,\kappa$ (cm$^{-1}$), then $\kappa=\dfrac{G^*}{R}$ for any other solution
:::

<aside class="side-note"><b>Side note:</b> If the size of the column is given, use it. A tube of NaOH solution 40 cm long and 0.785 cm² across has R = 2300 Ω. So G* = 40 ÷ 0.785 = 51 cm⁻¹ and κ = 51 ÷ 2300 = 0.022 S cm⁻¹.</aside>

```ng-fill
id: cell-constant-steps
title: 0.1 M KCl (κ = 0.0129 S cm⁻¹) reads 100 Ω; an unknown reads 430 Ω
cols: Find | Value
row: Cell constant | [[1.29 cm⁻¹]]
row: κ of the unknown | [[0.0030 S cm⁻¹]]
row: The same κ in S m⁻¹ | [[0.30 S m⁻¹]]
```

**In one breath:** Conductivity is cell constant divided by resistance; the constant is found once with standard KCl, using alternating current.

## Molar conductivity: compare mole for mole

*NCERT 2.4.1, Eq. 2.21, 2.22 · Example 2.4 · Exercise 2.8*

To compare electrolytes fairly, count the ions from *one mole*. That is the **[[molar conductivity|molar-conductivity]]**: put plates 1 cm apart, make them large enough to hold all the solution that contains one mole, and read the conductance.

```ng-figure
id: one-mole
title: Same ions, more room
svg:
<svg viewBox="0 0 344 208" role="img" aria-label="The same ten ions between plates one centimetre apart, in a small volume and in a large volume" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="50" y="138" width="70" height="32" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M46,132V170M124,132V170" stroke-width="4"/><path d="M50,170H120" stroke-width="1"/><path d="M50,138H120" stroke-width="1"/><circle cx="60" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="72.5" cy="147" r="5" fill="#E0B400" stroke="none"/><circle cx="85" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="97.5" cy="147" r="5" fill="#E0B400" stroke="none"/><circle cx="110" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="60" cy="161" r="5" fill="#E0B400" stroke="none"/><circle cx="72.5" cy="161" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="85" cy="161" r="5" fill="#E0B400" stroke="none"/><circle cx="97.5" cy="161" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="110" cy="161" r="5" fill="#E0B400" stroke="none"/><rect x="218" y="46" width="70" height="124" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M214,40V170M292,40V170" stroke-width="4"/><path d="M218,170H288" stroke-width="1"/><path d="M218,46H288" stroke-width="1"/><circle cx="230" cy="60" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="262" cy="56" r="5" fill="#E0B400" stroke="none"/><circle cx="276" cy="80" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="242" cy="86" r="5" fill="#E0B400" stroke="none"/><circle cx="228" cy="110" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="260" cy="108" r="5" fill="#E0B400" stroke="none"/><circle cx="278" cy="126" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="240" cy="138" r="5" fill="#E0B400" stroke="none"/><circle cx="264" cy="152" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="162" r="5" fill="#E0B400" stroke="none"/><text x="85" y="122" text-anchor="middle" fill="currentColor" stroke="none">small volume V</text><text x="253" y="24" text-anchor="middle" fill="currentColor" stroke="none">large volume V</text><path d="M66,184L55.0,184.0"/><path d="M48,184L55.0,180.6L55.0,187.4Z" fill="currentColor" stroke="none"/><path d="M104,184L115.0,184.0"/><path d="M122,184L115.0,187.4L115.0,180.6Z" fill="currentColor" stroke="none"/><text x="85" y="188" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 cm</text><path d="M234,184L223.0,184.0"/><path d="M216,184L223.0,180.6L223.0,187.4Z" fill="currentColor" stroke="none"/><path d="M272,184L283.0,184.0"/><path d="M290,184L283.0,187.4L283.0,180.6Z" fill="currentColor" stroke="none"/><text x="253" y="188" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 cm</text><text x="85" y="204" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">crowded</text><text x="253" y="204" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">spread out</text></svg>
caption: The same amount of electrolyte between plates 1 cm apart. In more water the plates must be larger to hold it all.
part: 28, 152 | Plate | Molar conductivity is the conductance of all this solution together: κ × V.
part: 198, 100 | Taller plate | More water, larger V. Each cubic centimetre holds fewer ions, but none are lost.
```

:::formula Molar conductivity
$\Lambda_m=\dfrac{\kappa}{c}$ ; in the usual units $\Lambda_m\,(\text{S cm}^2\,\text{mol}^{-1})=\dfrac{1000\,\kappa\,(\text{S cm}^{-1})}{M\,(\text{mol L}^{-1})}$
:::

:::tip Where the 1000 works
Only with $\kappa$ in S cm$^{-1}$. If the question gives S m$^{-1}$, convert first: 1 S m$^{-1}$ = 0.01 S cm$^{-1}$.
:::

```ng-numerical
id: cell-constant-lambda
title: Cell constant, then molar conductivity
question: A conductivity cell filled with 0.1 M KCl ($\kappa=0.0129$ S cm⁻¹) shows {{R1}} Ω. Filled with a {{c}} M solution of an electrolyte it shows {{R2}} Ω. Find $\Lambda_m$ of the electrolyte.
var: R1 | 60 | 120 | 5
var: R2 | 150 | 600 | 25
var: c | 0.02 | 0.10 | 0.02
let: G = R1*0.0129
let: k = G/R2
answer: 1000*k/c
unit: S cm² mol⁻¹
dp: 1
tol: 2
step: $G^*=R\kappa={{R1}}\times0.0129={{G:4}}$ cm⁻¹
step: $\kappa=\dfrac{G^*}{R}=\dfrac{ {{G:4}} }{ {{R2}} }={{k:6}}$ S cm⁻¹
step: $\Lambda_m=\dfrac{1000\kappa}{M}=$ **{{1000*k/c:1}} S cm² mol⁻¹**
```

**In one breath:** Molar conductivity divides conductivity by concentration: the conducting power of all the ions from one mole.

## Dilute it: one falls, the other rises

*NCERT 2.4.2 · Table 2.3 · Intext 2.7 · Exercise 2.7*

```ng-figure
id: dilute-bars
title: Potassium chloride, diluted ten times and ten times again
svg:
<svg viewBox="0 0 344 204" role="img" aria-label="Conductivity and molar conductivity of potassium chloride at 1, 0.1 and 0.01 molar" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="48.7" width="32" height="111.3" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><text x="40" y="42.7" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.111</text><text x="40" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1</text><rect x="70" y="147.1" width="32" height="12.9" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><text x="86" y="141.1" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.013</text><text x="86" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.1</text><rect x="116" y="158.59" width="32" height="1.5" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><text x="132" y="152.59" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.0014</text><text x="132" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.01</text><path d="M18,160H154"/><text x="86" y="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">κ falls</text><rect x="204" y="73.186" width="32" height="86.814" fill="#E0B400" fill-opacity="0.8" stroke="none"/><text x="220" y="67.186" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">111</text><text x="220" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1</text><rect x="250" y="59.38" width="32" height="100.62" fill="#E0B400" fill-opacity="0.8" stroke="none"/><text x="266" y="53.38" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">129</text><text x="266" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.1</text><rect x="296" y="50.02" width="32" height="109.98" fill="#E0B400" fill-opacity="0.8" stroke="none"/><text x="312" y="44.02" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">141</text><text x="312" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">0.01</text><path d="M198,160H334"/><text x="266" y="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Λm rises</text><text x="86" y="195" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">KCl, mol per litre</text><text x="266" y="195" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">KCl, mol per litre</text></svg>
caption: Measured values at 298 K. κ in S cm⁻¹, Λm in S cm² mol⁻¹.
part: 40, 110 | κ at 1 M | Many ions in each cubic centimetre.
part: 86, 110 | κ at 0.1 M | About ten times fewer ions, so about a tenth.
part: 312, 110 | Λm at 0.01 M | One mole's ions now conduct better than before.
```

**[[Dilute|dilution]]** a solution and its conductivity **falls**, for every electrolyte: there are fewer ions in each cubic centimetre. Molar conductivity **rises**. In $\Lambda_m=\kappa V$, the volume holding one mole grows faster than $\kappa$ falls.

```ng-video
id: watch-dilution
title: Variation of conductivity with dilution- Part 2 | Electrochemistry | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=v2OAfI4C87o
channel: Khan Academy India - English
note: Then write two lines on paper: what happens to κ and what happens to Λm when a solution is diluted, each with its reason.
```

```ng-explain
id: kappa-down-lambda-up
prompt: In three lines, explain how κ can fall while Λm rises when the same solution is diluted.
lines: 3
answer: κ counts the ions in one cubic centimetre, and dilution leaves fewer of them there. Λm counts all the ions from one mole, however much water holds them. None are lost, and they move more freely (strong) or become more numerous (weak), so Λm rises.
```

**In one breath:** On dilution κ falls because ions are spread out; Λm rises because it follows the whole mole, wherever its ions are.

## Strong and weak electrolytes on one graph

*NCERT 2.4.2 · Fig. 2.6 · Example 2.6 · Exercise 2.10*

A **strong electrolyte** such as KCl is always fully ionised. Dilution only moves the ions apart, so they drag on each other less: a small, regular rise.

:::formula Molar conductivity of a strong electrolyte
$\Lambda_m=\Lambda_m^\circ-A\sqrt{c}$ : a straight line of slope $-A$

$\Lambda_m^\circ$ = limiting molar conductivity (concentration → 0); $A$ depends on the type of electrolyte (1-1, 2-1, 2-2), the solvent and the temperature.
:::

A **weak electrolyte** such as ethanoic acid is only slightly ionised. Dilution makes more molecules split, so one mole gives more ions and $\Lambda_m$ shoots up at low concentration.

<figure class="fig" id="lambda-sqrt-c">
<svg viewBox="0 0 320 195" role="img" aria-label="Molar conductivity against square root of concentration for a strong and a weak electrolyte" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M45,20 V170 H290"/><path d="M47.5,24.3L45,20L42.5,24.3" stroke-width="1"/><path d="M285.7,172.5L290,170L285.7,167.5" stroke-width="1"/><path d="M45,48L270,82" stroke="#E0B400" stroke-width="2.5"/><path d="M50,22 Q56,150 270,158"/><circle cx="45" cy="48" r="2.5" fill="currentColor"/>
<g fill="currentColor" stroke="none"><text x="167.5" y="186" text-anchor="middle">√c →</text><text x="33" y="95" text-anchor="middle" transform="rotate(-90 33 95.0)">Λ<tspan dy="3" font-size="8">m</tspan></text><text x="40" y="51" text-anchor="end" font-size="9">Λ<tspan dy="3" font-size="8">m</tspan><tspan dy="-3">°</tspan></text><text x="200" y="62" text-anchor="middle">KCl (strong)</text><text x="215" y="128" text-anchor="middle">CH<tspan dy="3" font-size="8">3</tspan><tspan dy="-3">COOH (weak)</tspan></text></g>
</svg>
<figcaption>Strong electrolyte: a straight line that can be extended to the axis to read Λm°. Weak electrolyte: rises steeply at low concentration, so it cannot be extrapolated.</figcaption>
</figure>

```ng-draw
id: draw-lambda-graph
title: Sketch Λm against √c for KCl and CH₃COOH
svg: ref: notes#lambda-sqrt-c
time: 3
```

For KCl you can [[extend|extrapolate]] the line to $c=0$ and read $\Lambda_m^\circ$. For ethanoic acid the curve is too steep.

```ng-graph
id: lambda-graph
title: Dilute it and watch Λm
x: √c (mol L⁻¹)^½ | 0 | 0.35
y: Λm (S cm² mol⁻¹) | 0 | 420
curve: KCl (strong) | L0 - A*x
curve: CH₃COOH (weak) | 390.5*(sqrt(k^2*1e-10 + 4*k*1e-5*x^2) - k*1e-5)/(2*x^2)
slider: A | slope $A$ | 40 | 150 | 1 | 94
slider: L0 | KCl $\Lambda_m^\circ$ | 120 | 160 | 1 | 150
slider: k | weak acid $K_a$ (×10⁻⁵) | 0.5 | 5 | 0.1 | 1.8
preset: Real values | A=94, L0=150, k=1.8
note: The strong line can be extended to $\sqrt c=0$ to read $\Lambda_m^\circ$. The weak curve shoots up only at very low concentration, which is why its $\Lambda_m^\circ$ comes from Kohlrausch's law instead. Drag on the graph: at $\sqrt c=0.1$ the weak acid gives about 16 S cm² mol⁻¹.
```

<aside class="side-note"><b>Side note:</b> Two points fix the line. If Λm is 147.1 at √c = 0.030 and 148.0 at √c = 0.020, then A = 0.9 ÷ 0.010 = 90, and Λm° = 148.0 + 90 × 0.020 = 149.8 S cm² mol⁻¹.</aside>

```ng-fill
id: strong-or-weak
title: Strong or weak?
cols: What you see | Which kind
row: A straight line against √c | [[strong]]
row: More ions form on dilution | [[weak]]
row: Λm° read from the graph | [[strong]]
row: Λm° found from other salts | [[weak]]
```

**In one breath:** Strong: gentle straight line, ions only become freer; weak: steep curve, more ions form, and it cannot be extended to zero.

## Kohlrausch: every ion brings its own share

*NCERT 2.4.2 · Table 2.4 · Examples 2.7, 2.8*

Swap $\ce{Na+}$ for $\ce{K+}$ in any salt and $\Lambda_m^\circ$ rises by about 23.4, whether the partner is chloride, bromide or iodide. At infinite dilution an ion does not care who its partner is.

**Kohlrausch's law of independent migration of ions:** the limiting molar conductivity of an electrolyte is the sum of the individual contributions of its cation and anion.

:::formula Kohlrausch's law
$\Lambda_m^\circ=\nu_+\lambda_+^\circ+\nu_-\lambda_-^\circ$ ($\nu$ = number of each ion in the formula)
:::

For a weak acid, add and subtract strong electrolytes until only its own ions are left.

```ng-figure
id: ion-blocks
title: Building ethanoic acid from three strong electrolytes
svg:
<svg viewBox="0 0 344 196" role="img" aria-label="Limiting molar conductivities drawn as blocks: hydrochloric acid plus sodium ethanoate minus sodium chloride leaves ethanoic acid" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="68" y="29" text-anchor="end" fill="currentColor" stroke="none">HCl</text><rect x="76" y="12" width="202.768" height="24" class="uf" fill="currentColor" fill-opacity="0.35"/><text x="177.384" y="28" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">H⁺ 349.6</text><rect x="278.768" y="12" width="44.254" height="24" stroke-dasharray="3 3"/><text x="300.895" y="28" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cl⁻</text><text x="68" y="67" text-anchor="end" fill="currentColor" stroke="none">+ NaAc</text><rect x="76" y="50" width="23.722" height="24" fill="#E0B400" fill-opacity="0.75"/><text x="87.861" y="66" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Ac⁻</text><rect x="99.722" y="50" width="29.058" height="24" stroke-dasharray="3 3"/><text x="114.251" y="66" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Na⁺</text><text x="68" y="105" text-anchor="end" fill="currentColor" stroke="none">− NaCl</text><rect x="76" y="88" width="44.254" height="24" stroke-dasharray="3 3"/><text x="98.127" y="104" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cl⁻</text><rect x="120.254" y="88" width="29.058" height="24" stroke-dasharray="3 3"/><text x="134.783" y="104" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Na⁺</text><path d="M14,126H330"/><text x="68" y="157" text-anchor="end" fill="currentColor" stroke="none">= HAc</text><rect x="76" y="140" width="202.768" height="24" class="uf" fill="currentColor" fill-opacity="0.35"/><text x="177.384" y="156" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">H⁺ 349.6</text><rect x="278.768" y="140" width="23.722" height="24" fill="#E0B400" fill-opacity="0.75"/><text x="290.629" y="156" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Ac⁻</text><text x="200" y="184" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">349.6 + 40.9 = 390.5</text><text x="172" y="67" text-anchor="start" fill="currentColor" stroke="none" font-size="11">dashed blocks cancel</text></svg>
caption: Lengths to scale; Ac⁻ stands for ethanoate. 425.9 + 91.0 − 126.4 = 390.5 S cm² mol⁻¹.
part: 120, 24 | H⁺ | By far the longest block. H⁺ is handed on from one water molecule to the next, so it seems to race ahead.
part: 217, 100 | Subtract NaCl | Takes away exactly the two ions we do not want.
```

```ng-fill
id: add-the-ions
title: Add the ions (λ°: K⁺ 73.5, Mg²⁺ 106.0, Cl⁻ 76.3, SO₄²⁻ 160.0, H⁺ 349.6, OH⁻ 199.1)
cols: Electrolyte | Λm° (S cm² mol⁻¹)
row: KCl | [[149.8]]
row: $\ce{MgCl2}$ | [[258.6 (chloride counts twice)]]
row: $\ce{K2SO4}$ | [[307.0 (potassium counts twice)]]
row: Water, from HCl + NaOH − NaCl | [[548.7]]
```

```ng-video
id: watch-kohlrausch
title: Kohlrausch's law of independent migration | Electrochemistry | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=ExoR98GwjSs
channel: Khan Academy India - English
note: Then write, without looking, how $\Lambda^\circ$ of ethanoic acid is found from three strong electrolytes, and say which ion contributions cancel.
```

**In one breath:** At infinite dilution each ion adds its own fixed share, so a weak acid's Λm° comes from adding and subtracting strong electrolytes.

## Measuring how weak a weak acid is

*NCERT 2.4.2, Eq. 2.26, 2.27 · Example 2.9 · Intext 2.9 · Exercise 2.11*

At infinite dilution every molecule has split. At any other concentration only a fraction has: the ratio of the two readings.

:::formula Degree of dissociation of a weak electrolyte
$\alpha=\dfrac{\Lambda_m}{\Lambda_m^\circ}$ , then $K_a=\dfrac{c\,\alpha^2}{1-\alpha}$
:::

:::skeleton Worked example: Kohlrausch's law, $\alpha$ and $K_a$
*$\Lambda_m^\circ$ for $\ce{CH3COONa}$, $\ce{HCl}$ and $\ce{NaCl}$ are 91.0, 425.9 and 126.4 S cm$^2$ mol$^{-1}$. A 0.010 M solution of ethanoic acid has $\Lambda_m=16.3$ S cm$^2$ mol$^{-1}$. Find $\alpha$ and $K_a$.*

$\Lambda^\circ_{\ce{CH3COOH}}=91.0+425.9-126.4=390.5$ S cm$^2$ mol$^{-1}$ [1]

$\alpha=\dfrac{16.3}{390.5}=$ **0.042** [1]

$K_a=\dfrac{0.010\times(0.0417)^2}{1-0.0417}=$ **$1.8\times10^{-5}$** [1]
:::

```ng-numerical
id: alpha-from-lambda
title: Degree of dissociation and Ka of a weak acid
question: For a weak acid HA, $\Lambda_m^\circ=390.5$ S cm² mol⁻¹. A {{c}} M solution has $\Lambda_m={{L}}$ S cm² mol⁻¹. Find the degree of dissociation $\alpha$.
var: c | 0.005 | 0.050 | 0.005
var: L | 5 | 40 | 0.5
let: a = L/390.5
answer: a
dp: 4
tol: 2
step: $\alpha=\dfrac{\Lambda_m}{\Lambda_m^\circ}=\dfrac{ {{L}} }{390.5}=$ **{{a:4}}**
step: $K_a=\dfrac{c\alpha^2}{1-\alpha}=$ {{1e5*c*a*a/(1-a):2}} $\times10^{-5}$
```

**In one breath:** The degree of dissociation is Λm divided by Λm°, and Ka follows from cα²/(1 − α).

## Electrolysis: electrons are a reactant

*NCERT 2.5 · Example 2.10 · Intext 2.10, 2.12 · Exercises 2.12 to 2.16*

In [[electrolysis]] an outside source forces ions to be discharged. Treat electrons as a reactant that you measure in coulombs. One mole of them carries $6.022\times10^{23}\times1.602\times10^{-19}=96487$ C, one **[[faraday]]**.

- **Faraday's first law:** the amount of chemical change at an electrode is proportional to the quantity of electricity passed.
- **Faraday's second law:** the same charge liberates masses in proportion to the equivalent masses (molar mass ÷ electrons per ion).

```ng-figure
id: count-electrons
title: Six electrons, three metals
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="Six electrons deposit six silver atoms, three copper atoms or two aluminium atoms" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="60" y="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Ag⁺</text><circle cx="40" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M37,38H43" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="60" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M57,38H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="80" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M77,38H83" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="40" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M37,56H43" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="60" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M57,56H63" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="80" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M77,56H83" stroke="#1a1a1a" stroke-width="1.4"/><path d="M60,68L60.0,85.0"/><path d="M60,92L56.6,85.0L63.4,85.0Z" fill="currentColor" stroke="none"/><circle cx="34" cy="110" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="60" cy="110" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="86" cy="110" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="34" cy="138" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="60" cy="138" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="86" cy="138" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="60" y="172" text-anchor="middle" fill="currentColor" stroke="none">6 Ag atoms</text><text x="60" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 F: 108 g</text><text x="172" y="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Cu²⁺</text><circle cx="152" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M149,38H155" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="172" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M169,38H175" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="192" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M189,38H195" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="152" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M149,56H155" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="172" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M169,56H175" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="192" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M189,56H195" stroke="#1a1a1a" stroke-width="1.4"/><path d="M172,68L172.0,85.0"/><path d="M172,92L168.6,85.0L175.4,85.0Z" fill="currentColor" stroke="none"/><circle cx="146" cy="124" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="172" cy="124" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="198" cy="124" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="172" y="172" text-anchor="middle" fill="currentColor" stroke="none">3 Cu atoms</text><text x="172" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 F: 31.75 g</text><text x="284" y="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Al³⁺</text><circle cx="264" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M261,38H267" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="284" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M281,38H287" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="304" cy="38" r="6" fill="#E0B400" stroke="none"/><path d="M301,38H307" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="264" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M261,56H267" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="284" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M281,56H287" stroke="#1a1a1a" stroke-width="1.4"/><circle cx="304" cy="56" r="6" fill="#E0B400" stroke="none"/><path d="M301,56H307" stroke="#1a1a1a" stroke-width="1.4"/><path d="M284,68L284.0,85.0"/><path d="M284,92L280.6,85.0L287.4,85.0Z" fill="currentColor" stroke="none"/><circle cx="270" cy="124" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="298" cy="124" r="11" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="284" y="172" text-anchor="middle" fill="currentColor" stroke="none">2 Al atoms</text><text x="284" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 F: 9 g</text></svg>
caption: The same electrons deposit six silver atoms, three copper atoms or two aluminium atoms. That is the second law.
part: 98, 56 | One each | Ag⁺ needs one electron: 108 g for each faraday.
part: 210, 56 | Two each | Cu²⁺ needs two: half a mole, 31.75 g.
part: 322, 56 | Three each | Al³⁺ needs three: a third of a mole, 9 g.
```

:::formula Faraday's laws of electrolysis
$Q=It$ ($I$ in amperes, $t$ in seconds, $Q$ in coulombs)

$m=\dfrac{M\,I\,t}{n\,F}$ ($M$ = molar mass, $n$ = electrons per ion)
:::

```ng-video
id: watch-faraday-first-law
title: Faraday's First law of Electrolysis | Electrochemistry | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=sLq6DoNwn3g
channel: Khan Academy India - English
note: Then work out on paper the mass of copper deposited by 2 A for 30 minutes from $\ce{CuSO4}$, with every step and unit.
```

```ng-numerical
id: faraday-silver
title: Faraday's first law with fresh numbers
question: A current of {{I}} A is passed through silver nitrate solution for {{t}} minutes. What mass of silver is deposited? (Ag = 108 g mol⁻¹, $F$ = 96500 C mol⁻¹)
var: I | 0.5 | 3.0 | 0.5
var: t | 10 | 60 | 5
let: Q = I*t*60
answer: 108*Q/96500
unit: g
dp: 2
step: $Q=It={{I}}\times{{t}}\times60={{Q}}$ C (time in seconds)
step: $\ce{Ag+ + e- -> Ag}$, so $n=1$
step: $m=\dfrac{MQ}{nF}=\dfrac{108\times{{Q}}}{1\times96500}$
step: $m=$ **{{108*Q/96500:2}} g**
```

```ng-fill
id: how-many-faradays
title: How many faradays for one mole?
cols: Change | Faradays
row: $\ce{Al^3+}$ → Al | [[3]]
row: $\ce{MnO4-}$ → $\ce{Mn^2+}$ | [[5]]
row: $\ce{Cr2O7^2-}$ → $\ce{2Cr^3+}$ | [[6]]
row: $\ce{H2O}$ → $\ce{O2}$ (½ mol) | [[2]]
row: $\ce{FeO}$ → $\ce{Fe2O3}$ (½ mol) | [[1]]
```

**In one breath:** Charge divided by F gives moles of electrons; divide by the electrons each ion needs and you have moles of product.

## Who is discharged first?

*NCERT 2.5.1 · Intext 2.11 · Exercise 2.18*

Molten sodium chloride gives sodium and chlorine. In water there is a queue at each electrode, and the ladder decides it.

- **Cathode:** the highest reduction potential goes first. Water wins over $\ce{Na+}$: $\ce{2H2O + 2e- -> H2 + 2OH-}$.
- **Anode:** the lowest reduction potential should be oxidised first. On paper that is water. But forming $\ce{O2}$ is slow and needs extra voltage, the **[[overpotential]]**, so chlorine comes off instead.

```ng-figure
id: who-goes-first
title: The queue in salt water
svg:
<svg viewBox="0 0 344 236" role="img" aria-label="Competition at each electrode when aqueous sodium chloride is electrolysed" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="86" y="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">cathode (−)</text><text x="86" y="34" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">highest E° is reduced</text><text x="262" y="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">anode (+)</text><text x="262" y="34" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">lowest E° is oxidised</text><path d="M172,10V226" stroke-width="1" stroke-dasharray="3 4"/><path d="M20,72H150" stroke="#E0B400" stroke-width="2.6"/><text x="20" y="64" text-anchor="start" fill="currentColor" stroke="none">water → H₂</text><text x="150" y="64" text-anchor="end" fill="currentColor" stroke="none">−0.83</text><path d="M20,196H150"/><text x="20" y="188" text-anchor="start" fill="currentColor" stroke="none">Na⁺ → Na</text><text x="150" y="188" text-anchor="end" fill="currentColor" stroke="none">−2.71</text><text x="85" y="92" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">wins easily</text><path d="M196,130H330" stroke="#E0B400" stroke-width="2.6"/><text x="196" y="122" text-anchor="start" fill="currentColor" stroke="none">Cl⁻ → Cl₂</text><text x="330" y="122" text-anchor="end" fill="currentColor" stroke="none">1.36</text><path d="M196,178H330"/><text x="196" y="196" text-anchor="start" fill="currentColor" stroke="none">water → O₂</text><text x="330" y="196" text-anchor="end" fill="currentColor" stroke="none">1.23</text><path d="M196,74H330" stroke-dasharray="5 4"/><text x="196" y="66" text-anchor="start" fill="currentColor" stroke="none">O₂ in practice</text><path d="M337,178L337.0,83.0" stroke-width="1.2"/><path d="M337,76L340.4,83.0L333.6,83.0Z" fill="currentColor" stroke="none"/><text x="263" y="216" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">overpotential lifts O₂</text><text x="263" y="230" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">above chlorine</text></svg>
caption: Gold lines show what is discharged. The solution is left with Na⁺ and OH⁻: sodium hydroxide. Heights are not to scale.
part: 24, 90 | Cathode winner | Water is much easier to reduce than Na⁺, so H₂ comes off.
part: 216, 150 | Anode winner | Cl⁻ is oxidised because O₂ needs extra voltage.
```

**The electrode can join in.** Platinum and graphite only pass electrons. A copper anode in copper sulphate dissolves, $\ce{Cu -> Cu^2+ + 2e-}$, and pure copper grows on the cathode; that is how copper is refined. Metals low on the ladder (Na, Mg, Al) are made by electrolysing molten compounds, since water would be reduced first.

**So does concentration.** Dilute sulphuric acid gives $\ce{O2}$ at the anode; concentrated acid gives peroxodisulphate, $\ce{S2O8^2-}$.

```ng-video
id: watch-aqueous-nacl
title: Electrolysis of aqueous NaCl| Electrochemistry | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=DdR7Y34haoA
channel: Khan Academy India - English
note: Then write the two electrode reactions for aqueous NaCl and one line on why sodium is not formed.
```

```ng-fill
id: products-of-electrolysis
title: Name both products
cols: Solution, electrodes | Cathode | Anode
row: $\ce{AgNO3}$, silver | [[Ag]] | [[Ag dissolves]]
row: $\ce{AgNO3}$, platinum | [[Ag]] | [[O₂]]
row: Dilute $\ce{H2SO4}$, platinum | [[H₂]] | [[O₂]]
row: $\ce{CuCl2}$, platinum | [[Cu]] | [[Cl₂]]
```

**In one breath:** At the cathode the highest reduction potential wins; at the anode the lowest, unless overpotential holds oxygen back or the electrode itself dissolves.

## Cells you use once

*NCERT 2.6.1 · Figs. 2.8, 2.9 · Exercise 2.6*

A battery is a galvanic cell packed for use. **Primary batteries** run once.

```ng-figure
id: dry-cell
title: Inside a dry cell
svg:
<svg viewBox="0 0 344 240" role="img" aria-label="Section through a dry cell: zinc can, paste, manganese dioxide mixture and graphite rod" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="44" width="124" height="176" rx="6" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="56" y="44" width="104" height="166" fill="currentColor" fill-opacity="0.08" stroke-width="1"/><rect x="74" y="62" width="68" height="136" fill="currentColor" fill-opacity="0.3" stroke-width="1"/><rect x="98" y="26" width="20" height="160" fill="#E0B400" fill-opacity="0.75"/><rect x="94" y="18" width="28" height="10" fill="currentColor" stroke="none"/><path d="M122,23L192,23" stroke-dasharray="2 3" stroke-width="1"/><text x="196" y="27" text-anchor="start" fill="currentColor" stroke="none">metal cap (+)</text><path d="M118,76L192,64" stroke-dasharray="2 3" stroke-width="1"/><text x="196" y="68" text-anchor="start" fill="currentColor" stroke="none">graphite rod: cathode</text><path d="M142,110L192,108" stroke-dasharray="2 3" stroke-width="1"/><text x="196" y="104" text-anchor="start" fill="currentColor" stroke="none">MnO₂ and</text><text x="196" y="120" text-anchor="start" fill="currentColor" stroke="none">carbon powder</text><path d="M151,156L192,154" stroke-dasharray="2 3" stroke-width="1"/><text x="196" y="150" text-anchor="start" fill="currentColor" stroke="none">moist NH₄Cl</text><text x="196" y="166" text-anchor="start" fill="currentColor" stroke="none">and ZnCl₂ paste</text><path d="M166,204L192,204" stroke-dasharray="2 3" stroke-width="1"/><text x="196" y="208" text-anchor="start" fill="currentColor" stroke="none">zinc can: anode (−)</text></svg>
caption: The Leclanché cell of torches and clocks, about 1.5 V.
part: 51, 90 | Zinc can | Holds everything and is the anode: Zn → Zn²⁺ + 2e⁻.
part: 65, 180 | Paste | NH₄Cl and ZnCl₂. The ammonia formed is held as [Zn(NH₃)₄]²⁺.
part: 86, 140 | Black mixture | MnO₂ is reduced here; carbon powder helps it conduct.
```

Manganese goes from +4 to +3:

$$\begin{gathered}\ce{MnO2 + NH4+ + e-}\\ \ce{-> MnO(OH) + NH3}\end{gathered}$$

The **mercury cell** of watches and hearing aids has a zinc [[amalgam]] anode and a paste of $\ce{HgO}$ and carbon, in $\ce{KOH}$ with $\ce{ZnO}$. Add its two halves and the $\ce{OH-}$ ions cancel:

$$\ce{Zn(Hg) + HgO -> ZnO + Hg}$$

Nothing dissolved appears, so $Q$ never changes and the voltage stays at 1.35 V for life.

<aside class="side-note"><b>Side note:</b> Heart pacemakers have long run on a lithium–iodine primary cell: about 2.8 V, sealed for life, and lasting many years because it draws only microamps. When it runs low the whole pacemaker is replaced in a small operation.</aside>

```ng-explain
id: dry-cell-voltage-falls
prompt: In three lines, explain why a dry cell's voltage falls as it is used, but a mercury cell's does not.
lines: 3
answer: In a dry cell the ions in the paste change in concentration as it works, so by the Nernst equation the voltage falls. In a mercury cell the overall reaction has only solids and a liquid, no dissolved ions, so nothing in Q changes and the voltage stays at 1.35 V.
```

**In one breath:** Primary cells are used once; the mercury cell stays at 1.35 V because no dissolved ion appears in its overall reaction.

## Cells you can recharge

*NCERT 2.6.2 · Figs. 2.10, 2.11 · Intext 2.13*

**Secondary batteries** can be run backwards, because their products stay on the plates.

```ng-figure
id: lead-battery
title: A lead storage battery at work
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="Lead storage battery on discharge: both plates turn to lead sulphate" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M84,66V206H260V66"/><rect x="85" y="90" width="174" height="115" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M84,90H260" stroke-width="1"/><rect x="116" y="48" width="20" height="140" fill="currentColor" fill-opacity="0.35"/><rect x="208" y="48" width="20" height="140" fill="#E0B400" fill-opacity="0.7"/><path d="M126,48V22H156M188,22H218V48"/><circle cx="172" cy="22" r="15"/><path d="M162,12L182,32M182,12L162,32" stroke-width="1"/><path d="M128,12L145.0,12.0"/><path d="M152,12L145.0,15.4L145.0,8.6Z" fill="currentColor" stroke="none"/><text x="120" y="15" text-anchor="end" fill="currentColor" stroke="none" font-size="11">e⁻</text><text x="78" y="42" text-anchor="end" fill="currentColor" stroke="none">Pb</text><text x="78" y="58" text-anchor="end" fill="currentColor" stroke="none">anode (−)</text><text x="266" y="42" text-anchor="start" fill="currentColor" stroke="none">PbO₂</text><text x="266" y="58" text-anchor="start" fill="currentColor" stroke="none">cathode (+)</text><text x="172" y="120" text-anchor="middle" fill="currentColor" stroke="none">38%</text><text x="172" y="137" text-anchor="middle" fill="currentColor" stroke="none">H₂SO₄</text><path d="M154,160L145.0,160.0"/><path d="M138,160L145.0,156.6L145.0,163.4Z" fill="currentColor" stroke="none"/><path d="M190,160L199.0,160.0"/><path d="M206,160L199.0,163.4L199.0,156.6Z" fill="currentColor" stroke="none"/><text x="172" y="164" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">SO₄²⁻</text><path d="M116,176L82,176" stroke-dasharray="2 3" stroke-width="1"/><text x="78" y="172" text-anchor="end" fill="currentColor" stroke="none" font-size="11">grey coat of</text><text x="78" y="186" text-anchor="end" fill="currentColor" stroke="none" font-size="11">PbSO₄</text><path d="M228,176L262,176" stroke-dasharray="2 3" stroke-width="1"/><text x="266" y="172" text-anchor="start" fill="currentColor" stroke="none" font-size="11">PbSO₄ coat</text><text x="266" y="186" text-anchor="start" fill="currentColor" stroke="none" font-size="11">here too</text></svg>
caption: One cell on discharge. Both plates end up coated with the same solid, PbSO₄.
part: 126, 74 | Lead plate | Pb is oxidised to PbSO₄: the anode while the battery is in use.
part: 218, 74 | Lead dioxide grid | PbO₂ is reduced to PbSO₄: the cathode while in use.
part: 240, 122 | Acid | Sulphuric acid is used up and water is formed, so the density falls.
```

:::formula Lead storage battery
Anode: $\ce{Pb + SO4^2- -> PbSO4 + 2e-}$

Cathode: $\begin{gathered}\ce{PbO2 + SO4^2- + 4H+}\\ \text{+ }\ce{2e-}\\ \ce{-> PbSO4 + 2H2O}\end{gathered}$

Overall (discharge): $\begin{gathered}\ce{Pb + PbO2 + 2H2SO4}\\ \ce{-> 2PbSO4 + 2H2O}\end{gathered}$
:::

A mechanic checks the charge by the density of the acid. **On charging every arrow turns round:** $\ce{PbSO4}$ becomes $\ce{Pb}$ on one plate and $\ce{PbO2}$ on the other, and the acid grows strong again.

The **nickel–cadmium cell** lasts longer but costs more:

$$\begin{gathered}\ce{Cd + 2Ni(OH)3}\\ \ce{-> CdO + 2Ni(OH)2 + H2O}\end{gathered}$$

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/JonBruner/status/1993811646763159586">CT scans inside a power bank</a> · Jon Bruner (@JonBruner), 2025. X-ray slices show the cells, electrodes and wiring inside a real battery pack. Sketch one cylindrical cell on paper and label anode, cathode and separator. <i>Opens X in a new tab.</i></aside>

```ng-video
id: watch-lead-battery
title: Lead storage battery | Grade 12 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=pK7FPR2bZXQ
channel: Khan Academy India - English
note: Then write the three discharge equations from memory and turn every arrow round for charging.
```

```ng-fill
id: battery-facts
title: Which cell is which?
cols: Cell | Anode | Recharge?
row: Dry (Leclanché) cell | [[zinc can]] | [[no]]
row: Mercury cell | [[zinc amalgam]] | [[no]]
row: Lead storage battery | [[lead]] | [[yes]]
row: Nickel–cadmium cell | [[cadmium]] | [[yes]]
```

**In one breath:** Both plates of a lead battery become PbSO₄ and the acid thins; charging reverses it all.

## Fuel cells: burn without a flame

*NCERT 2.7, The Hydrogen Economy · Fig. 2.12 · Intext 2.14*

A thermal power plant turns only about 40% of a fuel's energy into electricity. A **[[fuel cell|fuel-cell]]** skips the heat. It is a galvanic cell fed all the time with fuel and oxygen, and reaches about 70%.

```ng-figure
id: fuel-cell-parts
title: Hydrogen–oxygen fuel cell
svg:
<svg viewBox="0 0 344 232" role="img" aria-label="Hydrogen oxygen fuel cell with porous electrodes and an alkaline electrolyte" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="108" y="68" width="20" height="128" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="216" y="68" width="20" height="128" fill="#E0B400" fill-opacity="0.7"/><rect x="129" y="68" width="86" height="128" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M128,68H216M128,196H216"/><path d="M118,68V26H156M188,26H226V68"/><circle cx="172" cy="26" r="15"/><path d="M162,16L182,36M182,16L162,36" stroke-width="1"/><path d="M122,16L143.0,16.0"/><path d="M150,16L143.0,19.4L143.0,12.6Z" fill="currentColor" stroke="none"/><text x="116" y="19" text-anchor="end" fill="currentColor" stroke="none" font-size="11">e⁻</text><path d="M48,96L97.0,96.0"/><path d="M104,96L97.0,99.4L97.0,92.6Z" fill="currentColor" stroke="none"/><text x="12" y="100" text-anchor="start" fill="currentColor" stroke="none">H₂ in</text><path d="M296,96L247.0,96.0"/><path d="M240,96L247.0,92.6L247.0,99.4Z" fill="currentColor" stroke="none"/><text x="302" y="100" text-anchor="start" fill="currentColor" stroke="none">O₂ in</text><path d="M104,176L55.0,176.0"/><path d="M48,176L55.0,172.6L55.0,179.4Z" fill="currentColor" stroke="none"/><text x="2" y="180" text-anchor="start" fill="currentColor" stroke="none">water</text><path d="M204,132L149.0,132.0" stroke="#E0B400" stroke-width="2.6"/><path d="M142,132L149.0,128.6L149.0,135.4Z" fill="#E0B400" stroke="none"/><text x="172" y="122" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">OH⁻</text><text x="172" y="162" text-anchor="middle" fill="currentColor" stroke="none">conc.</text><text x="172" y="178" text-anchor="middle" fill="currentColor" stroke="none">NaOH</text><text x="98" y="216" text-anchor="middle" fill="currentColor" stroke="none">anode (−)</text><text x="246" y="216" text-anchor="middle" fill="currentColor" stroke="none">cathode (+)</text></svg>
caption: Hydroxide ions made at the cathode are used at the anode, so the alkali is not used up.
part: 118, 86 | Anode | Porous carbon with platinum or palladium. H₂ gives up electrons.
part: 226, 154 | Cathode | O₂ takes electrons and water to make OH⁻.
```

:::formula Hydrogen–oxygen fuel cell
Cathode: $\ce{O2 + 2H2O + 4e- -> 4OH-}$

Anode: $\ce{2H2 + 4OH- -> 4H2O + 4e-}$

Overall: $\ce{2H2 + O2 -> 2H2O}$
:::

The metals are [[catalysts|catalyst]]. The only product is water, which Apollo astronauts drank. Methane and methanol can be fuels too.

<aside class="side-note"><b>Side note:</b> Hydrogen could replace coal and oil: this is the “hydrogen economy”. It is clean only if the hydrogen is made cleanly, for example by splitting water with solar electricity.</aside>

```ng-numerical
id: charge-from-hydrogen
title: How much charge from a little hydrogen?
question: A fuel cell uses {{m}} g of hydrogen. How many ampere-hours of charge does it deliver? ($M(\ce{H2})=2$ g mol⁻¹, $F$ = 96500 C mol⁻¹)
var: m | 1 | 20 | 1
answer: m*96500/3600
unit: A h
dp: 1
tol: 2
step: Each $\ce{H2}$ gives 2 electrons: moles of electrons $=2\times\dfrac{ {{m}} }{2}={{m}}$ mol
step: $Q={{m}}\times96500={{m*96500}}$ C
step: 1 A h $=3600$ C, so $Q=$ **{{m*96500/3600:1}} A h**
```

**In one breath:** A fuel cell is a galvanic cell fed from outside; it turns combustion straight into electricity, and its only product is water.

## Rusting: a cell on a wet nail

*NCERT 2.8 · Fig. 2.13 · Intext 2.15*

**[[Corrosion|corrosion]]** is a galvanic cell nobody asked for. Under one drop of water, one spot of iron is the anode and another is the cathode. The iron itself is the wire.

```ng-figure
id: wet-iron
title: One drop, a whole cell
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Rusting under a drop of water: iron dissolves at one spot and oxygen is reduced at another" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="132" width="316" height="62" fill="currentColor" fill-opacity="0.16"/><path d="M52,132C70,46 270,46 296,132Z" class="uf" fill="currentColor" fill-opacity="0.14"/><path d="M118,132q22,26 46,0" fill="currentColor" fill-opacity="0.55"/><path d="M141,126L141.0,103.0"/><path d="M141,96L144.4,103.0L137.6,103.0Z" fill="currentColor" stroke="none"/><text x="141" y="88" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path d="M166,152L233.0,152.0" stroke="#E0B400" stroke-width="2.6"/><path d="M240,152L233.0,155.4L233.0,148.6Z" fill="#E0B400" stroke="none"/><text x="203" y="170" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">electrons through iron</text><path d="M262,34L250.9,115.1"/><path d="M250,122L247.6,114.6L254.3,115.5Z" fill="currentColor" stroke="none"/><text x="262" y="24" text-anchor="middle" fill="currentColor" stroke="none">O₂ from air</text><text x="228" y="106" text-anchor="middle" fill="currentColor" stroke="none">H⁺</text><text x="70" y="184" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">anode</text><path d="M88,170L112.4,152.1" stroke-width="1"/><path d="M118,148L114.4,154.9L110.3,149.4Z" fill="currentColor" stroke="none"/><text x="290" y="184" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">cathode</text><path d="M284,170L267.5,142.0" stroke-width="1"/><path d="M264,136L270.5,140.3L264.6,143.8Z" fill="currentColor" stroke="none"/><circle cx="56" cy="127" r="3.4" fill="#E0B400" stroke="none"/><circle cx="64" cy="127" r="3.4" fill="#E0B400" stroke="none"/><circle cx="72" cy="127" r="3.4" fill="#E0B400" stroke="none"/><text x="34" y="92" text-anchor="middle" fill="currentColor" stroke="none">rust</text><path d="M42,98L58,122" stroke-dasharray="2 3" stroke-width="1"/><text x="30" y="152" text-anchor="start" fill="currentColor" stroke="none">iron</text></svg>
caption: Iron is eaten at the anode spot, but rust collects where oxygen is plentiful, often a little way off.
part: 106, 112 | Anode spot | 2Fe → 2Fe²⁺ + 4e⁻ (E° = −0.44 V). A pit forms.
part: 264, 134 | Cathode spot | O₂ + 4H⁺ + 4e⁻ → 2H₂O (E° = 1.23 V). H⁺ comes from dissolved CO₂.
part: 180, 88 | Water film | The electrolyte. Salt makes it conduct better, so rusting speeds up.
```

$$\begin{gathered}\ce{2Fe + O2 + 4H+}\\ \ce{-> 2Fe^2+ + 2H2O}\\ E^\circ_\text{cell}=1.67\text{ V}\end{gathered}$$

Air then oxidises $\ce{Fe^2+}$ to $\ce{Fe^3+}$, which comes out as rust, hydrated iron(III) oxide, $\ce{Fe2O3.xH2O}$. This step makes fresh $\ce{H+}$, so rusting feeds itself.

```ng-video
id: watch-rusting
title: Electrochemistry 3: Why iron rusts and how galvanising and chrome plating work.
youtube: https://www.youtube.com/watch?v=lpRBnmSNea8
channel: FranklyChemistry
note: Then draw a water drop on an iron sheet: mark the anode spot, the cathode spot, the electron path through the metal and where rust forms.
```

```ng-fill
id: does-it-rust
title: Will this nail rust?
cols: The nail is in | Rust?
row: Dry air | [[no: there is no water film]]
row: Boiled water under oil | [[no: there is no oxygen]]
row: Tap water, open to air | [[yes]]
row: Sea water, open to air | [[yes, faster: salt conducts]]
```

**In one breath:** Rusting is a cell on the iron surface: iron dissolves at one spot, oxygen is reduced at another, and salt water speeds it up.

## Stopping rust

*NCERT 2.8*

- **Barrier:** paint, grease or a metal coat keeps water and oxygen out.
- **[[Sacrificial protection|sacrificial-protection]]:** join the iron to a metal lower on the ladder, such as zinc or magnesium. That metal becomes the anode and is eaten instead. A coat of zinc is **[[galvanising|galvanisation]]**; ships and buried pipes carry blocks of zinc or magnesium.

```ng-figure
id: scratched-coats
title: What a scratch does
svg:
<svg viewBox="0 0 344 208" role="img" aria-label="Scratched zinc coating protects iron; scratched tin coating makes it rust faster" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="110" width="150" height="56" fill="currentColor" fill-opacity="0.16"/><rect x="12" y="94" width="54" height="16" fill="#E0B400" fill-opacity="0.75"/><rect x="108" y="94" width="54" height="16" fill="#E0B400" fill-opacity="0.75"/><path d="M42,94C52,52 122,52 132,94" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M62,92L67.2,80.4"/><path d="M70,74L70.3,81.8L64.1,79.0Z" fill="currentColor" stroke="none"/><text x="86" y="74" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Zn²⁺</text><path d="M42,118L71.0,118.0" stroke="#E0B400" stroke-width="2.6"/><path d="M78,118L71.0,121.4L71.0,114.6Z" fill="#E0B400" stroke="none"/><text x="36" y="86" text-anchor="middle" fill="currentColor" stroke="none">Zn</text><text x="87" y="156" text-anchor="middle" fill="currentColor" stroke="none">iron</text><text x="87" y="22" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">zinc coat</text><text x="87" y="40" text-anchor="middle" fill="currentColor" stroke="none">E° −0.76 V</text><text x="87" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">zinc is eaten,</text><text x="87" y="201" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">iron is safe</text><rect x="182" y="110" width="150" height="56" fill="currentColor" fill-opacity="0.16"/><rect x="182" y="94" width="54" height="16" class="uf" fill="currentColor" fill-opacity="0.4"/><rect x="278" y="94" width="54" height="16" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M212,94C222,52 292,52 302,94" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M240,110q17,34 34,0" fill="currentColor" fill-opacity="0.6"/><path d="M257,106L257.0,91.0"/><path d="M257,84L260.4,91.0L253.6,91.0Z" fill="currentColor" stroke="none"/><text x="257" y="78" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Fe²⁺</text><path d="M276,122L297.4,114.4" stroke="#E0B400" stroke-width="2.6"/><path d="M304,112L298.6,117.6L296.3,111.2Z" fill="#E0B400" stroke="none"/><text x="206" y="86" text-anchor="middle" fill="currentColor" stroke="none">Sn</text><text x="257" y="156" text-anchor="middle" fill="currentColor" stroke="none">iron</text><text x="257" y="22" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">tin coat</text><text x="257" y="40" text-anchor="middle" fill="currentColor" stroke="none">E° −0.14 V</text><text x="257" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">iron is eaten,</text><text x="257" y="201" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">faster than bare</text></svg>
caption: Iron (E° = −0.44 V) lies between zinc and tin on the ladder. The lower metal of the pair is always the one that dissolves.
part: 26, 140 | Under zinc | Electrons flow from zinc into the iron, so the iron cannot lose its own.
part: 196, 140 | Under tin | Tin pulls harder than iron, so iron becomes the anode.
```

```ng-explain
id: scratched-zinc-vs-tin
prompt: In four lines, explain why scratched galvanised (zinc-coated) iron still does not rust, but scratched tin-plated iron rusts faster than bare iron.
lines: 4
answer: Zinc has a lower reduction potential than iron, so at a scratch zinc becomes the anode and is oxidised instead of the iron (sacrificial protection). Tin has a higher reduction potential than iron, so at a scratch iron becomes the anode of a tin–iron cell and is eaten away faster.
```

**In one breath:** Keep water and air away, or give the electrons a better source: zinc and magnesium dissolve so that iron does not.
