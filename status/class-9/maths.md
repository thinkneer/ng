# Class 9 · Mathematics — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20 (pen-paper tests and multiple assessment 10, portfolio 5, lab practical 5). Syllabus 2026–27. Live since 13 Dec 2026 (setup + ch-01)._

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
| ch-01 Coordinates | 10.7 Coordinate Geometry (distance formula, reflections; midpoint and collinearity met as enrichment) |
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

## Setup (13 Dec 2026)
- `data/classes.json`: Class 9 `maths` live, code 041. `subject.json` units and marks from the **CBSE Class 9 curriculum 2026-27** (cbseacademic.nic.in, Maths_SecP1IX_2026-27): I Number System 7 (ch-03, ch-11), II Algebra 20 (ch-02, 04, 08, 13), III Coordinate Geometry 4 (ch-01), IV Geometry 25 (ch-05, 09, 12), V Mensuration 14 (ch-06, 14), VI Statistics and Probability 10 (ch-07, 10). CBSE's list does not name Algorithms; placing ch-11 under Number System is our reading. Internal assessment 20 = pen-paper tests and multiple assessment 10, portfolio 5, lab practical 5. Typology weights: remembering and understanding 43, applying 19, analysing/evaluating/creating 18.
- **Advanced level (CBSE, from 2026-27):** an optional separate 25-mark, one-hour paper on higher-order thinking, shown separately on the mark sheet and not added to the total (noted in `internal_note`). Not built: our questions target the standard 80-mark paper; harder la5 items marked `First principles` can later seed an Advanced set.
- `data/patterns/class-9/maths.json`: provisional, the Class 10 sample-paper layout (38 questions: 20 × 1, 5 × 2, 6 × 3, 4 × 5, 3 case × 4).
- `timeline.json`: big-ideas timeline for Class 9 Maths started (6 events, all ch-01).

## Done
- **ch-01 Orienting Yourself: The Use of Coordinates** (13 Dec 2026). Book: iemh101, 15 pages (1.1 Introduction, 1.2 Settling In, 1.3 Cartesian system, Exercise Sets 1.1–1.2, 1.4 Distance, Think and Reflect boxes, 16 end exercises, *6–*13 enrichment). 12 sections: history (3 discovery cards: Harappan grid, Brahmagupta 628, Descartes 1637), a room on a grid (own 14 × 11 ft plan, 4 pins), axes and origin, quadrants (figure with 6 pins + `ng-draw`), meaning of (x, y), planning (fourth corner, centring a table, door-swing side note), distance parallel to an axis, distance formula (own figure, `ng-derive`, `ng-numerical`), **living graph** (closest point on the x-axis + Heron's AP + PB curve), reflections (own figure), circles and squares (screen icons, square test), street grids (signed coordinates), going further (collinear, midpoint; enrichment, not assessed). Every book exercise idea is taught with our own numbers. Quick check in every section; 3 mnemonics. **Innovation:** Sheets page (derivation sheet of the distance formula; famous problem: Heron's walk to the river, solved by reflection) tied to the living graph and to q27. 27 questions (9 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case), 13 cards, 22 new dictionary terms (maths, Class 9 senses). Recipe iemh101 tested with the real `reflow()`: 12/12 sections; no `bookmap.json` (the map check read 40 blocks back differently on this layout).
- **ch-02 Introduction to Linear Polynomials** (13 Dec 2026). Book: iemh102, 25 pages (2.1 Introduction, 2.2 Linear Polynomials, 2.3 Exploring linear patterns, 2.4 Linear growth and linear decay, 2.5 Linear Relationships, 2.6 Visualising linear relationships; Exercise Sets 2.1–2.6, Think and Reflect boxes, 14 end exercises, *6–*14 enrichment). 13 sections: history (3 discovery cards: Brahmagupta's colours 628, al-Khwārizmī c. 820, Recorde's "=" 1557), expressions (terms, variables, coefficients, constant; canteen, courtyard and wire examples with our own numbers), polynomials and degree (names table, `ng-mnemonic` Can Lions Quietly Climb, missing-power and non-polynomial tips), linear polynomials and equal steps, solving linear equations (ages skeleton, ratio, coins, rope; `ng-numerical` rectangle), input–output machine (`ng-figure` with pins), linear patterns (matchstick-squares `ng-figure`, step-then-patch mnemonic, pocket money, auto fare with the first-2-km trap), growth and decay (cab fare, saline drip, depreciation, model limits), a rule from two facts (phone-plan skeleton, two-point formula, `ng-derive`, °C–°F), drawing y = ax + b (`ng-steps`, `ng-figure` with 4 pins + `ng-draw`), slope (5-line `ng-figure`, "a tilts, b lifts", **living graph** with a and b sliders), y-intercept and parallel lines (`ng-figure`), going further (starred ideas, not assessed). Every book exercise idea is taught with our own numbers; quick check in every section; 3 mnemonics. **Innovation:** Sheets page (derivation sheet: the line through two points; famous problems: Diophantus' age, where Celsius = Fahrenheit) tied to q24 and the living graph. 27 questions (9 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case), 13 cards, 18 new dictionary terms + a maths sense on slope, 3 timeline events (Diophantus c. 250, Recorde 1557 with a public-domain picture of the page, Viète 1591). Recipe iemh102 tested with the real `reflow()`: 12/12 sections; no `bookmap.json`.
- **ch-03 The World of Numbers** (14 Dec 2026). Book: iemh103, 27 pages (3.1 counting, 3.1.1 bones, 3.1.2 Indian context; 3.2 śūnya, 3.2.1 śūnyatā, 3.2.2 Bakhshālī and Brahmagupta's rules; 3.3 integers, 3.3.1 arithmetic; 3.4 rationals, 3.4.1 number line and absolute value, 3.4.2 density; 3.5 irrationals, 3.5.1 √2 proof, 3.5.2 construction, 3.5.3 π and Mādhava; 3.6 decimals, 3.6.1 terminating/repeating and conversion cases, 3.6.2 cyclic numbers, 3.6.3 irrational decimals; 3.7 conclusion and imaginary numbers; Exercise Sets 3.1–3.5, Think and Reflect boxes, 16 end exercises, *4, *5, *6, *13–*15 enrichment). 14 sections, one question through them: *what can this new kind of number do that the old ones could not?* Own figures with pins: rational number line, √2 construction (+ `ng-draw`, `ng-steps` that goes on to √3), square root spiral (exercise 16), family-of-numbers nesting (+ `ng-draw`); integer line with debts/fortunes. Living graph: distance $|x-a|$ with a slider. `ng-derive` for the √2 proof, `ng-steps` for a repeating decimal, 4 mnemonics (signs, Assume–Square–Substitute–Clash, ten is two times five, New Words Zoom Quickly Round). 3 discovery cards (Ishango, Bakhshālī/Brahmagupta, Mādhava). Every exercise idea taught with our own numbers; quick check in every section. **Innovation:** Sheets page (derivation sheet: √2 is irrational; famous problems: Āryabhaṭa's 62832/20000 rule and how good it is; is 0.999… really 1?, three ways). 27 questions (9 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case), 14 cards, 24 new dictionary terms (+ links to absolute value, hypotenuse), 3 timeline events (Ishango, Mādhava, Lambert; no new picture). Recipe iemh103 tested with the real `reflow()` (bookmap `--review`): 13/13 sections, ends before *Chapter Summary*; no `bookmap.json`.
- **ch-04 Exploring Algebraic Identities** (14 Dec 2026). Book: iemh104, 24 pages (4.1 Introduction with the consecutive-squares pattern; 4.2 Visualising identities, identity vs equation, (a + b)² vs a² + b²; 4.3 Factorisation with identities and (a − b)²; 4.4 More identities: (a + b + c)², Śrīdharāchārya's a² = (a + b)(a − b) + b²; 4.5 Algebra tiles; 4.6 Factorisation without tiles; 4.7 New identities: (a ± b)³, sum and difference of cubes, x³ + y³ + z³ − 3xyz; 4.8 Rational expressions; Examples 1–18, Exercise Sets 4.1–4.5, Think and Reflect boxes, 13 end exercises, *10–*13 enrichment). 15 sections, one question through them: *what shape is this expression hiding?* Every identity gets a picture first, a numbers check second and the distributive-law proof third. Own figures with pins: square on a + b (4 pins), (a − b)² cut from a² (3), 3 × 3 grid for (a + b + c)² (3), algebra tiles (x + 2)(x + 4) (4) + `ng-steps` + `ng-draw`; plain figures: Śrīdhara's rectangle-plus-square, a cube of edge a + b cut into 8 blocks. **Living graph:** (a + b)² and a² + b² against b with an a slider (the 2ab gap changes side with the sign of b). `ng-derive` for the three-cubes identity, 6 `ng-numerical` (squares above / below a round number, squares ending in 5, cubes near 100, three cubes with zero sum, path round a lawn), 5 mnemonics (first-last-double, ends in 5, signs when splitting, 1-3-3-1, SOAP). 3 discovery cards (Euclid Book II, Śrīdharāchārya with disputed dates, Ramanujan's 1729). Every exercise idea taught with our own numbers; quick check in every section. **Innovation:** Sheets page (derivation sheet: (a + b)³ and (a − b)³ with the cube picture; famous problems: Ramanujan's taxi number 1729 factorised two ways by the sum-of-cubes identity; every odd number is a difference of two squares, and which even numbers are not). 27 questions (9 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case), 14 cards, 16 new dictionary terms (+ links to term, coefficient, constant, distributive law, algebraic expression, lowest terms), 3 timeline events (Śrīdhara c. 750, Halāyudha's Meru-prastāra c. 975, Ramanujan c. 1918; no new picture). Recipe iemh104 tested with the real `reflow()` (bookmap `--review`): 8/8 sections, ends before *Chapter summary*; no `bookmap.json`.

## Corrections
- Book note in ch-04 (iemh104): Exercise Set 4.3 q4 asks whether $(a+b-c)^2+(a-b+c)^2+(a-b-c)^2=2a^2+2b^2+2c^2$ is an identity; it is not (the left side is $3a^2+3b^2+3c^2-2ab-2bc-2ca$), so the answer is "no, try $a=1$, $b=c=0$". Śrīdharāchārya is dated 750 CE in the book; many histories put him nearer 900 CE (our card says dates are disputed).
- Book slips in ch-03 (iemh103): the chapter summary dates Brahmagupta "629 CE" (the text says 628, which we use); end exercise *13 says $k_2-k_1>n+1$ is *necessary* for $n$ fractions with whole numerators in between, but $k_2-k_1\ge n+1$ is enough (our enrichment line says so).
- Book slip noticed: the introduction dates Ptolemy "c. 150 BCE"; he worked about 150 CE. Our notes and timeline say 150 CE.

## What's next (in this order)
1. ch-05 I'm Up and Down, and Round and Round (circles, iemh105), then ch-06 … ch-14 in book order, one per run.
2. Recipes: first heading anchors like "1.1 Introduction" work; the end-of-chapter heading is set in small caps and extracts as "End - of -chaptEr ExErcisEs", so anchor on the first exercise line instead.

- **Big ideas timeline** (13 Dec 2026, admin request): `timeline.json` has 24 events, each linked to its chapter, with public-domain pictures; every chapter written or upgraded from now on adds 1–4 events (CLAUDE.md §4h).
