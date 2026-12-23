# Likely board questions 2027 · Class 12 Science

_Niyaz, 23 Dec 2026: "Imagine ur self as cbse exam setter and analyse past 10 years of question papers and each chapter must have some questions of high probability in boards category" and "Plan and add to scheduler if needed but it must have quality"._

The lists are in this folder: `physics.md`, `chemistry.md`, `english.md`, `maths.md`, `biology.md`. Each row has a question in our own words, its marks, the years its **topic** came in the papers read, and a chance.

**How sure is it.** Papers of 2017 to 2020 and 2023 to 2026, the 2026-27 sample papers, and Chemistry Term 2 and English of 2022. Mostly one set a year; 2021 had no board exam. A year means the topic came, never that this exact question was asked, so **never write `PYQ (year)` from these lists**. ★★★ = topic in 5 or more papers with one of 2025, 2026 or the sample paper (English: 4 or more); ★★ = 3 or 4 (English 2 or 3), or more but none recent; ★ = fewer. Answers in Physics, Chemistry and Maths were computed; compute again before using them.

## What a run does (scheduled task "ng: Likely board questions, Class 12")
One run takes the next **two** unticked chapters below (English literature: **four** texts), and nothing else.
1. **mustknow.md → `## Most-repeated board questions`**: rewrite the section from the list. Keep the exact heading, the legend line and at most 6 numbered lines: stars, type tag, the question in one line, `[marks]`, then `seen 2019, 2023, 2026` (`2026-27 sample paper` for SP). Put the likeliest first. A good old line that the list does not have may stay last, without years. End with one line: "Estimates from past papers, not a promise. Learn the whole chapter." Touch no other heading.
2. **questions.json**: compare each likely question with the bank. If the bank already has the same task at the same marks, leave it. If not, add it at the **end** with a new id: our own wording, type and marks of the pattern (mcq/ar 1, vsa2 2, sa3 3, case 4, la5 5; English: that subject's own types), `label` "PYQ-style", a hint, an answer-script `model_answer` (CLAUDE.md §5, with a labelled SVG wherever a diagram earns marks) and a `scheme` that adds up. Usually 2 to 5 new questions a chapter. Quality before number: fewer, complete ones.
3. Fresh numbers must differ from the examples in the notes. Compute every number with python3 first.
4. Nothing out of the current syllabus (`subject.json → not_in_syllabus`). Old ids are never renamed, moved or deleted.
5. A chapter that is listed under **Claimed** in `status/ncert-queue.md` is being edited by the NCERT run: skip it and take the next one.
6. Checks, pull request and merge as CLAUDE.md §6. Tick the chapters here and add one line to the subject's status file.

## Progress (board-date order)

### Physics (16 Feb)
- [ ] physics ch-01 Electric Charges and Fields
- [ ] physics ch-02 Electrostatic Potential and Capacitance
- [ ] physics ch-03 Current Electricity
- [ ] physics ch-04 Moving Charges and Magnetism
- [ ] physics ch-05 Magnetism and Matter
- [ ] physics ch-06 Electromagnetic Induction
- [ ] physics ch-07 Alternating Current
- [ ] physics ch-08 Electromagnetic Waves
- [ ] physics ch-09 Ray Optics and Optical Instruments
- [ ] physics ch-10 Wave Optics
- [ ] physics ch-11 Dual Nature of Radiation and Matter
- [ ] physics ch-12 Atoms
- [ ] physics ch-13 Nuclei
- [ ] physics ch-14 Semiconductor Electronics

### Chemistry (27 Feb)
- [ ] chemistry ch-01 Solutions
- [ ] chemistry ch-02 Electrochemistry
- [ ] chemistry ch-03 Chemical Kinetics
- [ ] chemistry ch-04 The d- and f-Block Elements
- [ ] chemistry ch-05 Coordination Compounds
- [ ] chemistry ch-06 Haloalkanes and Haloarenes
- [ ] chemistry ch-07 Alcohols, Phenols and Ethers
- [ ] chemistry ch-08 Aldehydes, Ketones and Carboxylic Acids
- [ ] chemistry ch-09 Amines
- [ ] chemistry ch-10 Biomolecules

### English Core (5 Mar)
- [ ] english-core flamingo-01
- [ ] english-core flamingo-02
- [ ] english-core flamingo-03
- [ ] english-core flamingo-04
- [ ] english-core flamingo-05
- [ ] english-core flamingo-06
- [ ] english-core flamingo-07
- [ ] english-core flamingo-08
- [ ] english-core poem-01
- [ ] english-core poem-02
- [ ] english-core poem-03
- [ ] english-core poem-04
- [ ] english-core poem-05
- [ ] english-core vistas-01
- [ ] english-core vistas-02
- [ ] english-core vistas-03
- [ ] english-core vistas-04
- [ ] english-core vistas-05
- [ ] english-core vistas-06
- [ ] english-core writing-article-report
- [ ] english-core writing-invitation
- [ ] english-core writing-letter
- [ ] english-core writing-notice
- [ ] english-core reading-case
- [ ] english-core reading-unseen

### Maths (9 Mar)
- [ ] maths ch-01 Relations and Functions
- [ ] maths ch-02 Inverse Trigonometric Functions
- [ ] maths ch-03 Matrices
- [ ] maths ch-04 Determinants
- [ ] maths ch-05 Continuity and Differentiability
- [ ] maths ch-06 Application of Derivatives
- [ ] maths ch-07 Integrals
- [ ] maths ch-08 Application of Integrals
- [ ] maths ch-09 Differential Equations
- [ ] maths ch-10 Vector Algebra
- [ ] maths ch-11 Three Dimensional Geometry
- [ ] maths ch-12 Linear Programming
- [ ] maths ch-13 Probability

### Biology (25 Mar)
- [ ] biology ch-01 Sexual Reproduction in Flowering Plants
- [ ] biology ch-02 Human Reproduction
- [ ] biology ch-03 Reproductive Health
- [ ] biology ch-04 Principles of Inheritance and Variation
- [ ] biology ch-05 Molecular Basis of Inheritance
- [ ] biology ch-06 Evolution
- [ ] biology ch-07 Human Health and Disease
- [ ] biology ch-08 Microbes in Human Welfare
- [ ] biology ch-09 Biotechnology: Principles and Processes
- [ ] biology ch-10 Biotechnology and its Applications
- [ ] biology ch-11 Organisms and Populations
- [ ] biology ch-12 Ecosystem
- [ ] biology ch-13 Biodiversity and Conservation
