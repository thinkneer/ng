"""The AI road (#/ai): tiles that join at the same road width and slope, so the road grows by one tile per milestone.
  horizon.svg    a far city made of falling code, the road running to a door of light (always on top)
  room.svg       the first stretch: a dark room with a desk and a glowing screen, and the world outside seen as code
  traveller.svg  the reader, seen from behind; app/views/road.js stands them on the road at the milestone they have reached
Picture brief (Niyaz, 24 Dec 2026: the journey of one person into the world of AI, in the mood of The Matrix; all drawing
our own, no film picture, name, logo or lettering). Moment: the traveller has just left the desk and stands on the road.
Thought: everything I know is numbers underneath, and I can walk in and learn to read them. Details: a screen left on with
its cursor waiting, a tree and a house still standing but made of digits, a white rabbit running ahead (Carroll's, from the
Library). Symbol: the door of light. Gold: only the cap of the kilometre stone (drawn by the app).
The rain: glyphs never move. Each belongs to one of N groups by its row, and the app's CSS lights the groups in turn, so
light runs down every column (styles/components.css, .rain). Glyphs are outlines, the same on every phone: digits and maths
signs from JetBrains Mono (OFL), Hindi letters from Noto Serif Devanagari (OFL, vendor/fonts).
Usage: pip install shapely fonttools brotli; python3 scripts/art/ai-road.py            (writes content/class-ai/road/art/*.svg)"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'content', 'class-ai', 'road', 'art')
MONO = os.environ.get('MONO_FONT', '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf')
W, VH, HH = 360, 300, 240      # width, stretch height, horizon height
AMP, HALF, K = 58, 37, 2 * math.pi / 300
S = 150                        # the horizon's flat land is this deep
BASE = HH - S
STONE = box(256, 116, 330, 216)
N = 12                         # rows from one falling light to the next
LATIN, HINDI = '0123456789{}<>=+∑∂∇λθπ√∞≈', 'अकगनमरसह'
rnd = random.Random(11)

# ---- the road ----
def near(s): return 180 + AMP * math.sin(K * s), HALF
def far(s):
    t = max(0, min(1, s / S))
    a = AMP * (1 - t) ** 1.15
    return 180 + a * math.sin(K * s / (1 - 0.86 * t)) + 34 * t * t, HALF * (1 - t) ** 1.25 + 0.7

def road_shape(fn, h, top, n):
    L, Rr = [], []
    for i in range(n + 1):
        s = (top + 4) * i / n - 2 if fn is near else (top + 2) * i / n - 2; x, w = fn(s)      # past the tile's edge, so the joints close
        L.append((x - w, h - s)); Rr.append((x + w, h - s))
    return L, Rr, Polygon(L + Rr[::-1])

def ink_road(out, fn, h, top, n=60):
    L, Rr, road = road_shape(fn, h, top, n)
    for e in (L, Rr): out.append(brush(e, w=2.2 if fn is near else 1.7, start=0, end=0 if fn is near else 0.6, wob=0, smooth=False))
    d, s = [], 6
    while s < top - 4:            # the painted middle line, shorter as it goes away
        k = fn(s)[1] / HALF
        a, b = s, min(top, s + 15 * k)
        (x0, _), (x1, _) = fn(a), fn(b)
        if k > 0.06: d.append(dash_d(x0, h - a, x1, h - b, 2.6 * k + 0.3))
        s += max(3, 30 * k)
    out.append(f'<path opacity=".6" d="{"".join(d)}"/>')
    return road

# ---- glyphs ----
def outlines():
    """One <symbol>-like path per glyph, 100 units to the em, centred on 0,0."""
    fonts = [(TTFont(MONO), LATIN, 1.0), (TTFont(os.path.join(ROOT, 'vendor', 'fonts', 'noto-serif-devanagari.woff2')), HINDI, 1.0)]
    out = []
    for font, chars, k in fonts:
        gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
        for c in chars:
            g = gs[cmap[ord(c)]]; z = 100 * k / upm
            pen = SVGPathPen(gs, ntos=lambda v: str(round(v)))
            g.draw(TransformPen(pen, (z, 0, 0, -z, -g.width * z / 2, 34)))
            out.append(pen.getCommands())
    return out
GLYPHS = outlines()

class Rain:
    """Collects glyphs into N groups (by row) and writes them once, as <use> of the shared outlines."""
    def __init__(self, key): self.key, self.cells, self.still, self.used = key, {}, {}, set()
    def _use(self, x, y, k):
        g = rnd.randrange(len(GLYPHS)); self.used.add(g)
        return f'<use href="#{self.key}{g}" x="{round(x * 100 / k)}" y="{round(y * 100 / k)}"/>'
    def fall(self, x, y, k, phase, dim): self.cells.setdefault((phase % N, k, dim), []).append(self._use(x, y, k))
    def stand(self, x, y, k, o): self.still.setdefault((k, o), []).append(self._use(x, y, k))
    def column(self, x, y0, y1, k, free, dim=1, gap=0.0):
        """One column of glyphs from y0 down to y1, k units tall each, wherever free(x, y, k) allows."""
        off, i, y = rnd.randrange(N), 0, y0
        while y <= y1:
            if free(x, y, k) and rnd.random() >= gap: self.fall(x, y, k, off - i, dim)
            i += 1; y += k * 1.12
    def svg(self):
        defs = '<defs>' + ''.join(f'<path id="{self.key}{g}" d="{GLYPHS[g]}"/>' for g in sorted(self.used)) + '</defs>'
        body = ''
        for (k, o), u in sorted(self.still.items()): body += f'<g opacity="{o}" transform="scale({k / 100:g})">{"".join(u)}</g>'
        for p in range(N):
            inner = ''.join(f'<g{"" if d == 1 else f" opacity=%s" % chr(34) + str(d) + chr(34)} transform="scale({k / 100:g})">{"".join(u)}</g>' for (q, k, d), u in sorted(self.cells.items()) if q == p)
            if inner: body += f'<g class="rain" style="--r:{p}" opacity="{max(0.14, (1 - p / N) ** 1.7):.2f}">{inner}</g>'
        return defs + body

def shade_fill(rain, shape, k, o=(0.55, 0.75, 0.95), light=None):
    """A thing of the everyday world, still standing but written in glyphs; `light(x, y)` 0..1 picks how bright."""
    x0, y0, x1, y1 = shape.bounds; y = y0 + k / 2
    while y < y1:
        x = x0 + k * 0.4
        while x < x1:
            if shape.contains(Point(x, y)):
                v = light(x, y) if light else rnd.random()
                rain.stand(x, y, k, o[min(len(o) - 1, int(max(0, v + rnd.uniform(-.18, .18)) * len(o)))])
            x += k * 0.72
        y += k * 1.02

# ---- the first stretch ----
def tree(rain, out, x, y, h, r):
    crown = unary_union([Point(x + a * r, y - h + b * r).buffer(c * r) for a, b, c in ((-.62, .22, .44), (-.22, -.1, .52), (.28, -.08, .52), (.68, .24, .42), (0, .28, .55))])
    trunk = Polygon(catmull([(x - 5, y - h + r * .7), (x - 5, y - h * .3), (x - 13, y)], 6) + catmull([(x + 13, y), (x + 6, y - h * .3), (x + 6, y - h + r * .7)], 6))
    shade_fill(rain, crown.buffer(-2.5), 7, light=lambda a, b: 0.62 - (a - x) / r * 0.42 - (b - y + h) / r * 0.42)
    out.append(brush(list(crown.exterior.coords), w=1, start=0, end=0, wob=0, smooth=False))
    shade_fill(rain, trunk.difference(crown), 6, o=(.75, .95))
    for a, b, c in ((-.62, 60, 1), (-.3, 74, .9), (.36, 72, .8), (.66, 58, 1)):    # hanging roots, as short columns
        for i in range(4): rain.stand(x + a * r, y - h + r * .82 + i * 5.4, 5, (.7, .55, .4, .25)[i])
    return unary_union([crown.buffer(5), trunk.buffer(3), box(x - r * .75, y - h + r * .5, x + r * .75, y - h + r * 1.35)])

def house(rain, out, x, y, k):
    P = lambda *q: [(x + a * k, y + b * k) for a, b in q]
    roof, side = Polygon(P((-7, -27), (14, -54), (62, -50), (51, -20), (22, -23))), Polygon(P((44, 6), (70, -4), (70, -29), (52, -20), (44, -21)))
    front = Polygon(P((0, 0), (0, -25), (22, -22), (44, -20), (44, 6)))
    door = Polygon(P((14, 2), (14, -17), (25, -15.5), (25, 3.6)))
    shade_fill(rain, roof.buffer(-1), 5.4, o=(.85, 1)); shade_fill(rain, side.buffer(-1), 5.4, o=(.28, .4)); shade_fill(rain, front.difference(door.buffer(1.5)), 5.4, o=(.6, .75))
    out.append(f'<path opacity=".95" d="{rel(list(door.exterior.coords)[:-1])}"/>')   # the door stands open, lit from inside
    for q in (P((-7, -27), (14, -54), (62, -50), (76, -31)), P((-7, -27), (22, -23), (51, -20), (62, -50)), P((51, -20), (76, -31))): out.append(brush(q, w=1.1, start=.05, end=.1, wob=.1, smooth=False))
    return unary_union([roof, side, front]).buffer(4)

def room(out):
    """A dark room cut open: desk, chair pushed back, the screen still on. u runs along the right wall, v along the left."""
    B, Rr, L = (62, 226), (126, 246), (6, 246)
    def P(u, v, z=0): return (B[0] + (Rr[0] - B[0]) * u + (L[0] - B[0]) * v, B[1] + (Rr[1] - B[1]) * u + (L[1] - B[1]) * v - z)
    q = lambda *p: [P(*a) for a in p]
    Z = 58
    floor, left, right = q((0, 0), (1, 0), (1, 1), (0, 1)), q((0, 0), (0, 1), (0, 1, Z), (0, 0, Z)), q((0, 0), (1, 0), (1, 0, Z), (0, 0, Z))
    solid = lambda pts, c, o=1: out.append(f'<path fill="{c}" fill-opacity="{o}" d="{rel(pts)}"/>')
    whole = unary_union([Polygon(a) for a in (floor, left, right)])
    solid(list(whole.exterior.coords)[:-1], '#04120A')
    solid(floor, '#0C2A18'); solid(right, '#0A2114')
    spill = q((.2, .3), (.75, .3), (1, 1), (.05, 1)); solid(spill, 'currentColor', .13)         # the screen's light on the floor
    for a in (q((0, 0), (0, 0, Z)), q((0, 1), (0, 1, Z), (0, 0, Z), (1, 0, Z), (1, 0)), q((0, 1), (1, 1), (1, 0)), q((0, 1), (0, 0), (1, 0))): out.append(brush(a, w=1.3, start=.04, end=.04, wob=.1, smooth=False))
    win = Polygon(q((0, .3, 24), (0, .72, 24), (0, .72, 46), (0, .3, 46)))                    # a window, code falling outside it
    out.append(brush(list(win.exterior.coords), w=1, start=0, end=0, wob=0, smooth=False)); out.append(line(q((0, .51, 24), (0, .51, 46)), w=.7, wob=0))
    # desk against the right wall
    top = q((.12, 0, 20), (.86, 0, 20), (.86, .34, 20), (.12, .34, 20))
    for u in (.13, .85): out.append(brush(q((u, .33, 19), (u, .33, 0)), w=1.3, wob=0))
    out.append(brush(q((.85, .02, 19), (.85, .02, 0)), w=.9, wob=0))
    solid(top, '#123B22'); out.append(brush(top + top[:1], w=1.2, start=0, end=0, wob=.05, smooth=False))
    face = [(.3, .12), (.7, .12)]
    scr = q((.28, .12, 24), (.72, .12, 24), (.72, .12, 48), (.28, .12, 48))
    solid(Polygon(scr).buffer(2.2, join_style=2).exterior.coords[:-1], '#04120A'); out.append(brush(list(Polygon(scr).buffer(2.2, join_style=2).exterior.coords), w=1.1, start=0, end=0, wob=0, smooth=False))
    out.append(brush(q((.5, .12, 21), (.5, .12, 23)), w=4, start=0, end=0, wob=0))
    solid(scr, 'currentColor', .95)
    dark = lambda *p: out.append(f'<path stroke="#04120A" stroke-width="2" d="M{"L".join(f"{f(a)} {f(b)}" for a, b in q(*p))}" fill="none"/>')
    dark((.35, .12, 42), (.41, .12, 37.5), (.35, .12, 33)); dark((.46, .12, 32), (.58, .12, 32))   # a prompt, its cursor waiting
    kb = q((.34, .2, 20.6), (.68, .2, 20.6), (.68, .29, 20.6), (.34, .29, 20.6)); out.append(brush(kb + kb[:1], w=.8, start=0, end=0, wob=0, smooth=False))
    # the chair, turned away: someone has just got up
    c = (.5, .72); X, Y = P(*c)
    solid([(X - 9, Y - 13), (X + 7, Y - 15), (X + 10, Y - 11), (X - 6, Y - 9)], '#123B22')
    for a in ([(X - 9, Y - 13), (X + 7, Y - 15), (X + 10, Y - 11), (X - 6, Y - 9), (X - 9, Y - 13)], [(X - 9, Y - 13), (X - 13, Y - 32), (X - 1, Y - 35), (X + 7, Y - 15)], [(X, Y - 11), (X, Y - 3)], [(X - 8, Y), (X, Y - 4), (X + 8, Y - 1)]): out.append(brush(a, w=1.2, start=.05, end=.05, wob=0, smooth=False))
    out.append(hatch(Polygon([(X - 9, Y - 13), (X - 13, Y - 32), (X - 1, Y - 35), (X + 7, Y - 15)]), angle=70, gap=2.4, w=.5))
    # footlights: the light lies in steps from the room to the road
    for t, w in ((.18, 13), (.45, 11), (.72, 9)):
        x, y = 104 + 56 * t, 262 + 6 * t
        out.append(f'<path opacity="{.5 - .25 * t:.2f}" d="{dash_d(x - w / 2, y, x + w / 2, y + 2, 2.6)}"/>')
    return whole, win

def rabbit(out, x, y, k):
    """A white rabbit in full run, from the side."""
    P = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    body = Polygon(catmull(P([(-11, -5), (-9, -10), (-2, -11.5), (5, -10), (9, -12.5), (13, -12), (15.5, -9.5), (13, -7.6), (9, -6.6), (5, -4), (-2, -3.4), (-8, -2.6), (-11, -5)]), 6)).buffer(0)
    ears = [Polygon(catmull(P(e), 5)).buffer(0) for e in ([(9.5, -12), (3.5, -17.5), (1, -20.5), (5.5, -19), (11.5, -12.6), (9.5, -12)], [(10.5, -12.2), (7, -19), (6, -22), (9.8, -19), (12.4, -12.4), (10.5, -12.2)])]
    legs = [Polygon(catmull(P(e), 5)).buffer(0) for e in ([(-8, -6), (-15, -2.5), (-18, .5), (-15, .2), (-6, -3), (-8, -6)], [(5, -6), (12, -3), (17, -2.6), (15, -1.2), (9, -1.6), (3, -4), (5, -6)])]
    tail = Point(*P([(-12, -7.5)])[0]).buffer(2.2 * k)
    shape = unary_union([body, tail] + ears + legs)
    g = max(_parts(shape), key=lambda a: a.area)
    ex, ey = P([(11.6, -10.4)])[0]
    out.append(f'<path fill="#F2FFF5" d="{rel(list(g.exterior.coords)[:-1])}"/><circle fill="#04120A" cx="{f(ex)}" cy="{f(ey)}" r="{f(.9 * k)}"/>')

def first_stretch():
    out, rain = [], Rain('a')
    road = ink_road(out, near, VH, VH)
    whole, win = room(out)
    kept = [road.buffer(7), STONE, whole.buffer(4)]
    kept.append(tree(rain, out, 42, 152, 84, 36)); kept.append(house(rain, out, 252, 80, 1.05))
    keep = unary_union(kept)
    cols = [6 + i * 10.6 for i in range(34)]
    for x in cols:
        heavy = rnd.random() < .45
        rain.column(x, 6, VH - 2, 8 if heavy else 7, lambda a, b, k: not keep.intersects(box(a - k * .3, b - k * .4, a + k * .3, b + k * .4)), dim=1 if heavy else .5, gap=.04 if heavy else .16)
    for x in (41, 46, 51, 56): rain.column(x - 13, 190, 228, 4, lambda a, b, k: win.buffer(-1).contains(Point(a, b)))
    body = merge([b for b in out if b])
    return tile(VH, 'A road at night in a world made of falling code. Beside it a room with a desk and a glowing screen, a tree and a house written in digits.', rain.svg() + ''.join(body))

# ---- the horizon ----
def horizon():
    out, rain = [], Rain('b')
    road = ink_road(out, far, HH, S - 1, 90)
    dx, dy = 214, BASE
    # towers of code, higher towards the light
    towers = [(2, 24, 40), (30, 20, 54), (54, 27, 34), (85, 18, 62), (107, 24, 46), (135, 20, 70), (159, 17, 56), (180, 18, 78), (232, 18, 80), (254, 20, 60), (278, 25, 72), (307, 18, 44), (329, 28, 57)]
    solid = unary_union([box(x, BASE - h, x + w, BASE) for x, w, h in towers])
    for x, w, h in towers:
        n = max(3, round(w / 5.4)); near_light = 1 - min(1, abs(x + w / 2 - dx) / 190)
        for i in range(n): rain.column(x + (i + .5) * w / n, BASE - h + 3, BASE - 2, 4.6, lambda a, b, k: True, dim=round(.45 + .55 * near_light, 1), gap=.06)
        out.append(brush([(x, BASE), (x, BASE - h), (x + w, BASE - h), (x + w, BASE)], w=.9, start=.05, end=.05, wob=0, smooth=False))
    door = box(dx - 7, BASE - 34, dx + 7, BASE)
    sky = unary_union([solid.buffer(3), box(dx - 24, 0, dx + 24, BASE)])
    for i in range(34):                       # rain in the sky, thin
        x = 6 + i * 10.6
        if rnd.random() < .72: rain.column(x, 5, BASE, 6, lambda a, b, k: not sky.contains(Point(a, b)), dim=.45, gap=.12)
    keep, y, row = road.buffer(3), BASE + 5, 0   # the plain: glyphs lie in rows that grow as they come near
    off = [rnd.randrange(N) for _ in range(200)]
    while y < HH - 2:
        t = (y - BASE) / S; k = round(3 + 5 * t, 1); step = k * 1.5
        c = 0
        while c * step < 200:
            for sgn in (-1, 1):
                x = dx + (dx - 180) * -t + sgn * (c + .5) * step
                if -2 < x < W + 2 and not keep.intersects(box(x - k * .4, y - k * .5, x + k * .4, y + k * .5)) and rnd.random() > .2: rain.fall(x, y, k, off[c * 2 + (sgn > 0)] - row, .6 if (c * 7 + (sgn > 0) * 3) % 5 < 3 else 1)
            c += 1
        y += k * 1.35; row += 1
    out.append(brush([(-4, BASE), (100, BASE), (dx - 9, BASE)], w=1, start=.1, end=.1, wob=0)); out.append(brush([(dx + 9, BASE), (300, BASE), (364, BASE)], w=1, start=.1, end=.1, wob=0))
    glow = ('<radialGradient id="bl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#EFFFF4" stop-opacity=".85"/><stop offset=".25" stop-color="#5CF29A" stop-opacity=".42"/><stop offset="1" stop-color="#5CF29A" stop-opacity="0"/></radialGradient>')
    light = f'<defs>{glow}</defs><ellipse fill="url(#bl)" cx="{dx}" cy="{BASE - 16}" rx="70" ry="62"/><path fill="#F4FFF7" d="{rel(list(door.exterior.coords)[:-1])}"/>'
    x, w = far(62); rabbit(out, x + 1, HH - 62, .62)
    return tile(HH, 'A far city made of falling code, with a road running across the plain to an open door of light. A white rabbit runs ahead on the road.', rain.svg() + light + ''.join(merge([b for b in out if b])))

# ---- the traveller ----
def traveller():
    """From behind: short hair, a long coat lifted a little by the wind, walking away from us. 60 x 100."""
    out = []
    coat = catmull([(23, 19), (17, 23), (14.5, 34), (15.5, 48), (12, 66), (6, 84), (14, 86.5), (22, 84), (28, 87), (35, 84.5), (44, 88), (52, 82), (47, 66), (44, 48), (45.5, 34), (43, 23), (37, 19), (30, 17.5), (23, 19)], 6)
    fill = lambda pts, c='#020805': out.append(f'<path fill="{c}" d="{rel(pts)}"/>')
    for a in ([(24, 82), (23, 92), (20, 97), (27, 97), (29, 84)], [(33, 82), (35, 89), (35, 93), (41, 93), (39, 82)]): fill(a); out.append(brush(a, w=1.2, start=.1, end=.1, wob=0, smooth=False))
    fill(coat); out.append(brush(coat, w=1.7, start=.02, end=.02, wob=0, smooth=False))
    neck = [(26.5, 19), (27, 14), (33, 14), (33.5, 19)]; fill(neck)
    head = catmull([(30, 2.5), (24.8, 5), (24.2, 10), (26.6, 15), (30, 16.4), (33.4, 15), (35.8, 10), (35.2, 5), (30, 2.5)], 6); fill(head); out.append(brush(head, w=1.4, start=.02, end=.02, wob=0, smooth=False))
    out.append(brush([(22.5, 20), (26, 16.5), (30, 18.4), (34, 16.5), (37.5, 20)], w=1.3, wob=0))      # turned-up collar
    out.append(brush([(30, 19), (30.4, 50), (28.5, 86)], w=1.1, start=.1, end=.3, wob=.2))               # the coat's back seam
    for a in ([(19, 26), (20.5, 40), (18.5, 55)], [(41, 26), (39.4, 40), (41.5, 55)]): out.append(brush(a, w=1.1, wob=0))   # arms at the sides
    for a in ([(21.5, 58), (18, 72), (13.5, 83)], [(37.5, 58), (41, 70), (45.5, 84)], [(25, 62), (23.5, 74), (21.5, 82)], [(34.5, 62), (35, 74), (35.4, 82)]): out.append(brush(a, w=.9, start=.4, end=.2, wob=0))
    return '<svg viewBox="0 0 60 100" aria-hidden="true" fill="currentColor" stroke="none">' + ''.join(out) + '</svg>'

def tile(h, label, body):
    body = body.replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width')
    return f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

def _parts(g): return list(g.geoms) if hasattr(g, 'geoms') else [g]

for name, make in (('horizon', horizon), ('room', first_stretch), ('traveller', traveller)):
    s = make()
    with open(os.path.join(OUT, f'{name}.svg'), 'w') as fh: fh.write(s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1) + '\n')
    print(name, len(s) // 1024, 'KB')
