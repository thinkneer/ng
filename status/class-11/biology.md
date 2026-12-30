# Class 11 Science · Biology — status

_School annual exam (no board exam in Class 11): theory 70, 3 hours, set by the school on the CBSE syllabus; practicals 30. Syllabus 2026–27._

## Book and syllabus (checked 29 Dec 2026)
- NCERT *Biology*, Textbook for Class XI, **Reprint 2026–27**, 19 chapters, file codes kebo101 to kebo119 (Drive, or ncert.nic.in with the Root YE bundle).
- Units and marks: I Diversity of Living Organisms 15 (ch 1–4) · II Structural Organisation in Plants and Animals 10 (ch 5–7) · III Cell: Structure and Functions 15 (ch 8–10) · IV Plant Physiology 12 (ch 11–13) · V Human Physiology 18 (ch 14–19). Read from CBSE's 2025–26 curriculum PDF and a copy of the 2026–27 one (same units and marks).
- Practicals 30: major experiment 5, minor experiment 4, slide preparation 5, spotting 7, record + viva 4, project + viva 5.
- Not in the syllabus: listed in `subject.json → not_in_syllabus` (What is living, taxonomical aids, Transport in Plants, Mineral Nutrition; Digestion and Absorption is formative only).
- The syllabus can name an idea the reprint does not explain: ch 1 has *three domains of life* in the syllabus and not in the book. Read the CBSE line for each chapter before writing.
- Pattern: `data/patterns/class-11/biology.json`, provisional, copied from the Class 12 sample paper (33 questions, 70 marks). CBSE publishes no Class 11 sample paper.

## Conventions (binding)
- Question ids `bio11-NN-qMM`; label `NCERT-based`, never PYQ; about 25 a chapter, warm-up → exam level → harder, every type of the pattern.
- One question runs through a chapter; it opens with a puzzle and the last section solves it. Gold (`#E0B400`) has one meaning per chapter and the notes say which.
- Every `##` section: explanation, quick check (`ng-fill`, `ng-explain`, `ng-numerical`), then **In one breath:**. About 100 words a section.
- Use the book's names in the exam answer (ICBN, Polymoniales, Primata, 1.7–1.8 million) and give today's in a side note.
- Science depth without saying why: health and body links sit inside the explanation (CLAUDE.md, `status/ncert-lessons.md`).
- Sheets: famous problems with a number or a real case. Dictionary: subject `biology`, classes `["11"]`; add a sense to an old entry first.
- Search the Class 12 Biology notes for a chapter's name and teach what they lean on.

## Done
- **Setup (29 Dec 2026):** Class 11, its Science stream and Biology live in `data/classes.json`; `subject.json` with all 19 chapters; provisional pattern; `timeline.json` started.
- **ch-01 The Living World (29 Dec 2026):** 25 sections on one question (how far up must two living things climb before they meet in one box?), seven market tags as the opening puzzle and their nested boxes as the answer; 7 `ng-figure` with pins, 4 `ng-draw`, `ng-steps` for the four processes, living graph (growth of a group at every rank), 2 `ng-numerical`, 3 mnemonics, three domains of life; 26 questions (8 MCQ, 3 A–R, 5 × 2, 5 × 3, 2 cases, 3 × 5), 14 cards, Sheets page (malaria mosquitoes told apart by their eggs, 21 yes-or-no questions, the average step up the ladder), 2 videos (Khan Academy) + 1 admin (CrashCourse), 9 new Dictionary entries + 3 senses, 4 timeline events, recipe kebo101 (20 sections linked).
- **ch-02 Biological Classification (30 Dec 2026):** 36 sections on two questions (what is it wrapped in, and how does it get its food?); six illnesses and penicillin as the opening puzzle and the last answer; gold = the wrapping (wall, shell, coat). Five kingdoms as columns, TMV and a bacteriophage to draw, `ng-steps` for binary fission, slime mould, the fungal cycle and a phage; 28 questions (9 MCQ, 3 A–R, 5 × 2, 6 × 3, 2 cases, 3 × 5), 15 cards, Sheets page (Beijerinck's dilution, the coat of TMV counted, the age of a giant fungus), 3 videos + 1 admin, 14 new Dictionary entries, 4 timeline events, recipe kebo102 (31 sections linked).
- **ch-03 Plant Kingdom (30 Dec 2026):** 34 sections on one question (how does the male gamete reach the egg?); five plants in a dry garden as the opening puzzle and the last answer; gold = the male gamete and its road. Staircase of five groups, sex organs, moss, fern and ovule to draw, `ng-steps` for the protonema and the pollen, the moss and fern cycles in one layout, living graph (light left at depth), life-cycle patterns, ploidy and place of meiosis (book exercises 2, 4, 8); 29 questions (9 MCQ, 3 A–R, 5 × 2, 7 × 3, 2 cases, 3 × 5), 15 cards, Sheets page (the missing seaweed, sperm against pollen, red algae at 30 m), 4 videos, 21 new Dictionary entries, 4 timeline events, recipe kebo103 (26 sections linked). Angiosperms are in the CBSE line for this chapter and in the reprint in short.
- **ch-04 Animal Kingdom (30 Dec 2026):** 35 sections on one question (what gives it away?); eight sea animals with misleading names as the opening puzzle and the last answer; gold = the feature that settles the group. Body plan first (levels, symmetry, germ layers, coelom, segments, notochord) and one key to eleven phyla, then every phylum and vertebrate class with its giveaway; coelom, chordate plan, sponge, cnidoblast and vertebrate tree to draw, `ng-steps` for *Obelia*, living graph (how long oxygen takes to reach the middle), 2 `ng-numerical`, 3 mnemonics; 28 questions (8 MCQ, 3 A–R, 5 × 2, 7 × 3, 2 cases, 3 × 5), 15 cards, Sheets page (the sea squirt's larva, why flatworms are flat, the sponge that empties a bucket), 5 videos, 21 new Dictionary entries + 1 sense, 4 timeline events, recipe kebo104 (25 sections linked). Unit I is complete.
- **ch-05 Morphology of Flowering Plants (30 Dec 2026):** 28 sections on one question (where is it joined?); eight things from the kitchen as the opening puzzle and the last answer; gold = the place of attachment. Root, stem, leaf, inflorescence, flower, fruit, seed, then floral formula and diagram (`ng-steps` for mustard) and Solanaceae; living graph (which flower opens first), 2 `ng-numerical` (root hairs, green potato), 5 mnemonics, 7 `ng-draw`; 29 questions (8 MCQ, 3 A–R, 5 × 2, 8 × 3, 2 cases, 3 × 5), 15 cards, Sheets page (Dittmer's rye roots, the angle between leaves, flowers in a sunflower), 4 videos, 24 new Dictionary entries + 3 senses, 4 timeline events, recipe kebo105 (23 sections linked). The book prints “obligately placed” for the Solanaceae carpels: the notes say *obliquely*. Solanaceae is the only family in the syllabus; modifications of root, stem and leaf are not in this reprint beyond one line.

## Corrections
- none yet

## What's next
1. ch-06 Anatomy of Flowering Plants (kebo106), then book order to ch-19.
2. Practicals chapters after ch-19 (copy the shape of Class 12 Biology ch-14 to ch-19).
