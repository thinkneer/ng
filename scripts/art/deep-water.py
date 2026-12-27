"""Drawings for Class 12 English Core, Deep Water (CLAUDE.md §4c).
python3 scripts/art/deep-water.py <out folder> writes pool, fear, pulley, people, beats, usa, wentworth, warm, wave, shadow,
faces, pieces and cork .svg. Shared helpers come from last-lesson.py and lost-spring.py."""
import importlib, math, os, sys
from shapely.geometry import Polygon
from ink import catmull, f, hatch

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
GOLD, svg, p, tint, t, g, disc, DASH = ll.GOLD, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH
INK = ls.INK
BOLD = ' font-weight="700"'


def curve(pts, n=8):
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in catmull(pts, n))


def ripple(x0, x1, y, step=16, h=5):
    d = f'M{f(x0)} {f(y)}'
    n = max(1, round((x1 - x0) / step))
    s = (x1 - x0) / n
    for i in range(n):
        d += f'q{f(s / 2)} {f(-h if i % 2 == 0 else h)} {f(s)} 0'
    return d


def water(x, y, w, h, op=.16):
    return p(f'M{x} {y}h{w}v{h}h-{w}Z', 0, 'currentColor', op, extra=' class="uf"')


def peak(x, y, k=1, snow=True):
    """A mountain with its foot at y, summit at (x, y - 80k)."""
    s = tint(f'M{f(x - 62 * k)} {y}L{f(x - 24 * k)} {f(y - 44 * k)}L{f(x - 14 * k)} {f(y - 40 * k)}L{f(x)} {f(y - 80 * k)}L{f(x + 18 * k)} {f(y - 46 * k)}L{f(x + 28 * k)} {f(y - 50 * k)}L{f(x + 62 * k)} {y}Z', .28, 1.6)
    s += hatch(Polygon([(x + 2 * k, y - 74 * k), (x + 18 * k, y - 46 * k), (x + 28 * k, y - 50 * k), (x + 58 * k, y - 2), (x + 12 * k, y - 2)]), 60, 4.4, .6)
    if snow:
        s += p(f'M{f(x - 13 * k)} {f(y - 45 * k)}l{f(5 * k)} {f(-3 * k)}l{f(4 * k)} {f(6 * k)}l{f(5 * k)} {f(-6 * k)}l{f(6 * k)} {f(4 * k)}', 1.2)
    return s


def swimmer(col='currentColor'):
    """Crawl stroke, moving right; water line at y = 0."""
    s = disc(20, -3, 6, 1.2, 'currentColor', .85)
    s += p('M12 0C2-3-8 0-20 4', 6, col=col) + p('M12-2C16-16 26-18 32-10L38-1', 3.4, col=col) + p('M-20 4l-12-4M-20 5l-12 3', 3, col=col)
    return s


def pulley_wheel(x, y, r=9):
    return disc(x, y, r, 2.4) + disc(x, y, 2.4, 1, GOLD, 1) + p(f'M{x} {y - r}V{y - r - 7}', 2.4)


def terror(k=1):
    """Mr Terror: a small jagged shape with two eyes."""
    d = 'M0-20L5-11L14-16L13-6L22-4L14 3L18 12L8 10L3 19L-3 10L-13 13L-11 3L-21-1L-12-6L-15-15L-5-11Z'
    s = p(d, 1.4, 'currentColor', .85)
    return g(0, 0, k, s + '<circle cx="-4" cy="-2" r="2.6" fill="#E0B400"/><circle cx="6" cy="-2" r="2.6" fill="#E0B400"/>')


# ---- motifs, about 100 wide and 80 high ----

def m_wave():
    s = tint('M0 78V52C14 50 20 30 38 18C58 6 82 12 90 30C80 24 66 26 62 38C58 52 74 66 100 68V78Z', .3, 1.8)
    s += p('M12 62C26 56 30 38 44 28M28 68C40 60 42 48 50 38M44 72C52 68 50 58 54 52', 1)
    s += p('M90 30q4 6-1 9M84 27q0 7-6 7M74 27q-2 6-8 5', 1.3)
    return s


def m_pool():
    s = p('M4 14H30V76H96V14', 2) + water(30, 22, 66, 54, .22) + p(ripple(30, 96, 22, 11, 4), 1.4)
    s += p('M63 32V66M63 66l-5-7M63 66l5-7', 2.4, col=GOLD) + t(80, 54, '9 ft', 12)
    return s


def m_leg():
    """Icy horror: a heart gripped by frost."""
    s = tint('M48 74C20 54 10 40 14 26C18 12 38 10 48 26C58 10 78 12 82 26C86 40 76 54 48 74Z', .3, 1.8)
    for x, y, k in ((30, 32, 1), (62, 40, 1.2), (46, 56, .8)):
        s += p(''.join(f'M{f(x - 9 * k * math.cos(a))} {f(y - 9 * k * math.sin(a))}L{f(x + 9 * k * math.cos(a))} {f(y + 9 * k * math.sin(a))}' for a in (0, 1.05, 2.09)), 1.6)
    return s


def m_pulley():
    s = p('M2 10H98', 3) + pulley_wheel(50, 26, 9) + p('M41 26V58M59 26L88 62', 1.8, col=GOLD)
    return s + tint('M20 58H62V68H20Z', .5, 1.4) + p('M36 56h10v14h-10Z', 1.6, GOLD, 1)


def m_lake():
    return water(0, 40, 100, 38, .24) + p(ripple(0, 100, 40, 14, 4), 1.4) + g(46, 40, .9, swimmer()) + tint('M0 40Q8 26 18 40ZM84 40Q92 28 100 40Z', .55, 1.2)


def m_warm():
    return peak(50, 62, .7) + water(0, 62, 100, 16, .24) + p(ripple(0, 100, 62, 14, 3), 1.2) + p('M76 22q7-8 14 0M72 14q11-12 22 0', 1.8, col=GOLD)


def m_wings():
    """Water wings: two air bags joined by a strap."""
    s = tint('M6 46C0 26 14 10 30 14C44 18 44 44 36 58C26 70 10 64 6 46Z', .3, 1.8) + tint('M94 46C100 26 86 10 70 14C56 18 56 44 64 58C74 70 90 64 94 46Z', .3, 1.8)
    return s + p('M39 34H61M39 42H61', 1.6) + p('M16 26q6-8 13-4M80 22q6 0 8 8', 1.4) + disc(30, 60, 3, 1.4, GOLD, 1)


def m_mother():
    """Her warning: a board beside a fast river."""
    s = p('M50 40V72', 3) + p('M18 6H82V40H18Z', 1.6, GOLD, 1) + t(50, 20, 'he drowned', 11, col=INK) + t(50, 34, 'here', 11, col=INK)
    return s + p(ripple(0, 100, 66, 18, 7), 2) + p(ripple(0, 100, 75, 14, 6), 1.4)


BROAD = 'M22 128V96C10 92 4 78 10 62C16 50 30 52 36 48C30 38 32 26 44 24C56 24 60 38 54 48C62 52 74 48 82 60C88 76 82 92 70 96V128Z'


def m_big():
    """The big boy, seen as he fell on a thin child: a broad shape."""
    return g(14, -16, .74, tint(BROAD, .45, 1.8) + p('M26 72q10 8 20 0q10 8 20 0M46 72V92', 1.3))


def fir(x, y, k=1):
    return p(f'M{x} {y}V{f(y - 8 * k)}', 2) + p(f'M{f(x - 7 * k)} {f(y - 6 * k)}H{f(x + 7 * k)}L{x} {f(y - 26 * k)}Z', 1, 'currentColor', .8)


def m_father():
    return g(0, 0, 1, m_wave()) + t(74, 12, 'ha ha', 12, 'start', extra=' font-style="italic"')


# ---- note figures ----

def pool():
    """Three times down, two jumps: the path of his head in nine feet of water."""
    top, bot = 58, 196
    s = p(f'M4 {top - 14}H40V{bot}H336', 2.2) + water(40, top, 296, bot - top, .15)
    s += p(ripple(40, 336, top, 20, 4), 1.3)
    s += p(''.join(f'M{x} {bot}v7' for x in range(56, 336, 20)), .9)
    s += p('M22 62V196M18 62h8M18 196h8', 1.2) + f'<text x="14" y="134" font-size="12" text-anchor="middle" fill="currentColor" transform="rotate(-90 14 134)">nine feet</text>'
    a = [(48, 34), (58, 30), (68, 58), (80, 130), (92, 190)]
    b = [(92, 190), (104, 150), (118, 90), (132, 53)]
    c = [(132, 53), (146, 90), (164, 150), (182, 190)]
    d = [(182, 190), (194, 150), (208, 95), (222, 57)]
    e = [(222, 57), (238, 92), (258, 130), (290, 158), (326, 172)]
    s += p(curve(a), 2.2) + p(curve(b), 3.4, col=GOLD) + p(curve(c), 2.2) + p(curve(d), 3.4, col=GOLD) + p(curve(e), 2.2, extra=' stroke-dasharray="2 6"')
    for x, y, m in ((132, 53, 0), (222, 58, 1)):
        s += disc(x, y, 9, 1.4, 'var(--bg, #fff)', 1) + disc(x, y, 9, 1.4, 'currentColor', .25)
        s += f'<circle cx="{x - 3}" cy="{y - 3}" r="1.300"/><circle cx="{x + 3}" cy="{y - 3}" r="1.300"/>' + (p(f'M{x} {y - 1}v3', 1.1))
    s += t(132, 34, 'eyes and nose', 12) + t(232, 34, 'eyes only', 12)
    s += t(92, 218, 'jump 1', 13, extra=BOLD) + t(182, 218, 'jump 2', 13, extra=BOLD) + t(290, 218, 'no jump', 13, extra=BOLD)
    return svg(340, 224, 'A pool nine feet deep in section. His path sinks to the bottom, rises to the surface after the first jump, sinks again, rises after the second jump, then sinks a third time and fades out', s)


def fear():
    """The size of the fear through his life."""
    s = p('M30 12V176H334', 1.5)
    pts = [(34, 150), (46, 118), (56, 136), (72, 148), (84, 150), (92, 30), (104, 44), (116, 60), (128, 42), (140, 62), (152, 42), (164, 62), (176, 44)]
    s += p(curve(pts, 6), 2.6, col=GOLD)
    st = ((176, 44), (176, 70), (196, 70), (196, 94), (214, 94), (214, 116), (232, 116), (232, 140), (262, 146), (278, 150), (286, 134), (294, 152), (312, 158), (326, 174))
    s += p('M' + 'L'.join(f'{x} {y}' for x, y in st), 2.6, col=GOLD)
    s += p('M80 14V176M172 14V176M236 14V176', .9, extra=DASH)
    for x, a, b in ((54, 'beach', '3 or 4'), (126, 'after the pool', '10 or 11, then years'), (204, 'instructor', 'Oct to Apr'), (290, 'alone', 'to July, lakes')):
        s += t(x, 192, a, 12, extra=BOLD) + t(x, 206, b, 10.5)
    s += f'<text x="20" y="96" font-size="12" text-anchor="middle" fill="currentColor" transform="rotate(-90 20 96)">size of the fear</text>'
    return svg(340, 212, 'A line for the size of his fear: a bump at the beach, a leap at the pool, years of peaks, four steps down with the instructor, one small blip in the lake, then nothing', s)


def pulley():
    s = p('M20 34H322M26 34V26M316 34V26', 3.2)
    s += p('M62 214V124H336', 2) + water(63, 132, 273, 82, .17) + p(ripple(63, 336, 132, 20, 4), 1.3) + p('M4 124H62', 2.6)
    s += pulley_wheel(206, 52, 11)
    # rope: hand -> pulley -> belt
    s += p('M54 88L197 46M217 54L214 140', 2.2, col=GOLD)
    # instructor
    s += disc(34, 62, 9, 1.4, 'currentColor', .7) + tint('M22 122V88Q22 74 35 74Q46 74 46 88V122Z', .5, 1.4) + p('M42 82L56 88M36 84L54 94', 3.6)
    # Douglas under the pulley
    s += g(206, 142, 1.5, swimmer()) + p('M204 132h11v14h-11Z', 1.4, GOLD, 1)
    s += p('M118 168H300M118 168l8-4M118 168l8 4M300 168l-8-4M300 168l-8 4', 1.5) + t(209, 186, 'back and forth, three months', 12.5)
    return svg(340, 220, 'The instructor on the pool side holds a rope that runs over a pulley on an overhead cable to a belt round Douglas in the water', s, 0)


def people():
    s = ''
    cells = ((14, m_wings, 'Douglas, the boy'), (126, m_father, 'his father'), (234, m_mother, 'his mother'), (14, m_big, 'the big boy'), (126, m_pulley, 'the instructor'), (234, lambda: g(48, 42, 1.7, terror()), 'Mr Terror'))
    for i, (x, fn, name) in enumerate(cells):
        y = 20 if i < 3 else 146
        s += f'<g transform="translate({x} {y})">{g(0, 0, .92, fn())}</g>' + t(x + 46, y + 98, name, 12.5, extra=BOLD)
    return svg(340, 254, 'Six by their things: water wings, a breaking wave with a laugh, a warning board by a river, a flexed arm, a pulley with a belt, a small jagged shape with two eyes', s)


def beats():
    items = (('the wave', m_wave), ('nine feet', m_pool), ('years of fear', m_leg), ('the instructor', m_pulley), ('Wentworth', m_lake), ('Warm Lake', m_warm))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'Deep Water in six beats: a wave, a pool nine feet deep, a heart in frost, a rope and pulley, a swimmer between two islands, a mountain that echoes', s)


COAST = [(-124.7, 48.4), (-122.8, 49), (-95.2, 49), (-94.6, 48.7), (-89.6, 48), (-84.8, 46.5), (-82.5, 45.3), (-82.4, 43), (-79, 42.8), (-79, 43.3), (-76.3, 44.1), (-75, 45), (-71.5, 45), (-70.3, 46.2),
         (-69.2, 47.4), (-68, 47.3), (-67.8, 45.7), (-67, 44.8), (-70.2, 43.6), (-70.8, 42.7), (-70, 41.8), (-72, 41.2), (-74, 40.6), (-75.2, 38.6), (-76, 36.8), (-75.6, 35.3), (-78, 33.9), (-81, 31.8), (-81.3, 30),
         (-80.1, 27), (-80.4, 25.3), (-81.8, 26.2), (-82.8, 28), (-84, 30), (-85.5, 29.8), (-88, 30.3), (-90.2, 29.2), (-93.8, 29.7), (-97.2, 27.8), (-97.3, 26), (-99.2, 26.5), (-101.4, 29.8), (-103.2, 29), (-104.7, 30.6),
         (-106.5, 31.8), (-111, 31.3), (-114.8, 32.5), (-117.1, 32.5), (-118.5, 34), (-120.6, 34.6), (-122.4, 37.3), (-123.8, 39.3), (-124.3, 40.4), (-124.1, 43.5), (-124, 46.2)]


def geo(lon, lat):
    return 22 + (lon + 125) * 5.25, 22 + (49.4 - lat) * 6.9


def usa():
    s = tint('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in (geo(*c) for c in COAST)) + 'Z', .16, 1.5)
    pts = {'ca': geo(-119.6, 35.6), 'wa': geo(-120.7, 46.9), 'or': geo(-121.2, 44.3), 'nh': geo(-71.4, 43.7), 'me': geo(-69, 45.6)}
    for k, (x, y) in pts.items():
        s += disc(x, y, 5.5, 1.4, GOLD, 1)
    lab = (('wa', 78, 47, 'Washington', 'start'), ('or', 78, 68, 'Oregon', 'start'), ('ca', 82, 122, 'California', 'start'), ('me', 262, 34, 'Maine', 'end'), ('nh', 250, 80, 'New Hampshire', 'end'))
    for k, x, y, n, a in lab:
        px, py = pts[k]
        ex = x - 3 if a == 'start' else x + 3
        s += p(f'M{f(px + (6 if a == "start" else -6))} {f(py)}L{ex} {y - 4}', 1) + t(x, y, n, 13, a)
    return svg(340, 190, 'Outline of the United States with five places marked: Washington, Oregon and California in the west, New Hampshire and Maine in the east', s)


def wentworth():
    s = water(0, 62, 300, 122, .2) + p(ripple(0, 300, 62, 20, 4), 1.4)
    s += tint('M0 62Q22 34 52 62ZM252 62Q276 32 300 62Z', .5, 1.5) + fir(14, 46) + fir(28, 44, .8) + fir(280, 44) + fir(266, 48, .8)
    s += p('M52 58H70V62', 2.4) + g(146, 62, 1.15, swimmer())
    s += p('M150 82V168M150 168l-5-8M150 168l5-8', 1.5, extra='') + t(160, 134, 'bottomless', 12.5, 'start')
    s += g(74, 128, 1.05, terror()) + p('M48 126h-14M48 134h-18M50 118h-10', 1.4)
    s += t(28, 82, 'Triggs', 12) + t(264, 82, 'Stamp Act', 12) + t(150, 22, 'two miles', 13, extra=BOLD) + p('M60 18H112M60 18l7-4M60 18l7 4M188 18H242M242 18l-7-4M242 18l-7 4', 1.4, col=GOLD)
    return svg(300, 184, 'A swimmer in the middle of a lake between two islands; deep empty water below him and a small jagged shape running away', s)


def warm():
    s = peak(206, 118, 1.2) + peak(74, 118, .72)
    s += water(0, 118, 280, 62, .2) + p(ripple(0, 280, 118, 20, 4), 1.4) + p(ripple(30, 250, 160, 20, 3), .8)
    s += g(112, 138, 1.1, swimmer())
    s += p('M150 106q8-10 4-22M160 112q13-16 6-36', 2, col=GOLD) + p('M176 60q-10-10-24-10M180 46q-14-12-34-10', 2, col=GOLD)
    s += t(68, 30, 'a shout of joy,', 12.5) + t(68, 45, 'and the peak answers', 12.5)
    return svg(280, 180, 'A swimmer in a mountain lake; sound waves go up to a peak and come back', s)


def wave():
    s = p('M0 166H240', 1.4)
    s += tint('M0 166V108C28 104 40 66 74 44C106 26 142 38 152 66C138 56 120 60 114 78C108 102 130 128 240 132V166Z', .34, 2)
    s += p('M20 138C48 126 54 92 82 70M46 150C70 138 74 112 92 92M78 156C94 146 92 128 102 112', 1.1)
    s += p('M152 66q6 8-1 13M142 60q2 11-8 12M128 60q-2 9-11 9', 1.5)
    s += disc(136, 122, 8, 1.4, 'currentColor', .85) + p('M142 116L166 84', 3.6) + p('M166 84l5-7M166 84l7-1', 2.2)
    # father, only to the waist, standing firm
    s += tint('M168 20H204L202 78L206 166H192L188 90L182 166H168L170 78Z', .36, 1.6) + p('M170 58q18 6 32 0', 1.1)
    s += t(210, 36, 'ha ha', 14, 'start', extra=' font-style="italic"')
    return svg(250, 160, 'A curling wave closes over a small child who reaches for his father’s hand; the father stands and laughs', s, 12)


def shadow():
    s = p('M0 128H132V176M132 128V176', 2.2) + p('M0 24H240', 1)
    s += p(''.join(f'M{x} 24V128' for x in range(20, 132, 24)) + 'M0 50H132M0 76H132M0 102H132', .5)
    # the shadow on the tiled wall
    s += p(BROAD, 0, 'currentColor', .42, extra=' class="uf"')
    # a thin boy on the edge
    s += disc(110, 84, 8, 1.4, 'currentColor', .85) + p('M110 94C106 106 108 116 112 124', 7) + p('M112 124H136L140 150', 4) + p('M110 100L120 118', 3)
    s += water(133, 140, 107, 36, .2) + p(ripple(133, 240, 140, 18, 4), 1.4)
    s += t(188, 70, 'an empty pool', 12.5) + t(188, 86, 'and a shadow', 12.5)
    return svg(240, 156, 'A thin boy sits alone on the edge of a pool; behind him the shadow of a much bigger body falls on the tiled wall', s, 22)


def faces():
    s = p('M150 14V166', 1, extra=DASH)
    s += water(8, 34, 134, 120, .34) + water(158, 34, 134, 120, .14)
    s += p('M20 96L30 60L38 132L48 52L58 138L68 56L78 134L88 62L98 124L108 70L118 118L130 84', 3)
    s += p('M170 62C186 74 196 84 212 92C234 102 256 106 282 108', 3, col=GOLD) + p('M170 124q14 4 28 0t28 0t28 0t28 0', 1.2)
    s += t(75, 26, 'struggling: terror', 13, extra=BOLD) + t(225, 26, 'letting go: peace', 13, extra=BOLD)
    return svg(300, 164, 'Left: a wild jagged line in dark water, struggling is terror. Right: one smooth gold line in light water, letting go is peace', s, 6)


def pieces():
    s = ''.join(tint(f'M{x} 30h60v60h-60Z', op, 1.5) for x, op in ((8, .16), (80, .28), (152, .4))) + t(74, 65, '+', 16) + t(146, 65, '+', 16)
    s += pulley_wheel(33, 46, 6) + p('M39 47L50 72M27 47V72', 1.6, col=GOLD) + p('M18 72h16v6h-16Z', 1.2, GOLD, 1)
    s += disc(110, 52, 8, 1.4, 'currentColor', .7) + ''.join(disc(x, y, q, 1.2) for x, y, q in ((100, 70, 2.4), (109, 75, 3), (119, 71, 2)))
    s += p('M160 50L180 58L200 52M160 68L180 74L200 76', 3.6)
    for x, n in ((38, 'float'), (110, 'breathe'), (182, 'kick')):
        s += t(x, 106, n, 13, extra=BOLD)
    s += p('M110 114V128M110 128l-5-6M110 128l5-6', 1.8)
    s += water(20, 152, 182, 24, .22) + p(ripple(20, 202, 152, 18, 4), 1.4) + g(108, 152, 1.25, swimmer(GOLD))
    return svg(222, 162, 'Three jigsaw pieces, float, breathe and kick, join into one swimmer', s, 16)


def cork():
    s = water(4, 44, 232, 118, .18) + p(ripple(4, 236, 44, 18, 4), 1.4) + p('M4 162H236', 2)
    s += p('M44 28h22l4 24h-30Z', 1.6, GOLD, 1) + p('M48 34h14M46 41h18', .9, col=INK) + p('M55 150V66M55 66l-7 11M55 66l7 11M46 112h-8M64 126h8M64 98h8', 2)
    s += disc(176, 112, 9, 1.4, 'currentColor', .85) + p('M176 122V146M172 120L166 92M180 120L188 92M176 146l-6 14M176 146l6 14', 4.4) + p('M176 88V62', 1.6, extra=DASH)
    s += t(55, 20, 'what he expected', 12.5) + t(176, 20, 'what happened', 12.5)
    return svg(240, 160, 'Left: a cork shoots up to the surface. Right: a boy reaches up, still deep under water', s, 6)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (pool, fear, pulley, people, beats, usa, wentworth, warm, wave, shadow, faces, pieces, cork):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
