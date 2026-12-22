"""Openers, figures, plate and cover drawing for the Library book *Ideas* (content/library/ideas/, 22 Dec 2026).
Twelve openers, each with the title's own type doing the idea (no template repeated); one explaining figure per idea;
the plate: a student reading under a giant dandelion, twelve seeds leaving on one breath, one of them gold.
python3 scripts/art/ideas.py <outdir>   -> writes openers/<n>.svg into the book, and <outdir>/fig-<n>.svg, plate.svg, cover.svg"""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import brush, hatch, poly, catmull, rel, GOLD, f
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union

BOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'library', 'ideas')
R = random.Random(12)
W, H = 360, 480


def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def T(x, y, s, size, anchor='middle', cls='', rot=None, italic=False, weight=None, ls=None, op=None, fit=None):
    a = [f'x="{f(x)}"', f'y="{f(y)}"', f'font-size="{f(size)}"']
    if anchor != 'start': a.append(f'text-anchor="{anchor}"')
    if cls: a.append(f'class="{cls}"')
    if rot is not None: a.append(f'transform="rotate({f(rot)} {f(x)} {f(y)})"')
    if italic: a.append('font-style="italic"')
    if weight: a.append(f'font-weight="{weight}"')
    if ls is not None: a.append(f'letter-spacing="{f(ls)}"')
    if op is not None: a.append(f'opacity="{op}"')
    if fit: a.append(f'textLength="{f(fit)}" lengthAdjust="spacingAndGlyphs"')
    return f'<text {" ".join(a)}>{esc(s)}</text>'


def kick(n, x=28, y=40, anchor='start'): return T(x, y, f'IDEA {n}', 10, anchor, 'k', ls=2.2)


def ink(paths, cls=None, colour=None):
    """a group of filled brush strokes"""
    d = ''.join(p.split(' d="')[1].split('"')[0] for p in paths)
    a = f'class="{cls}"' if cls else f'fill="{colour or "currentColor"}"'
    return f'<path {a} stroke="none" d="{d}"/>'


def st(d, w=1.2, cls=None, colour=None, dash=None, op=None, fill=None):
    a = [f'd="{d}"', f'stroke-width="{w}"']
    if cls: a.append(f'class="{cls}"')
    if colour: a.append(f'stroke="{colour}"')
    if dash: a.append(f'stroke-dasharray="{dash}"')
    if op: a.append(f'opacity="{op}"')
    if fill: a.append(f'fill="{fill}"')
    return f'<path {" ".join(a)}/>'


def ht(*a, cls=None, **k):
    s = hatch(*a, **k)
    return s.replace('<path ', f'<path class="{cls}" ') if cls and s else s


def pth(pts): return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts)


def wrap(w, h, label, body, fig=False):
    extra = ' font-size="12"' if fig else ''
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" fill="none" stroke="currentColor" stroke-width="1.2" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}>' + ''.join(body) + '</svg>')


openers, figs = [], {}


def opener(n, after, label, line, body):
    os.makedirs(os.path.join(BOOK, 'openers'), exist_ok=True)
    open(os.path.join(BOOK, 'openers', f'{n}.svg'), 'w').write(wrap(W, H, label, body) + '\n')
    openers.append({'after': after, 'svg': f'openers/{n}.svg', 'line': line})


# ============================== OPENERS ==============================
# 1 Game theory: two heads, and between them the thought that never ends
def head(dx=0, flip=False):
    p = [(34, 500), (34, 440), (44, 424), (64, 420), (74, 410), (73, 398), (70, 391), (77, 384), (73, 377), (79, 369), (76, 357), (92, 345),
         (88, 335), (72, 306), (68, 292), (73, 278), (70, 240), (54, 206), (22, 184), (-14, 178)]
    p = catmull(p, 6) + [(-14, 500)]
    return [(W - x, y) for x, y in p] if flip else p


L, Rt = Polygon(head()).buffer(0), Polygon(head(flip=True)).buffer(0)
frame = box(0, 0, W, H)
b = [kick(1), T(26, 90, 'Game theory', 46, 'start', weight=700)]
b.append(f'<path d="{pth(list(L.intersection(frame).exterior.coords))}Z" fill="currentColor" stroke="none"/>')
RR = Rt.intersection(frame)
b.append(ink([brush([(W - x, y) for x, y in catmull(head()[:-1][::6], 6) if y < 481], w=2.0, start=.05, end=.05, wob=0, smooth=False)]))
b.append(ht(RR, 60, 4.2, .7, cls='u'))
b.append(ht(RR.intersection(box(310, 0, 360, 480)), -30, 4.2, .6, cls='u'))
y = 214
for s, size in [('I think', 28), ('that you think', 24), ('that I think', 19.5), ('that you think', 15.5), ('that I think', 12.5), ('that you think', 9.6), ('that I think', 7.4), ('that you think', 5.6)]:
    b.append(T(180, y, s, size, italic=True)); y += size * 1.32 + 3
b.append(f'<circle cx="180" cy="{f(y+4)}" r="3.4" fill="{GOLD}" stroke="none"/>')
opener(1, 'Game theory', 'Two faces in profile look at each other; between them the words I think that you think that I think shrink away to a gold dot.',
       'What should you do, when what you should do depends on what they do?', b)

# 2 Neuroplasticity: "again" grows, and what grows from it is a nerve cell
b = [kick(2), T(28, 86, 'Neuroplasticity', 38.5, 'start', weight=700)]
y = 122
for i, size in enumerate([9, 12, 16, 22, 31, 44, 64]):
    y += size * .82 if i else 0
    b.append(T(180, y, 'again', size, italic=True, weight=700 if i > 4 else None, op=round(.35 + .65 * i / 6, 2)))
    y += 4
tw, tips = [], []


def grow(x, y, a, ln, w, d):
    x2, y2 = x + ln * math.cos(a), y + ln * math.sin(a)
    m = ((x + x2) / 2 + R.uniform(-4, 4), (y + y2) / 2 + R.uniform(-3, 3))
    tw.append(brush([(x, y), m, (x2, y2)], w=w, start=0, end=.7 if d == 0 else 0, wob=.3))
    if d == 0: tips.append((x2, y2)); return
    for s in (-1, 1):
        grow(x2, y2, a + s * R.uniform(.28, .6), ln * R.uniform(.66, .86), w * .66, d - 1)


for x0, a in [(128, 2.1), (166, 1.75), (200, 1.35), (236, 1.0)]:
    grow(x0, y + 4, a, 42, 4.6, 4)
b.append(ink(tw))
for i, (x, yy) in enumerate(tips):
    if i % 3 == 0: b.append(f'<circle cx="{f(x)}" cy="{f(yy)}" r="1.7" class="uf" stroke="none"/>')
g = max(tips, key=lambda p: p[1] - abs(p[0] - 190) * .2)
b.append(f'<circle cx="{f(g[0])}" cy="{f(g[1]+2)}" r="5" fill="{GOLD}" stroke="none"/>')
opener(2, 'Neuroplasticity', 'The word again, written seven times and larger each time; from the last one the branches of a nerve cell grow, with one gold tip.',
       'You are not stuck with the brain you woke up with.', b)

# 3 First principles: dig through what people say, down to what must be true
b = [kick(3), T(28, 92, 'First', 48, 'start', weight=700), T(28, 136, 'principles', 48, 'start', weight=700)]
ys = [160, 208, 254, 300, 346, 398]
sx0, sx1 = 264, 312
for i, yy in enumerate(ys):
    for x0, x1 in [(0, sx0), (sx1, 360)]:
        n = max(3, int((x1 - x0) / 22))
        pts = [(x0 + (x1 - x0) * k / n, yy + (R.uniform(-2.4, 2.4) if 0 < k < n else 0)) for k in range(n + 1)]
        b.append(ink([brush(pts, w=1.9 if i in (0, 5) else 1.0, start=.02, end=.02, wob=.2)]))
for k, s in enumerate(['“Everyone does it this way.”', '“It has always been so.”', '“The guidebook says so.”', '“Sir said so.”']):
    yy = ys[k] + 30
    b.append(T(28, yy, s, 15.5, 'start', 'm', italic=True))
    b.append(ink([brush([(24, yy - 3), (90, yy - 6), (28 + len(s) * 6.7, yy - 4)], w=1.1, wob=.4)], 'uf'))
for k in range(4):   # each stratum its own texture on the far side
    b.append(ht(box(sx1 + 2, ys[k] + 4, 360, ys[k + 1] - 4), [0, 45, -45, 90][k], 5, .6, cls='u'))
b.append(ht(box(sx0 - 26, ys[4] + 6, sx0 - 2, ys[5] - 5), 0, 5, .6, cls='u'))
b.append(ht(box(sx1 + 2, ys[4] + 4, 360, ys[5] - 4), 0, 5, .6, cls='u'))
b.append(ink([brush([(sx0, 160), (sx0 - 2, 240), (sx0 + 1, 320), (sx0, 398)], w=1.8, start=.02, end=.02), brush([(sx1, 160), (sx1 + 2, 250), (sx1 - 1, 330), (sx1, 398)], w=1.8, start=.02, end=.02)]))
b.append(st('M294 152V392M306 152V392' + ''.join(f'M294 {v}h12' for v in range(160, 392, 11)), .9))
b.append(st('M0 402H360', 5, colour=GOLD))
b.append(T(28, 376, 'What must be true?', 21, 'start', weight=700))
rock = box(0, 407, 360, 480)
b.append(ht(rock, 28, 6, .8)); b.append(ht(box(0, 440, 360, 480), -40, 6, .6))
# the digger, small, standing on bedrock
b.append(f'<circle cx="279" cy="368" r="4" fill="currentColor" stroke="none"/>')
b.append(ink([brush([(279, 372), (278, 386)], w=5, start=.1, end=.1, wob=0), brush([(278, 385), (274, 399)], w=2, end=0, wob=0), brush([(278, 385), (283, 399)], w=2, end=0, wob=0), brush([(279, 376), (288, 384)], w=1.7, wob=0), brush([(290, 372), (285, 398)], w=1.4, wob=0)]))
opener(3, 'First principles', 'The title stands on the ground; a shaft with a ladder goes down through layers of borrowed reasons, each crossed out, to a gold line of bedrock where a small digger stands beside the words What must be true?',
       'Dig until you reach something you do not have to take on trust.', b)

# 4 Second-order thinking: one stone, and the question that keeps widening
b = [kick(4), T(28, 92, 'Second-order', 46, 'start', weight=700), T(28, 138, 'thinking', 46, 'start', weight=700)]
cx, cy = 180, 330
for i, (rx, size) in enumerate([(24, 0), (56, 11.5), (96, 15), (142, 19), (196, 23)]):
    ry = rx * .46
    pts = [(cx + rx * math.cos(a) + R.uniform(-.5, .5), cy + ry * math.sin(a)) for a in [k * math.tau / 60 for k in range(61)]]
    seg = LineString(pts).intersection(box(-5, 150, 365, 480))
    for gm in getattr(seg, 'geoms', [seg]):
        b.append(st(pth(list(gm.coords)), round(1.9 - i * .3, 2), cls='u' if i % 2 else None, op=round(1 - i * .12, 2)))
    if size:   # the question set letter by letter along the front of the ring
        r2x, r2y = rx - 1, ry + size * .95
        adv = {'a': .56, 'n': .6, 'd': .57, 't': .37, 'h': .59, 'e': .47, 'w': .82, '?': .42, ' ': .24}
        word = 'and then what?'; tot = sum(adv[c_] for c_ in word) * size; pos = -tot / 2
        for c_ in word:
            mid = pos + adv[c_] * size / 2; pos += adv[c_] * size
            th = math.asin(max(-1, min(1, mid / r2x)))
            tx, ty = cx + r2x * math.sin(th), cy + r2y * math.cos(th)
            if c_ != ' ': b.append(T(tx, ty, c_, size, italic=True, rot=-math.degrees(math.atan2(r2y * math.sin(th), r2x * math.cos(th)))))
b.append(f'<path d="{rel(catmull([(172, 246), (181, 240), (190, 247), (188, 258), (177, 260), (170, 254), (172, 246)], 5))}" fill="{GOLD}" stroke="none"/>')
b.append(ink([brush([(180, 168), (180, 230)], w=1.3), brush([(170, 190), (170, 236)], w=.9), brush([(190, 184), (190, 234)], w=.9)]))
b.append(ink([brush([(166, 326), (158, 306)], w=1.4, start=0), brush([(174, 322), (170, 296)], w=1.6, start=0), brush([(186, 322), (190, 298)], w=1.6, start=0), brush([(194, 326), (203, 308)], w=1.4, start=0)]))
opener(4, 'Second-order thinking', 'A gold stone falls into still water; on every ring that spreads from it is written the question, and then what?',
       'Every action is a stone in water. Most people watch the splash.', b)

# 5 Systems thinking: the title is a mobile; pull one letter and all of it tilts
b = [kick(5)]
arms, strings = [], []


def arm(p, a, c): arms.append(brush([a, ((a[0] + p[0]) / 2, (a[1] + p[1]) / 2 - 5), p, ((c[0] + p[0]) / 2, (c[1] + p[1]) / 2 - 5), c], w=2.2, start=.06, end=.06, wob=0))


def s(x, y0, y1): strings.append(f'M{f(x)} {f(y0)}V{f(y1)}')


s(190, 0, 92); arm((190, 92), (84, 66), (300, 124))
s(84, 66, 112); arm((84, 112), (36, 98), (132, 130))
s(300, 124, 168); arm((300, 168), (232, 146), (334, 182))
s(132, 130, 176); arm((132, 176), (100, 166), (166, 188))
s(232, 146, 206); arm((232, 206), (206, 198), (262, 218))
for ch, x, y0, y1 in [('S', 36, 98, 176), ('Y', 100, 166, 262), ('S', 166, 188, 300), ('T', 206, 198, 262), ('E', 262, 218, 312), ('M', 328, 180, 246)]:
    s(x, y0, y1 - 37); b.append(T(x, y1, ch, 52, weight=700))
s(328, 246, 330); b.append(T(328, 367, 'S', 52, cls='g', weight=700))
b.append(ink(arms)); b.append(st(''.join(strings), .8))
b.append(ink([brush([(338, 384), (338, 412)], w=1.6, end=.1), brush([(332, 404), (338, 413), (344, 404)], w=1.4)], colour=GOLD))
b.append(T(28, 400, 'thinking', 50, 'start', weight=700))
b.append(T(28, 432, 'Pull one letter and', 13.5, 'start', 'm', italic=True) + T(28, 450, 'every other letter moves.', 13.5, 'start', 'm', italic=True))
opener(5, 'Systems thinking', 'The letters of SYSTEMS hang from the arms of a mobile; the last S, in gold, is pulled down and every arm tilts.',
       'Stop looking at the parts. Look at the strings between them.', b)

# 6 Cognitive biases: the Ponzo illusion, played with the word itself
b = [kick(6), T(28, 90, 'Cognitive biases', 37, 'start', weight=700)]
vx, vy = 180, 96
rail = lambda sx, yy: vx + sx * (yy - vy) * .40
top, bot = 158, 470
b.append(ink([brush([(rail(-1, top), top), (rail(-1, bot), bot)], w=3.2, start=.6, end=0, wob=.1), brush([(rail(1, top), top), (rail(1, bot), bot)], w=3.2, start=.6, end=0, wob=.1)]))
yy, gap = top + 4, 9
sl = []
while yy < bot:
    if not (196 < yy < 250 or 384 < yy < 438):
        e = (yy - vy) * .06
        sl.append(brush([(rail(-1, yy) - e, yy), (rail(1, yy) + e, yy)], w=.8 + (yy - top) * .012, start=.04, end=.04, wob=.2))
    yy += gap; gap *= 1.17
b.append(ink(sl, 'uf'))
for yy in (240, 428):
    b.append(T(180, yy, 'BIAS', 48, weight=700, fit=122))
b.append(st('M119 254V260H241V254', 1.4, colour=GOLD)); b.append(st('M119 442V448H241V442', 1.4, colour=GOLD))
opener(6, 'Cognitive biases', 'The word BIAS printed twice at exactly the same size between railway lines that run together in the distance; the upper one looks larger.',
       'Which BIAS is bigger? Now measure them. Knowing the answer does not switch it off.', b)

# 7 Behavioural economics: a price tag that works on you while you read it
b = [kick(7), T(28, 88, 'Behavioural', 46, 'start', weight=700), T(28, 134, 'economics', 46, 'start', weight=700)]
tag = Polygon([(66, 218), (108, 186), (330, 186), (330, 392), (66, 392), (30, 340), (30, 262)])
tag = Polygon([(98, 184), (324, 184), (324, 384), (98, 384), (40, 320), (40, 248)])
from shapely.affinity import rotate, translate, scale
tg = rotate(tag, -7, origin=(180, 284)); sh = translate(tg, 9, 10).difference(tg)
P = list(tg.exterior.coords)
for a_, c_ in zip(P, P[1:]): b.append(ink([brush([a_, ((a_[0] + c_[0]) / 2 + R.uniform(-1, 1), (a_[1] + c_[1]) / 2 + R.uniform(-1, 1)), c_], w=2.2, start=.05, end=.05, wob=.2)]))
b.append(ht(sh, 45, 3, .8))
hole = rotate(Point(74, 284), -7, origin=(180, 284))
b.append(f'<circle cx="{f(hole.x)}" cy="{f(hole.y)}" r="9" stroke-width="1.8"/>')
b.append(ink([brush([(hole.x, hole.y), (44, 262), (4, 268), (-10, 220)], w=2, start=0, end=0), brush([(hole.x, hole.y), (50, 306), (14, 310), (-10, 262)], w=1.6, start=0, end=0)], colour=GOLD))
b.append(f'<g transform="rotate(-7 180 284)">' + T(212, 236, '₹1,000', 34, op=.75) + T(212, 330, '₹999', 84, weight=700) + T(212, 362, 'only today', 15, italic=True, cls='m') + '</g>')
b.append(ink([brush([(152, 236), (212, 222), (272, 206)], w=2.6)], 'uf'))
b.append(T(180, 438, 'One rupee less. Why did it feel like more?', 14, italic=True, cls='m'))
opener(7, 'Behavioural economics', 'A big price tag on a gold string: one thousand rupees struck out, and 999 rupees in huge figures.',
       'How people really choose, and not how a calculator would.', b)

# 8 Metacognition: a lens held over your own sentence
b = [kick(8), T(28, 88, 'Metacognition', 41.5, 'start', weight=700)]
b.append(T(26, 264, 'I', 38, 'start')); b.append(T(278, 264, 'this', 38, 'start'))
b.append(T(24, 330, 'chapter.', 40, 'start', op=.9))
c = Point(168, 246).buffer(92)
b[-1] = T(26, 392, 'chapter.', 38, 'start')
ring = [(168 + 92 * math.cos(a), 246 + 92 * math.sin(a)) for a in [k * math.tau / 80 for k in range(81)]]
ring2 = [(168 + 84 * math.cos(a), 246 + 84 * math.sin(a)) for a in [k * math.tau / 80 for k in range(81)]]
b.append(st(pth(ring) + 'Z', 3.4)); b.append(st(pth(ring2) + 'Z', 1.4, colour=GOLD))
b.append(T(168, 268, 'know', 57, weight=700))
b.append(T(168, 298, 'or only recognise?', 14, italic=True, cls='m'))
b.append(st('M102 204A76 76 0 0 1 146 172', 1.2, cls='u'))
han = Polygon([(231, 315), (241, 305), (330, 408), (312, 424)])
b.append(ht(han, 50, 2.4, 1.0)); b.append(st(pth(list(han.exterior.coords)) + 'Z', 1.8))
b.append(T(28, 440, 'Look at your thinking', 13.5, 'start', 'm', italic=True) + T(28, 458, 'the way you look at an answer.', 13.5, 'start', 'm', italic=True))
opener(8, 'Metacognition', 'The sentence I know this chapter, with a magnifying glass held over the word know; under it, smaller, the words or only recognise?',
       'The most useful thing you can study is the one doing the studying.', b)

# 9 Incentive structures: the tail is what was paid for
b = [kick(9), T(28, 94, 'Incentive', 50, 'start', weight=700), T(28, 140, 'structures', 50, 'start', weight=700)]
body = [(330, 392), (322, 374), (304, 358), (290, 350), (262, 330), (222, 322), (186, 336), (166, 366), (168, 396), (196, 410), (250, 410), (296, 406), (318, 402), (330, 392)]
bp = Polygon(catmull(body, 6)).buffer(0)
b.append(ink([brush(body, w=2.6, start=.02, end=.02, wob=.3)]))
b.append(ht(bp.intersection(Polygon([(150, 372), (300, 384), (330, 420), (150, 420)])), 30, 3.2, .8))
b.append(ht(bp.intersection(Polygon([(150, 300), (214, 318), (196, 420), (150, 420)])), -50, 3.4, .7, cls='u'))
fur = []
for _ in range(60):
    x, yy = R.uniform(190, 292), R.uniform(332, 378)
    if bp.buffer(-6).contains(Point(x, yy)): fur.append(brush([(x, yy), (x - 7, yy + 3)], w=.9, wob=0))
b.append(ink(fur))
b.append(ink([brush([(288, 352), (276, 336), (286, 326), (300, 336), (302, 354)], w=2, wob=.1), brush([(236, 409), (232, 424), (244, 427)], w=2.4, wob=0), brush([(196, 409), (190, 425), (206, 427)], w=2.6, wob=0), brush([(286, 406), (286, 423), (298, 426)], w=2.2, wob=0), brush([(270, 408), (268, 422), (278, 425)], w=1.8, wob=0)]))
b.append('<circle cx="309" cy="373" r="2.8" fill="currentColor" stroke="none"/>')
b.append(st('M322 390l30 -8M322 393l32 2M320 396l28 10', .7))
tail = [(140, 384), (96, 396), (48, 376), (26, 318), (44, 252), (110, 214), (190, 212), (262, 186), (336, 178)]
b.append(ink([brush(tail, w=5.2, start=0, end=.9, wob=.6, n=8)]))
tc = catmull(tail, 8)
b.append(st(''.join(f'M{f(x-2)} {f(yy-3)}l3 6' for x, yy in tc[2:46:2]), .6, cls='u'))
b.append(st('M153 362V404', 1.4, dash='3 4'))
b.append(f'<circle cx="112" cy="300" r="26" fill="{GOLD}" stroke="none"/><circle cx="112" cy="300" r="21" stroke-width="1"/>')
b.append(T(112, 311, '1¢', 26, weight=700))
b.append(T(180, 458, 'They paid for the tail. They got the tail.', 14, italic=True, cls='m'))
opener(9, 'Incentive structures', 'A lively rat walks off without its tail; the long tail curls up under the title, and beside it lies a gold one-cent coin.',
       'You do not get what you want. You get what you pay for.', b)

# 10 Asymmetric risk: the word itself is the payoff curve
b = [kick(10)]
x = 26
word = 'Asymmetric'
adv = [.70, .44, .52, .92, .92, .50, .36, .44, .31, .50]
for i, ch in enumerate(word):
    size = 14.5 * 1.268 ** i
    yy = 372 - 214 * (i / 9) ** 2.1
    b.append(T(x, yy, ch, size, 'start', 'g' if i == 9 else '', weight=700, rot=-min(18, i * 2.2)))
    x += adv[i] * size * .93
b.append(ink([brush([(0, 388), (180, 387), (360, 389)], w=2.2, start=0, end=0)]))
b.append(ht(box(0, 391, 360, 402), 45, 5, .8))
b.append(T(26, 446, 'risk', 50, 'start', weight=700))
b.append(T(140, 428, 'The floor: all you can lose.', 13.5, 'start', 'm', italic=True) + T(140, 446, 'The ceiling: look up.', 13.5, 'start', 'm', italic=True))
b.append(st('M330 60V20M322 30l8 -11 8 11', 1.6, colour=GOLD))
opener(10, 'Asymmetric risk', 'The word Asymmetric starts tiny just above a solid floor and grows letter by letter up a steepening curve; the last letter is gold.',
       'Look for the bets that can cost you a stamp and change your life.', b)

# 11 Human nature: a hand stencilled on a cave wall, touching a screen
b = [kick(11), T(28, 88, 'Human nature', 42, 'start', weight=700)]
fing = [((152, 336), (88, 278), 12), ((160, 300), (128, 194), 11), ((180, 296), (178, 168), 11.5), ((200, 300), (226, 186), 11), ((218, 318), (270, 228), 9.5)]
palm = Polygon(catmull([(146, 316), (152, 292), (180, 284), (212, 290), (230, 316), (226, 362), (212, 398), (164, 398), (146, 360), (146, 316)], 6)).buffer(2)
wrist = Polygon([(166, 380), (210, 380), (216, 500), (160, 500)])
hand = unary_union([palm, wrist] + [LineString([a, c]).buffer(r) for a, c, r in fing]).buffer(-3).buffer(6).buffer(-3)
hand = translate(hand, 2, 0)
dots = {0: [], 1: [], 2: []}
n = 0
while n < 2100:
    x, yy = R.uniform(4, 356), R.uniform(112, 476)
    p = Point(x, yy); d = hand.distance(p)
    if d <= .8 or (yy < 118 + 6 * math.sin(x / 20)): continue
    if R.random() < math.exp(-d / 17):
        dots[0 if d < 9 else R.choice([0, 1, 1, 2])].append(f'M{f(x)} {f(yy)}h.1'); n += 1
b.append(st(''.join(dots[0]), 2.6)); b.append(st(''.join(dots[1]), 1.9, cls='u')); b.append(st(''.join(dots[2]), 3.4, cls='u'))
for r, w in [(7, 2.4), (15, 1.6), (24, 1.0)]:
    b.append(f'<circle cx="180" cy="176" r="{r}" stroke="{GOLD}" stroke-width="{w}"/>')
opener(11, 'Human nature', 'A hand stencilled in sprayed dots, as on a cave wall; round one fingertip are the small gold rings of a touch on a screen.',
       'The oldest hand on the cave wall would fit your phone.', b)

# 12 Stoicism: the two I's are columns, and the weather is outside
b = [kick(12)]
rain = []
for _ in range(150):
    x, yy = R.uniform(-10, 370), R.uniform(66, 330); l = R.uniform(12, 30)
    if (134 < x < 252 and yy > 96) or yy + l > 340: continue
    if yy + l > 286 and 14 < x < 346: continue
    rain.append(brush([(x, yy), (x - l * .45, yy + l)], w=1.0, wob=0))
b.append(ink(rain, 'uf'))
base = 340
for ch, x in [('S', 34), ('T', 74), ('O', 118), ('C', 190), ('S', 266), ('M', 316)]: b.append(T(x, base, ch, 52, weight=700))
cl = []
for cx in (155, 226):
    for dx, w in [(-9, 2), (-3, .9), (3, .9), (9, 2)]: cl.append(brush([(cx + dx, 172), (cx + dx * 1.12, base - 5)], w=w, start=0, end=0, wob=.1))
    cl += [brush([(cx - 14, 168), (cx + 14, 168)], w=3.4, start=0, end=0, wob=0), brush([(cx - 14, base - 2), (cx + 14, base - 2)], w=4, start=0, end=0, wob=0)]
cl += [brush([(132, 160), (249, 160)], w=2.2, start=0, end=0, wob=0), brush([(132, 148), (249, 148)], w=2.2, start=0, end=0, wob=0), brush([(132, 160), (132, 148)], w=2, start=0, end=0, wob=0), brush([(249, 160), (249, 148)], w=2, start=0, end=0, wob=0),
       brush([(126, 147), (190, 112), (255, 147)], w=2.6, start=0, end=0, wob=0, smooth=False)]
b.append(ink(cl)); b.append(ht(Polygon([(142, 144), (190, 118), (239, 144)]), 45, 4, .7))
b.append(st('M190 160V206', .8)); b.append(ink([brush([(180, 212), (190, 218), (201, 212)], w=2.4, wob=0), brush([(180, 212), (201, 212)], w=1.2, wob=0)]))
b.append(f'<path d="M190 210c-7 -6 -2 -11 0 -17c3 6 8 11 0 17z" fill="{GOLD}" stroke="none"/>')
b.append(ink([brush([(6, 348), (354, 348)], w=2.4, start=0, end=0, wob=.2), brush([(0, 358), (360, 358)], w=2.4, start=0, end=0, wob=.2)]))
wv = []
for j in range(6):
    yy = 374 + j * 16
    pts = [(k * 15 - 10, yy + (6.5 - j * .5) * math.sin(k * 1.15 + j * 1.9) + R.uniform(-1, 1)) for k in range(27)]
    wv.append(brush(pts, w=2.4 - j * .25, start=.05, end=.05, wob=.2))
b.append(ink(wv, 'uf'))
opener(12, 'Stoicism', 'The word STOICISM on two steps above a rough sea; its two letters I are the columns of a small porch, with a gold lamp burning steadily between them while rain falls all round.',
       'The storm is not up to you. The lamp is.', b)

json.dump({'about': 'Openers (our own drawings): scripts/art/ideas.py', 'openers': openers}, open(os.path.join(BOOK, 'openers.json'), 'w'), ensure_ascii=False, indent=2)


# ============================== FIGURES ==============================
def t(x, y, s_, size=12, anchor='start', weight=None, italic=False, col='currentColor', op=None):
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" font-family="inherit" fill="{col}" stroke="none"' + (f' text-anchor="{anchor}"' if anchor != 'start' else '')
            + (f' font-weight="{weight}"' if weight else '') + (' font-style="italic"' if italic else '') + (f' opacity="{op}"' if op else '') + f'>{esc(s_)}</text>')


def rect(x, y, w, h, sw=1.2, extra=''): return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" stroke-width="{sw}" {extra}/>'


# 1 payoff table
b = [t(222, 16, 'Stall B', 13, 'middle', 700), t(156, 36, 'keeps ₹20', 12, 'middle'), t(288, 36, 'cuts to ₹15', 12, 'middle'),
     t(6, 80, 'Stall A', 13, 'start', 700), t(6, 97, 'keeps ₹20', 12), t(6, 160, 'cuts to ₹15', 12)]
for (x, y0, a_, c_) in [(90, 46, '600', '600'), (222, 46, '200', '800'), (90, 122, '800', '200'), (222, 122, '400', '400')]:
    b += [rect(x, y0, 132, 76), st(f'M{x} {y0+76}L{x+132} {y0}', .5, op=.5), t(x + 34, y0 + 62, a_, 19, 'middle', 700), t(x + 98, y0 + 28, c_, 19, 'middle', 700, col='currentColor')]
b.insert(0, ht(box(223, 123, 353, 197), 45, 6, .7, cls='u'))
b.append(st('M222 122h132v76h-132z', 2.6, colour=GOLD))
figs[1] = wrap(360, 204, 'Payoff table for two tea stalls. Both keep the price: 600 each. One cuts: the cutter earns 800 and the other 200. Both cut: 400 each, outlined in gold', b, True)

# 2 footpath
b = []
for k, (cap, ways, w) in enumerate([('once', 1, .7), ('ten times', 10, .8), ('a hundred times', 34, 1.0)]):
    x0 = 6 + k * 119
    b.append(rect(x0, 8, 110, 126, 1))
    path = [(x0 + 20, 132), (x0 + 34, 104), (x0 + 66, 84), (x0 + 58, 54), (x0 + 88, 10)]
    pc = catmull(path, 6); corridor = LineString(pc).buffer([2.5, 5, 8][k])
    gr = []
    for _ in range(330):
        x, y0 = R.uniform(x0 + 4, x0 + 105), R.uniform(16, 130)
        if corridor.contains(Point(x, y0)) and R.random() < [.35, .8, 1][k]: continue
        gr.append(f'M{f(x)} {f(y0)}l{f(R.uniform(-1.6, 1.6))} {f(-R.uniform(3.5, 7))}')
    b.append(st(''.join(gr), .7, cls='u', op=.85))
    if k == 2:
        for sgn in (-1, 1): b.append(ink([brush([(x + sgn * 7.4, y0) for x, y0 in pc], w=1.3, start=.05, end=.05, wob=.4, smooth=False)]))
        b.append(st(pth(pc), 2, colour=GOLD, dash='1 6'))
    elif k == 1: b.append(st(pth(pc), 1.2, dash='2 5'))
    b.append(t(x0 + 55, 152, cap, 12, 'middle', 700 if k == 2 else None))
figs[2] = wrap(360, 160, 'Three squares of tall grass: walked across once, there is hardly a trace; ten times, a faint line; a hundred times, a clear path', b, True)

# 3 Eratosthenes
b = []
cx, cy, r = 150, 274, 170
ang = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
arc = [ang(a) for a in range(50, 131, 2)]
b.append(ink([brush(arc, w=2.2, start=.05, end=.05, wob=0, smooth=False)]))
S, A = ang(74), ang(104)     # angle exaggerated, said in the caption
# rays are parallel to the radius at Syene
ux, uy = (S[0] - cx) / r, (S[1] - cy) / r
for q in (-.7, -.35, 0, .35):
    bx, by = S[0] - uy * q * 150, S[1] + ux * q * 150
for (px, py) in (S, A):
    pass
nx, ny = -uy, ux
for off in (-120, -88, -44, 0, 36):
    p0 = (S[0] + nx * off + ux * 74, S[1] + ny * off + uy * 74); p1 = (S[0] + nx * off + ux * 22, S[1] + ny * off + uy * 22)
    b.append(st(pth([p0, p1]), 1.3, colour=GOLD))
b.append(st(pth([S, (cx, cy)]), .9, dash='4 4')); b.append(st(pth([A, (cx, cy)]), .9, dash='4 4'))
vA = ((A[0] - cx) / r, (A[1] - cy) / r)
topA = (A[0] + vA[0] * 34, A[1] + vA[1] * 34)
b.append(st(pth([A, topA]), 3)); 
tt = 34 / (ux * vA[0] + uy * vA[1]) * 0 + 34
b.append(st(pth([topA, (topA[0] - ux * 36, topA[1] - uy * 36)]), 1.2, colour=GOLD, dash='3 3'))
b.append(st(pth([(S[0] - 5, S[1] + 1), (S[0] - 5 - ux * 22, S[1] - uy * 22)]) + pth([(S[0] + 5, S[1] + 2), (S[0] + 5 - ux * 22, S[1] - uy * 22 + 1)]), 1.4))
b.append(st(f'M{f(cx+46*math.cos(math.radians(74)))} {f(cy-46*math.sin(math.radians(74)))}A46 46 0 0 0 {f(cx+46*math.cos(math.radians(104)))} {f(cy-46*math.sin(math.radians(104)))}', 1.8, cls='u'))
b += [t(150, 216, '7.2°', 13, 'middle', 700), t(206, 186, 'Syene: the sun shines', 12), t(206, 201, 'straight down a well', 12), t(4, 50, 'Alexandria:', 12), t(4, 65, 'a stick casts', 12), t(4, 80, 'a shadow', 12), t(356, 24, 'sunlight,', 12, 'end', italic=True), t(356, 39, 'all parallel', 12, 'end', italic=True), t(172, 270, 'centre of the Earth', 11)]
figs[3] = wrap(360, 282, 'A slice of the round Earth. Parallel sunlight goes straight down a well at Syene but makes an angle of 7.2 degrees with a stick at Alexandria; the same angle appears at the centre of the Earth', b, True)

# 4 sparrows: three steps down a stair of consequences
b = []
items = [('First order', 'Fewer sparrows,', 'more grain.'), ('Second order', 'Fewer sparrows,', 'more insects.'), ('Third order', 'More insects,', 'far less grain.')]
for k, (h_, l1, l2) in enumerate(items):
    x0, y0 = 6 + k * 119, 34 + k * 26
    b += [rect(x0, y0, 110, 66, 1.4, 'rx="3"'), t(x0 + 8, y0 + 18, h_, 12, weight=700), t(x0 + 8, y0 + 37, l1, 11.5), t(x0 + 8, y0 + 53, l2, 11.5)]
    if k < 2: b.append(st(f'M{x0+110} {y0+46}h8l-4 -4m4 4l-4 4', 1.6))
b.insert(0, ht(box(245, 87, 353, 151), 45, 5, .7, cls='u', exclude=box(249, 90, 350, 145)))
b.append(st('M244 86h110v66h-110z', 2.4, colour=GOLD))
b.append(ink([brush([(20, 20), (27, 11), (38, 12), (44, 17), (58, 14)], w=2, wob=0), brush([(20, 20), (32, 26), (44, 17)], w=1.8, wob=0), brush([(20, 20), (14, 21)], w=1.8, start=.8, end=0, wob=0)]))
b.append(st('M30 25l-2 7M35 25l0 7', 1)); b.append(t(66, 24, 'China, 1958', 12, italic=True))
b.append(t(6, 172, 'Most plans stop thinking in the first box.', 12, italic=True))
figs[4] = wrap(360, 180, 'Three boxes stepping down. First order: fewer sparrows, more grain. Second order: fewer sparrows, more insects. Third order: more insects, far less grain', b, True)


# 5 shower: simulate a tap with a delay
def shower(gain, delay=6, n=60):
    tap, temp, out = 18.0, [18.0] * (delay + 1), []
    for _ in range(n):
        now = temp[-delay - 1] if len(temp) > delay else 18
        tap = max(12, min(62, tap + gain * (38 - now)))
        temp.append(tap); out.append(now)
    return out


X = lambda i: 40 + i * 5.2
Y = lambda v: 176 - (v - 10) * 2.9
b = [st('M40 14V178H352', 1.4), t(40, 196, 'time under the shower →', 11.5), t(6, 24, 'hot', 11.5), t(6, 174, 'cold', 11.5)]
b.append(st(f'M40 {f(Y(38))}H350', 6, colour=GOLD, op=.45)); b.append(t(6, Y(38) - 3, 'just', 11.5, italic=True) + t(6, Y(38) + 10, 'right', 11.5, italic=True))
bad, good = shower(.30), shower(.045)
b.append(st(pth([(X(i), Y(v)) for i, v in enumerate(bad)]), 1.8)); b.append(st(pth([(X(i), Y(v)) for i, v in enumerate(good)]), 2.4, cls='u'))
b += [st('M40 216h22', 1.8), t(68, 220, 'impatient hand', 12, weight=700), st('M196 216h22', 2.4, cls='u'), t(224, 220, 'patient hand', 12, weight=700)]
figs[5] = wrap(360, 228, 'Water temperature over time: an impatient hand makes the shower swing between scalding and freezing; a patient hand brings it slowly to just right', b, True)
SHOWER = (max(bad), min(bad[20:]), good[-1])

# 6 anchors
P = lambda v: 24 + v * 3.12
b = []
for k, (y0, wheel, ans) in enumerate([(58, 10, 25), (140, 65, 45)]):
    b.append(ink([brush([(24, y0), (336, y0)], w=1.6, start=0, end=0, wob=.2)]))
    b.append(st(''.join(f'M{f(P(v))} {y0-4}v8' for v in range(0, 101, 10)), .8))
    b.append(f'<circle cx="{f(P(wheel))}" cy="{y0}" r="6" class="u" stroke-width="2"/>')
    b.append(f'<circle cx="{f(P(ans))}" cy="{y0}" r="6.5" fill="{GOLD}" stroke="none"/>')
    b.append(st(f'M{f(P(wheel))} {y0-12}Q{f((P(wheel)+P(ans))/2)} {y0-30} {f(P(ans))} {y0-12}', 1.1, dash='3 3'))
    b.append(t(P(wheel), y0 + 24, f'wheel {wheel}', 12, 'middle')); b.append(t(P(ans) + (10 if k == 0 else -4), y0 + 24, f'guess {ans}%', 12, 'middle' if k else 'start', 700))
b += [t(24, 14, 'The same question, two groups', 12, italic=True), *[t(x, y0, z, 10.5, 'middle') for y0 in (62, 144) for x, z in ((13, '0'), (349, '100'))]]
figs[6] = wrap(360, 172, 'Two number lines from 0 to 100. The group whose wheel stopped at 10 guessed 25 per cent; the group whose wheel stopped at 65 guessed 45 per cent', b, True)

# 7 value function (Tversky and Kahneman 1992: exponent 0.88, loss weight 2.25)
b = []
ox, oy, sx, sy = 180, 92, .145, .098
v = lambda x: x ** .88 if x >= 0 else -2.25 * (-x) ** .88
pts = [(ox + x * sx, oy - v(x) * sy) for x in range(-1000, 1001, 20)]
b += [st('M24 92H338M180 10V214', 1), t(338, 108, 'gain', 12, 'end'), t(24, 84, 'loss', 12), t(186, 18, 'how it feels', 12, italic=True)]
b.append(st(pth(pts), 2.6, cls='u'))
xg, yg, yl = ox + 1000 * sx, oy - v(1000) * sy, oy - v(-1000) * sy
b.append(st(f'M{f(xg)} 92V{f(yg)}', 2.4, colour=GOLD, dash='4 3')); b.append(st(f'M{f(ox-1000*sx)} 92V{f(yl)}', 2.4, colour=GOLD, dash='4 3'))
b += [t(356, yg - 8, 'finding ₹1,000', 12, 'end', 700), t(48, 206, 'losing ₹1,000', 12, 'start', 700)]
figs[7] = wrap(360, 220, 'The value curve: the pleasure of finding 1,000 rupees is a short gold line above the axis; the pain of losing 1,000 rupees is a gold line more than twice as long below it', b, True)

# 8 predicted and recalled
b = []
for k, (name, pred, real) in enumerate([('kept testing', 51, 80), ('stopped testing', 53, 34)]):
    x0 = 60 + k * 152
    hP, hR = pred * 1.5, real * 1.5
    b += [rect(x0, 150 - hP, 44, hP, 1.4), st(f'M{x0+52} {f(150-hR)}h44V150h-44z', 1.4)]
    b.append(ht(box(x0 + 52, 150 - hR, x0 + 96, 150), 55, 3.6, .9, cls='u'))
    b += [t(x0 + 22, 143 - hP, f'{pred}%', 13, 'middle'), t(x0 + 74, 143 - hR, f'{real}%', 14, 'middle', 700), t(x0 + 22, 166, 'said', 11.5, 'middle'), t(x0 + 74, 166, 'did', 11.5, 'middle'), t(x0 + 48, 186, name, 12.5, 'middle', 700)]
b.append(st('M40 150H336', 1.4)); b.append(st(f'M52 {f(150-120-26)}', 1))
b.append(st('M110 30h50V150h-50z'.replace('110', '112').replace('h50', 'h44').replace('h-50', 'h-44'), 2.2, colour=GOLD))
figs[8] = wrap(360, 194, 'Bars. Students who kept testing themselves predicted 51 per cent and recalled 80; students who stopped testing predicted 53 per cent and recalled about 34', b, True)

# 9 what is paid for, what is wanted
b = [st('M34 12V160H346', 1.4), t(34, 178, 'weeks of the bounty →', 11.5)]
up = [(34 + i * 7.4, 150 - 118 * (1 - math.exp(-i / 13))) for i in range(41)]
fl = [(34 + i * 7.4, 70 - 14 * math.exp(-((i - 8) / 6) ** 2) * -1 - i * .3) for i in range(41)]
b.append(ink([brush(up[::4], w=2.8, start=.05, end=.05, wob=.2)], colour=GOLD)); b.append(ink([brush(fl[::4], w=2.6, start=.05, end=.05, wob=.2)]))
b += [t(120, 28, 'tails handed in (paid for)', 12, weight=700), t(150, 98, 'rats in the city (wanted fewer)', 12, weight=700), t(346, 150, 'a sketch, not data', 10.5, 'end', italic=True)]
figs[9] = wrap(360, 186, 'Two lines over time: the number of tails handed in climbs steeply, while the number of rats in the city hardly falls', b, True)

# 10 two bets
b = [ink([brush([(10, 110), (350, 110)], w=1.8, start=0, end=0, wob=.2)])]
def bar(x, h_, cls, gold=False):
    y0, y1 = (110 - h_, 110) if h_ > 0 else (110, 110 - h_)
    b.append(rect(x, y0, 40, y1 - y0, 1.4)); 
    b.append(ht(box(x, y0, x + 40, y1), 50 if h_ > 0 else -50, 3.6, .9, cls=cls))
    if gold: b.append(st(f'M{x} {f(y0)}h40V{f(y1)}h-40z', 2.4, colour=GOLD))
bar(36, -10, None); bar(92, 86, 'u', True); bar(216, 10, 'u'); bar(272, -86, None)
b += [t(84, 14, 'Writing the letter', 13, 'middle', 700), t(56, 136, 'a stamp', 12, 'middle'), t(140, 40, 'a new', 12), t(140, 55, 'life', 12),
      t(268, 14, 'Riding with no helmet', 13, 'middle', 700), t(236, 92, 'tidy hair', 12, 'middle'), t(266, 176, 'everything', 12, 'end')]
b += [t(6, 104, '', 10)]
figs[10] = wrap(360, 206, 'Two bets as bars. Writing the letter: a tiny loss, one stamp, against a tall possible gain. Riding with no helmet: a tiny gain, tidy hair, against a very deep possible loss', b, True)

# 11 the day clock of our species
b = []
cx, cy, r = 112, 112, 92
pt = lambda h_, rr: (cx + rr * math.sin(h_ / 24 * math.tau), cy - rr * math.cos(h_ / 24 * math.tau))
b.append(ink([brush([pt(k * .25, r) for k in range(97)], w=2, start=.01, end=.01, wob=0, smooth=False)]))
b.append(st(''.join('M' + 'L'.join(f'{f(q)}' if 0 else f'{f(q[0])} {f(q[1])}' for q in (pt(h_, r - 7), pt(h_, r))) for h_ in range(24)), 1))
hunt = Polygon([pt(k * .25, r - 12) for k in range(0, 93)] + [pt(k * .25, r - 34) for k in range(92, -1, -1)]).buffer(0)
b.append(ht(hunt, 45, 5, .8, cls='u'))
g0 = 24 - 12000 / 300000 * 24
wedge = [pt(g0, r - 36)] + [pt(g0 + (24 - g0) * k / 6, r - 2) for k in range(7)] + [pt(24, r - 36)]
b.append(f'<path d="{pth(wedge)}Z" fill="{GOLD}" stroke="none"/>')
b += [t(112, 106, 'hunting and', 12, 'middle'), t(112, 121, 'gathering', 12, 'middle'), t(112, 14, 'midnight', 11, 'middle')]
rows = [('11:02 pm', 'farming'), ('11:35 pm', 'writing'), ('11:57 pm', 'printed books'), ('last 6 seconds', 'smartphones')]
for k, (a_, c_) in enumerate(rows):
    y0 = 44 + k * 42
    b += [t(222, y0, a_, 13, weight=700), t(222, y0 + 16, c_, 12)]
b.append(st('M118 26Q170 8 214 38', .9, dash='3 3'))
figs[11] = wrap(360, 212, 'The 300,000 years of our species drawn as one day on a clock face: hunting and gathering fill the day until 11:02 at night; farming, writing, printing and smartphones all fall in one thin gold slice before midnight', b, True)

# 12 the archer
b = []
b.append(ink([brush([(0, 172), (120, 170), (240, 173), (360, 171)], w=1.8, start=.05, end=.05)]))
b.append('<circle cx="66" cy="76" r="8.5" fill="currentColor" stroke="none"/>')
b.append(ink([brush([(66, 86), (64, 126)], w=11, start=.25, end=.12, wob=0), brush([(62, 124), (46, 171)], w=6, start=0, end=.3, wob=0), brush([(66, 124), (86, 171)], w=6, start=0, end=.3, wob=0),
              brush([(68, 94), (92, 92), (114, 91)], w=4.4, start=0, end=.4, wob=0), brush([(64, 95), (42, 90), (62, 89), (78, 88)], w=4, start=0, end=.5, wob=0)]))
b.append(ink([brush([(104, 44), (118, 64), (122, 91), (118, 118), (104, 138)], w=3, wob=0)])); b.append(st('M104 44L79 89L104 138', .9))
b.append(ink([brush([(79, 89), (136, 90)], w=1.8, start=0, end=0, wob=0), brush([(130, 85), (140, 90), (130, 95)], w=1.6, wob=0)], colour=GOLD))
b.append(st('M168 16V170', 1.6, dash='5 5'))
b.append(st('M150 89Q230 58 306 96', 1, dash='2 6'))
for rr, w in ((27, 1.6), (18, 1.2), (9, 1.2)): b.append(f'<ellipse cx="318" cy="100" rx="{f(rr*.42)}" ry="{rr}" stroke-width="{w}"/>')
b.append(st('M318 127L308 171M318 127L330 171', 1.8))
b.append(ink([brush([(196, 116), (226, 110), (250, 120), (276, 112)], w=1.6), brush([(206, 132), (238, 126), (262, 135)], w=1.4), brush([(190, 144), (214, 141), (232, 147)], w=1.2)], 'uf'))
b += [t(6, 20, 'Yours', 14, weight=700), t(6, 36, 'practice, aim,', 11.5), t(6, 50, 'the clean release', 11.5), t(182, 20, 'Not yours', 14, weight=700), t(182, 36, 'the gust, the moving', 11.5), t(182, 50, 'target, the applause', 11.5)]
figs[12] = wrap(360, 180, 'An archer has just loosed a gold arrow. A dashed line divides the picture: on the archer’s side practice, aim and the release; beyond it the wind and the target', b, True)


# ============================== PLATE ==============================
def plate(cover=False):
    R.seed(5)
    PW, PH = 440, 580
    inkc = '#EBD9A6' if cover else 'currentColor'
    A, D, G = [], [], []
    ox, oy = 176, 214                      # the clock
    def seed(x, y, a, s_, w=1.0):
        """one dandelion seed: grain, stalk, and a parachute of fine hairs, pointing along angle a (from grain to hairs)"""
        o = []
        x1, y1 = x + 44 * s_ * math.cos(a), y + 44 * s_ * math.sin(a)
        o.append(brush([(x - 5 * s_ * math.cos(a), y - 5 * s_ * math.sin(a)), (x + 5 * s_ * math.cos(a), y + 5 * s_ * math.sin(a))], w=3.2 * s_ * w, wob=0))
        o.append(brush([(x, y), ((x + x1) / 2 + R.uniform(-1, 1), (y + y1) / 2 + R.uniform(-1, 1)), (x1, y1)], w=.9 * w, start=0, end=0, wob=.1))
        for k in range(13):
            aa = a + (k - 6) * .2 + R.uniform(-.05, .05); l = 25 * s_ * R.uniform(.85, 1.08) * (1 - .012 * (k - 6) ** 2)
            q, c_, s__ = .5 * w, math.cos(aa), math.sin(aa); mx, my = x1 + l * .5 * math.cos(aa - (k - 6) * .02), y1 + l * .5 * math.sin(aa - (k - 6) * .02)
            o.append(f'<path d="{rel([(x1 - s__ * q, y1 + c_ * q), (mx, my), (x1 + l * c_, y1 + l * s__), (mx + s__ * q * .9, my - c_ * q * .9), (x1 + s__ * q, y1 - c_ * q)])}"/>')
        return o
    # the head: seeds on every side except the upper right, where the breath has taken them
    for ring, (cnt, r0, s_) in enumerate([(30, 16, 1.62), (22, 14, 1.18), (15, 10, .8)]):
        for k in range(cnt):
            a = k / cnt * math.tau + ring * .1 + R.uniform(-.05, .05)
            deg = (math.degrees(a) + 360) % 360
            if 288 < deg or deg < 14: continue      # gone
            (D if ring == 1 else A).extend(seed(ox + r0 * math.cos(a), oy + r0 * math.sin(a), a, s_))
    core = Point(ox, oy).buffer(14)
    A.append(brush([(ox + 14 * math.cos(q * .35), oy + 14 * math.sin(q * .35)) for q in range(19)], w=1.6, wob=.2, start=.05, end=.05))
    for k in range(46):
        a, rr = R.uniform(0, math.tau), 12 * math.sqrt(R.random())
        A.append(brush([(ox + rr * math.cos(a) - .8, oy + rr * math.sin(a)), (ox + rr * math.cos(a) + .8, oy + rr * math.sin(a) + .6)], w=1.7, wob=0))
    # stalk
    stalk = [(ox + 2, oy + 16), (ox + 8, 300), (ox + 4, 390), (ox - 8, 470), (ox - 4, 542)]
    A.append(brush([(x - 4, y) for x, y in stalk], w=1.9, start=.03, end=.03, wob=.2)); A.append(brush([(x + 4, y) for x, y in stalk], w=2.3, start=.03, end=.03, wob=.2))
    for y in range(240, 540, 7):
        xs = [p for p in catmull(stalk, 12)]; x = min(xs, key=lambda p: abs(p[1] - y))[0]
        D.append(brush([(x + .4, y), (x + 3.4, y + 3)], w=.8, wob=0))
    # leaves: toothed, spreading from the foot
    def leaf(pts, teeth):
        c = catmull(pts, 8); n = len(c)
        A.append(brush(c, w=1.5, start=0, end=.4, wob=.1, smooth=False))
        up, dn = [], []
        for i in range(0, n, 3):
            a_ = c[max(0, i - 1)]; b_ = c[min(n - 1, i + 1)]; d = math.hypot(b_[0] - a_[0], b_[1] - a_[1]) or 1
            nx, ny = -(b_[1] - a_[1]) / d, (b_[0] - a_[0]) / d
            w_ = teeth * math.sin(math.pi * min(1, .12 + i / n * .88)) * (1.25 if (i // 3) % 2 else .5)
            up.append((c[i][0] + nx * w_, c[i][1] + ny * w_)); dn.append((c[i][0] - nx * w_, c[i][1] - ny * w_))
        up.append(c[-1]); dn.append(c[-1])
        A.append(brush(up, w=1.4, wob=.1, smooth=False, start=.05, end=.1)); A.append(brush(dn, w=1.4, wob=.1, smooth=False, start=.05, end=.1))
        return Polygon(up + dn[::-1]).buffer(0)
    lf = [leaf([(170, 540), (120, 516), (66, 512), (18, 530)], 13), leaf([(262, 549), (300, 534), (348, 532), (404, 546)], 9), leaf([(168, 541), (132, 546), (92, 556), (60, 570)], 8)]
    # the reader: a small student against the stalk, knees up, a book open
    px, py, k_ = 196, 544, 1.75
    Q = lambda *ps: [(px + x * k_, py + y * k_) for x, y in ps]
    A += [brush(Q((3, -2), (0, -15), (4, -29)), w=9.5 * k_, start=.2, end=.3, wob=0),                      # back
          brush(Q((4, -3), (22, -20)), w=5 * k_, start=.2, end=.15, wob=0), brush(Q((22, -20), (28, -1)), w=3.9 * k_, start=.1, end=.3, wob=0),
          brush(Q((26, 0), (35, 0)), w=3 * k_, start=.1, wob=0), brush(Q((3, -25), (11, -17), (20, -24)), w=2.5 * k_, wob=0)]
    A.append(f'<path d="{rel(Q(*[(8 + 5.2 * math.cos(q * .3), -37 + 6 * math.sin(q * .3)) for q in range(21)]))}"/>')
    A += [brush(Q((13, -31), (21, -24), (31, -32)), w=1.7 * k_, wob=0, smooth=False), brush(Q((14, -34), (21.5, -27), (30, -35)), w=.8 * k_, wob=0, smooth=False), brush(Q((15, -36.5), (21.5, -29.5), (29, -37)), w=.6 * k_, wob=0, smooth=False)]
    # ground
    A.append(brush([(6, 548), (120, 545), (260, 543), (434, 550)], w=1.4, wob=.6))
    for _ in range(70):
        x = R.uniform(8, 432); h_ = R.uniform(5, 15) * (1 if abs(x - 220) > 48 else .2)
        (A if R.random() < .5 else D).append(brush([(x, 550), (x + R.uniform(-2, 2), 550 - h_ * .6), (x + R.uniform(-5, 5), 550 - h_)], w=1.1, start=0, end=.8, wob=0))
    # the twelve that left, on one breath
    fl = [(262, 176, -.55, .84), (292, 226, -.12, .78), (316, 140, -.7, .8), (270, 108, -1.0, .72), (352, 190, -.3, .72), (330, 78, -.85, .7), (384, 116, -.5, .66), (392, 236, -.1, .6),
          (284, 44, -1.1, .6), (382, 46, -.8, .58), (340, 270, .1, .6)]
    for x, y, a, s_ in fl: A += seed(x, y, a, s_, 1.05)
    G += seed(352, 330, -.65, .86, 1.5)
    for (x0, y0, x1, y1) in [(210, 188, 250, 150), (222, 204, 280, 184), (224, 224, 286, 238), (236, 150, 262, 128)]:
        D.append(brush([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 4), (x1, y1)], w=.8))
    dj = lambda L_: ''.join(p.split(' d="')[1].split('"')[0] for p in L_)
    leafh = ''.join(hatch(p, 60, 4, .6) for p in lf).replace('<path ', f'<path fill="none" stroke="{"#A99BC4" if cover else "currentColor"}" ' + ('' if cover else 'class="u" '))
    lab = ('Ink drawing: a student sits reading at the foot of a dandelion as tall as a tree; a breath has taken twelve of its seeds, '
           'which float away to the right, and one of them, drifting down toward the reader, is gold')
    deck = f'fill="#A99BC4"' if cover else 'class="uf"'
    return (f'<svg viewBox="0 0 {PW} {PH}" role="img" aria-label="{lab}" fill="{inkc}" stroke="none" stroke-linecap="round" stroke-linejoin="round">'
            f'{leafh}<path {deck} d="{dj(D)}"/><path d="{dj(A)}"/><path fill="{GOLD}" d="{dj(G)}"/></svg>')


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, s_ in figs.items(): open(f'{out}/fig-{k}.svg', 'w').write(s_)
    open(f'{out}/plate.svg', 'w').write(plate()); open(f'{out}/cover.svg', 'w').write(plate(True))
    print('shower: max %.0f, later min %.0f, patient end %.1f' % SHOWER)
    print({k: len(v) for k, v in figs.items()}, os.path.getsize(f'{out}/plate.svg'))
