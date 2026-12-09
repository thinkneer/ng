# IELTS: A Guide for Study Abroad — status and roadmap

_A class after Class 12 (admin decision, 9 Dec 2026): an intro guide to the IELTS test for students planning to study abroad. Class id `ielts`, stream `general`, subject `ielts`, route `#/ielts/ielts`. Not CBSE. Self-test 40 marks, 60 minutes (`data/patterns/class-ielts/ielts.json`)._

## Rules for this book
- **Study abroad in general: never name a particular country** (admin, 9 Dec 2026), and don't list accents by country (say "a range of native-speaker accents").
- **Facts from ielts.org only**, rechecked before any edit: format, timings, question types, band rules. Checked 9 Dec 2026: total 2 h 45 min; Listening ~30 min, 4 parts × 10 = 40 Q, heard once, 6 question types; Reading 60 min incl. answers, 3 sections, 40 Q, 11 types; Writing 60 min, Task 1 150+ words (~20 min), Task 2 250+ words (~40 min), Task 2 weighs more; Speaking 11–14 min, Part 1 4–5, Part 2 1 min prep + up to 2 min, Part 3 4–5; overall = average rounded to nearest half (.25 and .75 up); rough raw→band guide (30/40 ≈ band 7 Listening and Academic Reading, ≈ band 6 GT Reading). India moved to computer delivery in 2026 (IDP announcement); Speaking stays live.
- **No official test material** (papers, recordings, marking schemes, band descriptor text): link ielts.org instead. Every sample passage, chart, task and model answer is our own and says "ours".
- Labels: `IELTS-style` (added to `schemas/questions.schema.json`). Question ids `ie-<chapter>-qNN`; block ids `ie<NN>-<name>`, never renamed.
- Dictionary: IELTS words are entries in the one Dictionary with `subject: "ielts"`, `classes: ["ielts"]` (24 added 9 Dec 2026). The book itself carries the "what to read" lists and the rules.
- Pen and paper: plans, overviews, letters and essays planned on paper; full timed essays typed on a computer keyboard (the test is on computer), never on a phone.

## Done (9 Dec 2026, intro level)
| Ch | Title | Questions | Cards |
|---|---|---|---|
| 1 | What IELTS Is (types, modules, bands, booking, One Skill Retake) | 12 | 10 |
| 2 | Your IELTS Roadmap (target, baseline, 8-week plan, what to read) | 12 | 10 |
| 3 | Listening | 12 | 10 |
| 4 | Reading | 12 | 10 |
| 5 | Writing: Task 1 and Task 2 | 12 | 11 |
| 6 | Speaking | 12 | 10 |
build-index 0 warnings; content-check 0 FAIL / 0 WARN; smoke test 111 routes OK.

App changes for the class: `AFTER_12`, `CLASS_NAMES` (app/data.js), router, auth, Home tile line, class footnote, schemas, smoke routes, `supabase/migrations/011_ielts_class.sql` (admin runs it in the SQL editor to create IELTS members or groups). Exam-mode wording now follows the pattern's duration (was fixed at 3 hours).

## What's next (only when asked)
- Deepen to about 25 questions a chapter (ladder warm-up → test level → harder).
- Chapters per question type (e.g. Reading: matching headings; Writing: each Task 2 essay type; Task 1 line graphs, maps, processes).
- A vocabulary chapter by Task 2 topic (education, environment, technology, health) linked to Dictionary entries.
- Recheck ielts.org format facts each term.
