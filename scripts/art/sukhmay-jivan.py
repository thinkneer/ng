"""Plate for सुखमय जीवन (Guleri, 1911). Picture brief in content/library/sukhmay-jivan/fulltext.md.
python3 scripts/art/sukhmay-jivan.py /tmp/plate.svg"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union

W, H = 600, 400
rnd = random.Random(1911)
out, back = [], []
o = out.append

def ell(cx, cy, rx, ry, a0=0, a1=360, step=15):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]

# ---------- a banana plant at the corner of the garden ----------
trunk_l = [(202, 354), (207, 290), (212, 210), (218, 132)]
trunk_r = [(240, 354), (236, 290), (234, 210), (234, 132)]
o(brush(trunk_l, w=1.7, wob=0.25)); o(brush(trunk_r, w=1.3, wob=0.25))
o(hatch(Polygon(catmull([(222, 354), (223, 250), (226, 132)], 4) + catmull(trunk_r, 4)[::-1]), angle=-80, gap=2.6, w=0.4))
for y in (186, 250, 312):   # old leaf sheaths peeling
    o(brush([(206 + (354 - y) * 0.03, y), (220, y - 14), (238 - (354 - y) * 0.02, y - 6)], w=0.7, wob=0.15))
leaves = [((222, 130), (168, 66), (110, 100), 26), ((226, 128), (222, 56), (190, 14), 9), ((232, 128), (300, 60), (360, 102), 25), ((234, 136), (292, 146), (316, 206), 15)]
for base, apex, tip, wd in leaves:
    mid = [base, apex, tip]
    c = catmull(mid, 10)
    up, dn = [], []
    for i in range(len(c)):
        x, y = c[i]; q0 = c[max(0, i - 1)]; q1 = c[min(len(c) - 1, i + 1)]
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        t = i / (len(c) - 1); hw = wd * (math.sin(math.pi * min(1, t * 1.15)) ** 0.6) * (0.25 + 0.75 * min(1, t * 4))
        up.append((x + nx * hw, y + ny * hw)); dn.append((x - nx * hw, y - ny * hw))
    o(brush(c, w=1.2, wob=0.1, smooth=False, start=0.05, end=0.6))
    o(brush(up, w=1.1, wob=0.3, smooth=False)); o(brush(dn, w=1.1, wob=0.3, smooth=False))
    shade = Polygon(dn + c[::-1]).buffer(0)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    o(hatch(shade, angle=ang + 70, gap=2.4, w=0.4))
    for t in (0.35, 0.5, 0.64, 0.8):   # wind-torn strips through the blade
        i = int(t * (len(c) - 1))
        o(brush([(c[i][0] * 0.85 + up[i][0] * 0.15, c[i][1] * 0.85 + up[i][1] * 0.15), (up[i][0], up[i][1])], w=0.6, wob=0.05, start=0.1, end=0.4))

# ---------- the thorn hedge and the punctured bicycle (left) ----------
for k, (y0_, amp) in enumerate([(266, 6), (280, 5), (296, 4)]):
    pts = [(x, y0_ + amp * math.sin(x / 23 + k) + rnd.uniform(-1.5, 1.5)) for x in range(-6, 206, 14)]
    o(brush(pts, w=1.2 - k * 0.2, wob=0.4, start=0.05, end=0.3))
    for (x, y) in pts[1:-1]:
        for s_ in (-1, 1):
            if rnd.random() < 0.8:
                a_ = math.radians(rnd.uniform(25, 70)) * s_ - math.pi / 2
                o(brush([(x, y), (x + 7 * math.cos(a_), y + 7 * math.sin(a_))], w=0.75, start=0.05, end=0.95, wob=0))
for x in range(0, 200, 9):   # twigs between the rails
    o(line([(x, 268 + rnd.uniform(-2, 2)), (x + rnd.uniform(-5, 5), 296)], w=0.45, wob=0.6))
rw, fw, r = (64, 316), (178, 318), 33
o(brush(ell(rw[0], rw[1], r, r, 0, 360, 12), w=1.4, wob=0.1, smooth=False, start=0.02, end=0.02))
o(brush(ell(rw[0], rw[1], r - 4, r - 4, 0, 360, 12), w=0.5, wob=0.05, smooth=False, start=0.02, end=0.02))
def tyre(a):
    y = math.sin(math.radians(a))
    return (fw[0] + r * math.cos(math.radians(a)) * (1.06 if y > 0.6 else 1), fw[1] + r * (y if y < 0.6 else 0.6 + (y - 0.6) * 0.25))
o(brush([tyre(a) for a in range(-180, 181, 12)], w=1.4, wob=0.1, smooth=False, start=0.02, end=0.02))   # the flat front tyre, squashed on the road
for (c, rr, flatten) in ((rw, r - 4, False), (fw, r - 5, True)):
    for k in range(12):
        a_ = k * math.pi / 6
        ey = c[1] + rr * math.sin(a_)
        if flatten and math.sin(a_) > 0.6: ey = c[1] + rr * 0.6
        o(line([c, (c[0] + rr * math.cos(a_), ey)], w=0.35, wob=0))
crank, saddle, head_t, head_b = (114, 320), (102, 266), (160, 264), (164, 280)
for seg in ([crank, saddle], [saddle, head_t], [head_b, crank], [crank, rw], [saddle, rw], [head_t, head_b, fw]):
    o(brush(seg, w=1.5, wob=0.05, smooth=False, start=0.08, end=0.08))
o(brush([(92, 260), (110, 260)], w=2.6, wob=0, start=0.3, end=0.3))   # saddle
o(brush([(160, 264), (158, 252), (148, 248), (140, 250)], w=1.3, wob=0.05))
o(brush(ell(crank[0], crank[1], 6, 6, 0, 360, 30), w=0.9, wob=0, smooth=False))
o(brush([crank, (crank[0] + 8, crank[1] + 11)], w=1.2, wob=0)); o(brush([(crank[0] + 4, crank[1] + 12), (crank[0] + 13, crank[1] + 11)], w=1.8, wob=0))

# ---------- ground and flower beds ----------
o(brush([(196, 354), (330, 352), (470, 356), (566, 352)], w=1.3, start=0.3, end=0.3, wob=0.4))
o(brush([(240, 378), (380, 380), (500, 377)], w=0.7, start=0.4, end=0.4, wob=0.3))
gold = []
for x in [440, 450, 462, 494, 504, 515, 526, 537, 548, 559]:   # tuberose stalks: the one gold accent is their blooms
    x += rnd.uniform(-3, 3); hgt = rnd.uniform(30, 50)
    top = (x + rnd.uniform(-4, 4), 354 - hgt)
    o(brush([(x, 354), (x + rnd.uniform(-2, 2), 354 - hgt * 0.5), top], w=0.7, wob=0.1, start=0.1, end=0.6))
    for k in range(4):
        bx, by = top[0] + rnd.uniform(-2.5, 2.5), top[1] + k * 5.5
        for j in range(4):
            a_ = j * math.pi / 2 + rnd.uniform(-0.3, 0.3) + k
            gold.append(dash_d(bx, by, bx + 3 * math.cos(a_), by + 3 * math.sin(a_), 1.5))
    for s_ in (-1, 1):
        o(brush([(x, 352), (x + s_ * 9, 344), (x + s_ * 14, 334)], w=0.8, wob=0.1))
# the dropped watering pail, on its side, water running into the bed
can = [(458, 352), (454, 338), (468, 330), (484, 334), (488, 348), (474, 356)]
o(brush(can + [can[0]], w=1.3, wob=0.1, smooth=False, start=0.02, end=0.02))
o(brush(ell(456, 345, 3.5, 7.5, 0, 360, 30), w=0.9, wob=0, smooth=False))
o(brush([(468, 330), (478, 318), (486, 334)], w=0.9, wob=0.05))
o(hatch(Polygon(can), angle=80, gap=2.4, w=0.45))
for k in range(4):
    o(brush([(450, 348 + k * 2), (440 - k * 5, 352 + k * 2), (430 - k * 7, 355 + k)], w=0.5, wob=0.2, start=0.1, end=0.6))

# ---------- Jaidev: spectacles, moustache, a dusty coat; he has run and caught her wrist ----------
o(brush([(276, 197), (282, 191), (291, 192), (296, 198)], w=2.4, wob=0.1))                       # hair
o(hatch(Polygon([(274, 200), (281, 192), (291, 192), (296, 198), (284, 199), (278, 206)]), angle=30, gap=1.6, w=0.5))
o(brush([(276, 197), (271, 205), (273, 214), (279, 221)], w=1.4))                              # back of the head
o(brush([(296, 198), (296, 204), (300, 209), (296, 211), (297, 215), (294, 217), (295, 220), (290, 223), (283, 223)], w=1.2, wob=0, smooth=False, start=0.1, end=0.1))  # brow, nose, mouth, chin
o(brush(ell(292, 205, 3.2, 2.6, 0, 360, 30), w=0.7, wob=0, smooth=False)); o(line([(289, 205), (281, 206)], w=0.6, wob=0))  # spectacles
o(brush([(281, 205), (279, 209), (281, 213)], w=0.8, wob=0))                                   # ear
o(brush([(292, 214), (297, 215)], w=1.6, wob=0, start=0.2, end=0.5))                           # moustache
o(brush([(280, 223), (281, 230)], w=1.1, wob=0)); o(brush([(286, 223), (289, 229)], w=1.0, wob=0))
o(brush([(278, 230), (284, 233), (292, 229)], w=1.0, wob=0))                                   # collar
o(brush([(278, 230), (271, 262), (267, 296), (270, 316)], w=2.0, start=0.1, end=0.1))         # coat, back
o(brush([(292, 230), (300, 252), (304, 288), (301, 316)], w=1.6))                              # coat, front
o(brush([(270, 316), (286, 318), (301, 316)], w=1.0))
o(brush([(286, 234), (292, 262), (294, 300)], w=0.7, wob=0.05))                                # coat edge
for k in range(3): o(brush([(292.5 + k * 0.6, 254 + k * 14), (294.5 + k * 0.6, 254 + k * 14)], w=1.8, wob=0))
o(hatch(Polygon([(278, 232), (271, 262), (267, 296), (270, 314), (282, 314), (282, 262)]), angle=62, gap=2.2, w=0.45))
o(brush([(292, 234), (312, 254), (336, 262)], w=1.8))                                          # arm, reaching
o(brush([(290, 246), (308, 262), (334, 268)], w=1.1))
o(brush([(336, 260), (342, 259), (346, 263), (343, 268), (335, 268)], w=1.3, wob=0))          # his hand round her wrist
o(brush([(276, 318), (270, 334), (262, 348)], w=1.4)); o(brush([(286, 318), (280, 334), (274, 348)], w=1.1))      # back leg
o(brush([(292, 318), (304, 333), (314, 347)], w=1.4)); o(brush([(300, 318), (312, 332), (322, 346)], w=1.1))      # front leg, mid-stride
o(brush([(252, 352), (258, 347), (274, 348), (276, 353), (252, 353)], w=1.4, wob=0, smooth=False))                # patent shoes
o(brush([(312, 347), (324, 345), (334, 350), (314, 351)], w=1.4, wob=0, smooth=False))
for k in range(5): o(line([(254 + k * 4, 345), (252 + k * 4, 341)], w=0.4, wob=0.4))       # the road's white dust

# ---------- Kamala: pulling away to the right, looking back at him ----------
o(brush([(352, 200), (356, 190), (368, 186), (380, 194), (384, 210), (390, 232), (398, 250)], w=1.6, wob=0.15))  # sari end over her head, down her back
o(brush([(352, 200), (349, 205), (345, 208), (349, 210), (348, 213), (351, 215), (350, 218), (355, 221)], w=1.1, wob=0, smooth=False, start=0.1, end=0.1))  # profile, looking back to the left
o(brush([(351, 205), (355, 205.5)], w=0.9, wob=0))                                             # eye
o(brush([(356, 196), (360, 206), (359, 214)], w=0.7, wob=0.1))                                 # hair under the sari
o(brush([(356, 221), (358, 228)], w=1.1, wob=0))
o(hatch(Polygon([(372, 188), (380, 194), (384, 210), (390, 232), (398, 250), (388, 250), (378, 222), (370, 200)]), angle=-65, gap=2.0, w=0.45))
o(brush([(358, 228), (356, 260), (354, 300), (352, 350)], w=1.5))                              # body, front edge of the sari
o(brush([(388, 236), (396, 270), (410, 310), (428, 348)], w=1.8, start=0.1, end=0.1))          # back edge, swinging as she turns
o(brush([(352, 350), (390, 354), (428, 348)], w=1.1))
for k in range(5):   # pleats swinging to the right
    o(brush([(360 + k * 6, 276), (366 + k * 8, 314), (362 + k * 13, 350)], w=0.6, wob=0.15))
o(brush([(358, 236), (378, 246), (392, 252)], w=0.9, wob=0.1))                                 # border of the pallu across her
o(brush([(358, 234), (352, 248), (346, 261)], w=1.3)); o(brush([(362, 242), (354, 256), (347, 267)], w=1.0))  # her arm, held back
o(brush([(372, 240), (370, 226), (362, 218)], w=1.1)); o(brush([(361, 218), (357, 214), (359, 211)], w=0.9, wob=0))  # free hand at her mouth

# ---------- the verandah behind, lighter: the uncle in his kantop rising from his chair ----------
b = back.append
b(brush([(440, 120), (600, 112)], w=1.0, wob=0.2))
b(brush([(440, 128), (600, 120)], w=0.6, wob=0.2))
for x in (458, 520, 584):
    b(brush([(x, 124), (x + 1, 250)], w=0.9, wob=0.1))
b(hatch(Polygon([(440, 120), (600, 112), (600, 120), (440, 128)]), angle=90, gap=2.6, w=0.4))
b(brush([(440, 250), (600, 246)], w=0.9, wob=0.2))
for k in range(3): b(brush([(452 + k * 3, 250 + k * 8), (600, 246 + k * 8)], w=0.5, wob=0.2))  # steps
ux, uy = 540, 246
b(brush(ell(ux, uy - 84, 9, 10, 180, 360, 20), w=1.1, wob=0.05))                         # kantop (cap with flaps)
b(brush([(ux - 9, uy - 84), (ux - 11, uy - 70), (ux - 6, uy - 66)], w=1.1))
b(brush([(ux + 9, uy - 84), (ux + 10, uy - 76)], w=0.8))
b(brush([(ux - 3, uy - 76), (ux - 8, uy - 74)], w=0.7, wob=0))                           # face turned left, toward the pair
for k in range(4): b(brush([(ux - 4 + k * 3, uy - 70), (ux - 6 + k * 3, uy - 58)], w=0.6, wob=0.1))  # Punjabi beard
b(brush([(ux - 8, uy - 60), (ux - 12, uy - 30), (ux - 10, uy - 6)], w=1.1))
b(brush([(ux + 8, uy - 62), (ux + 12, uy - 30), (ux + 10, uy - 6)], w=1.1))
b(brush([(ux - 8, uy - 54), (ux - 20, uy - 42), (ux - 26, uy - 46)], w=0.9))             # arm out, book in hand
b(brush([(ux - 34, uy - 50), (ux - 24, uy - 44), (ux - 28, uy - 38), (ux - 38, uy - 44), (ux - 34, uy - 50)], w=0.8, wob=0, smooth=False))
b(brush([(ux - 10, uy - 6), (ux - 6, uy + 2)], w=0.9)); b(brush([(ux + 10, uy - 6), (ux + 12, uy + 2)], w=0.9))
b(brush([(ux + 16, uy - 30), (ux + 30, uy - 30), (ux + 30, uy + 2)], w=0.8, wob=0.1, smooth=False))  # the chair he has left
b(brush([(ux + 22, uy - 30), (ux + 22, uy + 2)], w=0.6, wob=0)); b(brush([(ux + 30, uy - 30), (ux + 34, uy - 60)], w=0.8, wob=0.1))

out.append(f'<path fill="{GOLD}" d="{"".join(gold)}"/>')
label = ('Ink drawing: in an evening garden under banana leaves, a young man in spectacles and a dusty coat has caught a girl by the wrist; '
         'she turns away, her watering pail spilt among the tuberoses; his punctured bicycle leans on the thorn hedge, and on the verandah behind her uncle rises from his chair, book in hand')
body = merge(out) + ['<g opacity=".7">' + ''.join(merge(back)) + '</g>']
s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
     + ''.join(body).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
p = sys.argv[1] if len(sys.argv) > 1 else 'sukhmay-jivan.svg'
open(p, 'w').write(s)
print(os.path.getsize(p))
