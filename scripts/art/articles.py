"""Openers, plates (also the cloth covers) for the Library notebooks *Great Articles* and *कालजयी लेख* (22 Dec 2026).
Six openers, each with the title's own type doing the article's idea; two plates: a pen nib whose slit is a road, and a
banyan growing out of an inkpot.  python3 scripts/art/articles.py <outdir>
-> writes openers/<n>.svg into both works, and <outdir>/great-articles.svg, <outdir>/kaaljayi-lekh.svg (paste into fulltext.md)"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ink as I
from ink import brush, hatch, catmull, poly, GOLD, f
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'library')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
R = random.Random(22)
W, H = 360, 480


def T(x, y, s, size, anchor='middle', cls='', rot=None, italic=False, weight=None, op=None, ls=None, extra=''):
    a = [f'x="{f(x)}" y="{f(y)}" font-size="{f(size)}"']
    if anchor != 'start': a.append(f'text-anchor="{anchor}"')
    if cls: a.append(f'class="{cls}"')
    if rot is not None: a.append(f'transform="rotate({f(rot)} {f(x)} {f(y)})"')
    if italic: a.append('font-style="italic"')
    if weight: a.append(f'font-weight="{weight}"')
    if op: a.append(f'opacity="{op}"')
    if ls: a.append(f'letter-spacing="{ls}"')
    return f'<text {" ".join(a)} {extra}>{s}</text>'.replace(' >', '>')


def ink(paths, cls=None, colour=None):
    d = ''.join(p.split(' d="')[1].split('"')[0] for p in paths if p)
    return f'<path {f"class={chr(34)}{cls}{chr(34)}" if cls else f"fill={chr(34)}{colour or chr(99)+"urrentColor"}{chr(34)}"} stroke="none" d="{d}"/>'


def ht(p, ang, gap, w=.6, cls='u', **k):
    s = hatch(p, ang, gap, w, **k)
    return s.replace('<path ', f'<path class="{cls}" ' if cls else '<path ', 1) if s else ''


def st(d, w=1.2, cls=None, colour=None, dash=None, op=None, fill=None):
    return (f'<path d="{d}" stroke-width="{w}"' + (f' class="{cls}"' if cls else '') + (f' stroke="{colour}"' if colour else '') +
            (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op else '') + (f' fill="{fill}"' if fill else '') + '/>')


def outline(p, w=1.5, wob=.25, **k):
    return brush(list(p.exterior.coords), w=w, start=.02, end=.02, wob=wob, smooth=False, **k)


def wrap(w, h, label, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="none" stroke="currentColor" stroke-width="1.2" '
            f'stroke-linecap="round" stroke-linejoin="round">' + ''.join(body) + '</svg>')


def save(work, n, label, body):
    d = os.path.join(LIB, work, 'openers'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, f'{n}.svg'), 'w', encoding='utf8').write(wrap(W, H, label, body) + '\n')


def arc(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def person(x, y, s=1.0, bag=False, stride=1, basket=False, skirt=False, lean=0):
    """a small walking figure, feet at (x, y), about 40*s high"""
    p = lambda dx, dy: (x + dx * s, y + dy * s)
    b = [ink_poly(arc(*p(lean * 1.2, -36.5), 4.6 * s, 5.4 * s, 0, 360))]
    if skirt:
        b.append(ink_poly([p(-4 + lean, -31), p(4 + lean, -31), p(9, -4), p(-9, -4)]))
        b += [brush([p(-3, -4), p(-5, 0)], w=2 * s, end=0, wob=0), brush([p(3, -4), p(5, 0)], w=2 * s, end=0, wob=0)]
    else:
        b.append(brush([p(lean, -31), p(lean * .4, -22), p(0, -15)], w=8.5 * s, start=.1, end=.05, wob=0))
        b += [brush([p(0, -16), p(4 * stride, -8), p(6 * stride, 0)], w=3.6 * s, start=0, end=.2, wob=0), brush([p(0, -16), p(-3 * stride, -8), p(-8 * stride, -1)], w=3.6 * s, start=0, end=.2, wob=0)]
    if bag: b.append(ink_poly([p(-10, -27), p(-4, -29), p(-3, -18), p(-10, -17)]))
    if basket:
        b.append(brush([p(3, -28), p(10, -22), p(13, -18)], w=2.6 * s, start=0, wob=0))
        b.append(ink_poly([p(8, -17), p(21, -17), p(19, -9), p(10, -9)])); b.append(brush(arc(*p(14.5, -17), 6 * s, 7 * s, 180, 360), w=1.3 * s, wob=0, smooth=False))
    return b


def ink_poly(pts): return f'<path d="{I.rel(pts)}"/>'


# ============================== GREAT ARTICLES: OPENERS ==============================
KE = lambda n: T(28, 40, f'ARTICLE {n}', 10, 'start', 'k', ls=2.2)

# 1 Of Studies: the book on the plate, already bitten
b = [KE(1), T(28, 88, 'Of Studies', 46, 'start', weight=700)]
cx, cy = 180, 292
b += [ink([brush(arc(cx, cy, 132, 132, -96, 268, 90), w=2.2, start=.02, end=.02, wob=.4, smooth=False)]), ink([brush(arc(cx, cy, 104, 104, 40, 398, 80), w=1, start=.05, end=.05, wob=.3, smooth=False)])]
ring = Point(cx, cy).buffer(130).difference(Point(cx, cy).buffer(106))
b.append(ht(ring.intersection(box(cx + 10, cy + 10, 360, 480)), 45, 4, .7)); b.append(ht(ring.intersection(box(cx + 50, cy + 40, 360, 480)), -45, 4, .5))
L = poly([(180, 232), (150, 221), (112, 221), (84, 228), (84, 229), (83, 290), (84, 352), (84, 353), (112, 346), (150, 346), (180, 357)], 6).buffer(0)
Rp = Polygon([(360 - x, y) for x, y in L.exterior.coords]).buffer(0)
bites = unary_union([Point(277, 222).buffer(16), Point(256, 214).buffer(14), Point(286, 246).buffer(15), Point(266, 235).buffer(14)])
Rp = Rp.difference(bites)
if Rp.geom_type != 'Polygon': Rp = max(Rp.geoms, key=lambda g: g.area)
b += [ink([outline(L, 2), outline(Rp, 2)]), ink([brush([(180, 232), (180, 357)], w=1.6)])]
b.append(ht(L.intersection(box(173, 220, 180, 360)), 80, 3, .6)); b.append(ht(Rp.intersection(box(180, 220, 186, 360)), 80, 3, .6))
for i, s in enumerate(['Some books are', 'to be tasted,', 'others to be', 'swallowed,']): b.append(T(129, 259 + i * 22, s, 10.8, italic=True))
for i, s in enumerate(['and some few', 'to be chewed', 'and digested.']): b.append(T(228, 281 + i * 22, s, 10.8, italic=True))
b.append(ink([brush([(180, 357), (184, 374), (178, 392), (182, 408)], w=7, start=0, end=.1, wob=0)], colour=GOLD))
for x, y, r in [(288, 206, 2.2), (297, 220, 1.5), (274, 198, 1.4), (300, 238, 1.8), (283, 192, 1)]: b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>')
b += [ink([brush([(24, 300), (24, 420)], w=5, start=.05, end=.1, wob=0), brush([(14, 206), (14, 246), (24, 262), (34, 246), (34, 206)], w=2.4, start=.02, end=.02, wob=0), brush([(24, 206), (24, 262)], w=2, start=.1, end=0, wob=0), brush([(24, 258), (24, 304)], w=3.2, start=0, end=0, wob=0)]),
      ink([brush([(336, 300), (336, 420)], w=5, start=.05, end=.1, wob=0)]), ink([ink_poly(catmull([(334, 300), (334, 206), (343, 220), (347, 252), (345, 284), (338, 300)], 6))])]
save('great-articles', 1, 'An open book on a dinner plate with a bite taken out of its corner, a fork and a knife beside it.', b)

# 2 On the Rule of the Road: the title is painted on the road, and someone is walking down the middle
b = [KE(2)]
hz, vx = 116, 180
ed = lambda y, k: vx + k * (y - hz) * .47
b.append(ink([brush([(ed(y, -1), y) for y in (hz, 230, 350, 480)], w=2.6, start=.5, end=0, smooth=False), brush([(ed(y, 1), y) for y in (hz, 230, 350, 480)], w=2.6, start=.5, end=0, smooth=False)]))
# houses along both kerbs, smaller with distance
for k in (-1, 1):
    y = 452.0; seen = Polygon()
    while y > 152:
        s = (y - hz) / 336; w_ = 62 * s; h_ = 128 * s
        x0 = ed(y, k) + k * 10 * s; x1 = x0 + k * w_
        top = y - h_
        if min(x0, x1) < 362 and max(x0, x1) > -2:
            q = Polygon([(x0, y), (x0, top), ((x0 + x1) / 2, top - 22 * s), (x1, top), (x1, y)]).intersection(box(0, 0, 360, 480))
            q = q.difference(seen); seen = seen.union(Polygon([(x0, y), (x0, top), ((x0 + x1) / 2, top - 22 * s), (x1, top), (x1, y)]).buffer(.6))
            if q.geom_type == 'Polygon' and q.area > 4:
                b.append(ink([outline(q, max(.7, 1.7 * s))]))
                b.append(ht(q, 60 * k, 2.4 + 3.4 * s, .55, cls='u') if int(y * 7) % 3 else '')
        y -= 56 * s + 5
for (s, y, size, wid) in [('On', 168, 15, None), ('the', 200, 22, None), ('Rule', 246, 38, None), ('of the', 284, 29, None), ('Road', 362, 68, None)]:
    b.append(T(vx, y, s, size, weight=700))
b.append(st('M180 122V148', 1.4, colour=GOLD)); b.append(st('M180 380V396', 5, colour=GOLD)); b.append(st('M180 462V480', 7, colour=GOLD))
b.append(ink(person(180, 454, 1.16, basket=True, skirt=True)))
b.append(ink([brush([(166, 456), (180, 459), (204, 456)], w=1.2)]))
save('great-articles', 2, 'A road runs to the horizon between rows of houses; the words On the Rule of the Road are painted on it, and an old lady with a basket walks down the middle.', b)

# 3 On Running After One's Hat: the wind has the title too
b = [KE(3)]
def wind(t, off): return 24 + 300 * t, 330 - 190 * t + 26 * math.sin(t * 6.3 + .4) + off
for off, w, t0, t1 in [(-34, 1.5, .02, .8), (22, 1.9, .1, 1.02), (44, 1.0, 0, .62), (-58, .9, .3, .98), (66, 1.2, .35, 1.03)]:
    b.append(ink([brush([wind(t0 + (t1 - t0) * i / 14, off) for i in range(15)], w=w, start=.5, end=.4)], 'uf'))
sw = [(300 + 20 * math.cos(a) * (1 - a / 9), 176 + 16 * math.sin(a) * (1 - a / 9)) for a in [i * .45 for i in range(16)]]
b.append(ink([brush(sw, w=1.3, start=.2, end=.6)], 'uf'))
for s, t, dy, rot, size in [('On', .01, 2, -4, 24), ('Running', .25, 4, -17, 34), ('After', .575, 2, -34, 34), ('One’s', .86, 6, -40, 32)]:
    x, y = wind(t + .04, dy); b.append(T(x, y, s, size, rot=rot, weight=700))
# the hat, spinning, with its gold band, and its own word beside it
hx, hy = 292, 92
g = [ink_poly(catmull([(-24, 0), (-25, -14), (-20, -27), (0, -32), (20, -27), (25, -14), (24, 0)], 6)), ink([brush([(-46, -3), (-30, 5), (0, 8), (30, 5), (46, -3)], w=6, start=.3, end=.3, wob=0)])]
b.append(f'<g transform="translate({hx} {hy}) rotate(24)" fill="currentColor" stroke="none">{"".join(g)}<path d="M-24.6 -9C-12 -4 12 -4 24.6 -9L24.2 -1C12 3 -12 3 -24.2 -1Z" fill="{GOLD}"/></g>')
b.append(T(214, 92, 'Hat', 44, rot=-12, weight=700))
# the pursuer, running flat out along the ground
P = lambda *q: [(x + 74, y + 424) for x, y in q]
b.append(ink([ink_poly(arc(94, 371, 6.4, 7.4, 0, 360)), brush(P((15, -44), (7, -34), (0, -22)), w=11, start=.15, end=.05, wob=0),
              brush(P((14, -42), (27, -48), (39, -60)), w=3.6, start=0, end=.2, wob=0), brush(P((12, -40), (0, -38), (-9, -29)), w=3.6, start=0, end=.2, wob=0),
              brush(P((0, -22), (15, -20), (19, -5), (26, -4)), w=5, start=0, end=.2, wob=0), brush(P((0, -23), (-9, -11), (-25, -13), (-28, -18)), w=5, start=0, end=.2, wob=0),
              brush(P((2, -33), (-12, -28), (-24, -33)), w=5, start=0, end=.6, wob=0)]))
b.append(ink([brush([(18, 432), (120, 427), (230, 433), (342, 428)], w=1.8, start=.2, end=.3), brush([(56, 438), (92, 437), (118, 439)], w=1.6)]))
for x in range(140, 340, 17):
    b.append(ink([brush([(x, 430), (x + 5 + R.uniform(0, 3), 422 + R.uniform(-3, 2)), (x + 13, 419)], w=1.1, start=0, end=.6, wob=0)], 'uf'))
save('great-articles', 3, 'The words On Running After One’s are blown up a curl of wind towards a bowler hat with a gold band, while a small man sprints below.', b)

# ============================== कालजयी लेख: OPENERS ==============================
KH = lambda n: T(28, 40, f'लेख {"०१२३"[n]}', 13, 'start', 'k')

# 1 आप: the word standing in water, which is what आप means in Sanskrit
b = [KH(1), T(180, 232, 'आप', 168, weight=700)]
b.append(f'<g transform="translate(0 494) scale(1 -1)" opacity=".2">{T(180, 232, "आप", 168, weight=700)}</g>')
y = 256
for i in range(13):
    w_ = 60 + i * 9.5; x = 180
    while w_ > 0:
        n = 3 + i // 3
        for k in range(n):
            a = 180 - w_ + 2 * w_ * k / n + R.uniform(0, 14); e = a + 2 * w_ / n * R.uniform(.45, .8)
            b.append(ink([brush([(a, y), ((a + e) / 2, y + R.uniform(-2.6, 2.6)), (e, y)], w=1.1 + .05 * i, start=.4, end=.4, wob=0)], 'uf' if i % 3 else None))
        break
    y += 9 + i * 1.15
b.append(T(302, 418, 'तू', 30, italic=False, weight=700, extra=f'style="fill:{GOLD}"'))
for r in (26, 38): b.append(st('M' + 'L'.join(f'{f(px)} {f(py)}' for px, py in arc(303, 424, r, r * .32, 0, 360, 30)) + 'Z', .9, colour=GOLD, op=.8))
save('kaaljayi-lekh', 1, 'बड़ा-सा शब्द आप पानी के किनारे खड़ा है और उसकी परछाईं लहरों में काँपती है; पास ही सुनहरे अक्षरों में तू।', b)

# 2 बातचीत: two kulhads, and the steam of each becomes half of the word
b = [KH(2)]
def bubble(cx, cy, rx, ry, a0): return Polygon([(cx + rx * math.cos(a) * (1 + .02 * math.sin(5 * a + a0)), cy + ry * math.sin(a) * (1 + .03 * math.sin(4 * a + a0))) for a in [i * math.tau / 72 for i in range(72)]])
A, B = bubble(124, 150, 100, 72, 1), bubble(240, 192, 100, 72, 3)
b.append(f'<path d="{I.rel(list(A.intersection(B).exterior.coords))}" fill="{GOLD}" fill-opacity=".45" stroke="none"/>')
b += [ink([outline(A, 2)]), ink([outline(B, 2)])]
b += [T(100, 164, 'बात', 58, weight=700), T(267, 214, 'चीत', 54, weight=700)]
def kulhad(cx, y, flip):
    P = [(cx - 32, y), (cx - 29, y + 18), (cx - 23, y + 48), (cx - 20, y + 62), (cx + 20, y + 62), (cx + 23, y + 48), (cx + 29, y + 18), (cx + 32, y)]
    q = Polygon(catmull(P, 5)); out = [ink([brush(catmull(P, 5), w=2.1, start=.02, end=.02, smooth=False), brush(arc(cx, y, 32, 8, 0, 360, 40), w=1.8, start=.02, end=.02, wob=.1, smooth=False), brush([(cx - 30, y + 14), (cx, y + 21), (cx + 30, y + 14)], w=1.1), brush([(cx - 28, y + 20), (cx, y + 27), (cx + 28, y + 20)], w=.8)])]
    side = box(cx + 4, y + 9, cx + 40, y + 70) if flip else box(cx + 8, y + 9, cx + 40, y + 70)
    out.append(ht(q.intersection(side), 62, 3.2, .7)); out.append(ht(q.intersection(box(cx + 16, y + 9, cx + 40, y + 70)), -40, 3.6, .6))
    out.append(ht(Polygon(arc(cx, y + 1, 27, 5.6, 0, 360, 30)), 0, 2.2, .7, cls=None))
    return out
b += kulhad(104, 366, False) + kulhad(256, 366, True)
for x0, top, k in [(104, 224, -1), (256, 266, 1)]:
    h_ = 356 - top
    for dx, w in [(-9, 1.5), (8, 1.5)]:
        b.append(ink([brush([(x0 + dx, 358), (x0 + dx + 9 * k, 358 - h_ * .3), (x0 + dx - 7 * k, 358 - h_ * .62), (x0 + dx * .5 + 6 * k, top)], w=w, start=.3, end=.15)], 'uf'))
b.append(ink([brush([(26, 430), (120, 432), (240, 429), (336, 431)], w=2, start=.2, end=.2)]))
b.append(ht(box(124, 432, 176, 440), 10, 3, .7)); b.append(ht(box(276, 431, 326, 439), 10, 3, .7))
save('kaaljayi-lekh', 2, 'दो कुल्हड़ों से उठती भाप दो बुलबुले बनती है, एक में बात लिखा है, दूसरे में चीत; जहाँ वे मिलते हैं वह जगह सुनहरी है।', b)

# 3 धर्म की आड़: the curtain, and who is behind it
b = [KH(3)]
b.append(ink([brush([(18, 74), (180, 72), (342, 74)], w=4, start=.02, end=.02, wob=0), brush(arc(16, 74, 4, 4, 0, 360, 14), w=4, start=0, end=0, wob=0, smooth=False), brush(arc(344, 74, 4, 4, 0, 360, 14), w=4, start=0, end=0, wob=0, smooth=False)]))
x0, x1, yb = 44, 258, 356
folds = [x0 + (x1 - x0) * i / 9 for i in range(10)]
hem = []
for i in range(9):
    a, c = folds[i], folds[i + 1]
    hem += [(a, yb), ((a + c) / 2, yb + (9 if i % 2 else -5))]
hem.append((x1, yb))
b.append(ink([brush(hem, w=2.2, start=.02, end=.02)]))
for i, x in enumerate(folds):
    if i in (0, 9): b.append(ink([brush([(x, 80), (x + 2, 170), (x - 2, 270), (x, yb)], w=2, start=.03, end=.05)]))
    else:
        q = R.uniform(-8, 8); b.append(ink([brush([(x, 80), (x + 1, 110), (x + 2, 142 + q)], w=1.3, start=.03, end=.7), brush([(x + 1, 296 + q), (x, 325), (x, yb)], w=1.3, start=.7, end=.03)]))
    b.append(ink([brush(arc(x, 76, 3.6, 5, 0, 360, 12), w=1.2, start=0, end=0, wob=0, smooth=False)]))
    if i < 9:
        c = folds[i + 1]
        q = R.uniform(-10, 10); b.append(ht(Polygon([(c - 9, 84), (c, 84), (c, 138 + q)]), 25, 4.5, .6)); b.append(ht(Polygon([(c - 9, yb - 3), (c, yb - 3), (c, 298 + q)]), 25, 4.5, .6))
b += [T(151, 218, 'धर्म', 86, weight=700), T(151, 274, 'की आड़', 42, weight=700)]
# shoes under the hem
for sx in (196, 226): b.append(ink([ink_poly(catmull([(sx - 9, 372), (sx - 9, 383), (sx + 15, 383), (sx + 14, 377), (sx + 3, 372)], 5))]) + ink([brush([(sx - 5, 360), (sx - 5, 374)], w=7, start=0, end=0, wob=0)]))
# the arm from behind the curtain, and the strings
b.append(ink([ink_poly(catmull([(258, 168), (282, 172), (300, 180), (300, 192), (280, 190), (258, 190)], 5)), brush([(298, 184), (310, 183), (318, 190)], w=7, start=0, end=.3, wob=0), brush([(304, 188), (311, 196), (310, 204)], w=4.4, start=0, end=.3, wob=0), brush([(300, 188), (303, 198), (301, 206)], w=4.2, start=0, end=.3, wob=0), brush([(308, 184), (318, 183), (325, 187)], w=4, start=0, end=.4, wob=0)]))
folk = [(282, 446, 1), (304, 452, -1), (324, 446, 1), (344, 452, -1)]
hands = [(301, 206), (310, 204), (318, 191), (325, 187)]
for (px, py, sgn), (hx_, hy_) in zip(folk, hands):
    b.append(st(f'M{hx_} {hy_}L{px} {f(py - 40)}', 1.1, colour=GOLD))
    b.append(ink(person(px, py, .92, stride=sgn) + [brush([(px, py - 27), (px + 8 * sgn, py - 32), (px + 11 * sgn, py - 43)], w=2.4, start=0, wob=0), brush([(px, py - 27), (px - 7 * sgn, py - 22), (px - 9 * sgn, py - 30)], w=2.2, start=0, wob=0)]))
b.append(ink([brush([(20, 388), (130, 386), (262, 388)], w=1.6, start=.3, end=.4), brush([(262, 456), (310, 458), (358, 456)], w=1.6, start=.3, end=.2)]))
b.append(ht(Polygon([(64, 390), (258, 390), (236, 402), (84, 402)]), 0, 3.2, .6))
save('kaaljayi-lekh', 3, 'परदे पर बड़े अक्षरों में धर्म की आड़ लिखा है; नीचे से किसी के जूते दिखते हैं और बगल से निकला हाथ सुनहरे धागों से छोटे-छोटे लोगों को लड़ा रहा है।', b)

# ============================== PLATES (440 × 580) ==============================
def plate(name, label, body, view):
    # view: wide enough that the cloth cover, which crops tall plates from the top, keeps the whole drawing
    s = I.svg(440, 580, label, [x for x in body if x]); assert 'viewBox="0 0 440 580"' in s
    s = s.replace('viewBox="0 0 440 580"', f'viewBox="{view}"')
    open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf8').write(s)

U = lambda s: s.replace('<path ', '<path class="uf" ', 1)
def hu(p, ang, gap, w=.6, **k):
    s = hatch(p, ang, gap, w, **k); return s.replace('<path stroke-width', '<path class="u" fill="none" stroke="currentColor" stroke-width') if s else ''

# A pen nib whose slit is a road
half = [(220, 16), (215, 36), (200, 84), (174, 146), (142, 212), (112, 280), (98, 340), (100, 384), (114, 420), (128, 446), (134, 480), (135, 528)]
left = catmull(half, 4); right = [(440 - x, y) for x, y in left]
nib = Polygon(left + right[::-1])
b = [brush(half, w=3.4, start=.12, end=.04, wob=.2, n=5), brush([(440 - x, y) for x, y in half], w=3.4, start=.12, end=.04, wob=.2, n=5)]
inner = nib.buffer(-9)
b.append(hu(inner.intersection(box(300, 60, 440, 440)), 62, 5, .7))
sun = Point(220, 236)
# hills on the shoulders, two ridges each side, leaving the road clear
def road(y, k): return 220 + k * (1.2 + max(0, y - 262) * .16)
rl = [(road(y, -1) + 7 * math.sin((y - 262) / 42) * min(1, (y - 262) / 110), y) for y in range(262, 527, 12)]
rr = [(road(y, 1) + 7 * math.sin((y - 262) / 42) * min(1, (y - 262) / 110), y) for y in range(262, 527, 12)]
b += [brush(rl, w=2.4, start=.5, end=.1), brush(rr, w=2.4, start=.5, end=.1)]
roadp = Polygon(rl + rr[::-1])
ridges = [[(60, 330), (120, 304), (160, 318), (196, 292), (219, 285), (250, 296), (286, 278), (330, 302), (380, 296)],
          [(60, 388), (110, 372), (152, 350), (190, 366), (214, 352), (250, 362), (292, 342), (330, 364), (390, 352)],
          [(60, 452), (118, 420), (160, 438), (204, 418), (240, 430), (288, 408), (336, 428), (390, 420)]]
prev = None
for i, r in enumerate(ridges):
    c = catmull(r, 8)
    ln = LineString(c).intersection(inner).difference(roadp.buffer(1.5))
    for seg in I._lines(ln):
        if len(seg) > 3: b.append(brush(seg, w=1.8 - .1 * i, start=.15, end=.15, smooth=False))
    land = Polygon(c + [(390, r[-1][1] + 70), (60, r[0][1] + 70)]).intersection(inner).difference(roadp.buffer(2))
    under = ridges[i + 1] if i < 2 else [(60, 500), (390, 486)]
    band = land.difference(Polygon(catmull(under, 8) + [(390, 640), (60, 640)]))
    b.append(hu(band.intersection(Polygon(c + [(x, y + 16) for x, y in c[::-1]]).buffer(0)), [35, -30, 28][i], 4.2, .6))
# fields: rows of grass near the bottom
for _ in range(80):
    x, y = R.uniform(120, 320), R.uniform(440, 516)
    if inner.buffer(-6).contains(Point(x, y)) and not roadp.buffer(7).contains(Point(x, y)):
        b.append(U(brush([(x, y), (x + R.uniform(-2, 2), y - R.uniform(6, 11))], w=1.3, start=0, end=.7, wob=0)))
# slit above the sun, up to the point
b.append(brush([(220, 34), (220, 120), (220, 214)], w=1.6, start=.1, end=.05, wob=.1))
b.append(f'<circle cx="220" cy="236" r="19" fill="{GOLD}"/>')
b.append(brush(arc(220, 236, 22, 22, -80, 276, 40), w=1.8, start=.05, end=.05, wob=.2, smooth=False))
for i in range(18):
    a = i * 20 + 10
    if a % 180 == 90: continue
    r1 = 29; r2 = 40 + (7 if i % 2 else 0)
    p0, p1 = [(220 + r_ * math.cos(math.radians(a)), 236 + r_ * math.sin(math.radians(a))) for r_ in (r1, r2)]
    if p1[1] < 284: b.append(brush([p0, p1], w=1.5, start=.2, end=.6, wob=0))
for bx, by, s in [(176, 196, 1), (190, 182, .7), (262, 190, .85)]:
    b.append(brush([(bx - 7 * s, by - 2 * s), (bx - 3 * s, by - 4 * s), (bx, by), (bx + 3 * s, by - 4 * s), (bx + 7 * s, by - 2 * s)], w=1.4, wob=0))
b += person(220, 498, 1.15, bag=True)
b.append(hu(Polygon([(212, 499), (238, 497), (252, 512), (228, 512)]), 10, 2.8, .6))
col = Polygon([(124, 528), (170, 536), (220, 538), (270, 536), (316, 528), (318, 566), (270, 574), (220, 576), (170, 574), (122, 566)])
b += [brush([(124, 528), (170, 535), (220, 538), (270, 535), (316, 528)], w=3, start=.03, end=.03), brush([(122, 540), (170, 547), (220, 550), (270, 547), (318, 540)], w=1.3, start=.03, end=.03),
      brush([(122, 566), (170, 573), (220, 576), (270, 573), (318, 566)], w=2.4, start=.03, end=.03), brush([(124, 528), (122, 566)], w=2.6, start=0, end=0, wob=0), brush([(316, 528), (318, 566)], w=2.6, start=0, end=0, wob=0)]
b.append(hatch(col.intersection(box(250, 548, 330, 580)), 65, 3.2, .8)); b.append(hu(col.intersection(box(120, 548, 160, 580)), 65, 4, .6))
plate('great-articles', 'Ink drawing: the point of a pen nib; its slit runs down from the tip to a golden sun, and from the sun becomes a road between hills, where a small walker with a bag is setting out', b, '-130 -84 700 666')

# A banyan growing out of an inkpot
b = []
pot = [(168, 470), (160, 484), (150, 500), (150, 526), (164, 546), (220, 552), (276, 546), (290, 526), (290, 500), (280, 484), (272, 470)]
pc = catmull(pot, 6); P_ = Polygon(pc)
b += [brush(pc, w=2.8, start=.03, end=.03, smooth=False), brush(arc(220, 468, 53, 9, 0, 360, 44), w=2.2, start=.02, end=.02, wob=.1, smooth=False)]
b.append(hu(P_.intersection(box(238, 480, 300, 560)), 60, 4, .7)); b.append(hu(P_.intersection(box(262, 480, 300, 560)), -35, 4, .6))
b += [brush([(153, 506), (220, 517), (287, 506)], w=1.4), brush([(152, 513), (220, 524), (288, 513)], w=1)]
# trunk: many strands twisted together
for k, (x0, x1) in enumerate([(188, 176), (197, 190), (206, 204), (216, 214), (226, 224), (236, 236), (246, 250), (252, 264)]):
    b.append(brush([(x0, 466), (x0 + R.uniform(-5, 5) + (220 - x0) * .25, 410), (x1 + R.uniform(-5, 5), 350), (x1 + (x1 - 220) * .12, 330)], w=9 if k in (0, 7) else R.uniform(4, 7), start=.04, end=.3))
b.append(hatch(Polygon([(226, 464), (250, 464), (244, 400), (256, 330), (232, 330)]), 80, 3, .7))
# boughs
boughs = [[(194, 392), (182, 336), (150, 292), (104, 268), (58, 262)], [(203, 380), (194, 314), (168, 256), (128, 214), (92, 190)], [(213, 372), (213, 306), (208, 240), (196, 186), (180, 140)],
          [(227, 372), (229, 306), (240, 240), (252, 188), (268, 142)], [(237, 380), (246, 314), (278, 254), (318, 214), (352, 192)], [(246, 392), (258, 336), (294, 292), (338, 268), (384, 264)]]
for q in boughs: b.append(brush(q, w=9.5, start=.2, end=.75))
# crown: clusters of small leaves
cl = [(60, 244, 38), (92, 196, 42), (128, 152, 42), (176, 116, 44), (226, 98, 44), (274, 116, 44), (320, 152, 42), (354, 194, 42), (384, 244, 36), (150, 214, 34), (206, 168, 36), (256, 172, 34), (304, 216, 34), (118, 250, 26), (334, 252, 26), (222, 218, 30), (176, 186, 30), (264, 184, 30), (92, 236, 30), (356, 238, 30), (182, 240, 22), (276, 240, 22), (148, 176, 28), (300, 178, 28)]
dark, tint = [], []
for cx, cy, r in cl:
    for _ in range(int(r * 1.75)):
        a = R.uniform(0, math.tau); d = r * math.sqrt(R.random()); x, y = cx + d * math.cos(a), cy + d * .82 * math.sin(a)
        t = R.uniform(-.9, .9) + (math.pi if R.random() < .5 else 0); l = R.uniform(9, 13)
        dx, dy = l * math.cos(t), l * math.sin(t); nx, ny = -dy * .42, dx * .42  # a leaf: two curves, tip to tip
        s = f'M{x:.0f} {y:.0f}q{dx / 2 + nx:.1f} {dy / 2 + ny:.1f} {dx:.1f} {dy:.1f}q{-dx / 2 - nx:.1f} {-dy / 2 - ny:.1f} {-dx:.1f} {-dy:.1f}'
        (dark if (y - cy) > -r * .15 + R.uniform(-9, 9) else tint).append(s)
b.append('<path d="' + ''.join(dark) + '"/>'); b.append('<path class="uf" d="' + ''.join(tint) + '"/>')
# hanging roots, like strokes of a pen; some have reached the ground
gy = 524
for x, y0, y1, w in [(62, 272, gy, 4.4), (88, 276, 440, 1.6), (74, 270, 400, 1.3), (106, 280, 384, 1.5), (140, 288, gy + 3, 3.2), (124, 290, 404, 1.4), (322, 286, gy + 2, 3.4), (308, 290, 430, 1.5), (340, 280, 398, 1.4), (356, 276, gy, 4.2), (372, 272, 452, 1.6), (292, 300, 396, 1.3)]:
    if y1 >= gy: b.append(brush([(x, y0), (x + R.uniform(-5, 5), (y0 + y1) / 2), (x, y1 - 8), (x + R.uniform(-2, 2), y1)], w=w, start=.3, end=.02))
    else: b.append(brush([(x, y0), (x + R.uniform(-5, 5), (y0 + y1) / 2), (x + R.uniform(-4, 4), y1)], w=w, start=.1, end=.6))
for x in (62, 140, 322, 356):
    b += [brush([(x, 516), (x - 9, 526)], w=2.2, start=0, end=.6, wob=0), brush([(x, 516), (x + 9, 527)], w=2.2, start=0, end=.6, wob=0)]
# ground
b += [brush([(26, 530), (80, 527), (146, 530)], w=1.8, start=.4, end=.2), brush([(292, 530), (360, 527), (416, 530)], w=1.8, start=.2, end=.4)]
b.append(hu(Polygon([(40, 533), (146, 533), (128, 544), (66, 544)]), 0, 3, .6)); b.append(hu(Polygon([(296, 533), (402, 533), (376, 544), (312, 544)]), 0, 3, .6))
# the reader, cross-legged between the roots on the left
rx, ry = 98, 526
b.append(ink_poly(arc(rx + 1, ry - 48, 7.4, 8.6, 0, 360, 20)))
b.append('<path d="' + I.rel(catmull([(rx - 5, ry - 39), (rx - 12, ry - 32), (rx - 11, ry - 10), (rx + 11, ry - 10), (rx + 10, ry - 32), (rx + 5, ry - 39)], 5)) + '"/>')
b.append(brush([(rx - 6, ry - 8), (rx - 20, ry - 5), (rx - 4, ry), (rx + 8, ry - 1)], w=7, start=.05, end=.2, wob=0)); b.append(brush([(rx + 6, ry - 8), (rx + 19, ry - 5), (rx + 3, ry)], w=7, start=.05, end=.2, wob=0))
b.append(brush([(rx + 8, ry - 30), (rx + 16, ry - 20), (rx + 14, ry - 15)], w=3, start=0, end=.2, wob=0))
b.append(brush([(rx + 6, ry - 15), (rx + 13, ry - 19), (rx + 20, ry - 25)], w=2.4, start=0, end=0, wob=0)); b.append(brush([(rx + 6, ry - 13), (rx + 16, ry - 13), (rx + 25, ry - 18)], w=2.4, start=0, end=0, wob=0))
# the gold leaf coming down
b.append(f'<g transform="translate(112 424) rotate(38)"><path fill="{GOLD}" d="M0 -13C10 -9 11 4 0 14C-11 4 -10 -9 0 -13Z"/></g>')
b.append(U(brush([(128, 380), (118, 391), (124, 401), (116, 411)], w=1, start=.6, end=.2)))
plate('kaaljayi-lekh', 'रेखाचित्र: पुरानी दवात से एक बड़ा बरगद उगा है; उसकी लटकती जड़ें क़लम की लकीरों जैसी ज़मीन तक आती हैं, जड़ों के बीच एक पाठक किताब लिये बैठा है, और एक सुनहरा पत्ता उसकी ओर गिर रहा है', b, '-75 12 590 546')
