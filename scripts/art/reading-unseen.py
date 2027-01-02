"""Drawings and the carried passage for Class 11 English Core, reading-unseen (CLAUDE.md §4c).
python3 scripts/art/reading-unseen.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the words on the page that hold the answer. If PASSAGE changes, change notes.md and question 13 too: the shelves figure draws its words."""
import importlib.util, os, re, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box, dot = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box, gg.dot

TITLE = 'The Eye That Jumps'
PASSAGE = [
 "Watch a friend who is reading. From across the room her eyes seem to glide along the line like a boat on a still lake. Come closer, and the lake turns rough. The eyes leap, stop dead, and leap again. Now and then they steal backwards, as if they had dropped something. They were never gliding at all.",
 "One of the first people to study this did not see it. He heard it. In 1879 Ewald Hering, a German scientist, rested a small tube against his eyelid and listened while he read. The muscles of the eye gave out dull little claps. We now know that the eye jumps seven to nine letters at a time and rests for about a quarter of a second between jumps. {Nearly everything we read comes in during the rests.} While the eye is in the air, the brain quietly dims the picture, and we never notice the gap.",
 "It follows that we read less than we believe. Only a few letters at the centre of our gaze are sharp. The rest is a hint, and the brain completes it with a guess. Short words are often skipped altogether. This is no fault. A guess is quick, and it is usually right. But it explains why a writer can go through her own page five times and still not find the missing word. [She sees what she meant, not what is there.]",
 "Nor do our eyes wander without a plan. In a book of 1965 a scientist in Moscow, Alfred Yarbus, described what happened when a viewer looked at a painting of a family in a room. Asked how rich the family was, the viewer looked at the furniture and the clothes. Asked how old the people were, the viewer looked at the faces. The painting had not changed. The question had.",
 "So the eye is not a window through which a page pours in. It is more like a torch in a dark storeroom. It lights one shelf at a time, and it finds what its holder has come to look for. Somebody who opens a book without a question still has a torch in hand, but nowhere to point it.",
]
PLAIN = [re.sub(r'[{}\[\]]', '', p) for p in PASSAGE]
def wc(s): return len([w for w in s.split() if re.search(r'\w', w)])


def arcs(x, y, n, w, h=16): return ''.join(f'M{x+i*w:g},{y}q{w/2:g},{-h} {w:g},0' for i in range(n))
def glide():
    s = 'Only a few letters are sharp at a time'
    b = T(20, 20, 'what you feel', b=True) + P('M20,50H326m-8,-5l8,5l-8,5', 2.2) + T(20, 72, s, z=16)
    b += T(20, 112, 'what happens', b=True) + f'<path d="{arcs(36, 146, 4, 62, 30)}" class="u" stroke-width="2.2"/>'
    for i in range(5): b += f'<circle cx="{36+i*62}" cy="146" r="5" class="uf" fill="currentColor" stroke-width="1.2"/>'
    return svg(350, 184, 'Above a line of print, a straight arrow: what you feel. Below, the same line with five resting points joined by four jumps: what happens', b + T(20, 172, s, z=16))


def words(x0, y0, width, mark, lh=7.2, gap=7, k=2.05):
    """every word of the passage as a small bar; the marked sentence is gold"""
    b = ''; y = y0; boxes = []
    for p in PASSAGE:
        x = x0; on = False; top = y
        for w in p.split():
            if w.startswith(mark[0]): on = True
            L = len(re.sub(r'[{}\[\]]', '', w))*k
            if x + L > x0 + width: x = x0; y += lh
            b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{L:.1f}" height="4.4" rx="1.5" stroke="none" ' + (f'fill="{GOLD}"' if on else 'fill="currentColor" fill-opacity="0.24"') + '/>'
            x += L + 2.6
            if w.endswith(mark[1]): on = False
        y += lh + gap; boxes.append((top, y))
    return b, y, boxes
def shelves():
    b = ''; h = 0
    for x, q, m in ((14, ('When does the', 'page come in?'), '{}'), (184, ('Why is the slip', 'not found?'), '[]')):
        b += T(x+76, 18, q[0], 'middle', 13, True) + T(x+76, 34, q[1], 'middle', 13, True)
        g, y, _ = words(x+6, 54, 140, m); h = max(h, y); b += g
    for x in (14, 184): b += R(x, 44, 152, h-44+2, 'open', 3, 1.3)
    return svg(350, round(h+12), 'The same passage drawn twice, every word a small bar. One question lights a sentence in paragraph 2, the other a sentence in paragraph 3', b)


def lines(x, y, w, n, gold=(), lh=11, part=None):
    b = ''
    for i in range(n):
        L = w if (i+1) % 4 else w*.62
        g = i in gold
        b += f'<rect x="{x}" y="{y+i*lh:g}" width="{L:g}" height="5" rx="2" stroke="none" ' + (f'fill="{GOLD}"' if g else 'fill="currentColor" fill-opacity="0.22"') + '/>'
    return b
def far():
    b = ''; pos = [(14, 12, (2,), 'on the line'), (184, 12, (4, 5), 'between two lines'), (14, 176, (1, 6, 9), 'across paragraphs'), (184, 176, tuple(range(12)), 'the whole page')]
    for x, y, g, s in pos: b += R(x, y, 152, 130, 'open', 3, 1.3) + lines(x+14, y+12, 110, 10 if 0 else 10, g, 11.4) + T(x+76, y+147, s, 'middle', 13, True)
    return svg(350, 336, 'Four small pages. The gold lines hold the answer: one line, two lines side by side, three lines far apart, and every line', b)


def onestep():
    def stone(x, w, kind): return f'<path d="M{x},92c4,-16 {w-4},-16 {w},0c-2,12 {-w+4},12 {-w},0z" ' + {'u': 'class="uf" fill="currentColor" fill-opacity="0.35"', 'dash': 'fill="none" stroke-dasharray="4 3"'}[kind] + ' stroke-width="1.4"/>'
    b = P('M10,110q20,-7 40,0t40,0t40,0t40,0t40,0t40,0t40,0t40,0', 1, ' stroke-opacity="0.4"')
    b += f'<path d="M8,124V74H96C104,82 106,98 104,124z" fill="{GOLD}" fill-opacity="0.5" stroke-width="1.4"/>' + T(52, 104, 'the line', 'middle', 13, True)
    b += '<g data-step="1">' + T(16, 30, 'She does not find', z=12) + T(16, 46, 'the missing word', z=12) + T(16, 62, 'in her own page.', z=12) + '</g>'
    b += '<g data-step="2">' + stone(138, 62, 'u') + P('M108,70Q136,40 166,72m-11,-3l11,3l3,-11', 1.8) + T(168, 142, 'one step', 'middle', 13, True) + T(168, 160, 'a friend should', 'middle', 12) + T(168, 176, 'check her page', 'middle', 12) + '</g>'
    b += '<g data-step="3">' + stone(262, 62, 'dash') + P('M176,68Q232,20 288,72m-11,-4l11,4l4,-11', 1.6, ' stroke-dasharray="4 4"') + T(292, 142, 'too far', 'middle', 13, True) + T(292, 160, 'writers are', 'middle', 12) + T(292, 176, 'careless people', 'middle', 12) + '</g>'
    return svg(350, 188, 'A gold bank is the line of the passage. One stone stands one step away, a second stone stands too far away', b)


def four():
    def cell(x, y, name, draw): return R(x, y, 152, 92, 'open', 3, 1) + draw(x+76, y+46) + T(x+76, y+110, name, 'middle', 13, True)
    g = lambda cx, cy: f'<circle cx="{cx}" cy="{cy}" r="20" fill="{GOLD}" fill-opacity="0.6" stroke="none"/>'
    o = 'class="u" stroke-width="2.4"'
    arrow = lambda cx, cy, d: f'<path d="M{cx-10*d},{cy}h{20*d}m{-7*d},-6l{7*d},6l{-7*d},6" stroke-width="2"/>'
    b = cell(14, 10, 'too wide', lambda x, y: g(x, y) + f'<circle cx="{x}" cy="{y}" r="40" {o}/>')
    b += cell(184, 10, 'too narrow', lambda x, y: g(x, y) + f'<circle cx="{x+6}" cy="{y-5}" r="8" {o}/>')
    b += cell(14, 142, 'turned round', lambda x, y: g(x, y-0) + arrow(x, y-7, 1) + f'<path d="M{x+30},{y-24}a36,36 0 1 1 -60,0" {o}/>' + arrow(x, y+8, -1))
    b += cell(184, 142, 'from elsewhere', lambda x, y: g(x-30, y) + f'<circle cx="{x+38}" cy="{y}" r="22" {o}/>')
    return svg(350, 264, 'Gold disc: what the line says. Blue ring: what the option says. The ring is too wide, too narrow, turned round, or lies somewhere else', b)
def fits():
    return svg(240, 130, 'A blue ring that fits exactly round a gold disc', f'<circle cx="120" cy="58" r="36" fill="{GOLD}" fill-opacity="0.6" stroke="none"/><circle cx="120" cy="58" r="39" class="u" stroke-width="3"/>' + T(120, 120, 'the right option: no more, no less', 'middle', 12))


def steal():
    b = T(18, 24, 'Now and then they', z=14) + R(142, 6, 62, 26, 'gap') + T(173, 24, '?', 'middle', 14, True) + T(212, 24, 'backwards.', z=14)
    for x, w, s, ok, r in ((14, 92, 'rob', 0, 'nothing is taken'), (122, 106, 'creep', 1, 'quiet, unnoticed'), (244, 92, 'run', 0, 'not quiet')):
        b += box(x, 70, w, s, 'gold' if ok else 'plain', 13, bool(ok)) + T(x+w/2, 114, r, 'middle', 11.5)
        if ok: b += P('M175,66V38m-6,7l6,-7l6,7', 1.8)
    return svg(350, 126, 'The sentence Now and then they blank backwards, with three words tried in the gap: rob, creep and run. Creep fits', b)


def point():
    b = T(14, 62, 'Short words are often skipped.', z=14, b=True) + f'<rect x="12" y="68" width="226" height="6" rx="3" stroke="none" fill="{GOLD}"/>'
    b += T(14, 118, 'This is no fault.', z=14, b=True) + P('M30,102C30,92 40,88 60,80m-10,0l10,0l-5,9', 1.8)
    b += T(14, 174, 'A guess is quick, and it is usually right.', z=14) + f'<rect x="12" y="180" width="54" height="6" rx="3" stroke="none" fill="{GOLD}"/>'
    b += P('M168,159C150,132 70,130 42,156m1,-11l-1,11l11,-2', 1.8)
    b += T(14, 30, 'Follow the arrow back.', z=12)
    return svg(350, 198, 'An arrow runs from the word This back to the whole sentence Short words are often skipped. Another runs from it back to A guess', b)


TONES = [(70, 50, 'furious'), (276, 50, 'delighted'), (86, 106, 'critical'), (270, 106, 'admiring'), (172, 78, 'amused'), (96, 164, 'sceptical'), (262, 164, 'hopeful'), (174, 136, 'curious'), (174, 214, 'matter-of-fact')]
def tone():
    b = P('M28,232V30m-5,8l5,-8l5,8', 1.4) + P('M28,232H330m-8,-5l8,5l-8,5', 1.4) + T(34, 24, 'strong feeling', z=12, b=True) + T(34, 250, 'against', z=12, b=True) + T(326, 250, 'for', 'end', 12, True) + T(179, 250, 'neither', 'middle', 12)
    for x, y, s in TONES: w = len(s)*7+16; b += R(x-w/2, y-13, w, 24, 'gold' if s == 'curious' else 'plain', 12, 1) + T(x, y+4, s, 'middle', 12.5)
    return svg(350, 260, 'Nine words for tone on a map: across, from against to for; up, from cool to strong feeling. Curious is gold', b)


def clock():
    seg = [(3, 'look', 'plain'), (2, 'ask', 'u'), (4, 'read', 'plain'), (10, 'answer', 'gold'), (3, 'check', 'u')]; k = 14; x = 20; b = ''
    for m, s, c in seg: b += R(x, 26, m*k, 34, c, 0) + T(x+m*k/2, 48, str(m), 'middle', 14, True) + T(x+m*k/2, 78, s, 'middle', 12); x += m*k
    return svg(350, 92, 'Twenty-two minutes as a bar: look 3, ask 2, read 4, answer 10, check 3', b + T(20, 16, 'minutes', z=12))


# card drawings
def c_torch():
    b = f'<path d="M92,70L214,22V118z" fill="{GOLD}" fill-opacity="0.45" stroke="none"/>' + R(34, 58, 46, 24, 'u', 4, 1.6) + P('M80,58L94,50V90L80,82z', 1.6) + lines(150, 34, 60, 8, (3, 4), 11)
    return svg(240, 140, 'A torch lights two lines of a page', b)
def c_three():
    b = ''
    for i, s in enumerate(('find it', 'fence it', 'flip it')):
        x = 14 + i*76; b += R(x, 20, 62, 70, 'open', 3, 1.2) + T(x+31, 112, s, 'middle', 13, True)
        b += lines(x+9, 32, 44, 5, (2,), 11) if i < 2 else T(x+31, 50, 'my', 'middle', 13) + T(x+31, 68, 'words', 'middle', 13)
        if i == 1: b += P(f'M{x+5},50v12M{x+57},50v12', 2.6, ' class="u"')
    return svg(240, 124, 'Three small pages: the gold line is found, fenced with two strokes, and turned into my words', b)
def c_rooms():
    b = ''
    for i, s in enumerate(('leaps', 'heard, 1879', 'guesses', 'the question', 'torch')): b += R(20, 8+i*25, 92, 19, 'plain', 2, 1) + lines(28, 15.5+i*25, 72, 1) + T(122, 22+i*25, s, z=13, b=True)
    return svg(240, 138, 'Five paragraphs with one or two words written beside each', b)
def c_picture():
    b = P('M20,52q12,-8 24,0t24,0t24,0', 1.4) + P('M34,46h44l-8,12h-28z', 1.5) + P('M56,46V16l20,26H56', 1.5) + T(120, 42, '→', 'middle', 22) + T(182, 34, 'smooth,', 'middle', 13) + T(182, 52, 'silent, easy', 'middle', 13) + T(120, 92, 'Which quality crosses over?', 'middle', 13, True)
    return svg(240, 106, 'A boat on still water, an arrow, and the words smooth, silent, easy', b)


ALL = {'ru-glide': glide, 'ru-shelves': shelves, 'ru-far': far, 'ru-step': onestep, 'ru-four': four, 'ru-steal': steal, 'ru-point': point, 'ru-tone': tone, 'ru-clock': clock,
 'c-fits': fits, 'c-torch': c_torch, 'c-three': c_three, 'c-rooms': c_rooms, 'c-picture': c_picture}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in ALL.items(): open(f'{out}/{n}.svg', 'w').write(f())
    print([wc(p) for p in PLAIN], sum(map(wc, PLAIN)))
