"""Plate for Deep Work (our summary of Cal Newport's book): a Gulf pearl diver on the seabed, the busy surface far above.
Picture brief in content/library/deep-work/fulltext.md.
python3 scripts/art/deep-work.py /tmp/plate.svg            -> the plate (currentColor + deck colour + one gold accent)
python3 scripts/art/deep-work.py /tmp/plate.svg --cover    -> the same drawing in fixed colours, for the cover picture
python3 scripts/art/deep-work.py /tmp/tower.svg --tower    -> the second plate: Jung's tower at Bollingen (Introduction)"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union

W, H = 440, 580
SURF = 92          # waterline
BED = 512          # seabed (average)
ROPE = 290         # the diver's line
rnd = random.Random(1932)
out, deck, gold, back = [], [], [], []
o = out.append

def ell(cx, cy, rx, ry, a0=0, a1=360, step=15):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]

def uh(*a, **k):
    s = hatch(*a, **k)
    return s.replace('<path stroke-width', '<path class="u" fill="none" stroke="currentColor" stroke-width') if s else ''

# ---------- the dhow at the surface (left), the hauler leaning at the bow ----------
hull_top = [(70, 60), (120, 66), (180, 67), (236, 60), (272, 50), (292, 38)]
hull_low = [(70, 60), (78, 80), (88, 94), (120, 108), (180, 112), (232, 106), (266, 92), (280, 70), (292, 38)]
o(brush(hull_top, w=1.7, wob=0.25))
o(brush(hull_low, w=1.6, wob=0.25))
hull = Polygon(catmull(hull_top, 6) + catmull(hull_low, 6)[::-1]).buffer(0)
for k, dy in enumerate((8, 16, 25)):     # plank lines
    o(brush([(78 + k * 4, 62 + dy), (130, 66 + dy + k * 1.5), (200, 66 + dy - k), (250, 56 + dy - k * 3), (276, 46 + dy - k * 4)], w=0.6, wob=0.3))
o(hatch(hull.intersection(box(0, SURF - 2, W, H)), angle=-12, gap=2.4, w=0.45))        # the hull below the water, darker
o(hatch(hull.intersection(box(0, 0, W, SURF - 2)), angle=70, gap=4.2, w=0.35))
o(brush([(150, 66), (146, 6)], w=1.5, wob=0.15))                                       # mast and furled yard
o(brush([(104, 34), (150, 10), (214, -4)], w=1.1, wob=0.2))
for x in (120, 136, 164, 186):
    o(brush([(x, 26 - (x - 104) * 0.42), (x + 3, 32 - (x - 104) * 0.42)], w=0.7, wob=0))
# the hauler (seeb): leaning over the bow, both hands on the line
hx, hy = 262, 22
o(brush(ell(hx, hy, 5.5, 6, 200, 380, 20), w=1.1, wob=0.05))                           # head wrapped in a cloth
o(brush([(hx - 6, hy + 1), (hx - 9, hy + 6), (hx - 4, hy + 7)], w=0.9, wob=0))
o(brush([(hx + 3, hy + 6), (hx + 9, hy + 18), (hx + 8, hy + 40)], w=1.2))              # back, bent forward
o(brush([(hx - 3, hy + 8), (hx - 1, hy + 20), (hx + 2, hy + 40)], w=1.0))
o(brush([(hx + 6, hy + 14), (hx + 18, hy + 22), (ROPE - 1, hy + 26)], w=1.0))          # arms to the line
o(brush([(hx + 1, hy + 16), (hx + 14, hy + 28), (ROPE - 1, hy + 32)], w=0.9))

# ---------- the diver, at the bottom, reaching for one oyster ----------
SC, DX, DY = 1.5, 262, 374          # his own frame: head at (0, 0), units of about 1.5 px
def T(pts): return [(DX + x * SC, DY + y * SC) for x, y in pts]
fig, parts = [], []
f_ = fig.append
def limb(cl, w0, w1, wl=None):
    """A limb or trunk as a polygon round a centre line, tapering from w0 to w1 (local units)."""
    c = catmull(T(cl), 6); L, Rr = [], []
    for i, (x, y) in enumerate(c):
        a = c[max(0, i - 1)]; b = c[min(len(c) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        hw = (w0 + (w1 - w0) * i / (len(c) - 1)) * SC / 2
        L.append((x - dy / d * hw, y + dx / d * hw)); Rr.append((x + dy / d * hw, y - dx / d * hw))
    pg = Polygon(L + Rr[::-1]).buffer(0.4, join_style=1); parts.append(pg); return pg
head = Polygon(T(ell(0, 0, 7.4, 8.2, 0, 360, 15))).buffer(0)
parts.append(head)
limb([(2, 6), (4, 11)], 6, 7)                                                      # neck
limb([(4, 12), (9, 26), (15, 40), (19, 50)], 19, 12)                              # chest to hips, broad at the shoulders
limb([(10, 13), (17, 1), (21.5, -10)], 6, 4.4)                                    # upper arm, up the line
limb([(21.5, -10), (ROPE_L := (ROPE - DX) / SC, -24)], 4.4, 3.4)                  # forearm to the hand on the line
limb([(ROPE_L - 0.5, -28), (ROPE_L, -21)], 5, 5)                                  # fist round the line
limb([(0, 16), (-8, 30), (-12, 44)], 6, 4.4)                                      # arm down to the oyster
limb([(-12, 44), (-15, 58), (-15, 70)], 4.4, 3.2)
limb([(-15, 70), (-17, 75)], 4.6, 3.8)                                            # the hand, open
limb([(16, 49), (8, 58), (5, 66)], 11, 7)                                         # near thigh, knee forward
limb([(5, 66), (10, 77), (15, 86)], 7, 4.6)                                       # shin
limb([(14, 87), (21, 88)], 4, 3.4)                                                # foot on the stone
limb([(20, 49), (30, 60), (31, 74), (31, 86)], 9, 4.4)                            # far leg, behind
limb([(30, 87), (37, 88)], 4, 3.4)
fig_all = unary_union(parts).buffer(0.6, join_style=1).buffer(-0.3).simplify(0.5)
ring = list(fig_all.exterior.coords)
n = len(ring); cuts = sorted(rnd.sample(range(8, n - 8), 5))
for i0, i1 in zip([0] + cuts, cuts + [n - 1]):        # the outline in a few strokes, pen lifted between
    seg = ring[max(0, i0 - 1):i1 + 1]
    if len(seg) > 2: f_(brush(seg, w=1.35, wob=0.12, smooth=False, start=0.12, end=0.18))
f_(brush(T([(-7, 2), (-9, 4.4), (-6.6, 6.2)]), w=1.0, wob=0))                     # nose under the clip
f_(brush(T([(-10, 2.6), (-5.8, 2.2)]), w=2.0, wob=0, start=0.1, end=0.1))         # the nose clip
f_(brush(T([(4, 14), (8, 24), (11, 34)]), w=0.8, wob=0.1, start=0.1, end=0.6))    # the near arm's line across the chest
f_(brush(T([(18, 52), (24, 58)]), w=0.7, wob=0.05))                               # hip crease
f_(brush(T([(12, 44), (21, 43), (24, 52), (15, 54)]), w=1.0, wob=0.05))           # waist cloth
f_(hatch(fig_all.intersection(box(DX + 6 * SC, 0, W, H)), angle=62, gap=2.0, w=0.42))   # in shadow: darker on the far side
f_(hatch(fig_all, angle=62, gap=4.0, w=0.35))
bagpts = T([(23, 46), (31, 50), (34, 62), (28, 67), (22, 58), (23, 46)])
bag = Polygon(catmull(bagpts, 6)).buffer(0)
f_(brush(catmull(bagpts, 6), w=0.9, wob=0.1, smooth=False, start=0.02, end=0.02))
f_(hatch(bag, angle=45, gap=2.6, w=0.35)); f_(hatch(bag, angle=-45, gap=2.6, w=0.35))            # the net basket
stpts = T([(12, 89), (24, 85), (38, 87), (40, 93), (26, 96), (11, 94), (12, 89)])
stone = Polygon(catmull(stpts, 5)).buffer(0)
f_(brush(catmull(stpts, 5), w=1.1, wob=0.1, smooth=False, start=0.02, end=0.02))
f_(hatch(stone, angle=60, gap=1.6, w=0.45))
f_(brush(T([(25, 85), (24, 74), (22, 66)]), w=0.7, wob=0.1))                     # the stone's cord
body = unary_union([fig_all.buffer(2), bag.buffer(3), stone.buffer(3)])
HAND_Y = DY - 24 * SC
out += fig

# the line: one straight stroke from the bow to his hand
rope = [(ROPE, 58)] + [(ROPE + rnd.uniform(-0.6, 0.6), y) for y in range(80, int(HAND_Y) - 4, 24)] + [(ROPE, HAND_Y - 4)]
o(brush(rope, w=1.0, wob=0.15, start=0.02, end=0.05))
rope_zone = LineString([(ROPE, 40), (ROPE, HAND_Y)]).buffer(4)

# his held breath, rising
bubbles = []
for i, (x, y, r) in enumerate([(244, 388, 2.4), (241, 372, 1.8), (245, 352, 2.2), (240, 328, 1.5), (244, 298, 1.9), (239, 264, 1.3), (243, 226, 1.6), (240, 184, 1.1), (244, 140, 1.2)]):
    o(brush(ell(x, y, r, r, 0, 360, 40), w=0.6, wob=0, smooth=False, start=0.02, end=0.02))
    bubbles.append(Point(x, y).buffer(r + 3))
bub = unary_union(bubbles)

# ---------- the surface: chop, rings and scattered marks (the busy world) ----------
surf = [(x, SURF + 2.2 * math.sin(x / 9) + rnd.uniform(-1, 1)) for x in range(-4, W + 8, 8)]
o(brush(surf, w=1.1, wob=0.3, start=0.03, end=0.03))
for _ in range(140):
    x = rnd.uniform(0, W); y = SURF + rnd.uniform(-20, 22)
    if hull.buffer(4).contains(Point(x, y)) or abs(x - ROPE) < 6: continue
    edge = min(x, W - x) / 60
    if rnd.random() > min(1, edge): continue
    k = rnd.random()
    if k < 0.45:   # a little wave crest
        L = rnd.uniform(5, 11)
        o(brush([(x - L / 2, y + 1), (x, y - 1.6), (x + L / 2, y + 1)], w=0.8, wob=0.1, start=0.1, end=0.3))
    elif k < 0.75:  # a ripple ring, seen flat
        rr = rnd.uniform(2.5, 7)
        o(brush(ell(x, y, rr, rr * 0.35, 190, 350, 20), w=0.6, wob=0.05))
    else:           # a dot of foam
        o(brush(ell(x, y, 0.9, 0.9, 0, 360, 60), w=0.9, wob=0, smooth=False, start=0.02, end=0.02))

# ---------- the water: lines that crowd together as it gets deeper (deck colour) ----------
def ragged(y0, y1, inset):
    L = [(inset + rnd.uniform(-10, 14) + 18 * math.sin(y / 70), y) for y in range(int(y0), int(y1) + 1, 20)]
    Rr = [(W - inset + rnd.uniform(-14, 10) - 16 * math.cos(y / 80), y) for y in range(int(y1), int(y0) - 1, -20)]
    return Polygon(L + Rr).buffer(0)
keep_out = unary_union([hull.buffer(3), body.buffer(4), rope_zone, bub])
y = SURF + 22
while y < BED - 6:
    t = (y - SURF) / (BED - SURF)                       # 0 at the surface, 1 at the bottom
    inset = 26 + 60 * (1 - t) ** 1.5 + 10 * math.sin(y / 37)
    x = inset + rnd.uniform(0, 30)
    while x < W - inset:
        L = rnd.uniform(18, 80) * (1.1 - 0.5 * t) + 16 * t
        seg = LineString([(x, y), (min(x + L, W - inset), y + rnd.uniform(-0.6, 0.6))]).difference(keep_out)
        for g in ([seg] if seg.geom_type == 'LineString' else list(getattr(seg, 'geoms', []))):
            if g.length > 4:
                (x0, y0), (x1, y1) = g.coords[0], g.coords[-1]
                deck.append(dash_d(x0, y0, x1, y1, 0.5 + 0.9 * t))
        x += L + rnd.uniform(8, 40) * (1 - 0.8 * t) + 3
    y += 13 - 8.4 * t
# ---------- the seabed: rocks, weed, oysters; one of them in gold ----------
bed = [(x, BED + 5 * math.sin(x / 31) + 3 * math.sin(x / 11) + rnd.uniform(-1, 1)) for x in range(10, W - 6, 10)]
o(brush(bed, w=1.4, wob=0.4, start=0.12, end=0.12))
for k in range(9):   # the bed's shadow: hatching that thins out downward and toward the edges
    yy = BED + 6 + k * 5.5; m = 40 + k * 22
    strip = Polygon(bed + [(W - 16, H)] + [(16, H)]).buffer(0).intersection(box(m, yy, W - m, yy + 5.5))
    o(hatch(strip, angle=-28, gap=2.6 + k * 0.9, w=0.42 - k * 0.025, exclude=stone.buffer(2)))
for cx, cy, rx in [(92, 520, 16), (148, 526, 10), (352, 518, 18), (396, 528, 9), (198, 530, 7)]:
    pts = ell(cx, cy, rx, rx * 0.62, 180, 360, 20)
    o(brush(pts, w=1.1, wob=0.2))
    o(hatch(Polygon(pts).buffer(0), angle=50, gap=2.0, w=0.4))
for x0, h_ in [(60, 38), (70, 26), (126, 30), (330, 44), (342, 30), (408, 24)]:   # weed
    o(brush([(x0, BED + 4), (x0 - 4, BED - h_ * 0.4), (x0 + 3, BED - h_ * 0.75), (x0 - 2, BED - h_)], w=1.0, wob=0.3, start=0.05, end=0.6))
def oyster(cx, cy, s, rot, tgt):
    pts = ell(0, 0, 7 * s, 4.4 * s, 0, 360, 24)
    c, sn = math.cos(rot), math.sin(rot)
    P = [(cx + x * c - y * sn, cy + x * sn + y * c) for x, y in pts]
    tgt.append(brush(P, w=0.95, wob=0.05, smooth=False, start=0.02, end=0.02))
    for k in (-0.5, 0, 0.5):   # ridges on the shell
        a = (cx + (-5 * s) * c - (k * 3 * s) * sn, cy + (-5 * s) * sn + (k * 3 * s) * c)
        b = (cx + (5 * s) * c - (k * 2 * s) * sn, cy + (5 * s) * sn + (k * 2 * s) * c)
        tgt.append(brush([a, b], w=0.5, wob=0, start=0.2, end=0.2))
for cx, cy, s, r_ in [(168, 512, 1.0, 0.2), (196, 516, 0.8, -0.3), (318, 513, 0.9, 0.4), (374, 509, 1.1, -0.1), (140, 508, 0.7, 0.6)]:
    oyster(cx, cy, s, r_, out)
gold_shell = []
oyster(DX - 26, 505, 1.6, -0.25, gold_shell)
for a in range(0, 360, 45):   # a faint glint round it
    r0, r1 = 15, 19 + 4 * (a % 90 == 0)
    gold_shell.append('<path d="' + dash_d(DX - 26 + r0 * math.cos(math.radians(a)), 505 + r0 * 0.7 * math.sin(math.radians(a)), DX - 26 + r1 * math.cos(math.radians(a)), 505 + r1 * 0.7 * math.sin(math.radians(a)), 1.0) + '"/>')

# ---------- assemble ----------
def build(cover=False):
    ink_col = '#EDE4CF' if cover else 'currentColor'
    deck_col = '#7FA6B8' if cover else None
    gold_paths = ''.join(gold_shell).replace('<path d="', '<path fill="#E0B400" d="').replace('<path fill="#E0B400" fill', '<path fill')
    label = ('Ink drawing: a Gulf pearl diver on the seabed, a nose clip on his face and a net basket at his waist, standing on his stone weight; '
             'one hand holds the line that runs straight up to the hauler leaning over the bow of a dhow, the other reaches for a single oyster; '
             'far above him the surface is crowded with chop, rings and foam, and the lines of the water close in as it gets deeper')
    deck_s = (f'<path fill="{deck_col}" d="' if cover else '<path class="uf" d="') + ''.join(deck) + '"/>'
    body_s = ''.join(merge(out)).replace('<path stroke-width', f'<path fill="none" stroke="{ink_col}" stroke-width')
    if cover:
        body_s = body_s.replace('<path d="', f'<path fill="{ink_col}" d="')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" fill="{ink_col}" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
            + deck_s + body_s + gold_paths + '</svg>')

if __name__ == '__main__' and '--tower' not in sys.argv:
    p = sys.argv[1] if len(sys.argv) > 1 else 'deep-work.svg'
    s = build('--cover' in sys.argv)
    open(p, 'w').write(s)
    print(os.path.getsize(p))


def tower_plate():
    """Second plate: Jung's stone tower at Bollingen on the upper lake, evening, one lamp lit (Introduction)."""
    global R
    rnd2 = random.Random(1923)
    W2, H2 = 600, 330
    out2, deck2, gold2 = [], [], []
    p_ = out2.append
    shore = 236
    # the tower: a round stone tower with a conical roof, a lower wing beside it
    tx, tw, ttop = 300, 62, 92
    p_(brush([(tx - tw, shore), (tx - tw + 1, ttop + 30), (tx - tw + 2, ttop)], w=1.7, wob=0.25))
    p_(brush([(tx + tw, shore), (tx + tw - 1, ttop + 30), (tx + tw - 2, ttop)], w=1.4, wob=0.25))
    p_(brush([(tx - tw - 8, ttop + 2), (tx - 20, ttop - 44), (tx, ttop - 62), (tx + 20, ttop - 44), (tx + tw + 8, ttop + 2)], w=1.6, wob=0.2))
    p_(brush([(tx - tw - 8, ttop + 2), (tx, ttop + 10), (tx + tw + 8, ttop + 2)], w=1.0, wob=0.2))
    roof = Polygon(catmull([(tx - tw - 8, ttop + 2), (tx - 20, ttop - 44), (tx, ttop - 62), (tx + 20, ttop - 44), (tx + tw + 8, ttop + 2), (tx, ttop + 10)], 6)).buffer(0)
    p_(hatch(roof.intersection(box(tx + 4, 0, W2, H2)), angle=-70, gap=2.2, w=0.45))
    p_(hatch(roof, angle=-70, gap=4.6, w=0.35))
    body_t = box(tx - tw, ttop + 8, tx + tw, shore)
    p_(hatch(body_t.intersection(box(tx + 18, 0, W2, H2)), angle=90, gap=2.4, w=0.4))       # the round wall in shade
    for k, y in enumerate(range(ttop + 22, shore, 15)):                                   # stone courses, curving round
        for x0 in range(tx - tw + 4 + (k % 2) * 9, tx + tw - 8, 18):
            if rnd2.random() < 0.55:
                sag = 3 * (1 - ((x0 - tx) / tw) ** 2)
                p_(brush([(x0, y + sag), (x0 + 12, y + sag + 0.6)], w=0.6, wob=0.1))
    win = box(tx - 9, ttop + 52, tx + 9, ttop + 80)
    p_(brush([(tx - 9, ttop + 80), (tx - 9, ttop + 52), (tx + 9, ttop + 52), (tx + 9, ttop + 80), (tx - 9, ttop + 80)], w=1.1, wob=0.05, smooth=False, start=0.02, end=0.02))
    gold2.append(rel([(tx - 7, ttop + 78), (tx - 7, ttop + 54), (tx + 7, ttop + 54), (tx + 7, ttop + 78)]))
    p_(brush([(tx - 9, ttop + 66), (tx + 9, ttop + 66)], w=0.8, wob=0))
    p_(brush([(tx + 22, ttop + 160), (tx + 22, ttop + 124), (tx + 36, ttop + 124), (tx + 36, ttop + 160)], w=1.0, wob=0.05, smooth=False))   # the door
    # the lower wing
    p_(brush([(tx + tw, ttop + 64), (tx + tw + 96, ttop + 70), (tx + tw + 98, shore)], w=1.4, wob=0.25))
    p_(brush([(tx + tw - 2, ttop + 52), (tx + tw + 104, ttop + 62)], w=1.2, wob=0.2))
    p_(hatch(Polygon([(tx + tw, ttop + 52), (tx + tw + 104, ttop + 62), (tx + tw + 100, ttop + 70), (tx + tw, ttop + 64)]), angle=-60, gap=2.4, w=0.4))
    p_(brush([(tx + tw + 30, ttop + 104), (tx + tw + 30, ttop + 92), (tx + tw + 42, ttop + 92), (tx + tw + 42, ttop + 104)], w=0.8, wob=0.05, smooth=False))
    # chimney smoke from the roof, drifting
    p_(brush([(tx + 10, ttop - 50), (tx + 22, ttop - 70), (tx + 12, ttop - 88), (tx + 30, ttop - 110), (tx + 52, ttop - 118)], w=0.7, wob=0.6, start=0.05, end=0.9))
    # trees behind, lightly
    for cx, cy, r in [(150, 196, 40), (196, 180, 30), (470, 186, 36), (520, 200, 28)]:
        for a in range(0, 360, 24):
            if rnd2.random() < 0.8:
                x = cx + r * math.cos(math.radians(a)) * rnd2.uniform(0.7, 1); y = cy + r * 0.8 * math.sin(math.radians(a)) * rnd2.uniform(0.7, 1)
                p_(brush([(x, y), (x + rnd2.uniform(-4, 4), y + rnd2.uniform(4, 8))], w=0.7, wob=0.1, start=0.2, end=0.4))
    # the shore and the reeds
    p_(brush([(40, shore + 2), (180, shore - 1), (300, shore + 1), (440, shore - 2), (570, shore + 1)], w=1.3, wob=0.4, start=0.1, end=0.1))
    for _ in range(46):
        x = rnd2.uniform(60, 560)
        if tx - tw - 10 < x < tx + tw + 110: continue
        h = rnd2.uniform(12, 30)
        p_(brush([(x, shore + 4), (x + rnd2.uniform(-3, 3), shore - h)], w=0.7, wob=0.15, start=0.05, end=0.7))
    # the still lake: few long lines, and the lit window's reflection
    for k in range(9):
        y = shore + 12 + k * 9 + k * k * 0.4
        span = 230 - k * 18
        for x0 in (300 - span, 300 + 20):
            L = span - 20 - rnd2.uniform(0, 40)
            if L > 10: deck2.append(dash_d(x0 + rnd2.uniform(0, 20), y, x0 + L, y + rnd2.uniform(-0.5, 0.5), 0.9))
    for k in range(4):
        y = shore + 14 + k * 11
        gold2.append(dash_d(tx - 6 + k, y, tx + 6 - k, y, 1.2))
    label = 'Ink drawing: a round stone tower with a cone roof on the shore of a still lake at evening, reeds along the bank, smoke from the roof, and one window lit; its light lies on the water'
    body_s = ''.join(merge(out2)).replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width')
    return (f'<svg viewBox="0 0 {W2} {H2}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
            + '<path class="uf" d="' + ''.join(deck2) + '"/>' + body_s + f'<path fill="{GOLD}" d="' + ''.join(gold2) + '"/></svg>')

if __name__ == '__main__' and '--tower' in sys.argv:
    open(sys.argv[1], 'w').write(tower_plate())
