# ng: Build Your Own AI Worker — status, rules and roadmap

_A second book in class `ai` (admin request, 19 Dec 2026, thread "Realign AI book to the IIT Delhi course"): id `ng-llm`, route `#/ai/ng-llm`, folder `content/class-ai/general/ng-llm/`. Visible to every member like the rest of class `ai`, so never name the admin, his job or employer; the reader's own files and outputs never enter the repo._

_Since 22 Dec 2026 the AI page is the **AI road** (`status/class-ai/road.md`): this book is hidden from it, not removed, and new work goes into milestones._

## The admin's brief (his words win)
- "The most important thing I want to learn and train an LLM on is to take a PDF … and create HTML with animations, explanations, questions, exercises … from 10th, 12th, degree, masters: 4 levels." The goal is **ng-LLM**, a worker "which can live along with the site and keep doing daily work like I go to office".
- "Take it slow." "Setup and very first step, even if it's writing one line of code and testing it."
- "Whatever we use, e.g. some math, then AI to have its chapter for math etc." → every concept a lecture uses gets its **own short chapter, on request**.
- The cheap-model challenge: "I can create optimised breakthroughs to fit models cheaply, not in million dollars." → build the baseline by hand first, measure cost and quality on a fixed test, one lever at a time.
- **Backbone (approved 19 Dec): 1D → 2D → 3D**, each built only from the one below. 1D bedrock: vectors, text as a line of tokens, bigram counting, one dial and gradient descent. 2D: matrices, embeddings, a neural layer, attention as a table → a tiny one-block GPT. 3D: tensors, many heads and layers, LoRA fine-tuning, quality and cost on a fixed test → ng-LLM.
- Request-only (CLAUDE.md §6a): nothing is written until he requests it. Hosted Claude is optional and paid (separate from claude.ai); a free local model (Ollama) comes first.

## Lecture recipe
- **Windows-first (Niyaz, 19 Dec 2026: "Focus in windows"):** every lecture is written for Windows 10/11. Commands are PowerShell (```powershell fences, VS Code's terminal), paths look like `$HOME\Documents\ng-llm`, installs via the official Windows installers (winget as a side note), and the *When it goes wrong* table covers Windows errors (PATH, Microsoft Store alias, script execution policy, CRLF). Mac gets at most one short `<details class="side-note"><summary>On a Mac instead?</summary>` fold-out where a step really differs; never side-by-side Mac steps. Later tools follow the same rule (Ollama for Windows, CUDA/NVIDIA or CPU on Windows, WSL only if a lecture truly needs it, and then said so).
- One small, tested step per lecture. Every program typed, run and tested (`assert`), then committed with git ("write one, test one, keep one").
- Same layers as every depth-first book (CLAUDE.md §1e): notes with **In one breath** and a quick check per section, `:::tip You need from earlier`, our own SVG, ≥ 2 mnemonics; must know (six headings), formulas (key equations and commands), cards 8–12, problems as a ladder (checks → reason it out → deep), labels the six dimensions, worked solutions in the §1e layout, a *Done when* gate (`ng-derive`) and predict-before-you-run questions.
- Python in notes runs with `python3 scripts/ai/run-code.py --book ng-llm ch-NN`; numbers in the text come from that run. Code that needs the reader's laptop (a model, a PDF, the internet) starts with the line `# Runs on your laptop` and is tested here with stand-ins (a generated PDF, a fake local server) before commit.
- Videos and X cards: not yet (YouTube oEmbed is not reachable from this environment); add oEmbed-checked tiles when a run can check them.

## Done
- **19 Dec 2026 · Lecture 1 · Set Up Your Laptop and Write Your First Tested Line** (1D): the road (1D/2D/3D), installing Python, VS Code and git (Windows-first since 19 Dec; Mac in fold-outs), a project folder with a virtual environment, the first line (`print("ng is alive")`, broken on purpose), the first test (`count_words` + `assert`), a character tokenizer with a round-trip test (own SVG + figure parts), the first git commit, a fixes table, the gate. 18 problems, 10 cards. Roadmap with three stages.

## Drafts kept for later lectures (not in the repo)
- `/mnt/project-files/ng-llm/lecture-2-draft-pdf-to-page.md` and `first_page.py`: the PDF → Class 10 page lab with Ollama (free) or the Claude API (paid, prepaid credit + monthly limit), tested here with a generated PDF and a fake Ollama server. Use it when he requests the PDF lab.

## Next (only on request)
- Lecture 2 (1D): the vocabulary from a whole text file, then a bigram count table that writes its first gibberish.
- Concept chapters he may request: tokens in real models; vectors (1D); counting and probability for the bigram.
