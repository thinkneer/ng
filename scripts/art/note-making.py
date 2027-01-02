"""Drawings for Class 11 English Core, note-making (CLAUDE.md §4c).
python3 scripts/art/note-making.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what is kept. If PASSAGE, NOTES or FINAL change, change notes.md too: the squares count the words."""
import math, os, re, sys
GOLD = '#E0B400'

PASSAGE = [
 "In the dry west of India, water hides. For most of the year it lies many metres under the ground, and only the monsoon brings it up. A rope and a bucket can reach it, but {more than a thousand years ago} builders in {Gujarat and Rajasthan} found a better answer. They cut {stairs down to the water}. As the {water sinks} in summer, {more steps} appear, so it can be reached {in every season}.",
 "{Stepwells} were more than {stores of water}. Several metres below the street the air is {cooler}, so travellers {rested} there, and women {met} and talked while they filled their pots. Some wells were also {works of art}. {Rani ki Vav} at {Patan}, built by a queen in the {eleventh century}, has hundreds of carved figures on its walls, and it is now a {World Heritage Site}.",
 "Yet the same stairs carried a danger. People {stood in the water} that others {drank}, and this helped to {spread guinea worm}, a painful disease. In the {twentieth century} many stepwells were {closed} or changed, and {hand pumps and taps} took their place. India was declared {free of the disease} in {2000}.",
 "Today many stepwells are {choked with rubbish}. Some have been {cleaned}, and they hold {rainwater} again. They remind us that water must be {easy to reach} and also {safe to drink}.",
]
NOTES = [(0, 'STEPWELLS OF INDIA'),
 (1, '1  What they are'), (2, '1.1  wells w/ stairs to water'), (2, '1.2  bldrs: Guj. + Raj., > 1,000 yrs ago'), (2, '1.3  summer: water ↓, more steps'),
 (1, '2  Uses'), (2, '2.1  stores of water'), (2, '2.2  cool resting + mtg places'), (2, '2.3  art: Rani ki Vav, Patan, C11 (WHS)'),
 (1, '3  Decline'), (2, '3.1  ppl stood in drinking water'), (2, '3.2  → spread of guinea worm'), (2, '3.3  C20: closed; pumps + taps instead'), (2, '3.4  disease-free India: 2000'),
 (1, '4  Today'), (2, '4.1  many: full of rubbish'), (2, '4.2  some: cleaned, rainwater again'), (2, '4.3  lesson: easy to reach + safe')]
KEY = ['w/ with · bldrs builders · yrs years', 'Guj. Gujarat · Raj. Rajasthan', 'mtg meeting · ppl people', 'C11, C20 eleventh, twentieth century', 'WHS World Heritage Site', '+ and · → led to · ↓ falls · > more than']
FINAL = "Stepwells, built in western India over a thousand years ago, let people walk down to water in every season. They were also cool meeting places, some of them works of art. Many were closed because they spread guinea worm. Today some, cleaned, store rainwater again."


def wc(s): return len([w for w in re.sub(r'[{}]', '', s).split() if re.search(r'\w', w)])
def T(x, y, s, a='start', z=12, b=False, o=1):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" font-size="{z}"' + (' font-weight="700"' if b else '') + (f' fill-opacity="{o}"' if o != 1 else '') + f' fill="currentColor" stroke="none">{s}</text>'
def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
def R(x, y, w, h, kind='plain', r=0, sw=None):
    st = {'plain': 'fill="currentColor" fill-opacity="0.08"', 'gold': f'fill="{GOLD}" fill-opacity="0.5"', 'u': 'class="uf" fill="currentColor" fill-opacity="0.35"', 'open': 'fill="none"'}[kind]
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" {st}' + (f' stroke-width="{sw}"' if sw is not None else '') + '/>'
def P(d, w=1.5, extra=''): return f'<path d="{d}" stroke-width="{w}"{extra}/>'


def eight():
    b = ''
    for i in range(8): b += R(19 + i*39, 20, 39, 34, 'u' if i < 3 else 'gold' if i < 5 else 'plain')
    b += P('M214,14V60', 2.6)
    for x, s in ((38.5, 'title'), (77.5, 'numbers'), (116.5, 'key'), (175, 'notes'), (253, 'content'), (311.5, 'style')): b += T(x, 74, s, 'middle', 11.5)
    b += T(116, 98, 'note-making 5', 'middle', 13, True) + T(272, 98, 'summary 3', 'middle', 13, True)
    return svg(350, 110, 'Eight squares for eight marks: title one, numbering and indenting one, key one, notes two; then summary content two, expression one', b)


def sizes():
    """one square for each word; gold squares stand exactly where the underlined words stand"""
    words = []
    for p in PASSAGE:
        on = False
        for w in p.split():
            if '{' in w: on = True
            words.append(on)
            if '}' in w: on = False
    n = len(words); g = sum(words); k = wc(FINAL); s, per = 11, 28
    def grid(y, flags): return ''.join(f'<rect x="{20+(i%per)*s}" y="{y+(i//per)*s}" width="9" height="9" stroke="none" ' + (f'fill="{GOLD}"' if on else 'fill="currentColor" fill-opacity="0.16"') + '/>' for i, on in enumerate(flags))
    r = math.ceil(n/per); b = T(20, 20, f'the passage: {n} words, {g} underlined', b=True) + grid(28, words); y = 28 + r*s + 24
    b += T(20, y, f'the summary: {k} words', b=True) + grid(y+8, [True]*k); h = y + 8 + math.ceil(k/per)*s + 8
    return svg(350, h, f'One square for each word: {n} squares for the passage, {g} of them gold, and {k} gold squares for the summary', b), n, g, k


def leaf(x, y, a, gold=True, k=1):
    st = f'fill="{GOLD}" fill-opacity="0.75"' if gold else 'fill="currentColor" fill-opacity="0.1" stroke-dasharray="2 3"'
    return f'<path transform="translate({x:g} {y:g}) rotate({a}) scale({k})" d="M0,0C5,-8 15,-8 20,0C15,8 5,8 0,0z" {st} stroke-width="1.1"/>'
def tree():
    b = P('M30,226C110,218 240,218 320,226', 1.2)
    b += f'<path d="M163,222C170,200 168,176 166,150L184,150C182,176 180,200 189,222z" class="uf" fill="currentColor" fill-opacity="0.35"/>'
    br = [((168, 160), (110, 146), (62, 116)), ((171, 152), (150, 100), (122, 62)), ((179, 152), (200, 100), (228, 62)), ((182, 160), (240, 146), (288, 116))]
    tw = [[(-24, -28, 230), (-32, 2, 180), (10, -36, 285)], [(-32, -14, 205), (-10, -32, 255), (22, -28, 305)], [(-22, -28, 235), (10, -32, 285), (32, -14, 335)], [(-10, -36, 255), (24, -28, 310), (32, 2, 0)]]
    for (p, c, e), ts in zip(br, tw):
        b += P(f'M{p[0]},{p[1]}Q{c[0]},{c[1]} {e[0]},{e[1]}', 4)
        for dx, dy, a in ts: b += P(f'M{e[0]},{e[1]}L{e[0]+dx},{e[1]+dy}', 1.5) + leaf(e[0]+dx, e[1]+dy, a, k=.8)
    for x, y, a in ((48, 196, 20), (84, 212, -12), (108, 186, 40), (226, 206, -20), (262, 190, 30), (292, 212, 8)): b += leaf(x, y, a, False, .9)
    return svg(350, 240, 'A tree: one trunk, four branches, three twigs on each branch ending in a gold leaf, and dry leaves lying on the ground', b)


def page():
    y, b = 34, ''; x = {0: 24, 1: 24, 2: 46}; ys = {}
    for lv, s in NOTES:
        if lv == 1: y += 5
        if lv == 2: b += P(f'M36,{y-10:g}v11', 1.6, ' stroke-opacity="0.35"')
        b += T(x[lv], y, s.replace('  ', '\u00a0\u00a0'), b=lv < 2, z=13 if lv == 0 else 12); ys[s] = y; y += 17.5
        if lv == 0: y += 3
    y0 = y + 2; b += R(22, y0, 306, 18 + 16*len(KEY), 'gold', 3, 1) + T(30, y0 + 16, 'KEY', b=True)
    for i, k in enumerate(KEY): b += T(66, y0 + 16 + i*16, k, z=12)
    h = y0 + 18 + 16*len(KEY) + 16
    b = R(10, 10, 330, h - 18, 'open', 4) + b
    return svg(350, round(h), 'A finished page of notes on stepwells: title, four numbered headings, indented points and a key in a box', b), ys, y0


def squeeze(ns):
    b = T(20, 18, 'words in each draft'); k = 3.5
    for i, n in enumerate(ns):
        y = 30 + i*40; b += f'<g data-step="{i+1}">' + R(20, y, n*k, 24, 'gold' if n <= 50 else 'plain', 3) + T(28, y + 17, str(n), b=True) + '</g>'
    x = 20 + 50*k; b += P(f'M{x:g},26V{30+len(ns)*40-8}', 2, ' stroke-dasharray="4 4"') + T(x, 30+len(ns)*40+8, 'limit: 50', 'middle')
    return svg(350, 30 + len(ns)*40 + 18, 'Three bars, each shorter than the last; the third one ends before the line that marks fifty words', b)


def shapes():
    b = ''
    for i, (ind, w) in enumerate(((0, 50), (14, 52), (14, 44), (0, 42), (14, 56), (14, 38))): b += P(f'M{24+ind},{28+i*15}h{w}', 4 if ind == 0 else 2)
    for i in range(3):
        y = 22 + i*34; b += R(140, y, 70, 20, 'gold' if i == 2 else 'plain', 3)
        if i < 2: b += P(f'M175,{y+21}v11m-4,-4l4,4l4,-4')
    b += R(252, 22, 78, 88, 'plain', 2) + P('M291,22V110M252,44H330') + ''.join(P(f'M260,{58+j*16}h22M299,{58+j*16}h22', 2) for j in range(3))
    for x, s, t in ((58, 'list', 'kinds, facts'), (175, 'chain', 'a process, a story'), (291, 'two columns', 'this against that')): b += T(x, 134, s, 'middle', 12.5, True) + T(x, 150, t, 'middle', 11)
    return svg(350, 160, 'Three shapes for notes: an indented list, a chain of boxes with arrows, and a table with two columns', b)


def cornell():
    b = R(20, 12, 310, 206, 'open', 4) + P('M126,12V168M20,168H330')
    for y, s in ((40, 'what is it?'), (72, 'why there?'), (104, 'why closed?'), (136, 'and now?')): b += T(30, y, s)
    for y, s in ((40, 'well w/ stairs to water'), (72, 'dry land, water far down'), (104, 'guinea worm; taps came'), (136, 'some cleaned, in use')): b += T(138, y, s)
    b += R(28, 176, 294, 34, 'gold', 3, 0) + T(38, 198, 'Easy to reach is not enough: safe, too.')
    return svg(350, 230, 'A notes page in three parts: questions in a narrow left strip, short notes on the right, one summing-up line at the foot', b)


def c_short():
    b = ''
    for i, (a, c, d) in enumerate((('FIRST LETTERS', 'WHS', 'World Heritage Site'), ('THE FRONT', 'Guj.', 'Gujarat'), ('THE BONES', 'ppl', 'people'), ('A SIGN', '→', 'led to'))):
        y = 10 + i*36; b += R(8, y, 224, 30, 'plain', 4, 1) + T(18, y+20, c, z=15, b=True) + T(74, y+13, a, z=9.5, o=.8) + T(74, y+25, d, z=11.5)
    return svg(240, 158, 'Four ways to shorten a word: first letters, the front of the word, its consonants, or a sign', b)
def c_name():
    b = ''
    for i, (a, c) in enumerate((('people stood', 'standing'), ('disease spread', 'spread'), ('wells were closed', 'closure'))):
        y = 34 + i*36; b += T(12, y, a, z=12.5) + P(f'M124,{y-4}h20m-6,-4l6,4l-6,4') + R(154, y-16, 78, 23, 'gold', 3, 1) + T(193, y, c, 'middle', 13, True)
    return svg(240, 124, 'Three verbs turned into nouns: stood into standing, spread as a noun, were closed into closure', b)
def c_two():
    b = R(8, 10, 106, 120, 'plain', 4) + R(126, 10, 106, 120, 'plain', 4) + T(61, 30, 'NOTES', 'middle', 12.5, True) + T(179, 30, 'SUMMARY', 'middle', 12.5, True)
    for i, (ind, w) in enumerate(((0, 40), (12, 56), (12, 44), (0, 34), (12, 60), (12, 40))): b += P(f'M{20+ind},{46+i*13}h{w}', 3.4 if not ind else 1.8)
    for i, w in enumerate((82, 82, 82, 82, 50)): b += P(f'M138,{48+i*14}h{w}', 1.8)
    return svg(240, 140, 'Notes as an indented list of short strokes; a summary as one block of full lines', b)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, s in {'eight': eight(), 'sizes': sizes()[0], 'tree': tree(), 'page': page()[0], 'squeeze': squeeze([84, 59, wc(FINAL)]), 'shapes': shapes(), 'cornell': cornell(), 'c-short': c_short(), 'c-name': c_name(), 'c-two': c_two()}.items(): open(f'{out}/{n}.svg', 'w').write(s)
    print('passage words', sum(wc(p) for p in PASSAGE), sizes()[1:], 'page', page()[1:])
