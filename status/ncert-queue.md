# NCERT queue · Classes 9–12 (admin decision, 10 Dec 2026)

_Niyaz, 10 Dec 2026: NCERT class and subject content gets most of the effort. **One** scheduled task, "ng: NCERT notes, Classes 9–12", runs **every 3 hours** and always moves forward through this file. It replaces the Class 9 task. Library, Feynman, HVAC and IELTS run on their own weekly tasks and are not in this queue._

Every run does **one item**: read that chapter's NCERT PDF from Niyaz's Google Drive (folder NCERT → Class 9 / 10 / 11 / 12), write the chapter or upgrade it, find what is missing and add something new, and write the chapter's PDF-to-text recipe (`book.json`) for that book's layout. Then tick the item, write what it learnt in `status/ncert-lessons.md`, and push.

**Class by class (Niyaz, 10 Dec 2026, evening):** finish all of Class 9, then Class 10, then Class 11, then Class 12. No more alternating. The point is to learn on the way: every run reads `status/ncert-lessons.md` first and leaves notes for the next run, so the notes get better as the queue climbs from Class 9 to Class 12.

## Priority first: Class 12 question banks (Niyaz, 13 Dec 2026)
Boards are close (Physics 16 Feb, Chemistry 27 Feb) and the Class 12 banks are thin (13 Dec: Physics about 12 questions a chapter, Chemistry about 16; bank-check gives Physics 3 fresh papers and Chemistry 2, target 4). **Until this list is empty, every run takes its first unticked item before any class lane.**
- Each item: one chapter. Bring `questions.json` to **about 25 questions** as a ladder (warm-up → board level → harder), every type the pattern uses, new questions added **at the end** (ids never change), each with a hint, an answer-script model answer (CLAUDE.md §5) and a scheme that adds up; check every number by computation. Fix any old question in that chapter that lacks a hint or script-style answer. No other files need touching unless a question exposes a gap in the notes.
- Then run `node scripts/bank-check.mjs <subject> --class 12` and write its "fresh papers" line in the run line. When a subject reaches 4 fresh papers, tick its remaining items `- [x] (bank full)` and move on.
- Order: thinnest chapter first, as listed. A Priority item skips the recipe and innovation steps; reading the NCERT chapter is still done, so new questions follow its exercises and examples (never copied).
- [x] physics ch-08 (9 → 25 Qs)
- [x] physics ch-13 (9 → 25 Qs; physics bank reached 4 fresh papers)
- [x] (bank full) physics ch-04 (10 Qs)
- [x] (bank full) physics ch-05 (10 Qs)
- [x] (bank full) physics ch-06 (10 Qs)
- [x] (bank full) physics ch-07 (10 Qs)
- [x] (bank full) physics ch-11 (10 Qs)
- [x] (bank full) physics ch-10 (11 Qs)
- [x] (bank full) physics ch-12 (11 Qs)
- [x] (bank full) physics ch-09 (12 Qs)
- [x] (bank full) physics ch-03 (13 Qs)
- [x] (bank full) physics ch-14 (13 Qs)
- [x] (bank full) physics ch-02 (15 Qs)
- [x] chemistry ch-10 (12 → 25 Qs)
- [x] chemistry ch-06 (13 → 26 Qs)
- [x] chemistry ch-07 (13 → 26 Qs; chemistry bank reached 4 fresh papers)
- [x] (bank full) chemistry ch-05 (14 Qs)
- [x] (bank full) chemistry ch-09 (14 Qs)
- [x] (bank full) chemistry ch-04 (15 Qs)
- [x] (bank full) chemistry ch-03 (17 Qs)
- [x] (bank full) chemistry ch-01 (18 Qs)
- [x] (bank full) chemistry ch-08 (19 Qs)
- [x] (bank full) chemistry ch-02 (21 Qs)
- [x] english-core reading-case (3 → 25 Qs)
- [x] english-core reading-unseen (3 → 25 Qs)
- [x] english-core writing-article-report (6 → 25 Qs)
- [x] english-core writing-invitation (6 → 25 Qs)
- [x] english-core writing-letter (6 → 25 Qs)
- [x] english-core writing-notice (6 → 25 Qs)
- [x] english-core flamingo-01 (8 → 25 Qs)
- [x] english-core flamingo-02 (8 → 25 Qs)
- [x] english-core flamingo-03 (8 → 25 Qs)
- [x] english-core flamingo-04 (8 → 25 Qs)
- [x] english-core flamingo-05 (8 → 25 Qs)
- [x] english-core flamingo-06 (8 → 25 Qs)
- [x] english-core flamingo-07 (8 → 25 Qs)
- [ ] english-core flamingo-08 (8 → 25 Qs)
- [ ] english-core: other chapters under 10 questions (the 8-question texts), one per run, lowest first

## Priority 2: Class 12 Science on the latest rules (Niyaz, 15 Dec 2026)
_Niyaz, 15 Dec 2026: "Prioritize class 12th science, recheck notes, links as per latest guidelines", then a task every 4 hours from Class 10 onwards. The audit of 15 Dec found every Class 12 chapter without videos; the thread "Audit Class 9 and 12, then schedule Class 10" added 33 checked videos to Physics (all 14 chapters) and 18 to Chemistry (all 10), plus "You need from earlier" boxes in Chemistry. What is left is below. **Runs take these after the Priority list above and before any class lane.**_
- Each item is a **latest-rules pass on two chapters** (they are lighter than a new chapter): bring each chapter up to CLAUDE.md §4d and §1e as they stand now. (1) **Videos** (step 4c): 2–5 `ng-video` per chapter, oEmbed-checked, exactly the section's idea at Class 12 level; Khan Academy India - English has a full NCERT Class 12 series (search `Khan Academy India <topic>` with WebSearch on youtube.com); keep the ones already there. (2) **X cards** for the admin: 1–3 if credible posts exist, else none. (3) **Quick check** (`ng-numerical`, `ng-fill` or `ng-explain`) before every section's **In one breath:** that lacks one. (4) **"You need from earlier"** box after the opening paragraph if missing (3–4 earlier ideas with class and chapter). (5) **Dictionary links**: at least 15 per chapter, reusing entries. (6) 1–4 **timeline events** if the chapter has none. Keep notes under 3 600 words (build-index warns): blocks and boxes are cheap, prose is not. No NCERT recipe needed in this pass.
- Order = board dates (Physics 16 Feb, Chemistry 27 Feb, Maths 9 Mar, Biology 25 Mar). Tick each line when both chapters are done; record counts in the run line.
- [ ] physics ch-02 + ch-03 (quick checks 5/9 and 4/7; dictionary 6 and 4 links)
- [ ] physics ch-04 + ch-05 (quick checks 3/9 and 4/5; dictionary 0 and 13)
- [ ] physics ch-06 + ch-07 (quick checks 4/6 and 5/7; dictionary 0 and 8)
- [ ] physics ch-10 + ch-11 (quick checks 3/5 and 3/5; dictionary 0 and 3)
- [ ] physics ch-12 + ch-14 (quick checks 3/5 and 2/6; dictionary 6 and 4)
- [ ] physics ch-08 + ch-13 (one more video each if a good one exists; dictionary 15 and 0; ch-13 quick checks 4/5)
- [ ] chemistry ch-01 + ch-02 (quick checks 7/9 and 3/9; one more video for ch-01)
- [ ] chemistry ch-03 + ch-04 (quick checks 5/9 and 7/12; ch-03 needs a second video)
- [ ] chemistry ch-05 + ch-06 (quick checks 6/10 and 1/10)
- [ ] chemistry ch-07 + ch-08 (quick checks 3/10 and 4/8; one more video each)
- [ ] chemistry ch-09 + ch-10 (quick checks 3/8 and 4/11)
- [ ] maths ch-01 + ch-02 (no videos yet; You need from earlier box missing in every Maths chapter)
- [ ] maths ch-03 + ch-04
- [ ] maths ch-05 + ch-06
- [ ] maths ch-07 + ch-08
- [ ] maths ch-09 + ch-10
- [ ] maths ch-11 + ch-12
- [ ] maths ch-13
- [ ] biology ch-01 + ch-02 (no videos yet; You need from earlier box missing in every Biology chapter)
- [ ] biology ch-03 + ch-04
- [ ] biology ch-05 + ch-06
- [ ] biology ch-07 + ch-08
- [ ] biology ch-09 + ch-10
- [ ] biology ch-11 + ch-12
- [ ] biology ch-13 + practicals ch-14 … ch-19 (practicals: one video each only where a demonstration of the experiment helps; quick checks)

## How a run picks its item
- **First the Priority list above** while it has unticked items. Then **lanes go in class order, one at a time:** Class 9 → Class 10 → Class 11 → Class 12. The run takes the first unticked item of the lowest class that still has one. **Next lane** just names that class; a run leaves it unchanged until the class is empty, then sets it to the next class.
- Skip an item listed under **Claimed** less than 3 hours ago; an older claim belongs to a failed run, so take it.
- An item that cannot be done (PDF missing from Drive, book not current) gets `- [!]` and one line why; the run then takes the next item of the same class.
- **Scope for now (Niyaz, 10 Dec 2026):** Class 9 → Class 10 → Class 11 **Science stream** → Class 12 **Science stream**. No Commerce or Humanities.
- **Science and Maths focus:** see the standing rules at the top of `status/ncert-lessons.md` (Science written silently for a future doctor; Maths strong).
- **15 Dec 2026 (Niyaz): every 4 hours, Class 10 onwards.** The task "ng: NCERT notes, Class 12 latest rules then Class 10 onwards (every 4 hours)" replaces the 2-hourly task, which stays off. It skips the Class 9 section (the hourly Class 9 task finishes that). When Class 9 is empty, the hourly task switches **itself** off and must **not** switch the 2-hourly task back on.
- When every lane is empty, the task **switches itself off** (update_trigger enabled=false) and tells Niyaz the queue is done, so Niyaz can decide what comes next. It does not start anything new on its own.
- (Until 10 Dec evening the lanes alternated A → B → A → C; Class 12 physics ch-01 and Class 9 science ch-10 were done that way.)

**Next lane:** Priority (Class 12 English Core question banks), then Priority 2 (Class 12 latest rules), then Class 10 (book-name backfills first), Class 11, Class 12. Since 16 Dec 2026 the hourly task "ng: NCERT notes, Class 12 first then Class 10 → 11 → 12" carries the whole queue and switches itself off only when every lane through Class 12 is ticked.

## Claimed
- 12 english-core flamingo-08 · 2026-12-16 22:25 UTC

## What every run does (the steps are in the task's prompt; this is the summary)
0. **Read `status/ncert-lessons.md` first** and apply it: it is what earlier runs learnt about note-taking, the books' layouts and mistakes to avoid. It overrides habit, never CLAUDE.md.
1. **Read the book first.** The chapter's PDF from Drive (`download_file_content`, then `pdftotext -layout` in /tmp; never commit a PDF, never put Drive file ids or book text in the repo). List every section heading and box of the chapter.
2. **Read our notes** (the chapter if it exists, and the chapter before it). Write down what is missing against the book (sections, figures, activities, exercise questions) and against CLAUDE.md §4d. Fill every gap.
3. **New chapter** (Classes 9, 10, 11): all six files, as the subject's status file "Conventions" say. **Existing chapter** (Class 12, and Class 10 Maths): a detailed NCERT pass like Biology ch-01/02 and Chemistry ch-04/05: an NCERT map line under every `##` (sections, figures, exercise questions pointed to), the missing ideas in our own words, own figures with pins, `ng-draw`/`ng-derive`/`ng-explain` where the book asks students to draw, derive or explain, questions to about 25 with answer-script answers, deck kept at 8–15 cards.
4. **Innovate once per chapter**, inside what the app already has (CLAUDE.md §4h technical extras first: discovery cards, `ng-lab`, `sheets.md`, `timeline.json`; or): a living diagram (`ng-steps` or `ng-graph` that shows the idea moving), a discovery card (where the idea came from), a printable derivation or diagram sheet, a common-error clinic (three wrong answers and why), a famous problem, a big-ideas timeline. Technical pages stay clean (no ornate decoration; that look is only for poems and literature). Say in the status file what was tried. An idea that needs new app code goes under **Ideas for the Site chat** below, not into the app.
4b. **Big ideas timeline** (every chapter, admin decision 13 Dec 2026; rules in CLAUDE.md §4h): add 1–4 events for this chapter to the subject's `timeline.json` (start the file if the subject has none), linked with `chapter`, honest dates (`circa` when approximate), our own words; add a public-domain picture when a good one exists. Say how many events were added in the run line.
4c. **Videos for everyone, X links for the admin** (Niyaz, 15 Dec 2026; rules in CLAUDE.md §1e and §4c; skipped for a Priority question-bank item). Every chapter written or touched gets 2–5 `ng-video` tiles where moving pictures teach better than the page (at most one per `##`, after the explanation, before the quick check), each teaching exactly that section's idea at the class's level from a reputable educational channel, checked with WebFetch of `https://www.youtube.com/oembed?url=<watch link>&format=json` (title and channel copied from it; never a guessed id); beyond-level videos get `audience: admin`. Plus 1–3 admin-only `<aside class="side-note x-link">` cards (format as in Class 9 Maths ch-08) for credible X posts found with WebSearch, before the section's **In one breath:**; none if nothing credible. **Backfill:** each run also gives videos to one earlier chapter of the class it is working on that has no `ng-video` yet (Maths, Science first). Counts go in the run line.
5. **Recipe** (`book.json`, `status/ncert-books.md`): pages, start/end anchors (≤ 6 words), `skip` boxes, `sections` mapped to our `##` headings, `columns` / `verse` / `stanzas` / `play` as the layout needs. Check it with the real `reflow()` on the downloaded PDF and on a 390 px screen. Add the row to the Recipes table there.
5b. **Layout map** (`bookmap.json`, how-to in `status/ncert-books.md` → Layout maps): run `node scripts/bookmap.mjs` on the chapter's PDF with `--review`, look at every page picture, fix the recipe or the map, `--write`, set `checked`.
6. **Extraction logic** (admin decision, 10 Dec 2026: an exception to CLAUDE.md §6 for this task only). When a book's layout cannot be expressed in `book.json` (two columns with side boxes, Hindi conjuncts, tables, margin notes, equations), the run may improve `reflow()` / `fileCode()` in `app/books.js` and `schemas/book.schema.json`, keeping the change small: output for the earlier recipes of that book family must not change (compare before/after), `node tests/smoke.mjs` passes, `CACHE_VERSION` in `sw.js` is bumped. Record the change under **Reader changes** in `status/ncert-books.md`. Nothing else in `/app`, `/styles`, `index.html` is touched.
7. `build-index` 0 warnings; `content-check <subject> <chapter> --class=<N>` 0 FAIL / 0 WARN; commit `<subject> (class N): <chapter> …`; update the subject's status file and tick the item here.
8. **Leave notes for the next run** in `status/ncert-lessons.md` (rules at the top of that file): 3–6 short lines under **Run notes**, what this chapter taught you about writing better notes. Every 8th run (or when Run notes pass about 40 lines) condense them into **Lessons**, so the file stays under about 6 KB.

## Class 9 (lane B): new chapters, every subject
Details per subject in `status/class-9/<subject>.md` and `status/class-9/roadmap.md`.
- [x] science ch-07 · [x] ch-08 · [x] ch-09 · [x] ch-11
- [x] science ch-10
- [x] science ch-12
- [x] science ch-13
- [x] science ch-01
- [x] science ch-02
- [x] science ch-03
- [x] science ch-04
- [x] science ch-05
- [x] science ch-06
- [x] english poem-08
- [x] maths setup + ch-01
- [x] maths ch-02
- [x] maths ch-03
- [x] maths ch-04
- [x] maths ch-05
- [x] maths ch-06
- [x] maths ch-07
- [x] maths ch-08
- [x] maths ch-09
- [x] maths ch-10
- [x] maths ch-11
- [x] maths ch-12
- [x] maths ch-13
- [x] maths ch-14
- [x] social-science ch-03
- [x] social-science ch-04
- [x] social-science ch-05
- [x] social-science ch-06
- [x] social-science ch-07
- [x] social-science ch-08
- [x] social-science ch-09
- [x] social-science ch-10
- [x] social-science ch-11
- [x] social-science ch-12
- [x] social-science ch-13
- [x] social-science ch-14
- [x] social-science ch-15
- [x] social-science ch-01/02 quality pass
- [x] hindi setup + ch-01
- [x] hindi ch-02
- [x] hindi ch-03
- [x] hindi ch-04
- [x] hindi ch-05
- [x] hindi ch-06
- [x] hindi ch-07
- [x] hindi ch-08
- [x] hindi ch-09
- [x] hindi ch-10
- [x] hindi ch-11
- [x] hindi ch-12
- [x] latest-rules leftovers (audit 15 Dec 2026): recipes (`book.json`) for science ch-07, ch-08, ch-09, ch-11 and english prose-08, poem-07; 1–3 timeline events for science ch-11 (none yet). Videos for Science chapters come from each run's backfill step.

## Books on Drive (inventory, 16 Dec 2026)
_Niyaz added every NCERT book for Classes 10–12 to Drive on 16 Dec 2026: "our focus is to get best notes till class 12th of the available books on drive and as discussed earlier medical focus science notes". The lanes below are built from these books. Folder names on Drive do not always match the book: always go by the file code._
| Class | Book (file code) | Chapters on Drive | Notes |
|---|---|---|---|
| 10 | Science (jesc1) | 101–113 | |
| 10 | Mathematics (jemh1) | 101–114 | on the site; pass + recipes |
| 10 | First Flight (jeff1), Footprints without Feet (jefp1) | 101–109 each | Words and Expressions 2 (jewe2) is a workbook: not in the queue |
| 10 | Kshitij 2 (jhks1), Kritika 2 (jhkr1) = Hindi Course A | 101–112, 101–103 | |
| 10 | Sparsh 2 (jhsp1), Sanchayan 2 (jhsy1) = Hindi Course B | 101–114, 101–103 | |
| 10 | History (jess1), Geography (jess2), Political Science (jess3), Economics (jess4) | 101–107, 201–205, 301–305, 401–405 | Geography 206–207 missing: fetch from ncert.nic.in. History has 7 files: check against the current 5-chapter book before setup |
| 11 | Physics I/II (keph1, keph2), Chemistry I/II (kech1, kech2), Biology (kebo1), Mathematics (kemh1) | 7+7, 6+3, 19, 14 | |
| 11 | Hornbill (kehb1), Snapshots (kesp1) | 12, 5 | English Core. Woven Words (keww1) = English Elective: in the queue |
| 11 | Aroh 1 (khar1), Vitan 1 (khvt1) | 16, 5 | Hindi Core. Antra 1 / Antral 1 (khat1, khan1) = Hindi Elective: in the queue |
| 12 | Physics I (leph1), Chemistry I/II, Biology, Mathematics I/II | 8, 5+5, 13, 6+7 | **Physics Part II folder is empty**: fetch leph2xx from ncert.nic.in (Root YE bundle, see lessons) |
| 12 | Flamingo (lefl1), Vistas (levt1) | 13, 6 | English Core. Kaleidoscope (lekl1) = English Elective: in the queue |
| 12 | Aroh 2 (lhar1), Vitan 2 (lhvt1) | 15, 3 | Hindi Core. Antra 2 / Antral 2 (lhat1, lhan1) = Hindi Elective: in the queue |
_Niyaz's answers, 16 Dec 2026: Class 11 Maths kept (after Physics); **every Hindi and English book on Drive** for Classes 11–12, Core and Elective (Elective subjects `english-elective` and `hindi-elective`, after the Core ones); Class 10 Hindi both courses, A first; the order below; a book-name page for every English and Hindi book, Kaveri and Ganga included. The Class 10 workbook Words and Expressions 2 stays out._

## Book-name pages (Niyaz, 16 Dec 2026)
_Niyaz: "for each english or hindi book write a short introduction on book name itself; we can't ignore the beautiful names ncert has given to books."_
- Every English and Hindi book gets an **About the book** chapter at the front of its first unit: id `about-<book>` (e.g. `about-first-flight`, `about-kshitij`), `number: 0`, title "About the book: <Name>" (Hindi books in Hindi: "पुस्तक के बारे में: क्षितिज").
- **What it holds** (notes.md, 600–1 200 words, in the book's language): what the name means, literally and as an image (Flamingo: a bird that flies far and stands on one leg; Kshitij: the horizon, where earth meets sky and which moves as you walk towards it; Kaveri and Ganga: rivers that carry and feed); why the name fits this book; one short paragraph per unit or text on how it connects to the name; one discovery-style side note if the word has a story (etymology, the real bird, the river); our own small SVG where a picture helps (a horizon line, a flamingo's flight). Ends with an `ng-explain` ("in three lines, why is this book called …?") and a `:::tip How to use the title in an answer` (theme answers, article openings). Our own words; **no claim about why NCERT chose the name unless NCERT's own foreword says so** (read the prelims `…ps` file: quote at most a few words, credited); otherwise say "the name suggests …".
- Also: 4–6 `[[…]]` dictionary links (the name itself gets an entry, kind `word`, with a sense for the book), `mustknow.md` (six headings, short: the name's meaning, the unit links), `cards.json` 8 cards (the name + one per unit or text), `questions.json` about 8 questions (MCQ and 2–3-mark theme questions linking texts to the title, answer-script answers), `formulas.md` a one-line facts section. No recipe or videos needed.
- A book-name page is one queue item and is done **before the book's first text**. Books already on the site get theirs as backfill items in the Class 10 lane (Class 9 Kaveri and Ganga, Class 12 Flamingo and Vistas).

## Class 10 (lane C): every subject
Check which book is current for 2026–27 before the first chapter of each subject (CLAUDE.md §1). The Class 10 Maths model is `status/class-10/maths.md`. Order (16 Dec 2026): Science first (written for a future doctor, silently), then the Maths pass, English, Hindi, Social Science. Book-name backfills come first because they are short.
- [ ] about-kaveri (Class 9 English, book-name page, backfill)
- [ ] about-ganga (Class 9 Hindi, book-name page, backfill)
- [ ] about-flamingo (Class 12 English Core, book-name page, backfill)
- [ ] about-vistas (Class 12 English Core, book-name page, backfill)
- [ ] science setup + ch-01 (then one chapter per run in book order, ch-01 … ch-13; split into items when reached)
- [ ] maths learning-quality pass (§4d gaps 1, 2, 3, 6, 7) + recipe, in the order its status file gives: ch-02, 03, 04, 05, 08, 09, 11, 12, 13, 14, 01, 07; one chapter per run
- [ ] english setup + about-first-flight, then First Flight texts in book order, one per run
- [ ] english about-footprints-without-feet, then Footprints without Feet texts, one per run
- [ ] hindi setup (Course A and Course B as two books in one subject, or two subjects if the app needs it: decide at setup and write it in the status file) + about-kshitij, then Kshitij chapters, one per run
- [ ] hindi about-kritika, then Kritika chapters
- [ ] hindi about-sparsh, then Sparsh chapters
- [ ] hindi about-sanchayan, then Sanchayan chapters
- [ ] social-science setup + every chapter, one per run (History, Geography, Political Science, Economics; split into items when reached)

## Class 11 (lane D): Science stream (Biology, Chemistry, Physics first; then Maths, English, Hindi: Core then Elective)
School year: provisional pattern. Science written for a future doctor, silently (status/ncert-lessons.md).
- [ ] biology setup + every chapter, one per run (kebo1, 19 chapters)
- [ ] chemistry setup + every chapter, one per run (kech1 + kech2, 9 chapters)
- [ ] physics setup + every chapter, one per run (keph1 + keph2, 14 chapters)
- [ ] maths setup + every chapter, one per run (kemh1, 14 chapters)
- [ ] english-core setup + about-hornbill, then Hornbill texts, one per run
- [ ] english-core about-snapshots, then Snapshots texts
- [ ] hindi-core setup (add it to the Science stream in data/classes.json) + about-aroh, then Aroh chapters, one per run
- [ ] hindi-core about-vitan, then Vitan chapters
- [ ] english-elective setup (add it to the Science stream in data/classes.json) + about-woven-words, then Woven Words texts, one per run
- [ ] hindi-elective setup (add it to the Science stream) + about-antra, then Antra chapters, one per run
- [ ] hindi-elective about-antral, then Antral chapters

## Class 12 (lane A): Science stream, detailed NCERT pass + recipe on every chapter
Physics (16 Feb) first, then Chemistry (27 Feb), Maths (9 Mar), Biology (25 Mar), English Core (5 Mar; its chapters are texts, so the pass is recipe + gaps, never the text). Status files: `status/class-12/<subject>.md`.
- [x] physics ch-01
- [ ] physics ch-02
- [ ] physics ch-03
- [ ] physics ch-04
- [ ] physics ch-05
- [ ] physics ch-06
- [ ] physics ch-07
- [ ] physics ch-08
- [ ] physics ch-09 (collector's pilot is live: recipe + gaps only)
- [ ] physics ch-10
- [ ] physics ch-11
- [ ] physics ch-12
- [ ] physics ch-13
- [ ] physics ch-14
- [ ] chemistry ch-01
- [ ] chemistry ch-02
- [ ] chemistry ch-03
- [ ] chemistry ch-04 (NCERT pass done: recipe + innovation only)
- [ ] chemistry ch-05 (NCERT pass done: recipe + innovation only)
- [ ] chemistry ch-06
- [ ] chemistry ch-07
- [ ] chemistry ch-08
- [ ] chemistry ch-09
- [ ] chemistry ch-10
- [ ] maths ch-01
- [ ] maths ch-02
- [ ] maths ch-03
- [ ] maths ch-04
- [ ] maths ch-05
- [x] maths ch-06
- [ ] maths ch-07
- [ ] maths ch-08
- [ ] maths ch-09
- [ ] maths ch-10
- [x] maths ch-11
- [ ] maths ch-12
- [ ] maths ch-13
- [ ] biology ch-01 (NCERT pass done: recipe + innovation only)
- [ ] biology ch-02 (NCERT pass done: recipe + innovation only)
- [ ] biology ch-03
- [ ] biology ch-04
- [ ] biology ch-05
- [ ] biology ch-06
- [ ] biology ch-09
- [ ] biology ch-10
- [ ] biology ch-07
- [ ] biology ch-08
- [ ] biology ch-11
- [ ] biology ch-12
- [ ] biology ch-13
- [ ] english-core flamingo-01 … flamingo-08, poem-01 … poem-05, vistas-01 … vistas-06: one text per run, recipe + gaps (split this line into items when the lane reaches it)
- [ ] hindi-core setup (add it to the Science stream in data/classes.json) + about-aroh, then Aroh 2 chapters (lhar1), one per run (added 16 Dec 2026)
- [ ] hindi-core about-vitan, then Vitan 2 chapters (lhvt1)
- [ ] english-elective setup (add it to the Science stream in data/classes.json) + about-kaleidoscope, then Kaleidoscope texts (lekl1), one per run
- [ ] hindi-elective setup (add it to the Science stream) + about-antra, then Antra 2 chapters (lhat1), one per run
- [ ] hindi-elective about-antral, then Antral 2 chapters (lhan1)

## Ideas for the Site chat
- (15 Dec 2026, Hindi ch-01) **Ganga (Class 9 Hindi) PDFs read garbled in pdf.js**: the font's glyph-to-Unicode map puts ि and matras in the wrong place ("जदन" for दिन) and dialogue lines with the − dash are classed as equations. A reader fix (a Devanagari reorder pass for pre-base ि, and no *Equation* class for lines that are mostly Devanagari) would let every Ganga recipe map its sections.
_(ideas a run had that need new app code; the Site chat picks them up)_
- 2026-12-10 · Sheets: allow a third heading kind, `## Diagram sheet:` (draw-from-memory list + "marks examiners look for"), for biology and earth-science chapters whose 5-markers are diagrams (carbon and nitrogen cycles, ch-13), not derivations. build-index now rejects it.
- 2026-12-10 · Reader (`app/bookflow.js`): (1) `readPages` joins a margin-panel line and the main-column line beside it into one segment when they share a baseline (Exploration Science pp. with *Meet a Scientist* / *Pause and Ponder* panels, iesc101 pp. 2 and 4), so neither the recipe nor a layout map can separate them; split a line at a gap wider than about 3 × the font size. (2) Section matching moves past the whole block after a match (`from = i + 2`), so a second anchor inside the same paragraph is never found (iesc101 *Mathematics*); search the rest of the marked block once more before moving on. Check every earlier recipe before and after.
- 2026-12-12 · Dictionary: `nucleus` has only the atom's sense for Class 9 science, so the Cell chapter could not link it. Site chat: let a link pick a sense (e.g. `[[nucleus|nucleus#cell]]`), or add a separate entry.

## Run log
_(one line per run: UTC time · lane · item · what was added · what the next run takes)_
- 2026-12-10 11:57 UTC · A · Class 12 physics ch-01 · NCERT map lines, electroscope figure, 5 quick checks, error-clinic innovation, questions 13→25, 15 new dictionary words (20 links), recipe with the new `maths` reader mode · next: lane B, Class 9 science ch-10
- 2026-12-10 14:55 UTC · B · Class 9 science ch-10 Sound Waves · new chapter: 13 sections, living wave graph + piston steps innovation, 26 questions, 12 cards, 20 new dictionary terms (+2 senses), recipe iesc110 (PDF > 10 MB Drive limit: anchors from the text extract, reflow() not run) · next: lane A, Class 12 physics ch-02
- 2026-12-10 17:56 UTC · Class 9 · science ch-12 Patterns in Life · new chapter: 18 sections, five-kingdom key figure + yeast walk-through, water-to-land living diagram, Class 9 Science big-ideas timeline started (18 events), 26 questions, 13 cards, 29 new dictionary terms, recipe iesc112 (PDF > 10 MB: anchors from the text extract, reflow() not run) · next: Class 9 science ch-13
- 2026-12-10 20:59 UTC · Class 9 · science ch-13 Earth as a System · new chapter: 16 sections, living sunlight-by-latitude graph, first Class 9 Sheets page (Thar solar estimate), 6 timeline events, 26 questions, 13 cards, 26 new dictionary terms (+1 sense), recipe iesc113 tested with the real reflow() (15/15 sections) · next: Class 9 science ch-01
- 2026-12-10 23:56 UTC · Class 9 · science ch-01 Exploration (nature of science) · new chapter: 11 sections, reaction-time lab with living ruler-fall graph, Sheets page (heartbeats in a lifetime, rice for a month), 3 timeline events, 3 discovery cards, 26 questions, 12 cards, 21 new dictionary terms (+2 senses), recipe iesc101 tested with the real reflow() (9/10 sections; margin panels merge into the text) · next: Class 9 science ch-02
- 2026-12-12 09:00 UTC · Class 9 · science ch-02 Cell · new chapter: 17 sections, labelled microscope / plant / animal cell / mitochondrion figures with pins, protein-path living drawing, living graph of mitochondria area (∛n × folds), Sheets page (cells in a body; why a cell can't be a football), 3 discovery cards, 7 timeline events, 26 questions, 13 cards, 24 new dictionary terms, recipe iesc102 tested with the real reflow() (16/16 sections) · the claim of 11 Dec 02:44 UTC had failed with nothing pushed · next: Class 9 science ch-03
- 2026-12-12 12:02 UTC · Class 9 · science ch-03 Tissues in Action · new chapter: 19 sections, meristem / sunflower-stem / knee / neuron figures with pins, onion-root living graph (cut tips stop growing), Sheets page (biceps pull as a lever; red cells made per second), 3 discovery cards, 4 timeline events, 26 questions, 14 cards, 26 new dictionary terms + a Class 9 sense on neuron, recipe iesc103 tested with the real reflow() (18/18 sections); lessons condensed (run 7) · next: Class 9 science ch-04
- 2026-12-12 15:00 UTC · Class 9 · science ch-04 Describing Motion · new chapter: 13 sections, own number-line, position-time, v-t area and circle-velocity figures with pins, two living graphs (stopping distance vs speed; position-time with u and a sliders), Sheets page (derivation sheet of all three equations; fly between two cyclists; is the two-second rule enough?), 3 discovery cards, 4 timeline events, 26 questions, 13 cards, 23 new dictionary terms + a Class 9 sense on scalar, recipe iesc104 tested with the real reflow() (12/12 sections) · next: Class 9 science ch-05
- 2026-12-12 18:00 UTC · Class 9 · science ch-05 Exploring Mixtures and their Separation · new chapter: 18 sections, own distillation and separating-funnel figures with pins, crystallization steps drawing, living solubility-curve graph (crystals on cooling), Sheets page (seawater for a kilogram of salt; how often the kidneys filter the plasma), 4 discovery cards, 4 timeline events, 26 questions, 13 cards, 28 new dictionary terms + a Class 9 sense on concentration, recipe iesc105 tested with the real reflow() (17/17 sections) · next: Class 9 science ch-06
- 2026-12-12 20:56 UTC · Class 9 · science ch-06 How Forces Affect Motion · new chapter: 13 sections, own net-force, forces-on-a-box and walking figures with pins, Galileo-ramps steps drawing, two living graphs (push a cart against friction; force vs stopping time), Sheets page (derivation sheet for joined objects; horse-and-cart paradox; why you bend your knees), 3 discovery cards, 4 timeline events, 26 questions, 13 cards, 25 new dictionary terms, recipe iesc106 tested with the real reflow() (13/13 sections); Class 9 Science is now complete · next: Class 9 english poem-08
- 2026-12-12 23:50 UTC · Class 9 · english poem-08 Believe in Yourself · new chapter: 13 sections, climb `ng-figure` with 6 pins + `ng-draw`, common-error clinic innovation, 25 questions, 9 cards, 17 new dictionary words + 2 great lines, recipe iebe108 p. 16 tested with the real reflow() (4/4 stanzas) + bookmap.json; all 16 Class 9 English texts are done · next: Class 9 maths setup + ch-01
- 2026-12-13 02:57 UTC · Class 9 · maths setup + ch-01 Coordinates · subject live (CBSE 2026-27 unit marks, provisional pattern, Advanced-level note), new chapter: 12 sections, own room-plan / quadrant / distance figures with pins, closest-point + Heron living graph, Sheets page (distance-formula derivation; Heron's walk to the river), 3 discovery cards, maths timeline started (6 events), 27 questions, 13 cards, 22 new dictionary terms, recipe iemh101 tested with the real reflow() (12/12 sections) · next: Class 9 maths ch-02
- 2026-12-13 05:58 UTC · Class 9 · maths ch-02 Introduction to Linear Polynomials · new chapter: 13 sections, own machine / matchstick / line-graph / slopes / parallel-lines figures with pins, living graph with slope and intercept sliders, Sheets page (two-point derivation sheet; Diophantus' age; where °C = °F), 3 discovery cards, 3 timeline events (+1 picture), 27 questions, 13 cards, 18 new dictionary terms + a maths sense on slope, recipe iemh102 tested with the real reflow() (12/12 sections); lessons condensed (run 13) · next: Class 9 maths ch-03
- 2026-12-13 08:49 UTC · Priority · Class 12 physics ch-08 question bank · 9 → 25 questions (5 MCQ, 2 A–R, 3 × 2-mark, 3 × 3-mark, a wave-equation case, 2 × 5-mark), hints added to the 4 old MCQ/A–R, broken LaTeX escapes fixed in the old 5-marker's scheme · bank-check: 3 fresh papers (3-mark gap closed; add next: 5-mark +3, III–IV, VII–VIII, IX) · next: physics ch-13
- 2026-12-13 11:49 UTC · Priority · Class 12 physics ch-13 question bank · 9 → 25 questions (4 MCQ, 2 A–R, 3 × 2-mark incl. a nucleon potential-energy sketch, 3 × 3-mark: O-16 binding energy, two Q values, 1 g of U-235 vs coal; a fusion-barrier case; 3 × 5-mark: fission BE/A estimate, nuclear density + neutron-star radius, p–p cycle + deuterium heater), hints added to the 4 old MCQ/A–R · bank-check: **4 fresh papers (target met)**, so the other Physics Priority items are ticked (bank full) · next: chemistry ch-10
- 2026-12-13 14:48 UTC · Priority · Class 12 chemistry ch-10 Biomolecules question bank · 12 → 25 questions (3 MCQ, 1 A–R, 2 × 2-mark, 3 × 3-mark incl. DNA base percentages, a blood-glucose hormones case, 3 × 5-mark: sucrose → invert sugar with masses and rotation, glucose pentaacetate yield, enzyme Eₐ rate ratio + Gly–Ala), 4 old written answers rewritten in script style with schemes repaired · bank-check: 3 fresh papers (add next: 5-mark +4, 3-mark +1) · next: chemistry ch-06
- 2026-12-14 15:30 UTC · Priority · Class 12 chemistry ch-06 Haloalkanes and Haloarenes (question bank, from lech201) · 13 → 26 questions: 3 MCQ, 1 A–R, 2 × 2-mark, 3 × 3-mark, 1 case (polyhalogen compounds), 3 × 5-mark (2-chlorobutane A–D + Wurtz yield 3.42 g; Cl o/p-directing + nitro-activated haloarenes; SOCl₂ 9.25 g + 4.48 L gas); 5 old answers rewritten in script style; two notes compare tables narrowed for 360 px · bank-check: 3 fresh papers (add next: 5-mark +1) · next: chemistry ch-07
- 2026-12-14 15:40 UTC · Priority · Class 12 chemistry ch-07 Alcohols, Phenols and Ethers (question bank, from lech202) · 13 → 26 questions: 3 MCQ, 2 A–R, 2 × 2-mark, 4 × 3-mark (incl. dehydration mechanism, Williamson pairs, tribromophenol 3.31 g, methyl-shift rearrangement), a methanol-poisoning/fermentation case, 1 × 5-mark (M 74 from H₂ volume); 7 old written answers rewritten in script style; notes tables and phenoxide labels fixed for 360 px · bank-check: **Chemistry 4 fresh papers (target met)**, remaining Chemistry items ticked bank full · next: Priority english-core (chapters under 10 questions, lowest first)
- 2026-12-14 16:56 UTC · Class 9 · maths ch-03 The World of Numbers · new chapter: 14 sections, own rational-line, √2-construction (+ steps to √3), square-root-spiral and number-family figures with pins, living |x − a| distance graph, `ng-derive` for the √2 proof, Sheets page (√2 derivation sheet; Āryabhaṭa's 62832/20000; 0.999… = 1), 3 discovery cards, 3 timeline events, 27 questions, 14 cards, 24 new dictionary terms, recipe iemh103 tested with the real reflow() (13/13 sections) · next: Class 9 maths ch-04
- 2026-12-14 17:57 UTC · Class 9 · maths ch-04 Exploring Algebraic Identities · new chapter: 15 sections, own cut-square (a ± b)², 3 × 3 (a + b + c)² grid and algebra-tiles figures with pins, tiles `ng-steps` + `ng-draw`, cube of 8 blocks, living graph of the 2ab gap, `ng-derive` for x³ + y³ + z³ − 3xyz, Sheets page ((a ± b)³ derivation; Ramanujan's 1729; odd numbers as differences of squares), 3 discovery cards, 3 timeline events, 27 questions, 14 cards, 16 new dictionary terms, recipe iemh104 tested with the real reflow() (8/8 sections); lessons condensed (run 20) · next: Class 9 maths ch-05
- 2026-12-14 19:00 UTC · Class 9 · maths ch-05 I'm Up and Down, and Round and Round (circles, iemh105 from Drive) · new chapter: 15 sections, 17 own figures generated from exact circle coordinates (7 `ng-figure` with pins, construction `ng-steps`, 3 `ng-draw`, `ng-derive` Theorem 9), two living graphs (radius along the bisector, chord vs distance), Sheets page (angle at the centre; broken-plate radius; Brahmagupta's cyclic kite), 27 questions, 15 cards, 20 new dictionary terms + 1 sense, 3 timeline events, recipe iemh105 14/14 sections · next: maths ch-06 Perimeter and Area (iemh106)
- 2026-12-14 20:55 UTC · Class 9 · maths ch-06 Measuring Space: Perimeter and Area (iemh106 from Drive) · new chapter: 16 sections, 14 own figures (5 `ng-figure` with pins, 3 `ng-steps`, 2 `ng-draw`), two living graphs (stagger by lane; rectangles of fixed perimeter), 8 `ng-numerical`, 2 `ng-derive`, Sheets page (A = πr² derivation; rope round the Earth; school-track stagger), 2 discovery cards, 27 questions, 13 cards, 13 new dictionary terms + 3 senses, 3 timeline events, recipe iemh106 15/15 sections (and the missing ch-05 recipe row added) · next: maths ch-07 Probability (iemh107)
- 2026-12-14 20:55 UTC · Class 9 · maths ch-07 The Mathematics of Maybe: Introduction to Probability (iemh107 from Drive) · new chapter: 13 sections, probability-scale and two-coin-tree `ng-figure` with pins + 2 `ng-draw`, snack-and-drink tree `ng-steps`, living law-of-large-numbers band graph, 6 `ng-numerical`, Sheets page (0 ≤ P ≤ 1 and complement derivation; Pascal–Fermat unfinished game; Galileo's three dice), 2 discovery cards, 27 questions, 13 cards, 19 new dictionary terms + 5 senses, 2 timeline events, recipe iemh107 12/12 sections · next: maths ch-08 Sequences and Progressions (iemh108)
- 2026-12-14 21:56 UTC · Class 9 · maths ch-08 Predicting What Comes Next: Exploring Sequences and Progressions (iemh108 from Drive) · new chapter: 15 sections, 8 own figures (5 `ng-figure` with pins, 3 `ng-draw`), two living graphs (AP on a line; the race, adding vs multiplying), `ng-derive` 1 + … + n, 5 `ng-numerical`, 5 mnemonics, 3 discovery cards + Gauss myth-check side note, Sheets page (derivation sheet + Virahāṅka's rhythms + chessboard grains), 27 questions, 14 cards, 15 new dictionary terms (20 links), 3 timeline events, recipe iemh108 12/12 sections · next: maths ch-09 Propositions and their Converses (iemh201)
- 2026-12-14 22:56 UTC · Class 9 · maths ch-09 Propositions and their Converses (iemh201 from Drive, Part II, 7 pages) · new chapter: 12 sections, 5 own figures with pins (if-then regions, isosceles altitude, factor pairs of 36, two triangles for the Pythagoras converse, equal-stick diagonals) + 2 plain (same area not congruent, 12-knot rope), 2 `ng-derive`, 2 `ng-draw`, living hinge graph (gap c vs √(a²+b²), crossing at 90°), `ng-steps` test-a-proposition, 1 `ng-numerical`, 4 mnemonics, 3 discovery cards (Euclid I.48, Fermat–Euler 641, Śulba cords), error-clinic tip; Sheets page (derivation sheet: Pythagoras converse; famous problems: Euler's 641, n² + n + 41); 27 questions, 13 cards, 17 new dictionary terms + a maths sense on hypothesis, 3 timeline events; recipe iemh201 10/10 sections · next: maths ch-10 How Quantities Combine: Understanding Data (iemh202)
- 2026-12-14 23:58 UTC · Class 9 · maths ch-10 How Quantities Combine: Understanding Data (iemh202 from Drive, Part II, 29 pages) · new chapter: 13 sections, own figures with pins (see-saw balance of a mixture, cluster, stacked and 100% stacked bar charts of one family-spending table), living mixing graph (pour in more of drink 2), `ng-derive` combined average, `ng-steps` table row → 100% bar, 7 `ng-numerical`, 4 mnemonics, error-clinic tips (share is not amount), 3 discovery cards (Brahmagupta's mean depth, Playfair, Nightingale with the existing picture); Sheets page (derivation sheet: weighted mean lies between + see-saw rule; famous problems: Simpson's paradox in the 1986 kidney-stone study, the Will Rogers move); 27 questions, 14 cards, 16 new dictionary terms + 4 maths senses, 3 timeline events; recipe iemh202 10/10 sections · next: maths ch-11 The World of Algorithms (iemh203)
- 2026-12-15 00:57 UTC · Class 9 · maths ch-11 The World of Algorithms (iemh203 from Drive, Part II, 14 pages) · new chapter: 14 sections, own figures with pins (divisors Venn of 84 and 120, tiling bars, Euclid's squares + `ng-draw`), long-division ladder, 2 `ng-steps` (column addition, squares), living graph (counting dots vs adding columns), `ng-derive` gcd(m, n) = gcd(n, m − n), 3 `ng-numerical`, 8 `ng-fill`, 4 mnemonics, Sheets page (derivation + hardest pair (89, 55) with Lamé + *Nine Chapters* mutual subtraction), 27 questions, 14 cards, 17 new dictionary terms, 3 timeline events, recipe 13/13 · next: maths ch-12 Quadrilaterals (iemh204)
- 2026-12-15 01:59 UTC · Class 9 · maths ch-12 Quadrilaterals (iemh204 from Drive, Part II, 34 pages) · new chapter: 15 sections, 12 own figures (7 with pins, 3 `ng-draw`, four-triangles `ng-steps`), living graph of a pushed frame's diagonals, 2 `ng-derive`, 5 `ng-numerical`, 5 mnemonics, 4 discovery cards; Sheets page (Midpoint Theorem + converse derivation; Sallows' three triangles; why any quadrilateral tiles); 27 questions, 14 cards, 22 new dictionary terms + 1 sense (30 links), 4 timeline events; recipe iemh204 15/15 sections · next: maths ch-13 Two Variables, One Line (iemh205)
- 2026-12-15 02:58 UTC · Class 9 · maths ch-13 Two Variables, One Line (iemh205 from Drive, Part II, 38 pages) · new chapter: 15 sections with one canteen pair (3x + 2y = 90, x + 4y = 80) carried from one bill to the crossing point; 6 own figures (5 with pins, 2 `ng-draw`), 2 living graphs (ax + by = c sliders; two phone plans and the break-even point), `ng-derive` (m is the slope), 6 `ng-numerical`, 8 `ng-fill`, 3 `ng-explain`, 3 mnemonics, Nine Chapters discovery card + Gauss side note; Sheets (ratio-test derivation; Sunzi's chickens and rabbits; Mahāvīra's swapped prices); 27 questions, 14 cards, 19 new dictionary terms (29 links), 4 timeline events; recipe iemh205 15/15 sections · next: maths ch-14 Surface Area and Volume (iemh206)
- 2026-12-15 03:59 UTC · Class 9 · maths ch-14 Math of Space: Surface Area and Volume (last Maths chapter) · new chapter: 16 sections, 8 own figures (5 with pins, 4 `ng-draw`), best-can and k/k²/k³ living graphs, Sheets (cone CSA two ways; least-metal can; Kepler's oranges), 27 questions, 14 cards, 19 new dictionary terms + 1 sense, 3 timeline events, recipe iemh206 16/16 · next: Class 9 social-science ch-03
- 2026-12-15 05:00 UTC · Class 9 · social-science ch-03 Atmosphere and Climate (iest103 from ncert.nic.in; over Drive's 10 MB limit) · new chapter: 15 sections, own pie / layers / zones / breeze / climate-graph figures with pins + 4 `ng-draw`, wind and monsoon `ng-steps`, living temperature-vs-height graph, 4 `ng-numerical`, 4 discovery cards, Sheets page (weight of the sky; Torricelli's mercury vs water), 26 questions, 14 cards, 20 new dictionary terms + 7 senses, 3 timeline events, recipe iest103 15/15 sections · next: Class 9 social-science ch-04 Early Humans (iest104)
- 2026-12-15 06:00 UTC · Class 9 · social-science ch-04 Early Humans and Beginning of Civilisation (iest104 from ncert.nic.in, 34 pages) · new chapter: 18 sections, 5 own figures with pins (3 `ng-draw`), 2 `ng-steps`, 3 `ng-numerical` (history clock, doubling weights, calendar slip), 4 mnemonics, 3 discovery cards, Sheets (Harappan weight box; cracking a script from two names), 28 questions, 14 cards, 20 new dictionary terms + 1 sense, 3 timeline events, recipe iest104 17/17 sections · next: Class 9 social-science ch-05 State and Society up to 1000 CE (iest105)
- 2026-12-15 07:02 UTC · Class 9 · social-science ch-05 State and Society up to 1000 CE (iest105 from ncert.nic.in, 42 pages) · new chapter: 20 sections, 5 own figures with pins (timeline ladder, family-to-empire ladder, saptāṅga wheel, āśhramas ladder, a trade-route sketch plotted from latitude and longitude) + 4 `ng-draw`, 2 `ng-steps` (kudavolai, Sudarshana lake), 4 `ng-numerical` (order travel days, ballot chance, one-sixth tax, guild interest), 5 mnemonics, 3 discovery cards (Arthaśhāstra 1905, Uttaramerur, Prinsep 1837), Sheets (Nāśhik endowment; how far a Mauryan order travelled), 27 questions, 14 cards, 21 new dictionary terms (25 links), 3 timeline events, recipe iest105 20/20 sections · next: Class 9 social-science ch-06 Democracy (iest106)
- 2026-12-15 07:57 UTC · Class 9 · social-science ch-06 Democracy (iest106 from ncert.nic.in, 24 pages) · new chapter: 19 sections, 3 own figures with pins (three organs, types tree, three tiers; 2 `ng-draw`), 2 `ng-steps` (RTI request, Emergency 1975–77), 4 `ng-numerical`, 3 mnemonics, 3 discovery cards, Sheets (one-minute speeches for 96.8 crore voters; Condorcet's paradox), 28 questions, 14 cards, 27 new dictionary terms (28 links), 3 timeline events, 3 videos for all + 1 admin, 0 X cards (none credible found), recipe iest106 19/19 · backfilled maths ch-02 (2 Khan Academy videos) · next: Class 9 social-science ch-07 Elections (iest107)
- 2026-12-15 08:58 UTC · Class 9 · social-science ch-07 Elections (iest107 from ncert.nic.in, 22 pages) · new chapter: 17 sections, 2 own figures with pins (five players, election ladder; 2 `ng-draw`), 3 `ng-steps`, 5 `ng-numerical`, living cube-rule graph FPTP vs PR (innovation), 3 mnemonics, 3 discovery cards, Sheets (most votes fewer seats; why the quota has +1), 27 questions, 13 cards, 24 new dictionary entries (27 links), 3 timeline events; videos 2 for all + 2 admin, X none found; recipe iest107 17/17 · backfilled Maths ch-04 (2 Khan Academy videos for all) · lessons condensed (run 35) · next: social-science ch-08
- 2026-12-15 09:56 UTC · Class 9 · social-science ch-08 Building Blocks in Economics: The Problem of Choice (iest108 from ncert.nic.in, 12 pages) · new chapter: 17 sections, PPC + systems figures with pins (2 `ng-draw`), living PPC graph (innovation), 4 `ng-numerical`, 5 mnemonics, 4 discovery cards, Sheets (bowed PPC, comparative advantage), 27 questions, 13 cards, 30 dictionary links (27 new), 3 timeline events, 3 videos + 2 admin-only, no X card found, recipe 16/16 · backfilled Maths ch-05 (4 videos) · next: social-science ch-09 The Price Puzzle; next backfill Maths ch-09
- 2026-12-15 11:10 UTC · Class 9 · social-science ch-09 The Price Puzzle: What Drives the Market (iest109 from ncert.nic.in, 19 pages) · new chapter: 19 sections, one made-up tomato market carried through (demand, supply, equilibrium figures with pins, 2 `ng-draw`, `ng-steps`), market-lab and shift-vs-movement living graphs (innovation), 8 `ng-numerical`, 3 mnemonics, 3 discovery cards, Sheets (evening tomatoes, water–diamond paradox), 28 questions, 13 cards, 19 new dictionary words (26 links), 3 timeline events, 4 videos + 1 admin, no X post found, recipe 18/18 · backfilled Maths ch-09 (1 Khan Academy video: isosceles both ways; no X) · next: social-science ch-10 Oceans and Life (Part 2, iest201)
- 2026-12-15 12:50 UTC · Class 9 · social-science ch-10 Oceans and Life (iest201 from ncert.nic.in, Part 2 ch 1, 20 pages) · new chapter: 15 sections, 5 own figures with pins (ocean floor, wave parts, spring vs neap, North Atlantic currents, maritime zones; 3 `ng-draw`), 2 `ng-steps`, tide-window living graph (innovation), 4 `ng-numerical`, 6 mnemonics, 4 discovery cards, Sheets (tsunami of 2004; India's EEZ), 28 questions, 13 cards, 28 dictionary links (24 new), 3 timeline events, 2 videos + 2 admin-only, no X post found, recipe 14/14 · backfilled Maths ch-12 (2 Khan Academy videos) · next: social-science ch-11 Life on Earth (iest202); next backfill Maths ch-13
- 2026-12-15 13:20 UTC · Class 12 · Priority: english-core reading-case question bank (no NCERT chapter: reading passages are our own) · 3 → 25 Qs: 9 warm-up MCQs on mini datasets (trend words, share, percentage points, fact vs opinion, chart choice, largest change, average, 'marginal', sample limits), 8 two-mark data items (trend, compare, self-selected sample, inference, points vs %, outlier, main finding, correlation), 5 new 10-mark passages with a 3-column table each (cycle lanes, canteen waste, reading survey, urban heat, beach litter; 6 × 1 + 2 × 2, passage inside the stem so papers are self-contained); old case q03 given a script-style top-level answer; notes table cut to 3 columns (0 WARN) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · next: english-core reading-unseen (3 Qs), then writing-article-report (6)
- 2026-12-15 13:00 UTC · Class 9 · social-science ch-11 Life on Earth · new chapter: 18 sections, energy-pyramid living graph + tiger and lungs famous problems, 30 questions, 13 cards, 21 new dictionary terms (+3 senses, 25 links), 3 timeline events, 2 videos for everyone, 0 admin-only, 0 X cards, recipe iest202 17/17 · backfill: maths ch-13 (2 Khan Academy videos; every Class 9 Maths chapter now has videos) · next: social-science ch-12, backfill science ch-01
- 2026-12-15 14:00 UTC · Class 9 · social-science ch-12 Resistance and Resilience: 1000–1700 CE (iest203 from Drive, Part 2 ch 3, 34 pages) · new chapter: 18 sections, siege-arithmetic idea carried through (fort plan + draw, living siege graph = innovation, numerical, Sheets, la5), 28 questions, 13 cards, 19 new dictionary terms (+1 sense, 24 links), 2 timeline events, 2 videos for everyone, 1 admin-only, 0 X cards; recipe iest203 18/18 · backfilled science ch-01 (1 video for everyone, 1 admin-only) · next: social-science ch-13 Governance and Public Policy (iest204)
- 2026-12-15 15:10 UTC · Class 9 · social-science ch-13 Governance and Public Policy (iest204 from Drive, Part 2 ch 4, 26 pages) · new chapter: 16 sections, output-vs-outcome idea carried through (sapling survival living graph = innovation, cost-per-tree numerical, Sheets *cheaper plan* + *rat tails of Hanoi*, la5), 28 questions, 14 cards, 22 new dictionary terms (28 links), 3 timeline events, 2 videos for everyone, 0 admin-only, 0 X cards; recipe iest204 16/16 · backfill: science ch-02 (1 video for everyone: Nucleus Medical Media cell structure; 1 admin-only: Amoeba Sisters mitosis) · next: Class 9 social-science ch-14
- 2026-12-15 16:55 UTC · Class 9 · social-science ch-14 Managing Your Personal Finances (iest205 from Drive, Part 2 ch 5, 18 pages) · new chapter: 17 sections, compounding carried through (two-saver living graph = innovation, numericals, Sheets early-vs-late saver + insurance pool, la5), 28 questions, 13 cards, 27 new dictionary terms (30 links), 4 timeline events, 3 videos for everyone, 0 admin-only, 1 X card, recipe 17/17 · backfill: science ch-03 (2 videos for everyone, 1 admin-only) · lessons condensed (run 43) · next: social-science ch-15 From Ideas to Startups
- 2026-12-15 16:27 UTC · Class 12 · Priority: english-core reading-unseen question bank (own passages; no NCERT chapter) · 3 → 25 Qs: 9 MCQs on short own extracts (tone, main idea, vocabulary, partly true, inference, reference word, example's function, NOT, fact/opinion), 9 two-mark script-style items, 4 new 12-mark Q1 passages (boredom, repair shop and e-waste, walkable cities, learning to swim at 51; 8 × 1 + 2 × 2); old q01–q03 given hints and script answers; notes +2 item types, compare table 3 columns, drawing inside viewBox · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core writing-article-report (6 Qs)
- 2026-12-15 16:58 UTC · Class 9 · social-science ch-15 From Ideas to Startups (iest206 from Drive, Part 2 ch 6, 21 printed pages) · new chapter: 17 sections, the nimbu pani stall carried through (break-even living graph = innovation, break-even numerical, Sheets price problem + *How fast did ₹80 grow?*, la5 plan with numbers), 4 own figures with pins (3 `ng-draw`), 2 `ng-steps`, 6 `ng-numerical`, 4 mnemonics, 2 discovery cards, 28 questions, 13 cards, 26 new dictionary terms (29 links), 3 timeline events, 3 videos + 1 admin-only, 0 X cards, recipe iest206 15/15 · backfilled science ch-04 (2 Khan Academy videos: distance and displacement; area under a v-t line) · every SST chapter now written · next: social-science ch-01/02 quality pass; next backfill science ch-06
- 2026-12-15 18:01 UTC · B · Class 9 social-science ch-01/02 quality pass · ch-01 deepened to the book (6 → 11 sections: change and continuity, Geography, History sources with the book's examples, Political Science, Economics, the road ahead), quick check in every section, `You need from earlier`, 25 dictionary links, questions 17 → 26, cards 11 → 13, sheets (Which pump? · How old is the hearth?), 2 discovery cards; ch-02 gaps filled (energy source, plate speed + living drift graph, Ring of Fire, India's quake risk and drill, Varāhamihira side note, Sindhu-Sarasvatī water work, Kallanai, delta uses, dust storms, disaster table), quick checks in all 9 sections, 20 dictionary links, questions 20 → 27, cards 13 → 14, sheets (Atlantic · thin crust); 36 new dictionary entries + 4 senses; 4 timeline events; recipes iest101 10/10, iest102 8/8; videos 2 + 3 for all (ch-01 Vox John Snow, SciAm carbon dating; ch-02 Earthquakes 101, MinuteEarth rivers, NatGeo glaciers), 0 X cards (none credible) · backfill science ch-06 (2 for all + 1 admin) · next: hindi setup + ch-01
- 2026-12-15 19:00 UTC · Class 9 · hindi setup + ch-01 दो बैलों की कथा · Hindi live (subject.json, provisional R1/R2 pattern, timeline.json with 5 events), ch-01 in Hindi: 15 sections, 25 questions, 9 cards, 19 new dictionary entries (2 great lines), 2 NCERT videos for everyone, 0 X cards, recipe ihga101 (pages + drops only: pdf.js garbles the Ganga font); content-check gains the Hindi answer-script words · backfill: science ch-07 (2 Khan Academy videos for everyone + CrashCourse #9 admin-only, no X) · timeline picture still missing (Wikimedia 429) · next: hindi ch-02
- 2026-12-15 20:30 UTC · B · Class 9 hindi ch-02 क्या लिखूँ? (ihga102 from Drive) · new chapter in Hindi: 15 sections (हैट-खूँटी figure, समय के दो ढोल figure + ng-draw, सुधार-चक्र steps, निबंध के छह क़दम, समास and उपसर्ग-प्रत्यय-लोकोक्ति), innovation = a science-of-sound section (ng-numerical, inverse square), 25 questions, 10 cards, 20 new dictionary entries (+3 hindi senses), 3 timeline events + the subject's first picture (Montaigne lithograph, PD); videos 2 (1 for all, 1 admin), X 0; recipe pages 2–6 + end_before; backfill science ch-09 (3 videos: 2 for all, 1 admin) · next: Class 9 hindi ch-03 संवादहीन
- 2026-12-15 21:10 UTC · Class 12 · Priority: english-core writing-article-report question bank (no NCERT chapter: writing skills) · 6 → 25 Qs: 7 warm-up MCQs, 5 two-mark script-style items (report voice, headline + opening, hooks, letter features, conclusion), 7 full 5-mark tasks (4 articles incl. verbal input and both-sides, 3 reports: blood donation camp, city flood, debate), model bodies 126–143 words; old q03–q06 rewritten in script style, q01–q02 hints; marks table 3 columns, 3 recall fronts, 1 card back · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core writing-invitation (6 Qs)
- 2026-12-15 20:55 UTC · Class 9 · hindi ch-03 संवादहीन (ihga103 from Drive) · new chapter in Hindi: 16 sections (पाँच 'स' steps + mnemonic, संवाद-नक्शा ng-figure with 5 pins + ng-draw, Kumbh crowd ng-numerical, parrot-science + Wildlife Act section, ending-type error clinic, शब्द-युग्म / वाक्य-भेद fills), 25 questions, 10 cards, 15 new dictionary entries + a hindi sense on viyog (23 links), 3 timeline events (Joshi 1932, WPA 1972, 2018 migration report), 4 videos for all (3 NCERT OFFICIAL from the book's own list + SciShow), 0 admin-only, 0 X cards (none credible), recipe ihga103 pages 2–7 · backfill: science ch-11 (2 videos: Khan Academy pollination for all, human fertilisation admin-only) · next: hindi ch-04
- 2026-12-15 21:57 UTC · Class 9 · hindi ch-04 ऐसी भी बातें होती हैं (ihga104 from Drive) · new chapter in Hindi: 17 sections, Lata Mangeshkar life-line ng-steps + "माइक की ओर दबे पाँव" figure with an inverse-square ng-graph and ng-numerical (innovation), सा → पंचम numerical, AI voice-scam safety section, 25 questions, 11 cards, 20 new dictionary entries + a hindi sense on raga (23 links), 4 timeline events, 2 videos for all (Sandeep Das raga explainer, Prasar Bharati Archives *Ae Mere Watan* from the book's own link), 0 X (none credible), recipe ihga104 pages 2–12 · backfill: science ch-12 (+1 video for all, Journey to the Microcosmos Paramecium; +1 admin-only, CrashCourse Taxonomy) · next: hindi ch-05 आखिरी चट्टान तक
- 2026-12-15 23:05 UTC · Class 9 · hindi ch-05 आखिरी चट्टान तक (ihga105 from Drive) · new chapter in Hindi: 17 sections (eight-stage journey ng-steps + mnemonic, छह "द" genre steps + mnemonic, alankar fill + उपमा/रूपक tip, क्रिया-विशेषण कैसे-कब-कहाँ-कितना mnemonic, Vivekananda discovery card, catamaran and sand-mineral side notes, unemployment % numerical), innovation: "क्षितिज कितना दूर?" ng-figure (3 pins) + ng-draw + ng-graph + ng-numerical with d ≈ 3.57√h, 25 questions, 11 cards, 25 new dictionary entries + a hindi sense on visheshan (27 links), 4 timeline events (1892 with a PD Vivekananda photo, 1925, 1970, 2000), 2 videos for all (minutephysics sky/sunset colours, TED-Ed two tides), 0 admin-only, 0 X (none credible), recipe ihga105 pages 2–7 · backfill: science ch-13 (2 videos for all: MinuteEarth greenhouse gases, TED-Ed ocean currents) · next: hindi ch-06 रीढ़ की हड्डी
- 2026-12-15 23:56 UTC · Class 9 · hindi ch-06 रीढ़ की हड्डी (ihga106 from Drive) · new chapter in Hindi: 16 sections (six-scene ng-steps + mnemonic, अंतर्द्वंद्व fill, two-meanings compare, ten-point एकांकी fill, eight idioms + mnemonic, टिप्पणी frame), innovation: the real spine (own मेरुदंड figure with 4 pins + ng-draw, forward-head-load graph and numerical L ≈ 5 + 25 sin θ) + female literacy 1951/2011 numerical + Dowry Act side note, 25 questions, 10 cards, 26 new dictionary entries + hindi senses on vertebra and irony (28 links), 3 timeline events, 3 videos for all (2 NCERT OFFICIAL from the book's list, TED-Ed posture), 0 admin-only, 0 X (none credible), recipe ihga106 pages 2–13 play mode · backfill: social-science ch-04 (3 CrashCourse World History videos for all) · next: hindi ch-07 मैं और मेरा देश
- 2026-12-16 00:55 UTC · Class 12 · Priority: english-core writing-invitation question bank (writing skill; no NCERT chapter) · 6 → 25 Qs: 7 warm-up MCQs, 5 two-mark script-style items, 7 four-mark tasks (3 formal cards incl. family hosts, informal invitation, formal acceptance, formal regret, informal acceptance); old q03–q06 script-style top-level answers, q01–q02 hints, two wrong weekdays fixed; RSVP recall front + card label sizes fixed · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core writing-letter (6 Qs)
- 2026-12-16 00:55 UTC · Class 9 · hindi ch-07 मैं और मेरा देश · new chapter in Hindi: 14 sections (one per turn of the essay + genre, grammar, writing), five-rings figure + ng-draw, "एक का असर" innovation (litter graph, 2 numericals, the one-vote Nathdwara 2008 side note), 25 questions, 11 cards, 20 new dictionary entries (29 links), 4 timeline events, 3 videos for all (Down To Earth Indore, Vox election, TED-Ed Braille), 0 X, recipe ihga107 · backfill: social-science ch-05 (3 videos: Khan Academy Maurya, CrashCourse Buddha and Ashoka, TED-Ed Silk Road); every Class 9 Maths/Science/SST chapter now has videos · next: hindi ch-08 पद (रैदास)
- 2026-12-16 01:54 UTC · Class 9 · hindi ch-08 पद (रैदास) · first poem chapter: 13 sections, पाँच जोड़ियाँ figure + science section (सुहागा/borax numerical, wick, chakor myth), 25 questions, 10 cards, 23 new dictionary entries (+4 hindi senses), 3 videos (2 for all, 1 admin-only), 0 X cards (nothing credible), 3 timeline events, recipe ihga108 (page 4, verse) · backfill: none left in Class 9 · next: Class 9 hindi ch-09 राम-लक्ष्मण-परशुराम संवाद
- 2026-12-16 03:45 UTC · Class 9 · hindi ch-09 राम-लक्ष्मण-परशुराम संवाद (ihga109 from Drive) · new chapter in Hindi: 16 sections, "एक सभा, सात मन" figure (6 pins) + ng-draw, matra-counting section (chaupai 16, doha 13 + 11), "आधा पल, एक कल्प" numerical + Eagleman 2007 side note, विनय या तर्क compare + analysis steps, 25 questions, 10 cards, 16 new dictionary entries (+ hindi sense on awadhi, 31 links), 3 timeline events, 3 videos for all (2 NCERT OFFICIAL from the book's list, SciShow), 0 admin-only, 0 X (none credible), recipe ihga109 pages 2–3 verse · backfill: none left in Class 9 · next: Class 9 hindi ch-10 भारति, जय, विजयकरे!
- 2026-12-16 05:00 UTC · Class 9 · hindi ch-10 भारति, जय, विजयकरे! (Nirala) · new chapter: 13 sections, "भारत का रूप" feet-to-crown figure (8 pins) + ng-draw, 12-matra metre and rhyme clusters, golden-crop and glacier-retreat science + 2 numericals, sandhi in the compounds, 25 questions, 11 cards, 20 new dictionary entries (31 links), 2 videos for all (I&B Nirala film, Mongabay glaciers), 0 X, 3 timeline events, recipe ihga110 (page 2, verse) · backfill: none left (every Class 9 Maths/Science/SST chapter has videos) · next: hindi ch-11 झाँसी की रानी
- 2026-12-16 05:40 UTC · Class 12 · Priority: english-core writing-letter question bank (writing skill; no NCERT chapter) · 6 → 25 Qs: 7 MCQs (word limit, subject line, job opening, Encl. placement, tone, real audience, visual-input figures), 5 two-mark script-style items (formal register, subject + opening, notes → P2, suitability paragraph, four format errors), 7 five-mark letters (editor: late-night loudspeakers, teen two-wheeler accidents from a chart, plastic-ban market, public libraries, short-video addiction; job: laboratory assistant, school sports coach, both with bio-data); schemes on the official split format 1 · content 2 · organisation 1 · accuracy 1; old q03–q06 script-style, q01–q02 hints · notes/Must know corrected to the 2026–27 syllabus (editor + job application only; complaint = extra practice); 3 card backs, a bio-data card label and a 4-column compare table fixed · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core writing-notice (6 Qs)
- 2026-12-16 05:00 UTC · Class 9 · hindi ch-11 झाँसी की रानी (Subhadra Kumari Chauhan; ihga111 from Drive) · new chapter in Hindi: 20 sections, schematic 1857 map with Rani's route (6 pins) + ng-draw, 16 + 14 matra count, hundred-mile-ride science (living graph + dehydration numerical + heatstroke side note), lapse/heroes/timeline fills, 25 questions, 11 cards, 23 new dictionary entries (+ hindi sense on anekarthi, 29 links), 4 timeline events, 2 videos for all (NCERT OFFICIAL ×2), 1 admin-only (The History Guy), 0 X (none credible), recipe ihga111 pages 2–8 verse; lessons condensed (run 60) · backfill: none left · next: hindi ch-12 घर की याद
- 2026-12-16 05:57 UTC · B · Class 9 hindi ch-12 घर की याद (last Hindi chapter) · new chapter: 20 sections, message-route figure (4 pins) + ng-draw, kahna/na-kahna compare, 14-matra count, ser→kg numerical, doot-kavya section; 25 questions, 11 cards, 23 new dictionary entries (2 key-phrase great lines), 30 links; 2 videos for all (Hindwi recitation, Hindi Kavita *Geet Farosh*), 0 admin-only, 0 X (none credible); 3 timeline events; recipe ihga112 pages 2–6 with `columns` + `verse` · backfill: none needed (every Class 9 Maths/Science/SST chapter has videos) · next: the Class 9 latest-rules leftovers item (recipes for science ch-07/08/09/11, english prose-08/poem-07, science ch-11 timeline), then Class 9 is done
- 2026-12-16 07:40 UTC · B · Class 9 latest-rules leftovers (last Class 9 item) · recipes tested with the real `reflow()` via `bookmap.mjs --review` on NCERT PDFs from ncert.nic.in: science ch-07 iesc107 (13/13 sections, 2 table skips), ch-08 iesc108 (12/12, 3 table skips), ch-09 iesc109 (11/11, 3 skips), ch-11 iesc111 (13/13, 1 skip), english poem-07 iebe107 (`verse`, 3/3), prose-08 iebe108 (6/6); 3 timeline events for science ch-11 (Leeuwenhoek 1677, Camerarius 1694, P. Maheshwari 1950); no backfill needed (every Class 9 Maths, Science and SST chapter has videos) · **Class 9 is finished**: the hourly task is switched off; the 2-hourly task is NOT switched back on (Niyaz's 15 Dec 4-hourly task replaced it); next: the 4-hourly task, Priority (English Core banks), Priority 2, then Class 10
- 2026-12-16 09:05 UTC · Class 12 · Priority: english-core writing-notice question bank (writing skill; no NCERT chapter) · 6 → 25 Qs: 7 MCQs, 5 two-mark script-style items (notice voice, title + opening, format errors, cut to 50 words, missing Ws), 7 four-mark notices (quiz, found watch, blood donation camp, council meeting, library hours, winter clothes drive, CPR workshop; bodies 49–56 words); old q03–q06 script-style, q01–q02 hints, 3 wrong weekdays fixed; notes: found-vs-lost rule, type compare → 3-column fill; 4 recall fronts named · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core 8-question texts (one per run, lowest first), then Priority 2 (physics ch-02 + ch-03)
- 2026-12-16 13:40 UTC · Class 12 · Priority: english-core flamingo-01 The Last Lesson question bank (lefl101 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (M. Hamel sketch, linguistic minorities with Articles 29/30/350A, M. Hamel's diary); old q03–q08 rewritten in script style, q01–q02 hints · notes: new *Words and form* section with a word-origin fill, hopvine slip fixed, 0 → 17 dictionary links (10 new entries + english-core sense on identity) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core flamingo-02 Lost Spring (8 Qs)
- 2026-12-16 17:20 UTC · Class 12 · Priority: english-core flamingo-02 Lost Spring question bank (lefl102 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (child labour with the 2016 Act and RTE, Mukesh's dream, the bangle paradox); old q03–q08 script style, q01–q02 hints · notes: grandfather/father eyesight slip fixed, *Words and form* section (literary devices fill), 7 ng-explain quick checks, 0 → 21 dictionary links (15 new entries + english-core sense on cooperative) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · 2-hourly task already off · next: english-core flamingo-03 Deep Water (8 Qs)
- 2026-12-16 18:15 UTC · Class 12 · Priority: english-core flamingo-03 Deep Water question bank (lefl103 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (larger meaning, Douglas's diary at Warm Lake, the instructor's method for any skill); old q03–q08 script style, q01–q02 hints · notes: 5 factual slips fixed against the book, *Words and form* section (devices fill + first vs third person), 6 ng-explain quick checks, 0 → 26 dictionary links (13 new entries) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · older NCERT tasks already off · next: english-core flamingo-04 The Rattrap (8 Qs)
- 2026-12-16 19:10 UTC · Class 12 · Priority: english-core flamingo-04 The Rattrap question bank (lefl104 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (loneliness and bonding, Edla's diary, one act of kindness); old q03–q08 script style, q01–q02 hints · notes: 5 slips fixed against the book (Christmas Eve not Day, sheriff only hinted, silver spoons after church, refusal wording, no amount in the church news), *Words and form* section (labels fill, weary-walking words, reflexive pronouns, ironworks terms), 7 ng-explain quick checks, 0 → 25 dictionary links (19 new entries + english-core sense on hospitality) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · older NCERT tasks already off · next: english-core flamingo-05 Indigo (8 Qs)
- 2026-12-16 20:15 UTC · Class 12 · Priority: english-core flamingo-05 Indigo question bank (lefl105 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (freedom from fear after Independence, Shukla's diary, Gandhi's method on a present-day dispute); old q03–q08 script style, q01–q02 hints · notes: unnamed-doctor and latrine slips fixed against the book, *Words and form* section (legal words, direct speech, comma-rule fill), 8 ng-explain quick checks, 0 → 26 dictionary links (25 new entries + english-core sense on deposition) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · older NCERT tasks already off · next: english-core flamingo-06 Poets and Pancakes (8 Qs)
- 2026-12-16 21:15 UTC · Class 12 · Priority: english-core flamingo-06 Poets and Pancakes question bank (lefl106 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (incongruity of the English poet, film-making then and now, Subbu vs the office boy); old q03–q08 script style, q01–q02 hints, old q02 corrected (Spender's name came from The Encounter, not The God That Failed) · notes: 6 slips fixed against the book (two invented details removed, discoveries put in the book's order), missing ideas added, *Words and form* section (seven expressions fill, transitions), 8 ng-explain quick checks, 0 → 26 dictionary links (20 new entries) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · older NCERT tasks all off · next: english-core flamingo-07 The Interview (8 Qs)
- 2026-12-16 21:28 UTC · Class 12 · Priority: english-core flamingo-07 The Interview question bank (lefl107 from ncert.nic.in) · 8 → 25 Qs: 6 MCQs, 3 new 4-mark extract cases, 5 two-mark and 3 five-mark script-style answers (privacy article, best interview medium, interstices for a student); old q03–q08 script style, q01–q02 hints · notes: 4 slips fixed against the book (American publisher and US sales, not Italy; the professor's remark then publication; two invented lines removed), Lodge, Barthes and *Miami Vice* added, side note on the book's *Kim*/*Jungle Book* footnote, *Words and form* section (linkers, signallers, interview → report), 8 ng-explain quick checks, 0 → 29 dictionary links (24 new entries + 3 english-core senses) · bank-check: English uses fixed papers only (none yet) · videos/X skipped (question-bank item) · older NCERT tasks all off · next: english-core flamingo-08 Going Places (8 Qs)
