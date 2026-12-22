"""Plate for बुद्धू का काँटा (Guleri, 1914). Picture brief in content/library/buddhu-ka-kanta/fulltext.md.
python3 scripts/art/buddhu-ka-kanta.py /tmp/plate.svg"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, box

W, H = 600, 400
rnd = random.Random(1914)
out, back = [], []
o, b = out.append, back.append

def ell(cx, cy, rx, ry, a0=0, a1=360, step=15):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]

# ---------- far: snow peaks, a line of hills, the tree with Ilahi and his pony ----------
peaks = [(8, 104), (44, 72), (66, 86), (104, 44), (132, 74), (158, 60), (196, 96), (236, 66), (262, 82), (306, 36), (342, 78), (372, 62), (420, 98), (462, 70), (496, 88), (540, 58), (592, 100)]
for i in range(len(peaks) - 1):
    b(brush([peaks[i], peaks[i + 1]], w=1.1, wob=0.8, start=0.2, end=0.2))
for (x, y) in ((104, 44), (306, 36), (540, 58), (236, 66), (44, 72)):   # shadow side of the snow
    b(hatch(Polygon([(x, y + 3), (x + 24, y + 27), (x + 15, y + 40), (x + 3, y + 23)]), angle=62, gap=3, w=0.45))
b(brush([(0, 146), (70, 128), (150, 138), (250, 122), (350, 136), (450, 124), (600, 142)], w=0.8, wob=0.6))
# tree at the far left
b(brush([(46, 250), (50, 214), (44, 178)], w=2.4, start=0.1, end=0.4)); b(brush([(58, 250), (60, 214), (72, 182)], w=1.6, start=0.1, end=0.5))
for cx, cy, rx, ry in ((40, 164, 30, 17), (76, 168, 27, 15), (58, 146, 32, 16)):
    for a in range(180, 380, 26):
        x, y = cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))
        b(brush([(x - 7, y + 3), (x - 2, y - 5), (x + 7, y + 1)], w=0.9, wob=0.3))
    b(hatch(Polygon(ell(cx + 4, cy + 5, rx * .75, ry * .55)), angle=20, gap=3.2, w=0.45))
# Ilahi squatting with his chilam
b(brush([(84, 219), (89, 213), (96, 214), (98, 220)], w=2.0)); b(brush([(86, 220), (87, 227), (92, 230), (97, 226), (98, 220)], w=0.9))
b(brush([(90, 229), (92, 236), (97, 228)], w=1.0))                     # beard
b(brush([(86, 228), (77, 240), (78, 254), (106, 254)], w=1.3)); b(brush([(97, 231), (108, 240), (106, 254)], w=1.2))
b(brush([(96, 238), (108, 234), (111, 228)], w=0.9)); b(brush([(109, 230), (115, 222)], w=1.6))   # hand and chilam
b(brush([(116, 219), (113, 210), (119, 202), (115, 192)], w=0.5, wob=0.8))
# Moti the pony, head down to graze
b(brush([(134, 216), (150, 212), (168, 214), (176, 222), (174, 234), (160, 237), (144, 235), (134, 228), (134, 216)], w=1.1))
b(brush([(134, 218), (124, 228), (117, 243), (121, 248), (128, 244), (136, 231)], w=1.1)); b(brush([(128, 222), (124, 216), (131, 219)], w=0.8))
for x0, x1 in ((140, 138), (147, 149), (164, 162), (171, 174)): b(brush([(x0, 234), (x1, 254)], w=1.2, start=0.1, end=0.3))
b(brush([(176, 220), (184, 230), (181, 243)], w=1.1)); b(hatch(Polygon([(148, 211), (164, 212), (163, 225), (149, 225)]), angle=80, gap=2, w=0.5))
b(brush([(20, 256), (90, 254), (190, 257)], w=0.7, wob=0.4, start=0.3, end=0.5))

# ---------- the well: a raised three-quarter view of the round stone kerb ----------
cx, cy = 318, 300
rim_o, rim_i = Polygon(ell(cx, cy, 98, 31)), Polygon(ell(cx, cy, 74, 21))
o(brush(ell(cx, cy, 98, 31, -180, 180, 8), w=1.7, wob=0.4, smooth=False, start=0.02, end=0.02))
o(brush(ell(cx, cy, 74, 21, -180, 180, 8), w=1.3, wob=0.3, smooth=False, start=0.02, end=0.02))
o(brush([(220, 300), (221, 334)], w=1.7)); o(brush([(416, 300), (415, 334)], w=1.7))
o(brush(ell(cx, cy + 34, 97, 31, 0, 180, 9), w=1.7, wob=0.4, smooth=False, start=0.03, end=0.03))
for a in range(8, 180, 17):                                              # stone joints on the kerb wall
    x, y = cx + 98 * math.cos(math.radians(a)), cy + 31 * math.sin(math.radians(a))
    o(brush([(x, y + 2), (x, y + 16)], w=0.8)); x2 = cx + 98 * math.cos(math.radians(a + 8)); y2 = cy + 31 * math.sin(math.radians(a + 8))
    o(brush([(x2, y2 + 18), (x2, y2 + 32)], w=0.8))
o(brush(ell(cx, cy + 17, 98, 31, 2, 178, 8), w=0.7, wob=0.4, smooth=False))
for a in range(0, 360, 24):
    c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
    o(line([(cx + 76 * c_, cy + 22 * s_), (cx + 96 * c_, cy + 30 * s_)], w=0.6))
well = rim_i.intersection(Polygon(ell(cx - 6, cy - 8, 82, 19)))
lota = Point(324, 292).buffer(17)
o(hatch(well, angle=88, gap=2.1, w=0.7, exclude=lota)); o(hatch(rim_i.intersection(box(236, 270, 296, 330)), angle=50, gap=3, w=0.5))
wall = Polygon(ell(cx, cy, 98, 31, 90, 180) + ell(cx, cy + 34, 97, 31, 90, 180)[::-1])
o(hatch(wall, angle=75, gap=3.4, w=0.45))

# ---------- Raghunath at the kerb, tied up in his own rope ----------
# head bent over the knot, a round cap
o(brush([(203, 147), (205, 136), (216, 131), (228, 136), (231, 147)], w=1.6)); o(brush([(202, 148), (216, 151), (232, 147)], w=1.8))
o(hatch(Polygon([(204, 146), (206, 137), (216, 133), (217, 149)]), angle=60, gap=1.8, w=0.6))
o(brush([(230, 149), (233, 157), (238, 162), (234, 164), (234, 168), (230, 174), (222, 174)], w=1.2, wob=0, smooth=False, start=.1, end=.1))
o(brush([(204, 149), (204, 160), (209, 169)], w=1.4)); o(brush([(212, 156), (209, 160), (212, 165)], w=0.9, wob=0))
o(brush([(226, 156), (231, 157)], w=1.1, wob=0)); o(brush([(225, 152.5), (231, 151.5)], w=0.8, wob=0)); o(brush([(229, 169), (233, 168.5)], w=0.8, wob=0))
for x, y in ((242, 148), (244, 157), (240, 139)): o(brush([(x, y), (x + 5, y - 2)], w=0.9, wob=0))     # drops of sweat
o(brush([(209, 168), (208, 177)], w=1.1)); o(brush([(221, 175), (222, 180)], w=1.0))
# short coat over trousers
o(brush([(208, 176), (194, 184), (186, 206), (184, 236), (186, 262)], w=2.1, start=0.1, end=0.15))
o(brush([(222, 180), (233, 190), (238, 214), (236, 240), (237, 262)], w=1.7, start=0.1, end=0.15))
o(brush([(186, 262), (210, 267), (237, 262)], w=1.4)); o(brush([(209, 177), (216, 186), (222, 180)], w=1.0))
o(brush([(216, 186), (219, 220), (218, 264)], w=0.9))
for y in (200, 216, 232, 248): o(brush([(222, y), (224.5, y)], w=1.8, wob=0))
o(hatch(Polygon([(206, 180), (195, 186), (187, 208), (185, 260), (200, 263), (201, 220)]), angle=65, gap=2.4, w=0.5))
o(brush([(190, 265), (188, 300), (186, 340)], w=1.7)); o(brush([(209, 267), (207, 300), (203, 340)], w=1.3))
o(brush([(212, 267), (217, 288), (218, 296)], w=1.2)); o(brush([(234, 263), (235, 272)], w=1.3))
o(hatch(Polygon([(190, 266), (200, 267), (196, 338), (187, 338)]), angle=70, gap=2.6, w=0.45))
o(brush([(184, 344), (196, 340), (207, 344), (212, 349), (185, 349), (184, 344)], w=1.6, wob=0.1, smooth=False)); 
# arms held out, bound at the wrists
o(brush([(196, 190), (199, 214), (212, 229), (236, 229)], w=1.7)); o(brush([(206, 196), (212, 212), (238, 217)], w=1.2))
o(brush([(232, 190), (246, 204), (262, 208)], w=1.7)); o(brush([(236, 206), (248, 217), (262, 218)], w=1.3))
o(brush([(238, 217), (246, 214), (253, 219), (250, 225), (254, 228), (246, 231), (236, 229)], w=1.2, wob=0))
o(brush([(262, 208), (270, 203), (278, 206), (274, 211), (279, 215), (271, 219), (262, 218)], w=1.2, wob=0))

# ---------- the gold rope ----------
def rope(pts, w=2.4): return brush(pts, w=w, wob=0.15, start=0.02, end=0.04, colour=GOLD, n=7)
gold = [rope([(240, 211), (236, 224), (246, 236), (256, 226), (250, 209), (264, 200), (276, 210), (268, 224), (254, 222)]),
        rope([(268, 222), (254, 240), (232, 236), (228, 214), (246, 200), (268, 199), (282, 214), (276, 232), (290, 226), (296, 210), (284, 202), (274, 212)], 2.2),
        rope([(228, 216), (212, 240), (224, 262), (246, 256), (238, 238), (216, 252), (206, 284), (222, 304), (232, 292)], 2.2),
        rope([(278, 230), (300, 238), (314, 262), (316, 288)], 2.6),
        rope([(232, 292), (252, 282), (272, 281), (262, 289), (240, 292), (228, 306), (244, 322), (236, 340), (214, 356), (238, 366), (262, 360), (244, 350), (222, 362), (248, 376), (282, 370), (294, 374)], 2.3)]
# ---------- the lota, hanging at a hopeless angle over the mouth ----------
def rot(pts, a, c):
    a = math.radians(a); return [(c[0] + (x * math.cos(a) - y * math.sin(a)), c[1] + (x * math.sin(a) + y * math.cos(a))) for x, y in pts]
lc = (323, 292)
pot = rot([(-7, -13), (-5, -9), (-13, -3), (-13, 6), (-6, 12), (6, 12), (13, 6), (13, -3), (5, -9), (7, -13)], 118, lc)
pot_poly = Polygon(catmull(pot + [pot[0]], 5))
o(brush(pot + [pot[0]], w=1.8, wob=0, start=0.02, end=0.02)); o(brush(rot(ell(0, -13, 7.4, 2.6), 118, lc), w=1.2, wob=0, smooth=False))
o(hatch(pot_poly.intersection(box(300, 293, 350, 320)), angle=35, gap=1.9, w=0.6))

# ---------- Bhagwanti, her own pot on her hip, laughing at the kerb ----------
hx = 440
o(brush([(424, 152), (428, 139), (441, 133), (454, 140), (459, 156), (461, 176), (467, 193)], w=1.8, wob=0.2))   # odhni
o(brush([(470, 250), (476, 262), (480, 276)], w=1.3))
o(brush([(427, 144), (423, 152), (417, 160), (421, 162), (420, 165), (424, 172), (434, 176)], w=1.2, wob=0, smooth=False, start=.1, end=.1))
o(brush([(424, 154), (429, 153)], w=1.2, wob=0)); o(brush([(423, 149.5), (430, 147.5)], w=0.8, wob=0))
o(brush([(420.5, 164.5), (423.5, 166.5), (427, 164)], w=0.9, wob=0)); o(brush([(433, 160), (433, 164)], w=1.6, wob=0))                          # laugh, ear-drop
o(brush([(430, 141), (437, 148), (438, 160), (444, 176)], w=1.5)); o(hatch(Polygon([(431, 141), (441, 136), (447, 142), (440, 156), (437, 148)]), angle=70, gap=1.7, w=0.6))
o(brush([(434, 175), (435, 182)], w=1.0))
o(brush([(435, 182), (426, 192), (424, 212), (430, 236)], w=1.5)); o(brush([(436, 183), (446, 196), (456, 214), (462, 238)], w=0.9))
o(hatch(Polygon([(448, 142), (456, 146), (462, 178), (471, 202), (477, 232), (473, 256), (464, 240), (458, 210), (446, 184)]), angle=-68, gap=2.1, w=0.5, exclude=Polygon(ell(488, 226, 27, 25))))
o(brush([(430, 236), (446, 241), (463, 238)], w=1.3))
# ghagra
o(brush([(430, 236), (422, 270), (411, 312), (404, 346)], w=1.9)); o(brush([(463, 238), (474, 274), (487, 314), (496, 344)], w=1.9))
o(brush([(404, 346), (424, 353), (450, 350), (476, 354), (496, 344)], w=1.6)); o(brush([(406, 337), (426, 344), (450, 341), (476, 345), (494, 335)], w=0.8))
for x0, x1, x2 in ((436, 430, 422), (442, 440, 438), (449, 452, 454), (456, 465, 474)): o(brush([(x0, 243), (x1, 290), (x2, 340)], w=0.9, wob=0.3))
o(hatch(Polygon([(456, 243), (464, 242), (490, 330), (476, 336)]), angle=70, gap=2.6, w=0.45)); o(hatch(Polygon([(436, 246), (440, 246), (438, 336), (426, 336)]), angle=82, gap=2.6, w=0.4))
o(brush([(428, 353), (423, 360), (435, 361), (438, 354)], w=1.2, wob=0)); o(brush([(458, 354), (455, 361), (467, 362), (469, 354)], w=1.2, wob=0))
# pointing arm
o(brush([(427, 194), (410, 206), (388, 204)], w=1.6)); o(brush([(425, 206), (410, 216), (388, 211)], w=1.2))
o(brush([(388, 204), (380, 202), (366, 200)], w=1.2, wob=0)); o(brush([(388, 211), (380, 211), (379, 206)], w=1.2, wob=0)); o(brush([(396, 203), (395, 212)], w=1.5, wob=0)); o(brush([(400, 204), (399, 213)], w=1.0, wob=0))
# pot on the hip, arm round it
pc = (488, 226)
p2 = [(-9, -24), (-8, -18), (-23, -8), (-25, 6), (-14, 20), (0, 23), (14, 20), (25, 6), (23, -8), (8, -18), (9, -24)]
gh = [(pc[0] + x, pc[1] + y) for x, y in p2]
ghp = Polygon(catmull(gh + [gh[0]], 5))
o(brush(gh + [gh[0]], w=1.8, wob=0.1, start=.02, end=.02)); o(brush(ell(pc[0], pc[1] - 24, 9.5, 3), w=1.2, wob=0, smooth=False))
o(brush(ell(pc[0], pc[1] - 6, 24, 5, 10, 170, 16), w=0.7, wob=0, smooth=False)); o(hatch(ghp.intersection(box(490, 200, 520, 260)), angle=55, gap=2.2, w=0.5))
o(brush([(458, 192), (480, 196), (506, 210), (508, 226)], w=1.6)); o(brush([(462, 204), (480, 207), (496, 217), (499, 228)], w=1.1)); o(brush([(499, 228), (502, 233), (508, 226)], w=1.1, wob=0))

# ---------- two women behind, laughing behind their hands ----------
def woman(x, y, s, flip=1, pot_=True):
    P = lambda pts: [(x + flip * u * s, y + v * s) for u, v in pts]
    b(brush(P([(-9, 14), (-8, 3), (0, -2), (9, 4), (13, 24), (19, 60), (17, 84)]), w=1.4)); b(brush(P([(-7, 7), (-11, 14), (-8, 16), (-8, 20), (-1, 23)]), w=0.9, wob=0, smooth=False))
    b(brush(P([(-2, 24), (-12, 36), (-13, 60), (-20, 110), (-24, 134)]), w=1.4)); b(brush(P([(17, 82), (25, 112), (29, 134)]), w=1.4)); b(brush(P([(-24, 134), (2, 139), (29, 134)]), w=1.1))
    b(brush(P([(-11, 42), (-19, 32), (-9, 19)]), w=1.2)); b(brush(P([(-7, 12), (-4, 12)]), w=1.0, wob=0))
    for u in (-6, 3, 12): b(brush(P([(u * .7, 74), (u, 104), (u * 1.4, 133)]), w=0.7))
    b(hatch(Polygon(P([(5, 4), (10, 8), (17, 58), (15, 84), (8, 60)])), angle=70, gap=2.4, w=0.45))
    if pot_:
        b(brush(P([(-6, -4), (-13, -12), (-11, -22), (-5, -27), (-6, -31), (6, -31), (5, -27), (12, -22), (13, -12), (7, -4)]), w=1.2)); b(hatch(Polygon(P([(2, -26), (11, -21), (12, -12), (6, -5), (3, -10)])), angle=55, gap=2, w=0.5))
woman(531, 158, 0.94); woman(571, 150, 0.9)

# ---------- ground ----------
o(brush([(120, 352), (180, 350), (250, 354)], w=0.9, start=0.5, end=0.3, wob=0.4)); o(brush([(390, 362), (470, 364), (560, 360)], w=1.0, start=0.3, end=0.5, wob=0.4))
for x, y in ((152, 360), (166, 366), (300, 384), (330, 380), (520, 370), (402, 374), (128, 346)): o(brush([(x, y), (x + rnd.uniform(9, 20), y + rnd.uniform(-1, 1))], w=0.8))
# the thorn hedge at the corner: the thorn is still to come
for k, pts in enumerate(([(30, 392), (56, 358), (88, 338), (126, 330)], [(18, 372), (50, 366), (96, 372), (138, 362)], [(60, 396), (84, 366), (92, 330)])):
    o(brush(pts, w=1.5 - k * .2, wob=0.4, start=0.05, end=0.7)); c = catmull(pts, 5)
    for i in range(2, len(c) - 1, 2):
        s_ = -1 if (i // 2) % 2 else 1; dx, dy = c[i + 1][0] - c[i][0], c[i + 1][1] - c[i][1]; L = math.hypot(dx, dy) or 1
        o(brush([c[i], (c[i][0] + dx / L * 5 - s_ * dy / L * 12, c[i][1] + dy / L * 5 + s_ * dx / L * 12)], w=1.4, wob=0, start=0.02, end=0.98))

label = ('Ink drawing: at a village well below snow peaks, a young man in cap and coat stands tangled in his own gold rope while his small brass pot hangs crooked over the water; '
         'a laughing girl with a pitcher on her hip points at him, two women laugh behind her, and far off an old man smokes under a tree beside his pony')
s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
     + ('<g opacity=".62">' + ''.join(merge(back)) + '</g>' + ''.join(merge(out)) + ''.join(gold)).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
p = sys.argv[1] if len(sys.argv) > 1 else 'buddhu-ka-kanta.svg'
open(p, 'w').write(s)
print(os.path.getsize(p))
