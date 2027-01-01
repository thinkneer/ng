"""Drawings for Class 11 English Core, poem-02 The Laburnum Top (CLAUDE.md §4c).
python3 scripts/art/laburnum-top.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the goldfinch and the life she brings (her body, her path, her sounds)."""
import importlib, math, os, random, sys
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg = H.GOLD, H.LINE, H.svg
INK = '#33312c'


def text(x, y, s, size=12, a='middle', w=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{w}>{s}</text>'


def tf(x, y, k=1, flip=1, rot=0):
    c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(x + k * flip * (a * c - b * n), y + k * (a * n + b * c)) for a, b in pts]


def blob(pts, n=6):
    return rel(H.loop(pts, n))


BODY = [(41, -33), (37, -42), (28, -47), (18, -43), (6, -30), (-12, -12), (-27, 4), (-26, 14), (-8, 20), (12, 15), (27, 2), (35, -12), (39, -24)]
TAIL = [(-22, 1), (-58, 33), (-64, 42), (-55, 38), (-52, 46), (-20, 16)]
WING = [(17, -19), (8, -23), (-8, -12), (-26, 4), (-46, 24), (-30, 16), (-8, 10), (8, 3), (17, -8)]
BAR = [(-1, -17), (-12, -8), (-19, 13.5), (-7, 9.5)]
BILL = [(39, -35), (54, -27), (40, -25)]


def bird(x, y, k, flip=1, rot=0, legs=False):
    """small goldfinch: gold body, dark wing and head bars"""
    t = tf(x, y, k, flip, rot)
    s = f'<path d="{rel(t(TAIL))}"/><path d="{blob(t(BODY), 4)}" fill="{GOLD}"/><path d="{blob(t(BODY), 4)}" {LINE} stroke-width="{f(max(.7, 1.6*k))}"/>'
    s += f'<path d="{blob(t(WING), 4)}"/><path d="{rel(t(BAR))}" fill="{GOLD}"/>'
    s += f'<path d="{blob(t([(36, -43), (27, -48), (17, -43), (15, -32), (22, -22), (24, -33), (28, -40)]), 4)}"/><path d="{rel(t(BILL))}"/>'
    if legs:
        for a in (4, 12): s += brush(t([(a, 15), (a + 2, 27)]), w=3.2 * k, wob=0, start=.02, end=.02)
    return s


def flying(x, y, k, flip=1, rot=0):
    t = tf(x, y, k, flip, rot)
    b = [(40, -2), (32, -10), (20, -11), (0, -8), (-26, 0), (-6, 8), (18, 9), (34, 5)]
    s = f'<path d="{rel(t([(-20, -3), (-52, -7), (-46, 1), (-52, 8), (-20, 4)]))}"/><path d="{blob(t(b), 4)}" fill="{GOLD}"/><path d="{blob(t(b), 4)}" {LINE} stroke-width="{f(max(.7, 1.6*k))}"/>'
    for w in ([(16, -8), (10, -30), (-12, -56), (-22, -60), (-24, -40), (-14, -18), (-4, -7)], [(20, -8), (30, -28), (30, -52), (22, -58), (10, -40), (4, -20), (4, -8)]):
        s += f'<path d="{blob(t(w), 4)}"/>'
    s += f'<path d="{rel(t([(13, -23), (-20, -42), (-19, -32), (8, -14)]))}" fill="{GOLD}"/>'
    return s + f'<path d="{rel(t([(39, -4), (51, 1), (39, 3)]))}"/><path d="{blob(t([(34, -9), (26, -12), (20, -8), (22, 4), (26, 2), (28, -5)]), 4)}"/>'


# ---------- the tree: arching branches, leaflets in threes ----------
def leaf3(r, x, y, L, a):
    s = ''
    for d in (-48, 0, 48):
        u = math.radians(a + d + r.uniform(-9, 9)); l = L * r.uniform(.85, 1.1)
        dx, dy = l * math.cos(u), l * math.sin(u); nx, ny = -dy * .3, dx * .3
        s += f'M{f(x)} {f(y)}q{f(dx/2+nx)} {f(dy/2+ny)} {f(dx)} {f(dy)}q{f(-dx/2-nx)} {f(-dy/2-ny)} {f(-dx)} {f(-dy)}'
    return s


BR = [[(0, -62), (-16, -92), (-46, -104), (-70, -84), (-78, -58)], [(0, -66), (-10, -110), (-32, -134), (-56, -130), (-70, -112)],
      [(1, -70), (2, -116), (14, -146), (30, -152), (44, -140)], [(2, -64), (20, -98), (52, -112), (78, -94), (88, -66)], [(1, -68), (12, -112), (42, -138), (66, -126), (82, -108)], [(0, -72), (-4, -120), (-16, -148), (-26, -150)]]


def tree(x, y, k=1, n=86, L=11, seed=3, o=.55, shake=False):
    r = random.Random(seed); t = tf(x, y, k); s = ''
    s += brush(t([(-5, 2), (-2, -20), (-3, -44), (0, -72)]), w=9 * k, start=.01, end=.5, wob=.2)
    d = ''
    for b in BR:
        s += brush(t(b), w=2.6 * k, start=.01, end=.75, wob=.2, n=3)
        c = catmull(b, 6)
        for i in range(5, len(c), 1):
            (px, py) = c[i]
            if r.random() < .8:
                q = t([(px + r.uniform(-5, 5), py + r.uniform(-4, 6))])[0]; d += leaf3(r, *q, L * k, r.uniform(50, 130))
    for _ in range(n):                                       # the thickness: a dense middle
        a = r.uniform(0, 6.283); m = math.sqrt(r.random())
        q = t([(3 + 74 * m * math.cos(a), -108 + 38 * m * math.sin(a) + 20 * (m * math.cos(a)) ** 2)])[0]; d += leaf3(r, *q, L * k, r.uniform(30, 150))
    s += f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
    if shake:
        for a in range(-160, -15, 24):
            u = math.radians(a); c, n_ = math.cos(u), math.sin(u)
            for m in (1.0, 1.09):
                p = [(2 + (100 * m) * math.cos(u + e), -92 + 76 * m * math.sin(u + e)) for e in (-.09, 0, .09)]
                s += brush(t(p), w=1.3 * k + .5, wob=0, start=.3, end=.3)
    return s


def states():
    g = 166; out = []
    for i in range(3):
        cx = 58 + i * 112
        s = (f'<path d="M{cx-56} 20V{g}" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>' if i else '') + tree(cx, g, .54, 40, 21, 3, .5, i == 1)
        if i == 1: s += bird(cx - 2, 108, .34, 1, 0)
        if i == 2: s += flying(cx + 32, 36, .38, 1, -32)
        s += text(cx, 190, ('1 · before', '2 · she is in', '3 · after')[i], 12.5) + text(cx, 207, ('silent, still', 'it all trembles', 'empty again')[i], 12)
        out.append(s)
    return svg(340, 216, 'The same tree three times. One: silent and still. Two: a gold bird is in the leaves and lines of shaking surround the tree. Three: the bird flies off and the tree is still again',
               f'<path d="M6 {g+1}H334" {LINE} stroke-width="1"/>' + ''.join(f'<g data-step="{i+1}">{s}</g>' for i, s in enumerate(out)))


def num(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="9" fill="{GOLD}"/><g color="{INK}">' + text(x, y + 4.3, n, 12.5, w=' fill="currentColor"') + '</g>'


def route():
    s = f'<path d="M30 262H320" {LINE} stroke-width="1"/>' + tree(168, 262, 1.18, 130, 15, 3, .42)
    P = [(6, 84), (34, 108), (60, 146)], [(72, 148), (110, 118), (156, 126)], [(176, 128), (220, 116), (262, 148)], [(276, 142), (306, 104), (336, 44)]
    for p in P:
        d = 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in catmull(p, 8))
        s += f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-dasharray="7 5"/>'
    for (a, b), (c, e) in ((P[0][1], P[0][2]), (P[3][1], P[3][2])):
        u = math.atan2(e - b, c - a); s += f'<path d="M{f(c)} {f(e)}' + ''.join(f'L{f(c-10*math.cos(u+v))} {f(e-10*math.sin(u+v))}' for v in (.5, -.5)) + f'Z" fill="{GOLD}"/>'
    s += f'<path d="{blob([(150, 138), (186, 138), (180, 152), (168, 156), (156, 152)], 5)}"/>'
    for a in (157, 168, 179): s += f'<path d="M{a-5} 139l2 -13 3 7 4 -7 1 13z" fill="{GOLD}"/><path d="M{a-5} 139l2 -13 3 7 4 -7 1 13z" {LINE} stroke-width=".9"/>'
    s += bird(276, 152, .3, 1, 0) + f'<path d="M168 122V66M282 154L308 176M56 150L40 168" {LINE} stroke-width="1" stroke-dasharray="2 3"/>'
    return svg(344, 276, 'A laburnum tree with a gold dashed path: the bird comes from the left to a branch end, goes into the thick leaves where three open beaks wait in a nest, comes out to a branch end on the right and flies away to the top right', s).replace('0 0 344 276', '0 24 344 244')


# ---------- the goldfinch, large, on a light card ----------
def goldfinch():
    t = tf(186, 120, 1.72)
    s = f'<rect x="2" y="2" width="340" height="226" rx="10" fill="#fbf8ef"/><g color="{INK}">'
    s += brush([(40, 186), (120, 172), (200, 168), (300, 176)], w=6, start=.1, end=.4, wob=.4) + brush([(96, 176), (70, 196), (62, 212)], w=3, start=.05, end=.5)
    r = random.Random(4); d = ''.join(leaf3(r, a, b, 20, c) for a, b, c in ((62, 210, 100), (300, 177, 40), (268, 174, 80), (44, 187, 150)))
    s += f'<path d="{d}" class="uf" fill="currentColor" fill-opacity=".45"/>'
    s += f'<path d="{rel(t(TAIL))}"/>'
    bd = blob(t(BODY), 8)
    s += f'<path d="{bd}" fill="#fff"/><path d="{blob(t([(18, -24), (6, -30), (-12, -12), (-27, 4), (-20, 8), (0, 6), (14, -2), (24, 0), (33, -12), (30, -18)]), 8)}" fill="#b98f5e" fill-opacity=".55"/>'
    s += f'<path d="{blob(t([(41, -33), (37, -42), (32, -43), (29, -34), (30, -25), (35, -19), (39, -24)]), 8)}" fill="#b3332b"/>'            # red face
    s += f'<path d="{blob(t([(35, -44.5), (28, -47.5), (18, -43), (13, -36), (14, -26), (20, -20), (21, -29), (22, -36), (27, -41)]), 8)}"/>'     # black crown and collar
    s += f'<path d="{bd}" {LINE} stroke-width="1.5"/>'
    s += f'<path d="{blob(t(WING), 8)}"/><path d="{rel(t(BAR))}" fill="{GOLD}"/>'
    for a, b in ((-28, 9), (-34, 14), (-40, 19)): 
        p = t([(a, b)])[0]; s += f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.3" fill="#fff"/>'
    for q in ([(6, -18), (10, -10), (6, -2)], [(12, -18), (15, -11), (12, -4)]): s += f'<path d="M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in catmull(t(q), 5)) + '" fill="none" stroke="#fbf8ef" stroke-width="1"/>'
    s += f'<path d="{rel(t(BILL))}" fill="#e9dcc3"/><path d="{rel(t(BILL))}" {LINE} stroke-width="1.3"/>'
    e = t([(31, -34)])[0]; s += f'<circle cx="{f(e[0])}" cy="{f(e[1])}" r="3.6"/><circle cx="{f(e[0]+1.2)}" cy="{f(e[1]-1.2)}" r="1.1" fill="#fff"/>'
    for a in ([(2, 17), (4, 24), (3, 29)], [(12, 15), (15, 22), (14, 28)]): s += brush(t(a), w=3, wob=0, start=.02, end=.02)
    for a in (3, 14): s += brush(t([(a - 5, 30), (a, 27.5), (a + 7, 30)]), w=2.4, wob=0)
    for p in ([(20, 4), (17, 10)], [(12, 8), (8, 14)], [(26, -4), (24, 2)], [(0, 13), (-5, 17)]): s += brush(t(p), w=1.2, wob=0)
    s += f'<path d="M246 56L292 36M232 76L284 116M222 42L188 28M168 116L114 96M276 67L306 72" {LINE} stroke-width="1" stroke-dasharray="2 3"/>'
    return svg(344, 230, 'A goldfinch on a twig seen from the side: red face, white cheek, black crown and collar, black wing with one broad gold bar', s + '</g>')


# ---------- the words counted, line by line ----------
#         sound, movement words in each of the fifteen lines (counted from the printed poem)
COUNT = [(0, 0), (0, 0), (0, 0), (1, 2), (0, 0), (0, 0), (0, 2), (2, 1), (0, 2), (0, 0), (0, 2), (0, 0), (2, 0), (0, 1), (0, 1)]


def count():
    s = ''; y0 = 128; x = lambda i: 30 + i * 20.4
    for i, (a, b) in enumerate(COUNT):
        y = y0
        for j in range(b): y -= 24; s += f'<rect x="{f(x(i))}" y="{y}" width="15" height="21" rx="2" class="uf" fill="currentColor" fill-opacity=".6"/>'
        for j in range(a): y -= 24; s += f'<rect x="{f(x(i))}" y="{y}" width="15" height="21" rx="2" fill="{GOLD}"/>'
        s += text(x(i) + 7.5, 145, i + 1, 11.5)
    s += f'<path d="M24 {y0}H338" {LINE} stroke-width="1.2"/>'
    for a, b, t in ((0, 2, 'still'), (3, 11, 'she is here'), (12, 14, 'she goes')):
        s += f'<path d="M{f(x(a))} 153v5H{f(x(b)+15)}v-5" {LINE} stroke-width="1"/>' + text((x(a) + x(b) + 15) / 2, 173, t, 12.5)
    s += f'<rect x="30" y="14" width="13" height="13" rx="2" fill="{GOLD}"/>' + text(49, 25, 'sound word', 12, 'start') + f'<rect x="128" y="14" width="13" height="13" rx="2" class="uf" fill="currentColor" fill-opacity=".6"/>' + text(147, 25, 'movement word', 12, 'start')
    return svg(344, 184, 'Fifteen lines along the bottom. Lines one to three have no blocks. Blocks for sound and movement words pile up from line four to line thirteen, and shrink to one each in the last two lines', s)


# ---------- the engine ----------
def beak(x, y, k):
    return f'<path d="M{f(x-7*k)} {f(y)}L{f(x-6*k)} {f(y-20*k)}L{f(x)} {f(y-9*k)}L{f(x+6*k)} {f(y-20*k)}L{f(x+7*k)} {f(y)}Z" fill="{GOLD}"/><path d="M{f(x-7*k)} {f(y)}L{f(x-6*k)} {f(y-20*k)}L{f(x)} {f(y-9*k)}L{f(x+6*k)} {f(y-20*k)}L{f(x+7*k)} {f(y)}Z" {LINE} stroke-width="1.2"/>'


def engine():
    s = f'<path d="M172 14V176" {LINE} stroke-width=".8" stroke-dasharray="2 4"/>'
    s += f'<path d="M28 60H112V132H28Z" class="uf" fill="currentColor" fill-opacity=".22"/><path d="M28 60H112V132H28ZM44 60V34H60V60" {LINE} stroke-width="1.5"/>'
    for i in range(3): s += f'<circle cx="{54+i*9}" cy="{26-i*7}" r="{4+i*1.6}" {LINE} stroke-width="1"/>'
    s += f'<path d="M84 126V100Q84 84 98 84Q112 84 112 100V126Z" {LINE} stroke-width="1.4"/><path d="M89 125q-3 -12 4 -20q1 6 4 7q0 -10 6 -15q-1 9 3 14q3 7 0 14z" fill="{GOLD}"/>'
    for a in (44, 74): s += f'<circle cx="{a}" cy="141" r="10" {LINE} stroke-width="1.6"/><path d="M{a-10} 141H{a+10}M{a} 131V151" {LINE} stroke-width="1"/>'
    s += brush([(160, 104), (140, 112), (122, 116)], w=3, wob=0, start=.02, end=.02) + f'<path d="M126 108l-14 3 2 11 13 -2z"/>'
    for a, b in ((115, 108), (120, 105), (123, 110)): s += f'<circle cx="{a}" cy="{b}" r="2.6"/>'
    s += f'<path d="M16 152H164" {LINE} stroke-width="1.2"/>'
    s += f'<path d="{blob([(196, 118), (270, 118), (262, 142), (234, 152), (204, 142)], 6)}" class="uf" fill="currentColor" fill-opacity=".35"/>'
    r = random.Random(2)
    for i in range(10): a = 200 + i * 6.6; s += brush([(a, 121 + r.uniform(0, 5)), (a + 14, 133 + r.uniform(-4, 5)), (a + 24 - i * 2, 138 + r.uniform(-4, 6))], w=1.5)
    s += brush([(194, 118), (232, 122), (272, 117)], w=3)
    for a in (212, 233, 254): s += beak(a, 119, 1)
    s += bird(286, 84, .66, -1, 6) + brush([(186, 158), (240, 152), (326, 150)], w=5, start=.1, end=.3)
    return svg(344, 192, 'Left: a steam engine; a shovel throws coal into its fire. Right: a gold goldfinch leans over a nest in which three beaks are wide open', s + text(88, 180, 'stoke: shovel in coal', 12.5) + text(256, 180, 'stoke: fill the beaks', 12.5))


# ---------- three yellows ----------
def yellows():
    s = f'<circle cx="44" cy="40" r="15" fill="{GOLD}"/>'
    for a in range(0, 360, 45): u = math.radians(a); s += f'<path d="M{f(44+20*math.cos(u))} {f(40+20*math.sin(u))}L{f(44+27*math.cos(u))} {f(40+27*math.sin(u))}" stroke="{GOLD}" stroke-width="2.6"/>'
    r = random.Random(9)
    s += f'<path d="{leaf3(r, 120, 24, 32, 90)}" fill="{GOLD}" fill-opacity=".75"/><path d="M120 24V10" {LINE} stroke-width="1.5"/>'
    s += bird(196, 44, .62)
    for a, p, q in ((44, 'the light', 'line 2'), (120, 'a few leaves', 'line 3'), (196, 'the bird', 'line 4 on')): s += text(a, 90, p, 12.5) + text(a, 106, q, 12)
    return svg(240, 116, 'Three yellow things: the sun, a three-part leaf and the goldfinch', s)


def lizard():
    s = f'<path d="M8 84H120" {LINE} stroke-width="1"/>'
    s += brush([(14, 60), (30, 74), (52, 70), (74, 66), (92, 62)], w=10, start=.75, end=.25, wob=0, n=8) + f'<path d="{blob([(86, 57), (98, 50), (112, 56), (113, 60), (100, 66), (88, 67)], 5)}"/><circle cx="102" cy="55" r="1.8" fill="{GOLD}"/>'
    for p in ([(82, 66), (88, 76), (96, 82)], [(56, 72), (50, 79), (58, 84)], [(78, 62), (70, 54), (76, 48)], [(54, 68), (44, 60), (36, 60)]): s += brush(p, w=3.4, wob=0, start=.05, end=.4)
    s += bird(184, 54, .7, 1, 0, True) + f'<path d="M140 73H232" {LINE} stroke-width="1"/>'
    return svg(240, 130, 'A lizard on the left and a goldfinch on the right, both poised to move', s + text(120, 106, 'sleek · alert · abrupt', 14) + text(120, 123, 'smooth, watchful, sudden', 12))


def mask():
    s = f'<rect x="14" y="8" width="212" height="82" rx="8" fill="#fbf8ef"/><g color="{INK}">'
    for i, (a, l) in enumerate((('#b3332b', 'red'), ('#fff', 'white'), (INK, 'black'))):
        s += f'<path d="M{122+i*34} 20h34v46h-34z" fill="{a}"/><path d="M{122+i*34} 20h34v46h-34z" {LINE} stroke-width="1"/>' + text(139 + i * 34, 81, l, 12, w=' fill="currentColor"')
    t = tf(4, 116, 1.9); hd = [(41, -33), (37, -42), (28, -47), (18, -43), (13, -34), (15, -24), (26, -18), (36, -20)]
    s += f'<path d="{blob(t(hd), 8)}" fill="#fff"/><path d="{blob(t([(41, -33), (37, -42), (32, -43), (29, -34), (30, -25), (35, -20), (39, -24)]), 8)}" fill="#b3332b"/>'
    s += f'<path d="{blob(t([(35, -44.5), (28, -47.5), (18, -43), (13, -34), (15, -25), (20, -21), (21, -29), (22, -36), (27, -41)]), 8)}"/><path d="{blob(t(hd), 8)}" {LINE} stroke-width="1.4"/><path d="{rel(t(BILL))}" fill="#e9dcc3"/><path d="{rel(t(BILL))}" {LINE} stroke-width="1.2"/>'
    e = t([(31, -34)])[0]; s += f'<circle cx="{f(e[0])}" cy="{f(e[1])}" r="3.4"/></g>'
    return svg(240, 124, 'The head of a goldfinch beside its three face bars: red, white and black', s + text(120, 113, 'her face is her name-plate', 13))


def frame():
    s = ''
    for i, (a, b) in enumerate((('silent', 'lines 1–3'), ('ALIVE', 'lines 4–14'), ('empty', 'line 15'))):
        x = 42 + i * 78; h = (24, 62, 24)[i]
        s += f'<rect x="{x-32}" y="{84-h}" width="64" height="{h}" rx="5" ' + (f'fill="{GOLD}"/>' if i == 1 else 'class="uf" fill="currentColor" fill-opacity=".22"/>')
        s += (f'<g color="{INK}">' + text(x, 58, a, 15, w=' fill="currentColor"') + '</g>' if i == 1 else text(x, 77, a, 14)) + text(x, 102, b, 12)
    return svg(240, 112, 'Three blocks: a low one, silent; a tall gold one, alive; a low one, empty', s)


def verbs():
    s = ''
    for i, (a, b) in enumerate((('Comes', 'to the branch end'), ('Enters', 'the thick leaves'), ('Stokes', 'the hungry family'), ('Flirts', 'out to a branch end'), ('Launches', 'into the open sky'))):
        y = 24 + i * 24
        s += f'<rect x="12" y="{y-16}" width="22" height="20" rx="5" fill="{GOLD}"/><g color="{INK}">' + text(23, y, a[0], 14.5, w=' fill="currentColor"') + '</g>' + text(42, y, a, 13.5, 'start') + text(112, y, b, 12, 'start')
    return svg(240, 132, 'Five verbs in order: comes, enters, stokes, flirts, launches', s)


def mosaic():
    s = ''
    for i, (a, b, c) in enumerate((('M', 'Metaphor', 'the engine'), ('O', 'Onomatopoeia', 'chirrup'), ('S', 'Simile', 'as a lizard'), ('A', 'Alliteration', 'trembles, thrills'), ('I', 'Imagery', 'yellow light'), ('C', 'Contrast', 'silent ↔ alive'))):
        y = 22 + i * 21
        s += f'<rect x="8" y="{y-15}" width="21" height="18" rx="4" class="uf" fill="currentColor" fill-opacity=".25"/>' + text(18.5, y - 1, a, 13.5) + text(36, y - 1, b, 12.5, 'start') + text(134, y - 1, c, 12, 'start')
    return svg(240, 136, 'Six devices, M O S A I C, each with an example', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(states=states(), route=route(), goldfinch=goldfinch(), count=count(), engine=engine(), yellows=yellows(), lizard=lizard(), mask=mask(), frame=frame(), verbs=verbs(), mosaic=mosaic()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
