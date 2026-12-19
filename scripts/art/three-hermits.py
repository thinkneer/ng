import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

W, H = 600, 400
HZ = 150
out = []
rnd = random.Random(3)

# ---- hermits (built first: the sea and the moon path leave room for them) ----
def T(x0, y0, h, lean):
    return lambda u, v: (x0 + (u - lean * v) * h, y0 - v * h)

figs = []      # (shapes for exclusion)
fig_paths = []
hands = []     # (front shoulder, back shoulder) per figure

def offset(pts, d):
    c = catmull(pts, 6); out = []
    for i, (x, y) in enumerate(c):
        p = c[max(0, i - 1)]; q = c[min(len(c) - 1, i + 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy) or 1
        out.append((x - dy / n * d, y + dx / n * d))
    return out

def hermit(x0, y0, h, lean, kind):
    t = T(x0, y0, h, lean)
    P = lambda pts: [t(u, v) for u, v in pts]
    W1 = 1.5
    hx, hy = t(-0.03, 0.905); r = 0.062 * h
    # head: open arc over the crown, then the profile (facing left)
    arc = [(hx + r * math.cos(a), hy + r * 1.08 * math.sin(a)) for a in [math.radians(d) for d in range(195, 380, 15)]]
    fig_paths.append(brush(arc, w=1.2, wob=0.05))
    fig_paths.append(brush(P([(-0.085, 0.935), (-0.093, 0.912), (-0.108, 0.895), (-0.09, 0.886), (-0.09, 0.872)]), w=0.9, wob=0))
    fig_paths.append(brush(P([(-0.066, 0.918), (-0.06, 0.918)]), w=0.9, wob=0))
    # long white beard, blown back by the run
    for k in range(4):
        fig_paths.append(brush(P([(-0.088 + 0.012 * k, 0.87), (-0.07 + 0.01 * k, 0.8 - 0.01 * k), (-0.01 + 0.012 * k, 0.74 - 0.012 * k), (0.07 + 0.03 * k, 0.715 - 0.02 * k)]), w=0.75, wob=0.08))
    # hair streaming back
    for k in range(3):
        fig_paths.append(brush(P([(0.01, 0.955 - 0.025 * k), (0.1, 0.955 - 0.03 * k), (0.2 + 0.03 * k, 0.935 - 0.045 * k)]), w=0.7, wob=0.08))
    shapes = []
    def leg(pts, th=0.028):
        q = P(pts)
        fig_paths.append(brush(offset(q, th * h), w=1.1, start=0.2, end=0.1))
        fig_paths.append(brush(offset(q, -th * h), w=1.1, start=0.2, end=0.1))
        shapes.append(LineString(q).buffer(th * h + 2))
    def foot(pts):
        fig_paths.append(brush(P(pts), w=1.2, start=0.2, end=0.5))
    if kind == 'cassock':      # bent with age, a priest's cassock to the feet
        back = [(0.06, 0.81), (0.13, 0.6), (0.22, 0.32), (0.36, 0.1)]
        front = [(-0.07, 0.8), (-0.1, 0.52), (-0.09, 0.26), (-0.15, 0.07)]
        hem = [(-0.15, 0.07), (-0.03, 0.04), (0.08, 0.08), (0.2, 0.05), (0.36, 0.1)]
        folds = [[(0.0, 0.66), (0.04, 0.38), (0.1, 0.08)], [(0.1, 0.5), (0.2, 0.08)]]
        foot([(-0.13, 0.045), (-0.2, 0.012), (-0.25, 0.01)])
        foot([(0.2, 0.06), (0.28, 0.045), (0.31, 0.06)])
    elif kind == 'coat':       # a tattered peasant coat, belted, to the knee
        back = [(0.06, 0.81), (0.11, 0.62), (0.18, 0.45), (0.3, 0.33)]
        front = [(-0.07, 0.8), (-0.11, 0.6), (-0.1, 0.4), (-0.12, 0.33)]
        hem = [(-0.12, 0.33), (-0.04, 0.3), (0.04, 0.35), (0.12, 0.31), (0.2, 0.34), (0.3, 0.33)]
        folds = [[(-0.11, 0.58), (0.0, 0.575), (0.1, 0.6)], [(0.0, 0.56), (0.05, 0.42), (0.04, 0.33)], [(0.14, 0.5), (0.2, 0.36)]]
        leg([(-0.06, 0.32), (-0.1, 0.18), (-0.19, 0.04)])
        leg([(0.08, 0.32), (0.17, 0.2), (0.29, 0.15)])
        foot([(-0.19, 0.03), (-0.27, 0.005)])
        foot([(0.29, 0.15), (0.34, 0.1)])
    else:                      # the tallest: only a mat tied round his waist
        back = [(0.06, 0.82), (0.075, 0.7), (0.06, 0.58)]
        front = [(-0.07, 0.8), (-0.085, 0.7), (-0.07, 0.58)]
        hem = [(-0.08, 0.42), (0.02, 0.4), (0.1, 0.43), (0.16, 0.41)]
        folds = [[(-0.07, 0.58), (-0.08, 0.42)], [(0.06, 0.58), (0.16, 0.41)], [(-0.075, 0.58), (0.065, 0.585)], [(-0.075, 0.555), (0.07, 0.56)]]
        for k in range(6):
            u = -0.065 + 0.035 * k
            fig_paths.append(line(P([(u, 0.55), (u + 0.025, 0.425)]), w=0.55))
        for k in range(3):   # ribs of a thin old body
            fig_paths.append(brush(P([(-0.05, 0.72 - 0.03 * k), (-0.01, 0.71 - 0.03 * k), (0.03, 0.72 - 0.03 * k)]), w=0.45, wob=0))
        leg([(-0.04, 0.41), (-0.1, 0.22), (-0.2, 0.04)], 0.024)
        leg([(0.08, 0.41), (0.18, 0.24), (0.3, 0.17)], 0.024)
        foot([(-0.2, 0.03), (-0.28, 0.005)])
        foot([(0.3, 0.17), (0.35, 0.12)])
    fig_paths.append(brush(P(back), w=W1))
    fig_paths.append(brush(P(front), w=W1))
    fig_paths.append(brush(P(hem), w=1.1))
    for fo in folds: fig_paths.append(brush(P(fo), w=0.6))
    outline = Polygon(P(front + hem[1:] + back[::-1] + [(-0.03, 1.0)])).buffer(3).union(Point(hx, hy).buffer(r + 4))
    for sh in shapes: outline = outline.union(sh)
    outline = outline.union(LineString(P([(-0.09, 0.87), (0.17, 0.68)])).buffer(4)).union(LineString(P([(0.0, 0.95), (0.26, 0.85)])).buffer(4))
    figs.append(outline)
    hands.append((t(-0.07, 0.76), t(0.05, 0.77)))

feet = 266
hermit(378, feet + 2, 60, 0.3, 'cassock')
hermit(420, feet, 70, 0.14, 'coat')
hermit(468, feet - 1, 80, 0.12, 'mat')
# linked hands: each back shoulder to the next one's front shoulder, through a low clasp
for (f1, b1), (f2, b2) in zip(hands, hands[1:]):
    clasp = ((b1[0] + f2[0]) / 2, max(b1[1], f2[1]) + 10)
    fig_paths.append(brush([b1, ((b1[0] + clasp[0]) / 2, clasp[1] - 3), clasp], w=1.3, wob=0.1))
    fig_paths.append(brush([clasp, ((f2[0] + clasp[0]) / 2, clasp[1] - 3), f2], w=1.3, wob=0.1))
    figs.append(LineString([b1, clasp, f2]).buffer(3))
# the leader's free arm reaches towards the ship
f0 = hands[0][0]
fig_paths.append(brush([f0, (f0[0] - 9, f0[1] - 2), (f0[0] - 17, f0[1] - 8)], w=1.0))
figs.append(LineString([f0, (f0[0] - 17, f0[1] - 8)]).buffer(3))
FIG = unary_union(figs)
# The hermits we drew above are replaced by ones traced from an AI-assisted sketch of this plate
# (scripts/art/trace-hermits.py); the Bishop, ship, sea and gold path stay ours.
import json, shapely.wkt
_HD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'three-hermits-hermits.json')))
FIG = shapely.wkt.loads(_HD['wkt'])
fig_paths = [f'<path fill-rule="evenodd" d="{_HD["d"]}"/>']

# ---- the ship's stern (foreground) and the Bishop ----
rail_top = [(-5, 300), (80, 306), (170, 318), (240, 336), (285, 362), (306, 404)]
rail_low = [(x, y + 9) for x, y in rail_top[:-1]] + [(296, 404)]
deck = Polygon(catmull(rail_top) + [(-5, 404)])
# bishop (profile, facing right towards the sea)
klobuk = poly([(149, 114), (163, 112), (178, 115), (176, 146), (152, 147)], 4)
veil = poly([(149, 116), (140, 150), (128, 200), (124, 238), (140, 236), (152, 190), (156, 150)], 6)
face = [(176, 147), (181, 152), (180, 157), (186, 163), (181, 166), (182, 171)]
beard = [(182, 171), (186, 184), (184, 200), (178, 214), (172, 200), (166, 178), (163, 168)]
robe = poly([(158, 168), (146, 182), (136, 220), (126, 270), (122, 330), (200, 330), (196, 280), (194, 240), (190, 212), (184, 200), (174, 190)], 6)
book = Polygon([(183, 214), (206, 210), (210, 232), (187, 237)])
hand = Polygon([(170, 186), (176, 226), (172, 240), (184, 247), (212, 240), (213, 212), (206, 208)])
BISHOP = unary_union([klobuk, veil, robe, Polygon(beard), Polygon(face + [(160, 150)])])

# ---- sky: the moon, a few long cloud strokes ----
mx, my, mr = 444, 64, 16
moon = [(mx + mr * math.cos(i * math.pi / 12), my + mr * math.sin(i * math.pi / 12)) for i in range(25)]
out.append(brush(moon, w=1.2, start=0.05, end=0.05, wob=0.15, smooth=False))
for (x0, y0, L) in [(352, 86, 150), (476, 94, 70), (300, 44, 60)]:
    out.append(brush([(x0, y0), (x0 + L * 0.3, y0 - 1.2), (x0 + L * 0.7, y0 + 0.6), (x0 + L, y0 - 0.4)], w=0.55, start=0.5, end=0.5, wob=0.2))

# ---- the moon's path (the one gold accent) ----
def path_half(y):
    t = (y - HZ) / (H - HZ)
    return 440 - 70 * t, 7 + 82 * t
MOONPATH = Polygon([(path_half(y)[0] - path_half(y)[1], y) for y in range(HZ, H + 1, 10)] +
                   [(path_half(y)[0] + path_half(y)[1], y) for y in range(H, HZ - 1, -10)])
gold = []
y = HZ + 2
while y < H:
    t = (y - HZ) / (H - HZ)
    cx, hw = path_half(y)
    n = 2 + int(t * 6)
    for _ in range(n):
        L = 3 + t * 22 * rnd.uniform(0.4, 1.3)
        x = cx + rnd.gauss(0, hw * 0.45)
        seg = LineString([(x - L / 2, y), (x + L / 2, y + rnd.uniform(-0.6, 0.6))])
        seg = seg.difference(FIG.buffer(2)).difference(deck.buffer(4)).difference(BISHOP.buffer(4))
        for s in (seg.geoms if hasattr(seg, 'geoms') else [seg]):
            if s.length > 2: c = list(s.coords); gold.append(dash_d(*c[0], *c[-1], 0.6 + 1.1 * t))
    y += 1.8 + t * 5
out.append(f'<path fill="{GOLD}" d="{"".join(gold)}"/>')

# ---- the sea: sparse strokes, finer and closer towards the horizon ----
out.append(brush([(-5, HZ), (60, HZ + 0.4), (128, HZ - 0.2)], w=0.9, wob=0.15))
out.append(brush([(192, HZ), (250, HZ + 0.3), (300, HZ - 0.3)], w=0.9, wob=0.15))
out.append(brush([(470, HZ), (540, HZ + 0.3), (605, HZ)], w=0.9, wob=0.15))
sea = []
y = HZ + 4
while y < H:
    t = (y - HZ) / (H - HZ)
    x = rnd.uniform(-20, 10)
    while x < W:
        L = 6 + t * 60 * rnd.uniform(0.4, 1.4)
        gap = (14 + t * 70) * rnd.uniform(0.8, 3.2)
        seg = LineString([(x, y), (x + L, y + rnd.uniform(-0.4, 0.4))])
        seg = seg.difference(MOONPATH.buffer(6)).difference(FIG.buffer(5)).difference(deck.buffer(5)).difference(BISHOP.buffer(6))
        for s in (seg.geoms if hasattr(seg, 'geoms') else [seg]):
            if s.length > 2: c = list(s.coords); sea.append(dash_d(*c[0], *c[-1], 0.4 + 0.8 * t))
        x += L + gap
    y += 3.2 + t * 14
out.append(f'<path d="{"".join(sea)}"/>')
out += fig_paths

# ---- rigging: two stays running up out of the frame ----
out.append(brush([(64, 304), (52, 200), (34, 90), (20, -4)], w=0.9, start=0.1, end=0.05, wob=0.2))
out.append(brush([(6, 300), (2, 150), (-2, -4)], w=0.8, start=0.1, end=0.05, wob=0.2))

# ---- the stern: rail, planks, deep shadow under the rail ----
out.append(brush(rail_top, w=2.6, start=0.05, end=0.05, wob=0.2))
out.append(brush(rail_low, w=1.4, start=0.05, end=0.05, wob=0.2))
bulwark = Polygon(catmull(rail_low) + [(-5, 404)])
out.append(hatch(bulwark, angle=8, gap=3.4, w=0.7))
out.append(hatch(Polygon(catmull(rail_low)[:30] + [(170, 360), (-5, 350)]), angle=-62, gap=2.6, w=0.5))
for x in (40, 110, 180, 236):   # rail posts
    yt = [p for p in catmull(rail_top) if p[0] >= x][0][1]
    out.append(brush([(x, yt + 9), (x + 1, 404)], w=1.0, start=0.05, end=0.3))

# ---- the Bishop ----
out.append(hatch(robe, angle=72, gap=2.1, w=0.6, exclude=unary_union([book, hand])))
out.append(hatch(robe, angle=18, gap=3.0, w=0.5, exclude=unary_union([book, hand, Polygon([(186, 200), (200, 330), (175, 330)])])))
out.append(hatch(veil, angle=80, gap=1.7, w=0.55))
out.append(hatch(klobuk, angle=88, gap=1.8, w=0.6))
out.append(brush([(149, 114), (163, 111), (178, 115)], w=1.8))
out.append(brush([(178, 115), (176, 146)], w=1.6))
out.append(brush([(152, 147), (176, 146)], w=1.4))
out.append(brush([(149, 116), (140, 150), (128, 200), (124, 238)], w=2.2))
out.append(brush(face, w=1.3, wob=0.05))
out.append(brush([(174, 155), (176, 155.5)], w=1.2, wob=0))
out.append(brush([(163, 148), (161, 160), (162, 172), (166, 182)], w=1.1, wob=0.05))   # back edge of the beard along the cheek
out.append(brush([(180, 167), (176, 168), (172, 167)], w=0.8, wob=0))                  # moustache
for k in range(3):
    out.append(brush([(165 + k * 4, 153 + k * 2), (166 + k * 4, 166), (170 + k * 3, 182)], w=0.6, wob=0.05))
for k in range(4):   # beard
    out.append(brush([(182 - k * 4, 171 + k), (185 - k * 3, 186), (181 - k * 2, 202), (178 - k, 213 - k * 2)], w=0.8, wob=0.1))
out.append(brush([(158, 168), (146, 182), (136, 220), (126, 270), (122, 322)], w=2.5, start=0.1, end=0.05))
out.append(brush([(184, 202), (190, 214), (194, 240), (196, 280), (199, 322)], w=2.2, start=0.1, end=0.05))
# the wide sleeve, the closed book held to his chest, hands under and beside it
out.append(brush([(170, 186), (172, 206), (176, 226), (186, 238)], w=1.5))            # sleeve back edge
out.append(brush([(176, 226), (172, 240), (184, 246), (192, 241)], w=1.2))            # sleeve mouth
out.append(brush([(183, 214), (206, 210), (210, 232), (187, 237), (183, 214)], w=1.4, start=0.02, end=0.02, smooth=False, wob=0.05))
out.append(brush([(185, 217), (206, 213)], w=0.6, wob=0))
out.append(brush([(187, 219), (190, 234)], w=0.6, wob=0))                              # spine
out.append(brush([(190, 238), (197, 243), (206, 239), (210, 233)], w=1.0))             # fingers under the book
out.append(brush([(206, 210), (211, 214), (212, 222)], w=0.9))                         # thumb over the edge
label = 'Ink drawing: from the stern of a ship at night, the Bishop in his tall black hat, a closed book in his hands, watches three old hermits run hand in hand towards him over the moon\'s path on the sea'
open(sys.argv[1] if len(sys.argv) > 1 else 'three-hermits.svg', 'w').write(svg(W, H, label, out))
import os; print(os.path.getsize(sys.argv[1] if len(sys.argv) > 1 else 'three-hermits.svg'))
