"""Drawings for Class 11 English Core, poem-01 A Photograph (CLAUDE.md §4c).
python3 scripts/art/a-photograph.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the mother (her dress, her voice, her outline when she is gone)."""
import importlib, math, os, random, re, sys
from shapely.geometry import box
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg, hat = H.GOLD, H.LINE, H.svg, H.hat
R = random.Random(5)
INK = '#33312c'


def at(x, y, k=1, flip=1):
    return lambda pts: [(x + flip * k * a, y + k * b) for a, b in pts]


def text(x, y, s, size=12, a='middle'):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}">{s}</text>'


def smile(cx, cy, r, w, a=150, b=30):
    """a mouth: an arc of a circle, angles in degrees, drawn with the brush"""
    q = [math.radians(a + (b - a) * i / 8) for i in range(9)]
    return brush([(cx + r * math.cos(u), cy + r * math.sin(u)) for u in q], w=w, start=.2, end=.2, wob=0, smooth=False)


def shape(pts, o=.2, gold=False, w=1.1, n=5, paper=False):
    d = rel(H.loop(pts, n)) if n else rel(pts)
    s = f'<path d="{d}" fill="#fff"/>' if paper else ''
    s += f'<path d="{d}" fill="{GOLD}"/>' if gold else f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
    return s + f'<path d="{d}" {LINE} stroke-width="{w}"/>'


# ---------- a girl from the front, feet at (0, 0), about 100 tall; wind from the left ----------
def girl(x, y, k=1, gold=False, o=.25, face=True):
    t = at(x, y, k)
    s = ''
    for a in (-5, 5):
        s += brush(t([(a, -36), (a * 1.05, -18), (a * 1.1, 1)]), w=4.2 * k, start=.02, end=.05, wob=0)
    dress = [(-7, -76), (7, -76), (10, -66), (10, -54), (17, -34), (6, -31), (-4, -33), (-16, -31), (-10, -54), (-10, -66)]
    s += shape(t(dress), o, gold, 1.1, 4, True)
    for p in ([(-3, -54), (-6, -35)], [(4, -54), (7, -34)], [(0, -52), (1, -33)]):
        s += brush(t(p), w=.9 * k, wob=0)
    s += f'<path d="{rel(t([(-7,-76),(0,-64),(7,-76)]), False)}" {LINE} stroke-width="1"/>' + brush(t([(-10, -54), (0, -52), (10, -54)]), w=1.6 * k, wob=0)
    hx, hy = t([(0, -87)])[0]
    s += f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(9*k)}" fill="#fff"/><circle cx="{f(hx)}" cy="{f(hy)}" r="{f(9*k)}" {LINE} stroke-width="1"/>'
    if face:
        for a in (-3.4, 3.4):
            px, py = t([(a, -88)])[0]; s += f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(max(.8, 1.1*k))}"/>'
        s += smile(hx, hy - .5 * k, 5 * k, 1.1 * k)
    for p in ([(-9, -90), (-4, -98), (6, -97), (16, -92), (25, -93)], [(-8, -92), (0, -97), (9, -93), (18, -87), (26, -88)], [(-9, -86), (-7, -94), (3, -93), (10, -89)],
              [(7, -94), (11, -86), (17, -80), (24, -80)], [(-4, -97), (5, -100), (15, -97), (23, -99)], [(-6, -94), (-1, -91), (6, -90), (13, -84)]):
        s += brush(t(p), w=1.9 * k, start=.15, end=.5, wob=.2)
    return s


def arm(p, q, r, w):
    return brush([p, q, r], w=w, start=.05, end=.1, wob=0)


def trio(x, y, k, gap=44, face=True):
    """the mother in the middle, a cousin on each side, hands joined"""
    b, c = k, k * .84
    s = ''
    for d in (-1, 1):
        mx = x + d * gap * k * .52
        s += arm((x + d * 8 * b, y - 73 * b), (x + d * 15 * b, y - 58 * b), (mx, y - 47 * b), 3.2 * k)
        s += arm((x + d * (gap * k - 8 * c), y - 73 * c), (x + d * (gap * k - 14 * c), y - 60 * c), (mx, y - 47 * b), 2.9 * k)
    return s + girl(x - gap * k, y + 1, c, face=face) + girl(x + gap * k, y + 1, c, face=face) + girl(x, y, b, True, face=face)


def waves(x0, x1, y0, y1, n, w=.8, seed=2):
    r = random.Random(seed); s = ''
    for i in range(n):
        y = y0 + (y1 - y0) * (i / max(1, n - 1)) ** 1.25
        x = x0 + r.uniform(0, 14)
        while x < x1 - 8:
            L = r.uniform(22, 54); e = min(x1, x + L)
            s += brush([(x, y), (x + (e - x) * .3, y - 1.5), (x + (e - x) * .65, y + 1), (e, y - .5)], w=w * (1 + .7 * i / n), wob=.2, n=3)
            x = e + r.uniform(8, 26)
    return s


# ---------- the cardboard ----------
def photo():
    s = f'<path d="M22 12H318V216H22Z" class="uf" fill="currentColor" fill-opacity=".16"/><path d="M22 12H318V216H22ZM318 18l5 3V221H30l-4 -5" {LINE} stroke-width="1.3"/>'
    s += f'<path d="M38 26H302V192H38Z" fill="#fff"/><path d="M38 26H302V192H38Z" {LINE} stroke-width="1.1"/>'
    g = brush([(39, 78), (120, 77), (210, 78.5), (301, 77.5)], w=1.2, start=.02, end=.02, wob=0)
    g += waves(42, 299, 86, 154, 8, .8)
    for a, b in ((74, 58), (88, 50), (252, 46), (268, 54)):
        g += brush([(a - 7, b - 3), (a - 2, b - 4), (a, b), (a + 3, b - 4), (a + 8, b - 3)], w=1, wob=0)
    g += trio(166, 166, 1.16, 47)
    for x in (112, 120, 161, 172, 214, 226):
        g += brush([(x - 11, 168), (x, 171), (x + 11, 168)], w=1.1, wob=.1)
    g += waves(44, 298, 176, 187, 2, 1, 8)
    return svg(344, 226, 'A photograph mounted on thick cardboard: three girls stand hand in hand in the sea, the tallest in the middle in gold, hair blown across by the wind', s + f'<g color="{INK}">{g}</g>' + text(170, 209, 'the cardboard', 12))


def card(x, y, k=1, tilt=0):
    c, n = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    p = [(x + k * (a * c - b * n), y + k * (a * n + b * c)) for a, b in ((-9, -7), (9, -7), (9, 7), (-9, 7))]
    s = f'<path d="{rel(p)}" fill="#fff"/><path d="{rel(p)}" {LINE} stroke-width="1.2"/>'
    for i in (-4, 0, 4):
        h = 4.5 if i == 0 else 3
        s += f'<path d="M{f(x+k*(i*c-4*n))} {f(y+k*(i*n+4*c))}L{f(x+k*(i*c+h*n))} {f(y+k*(i*n-h*c))}" fill="none" stroke="{GOLD if i==0 else INK}" stroke-width="{f(2.2*k)}"/>'
    return s


BODY = [(-6, -78), (5, -79), (10, -68), (9, -54), (14, -34), (19, -17), (4, -14), (-14, -17), (-13, -36), (-9, -54), (-10, -68)]


def woman(x, y, k=1, flip=1, gold=False, o=.28, laugh=False, ghost=False, reach=True):
    t = at(x, y, k, flip)
    if ghost:
        d = rel(H.loop(t(BODY), 5)); hx, hy = t([(1, -90)])[0]
        return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-dasharray="5 4"/><circle cx="{f(hx)}" cy="{f(hy)}" r="{f(9.5*k)}" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-dasharray="5 4"/>'
    s = ''
    for a in (-4, 5):
        s += brush(t([(a, -16), (a, -3), (a + 5, 0)]), w=3 * k, start=.03, end=.2, wob=0)
    s += shape(t(BODY), o, gold, 1.1, 5, True)
    for p in ([(-3, -54), (-7, -18)], [(4, -54), (8, -16)]): s += brush(t(p), w=.9 * k, wob=0)
    hx, hy = t([(1, -90)])[0]
    s += f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(9*k)}" fill="#fff"/><circle cx="{f(hx)}" cy="{f(hy)}" r="{f(9*k)}" {LINE} stroke-width="1"/>'
    hair = [(5, -98), (-2, -101), (-9, -96), (-11, -88), (-16, -86), (-15, -80), (-8, -81), (-4, -88), (2, -94)]
    s += f'<path d="{rel(H.loop(t(hair), 4))}"/>'
    px, py = t([(5, -91)])[0]; s += f'<circle cx="{f(px)}" cy="{f(py)}" r="1.1"/>'
    s += smile(*t([(4.5, -89.5)])[0], 4.6 * k, 1.6 * k, 140, 20) if laugh else brush(t([(4, -84.5), (8, -85)]), w=k, wob=0)
    if reach: s += brush(t([(4, -73), (12, -62), (25, -66)]), w=3.2 * k, start=.05, end=.1, wob=0)
    return s


def uncle(x, y, k=1):
    t = at(x, y, k)
    s = ''
    for a in (-4, 5): s += brush(t([(a, -46), (a - 1, -20), (a, -2), (a + 6, 0)]), w=4.5 * k, start=.03, end=.1, wob=0)
    s += shape(t([(-7, -80), (6, -80), (9, -66), (8, -44), (-9, -44), (-10, -66)]), .4, False, 1.1, 4, True)
    hx, hy = t([(1, -90)])[0]
    s += f'<circle cx="{f(hx)}" cy="{f(hy)}" r="{f(8.5*k)}" fill="#fff"/><circle cx="{f(hx)}" cy="{f(hy)}" r="{f(8.5*k)}" {LINE} stroke-width="1"/>'
    s += f'<path d="{rel(H.loop(t([(-13, -95), (-7, -97), (-5, -104), (6, -104), (9, -97), (15, -95), (2, -93)]), 4))}"/>'
    b = t([(15, -76), (29, -76), (29, -62), (15, -62)])
    s += f'<path d="{rel(b)}" class="uf" fill="currentColor" fill-opacity=".6"/><path d="{rel(b)}" {LINE} stroke-width="1.2"/>'
    lx, ly = t([(31, -69)])[0]; s += f'<circle cx="{f(lx)}" cy="{f(ly)}" r="{f(3.2*k)}"/>'
    return s + brush(t([(3, -74), (9, -62), (19, -63)]), w=3 * k, start=.05, end=.1, wob=0)


def lookers():
    g = 146
    base = f'<path d="M4 {g}H336" {LINE} stroke-width="1"/>'
    one = uncle(20, g, .92) + f'<path d="M52 82L62 70M52 84L62 110" {LINE} stroke-width=".7" stroke-dasharray="2 3"/>' + trio(83, g, .44, 40, False) + text(56, 168, '1 · the beach', 12.5) + text(56, 185, 'the uncle looks', 12)
    two = f'<path d="M116 24V{g}" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' + woman(148, g, .98, 1, True, laugh=True) + card(176, 80, 1.15, -8) + woman(206, g, .6, -1, reach=False) + text(172, 168, '2 · years later', 12.5) + text(172, 185, 'the mother laughs', 12)
    three = f'<path d="M226 24V{g}" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' + woman(252, g, .98, 1, ghost=True) + woman(288, g, .98, 1) + card(316, 80, 1.15, -8) + text(282, 168, '3 · now', 12.5) + text(282, 185, 'the poet is silent', 12)
    return svg(340, 194, 'The same picture looked at three times. One: the uncle photographs three girls. Two: the mother, in gold, laughs at the card beside her small daughter. Three: the grown daughter holds the card; beside her is only a gold dashed outline',
               base + re.sub(r'(<circle[^>]*) fill="#fff"/>', r'\1 fill="none"/>', f'<g data-step="1">{one}</g><g data-step="2">{two}</g><g data-step="3">{three}</g>'))


# ---------- the years ----------
def years():
    y = 84
    xs = dict(born=26, photo=86, l1=136, l2=186, died=246, now=304)
    s = f'<path d="M{xs["born"]} {y}H206M222 {y}H{xs["now"]}" {LINE} stroke-width="1.2"/><path d="M206 {y}l4 -6 4 12 4 -12 4 6" {LINE} stroke-width="1.1"/>'
    s += f'<path d="M{xs["born"]} {y}H{xs["photo"]}" fill="none" stroke="{GOLD}" stroke-width="7"/><path d="M{xs["died"]} {y}H{xs["now"]}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-dasharray="5 4"/>'
    s += f'<path d="M{xs["l1"]} {y}H{xs["l2"]}" class="u" fill="none" stroke="currentColor" stroke-width="5" stroke-opacity=".5"/>'
    for v in xs.values(): s += f'<path d="M{v} {y-8}V{y+8}" {LINE} stroke-width="1.3"/>'
    for a, b, t in ((26, 86, '12 years'), (246, 304, 'nearly 12')): s += f'<path d="M{a} {y-16}V{y-24}H{b}V{y-16}" {LINE} stroke-width="1"/>' + text((a + b) / 2 - (5 if a < 50 else 0), y - 31, t, 13)
    s += card(86, 24, 1.2) + f'<path d="M86 34V70" {LINE} stroke-width=".8" stroke-dasharray="2 3"/>'
    for v, a, b in ((26, 'born', ''), (86, 'photo', 'age 12'), (161, 'she laughs', 'age 32–42'), (244, 'dies', 'age not told'), (308, 'now', '')): s += text(v, 112, a, 12) + (text(v, 127, b, 11.5) if b else '')
    return svg(336, 138, 'A line of years: twelve years from her birth to the photograph, the laugh at about thirty-two to forty-two, a break, then her death and nearly twelve years of silence', s)


# ---------- the poem as bars ----------
LINES = [[33, 40, 42, 47, 49, 43, 40, 48, 37], [34, 39, 41, 42, 44, 31], [40, 44, 31, 21]]
GOLDS = {(1, 1), (1, 2), (1, 3)}


def bars():
    s, y = '', 22
    for i, st in enumerate(LINES):
        y0 = y
        for j, n in enumerate(st):
            g = (i, j) in GOLDS
            s += f'<rect x="92" y="{y}" width="{f(n*3.5)}" height="6" rx="2" ' + (f'fill="{GOLD}"/>' if g else 'class="uf" fill="currentColor" fill-opacity=".5"/>')
            y += 10
        m = (y0 + y) / 2
        s += text(80, m - 3, f'{len(st)} lines', 13, 'end') + text(80, m + 12, ('the beach', 'the laugh', 'the silence')[i], 12, 'end')
        y += 14
    s += text(176, y - 17, 'the last line, the shortest', 12, 'start')
    return svg(344, 248, 'The nineteen lines of the poem drawn as bars in three groups of nine, six and four. Three gold bars in the middle group are the lines in which the mother speaks', s)


# ---------- sea and feet ----------
def foot(x, y, k, o, flip=1):
    t = at(x, y, k, flip)
    s = f'<path d="{rel(H.loop(t([(-3, -8), (3, -9), (5, -2), (2, 5), (3, 12), (-2, 13), (-3, 5), (-5, -2)]), 5))}"/>'
    for i, (a, b) in enumerate(((-4.4, -12), (-1.6, -14), (1.2, -14.2), (3.8, -13), (6, -10.6))):
        px, py = t([(a, b)])[0]; s += f'<circle cx="{f(px)}" cy="{f(py)}" r="{f((1.9 - .22 * (4 - i)) * k)}"/>'
    return f'<g fill-opacity="{o}">{s}</g>'


def feet():
    s = ''
    for i in range(7):
        s += foot(30 + i * 28, 46 if i % 2 else 30, .95, (.95, .8, .62, .46, .32, .2, .1)[i], -1 if i % 2 else 1)
    for j, y in enumerate((74, 84, 94)):
        s += brush([(8, y), (36, y - 5), (64, y + 1), (92, y - 5), (120, y + 1), (148, y - 5), (176, y + 1), (204, y - 5), (232, y)], w=2 - .3 * j, start=.03, end=.03, wob=0)
    return svg(240, 128, 'Footprints fade from left to right while the waves below stay the same', s + text(120, 118, 'the feet go, the sea stays', 13))


# ---------- small card drawings ----------
def c_card():
    s = ''
    for i in range(3): s += f'<path d="M{52-i*5} {26+i*6}H{140-i*5}V{92+i*6}H{52-i*5}Z" fill="#fff"/><path d="M{52-i*5} {26+i*6}H{140-i*5}V{92+i*6}H{52-i*5}Z" class="uf" fill="currentColor" fill-opacity="{.1+.1*i}"/><path d="M{52-i*5} {26+i*6}H{140-i*5}V{92+i*6}H{52-i*5}Z" {LINE} stroke-width="1.1"/>'
    s += f'<path d="M50 45H122V97H50Z" fill="#fff"/><path d="M50 45H122V97H50Z" {LINE} stroke-width="1"/><g color="{INK}">' + trio(86, 92, .4, 40, False) + '</g>'
    return svg(240, 130, 'A small print pasted on a stack of stiff cardboard', s + text(152, 58, 'stiff enough', 13, 'start') + text(152, 75, 'to outlive', 13, 'start') + text(152, 92, 'the girl', 13, 'start'))


def face(x, y, r, mouth):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" class="uf" fill="currentColor" fill-opacity=".14"/><circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="1.3"/>'
    for d in (-1, 1): s += f'<circle cx="{f(x+d*r*.36)}" cy="{f(y-r*.2)}" r="2"/>'
    return s + (smile(x, y, r * .55, 2.2, 155, 25) if mouth is None else brush([(x + a * r, y + b * r) for a, b in mouth], w=2.2, wob=0))


def c_wry():
    s = face(60, 46, 32, None) + face(180, 46, 32, [(-.45, .45), (0, .46), (.3, .36), (.5, .16)])
    return svg(240, 124, 'Two faces: a full smile, and a smile that rises on one side only', s + text(60, 98, 'the smile', 12.5) + text(60, 113, 'on the beach', 12.5) + text(180, 98, 'a wry smile,', 12.5) + text(180, 113, 'up on one side', 12.5))


def c_ease():
    st = box(72, 14, 142, 50)
    s = f'<path d="M72 14H142V50H72Z" class="uf" fill="currentColor" fill-opacity=".35"/><path d="M72 14H142V50H72Z" {LINE} stroke-width="1.3"/>' + text(107, 37, 'loss', 15)
    s += brush([(107, 66), (106, 84), (107, 98)], w=5, start=.05, end=.05, wob=0) + brush([(107, 96), (100, 110), (96, 124)], w=4, wob=0, start=.05, end=.1) + brush([(107, 96), (114, 110), (118, 124)], w=4, wob=0, start=.05, end=.1)
    s += brush([(106, 76), (90, 66), (84, 50)], w=3.4, wob=0, start=.05, end=.1) + brush([(106, 76), (124, 66), (130, 50)], w=3.4, wob=0, start=.05, end=.1)
    s += f'<circle cx="107" cy="61" r="9" fill="#fff"/><circle cx="107" cy="61" r="9" {LINE} stroke-width="1.2"/><g color="{INK}"><circle cx="104" cy="60" r="1.1"/><circle cx="110" cy="60" r="1.1"/>' + smile(107, 61, 4.6, 1.3) + '</g>'
    return svg(240, 130, 'A small smiling figure holds a heavy block marked loss above its head', s + text(156, 62, 'an easy face,', 13, 'start') + text(156, 79, 'a heavy load', 13, 'start'))


def c_silence():
    s = ''
    for i, (w, sy) in enumerate((('Its', 1), ('silence', 2), ('silences.', 3))):
        y = 34 + i * 30
        s += text(74, y, w, 17, 'end')
        for j in range(sy): s += f'<rect x="{90 + j*40}" y="{y-12}" width="34" height="13" rx="3" class="uf" fill="currentColor" fill-opacity="{.25+.25*i}"/>'
    return svg(240, 124, 'The last line as syllable blocks: one, two, three', s + text(120, 118, 'one beat, two, three, and nothing more', 12))


def c_lost():
    s = card(44, 40, 2.6) + text(44, 80, 'she lost', 12.5) + text(44, 95, 'the sea holiday', 12)
    s += brush([(92, 40), (114, 40)], w=2, wob=0, start=.05, end=.05) + f'<path d="M110 34l9 6-9 6z"/>'
    s += face(166, 40, 22, None).replace('class="uf" fill="currentColor" fill-opacity=".14"', f'fill="{GOLD}"') + '</g>' + text(166, 80, 'the poet lost', 12.5) + text(166, 95, 'her laughter', 12)
    return svg(240, 106, 'Left: a photograph, the lost holiday. Right: a gold laughing face, the lost laughter', s)


def c_toad():
    s = ''
    for i, (a, b) in enumerate((('T', 'transient feet'), ('O', 'laboured ease'), ('A', 'stood still to smile'), ('D', 'the mother’s words'))):
        y = 30 + i * 27
        s += f'<rect x="34" y="{y-17}" width="24" height="22" rx="5" class="uf" fill="currentColor" fill-opacity=".22"/>' + text(46, y, a, 16) + text(72, y - 1, b, 13, 'start')
    s += f'<path d="M72 117H190" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    return svg(240, 126, 'Four letters, T, O, A, D, each beside an example from the poem', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(photo=photo(), lookers=lookers(), years=years(), bars=bars(), feet=feet(), card=c_card(), wry=c_wry(), ease=c_ease(), silence=c_silence(), lost=c_lost(), toad=c_toad()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
