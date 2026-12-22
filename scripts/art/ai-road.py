"""The AI road (#/ai): two tiles that join at the same road width and slope, so the road grows by one tile per milestone.
  horizon.svg  fields, hills and the road running out of sight (always on top)
  village.svg  one milestone's stretch in the village; the stone itself is drawn by app/views/road.js at STONE
Picture brief. Moment: the first morning on a very long road, the walker still among the houses. Thought: it is far, and
it starts at my door. Details: a tiled house, a stone well under a banyan, palms by the fields. Symbol: the painted
kilometre stone of Indian highways. Gold: only the cap of that stone (drawn by the app).
Usage: pip install shapely; python3 scripts/art/ai-road.py            (writes content/class-ai/road/art/*.svg)"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union

W, VH, HH = 360, 300, 240      # width, village height, horizon height
AMP, HALF, K = 58, 37, 2 * math.pi / 300
S = 150                        # the horizon's flat land is this deep
STONE = Point(292, 176)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'class-ai', 'road', 'art')
rnd = random.Random(11)

def near(s): return 180 + AMP * math.sin(K * s), HALF
def far(s):
    t = min(1, s / S)
    a = AMP * (1 - t) ** 1.15
    return 180 + a * math.sin(K * s / (1 - 0.86 * t)) + 34 * t * t, HALF * (1 - t) ** 1.25 + 0.7

def edges(fn, h, n, top):
    """Left and right edge of the road, square to its direction, from the tile's foot up to s = top."""
    L, Rr, C = [], [], []
    for i in range(n + 1):
        s = top * i / n
        (x, w), (x2, _) = fn(s), fn(s + 0.5)
        L.append((x - w, h - s)); Rr.append((x + w, h - s)); C.append((x, h - s))
    return L, Rr, C

def ink_road(out, fn, h, top, n=60):
    L, Rr, C = edges(fn, h, n, top)
    road = Polygon(L + Rr[::-1])
    for e in (L, Rr): out.append(brush(e, w=2.0 if fn is near else 1.5, start=0 if fn is near else 0.01, end=0 if fn is near else 0.6, wob=0, smooth=False))
    d, s = [], 6
    while s < top - 4:            # the painted middle line, shorter as it goes away
        k = fn(s)[1] / HALF
        a, b = s, min(top, s + 15 * k)
        (x0, _), (x1, _) = fn(a), fn(b)
        if k > 0.06: d.append(dash_d(x0, h - a, x1, h - b, 2.6 * k + 0.3))
        s += max(3, 30 * k)
    out.append(f'<path opacity=".6" d="{"".join(d)}"/>')
    return road

def tuft(out, x, y, k=1):
    for a in (-0.5, -0.1, 0.35): out.append(brush([(x, y), (x + a * 5 * k, y - 4 * k), (x + a * 9 * k, y - 7 * k)], w=0.8 * k, start=0.05, end=0.8, wob=0))

def palm(out, x, y, h, lean):
    top = (x + lean, y - h)
    out.append(brush([(x, y), (x + lean * 0.25, y - h * 0.5), top], w=2.6 * h / 80, start=0.05, end=0.3, wob=0.2))
    for i in range(6):            # rings on the trunk
        t = 0.15 + i * 0.13
        cx = x + lean * t * t * 0.9; cy = y - h * t
        out.append(line([(cx - 2, cy), (cx + 2, cy - 0.8)], w=0.5))
    r = h * 0.36
    for a in (-168, -140, -105, -70, -38, -10, 14, 168):
        q = math.radians(a)
        tip = (top[0] + r * math.cos(q), top[1] + r * math.sin(q) * 0.72 + r * 0.32)
        mid = (top[0] + r * 0.55 * math.cos(q), top[1] + r * 0.6 * math.sin(q) - r * 0.06)
        rib = catmull([top, mid, tip], 7)
        out.append(brush([top, mid, tip], w=1.1, start=0.05, end=0.7, wob=0))
        for j in range(2, len(rib) - 1):
            bx, by = rib[j]; ll = r * 0.26 * (1 - j / len(rib) * 0.6)
            out.append(brush([(bx, by), (bx + 0.25 * ll * math.cos(q), by + ll * 0.6), (bx + 0.3 * ll * math.cos(q), by + ll)], w=0.65, start=0.1, end=0.8, wob=0))

def tree(out, x, y, h, spread):
    """A banyan: a broad crown of short leaf strokes, a thick trunk, hanging roots."""
    crown = unary_union([Point(x + dx * spread, y - h + dy * h).buffer(r * spread) for dx, dy, r in ((-0.55, 0.16, .38), (-0.2, -0.02, .46), (0.22, 0.0, .46), (0.6, 0.17, .36), (0, 0.18, .5))])
    c = list(crown.exterior.coords)
    L = crown.exterior.length
    for i in range(int(L / 7)):                 # a scalloped edge, never one even outline
        a, m, b = (crown.exterior.interpolate(i * 7 + o) for o in (0, 3.6, 7.4))
        nx, ny = m.x - x, m.y - (y - h * 0.9); d = math.hypot(nx, ny)
        out.append(brush([(a.x, a.y), (m.x + nx / d * 2.4, m.y + ny / d * 2.4), (b.x, b.y)], w=rnd.uniform(0.9, 1.5), wob=0))
    low = crown.intersection(box(x - 200, y - h * 0.93, x + 200, y))
    out.append(hatch(low, angle=28, gap=3.0, w=0.6))
    out.append(hatch(low.intersection(Point(x + spread * 0.4, y - h * 0.62).buffer(spread * 0.62)), angle=-38, gap=3.2, w=0.55))
    b = crown.bounds[3]
    for dx, w in ((-5, 2.2), (4, 2.4)): out.append(brush([(x + dx * 0.7, b - 3), (x + dx, y - h * 0.2), (x + dx * 2.1, y)], w=w, start=0.05, end=0.2, wob=0.2))
    out.append(hatch(Polygon([(x, b - 3), (x + 4, b - 3), (x + 8, y - 1), (x, y - 1)]), angle=80, gap=1.8, w=0.6))
    for dx in (-0.6, -0.42, 0.45, 0.66): out.append(brush([(x + dx * spread, b - 7), (x + dx * spread + 1, b + h * 0.16)], w=0.8, wob=0.4))

def house(out, x, y, k):
    """A tiled house in three-quarter view, a door open to the road."""
    P = lambda *q: [(x + a * k, y + b * k) for a, b in q]
    for q in (P((0, 0), (0, -30)), P((44, 6), (44, -26)), P((0, 0), (44, 6)), P((44, 6), (70, -4)), P((70, -4), (70, -30))): out.append(brush(q, w=1.4, start=0.05, end=0.1, wob=0.15))
    roof = Polygon(P((-7, -27), (14, -54), (62, -50), (51, -20)))
    out.append(brush(P((-7, -27), (14, -54), (62, -50), (76, -31)), w=1.8, start=0.03, end=0.1, wob=0.1, smooth=False))
    out.append(brush(P((-7, -27), (22, -23), (51, -20)), w=2.0, start=0.05, end=0.05, wob=0.2))
    out.append(brush(P((51, -20), (62, -50)), w=1.2, wob=0.1)); out.append(brush(P((51, -20), (76, -31)), w=1.5, wob=0.1))
    for i in range(1, 10):        # rows of tiles running down the roof
        t = i / 10
        out.append(line(P((14 + 48 * t, -54 + 4 * t), (-7 + 58 * t, -27 + 7 * t)), w=0.6, wob=0.2))
    for t in (0.35, 0.68): out.append(line(P((14 - 21 * t, -54 + 27 * t), (62 - 11 * t, -50 + 30 * t)), w=0.6, wob=0.3))
    out.append(hatch(Polygon(P((44, 6), (70, -4), (70, -30), (51, -21), (44, -22))), angle=62, gap=2.4, w=0.6))
    door = Polygon(P((14, 2), (14, -17), (25, -15.5), (25, 3.6)))
    out.append(hatch(door, angle=84, gap=1.5, w=0.7)); out.append(hatch(door, angle=5, gap=2.2, w=0.5))
    out.append(brush(P((12, -18.4), (27, -16.4)), w=1.2, wob=0))
    out.append(brush(P((33, -16), (39, -15.2), (39, -8), (33, -8.8), (33, -16)), w=0.9, wob=0, smooth=False))
    for a, b in ((9, 4), (27, 6.5)): out.append(brush(P((a, b), (a + 9, b + 1.2)), w=0.9))

def well(out, x, y, k):
    P = lambda *q: [(x + a * k, y + b * k) for a, b in q]
    ring = [(x + 15 * k * math.cos(a), y - 11 * k + 5 * k * math.sin(a)) for a in [i * math.pi / 14 for i in range(29)]]
    out.append(brush(ring, w=1.4, start=0.03, end=0.03, wob=0.1, smooth=False))
    out.append(hatch(Polygon(ring).buffer(-1.6 * k), angle=8, gap=1.7, w=0.65))
    out.append(brush(P((-15, -11), (-15, 2), (-6, 6), (6, 6), (15, 2), (15, -11)), w=1.4, start=0.05, end=0.05, wob=0.1))
    for a, b, c in ((-12, -1, 9), (0, 0.5, 11), (-8, 3.4, 7), (4, 3.6, 7), (-14, -5, 6), (6, -3.6, 8)): out.append(line(P((a, b), (a + c, b + 0.4)), w=0.6))
    for a in (-16, 16): out.append(brush(P((a, 0), (a * 0.98, -34)), w=1.5, start=0.05, end=0.1, wob=0.2))
    out.append(brush(P((-20, -33), (20, -34)), w=1.6, start=0.1, end=0.1)); out.append(line(P((2, -33), (2, -14)), w=0.7))

def field(out, quad, rows):
    (a, b, c, d) = quad           # far-left, far-right, near-right, near-left
    for i in range(rows):
        t = i / (rows - 1)
        p, q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (d[0] + (c[0] - d[0]) * t, d[1] + (c[1] - d[1]) * t)
        out.append(brush([p, ((p[0] + q[0]) / 2 + 2, (p[1] + q[1]) / 2), q], w=0.9, start=0.3, end=0.3, wob=0.6))
        for j in range(5):
            u = (j + 0.5) / 5; k = 0.35 + 0.5 * u
            tuft(out, p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, k)

def shade(out, road, fn, h, n, side):
    """Grass along the verge."""
    for _ in range(n):
        s = rnd.uniform(6, h - 6); x, w = fn(s); sd = rnd.choice(side)
        tuft(out, x + sd * (w + rnd.uniform(6, 13)), h - s, rnd.uniform(0.5, 0.85))

def village():
    out = []
    road = ink_road(out, near, VH, VH)
    # lower half: the road swings right, so the houses stand on its left; upper half the other way round
    tree(out, 62, 236, 84, 46); well(out, 118, 262, 0.62)
    house(out, 246, 74, 1.12)
    field(out, ((14, 24), (72, 14), (84, 92), (8, 112)), 5)
    palm(out, 20, 294, 62, 8); palm(out, 44, 297, 46, 5)
    field(out, ((300, 232), (352, 226), (356, 292), (268, 296)), 5)
    shade(out, road, near, VH, 16, (-1, 1))
    return svg(W, VH, 'A road through a village: a banyan and a well on one side, a tiled house, palms and fields on the other', out)

def ridge(pts, out, w, gap, angle, base):
    c = catmull(pts, 8)
    out.append(brush(pts, w=w, start=0.08, end=0.08, wob=0.3, n=8))
    body = Polygon(c + [(c[-1][0], base), (c[0][0], base)])
    # shadow only on the slopes that fall to the right
    for i in range(1, len(pts) - 1):
        if pts[i][1] < pts[i - 1][1] and pts[i][1] < pts[i + 1][1]:
            x, y = pts[i]; x2, y2 = pts[i + 1]
            out.append(hatch(Polygon([(x, y), (x2, y2), (x2 - 6, y2 + 12), (x + (x2 - x) * 0.25, y + (y2 - y) * 0.8)]).buffer(0).intersection(body), angle=angle, gap=gap, w=0.55))

def horizon():
    out = []
    base = HH - S
    ridge([(-4, 78), (40, 60), (84, 34), (120, 58), (152, 70)], out, 1.5, 2.8, 58, base)
    ridge([(214, 74), (250, 52), (286, 26), (330, 56), (364, 66)], out, 1.5, 2.8, 58, base)
    ridge([(158, 72), (180, 62), (202, 66), (216, 74)], out, 0.8, 4, 58, base)
    sun = [(184 + 17 * math.cos(a), 58 + 17 * math.sin(a)) for a in [math.radians(d) for d in range(172, 384, 10)]]
    out.append(brush(sun, w=1.3, start=0.15, end=0.15, wob=0.1, smooth=False))
    for x0, y0, L in ((118, 20, 46), (244, 12, 62), (24, 26, 34)): out.append(brush([(x0, y0), (x0 + L * .4, y0 - 1.4), (x0 + L, y0 + .3)], w=0.7, start=0.5, end=0.5))
    for x, y, k in ((160, 24, 1), (171, 19, .8), (150, 17, .7)): out.append(brush([(x - 5 * k, y - 2 * k), (x - 2 * k, y - 3 * k), (x, y), (x + 2 * k, y - 3 * k), (x + 5 * k, y - 2 * k)], w=0.9, wob=0))
    out.append(brush([(-4, base), (60, base + 1), (130, base - 0.6), (206, base)], w=0.9, start=0.1, end=0.3)); out.append(brush([(222, base), (290, base + 0.8), (364, base - 0.4)], w=0.9, start=0.3, end=0.1))
    road = ink_road(out, far, HH, S - 1, 90)
    keep = road.buffer(5)
    # hedges between the fields, closer together with distance
    for t, k in ((0.1, .3), (0.24, .45), (0.45, .7), (0.74, 1)):
        y = base + S * t
        for x0, x1 in ((-4, 364),):
            seg = LineString([(x0 + i * 8, y + 2.2 * k * math.sin(i * 0.5 + t * 9)) for i in range(47)]).difference(keep)
            for g in _parts(seg): 
                if g.length > 14: out.append(brush(list(g.coords), w=0.9 * k + 0.3, start=0.2, end=0.2, wob=0.2, smooth=False))
    for x, t, k in ((36, .24, .42), (58, .24, .36), (318, .24, .4), (340, .45, .6), (20, .45, .66), (296, .1, .26), (100, .1, .24), (312, .74, .8), (30, .76, .9)):
        y = base + S * t; r = 11 * k
        c = [(x + r * math.cos(a) * 1.15, y - r * 1.5 + r * math.sin(a)) for a in [i * math.pi / 7 for i in range(15)]]
        if Polygon(c).intersects(keep): continue
        out.append(brush(c, w=1.2 * k + 0.2, start=0.05, end=0.05, wob=0.4)); out.append(hatch(Polygon(c).intersection(box(x - 1, 0, x + 40, 400)), angle=58, gap=1.9, w=0.55)); out.append(brush([(x, y - r * 0.6), (x, y + 1)], w=1.5 * k, wob=0))
    for _ in range(12):
        s = rnd.uniform(4, 70); x, w = far(s); tuft(out, x + rnd.choice((-1, 1)) * (w + rnd.uniform(6, 14)), HH - s, 0.7 * (1 - s / S))
    return svg(W, HH, 'Fields and hills at sunrise, with the road running out of sight between them', out)

def _parts(g): return list(g.geoms) if hasattr(g, 'geoms') else [g]

for name, make in (('horizon', horizon), ('village', village)):
    s = make()
    with open(os.path.join(OUT, f'{name}.svg'), 'w') as fh: fh.write(s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1) + '\n')
    print(name, len(s) // 1024, 'KB')
