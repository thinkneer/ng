"""Cover for मधुशाला (Harivansh Rai Bachchan): cover picture only, the poem itself is in copyright and not in the repo.
Picture brief. Moment: dusk; a lone traveller has chosen one road and sees the lit door at its end.
Thought: many roads, one place that takes everybody in; the house of wine is a house of poetry.
Details: a long-necked surahi with fluted body; a cusped arch and jharokha windows; a grapevine.
Symbol: the surahi IS the madhushala (a wine flask that is also a building). Gold: the lit door and the traveller's road.
python3 scripts/art/madhushala.py /tmp/cover.html   -> the 600x900 page; screenshot it to content/library/madhushala/art/cover.jpg"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ink import *
from shapely.geometry import Polygon, Point

INK, DECK, LIT = '#EBD3A0', '#B9788A', '#FFD257'
rnd = random.Random(1935)
CX, BASE, K = 300, 742, .92
ink, deck, gold, clothes = [], [], [], []
o = ink.append

prof = [(292, 31), (299, 27), (312, 16), (345, 12.5), (395, 13.5), (428, 17), (448, 25), (468, 42), (498, 78), (538, 113), (588, 134), (635, 133),
        (685, 112), (722, 82), (738, 72), (750, 78), (762, 86)]
Y = lambda y: BASE - (762 - y) * K
pc = [(Y(y), r) for y, r in catmull(prof, 10)]
def rad(y):
    for (a, r0), (b, r1) in zip(pc, pc[1:]):
        if a <= y <= b: return r0 + (r1 - r0) * (y - a) / ((b - a) or 1)
    return pc[-1][1]
def pt(y, th, sag=.13):                       # a point on the turned surface; bands sag like ellipses seen from a little above
    r = rad(y); return (CX + r * math.sin(th), y + r * sag * math.cos(th) - r * sag * .5)
def band(y, a=-90, b=90, w=1.2, tgt=None, n=22, **k):
    (tgt or ink).append(brush([pt(y, math.radians(a + (b - a) * i / n)) for i in range(n + 1)], w=w, wob=.15, smooth=False, **{'start': .12, 'end': .12, **k}))

# ---------- the door (kept clear of all engraving) ----------
DW, DT = 31, 636
def arch(w, top, bot, cusps=True, cx=CX):
    s = [(cx - w, bot), (cx - w, top + w * 1.25)]
    if cusps:                                  # cusped (multifoil) arch
        N = 3
        ctrl = [(cx - w, top + w * 1.25), (cx - w * .86, top + w * .72), (cx - w * .5, top + w * .3), (cx, top)]
        left = []
        for i in range(N):
            (x0, y0), (x1, y1) = ctrl[i], ctrl[i + 1]
            for j in range(1, 9):
                t = j / 8; b = math.sin(t * math.pi) * w * .16
                dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
                left.append((x0 + dx * t + dy / L * b, y0 + dy * t - dx / L * b))
    else:
        left = [(cx - w * math.cos(t * math.pi / 2) ** .8, top + w * 1.25 * (1 - math.sin(t * math.pi / 2) ** 1.3)) for t in [i / 10 for i in range(1, 11)]]
    s += left + [(2 * cx - x, y) for x, y in left[::-1][1:]] + [(cx + w, top + w * 1.25), (cx + w, bot)]
    return s
door, frame = arch(DW, DT + 13, BASE + 4), arch(DW + 13, DT - 8, BASE + 4, False)
WINS = [pt(Y(592), math.radians(a)) for a in (-48, 48)]
keep = Polygon(frame).buffer(3)
for wx, wy in WINS: keep = keep.union(Polygon(arch(10.5, wy - 24, wy + 12, False, wx)).buffer(4)).union(Polygon([(wx - 16, wy + 10), (wx + 16, wy + 10), (wx + 16, wy + 20), (wx - 16, wy + 20)]))
o(brush(frame, w=2.2, wob=.1, smooth=False, start=.03, end=.03))
o(brush(arch(DW + 8, DT, BASE + 4, False), w=.9, wob=.1, smooth=False, start=.03, end=.03))

# ---------- the surahi: outline, bands, flutes, shading ----------
for s in (-1, 1):
    o(brush([(CX + s * r, y) for y, r in pc[::3] + [pc[-1]]], w=3.0 if s > 0 else 2.3, wob=.25, start=.04, end=.04, n=3))
T = [(y, r) for y, r in pc]
top = T[0][0]
band(top, w=1.6); o(brush([(CX + 31 * math.cos(a), top - 1 - 4.5 * math.sin(a)) for a in [i * math.pi / 14 for i in range(15)]], w=1.2, wob=.1))
# stopper: an onion dome with a finial
for s in (-1, 1):
    o(brush([(CX + s * 17, top - 4), (CX + s * 23, top - 14), (CX + s * 18, top - 25), (CX + s * 6, top - 34), (CX, top - 44)], w=1.7, wob=.1))
    o(brush([(CX + s * 8, top - 5), (CX + s * 11, top - 15), (CX + s * 8, top - 26), (CX, top - 40)], w=.7, wob=.1))
o(brush([(CX, top - 42), (CX, top - 58)], w=1.6, wob=0)); o(f'<path d="{rel([(CX + 3 * math.cos(a), top - 50 + 3 * math.sin(a)) for a in [i * .52 for i in range(12)]])}"/>')

def clip_add(pts, w, tgt, **k):                # drop the part of a stroke that would cross the door
    run = []
    for p in pts + [None]:
        if p is not None and not keep.contains(Point(p)): run.append(p)
        else:
            if len(run) > 3: tgt.append(brush(run, w=w, wob=.12, smooth=False, **k))
            run = []
B = [Y(v) for v in (318, 326, 414, 424, 452, 461, 512, 536, 660, 672, 738)]
for y in B: 
    n = 40; clip_add([pt(y, math.radians(-90 + 180 * i / n)) for i in range(n + 1)], 1.15, ink, start=.08, end=.08)
def meridians(y0, y1, angs, w, tgt=ink, n=16):
    for a in angs: clip_add([pt(y0 + (y1 - y0) * i / n, math.radians(a)) for i in range(n + 1)], w, tgt, start=.15, end=.15)
meridians(B[1], B[2], (-52, -20, 12, 42, 66), .7)
# the great flutes of the belly, ending in round petals under the band
fl = list(range(-80, 81, 16))
meridians(B[7] + 9, B[8], fl, 1.05)
for a, b in zip(fl, fl[1:]):
    pts = [pt(B[7] + 9 - 7 * math.sin(math.pi * i / 8), math.radians(a + (b - a) * i / 8)) for i in range(9)]
    clip_add(pts, .95, ink, start=.1, end=.1)
# petals standing on the shoulder, and hanging below the belly
def petals(y0, y1, step, w=.95, off=0):
    a = -84 + off
    while a + step <= 85:
        m = a + step / 2
        clip_add([pt(y0 + (y1 - y0) * math.sin(math.pi * i / 16) ** .7, math.radians(a + step * i / 16)) for i in range(17)], w, ink, start=.1, end=.1)
        clip_add([pt(y0 + (y1 - y0) * (.12 + .5 * i / 6), math.radians(m)) for i in range(7)], .6, ink)
        a += step
petals(B[5], B[6] - 3, 24); petals(B[9], B[10] - 5, 21); petals(B[3], B[4] - 2, 36, .7)
# the band of diamonds between
for i in range(13):
    a = -78 + i * 13; y = (B[6] + B[7]) / 2; q = [pt(y - 7, math.radians(a)), pt(y, math.radians(a + 4.6)), pt(y + 7, math.radians(a)), pt(y, math.radians(a - 4.6))]
    o(f'<path d="{rel(q)}"/>')
# jharokha windows on the belly, one each side of the door, softly lit
for c in WINS:
    keepw = arch(10.5, c[1] - 24, c[1] + 12, False, c[0])
    clothes.append(keepw); o(brush(keepw, w=1.5, wob=.05, smooth=False, start=.03, end=.03))
    o(brush([(c[0] - 15, c[1] + 13), (c[0] + 15, c[1] + 13)], w=2, wob=0)); o(brush([(c[0] - 12, c[1] + 17), (c[0] + 12, c[1] + 17)], w=1.1, wob=0))
    gold.append(f'<path opacity=".8" d="{rel(arch(6.5, c[1] - 18, c[1] + 11, False, c[0]))}"/>')
winkeep = [Polygon(k).buffer(2) for k in clothes]
# shading: latitude arcs on the side away from the light, closer and heavier towards the edge
y = B[0] + 3
while y < BASE - 4:
    r = rad(y); a0 = 34 + rnd.uniform(-7, 7) if r > 40 else 22
    seg = [pt(y, math.radians(a0 + (87 - a0) * i / 14)) for i in range(15)]
    if not any(k.intersects(Polygon([(p[0], p[1]), (p[0] + .1, p[1]), (p[0], p[1] + .1)])) for k in winkeep for p in seg): clip_add(seg, 1.15, deck, start=.8, end=.03)
    y += 3.1
y = B[7]
while y < BASE - 8:
    clip_add([pt(y, math.radians(-88 + rnd.uniform(12, 26) * i / 6)) for i in range(7)], .8, deck, start=.05, end=.8); y += 4.6

# ---------- the threshold ----------
for i, (w, yy) in enumerate([(92, BASE + 3), (104, BASE + 9), (118, BASE + 16)]):
    for s in (-1, 1): o(brush([(CX + s * (DW - 2 if i == 0 else 0), yy), (CX + s * w, yy)], w=1.7, wob=.2, start=.02, end=.1))

# ---------- the grapevine climbing the left side ----------
vine = [(92, 752), (104, 716), (92, 676), (108, 632), (96, 588), (112, 545), (104, 500), (126, 462), (160, 440), (196, 446), (226, 434), (252, 408)]
o(brush(vine, w=3.4, wob=.5, start=.02, end=.5, n=7)); o(brush([(x + 4, y + 3) for x, y in vine[:8]], w=1.1, wob=.8, n=7))
def leaf(x, y, s, a):
    ca, sa = math.cos(a), math.sin(a)
    shp = [(0, 0), (-.35, -.28), (-.95, -.2), (-.72, -.55), (-.98, -.98), (-.45, -.95), (0, -1.55), (.45, -.95), (.98, -.98), (.72, -.55), (.95, -.2), (.35, -.28), (0, 0)]
    q = lambda u, v: (x + s * (u * ca - v * sa), y + s * (u * sa + v * ca))
    pts = []
    for (u0, v0), (u1, v1) in zip(shp, shp[1:]):
        for j in range(4):
            t = j / 4; b = .07 * math.sin(t * math.pi); pts.append(q(u0 + (u1 - u0) * t + b * (v1 - v0), v0 + (v1 - v0) * t - b * (u1 - u0)))
    P = Polygon(pts).buffer(0)
    clothes.append(pts)
    o(brush(pts + [pts[0]], w=1.35, wob=.1, smooth=False, start=.02, end=.02))
    for e in [(0, -1.4), (-.8, -.85), (.8, -.85), (-.75, -.27), (.75, -.27)]: o(brush([q(0, -.05), q(*e)], w=.75, wob=.1))
    half = P.intersection(Polygon([q(0, .1), q(0, -1.7), q(1.3, -1.7), q(1.3, .1)]))
    deck.append(hatch(half, math.degrees(a) + 35, 2.6, .7))
for l in [(97, 690, 21, -1.5), (100, 655, 20, 1.2), (99, 610, 23, -1.3), (105, 566, 20, 1.35), (103, 522, 22, -1.1), (116, 480, 20, .6), (150, 444, 21, -.45), (190, 446, 17, .35), (222, 436, 14, -.5)]: leaf(*l)
def tendril(x, y, s, d):
    o(brush([(x + d * s * (1 - t) * math.cos(t * 9) * .5 + d * s * t * .9, y + s * (1 - t) * math.sin(t * 9) * .5 + s * .5 * t) for t in [i / 26 for i in range(27)]], w=.9, wob=0, smooth=False))
tendril(126, 548, 16, 1); tendril(82, 640, 14, -1); tendril(250, 414, 12, 1)
def grapes(x, y, rows, r, stem):
    o(brush([stem, ((stem[0] + x) / 2, min(stem[1], y) - 5), (x - 1, y - 8), (x, y + 2)], w=1.7, wob=0, start=.02, end=.1))
    for j, n in enumerate(rows):
        for i in range(n):
            gx = x + (i - (n - 1) / 2) * r * 1.86 + rnd.uniform(-.8, .8); gy = y + r + j * r * 1.6 + rnd.uniform(-.6, .6)
            c = [(gx + r * math.cos(a), gy + r * math.sin(a)) for a in [k * math.pi / 9 for k in range(19)]]
            clothes.append(c); ink.append(('G', brush(c, w=1.15, wob=0, smooth=False, start=.02, end=.02), c, gx, gy, r))
grapes(150, 474, [3, 4, 3, 2, 1], 6.8, (128, 460)); grapes(70, 548, [3, 3, 2, 1], 6.6, (102, 562)); grapes(136, 642, [2, 3, 2, 1], 6.2, (106, 636))

# ---------- land, roads and the traveller ----------
def ground(x0, x1, y, w=.8, t=deck): t.append(brush([(x0, y), ((x0 + x1) / 2, y + rnd.uniform(-1, 1)), (x1, y)], w=w, wob=.3))
o(brush([(44, 716), (84, 706), (126, 712), (158, 708)], w=1, wob=.3)); o(brush([(440, 710), (478, 700), (518, 707), (556, 698)], w=1, wob=.3))
def road(c, w0, w1, col=None, w=1.3):
    p = catmull(c, 10); n = len(p); L, Rr = [], []
    for i, (x, y) in enumerate(p):
        t = i / (n - 1); a, b = p[max(0, i - 1)], p[min(n - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        h = (w0 + (w1 - w0) * t ** .8); nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        L.append((x + nx * h, y + ny * h * .62)); Rr.append((x - nx * h, y - ny * h * .62))
    return p, L, Rr
roads = [[(46, 786), (110, 776), (170, 786), (226, 770), (270, 760)], [(556, 776), (500, 768), (442, 782), (384, 772), (332, 760)], [(512, 842), (470, 822), (420, 818), (376, 792), (322, 762)]]
for c in roads:
    p, L, Rr = road(c, 11, 4)
    for e in (L, Rr): o(brush(e, w=1.15, wob=.2, smooth=False, start=.3, end=.1))
p, L, Rr = road([(104, 846), (160, 848), (222, 840), (268, 818), (290, 790), (300, 760)], 17, 15)
roadpoly = L + Rr[::-1]
for e in (L, Rr): gold.append(brush(e, w=1.9, wob=.2, smooth=False, start=.3, end=.05))
RP = Polygon(roadpoly).buffer(0)
for i in range(46):
    gy = rnd.uniform(792, 862); gx = rnd.uniform(50, 540); L_ = rnd.uniform(10, 34)
    if RP.buffer(6).intersects(LineString([(gx, gy), (gx + L_, gy)])): continue
    ground(gx, gx + L_, gy, .85)
def tuft(x, y):
    for d in (-5, -2, 1.5, 5): o(brush([(x, y), (x + d * .5, y - 5), (x + d, y - 9 - rnd.random() * 3)], w=.9, wob=0, start=.02, end=.8))
for t in [(62, 822), (330, 846), (462, 798), (540, 812), (92, 800), (400, 852), (98, 756), (84, 754)]: tuft(*t)
# the traveller, seen from behind, on his road: turban, shawl, staff, a bundle
tx, ty, s = 196, 846, 1.12
q = lambda *a: [(tx + x * s, ty + y * s) for x, y in a]
cloak = catmull(q((-3, -52), (-8, -46), (-9.5, -28), (-11, -9), (-2, -7), (8, -9), (7.5, -28), (6.5, -46), (2, -52)), 5)
clothes.append(cloak); FIG = [brush(cloak + [cloak[0]], w=1.8, wob=.1, smooth=False, start=.02, end=.02)]
for a in [((-4, -30), (-6, -20), (-6.5, -10)), ((0, -27), (-1, -18), (-2, -9)), ((-8, -44), (-1, -32), (7, -24)), ((-9, -38), (-2, -27), (7, -19))]: FIG.append(brush(q(*a), w=.95, wob=.1))
FIG += [brush(q((-5, -8), (-6, -2), (-4, 1)), w=2.4, wob=0), brush(q((4, -8), (5, -4), (8, -2)), w=2.4, wob=0)]
hd = [(tx + 5 * math.cos(a), ty - 62 + 5.4 * math.sin(a)) for a in [i * math.pi / 10 for i in range(21)]]
tb = catmull(q((-6.4, -57), (-6.6, -62), (-1, -65.5), (5, -63), (6.2, -57), (0, -55), (-6.4, -57)), 5); clothes += [hd, tb]
FIG += [brush(hd, w=1.4, wob=0, smooth=False), f'<path d="{rel(tb)}"/>', brush(q((-5, -56), (-8.5, -50), (-7, -43)), w=1.6, wob=0),
        brush(q((17, -52), (15, 2)), w=1.9, wob=.1, start=.05, end=.05), brush(q((6, -38), (11, -34), (16, -36)), w=2, wob=0)]
# ---------- the evening sky ----------
def star(x, y, r):
    o(f'<path d="{rel([(x, y - r), (x + r * .18, y - r * .18), (x + r, y), (x + r * .18, y + r * .18), (x, y + r), (x - r * .18, y + r * .18), (x - r, y), (x - r * .18, y - r * .18)])}"/>')
for a in [(118, 352, 6), (196, 316, 4), (84, 420, 3.4), (420, 330, 5), (494, 378, 6.5), (538, 312, 3.6), (452, 446, 3.6), (528, 486, 4.4), (166, 392, 3)]: star(*a)
for a in [(462, 560), (478, 554), (508, 590)]:
    x, y = a; o(brush([(x - 7, y - 3), (x - 3, y - 3), (x, y), (x + 3, y - 3.5), (x + 7, y - 3)], w=1.1, wob=0))

def paint(items, col): return ''.join((i[1] if isinstance(i, tuple) else i).replace('<path stroke-width', f'<path fill="none" stroke="{col}" stroke-width') for i in items if i and not isinstance(i, tuple))
def shape(pts, fill): return f'<path fill="{fill}" d="{rel(pts)}"/>'
CLOTH = '#4a1230'
grape = ''.join(shape(g[2], '#6d2347') + f'<g fill="{INK}">{g[1]}{brush([(g[3] - g[5] * .45, g[4] - g[5] * .1), (g[3] - g[5] * .3, g[4] - g[5] * .45), (g[3], g[4] - g[5] * .55)], w=1, wob=0)}</g>' for g in ink if isinstance(g, tuple))
body = Polygon([(CX - r, y) for y, r in pc] + [(CX + r, y) for y, r in pc[::-1]])
drawing = (
  shape(list(body.exterior.coords), 'url(#wine)') + f'<ellipse cx="300" cy="712" rx="150" ry="96" fill="url(#glow)"/>'
  + shape(roadpoly, 'url(#way)') + f'<g fill="{DECK}">{paint(deck, DECK)}</g><g fill="{INK}">{paint(ink, INK)}</g>' + grape
  + shape(door, 'url(#light)') + f'<g fill="{LIT}">{paint(gold, LIT)}</g>' + f'<g fill="{INK}">{brush(door, w=1.5, wob=0, smooth=False, start=.02, end=.02)}</g>'
  + shape(cloak, '#5d1a3c') + shape(hd, '#5d1a3c') + f'<g fill="{INK}">{"".join(FIG)}</g>')
corner = '<path d="M34 78V34H78M34 62q18 0 18-18M62 34q0 18-18 18M48 48q10 10 24 6q-2-10-12-10M48 48q10 10 6 24q-10-2-10-12"/>'
rule = lambda y: f'<path d="M150 {y}H284M316 {y}H450" stroke-width="1.6"/><path d="M300 {y-7}l7 7l-7 7l-7-7z" fill="{INK}" stroke="none"/><circle cx="284" cy="{y}" r="2.4" fill="{INK}" stroke="none"/><circle cx="316" cy="{y}" r="2.4" fill="{INK}" stroke="none"/>'
font = 'file://' + os.path.join(HERE, '..', '..', 'vendor', 'fonts', 'noto-serif-devanagari.woff2')
html = f'''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:D;src:url({font});font-weight:400 700}}body{{margin:0}}svg{{display:block}}text{{font-family:D;text-anchor:middle}}</style>
<svg width="600" height="900" viewBox="0 0 600 900" stroke-linecap="round" stroke-linejoin="round"><defs>
<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a1839"/><stop offset=".55" stop-color="{CLOTH}"/><stop offset="1" stop-color="#2c0a1e"/></linearGradient>
<linearGradient id="wine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b2146"/><stop offset=".35" stop-color="#7c2a50"/><stop offset="1" stop-color="#34091f"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffb84a" stop-opacity=".55"/><stop offset=".5" stop-color="#ff9d3c" stop-opacity=".16"/><stop offset="1" stop-color="#ff9d3c" stop-opacity="0"/></radialGradient>
<linearGradient id="light" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc94d"/><stop offset="1" stop-color="#fff0b8"/></linearGradient>
<linearGradient id="way" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffcf5a" stop-opacity="0"/><stop offset="1" stop-color="#ffcf5a" stop-opacity=".6"/></linearGradient>
<linearGradient id="foil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe9b8"/><stop offset="1" stop-color="#d9a94e"/></linearGradient>
<pattern id="weave" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0H4M0 2H4" stroke="#fff" stroke-opacity=".025"/><path d="M0 0V4M2 0V4" stroke="#000" stroke-opacity=".09"/></pattern></defs>
<rect width="600" height="900" fill="url(#cloth)"/><rect width="600" height="900" fill="url(#weave)"/>
<g fill="none" stroke="{INK}"><rect x="22" y="22" width="556" height="856" rx="3" stroke-width="2.6"/><rect x="30" y="30" width="540" height="840" rx="2" stroke-width="1" opacity=".7"/>
<g stroke-width="1.5">{corner}<g transform="translate(600 0) scale(-1 1)">{corner}</g><g transform="translate(0 900) scale(1 -1)">{corner}</g><g transform="translate(600 900) scale(-1 -1)">{corner}</g></g>{rule(76)}{rule(196)}</g>
<text x="300" y="163" font-size="88" font-weight="700" fill="url(#foil)">मधुशाला</text><text x="300" y="236" font-size="27" font-weight="500" fill="{INK}">हरिवंश राय बच्चन</text>
{drawing}</svg>'''
open(sys.argv[1] if len(sys.argv) > 1 else 'cover.html', 'w').write(html)
