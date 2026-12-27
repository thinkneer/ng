"""Drawings for Class 12 English Core, About the book: Vistas (CLAUDE.md §4c).
python3 scripts/art/vistas-about.py <out folder> writes closer, avenue, six, name and one .svg per text."""
import math, os, random, sys
from shapely.geometry import LineString, Point, Polygon
import ink
from ink import brush, catmull, f, hatch, rel

GOLD = '#E0B400'
INK = 'fill="none" stroke="currentColor"'


def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none">{body}</svg>'


def tint(pts, o=0.3, smooth=0):
    p = catmull(pts + [pts[0]], smooth) if smooth else pts
    return f'<path d="{rel(p)}" class="uf" fill="currentColor" fill-opacity="{o}"/>'


def edge(pts, w=1.3, close=False, colour='currentColor', smooth=0):
    p = catmull(pts, smooth) if smooth else pts
    return f'<path d="{rel(p, close)}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def hat(poly, **k):
    return f'<g {INK}>{hatch(poly, **k)}</g>'


# ---------- the plan: an eye walks up to a window ----------
def closer():
    """Seen from above. Wall at y=170 with an opening 36 wide; trees stand in rows beyond it."""
    wy, a, b = 150, 152, 188
    trees = [(x, y) for y in (28, 62, 96) for x in range(26, 330, 32)]
    out = ''
    for k, ey in ((1, 262), (2, 196), (3, 165)):
        e = (170, ey)
        top = 8
        lx = e[0] + (a - e[0]) * (ey - top) / (ey - wy)
        rx = e[0] + (b - e[0]) * (ey - top) / (ey - wy)
        if lx < 6:
            t = (e[0] - 6) / (e[0] - a)
            pl = [(6, ey - (ey - wy) * t), (6, top)]
            pr = [(334, top), (334, ey - (ey - wy) * t)]
        else:
            pl, pr = [(lx, top)], [(rx, top)]
        cone = [e] + pl + pr
        P = Polygon(cone)
        s = tint(cone, 0.16)
        seen = 0
        for x, y in trees:
            if P.contains(Point(x, y)):
                seen += 1
                s += f'<circle cx="{x}" cy="{y}" r="8.5" class="uf" fill="currentColor" fill-opacity="0.75"/>'
        s += f'<circle cx="170" cy="{ey}" r="6.5" fill="{GOLD}"/><circle cx="170" cy="{ey - 2}" r="2.4" fill="currentColor"/>'
        s += f'<text x="188" y="{ey + 5 if k < 3 else 176}" font-size="13">{seen} trees</text>'
        out += f'<g data-step="{k}">{s}</g>'
    # the earlier cones stay on screen, so the view is seen to widen
    base = ''.join(f'<circle cx="{x}" cy="{y}" r="8.5" {INK} stroke-width="1"/>' for x, y in trees)
    base += f'<path d="M6 {wy - 4} H{a} V{wy + 4} H6 Z M{b} {wy - 4} H334 V{wy + 4} H{b} Z"/>'
    base += '<text x="14" y="176" font-size="12">the wall</text>'
    return base, out


# ---------- the avenue seen through a window ----------
def tree(x, base, h, seed):
    """A tall lopped tree: bare trunk, a small loose crown."""
    r = random.Random(seed)
    w = h * .028
    s = brush([(x - w * .6, base), (x + w * r.uniform(-1, 1), base - h * .45), (x, base - h * .8)], w=max(1, h * .042), start=0.02, end=0.4, wob=0.15)
    crown = []
    for i in range(11):
        t = 2 * math.pi * i / 11
        q = r.uniform(.82, 1.15)
        crown.append((x + math.cos(t) * h * .13 * q, base - h * .82 + math.sin(t) * h * .2 * q))
    s += tint(crown, .38, 5) + edge(crown + [crown[0]], max(.6, h * .008), smooth=5)
    P = Polygon(catmull(crown + [crown[0]], 5)).buffer(0)
    if h > 40:
        s += hat(P.intersection(Polygon([(x + h * .02, 0), (x + h, 0), (x + h, base), (x + h * .02, base)])), angle=60, gap=max(2.4, h * .028), w=.6)
    return s


def avenue(x0=30, y0=16, w=280, h=190, seed=4):
    ink.R.seed(seed)
    vx, vy = x0 + w / 2, y0 + h * .64
    b = y0 + h
    s = tint([(x0, vy), (x0 + w, vy), (x0 + w, b), (x0, b)], .1)
    s += edge([(x0, vy), (x0 + w, vy)], .8)
    road = [(vx - 2, vy), (vx + 2, vy), (vx + w * .3, b), (vx - w * .3, b)]
    s += f'<path d="{rel(road)}" fill="{GOLD}" fill-opacity="0.28"/>'
    s += edge([road[0], road[3]], 1) + edge([road[1], road[2]], 1)
    for i in range(7):                                  # wheel ruts
        t0, t1 = .2 + .115 * i, .2 + .115 * i + .07
        for k in (-.1, .1):
            s += brush([(vx + w * k * t0, vy + (b - vy) * t0), (vx + w * k * t1, vy + (b - vy) * t1)], w=.5 + t0, wob=.1)
    ks = [.075, .115, .175, .27, .42, .66]
    for i, k in enumerate(ks):                          # far to near, spacing shrinks with distance
        for side in (-1, 1):
            s += tree(vx + side * w * .47 * k * 1.28, vy + (b - vy) * k, h * .92 * k, 10 * i + side)
    # the far point: a small house with a lit window, standing where the road ends
    s += f'<path d="M{f(vx - 5)} {f(vy)} v-6 l5 -5 l5 5 v6 z"/><rect x="{f(vx - 1.6)}" y="{f(vy - 5.4)}" width="3.2" height="3.4" fill="{GOLD}"/>'
    # birds
    for x, y in ((vx - 20, y0 + 26), (vx + 12, y0 + 18), (vx + 26, y0 + 32)):
        s += brush([(x - 6, y - 2), (x - 2, y - 3), (x, y), (x + 3, y - 4), (x + 7, y - 2)], w=1.1, wob=0)
    return s


def frame(x, y, w, h, t=6, sill=7, lip=5):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {INK} stroke-width="1.4"/>'
    s += f'<rect x="{x - t}" y="{y - t}" width="{w + 2 * t}" height="{h + 2 * t}" {INK} stroke-width="1.4"/>'
    s += f'<path d="M{x - t - lip} {y + h + t} h{w + 2 * (t + lip)} v{sill} h-{w + 2 * (t + lip)} z"/>'
    return s


def avenue_fig():
    return svg(340, 236, 'A window opens on a road between two rows of tall trees that lead to a small lit house far away',
               avenue() + frame(30, 16, 280, 190))


# ---------- six small scenes, each drawn in a 120 x 90 box ----------
def level():
    """A gaslit corridor of arches; an old engine at the far end."""
    ink.R.seed(5)
    vx, vy = 60, 50
    s = f'<ellipse cx="60" cy="50" rx="17" ry="17" fill="{GOLD}" fill-opacity="0.45"/>'
    def arch(k):
        w, top, bot = 58 * k, 48 * k, 38 * k
        return [(vx - w, vy + bot), (vx - w, vy - top * .35)] + \
               [(vx - w * math.cos(math.pi * i / 14), vy - top * .35 - top * .62 * math.sin(math.pi * i / 14)) for i in range(1, 14)] + \
               [(vx + w, vy - top * .35), (vx + w, vy + bot)]
    ks = [1, .7, .49, .34]
    big = Polygon(arch(1))
    s += tint(list(big.exterior.coords)[:-1], .1)
    for k0, k1 in zip(ks, ks[1:]):
        ring = Polygon(arch(k0)).difference(Polygon(arch(k1) ))
        if k0 < .75:
            s += hat(ring, angle=70, gap=3.2, w=.5)
    for k in ks:
        s += edge(arch(k), .6 + k)
    for sx in (-1, 1):
        s += edge([(vx + sx * 58, vy + 38), (vx + sx * 58 * .34, vy + 38 * .34)], .9)
        for k in (.84, .59):
            x, y = vx + sx * 52 * k, vy - 14 * k
            s += brush([(x + sx * 5 * k, y + 5 * k), (x, y + 4 * k)], w=1.4, wob=0)
            s += f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(2.6 * k)}" ry="{f(5 * k)}" fill="{GOLD}"/>'
    # engine, front view, with a funnel stack
    s += '<circle cx="60" cy="54" r="6.4"/><path d="M57.6 48 l-3 -9 h10.8 l-3 9 z M51 60.5 h18 l3 4 h-24 z"/><circle cx="60" cy="54" r="2.2" fill="#E0B400"/>'
    s += edge([(56, 64), (48, 88)], .9) + edge([(64, 64), (72, 88)], .9)
    for y, w in ((69, 6.6), (75, 8.4), (82, 10.4)):
        s += edge([(60 - w, y), (60 + w, y)], 1.1)
    return s


def tiger():
    """A rough wooden tiger with one gold sliver standing up from its back."""
    ink.R.seed(8)
    body = [(24, 36), (34, 33), (72, 34), (80, 25), (84, 19), (88, 24), (97, 24), (101, 19), (104, 26), (107, 36), (103, 44), (92, 46), (88, 56),
            (88, 76), (78, 76), (77, 60), (42, 60), (41, 76), (30, 76), (29, 58), (22, 48)]
    s = tint([(4, 76), (116, 76), (116, 90), (4, 90)], .1) + edge([(4, 76), (116, 76)], .9)
    s += tint(body, .4) + edge(body + [body[0]], 1.5)
    s += brush([(24, 40), (13, 38), (8, 27), (13, 17), (19, 19)], w=3.4, start=.1, end=.3, wob=.2)
    for x, top, bot in ((34, 33.5, 46), (43, 33.6, 49), (52, 33.7, 46), (61, 33.8, 49), (70, 34, 46)):
        s += brush([(x, top), (x + 2.4, (top + bot) / 2), (x + .6, bot)], w=3.4, start=.02, end=.7, wob=.2)
    for y0, xa, xb in ((64, 30, 37), (70, 30.5, 36), (64, 88, 81), (70, 88, 82)):
        s += brush([(xa, y0), (xb, y0 + 1)], w=2, start=.02, end=.7, wob=.1)
    for p in ([(83, 29), (87, 32)], [(103, 29), (99, 32)]):
        s += brush(p, w=2, start=.02, end=.6, wob=.1)
    s += '<circle cx="90" cy="34" r="1.6"/><circle cx="99" cy="34" r="1.6"/><path d="M92.5 38.5 h5 l-2.5 3 z"/>'
    for p in ([(26, 52), (40, 54), (52, 53)], [(56, 56), (68, 55), (80, 57)]):       # grain
        s += brush(p, w=.8, wob=.2)
    s += f'<path d="M55 34 L62 8 L59.6 34.4 Z" fill="{GOLD}" stroke="currentColor" stroke-width=".7"/>'
    return s


def ice():
    """An iceberg layered by the years, most of it under the water; one gold layer; a small ship."""
    ink.R.seed(11)
    top = [(38, 40), (44, 24), (54, 17), (60, 21), (69, 9), (79, 21), (86, 25), (95, 40)]
    low = [(95, 40), (104, 50), (99, 64), (86, 76), (70, 85), (56, 80), (41, 70), (32, 54), (38, 40)]
    whole = Polygon(top + low[1:-1])
    s = tint([(2, 40), (118, 40), (118, 90), (2, 90)], .2)
    s += f'<path d="{rel(top + low[1:-1])}" fill="var(--surface, #fff)" fill-opacity="0.55"/>'
    for i, y in enumerate((47, 53, 59, 65, 71, 77)):
        L = whole.intersection(LineString([(0, y), (60, y + 2.2), (120, y - 1)]))
        if L.is_empty:
            continue
        c = list(L.coords)
        if i == 3:
            s += edge(c, 3, colour=GOLD)
        else:
            s += brush([c[0], ((c[0][0] + c[-1][0]) / 2, y + 2), c[-1]], w=1, wob=.3)
    s += edge(top + low[1:-1] + [top[0]], 1.4)
    s += hat(Polygon([(69, 9), (79, 21), (86, 25), (95, 40), (76, 40), (72, 24)]), angle=65, gap=2.6, w=.6)
    s += edge([(2, 40), (38, 40)], 1) + edge([(95, 40), (118, 40)], 1)
    s += '<path d="M8 35 h20 l-3 5 h-14 z M13 31 h9 v4 h-9 z M16 26 h3 v5 h-3 z"/>'
    for x, y in ((8, 52), (14, 66), (106, 72), (18, 80)):
        s += brush([(x, y), (x + 4, y + 1), (x + 9, y)], w=.9, wob=.1)
    return s


def boat():
    """Dusk: a small boat, an island with pines, one light over the water."""
    ink.R.seed(3)
    s = tint([(2, 50), (118, 50), (118, 90), (2, 90)], .2)
    isl = [(66, 50), (74, 43), (86, 38), (99, 41), (110, 47), (116, 50)]
    s += tint(isl, .5) + edge(isl, 1.2, smooth=4)
    s += hat(Polygon([(88, 39), (99, 41), (110, 47), (114, 50), (92, 50)]), angle=60, gap=2.4, w=.6)
    for x, y, h in ((82, 40, 17), (89, 38.5, 24), (97, 41, 15)):
        s += brush([(x, y), (x + 1.4, y - h * .5), (x, y - h)], w=1.4, wob=.1)
        for k, L in ((.98, 4), (.78, 7), (.56, 9)):
            s += brush([(x - L, y - h * k + 2.4), (x, y - h * k - .6), (x + L, y - h * k + 2)], w=2.6, start=.5, end=.5, wob=.2)
    s += edge([(2, 50), (118, 50)], .9)
    for y, a, b in ((14, 8, 58), (22, 24, 72), (31, 4, 48), (58, 66, 112)):           # mist
        s += brush([(a, y), ((2 * a + b) / 3, y - 2.4), ((a + 2 * b) / 3, y + 2), (b, y - .6)], w=1.1, wob=.3)
    hull = [(16, 66), (24, 76), (50, 76), (60, 64)]
    s += f'<path d="{rel([(44, 60), (70, 46), (76, 52)])}" fill="{GOLD}" fill-opacity="0.55"/>'
    s += tint(hull, .6) + edge(hull, 1.5) + edge([(16, 66), (60, 64)], 1)
    s += '<circle cx="36" cy="52" r="3.6"/><path d="M30 66 c0 -8 2 -10 6 -10 c4 0 6 3 6 10 z"/>'
    s += brush([(38, 60), (44, 60)], w=2.4, wob=0) + f'<circle cx="45" cy="60" r="2" fill="{GOLD}"/>'
    for x, y in ((10, 82), (30, 84), (56, 82), (78, 74), (96, 80)):
        s += brush([(x, y), (x + 6, y + 1), (x + 12, y)], w=1, wob=.1)
    return s


def garden():
    """Mr Lamb's garden: an apple tree, a ladder against it, the open gate in the wall."""
    ink.R.seed(9)
    s = tint([(2, 74), (118, 74), (118, 90), (2, 90)], .16)
    s += '<g ' + INK + ' stroke-width=".8">'
    for i, y in enumerate((50, 56, 62, 68)):
        s += f'<path d="M2 {y} H16 M42 {y} H118"/>'
        for x in range(4 + 5 * (i % 2), 118, 11):
            if not 14 < x < 43:
                s += f'<path d="M{x} {y} v6"/>'
    s += '</g>' + edge([(2, 74), (118, 74)], 1)
    s += '<path d="M13 46 h4 v28 h-4 z M41 46 h4 v28 h-4 z"/>'
    gate = [(17, 49), (4, 54), (4, 80), (17, 73)]                                   # swung open towards us
    s += f'<path d="{rel(gate)}" fill="{GOLD}" fill-opacity="0.35"/>' + edge(gate + [gate[0]], 1.2)
    s += edge([(8.3, 52.3), (8.3, 77.7)], .9) + edge([(12.7, 50.7), (12.7, 75.3)], .9)
    trunk = [(82, 76), (84, 60), (81, 44), (89, 44), (90, 60), (94, 76)]
    crown = [(56, 34), (60, 20), (73, 14), (84, 8), (99, 13), (111, 22), (114, 36), (103, 45), (90, 43), (78, 48), (64, 45)]
    P = Polygon(catmull(crown + [crown[0]], 6)).buffer(0)
    white = lambda p: f'<path d="{rel(p)}" fill="var(--surface, #fff)"/>'
    s += white(trunk) + white(list(P.exterior.coords)[:-1])
    s += f'<path d="{rel(trunk)}" fill-opacity=".85"/>' + tint(crown, .4, 6) + edge(crown + [crown[0]], 1.3, smooth=6)
    s += hat(P.intersection(Polygon([(84, 26), (120, 14), (120, 50), (84, 50)])), angle=55, gap=2.8, w=.6)
    for x, y in ((66, 27), (76, 37), (84, 20), (95, 34), (103, 24), (74, 21), (90, 27)):
        s += f'<circle cx="{x}" cy="{y}" r="2.7" fill="{GOLD}" stroke="currentColor" stroke-width=".6"/>'
    a, b = (56, 80), (76, 24)                                                       # ladder
    for d in (0, 8):
        s += edge([(a[0] + d, a[1]), (b[0] + d * .8, b[1])], 1.7)
    for i in range(1, 8):
        t = i / 8
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        s += edge([(x, y), (x + 8 - 1.6 * t, y)], 1.3)
    return s


def child():
    """Two memories: a braid and the shears; a packet carried by its string."""
    ink.R.seed(6)
    s = ''
    for i in range(6):                                                              # braid
        y = 12 + i * 9
        w = 6.4 - i * .35
        s += f'<g transform="translate(24 {f(y)})">' + tint([(-w, 0), (0, -4), (w, 1), (1, 8)], .6, 4) + edge([(-w, 0), (0, -4), (w, 1), (1, 8), (-w, 0)], 1, smooth=4) + '</g>'
        s += brush([(24 - w * .7, y + .5), (24.5, y + 5.6)], w=.9, wob=.1) + brush([(24 + w * .6, y), (25, y + 5)], w=.9, wob=.1)
    s += brush([(21, 66), (27, 66)], w=3, start=.1, end=.1, wob=0)
    for dx in (-3, 0, 3):
        s += brush([(24 + dx * .4, 66), (24 + dx, 78)], w=1.6, start=.05, end=.6, wob=.2)
    s += brush([(12, 5), (24, 9), (36, 5)], w=3, wob=.2)
    # shears closing on the braid
    for m in (1, -1):
        s += f'<path d="{rel([(34, 46), (14, 46 - 9 * m), (13, 46 - 11 * m), (36, 46 - 3 * m)])}"/>'
        s += edge([(34, 46), (45, 46 + 6 * m)], 2.2) + f'<ellipse cx="50" cy="{46 + 9 * m}" rx="6" ry="4.6" {INK} stroke-width="2"/>'
    s += '<circle cx="34.5" cy="46" r="1.7" class="uf"/>'
    s += edge([(63, 8), (63, 84)], .7)
    # hand from above, string, packet
    s += '<path d="M99 2 l12 6 c-2 6 -6 9 -11 11 l-6 6 c-2 1 -4 -1 -3 -3 l3 -5 l-7 5 c-2 1 -4 -1 -2 -3 z"/>'
    s += edge([(91, 23), (91, 50)], 1.8, colour=GOLD)
    p = [(75, 52), (90, 49), (107, 52), (109, 72), (92, 77), (74, 73)]
    s += tint(p, .3, 5) + edge(p + [p[0]], 1.4, smooth=5)
    s += edge([(91, 49), (91.5, 77)], 1.6, colour=GOLD) + edge([(74, 62), (91, 64), (109, 61)], 1.6, colour=GOLD, smooth=5)
    s += '<ellipse cx="98" cy="70" rx="5" ry="3" fill-opacity=".25"/><ellipse cx="82" cy="57" rx="4" ry="2.2" fill-opacity=".2"/>'
    return s


SCENES = {'level': (level, 'A gaslit corridor of arches with an old steam engine at the far end'),
          'tiger': (tiger, 'A rough wooden toy tiger with one sharp sliver standing up from its back'),
          'ice': (ice, 'A layered iceberg, most of it under the water, with a small ship beside it'),
          'boat': (boat, 'A man in a small boat shows a light near an island with pines, in mist'),
          'garden': (garden, 'A garden with an open gate and a ladder against an apple tree'),
          'child': (child, 'A braid with shears closing on it, and a packet carried by its string')}


def six():
    """Six windows, three pairs: time, power, a person."""
    cols = [('Time', ('level', 'ice')), ('Power', ('tiger', 'child')), ('A person', ('boat', 'garden'))]
    s = ''
    for i, (name, pair) in enumerate(cols):
        x = 14 + i * 109
        s += f'<text x="{x + 47}" y="18" font-size="14" text-anchor="middle">{name}</text>'
        for j, k in enumerate(pair):
            y = 32 + j * 98
            s += f'<g transform="translate({x} {y}) scale(.783)">{SCENES[k][0]()}</g>' + frame(x, y, 94, 70.5, 3, 4, 2)
    return svg(340, 222, 'Six windows in three pairs: time, power and a person', s)


def card(k):
    fn, lab = SCENES[k]
    return svg(240, 180, lab, f'<g transform="translate(24 12) scale(1.6)">{fn()}</g>' + frame(24, 12, 192, 144, 5, 6))


def name():
    s = edge([(16, 75), (34, 56), (56, 48), (78, 56), (96, 75), (78, 92), (56, 99), (34, 92), (16, 75)], 1.8, smooth=6)
    s += '<circle cx="56" cy="74" r="17" class="uf" fill="currentColor" fill-opacity=".45"/><circle cx="56" cy="74" r="8"/>'
    s += f'<circle cx="61" cy="69" r="2.8" fill="{GOLD}"/>'
    s += '<text x="56" y="126" font-size="13" text-anchor="middle">vedere: to see</text>'
    for i, (w, y) in enumerate((('vista', 26), ('video', 52), ('vision', 78), ('visit', 104), ('evidence', 130))):
        s += f'<path d="M102 {f(75 + (y - 78) * .12)} L150 {y - 4}" fill="none" stroke="{GOLD if i == 0 else "currentColor"}" stroke-width="{2.4 if i == 0 else 1}"/>'
        s += f'<text x="156" y="{y}" font-size="{16 if i == 0 else 14}">{w}</text>'
    return svg(240, 150, 'An eye with five words of seeing: vista, video, vision, visit, evidence', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    base, steps = closer()
    made = {'closer': svg(340, 280, 'Seen from above: as the eye walks up to an opening in a wall, more and more trees come into view', base + steps),
            'avenue': avenue_fig(), 'six': six(), 'name': name(), **{k: card(k) for k in SCENES}}
    for k, v in made.items():
        open(os.path.join(out, k + '.svg'), 'w').write(v)
        print(k, len(v))
