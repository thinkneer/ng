# Feynman Lectures · Vol I: Mechanics, Radiation and Heat — status and roadmap

_A class after Class 12 (admin decision, 8 Dec 2026): study notes on **The Feynman Lectures on Physics** by Richard P. Feynman, Robert B. Leighton and Matthew Sands, one chapter per lecture. Vol I first, then Vol II and Vol III. Class id `feynman`, stream `general` (no streams), routes `#/feynman/feynman-1`, `#/feynman/feynman-2`, `#/feynman/feynman-3`. Not CBSE: no board paper. Self-test paper 80 marks, 3 hours (`data/patterns/class-feynman/feynman-1.json`). This file holds the roadmap for all three volumes._

## Who it is for
Students who finished Class 12 (or strong Class 11–12 students) and anyone who wants physics the way Feynman taught it at Caltech: ideas first, then numbers. Notes say what Class 11–12 chapter the idea was first met in, and then go further.

## Source and copyright (different from the IIT KGP book)
- The lectures are © California Institute of Technology (with Michael A. Gottlieb and Rudolf Pfeiffer for the online edition). They are **free to read** at https://www.feynmanlectures.caltech.edu but **not openly licensed**: no copying of text, figures, tables or equations layouts, and the site does not allow downloading or scraping.
- So this book is **our own notes** (not `verbatim`): we follow each lecture's sections, order and ideas, and write every explanation, example, number, drawing and question ourselves. Quotes: at most one short phrase (≤ 8 words) per chapter, only where Feynman's exact words matter, always attributed; never longer. Great lines in the Dictionary: `kind: "quote"`, key phrase ≤ 8 words, `full_line` false.
- Every chapter's `notes.md` starts with a **Read the lecture** line linking the original: Vol I `https://www.feynmanlectures.caltech.edu/I_NN.html` (NN = two-digit lecture number), Vol II `II_NN.html`, Vol III `III_NN.html`. Students read the original and use our notes to understand, recall and practise.
- Source for writing: the lecture's section list and content as known from the book (the Caltech site refuses automated fetching; do not try to get around that). Where unsure what a lecture covers, stay with the standard physics of its title and say less rather than invent.
- The separate *Exercises* book and *Feynman's Tips on Physics* are copyrighted: all questions are written fresh.

## How each chapter is written (same app layers as every ng subject, CLAUDE.md §4)
- `notes.md` (Read): one `##` per section of the lecture (e.g. 1-1, 1-2 …) in the lecture's order, explained like a friend, "why" before "what"; `:::tip You need from earlier` with the Class 11–12 chapters it builds on; our own SVG figures (`ng-figure` with parts, `ng-draw` for what learners should draw); every formula boxed and used in an `ng-numerical` or `ng-graph`; processes as `ng-steps`; at least two `ng-mnemonic`; a quick check per section; **In one breath** at the end of every section. Close with an `ng-explain` **Explain it to a friend** (the Feynman technique). 1 500–3 000 prose words.
- Feynman-style extras, where they fit: an **order-of-magnitude estimate** worked on paper (`:::skeleton Estimate: …`), and a `:::tip Where Feynman goes next` line naming the later lecture that picks the idea up.
- `mustknow.md`: the exact six headings; the first heading's stars estimate how often the idea matters in university physics exams (no board).
- `questions.json`: about 28 (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), warm-up → exam → harder; labels `Lecture-style` (from the lecture's ideas) or `Estimate-style` (order-of-magnitude); ids `fy1-<lecture>-qNN` (Vol II `fy2-…`, Vol III `fy3-…`); every number checked by computation; model answers in answer-script style (§5).
- `cards.json` 10–14 cards; `formulas.md`; Dictionary terms with `subject: "feynman-1"` and `classes: ["feynman"]` (add a sense to an existing entry rather than a new entry).
- Block ids `l<NN>-<name>` (e.g. `l01-water-drop`), never renamed.

## Roadmap: 115 lectures, 2 lectures every 3 days (scheduled task)
At 2 lectures a run, every 3 days: Vol I ≈ 26 runs (to late Feb 2027), Vol II ≈ 21 runs (to early May 2027), Vol III ≈ 10 runs (to early June 2027). Hard lectures (15–17, 28–34, 39–46) may take one run each; the run says so here.

### Vol I — Mainly mechanics, radiation and heat (52 lectures, 9 units)
| Unit | Lectures | Self-test marks |
|---|---|---|
| A Physics and the atom | 1 Atoms in Motion · 2 Basic Physics · 3 The Relation of Physics to Other Sciences · 4 Conservation of Energy · 5 Time and Distance · 6 Probability | 8 |
| B Mechanics | 7 The Theory of Gravitation · 8 Motion · 9 Newton's Laws of Dynamics · 10 Conservation of Momentum · 11 Vectors · 12 Characteristics of Force · 13 Work and Potential Energy (A) · 14 Work and Potential Energy (conclusion) | 14 |
| C Relativity | 15 The Special Theory of Relativity · 16 Relativistic Energy and Momentum · 17 Space-Time | 8 |
| D Rotation | 18 Rotation in Two Dimensions · 19 Center of Mass; Moment of Inertia · 20 Rotation in Space | 8 |
| E Oscillations and linear systems | 21 The Harmonic Oscillator · 22 Algebra · 23 Resonance · 24 Transients · 25 Linear Systems and Review | 8 |
| F Light and radiation | 26 Optics: The Principle of Least Time · 27 Geometrical Optics · 28 Electromagnetic Radiation · 29 Interference · 30 Diffraction · 31 The Origin of the Refractive Index · 32 Radiation Damping. Light Scattering · 33 Polarization · 34 Relativistic Effects in Radiation · 35 Color Vision · 36 Mechanisms of Seeing | 12 |
| G Quantum behaviour | 37 Quantum Behavior · 38 The Relation of Wave and Particle Viewpoints | 4 |
| H Heat and statistical mechanics | 39 The Kinetic Theory of Gases · 40 The Principles of Statistical Mechanics · 41 The Brownian Movement · 42 Applications of Kinetic Theory · 43 Diffusion · 44 The Laws of Thermodynamics · 45 Illustrations of Thermodynamics · 46 Ratchet and Pawl | 12 |
| I Waves, sound and symmetry | 47 Sound. The Wave Equation · 48 Beats · 49 Modes · 50 Harmonics · 51 Waves · 52 Symmetry in Physical Laws | 6 |

### Vol II — Mainly electromagnetism and matter (42 lectures; subject `feynman-2`, set up when Vol I is done)
Suggested units: A Vector calculus (1–3) · B Electrostatics (4–12) · C Magnetism and induction (13–17) · D Maxwell's equations and waves (18–24) · E Relativity and the field (25–29) · F Matter: crystals, tensors, optics of dense materials (30–33) · G Magnetism of matter (34–37) · H Elasticity, fluids and curved space (38–42).
1 Electromagnetism · 2 Differential Calculus of Vector Fields · 3 Vector Integral Calculus · 4 Electrostatics · 5 Application of Gauss' Law · 6 The Electric Field in Various Circumstances · 7 The Electric Field in Various Circumstances (Continued) · 8 Electrostatic Energy · 9 Electricity in the Atmosphere · 10 Dielectrics · 11 Inside Dielectrics · 12 Electrostatic Analogs · 13 Magnetostatics · 14 The Magnetic Field in Various Situations · 15 The Vector Potential · 16 Induced Currents · 17 The Laws of Induction · 18 The Maxwell Equations · 19 The Principle of Least Action · 20 Solutions of Maxwell's Equations in Free Space · 21 Solutions of Maxwell's Equations with Currents and Charges · 22 AC Circuits · 23 Cavity Resonators · 24 Waveguides · 25 Electrodynamics in Relativistic Notation · 26 Lorentz Transformations of the Fields · 27 Field Energy and Field Momentum · 28 Electromagnetic Mass · 29 The Motion of Charges in Electric and Magnetic Fields · 30 The Internal Geometry of Crystals · 31 Tensors · 32 Refractive Index of Dense Materials · 33 Reflection from Surfaces · 34 The Magnetism of Matter · 35 Paramagnetism and Magnetic Resonance · 36 Ferromagnetism · 37 Magnetic Materials · 38 Elasticity · 39 Elastic Materials · 40 The Flow of Dry Water · 41 The Flow of Wet Water · 42 Curved Space.

### Vol III — Quantum mechanics (21 lectures; subject `feynman-3`)
Lectures 1–2 are the same lectures as Vol I 37–38: their Vol III chapters carry a short notes page linking to the Vol I chapters (no second write-up).
Suggested units: A Amplitudes (1–4) · B Spin (5–6) · C Time and the Hamiltonian (7–8) · D Two-state systems (9–12) · E Crystals and semiconductors (13–15) · F Position, symmetry and angular momentum (16–18) · G Atoms and operators (19–21).
1 Quantum Behavior · 2 The Relation of Wave and Particle Viewpoints · 3 Probability Amplitudes · 4 Identical Particles · 5 Spin One · 6 Spin One-Half · 7 The Dependence of Amplitudes on Time · 8 The Hamiltonian Matrix · 9 The Ammonia Maser · 10 Other Two-State Systems · 11 More Two-State Systems · 12 The Hyperfine Splitting in Hydrogen · 13 Propagation in a Crystal Lattice · 14 Semiconductors · 15 The Independent Particle Approximation · 16 The Dependence of Amplitudes on Position · 17 Symmetry and Conservation Laws · 18 Angular Momentum · 19 The Hydrogen Atom and The Periodic Table · 20 Operators · 21 The Schrödinger Equation in a Classical Context: A Seminar on Superconductivity.

**Setting up Vol II / Vol III (when the previous volume is done):** `content/class-feynman/general/feynman-2/subject.json` (units above, `content_note` and `links.source` like Vol I, source TOC `II_toc.html`), `data/patterns/class-feynman/feynman-2.json` (copy of Vol I's), `status/class-feynman/feynman-2.md`, and `"status": "live"` for the subject in `data/classes.json`.

## A study plan for a learner (the app's Timetable can run it)
One lecture every 3–4 days: day 1 read the original lecture once straight through; day 2 our Read notes with every block, then Must know; day 3 practice on paper (the worksheet), an estimate and *Explain it to a friend* written out by hand; Recall cards daily. Vol I ≈ 6 months at that pace.

## Done
- **Setup (8 Dec 2026):** `feynman` class live in `data/classes.json` (Vol I live; Vol II, Vol III coming soon); app taught the new class (`AFTER_12` / `afterTwelve()` and `className()` in `app/data.js`, router, auth, admin code check, `main.js` route helper now uses `streamless()`, class footnote, a *Source* card with a link on subject pages of classes after Class 12, "Left out on purpose" instead of "Not in boards" there; schemas; question labels `Lecture-style` / `Estimate-style`; `sw.js` dev44); `supabase/migrations/009_feynman_class.sql` (**admin must run it once** so *New member* and groups accept the class); `subject.json` with all 52 lectures in 9 units; self-test pattern.

## What's next
Lecture 1, then lectures 2–3, 4–5, … two per scheduled run, in order.
