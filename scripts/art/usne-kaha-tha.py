import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union

W, H = 600, 400
rnd = random.Random(11)
out = []          # trench (present)
mem = []          # Amritsar (memory), drawn lighter

# ================= the present: a trench in France =================
# figures first, as shapes, so the sandbags can leave room for them
waz_turban = poly([(134, 216), (146, 204), (166, 202), (178, 212), (178, 226), (160, 230), (138, 232)], 4)
waz_head = poly([(140, 228), (176, 226), (178, 236), (183, 243), (177, 247), (176, 256), (150, 256)], 4)
mug = Polygon([(236, 258), (266, 258), (266, 288), (236, 288)])
waz_body = poly([(142, 250), (174, 262), (192, 300), (246, 330), (250, 348), (124, 348), (126, 300)], 4)
lahna = poly([(202, 316), (208, 292), (226, 280), (252, 290), (256, 310), (300, 312), (360, 316), (420, 322), (446, 334), (446, 350), (208, 350)], 4)
brazier = Polygon([(452, 300), (492, 300), (488, 328), (456, 328)])
FIGS = unary_union([mug, waz_turban, waz_head, waz_body, lahna, brazier.buffer(6), box(450, 326, 494, 352)])

# sandbag wall: staggered rows of rounded bags, fading out towards the edges (vignette)
def keep(x, y):
    d = max(abs(x - 290) - 160, 0) / 90 + max(y - 250, 0) / 60
    return rnd.random() > d
bags, shade = [], []
for row in range(5):
    y = 186 + row * 21
    x = -30 + (row % 2) * 26 + rnd.uniform(-6, 6)
    while x < W:
        w_ = rnd.uniform(44, 58); h_ = 19
        if keep(x + w_ / 2, y):
            bag = [(x + 4, y + 2), (x + w_ * 0.5, y - 1.5), (x + w_ - 4, y + 2), (x + w_ + 1, y + h_ * 0.55), (x + w_ - 5, y + h_), (x + w_ * 0.5, y + h_ + 1.5), (x + 5, y + h_), (x, y + h_ * 0.5), (x + 4, y + 2)]
            P = Polygon(catmull(bag, 3))
            outline = LineString(catmull(bag, 3)).difference(FIGS.buffer(3))
            for s_ in (outline.geoms if hasattr(outline, 'geoms') else [outline]):
                if s_.length > 3: bags.append(brush(list(s_.coords), w=0.7 + 0.15 * row, start=0.25, end=0.25, wob=0.25, smooth=False))
            if rnd.random() < 0.75:
                lower = Polygon([(x - 2, y + h_ * 0.62), (x + w_ + 3, y + h_ * 0.62), (x + w_ + 3, y + h_ + 3), (x - 2, y + h_ + 3)]).intersection(P)
                shade.append(hatch(lower, angle=-60, gap=2.4, w=0.45, exclude=FIGS.buffer(3)))
        x += w_ - 1
out += bags + shade
# floor: one ground line and a few plank marks, fading out
out.append(brush([(60, 352), (200, 350), (360, 352), (520, 351)], w=1.4, start=0.3, end=0.3, wob=0.3))
out.append(brush([(140, 380), (300, 382), (430, 380)], w=0.7, start=0.4, end=0.4, wob=0.3))

# --- Wazira Singh, seated, Lahna's head in his lap (profile, facing right) ---
out.append(brush([(134, 216), (140, 207), (152, 203), (166, 202), (176, 209), (178, 222)], w=2.0))
for k in range(4):   # turban folds
    out.append(brush([(137 + k * 2, 230 - k * 6), (156, 222 - k * 5), (177, 216 - k * 3)], w=0.7, wob=0.05))
out.append(brush([(134, 216), (136, 230), (142, 234)], w=1.6))
out.append(brush([(176, 226), (179, 236), (184, 243), (179, 245), (178, 249)], w=1.4, wob=0))   # brow, nose
out.append(brush([(171, 233), (173, 233.5)], w=1.3, wob=0))                                       # eye, cast down
for k in range(5):   # full beard
    out.append(brush([(176 - k * 6, 248 - k), (176 - k * 5, 262), (170 - k * 4, 276 - k * 2)], w=0.8, wob=0.1))
out.append(brush([(142, 236), (140, 254), (136, 266)], w=1.4))                                    # back of the neck
out.append(brush([(136, 262), (128, 290), (126, 322), (128, 346)], w=2.4, start=0.1, end=0.1))  # back
out.append(brush([(170, 276), (184, 296), (196, 312)], w=1.8))                                    # chest
out.append(brush([(150, 268), (164, 286), (190, 284), (214, 276), (238, 272)], w=1.6))          # arm to the cup
# an enamel mug tipped to his lips, the fingers round it
out.append(brush([(251 + 7 * math.cos(a), 264 + 2.6 * math.sin(a)) for a in [i * math.pi / 8 for i in range(17)]], w=0.9, smooth=False, wob=0, start=0.05, end=0.05))
out.append(brush([(244, 264), (244, 279), (249, 284)], w=1.3, wob=0))
out.append(brush([(258, 264), (256, 279), (249, 284)], w=1.3, wob=0))
out.append(brush([(258, 268), (263, 270), (261, 276), (257, 275)], w=0.8, wob=0))   # handle
for k in range(3):
    out.append(brush([(238, 270 + k * 3), (245, 269 + k * 3)], w=1.0, wob=0))         # fingers
out.append(brush([(244, 284), (242, 289)], w=0.5, wob=0))                          # a trickle of water
out.append(brush([(126, 346), (180, 340), (214, 338), (250, 346)], w=1.6))                        # crossed legs, lap
out.append(hatch(Polygon([(130, 270), (150, 268), (160, 290), (176, 306), (192, 312), (204, 334), (130, 344)]), angle=70, gap=2.4, w=0.55))

# --- Lahna Singh, lying under a blanket, face up, head in Wazira's lap ---
out.append(brush([(214, 297), (205, 304), (203, 314), (210, 322), (224, 324)], w=2.0))          # turban wrapped round the back of the head
for k in range(3):
    out.append(brush([(208 + k * 3, 302 + k * 2), (210 + k * 4, 314), (222, 321 - k * 2)], w=0.6, wob=0))
out.append(brush([(212, 296), (219, 292), (224, 293), (228, 288), (231, 287), (233, 291), (237, 292), (240, 294), (245, 296)], w=1.6, wob=0))  # brow, nose, lips, chin
out.append(brush([(221, 297), (226, 297.5)], w=0.8, wob=0))                                            # closed eye
out.append(brush([(214, 306), (217, 302), (220, 306)], w=0.7, wob=0))                                  # ear
for k in range(4):
    out.append(brush([(244 - k * 2, 297 + k), (248 - k, 306), (246 - k * 2, 318)], w=0.7, wob=0.05))   # beard
blanket_top = [(240, 318), (270, 308), (310, 310), (350, 314), (392, 316), (424, 326), (444, 340)]
out.append(brush(blanket_top, w=2.0))
out.append(brush([(214, 330), (250, 332), (330, 336), (444, 342)], w=0.8))
out.append(hatch(Polygon(catmull(blanket_top) + [(444, 350), (236, 350)]), angle=-20, gap=2.2, w=0.55))
for x0 in (290, 350, 400):    # folds
    out.append(brush([(x0, 312), (x0 + 6, 330), (x0 + 4, 346)], w=0.7))
out.append(brush([(440, 336), (452, 332), (456, 340), (446, 346)], w=1.4))                          # a boot

# --- the brazier and its smoke, rising into the memory ---
out.append(brush([(452, 300), (492, 300)], w=1.6))
out.append(brush([(452, 300), (456, 328), (488, 328), (492, 300)], w=1.5, smooth=False, wob=0.1))
out.append(brush([(454, 312), (490, 312)], w=0.7, wob=0))
for k in range(7):
    cx = 456 + k * 5.5
    out.append(brush([(cx, 299), (cx + 2.5, 295), (cx + 5, 299)], w=0.9, wob=0))
for x0, x1 in [(458, 452), (486, 492)]:
    out.append(brush([(x0, 328), (x1, 350)], w=1.2))
smoke = [(470, 292), (464, 266), (480, 240), (458, 210), (476, 186), (452, 166), (440, 146)]
out.append(brush(smoke, w=0.9, start=0.05, end=0.7, wob=0.3, n=8))
out.append(brush([(476, 292), (486, 262), (470, 232), (490, 200), (474, 176)], w=0.6, start=0.05, end=0.7, wob=0.3, n=8))

# a few stars over the parapet
for (sx, sy) in [(60, 48), (150, 96), (232, 34), (96, 140)]:
    out.append(brush([(sx - 2, sy), (sx + 2, sy)], w=1.0, wob=0)); out.append(brush([(sx, sy - 2), (sx, sy + 2)], w=1.0, wob=0))

# ================= the memory: Amritsar bazaar, twenty-five years earlier =================
m = mem.append
# shop awning (scalloped) and two posts, a counter with curd pots
aw = [(330, 34)]
for i in range(12):
    x = 330 + i * 21
    aw += [(x + 10.5, 41), (x + 21, 34)]
m(brush([(326, 24), (440, 20), (586, 24)], w=1.1, wob=0.3))
m(brush(aw, w=0.9, wob=0.2))
m(hatch(Polygon([(328, 24), (440, 20), (584, 24), (584, 34), (330, 34)]), angle=90, gap=3.2, w=0.45))
m(brush([(520, 100), (578, 98)], w=1.0, wob=0.2))
for (px, pr) in [(532, 8), (550, 9), (567, 7)]:   # matkas of curd
    m(brush([(px - pr, 100), (px - pr - 2, 92), (px - pr * 0.4, 86), (px + pr * 0.4, 86), (px + pr + 2, 92), (px + pr, 100)], w=0.9, wob=0.05))
    m(brush([(px - pr * 0.4, 86), (px + pr * 0.4, 86)], w=0.6, wob=0))
# the boy (twelve), hair in a knot, watching her go
bx, by = 392, 138
m(brush([(bx - 4, by - 78), (bx, by - 84), (bx + 4, by - 78)], w=1.0, wob=0))               # top knot
head = [(bx + 7 * math.cos(a), by - 70 + 8 * math.sin(a)) for a in [math.radians(d) for d in range(160, 470, 20)]]
m(brush(head, w=1.0, wob=0.05))
m(brush([(bx + 7, by - 72), (bx + 10, by - 69), (bx + 7, by - 66)], w=0.8, wob=0))         # nose, facing right
m(brush([(bx - 5, by - 61), (bx - 10, by - 40), (bx - 9, by - 22)], w=1.1))                  # kurta back
m(brush([(bx + 5, by - 61), (bx + 9, by - 40), (bx + 10, by - 22)], w=1.1))                  # kurta front
m(brush([(bx - 9, by - 22), (bx, by - 20), (bx + 10, by - 22)], w=0.9))
m(brush([(bx - 7, by - 21), (bx - 8, by - 2), (bx - 12, by)], w=1.0))                         # loose suthan
m(brush([(bx + 6, by - 21), (bx + 6, by - 2), (bx + 11, by)], w=1.0))
m(brush([(bx - 4, by - 55), (bx - 8, by - 38)], w=0.8))                                      # arm hanging
# the girl (eight), running off, looking back; her embroidered shalu streams behind her
gx, gy = 486, 136
ghead = [(gx + 6.5 * math.cos(a), gy - 62 + 7 * math.sin(a)) for a in [math.radians(d) for d in range(0, 361, 24)]]
m(brush(ghead, w=1.0, wob=0.05, smooth=False))
m(brush([(gx - 6, gy - 63), (gx - 9, gy - 61), (gx - 6, gy - 59)], w=0.8, wob=0))           # looking back (left)
m(brush([(gx + 5, gy - 60), (gx + 14, gy - 50), (gx + 13, gy - 40)], w=0.9))                  # braid flying
m(brush([(gx - 3, gy - 55), (gx - 6, gy - 34), (gx - 14, gy - 12)], w=1.1))                   # dress, back
m(brush([(gx + 5, gy - 55), (gx + 10, gy - 34), (gx + 12, gy - 14)], w=1.1))                  # dress, front
m(brush([(gx - 14, gy - 12), (gx - 1, gy - 9), (gx + 12, gy - 14)], w=0.9))
m(brush([(gx - 5, gy - 11), (gx - 12, gy - 2), (gx - 20, gy)], w=1.0))                       # legs mid-run
m(brush([(gx + 5, gy - 11), (gx + 10, gy - 4), (gx + 17, gy - 6)], w=1.0))
shalu = [(gx + 5, gy - 66), (gx - 2, gy - 71), (gx - 14, gy - 66), (gx - 34, gy - 60), (gx - 56, gy - 58), (gx - 66, gy - 50), (gx - 50, gy - 45), (gx - 30, gy - 46), (gx - 12, gy - 46), (gx + 2, gy - 50), (gx + 6, gy - 58)]
m(brush(shalu, w=1.1, wob=0.1))
m(brush([(gx - 40, gy - 50), (gx - 22, gy - 52), (gx - 8, gy - 56)], w=0.5, wob=0.1))       # a fold
# the one gold accent: the silk flowers embroidered on the shalu
gold = []
for (fx, fy) in [(gx - 52, gy - 49), (gx - 40, gy - 54), (gx - 30, gy - 48), (gx - 20, gy - 55), (gx - 12, gy - 51), (gx - 60, gy - 47)]:
    for k in range(5):
        a = k * 2 * math.pi / 5
        gold.append(dash_d(fx, fy, fx + 3.2 * math.cos(a), fy + 3.2 * math.sin(a), 1.6))
m(f'<path fill="{GOLD}" d="{"".join(gold)}"/>')
m(brush([(gx - 66, gy - 46), (gx - 62, gy - 52)], w=0.6, colour=GOLD))
# the ground of the street, barely there
m(brush([(352, 140), (420, 139), (470, 138)], w=0.7, wob=0.3))
m(brush([(506, 137), (560, 136)], w=0.7, wob=0.3))

label = 'Ink drawing: in a trench in France Wazira Singh holds a cup of water to Lahna Singh, who lies with his head in his lap; the brazier smoke rises into his memory of an Amritsar bazaar, where a girl runs off in her embroidered silk shawl while a boy watches'
body = merge(out) + ['<g opacity=".72">' + ''.join(merge(mem)).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</g>']
s = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
     + ''.join(body).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width') + '</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else 'usne-kaha-tha.svg', 'w').write(s)
import os; print(os.path.getsize(sys.argv[1] if len(sys.argv) > 1 else 'usne-kaha-tha.svg'))
