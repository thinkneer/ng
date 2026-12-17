# HVAC · Refrigeration and Air Conditioning (IIT Kharagpur) — status

_A second HVAC book (admin decision, 8 Dec 2026): the NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), added **as it is**, lesson by lesson. Subject id `rac-iitkgp`, route `#/hvac/rac-iitkgp`, chapters `ch-01` … = Lesson 1 …._


> **Depth first (admin decision, 12 Dec 2026; CLAUDE.md §1e).** This book is not an exam book: no Formula sheet, Exam eve, Exam mode or marks on its pages. It opens with its **Roadmap** (`roadmap.json`: 5 stages, each linked to the matching HVAC Mastery chapters), chapters have a **Problems** tab (Check the idea · Reason it out · Deep problems), and every question and answer serves deep understanding. New questions: about 24 a chapter as a ladder with at least 8 deep problems; worked solutions with **Approach / Check / A complete answer shows / Where people slip / Going further**, never minutes or marks. Where the lines below still say "exam", "self-test" or "answer-script", §1e wins.

## Licence and rules (different from every other subject)
- NPTEL content is licensed **CC BY-SA**; copyright is held jointly by the Ministry of Education and the IITs/IISc. So this book is reproduced **verbatim** (`"verbatim": true` in subject.json): the lesson text, its in-text questions with answers, its end questions with answers, its figures (cropped from the lesson pages as PNG images) and its tables (retyped as Markdown tables, or kept as an image when the lesson's table is itself a picture).
- Every lesson ends with the attribution line (source, licence link, changes made, course page). The subject page shows the "Source and licence" card from `content_note`. Keep both on every lesson.
- Allowed changes only: reflow for phones, headings, the *Check yourself* boxes around in-text questions, °C/sub/superscript clean-up, tables retyped, figures cropped. Never add explanations, fix the authors' wording or cut content. Typos in the source stay.
- Not used here: Must know, formulas.md, questions.json (the lessons' own questions stay in the Read layer; many have several correct options, which the question schema cannot hold). Each lesson has a `cards.json` (8–10 cards of the lesson's own facts, required by the build).
- The Read-layer length guide does not apply (`verbatim`). Wide source tables scroll sideways on a phone; content-check WARNs for that are accepted.

## Source files
Admin's Google Drive: HVAC → **IIT K lectures** → `1.pdf` … `40.pdf` (all 40 lessons; 21–40 uploaded 16 Dec 2026). Download with the Drive connector's download_file_content (saves the PDF to disk).

## How a lesson is converted (scripts/nptel/)
```
scripts/nptel/runall.sh <dir with NN.pdf> /tmp/nptel/out 21 22     # from the repo root: extract.py → tomd.py → post.py per lesson
python3 -I scripts/nptel/sheet.py NN                                  # contact sheet of the figure and equation crops to check
```
`extract.py` crops figures (caption-anchored, 200 dpi, whitespace trimmed), finds tables (`find_tables`, false tables inside figures dropped) and **display equations, which it crops from the page as PNG images** (`eq-LL-PP-NN.png`, shown in a `<figure class="fig eq">` with alt "Equation (12.3), as printed in the lesson"). Equations stay exactly as printed: no retyping. Inline symbols in sentences are kept as text with `<sub>`/`<sup>`.
Then check by eye against the rendered PDF pages (`pdftoppm -r 60`): every figure and equation present and uncut, captions right, tables right, headings complete, no text lost at page breaks; quantise PNGs to 16 greys; copy into `ch-NN/` with `chapter.json`, the attribution footer and `cards.json` (`cards_01_03.py`, `cards_04_20.py` hold the decks; add a new file for 21–40). **Do not re-copy lessons 1–3 from the converter**: they carry manual fixes.

## Done
- **Lessons 1–3 (8 Dec 2026):** History of Refrigeration; History – Development of Refrigerants and Compressors; Applications of Refrigeration & Air Conditioning. Full text, all in-text and end questions, 8 + 7 + 6 figures, tables 3.1, 3.2 and the 1910–1975 compressor table retyped (Table 2.1 kept as the lesson's own image). Cards 10 + 9 + 8. build-index 0 warnings; content-check 0 FAIL, 3 WARN (wide source tables, accepted).
- App: `verbatim` subjects show "book" instead of marks, hide unit marks and the star legend, show a Source and licence card instead of NCERT/CBSE links; the HVAC class page no longer says "CBSE syllabus".

- **Lessons 4–20 (8 Dec 2026):** Review of fundamentals (4–7), refrigeration cycles and systems (8–13), vapour absorption systems (14–17) and compressors (18–20), in full: text, in-text and end questions with answers, figures, tables, and 479 display equations as cropped images. 8 cards each (facts and formulas from the lesson). build-index 0 warnings; content-check 0 FAIL, 12 WARN (all wide source tables, accepted).
- Known small blemishes to tidy when touched: a stray text line inside a few figure crops (e.g. 06-04, 18-04), the bottom of 13-09 slightly tight, some table header cells that were fractions in the source.

- **Lecture videos + introduction (16 Dec 2026, admin request):** every lesson opens with `## Watch the lecture`, an `ng-video` (id `lecture-video`) of the matching lecture from the NPTEL **video** course 112105128 (Prof. M. Ramgopal, YouTube channel nptelhrd, 46 lectures, all 46 ids checked with oEmbed). Lessons 1–17 → Lectures 1–17; Lessons 18–20 → Lectures 20, 21, 23 (compressors run over Lectures 20–25; the split is not the same, so the note links all six). Lectures 18–19 are worked examples. New chapter **`ch-00`** (number 0; schemas now allow 0) *Introduction: the course and Prof. M. Ramgopal*, in our own words (marked as not part of the NPTEL text): his profile (sources: IIT KGP faculty page, Springer RAAR 2019 editors' note, NPTEL page), the lesson ↔ lecture table and all 46 lectures with links. `content_note` says what was added.
- When Lessons 21–40 arrive: give each its lecture with `python3 -I`-style insertion as above (condensers 26–27, evaporators 28–29, expansion devices 30–31, complete system 32, refrigerants 33, psychrometry 34–35, comfort 36, AC psychrometry 37, systems 38, loads 39–42, selection 43, air transmission 44–45, space air distribution 46; ids in ch-00/notes.md).

- **Lessons 21–40 (16 Dec 2026):** the whole course is now in the book (40 lessons, units A–I). Converted with `runall.sh`, checked by contact sheet: blank crops removed (21), captions that had fallen into the text put back on their figures, missing `##`/`###` headings restored (21.7, 29.4, 39.9–39.11, 31.2.3, 40.3.4), Table 26.1 retyped (its first page had come out as a paragraph). Cards: `scripts/nptel/cards_21_40.py`. Each lesson opens with its lecture (21→25, 22→26, 23→28, 24→30, 25→32, 26→33 … 39→46; Lesson 40 has none). Roadmap: compressors stage + 5 new stages.
- **ASHRAE tables and figures kept as in the course (admin decision, 17 Dec 2026: "keep IIT K lectures as its close to original notes").** Figures 24.7, 24.8, 29.3 and Tables 3.2, 29.3, 33.1, 33.2, 33.3, 34.4, 34.5, 35.2 come from ASHRAE material inside the NPTEL lesson; they are reproduced as the course prints them (they had been left out on 16 Dec and were restored on 17 Dec), each followed by a line linking our own companion notes (`ashrae-companion`). This is the course reproduced verbatim, not our notes: the §1b ban on Handbook content in our own notes still holds everywhere else.
- Known blemishes: some equations are split into an equation crop plus a separate fragment image (e.g. 24, 34, 39), a few stray text lines inside figure crops (22-08, 22-12), fig 21-04 is the lesson's symbol box as an image.

## What's next
1. Nothing left to convert. Tidy the blemishes above when a lesson is touched.

- **Roadmap (12 Dec 2026, admin decision, depth first):** `roadmap.json` with 5 stages over the 20 lessons, each with a checkpoint problem and links to the matching HVAC Mastery chapters (CLAUDE.md §1e).
