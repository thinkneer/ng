# Lecture 1 · Set Up and Write Your First Tested Line — must know

## Most-repeated board questions

No board sets this book. These are the problem types the lecture teaches; stars are our estimate of how often each skill comes back in every later lecture. ★★★ almost always · ★★ often · ★ sometimes.

1. ★★★ Read an error message from its last line and fix one thing.
2. ★★★ Write a small function and an `assert` test for it; make the test fail on purpose.
3. ★★★ Build a character tokenizer and test its round trip.
4. ★★ Set up a project folder with a virtual environment and switch it on.
5. ★★ Save a passing version with a git commit.
6. ★ Explain why an unknown character breaks a character tokenizer.

## Must-know lines and definitions

- **Python on Windows:** tick Add python.exe to PATH in the installer's first screen.
- **Windows terminal in VS Code:** PowerShell; its line starts with PS C:\Users\….
- **Python opens the Microsoft Store:** Python is not on PATH; rerun the installer.
- **The terminal in VS Code:** the panel opened with Terminal → New Terminal, where commands run.
- **Virtual environment:** a private box of libraries for one project, made with python -m venv .venv.
- **Environment switched on:** the terminal line starts with (.venv).
- **A function in Python:** a named piece of work, defined with def and called with brackets.
- **A string in Python:** text written between quotes.
- **An assert test:** a line claiming a result; silent when true, AssertionError when false.
- **Reading an error message:** read its last line first, then the line number it names.
- **A tokenizer's job:** turn text into numbers (encode) and numbers back into text (decode).
- **Character vocabulary:** sorted(set(text)), every distinct character once, in order.
- **The stoi table:** string to integer; each character's number, used by encode.
- **The itos table:** integer to string; each number's character, used by decode.
- **The tokenizer test:** decode(encode(text)) must equal text exactly.
- **A git commit:** a saved snapshot of the project that can always come back.

## Key formulas

:::formula Character vocabulary
`chars = sorted(set(text))` — every distinct character once, in sorted order. Size = number of distinct characters, the space included.
:::

:::formula Encode and decode
`encode(s) = [stoi[c] for c in s]`; `decode(ids) = "".join(itos[i] for i in ids)`. Slip: using stoi in decode.
:::

:::formula The round-trip test
`assert decode(encode(text)) == text` — whatever goes in must come back unchanged.
:::

## Answer skeletons

:::skeleton Set up a new project folder
1. `mkdir` the folder, then `cd` into it.
2. `python -m venv .venv` in PowerShell.
3. Switch it on: `.venv\Scripts\Activate.ps1`.
4. Check the line starts with `(.venv)`.
:::

:::skeleton Add one tested step
1. Write the smallest piece that could work.
2. Write an `assert` that states the answer you expect.
3. Run it; make the test fail once on purpose.
4. Fix, run until it passes, then `git commit`.
:::

## Quick 1-mark facts (MCQ, A–R)

- **Vocabulary of "light bends":** 11 characters, the space included.
- **First character in a sorted vocabulary of letters and spaces:** the space.
- **What split() does with double spaces:** treats any run of spaces as one break.
- **Error for a missing quote:** SyntaxError; Python does not run the file at all.
- **Error for a false assert:** AssertionError, at the assert's line.
- **Error for a character missing from the vocabulary:** KeyError inside encode.
- **Where Python starts counting:** from 0.

## Mark-losing traps

:::tip Environment not switched on
If `(.venv)` is missing from the terminal line, libraries install into the wrong place. Switch it on in every new terminal.
:::

:::tip Unsaved file
Running a file you have not saved runs the old version. Save (Ctrl S / ⌘ S) before every run.
:::

:::tip A test that never fails
A test you have never seen fail may not be testing anything. Break it once on purpose.
:::
