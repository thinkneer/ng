"""Drawings for Class 11 English Core, About the book: Snapshots (CLAUDE.md §4c).
python3 scripts/art/snapshots-about.py <out folder> writes horse, word, strip, prints, name, edge and p1 … p5 .svg.
Gold has one meaning: look here first. The white horse keeps fixed colours so it stays white on dark paper."""
import math, os, sys
from ink import brush, catmull, f, rel

GOLD, PALE, INK = '#E0B400', '#F7F4EC', '#33312C'
LINE = 'fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round"'


def svg(w, h, label, body):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none">{body}</svg>'


def loop(pts, n=6):
    return catmull(list(pts) + [pts[0]], n)


def shape(pts, o=.3, w=1.1, n=6, colour=None):
    c = f'fill="{colour}"' if colour else f'class="uf" fill="currentColor" fill-opacity="{o}"'
    d = rel(loop(pts, n) if n else pts)
    return f'<path d="{d}" {c}/>' + (f'<path d="{d}" {LINE} stroke-width="{w}"/>' if w else '')


def box(x, y, w, h, o=.15, sw=1.1, r=0):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" class="uf" fill="currentColor" fill-opacity="{o}"/><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" {LINE} stroke-width="{sw}"/>'


def ln(pts, w=1, n=6, extra=''):
    return f'<path d="{rel(catmull(pts, n) if n else pts, False)}" {LINE} stroke-width="{w}" {extra}/>'


def text(x, y, s, size=11, anchor='middle', w=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{anchor}"{w}>{s}</text>'


def at(x, y, k, body):
    return f'<g transform="translate({f(x)} {f(y)}) scale({k})">{body}</g>'


# ---------- the five pictures, each in a 120 x 90 window ----------
def horse():
    """Through Aram's window before dawn: horse from the left, Mourad on its back, cut by the frame."""
    s = '<rect width="120" height="90" class="uf" fill="currentColor" fill-opacity=".34"/>'
    s += f'<circle cx="22" cy="70" r="13" fill="{GOLD}"/>'
    s += '<path d="M0 74 C20 69 40 72 60 74 S100 77 120 74 V90 H0z" class="uf" fill="currentColor" fill-opacity=".55"/>'
    H = [(54, 10), (57, 17), (51, 23), (45, 33), (38, 43), (33, 50), (32, 56), (36, 60), (42, 59), (47, 55), (55, 52), (62, 47), (65, 50), (63, 60), (62, 72), (64, 91), (121, 91), (121, 53), (108, 50), (96, 49), (88, 42), (80, 30), (71, 20), (63, 15), (60, 9), (57, 14)]
    d = rel(loop(H, 5))
    s += f'<path d="{d}" fill="{PALE}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    ink = f'fill="none" stroke="{INK}" stroke-linecap="round"'
    for a in ([(62, 15), (70, 25), (69, 33)], [(68, 19), (77, 30), (76, 39)], [(74, 24), (83, 36), (82, 45)], [(80, 31), (89, 43), (88, 51)], [(58, 15), (57, 22), (54, 27)]):
        s += brush(a, w=3, start=.1, end=.7, wob=.1, colour=INK)
    s += f'<circle cx="52" cy="31" r="1.9" fill="{INK}"/><path d="M48.5 28.5 C50 26.8 53 26.6 55.5 28" {ink} stroke-width="1"/>'
    s += f'<path d="M36 51.5 q1.6 -1.4 2.6 .4" {ink} stroke-width="1.2"/><path d="M34 57 Q38 57 41 54.5" {ink} stroke-width=".9"/>'
    s += f'<path d="M62 46 C60 41 60 36 62 31" {ink} stroke-width=".8"/><path d="M72 62 C70 72 72 82 74 90" {ink} stroke-width=".8"/>'
    # Mourad
    s += f'<path d="M93 50 C92 40 93 32 98 29 C104 27 110 30 112 38 L114 51 C113 61 107 69 104 79 C104 83 94 84 90 81 C92 78 96 78 96 75 C96 68 98 60 97 52z" fill="{INK}"/>'
    s += f'<path d="M98 34 C92 38 87 40 82 41" {ink} stroke-width="4.6"/>'
    s += f'<circle cx="101" cy="20" r="7.2" fill="#C99B72" stroke="{INK}" stroke-width="1"/><path d="M94.5 17 C95 10 107 9 109 17 C109.5 21 108 24 107 25 C106 20 103 17 94.5 17z" fill="{INK}"/><path d="M95.5 23.5 q2 1.5 4 .6" {ink} stroke-width=".9"/><circle cx="96.8" cy="19.6" r=".8" fill="{INK}"/>'
    return s


def spoon():
    """The silver drawer, seen from above, pulled open."""
    s = shape([(0, 0), (120, 0), (120, 18), (0, 18)], .3, 0, 0)
    s += shape([(22, 18), (98, 18), (110, 64), (10, 64)], .1, 1.2, 0)
    s += ln([(46, 18), (41, 64)], .9, 0) + ln([(74, 18), (79, 64)], .9, 0)
    s += box(6, 64, 108, 20, .45, 1.2, 1.5) + f'<circle cx="60" cy="74" r="3.6" fill="{PALE}" stroke="currentColor" stroke-width="1"/>'
    # fork
    s += ln([(31, 37), (27, 60)], 2.2, 0) + ln([(28.5, 23), (28, 31), (31, 37), (35.5, 32), (37, 24)], 1.5) + ln([(32.6, 23), (31.8, 36)], 1.5, 0)
    # spoon
    s += f'<path d="M60 38 L60 60" stroke="currentColor" stroke-width="4.4" stroke-linecap="round"/><path d="M60 38 L60 60" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="60" cy="31" rx="6" ry="8.4" fill="{GOLD}" stroke="currentColor" stroke-width="1"/>' + ln([(57, 28), (57, 32), (58.5, 35)], .8)
    # knife
    s += ln([(91, 44), (94, 60)], 2.4, 0) + shape([(85, 22), (88, 21.5), (93, 43), (89.5, 44)], .25, 1, 0)
    return s


def cups():
    """The table from above: two cups, the cards, two lives trading places."""
    def cup(x, y, flip):
        return f'<circle cx="{x}" cy="{y}" r="15" class="uf" fill="currentColor" fill-opacity=".14"/><circle cx="{x}" cy="{y}" r="15" {LINE} stroke-width="1.1"/><circle cx="{x}" cy="{y}" r="9" class="uf" fill="currentColor" fill-opacity=".55"/><circle cx="{x}" cy="{y}" r="9" {LINE} stroke-width="1.2"/>' + ln([(x + flip * 8, y + 4), (x + flip * 14, y + 7), (x + flip * 13, y + 1), (x + flip * 9, y)], 1.6)
    s = '<ellipse cx="60" cy="45" rx="57" ry="41" class="uf" fill="currentColor" fill-opacity=".1"/>' + f'<ellipse cx="60" cy="45" rx="57" ry="41" {LINE} stroke-width="1.2"/>'
    for i, a in enumerate((-22, 0, 22)):
        s += f'<g transform="translate({60 + (i - 1) * 7} {47 + abs(i - 1) * 1.5}) rotate({a})"><rect x="-6" y="-9" width="12" height="18" rx="1.5" fill="{PALE}" stroke="{INK}" stroke-width="1"/><path d="M0 -4 L3 0 L0 4 L-3 0z" fill="{INK}"/></g>'
    s += cup(26, 45, -1) + cup(94, 45, 1)
    for d, h in (('M31 25 C44 10 76 10 88 23', 'M90 26 l-8.5 -1.8 l6.2 -6z'), ('M89 65 C76 80 44 80 32 67', 'M30 64 l8.5 1.8 l-6.2 6z')):
        s += f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/><path d="{h}" fill="{GOLD}"/>'
    return s


def basins():
    """Cold, hot, and the child carried between them."""
    def basin(x):
        return shape([(x - 23, 62), (x + 23, 62), (x + 16, 82), (x - 16, 82)], .3, 1.2, 0) + f'<ellipse cx="{x}" cy="62" rx="23" ry="6" fill="{PALE}" stroke="currentColor" stroke-width="1.2"/>'
    s = basin(28) + basin(92)
    for x, y in ((20, 60.5), (30, 63), (37, 60)):
        s += f'<path d="M{x} {y} l4 -1.6 l3 2 l-4 1.6z" class="uf" fill="currentColor" fill-opacity=".6"/>'
    for x in (82, 92, 102):
        s += ln([(x, 54), (x - 3, 48), (x + 2, 42), (x - 1, 35)], 1.2)
    # the wrapped child
    s += shape([(41, 33), (47, 23), (60, 20), (75, 24), (85, 31), (78, 37), (64, 41), (49, 41)], 0, 1.3, 6, GOLD)
    s += f'<circle cx="47" cy="27" r="9.6" fill="#E7B48C" stroke="{INK}" stroke-width="1.2"/>'
    s += f'<path d="M42.4 25.6 q1.8 1.4 3.4 0 M48.8 25.6 q1.8 1.4 3.4 0" fill="none" stroke="{INK}" stroke-width="1" stroke-linecap="round"/><ellipse cx="47.3" cy="31" rx="2.2" ry="1.7" fill="{INK}"/><path d="M45 17.6 q2.5 -3.6 4.6 -.8" fill="none" stroke="{INK}" stroke-width="1" stroke-linecap="round"/>'
    s += f'<path d="M56 22.5 C61 28 62 35 59 41 M66 21 C72 27 73 33 71 39" fill="none" stroke="{INK}" stroke-width=".9"/>'
    for a in ([(33, 20), (28, 16)], [(35.5, 13.5), (32, 8)], [(42, 10.5), (41, 4.5)]):
        s += ln(a, 1.3, 0)
    return s


def melon(people=False):
    """The melon, crowned, on the throne."""
    s = shape([(34, 88), (34, 20), (42, 9), (60, 5), (78, 9), (86, 20), (86, 88)], .3, 1.2, 0)
    s += box(26, 52, 12, 36, .5, 1.1, 2) + box(82, 52, 12, 36, .5, 1.1, 2) + box(38, 66, 44, 22, .5, 1.1, 1)
    s += f'<ellipse cx="60" cy="50" rx="19" ry="17" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/>'
    for r in (-14, -7.5, 0, 7.5, 14):
        s += f'<path d="M60 33.5 C{60 + r * 1.35:.1f} 41 {60 + r * 1.35:.1f} 59 60 66.5" fill="none" stroke="{INK}" stroke-width="{2.4 if r else 2}" stroke-opacity=".75"/>'
    s += f'<path d="M46 34 L43.5 19 L52 26 L60 15 L68 26 L76.5 19 L74 34 C66 37.5 54 37.5 46 34z" fill="{GOLD}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
    return s


PICS = [(horse, 'white horse'), (spoon, 'silver spoon'), (cups, 'two cups'), (basins, 'two basins'), (melon, 'crowned melon')]
ALT = ['A boy on a white horse, seen through a window before sunrise', 'An open drawer with a fork, a spoon and a knife', 'Two tea cups and playing cards on a table, with two arrows trading places',
       'A crying baby held between a cold basin and a steaming one', 'A striped melon wearing a crown on a throne']


def pic(i, x, y, k, cid):
    """One print: white border, picture clipped to its window."""
    p = 6 * k
    return (f'<rect x="{f(x - p)}" y="{f(y - p)}" width="{f(120 * k + 2 * p)}" height="{f(90 * k + 2 * p)}" rx="2" fill="none" stroke="currentColor" stroke-width="1"/>'
            f'<clipPath id="{cid}"><rect width="120" height="90"/></clipPath>' + at(x, y, k, f'<g clip-path="url(#{cid})">{PICS[i][0]()}</g>')
            + f'<rect x="{f(x)}" y="{f(y)}" width="{f(120 * k)}" height="{f(90 * k)}" {LINE} stroke-width="1.2"/>')


def horse_fig():
    k = 1.7
    return svg(320, 228, 'A photograph print of a boy on a white horse at dawn; the picture cuts the horse off at its edges', pic(0, 58, 24, k, 'sn-h') + text(160, 212, 'inside the edges: one moment', 12)
               + ''.join(ln(a, 1, 0, 'stroke-dasharray="3 4"') for a in ([(274, 110), (304, 110)], [(274, 165), (304, 165)], [(46, 150), (16, 150)])))


def bird(x, y, k, rot=0):
    b = [(-17, 2), (-12, -3), (-5, -4), (2, -5), (13, -1), (22, 5), (13, 5), (2, 6), (-8, 5)]
    w1 = [(-3, -3), (-2, -16), (8, -29), (15, -32), (13, -18), (8, -3)]
    w2 = [(0, -3), (9, -14), (24, -22), (26, -18), (18, -7), (9, -1)]
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">' + shape(w2, .3, 1) + shape(b, .8, 1) + shape(w1, .55, 1) + f'<circle cx="-11" cy="-.6" r="1.1" fill="#fff"/></g>'


def word():
    s = text(80, 20, '1808: a snap shot', 12) + text(240, 20, '1860: a snap-shot', 12)
    s += f'<path d="M160 10 V176" {LINE} stroke-width=".7" stroke-dasharray="3 4"/>'
    s += bird(78, 88, 1.25, 8) + f'<path d="M132 138 C118 128 108 116 101 104" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 6"/>'
    s += text(80, 172, 'no time to aim', 12)
    s += bird(238, 92, 1.05, 8)
    for a in ([(188, 62), (188, 44), (208, 44)], [(272, 44), (292, 44), (292, 62)], [(292, 112), (292, 130), (272, 130)], [(208, 130), (188, 130), (188, 112)]):
        s += f'<path d="{rel(a, False)}" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
    s += text(240, 172, 'no time to pose', 12)
    return svg(320, 184, 'Left, a flying bird and a hurried shot. Right, the same bird held inside the corners of a camera frame', s)


def man(x, y, k=1, crown=False, shrug=False):
    s = shape([(-8, 32), (-7, 4), (-3, 0), (3, 0), (7, 4), (8, 32)], .5, 1, 0) + f'<circle cx="0" cy="-7" r="5.6" fill="{PALE}" stroke="{INK}" stroke-width="1"/>'
    if shrug:
        s += ln([(-6, 5), (-13, 11), (-17, 4)], 1.8) + ln([(6, 5), (13, 11), (17, 4)], 1.8)
    return at(x, y, k, s)


def strip():
    """Before, the picture, after: The Tale of Melon City in one strip."""
    s = f'<g data-step="1"><clipPath id="sn-m"><rect width="120" height="90"/></clipPath>' + at(112, 40, .92, f'<g clip-path="url(#sn-m)">{melon()}</g>')
    s += f'<rect x="112" y="40" width="110.4" height="82.8" {LINE} stroke-width="1.6"/>' + text(167, 142, 'the picture', 12) + '</g>'
    b = shape([(8, 128), (8, 62), (20, 46), (50, 38), (80, 46), (92, 62), (92, 128), (78, 128), (78, 74), (68, 64), (50, 60), (32, 64), (22, 74), (22, 128)], .3, 1.2, 0)
    for a in ([(14, 50), (26, 65)], [(33, 41), (38, 61)], [(67, 41), (62, 61)], [(86, 50), (74, 65)], [(8, 84), (22, 84)], [(8, 104), (22, 104)], [(78, 84), (92, 84)], [(78, 104), (92, 104)]):
        b += ln(a, .9, 0)
    b += man(46, 93, 1.1) + f'<g transform="translate(64 74) rotate(38) scale(.42)"><path d="M-14 12 L-16.5 -3 L-8 4 L0 -7 L8 4 L16.5 -3 L14 12 C6 15.5 -6 15.5 -14 12z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/></g>'
    s += f'<g data-step="2">{b}' + text(50, 142, 'before', 12) + '</g>'
    a = man(250, 96, 1, shrug=True) + man(284, 90, 1.1, shrug=True) + man(314, 99, .9, shrug=False)
    s += f'<g data-step="3">{a}' + text(282, 142, 'after', 12) + '</g>'
    return svg(330, 156, 'Three parts: a king loses his crown under a low arch; a crowned melon on a throne, in a frame; people shrugging', s)


def prints():
    s, k = '', .76
    for i, (x, y) in enumerate([(14, 36), (124, 36), (234, 36), (69, 166), (179, 166)]):
        s += pic(i, x, y, k, f'sn-p{i + 1}') + text(x + 46, y + 90, f'{i + 1} · {PICS[i][1]}', 10.5)
    return svg(340, 264, 'Five photographs in two rows: a white horse, a silver spoon, two cups, two basins with a baby, a crowned melon', s)


def name():
    """A box camera looking at you."""
    s = ln([(66, 46), (78, 20), (162, 20), (174, 46)], 3) + box(44, 46, 152, 104, .22, 1.5, 6) + box(44, 46, 152, 20, .5, 1.3, 5)
    s += f'<circle cx="120" cy="108" r="32" class="uf" fill="currentColor" fill-opacity=".3"/><circle cx="120" cy="108" r="32" {LINE} stroke-width="1.5"/><circle cx="120" cy="108" r="22" fill="{INK}" stroke="currentColor" stroke-width="1.2"/><path d="M107 101 C110 94 116 91 122 91" fill="none" stroke="{PALE}" stroke-width="2.4" stroke-linecap="round"/>'
    s += f'<rect x="170" y="38" width="14" height="8" rx="2" fill="{GOLD}" stroke="currentColor" stroke-width="1.1"/>' + box(58, 51, 18, 10, .1, 1, 1)
    return svg(240, 160, 'An old box camera with a gold shutter button', s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    F = {'horse': horse_fig(), 'word': word(), 'strip': strip(), 'prints': prints(), 'name': name()}
    for i in range(5):
        F[f'p{i + 1}'] = svg(240, 184, ALT[i], pic(i, 12, 12, 1.78, f'sn-c{i + 1}'))
    for k, v in F.items():
        open(f'{out}/{k}.svg', 'w').write(v)
    print({k: len(v) for k, v in F.items()})
