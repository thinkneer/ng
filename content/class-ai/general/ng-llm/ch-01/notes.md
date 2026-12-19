# Lecture 1 · Set Up Your Laptop and Write Your First Tested Line

This lecture is deliberately tiny. You will install three free tools, write **one line of code**, run it, and test it. Then you will write the first real piece of your own language model: a tokenizer that turns text into numbers and back, with a test that proves it works.

That is all. Every lecture after this one adds one small, tested step, and the steps lead somewhere big: **ng-LLM**, a worker of your own that turns any PDF into study notes at four levels, and a small model you train yourself, as cheaply as you can make it.

:::tip You need from earlier
- How to download a file and run an installer on your laptop
- Opening a folder and finding a file you saved
- Nothing about programming: every command is given, and each one is explained
:::

## The road, one small step at a time

Big systems are built the same way small ones are: one piece at a time, each piece tested before the next one leans on it. Here is the road this book walks, from today to your own model. It runs in three dimensions, each built only from the one below: **1D** is a line of things (a list of numbers, a line of tokens), **2D** is tables built from lines (matrices, attention), **3D** is stacks of tables (batches, heads, layers).

```ng-steps
id: ngllm-road
title: From one line to your own model
step: **1D · One tested line.** Python prints a sentence, and a test checks a tiny function. (Today.)
step: **1D · A tokenizer.** Text becomes a line of numbers and comes back unchanged. (Today.)
step: **1D · Counting and one dial.** Which character follows which (a bigram model), and one number nudged by gradient descent.
step: **2D · Tables.** Vectors stacked into matrices: embeddings, a neural layer, and attention as a table of who looks at whom.
step: **2D · A tiny GPT.** One Transformer block, trained on your own laptop, writing short physics-like sentences.
step: **3D · ng-LLM.** Stacks of tables (batches, heads, layers): a PDF becomes notes at four levels, from a model you can train cheaply.
```

<aside class="side-note"><b>Side note:</b> the cheap-model challenge is real research. Small GPT-style models have been trained in minutes on one rented graphics card by choosing data, architecture and training tricks well. A breakthrough means beating a baseline on a fixed test, per dollar. So you build the baseline yourself first, by hand, which is what this road does.</aside>

```ng-mnemonic
id: ng-one-step
title: The rule of the road
trick: "**Write one, test one, keep one**"
meaning: Write one small piece, test it until it passes, keep it (save it with git), then take the next step.
prompt: What three things happen to every piece of ng before the next step?
```

**In one breath:** the book climbs from 1D (lines) to 2D (tables) to 3D (stacks of tables): from one tested line to a tiny GPT and then ng-LLM. Every step is small, tested and saved before the next.

## Install the three tools

You need three free programs: **Python** (the language your code is written in), **VS Code** (where you write and run it) and **git** (which keeps every version of your work). This book is written for **Windows 10 or 11**: every command is typed in **PowerShell**, and every path looks like `C:\Users\you\Documents\ng-llm`. Install the three in this order.

1. **Python.** Go to python.org → *Downloads* → *Download Python 3.13* (or the newest 3.x) for Windows. Run the installer. On the first screen tick **Add python.exe to PATH**, then click *Install Now*.
2. **git.** Go to git-scm.com → *Download for Windows*. Run it and keep every default option.
3. **VS Code.** Go to code.visualstudio.com → *Download for Windows*. Install it with the defaults; tick *Add to PATH* if the box is offered.

<aside class="side-note"><b>Side note:</b> Windows also has a built-in installer, <b>winget</b>. In PowerShell, <code>winget install -e --id Python.Python.3.13</code>, then <code>Git.Git</code> and <code>Microsoft.VisualStudioCode</code> the same way, does all three. Close and reopen the terminal afterwards. If <code>python --version</code> then fails, use the python.org installer above.</aside>

**Check all three.** Open VS Code and choose *Terminal → New Terminal* from the menu. A panel opens at the bottom: the **terminal**, where you type commands. On Windows it is **PowerShell**; its line starts with `PS C:\Users\…>`. Type each line and press Enter:

```powershell
python --version
git --version
```

You should see something like `Python 3.13.1` and `git version 2.47.1`. Your numbers may differ; any Python from 3.10 up is fine. If Windows opens the Microsoft Store instead, Python is not on PATH: run the installer again, choose *Modify*, and tick *Add Python to environment variables*.

<details class="side-note"><summary>On a Mac instead?</summary>
Install Python from python.org (then double-click <b>Install Certificates.command</b> in Applications → Python 3.13), git with <code>xcode-select --install</code> in Terminal, and VS Code from code.visualstudio.com. Wherever this book says <code>python</code>, type <code>python3</code>.
</details>

Last, in VS Code open the *Extensions* panel (the four-squares icon on the left), search for **Python** and install the one published by Microsoft.

```ng-explain
id: ng-three-tools
prompt: In three lines, say what each of the three tools is for, as if to a friend who has never programmed.
lines: 3
answer: Python is the language the program is written in and the engine that runs it. VS Code is the notebook where you write the program and type commands. git keeps every saved version, so a mistake can always be undone.
```

**In one breath:** install Python (tick *Add python.exe to PATH*), git and VS Code on Windows, then check with `python --version` and `git --version` in VS Code's PowerShell terminal.

## A project folder of your own

Every lecture adds to one folder. Make it in the terminal now.

In VS Code's PowerShell terminal:

```powershell
mkdir $HOME\Documents\ng-llm
cd $HOME\Documents\ng-llm
python -m venv .venv
.venv\Scripts\Activate.ps1
```

<details class="side-note"><summary>On a Mac instead?</summary>
<code>mkdir -p ~/Documents/ng-llm</code>, <code>cd ~/Documents/ng-llm</code>, <code>python3 -m venv .venv</code>, <code>source .venv/bin/activate</code>.
</details>

Line by line: make the folder (`$HOME` is your user folder, `C:\Users\you`), go into it, make a **virtual environment** (a private box of Python libraries for this project only, so nothing installed here can break anything else), and switch it on. You know it is on when the terminal line starts with `(.venv)`. Each time you open a new terminal for this project, run the last line again.

Now open the folder in VS Code: *File → Open Folder*, choose `Documents/ng-llm`. Everything you write from now on goes in here.

```ng-fill
id: ng-folder-fill
title: What each command did
cols: Command | What it does
row: `mkdir …/ng-llm` | [[makes the project folder]]
row: `cd …/ng-llm` | [[moves the terminal into that folder]]
row: `python -m venv .venv` | [[makes a private box of libraries for this project]]
row: `Activate.ps1` | [[switches the box on; the line starts with (.venv)]]
```

**In one breath:** one folder, `ng-llm`, with its own virtual environment that you switch on each session; you know it is on when the line starts with `(.venv)`.

## Your first line of code

In VS Code choose *File → New File*, name it `hello.py` and save it in the `ng-llm` folder. Type exactly this one line and save (Ctrl S):

```python
print("ng is alive")
```

Run it in the terminal:

```powershell
python hello.py
```

You should see:

```text
ng is alive
```

That is a program. `print` is a **function**: a named piece of work. The brackets hand it something to work on, and the quotes mark **text** (Python calls text a *string*).

Now **break it on purpose**, because reading errors is half of programming. Delete the closing quote so the line reads `print("ng is alive)`, save and run again. Python stops with a `SyntaxError` and points at the line. Read the message, put the quote back, run again. The habit to build: **read the last line of the error first**; it says what went wrong.

```ng-explain
id: ng-first-error
prompt: In two lines, say what a SyntaxError means and where in the message you look first.
lines: 2
answer: Python could not understand how the line is written, such as a missing quote or bracket, so it did not run at all. Look at the last line of the message first, then at the line number it points to.
```

**In one breath:** `print("ng is alive")` in `hello.py`, run with `python hello.py`, is your first program. Break it once on purpose and read the last line of the error.

## Your first test

A **test** is a line that checks your code gives the answer you expect, and shouts if it does not. Tests are how you will know that every step on the road still works after the next one is added.

Make a new file, `first_test.py`, and type:

```python
def count_words(text):
    return len(text.split())

assert count_words("ng is alive") == 3
print("test passed")
```

Run it with `python first_test.py`. You should see `test passed`.

What it says: `def` defines a new function, `count_words`. Inside it, `text.split()` cuts the text at the spaces into a list of words, and `len` counts them. The `assert` line is the test: it claims the answer is 3. If the claim is true, Python carries on silently; if it is false, it stops.

Now **make the test fail on purpose**. Change the 3 to 4, save, run. Python stops with an `AssertionError` and shows the line. A failing test is not a disaster; it is the test doing its job. Put the 3 back and see it pass again.

```ng-numerical
id: ng-count-words
title: Predict before you run
question: The text has {{a}} words, then one double space, then {{b}} more words. What does count_words return? (text.split() with no argument treats any run of spaces as one break.)
var: a | 2 | 9 | 1
var: b | 1 | 6 | 1
answer: a + b
unit: words
step: `split()` ignores extra spaces, so the double space adds no empty word.
step: Answer: ${{a}}+{{b}}=$ **{{a+b}} words**
```

**In one breath:** a test is an `assert` that states the answer you expect; it is silent when right and stops when wrong. Make one fail on purpose to see it work.

## A tokenizer in a few lines

A language model cannot read letters. It reads numbers. A **tokenizer** turns text into a list of numbers (**encode**) and turns the numbers back into the same text (**decode**). The simplest tokenizer gives every character its own number. Real models use pieces of words instead, but the idea is the same, and this is exactly where small GPTs built from scratch begin.

<figure class="fig" id="tokenizer-round-trip">
<svg viewBox="0 0 340 170" role="img" aria-label="Text is encoded into numbers and decoded back into the same text" fill="none" stroke="currentColor" stroke-width="1.6">
<rect x="14" y="56" width="92" height="44" rx="6"/>
<rect x="234" y="56" width="92" height="44" rx="6" class="u"/>
<path d="M106,66 C150,30 190,30 230,66 M224,62 L230,66 L223,69"/>
<path d="M234,92 C190,128 150,128 110,92 M116,96 L110,92 L117,89" stroke="#E0B400" stroke-width="2.2"/>
<g fill="currentColor" stroke="none" font-size="13" text-anchor="middle">
<text x="60" y="83">"bend"</text>
<text x="280" y="83">[1, 3, 8, 2]</text>
<text x="170" y="30">encode</text>
<text x="170" y="140">decode</text>
<text x="170" y="164" font-size="11">the test: decode(encode(text)) == text</text>
</g>
</svg>
<figcaption>A tokenizer's round trip: text out to numbers and back to exactly the same text. That round trip is what the test checks.</figcaption>
</figure>

Make a file `tokenizer.py` and type:

```python
text = "light bends"
chars = sorted(set(text))
stoi = {c: i for i, c in enumerate(chars)}
itos = {i: c for c, i in stoi.items()}

def encode(s):
    return [stoi[c] for c in s]

def decode(ids):
    return "".join(itos[i] for i in ids)

print(chars)
print(encode("bend"))
assert decode(encode(text)) == text
print("round trip ok")
```

Run it with `python tokenizer.py`. You should see:

```text
[' ', 'b', 'd', 'e', 'g', 'h', 'i', 'l', 'n', 's', 't']
[1, 3, 8, 2]
round trip ok
```

What each line does:

- `set(text)` keeps each character once; `sorted` puts them in order. That list is the **vocabulary**: 11 characters here, including the space, which comes first.
- `stoi` ("string to integer") gives each character its position number; `itos` is the same table turned round.
- `encode` swaps each character for its number; `decode` swaps the numbers back and joins them.
- The `assert` is the test that matters: **whatever goes in must come back out unchanged.** If it ever fails, the tokenizer is broken.

```ng-figure
id: tokenizer-parts
title: The two directions of a tokenizer
svg: ref: notes#tokenizer-round-trip
caption: Tap each part.
part: 60, 70 | Text | What you type: here the word "bend".
part: 280, 70 | Numbers | What the model reads: one number per character, from the vocabulary.
part: 170, 46 | encode | Each character swapped for its number with the stoi table.
part: 170, 118 | decode | Each number swapped back with the itos table, then joined.
```

Try it yourself, one change at a time, and predict each answer before you run it:

1. Change the text to `"light bends in glass"`. How big is the vocabulary now?
2. Add `print(encode("gil"))`. Which three numbers will it print?
3. Add `print(encode("z"))`. What happens, and why? (This is the first real limit you meet: a tokenizer only knows the characters it was built from.)

```ng-mnemonic
id: ng-stoi-itos
title: Which table goes which way?
trick: "**S**tring **TO** **I**nteger, **I**nteger **TO** **S**tring"
meaning: stoi turns a character into its number (encode); itos turns a number back into its character (decode).
prompt: Which table does encode use, stoi or itos?
```

```ng-explain
id: ng-why-round-trip
prompt: In three lines, explain why decode(encode(text)) == text is the right test for a tokenizer, and what a model would suffer if it failed.
lines: 3
answer: A tokenizer must lose nothing: the model learns and writes in numbers, and we read its answer only after decoding. If the round trip changed the text, the model would learn from, and give back, something other than what was written.
```

**In one breath:** a character tokenizer is a sorted vocabulary plus two tables: encode swaps characters for numbers, decode swaps them back, and the test is that the round trip returns the text unchanged.

## Keep it: your first commit

A **commit** is a saved snapshot of the folder that git keeps forever. Make a file called `.gitignore` in the folder (*File → New File*) with one line, so git never stores the virtual environment:

```text
.venv/
```

Then, in the terminal:

```powershell
git init
git add hello.py first_test.py tokenizer.py .gitignore
git commit -m "Lecture 1: first line, first test, tokenizer"
```

The first time, git may ask who you are. Do what it says once (`git config --global user.name "Your Name"` and the same with `user.email`), then run the commit again. `git log` now shows your first snapshot. Whatever you break later, this version can always come back.

```ng-explain
id: ng-why-commit
prompt: In two lines, say why you commit after every passing test rather than once at the end of a lecture.
lines: 2
answer: Each commit is a known-good point. If the next change breaks something, you can go back to the last version that passed, instead of hunting through a day of changes.
```

**In one breath:** `git init`, `git add` the files, `git commit -m "…"`: a snapshot that can always come back. Commit after every passing test.

## When it goes wrong

Find the message you saw in the left column.

| You see | What to do |
| --- | --- |
| `python` is not recognized | Python is not on PATH. Rerun the installer, choose *Modify*, tick *Add to PATH*. Or type `py` instead of `python`. |
| `Activate.ps1` cannot be loaded because running scripts is disabled | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, then activate again. |
| Typing `python` opens the Microsoft Store | Python is not on PATH yet. Rerun the python.org installer, choose *Modify*, tick *Add Python to environment variables*, and open a new terminal. |
| git says `LF will be replaced by CRLF` | Only a note about Windows line endings, not an error. The commit still worked. |
| `can't open file 'hello.py'` | The terminal is in another folder, or the file is not saved. Run `cd` into `ng-llm` and save the file. |
| `SyntaxError` | A quote, bracket or colon is missing. Look at the line it names, and the line before it. |
| `IndentationError` | The line under `def` must start with 4 spaces. VS Code adds them when you press Enter after the colon. |
| `KeyError` in `encode` | That character is not in the vocabulary. Build the vocabulary from text that contains it. |
| git asks *Please tell me who you are* | Run the two `git config --global` lines it shows, then commit again. |

```ng-explain
id: ng-debug-order
prompt: In two lines, say what you do first when any program in this lecture fails.
lines: 2
answer: Read the last line of the error message, then look at the line number it names (and the line just before it). Fix one thing and run again.
```

**In one breath:** read the last line of the error, look at the line it names, fix one thing, run again.

## Done when

This lecture is done when all of this holds, without looking back at the notes.

```ng-derive
id: ng-gate-lecture-1
title: The gate for Lecture 1
prompt: In a new empty file, rebuild the character tokenizer from memory, with its test, and run it on a sentence of your own. Then, on paper, draw the round trip and name the two tables.
time: 15
check: The vocabulary built with sorted(set(text)) | 1
check: stoi and itos built, one the reverse of the other | 1
check: encode and decode written and run | 1
check: The test decode(encode(text)) == text passes | 1
check: The failure explained: a character outside the vocabulary gives a KeyError | 1
```

**Before you run it, predict.** Write your answers on paper first, then test them. If you study with a mentor or teacher, send them a photo.

1. Predict the vocabulary size of `"ng is alive"`. Then run it and check.
2. Will `encode("abc")` and `encode("cba")` hold the same numbers? In the same order?
3. Why does the space get the smallest number in our vocabulary?
4. Your own idea: the character tokenizer gives "light" 5 numbers. Write one way to give it fewer, and one thing that would cost.

**What comes next (when you ask for it):** Lecture 2 builds the vocabulary from a whole text file and counts which character follows which, the first model that writes. Every concept a lecture uses, such as what a token really is in a large model, also gets its own short chapter on request.

**In one breath:** you are done when you can rebuild the tokenizer and its test from a blank file, draw its round trip, and explain why an unknown character breaks it.
