"""Drawings for Class 11 English Core, snapshots-01 The Summer of the Beautiful White Horse (CLAUDE.md §4c).
python3 scripts/art/white-horse.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what the heart says (trust, and the horse that is missed or comes home).
The white horse keeps fixed colours so that it stays white on dark paper."""
import importlib, math, os, sys
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union
from ink import brush, catmull, f, rel
S = importlib.import_module('snapshots-about')
GOLD, PALE, INK, LINE, svg, text = S.GOLD, S.PALE, S.INK, S.LINE, S.svg, S.text


def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def gold(d, w=2.4, extra=''): return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def dot(x, y, r, fill='currentColor'): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"/>'
def at(x, y, k, b): return f'<g transform="translate({f(x)} {f(y)}) scale({k})">{b}</g>'


def limb(p, n=6):
    """a tapered limb: points (x, y, half width)"""
    xy = catmull([(a, b) for a, b, _ in p], n); w = catmull([(c, 0) for _, _, c in p], n)
    L, R = [], []
    for i, (x, y) in enumerate(xy):
        a, b = xy[max(0, i - 1)], xy[min(len(xy) - 1, i + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        h = w[i][0]; L.append((x + nx * h, y + ny * h)); R.append((x - nx * h, y - ny * h))
    return Polygon(L + R[::-1]).buffer(0)


def blob(pts, n=6): return Polygon(catmull(list(pts) + [pts[0]], n)).buffer(0)
def hoof(x, y, a, k=1):
    c, s = math.cos(a), math.sin(a)
    return Polygon([(x + k * (u * c - v * s), y + k * (u * s + v * c)) for u, v in ((-4, -3), (4, -3), (7, 6), (-5, 6))])
def d(g): return ''.join(rel(list(q.exterior.coords)[:-1]) for q in (g.geoms if hasattr(g, 'geoms') else [g]))
def union(*g): return unary_union([x.buffer(1.2) for x in g]).buffer(-1.2).simplify(.25)


# ---------- the rearing horse, in a 300 x 300 field, facing right ----------
BODY = [(150, 86), (160, 104), (186, 112), (200, 130), (198, 152), (180, 168), (164, 186), (150, 204), (128, 216), (104, 214), (90, 196), (92, 176), (106, 158), (124, 138), (138, 112)]
NECK = [(142, 118), (150, 92), (160, 68), (174, 48), (190, 42), (199, 56), (200, 76), (202, 100), (200, 130), (176, 140), (152, 134)]
HEAD = [(178, 42), (190, 37), (204, 46), (218, 60), (232, 73), (235, 82), (229, 90), (219, 88), (207, 80), (196, 76), (186, 66), (178, 54)]
EAR = [(183, 42), (181, 26), (190, 38)]
FORE1 = [(186, 138, 12), (214, 138, 8), (232, 148, 5.6), (229, 164, 4.4), (219, 176, 3.6), (215, 181, 3.4)]
FORE2 = [(186, 128, 11), (216, 118, 8), (238, 119, 5.6), (244, 134, 4.4), (239, 147, 3.6), (236, 152, 3.4)]
HIND1 = [(118, 196, 22), (142, 220, 17), (134, 238, 11), (116, 251, 6.6), (122, 268, 4.8), (128, 281, 4.4), (134, 286, 4.2)]
HIND2 = [(112, 190, 20), (116, 220, 16), (102, 238, 10), (84, 250, 6.4), (88, 267, 4.8), (92, 281, 4.4), (98, 286, 4.2)]


def rearing(rider=True, tail=True):
    far = union(limb(HIND2), hoof(99, 289, 0), limb(FORE2), hoof(234, 156, .9))
    near = union(blob(BODY), blob(NECK), blob(HEAD), Polygon(EAR), limb(HIND1), hoof(135, 289, 0), limb(FORE1), hoof(212, 184, .9))
    st = f'stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'
    s = ''
    if tail:
        for i, p in enumerate(([(94, 190), (70, 184), (52, 204), (30, 212)], [(94, 192), (68, 192), (54, 218), (36, 232)], [(94, 194), (74, 200), (62, 228), (48, 246)], [(95, 188), (72, 176), (48, 190), (22, 192)], [(96, 196), (80, 210), (72, 234), (64, 252)])):
            s += brush(p, w=8, start=.15, end=.8, wob=.3, colour=INK) + brush(p, w=5, start=.15, end=.8, wob=.3, colour='#CFC8B8')
    s += f'<path d="{d(far)}" fill="#DAD3C3" {st}/><path d="{d(near)}" fill="{PALE}" {st}/>'
    for a in ([(104, 200), (116, 190), (128, 190)], [(150, 200), (156, 210), (156, 222)], [(184, 124), (190, 138), (184, 150)], [(196, 78), (200, 70), (199, 60)], [(134, 224), (126, 236), (116, 246)], [(160, 176), (150, 190), (146, 198)]):
        s += brush(a, w=1.8, start=.3, end=.5, wob=.2, colour=INK)
    for a in ([(188, 40), (172, 38), (158, 46), (146, 44)], [(180, 44), (164, 48), (150, 62), (134, 62)], [(172, 52), (158, 62), (146, 80), (130, 82)], [(164, 64), (152, 78), (142, 96), (126, 100)], [(158, 78), (148, 92), (140, 108), (128, 114)], [(190, 38), (200, 44), (206, 54)]):
        s += brush(a, w=6.4, start=.12, end=.75, wob=.3, colour=INK) + brush(a, w=3.6, start=.12, end=.75, wob=.3, colour='#CFC8B8')
    s += dot(203, 57, 2.5, INK) + f'<path d="M198 53q5 -3 9 1M229 80q2.5 -1 3 1.5M220 87q4 -1 7 -3" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    for y in (0, 1): s += f'<path d="M{240+y*5} {76+y*9}q6 {-2+y*3} 12 {y*4}" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'
    if rider:
        leg = limb([(118, 144, 9), (138, 158, 8), (148, 170, 6), (138, 188, 4.6), (134, 196, 4)]); body = limb([(114, 146, 10), (120, 124, 11), (132, 104, 10), (138, 96, 7)]); arm = limb([(134, 104, 5), (148, 112, 4.2), (162, 98, 3.4)])
        k = f'stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"'
        s += f'<path d="{d(leg)}" fill="#5B6378" {k}/><path d="{d(limb([(133,195,3.6),(139,199,3.6),(146,200,2.6)]))}" fill="#C99B72" {k}/><path d="{d(body)}" fill="#8C6B4F" {k}/><path d="{d(arm)}" fill="#8C6B4F" {k}/>'
        s += dot(163, 97, 3.6, '#C99B72') + f'<circle cx="143" cy="82" r="11" fill="#C99B72" {k}/>' + f'<path d="M134 88C126 80 130 68 142 69C150 66 157 73 153 78C146 76 140 80 139 90z" fill="{INK}"/>' + dot(149.5, 82, 1.2, INK) + f'<path d="M147 88q3 1.5 5 -1" fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>'
    return s


def plate():
    s = f'<circle cx="292" cy="226" r="34" fill="{GOLD}"/>'
    s += tint('M0 228C60 216 120 226 180 222S300 230 340 220V306H0z', .16)
    for x in range(8, 336, 13): s += ln(f'M{x} {f(298+3*math.sin(x))}q{f(3*math.sin(x*1.7))} -6 {f(4*math.sin(x))} -11', .9, ' stroke-opacity=".6"')
    s += ln('M0 228C60 216 120 226 180 222S300 230 340 220', 1) + at(34, 4, 1, rearing())
    for x, y, r in ((98, 300, 6), (84, 295, 4.5), (72, 300, 3.5), (180, 301, 5), (58, 292, 2.6)): s += f'<circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="1"/>'
    return svg(340, 308, 'A white horse standing on its hind legs at sunrise, with a boy on its back holding the mane', s)


def build():
    """four stages for drawing the horse"""
    k = ' stroke-dasharray="4 4"'
    one = '<g data-step="1">' + ln('M34 292H290', 1.2) + f'<ellipse cx="118" cy="190" rx="28" ry="26" {LINE} stroke-width="1.8"/><ellipse cx="172" cy="136" rx="30" ry="27" {LINE} stroke-width="1.8"/>' + ln('M97 172L150 114M142 205L196 156', 1.8) + '</g>'
    two = '<g data-step="2">' + ln('M148 118L176 46M200 128L198 74', 1.8) + f'<circle cx="190" cy="57" r="17" {LINE} stroke-width="1.8"/>' + ln('M202 46L234 78M194 74L224 90M234 78L224 90M183 42L182 27L190 39', 1.8) + '</g>'
    three = '<g data-step="3">'
    for p in (HIND1, HIND2, FORE1, FORE2):
        three += ln('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b, _ in p), 2) + ''.join(dot(a, b, 3.6) for a, b, _ in (p[1], p[3 if p in (HIND1, HIND2) else 2]))
    three += '</g>'
    return svg(290, 300, 'Four stages of a drawing: two ovals on a slope, neck and head, four bent legs, then the finished rearing horse', at(0, 0, 1, one + two + three + '<g data-step="4">' + rearing() + '</g>'))


def eye(x, y, k=1): return at(x, y, k, ln('M-20 0Q0 -17 20 0Q0 17 -20 0z', 1.8) + f'<circle r="7.4" {LINE} stroke-width="1.6"/>' + dot(0, 0, 3.4))
HEART = 'M0 15C-22 0 -17 -15 -8 -14C-3 -14 0 -9 0 -7C0 -9 3 -14 8 -14C17 -15 22 0 0 15z'
def heart(x, y, k=1): return at(x, y, k, f'<path d="{HEART}" fill="{GOLD}" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>')


def eyes():
    s = eye(88, 26) + heart(252, 26) + text(88, 62, 'the eyes say', 13) + text(252, 62, 'the heart says', 13)
    for y, w, a, b in ((74, 'Aram at the window', ('a horse that', 'we cannot buy'), ('no one in our', 'family steals')), (154, 'John Byro on the road', ('tooth for tooth,', 'it is my horse'), ('I know these', "boys' parents"))):
        s += text(170, y + 14, w, 12.5, 'middle', ' font-weight="700"')
        s += f'<rect x="10" y="{y+22}" width="156" height="42" rx="8" class="uf" fill="currentColor" fill-opacity=".16"/><rect x="174" y="{y+22}" width="156" height="42" rx="8" fill="{GOLD}" fill-opacity=".38"/>'
        for x, t in ((88, a), (252, b)): s += text(x, y + 39, t[0], 13) + text(x, y + 56, t[1], 13)
    return svg(340, 226, 'Two columns headed by an eye and a gold heart. Aram at the window: the eyes say a horse that we cannot buy, the heart says no one in our family steals. John Byro on the road: the eyes say it is my horse, the heart says I know these boys parents', s)


def house(x, y, k=1): return at(x, y, k, tint('M-11 0h22v15h-22z', .35) + ln('M-11 0h22v15h-22zM-15 1L0 -12L15 1M-3 15v-8h6v8', 1.4))
def barn(x, y, k=1): return at(x, y, k, tint('M-13 -2h26v18h-26z', .45) + ln('M-13 -2h26v18h-26zM-16 -1L-9 -11H9L16 -1M-6 16V4H6V16M-6 4L6 16M6 4L-6 16', 1.3))
def vines(x, y, r, c, dx=13, dy=12): return ''.join(ln(f'M{x+i*dx} {y+j*dy}v-7m-4 1q4 -5 8 0', 1.1) for i in range(c) for j in range(r))


def place():
    s = ''
    for y in (196,): s += tint(f'M0 {y-7}H340V{y+7}H0z', .18) + ln(f'M0 {y-7}H340M0 {y+7}H340', .9)
    s += tint('M88 0H102V189H88z', .18) + ln('M88 0V189M102 0V189', .9)
    s += text(300, 218, 'Walnut Avenue', 11.5) + f'<text transform="translate(82 70) rotate(-90)" font-size="11.5" text-anchor="middle">Olive Avenue</text>'
    s += house(40, 158, 1.15)
    s += ln('M196 8C188 40 204 70 194 104S200 150 196 189', 4.4, ' stroke-opacity=".35"') + ln('M196 8C188 40 204 70 194 104S200 150 196 189', 1.2, ' stroke-dasharray="5 4"')
    for x, y in ((120, 40), (140, 62), (168, 34), (126, 92), (160, 88), (178, 70)): s += ln(f'M{x} {y}l-3 -7M{x} {y}v-9M{x} {y}l3 -7', .9)
    s += vines(116, 146, 3, 5) + barn(284, 60, 1.25) + vines(232, 104, 3, 7)
    s += gold('M58 166C74 178 92 184 95 160V112C98 62 150 48 190 58', 2.6, ' stroke-dasharray="7 5"') + gold('M183 51l9 7l-10 5', 2.4)
    s += ln('M206 64C228 74 246 74 262 68m-9 -4l10 4l-8 6', 1.5, ' stroke-dasharray="4 4"')
    return svg(340, 226, 'Plan of the country behind the house: two roads, a dry field, an irrigation ditch, a vineyard beside the road and an old barn. A gold dashed line shows the first ride', s)


def weeks():
    x = lambda w: 20 + w * 48
    s = f'<rect x="{x(0)}" y="82" width="{4*48}" height="20" class="uf" fill="currentColor" fill-opacity=".22"/><rect x="{x(4)}" y="82" width="{2*48}" height="20" class="uf" fill="currentColor" fill-opacity=".5"/>'
    s += ln(f'M{x(0)} 82H{x(6)}V102H{x(0)}z' + ''.join(f'M{x(i)} 82V102' for i in range(1, 6)), 1.2)
    s += text(x(2), 76, 'about a month: Mourad alone', 12) + text(x(5), 76, '2 weeks', 12)
    for i in range(7): s += text(x(i), 117, str(i), 11)
    s += text(x(2), 134, 'weeks since the horse was taken', 11)
    s += ln(f'M{x(4)} 102V160', 1) + dot(x(4), 160, 3) + text(x(4) + 2, 177, "Aram's first ride;", 12, 'end') + text(x(4) + 2, 192, 'John Byro complains', 12, 'end')
    s += ln(f'M{x(6)-8} 102V160', 1) + dot(x(6) - 8, 160, 3) + text(x(6) - 8, 177, 'they meet', 12) + text(x(6) - 8, 192, 'on the road', 12)
    s += gold(f'M{x(6)+2} 92H{x(6)+18}m-7 -6l7 6l-7 6', 3) + text(330, 40, 'next morning:', 12, 'end') + text(330, 55, 'the horse goes home', 12, 'end') + ln(f'M{x(6)+8} 60V82', .9)
    return svg(340, 202, 'A bar of six weeks. For about a month Mourad rides alone; for two weeks both boys ride; then they meet the farmer, and the next morning the horse goes home', s)


STAND = lambda: union(blob([(40, 62), (54, 54), (80, 55), (104, 56), (118, 62), (122, 76), (114, 90), (92, 94), (66, 92), (48, 92), (38, 80)]), blob([(104, 58), (116, 40), (126, 26), (138, 22), (142, 36), (136, 52), (126, 74), (108, 76)]), blob([(128, 22), (138, 17), (150, 28), (162, 42), (161, 49), (152, 50), (141, 40), (130, 34)]), Polygon([(132, 20), (131, 9), (138, 18)]),
                      limb([(112, 78, 9), (113, 98, 5), (112, 114, 3.4), (113, 126, 3.2)]), limb([(104, 80, 9), (100, 98, 5), (98, 114, 3.4), (99, 126, 3.2)]), limb([(50, 74, 13), (54, 92, 8), (47, 106, 4.4), (50, 126, 3.2)]), limb([(54, 76, 12), (62, 94, 7), (58, 108, 4.2), (62, 126, 3.2)]))


def standing(fill=PALE, flip=False, dashed=False):
    g = STAND(); e = '' if not flip else ' transform="translate(200 0) scale(-1 1)"'
    if dashed: return f'<g{e}><path d="{d(g)}" fill="{GOLD}" fill-opacity=".28" stroke="{GOLD}" stroke-width="2.2" stroke-dasharray="6 4" stroke-linejoin="round"/></g>'
    s = ''.join(brush(p, w=5, start=.1, end=.7, wob=.2, colour=INK) + brush(p, w=3, start=.1, end=.7, wob=.2, colour='#CFC8B8') for p in ([(41, 64), (30, 72), (28, 92), (22, 108)], [(41, 66), (34, 78), (34, 98), (30, 112)]))
    s += f'<path d="{d(g)}" fill="{fill}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
    for a in ([(132, 20), (118, 28), (110, 44)], [(126, 28), (112, 38), (106, 54)], [(134, 18), (142, 22), (146, 30)]): s += brush(a, w=4.6, start=.1, end=.7, wob=.2, colour=INK) + brush(a, w=2.6, start=.1, end=.7, wob=.2, colour='#CFC8B8')
    return f'<g{e}>{s}{dot(144, 31, 1.7, INK)}</g>'


def surrey():
    s = ''
    wheel = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" {LINE} stroke-width="2.2"/>' + ln(''.join(f'M{x} {y}L{f(x+r*math.cos(t*math.pi/5))} {f(y+r*math.sin(t*math.pi/5))}' for t in range(10)), .9) + dot(x, y, 3.4)
    s += tint('M26 100H132L128 118H34z', .5) + ln('M26 100H132L128 118H34z', 1.6)
    for x in (34, 82): s += tint(f'M{x} 84h34v16h-34zM{x} 66h7v20h-7z', .35) + ln(f'M{x} 84h34v16M{x} 100V66h7v18', 1.3)
    s += ln('M30 100V36M78 84V36M130 100V36', 1.3) + tint('M18 36Q80 22 142 36z', .4) + ln('M18 36Q80 22 142 36z', 1.5) + ln(''.join(f'M{x} 36v7' for x in range(20, 142, 6)), 1)
    s += wheel(48, 126, 24) + wheel(114, 130, 20) + ln('M128 112C150 116 180 112 214 104M214 104h60', 2.4)
    s += at(150, 20, 1.0, standing(dashed=True)) + ln('M4 151H336', 1)
    return svg(340, 176, 'A light four-wheeled carriage with a fringed roof. Its shafts point to an empty place, where a horse is drawn only as a gold dashed outline', s + text(88, 169, 'the surrey', 12) + text(232, 169, 'no horse', 12))


def land():
    X = lambda lo: (lo - 35) * 20.6 + 4; Y = lambda la: (44 - la) * 26 + 4
    P = lambda q: [(X(a), Y(b)) for a, b in q]
    frame = box(1, 1, 339, 291)
    sea = lambda q: (lambda p: tint(p, .28) + ln(p, 1))(d(Polygon(catmull(P(q), 5)).buffer(0).intersection(frame)))
    s = '<g>'
    s += sea([(33, 46), (33, 42.2), (35, 42), (36.3, 41.3), (38.3, 41), (40, 41), (41.5, 41.5), (41.6, 42.4), (40, 43.4), (38.4, 44.5), (37, 46)])
    s += sea([(47.4, 45), (47.6, 43), (48.6, 41.8), (49.6, 40.6), (50.3, 40.3), (49.4, 39.3), (48.9, 38.4), (49.4, 37.5), (51, 36.8), (54, 36.9), (55, 45)])
    s += sea([(33, 36), (35.6, 36.6), (36, 36.2), (35.8, 35), (35.5, 33.8), (34.8, 32), (33, 32)])
    for a, b, rx, ry in ((42.9, 38.6, 11, 7), (45.4, 37.7, 6, 15), (45.3, 40.35, 6, 9)): s += f'<ellipse cx="{f(X(a))}" cy="{f(Y(b))}" rx="{rx}" ry="{ry}" class="uf" fill="currentColor" fill-opacity=".4"/><ellipse cx="{f(X(a))}" cy="{f(Y(b))}" rx="{rx}" ry="{ry}" {LINE} stroke-width="1"/>'
    for r in ([(39.3, 38.5), (40.2, 37.9), (42.2, 37.1), (43.15, 36.3), (43.8, 34.5), (44.4, 33.3), (45.5, 32.4)], [(39.5, 39.7), (38.6, 38.6), (38, 37), (39.5, 35.8), (41.5, 34.3), (43, 33.5), (44.2, 32.4)]): s += ln(rel(list(LineString(catmull(P(r), 5)).intersection(frame).coords), False), 1.5, ' stroke-opacity=".6"')
    s += f'<ellipse cx="{f(X(42.8))}" cy="{f(Y(39.45))}" rx="74" ry="36" fill="{GOLD}" fill-opacity=".3"/><ellipse cx="{f(X(43.2))}" cy="{f(Y(36.1))}" rx="44" ry="24" class="uf" fill="currentColor" fill-opacity=".3"/>'
    s += ln(f'M{f(X(44.3)-10)} {f(Y(39.7)+6)}l10 -17l10 17z', 1.3) + '</g>'
    for a, b, t, dx, dy, an in ((44.5, 40.2, 'Yerevan', -7, 4, 'end'), (42.1, 38.4, 'Bitlis', -7, 5, 'end'), (43.15, 36.36, 'Nineveh', 8, 4, 'start')): s += dot(X(a), Y(b), 3) + text(X(a) + dx, Y(b) + dy, t, 11, an)
    s += text(X(41), Y(39.25), 'ARMENIA', 13, 'middle', ' font-weight="700"') + text(X(43.2), Y(35.4), 'ASSYRIA', 13, 'middle', ' font-weight="700"')
    s += text(X(44.3) + 13, Y(39.7) + 5, 'Ararat', 10.5, 'start')
    s += text(X(37.6), Y(43), 'Black Sea', 11.5) + text(X(49.9), Y(42.9), 'Caspian', 11.5) + text(X(41.3), Y(33.55) + 9, 'Euphrates', 10.5, 'end') + text(X(44.6), Y(34), 'Tigris', 10.5, 'start')
    return svg(340, 292, 'Sketch map between the Black Sea and the Caspian: the highland of Armenia in gold, with Yerevan, Mount Ararat, Lake Van and Bitlis; south of it, Assyria on the Tigris around Nineveh', s + f'<rect x=".6" y=".6" width="338.8" height="290.8" rx="6" {LINE} stroke-width="1.2"/>')


def teeth():
    s = ''
    for x, a, t, u in ((88, 8, 'a young horse', 'teeth meet almost upright'), (252, 38, 'an old horse', 'teeth slope forward')):
        for g in (-1, 1):
            b = f'<path d="M-9 0L-7 {g*34}Q0 {g*42} 8 {g*34}L9 0z" fill="{PALE}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M-11 {g*30}Q0 {g*22} 11 {g*30}L15 {g*52}H-15z" fill="#D98F86" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
            s += f'<g transform="translate({x+18} 74) rotate({g*a})">{b}</g>'
        r = math.radians(a)
        s += text(x, 158, t, 13) + text(x, 175, u, 11.5)
    return svg(340, 184, 'Side view of the front teeth of a horse. In a young horse upper and lower teeth stand almost in one upright line; in an old horse they slope forward and meet at an angle', s)


def khosrove():
    k = f'stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"'
    s = tint('M14 156C18 118 48 108 80 108S142 118 146 156z', .55) + ln('M14 156C18 118 48 108 80 108S142 118 146 156', 1.6)
    s += f'<path d="M50 52C48 20 112 20 110 52L108 84C104 108 56 108 52 84z" fill="#D2A37C" {k}/><path d="M46 60C34 22 64 6 84 10C112 8 124 34 114 60C112 42 104 36 96 34C80 40 62 36 54 38C48 44 48 52 46 60z" fill="{INK}"/>'
    s += f'<path d="M58 52l16 5M102 52l-16 5" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' + dot(67, 62, 2.4, INK) + dot(93, 62, 2.4, INK) + f'<path d="M80 60l-4 12h7" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
    s += f'<ellipse cx="80" cy="93" rx="11" ry="6.5" fill="#7A2E2A" {k}/><path d="M80 80C70 73 52 78 36 92C32 82 26 84 28 90C40 102 66 98 80 86C94 98 120 102 132 90C134 84 128 82 124 92C108 78 90 73 80 80z" fill="{INK}"/>'
    s += tint('M150 18h86v50h-60l-20 16l6 -16h-12z', .2) + ln('M150 18h86v50h-60l-20 16l6 -16h-12z', 1.4) + text(193, 39, 'It is', 14) + text(193, 57, 'no harm!', 14, 'middle', ' font-weight="700"')
    return svg(240, 158, 'An enormous man with thick black hair and a huge moustache, roaring: It is no harm!', s)


def robin():
    s = ln('M10 126C60 118 120 120 230 104', 4) + ln('M150 114l22 -22M172 92l16 -4', 2) + ''.join(tint(f'M{x} {y}q10 -12 20 0q-10 8 -20 0', .5) + ln(f'M{x} {y}q10 -12 20 0q-10 8 -20 0', 1) for x, y in ((186, 88), (164, 84), (206, 100)))
    k = f'stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"'
    B = blob([(64, 96), (52, 76), (62, 56), (84, 50), (104, 62), (124, 84), (150, 104), (146, 110), (118, 104), (94, 110)])
    s += f'<path d="{d(B)}" fill="#6B6257" {k}/><path d="M56 88C48 74 60 62 72 66C88 74 92 92 88 106C74 110 62 102 56 88z" fill="#C4512D"/>' + dot(68, 62, 2.6, '#fff') + dot(68, 62, 1.6, INK) + f'<path d="M54 64l-14 5l13 4z" fill="{GOLD}" {k}/>'
    s += f'<path d="M92 72C106 70 124 84 138 102C118 102 100 96 92 72z" fill="#4A433B" {k}/><path d="M104 74l14 20M112 78l12 18" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M82 108v12M92 109v10" {k}/>'
    return svg(240, 144, 'A robin with a white bandage round its wing, on a branch', s + text(206, 136, 'a hurt wing', 12))


def twins():
    s = at(0, 20, .62, standing()) + at(116, 20, .62, standing(flip=True)) + ln('M120 14V106', 1, ' stroke-dasharray="3 4"') + ln('M8 99H232', 1)
    s += text(60, 122, 'my horse', 13) + text(180, 122, 'its twin', 13) + heart(120, 128, .8)
    return svg(240, 146, 'Two white horses nose to nose, exactly alike, one marked my horse and the other its twin, with a gold heart between them', s)


def letters(rows, label, g=-1):
    s = ''
    for i, (a, t) in enumerate(rows):
        y = 10 + i * 34; hot = i == g
        s += f'<rect x="12" y="{y}" width="26" height="26" rx="6" ' + (f'fill="{GOLD}" fill-opacity=".8"' if hot else 'class="uf" fill="currentColor" fill-opacity=".22"') + f'/>' + text(25, y + 18.5, a, 16) + text(50, y + 18, t, 14, 'start')
    return svg(240, 10 + len(rows) * 34, label, s)


def dogs():
    def dog(x, y, flip=1):
        g = union(blob([(0, 0), (20, -3), (38, 2), (40, 14), (22, 18), (2, 16)]), blob([(34, 2), (40, -14), (52, -18), (64, -10), (66, -5), (54, -2), (46, 8)]), limb([(6, 12, 5), (5, 24, 3), (6, 36, 2.6)]), limb([(34, 12, 5), (35, 24, 3), (34, 36, 2.6)]), limb([(2, 3, 3), (-8, -6, 2.4), (-9, -16, 1.6)]), limb([(41, -14, 3.4), (37, -7, 3.4), (38, 0, 2)]))
        return f'<g transform="translate({x} {y}) scale({flip} 1)"><path d="{d(g)}" class="uf" fill="currentColor" fill-opacity=".55"/><path d="{d(g)}" {LINE} stroke-width="1.4"/>' + dot(54, -11, 1.5) + '</g>'
    s = dog(18, 78) + dog(222, 78, -1) + ln('M6 116H234', 1)
    for x in (100, 138): s += text(x + 2, 44, 'z' if 0 else '…', 22)
    s += text(120, 24, 'no barking', 13) + barn(120, 80, 1.9)
    return svg(240, 128, 'Two dogs stand quietly on either side of a barn: no barking', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    F = {'plate': plate(), 'build': build(), 'eyes': eyes(), 'place': place(), 'weeks': weeks(), 'surrey': surrey(), 'land': land(), 'teeth': teeth(),
         'c-khosrove': khosrove(), 'c-robin': robin(), 'c-twins': twins(), 'c-dogs': dogs(),
         'c-hfd': letters([('H', 'horses: his first friend'), ('F', 'farmers: John Byro'), ('D', 'dogs: they do not bark')], 'He is a Friendly Doctor: horses, farmers, dogs'),
         'c-phr': letters([('P', 'proud first'), ('H', 'honest next'), ('R', 'right and wrong')], 'Please Hold the Reins: proud, honest, right and wrong', 1)}
    for k, v in F.items(): open(f'{out}/{k}.svg', 'w').write(v)
    print({k: len(v) for k, v in F.items()})
