# HVAC · Refrigeration and Air Conditioning (IIT Kharagpur) — status

_A second HVAC book (admin decision, 8 Dec 2026): the NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), added **as it is**, lesson by lesson. Subject id `rac-iitkgp`, route `#/hvac/rac-iitkgp`, chapters `ch-01` … = Lesson 1 …._

## Licence and rules (different from every other subject)
- NPTEL content is licensed **CC BY-SA**; copyright is held jointly by the Ministry of Education and the IITs/IISc. So this book is reproduced **verbatim** (`"verbatim": true` in subject.json): the lesson text, its in-text questions with answers, its end questions with answers, its figures (cropped from the lesson pages as PNG images) and its tables (retyped as Markdown tables, or kept as an image when the lesson's table is itself a picture).
- Every lesson ends with the attribution line (source, licence link, changes made, course page). The subject page shows the "Source and licence" card from `content_note`. Keep both on every lesson.
- Allowed changes only: reflow for phones, headings, the *Check yourself* boxes around in-text questions, °C/sub/superscript clean-up, tables retyped, figures cropped. Never add explanations, fix the authors' wording or cut content. Typos in the source stay.
- Not used here: Must know, formulas.md, questions.json (the lessons' own questions stay in the Read layer; many have several correct options, which the question schema cannot hold). Each lesson has a `cards.json` (8–10 cards of the lesson's own facts, required by the build).
- The Read-layer length guide does not apply (`verbatim`). Wide source tables scroll sideways on a phone; content-check WARNs for that are accepted.

## Source files
Admin's Google Drive: HVAC → **IIT K lectures** → `1.pdf` … `20.pdf` (lessons 1–20 so far). The full course has 40 lessons; add 21–40 to `subject.json` when their PDFs arrive (title from the PDF's cover page).

## How a lesson is converted (scripts/nptel/)
```
python3 -I scripts/nptel/extract.py <lesson.pdf> /tmp/nptel/out/NN N      # figure PNGs + draft.txt (lines with positions, tables, figure markers)
python3 -I scripts/nptel/tomd.py /tmp/nptel/out/NN/draft.txt N "<title>" content/class-hvac/general/rac-iitkgp/ch-NN > /tmp/nptel/out/NN/notes.md
python3 -I scripts/nptel/post.py /tmp/nptel/out/NN/notes.md
python3 -I scripts/nptel/sheet.py NN                                         # contact sheet of the figure crops to check
```
Then check by eye against the rendered PDF pages (`pdftoppm -r 60`): every figure present and uncut, captions right, tables right, headings complete, no text lost at page breaks; quantise PNGs to 16 greys; copy into `ch-NN/` with `chapter.json`, the attribution footer and `cards.json`. **Equations (lessons 4 onward) must be retyped by hand in KaTeX** (`$$ … \tag{10.1} $$`), checked symbol by symbol against the page image; the converter only gives their raw text.

## Done
- **Lessons 1–3 (8 Dec 2026):** History of Refrigeration; History – Development of Refrigerants and Compressors; Applications of Refrigeration & Air Conditioning. Full text, all in-text and end questions, 8 + 7 + 6 figures, tables 3.1, 3.2 and the 1910–1975 compressor table retyped (Table 2.1 kept as the lesson's own image). Cards 10 + 9 + 8. build-index 0 warnings; content-check 0 FAIL, 3 WARN (wide source tables, accepted).
- App: `verbatim` subjects show "book" instead of marks, hide unit marks and the star legend, show a Source and licence card instead of NCERT/CBSE links; the HVAC class page no longer says "CBSE syllabus".

## What's next
1. Lessons 4–7 (Review of fundamentals): equation-heavy, KaTeX by hand.
2. Lessons 8–20, then 21–40 when uploaded.
