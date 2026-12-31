# Class 11 Science · Physics — status

_School annual exam (no board exam in Class 11): theory 70, 3 hours, set by the school on the CBSE syllabus; practicals 30. Syllabus 2026–27._

## Book and syllabus (checked 31 Dec 2026)
- NCERT *Physics* Part I and Part II, Textbook for Class XI, **Reprint 2026–27**, 14 chapters: keph101 to keph107 (ch 1–7) and keph201 to keph207 (ch 8–14), on Drive or ncert.nic.in.
- Marks by group of units: I–III (ch 1–4) 23, IV–VI (ch 5–7) 17, VII–IX (ch 8–12) 20, X (ch 13–14) 10 = 70.
- CBSE's own 2026–27 PDF could not be opened from the run; the marks come from two published copies of the 2026–27 syllabus and agree with CBSE's 2025–26 PDF. Recheck when cbseacademic.nic.in answers.
- Practicals 30: two experiments 7 + 7, record 5, activity 3, project 3, viva 5.
- Not in the syllabus: see `subject.json → not_in_syllabus`.
- Pattern: `data/patterns/class-11/physics.json`, provisional, copied from the Class 12 sample paper (33 questions, 70 marks). CBSE publishes no Class 11 sample paper.

## Conventions (binding)
- Question ids `phy11-NN-qMM`; label `NCERT-based`, never PYQ; about 25 to 30 a chapter, warm-up → exam level → harder, every type of the pattern. New questions go at the end.
- One question runs through a chapter; it opens with six puzzles, and the last section answers them. Gold (`#E0B400`) has one meaning per chapter and the notes say which.
- Every `##` section: explanation, quick check, then **In one breath:**. About 90 words a section; build-index warns above 3600 words (plain-text formulas count, words in blocks do not).
- Health and body links sit inside the examples, without saying why.
- Dictionary: subject `physics`, classes `["11"]`; look for the Class 12 entry first and add a class or a sense.
- Class 12 Physics leans on these chapters: search its notes before writing and teach what they assume.

## Done
- **Setup (31 Dec 2026):** Physics live in `data/classes.json`; `subject.json` with all 14 chapters; provisional pattern; `timeline.json` started (6 events, 2 pictures).
- **ch-01 Units and Measurements (31 Dec 2026):** 37 sections on one question in two halves (compared with what, and how sure?); six puzzles (Mars orbiter, 8.6 or 8.60, one sheet of paper, a medicine label, an atom, the swing) as the opening and the last answer; gold = the unit first, then the doubtful digit. SI units, angles, prefixes, conversion, orders of magnitude, vernier and screw gauge, parallax, errors, significant figures, rounding, combination of errors, dimensions, homogeneity, dimensional analysis and its limits, change of units. About 20 own drawings, 2 `ng-steps` (reading a vernier, a walk on the map of mechanics), 2 living graphs, 1 `ng-derive` (pendulum), 4 `ng-draw`; 29 questions (8 MCQ, 3 A–R, 5 × 2, 7 × 3, 2 cases, 4 × 5), 15 cards, Sheets page (1 derivation; a secret in a photograph, four and a half times too weak, the metre that nearly was), 6 videos, 9 new Dictionary entries (+3 senses), 6 timeline events. No recipe: the two columns of keph101 interleave line by line in pdf.js.
- **ch-02 Motion in a Straight Line (31 Dec 2026):** 37 sections on one question asked three times (where is it, how fast does that change, how fast does *that* change?); six puzzles (the speedometer, the top of a throw, 30 and 60, minus two, the ₹10 note, two braking cars) as the opening and the last answer; gold = the change (slope, strip of area, step). The stairs x → v → a (slope down, area up) carry graphs, equations and calculus. 25 own drawings, 1 `ng-steps` (chord to tangent), 3 living graphs, 3 `ng-derive` (graph, calculus, odd numbers), 4 `ng-draw`; 29 questions (8 MCQ, 3 A–R, 5 × 2, 7 × 3, 2 cases, 4 × 5), 15 cards, Sheets page (2 derivations; Achilles, the pigeon between two trains, thirty more), 5 videos, 6 new Dictionary entries (+7 senses), 4 timeline events and Galileo's portrait. No recipe: the columns interleave, also with `columns: true`.
- **ch-03 Motion in a Plane (31 Dec 2026):** 41 sections on one question (how much this way, and how much that way?); six puzzles (4 km and 3 km, the umbrella, the dropped and the thrown ball, the river, 30° or 60°, the car on a bend) as the opening and the last answer; gold = the arrow we are looking for. Triangle and parallelogram laws, components, unit vectors, law of cosines, vectors in calculus, rain, river and wind, relative velocity in a plane, projectiles (also from a height), circular motion. 33 own drawings, 1 `ng-steps` (chord to tangent), 3 living graphs, 4 `ng-derive` (law of cosines, parabola, T/h/R, centripetal), 4 `ng-draw`; 29 questions (8 MCQ, 3 A–R, 5 × 2, 7 × 3, 2 cases, 4 × 5), 15 cards, Sheets page (2 derivations; the falling fruit, the best way over the river, the bucket that does not spill), 5 videos, 10 new Dictionary entries (+12 senses), 3 timeline events (no picture). No recipe: Part I PDFs interleave their columns (not tested separately for keph103).

## Corrections
- ch-03: section 3.4 of the reprint points to "section 4.2" (old numbering; it means 3.2). Relative velocity in a plane is only touched in *Points to ponder*; we give it a section. Scalar and vector products belong to this unit in the syllabus but are printed in Chapters 5 and 6: side note here, full treatment there. The book's rain speeds are far above real ones (side note).
- ch-02: the 2026–27 reprint lists section 2.5 Relative velocity in the contents, but the section is not printed (exercise 2.14 still needs it). Our short section covers it, with a side note. The text also calls the three x–t bends "Figs. 2.4"; they are Fig. 2.2.
- ch-01 slip in the reprint: in Table 1.1 the charge of the electron is printed with 10¹⁹; the power is −19 (side note given).

## What's next
1. ch-04 Laws of Motion (keph104), then ch-05 to ch-14 in book order. ch-03 left ready for it: components on a slope (g sin α, g cos α), the resultant of two pulls, and a = v²/R towards the centre without yet asking what pulls.
2. When asked: practicals for Class 11 Physics (copy the shape of Class 12 Physics).
