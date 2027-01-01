"""Drawings for Class 11 English Core, hornbill-02 We're Not Afraid to Die (CLAUDE.md §4c).
python3 scripts/art/not-afraid.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: whatever keeps them alive (lifeline, canvas, ropes, the children's words, the island)."""
import importlib, math, os, random, sys
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg = H.GOLD, H.LINE, H.svg


def text(x, y, s, size=12, a='middle', o=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{o}>{s}</text>'


def tint(d, o=.25): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def ln(d, w=1.1, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def gold(d, w=2.4, extra=''): return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def dot(x, y, r, g=False): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}"' + (f' fill="{GOLD}"' if g else '') + '/>'


def place(x, y, k, tilt=0):
    c, n = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return lambda pts: [(x + k * (a * c - b * n), y + k * (a * n + b * c)) for a, b in pts]


# the schooner, bow to the right, waterline at y = 0; 100 units long, main mast 65 high (23 m and 15 m)
HULL = [(-50, -9), (-44, 3), (-30, 9), (10, 10), (34, 5), (50, -12), (36, -9), (10, -7), (-25, -7), (-50, -9)]


def schooner(x, y, k, tilt=0, sails=1, w=1.2):
    t = place(x, y, k, tilt); s = ''
    h = rel(catmull(t(HULL), 4))
    s += tint(h, .45) + ln(h, w)
    for p in ([(-12, -7), (-12, -65)], [(18, -8), (18, -56)]): s += brush(t(p), w=2.1 * k + .6, wob=0, start=.02, end=.2)
    s += ln(rel(t([(50, -12), (64, -16)]), False), w) + ln(rel(t([(64, -16), (18, -55), (-12, -64), (-48, -9)]), False), .7)
    s += brush(t([(-12, -13), (-44, -14)]), w=1.6 * k + .4, wob=0, start=.02, end=.1)
    s += ln(rel(t([(-34, -7), (-34, -12), (-20, -12), (-20, -7)]), False), .9)
    if sails:
        j = rel(t([(58, -16), (30, -43), (29, -17)])); s += tint(j, .18) + ln(j, w)
    return s


def sea(x0, x1, y, n, seed=1, w=1, step=13):
    r = random.Random(seed); s = ''
    for i in range(n):
        yy = y + i * step; x = x0 + r.uniform(0, 16)
        while x < x1 - 14:
            L = r.uniform(26, 60); e = min(x1, x + L)
            s += brush([(x, yy), (x + (e - x) * .3, yy - 2.2), (x + (e - x) * .65, yy + 1.2), (e, yy - .6)], w=w, wob=.2, n=3)
            x = e + r.uniform(12, 32)
    return s


# ---------- the wave, heights to scale: 1 m = 5.2 units, still water at y = 212 ----------
def wave():
    m, base = 5.2, 212
    face = [(0, base - 128), (22, base - 148), (50, base - 156), (74, base - 153), (90, base - 141), (84, base - 134), (70, base - 134), (64, base - 112), (68, base - 82), (82, base - 52), (110, base - 28), (150, base - 14), (200, base - 10), (236, base - 26), (268, base - 62), (292, base - 78), (314, base - 66), (344, base - 30)]
    c = catmull(face, 7)
    s = tint(rel(c + [(344, 232), (0, 232)]), .2) + brush(face, w=2.6, start=.05, end=.1, wob=0, n=7)
    for d in range(1, 9):       # water drawn up the face
        o = d * 9
        q = [(x - o * (1 - i / 11) * .95, yy + o * .55) for i, (x, yy) in enumerate(face[6:13])]
        q = [(x, yy) for x, yy in q if x > 2 and yy < 226]
        if len(q) > 2: s += brush(q, w=.95, start=.3, end=.5, wob=.3)
    r = random.Random(4)
    for i in range(16): s += dot(88 + r.uniform(-6, 30), base - 150 + r.uniform(-8, 42), r.uniform(.7, 1.7))
    for a in range(5): s += brush([(54 + a * 7, base - 154), (70 + a * 5, base - 148 + a), (80 + a * 2, base - 140 + a)], w=1.1, wob=.2)
    for a in range(1, 4): s += brush([(246 + a * 8, base - 38 - a * 7), (276 + a * 4, base - 60 + a * 9), (316 - a * 3, base - 44 + a * 10)], w=.9, wob=.3)
    k = 23 * m / 100
    s += schooner(168, 190, k, 6, 0)
    t = place(168, 190, k, 6); a, b = t([(-38, -14)])[0]
    s += dot(a, b - 9, 3.6) + brush([(a, b - 5), (a - 1, b + 5)], w=4, wob=0)
    p = catmull([(a + 1, b), (a + 12, b + 7), (a + 24, b + 8)], 5); s += gold(rel(p, False), 2.6)
    for h, l in ((30, 'about 30 m'), (15, '15 m'), (0, 'trough')):
        y = base - h * m
        s += ln(f'M{104 if h==30 else 8} {f(y)}H336', .7, ' stroke-dasharray="2 4" stroke-opacity=".6"')
        s += text(336, y - 5, l, 12, 'end')
    return svg(344, 232, 'Side view: a breaking wave about thirty metres high stands behind the stern of a schooner twenty-three metres long; the other waves are fifteen metres, level with the main mast', s)


# ---------- the southern Indian Ocean ----------
def chart():
    X = lambda lo: (lo - 9) * 2.8 + 6
    Y = lambda la: (-la - 17) * 3.3 + 8
    q = lambda p: [(X(a), Y(b)) for a, b in p]
    af = q([(11.8, -17), (14.4, -22.6), (15, -27), (17, -30), (18.3, -32.8), (18.4, -34.3), (20, -34.8), (22.5, -34.1), (25.7, -34), (28.3, -32.8), (30.8, -30.5), (32.5, -28.2), (32.8, -26), (35.4, -24), (34.8, -20), (37, -17)])
    md = q([(44.2, -17), (44.4, -20), (43.4, -22.3), (44.5, -25), (46.8, -25.1), (48.2, -21), (49.6, -17)])
    au = q([(122, -17.5), (119, -20), (114, -22), (113.6, -26), (115, -30), (115.8, -32), (115, -34.2), (118, -35), (123, -34), (126, -32.5), (126, -17)])
    s = ''
    for p in (af, md, au): s += tint(rel(p), .28) + ln(rel(p, False), 1.2)
    ct, ch, am = (X(18.4), Y(-34.6)), (X(57.5), Y(-39)), (X(77.55), Y(-37.83))
    way = catmull([ct, (X(30), Y(-38.5)), (X(45), Y(-39.6)), ch, (X(68), Y(-38)), (X(74), Y(-36.4)), am], 6)
    s += ln(rel(way, False), 1.5, ' stroke-dasharray="5 4"')
    rest = catmull([am, (X(95), Y(-39.5)), (X(112), Y(-36))], 6); s += ln(rel(rest, False), 1, ' stroke-dasharray="1.5 4"')
    s += dot(*ct, 3.5) + dot(*ch, 3.5) + dot(*am, 5, True) + f'<circle cx="{f(am[0])}" cy="{f(am[1])}" r="5" {LINE} stroke-width="1"/>'
    s += text(X(24), Y(-26), 'Africa') + text(337, Y(-27), 'Australia', 11.5, 'end') + text(5, ct[1] + 26, 'Cape Town', 12, 'start') + ln(f'M{f(ct[0])} {f(ct[1]+5)}V{f(ct[1]+14)}', .7)
    s += text(ch[0], ch[1] + 20, '25 Dec', 12) + text(am[0] + 3, am[1] - 24, 'Ile Amsterdam', 12) + text(am[0] + 3, am[1] - 11, '6 Jan', 12)
    s += text(X(68), Y(-25), 'Indian Ocean', 12, 'middle', ' font-style="italic"')
    return svg(340, 118, 'Map sketch: from Cape Town the route runs east across the southern Indian Ocean, past the Christmas position, to Ile Amsterdam, about half-way to Australia', s)


# ---------- two ways to meet the waves, seen from above ----------
def deck(x, y, k, ang, broken=False):
    t = place(x, y, k, ang)
    h = rel(catmull(t([(-34, -9), (-36, 0), (-34, 9), (-8, 12), (18, 9), (38, 0), (18, -9), (-8, -12), (-34, -9)]), 5))
    s = tint(h, .4) + ln(h, 1.3) + ln(rel(t([(-26, -5), (-26, 5), (-16, 5), (-16, -5)])), .9) + dot(*t([(-6, 0)])[0], 2) + dot(*t([(12, 0)])[0], 2)
    if broken:
        z = t([(-16, 10), (-11, 15), (-7, 10), (-2, 16), (2, 10), (7, 15), (11, 9)]); s += ln(rel(z, False), 1.5)
        s += gold(rel(t([(-17, 7), (12, 6)]), False), 3.4)
    return s, t


def rows(x0, x1, ys, seed):
    r = random.Random(seed); s = ''
    for y in ys: s += brush([(x0, y), (x0 + (x1 - x0) * .3, y - 4), (x0 + (x1 - x0) * .6, y + 3), (x1, y - 2)], w=1.7, wob=.3)
    return s


def heave():
    s = text(84, 16, '2 January: run', 13) + text(256, 16, '5 January: heave-to', 13) + ln('M166 24V236', .7, ' stroke-dasharray="2 5"')
    s += rows(14, 124, (38, 52), 1) + ln('M140 34V54M135 49l5 6 5 -6', 1.3) + rows(184, 300, (38, 52), 2) + ln('M318 34V54M313 49l5 6 5 -6', 1.3)
    a, t = deck(84, 158, 1.45, 90); s += a
    l, r_ = t([(-34, -8)])[0], t([(-34, 8)])[0]
    s += gold(rel(catmull([l, (l[0] + 7, 88), (84, 70), (r_[0] - 7, 88), r_], 6), False), 3.2)
    s += text(84, 236, 'stern to the waves', 12)
    b, t = deck(240, 148, 1.45, 0, True); s += b
    bow = t([(36, 0)])[0]
    s += gold(rel(catmull([bow, (312, 130), (316, 104)], 6), False), 3.2)
    for dx in (-7, 7): s += f'<rect x="{311+dx}" y="88" width="11" height="17" rx="3" class="uf" fill="currentColor" fill-opacity=".5"/><rect x="{311+dx}" y="88" width="11" height="17" rx="3" {LINE} stroke-width="1"/>'
    s += text(252, 220, 'sound port side', 12) + text(252, 236, 'to the waves', 12)
    return svg(340, 244, 'Seen from above. Left: the boat runs before the waves, stern towards them, a rope looped behind. Right: the boat lies across them with the undamaged port side towards the waves and a rope with two barrels holding her', s)


# ---------- the search ----------
def search():
    k = 190 / 387.3; x0, y0 = 14, 12
    s = tint(f'M{x0} {y0}h190v190h-190z', .1) + ln(f'M{x0} {y0}h190v190h-190z', 1.3) + sea(x0 + 4, x0 + 186, y0 + 16, 12, 6, .7, 15.5)
    cx, cy = 128, 122; r = 32.5 * k
    s += f'<circle cx="{cx}" cy="{cy}" r="{f(r)}" {LINE} stroke-width="1.2" stroke-dasharray="3 3"/>'
    isl = catmull([(cx - 5 * k, cy), (cx - 2 * k, cy - 3.6 * k), (cx + 3 * k, cy - 3 * k), (cx + 5 * k, cy + 1), (cx, cy + 3.5 * k), (cx - 5 * k, cy)], 4)
    s += f'<path d="{rel(isl)}" fill="{GOLD}" stroke="{GOLD}" stroke-width="1.6"/>'
    s += ln(f'M{f(cx+r)} {f(cy-9)}L222 92', .8, ' stroke-dasharray="1.5 3"') + ln(f'M{f(cx+3)} {cy+1}L222 146', .8, ' stroke-dasharray="1.5 3"')
    s += text(226, 34, '150,000', 15, 'start') + text(226, 50, 'square km of sea', 12, 'start')
    s += text(226, 90, '65 km, as the', 12, 'start') + text(226, 104, 'captain wrote', 12, 'start') + text(226, 146, '10 km, as the', 12, 'start') + text(226, 160, 'island really is', 12, 'start')
    s += text(x0 + 95, 218, 'about 387 km', 12)
    return svg(336, 226, 'A square of sea about 387 kilometres wide, full of waves, with a tiny gold island in it', s)


# ---------- the hope line ----------
HOPE = [(8, 0), (1, 0), (5, 0), (6.5, 0), (2, 0), (4, 1), (1, 0), (4, 1), (1, 0), (9.5, 1)]
DAYS = ['25', '2', '3', '4', '5', '5', '5', '6', '6', '6']


def hope():
    xs = [26 + i * 32.5 for i in range(10)]; Y = lambda h: 150 - h * 12.6
    P = [(x, Y(h)) for x, (h, g) in zip(xs, HOPE)]
    s = ln('M12 156H334', 1) + text(12, 14, 'hope', 12, 'start', ' font-style="italic"')
    for i, (p, (h, g)) in enumerate(zip(P, HOPE)):
        b = ''
        if i: b += ln(f'M{f(P[i-1][0])} {f(P[i-1][1])}L{f(p[0])} {f(p[1])}', 2)
        b += f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{7 if g else 5}"' + (f' fill="{GOLD}"/>' if g else ' class="uf" fill="currentColor"/>') + f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{7 if g else 5}" {LINE} stroke-width="1"/>'
        b += text(p[0], 172, DAYS[i], 12)
        s += f'<g data-step="{i+1}">{b}</g>'
    s += text(26, 187, 'Dec', 11) + text(205, 187, 'January', 11) + ln('M52 183H170M240 183H322', .7)
    return svg(346, 194, 'A line of hope that falls and rises ten times from 25 December to 6 January; three gold points are the moments when the children speak', s)


# ---------- a small yacht with its eight parts ----------
def yacht():
    s = ''
    main = rel(catmull([(160, 20), (128, 70), (100, 118), (92, 138)], 5) + [(158, 141)]); jib = rel(catmull([(170, 30), (206, 80), (248, 138)], 5) + [(174, 140)])
    s += tint(main, .16) + ln(main, 1.3) + tint(jib, .08) + ln(jib, 1.1)
    s += brush([(164, 160), (164, 12)], w=4.4, wob=0, start=.01, end=.05) + brush([(164, 145), (88, 143)], w=3.6, wob=0, start=.01, end=.05)
    hull = rel(catmull([(58, 160), (64, 176), (84, 186), (170, 190), (230, 182), (276, 154)], 6) + catmull([(276, 154), (220, 161), (150, 163), (58, 160)], 5))
    s += tint(hull, .42) + ln(hull, 1.5)
    cab = rel([(128, 163), (132, 150), (206, 150), (216, 161)]); s += tint(cab, .25) + ln(cab, 1.2)
    for x in (146, 190): s += f'<circle cx="{x}" cy="156" r="3" {LINE} stroke-width="1"/>'
    s += ln('M84 161V168H124V162', 1.1) + ln('M88 160l20 -7', 1.6)
    k = rel([(140, 190), (150, 212), (190, 212), (200, 187)]); s += tint(k, .3) + ln(k, 1.2)
    rd = rel([(60, 170), (54, 206), (70, 206), (78, 184)]); s += f'<path d="{rd}" fill="{GOLD}"/>' + ln(rd, 1.2)
    for d in ('M44 152L64 164', 'M70 120L92 142', 'M104 206V170', 'M36 196L60 192'): s += ln(d, .9, ' stroke-dasharray="1.5 3"')
    s += sea(282, 332, 178, 1, 5, 1.1) + text(170, 246, 'facing the bow: right = starboard, left = port', 12)
    return svg(340, 252, 'A small yacht seen from the side, bow to the right, with one mast, a mainsail on a boom, a cabin, a cockpit, a keel and a rudder in gold', s)


# ---------- the island ----------
def island():
    s = ''
    top = [(128, 128), (150, 108), (166, 92), (180, 84), (196, 58), (212, 44), (232, 38), (250, 48), (268, 54), (288, 74), (306, 92), (336, 110)]
    c = catmull(top, 6)
    s += tint(rel(c + [(336, 128)]), .34) + brush(top, w=2.4, wob=.3, start=.1, end=.3, n=6)
    r = random.Random(9)
    for i in range(44):
        j = r.randrange(6, len(c) - 4); x, y = c[j]; L = r.uniform(10, max(12, (124 - y) * .8)); dx = r.uniform(-9, 12)
        if y + L < 126: s += brush([(x, y + 3), (x + dx * .5, y + 3 + L * .5), (x + dx, y + 3 + L)], w=r.uniform(.8, 1.7), start=.1, end=.6, wob=.4)
    s += gold('M134 130H330', 3.2) + gold('M176 137H280', 1.6)
    s += sea(150, 336, 148, 4, 12, 1.1, 14) + sea(4, 130, 176, 2, 14, 1.3, 13)
    s += schooner(70, 156, .92, -4, 1)
    t = place(70, 156, .92, -4)
    for a, h in ((30, 9), (38, 8)):
        x, y = t([(a, -9)])[0]; s += dot(x, y - h - 2, 2.6) + brush([(x, y - h + 1), (x, y)], w=3.6, wob=0, start=.1, end=.02)
    for i in range(26): s += dot(r.uniform(8, 330), r.uniform(6, 120), r.uniform(.6, 1.2))
    return svg(340, 200, 'At dusk, in light snow, a small schooner with one scrap of sail and two children at the bow comes up to a bare volcanic island with a gold line of light along the water', s)


# ---------- cards ----------
def c_cupboards():
    h = [(40, 20), (46, 62), (78, 96), (120, 104), (162, 96), (194, 62), (200, 20)]
    s = tint(rel(catmull(h, 6)), .12) + brush(h[:4], w=3.4, wob=0, start=.03, end=.03) + ln('M40 30H200', 1)
    s += ln('M121 104l16 -7 2 6 16 -10 3 5 9 -14 7 0 3 -12 9 -8 0 -11 9 -9 -1 -12', 1.7)
    for x, w in ((146, 15), (164, 15)): s += f'<path d="M{x} 42h{w}v{36 if x<150 else 30}h-{w}z" fill="{GOLD}" fill-opacity=".55"/>' + ln(f'M{x} 42h{w}v{36 if x<150 else 30}h-{w}zM{x} 56h{w}', 1.2) + dot(x + w - 3.5, 50, 1.2)
    return svg(240, 128, 'Cross-section of a hull: one side sound, the other cracked and propped up by two gold cupboards', s + text(66, 122, 'port', 12) + text(172, 122, 'starboard', 12))


def face(x, y, r, m):
    s = tint(f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 -{2*r} 0z', .16) + f'<circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="1.6"/>' + dot(x - 6, y - 4, 2) + dot(x + 6, y - 4, 2.6) + ln(f'M{x-9} {y+5}q9 {10} 18 0', 1.6) + ln(f'M{x} {y-2}l4 5 -5 0', 1.2)
    if m: s += brush([(x - r - 2, y - r + 4), (x, y - r - 12), (x + r + 2, y - r + 4)], w=5, wob=0) + dot(x, y - r - 9, 3)
    else:
        for a in range(-60, 61, 20):
            u = math.radians(a - 90); s += brush([(x + r * math.cos(u), y + r * math.sin(u)), (x + (r + 9) * math.cos(u + .2), y + (r + 9) * math.sin(u + .2))], w=1.8, wob=0)
    return s


def c_card():
    s = tint('M62 14H190V118H62Z', .08) + ln('M62 14H190V118H62Z', 1.5) + ln('M62 14l-16 8V126l16 -8M46 126H174l16 -8', 1.2)
    s += face(98, 64, 18, True) + face(154, 64, 18, False)
    s += f'<path d="M126 104c-9 -7 -6 -14 0 -9c6 -5 9 2 0 9z" fill="{GOLD}"/>'
    return svg(240, 134, 'A folded home-made card with two funny faces, a captain and a lady, and a small gold heart', s)


def c_letters():
    s = ''
    for i, (a, b) in enumerate((('J', 'jib down'), ('R', 'rope behind'), ('L', 'lash twice'), ('D', 'raft drill'), ('L', 'lifelines'), ('O', 'oilskins on'))):
        x, y = 12 + (i // 3) * 114, 26 + (i % 3) * 30
        g = i == 4
        s += f'<rect x="{x}" y="{y-16}" width="22" height="22" rx="5" ' + (f'fill="{GOLD}" fill-opacity=".8"/>' if g else 'class="uf" fill="currentColor" fill-opacity=".22"/>') + text(x + 11, y, a, 15) + text(x + 28, y - 1, b, 13, 'start')
    return svg(240, 104, 'Six letters for the six steps taken before the wave', s)


def c_patch():
    s = ''
    for y in (22, 44, 66, 88): s += tint(f'M14 {y}H226v20H14z', .14) + ln(f'M14 {y}H226M14 {y+20}H226', 1)
    s += f'<path d="M92 40l9 7 10 -9 8 10 12 -6 6 12 9 3 -6 12 5 10 -14 3 -7 9 -12 -6 -12 4 -2 -12 -11 -5 8 -10z"/>'
    s += f'<path d="M78 30H160V98H78Z" fill="{GOLD}" fill-opacity=".45" stroke="{GOLD}" stroke-width="2"/>'
    for x, y in ((84, 36), (119, 36), (154, 36), (84, 92), (119, 92), (154, 92)): s += dot(x, y, 2.4)
    s += brush([(176, 78), (206, 48)], w=5, wob=0, start=.02, end=.02) + ln('M196 42l8 -8 14 14 -8 8z', 4)
    return svg(240, 124, 'A hole in the planks covered with gold canvas, and a hammer', s + text(120, 120, 'canvas and hatch covers', 12))


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(wave=wave(), chart=chart(), heave=heave(), search=search(), hope=hope(), yacht=yacht(), island=island(), cupboards=c_cupboards(), card=c_card(), letters=c_letters(), patch=c_patch()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
