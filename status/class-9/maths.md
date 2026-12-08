# Class 9 · Mathematics — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20. Syllabus 2026–27. Not started yet: the scheduled Class 9 run sets the subject up and writes ch-01 when English is finished (see `status/class-9/roadmap.md`)._

## Book (contents checked 8 Dec 2026 against the PDFs)
**New NCERT book from 2026–27: *Ganita Manjari*, Textbook of Mathematics for Grade 9**, Part I (April 2026, 8 chapters) and Part II (August 2026, 6 chapters, numbered 9–14). It replaces the old Class 9 *Mathematics* book; put the old book in `subject.json → not_in_syllabus`.

| Our id | Book chapter | Drive file |
|---|---|---|
| ch-01 | 1 Orienting Yourself: The Use of Coordinates | iemh101 |
| ch-02 | 2 Introduction to Linear Polynomials | iemh102 |
| ch-03 | 3 The World of Numbers | iemh103 |
| ch-04 | 4 Exploring Algebraic Identities | iemh104 |
| ch-05 | 5 I'm Up and Down, and Round and Round (circles) | iemh105 |
| ch-06 | 6 Measuring Space: Perimeter and Area | iemh106 |
| ch-07 | 7 The Mathematics of Maybe: Introduction to Probability | iemh107 |
| ch-08 | 8 Predicting What Comes Next: Exploring Sequences and Progressions | iemh108 |
| ch-09 | 9 Propositions and their Converses | iemh201 |
| ch-10 | 10 How Quantities Combine: Understanding Data | iemh202 |
| ch-11 | 11 The World of Algorithms | iemh203 |
| ch-12 | 12 Quadrilaterals | iemh204 |
| ch-13 | 13 Two Variables, One Line | iemh205 |
| ch-14 | 14 Math of Space: Surface Area and Volume | iemh206 |

Questions and sections marked with an asterisk (*) in the book are enrichment, "not to be assessed or included in examinations" (book's own note): mention them briefly, don't teach them as exam content and don't build exam questions on them.

## Setup to do in the first run
- `data/classes.json`: Class 9 `maths` → `live`, code `041`.
- `subject.json` (stream `general`, theory 80, internal 20, 180 min). Suggested units (provisional; CBSE had not published unit weightage for the new book when this was written — check cbseacademic.nic.in and use its units and marks if published):
  - A Number systems and algebra: ch-02, ch-03, ch-04, ch-08, ch-13
  - B Coordinate geometry: ch-01
  - C Geometry: ch-05, ch-09, ch-12
  - D Mensuration: ch-06, ch-14
  - E Data and probability: ch-07, ch-10
  - F Algorithms: ch-11
  Marks: share 80 roughly by teaching time and say "provisional" in the pattern's `source`. CBSE has also announced two levels for Class 9 Maths from 2026–27: check what that means and note it in `internal_note` / here.
- `data/patterns/class-9/maths.json`: provisional 80-mark school pattern like Class 10's (MCQ incl. A–R, 2-, 3-, 5-mark, case studies), source marked provisional.

## Conventions (follow Class 10 Maths and the Class 10 learning-quality pass)
- Question ids `maths9-<chapter>-qNN`; label `NCERT-based`; stars are estimates for school papers.
- About 25 questions a chapter, warm-up → school-exam level → harder (§4d): MCQ, A–R (option D "A is false but R is true"), 2-, 3-, 5-mark, one or two case studies. **Compute every answer with a script before writing it**, including `ng-numerical` expressions at their minimum and maximum values.
- Every chapter opens with a short story section (where the idea came from, where it is used) and a `hook-…` story card at the front of the deck, as in Class 10.
- Easy uses before any proof; a figure for every geometric idea and proof (our own SVG, pins ≥ 20 viewBox units from labels); `ng-graph` for linear polynomials, lines, sequences; `ng-numerical` for every formula; `ng-derive` for proofs that carry 5 marks; quick check in every `##` section; at least two mnemonics.
- Dictionary links (§4e): 15–25 maths terms per chapter (`kind: "term"`, sense `subject: "maths"`, `classes: ["9"]`); reuse entries Class 10 may add later.
- Tables at most 3 columns (phones).
- **Continuity (project map, `maths-9-12-continuity-map.md`):** each chapter's `:::tip You need from earlier` names Class 6–8 ideas; a short "Where this goes next" line at the end of the opening names the Class 10 chapter it feeds (Class 10 ids: 1 Real Numbers · 2 Polynomials · 3 Pair of Linear Equations · 4 Quadratic Equations · 5 AP · 6 Triangles · 7 Coordinate Geometry · 8 Trigonometry · 9 Applications of Trigonometry · 10 Circles · 11 Areas Related to Circles · 12 Surface Areas and Volumes · 13 Statistics · 14 Probability). Record each link in the table below so Class 10 can link back.

## Class 10 ← Class 9 links (fill as chapters are written)
| Class 9 chapter | Feeds Class 10 |
|---|---|
| ch-01 Coordinates | 10.7 Coordinate Geometry |
| ch-02 Linear Polynomials | 10.2 Polynomials, 10.3 Pair of Linear Equations |
| ch-03 The World of Numbers | 10.1 Real Numbers |
| ch-04 Algebraic Identities | 10.2, 10.4 Quadratic Equations |
| ch-05 Circles | 10.10 Circles |
| ch-06 Perimeter and Area | 10.11 Areas Related to Circles |
| ch-07 Probability | 10.14 Probability |
| ch-08 Sequences and Progressions | 10.5 Arithmetic Progressions |
| ch-09 Propositions and Converses | 10.6 Triangles (theorems and converses) |
| ch-10 Understanding Data | 10.13 Statistics |
| ch-11 Algorithms (gcd, Euclid) | 10.1 Real Numbers |
| ch-12 Quadrilaterals | 10.6 Triangles |
| ch-13 Two Variables, One Line | 10.3 Pair of Linear Equations |
| ch-14 Surface Area and Volume | 10.12 Surface Areas and Volumes |

## Done
- nothing yet

## Corrections
- none yet

## What's next (in this order)
1. Setup + ch-01 Orienting Yourself: The Use of Coordinates
2. ch-02 … ch-14 in book order, one per run.
