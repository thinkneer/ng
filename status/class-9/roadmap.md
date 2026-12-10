# Class 9 · roadmap to the whole class (admin decision, 8 Dec 2026)

_The admin asked for every Class 9 subject to be built from the NCERT books in his Google Drive (folder NCERT / Class 9), one chapter per scheduled run (every 2 hours since 10 Dec 2026, for the Science exam; was every 6 hours), subject after subject until the class is complete. This file is the queue the scheduled task follows; each subject's status file holds its details and is updated after every run._

## Books (2026–27, all new NCF-SE 2023 books; contents pages checked 8 Dec 2026 against the PDFs)
| Subject (id) | Book | Chapters | Drive folder · files |
|---|---|---|---|
| English (`english`) | *Kaveri* | 8 units = 8 prose + 8 poems | English · iebe101–108 |
| Mathematics (`maths`) | *Ganita Manjari* Part I + Part II | 8 + 6 = 14 | Math 1 · iemh101–108 · Math 2 · iemh201–206 |
| Science (`science`) | *Exploration* | 13 | Science · iesc101–113 |
| Social Science (`social-science`) | *Understanding Society: India and Beyond* Parts 1 + 2 | 9 + 6 = 15 | SST 1 · iest101–109 · SST 2 · iest201–206 |
| Hindi (`hindi`) | *गंगा* | 12 lessons (7 गद्य + 5 काव्य) | Hindi · ihga101–112 |

Each file name ends in the chapter number (iemh2**03** = Part II chapter 3 = book chapter 11 = our `ch-11`). Prelims files (`…ps.pdf`) hold the contents pages. Drive file ids live only in the scheduled task's prompt, never in this repo.

## The queue (one item per run, in this order)
1. **Science first** (admin, 10 Dec 2026: the school exam is on 11 Dec and covers ch-07 onwards): setup + ch-07, then ch-08, ch-09, ch-10, ch-11, ch-12, ch-13; after them ch-01 … ch-06. Status: `status/class-9/science.md`.
2. **English** (1 left): poem-08. Status: `status/class-9/english.md`.
3. **Mathematics** (14): setup + ch-01 in the first run, then ch-02 … ch-14 in book order. Status: `status/class-9/maths.md`.
4. **Social Science** (13 + 1): ch-03 … ch-15, then one **quality pass** on ch-01 and ch-02 (dictionary links, questions up to ~25, §4d checklist). Status: `status/class-9/social-science.md`.
5. **Hindi** (12): setup + ch-01, then ch-02 … ch-12. Status: `status/class-9/hindi.md`.
6. When every item is done: the scheduled task switches itself off and reports. Reading / Writing & Grammar chapters for English and mock papers wait for the admin's OK.

Runs every 2 hours (12 a day) from 10 Dec 2026; go back to every 6 hours once the Science exam chapters are done if the admin wants. A failed run (for example a usage limit) leaves its claim; a run after the claim is 3 hours old takes the same item again.

## Rules every run follows
- CLAUDE.md in full (§1a pen and paper, §2, §4a–4e, §5) and the subject's status file ("Conventions" are binding).
- One item per run, all six files, the §4d learning-quality checklist, 20–25 dictionary links (§4e), 1–3 great lines for literature, `build-index` 0 warnings, `content-check <subject> <chapter>` 0 FAIL / 0 WARN, then commit, push, update the subject's status file.
- The books are source material only: summaries and explanations in our own words, our own examples, numbers and drawings; never copied text, exercises with their numbers, or figures.
- "Not in syllabus": sections and questions the book marks with an asterisk (*) are enrichment and are not assessed (stated in *Ganita Manjari*); say so in a short note, don't teach them as exam content.
