# Class 11 Science · Mathematics — status

_School annual exam (no board exam in Class 11): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20._

## Book and syllabus (checked 31 Dec 2026)
- NCERT *Mathematics*, Textbook for Class XI, 14 chapters: kemh101 to kemh114, one PDF a chapter, on Drive or ncert.nic.in.
- Marks by unit: I Sets and Functions 23, II Algebra 25, III Coordinate Geometry 12, IV Calculus 8, V Statistics and Probability 12 = 80. Read from CBSE's 2025–26 PDF; a published copy of the 2026–27 syllabus agrees. Recheck when CBSE's own 2026–27 PDF opens.
- Internal 20: periodic tests 10, mathematics activities 10.
- CBSE marks some topics as *formatively assessed only* (not in the annual paper): practical problems on union and intersection, general solutions of trigonometric equations, polar form, induction, general and middle term of the binomial. Recheck the list for each chapter; see `subject.json → not_in_syllabus`.
- Pattern: `data/patterns/class-11/maths.json`, provisional, copied from the Class 12 sample paper (38 questions, 80 marks). CBSE publishes no Class 11 sample paper.

## Conventions (binding)
- Question ids `mat11-NN-qMM`; label `NCERT-based`, never PYQ; about 30 a chapter, warm-up → exam level → harder, every type of the pattern. New questions go at the end.
- One question runs through a chapter; it opens with six puzzles and the last section answers them. Gold (`#E0B400`) has one meaning per chapter and the notes say which.
- Every `##` section names its place in the book in one italic line, then explanation, quick check, **In one breath:**. build-index warns above 3600 words.
- Easy use before proof. A proof is written once in words and once in signs.
- Dictionary: subject `maths`, classes `["11"]`; look for the Class 9, 10 or 12 entry first and add the class or a sense.
- Class 12 Maths leans on these chapters (relations, limits, vectors, probability): search its notes before writing and teach what they assume.

## Done
- **Setup (31 Dec 2026):** Maths live in `data/classes.json`; `subject.json` with all 14 chapters; provisional pattern; `timeline.json` started (4 events, 2 pictures).
- **ch-01 Sets (31 Dec 2026):** 33 sections on one question (is it in or out?); six puzzles (the best songs, two empty boxes, pizza toppings, the number after 3, blood groups, the ride) as the opening and the last answer; gold = what is in the set we are looking for. One example is carried along: U = 1 to 12, A even, B multiples of 3, C factors of 12. Both forms, empty and finite sets, equality, subset against member, 2ⁿ, number sets, intervals (also joined and cut), universal set, Venn diagrams, union, intersection, difference, complement, De Morgan, element proofs, eight regions, laws, proofs by laws, four ways to say A ⊂ B, cancelling, counter-examples. About 25 own drawings, 5 pinned figures, 1 `ng-steps`, 2 living graphs, 2 `ng-derive`, 3 `ng-draw`; 32 questions (10 MCQ, 3 A–R, 6 × 2, 6 × 3, 3 cases, 4 × 5), 15 cards, Sheets page (2 derivations; forty people and forty-five answers, the barber, as many evens as numbers), 4 videos (checked by oEmbed), 13 new Dictionary entries, 4 timeline events. Recipe kemh101 (14 sections linked), no `bookmap.json`: the box map got 10 blocks wrong. X not searched.
- **ch-02 Relations and Functions (31 Dec 2026):** 32 sections on one question (who goes with whom, and does every x have exactly one y?); six puzzles (two dice, Delhi's coordinates swapped, two phone numbers, age, a circle, codons) as the opening and the last answer; gold = what comes out (image, range, graph). One example is carried along: A = {2, 3, 5}, B = {4, 6, 7, 9}, "x divides y": first as a grid, then as arrows, then as a failed function. Products, relations, 2^(pq), functions, tests, domain by two gates, range by three ways, eight standard graphs, exponential and logarithm by sight (in the CBSE line, not in the book), two rules, algebra of functions, equal functions, average rate of change. 28 own drawings in the notes, 3 pinned figures, 1 `ng-steps`, 2 living graphs, 1 `ng-derive`, 4 `ng-draw`; 34 questions (10 MCQ, 3 A–R, 6 × 2, 7 × 3, 3 cases, 5 × 5), 15 cards, Sheets page (2 derivations; the calendar in square brackets, a function nobody can draw, mirror plus turn), 5 videos (checked by oEmbed), 10 new Dictionary entries (+16 classes added), 4 timeline events with 2 pictures. Recipe kemh102 (6 sections linked), no `bookmap.json`. X not searched.

## Corrections
- ch-02: the summary of the book says a real function has "domain and range" in R, the text says the same in two steps; no clash. Reflexive, symmetric and transitive are not named (Class 12): the three claims are tested without the words.
- ch-01: some copies of the book print 1883 as the year of John Venn's death; it is 1923 (side note given). The words *power set* are not in the reprint or the syllabus: side note only. The union-and-intersection counting formula is not in the chapter any more and practical problems are formative only: one Famous problem on Sheets.

## What's next
1. ch-03 Trigonometric Functions (kemh103), then one chapter a run to ch-14.
