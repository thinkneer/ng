"""Drawings for Class 12 English Core, About the book: Flamingo (CLAUDE.md §4c).
python3 scripts/art/flamingo-about.py <out folder> writes gifts, colour, flock, leg, bill and wing .svg."""
import math, os, sys
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
import ink
from ink import brush, catmull, f, hatch

GOLD = '#E0B400'


def tube(pts, w0, w1, n=10):
    """A smooth neck: overlapping discs along the curve, w0 thick at the start and w1 at the end."""
    c = catmull(pts, n)
    m = len(c) - 1
    discs = [Point(x, y).buffer((w0 + (w1 - w0) * i / m) / 2, 8) for i, (x, y) in enumerate(c)]
    return unary_union([discs[i].union(discs[i + 1]).convex_hull for i in range(m)])


def d_of(g, tol=0.25):
    polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    out = ''
    for p in polys:
        q = list(p.simplify(tol).exterior.coords)
        out += ink.rel(q[:-1])
    return out


def shape(g, tint=0.35, sw=1.3, tol=0.25):
    return f'<path d="{d_of(g, tol)}" class="uf" fill="currentColor" fill-opacity="{tint}" stroke="none"/>' \
           f'<path d="{d_of(g, tol)}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linejoin="round"/>'


def dark(pts, n=6):
    return f'<path d="{ink.rel(catmull(pts, n))}" fill="currentColor" stroke="none"/>'


def leg(pts, w=2.4, knee=True):
    dense = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dense += [(x0 + (x1 - x0) * i / 8, y0 + (y1 - y0) * i / 8) for i in range(8)]
    s = brush(dense + [pts[-1]], w=w, start=0.02, end=0.05, wob=0, smooth=False)
    if knee and len(pts) > 2:
        x, y = pts[1]
        s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(w * 1.05)}" fill="currentColor" stroke="none"/>'
    return s


def tr(pts, x, y, k, flip=1):
    return [(x + k * flip * a, y + k * b) for a, b in pts]


BODY = [(-34, 6), (-24, -10), (-4, -17), (16, -14), (27, -3), (22, 9), (4, 16), (-16, 14)]


def standing(x, y, k, pose='tall', flip=1, tint=0.35, one=True, detail=True, water=80, sw=1.3):
    """Bird with the body centre at (x, y). pose: tall (looks ahead) or feed (bill upside down in the water)."""
    T = lambda p: tr(p, x, y, k, flip)
    body = Polygon(catmull(T(BODY + [BODY[0]]), 8))
    if pose == 'tall':
        neck = T([(16, -6), (31, -12), (33, -28), (22, -42), (21, -56), (31, -64)])
        head = T([(24, -64), (30, -70), (39, -69), (43, -63), (39, -58), (30, -58)])
        bill = T([(41, -67), (49, -63), (52, -55), (50, -50), (46, -53), (43, -58), (39, -59)])
        tip = T([(51, -59), (52, -55), (50, -50), (46, -53), (47, -56)])
        eye = T([(36, -65)])[0]
    else:
        neck = T([(16, -4), (31, -17), (48, -15), (57, 4), (55, 32), (50, 58)])
        head = T([(44, 56), (43, 65), (47, 71), (54, 70), (57, 63), (55, 55)])
        bill = T([(47, 70), (43, 76), (35, 79), (29, 76), (33, 72), (40, 69), (44, 64)])
        tip = T([(36, 79), (29, 76), (33, 72), (37, 73)])
        eye = T([(50, 64)])[0]
    n = tube(neck, 12 * k, 6.5 * k)
    h = Polygon(catmull(head + [head[0]], 6)).buffer(0)
    bird = unary_union([body, n, h]).buffer(0)
    s = ''
    s += leg(T([(2, 13), (4, 44), (2, water)]), w=2.6 * k ** .5)
    s += leg(T([(-4, 13), (16, 29), (-9, 34)]) if one else T([(-8, 13), (-6, 44), (-10, water)]), w=2.4 * k ** .5)
    s += shape(bird, tint, sw)
    b = Polygon(catmull(bill + [bill[0]], 6)).buffer(0)
    s += f'<path d="{d_of(b)}" fill="none" stroke="currentColor" stroke-width="{sw}"/>'
    s += dark(tip + [tip[0]])
    s += f'<circle cx="{f(eye[0])}" cy="{f(eye[1])}" r="{f(1.5 * k ** .5)}" fill="currentColor" stroke="none"/>'
    if detail:
        for a, w in ((T([(-30, 4), (-14, 1), (4, 3), (16, 0)]), 1.5), (T([(-28, 8), (-12, 7), (6, 8)]), 1.3),
                     (T([(-22, -4), (-8, -8), (8, -7)]), 1.1), (T([(-18, 11), (-6, 11), (4, 12)]), 1.0)):
            s += brush(a, w=w * k ** .5, start=0.1, end=0.1, wob=0.2)
        s += dark(T([(-38, 9), (-30, 3), (-22, 5), (-26, 10), (-33, 12)]) + T([(-38, 9)]))
    return s


def flying(x, y, k, flip=1, tint=0.35, sw=1.2, detail=True):
    T = lambda p: tr(p, x, y, k, flip)
    body = Polygon(catmull(T([(-24, 2), (-10, -6), (10, -6), (22, -2), (12, 6), (-8, 7), (-24, 2)]), 8))
    neck = tube(T([(12, -1), (30, -3), (48, 1), (62, 0)]), 8 * k, 4.5 * k)
    head = Polygon(catmull(T([(58, -3), (64, -5), (70, -2), (69, 3), (62, 4), (58, -3)]), 6))
    bill = T([(69, -2), (76, 1), (78, 7), (75, 8), (71, 4), (67, 3)])
    near = T([(12, -3), (8, -22), (-4, -42), (-22, -56), (-20, -38), (-16, -22), (-12, -3)])
    far = T([(16, -4), (20, -22), (18, -40), (8, -52), (4, -36), (2, -18), (0, -4)])
    s = ''
    s += f'<path d="{ink.rel(catmull(far + [far[0]], 5))}" class="uf" fill="currentColor" fill-opacity="{tint * .6:.2f}" stroke="currentColor" stroke-width="{sw * .8:.1f}"/>'
    s += leg(T([(-20, 2), (-46, 5), (-72, 6)]), w=2.2 * k ** .5, knee=False)
    s += leg(T([(-18, 4), (-44, 8), (-70, 10)]), w=2.0 * k ** .5, knee=False)
    s += shape(unary_union([body, neck, head]).buffer(0), tint, sw)
    w = Polygon(catmull(near + [near[0]], 6)).buffer(0)
    s += shape(w, tint + .15, sw)
    s += dark(T([(-22, -56), (-20, -38), (-16, -20), (-11, -20), (-12, -36), (-14, -47), (-22, -56)]))
    s += f'<path d="{ink.rel(catmull(bill, 5))}" fill="currentColor" stroke="none"/>'
    if detail:
        for a in ([(-2, -40), (0, -24), (2, -8)], [(-7, -42), (-6, -26), (-5, -8)], [(3, -30), (6, -18), (7, -6)]):
            s += brush(T(a), w=1.0, start=0.1, end=0.1, wob=0.2)
    return s


def water(x0, x1, y, rows=3, gap=9, seed=3):
    ink.R.seed(seed)
    s = ''
    for r in range(rows):
        x = x0 + 14 * r
        while x < x1 - 14 * r - 20:
            L = ink.R.uniform(16, 40)
            s += brush([(x, y + gap * r), (x + L / 2, y + gap * r + 1.4), (x + L, y + gap * r)], w=1.0, start=0.1, end=0.1, wob=0.2)
            x += L + ink.R.uniform(10, 26)
    return s


def svg(w, h, label, body, extra=''):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none"{extra}>{body}</svg>'


def gifts():
    b = flying(240, 62, 1.0)
    b += water(10, 330, 222)
    b += standing(100, 118, 1.3, 'feed')
    b += f'<path d="M134 220 a18 5 0 0 0 36 0 M124 220 a28 10 0 0 0 56 0" fill="none" stroke="{GOLD}" stroke-width="1.6"/>'
    return svg(340, 246, 'Two flamingos: one stands on one leg in shallow water with its bill upside down, one flies with neck and legs stretched out', b)


def colour():
    b = '<path d="M8 150 H332" fill="none" stroke="currentColor" stroke-width="0.8"/>'
    chick = shape(unary_union([Polygon(catmull([(30, 118), (36, 106), (50, 102), (62, 108), (64, 120), (54, 128), (38, 128), (30, 118)], 8)),
                               tube([(58, 110), (66, 102), (64, 92)], 8, 6), Point(66, 89).buffer(6)]).buffer(0), 0.0, 1.3)
    chick += leg([(48, 127), (49, 138), (48, 150)], 2) + leg([(42, 127), (42, 138), (40, 150)], 2)
    chick += dark([(71, 88), (80, 91), (71, 93), (71, 88)]) + '<circle cx="67" cy="88" r="1.3" fill="currentColor"/>'
    chick += ''.join(brush(p, w=0.9, start=0.1, end=0.1) for p in ([(36, 114), (40, 118)], [(44, 110), (48, 115)], [(52, 112), (55, 118)], [(42, 121), (47, 125)]))
    b += f'<g data-step="1">{chick}</g>'
    food = ''.join(brush([(x, y), (x + 5, y - 3), (x + 10, y), (x + 8, y + 3)], w=2.2, start=0.4, end=0.2, colour=GOLD) for x, y in ((92, 160), (110, 166), (128, 159), (150, 167), (170, 160), (190, 166)))
    b += f'<g data-step="2">{standing(142, 92, .72, "feed", tint=0.12)}{food}</g>'
    b += f'<g data-step="3">{standing(262, 83, .84, "tall", tint=0.6)}</g>'
    t = '<g font-size="12" fill="currentColor" text-anchor="middle"><g data-step="1"><text x="50" y="190">hatched grey</text></g><g data-step="2"><text x="150" y="190">feeds, for years</text></g><g data-step="3"><text x="272" y="190">full colour</text></g></g>'
    return svg(340, 200, 'Three stages: a plain chick, a young bird feeding on golden shrimp, an adult in full colour', b + t)


def flock():
    """Thirteen birds in four groups: 4 wing, 3 colour, 2 bill, 4 leg."""
    group = {g: '' for g in ('wing', 'colour', 'bill', 'leg')}
    for i, x in enumerate((44, 126, 208, 290)):
        group['wing'] += flying(x + 4, 46 + 12 * (i % 2), .48, tint=.4, sw=1, detail=False)
    for x, t in ((40, .06), (92, .35), (144, .75)):
        group['colour'] += standing(x, 140, .6, 'tall', tint=t, one=False, detail=False, sw=1.1)
    for x in (222, 284):
        group['bill'] += standing(x, 140, .6, 'feed', tint=.4, one=False, detail=False, sw=1.1)
    for x in (48, 126, 204, 282):
        group['leg'] += standing(x, 264, .6, 'tall', tint=.4, detail=False, sw=1.1)
    b = water(10, 330, 189, rows=1) + water(10, 330, 313, rows=1, seed=5)
    b += ''.join(group.values())
    t = ''
    for x, y, s in ((170, 84, 'wing: 4 texts'), (92, 208, 'colour: 3 texts'), (246, 208, 'bill: 2 texts'), (170, 332, 'one leg: 4 texts')):
        t += f'<text x="{x}" y="{y}" text-anchor="middle" font-size="13">{s}</text>'
    lab = 'Thirteen flamingos in four groups: four fly, three show colour, two feed with the bill upside down, four stand on one leg'
    return svg(340, 340, lab, b + t)


def legs():
    b = water(20, 220, 138, rows=2, gap=7)
    b += standing(112, 72, .82, 'tall', tint=0.35)
    b += f'<path d="M114.5 16 V150" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    return svg(240, 154, 'A flamingo on one leg, its weight straight above the foot', b)


def wing():
    b = flying(118, 82, 1.25)
    b += f'<path d="M16 128 C70 142 160 140 226 116" fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-dasharray="6 5"/>'
    return svg(240, 150, 'A flamingo in flight, neck and legs stretched out in one line', b)


def upside():
    b = water(20, 220, 134, rows=2, gap=7)
    b += standing(92, 62, .9, 'feed', tint=0.35)
    b += f'<circle cx="130" cy="124" r="24" fill="none" stroke="{GOLD}" stroke-width="2"/>'
    return svg(240, 156, 'A flamingo feeding with its bill upside down in the water', b)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    made = {'gifts': gifts(), 'colour': colour(), 'flock': flock(), 'leg': legs(), 'bill': upside(), 'wing': wing()}
    for k, v in made.items():
        open(os.path.join(out, k + '.svg'), 'w').write(v)
        print(k, len(v))
