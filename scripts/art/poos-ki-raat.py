"""Plate for पूस की रात (Premchand, 1930). Picture brief in content/library/poos-ki-raat/fulltext.md.
python3 scripts/art/poos-ki-raat.py /tmp/plate.svg"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

_brush = brush
def brush(pts, n=3, **k): return _brush(pts, n=n, **k)      # fewer points: the plate stays light
W, H = 600, 400
rnd = random.Random(1930)
out, back, gold = [], [], []
o, b, g = out.append, back.append, gold.append

def ell(cx, cy, rx, ry, a0=0, a1=360, step=15):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]

# ---------- the sky: shivering stars, the Seven Sages only half risen ----------
def star(x, y, r):
    b(brush([(x, y - r), (x, y + r)], w=1.1, wob=0, start=.5, end=.5)); b(brush([(x - r, y), (x + r, y)], w=1.1, wob=0, start=.5, end=.5))
sages = [(404, 92), (426, 74), (449, 70), (472, 72), (486, 94), (524, 90), (521, 62)]
for x, y in sages: star(x, y, 6.5)
for p, q in zip(sages, sages[1:] + [sages[3]]):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    b(line([(p[0] + dx / L * 9, p[1] + dy / L * 9), (q[0] - dx / L * 9, q[1] - dy / L * 9)], w=0.4))
for x, y, r in ((298, 40, 3.5), (334, 86, 3), (352, 34, 4), (384, 128, 3), (388, 50, 3), (440, 30, 3.5), (470, 124, 3), (556, 38, 4), (574, 104, 3), (546, 130, 3), (420, 118, 2.6), (500, 32, 2.6), (300, 118, 3)): star(x, y, r)

# ---------- the mango tree, holding the dark on its head ----------
trunk = [(96, 352), (106, 300), (102, 250), (112, 206), (128, 168)]
trunk2 = [(156, 350), (146, 306), (148, 262), (152, 226), (160, 190)]
o(brush(trunk, w=3.2, start=.05, end=.3)); o(brush(trunk2, w=2.6, start=.05, end=.3))
o(brush([(96, 352), (80, 358), (62, 360)], w=1.8, start=.1, end=.7)); o(brush([(156, 350), (170, 356), (184, 357)], w=1.6, start=.1, end=.7))
o(brush([(118, 204), (96, 172), (66, 154), (34, 146)], w=2.4, start=.1, end=.6)); o(brush([(108, 222), (84, 190), (58, 176)], w=1.6, start=.1, end=.6))
o(brush([(160, 196), (184, 160), (216, 140), (252, 132)], w=2.4, start=.1, end=.6)); o(brush([(152, 226), (176, 184), (210, 164)], w=1.4, start=.1, end=.6))
o(brush([(130, 172), (136, 136), (128, 100)], w=2.0, start=.1, end=.6)); o(brush([(146, 180), (158, 138), (182, 106)], w=1.8, start=.1, end=.6))
bark = Polygon(catmull(trunk, 6) + catmull(trunk2, 6)[::-1])
o(hatch(bark.intersection(box(90, 150, 128, 360)), angle=82, gap=2.6, w=.7)); o(hatch(bark.intersection(box(90, 150, 116, 360)), angle=40, gap=3.2, w=.55))
for y in (232, 268, 302, 330): o(brush([(134, y), (138, y + 8), (135, y + 18)], w=.8, wob=.2))
# foliage: long mango leaves hanging in clusters, thick above, thinning to the edges
crown = unary_union([Polygon(ell(*e)) for e in ((60, 108, 56, 44), (128, 72, 78, 50), (206, 92, 70, 42), (38, 146, 34, 24), (244, 126, 40, 22))])
def leaf(x, y, a, L, w):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    o(brush([(x, y), (x + L * .5 * c - 1.2 * s, y + L * .5 * s + 1.2 * c), (x + L * c, y + L * s)], w=w, wob=0, start=.45, end=.6, n=2))
n = 0
while n < 210:
    x, y = rnd.uniform(16, 286), rnd.uniform(22, 172)
    if not crown.contains(Point(x, y)) or rnd.random() > .35 + crown.boundary.distance(Point(x, y)) / 30: continue
    leaf(x, y, 90 - (x - 135) * .32 + rnd.uniform(-38, 38), rnd.uniform(13, 20), rnd.uniform(2, 3.8)); n += 1
core = unary_union([Polygon(ell(*e)) for e in ((74, 104, 40, 24), (134, 66, 54, 28), (196, 92, 44, 22))])
o(hatch(core, angle=64, gap=3, w=.55))
for x, y, a in ((262, 176, 100), (286, 158, 60), (30, 196, 110), (218, 190, 75), (246, 212, 40)): leaf(x, y, a, 11, 1.8)      # leaves coming down

# ---------- the field: nilgai in the wheat ----------
b(brush([(330, 214), (400, 208), (480, 211), (594, 205)], w=.8, wob=.5))
for x, h in ((338, 9), (346, 13), (355, 8), (580, 12), (590, 9)): b(brush([(x, 212), (x - 1, 212 - h)], w=2.6, start=.1, end=.8))
def nilgai(x, y, s, flip=1, head='down', horns=True):
    P = lambda pts: [(x + flip * u * s, y + v * s) for u, v in pts]
    body = P([(-26, -30), (-14, -34), (2, -35), (16, -41), (25, -38), (27, -27), (22, -17), (6, -14), (-12, -15), (-25, -18), (-29, -24), (-26, -30)])
    b(brush(body, w=1.5, wob=.1)); b(hatch(Polygon(catmull(body, 4)).buffer(0), angle=70 * flip, gap=1.7, w=.6))
    if head == 'down':
        neck = P([(22, -40), (34, -30), (41, -14), (45, -4), (50, -1), (47, 3), (41, 1), (36, -8), (29, -18), (23, -20)])
        b(brush(neck, w=1.5, wob=0)); b(hatch(Polygon(neck), angle=20 * flip, gap=1.7, w=.55)); b(brush(P([(41, -12), (36, -17), (34, -12)]), w=1.2, wob=0))
        if horns: b(brush(P([(43, -11), (47, -18)]), w=1.4, wob=0)); b(brush(P([(41, -12), (42, -20)]), w=1.4, wob=0))
        b(brush(P([(31, -18), (31, -10)]), w=1.6, wob=0, start=.1, end=.6))
    else:
        neck = P([(20, -41), (28, -54), (33, -63), (39, -65), (48, -58), (47, -54), (39, -54), (34, -42), (27, -28)])
        b(brush(neck, w=1.5, wob=0)); b(hatch(Polygon(neck), angle=20 * flip, gap=1.7, w=.55)); b(brush(P([(33, -63), (26, -67), (31, -59)]), w=1.2, wob=0))
        if horns: b(brush(P([(35, -64), (37, -73)]), w=1.5, wob=0)); b(brush(P([(38, -65), (41, -73)]), w=1.5, wob=0))
        b(brush(P([(35, -42), (36, -33)]), w=1.8, wob=0, start=.1, end=.6))
    for u0, u1, u2 in ((-24, -27, -25), (-17, -16, -18), (15, 14, 15), (22, 24, 23)): b(brush(P([(u0, -18), (u1, -8), (u2, 3)]), w=1.9, wob=0, start=.1, end=.4))
    b(brush(P([(-28, -27), (-32, -18), (-31, -11)]), w=1.1, wob=0))
nilgai(402, 238, .78, -1, 'down'); nilgai(502, 236, .7, -1, 'up'); nilgai(560, 254, .92, -1, 'down', False)
# wheat: rows of short blades, bent and broken where the herd has been
for row, (y, L, w) in enumerate(((230, 7, .8), (244, 9, .9), (260, 11, 1.0), (278, 13, 1.1))):
    x = 350 - row * 4 + rnd.uniform(0, 5)
    while x < 590:
        if (y < 250 and 345 < x < 378) or (y >= 250 and 498 < x < 530): b(brush([(x, y), (x + rnd.uniform(5, 9), y - 1.5)], w=w * .8, wob=0))
        else: b(brush([(x, y), (x + rnd.uniform(-2, 1), y - L * .6), (x + rnd.uniform(-4, 4), y - L)], w=w, wob=0, start=.1, end=.8, n=2))
        x += rnd.uniform(6, 10)

# ---------- the fire of leaves ----------
fx, fy = 306, 322
def flame(pts, w): return brush([(x + 10, 324 - (324 - y) * .68) for x, y in pts], w=w * .85, wob=.1, start=.3, end=.85, colour=GOLD, n=5)
for pts, w in (([(280, 322), (274, 308), (282, 296), (279, 284)], 6), ([(291, 324), (285, 304), (295, 288), (290, 268)], 9), ([(302, 324), (308, 306), (299, 290), (306, 274)], 8), ([(314, 322), (319, 310), (312, 299), (317, 288)], 6)): g(flame(pts, w))
for x, y in ((297, 280), (311, 270), (319, 280), (304, 256), (315, 244), (309, 228)): g(brush([(x, y), (x + 1.5, y - 4)], w=2, wob=0, colour=GOLD))
for i in range(26):
    a = rnd.uniform(0, 180); r = rnd.uniform(.55, 1); leaf(fx + 34 * r * math.cos(math.radians(a)) - 5, fy + 1 + 9 * r * math.sin(math.radians(a)), rnd.uniform(-35, 35), rnd.uniform(8, 13), 1.7)
o(brush([(310, 218), (301, 194), (314, 168), (305, 142)], w=.8, wob=.8, start=.5, end=.7))
for r in (52, 74, 98):                                   # light on the ground
    for a in (12, 28, 46, 66, 92, 118, 150):
        x, y = fx + r * math.cos(math.radians(a)), fy + 6 + r * .3 * math.sin(math.radians(a)); o(brush([(x - 5, y), (x + 5, y)], w=.7, wob=0))

# ---------- Halku, a big man folded small inside his sheet ----------
o(brush([(213, 244), (201, 254), (192, 276), (186, 304), (181, 336)], w=2.8, start=.1, end=.1))
o(brush([(181, 336), (200, 341), (226, 342)], w=2.0, start=.1, end=.3))
# the sheet drawn over the head like a hood
o(brush([(229, 208), (216, 207), (207, 216), (206, 230), (213, 244)], w=2.4, start=.15, end=.1))
o(brush([(229, 208), (234, 212), (232, 219)], w=1.5, wob=0)); o(brush([(232, 219), (227, 227), (228, 238), (233, 246)], w=1.4, wob=.1))
# face in profile, chin sunk
o(brush([(233, 216), (236, 222), (241, 228), (237, 230.5), (238.5, 233), (237, 235.5), (238, 239), (234, 243), (229, 242)], w=1.4, wob=0, smooth=False, start=.1, end=.1))
o(brush([(231.5, 223), (235, 223.5)], w=1.6, wob=0)); o(brush([(230.5, 219.5), (235, 219)], w=1.1, wob=0))
o(brush([(233, 233.5), (238, 233)], w=2.0, wob=0)); o(hatch(Polygon([(229, 234), (236, 236), (237, 241), (231, 243), (228, 240)]), angle=70, gap=1.1, w=.6, minlen=1))
o(hatch(Polygon([(214, 212), (226, 210), (231, 217), (226, 227), (227, 240), (219, 242), (209, 230)]), angle=62, gap=2.1, w=.7))
# knees drawn up under the sheet
o(brush([(233, 246), (246, 256), (257, 262), (262, 270), (259, 286), (256, 306), (257, 328)], w=2.2, start=.1, end=.15))
o(brush([(226, 252), (238, 262), (252, 268)], w=1.2)); o(brush([(216, 256), (226, 276), (246, 284), (258, 282)], w=1.2)); o(brush([(206, 264), (214, 296), (238, 312), (255, 310)], w=1.2))
o(brush([(200, 280), (206, 312), (224, 330), (240, 334)], w=1.1))
o(hatch(Polygon([(210, 246), (222, 252), (212, 262), (206, 290), (210, 318), (224, 338), (184, 336), (190, 292), (200, 260)]), angle=66, gap=2.4, w=.7))
o(hatch(Polygon([(208, 250), (212, 262), (202, 300), (204, 338), (184, 335), (192, 280)]), angle=20, gap=3, w=.5))
o(hatch(Polygon([(222, 278), (244, 288), (238, 300), (218, 292)]), angle=50, gap=2.4, w=.5))
# bare feet
o(brush([(240, 334), (246, 330), (254, 331), (262, 336), (268, 339), (262, 342), (244, 342), (238, 340)], w=1.5, wob=0)); o(brush([(250, 330), (262, 330), (272, 334), (270, 338)], w=1.2, wob=0))
# hands held out
o(brush([(250, 262), (262, 268), (271, 271)], w=1.8)); o(brush([(254, 272), (264, 277), (271, 277)], w=1.3))
o(brush([(270, 270), (278, 266), (284, 266)], w=1.3, wob=0)); o(brush([(284, 266), (279, 270), (287, 270)], w=1.1, wob=0)); o(brush([(287, 270), (280, 273), (286, 275)], w=1.1, wob=0)); o(brush([(286, 275), (278, 278), (270, 277)], w=1.2, wob=0))

# ---------- Jabra, between the fire and the field ----------
o(brush([(352, 292), (362, 286), (378, 288), (392, 284), (400, 276), (405, 262), (412, 254), (421, 252)], w=2.1, start=.15, end=.1))
o(brush([(421, 252), (430, 249), (440, 244), (443, 247), (433, 254)], w=1.5, wob=0, start=.1, end=.1))        # muzzle up, barking
o(brush([(433, 255), (441, 258), (439, 261), (428, 262), (422, 268), (418, 282), (414, 296)], w=1.6, wob=0))
o(brush([(412, 254), (407, 247), (414, 249)], w=1.5, wob=0)); o(brush([(414, 253), (414, 244), (420, 251)], w=1.6, wob=0))
o(brush([(424, 254.5), (427, 254)], w=1.8, wob=0)); o(brush([(441, 244.5), (443.5, 246.5)], w=2.2, wob=0))
o(brush([(414, 296), (400, 304), (384, 303), (372, 299)], w=1.5))                                          # hollow belly
for u in (384, 390, 396): o(brush([(u, 290), (u + 3, 296), (u + 1, 302)], w=.9, wob=0))
o(brush([(352, 292), (347, 302), (350, 312), (344, 322), (340, 334), (347, 335)], w=1.8, wob=0)); o(brush([(368, 299), (362, 310), (356, 320), (353, 334)], w=1.4, wob=0))
o(brush([(364, 306), (370, 316), (367, 326), (368, 336), (375, 336)], w=1.4, wob=0)); o(brush([(374, 300), (377, 314), (373, 326), (374, 335)], w=1.1, wob=0))
o(brush([(402, 302), (404, 318), (403, 334), (411, 335)], w=1.7, wob=0)); o(brush([(411, 298), (411, 316), (409, 333)], w=1.4, wob=0))
o(brush([(414, 296), (421, 310), (424, 328), (431, 329)], w=1.5, wob=0)); o(brush([(418, 288), (427, 308), (429, 327)], w=1.2, wob=0))
o(brush([(354, 291), (342, 284), (337, 272), (343, 263), (350, 268)], w=2.4, wob=0, start=.1, end=.6))              # curled tail
o(hatch(Polygon([(356, 290), (378, 291), (394, 288), (404, 276), (409, 262), (418, 262), (416, 284), (410, 294), (396, 297), (372, 296), (352, 304)]), angle=70, gap=2.2, w=.6))
for u, v, a in ((450, 242, -28), (453, 250, -4), (450, 259, 20)):                                                    # the bark
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); o(brush([(u, v), (u + 10 * c, v + 10 * s)], w=1.2, wob=0))

# ---------- ground ----------
o(brush([(40, 364), (120, 362), (210, 366)], w=1.0, start=.5, end=.4, wob=.4)); o(brush([(330, 342), (400, 341), (470, 346), (540, 342)], w=1.0, start=.4, end=.6, wob=.4))
for i in range(18): leaf(rnd.uniform(60, 520), rnd.uniform(352, 384), rnd.uniform(-25, 25), rnd.uniform(8, 13), 1.5)
for x, y in ((470, 356), (500, 330), (548, 316), (452, 312), (520, 300)): o(brush([(x, y), (x + 14, y - 1)], w=.8))

label = ('Ink drawing: on a freezing starry night a big man sits folded in his sheet under a mango tree, hands held out to a small fire of leaves, '
         'while his thin dog stands between him and the field and barks at three nilgai eating the wheat; the seven stars of the Saptarshi hang half risen')
s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
     + ('<g opacity=".7">' + ''.join(merge(back)) + '</g>' + ''.join(merge(out)) + ''.join(gold)).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
p = sys.argv[1] if len(sys.argv) > 1 else 'poos-ki-raat.svg'
open(p, 'w').write(s)
print(os.path.getsize(p))
