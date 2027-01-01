"""Drawings for Class 11 English Core, poem-03 The Voice of the Rain (CLAUDE.md §4c).
python3 scripts/art/voice-of-rain.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what is given back (new life on the land, the water's way home, the love that returns)."""
import importlib, math, os, random, sys
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg = H.GOLD, H.LINE, H.svg
INK = '#33312c'
U = 'class="uf" fill="currentColor"'


def text(x, y, s, size=12, a='middle', w=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{w}>{s}</text>'


def blob(pts, n=6):
    return rel(H.loop(pts, n))


def path(pts, w=1.4, col=None, dash='', n=8):
    c = catmull(pts, n); d = 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in c)
    st = f'stroke="{col}"' if col else 'stroke="currentColor"'
    return f'<path d="{d}" fill="none" {st} stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def tip(a, b, r=9, col=None):
    u = math.atan2(b[1] - a[1], b[0] - a[0])
    p = [b] + [(b[0] - r * math.cos(u + v), b[1] - r * math.sin(u + v)) for v in (.48, -.48)]
    return f'<path d="{rel(p)}"' + (f' fill="{col}"' if col else '') + '/>'


def arrow(pts, w=1.4, col=None, dash='', r=9):
    c = catmull(pts, 8); return path(pts, w, col, dash) + tip(c[-4], c[-1], r, col)


def drop(x, y, r, col=None, o=1):
    a = f'fill="{col}"' if col else f'{U} fill-opacity="{o}"'
    return f'<path d="M{f(x)} {f(y-1.9*r)}C{f(x+.5*r)} {f(y-.9*r)} {f(x+r)} {f(y-.4*r)} {f(x+r)} {f(y+.1*r)}A{f(r)} {f(r)} 0 0 1 {f(x-r)} {f(y+.1*r)}C{f(x-r)} {f(y-.4*r)} {f(x-.5*r)} {f(y-.9*r)} {f(x)} {f(y-1.9*r)}Z" {a}/>'


def sprout(x, y, k=1, col=GOLD):
    s = f'<path d="M{f(x)} {f(y)}q{f(-1*k)} {f(-9*k)} 0 {f(-16*k)}" fill="none" stroke="{col}" stroke-width="{f(2.2*k)}" stroke-linecap="round"/>'
    for sg in (-1, 1): s += f'<path d="M{f(x)} {f(y-15*k)}q{f(sg*3*k)} {f(-11*k)} {f(sg*13*k)} {f(-10*k)}q{f(-sg*2*k)} {f(9*k)} {f(-sg*13*k)} {f(10*k)}z" fill="{col}"/>'
    return s


CLOUD = [(118, 62), (112, 46), (128, 34), (146, 36), (158, 20), (184, 16), (204, 28), (224, 24), (244, 38), (252, 54), (238, 66), (206, 68), (160, 68)]


def rain(r, x0, x1, y0, y1, n, slant=-10, w=1.1):
    s = ''
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n; a = r.uniform(y0, y1 - 26); l = r.uniform(12, 24)
        s += f'M{f(x+slant*(a-y0)/(y1-y0))} {f(a)}l{f(slant*l/(y1-y0))} {f(l)}'
    return f'<path d="{s}" {LINE} stroke-width="{w}"/>'


def cycle():
    """the journey in one frame: sea, rising vapour, cloud, rain on dry land, sprouts, the river home"""
    r = random.Random(5); s = ''
    s += f'<path d="M6 196C40 190 90 192 128 197L134 236H6Z" {U} fill-opacity=".2"/>'
    for y in (199, 210, 221):
        s += brush([(8 + (y - 199), y), (40, y - 3), (70, y + 1), (100, y - 2), (130, y + 1)], w=1.8, wob=.6)
    s += brush([(126, 198), (150, 188), (186, 184), (224, 176), (262, 158), (296, 150), (338, 146)], w=2.4, start=.05, end=.2)
    d = ''
    for _ in range(44):
        x = r.uniform(172, 334); top = 186 - max(0, x - 190) * .27; y = r.uniform(top + 8, 232); d += f'M{f(x)} {f(y)}h{f(r.uniform(2,6))}'
    s += f'<path d="{d}" {LINE} stroke-width="1" stroke-opacity=".55"/>'
    for a, top, e in ((36, 84, 10), (62, 66, 14), (88, 78, 8)):           # vapour: dotted, because it cannot be seen
        s += path([(a, 188), (a - 7, 160), (a + 6, 132), (a + e, top + 22)], 1.6, None, '1 6') + tip((a + e - 1, top + 30), (a + e + 4, top + 12), 8)
    s += path([(322, 140), (328, 116), (316, 92), (300, 70)], 1.6, None, '1 6') + tip((306, 78), (294, 62), 8)
    s += f'<path d="{blob(CLOUD)}" {U} fill-opacity=".28"/>' + brush(H.loop(CLOUD, 4), w=1.8, wob=.8, smooth=False)
    s += path([(70, 62), (84, 50), (98, 46)], 1.2, None, '1 6')
    s += rain(r, 176, 250, 76, 166, 26)
    for x, y, k in ((196, 183, .9), (222, 177, 1.05), (250, 164, .95), (276, 155, 1.05), (304, 149, .85)): s += sprout(x, y, k)
    s += arrow([(262, 186), (232, 202), (196, 204), (164, 214), (122, 212)], 4.5, GOLD, '', 13)
    return svg(344, 240, 'The journey of the rain. Dotted arrows rise from the sea and from the land to a loose cloud; slanting rain falls from the cloud on dry land where gold seedlings stand; a gold river runs from the land back to the sea', s)


def seed():
    """one seed, four moments"""
    r = random.Random(8); out = []
    for i in range(4):
        x = 43 + i * 86; s = (f'<path d="M{x-43} 12V112" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' if i else '')
        s += brush([(x - 36, 62), (x - 10, 60), (x + 14, 62), (x + 36, 60)], w=1.9, wob=.5)
        d = ''
        for _ in range(16):
            a, b = r.uniform(x - 34, x + 28), r.uniform(70, 110)
            if abs(a - x) > 11 or b > 102 or b < 72: d += f'M{f(a)} {f(b)}h{f(r.uniform(2, 5))}'
        s += f'<path d="{d}" {LINE} stroke-width="1" stroke-opacity=".5"/>'
        if i == 0: s += f'<path d="M{x-22} 62l3 9-4 8M{x+20} 61l-3 8 4 7" {LINE} stroke-width="1.2"/>'
        else: s += ''.join(drop(x + a, b, 3.1, None, .7) for a, b in ((-24, 24), (22, 32), (-15, 46), (28, 50)) if not (i == 3 and abs(a) < 20))
        if i == 1: s += ''.join(drop(x + a, b, 2.4, None, .7) for a, b in ((-10, 75), (11, 78), (-12, 92)))
        k = (1, 1.18, 1.18, 1)[i]
        s += f'<path d="{blob([(x-8*k, 86), (x-3*k, 80), (x+5*k, 81), (x+8*k, 87), (x+2*k, 92), (x-5*k, 91)], 5)}"/>'
        if i >= 2: s += path([(x + 2, 91), (x + 4, 100), (x + 1, 109)], 2) + path([(x + 4, 101), (x + 10, 106)], 1.2)
        if i == 2: s += path([(x - 2, 81), (x - 4, 74), (x, 69)], 2.4, GOLD)
        if i == 3: s += path([(x - 2, 81), (x - 3, 70), (x, 60)], 2.4, GOLD) + sprout(x, 61, 1.5)
        s += text(x, 130, ('dust', 'rain', 'waking', 'born')[i], 13) + text(x, 146, ('latent, unborn', 'water gets in', 'root first', 'life again')[i], 11.5)
        out.append(s)
    return svg(344, 154, 'One seed in four stages: asleep in dry cracked soil; rain reaches it; a root and a bent shoot come out; a gold seedling stands above the soil',
               ''.join(f'<g data-step="{i+1}">{s}</g>' for i, s in enumerate(out)))


LINES = ["And who art thou? said I to the soft-falling shower,", "Which, strange to tell, gave me an answer, as here translated:", "I am the Poem of Earth, said the voice of the rain,",
         "Eternal I rise impalpable out of the land and the bottomless sea,", "Upward to heaven, whence, vaguely form’d, altogether changed, and yet the same,", "I descend to lave the droughts, atomies, dust-layers of the globe,",
         "And all that in them without me were seeds only, latent, unborn;", "And forever, by day and night, I give back life to my own origin, and make pure and beautify it;",
         "(For song, issuing from its birth-place, after fulfilment, wandering", "Reck’d or unreck’d, duly with love returns.)"]


def voices():
    s = ''; m = max(map(len, LINES)); w = lambda t: 182 * len(t) / m
    for i, t in enumerate(LINES):
        y = 18 + i * 19 + (8 if i > 1 else 0) + (8 if i > 7 else 0)
        col = f'fill="{GOLD}"' if i > 7 else (f'{U} fill-opacity=".62"' if i > 1 else f'{U} fill-opacity=".24"')
        s += text(14, y + 10.5, i + 1, 12) + f'<rect x="34" y="{y}" width="{f(w(t))}" height="13" rx="3" {col}/>'
    for a, b, p, q in ((18, 50, 'the poet', 'asks'), (64, 172, 'the rain', 'answers'), (186, 218, 'the poet', 'adds')):
        s += f'<path d="M228 {a}h6V{b}h-6" {LINE} stroke-width="1.2"/>' + text(244, (a + b) / 2 - 2, p, 13, 'start') + text(244, (a + b) / 2 + 14, q, 13, 'start')
    s += f'<path d="M32 184Q25 202 32 220M{f(38+w(LINES[8]))} 184Q{f(45+w(LINES[8]))} 202 {f(38+w(LINES[8]))} 220" {LINE} stroke-width="2"/>'
    return svg(320, 228, 'The ten lines as bars of their true length. Lines one and two: the poet asks. Lines three to eight: the rain answers. Lines nine and ten, gold and inside brackets: the poet adds', s)


def twins():
    s = f'<path d="M172 14V196" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>'
    for x, t, a, b, c in ((86, 'RAIN', 'land and sea', 'sky, then dry ground', 'life, purity, beauty'), (258, 'SONG', 'the singer’s heart', 'out among listeners', 'love')):
        s += text(x, 24, t, 15) + text(x, 46, b, 12) + text(x, 176, a, 12.5) + text(x, 194, 'birth-place', 11.5)
        pt = lambda d: (x + 46 * math.cos(math.radians(d)), 108 + 48 * math.sin(math.radians(d)))
        s += arrow([pt(d) for d in range(112, 249, 17)], 2.2) + arrow([pt(d) for d in range(-68, 62, 16)], 4, GOLD, '', 12)
        s += text(x, 136, c if x > 172 else '', 12)
    s += drop(86, 110, 15, None, .5)
    s += f'<ellipse cx="250" cy="116" rx="9" ry="6.5" transform="rotate(-20 250 116)" {U} fill-opacity=".7"/>' + brush([(258, 113), (258, 84)], w=2.4, wob=0, start=.02, end=.02) + brush([(258, 84), (268, 91), (270, 102)], w=3.2, wob=0, start=.02, end=.6)
    s = s.replace(text(258, 136, 'love', 12), '').replace(text(86, 136, '', 12), '')
    return svg(344, 202, 'Two circles side by side. Left, rain: from land and sea up to the sky, then a gold arrow back. Right, song: from the singer’s heart out among listeners, then a gold arrow back', s)


def same():
    """six molecules in the sea, in vapour, in a raindrop: changed and yet the same"""
    s = f'<path d="M14 62C34 56 54 66 78 60V98H14Z" {U} fill-opacity=".22"/>' + brush([(12, 62), (34, 57), (56, 64), (80, 60)], w=2, wob=.3)
    s += drop(200, 66, 27, None, .22)
    P = ([(26, 75), (41, 72), (57, 77), (31, 90), (48, 90), (66, 89)], [(96, 30), (128, 22), (112, 52), (142, 48), (98, 82), (136, 86)], [(200, 40), (190, 58), (209, 59), (184, 75), (201, 77), (216, 74)])
    for g in P: s += ''.join(f'<circle cx="{a}" cy="{b}" r="4.6"/>' for a, b in g)
    for a in (66, 153): s += f'<path d="M{a} 112h12" {LINE} stroke-width="1.4"/>' + tip((a + 8, 112), (a + 16, 112), 7)
    for x, t, q in ((46, 'sea', 'liquid'), (120, 'vapour', 'spread, unseen'), (200, 'drop', 'liquid again')): s += text(x, 116, t, 13) + text(x, 132, q, 11.5)
    return svg(240, 138, 'Six dots close together in the sea, the same six dots spread far apart as vapour, and the same six dots in a raindrop', s)


def rows(items, x2, label, h, big=13.5, x1=42):
    s = ''
    for i, (k, a, b) in enumerate(items):
        y = 24 + i * 24
        s += f'<rect x="12" y="{y-16}" width="22" height="20" rx="5" fill="{GOLD}"/><g color="{INK}">' + text(23, y, k, 14.5, w=' fill="currentColor"') + '</g>' + text(x1, y, a, big, 'start') + text(x2, y, b, 12, 'start')
    return svg(240, h, label, s)


def rise():
    return rows((('R', 'Rises', 'unseen, from land and sea'), ('I', 'Is', 'changed, yet the same'), ('S', 'Sinks', 'to lave the droughts'), ('E', 'Earth', 'gets its life back')), 88, 'R I S E: rises, is changed, sinks, earth gets life back', 108)


def prima():
    return rows((('P', 'Personification', 'rain speaks'), ('R', 'Repetition', 'And … and …'), ('I', 'Inversion', 'Eternal I rise'), ('M', 'Metaphor', 'Poem of Earth'), ('A', 'Antithesis', 'changed, same')), 146, 'P R I M A: personification, repetition, inversion, metaphor, antithesis, each with an example', 132, 12.5)


def opposites():
    s = ''
    for i, (a, b) in enumerate((('rise', 'descend'), ('land', 'sea'), ('day', 'night'), ('changed', 'the same'), ('issuing', 'returns'), ('reck’d', 'unreck’d'))):
        y = 20 + i * 21
        s += text(94, y, a, 13.5, 'end') + text(146, y, b, 13.5, 'start') + f'<path d="M104 {y-4.5}H136" {LINE} stroke-width="1.4"/>' + tip((126, y - 4.5), (139, y - 4.5), 7) + tip((114, y - 4.5), (101, y - 4.5), 7)
    return svg(240, 134, 'Six pairs of opposites joined by double arrows: rise and descend, land and sea, day and night, changed and the same, issuing and returns, heeded and unheeded', s)


def brackets():
    s = f'<path d="M38 14Q16 52 38 90M202 14Q224 52 202 90" {LINE} stroke-width="4"/>' + text(120, 36, 'song leaves', 13.5) + text(120, 58, 'song wanders', 13.5)
    s += f'<rect x="62" y="68" width="116" height="22" rx="6" fill="{GOLD}"/><g color="{INK}">' + text(120, 84, 'song returns', 13.5, w=' fill="currentColor"') + '</g>'
    return svg(240, 118, 'Large brackets around three short lines: song leaves, song wanders, song returns', s + text(120, 112, 'the rain has stopped speaking', 12))


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(cycle=cycle(), seed=seed(), voices=voices(), twins=twins(), same=same(), rise=rise(), prima=prima(), opposites=opposites(), brackets=brackets()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
