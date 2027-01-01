"""Drawings for Class 11 English Core, hornbill-01 The Portrait of a Lady (CLAUDE.md §4c).
python3 scripts/art/portrait-lady.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the bread she gives away."""
import importlib, math, os, random, sys
from shapely.geometry import Point, Polygon, box
from ink import brush, catmull, f, hatch, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg, fill, edge, solid, hat, P = H.GOLD, H.LINE, H.svg, H.fill, H.edge, H.solid, H.hat, H.P
R = random.Random(11)
SLATE = '#33312c'


def at(x, y, k=1, flip=1):
    return lambda pts: [(x + flip * k * a, y + k * b) for a, b in pts]


def text(x, y, s, size=12, a='middle', w=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{w}>{s}</text>'


def ring(x, y, r, o=.35, w=1, gold=False):
    c = f'fill="{GOLD}"' if gold else f'class="uf" fill="currentColor" fill-opacity="{o}"'
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {c}/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {LINE} stroke-width="{w}"/>'


def crumb(x, y, r=2):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{GOLD}"/>'


# ---------- her, side view, facing right; feet at (0, 0), about 97 tall ----------
SHAWL = [(20, -91), (11, -97), (-1, -92), (-8, -80), (-19, -66), (-23, -46), (-21, -22), (-19, -2), (0, 0), (15, -2), (13, -24), (12, -42), (16, -58), (15, -73)]
FACE = [(18, -91), (23, -86), (26, -82), (23, -79), (22, -75), (15, -73), (14, -82)]


def lady(x, y, k=1, flip=1, beads=True):
    t = at(x, y, k, flip)
    s = fill(t(SHAWL), .1) + edge(t(SHAWL), 1.1 * k ** .4)
    s += edge(t(FACE), .8)
    for a in ([(-10, -76), (-15, -52), (-13, -20)], [(-1, -74), (-6, -48), (-3, -10)], [(8, -66), (4, -44), (7, -14)]):
        s += brush(t(a), w=1 * k, start=.1, end=.4, wob=.1)
    s += brush(t([(19, -84), (21, -84.5)]), w=.9 * k, wob=0)
    s += brush(t([(2, -60), (12, -52), (25, -51)]), w=2.2 * k, start=.1, end=.2, wob=.1)
    if beads:
        for i in range(9):
            a = math.pi * 2 * i / 9
            px, py = t([(25 + 4 * math.sin(a), -43 + 8 * math.cos(a))])[0]
            s += f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(1.3 * k)}"/>'
    return s


def boy(x, y, k=1, flip=1, bag=True):
    t = at(x, y, k, flip)
    s = ring(*t([(0, -58)])[0], 7 * k, .45, .9)
    coat = [(-7, -50), (7, -50), (10, -30), (9, -20), (-9, -20), (-10, -30)]
    s += fill(t(coat), .3) + edge(t(coat), .9)
    s += brush(t([(-4, -20), (-5, -2), (-1, -1)]), w=2.2 * k, start=.05, end=.2, wob=0)
    s += brush(t([(4, -20), (5, -2), (9, -1)]), w=2.2 * k, start=.05, end=.2, wob=0)
    if bag:
        b = t([(9, -34), (22, -34), (22, -24), (9, -24)])
        s += f'<path d="{rel(b)}" {LINE} stroke-width=".9"/>'
    return s


BODY = [(13, -11), (9, -15), (3, -14), (-4, -11), (-12, -6), (-6, -1), (3, 0), (10, -3)]


def sparrow(x, y, k=1, flip=1, peck=False, o=.35):
    t = at(x, y, k, flip)
    n = 4 if k > .55 else 2
    s = f'<path d="{rel(H.loop(t(BODY), n))}" class="uf" fill="currentColor" fill-opacity="{o}" stroke="currentColor" stroke-width="{max(.5, round(.8 * k, 1))}"/>'
    s += '<path d="' + ''.join(rel(H.loop(t(a), 2)) if k > .55 else rel(t(a)) for a in ([(12.5, -12), (17, -10), (12.5, -9)], [(-10, -8), (-22, -3), (-21, 0), (-9, -3)], [(4, -9), (-4, -8), (-13, -3), (-3, -3)])) + '"/>'
    s += f'<circle cx="{f(t([(9.5,-12)])[0][0])}" cy="{f(t([(0,-12)])[0][1])}" r="{f(max(.6,.9*k))}"/>'
    if k > .55:
        s += f'<path d="M{f(x)} {f(y)}v{f(4*k)}M{f(x+flip*4*k)} {f(y)}v{f(4*k)}" {LINE} stroke-width=".8"/>'
    return s


def dog(x, y, k=1, flip=1):
    t = at(x, y, k, flip)
    b = [(-20, -16), (-4, -18), (10, -19), (16, -27), (24, -26), (31, -20), (24, -17), (17, -12), (10, -9), (-8, -9), (-19, -8)]
    s = fill(t(b), .3, 4) + edge(t(b), .9, n=4)
    for a in (-16, -10, 7, 12):
        s += brush(t([(a, -10), (a - 1, 0)]), w=1.8 * k, wob=0)
    return s + brush(t([(-19, -15), (-28, -22), (-27, -29)]), w=1.8 * k, wob=0) + solid(t([(16, -26), (14, -32), (20, -27)]), 2)


# ---------- six things in her hands ----------
def m_slate(x, y):
    a = [(x - 34, y - 30), (x + 18, y - 34), (x + 21, y + 20), (x - 31, y + 24)]
    b = [(x - 28, y - 24), (x + 13, y - 27), (x + 15, y + 14), (x - 26, y + 18)]
    s = f'<path d="{rel(a)}" class="uf" fill="currentColor" fill-opacity=".3"/><path d="{rel(a)}" {LINE} stroke-width="1.2"/><path d="{rel(b)}" fill="{SLATE}"/>'
    s += f'<path d="M{x-20} {y-10}l8 -7 8 7M{x-12} {y-17}v18M{x} {y-9}q9 -7 9 1t-10 8" fill="none" stroke="#f3efe4" stroke-width="1.4" stroke-linecap="round"/>'
    pot = [(x + 24, y + 6), (x + 36, y + 6), (x + 42, y + 17), (x + 37, y + 27), (x + 23, y + 27), (x + 18, y + 17)]
    s += fill(pot, .45) + edge(pot, 1.1) + f'<ellipse cx="{x+30}" cy="{y+5}" rx="6.5" ry="2.4" {LINE} stroke-width="1.1"/>'
    return s + brush([(x + 30, y + 4), (x + 37, y - 14), (x + 43, y - 32)], w=2.4, wob=0)


def m_chapatti(x, y):
    s = ''
    for i, dy in enumerate((14, 7, 0)):
        s += f'<ellipse cx="{x+i*2-2}" cy="{y+dy}" rx="34" ry="13" fill="{GOLD}" fill-opacity="{.45 if i<2 else .9}"/><ellipse cx="{x+i*2-2}" cy="{y+dy}" rx="34" ry="13" {LINE} stroke-width="1.1"/>'
    for a, b in ((-14, -3), (4, 3), (14, -4), (-4, -6), (-20, 3)):
        s += f'<ellipse cx="{x+a+2}" cy="{y+b}" rx="2.6" ry="1.2" fill="{SLATE}" fill-opacity=".7"/>'
    return s


def m_bread(x, y):
    s = sparrow(x - 24, y + 12, 1.2) + sparrow(x + 30, y + 10, 1.15, -1)
    for a, b in ((-2, 12), (5, 16), (2, 6), (9, 10), (-6, 18), (12, 18)):
        s += crumb(x + a, y + b, 2.1)
    return s + sparrow(x + 4, y - 16, .95)


def wheel(x, y, r=24):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="1.8"/><circle cx="{x}" cy="{y}" r="{r-4}" {LINE} stroke-width=".7"/>'
    for i in range(6):
        a = math.pi * i / 6
        s += brush([(x - (r - 3) * math.cos(a), y - (r - 3) * math.sin(a)), (x + (r - 3) * math.cos(a), y + (r - 3) * math.sin(a))], w=1.3, start=.05, end=.05, wob=0)
    s += f'<circle cx="{x}" cy="{y}" r="3.4"/>'
    return s


def m_wheel(x, y):
    s = wheel(x - 14, y - 4)
    s += brush([(x - 44, y + 24), (x + 44, y + 24)], w=4, start=.05, end=.05, wob=.2)
    for a, b in ((-14, 24), (36, 24)):
        s += brush([(x + a, y + b), (x + a, y + (-4 if a < 0 else 2))], w=2.6, start=.05, end=.1, wob=0)
    s += f'<path d="M{x-14} {y-28}L{x+36} {y+3}M{x-14} {y+20}L{x+36} {y+5}" {LINE} stroke-width=".7"/>'
    s += solid([(x + 28, y + 3), (x + 40, y), (x + 48, y + 4), (x + 40, y + 8)], 3)
    return s


def m_drum(x, y):
    b = [(x - 36, y - 13), (x - 16, y - 21), (x + 14, y - 21), (x + 36, y - 12), (x + 36, y + 13), (x + 14, y + 22), (x - 16, y + 22), (x - 36, y + 14)]
    s = fill(b, .28) + edge(b, 1.3)
    for e, d in ((-36, -4), (36, 4)):
        s += f'<ellipse cx="{x+e}" cy="{y}" rx="6.5" ry="14" class="uf" fill="currentColor" fill-opacity=".14"/><ellipse cx="{x+e}" cy="{y}" rx="6.5" ry="14" {LINE} stroke-width="1.3"/>'
    z = [(-30, -14), (-18, 21), (-6, -20), (6, 21), (18, -19), (30, 15)]
    s += f'<path d="M' + 'L'.join(f'{x+a} {y+c}' for a, c in z) + f'" {LINE} stroke-width=".9"/>'
    s += brush([(x + 34, y - 6), (x + 31, y + 1), (x + 35, y + 7)], w=1.1, wob=0)
    return s


def mala(x, y, rx, ry, n, r, hollow=()):
    s = ''
    for i in range(n):
        a = math.pi / 2 + 2 * math.pi * (i + .5) / n
        s += ring(x + rx * math.cos(a), y + ry * math.sin(a), r, .5, .9)
    return s + brush([(x, y + ry), (x, y + ry + 9)], w=1.3, wob=0) + solid([(x, y + ry + 7), (x + 5, y + ry + 20), (x, y + ry + 22), (x - 5, y + ry + 20)], 3)


def hands():
    s = ''.join(f'<path d="M{a}" {LINE} stroke-width=".6" stroke-dasharray="2 4"/>' for a in ('116 14V216', '230 14V216', '10 114H334'))
    s += m_slate(58, 64) + m_chapatti(173, 62) + m_bread(284, 66)
    s += m_wheel(58, 168) + m_drum(173, 166) + mala(286, 158, 27, 24, 14, 4)
    return svg(344, 228, 'Six drawings in story order: a slate with an ink-pot and pen, a pile of chapattis, sparrows round bread crumbs, a spinning wheel, a drum with sagging skins, a rosary of beads', s)


# ---------- three phases ----------
def phases():
    g = 150
    s = f'<path d="M6 {g}H334" {LINE} stroke-width="1"/>'
    one = lady(38, g, .92) + boy(74, g, .8) + dog(98, g, .5, -1) + text(56, 172, 'village', 13) + text(56, 190, 'side by side', 12)
    two = f'<path d="M116 40V{g}M224 40V{g}M116 40L170 22L224 40" {LINE} stroke-width="1"/>' + lady(142, g, .92, 1) + boy(200, g, 1.06, 1) + text(170, 172, 'city', 13) + text(170, 190, 'one room', 12)
    three = f'<path d="M236 40V{g}M334 40V{g}M236 40L285 22L334 40" {LINE} stroke-width="1"/>' + solid([(283, 34), (287, 34), (287, 90), (287, g), (283, g), (283, 90)], 1) + lady(262, g, .88, -1) + boy(309, g, 1.3, 1, False) + text(285, 172, 'university', 13) + text(285, 190, 'two rooms', 12)
    return svg(340, 200, 'Three scenes. Village: grandmother and small boy walk side by side with a dog. City: both in one room, further apart. University: a wall stands between them', s + f'<g data-step="1">{one}</g><g data-step="2">{two}</g><g data-step="3">{three}</g>')


# ---------- the string of ten beads ----------
def beads():
    cx, cy, rx, ry = 170, 116, 132, 84
    s = ''
    for i in range(10):
        q = [(cx + rx * math.cos(u), cy + ry * math.sin(u)) for u in (math.pi / 2 + 2 * math.pi * (i + .5 + j / 24) / 10 for j in range(25))]
        q = [c for c in q if all(math.hypot(c[0] - cx - rx * math.cos(v), c[1] - cy - ry * math.sin(v)) > 17.5 for v in (math.pi / 2 + 2 * math.pi * (i + .5 + e) / 10 for e in (0, 1)))]
        s += f'<path d="M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in q) + f'" {LINE} stroke-width="1"/>'
        a = math.pi / 2 + 2 * math.pi * (i + .5) / 10
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        n = i + 1
        if n == 8:
            b = f'<circle cx="{f(x)}" cy="{f(y)}" r="17" fill="#fff"/><circle cx="{f(x)}" cy="{f(y)}" r="17" {LINE} stroke-width="1.6" stroke-dasharray="4 4"/>'
            b += f'<text x="{f(x)}" y="{f(y+5)}" font-size="14" text-anchor="middle" fill="{SLATE}">{n}</text>'
        elif n in (5, 10):
            b = ring(x, y, 17, gold=True, w=1.3) + f'<text x="{f(x)}" y="{f(y+5)}" font-size="14" text-anchor="middle" fill="{SLATE}">{n}</text>'
        else:
            b = ring(x, y, 17, .18, 1.3) + text(x, y + 5, n, 14)
        s += f'<g data-step="{n}">{b}</g>'
    s += brush([(cx, cy + ry), (cx, cy + ry + 12)], w=1.6, wob=0) + solid([(cx, cy + ry + 9), (cx + 7, cy + ry + 28), (cx, cy + ry + 31), (cx - 7, cy + ry + 28)], 3)
    s += text(cx, cy - 2, 'one bead,', 13) + text(cx, cy + 15, 'one event', 13)
    return svg(340, 236, 'A rosary of ten numbered beads. Beads five and ten are gold for the sparrows and their bread; bead eight is only a dashed outline, the evening without prayer', s)


# ---------- one outline, twice ----------
O = [(-66, 0), (-54, -24), (-41, -47), (-27, -70), (-17, -92), (-2, -106), (14, -95), (22, -76), (37, -50), (52, -25), (66, 0)]


def mountain(x, y, k):
    t = at(x, y, k)
    o = t(O)
    s = f'<path d="{rel(catmull(o, 6))}" class="uf" fill="currentColor" fill-opacity=".08"/>' + edge(o, 1.5, False)
    shade = Polygon(t([(-2, -106), (14, -95), (22, -76), (37, -50), (52, -25), (66, 0), (26, 0), (16, -22), (20, -40), (6, -58), (9, -78), (-1, -90)])).buffer(0)
    s += hat(shade, angle=62, gap=4.2, w=.7)
    s += brush(t([(-2, -104), (-1, -90), (9, -78), (6, -58), (20, -40), (16, -22), (26, 0)]), w=1.5, start=.05, wob=.3)
    for a in ([(-20, -82), (-13, -66), (-19, -50)], [(-34, -54), (-24, -38), (-30, -20)], [(-10, -40), (-4, -24), (-10, -8)]):
        s += brush(t(a), w=1.1, wob=.3)
    return s


def sitting(x, y, k):
    t = at(x, y, k)
    o = t(O)
    s = f'<path d="{rel(catmull(o, 6))}" class="uf" fill="currentColor" fill-opacity=".08"/>' + edge(o, 1.5, False)
    face = [(-9, -93), (0, -97), (9, -92), (12, -80), (7, -68), (0, -64), (-7, -68), (-12, -80)]
    s += edge(t(face), 1.1)
    for a in ([(-5, -88), (0, -89), (5, -88)], [(-4, -85), (0, -86), (4, -85)], [(-8, -76), (-5, -72)], [(8, -76), (5, -72)], [(-9, -80), (-7, -78)], [(9, -80), (7, -78)], [(-3, -67.5), (3, -67.5)]):
        s += brush(t(a), w=.7, wob=0)
    s += brush(t([(-6.5, -81), (-4, -80), (-2, -81)]), w=1.1, wob=0) + brush(t([(2, -81), (4, -80), (6.5, -81)]), w=1.1, wob=0)
    s += brush(t([(0, -80), (1.4, -75.5), (-.6, -75)]), w=.8, wob=0) + brush(t([(-3, -71), (0, -70.4), (3, -71)]), w=1, wob=0)
    for a in ([(-16, -78), (-22, -52), (-40, -24), (-46, -4)], [(-8, -62), (-12, -40), (-24, -14)], [(14, -76), (18, -52), (30, -26), (40, -4)], [(6, -62), (10, -44), (18, -28)]):
        s += brush(t(a), w=1.4, start=.1, end=.4, wob=.3)
    s += brush(t([(-26, -30), (-10, -24), (4, -27)]), w=3, start=.1, end=.2, wob=.1) + brush(t([(28, -30), (14, -24), (4, -27)]), w=3, start=.1, end=.2, wob=.1)
    for i in range(11):
        a = 2 * math.pi * i / 11
        px, py = t([(3 + 8 * math.cos(a), -14 + 11 * math.sin(a))])[0]
        s += f'<circle cx="{f(px)}" cy="{f(py)}" r="2"/>'
    return s


def ridge():
    s = mountain(88, 142, 1.12) + sitting(252, 142, 1.12) + f'<path d="M8 142H332" {LINE} stroke-width="1"/>'
    s += text(88, 164, 'a winter mountain', 12) + text(252, 164, 'the grandmother', 12)
    return svg(340, 174, 'One outline drawn twice: on the left a snow mountain, on the right an old woman sitting wrapped in a white shawl with a rosary', s)


# ---------- the last evening ----------
def courtyard():
    s = ''
    # back wall, three openings, roof edge
    s += brush([(6, 34), (334, 34)], w=2.4, start=.1, end=.1, wob=.3) + brush([(14, 42), (326, 42)], w=1, wob=.3)
    for x in (40, 112, 228, 300):
        s += f'<path d="M{x-5} 42V122M{x+5} 42V122" {LINE} stroke-width="1.1"/>' + hat(box(x - 5, 46, x + 5, 120), angle=90, gap=3, w=.5)
    for a, b in ((45, 107), (117, 223), (233, 295)):
        m = (a + b) / 2
        s += f'<path d="M{a} 66Q{a+4} 48 {m} 48T{b} 66" {LINE} stroke-width="1"/>'
    room = Polygon([(118, 66), (124, 54), (170, 48), (216, 54), (222, 66), (222, 118), (118, 118)])
    s += hat(room, angle=0, gap=5, w=.6) + hat(box(46, 62, 106, 118), angle=75, gap=8, w=.45) + hat(box(234, 62, 294, 118), angle=75, gap=8, w=.45)
    # she lies in the doorway, wrapped
    sh = [(128, 117), (131, 108), (139, 104), (152, 106), (172, 104), (190, 104), (200, 102), (207, 100), (213, 106), (213, 117)]
    s += f'<path d="{rel(catmull(sh + [sh[0]], 5))}" fill="#fff"/>' + fill(sh, .75, 5) + edge(sh, 1.3, n=5)
    for a in ([(146, 106), (150, 111), (148, 116)], [(168, 105), (172, 110), (170, 116)], [(190, 106), (194, 111), (192, 116)]):
        s += f'<path d="M' + 'L'.join(f'{p} {q}' for p, q in a) + '" fill="none" stroke="#fff" stroke-width=".9"/>'
    s += brush([(8, 123), (332, 123)], w=1.6, start=.05, end=.05, wob=.3)
    # low sun: long slanting light from the right
    for y, a in ((60, 330), (74, 334), (90, 332)):
        s += f'<path d="M{a} {y}L{a-26} {y+9}" {LINE} stroke-width=".7"/>'
    # sparrows, all turned to the doorway
    pts, tries = [], 0
    while len(pts) < 46 and tries < 9000:
        tries += 1
        y = R.uniform(132, 222); d = (y - 124) / 98
        x = R.uniform(14, 326); k = .32 + .62 * d
        if 124 < x < 216 and y > 196: continue
        if any(abs(x - a) < 23 * (k + c) * .9 and abs(y - b) < 13 * (k + c) * .9 for a, b, c in pts): continue
        pts.append((x, y, k))
    for x, y, k in sorted(pts, key=lambda p: p[1]):
        s += sparrow(x, y, k, 1 if x < 170 else -1, o=.3)
    for _ in range(26):
        s += crumb(R.gauss(170, 22), R.uniform(203, 226), R.uniform(1.5, 2.5))
    return svg(340, 236, 'Evening in the courtyard. In the doorway the grandmother lies wrapped in a shroud. Dozens of sparrows sit on the floor, all turned towards her, silent. Gold crumbs lie untouched in front', s), len(pts)


# ---------- card drawings ----------
def c_frame():
    s = f'<path d="M52 8H152V138H52Z" class="uf" fill="currentColor" fill-opacity=".25"/><path d="M52 8H152V138H52ZM61 17H143V129H61Z" {LINE} stroke-width="1.3"/>'
    s += '<path d="M62 18H142V128H62Z" fill="#fff"/>'
    tb = [(76, 54), (72, 38), (84, 27), (102, 23), (120, 27), (132, 38), (128, 54), (102, 47)]
    s += f'<g color="{SLATE}">' + f'<path d="{rel(H.loop(tb))}" class="uf" fill="currentColor" fill-opacity=".45"/>' + edge(tb, 1.2)
    for a in ([(76, 50), (98, 36), (126, 30)], [(74, 42), (94, 30), (112, 25)], [(128, 50), (108, 38), (82, 30)]): s += f'<path d="M' + 'L'.join(f'{p} {q}' for p, q in a) + f'" {LINE} stroke-width=".8"/>'
    beard = [(80, 66), (88, 76), (102, 79), (116, 76), (124, 66), (127, 92), (118, 114), (102, 124), (86, 114), (77, 92)]
    s += edge([(79, 54), (80, 68)], 1, False) + edge([(125, 54), (124, 68)], 1, False) + edge(beard, 1.1)
    for a in range(-3, 4): s += f'<path d="M{102+a*6} 82Q{102+a*7} 98 {102+a*4} 116" {LINE} stroke-width=".7"/>'
    s += f'<circle cx="92" cy="60" r="1.8" fill="currentColor"/><circle cx="112" cy="60" r="1.8" fill="currentColor"/></g>'
    s += f'<path d="M30 144H210M34 150H206" {LINE} stroke-width="1.6"/>' + text(194, 62, 'looked', 13) + text(194, 78, 'at least', 13) + text(194, 94, 'a hundred', 13)
    return svg(240, 156, 'The grandfather’s portrait above the mantelpiece: big turban, long white beard', s)


def c_station():
    s = f'<path d="M6 138H234" {LINE} stroke-width="1.2"/><path d="M6 146H234" {LINE} stroke-width=".7" stroke-dasharray="6 5"/>'
    s += f'<path d="M122 36H236V122H122Z" class="uf" fill="currentColor" fill-opacity=".3"/><path d="M122 36H236M122 36V122H236M122 100H236" {LINE} stroke-width="1.3"/>'
    for x in (136, 186): s += f'<path d="M{x} 50H{x+34}V84H{x}Z" fill="#fff"/><path d="M{x} 50H{x+34}V84H{x}Z" {LINE} stroke-width="1.1"/>'
    for x in (146, 206): s += f'<circle cx="{x}" cy="128" r="10" {LINE} stroke-width="1.6"/><circle cx="{x}" cy="128" r="2.5"/>'
    s += f'<g color="{SLATE}">' + f'<circle cx="153" cy="66" r="7.5" class="uf" fill="currentColor" fill-opacity=".5"/><circle cx="153" cy="66" r="7.5" {LINE} stroke-width="1"/><path d="M141 84Q142 75 153 75T165 84" {LINE} stroke-width="1.2"/></g>'
    s += lady(62, 138, 1.06)
    return svg(240, 156, 'At the railway station the grandmother stands with her beads; the grandson looks out of the train window', s)


def c_reasons():
    s = ''
    # globe with an apple falling, no scripture, tabla/harmonium as a note
    s += ring(44, 52, 24, .16, 1.3) + f'<ellipse cx="44" cy="52" rx="10" ry="24" {LINE} stroke-width=".8"/><path d="M20 52H68M24 39H64M24 65H64" {LINE} stroke-width=".8"/>'
    b = [(96, 34), (120, 40), (144, 34), (144, 72), (120, 78), (96, 72)]
    s += f'<path d="{rel(b)}" class="uf" fill="currentColor" fill-opacity=".14"/><path d="{rel(b)}M120 40V78" {LINE} stroke-width="1.3"/>' + f'<path d="M102 46H114M102 54H114M102 62H112M126 46H138M126 54H138M126 62H136" {LINE} stroke-width=".8"/>'
    s += brush([(92, 82), (148, 28)], w=2.6, start=.05, end=.05, wob=.2)
    s += brush([(186, 74), (186, 34)], w=2, wob=0, start=.02, end=.02) + brush([(208, 68), (208, 29)], w=2, wob=0, start=.02, end=.02) + brush([(185, 35), (209, 30)], w=5, start=.02, end=.02, wob=0)
    s += '<ellipse cx="180" cy="75" rx="7.5" ry="5.5"/><ellipse cx="202" cy="69" rx="7.5" ry="5.5"/>'
    for x, a, c in ((44, 'science she', 'did not believe'), (120, 'no scripture', 'taught'), (196, 'music', 'lessons')): s += text(x, 106, a, 11.5) + text(x, 121, c, 11.5)
    return svg(240, 130, 'A globe, a book of scripture crossed out and two music notes: three reasons for her unhappiness', s)


def c_drum():
    s = m_drum(120, 62)
    for x, y, a in ((52, 40, 1), (48, 62, 1), (52, 84, 1), (188, 40, -1), (192, 62, -1), (188, 84, -1)): s += brush([(x, y), (x - 14 * a, y + (y - 62) * .3)], w=1.8, wob=0)
    s += text(120, 112, 'the first time she', 13) + text(120, 129, 'did not pray', 13)
    return svg(240, 138, 'An old drum with sagging skins being beaten', s)


def c_numbers():
    s = ''
    for x, y, d in ((26, 42, 1), (52, 30, 1), (80, 44, -1), (38, 64, 1), (70, 66, -1)): s += sparrow(x, y, .8, d)
    for x, y in ((52, 52), (57, 57), (49, 60), (60, 49)): s += crumb(x, y, 1.9)
    r = random.Random(3)
    for j in range(5):
        for i in range(6): s += sparrow(142 + i * 16 + r.uniform(-2, 2), 26 + j * 11 + r.uniform(-1, 1), .42, 1)
    s += text(54, 96, 'hundreds,', 12.5) + text(54, 112, 'noisy, eating', 12.5) + text(182, 96, 'thousands,', 12.5) + text(182, 112, 'silent, still', 12.5)
    return svg(240, 122, 'Left: a few noisy sparrows round crumbs. Right: rows of still sparrows', s)


def c_quote():
    s = '<text x="52" y="96" font-size="92" text-anchor="middle" class="uf" fill="currentColor" fill-opacity=".55">“</text><text x="188" y="96" font-size="92" text-anchor="middle" class="uf" fill="currentColor" fill-opacity=".55">”</text>'
    s += f'<path d="M84 58H156" {LINE} stroke-width="1.2" stroke-dasharray="2 7"/>' + text(120, 110, 'not one spoken line', 13)
    return svg(240, 122, 'Two large quotation marks with nothing between them', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    yard, n = courtyard(); print('sparrows drawn', n)
    for name, d in dict(hands=hands(), phases=phases(), beads=beads(), ridge=ridge(), courtyard=yard, frame=c_frame(), station=c_station(), reasons=c_reasons(), drum=c_drum(), numbers=c_numbers(), quote=c_quote()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
