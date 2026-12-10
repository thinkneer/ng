# Class 9 · Science — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20 (practicals and lab work, as the school sets). Syllabus 2026–27. Moved to the front of the queue on 10 Dec 2026 (school exam 11 Dec covers ch-07 to ch-13): setup + ch-07 first (see `status/class-9/roadmap.md`)._

## Book (contents checked 8 Dec 2026 against the PDF)
**New NCERT book from 2026–27: *Exploration*, Textbook of Science for Grade 9** (first edition April 2026), 13 chapters integrating physics, chemistry, biology and earth science. It replaces the old Class 9 *Science* book; put the old book in `subject.json → not_in_syllabus`.

| Our id | Chapter | Strand | Drive file |
|---|---|---|---|
| ch-01 | Exploration: Entering the World of Secondary Science | Nature of science | iesc101 |
| ch-02 | Cell: The Building Block of Life | Biology | iesc102 |
| ch-03 | Tissues in Action | Biology | iesc103 |
| ch-04 | Describing Motion Around Us | Physics | iesc104 |
| ch-05 | Exploring Mixtures and their Separation | Chemistry | iesc105 |
| ch-06 | How Forces Affect Motion | Physics | iesc106 |
| ch-07 | Work, Energy, and Simple Machines | Physics | iesc107 |
| ch-08 | Journey Inside the Atom | Chemistry | iesc108 |
| ch-09 | Atomic Foundations of Matter | Chemistry | iesc109 |
| ch-10 | Sound Waves: Characteristics and Applications | Physics | iesc110 |
| ch-11 | Reproduction: How Life Continues | Biology | iesc111 |
| ch-12 | Patterns in Life: Diversity and Classification | Biology | iesc112 |
| ch-13 | Earth as a System: Energy, Matter, and Life | Earth science | iesc113 |

The science PDFs are large (6–15 MB) and figure-heavy: read the text with `read_file_content`; if it comes back thin, `download_file_content` and `pdftotext`. Draw every diagram ourselves.

## Setup to do in the first run
- `data/classes.json`: Class 9 `science` → `live`, code `086`.
- `subject.json` (stream `general`, theory 80, internal 20, 180 min), units by strand: Nature of science (ch-01), Biology (ch-02, 03, 11, 12), Physics (ch-04, 06, 07, 10), Chemistry (ch-05, 08, 09), Earth science (ch-13). Marks provisional (CBSE weightage for the new book not published when written; check cbseacademic.nic.in). `internal_note`: practical work and lab record, the book's activities done as experiments.
- `data/patterns/class-9/science.json`: provisional 80-mark school pattern (MCQ incl. A–R, 2-, 3-, 5-mark, case studies), source marked provisional.

## Conventions
- Question ids `sci9-<chapter>-qNN`; label `NCERT-based`; about 25 per chapter, warm-up → exam level → harder, every type in the pattern; compute every number with a script first.
- Adapt per strand (CLAUDE.md §2): physics chapters numerical (`ng-numerical`, `ng-graph` for motion graphs and sound waves, `ng-derive` for the equations of motion); chemistry diagram-and-memory plus numericals where the book has them (atomic structure, mole ideas if present); biology diagram-and-memory (labelled cell and tissue figures as `ng-figure` + `ng-draw`, processes as `ng-steps`).
- Each chapter: one **"In the lab"** section for the book's key activity done as an experiment (aim, materials, method, observation table, result, precautions) for internal marks and practical questions.
- Dictionary links (§4e): 20–25 science terms per chapter (`kind: "term"`, sense `subject: "science"`, `classes: ["9"]`). Reuse and extend Class 12 entries where they exist (add a Class 9 sense in simpler words rather than a new entry).
- `:::tip You need from earlier` names Grade 6–8 *Curiosity* ideas (the book itself points to them).

## Done
- nothing yet

## Corrections
- none yet

## Claimed
- ch-07 · 2026-12-10 03:45 UTC

## What's next (in this order)
1. Setup + ch-07 Work, Energy, and Simple Machines (exam chapters first)
2. ch-09 Atomic Foundations of Matter, then ch-11 Reproduction (Unit Test 2 on 11 Dec: ch-07, 09, 11)
3. ch-08, ch-10, ch-12, ch-13, one per run
4. ch-01 … ch-06 in book order.
