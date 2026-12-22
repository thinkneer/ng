"""Plate for आकाशदीप (Jaishankar Prasad, 1929). Picture brief in content/library/akashdeep/fulltext.md.
python3 scripts/art/akashdeep.py /tmp/plate.svg"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

_brush = brush
def brush(pts, n=3, **k): return _brush(pts, n=n, **k)      # fewer points: the plate stays light
W, H = 600, 400
rnd = random.Random(1929)
out, back, gold = [], [], []
o, b, g = out.append, back.append, gold.append
def P(pts, n=5): return Polygon(catmull(pts, n)).buffer(0)

# ---------- shapes that stand in front of the sea ----------
hair = [(207, 112), (221, 106), (234, 112), (240, 126), (243, 146), (252, 170), (268, 192), (292, 206), (272, 212), (262, 210), (268, 224), (246, 218), (236, 228), (224, 214), (212, 190), (204, 164), (200, 136)]
body = [(196, 164), (184, 172), (182, 196), (192, 226), (186, 262), (178, 300), (170, 340), (164, 374), (200, 380), (246, 378), (274, 372), (262, 330), (252, 286), (246, 250), (250, 226), (254, 200), (250, 178), (240, 166)]
veil = [(246, 178), (270, 200), (276, 226), (286, 244), (310, 234), (336, 232), (344, 256), (322, 257), (300, 266), (274, 268), (250, 252)]
arm = [(188, 170), (172, 154), (160, 134), (152, 112), (160, 108), (170, 126), (184, 144), (200, 158)]
front = unary_union([P(hair), P(body), P(veil), P(arm)])
wall = Polygon([(0, 316), (120, 306), (300, 304), (430, 312), (520, 330), (520, 400), (0, 400)])
solid = unary_union([front.buffer(3), wall])

# ---------- the sea at dawn ----------
hz = 214
def sea(x0, x1, y, w):
    for s in [LineString([(x0, y), (x1, y)]).difference(solid)]:
        for l in ([s] if s.geom_type == 'LineString' else list(getattr(s, 'geoms', []))):
            if l.is_empty or l.length < 5: continue
            (a, _), (c, _) = l.coords[0], l.coords[-1]
            b(brush([(a, y), ((a + c) / 2, y + rnd.uniform(-1, 1)), (c, y)], w=w, wob=.25, start=.45, end=.45))
sea(20, 176, hz, .8); sea(262, 392, hz, .8); sea(420, 590, hz, .7)
ships = [(404, 262, 1.0), (486, 238, .6), (536, 226, .4), (569, 219, .26)]
def near_ship(x, y): return any(abs(x - sx) < 46 * s and -10 * s < y - sy < 7 * s for sx, sy, s in ships)
y = hz + 5
while y < 330:
    x = rnd.uniform(4, 40)
    while x < 590:
        L = (6 + (y - hz) * .28) * rnd.uniform(.6, 1.5)
        if not near_ship(x + L / 2, y) and rnd.random() < .62 and x + L < 594: sea(x, x + L, y, .55 + (y - hz) * .008)
        x += L + rnd.uniform(8, 30) * (1 + (y - hz) / 90)
    y += 3.6 + (y - hz) * .085

# ---------- the ships going home, one behind another ----------
def ship(x, y, s, k):
    Q = lambda pts: [(x + u * s, y + v * s) for u, v in pts]
    hull = Q([(-46, -16), (-40, -4), (-28, 4), (0, 7), (26, 4), (40, -5), (50, -22), (42, -14), (24, -8), (0, -6), (-24, -8), (-38, -14), (-46, -16)])
    b(brush(hull, w=1.0 + .9 * s, wob=.1)); b(hatch(P(hull, 3), angle=0, gap=max(1.3, 2.1 * s), w=.7))
    b(brush(Q([(-46, -16), (-52, -26), (-46, -30), (-42, -24)]), w=.6 + s, wob=0))                      # curled stern
    b(brush(Q([(0, -6), (1, -40), (0, -82)]), w=.7 + s, wob=0, start=.1))
    sail = Q([(-25, -74), (0, -78), (27, -74), (36, -50), (31, -20), (4, -24), (-22, -18), (-15, -46), (-25, -74)])
    b(brush(Q([(-29, -74), (0, -78), (31, -74)]), w=.8 + s, wob=0)); b(brush(Q([(27, -74), (36, -50), (31, -20)]), w=.6 + .9 * s, wob=0)); b(brush(Q([(-25, -74), (-15, -46), (-22, -18)]), w=.5 + .8 * s, wob=0)); b(brush(Q([(-22, -18), (4, -24), (31, -20)]), w=.5 + .8 * s, wob=0))
    if k < 3:
        shade = Polygon(Q([(12, -76), (27, -74), (36, -50), (31, -20), (14, -23), (21, -50)]))
        b(hatch(shade, angle=84, gap=max(1.4, 2.6 * s), w=.55))
        for u in (-9, 4): b(brush(Q([(u, -75), (u + 9, -48), (u + 5, -23)]), w=.5, wob=0))
    b(brush(Q([(0, -82), (9, -86), (18, -82)]), w=.6 + .8 * s, wob=0))                                 # pennant
    if k < 2:
        b(brush(Q([(0, -80), (-22, -46), (-40, -15)]), w=.45, wob=0)); b(brush(Q([(1, -80), (28, -44), (46, -20)]), w=.45, wob=0))
        for u in (-26, -14, -2, 10, 22): b(brush(Q([(u, 1), (u - 7, 12)]), w=.6 + .4 * s, wob=0))
        for u in (-30, -20, 14): b(brush(Q([(u, -9), (u, -15)]), w=1.6 * s + .4, wob=0))
    for i in range(4): b(brush(Q([(-56 - i * 13, 8 + i * 2.5), (-46 - i * 13, 7 + i * 2.5)]), w=.7, wob=0))   # wake
for k, (x, yy, s) in enumerate(ships): ship(x, yy, s, k)

# ---------- hills of the island, far left ----------
ridge = [(14, 212), (38, 190), (62, 180), (84, 190), (104, 178), (128, 194), (158, 212)]
b(brush(ridge, w=1.1, start=.4, end=.4)); b(hatch(P(ridge + [(86, 214)], 3).intersection(box(0, 0, 176, 213)), angle=62, gap=4.2, w=.45))

# ---------- the last stars, and birds ----------
def star(x, y, r):
    b(brush([(x, y - r), (x, y + r)], w=1.0, wob=0, start=.5, end=.5)); b(brush([(x - r, y), (x + r, y)], w=1.0, wob=0, start=.5, end=.5))
for x, y_, r in ((40, 44, 4), (74, 96, 3), (252, 40, 3.5), (330, 44, 4), (398, 78, 3), (376, 26, 3), (470, 48, 3.5), (54, 140, 2.6), (312, 104, 2.6)): star(x, y_, r)
for x, y_, s in ((452, 118, 1), (478, 106, .8), (496, 124, .7), (520, 108, .55)):
    b(brush([(x - 11 * s, y_ - 3 * s), (x - 5 * s, y_ - 6 * s), (x, y_)], w=1.1, wob=0)); b(brush([(x, y_), (x + 6 * s, y_ - 6 * s), (x + 12 * s, y_ - 2 * s)], w=1.1, wob=0))

# ---------- the bamboo, the cord and the lamp ----------
o(brush([(108, 372), (118, 250), (126, 130), (132, 18)], w=3.4, start=.04, end=.2, wob=.2))
o(brush([(112, 372), (122, 250), (129, 130), (134, 18)], w=1.0, start=.04, end=.2, wob=.2))
for t in (330, 286, 240, 194, 148, 102, 58): xx = 111 + (372 - t) * .064; o(brush([(xx - 5, t), (xx, t + 2), (xx + 6, t)], w=1.6, wob=0))
o(brush([(124, 30), (150, 24), (184, 24), (214, 28)], w=2.2, start=.1, end=.3, wob=.1)); o(brush([(131, 58), (150, 40), (168, 25)], w=1.3, wob=0))
lx, ly = 206, 58
o(line([(156, 110), (140, 60), (134, 26)], w=.8, wob=0)); o(line([(lx, 28), (lx, ly - 16)], w=.8, wob=0))
o(brush([(lx - 12, ly - 7), (lx, ly - 17), (lx + 12, ly - 7)], w=1.6, wob=0, smooth=False)); o(brush([(lx - 14, ly - 7), (lx + 14, ly - 7)], w=1.6, wob=0))
o(brush([(lx - 11, ly - 7), (lx - 9, ly + 19)], w=1.4, wob=0)); o(brush([(lx + 11, ly - 7), (lx + 9, ly + 19)], w=1.4, wob=0)); o(brush([(lx - 4, ly - 7), (lx - 3.4, ly + 19)], w=.6, wob=0)); o(brush([(lx + 4, ly - 7), (lx + 3.4, ly + 19)], w=.6, wob=0))
o(brush([(lx - 12, ly + 19), (lx + 12, ly + 19)], w=2, wob=0)); o(brush([(lx - 6, ly + 21), (lx, ly + 28), (lx + 6, ly + 21)], w=1.2, wob=0))
g(brush([(lx, ly + 17), (lx - 1.5, ly + 9), (lx + .8, ly - 4)], w=9, wob=0, start=.35, end=.9, colour=GOLD, n=6))
for i in range(16):
    a = math.radians(i * 22.5 + 11); r0, r1 = 27, (42 if i % 2 else 35)
    if abs(math.sin(a)) > .75: continue
    g(brush([(lx + r0 * math.cos(a), ly + 5 + r0 * math.sin(a)), (lx + r1 * math.cos(a), ly + 5 + r1 * math.sin(a))], w=1.7, wob=0, colour=GOLD))

# ---------- Champa, seen from behind, watching ----------
# raised arm and the hand on the cord
o(brush([(190, 172), (174, 154), (163, 134), (154, 114)], w=2.0, start=.1, end=.15)); o(brush([(203, 158), (186, 144), (173, 126), (163, 109)], w=1.8, start=.1, end=.15))
o(brush([(154, 114), (152.5, 108), (154, 103)], w=1.4, wob=0)); o(brush([(163, 109), (163.5, 105), (161.5, 102)], w=1.4, wob=0))
for k, (x0, x1) in enumerate(((152.5, 162), (151.5, 161.5), (151.5, 160.5), (153, 159.5))):                    # fingers closed round the cord
    y_ = 107.5 - k * 3.1; o(brush([(x0, y_), ((x0 + x1) / 2, y_ - 1.8), (x1, y_ - .4)], w=1.7, wob=0, start=.3, end=.3))
o(brush([(162, 106), (158, 103), (155, 104.5)], w=1.5, wob=0))
o(brush([(157, 119), (162, 119), (167, 115)], w=1.7, wob=0)); o(brush([(159, 123), (164, 123), (169, 119)], w=1.2, wob=0))        # bangles
# hair: a dark mass blown toward the sea
def lock(pts, w): o(brush(pts, w=w, start=.12, end=.75, wob=.3))
for pts, w in (([(207, 113), (200, 136), (204, 166), (214, 194), (226, 216)], 5), ([(212, 109), (206, 136), (210, 168), (222, 200), (238, 226)], 6), ([(219, 107), (214, 136), (218, 166), (232, 198), (256, 220)], 7),
               ([(226, 108), (223, 134), (228, 162), (244, 192), (272, 210)], 7), ([(233, 112), (232, 136), (238, 160), (256, 186), (290, 206)], 6), ([(238, 120), (240, 142), (250, 166), (272, 188), (304, 196)], 4),
               ([(240, 150), (258, 178), (284, 190), (314, 184)], 2), ([(230, 190), (248, 214), (270, 226)], 2.4), ([(216, 190), (222, 212), (232, 232)], 2.4)): lock(pts, w)
o(hatch(P(hair, 4).intersection(box(196, 100, 262, 200)), angle=82, gap=1.7, w=.9))
o(brush([(206, 120), (209, 108), (221, 102), (234, 107), (240, 120)], w=2.4, start=.15, end=.15))
for x, y_ in ((209, 121), (214, 116), (220, 114), (227, 115), (233, 119)): o(brush([(x - 2, y_ - 5.5), (x + 1, y_ - 9), (x + 2.5, y_ - 5.5)], w=1.6, wob=0))   # flowers in the hair
# shoulders, the other arm resting on the wall
o(brush([(196, 163), (187, 170), (184, 184), (188, 204), (195, 222)], w=2, start=.15, end=.2)); o(brush([(246, 170), (258, 180), (266, 198), (272, 216), (270, 226), (260, 230), (248, 226)], w=2, start=.15, end=.35))
o(brush([(252, 204), (256, 214), (250, 220)], w=1.1, wob=0)); o(brush([(261, 192), (257, 197), (251, 199)], w=1.3, wob=0))      # the far arm, folded to her heart
# the waist and the long fall of the cloth
o(brush([(195, 222), (189, 244), (184, 276), (176, 316), (166, 366)], w=2.6, start=.1, end=.1)); o(brush([(248, 226), (250, 252), (258, 292), (268, 334), (282, 366)], w=2.4, start=.1, end=.1))
o(brush([(166, 366), (184, 374), (210, 371), (236, 376), (262, 371), (282, 366)], w=2.0, start=.1, end=.1))
o(brush([(191, 230), (210, 238), (232, 238), (249, 231)], w=1.7)); o(brush([(190, 237), (210, 245), (233, 245), (250, 238)], w=1.0))
for pts in ([(200, 244), (194, 290), (184, 366)], [(210, 246), (208, 300), (203, 368)], [(220, 246), (223, 304), (224, 370)], [(231, 246), (238, 304), (246, 370)], [(241, 244), (250, 300), (264, 366)]): o(brush(pts, w=1.3, start=.2, end=.3))
o(hatch(P([(194, 244), (202, 246), (196, 300), (190, 368), (170, 364), (180, 300)], 3), angle=72, gap=2.4, w=.65)); o(hatch(P([(211, 248), (220, 248), (222, 300), (222, 368), (206, 366), (209, 300)], 3), angle=80, gap=2.8, w=.55))
o(hatch(P([(240, 246), (248, 244), (258, 296), (276, 364), (258, 366), (248, 300)], 3), angle=100, gap=2.6, w=.55))
for i in range(20):                                              # border at the hem
    x = 172 + i * 5.5; o(brush([(x, 362 + 3 * math.sin(i * .9)), (x + 2, 367 + 3 * math.sin(i * .9))], w=1.2, wob=0))
# the end of the sari lifted by the wind
o(brush([(240, 236), (262, 246), (286, 246), (310, 236), (334, 234)], w=1.8, start=.2, end=.3)); o(brush([(250, 250), (274, 264), (300, 262), (322, 253), (342, 255)], w=1.7, start=.2, end=.3))
o(brush([(334, 234), (333, 242), (338, 248), (342, 255)], w=1.4, wob=0)); o(brush([(252, 246), (280, 255), (306, 249), (330, 245)], w=.9)); o(hatch(P([(250, 240), (282, 246), (312, 240), (306, 252), (280, 256), (256, 250)], 3), angle=65, gap=2.8, w=.5))

# ---------- the gallery of the lighthouse ----------
def cut(pts, w, **k):
    l = LineString(catmull(pts, 8)).difference(unary_union([P(body), P(veil)]).buffer(1.5))
    for s in ([l] if l.geom_type == 'LineString' else l.geoms):
        if s.length > 6: o(brush([s.interpolate(i / 6, normalized=True).coords[0] for i in range(7)], w=w, **k))
cut([(4, 316), (120, 306), (300, 305), (430, 313), (516, 332)], 2.4, start=.3, end=.3); cut([(10, 326), (120, 316), (300, 315), (424, 322), (506, 340)], 1.3, start=.3, end=.4)
cut([(30, 368), (120, 360), (300, 359), (400, 366), (470, 380)], 1.5, start=.4, end=.5)
blocked = unary_union([P(body).buffer(4), box(100, 300, 124, 380)])
for x in (44, 78, 142, 300, 336, 372, 408, 442):                  # stone balusters
    if blocked.intersects(box(x - 5, 320, x + 5, 360)): continue
    dy = max(0, (x - 330) * .09) + max(0, (110 - x) * .07)
    o(brush([(x - 5, 319 + dy), (x - 2, 330 + dy), (x - 6, 344 + dy), (x - 4, 360 + dy)], w=1.4, wob=.1)); o(brush([(x + 5, 319 + dy), (x + 2, 330 + dy), (x + 6, 344 + dy), (x + 4, 360 + dy)], w=1.4, wob=.1))
    o(hatch(Polygon([(x, 320 + dy), (x + 5, 320 + dy), (x + 2, 330 + dy), (x + 6, 344 + dy), (x + 4, 360 + dy), (x, 360 + dy)]), angle=0, gap=2.2, w=.6, minlen=1))
for x0, y0, x1 in ((40, 384, 96), (130, 390, 178), (296, 386, 350), (372, 392, 430), (210, 392, 270)): o(brush([(x0, y0), (x1, y0 - 1)], w=.9, start=.4, end=.5))

label = ('Ink drawing: at dawn a woman with long wind-blown hair stands with her back to us on the gallery of a lighthouse, one hand on the cord of a sky lamp '
         'that hangs glowing from a bamboo pole, and watches a line of old sailing ships grow smaller towards the horizon')
s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
     + ('<g opacity=".72">' + ''.join(merge([x for x in back if x])) + '</g>' + ''.join(merge([x for x in out if x])) + ''.join(gold)).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
p = sys.argv[1] if len(sys.argv) > 1 else 'akashdeep.svg'
open(p, 'w').write(s)
print(os.path.getsize(p))
