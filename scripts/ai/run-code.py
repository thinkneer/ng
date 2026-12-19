"""Run every Python block of a Pursuit of AI chapter, so no program in the book is untested.

Usage: python3 scripts/ai/run-code.py ch-01 [ch-02 ...]
       python3 scripts/ai/run-code.py --book ng-llm ch-01   (another book of the AI class)

The ```python blocks of notes.md run in order as one program (later blocks may use names from earlier ones).
A block that reads sys.argv (a dragon step, which takes the reader's own corpus) runs on its own,
with this repository's CLAUDE.md as a stand-in corpus. Prints each program's output; exits 1 on any error.
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARGS = sys.argv[1:]
BOOK_ID = 'pursuit-ai'
if ARGS[:1] == ['--book']:
    BOOK_ID, ARGS = ARGS[1], ARGS[2:]
BOOK = os.path.join(ROOT, 'content', 'class-ai', 'general', BOOK_ID)
CORPUS = os.path.join(ROOT, 'CLAUDE.md')


def run(code, args, label):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, 'block.py')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(code)
        r = subprocess.run([sys.executable, '-I', path, *args], capture_output=True, text=True, timeout=600, cwd=d)
    print(f'--- {label}')
    print(r.stdout.rstrip())
    if r.returncode:
        print(r.stderr.rstrip())
        return False
    return True


ok = True
for ch in ARGS or sorted(x for x in os.listdir(BOOK) if x.startswith('ch-')):
    path = os.path.join(BOOK, ch, 'notes.md')
    if not os.path.exists(path):
        continue
    blocks = re.findall(r'^```python\n(.*?)^```', open(path, encoding='utf-8').read(), re.S | re.M)
    main = [b for b in blocks if 'sys.argv' not in b]
    alone = [b for b in blocks if 'sys.argv' in b]
    if main:
        ok &= run('\n'.join(main), [], f'{ch}: {len(main)} block(s) in order')
    for i, b in enumerate(alone, 1):
        ok &= run(b, [CORPUS], f'{ch}: corpus block {i} (on CLAUDE.md)')
sys.exit(0 if ok else 1)
