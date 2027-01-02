"""The three quiet drawings on Home's doors (Niyaz, 22 Dec 2026: "underlined images like we added to books, but more
subtle"). One line picture a door, one colour: styles/components.css uses each file as a mask, so the tile's own
colour shows through faintly and it follows light and dark.
  School   a pair of compasses drawing the six-petal rose: one tool, one paper, a whole pattern
  Library  a ship setting out from an open book, its pages the sea
  Career   a path climbing through hills to the far peak
  Works    the Great Pyramid, its layers and the sun
Run: python3 scripts/art/home-doors.py assets/doors
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ink import brush, line

def arc(cx, cy, r, a, b, n=22):
    return [(cx + r * math.cos(math.radians(a + (b - a) * i / n)), cy + r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]

def save(name, w, h, body):
    out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else 'assets/doors', name + '.svg')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" fill="#000" stroke-linecap="round" stroke-linejoin="round">{"".join(body)}</svg>'
    open(out, 'w').write(s + '\n'); print(out, len(s))

def school():
    cx, cy, r = 98, 122, 66
    b = [brush(arc(cx, cy, r, -18, 322), 2.2, .02, .3, .2)]
    for k in range(6):                       # the rose: six arcs through the centre
        a = 60 * k - 18
        px, py = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        b.append(brush(arc(px, py, r, a + 120, a + 240), 1.5, .2, .2, .15))
    P = (cx + r * math.cos(math.radians(-18)), cy + r * math.sin(math.radians(-18)))
    H = (112, 16)
    for (x, y), side in (((cx, cy), -1), (P, 1)):
        dx, dy = x - H[0], y - H[1]; d = math.hypot(dx, dy); nx, ny = -dy / d, dx / d
        top, low = 4.4, 2.0
        for s in (-1, 1):
            b.append(brush([(H[0] + nx * top * s + dx * .07, H[1] + ny * top * s + dy * .07), (H[0] + dx * .5 + nx * 3.6 * s, H[1] + dy * .5 + ny * 3.6 * s), (H[0] + dx * .84 + nx * low * s, H[1] + dy * .84 + ny * low * s)], 1.9, .1, .1, .1))
        b.append(brush([(H[0] + dx * .84, H[1] + dy * .84), (x, y)], 2.4, .01, .5, 0))
        b.append(brush([(H[0] + dx * .5 + nx * 3.6, H[1] + dy * .5 + ny * 3.6), (H[0] + dx * .5 - nx * 3.6, H[1] + dy * .5 - ny * 3.6)], 1.5, .1, .1, 0))
    b.append(brush(arc(H[0], H[1], 7, 0, 360), 2, .01, .01, .1))
    b.append(brush([(112, 9), (111.5, 1)], 3.4, .1, .1, 0))
    save('school', 190, 196, b)

def library():
    b = []
    # the open book
    for s in (-1, 1):
        X = lambda v: 100 + s * v
        b.append(brush([(X(0), 158), (X(18), 147), (X(44), 145), (X(70), 150), (X(90), 146)], 2.4, .1, .15, .1))
        b.append(brush([(X(90), 146), (X(91), 164), (X(91), 180)], 2, .1, .1, .1))
        b.append(brush([(X(0), 192), (X(18), 181), (X(44), 179), (X(70), 184), (X(91), 180)], 2.4, .1, .1, .1))
        b.append(brush([(X(2), 197), (X(20), 187), (X(46), 185), (X(72), 190), (X(95), 185)], 1.4, .1, .3, .1))
        for k in (0, 1):                     # lines of print, fading to the edge
            b.append(brush([(X(12), 163 + 9 * k), (X(30), 156.5 + 9 * k), (X(52), 156.5 + 9 * k), (X(74 - 12 * k), 160 + 9 * k)], 1.1, .1, .6, .2))
    b.append(brush([(100, 158), (100, 192)], 2, .1, .1, .1))
    # the sea its pages become
    for y, x0, x1, w in ((136, 26, 176, 1.9), (127, 40, 74, 1.3), (128, 142, 170, 1.3)):
        pts, x, k = [], x0, 0
        while x <= x1: pts.append((x, y + (2.8 if k % 2 else -2.2))); x += 9; k += 1
        b.append(brush(pts, w, .3, .4, .1))
    # the ship
    b.append(brush([(72, 113), (82, 129), (100, 132), (122, 130), (139, 109)], 2.6, .2, .2, .1))
    b.append(brush([(72, 113), (92, 117), (116, 117), (139, 109)], 1.9, .1, .1, .1))
    b.append(brush([(104, 117), (104, 34)], 2.2, .05, .3, .1))
    b.append(brush([(107, 42), (127, 62), (131, 90), (124, 108)], 2, .1, .1, .1)); b.append(brush([(107, 106), (116, 109), (124, 108)], 1.6, .1, .1, .1))
    b.append(brush([(100, 48), (89, 66), (80, 88), (76, 104)], 2, .1, .1, .1)); b.append(brush([(76, 104), (88, 107), (100, 105)], 1.6, .1, .1, .1))
    b.append(brush([(109, 60), (118, 76), (119, 96)], 1, .2, .6, .1)); b.append(brush([(96, 68), (90, 82), (88, 96)], 1, .2, .6, .1))
    b.append(brush([(104, 35), (112, 30), (120, 34), (128, 30)], 2, .05, .5, .1))
    # moon and two gulls
    b.append(brush(arc(160, 44, 15, 60, 300), 2.2, .3, .3, .1)); b.append(brush(arc(169, 44, 15.5, 122, 238), 1.6, .3, .3, .1))
    for x, y, s in ((42, 62, 1), (58, 44, .7)):
        b.append(brush([(x - 9 * s, y - 2 * s), (x - 4 * s, y - 5 * s), (x, y), (x + 5 * s, y - 6 * s), (x + 10 * s, y - 3 * s)], 1.7 * s + .3, .3, .3, 0))
    save('library', 200, 200, b)

def career():
    b = []
    b.append(brush([(96, 104), (122, 84), (140, 88), (170, 52), (184, 60), (214, 17), (238, 50), (250, 46), (282, 78), (320, 70)], 2.4, .2, .1, .3, smooth=False))
    for p in ([(214, 17), (211, 34), (217, 44), (212, 60)], [(214, 17), (222, 36), (220, 46)], [(170, 52), (168, 66), (173, 74)], [(250, 46), (252, 60), (248, 70)]):
        b.append(brush(p, 1.2, .1, .6, .2))
    b.append(brush([(40, 124), (90, 106), (140, 104), (190, 92), (240, 98), (320, 88)], 1.8, .4, .2, .3))
    b.append(brush([(120, 140), (180, 120), (240, 122), (320, 108)], 1.6, .4, .1, .3))
    # the path: two edges closing in as it climbs
    L = [(196, 140), (222, 126), (252, 118), (246, 108), (214, 101), (204, 92), (222, 82), (229, 70), (217, 56), (216, 38), (214, 20)]
    Rr = [(224, 140), (244, 128), (268, 117), (256, 104), (224, 98), (213, 92), (228, 83), (233, 69), (220, 55), (217.5, 38), (214.6, 20)]
    b.append(brush(L, 1.9, .05, .5, .1)); b.append(brush(Rr, 1.9, .05, .5, .1))
    # flag on the peak, and the sun behind it
    b.append(brush([(214, 17), (214, 3)], 1.8, .1, .1, 0)); b.append(brush([(214, 3), (225, 6.5), (214, 10)], 1.8, .1, .1, 0, smooth=False))
    b.append(brush(arc(276, 40, 13, 0, 360), 1.8, .01, .01, .2))
    save('career', 320, 140, b)

def works():
    b, X = [], 210                           # the pyramid from its south-west corner, one line for every few layers
    for i in range(1, 15):
        t = i / 14; l, m, r = (X - 104 * t, 10 + 98 * t), (X - 14 * t, 10 + 124 * t), (X + 92 * t, 10 + 96 * t)
        b.append(brush([l, m], 1.2, .1, .3, .1)); b.append(brush([m, r], 1.2, .1, .3, .1))
    for x, y in ((X - 104, 108), (X - 14, 134), (X + 92, 106)): b.append(brush([(X, 10), (x, y)], 2, .05, .2, .05))
    b.append(brush(arc(292, 34, 13, 0, 360), 1.8, .01, .01, .2))
    save('works', 320, 140, b)

school(); library(); career(); works()
