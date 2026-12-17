# Class 12 Science · Physics — status

Boards only. Board paper: **Tue 16 Feb 2027** (first paper of the season). Practical window 1 Jan–13 Feb.

## Syllabus calls used (checked Nov 2026; reconfirm on cbseacademic.nic.in if in doubt)
- CBSE marks: I+II 16, III+IV 17, V+VI 18, VII+VIII 12, IX 7 (theory 70, practical 30). Paper: A 16×1, B 5×2, C 7×3, D 2×4 case, E 3×5. The official 2026–27 SQP says there is no change in design ([SQP](https://cbseacademic.nic.in/web_material/SQP/ClassXII_2026_27/Physics-SQP.pdf), linked from `subject.json`).
- Board only: YDSE fringe width as final expression (no derivation); solenoid qualitative; bar magnet as equivalent solenoid, dipole field and torque on a bar magnet qualitative; single-slit width of central maximum qualitative; metre bridge in practicals only.
- Not in boards (listed in `subject.json → not_in_syllabus`): Van de Graaff, potentiometer, colour code, cyclotron, toroid, Earth's magnetism, hysteresis, eddy currents, LC oscillations, polarisation (Malus, Brewster), Davisson–Germer, radioactivity and decay law, special-purpose diodes (Zener, LED, photodiode, solar cell), transistors, logic gates.
- A–R options used in `questions.json`: (A) both true, R explains A · (B) both true, R does not explain · (C) A true, R false · (D) **both false** (the wording in recent Physics SQPs; Chemistry files use "A false, R true"). Check the option wording on the day.

## Done
- **Latest-rules pass, ch-02 + ch-03 (2026-12-17, hourly NCERT run, Priority 2).** Quick checks before every *In one breath* (ch-02 9/9, ch-03 7/7: 7 new), 19 + 19 dictionary links (21 new physics entries: electric potential, equipotential surface, conservative force, electrostatic shielding, polarisation, dielectric, capacitor, capacitance, farad, electric current, relaxation time, drift velocity, mobility, Ohm's law, resistivity, thermistor, emf, internal resistance, Kirchhoff's rules, galvanometer, Wheatstone bridge; physics senses added to potential energy and power), videos ch-02 3 → 4 (dielectrics, khanacademymedicine) and ch-03 2 → 3 (Kirchhoff's voltage law, Khan Academy India - English), 0 X cards (none credible), side notes on the cell membrane as a capacitor, the defibrillator and skin resistance in a shock, a thermistor line, timeline event Faraday 1837 (dielectric constant). Shell-graph pins moved off their labels.
- **Latest-rules audit (15 Dec 2026, thread "Audit Class 9 and 12, then schedule Class 10").** 33 YouTube videos added, all oEmbed-checked, 2–3 per chapter in every chapter (Khan Academy India - English, one `audience: admin`: the cyclotron, out of the current syllabus). No X cards yet. Still to do, queued as Priority 2 in `status/ncert-queue.md`: quick checks in sections that lack one (ch-02, 03, 04, 05, 06, 07, 10, 11, 12, 13, 14), dictionary links (ch-04, 06, 10, 13 have none), X cards.

**All 14 chapters are on the site (14 Nov 2026; 145 questions after the 15 Nov refresh): 52 figures.**


### On the site (`content/class-12/science/physics/`)
| Chapter | notes.md (Read) | mustknow.md | formulas.md | questions.json | SVG figures |
|---|---|---|---|---|---|
| 1 Electric Charges and Fields | ready | ready | ready | 13 | 4 |
| 2 Electrostatic Potential and Capacitance | ready | ready | ready | 13 | 4 |
| 3 Current Electricity | ready | ready | ready | 13 | 5 |
| 4 Moving Charges and Magnetism | ready | ready | ready | 9 | 4 |
| 5 Magnetism and Matter | ready | ready | ready | 9 | 2 |
| 6 Electromagnetic Induction | ready | ready | ready | 9 | 2 |
| 7 Alternating Current | ready | ready | ready | 9 | 5 |
| 8 Electromagnetic Waves | ready | ready | ready | 25 | 3 |
| 9 Ray Optics and Optical Instruments | ready | ready | ready | 10 | 7 |
| 10 Wave Optics | ready | ready | ready | 9 | 4 |
| 11 Dual Nature of Radiation and Matter | ready | ready | ready | 9 | 3 |
| 12 Atoms | ready | ready | ready | 9 | 2 |
| 13 Nuclei | ready | ready | ready | 8 | 2 |
| 14 Semiconductor Electronics | ready | ready | ready | 9 | 5 |

- **notes.md**: written fresh as the Read layer (CLAUDE.md §4a): NCERT order, "why" before "what", titled `:::formula` boxes introduced in the text, one worked numerical per concept in `:::skeleton` with step marks, `:::tip` traps where the mistake happens, **In one breath** at the end of every section, inline SVG figures (`currentColor`, unit colour, `#E0B400` highlight). No stars or PYQ tags.
- **mustknow.md**: the six §4b headings; one fact per line as "**Term:** definition"; every formula box and trap titled (they become Recall cards).
- **formulas.md**: the chapter's section of the 2026–27 formula sheet (project file `physics-formula-sheet-source.tex`) with every JEE/NEET tag and entrance box dropped.
- **questions.json**: Ch 4–14 = 8–10 new `PYQ-style` questions each (3 MCQ, 1–2 A–R, 1 case with four 1-mark parts, 2-, 3- and 5-markers; Ch 5 has no 5-marker, as it is qualitative for boards). Ch 1–3 = the 13-question practice sets (5 MCQ, 2 A–R, 1 case with four 1-mark parts, 2 × 2-mark, 2 × 3-mark, 1 × 5-mark), all `PYQ-style` or `NCERT-based`, hints, model answers and step-mark schemes that add up (build check). Every numerical recomputed by script.
- **subject.json**: `not_in_syllabus` filled; `links.sample_paper` points at the official 2026–27 SQP.
- **Read-layer length:** prose runs about 1 050–2 850 words per chapter (plus figures). The short, low-mark chapters (5, 8, 11, 12, 13) sit under 1 500 words of prose; expand them if students ask for more depth.
- **Figures:** drawn from code (`currentColor`, unit colour, `#E0B400` highlight); optics ray diagrams and the alpha-scattering paths are computed, so they are to scale.
- **Source note:** the 30-page must-have notes exist only as a PDF that was not available to this chat. The Must-know files follow its structure (repeated questions with stars, must-know lines, formulas, skeletons, 1-mark facts, traps) and are written from board knowledge; stars are estimates.

## Interactive pass (CLAUDE.md §4c)
| Chapter | cards.json | ng-figure (with parts) | other blocks |
|---|---|---|---|
| 1 | 12 | 4 | steps, compare, 3 numerical, 3 graph, 3 mnemonic, derive, fill, 2 draw, explain |
| 2 | 11 | 4 | 4 numerical, 3 graph, 2 mnemonic, derive, compare, fill, 2 draw |
| 3 | 12 | 5 | 4 numerical, 3 graph, 2 mnemonic, 2 derive, steps, compare, fill, 2 draw |
| 4 | 12 | 4 | 3 numerical, 2 graph, 3 mnemonic, 2 derive, steps, compare, 2 draw |
| 5 | 9 | 2 | 2 numerical, graph, 2 fill (replace the two tables), 3 mnemonic, steps, draw, explain |
| 6 | 10 | 2 | 5 numerical, graph, 3 mnemonic, 2 derive, steps, compare, 2 draw |
| 7 | 13 | 5 | 4 numerical, 2 graph, 2 mnemonic, 2 derive, steps, 2 fill, 3 draw, explain |
| 8 | 9 | 3 | 2 numerical, graph, 2 mnemonic, steps, compare, fill (replaces the spectrum table), draw |
| 9 | 13 | 7 | 6 numerical, 2 graph, 2 mnemonic, derive, steps, 2 fill, 2 compare, 6 draw |
| 10 | 10 | 4 | 3 numerical, 2 graph, 2 mnemonic, derive, steps, compare (replaces the table), 2 draw, explain |
| 11 | 9 | 3 | 3 numerical, 2 graph, 2 mnemonic, compare, fill, draw |
| 12 | 8 | 2 | 3 numerical, graph, 2 mnemonic, derive, steps, fill (replaces the series table), 2 draw |
| 13 | 8 | 2 | 3 numerical, graph, 2 mnemonic, steps, compare, 2 draw, explain |
| 14 | 9 | 5 | numerical, graph, 2 mnemonic, 2 steps, fill, 2 compare, 5 draw |

**Interactive pass complete for all 14 chapters (15 Nov 2026): 145 cards, 52 ng-figures, 241 blocks in all.** `bank-check` reports 14/14 decks.

- Every figure in notes.md is now an `ng-figure` with labelled parts (ids = the figure names, e.g. `ch01-dipole`; never rename). Unit colour now comes from `class="u"` / `class="uf"`, not hard-coded hex.
- The block maths has no inverse trig, so angle graphs plot $\sin c=1/n$ and the thin-prism line $\delta=(n-1)A$ (no full δ–i curve).
- Numerical templates show 3 significant figures (no fixed decimals), so tiny SI answers never print as 0.000.
- Numericals use fresh numbers; each answer expression was checked by hand against one random draw.

## Quality test (8 Dec 2026, CLAUDE.md §6 content-check + §4d learning-quality checklist)
- **content-check** (whole subject, 360 px): 0 FAIL · 8 WARN → 0 FAIL · 3 WARN. Fixed: 3 wide formula-sheet tables (ch 2, 5, 12, now lists), small label in the ch 7 inductor graph, wide compare cells in ch 9. Left: 4-column `ng-fill` tables in ch 5, 7, 12 still render ~345 px after shortening every cell (column minimum width in the block, a Site-chat question).
- **§4d checklist, per chapter:**
  - (5) *You need from earlier* box: was missing in all 14 → added to all 14 (Class 11 / Class 10 / earlier-chapter ideas each chapter leans on).
  - (7) Crowded tips: none found (no tip with more than two fractions or over 70 words).
  - (1) Practice ladder: banks hold 9–15 questions a chapter against the ~25 target (about 190 short). Next batches add warm-up → board → harder questions at the end of each `questions.json`, answer-script style with hints.
  - (6) Quick check per `##` section: 52 of 87 sections have an `ng-numerical` / `ng-fill` / `ng-explain`; 35 still need one before their *In one breath*.
  - (4) Pins near labels: about 95 `part:` pins sit within 20 viewBox units of a `<text>` label across the 52 figures; each needs a look on a phone and a nudge.
  - (2) Easy before hard and (3) a picture for every geometric idea: to be judged by reading, chapter by chapter, with the batches above.

## Pre-board pass (17 Nov 2026; school pre-board 18 Nov)
- **Fixed papers** in `papers/` (Exam mode → Set papers): `preboard-sample-1` and `preboard-sample-2`, both "Sample pre-board · full syllabus", SQP-style, 70 marks, CBSE unit weights (I+II 16, III+IV 17, V+VI 18, VII+VIII 12, IX 7), 2 ORs in B, 2 in C, 3 in E. The two papers share no question.
- **Answer key:** the app still unlocks model answers to students after a timed sitting; a request to make fixed-paper keys teacher-only went to the Site chat (app code, not a subject-chat job). Until it lands, both papers count as practice papers, not secret tests.
- **Every written and case question (vsa2, sa3, case, la5) now has a model answer in answer-script style** (length line, Given/To find/Formula/Solution, underlined keywords, one highlighted line, labelled sketch reused from the notes where a diagram earns marks, "Your answer must contain", "Marks are lost for"), and a hint. Case questions have a full top-level answer. Step marks were removed from the answer text: they stay only in `scheme`.
- New 5-markers: `phy-w20261117-02-01` dipole potential, `phy-w20261117-04-01` force between parallel currents and the ampere, `phy-w20261117-09-01` prism formula.
- Drawings kept inside their viewBox: Wheatstone bridge (ch 3), loop axis (ch 4), EM wave (ch 8), compound microscope (ch 9, the parallel ray now stops at the top edge), diode I–V (ch 14). Hydrogen energy levels (ch 12) relabelled at 13 px.
- Must know: last one-word fronts fixed ("Electric charge", "Electrical conductor", "Dispersion of light"); two card backs shortened (ch 8 EM uses, ch 10 interference vs diffraction).

## Detailed NCERT pass
- **Ch 1 Electric Charges and Fields (10 Dec 2026, NCERT queue lane A).** Checked against the 2026–27 reprint (leph101, 44 pages: sections 1.1–1.14, Figures 1.1–1.31, Examples 1.1–1.12, Exercises 1.1–1.23). Notes now open with the NCERT link line and every `##` carries its NCERT map line (sections · figures · examples · exercise questions; all 23 exercise questions are pointed to). Added in our own words: why a hand-held rod shows no charge, semiconductors (pointer to Ch 14), the gold-leaf electroscope (new own figure `ch01-electroscope` with 5 pins + a figure card), the size of a coulomb (Ex 1.1 idea), point charges and the definition of 1 C, electric vs gravitational force ≈ 2×10³⁹ (Q1.3), symmetry gives zero force at the centre (Ex 1.5, Q1.6), touching identical spheres (Ex 1.4), the field as a physical carrier (1.7.2), motion of a charge in a uniform field and q/m from track bending (Ex 1.7, Q1.13), two like charges' field lines, the ideal dipole limit, polar and non-polar molecules (1.10.2), Gauss's-law fine print (uniform field → zero net flux, surface may not pass through a point charge, needs inverse-square), the shell's E–r graph and the charged conducting sphere (Q1.20–1.21). Quick check before every *In one breath* (new: `years-for-a-coulomb`, `electron-falls-in-field`, `dipole-axial-numbers`, `why-no-net-force`, `gauss-error-clinic`). **Innovation:** a common-error clinic (`gauss-error-clinic`, an `ng-fill` of three wrong answers whose corrections the student uncovers). Questions 13 → 25 (`phy-01-q14`…`q25`: 4 MCQ, 1 A–R, a gold-leaf electroscope case, 2 × 2-mark, 3 × 3-mark, 1 × 5-mark plane sheet + parallel plates), all answer-script style, numbers computed by script. Deck 12 → 13. Must know +6 lines. Dictionary: 20 links (15 new entries: conductor, insulator, earthing, induction, quantisation, scalar, superposition, permittivity, dielectric constant, electric dipole, torque, electric flux, electroscope, semiconductor, symmetry; physics senses added to electric field and inverse-square law). Notes ~3 560 words (with map lines). Recipe `book.json` (pages 1–37, `"maths": true`). content-check 0/0.
- **Note for PR #7 (technical extras pilot, open):** this pass kept clear of the lines PR #7 changes in ch-01 `notes.md` (it already carries PR #7's two label-size fixes, byte for byte); a test merge of PR #7 onto this commit merges `notes.md` cleanly and conflicts only in `data/index.json` (re-run build-index) and `sw.js` (`CACHE_VERSION`: this pass used dev67, PR #7 dev66; take dev68). With PR #7 the notes grow by ~330 words of discovery cards (to ~3 900), which is over the ~3 500 cap: if it merges, split the Gauss sections or trim a discovery card.

- **Ch 8 Electromagnetic Waves, question bank (13 Dec 2026, NCERT queue Priority).** Checked against the 2026–27 reprint (leph108: sections 8.1–8.4.7, Examples 8.1–8.2, Exercises 8.1–8.10). Questions 9 → 25 (`phy-08-q10`…`q25`), a ladder: 5 MCQ (same speed in vacuum, charge frequency → wavelength, B direction from E × B, which charge does not radiate, speed in a medium), 2 A–R (UV and glass; infrared is not higher frequency → C), 3 × 2-mark (FM band wavelengths, B for E along +k̂ with travel along +x → −ĵ, welders' goggles and ozone), 3 × 3-mark (charging circular-plate capacitor: C, dV/dt, i_d, junction rule; B₀, ω, k, λ and the field expressions; production / detection / use of IR, X-rays, microwaves), 1 case (reading $B_y=B_0\sin(kx+\omega t)$: λ, ν, E₀, direction of travel and of E), 2 × 5-mark (displacement current = conduction current + Ampère–Maxwell law + B between ac-capacitor plates with the r²/R² share; how an oscillating charge radiates and why Hertz used radio waves + λ, B₀, k, ω, B_y). All new questions follow the book's exercises and examples with our own numbers (computed by script) and answer-script answers; the 5-mark ac-capacitor answer has a new labelled sketch. Old MCQ/A–R got hints; the old 5-marker's scheme had broken LaTeX escapes (`\b` / `\v` eaten), now fixed. Energy density stays only in the old 5-marker (the book keeps it in Exercise 8.10). content-check 0/0.

- **Ch 13 Nuclei, question bank (13 Dec 2026, NCERT queue Priority).** Checked against the 2026–27 reprint (leph205 from ncert.nic.in, not in Drive: sections 13.1–13.7.3, Examples 13.1–13.4, Exercises 13.1–13.10). Questions 9 → 25 (`phy-13-q10`…`q25`), a ladder: 4 MCQ (isotones, protons/neutrons in U-235, charge independence of the nuclear force, β⁺ emits a positron), 2 A–R (no energy-releasing fusion beyond iron; mass defect true but Coulomb force false → C), 3 × 2-mark (boron average atomic mass, Te/Al radius ratio 5 : 3 and 6.0 fm, nucleon potential-energy sketch with r₀), 3 × 3-mark (O-16 binding energy with atomic masses; Q of d + t and of N-14 + α with signs; 1 g U-235 vs coal), 1 case (deuteron Coulomb barrier ≈ 480 keV, 3.7 × 10⁹ K, why the Sun manages at 1.5 × 10⁷ K, plasma confinement), 3 × 5-mark (mass defect, BE and the BE/A curve + a Xe/Sr fission estimate ≈ 184 MeV; nuclear density + neutron-star radius ≈ 13 km; p–p cycle + 1 g deuterium running a 1 kW heater ≈ 2.5 years). Every number computed by script; hints added to the old MCQ/A–R. bank-check: **4 fresh papers, target met** (200 questions). content-check 0/0.

## Corrections
- Charge at a cube corner → flux through the whole cube is $q/8\varepsilon_0$ ($q/24\varepsilon_0$ through each of the 3 far faces). An early formula-sheet version said $q/24\varepsilon_0$ for the whole cube; the site files carry the correct value (Ch 1 notes, must-know trap, formulas).

## What's next
1. **Exam bank:** target met on 13 Dec 2026 (bank-check: 200 questions, 4 fresh numbered papers) after the ch-08 and ch-13 Priority runs. Further questions only where a chapter is still under about 15 (ch-04–07, 10–12).
2. **Derivation drill** (Must-know/Practice material): collect every board derivation as a step skeleton; most already exist as `mustknow.md` Answer skeletons and `ng-derive` blocks. Still missing as ng-derive: equatorial dipole field, potential of a dipole (now a 5-mark question), energy stored in a capacitor, I = neAv_d, motional emf, Einstein/photoelectric, nuclear density.
3. **Practicals** (internal 30 marks; window 1 Jan–13 Feb): confirm the 2026–27 list on cbseacademic.nic.in, then aim, formula, observation table, result line and 5 viva questions each.
4. Polish: wide tables in Read and the formula sheet (ch 1, 3, 7, 8, 9, 12, 14), small labels in ch 7 (inductor graph), ch 11 (photocurrent graph), ch 14 (junction "+"); expand the short Read layers (Ch 5, 8, 11–13) if students want more depth; recheck stars against recent paper analyses.

## Weekly refresh log
- 2026-11-15 · content-check FAIL/WARN for the whole subject 13/133 → 0/82 (touched chapters 0 FAIL) · card fixes: 13 legend symbols too wide, ch 2, 4, 5, 6, 7, 8, 10, 11, 13, 14 · must-know: 35 one-word recall fronts made two-word, 3 lines over 15 words shortened, 10 missing hints (ch 4, 5, 6), ch 13 fission equation stacked · questions added: 5-mark +3 (ch 10, 12, 14), 3-mark +3 (ch 2, 9, 14), 2-mark +2 (ch 6, 7), all answer-script style · fresh papers 1 → 2 (target 4) · left out: wide tables in Read and the formula sheet (ch 1, 3, 7, 8, 9, 12, 14), drawings with labels outside their viewBox (ch 4, 8, 14), missing hints in ch 13 and 14 (the run stops at 10), older written answers not yet in script style (INFO), ch 1 one-word fronts (not touched this run).
- 2026-11-22 · content-check FAIL/WARN 0/50 → 0/21 (no FAIL before or after) · chapters fixed: ch-08, ch-11, ch-13, ch-14 (SVG labels under 9 px made 11–12.5; ch-08 EM table split into three narrow tables, new ids `em-source-table` and `em-uses-table`, `em-spectrum-table` kept; ch-08 compare table shortened; ch-14 band table shortened and I–V figure viewBox made taller); ch-05, ch-10, ch-12 (label sizes; ch-05 and ch-12 touched by new questions) · questions added: 5-mark +3 (ch-08 `phy-w20261122-08-01`, ch-12 `phy-w20261122-12-01`, ch-14 `phy-w20261122-14-01`), 3-mark +3 (ch-05 `phy-w20261122-05-01`, ch-10 `phy-w20261122-10-01`, ch-14 `phy-w20261122-14-02`), 2-mark +2 (ch-11 `phy-w20261122-11-01`, ch-13 `phy-w20261122-13-01`), all answer-script style with hints and schemes; each numerical recomputed by script · fresh papers 2 → 3 (target 4) · left out: two tables still over the screen (ch-05 Property 344 px: shortening made it worse; ch-12 Series 350 px); formula-sheet tables (336, 343, 536 px); labels in ch-01, 02, 03, 04, 06, 07, 09 (outside this run's four-chapter cap); the 2-mark IX gap (ch-14 already had two new questions, the cap is two per chapter per run).

## Collector's edition pilot: Ch 9 Ray Optics (9 Dec 2026)
Niyaz asked for a "collector's edition" chapter: a decorated, story-led Read layer, as a pilot before other chapters.
- **notes.md rewritten around the same blocks** (every block and figure id kept; cards untouched): painted opener plate (`ch09-plate`, own SVG), drop-cap opening story (the highway mirage), a dated story card at the top of each `##` section (Archimedes legend, Ibn Sahl and Snell, Colladon and Kapany, spectacles c. 1286, Newton's prism, Hooke and Leeuwenhoek, Galileo), "In the margin" side notes, two new exam tips (TIR conditions, ray-diagram marks), the lens formula used before its proof (§4d.2).
- **6 new computed ray diagrams** (`ng-figure` with parts): `ch09-convex-mirror`, `ch09-snell`, `ch09-apparent-depth`, `ch09-fibre`, `ch09-concave-lens`, `ch09-simple-microscope`; new blocks `apparent-depth` (quick check for the Refraction section) and `draw-simple-microscope`.
- **Pictures** (public domain, Wikimedia Commons, in `ch-09/art/`, credited in each caption): Ibn Sahl manuscript page, Newton (Kneller 1689), Hooke's flea (Micrographia 1665), Galileo (Sustermans 1636). Snell's portrait was not fetched (Commons 429s); add it later beside the Refraction story if wanted. In notes.md a picture's `src` is written from the site root (`content/class-12/…/art/x.jpg`), because the Read page resolves paths against `index.html`.
- **Styling (Site-chat territory, kept small):** `.ce-*` classes at the end of `styles/components.css` (+ print rules in `styles/print.css`); `app/markdown.js` adds class `breath-line` to "In one breath" paragraphs, styled only in chapters that open with a `.ce-plate`. `CACHE_VERSION` dev48.
- Checks: build-index 0 warnings; content-check ch-09 0 FAIL · 0 WARN (also fixed 4 small-label WARNs on the prism, microscope and telescope cards). Prose about 3 350 words.
- **Next:** Niyaz reviews the pilot; if approved, the same pattern rolls to other chapters (one opener plate, one story per section, 1–2 margin notes, PD pictures where a real person or object belongs).

## Technical extras pilot: Ch 1 and Ch 9 (10 Dec 2026)
Niyaz decided the ornate collector's look is for literature only; technical pages stay plain and get content extras instead (CLAUDE.md §4h).
- **Ch 9 Ray Optics:** the 9 Dec collector's styling is gone (painted plate, drop cap, serif story cards, framed portraits; `.ce-*` CSS and the breath-line hook removed). The stories became 5 plain discovery cards (Ibn Sahl and Snell, Colladon and Kapany, Newton, Hooke and Leeuwenhoek, Galileo; the four PD pictures kept inside them) and 7 side notes. New: `ng-lab lab-lens-bench` (lens and mirror bench) in the lenses section; `sheets.md` with 3 derivation sheets (mirror formula, lens maker's, prism) and 2 famous problems (Snell's window, the lifeguard and least time).
- **Ch 1 Electric Charges and Fields:** 4 discovery cards (Millikan, Coulomb, Faraday's lines, Faraday's cage), 2 side notes (Franklin, Gauss), `ng-lab lab-field-lines` after the neutral-point example; `sheets.md` with 4 derivation sheets (axial and equatorial dipole field, wire and sheet by Gauss) and 2 famous problems (Feynman's one per cent, Earnshaw). No pictures yet for Ch 1 (cards work without them). Fixed small labels on the dipole and Gauss figures and a µ inside maths.
- **Subject:** `timeline.json`, 33 events from Ibn Sahl to the Feynman Lectures, each linked to its chapter; four link out to a Feynman lecture.
- Checks: build-index 0 warnings; content-check ch-01, ch-09 0 FAIL · 0 WARN; smoke 111 pages OK. Screenshots in the project folder `tech-extras-pilot/`.
- **Next:** Niyaz judges the pilot; if approved, the other 12 chapters get discovery cards and sheets; new `ng-lab` kinds only where a simulation earns it (e.g. wave interference for Ch 10, AC phasors for Ch 7).

- **Big ideas timeline** (13 Dec 2026, admin request): `timeline.json` has 33 events, each linked to its chapter, with public-domain pictures; every chapter written or upgraded from now on adds 1–4 events (CLAUDE.md §4h).
- **NCERT-matching pictures** (13 Dec 2026, admin request; pilot for every subject): the timeline now has 38 events (Ampère, Henry, Gauss, Westinghouse, Lorentz added) and a public-domain picture for every scientist whose portrait sits in a side box of the NCERT Class 12 Physics books (Coulomb, Volta, Ohm, Kirchhoff, Ørsted, Lorentz, Ampère, Gauss, Henry, Faraday, Tesla, Westinghouse, Maxwell, Hertz, Huygens, Young, Einstein, de Broglie, Rutherford, Bohr), plus J. C. Bose. Never copied from NCERT: the same or a matching original from Wikimedia Commons, licence checked (PD-old / PD-Art / PD-US). NCERT's books were opened only to list which portraits they show (chapters 9, 13 and 14 have none). Method for other subjects: `pdftotext` the NCERT chapter PDFs and grep the side-box captions (`NAME (yyyy – yyyy)`), then take the English Wikipedia infobox picture and check its Commons licence.

- **True stories** (13 Dec 2026, admin request): Faraday the bookbinder (Ch 6), Tesla and the war of the currents (Ch 7), Einstein the patent clerk and the photoelectric law (Ch 11; myth: he did not fail maths). Each is a story card in Read with our own three-panel strip, a Myth check and *Why it matters here*, linked from its timeline event and listed on the subject's *True stories* page (CLAUDE.md §4h). Next: more stories as chapters are touched.
