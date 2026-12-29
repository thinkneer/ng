# Likely board questions 2027 · Class 12 Science

_Niyaz, 23 Dec 2026: "Imagine ur self as cbse exam setter and analyse past 10 years of question papers and each chapter must have some questions of high probability in boards category" and "Plan and add to scheduler if needed but it must have quality"._

**Where they live (Niyaz, 23 Dec 2026: "Board questions must be per chapter notes in repo with option to see all at once"):** one `likely.json` in each chapter folder, beside its notes (`schemas/likely.schema.json`, CLAUDE.md §4i). The app shows them per chapter (`…/<chapter>/likely`), per subject (`…/<subject>/likely`) and all together (`#/12/science/likely`). All 75 files are written and live; what is left is the full-marks answers.

**How sure is it.** Papers of 2017 to 2020 and 2023 to 2026, the 2026-27 sample papers, and Chemistry Term 2 and English of 2022. Mostly one set a year; 2021 had no board exam. A year means the topic came, never that this exact question was asked, so **never write `PYQ (year)` from these lists**. ★★★ = topic in 5 or more papers with one of 2025, 2026 or the sample paper (English: 4 or more); ★★ = 3 or 4 (English 2 or 3), or more but none recent; ★ = fewer. Answers in Physics, Chemistry and Maths were computed; compute again before using them.

## What a run does (scheduled task "ng: Likely board questions, Class 12")
One run takes the next **two** unticked chapters below (English literature: **four** texts), and nothing else. Its job: every likely question gets a full-marks answer in the chapter's question bank, linked from `likely.json`.
1. **likely.json**: read each question as a CBSE setter would. Fix what is unclear, wrong or out of the syllabus. Keep ids; keep `seen` and `stars` as they are unless you have read a paper that changes them. Plain text only.
2. **questions.json**: find the bank question that sets the same task at the same marks and put its id in that likely question's `practice`. If there is none, add it at the **end** with a new id: our own wording, type and marks of the pattern (mcq/ar 1, vsa2 2, sa3 3, case 4, la5 5; English: that subject's own types), `label` "PYQ-style", a hint, an answer-script `model_answer` (CLAUDE.md §5, with a labelled SVG wherever a diagram earns marks) and a `scheme` that adds up; then link it. The page shows that question's stem and model answer under *Check your answer*, so the two must be the same task. A linked old answer that is not yet in answer-script style is upgraded in place.
3. Fresh numbers must differ from the examples in the notes. Compute every number with python3 first.
4. Nothing out of the current syllabus (`subject.json → not_in_syllabus`). Old ids are never renamed, moved or deleted.
5. A chapter that is listed under **Claimed** in `status/ncert-queue.md` is being edited by the NCERT run: skip it and take the next one.
6. Checks, pull request and merge as CLAUDE.md §6. Tick the chapters here and add one line to the subject's status file.

## Progress (board-date order)

### Physics (16 Feb)
- [x] physics ch-01 Electric Charges and Fields
- [x] physics ch-02 Electrostatic Potential and Capacitance
- [x] physics ch-03 Current Electricity
- [x] physics ch-04 Moving Charges and Magnetism
- [x] physics ch-05 Magnetism and Matter
- [x] physics ch-06 Electromagnetic Induction
- [x] physics ch-07 Alternating Current
- [x] physics ch-08 Electromagnetic Waves
- [x] physics ch-09 Ray Optics and Optical Instruments
- [x] physics ch-10 Wave Optics
- [x] physics ch-11 Dual Nature of Radiation and Matter
- [x] physics ch-12 Atoms
- [x] physics ch-13 Nuclei
- [x] physics ch-14 Semiconductor Electronics

### Chemistry (27 Feb)
- [x] chemistry ch-01 Solutions
- [x] chemistry ch-02 Electrochemistry
- [x] chemistry ch-03 Chemical Kinetics
- [x] chemistry ch-04 The d- and f-Block Elements
- [x] chemistry ch-05 Coordination Compounds
- [x] chemistry ch-06 Haloalkanes and Haloarenes
- [x] chemistry ch-07 Alcohols, Phenols and Ethers
- [x] chemistry ch-08 Aldehydes, Ketones and Carboxylic Acids
- [x] chemistry ch-09 Amines
- [x] chemistry ch-10 Biomolecules

### English Core (5 Mar)
_Long answers are **5** marks now (sample paper 2026-27: Q12 on Flamingo, Q13 on Vistas, 120–150 words); six marks is the old pattern, so a "2 or 6" still left in a text below becomes "2 or 5". The 5-mark answer is linked and `answer` holds the key points for 2 marks._
- [x] english-core flamingo-01
- [x] english-core flamingo-02
- [x] english-core flamingo-03
- [x] english-core flamingo-04
- [x] english-core flamingo-05
- [x] english-core flamingo-06
- [x] english-core flamingo-07
- [x] english-core flamingo-08
- [x] english-core poem-01
- [x] english-core poem-02
- [x] english-core poem-03
- [x] english-core poem-04
- [x] english-core poem-05
- [x] english-core vistas-01
- [x] english-core vistas-02
- [x] english-core vistas-03
- [x] english-core vistas-04
- [x] english-core vistas-05
- [x] english-core vistas-06
- [x] english-core writing-article-report
- [x] english-core writing-invitation
- [x] english-core writing-letter
- [x] english-core writing-notice
- [x] english-core reading-case
- [x] english-core reading-unseen

### Maths (9 Mar)
- [x] maths ch-01 Relations and Functions
- [x] maths ch-02 Inverse Trigonometric Functions
- [x] maths ch-03 Matrices
- [x] maths ch-04 Determinants
- [x] maths ch-05 Continuity and Differentiability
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
