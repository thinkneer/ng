"""Plate for The Mountain Is You (our summary of Brianna Wiest's book): a mountain whose ridge is a person sitting
with knees drawn up and head bowed; a small walker with a lantern starts up the path at its foot.
Picture brief in content/library/the-mountain-is-you/fulltext.md.
python3 scripts/art/mountain-is-you.py /tmp/plate.svg           -> the plate (currentColor + deck colour + one gold accent)
python3 scripts/art/mountain-is-you.py /tmp/plate.svg --cover   -> the same drawing in fixed colours, for the cover picture"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, LineString, box

W, H = 440, 580
GROUND = 470
rnd = random.Random(2020)
out, deck, gold = [], [], []
o = out.append

# ---------- the mountain: a seated figure, back to the left, head bowed onto the knees ----------
# one outline, read left to right: the long back, the shoulder, the bowed head (crown, brow, nose, lips, chin
# resting on the knee), the knee, the shin falling to the feet.
ridge = [(14, GROUND), (40, 432), (62, 390), (80, 352), (98, 312), (116, 276), (136, 242), (158, 212),   # the long back
         (178, 190), (196, 172),                                                              # shoulder to neck
         (206, 152), (222, 132), (244, 120), (266, 120), (286, 130),                          # the crown of the bowed head
         (300, 146), (308, 162), (314, 172),                                                  # brow and forehead, resting on the knees
         (330, 166), (348, 168), (364, 182),                                                  # the knees
         (372, 216), (380, 268), (390, 330), (400, 392), (412, 440), (426, GROUND)]          # the shins down to the feet
ridge = [(x + (rnd.uniform(-2.2, 2.2) if 30 < x < 190 else 0), y) for x, y in ridge]
o(brush(ridge, w=2.0, wob=0.3, start=0.05, end=0.05, smooth=True, n=5))
mount = Polygon(catmull(ridge, 5) + [(424, GROUND + 2), (18, GROUND + 2)]).buffer(0)

# the arm wrapped round the knees: a long ridge-line from the shoulder down and across to the shin
arm = [(192, 184), (200, 222), (216, 262), (246, 290), (286, 300), (332, 296), (376, 284)]
o(brush(arm, w=1.3, wob=0.35))
hand = [(376, 284), (384, 280), (388, 288)]
o(brush(hand, w=1.0, wob=0.1))
# the ear, a small fold of rock under the crown
o(brush([(258, 144), (254, 151), (258, 157)], w=0.8, wob=0.1))
# the thigh line under the arm
o(brush([(150, 400), (210, 352), (280, 330), (360, 320)], w=0.8, wob=0.4))

# shade: the back (the side away from the light) in the deck colour; the face and shin side lighter
shade = mount.intersection(Polygon([(0, 0), (190, 0), (150, 300), (120, 480), (0, 480)]))
deck.append(hatch(shade, angle=62, gap=3.0, w=0.5))
deep = mount.intersection(Polygon([(0, 300), (110, 300), (90, 480), (0, 480)]))
deck.append(hatch(deep, angle=-30, gap=3.4, w=0.4))
under_arm = mount.intersection(Polygon(catmull(arm, 4) + [(372, 320), (300, 330), (220, 352), (190, 260)]))
o(hatch(under_arm, angle=20, gap=3.2, w=0.35))
face_shadow = mount.intersection(Polygon([(286, 178), (314, 176), (340, 172), (366, 188), (372, 232), (322, 230), (288, 210)]))
o(hatch(face_shadow, angle=80, gap=2.6, w=0.35))

# strata: short broken contour strokes across the rock, following the body
for k in range(26):
    y = 200 + k * 10 + rnd.uniform(-3, 3)
    xs = [x for x in range(30, 420, 4) if mount.contains(Polygon([(x, y), (x + 1, y), (x, y + 1)]).centroid)]
    if len(xs) < 6: continue
    x0 = rnd.uniform(xs[0], xs[0] + (xs[-1] - xs[0]) * 0.4)
    L = rnd.uniform(18, 46)
    x1 = min(xs[-1] - 4, x0 + L)
    if x1 - x0 > 10:
        o(brush([(x0, y), ((x0 + x1) / 2, y + rnd.uniform(-2, 2)), (x1, y + rnd.uniform(-1.5, 1.5))], w=0.55, wob=0.4))

# snow on the crown: a few short ticks just below the ridge
for (x, y) in [(212, 146), (226, 130), (242, 122), (258, 120), (274, 124), (288, 134)]:
    o(brush([(x, y + 4), (x + rnd.uniform(-2, 2), y + 10)], w=0.6, wob=0))

# trees at the foot: small tapered spruce strokes
def spruce(x, h):
    o(brush([(x, GROUND + 2), (x, GROUND - h)], w=0.9, wob=0.05))
    for j in range(5):
        yy = GROUND - h + 4 + j * h / 6; ww = 2 + j * h / 9
        o(brush([(x - ww, yy + 3), (x, yy), (x + ww, yy + 3)], w=0.7, wob=0, smooth=False))
for x, h in [(28, 22), (40, 30), (52, 18), (392, 24), (404, 32), (418, 20)]:
    spruce(x, h)

# ---------- the ground and the walker ----------
o(brush([(0, GROUND + 6), (120, GROUND + 3), (260, GROUND + 6), (440, GROUND + 2)], w=1.0, wob=0.4))
for i in range(9):
    y = GROUND + 18 + i * 11; x0 = rnd.uniform(130, 220); x1 = x0 + rnd.uniform(60, 180)
    o(brush([(x0, y), (x1, y + rnd.uniform(-1, 1))], w=0.45 + (i % 3) * 0.1, wob=0.3))
# the walker, small, at the foot of the back, facing the slope (left of centre)
wx, wy = 96, GROUND + 52
o(brush([(wx, wy - 22), (wx + 1, wy - 8)], w=2.2, wob=0))                     # body with a coat
o(brush([(wx + 1, wy - 8), (wx - 3, wy)], w=1.0, wob=0))                       # legs, mid-stride
o(brush([(wx + 1, wy - 8), (wx + 5, wy)], w=1.0, wob=0))
o(f'<path d="{rel([(wx - 2.4 + 2.4 * math.cos(a), wy - 26 + 2.6 * math.sin(a)) for a in [i * 0.5 for i in range(13)]])}"/>')
o(brush([(wx - 3, wy - 34), (wx - 3, wy - 2)], w=0.6, wob=0))                  # staff
o(brush([(wx + 1, wy - 18), (wx + 7, wy - 14)], w=0.8, wob=0))                 # arm to the lantern
o(brush([(wx + 7, wy - 14), (wx + 7, wy - 11)], w=0.5, wob=0))
gold.append(f'<path d="{rel([(wx + 7 + 2.2 * math.cos(a), wy - 8.5 + 2.6 * math.sin(a)) for a in [i * 0.5 for i in range(13)]])}"/>')

# the path: from the walker's feet up the long back to the crown, small leaf dashes in gold
path_pts = [(wx + 4, wy - 2), (64, GROUND - 4), (112, 446), (70, 420), (122, 394), (86, 366), (136, 342), (106, 314),
            (152, 294), (126, 266), (170, 248), (150, 222), (190, 206), (176, 186), (212, 168), (204, 150), (236, 130)]
pc = catmull(path_pts, 12)
acc = 0; prev = pc[0]
for p in pc[1:]:
    seg = math.hypot(p[0] - prev[0], p[1] - prev[1]); acc += seg
    if acc > 6.5:
        acc = 0
        gold.append(f'<path d="{dash_d(prev[0], prev[1], p[0], p[1], 1.4)}"/>')
    prev = p

# ---------- a far range behind, faint, so the eye reads 'mountains' first ----------
far = [(0, 330), (30, 300), (52, 312), (70, 280), (86, 296)]
deck.append(f'<path d="{brush(far, w=0.8, wob=0.3)[9:-3]}"/>')
far2 = [(372, 236), (392, 210), (408, 226), (424, 196), (440, 214)]
deck.append(f'<path d="{brush(far2, w=0.8, wob=0.3)[9:-3]}"/>')
for (x0, y0, x1, y1) in [(30, 300, 40, 322), (70, 280, 78, 304), (424, 196, 430, 220)]:
    deck.append(f'<path d="{brush([(x0, y0), (x1, y1)], w=0.5, wob=0)[9:-3]}"/>')

# ---------- the sky: a few long quiet strokes and two birds ----------
for (x0, x1, y) in [(24, 150, 58), (300, 420, 44), (330, 410, 70), (40, 110, 84)]:
    deck.append(f'<path d="{brush([(x0, y), ((x0 + x1) / 2, y - 1.5), (x1, y)], w=0.7, wob=0.4)[9:-3]}"/>')
for (x, y, s) in [(360, 120, 5), (378, 112, 3.6)]:
    o(brush([(x - s, y - s * 0.4), (x - s * 0.3, y - s * 0.2), (x, y + s * 0.15), (x + s * 0.3, y - s * 0.2), (x + s, y - s * 0.5)], w=0.6, wob=0))

def build(cover=False):
    ink = '#E6D49C' if cover else 'currentColor'
    dk = '#8FB3A6' if cover else None
    label = ('Ink drawing: a mountain whose ridge is the outline of a person sitting with knees drawn up and head bowed onto them, '
             'one arm wrapped round the knees as a long ridge; at its foot a small walker with a staff and a lantern starts up a path '
             'that zigzags up the long back towards the bowed head')
    hd = [h for h in deck if h.startswith('<path stroke-width')]
    fd = ''.join(h[9:-3] for h in deck if h.startswith('<path d="'))
    deck_s = ''.join(h.replace('<path stroke-width', (f'<path fill="none" stroke="{dk}" stroke-width' if cover else '<path class="u" fill="none" stroke="currentColor" stroke-width')) for h in hd)
    deck_s += (f'<path fill="{dk}" d="' if cover else '<path class="uf" d="') + fd + '"/>'
    body = ''.join(merge(out)).replace('<path stroke-width', f'<path fill="none" stroke="{ink}" stroke-width')
    if cover:
        body = body.replace('<path d="', f'<path fill="{ink}" d="')
    g = '<path fill="#E0B400" d="' + ''.join(x[9:-3] for x in gold) + '"/>'
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="{ink}" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
            + deck_s + body + g + '</svg>')

if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else 'mountain.svg'
    open(p, 'w').write(build('--cover' in sys.argv))
    print(os.path.getsize(p))
