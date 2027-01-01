"""Drawings for Class 11 English Core, hornbill-03 Discovering Tut (CLAUDE.md §4c).
python3 scripts/art/discovering-tut.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the king himself (in the coffin, in each look, in the family line, in the sky)."""
import importlib, math, os, random, sys
from ink import brush, catmull, f, rel
H = importlib.import_module('hornbill-about')
GOLD, LINE, svg = H.GOLD, H.LINE, H.svg


def text(x, y, s, size=12, a='middle', o=''): return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}"{o}>{s}</text>'
def tint(d, o=.25): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def ln(d, w=1.1, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def gold(d, o=.55, w=0): return f'<path d="{d}" fill="{GOLD}" fill-opacity="{o}"' + (f' stroke="{GOLD}" stroke-width="{w}"' if w else '') + '/>'
def gline(d, w=2.2, extra=''): return f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def dot(x, y, r, g=False): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}"' + (f' fill="{GOLD}"' if g else '') + '/>'


# a wrapped body seen from above, head to the left, 100 long
HALF = [(0, 0), (1.5, -5.5), (7, -8), (13, -6.5), (16.5, -5), (20, -8.5), (27, -12), (42, -11), (60, -8.6), (80, -6.4), (92, -5.6), (98.5, -5.6), (100, 0)]


def body(x, y, L, fat=1.0, n=5):
    k = L / 100
    p = HALF + [(a, -b) for a, b in HALF[-2:0:-1]] + [HALF[0]]
    return rel(catmull([(x + a * k, y + b * k * fat) for a, b in p], n))


def half_w(t):
    for (a, b), (c, d) in zip(HALF, HALF[1:]):
        if a <= t <= c: return -(b + (d - b) * (t - a) / (c - a))
    return 0


def coffins():
    s = ''
    for x, L, fat, o in ((14, 312, 1.5, .16), (36, 262, 1.38, .26), (56, 216, 1.3, .0)):
        d = body(x, 78, L, fat); s += (tint(d, o) if o else f'<path d="{d}" fill-opacity=".42"/>') + ln(d, 1.5)
    r = random.Random(5)
    d = body(72, 78, 178, .98); s += f'<path d="{d}" fill="{GOLD}"/>' + ln(d, 1.3)
    for t in range(12, 98, 7):      # wrappings
        w = half_w(t) * 1.78 * .9; x = 72 + t * 1.78
        s += ln(f'M{f(x)} {f(78-w)}q4 {f(w)} 0 {f(2*w)}', .7, ' stroke-opacity=".55"')
    for i in range(9):              # garlands on the shroud, between the first and second coffin
        a = 120 + i * 17; s += ln(f'M{a} 37q8 7 16 1', 1) + dot(a + 8, 42, 1.8)
    return svg(340, 156, 'Seen from above: three mummy-shaped coffins, one inside another; dark resin fills the innermost one round the gold figure of the king', s)


def looks():
    s = ''
    for i, (y, t) in enumerate(((50, '1925: chisel and hands'), (140, '1968: X-ray'), (230, '2005: CT scan'))):
        s += text(20, y - 32, t, 13, 'start')
        d = body(30, y + 8, 280, .92)
        k = 2.8
        if i == 0:
            s += f'<path d="{d}" fill="{GOLD}" fill-opacity=".5"/>' + ln(d, 1.3)
            for t0 in (15.5, 23, 33, 52, 70, 90):
                w = half_w(t0) * k * .92 + 5; x = 30 + t0 * k
                s += brush([(x - 1.5, y + 8 - w), (x + 2, y + 8 - w * .3), (x - 2, y + 8 + w * .35), (x + 1.5, y + 8 + w)], w=3, wob=.2, start=.08, end=.2)
        elif i == 1:
            s += f'<path d="{d}" fill-opacity=".3"/>' + ln(d, 1)
            s += bones(30, y + 8, k, False)
        else:
            s += f'<path d="{d}" fill="{GOLD}" fill-opacity=".22"/>' + bones(30, y + 8, k, False)
            p = ''
            for j in range(2, 99, 2):
                w = half_w(j) * k * .92; p += f'M{f(30+j*k)} {f(y+8-w)}v{f(2*w)}'
            s += f'<path d="{p}" fill="none" stroke="{GOLD}" stroke-width="1.5"/>' + ln(d, 1)
    return svg(340, 276, 'The same wrapped body three times. In 1925 it is cut at neck, shoulders, elbows, hips, knees and ankles; in 1968 an X-ray shadow shows a gap at the front of the chest; in 2005 thin gold slices run from head to toe', s)


def bones(x, y, k, full):
    s = f'<ellipse cx="{f(x+7.5*k)}" cy="{f(y)}" rx="{f(6*k)}" ry="{f(5.4*k)}" {LINE} stroke-width="1.5"/>'
    s += ln(f'M{f(x+14*k)} {f(y)}H{f(x+50*k)}', 2.4, ' stroke-dasharray="3.5 2"')
    for t in range(24, 41, 4):
        w = half_w(t) * k * .92 - 5
        for g in (-1, 1): s += ln(f'M{f(x+t*k)} {f(y+g*w)}q-5 {f(-g*w*.25)} -3 {f(-g*w*.45)}', 1.3)
    for g in (-1, 1):
        s += ln(f'M{f(x+22*k)} {f(y+g*8.2*k)}L{f(x+46*k)} {f(y+g*8*k)}', 1.6)
        s += ln(f'M{f(x+52*k)} {f(y+g*3.6*k)}L{f(x+72*k)} {f(y+g*3*k)}L{f(x+93*k)} {f(y+g*2.6*k)}', 1.8)
    return s


def family():
    s = tint('M0 176H84V204H0Z', .28) + tint('M170 176H340V204H170Z', .28) + ln('M0 176H340M0 204H340M85 176V204M170 176V204', .9)
    s += text(42, 194, 'Thebes') + text(127, 194, 'Amarna') + text(255, 194, 'old gods come back')
    for i, n in enumerate(('Amenhotep', 'Akhenaten', 'Smenkhkare', 'Tut')):
        x = 42 + i * 85; g = i == 3; w, h, y = 25, 48, 92
        p = f'M{x-w} {y-h+w}a{w} {w} 0 0 1 {2*w} 0v{2*h-2*w}a{w} {w} 0 0 1 {-2*w} 0z'
        s += (f'<path d="{p}" fill="{GOLD}" fill-opacity=".75"/>' if g else tint(p, .16)) + ln(p, 2) + ln(f'M{x-w-2} {y+h+5}h{2*w+4}', 3)
        s += text(x, 164, n, 12)
        if i in (0, 3):             # the two tall plumes of Amun
            for q in (-1, 1): s += tint(f'M{x+q*2} {y+22}V{y-16}q{q*3} -12 {q*9} -8q{q*5} 8 {q*3} 40l{-q*4} 8z', .45 if i == 0 else .6) + ln(f'M{x+q*2} {y+22}V{y-16}q{q*3} -12 {q*9} -8q{q*5} 8 {q*3} 40l{-q*4} 8z', 1)
            s += ln(f'M{x-15} {y+24}h30', 2)
        elif i == 1:                # the Aten: a disk whose rays end in hands
            s += f'<circle cx="{x}" cy="{y-16}" r="11" {LINE} stroke-width="1.8"/>'
            for a in range(-2, 3): s += ln(f'M{x+a*4} {y-2}L{x+a*9} {y+28}', 1.2) + dot(x + a * 9, y + 30, 1.9)
        else: s += text(x, y + 12, '?', 34)
        if i < 3: s += ln(f'M{x+31} {y}h20m-6 -5l6 5l-6 5', 1.4)
    s += text(42, 30, 'Amun') + text(127, 30, 'Aten') + text(297, 30, 'Amun')
    return svg(340, 210, 'Four rulers in order, each name in an oval ring: Amenhotep the Third with the plumes of Amun, Akhenaten with the sun disk, Smenkhkare with a question mark, and Tut in gold with the plumes of Amun again', s)


PTS = [(70, 46), (122, 120), (172, 84), (222, 196), (268, 46), (318, 46)]


def time():
    s = ''
    for y, t in ((46, '2005'), (84, '1968'), (120, '1922'), (196, '1323 BC')):
        s += text(4, y + 4, t, 12, 'start') + ln(f'M{54 if y<190 else 58} {y}H334', .7, ' stroke-dasharray="2 4" stroke-opacity=".55"')
    s += ln('M20 138v34m-4 -22l8 -4m-8 10l8 -4', 1) + text(34, 160, '3,200 years', 11.5, 'start', ' font-style="italic"')
    s += ln('M' + 'L'.join(f'{a} {b}' for a, b in PTS), 1.8)
    for i, (a, b) in enumerate(PTS): s += dot(a, b, 7, i == 3) + (f'<circle cx="{a}" cy="{b}" r="7" {LINE} stroke-width="1.2"/>' if i == 3 else '')
    s += text(196, 226, 'order in which the article tells it', 12) + ln('M88 234H316m-7 -4l7 4l-7 4', 1)
    return svg(340, 244, 'Graph of time against the order of telling: the line starts in 2005, drops to 1922, rises to 1968, falls to the boy king in about 1323 BC, and climbs back to 2005 twice', s)


def slices():
    s = f'<g data-step="1"><path d="{body(24, 62, 170, .95)}" fill="{GOLD}" fill-opacity=".6"/>' + ln(body(24, 62, 170, .95), 1.3)
    s += f'<ellipse cx="62" cy="62" rx="13" ry="44" {LINE} stroke-width="5"/>' + text(62, 124, 'X-ray ring', 12) + ln('M206 62h22m-7 -5l7 5l-7 5', 1.3) + '</g>'
    s += '<g data-step="2">'
    for i in range(8):
        t = 4 + i * 13; w = max(5, half_w(min(98, t)) * 2.1)
        s += f'<ellipse cx="{246+i*12}" cy="62" rx="3.6" ry="{f(w)}" fill="{GOLD}" fill-opacity=".8" stroke="currentColor" stroke-width="1"/>'
    s += text(288, 124, 'slices', 12) + '</g>'
    s += '<g data-step="3">' + ln('M288 134v20m-5 -7l5 7l5 -7', 1.3) + ln('M196 162H336V246H196Z', 2) + ln('M250 246v8m32 -8v8m-44 0h56', 2)
    s += f'<path d="{body(208, 204, 116, 1)}" fill="{GOLD}" fill-opacity=".6"/>' + ln(body(208, 204, 116, 1), 1.2) + bones(208, 204, 1.16, False) + '</g>'
    s += '<g data-step="4">' + ln('M188 204h-20m6 -5l-6 5l6 5', 1.3) + ln('M20 162H158V246H20Z', 2) + ln('M72 246v8m32 -8v8m-44 0h56', 2)
    sk = [(66, 200), (68, 182), (84, 172), (104, 175), (115, 190), (114, 204), (106, 213), (104, 226), (92, 232), (84, 224), (82, 215), (70, 211)]
    d = rel(catmull(sk + [sk[0]], 5)); s += f'<path d="{d}" fill="{GOLD}" fill-opacity=".45"/>' + ln(d, 1.5) + f'<ellipse cx="98" cy="196" rx="6" ry="6.5"/>' + ln('M113 205l4 5l-6 2M92 221q7 2 13 -1', 1.2)
    s += ln('M128 186a26 26 0 0 1 0 34m-1 -8l1 8l8 -3', 1.5) + '</g>'
    return svg(344, 258, 'A wrapped body passes through an X-ray ring; the slices stand in a row; a computer stacks them into a body; the skull is turned on a second screen', s)


ORION = [(146, 34, 3.2), (196, 42, 2.5), (181, 72, 2.5), (172, 76, 2.5), (163, 80, 2.5), (152, 112, 2.4), (200, 104, 3.4)]


def orion():
    r = random.Random(11); s = ''
    for _ in range(46):
        x, y = r.uniform(6, 334), r.uniform(6, 104)
        if min(math.hypot(x - a, y - b) for a, b, _ in ORION) > 15: s += dot(x, y, r.uniform(.5, 1.1))
    o = [(a, b) for a, b, _ in ORION]
    for i, j in ((0, 1), (0, 4), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6), (5, 6)): s += f'<path d="M{o[i][0]} {o[i][1]}L{o[j][0]} {o[j][1]}" fill="none" stroke="{GOLD}" stroke-width="1" stroke-opacity=".75"/>'
    for a, b, q in ORION: s += dot(a, b, q + .8, True)
    ridge = [(0, 158), (34, 150), (66, 156), (104, 138), (140, 146), (176, 122), (196, 136), (232, 148), (268, 140), (304, 152), (340, 144)]
    c = catmull(ridge, 6); s += tint(rel(c + [(340, 232), (0, 232)]), .3) + brush(ridge, w=2.4, wob=.2, start=.05, end=.05, n=6)
    for i in range(34):             # strokes running down the cliffs
        a = c[r.randrange(3, len(c) - 3)]; L = r.uniform(12, 40); dx = r.uniform(-8, 8)
        s += brush([(a[0], a[1] + 3), (a[0] + dx * .5, a[1] + 3 + L * .5), (a[0] + dx, a[1] + 3 + L)], w=r.uniform(.8, 1.7), start=.1, end=.6, wob=.5)
    s += ln('M150 214V186H198V214', 2.4) + '<path d="M157 214V192H191V214Z"/>' + gold('M170 214V200H181V214Z', .9)
    s += brush([(112, 216), (150, 213), (200, 214), (244, 218)], w=2, wob=.2) + ln('M157 214l-10 12M191 214l14 12M150 219h49M146 224h58', 1)
    s += tint('M262 184h62v26h-62z', .5) + ln('M262 184h62v26h-62zM262 210h-7M276 184v26', 1.3) + dot(274, 214, 4) + dot(312, 214, 4) + ln('M276 210l-12 12m3 -3h7', 1.2)
    for a, b in ((60, 217), (74, 219)): s += dot(a, b - 21, 2.7) + brush([(a, b - 18), (a + 1, b - 8), (a, b)], w=5, wob=0, start=.1, end=.1)
    for i in range(5): s += brush([(10 + i * 60, 224 + i % 2 * 5), (34 + i * 60, 222 + i % 2 * 5), (56 + i * 60, 226 + i % 2 * 4)], w=1, wob=.3)
    return svg(340, 234, 'Night in a desert valley: the constellation Orion in gold stands over cliffs and a small tomb doorway, with a parked trailer and two men beside it', s)


# ---------- cards ----------
def c_news():
    s = ''
    for i, (a, b) in enumerate((('N', 'new god: the Aten'), ('N', 'new name: Akhenaten'), ('N', 'new city: Amarna'), ('S', 'smashed the images'), ('S', 'shut the temples'))):
        y = 24 + i * 27
        s += f'<rect x="18" y="{y-16}" width="22" height="22" rx="5" class="uf" fill="currentColor" fill-opacity="{.22 if i<3 else .42}"/>' + text(29, y, a, 15) + text(50, y - 1, b, 14, 'start')
    return svg(240, 144, 'Three Ns and two Ss for what Akhenaten did', s)


def c_name():
    s = ''
    for y, a, b, t in ((42, 'Tutankh', 'aten', 'the sun disk'), (112, 'Tutankh', 'amun', 'the old god')):
        g = b == 'amun'; p = f'M44 {y-24}H196a22 22 0 0 1 0 44H44a22 22 0 0 1 0 -44z'
        s += (gold(p, .6) if g else tint(p, .16)) + ln(p, 1.8) + ln(f'M224 {y-26}v48', 3)
        s += f'<text x="118" y="{y+5}" font-size="20" text-anchor="middle">{a}<tspan font-weight="700">{b}</tspan></text>' + text(118, y + 38 if g else y + 36, t, 12)
    return svg(240, 156, 'Two name rings: Tutankhaten above, Tutankhamun below in gold', s)


def c_two_r():
    s = f'<path d="{body(14, 46, 212, 1.4)}" fill-opacity=".4"/>' + ln(body(14, 46, 212, 1.4), 1.3) + f'<path d="{body(30, 46, 178, 1)}" fill="{GOLD}"/>' + ln(body(30, 46, 178, 1), 1.2)
    s += text(64, 104, 'Resin', 16) + text(64, 121, 'held him fast', 12) + text(174, 104, 'Robbers', 16) + text(174, 121, 'wanted the gold', 12) + ln('M119 90v34', .9)
    return svg(240, 130, 'The king stuck in his coffin by dark resin; below, the two reasons: resin and robbers', s)


def c_ring():
    s = ln('M40 84V58a80 44 0 0 1 160 0V84', 1.4, ' stroke-dasharray="4 4"') + f'<g {LINE} stroke-width="1.5"><path d="M18 100q10 -12 20 0t20 0M22 110q9 -9 18 0t18 0M26 90q7 -8 14 0t14 0"/></g>'
    for a, b in ((186, 78), (206, 82), (200, 94), (195, 96), (190, 98), (184, 110), (207, 108)): s += dot(a, b, 2.4, True)
    return svg(240, 142, 'Left: swirling wind at the start. Right: the stars of Orion at the end. A dashed arch joins them', s + text(40, 134, 'angry wind', 13) + text(196, 134, 'still stars', 13) + text(120, 66, 'same night', 12))


def c_ct():
    s = ''
    for i, t in enumerate(('one X-ray: a flat shadow', 'CT: hundreds of slices')):
        y = 34 + i * 66; d = body(30, y, 180, .9)
        s += (f'<path d="{d}" fill-opacity=".3"/>' if not i else f'<path d="{d}" fill="{GOLD}" fill-opacity=".25"/>') + ln(d, 1.2) + text(120, y + 32, t, 12)
        if i:
            p = ''.join(f'M{f(30+j*1.8)} {f(y-half_w(j)*1.62)}v{f(3.24*half_w(j))}' for j in range(3, 99, 3))
            s += f'<path d="{p}" fill="none" stroke="{GOLD}" stroke-width="1.6"/>'
    return svg(240, 138, 'The same body as one grey shadow and as a row of gold slices', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, d in dict(coffins=coffins(), looks=looks(), family=family(), time=time(), slices=slices(), orion=orion(), news=c_news(), name=c_name(), two_r=c_two_r(), ring=c_ring(), ct=c_ct()).items():
        open(f'{out}/{name}.svg', 'w').write(d); print(name, len(d))
