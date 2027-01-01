"""Drawings for Class 11 English Core, About the book: Hornbill (CLAUDE.md §4c).
python3 scripts/art/hornbill-about.py <out folder> writes nest, seed, casque, team, name, slit, kinds and photo .svg.
Gold has one meaning: what is passed on (the fig and its seed)."""
import math, os, random, sys
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
import ink
from ink import brush, catmull, f, hatch, rel

GOLD = '#E0B400'
LINE = 'fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round"'


def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none">{body}</svg>'


def loop(pts, n=6):
    return catmull(list(pts) + [pts[0]], n)


def fill(pts, o=.3, n=6):
    return f'<path d="{rel(loop(pts, n))}" class="uf" fill="currentColor" fill-opacity="{o}"/>'


def edge(pts, w=1.2, close=True, n=6):
    return f'<path d="{rel(loop(pts, n) if close else catmull(pts, n), close)}" {LINE} stroke-width="{w}"/>'


def solid(pts, n=6):
    return f'<path d="{rel(loop(pts, n))}"/>'


def hat(poly, **k):
    return f'<g {LINE}>{hatch(poly, **k)}</g>'


def P(pts, n=6):
    return Polygon(loop(pts, n)).buffer(0)


# ---------- the bird, facing left; the eye is at (0, 0) ----------
BILL = [(-95, -6), (-78, -20), (-50, -29), (-16, -28), (0, -18), (-8, -8), (-22, -3), (-50, -9), (-74, -9)]
LOWER = [(-88, -6), (-70, -9), (-48, -8), (-20, -2), (-10, 6), (-24, 7), (-48, 1), (-70, -3)]
CASQUE = [(-14, -31), (2, -37), (20, -35), (38, -23), (47, -4), (44, 7), (32, 8), (20, -2), (4, -17), (-10, -24)]
FACE = [(-22, -2), (-8, -12), (6, -15), (20, -3), (30, 10), (22, 22), (4, 24), (-10, 12)]
NECK = [(-50, 12), (-28, 2), (-12, 12), (6, 24), (26, 22), (40, 10), (50, 20), (52, 48), (28, 64), (-16, 62), (-48, 46), (-58, 28)]
BODY = [(-54, 42), (-18, 60), (26, 62), (52, 44), (92, 84), (140, 136), (164, 170), (150, 196), (110, 204), (60, 206), (18, 192), (-18, 150), (-46, 100), (-60, 64)]
TAIL = [(156, 168), (176, 168), (262, 232), (338, 288), (342, 300), (326, 310), (306, 304), (230, 258), (152, 200)]
BAND = [(252, 224), (306, 264), (284, 294), (226, 254)]


def T(x, y, k, flip=1, rot=0):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + flip * k * (a * c - b * s), y + k * (a * s + b * c)) for a, b in pts]


def head(t, k, detail=True):
    s = fill(t(NECK), .1) + edge(t(NECK), 1)
    s += fill(t(FACE), .85) + edge(t(FACE), .8)
    s += fill(t(LOWER), .08) + edge(t(LOWER), 1.1)
    s += fill(t(BILL), .14) + edge(t(BILL), 1.2)
    s += fill(t(CASQUE), .3) + edge(t(CASQUE), 1.3)
    ex, ey = t([(0, 0)])[0]
    s += f'<circle cx="{f(ex)}" cy="{f(ey)}" r="{f(max(1.6, 6.5 * k))}" fill="#fff" stroke="currentColor" stroke-width=".8"/><circle cx="{f(ex)}" cy="{f(ey)}" r="{f(max(.8, 3 * k))}" fill="#33312c"/>'
    if detail:
        for a in ([(-36, 18), (-30, 34), (-26, 48)], [(-12, 24), (-8, 40), (-6, 54)], [(14, 32), (16, 44), (16, 56)], [(36, 26), (38, 40), (34, 54)]):
            s += brush(t(a), w=max(.6, 2 * k), start=.1, end=.3, wob=.1)
        s += brush(t([(-78, -12), (-50, -19), (-20, -18)]), w=max(.5, 1.6 * k), wob=0)
    return s


def perched(x, y, k, flip=1, detail=True):
    t = T(x, y, k, flip)
    s = fill(t(TAIL), .08) + edge(t(TAIL), 1.1)
    s += fill(t(BAND), .85, 2)
    s += fill(t(BODY), .72) + edge(t(BODY), 1.2)
    if detail:
        body = P(t(BODY))
        under = P(t([(-60, 64), (-46, 100), (-18, 150), (18, 192), (60, 206), (70, 190), (30, 168), (0, 120), (-24, 74)]))
        s += hat(body.intersection(under), angle=55 * flip, gap=max(2, 7 * k), w=.7)
        for off in (0, 9):
            s += f'<path d="{rel(catmull(t([(-22, 92 + off), (18, 128 + off), (70, 158 + off), (126, 176 + off * .7)]), 6), False)}" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="{f(max(1, 4.5 * k))}"/>'
        for a in ([(196, 190), (240, 222)], [(188, 204), (222, 230)], [(310, 276), (332, 294)], [(298, 284), (318, 300)]):
            s += brush(t(a), w=.9, wob=0)
    return s + head(t, k, detail)


def feet(x, y, k):
    """Two grey feet closed on a branch whose top is at y."""
    s = ''
    for d in (0, 15):
        for a in (-6, 0, 6):
            s += brush([(x + d + a * .3, y - 7), (x + d + a * .8, y), (x + d + a, y + 8)], w=3.2 * k, start=.1, end=.2, wob=0)
    return s


def fig(x, y, r=7):
    s = f'<path d="M{f(x)} {f(y - r * 1.35)} C{f(x + r * .5)} {f(y - r * .9)} {f(x + r)} {f(y - r * .5)} {f(x + r)} {f(y + r * .2)} A{f(r)} {f(r)} 0 1 1 {f(x - r)} {f(y + r * .2)} C{f(x - r)} {f(y - r * .5)} {f(x - r * .5)} {f(y - r * .9)} {f(x)} {f(y - r * 1.35)}z" fill="{GOLD}" stroke="currentColor" stroke-width="1"/>'
    return s


def leaf(x, y, a, L=12, o=.45):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    q = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    p = [q(0, 0), q(L * .35, -L * .24), q(L * .7, -L * .18), q(L, 0), q(L * .7, L * .18), q(L * .35, L * .24)]
    return fill(p, o, 4) + edge(p, .8, n=4)


# ---------- 1. the nest ----------
def trunk(w0=8, w1=112, h=262):
    ink.R.seed(11)
    L = [(w0 + 6, 0), (w0, 60), (w0 + 4, 130), (w0 - 4, 200), (w0 - 10, h)]
    Rr = [(w1 - 2, 0), (w1 + 2, 50), (w1 - 4, 110), (w1 + 2, 180), (w1 + 12, h)]
    poly = Polygon(catmull(L, 6) + catmull(Rr, 6)[::-1])
    s = f'<path d="{rel(list(poly.exterior.coords)[:-1])}" class="uf" fill="currentColor" fill-opacity=".1"/>'
    s += brush(L, w=2, start=.02, end=.02) + brush(Rr, w=2.2, start=.02, end=.02)
    return s, poly


def nest(close=False):
    s, poly = trunk()
    if close:                                           # the card: only the part round the slit
        poly = poly.intersection(Polygon([(0, 46), (240, 46), (240, 168), (0, 168)]))
        d = rel(list(poly.simplify(.3).exterior.coords)[:-1])
        s = f'<path d="{d}" class="uf" fill="currentColor" fill-opacity=".1"/>'
    hole = P([(64, 62), (82, 74), (90, 104), (84, 136), (66, 148), (48, 136), (41, 104), (47, 74)])
    knot = hole.buffer(9)
    r = random.Random(4)
    bark = poly.difference(knot)
    for i in range(34):                                 # bark: short upright strokes, denser at the left
        x = 12 + 92 * r.random() ** 1.5
        y = r.uniform(4, 240)
        L = r.uniform(14, 34)
        q = [(x, y), (x + r.uniform(-2, 2), y + L / 2), (x + r.uniform(-1, 1), y + L)]
        if bark.contains(Point(q[0])) and bark.contains(Point(q[1])) and bark.contains(Point(q[2])):
            s += brush(q, w=1.1, wob=.3)
    s += f'<path d="{rel(list(knot.simplify(.3).exterior.coords)[:-1])}" {LINE} stroke-width="1.3"/>'
    s += f'<path d="{rel(list(hole.simplify(.3).exterior.coords)[:-1])}" class="uf" fill="currentColor" fill-opacity=".32"/>'
    s += hat(hole, angle=18, gap=4.2, w=.6)             # the mud wall
    for i in range(16):
        a, q = r.uniform(0, 6.28), r.uniform(.35, .95)
        s += f'<circle cx="{f(65.5 + 20 * q * math.cos(a))}" cy="{f(105 + 38 * q * math.sin(a))}" r="{f(r.uniform(.8, 1.9))}"/>'
    s += '<path d="M66 78 C72 86 72 120 66 132 C60 120 60 86 66 78z" fill="#33312c" stroke="currentColor" stroke-width="1"/>'
    # her bill tip in the slit
    tip = [(66, 100), (78, 98), (95, 104), (101, 111), (88, 109), (66, 112)]
    s += f'<path d="{rel(loop(tip, 5))}" fill="#fff"/>' + fill(tip, .14, 5) + edge(tip, 1.1, n=5) + brush([(68, 107), (84, 105), (98, 110)], w=.9, wob=0)
    if close:
        return s + head(T(190, 82, .62), .62) + fig(126, 88, 8)
    # branch and male
    s += brush([(108, 206), (150, 196), (214, 199), (300, 191), (376, 195)], w=11, start=.02, end=.5, wob=.3)
    for x, y, a in ((364, 190, -14), (372, 196, 34)):
        s += leaf(x, y, a, 20)
    s += perched(186, 76, .56)
    s += feet(206, 190, .9)
    s += fig(125, 79, 8)
    return svg(386, 262, 'A tree trunk with a hole walled up except for a narrow slit. The tip of the female hornbill’s bill shows in the slit. Outside, on a branch, the male holds out a golden fig in his bill', s)


# ---------- 2. the seed travels ----------
def flying(x, y, k):
    """Facing left, wings up and back."""
    t = T(x, y, k)
    tail = [(150, 4), (240, -6), (292, 2), (290, 20), (236, 22), (150, 18)]
    band = [(226, -6), (254, -4), (254, 22), (226, 22)]
    body = [(8, 6), (50, -10), (100, -12), (158, 4), (150, 22), (96, 32), (46, 28), (12, 20)]
    wing = [(46, -4), (58, -60), (96, -116), (148, -142), (164, -136), (156, -110), (160, -92), (146, -72), (146, -52), (126, -32), (122, -6)]
    far = [(40, -6), (28, -60), (38, -110), (64, -134), (74, -120), (78, -80), (84, -30)]
    bar = [(56, -56), (92, -66), (138, -72), (146, -58), (96, -46), (58, -38)]
    neck = [(-4, -14), (20, -12), (40, -8), (40, 26), (14, 22), (-6, 12)]
    s = fill(t(far), .4) + edge(t(far), .9) + fill(t(tail), .08) + edge(t(tail), 1) + fill(t(band), .85, 2)
    s += fill(t(body), .72) + edge(t(body), 1.1) + fill(t(wing), .78) + edge(t(wing), 1.1)
    s += f'<path d="{rel(loop(t(bar), 4))}" fill="#fff" fill-opacity=".85"/>'
    s += fill(t(neck), .1) + edge(t(neck), .9)
    h = lambda p: t([(a * .62, b * .62 - 2) for a, b in p])
    for pts, o in ((FACE, .85), (LOWER, .08), (BILL, .14), (CASQUE, .3)):
        s += fill(h(pts), o) + edge(h(pts), 1)
    ex, ey = h([(0, 0)])[0]
    return s + f'<circle cx="{f(ex)}" cy="{f(ey)}" r="1.8" fill="#fff"/>'


def figtree(x, base, k=1.0, fruit=True):
    r = random.Random(3)
    s = brush([(x - 2, base), (x - 4, base - 30 * k), (x, base - 62 * k)], w=9 * k, start=.02, end=.3)
    s += brush([(x - 2, base - 38 * k), (x + 16 * k, base - 62 * k)], w=4 * k, start=.02) + brush([(x - 3, base - 34 * k), (x - 20 * k, base - 60 * k)], w=4 * k, start=.02)
    blobs = [Point(x + a * k, base - b * k).buffer(c * k, 10) for a, b, c in ((-22, 66, 17), (0, 80, 21), (22, 68, 17), (0, 62, 18))]
    g = unary_union(blobs)
    d = rel(list(g.simplify(.4).exterior.coords)[:-1])
    s += f'<path d="{d}" class="uf" fill="currentColor" fill-opacity=".28"/><path d="{d}" {LINE} stroke-width="1.1"/>'
    s += hat(g.intersection(g.buffer(0)).intersection(Polygon([(x - 60 * k, base - 62 * k), (x + 60 * k, base - 62 * k), (x + 60 * k, base), (x - 60 * k, base)])), angle=35, gap=3.4, w=.6)
    if fruit:
        for a, b in ((-26, 74), (-10, 90), (8, 72), (24, 78), (-14, 62), (14, 92)):
            s += f'<circle cx="{f(x + a * k)}" cy="{f(base - b * k)}" r="{f(3.4 * k)}" fill="{GOLD}" stroke="currentColor" stroke-width=".7"/>'
    return s


def seed():
    ink.R.seed(8)
    g = 158
    s = f'<path d="M6 {g} H334" {LINE} stroke-width="1"/>'
    a = figtree(290, g, 1.0)
    b = flying(132, 56, .36)
    b += f'<path d="M262 74 C250 62 246 58 240 58" fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>'
    c = f'<path d="M112 66 C84 76 58 100 50 {g - 6}" fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/>'
    c += f'<ellipse cx="48" cy="{g + 7}" rx="4.6" ry="3.4" fill="{GOLD}" stroke="currentColor" stroke-width=".8"/>'
    c += brush([(48, g + 4), (47, g - 14), (49, g - 32)], w=2.2, start=.02) + leaf(48, g - 18, -150, 15) + leaf(48, g - 20, -30, 15) + leaf(49, g - 30, -120, 15) + leaf(49, g - 30, -62, 15)
    t = lambda k, x, w: f'<g data-step="{k}"><text x="{x}" y="186" text-anchor="middle" font-size="12">{w}</text></g>'
    return svg(340, 196, 'On the right a fig tree with golden figs, in the middle a hornbill flying left, on the left a seedling growing from a dropped golden seed',
               s + f'<g data-step="1">{a}</g><g data-step="2">{b}</g><g data-step="3">{c}</g>' + t(1, 290, 'eats the fig') + t(2, 172, 'flies far') + t(3, 54, 'a new tree'))


# ---------- 3. the casque, cut open ----------
def casque():
    k = 1.5
    t = T(176, 82, k)
    s = head(t, k)
    # cut window: outline of the casque shrunk, filled light, with thin struts
    c = P(t(CASQUE)).buffer(-5)
    d = rel(list(c.simplify(.3).exterior.coords)[:-1])
    s += f'<path d="{d}" fill="#fff"/><path d="{d}" {LINE} stroke-width="1.1"/>'
    ink.R.seed(2)
    s += f'<g fill="none" stroke="#33312c">{hatch(c, angle=62, gap=13, w=.9, jitter=2)}{hatch(c, angle=-24, gap=17, w=.9, jitter=2)}</g>'
    s += f'<path d="M224 43 L262 27" {LINE} stroke-width=".9"/><text x="266" y="20" font-size="13">mostly</text><text x="266" y="36" font-size="13">air</text>'
    return svg(320, 190, 'The head of a great hornbill with the casque on its bill cut open: inside are only thin struts and air', s)


# ---------- 4. ten texts, four, three, three ----------
def mini_nest(x, y):
    o = P([(x, y - 21), (x + 13, y - 12), (x + 15, y + 2), (x + 10, y + 16), (x, y + 20), (x - 10, y + 16), (x - 15, y + 2), (x - 13, y - 12)])
    d = rel(list(o.simplify(.2).exterior.coords)[:-1])
    return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity=".3"/><path d="{d}" {LINE} stroke-width="1.2"/><path d="M{x} {y - 13} C{x + 5} {y - 6} {x + 5} {y + 8} {x} {y + 13} C{x - 5} {y + 8} {x - 5} {y - 6} {x} {y - 13}z" fill="#33312c" stroke="currentColor" stroke-width=".8"/><circle cx="{x}" cy="{y}" r="3" fill="{GOLD}"/>'


def mini_head(x, y):
    t = T(x, y, .42)
    s = ''
    for pts, o in ((FACE, .85), (LOWER, .08), (BILL, .14), (CASQUE, .3)):
        s += fill(t(pts), o) + edge(t(pts), 1)
    ex, ey = t([(0, 0)])[0]
    return s + f'<circle cx="{f(ex)}" cy="{f(ey)}" r="2" fill="#fff"/>'


def mini_seed(x, y):
    return f'<ellipse cx="{x}" cy="{y + 15}" rx="4.6" ry="3.4" fill="{GOLD}" stroke="currentColor" stroke-width=".8"/>' + \
        brush([(x, y + 12), (x - 1, y), (x + 1, y - 12)], w=2, start=.02) + leaf(x, y - 1, -150, 14) + leaf(x, y - 3, -30, 14) + leaf(x + 1, y - 10, -118, 13) + leaf(x + 1, y - 10, -62, 13)


def team():
    s = f'<rect x="6" y="6" width="328" height="282" rx="4" {LINE} stroke-width="1"/><path d="M6 196 H334 M110 288 V262 H230 V288" {LINE} stroke-width=".8" stroke-dasharray="4 4"/>'
    for x in (62, 170, 278):
        s += mini_seed(x, 42)
    for x in (68, 176, 284):
        s += mini_head(x, 132)
    for x in (46, 128, 212, 294):
        s += mini_nest(x, 222)
    for y, w in ((84, 'seed: 3 texts'), (176, 'casque: 3 texts'), (277, 'nest: 4 texts')):
        s += f'<text x="170" y="{y}" text-anchor="middle" font-size="13">{w}</text>'
    return svg(340, 294, 'Ten texts set out like a football team: three seedlings in front, three hornbill heads in the middle, four nests at the back', s)


# ---------- cards ----------
def name():
    s = head(T(128, 58, .9), .9)
    s += '<text x="120" y="150" text-anchor="middle" font-size="19">horn + bill</text>'
    return svg(240, 166, 'The head of a great hornbill above the words horn plus bill', s)


def slit():
    return f'<svg viewBox="0 40 228 134" role="img" aria-label="Close view of the walled nest: her bill tip in the slit, his bill holding out a golden fig" fill="currentColor" stroke="none">{nest(True)}</svg>'


def kinds():
    s = ''
    rows = [('memoir', 1), ('true adventure', 1), ('feature article', 1), ('science fiction', 1), ('travelogue', 1), ('poems', 5)]
    for i, (w, n) in enumerate(rows):
        y = 20 + 23 * i
        s += f'<text x="116" y="{y + 4}" text-anchor="end" font-size="13">{w}</text>'
        for j in range(n):
            s += f'<circle cx="{136 + 20 * j}" cy="{y}" r="7.5" class="uf" fill="currentColor" fill-opacity="{.75 if n == 1 else .3}"/>'
    return svg(240, 156, 'One memoir, one true adventure, one feature article, one science fiction story, one travelogue and five poems', s)


def photo():
    ink.R.seed(6)
    s = f'<rect x="30" y="12" width="180" height="112" {LINE} stroke-width="1.4"/><rect x="40" y="22" width="160" height="92" class="uf" fill="currentColor" fill-opacity=".08" stroke="none"/><rect x="40" y="22" width="160" height="92" {LINE} stroke-width=".8"/>'
    s += brush([(40, 60), (90, 58), (150, 61), (200, 59)], w=1.1, start=.02, end=.02)
    for y in (70, 80, 90, 100):
        x = 44 + (y % 7) * 2
        while x < 176:
            L = ink.R.uniform(10, 22)
            s += brush([(x, y), (x + L / 2, y + 1.4), (x + L, y)], w=.9)
            x += L + ink.R.uniform(6, 14)
    for x, h in ((92, 34), (120, 46), (148, 35)):
        b = 98
        dress = [(x - 3, b - h + 11), (x + 3, b - h + 11), (x + 10, b - 9), (x, b - 7), (x - 10, b - 9)]
        s += f'<path d="{rel(loop(dress, 3))}" fill="#fff"/>' + fill(dress, .6, 3) + edge(dress, 1, n=3)
        s += f'<circle cx="{x}" cy="{b - h + 5}" r="5.4" fill="#fff" stroke="currentColor" stroke-width="1"/>'
        s += f'<path d="M{x - 5.6} {b - h + 7} q-1 -9 5.6 -9 q6.6 0 5.6 9 q-2 -5 -5.6 -5 q-3.6 0 -5.6 5z"/>'
        s += brush([(x - 3, b - 9), (x - 3, b)], w=2, wob=0) + brush([(x + 3, b - 9), (x + 3, b)], w=2, wob=0)
    s += brush([(96, 78), (105, 77), (114, 74)], w=2, wob=0) + brush([(126, 74), (135, 77), (144, 78)], w=2, wob=0)
    for x in (54, 86, 118, 150, 182):                   # sparrows below
        y = 150
        o = [(x - 11, y - 5), (x - 6, y - 10), (x, y - 9), (x + 8, y - 3), (x + 16, y - 2), (x + 8, y + 2), (x, y + 4), (x - 7, y + 1)]
        s += fill(o, .5, 4) + edge(o, 1, n=4) + f'<path d="M{x - 10} {y - 6} l-5 2 l5 1z"/><circle cx="{x - 6}" cy="{y - 6}" r="1"/>'
        s += brush([(x, y + 3), (x - 1, y + 9)], w=1.1, wob=0) + brush([(x + 3, y + 3), (x + 3, y + 9)], w=1.1, wob=0)
    return svg(240, 166, 'An old photograph of three girls holding hands at the edge of the sea; below it a row of five sparrows, silent', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (nest, seed, casque, team, name, slit, kinds, photo):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
