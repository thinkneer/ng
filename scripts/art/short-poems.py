"""Ink plates for four short poems on the Library's one-sitting shelves (20 Dec 2026).
Picture briefs sit above each figure in content/library/<id>/fulltext.md.
python3 scripts/art/short-poems.py <sada-na|if|invictus|the-road-not-taken> /tmp/plate.svg"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

W, H = 600, 400


def ell(cx, cy, rx, ry, a0=0, a1=360, step=15):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]


def finish(name, label, out, back, gold):
    body = merge(out)
    if back: body += ['<g opacity=".6">' + ''.join(merge(back)) + '</g>']
    if gold: body.append(f'<path fill="{GOLD}" d="{"".join(gold)}"/>')
    s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
         + ''.join(body).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
    return s


def leaf_crown(o, rnd, cx, cy, rx, ry, n, size=6, w=1.0):
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi); r = math.sqrt(rnd.random())
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
        b = rnd.uniform(-0.6, 0.6) + math.pi / 2 * (1 if rnd.random() < .5 else -1) * 0.4
        o.append('<path d="' + dash_d(x, y, x + size * math.cos(b), y + size * math.sin(b), w * 1.6) + '"/>')


# ---------------------------------------------------------------- सदा न संग सहेलियाँ
def sada_na():
    rnd = random.Random(1600)
    out, back, gold = [], [], []
    o = out.append
    # the low sun on the horizon: the one gold accent (half-disc and a few rays)
    sx, sy = 492, 262
    gold.append(rel(ell(sx, sy, 22, 22, 180, 360, 10)))
    for a in range(196, 345, 18):
        r = math.radians(a)
        gold.append(dash_d(sx + 28 * math.cos(r), sy + 28 * math.sin(r), sx + 40 * math.cos(r), sy + 40 * math.sin(r), 2.2))
    # far dunes, lighter
    b = back.append
    b(brush([(-4, 250), (80, 236), (170, 246), (260, 228), (360, 244), (452, 258), (604, 252)], w=1.0, wob=0.3))
    b(brush([(300, 268), (410, 262), (540, 266), (604, 262)], w=0.7, wob=0.3))
    # the ground line and ripples of sand
    o(brush([(-4, 300), (120, 294), (260, 302), (420, 296), (604, 302)], w=1.4, wob=0.35, start=0.1, end=0.1))
    for k in range(9):
        y = 318 + k * 9 + rnd.uniform(-2, 2); x0 = rnd.uniform(-10, 300); L = rnd.uniform(60, 160)
        o(brush([(x0, y), (x0 + L / 2, y - 2), (x0 + L, y + 1)], w=0.6, wob=0.3, start=0.3, end=0.4))
    # khejri tree, left of centre: a twisted trunk and spreading branches
    tl = [(196, 300), (200, 262), (192, 226), (198, 196)]
    tr = [(214, 300), (212, 262), (206, 226), (210, 196)]
    o(brush(tl, w=1.8, wob=0.3)); o(brush(tr, w=1.5, wob=0.3))
    o(hatch(Polygon(catmull(tl, 4) + catmull(tr, 4)[::-1]), angle=-75, gap=2.4, w=0.4))
    for br in ([(200, 200), (170, 170), (132, 156), (100, 150)], [(204, 198), (214, 160), (232, 132)],
               [(208, 200), (250, 178), (292, 170), (324, 172)], [(196, 214), (164, 206), (140, 196)],
               [(170, 170), (160, 140), (150, 124)], [(250, 178), (262, 150), (276, 136)]):
        o(brush(br, w=1.3, wob=0.25, start=0.1, end=0.7))
    for (cx, cy, rx, ry, n) in ((112, 146, 40, 16, 70), (160, 126, 30, 16, 50), (226, 124, 40, 18, 80),
                                (282, 138, 36, 16, 60), (318, 164, 34, 14, 55), (146, 190, 28, 10, 35)):
        leaf_crown(out, rnd, cx, cy, rx, ry, n, size=5.5, w=0.9)
    # the shade: a long hatched shadow sliding away from the tree, to the left (the sun is low on the right)
    shade = Polygon(catmull([(196, 301), (150, 306), (100, 314), (40, 322), (-6, 326)], 4)
                    + catmull([(-6, 350), (40, 346), (110, 330), (170, 312), (214, 302)], 4)).buffer(0)
    shade = shade.union(Polygon(ell(52, 336, 62, 15, 0, 360, 12)))
    o(hatch(shade.intersection(box(-6, 300, W, H)), angle=-6, gap=2.0, w=0.5))
    # a water pot and an empty cot, left behind in the sun where the shade was at noon
    px, py = 262, 298
    o(brush(ell(px, py - 14, 13, 14, -200, 20, 15), w=1.3, wob=0.05, smooth=False))
    o(brush([(px - 6, py - 27), (px - 5, py - 33), (px + 5, py - 33), (px + 6, py - 27)], w=1.1, wob=0.05, smooth=False))
    o(hatch(Polygon(ell(px + 3, py - 14, 9, 12, -70, 90, 15) + [(px + 3, py - 2)]), angle=80, gap=2.2, w=0.4))
    cot = [(292, 290), (370, 284)]
    o(brush(cot, w=1.4, wob=0.1, smooth=False)); o(brush([(300, 298), (378, 292)], w=1.1, wob=0.1, smooth=False))
    for (x, y) in ((294, 290), (368, 284), (302, 298), (376, 292)):
        o(brush([(x, y), (x + 1, y + 14)], w=1.3, wob=0, smooth=False))
    for k in range(1, 9):   # the woven string of the cot
        t = k / 9
        o(line([(292 + 78 * t, 290 - 6 * t), (300 + 78 * t, 298 - 6 * t)], w=0.4, wob=0.1))
    # birds leaving
    for (x, y, s) in ((402, 92, 7), (424, 80, 6), (446, 98, 5)):
        o(brush([(x - s, y), (x - s / 3, y - s / 2), (x, y)], w=0.9, wob=0.05, start=0.2, end=0.1))
        o(brush([(x, y), (x + s / 3, y - s / 2), (x + s, y)], w=0.9, wob=0.05, start=0.1, end=0.2))
    label = ('Ink drawing: a lone khejri tree on the Rajasthan sand at sunset; its shade has slid far to the left, '
             'leaving a water pot and an empty cot out in the light; birds leave, and the low sun is the one gold mark')
    return finish('sada-na', label, out, back, gold)


# ---------------------------------------------------------------- If—
def if_():
    rnd = random.Random(1910)
    out, back, gold = [], [], []
    o = out.append
    # ground
    o(brush([(-4, 330), (160, 326), (330, 332), (604, 326)], w=1.3, wob=0.3, start=0.1, end=0.1))
    # a dry-stone wall, broken in the middle; stones fallen on the ground; the wall being built back up
    def stone(x, y, w_, h_, hatch_it=False, g=False):
        pts = [(x + rnd.uniform(0, 3), y + rnd.uniform(0, 2)), (x + w_ - rnd.uniform(0, 3), y + rnd.uniform(0, 2)),
               (x + w_ + rnd.uniform(-1, 1), y + h_ / 2), (x + w_ - rnd.uniform(0, 3), y + h_),
               (x + rnd.uniform(0, 3), y + h_), (x + rnd.uniform(-1, 1), y + h_ / 2)]
        if g:
            gold.append(rel(pts)); return
        o(brush(pts + [pts[0]], w=1.1, wob=0.2, smooth=False, start=0.02, end=0.02))
        if hatch_it: o(hatch(Polygon(pts).buffer(-1.5), angle=rnd.choice([40, 60, -50]), gap=2.6, w=0.4))
    rows = [(300, 30), (270, 30), (240, 30), (210, 30)]
    for i, (y, h_) in enumerate(rows):
        x = -10 + (i % 2) * 22
        while x < 610:
            w_ = rnd.uniform(44, 64)
            gap_l = 238 - i * 18; gap_r = 360 + i * 22   # the break widens towards the top
            if not (gap_l < x + w_ / 2 < gap_r) or i == 0:
                stone(x, y, w_, h_ - 2, hatch_it=rnd.random() < 0.35)
            x += w_ + 2
    # the rebuilt course in the gap: two stones set, the third (gold) being lowered into place
    stone(244, 270, 52, 28, hatch_it=True); stone(298, 270, 50, 28)
    stone(350, 241, 46, 26, g=True)
    # fallen stones at the foot
    for (x, y, w_, h_) in ((150, 338, 40, 20), (402, 340, 46, 22), (446, 352, 34, 18), (196, 352, 30, 16), (300, 350, 38, 18)):
        stone(x, y, w_, h_, hatch_it=True)
    # worn-out tools on the ground: a trowel with a worn blade and a mallet with a split handle
    o(brush([(470, 318), (520, 312)], w=2.2, wob=0.05, smooth=False, start=0.1, end=0.1))
    o(brush([(520, 312), (526, 300), (548, 300), (552, 312), (520, 312)], w=1.0, wob=0.1, smooth=False))
    o(hatch(Polygon([(520, 312), (526, 300), (548, 300), (552, 312)]), angle=90, gap=2.4, w=0.4))
    o(brush([(70, 320), (128, 300)], w=1.8, wob=0.1, smooth=False))
    o(brush([(96, 313), (104, 309)], w=0.5, wob=0, smooth=False))   # the crack
    o(brush([(122, 292), (142, 286), (148, 302), (128, 308), (122, 292)], w=1.2, wob=0.1, smooth=False))
    o(hatch(Polygon([(122, 292), (142, 286), (148, 302), (128, 308)]), angle=20, gap=2.2, w=0.4))
    # a dawn sky line, faint
    b = back.append
    b(brush([(-4, 120), (140, 112), (300, 118), (460, 108), (604, 116)], w=0.7, wob=0.4))
    label = ('Ink drawing: a dry-stone wall broken in the middle, with stones fallen at its foot; two stones have been '
             'set back in the gap and a third, in gold, is going into place; a worn trowel and a cracked mallet lie on the ground')
    return finish('if', label, out, back, gold)


# ---------------------------------------------------------------- Invictus
def invictus():
    rnd = random.Random(1875)
    out, back, gold = [], [], []
    o = out.append
    cx, cy, R = 300, 236, 92
    # the night: slanting storm rain hatched across the whole plate, kept off the wheel
    wheel_zone = Point(cx, cy).buffer(R + 38)
    sky = box(0, 0, W, H).difference(wheel_zone)
    o(hatch(sky.intersection(box(0, 0, W, 300)), angle=72, gap=7.5, w=0.45, jitter=1.4, minlen=6))
    # a break in the clouds, top right, and one star in it: the gold accent
    clear = Point(470, 70).buffer(44)
    out[-1:] = [hatch(sky.intersection(box(0, 0, W, 300)).difference(clear), angle=72, gap=7.5, w=0.45, jitter=1.4, minlen=6)]
    o(brush(ell(470, 70, 46, 40, 150, 390, 15), w=0.9, wob=0.5, start=0.4, end=0.4))
    st = []
    for k in range(8):
        a = k * math.pi / 4; r1 = 11 if k % 2 == 0 else 4.5
        st.append((470 + r1 * math.cos(a - math.pi / 2), 70 + r1 * math.sin(a - math.pi / 2)))
    gold.append(rel(st))
    # the ship's wheel
    o(brush(ell(cx, cy, R, R, 0, 360, 8), w=2.0, wob=0.08, smooth=False, start=0.02, end=0.02))
    o(brush(ell(cx, cy, R - 12, R - 12, 0, 360, 8), w=1.0, wob=0.08, smooth=False, start=0.02, end=0.02))
    ring = Point(cx, cy).buffer(R).difference(Point(cx, cy).buffer(R - 12))
    o(hatch(ring, angle=30, gap=2.6, w=0.4))
    o(brush(ell(cx, cy, 18, 18, 0, 360, 15), w=1.5, wob=0.05, smooth=False))
    o(hatch(Point(cx, cy).buffer(17), angle=-30, gap=2.2, w=0.45))
    for k in range(8):
        a = k * math.pi / 4 + 0.2
        x0, y0 = cx + 18 * math.cos(a), cy + 18 * math.sin(a)
        x1, y1 = cx + (R + 30) * math.cos(a), cy + (R + 30) * math.sin(a)
        nx, ny = -math.sin(a), math.cos(a)
        o(brush([(x0, y0), (x1, y1)], w=2.0, wob=0.05, smooth=False, start=0.1, end=0.1))
        # the turned handle beyond the rim
        hx, hy = cx + (R + 8) * math.cos(a), cy + (R + 8) * math.sin(a)
        o(brush([(hx + nx * 4, hy + ny * 4), (x1 + nx * 3, y1 + ny * 3)], w=0.9, wob=0.05, smooth=False))
        o(brush([(hx - nx * 4, hy - ny * 4), (x1 - nx * 3, y1 - ny * 3)], w=0.9, wob=0.05, smooth=False))
    # the binnacle post below and the deck, a dark sea beyond the rail
    o(brush([(cx - 10, cy + 18), (cx - 14, 370)], w=1.6, wob=0.1)); o(brush([(cx + 10, cy + 18), (cx + 14, 370)], w=1.6, wob=0.1))
    o(hatch(Polygon([(cx - 10, cy + 20), (cx + 10, cy + 20), (cx + 14, 370), (cx - 14, 370)]), angle=90, gap=2.4, w=0.4))
    o(brush([(-4, 370), (200, 366), (400, 372), (604, 366)], w=1.4, wob=0.3))
    for k in range(5):
        o(brush([(-4, 378 + k * 5), (604, 376 + k * 5)], w=0.4, wob=0.6, start=0.2, end=0.2))
    o(brush([(-4, 300), (604, 296)], w=1.0, wob=0.3))                  # the rail
    for k, y in enumerate((318, 336, 352)):   # wave crests beyond the rail, left and right
        for x0 in (20, 440):
            o(brush([(x0, y), (x0 + 40, y - 8), (x0 + 80, y), (x0 + 120, y - 6)], w=0.7, wob=0.4, start=0.3, end=0.3))
    label = ("Ink drawing: a ship's wheel at night, unmanned but steady, with slanting rain hatched all around it; "
             'high in a break in the storm clouds one gold star')
    return finish('invictus', label, out, back, gold)


# ---------------------------------------------------------------- The Road Not Taken
def road():
    rnd = random.Random(1916)
    out, back, gold = [], [], []
    o = out.append
    # the fork: one path from the foreground, splitting; left = worn (bare, edged), right = grassy, fewer marks
    o(brush([(250, 400), (270, 330), (288, 286)], w=1.3, wob=0.25)); o(brush([(360, 400), (334, 330), (312, 286)], w=1.3, wob=0.25))
    # left road: bends away into the undergrowth
    o(brush([(288, 286), (248, 256), (196, 240), (150, 236)], w=1.2, wob=0.25, end=0.7))
    o(brush([(300, 276), (262, 250), (214, 232), (168, 226)], w=1.0, wob=0.25, end=0.7))
    # right road: grassier, its edges broken by tufts
    o(brush([(312, 286), (352, 254), (400, 236), (444, 228)], w=1.0, wob=0.3, end=0.7))
    o(brush([(300, 276), (336, 248), (384, 228), (430, 220)], w=0.8, wob=0.3, end=0.7))
    wornl = Polygon(catmull([(288, 286), (248, 256), (196, 240), (150, 236)], 4) + catmull([(168, 226), (214, 232), (262, 250), (300, 276)], 4)).buffer(0)
    o(hatch(wornl, angle=-10, gap=3.2, w=0.4, jitter=0.8))
    trunk_path = Polygon([(250, 400), (288, 286), (312, 286), (360, 400)])
    o(hatch(trunk_path, angle=-80, gap=5.5, w=0.35, jitter=1.5, minlen=4))
    for k in range(26):   # grass tufts on the right road
        t = rnd.random(); x = 312 + (444 - 312) * t + rnd.uniform(-8, 8); y = 286 - (286 - 226) * t + rnd.uniform(-4, 6)
        for j in (-1, 0, 1):
            o(brush([(x, y), (x + j * 2.5, y - 5 - rnd.uniform(0, 3))], w=0.6, wob=0, start=0.1, end=0.9))
    # fallen yellow leaves "no step had trodden black": the gold, on the grassy road only
    for k in range(34):
        t = rnd.random(); x = 316 + (430 - 316) * t + rnd.uniform(-10, 10); y = 282 - (282 - 226) * t + rnd.uniform(-6, 6)
        a = rnd.uniform(0, math.pi)
        gold.append(dash_d(x, y, x + 4.5 * math.cos(a), y + 4.5 * math.sin(a), 2.6))
    for k in range(10):   # and a few drifting down
        x, y = rnd.uniform(330, 520), rnd.uniform(90, 200); a = rnd.uniform(0, math.pi)
        gold.append(dash_d(x, y, x + 5 * math.cos(a), y + 5 * math.sin(a), 2.8))
    # the wood: birch and maple trunks, near ones dark and full height, far ones lighter
    def trunk(x, top, bot, wd, dark=True, g=o):
        l = [(x - wd / 2, bot), (x - wd / 2 + rnd.uniform(-2, 2), (top + bot) / 2), (x - wd / 2 + 1, top)]
        r = [(x + wd / 2, bot), (x + wd / 2 + rnd.uniform(-2, 2), (top + bot) / 2), (x + wd / 2 - 1, top)]
        g(brush(l, w=1.4 if dark else 0.9, wob=0.2, start=0.05, end=0.05)); g(brush(r, w=1.2 if dark else 0.8, wob=0.2, start=0.05, end=0.05))
        if dark: g(hatch(Polygon(l + r[::-1]).buffer(0), angle=-80, gap=2.4, w=0.4))
        else:
            for y in range(int(top) + 10, int(bot), 22):   # birch marks
                g(brush([(x - wd / 2, y), (x - wd / 2 + wd * 0.5, y - 1)], w=1.4, wob=0))
    for (x, wd) in ((40, 22), (110, 16), (520, 20), (578, 26)):
        trunk(x, -6, 380, wd)
    b = back.append
    for (x, wd) in ((180, 10), (226, 8), (372, 9), (412, 11), (468, 10), (150, 7)):
        trunk(x, 40, 246 if x < 300 else 232, wd, dark=False, g=b)
    # canopy edges overhead, broken
    for (cx, cy, rx, ry, n) in ((70, 40, 90, 40, 140), (540, 34, 90, 40, 140), (300, 20, 120, 24, 90)):
        leaf_crown(back, rnd, cx, cy, rx, ry, n, size=6, w=0.9)
    # undergrowth where the left road bends out of sight
    for k in range(40):
        x = rnd.uniform(120, 210); y = rnd.uniform(222, 250)
        b(brush([(x, y), (x + rnd.uniform(-4, 4), y - rnd.uniform(5, 10))], w=0.7, wob=0.1, start=0.1, end=0.9))
    label = ('Ink drawing: a path through an autumn wood splits in two; the left road is worn bare and bends away into the undergrowth, '
             'the right is grassy, and only on it lie the fallen leaves, in gold')
    return finish('road', label, out, back, gold)


PLATES = {'sada-na': sada_na, 'if': if_, 'invictus': invictus, 'the-road-not-taken': road}
if __name__ == '__main__':
    name = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else f'{name}.svg'
    open(p, 'w').write(PLATES[name]())
    print(p, os.path.getsize(p))
