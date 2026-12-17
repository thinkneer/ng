# The Pursuit of Artificial Intelligence — status, rules and roadmap

_A class after Class 12 (admin decision, 14 Dec 2026; **visible to every member since 15 Dec 2026**, admin decision "Make AI visible to all"): class id `ai` ("AI"), stream `general`, route `#/ai/pursuit-ai`, folder `content/class-ai/general/pursuit-ai/`. Book title: **The Pursuit of Artificial Intelligence: From Mathematical Foundations to the Frontiers of Intelligence.** A personal 24-month book and mentor track for the admin, who works in a technical HVAC role and wants mastery of AI, not certificates. Depth-first (CLAUDE.md §1e). Now public to members, so: never name the admin, his job or employer in content; no links to admin-only pages (HVAC); the mentor check in notes ends "Answer on paper. If you study with a mentor or teacher, send them a photo." (the admin still answers in the daily run threads)._

**Read before every run:** this file top to bottom, then `status/class-ai/mentor-log.md` (his answers and what they showed), then CLAUDE.md §1e and §1h.

## The admin's brief, condensed (his words win; the full brief is in the thread "Build The Pursuit of AI book")
- Mastery, not courses. First principles before everything: for every idea ask why it exists, what problem it solves, what maths makes it possible, what it assumes, what changes if the assumptions change, its limits, alternatives, what is unknown.
- Mathematics is a central pillar, not a prerequisite: linear algebra, calculus, probability and Bayes, optimisation, information theory, numerical analysis, discrete maths and graphs, differential equations, foundations of ML. Derive, prove, see the geometry, probe edge cases, connect to real systems.
- Build to understand: Python and NumPy from scratch before libraries; never mechanical coding.
- A researcher's mind: read papers critically, find hidden assumptions, design controlled experiments, reproduce results, separate breakthroughs from increments. Sometimes guide to the answer instead of giving it.
- Six dimensions of practice per topic: **Intuition, Mathematics, Implementation, Analysis, Research, Original thinking** (they are the question labels).
- Interdisciplinary: neuroscience, cognitive science, physics, statistics, information theory, control, philosophy of mind, linguistics, economics, complexity, computer architecture.
- Frontier questions throughout; **never present an open question as settled**.
- No completion percentages. Mastery = derive without notes, explain from first principles, solve unfamiliar problems, rebuild algorithms, debug, critique papers, defend decisions, design experiments, form hypotheses, find weaknesses in his own reasoning. When weak: name the exact gap and go back to its foundation. **No flattery; do not lower the standard.**
- **Train your dragon** (his follow-up, 14 Dec): the book must also make him build his own personal LLM/AI, however basic, step by step, with real code he runs himself.

## Architecture: 4 overlapping stages, 12 parts, 53 chapters (`subject.json`, `roadmap.json`)
| Stage | Months | Parts and chapters |
|---|---|---|
| 1 Foundations | 1–8 | I Learning problem (1) · II Linear algebra (2–5) · III Probability, statistics, information (6–9) · IV Optimisation, numerics, dynamics (10–15) |
| 2 Learning systems and neural intelligence | 6–14 | V Neural networks from scratch (16–22) · VI Representation, attention, language (23–27) |
| 3 Architectures, research, systems | 12–20 | VII Generative models (28–31) · VIII Acting, reasoning, agents (32–37) · IX Systems engineering (38–42) |
| 4 Independent research | 16–24 | X Understanding and aligning (43–45) · XI Intelligence beyond AI (46–49) · XII The researcher's craft (50–53, 53 = his own investigation) |

Chapter titles are in `subject.json`. Order may change when his answers show a gap (say so here). Overlap: when stage 1 is half done, stage-2 chapters may be written in between (e.g. ch-16 after ch-08) if his answers are strong.

## Train your dragon (a section in every chapter where it fits; code in a folder `dragon/` on his machine)
| Chapter | Dragon step |
|---|---|
| 1 ✓ | The egg: his own corpus, a context-free character model trained by gradient descent on cross-entropy, entropy floor measured (`dragon/egg.py`) |
| 6–8 | Hatchling: a bigram model, first counted, then learned by gradient descent; bits per character; sampling text |
| 13 | Numerics for the dragon: log-sum-exp, float16/bfloat16, why losses become `nan` |
| 16–17 | A character MLP with an embedding table (the 2003 neural language model idea) |
| 18 | `dragon/grad.py`: his own reverse-mode autograd; the MLP retrained on it |
| 19–20 | Initialisation, normalisation, dropout, weight decay on the dragon, with ablations |
| 24–25 | A tiny Transformer in NumPy on his autograd, then the same model in PyTorch, matched to 1e-5 |
| 26 | His own BPE tokenizer; a small LM trained on his corpus; sampling with temperature and top-p |
| 27 | A mini scaling study on the dragon (3–4 sizes) and what it can and cannot show |
| 38–40 | GPU training, mixed precision, a KV-cached inference loop, int8 quantisation, run on his laptop |
| 41 | LoRA fine-tune of a small open-weights model on his own notes (licence checked) |
| 34 | Preference pairs he writes himself; DPO on the dragon |
| 36 | Retrieval over his own documents and simple tools: a personal assistant |
| 42 | An evaluation harness for the dragon that a contaminated model cannot pass |
| 43 | Find a circuit inside his dragon |
| 53 | Capstone: his own investigation, possibly on the dragon |
Never put his corpus, documents or outputs in the repo (public). Code in the book is generic; he runs it on his own data.

## How each chapter is written (same layers as every ng book; depth-first rules)
- `notes.md`: one `##` per idea; `:::tip You need from earlier`; why before what; every derivation in full; our own SVG (`ng-figure` with parts, `ng-draw`), `ng-derive` for each key derivation, `ng-graph`/`ng-numerical` for formulas, `ng-steps` for processes, ≥ 2 `ng-mnemonic`, a quick check per section, **In one breath** per section. Python in ```` ```python ```` blocks, NumPy only until the book introduces a library, lines ≤ ~60 characters, **every block run by `python3 scripts/ai/run-code.py ch-NN` before commit** and every number quoted in the text taken from that run.
- Every chapter has: an **Established vs Open** split (side notes `<b>Established:</b>` / `<b>Open:</b>` and a short table in a *What is known, what is open* section), **Connections** to other disciplines (a side note), **Read, critically** (2–5 papers or books that truly add, linked to arXiv / publisher / author pages, each with a question to read it by; never GitHub links), a **Train your dragon** section where the dragon table says so, and **The mastery gate** (derive without notes · rebuild from a blank file · find the failure) with an `ng-derive`, the **Mentor check** (3–5 questions, at least one asking him to predict before running, one original-thinking question) and a closing `ng-explain`.
- **YouTube videos, 3–5 a chapter** (every member sees them; oEmbed-checked; rules under *YouTube videos* below) and **2–4 X cards** (admin only). A chapter is not done without both.
- Discovery cards (§4h) for the real history, 2–3 a chapter, every date checked. No pictures needed.
- **Big ideas timeline** (`timeline.json`, CLAUDE.md §4h; added 15 Dec 2026 on the admin's ask): 49 events from Bayes 1763 to 2022, each linked to its chapter (unwritten chapters show *soon*), 5 public-domain portraits in `art/`. Each chapter run checks its events and adds 1–3 if a key idea is missing; every date and attribution verified, no invented quotes. The subject page shows Roadmap first, then *Big ideas*.
- `questions.json`: 24, ids `pai-<chapter>-qNN`; ladder in file order: 6 checks (mcq, ar) → 8 reason-it-out (vsa2, sa3) → 10 deep (la5, case). **Label = the dimension** (`Intuition`, `Mathematics`, `Implementation`, `Analysis`, `Research`, `Original thinking`); each chapter uses all six. `topic` names deep problems. Worked solutions per §1e (Approach → … → Check → `:::tip A complete answer shows` → Where people slip → Going further). Every number computed.
- `sheets.md`: 2 derivation sheets + 1 famous problem (headings `Derivation sheet:` / `Famous problem:`; no minutes or marks words).
- `mustknow.md` (six headings; first one = problem types with estimated stars), `formulas.md` (Key equations), `cards.json` 10–14.
- No `[[dictionary]]` links yet: the shared Dictionary is public to students and the glossary code serves HVAC only. (A later app change could give `ai` its own glossary like HVAC.)
- Notes ≤ 3 600 words including code (build-index warns): move long proofs to `sheets.md`, long asides to side notes.
- Checks before commit: `node scripts/build-index.mjs` 0 warnings · `node scripts/content-check.mjs pursuit-ai ch-NN` 0 FAIL 0 WARN · `python3 scripts/ai/run-code.py ch-NN` passes · look at each new figure with its pins on a 390 px screenshot.

## The mentor loop (daily scheduled task; see `/channel_private/scheduled-tasks.md`)
1. Each run reads this file and `mentor-log.md`, then lists the project's earlier run threads ("AI mentor") for the admin's replies that no run has handled.
2. **His answers come first.** Mark them honestly (what is right, the precise gap, no flattery), log them in `mentor-log.md`, and decide: *advance* · *go deeper* (add problems, a sheet, a lab to the same chapter) · *go back* (write a short repair section in the chapter where the gap's foundation lives, and say so).
3. Otherwise write the next chapter (or half of one, if large: notes first, problems next run).
4. **Pacing:** never more than **3 chapters ahead** of the last chapter whose mastery gate he has passed (his own word or a strong mentor-check answer). At the cap, deepen written chapters instead (deep problems, research digests, labs, dragon steps), never write ahead.
5. End the run with a **Mentor check** in its thread: 3–5 questions for paper, one sentence on what was written, and the link. Push to `main`, update this file's *Done* and *Lessons*, and append to `mentor-log.md`.

## Explained on X (admin decision, 15 Dec 2026: every AI chapter; HVAC only where a credible post exists)
- Admin only (Niyaz, 15 Dec: the book is open to all members, links to X are not): `aside.side-note.x-link` is removed for non-admins by markdown.js. Students get our own redrawn figure + credit line where a post's visual is worth it.
- 2–4 plain link cards per chapter (written as you write the chapter) `<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/…/status/…">title</a> · Name (@handle), year. One line in our words on why it helps.</aside>`, placed before the *In one breath* of the section they explain.
- Plain links only: no X embed script or widgets.js (no third-party trackers), no tweet text or images copied.
- Only credible authors on the exact idea; the line says what to do on paper. Posts can be deleted: recheck every link when the chapter is touched (X refuses automated fetches from here, so a person taps each once).

## YouTube videos (Niyaz, 15 Dec 2026: "AI only has X links, no YouTube links"; every chapter, every member)
- 3–5 `ng-video` tiles per chapter (CLAUDE.md §4c, §1e), written as you write the chapter, at most one per `##` section, after the explanation and before any X card and the *In one breath*. Strictly on the section's idea: 3Blue1Brown, StatQuest, Andrej Karpathy, MIT OpenCourseWare (Strang and others), Stanford Online and similar; clip long lectures with `start` / `end` only when the timestamps are checked. Every video id checked with YouTube's oEmbed (WebFetch `https://www.youtube.com/oembed?url=<watch link>&format=json`) before committing; real title and channel; the `note` ends with a task on paper. Visible to all members (no `audience: admin` unless it goes off the chapter's idea).
- Ch 1 (5) and Ch 2 (4) added 15 Dec. When a run touches an older chapter without videos, add them.

## Done
- **14 Dec 2026 (setup + Chapter 1):** class `ai` (admin only), app support (AFTER_12, DEPTH_FIRST, className, router, auth, schemas, question labels = six dimensions, roadmap `rule` line, smoke routes, `sw.js` dev82), `subject.json` (53 chapters), `roadmap.json` (4 stages, dragon line in each), pattern file (unused), `scripts/ai/run-code.py`. **Ch 1 The Learning Problem**: 9 sections (risk and induction; linear model; loss from noise; normal equations and projection; gradient descent and conditioning; generalisation, double descent, implicit bias; dragon egg; known vs open; mastery gate), 3 own figures, 2 graphs, 4 numericals, 2 derives, 2 mnemonics, 4 Python blocks (all run), 24 problems in all six dimensions, 12 cards, 3 sheets (normal equations, minimum-norm proof, Gauss's law of errors).
- **15 Dec 2026 (Ch 2 Vectors, Inner Products and the Geometry of Meaning):** 9 sections (vectors; inner product as length/angle/shadow; Cauchy–Schwarz proved from one quadratic; projection, orthonormal bases, modified Gram–Schmidt; similarity and word vectors from a 10-sentence plant-room corpus with PPMI, analogy critique; high dimensions: near-orthogonality, norm and distance concentration, attention's √d, 2 000 vectors in 256-d, JL, superposition as open; dragon side step `dragon/company.py` (character co-occurrence families, seed of the bigram); known vs open; mastery gate). 2 own figures (projection + draw, Gram–Schmidt steps), 1 graph (exact cosine density vs normal), 3 numericals, 2 derives, 3 mnemonics, 5 Python blocks (all run), 24 problems in all six dimensions, 14 cards, 3 sheets (Cauchy–Schwarz, random directions and the shell, the 1000-dimensional orange). "Before you read on": the random-angle guess, answered in the next section. No answers to the Ch 1 mentor check yet, so no marking this run.

- **16 Dec 2026 (Ch 3 Linear Maps, Rank and Projection):** 9 sections (matrices as maps, column view, composition; column space, null space, rank, rank–nullity, the supply/return/ΔT sensor null space and unidentifiable weights, rank by elimination; the four subspaces and solvability; the hat matrix, trace = degrees of freedom, leverage; QR = Gram–Schmidt as a factorisation, own back substitution, Läuchli's matrix breaking the normal equations; low rank, outer products, LoRA count with Established/Open; dragon `dragon/rank.py` (bigram rank: rare characters cost rank, common part full rank → Ch 4); known vs open; mastery gate). 2 own figures (unit square map, four subspaces + draw), 1 graph (digits kept, QR vs normal equations), 5 numericals, 3 derives, 2 mnemonics, 6 Python blocks (all run), 4 videos (3Blue1Brown ×2, MIT OCW ×2), 3 X cards, 3 discovery cards (Sylvester/Cayley, Frobenius 1878, Householder/Golub). 24 problems in all six dimensions, 12 cards, 3 sheets (rank–nullity, hat matrix and QR, Läuchli's matrix). Timeline +2 (Householder 1958, Golub 1965; 51 events). "Before you read on": the trace of the hat matrix, answered in the next section. No answers to the Ch 1 or Ch 2 mentor checks yet, so no marking.

- **17 Dec 2026 (deepen Ch 2, pacing cap; no answers yet):** research digest on Levy and Goldberg (2014): a side note in *Similarity and the geometry of meaning* (established / assumes / follow-up / open), a third derivation sheet *What word2vec's negative sampling converges to* (SGNS optimum $=\text{PMI}-\log k$ derived cell by cell, own SVG of the one-cell objective, check on the plant-room corpus: $\log0.8=-0.223$, brute force $-0.2231$), 4 deep problems at the end of questions.json (q25 derivation, q26 shifted PPMI 38/20/2 cells, q27 case on Levy–Goldberg–Dagan 2015 with context smoothing 0.75, q28 rank-2 PPMI merges *fan*/*pump*/*loop*/*heat* and an experiment design), LGD 2015 added to *Read, critically*, timeline +1 (Levy and Goldberg 2014, 52 events). Ch 2 now has 28 problems and 4 sheets. Numbers from `/tmp` runs of the chapter's own corpus code.

- **15 Dec 2026 (Big ideas timeline):** `timeline.json` (49 events, 5 portraits: Gauss, Lovelace, Grassmann, Cauchy, Markov); subject page puts Roadmap first and calls the timeline *Big ideas* when a book has both (`app/views/subject.js`, `extras.js`, `sw.js` dev84). Book visible to every member (PR #23).

## Lessons for the next run (keep 3–8 lines; condense every 8th run)
- Notes hit the 3 600-word warning fast with code: keep code blocks short and put Connections in a side note.
- `ng-compare` `cols` must be plain text (no `$…$`); wide tables must be transposed (≤ 3 columns on a phone); long display equations stacked with `aligned`.
- `mml-book.github.io` / `udlbook.github.io` count as GitHub links: build-index refuses them in roadmap.json; name the book instead.
- Random experiments: quote numbers from the exact code in the notes (the random stream depends on the loop list).
- In Python-generated JSON, use raw triple-quoted strings (r"""…""") so `\nabla`, `\ne`, `\top`, `\frac` survive; never put double quotes inside r"…" stems; scan for tab/form-feed characters.
- content-check measures `ng-compare` as a table: aspect column + 3 columns overflows at 360 px; keep compares to 2 value columns. A 5-column results table also overflows: keep 3 columns and give the rest in a sentence.
- build-index reads `[[…]]` inside Python code as dictionary links: never write `M[[r, p]]` in a notes code block (use a named index list). `tol: 0` is rejected in ng-numerical (omit tol for integer answers).
- content-check does not test `sheets.md`: stack long display equations there by hand (`aligned`) as for questions; sheets with no figure shift the `figure.fig` index when screenshotting.
- To look at figures: a Playwright script outside the repo (createRequire('/home/user/ng/package.json')), `http://localhost:PORT/ng/?autologin#/ai/pursuit-ai/ch-NN/read`, blocks are `.ngb` (no element ids).

## Next
- **Pacing cap still reached (17 Dec).** Ch 2 deepened this run (Levy–Goldberg digest). Next deepening, if still no answers: Ch 3 (Golub 1965 / Householder digest, or a lab on Läuchli's matrix across ε), then Ch 1 (a digest on double descent, Belkin et al. 2019).
- **Pacing cap reached.** No mastery gate passed yet (Ch 1, 2, 3 checks unanswered), so Ch 3 is the last new chapter until he passes the Ch 1 gate. Next runs: mark his answers first; if none, **deepen** written chapters instead of writing Ch 4: a research digest (e.g. Levy–Goldberg PMI factorisation for Ch 2, or Golub 1965 / Läuchli for Ch 3) with critical questions, extra deep problems at the END of questions.json, or a short lab. Say why in the run message.
- When a gate is passed: Ch 4 · Eigenvalues, the SVD and Low-Rank Structure (eigenvectors as directions a map only stretches; spectral theorem for symmetric matrices proved; SVD from $A^\top A$; Eckart–Young; condition number = σ_max/σ_min and $\kappa(X^\top X)=\kappa^2$ proved (promised in Ch 3); PCA (Pearson 1901); dragon: SVD of the bigram matrix, how close to low rank it is (promised in Ch 3's dragon section)).
