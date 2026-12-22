## Watch

Five minutes, to see the whole job done once before you do it. Don't type along. Keep a pen in your hand and write down the four things the presenter does, in order.

```ng-video
id: road-1-setup
title: Getting Started with Python in VS Code (Official Video)
youtube: https://www.youtube.com/watch?v=D2cwvpJSBX4
channel: Visual Studio Code
start: 0:23
end: 5:25
note: The presenter uses a Mac and the video is from 2024, so your screen will look a little different. Watch for the order: install Python, add the Python extension, make a `.venv`, run the file. The exact steps for Windows today are in **Build**.
```

## Read

A program is a list of instructions, written so exactly that a machine with no common sense can follow it. Every AI you have used is, underneath, a program like that: text files somebody typed, ran, and corrected many times. So the first milestone is not about AI at all. It is about having a place where you can type an instruction and see what it does.

### Three tools, three jobs

- **Python** is the language you write in, and also the engine that carries out what you wrote. Most AI work is done in it, because it reads almost like English.
- **VS Code** is the desk: you write the file there and run it in the same window.
- **git** is the memory. It keeps a snapshot of your folder each time you ask, so no mistake is final.

The part of VS Code where you type commands is the **terminal**. On Windows it runs **PowerShell**. A command there is a short order: go into this folder, run this file.

### Why a test

You will soon write programs too long to check by eye. So from the first day, each piece of code comes with a line that checks it. In Python that line starts with `assert`: *I claim this is true.* If the claim holds, nothing happens and the program carries on. If it fails, the program stops at that very line.

Silence means it works. That feels odd at first, and then you come to rely on it: next month, when you change something and an old test shouts, it has found a mistake you didn't know you had made.

### The loop you will walk every day

<figure class="fig" id="road-loop">
<svg viewBox="0 0 340 214" role="img" aria-label="A loop of four steps: write, run, test, keep, with a way back from test to write when it fails" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
<rect x="20" y="22" width="104" height="50" rx="9"/><rect x="216" y="22" width="104" height="50" rx="9"/><rect x="216" y="142" width="104" height="50" rx="9"/><rect x="20" y="142" width="104" height="50" rx="9" stroke="#E0B400" stroke-width="2.6"/>
<path d="M130,47 H208 M201,42 L209,47 L201,52"/><path d="M268,78 V134 M263,127 L268,135 L273,127"/><path d="M210,167 H132 M139,162 L131,167 L139,172"/><path d="M72,136 V80 M67,87 L72,79 L77,87"/>
<path d="M212,138 L130,80 M133,87.500 L129,79 L138,80" stroke-dasharray="5 5" class="u"/>
<g fill="currentColor" stroke="none" text-anchor="middle"><g font-size="15" font-weight="600"><text x="72" y="44">Write</text><text x="268" y="44">Run</text><text x="268" y="164">Test</text><text x="72" y="164">Keep</text></g>
<g font-size="11"><text x="72" y="61">one small piece</text><text x="268" y="61">see what it does</text><text x="268" y="181">does it hold?</text><text x="72" y="181">save a snapshot</text><text x="190" y="102">it fails</text><text x="170" y="184">it holds</text></g></g>
</svg>
<figcaption>Write a little, run it, test it, keep it. A failed test sends you back to the writing, never on to the next piece.</figcaption>
</figure>

A tiny GPT is built by this loop, and so is a large one. The people who build them don't write a thousand lines and hope. They write ten, and know that the ten work.

### Errors are messages

When Python can't go on, it prints a few lines of red text. Beginners close the window; programmers read **the last line first**. It names the kind of trouble, and the lines above it say where. A `SyntaxError` means Python could not read what you wrote, often a missing quote or bracket. An `AssertionError` means it read everything perfectly and your claim was false. The first is a spelling mistake. The second is a mistake in thinking, or in the test.

**In one breath:** Python runs your words, VS Code is the desk, git is the memory; write, run, test and keep one small piece at a time, and when it fails read the last line first.

## On paper

Close the laptop. You are going to be the computer, because if you can't say what a line will do, running it teaches you very little.

Here is the program you will type in the next step. Copy it by hand into a notebook, exactly, including the four spaces under `def`:

```python
def count(text):
    return len(text.split())

assert count("ng is alive") == 3
print("test passed")
```

`def` makes a new instruction called `count`. Inside it, `text.split()` cuts the text wherever there is a space and gives back a list of pieces; `len` counts the pieces. So for `"ng is alive"` the list is `["ng", "is", "alive"]` and its length is 3.

**1. Trace it.** On paper, write the list and the count for each text, then tap to check.

```ng-fill
id: road-1-trace
title: Be the computer
cols: Text | The list after split() | Count
row: `"the road is long"` | [["the", "road", "is", "long"]] | [[4]]
row: `"well-made"` | [["well-made"] (a hyphen is not a space)]] | [[1]]
row: `"one  two"` (two spaces) | [["one", "two"] (a run of spaces is one cut)]] | [[2]]
row: `""` (nothing) | [[an empty list, [ ] ]] | [[0]]
```

**2. Now with fresh numbers.**

```ng-numerical
id: road-1-count
title: What does it return?
question: A text has {{a}} words, then two spaces in a row, then {{b}} more words with single spaces between them. What does `count` return?
var: a | 2 | 9 | 1
var: b | 2 | 8 | 1
answer: a + b
unit: words
step: A run of spaces counts as one cut, so the double space adds no empty piece.
step: ${{a}}+{{b}}=$ **{{a+b}} words**
```

**3. Predict three endings.** For each change, write what you will see on the screen: `test passed`, a `SyntaxError` or an `AssertionError`. Keep the page; you will check it against the machine.

- The 3 is changed to 4.
- The last quote after `alive` is missing.
- The text becomes `"ng is alive "`, with a space at the end.

**4. Draw the loop** from memory: four boxes, their arrows, and the way back when a test fails.

## Build

Now the laptop. This is written for **Windows 10 or 11**. Do one part, see that it works, then go to the next. If something breaks, look at the table at the end.

### 1 · Install the three tools

1. **Python.** Go to [python.org/downloads](https://www.python.org/downloads/) and choose **Download Python install manager**. Open the file and click *Install*. If a window asks a question, the suggested answer is fine.
2. **git.** Go to [git-scm.com/downloads](https://git-scm.com/downloads), take the Windows version and keep every default.
3. **VS Code.** Go to [code.visualstudio.com](https://code.visualstudio.com/), install it with the defaults and open it. Click the four squares on the left (*Extensions*), search for **Python** and install the one by Microsoft.

In VS Code choose *Terminal → New Terminal*. Type these two lines, pressing Enter after each:

```powershell
python --version
git --version
```

The first time, Python may download itself; let it finish, then type the line again. **It works when** you see two version numbers. Yours will be newer or older than a friend's, and that is fine.

### 2 · Make your folder

```powershell
mkdir $HOME\Documents\ng-llm
cd $HOME\Documents\ng-llm
python -m venv .venv
.venv\Scripts\Activate.ps1
```

You made a folder, went into it, made a private box for this project's Python libraries, and switched the box on. **It works when** the line starts with `(.venv)`. You switch it on again with the last command each time you open a new terminal here.

Then *File → Open Folder* and choose `ng-llm`. VS Code starts afresh in that folder, so open a new terminal and run the last command once more.

### 3 · Your first line

*File → New File*, name it `hello.py`, type one line and save with Ctrl S:

```python
print("ng is alive")
```

Run it:

```powershell
python hello.py
```

**It works when** the terminal answers `ng is alive`. Now take out the last quote, save, and run it again. Read the last line of the error. Put the quote back.

### 4 · Your first test

Make a second file, `first_test.py`. Type in the program from your notebook, not from this page, and run `python first_test.py`. **It works when** it says `test passed`.

Now take out your three predictions and try them one at a time. Tick the ones you got right. For any you missed, write one line on what really happened: that line is worth more than the tick.

### 5 · Keep it

Make a file named `.gitignore` with the single line `.venv/` in it, so git leaves the private box alone. Then:

```powershell
git init
git add .
git commit -m "Milestone 1"
```

The first time, git asks who you are. Run the two `git config` lines it shows, with your own name, and commit again. **It works when** `git log` shows your message. That version of your folder can now always come back.

<details class="side-note"><summary>When it goes wrong</summary>

| You see | Do this |
| --- | --- |
| `python` is not recognized, or the Store opens | Click Start, open *Manage app execution aliases* and switch on the ones for Python. Open a new terminal. |
| `Activate.ps1 cannot be loaded` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, then activate again. |
| `can't open file` | The file isn't saved, or the terminal is in another folder. `cd` into `ng-llm`. |
| `IndentationError` | The line under `def` starts with four spaces. |
| git speaks of `LF` and `CRLF` | A note about line endings, not an error. |

</details>

<details class="side-note"><summary>On a Mac instead?</summary>

Install Python from python.org and git with `xcode-select --install`. Type `python3` where this page says `python`, and switch the box on with `source .venv/bin/activate`.

</details>

## Gate

A milestone is passed when you can do it again without the page. Close this section after reading it once, then tick each line only when it is true.

- [ ] In a new, empty file, I wrote `count` and its test from memory, and it passed.
- [ ] I made that test fail on purpose, and I could say which kind of error it was before I ran it.
- [ ] I closed VS Code, opened it again, switched the `.venv` on and ran my file without looking anything up.
- [ ] I changed a file, committed it, and saw both versions in `git log`.
- [ ] On one page, by hand and in my own words, I explained the loop to someone who has never written code: write, run, test, keep, and why silence from a test is good news.

If you study with a teacher or a friend, show them the page. If they can explain it back to you, it is a good page.
