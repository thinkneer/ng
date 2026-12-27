"""Drawings for Class 12 English Core, A Thing of Beauty (CLAUDE.md §4c).
python3 scripts/art/thing-of-beauty.py <out folder> writes garland, beats, images, tether, bower, grows, pall, shelters, tales, fountain, sentences, scan and window .svg.
Shared helpers come from last-lesson.py, lost-spring.py, indigo.py, pancakes.py, going-places.py and keeping-quiet.py."""
import importlib, math, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
kq = importlib.import_module('keeping-quiet')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND, BG, oval, CREAM, GREY = ig.BOLD, ig.HAND, pc.BG, pc.oval, kq.CREAM, kq.GREY
person, waves, tree = kq.person, kq.waves, kq.tree


def leaf(x, y, a, k=1, op=.7):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({k})">' + tint('M0 0C4-8 14-8 20 0C14 8 4 8 0 0Z', op, 1.2) + '</g>'


def rose(x, y, k=1):
    s = ''.join(oval(7 * math.cos(a), 7 * math.sin(a), 6, 6, 1.2, CREAM, 1, INK) for a in [i * 2 * math.pi / 5 - 1.57 for i in range(5)])
    return g(x, y, k, s + disc(0, 0, 4.2, 1.1, GOLD, 1, INK))


def daffodil(x, y, h, k=1, a=0):
    s = p(f'M0 0Q{f(a / 3)} {f(-h / 2)} 0 {f(-h)}', 2.4) + p(f'M0 0Q-10 {f(-h * .4)} -7 {f(-h * .75)}M0 0Q10 {f(-h * .35)} 9 {f(-h * .6)}', 2.8)
    b = ''.join(f'<g transform="rotate({i * 60})">' + p('M0 0C-6-6-5-14 0-17C5-14 6-6 0 0Z', 1.1, CREAM, 1, INK) + '</g>' for i in range(6))
    return g(x, y, k, s + g(0, -h, 1, b + disc(0, 0, 6, 1.3, GOLD, 1, INK) + disc(0, 0, 2.6, 0, INK, .55)))


def sheep(x, y, k=1, flip=1):
    s = p('M-9 0V-9M-3 0V-8M5 0V-8M10 0V-9', 2.4)
    s += p('M-14-14C-20-22-10-28-6-25C-2-31 8-30 9-25C17-26 18-14 11-12C8-6-10-6-14-14Z', 1.6, CREAM, 1, INK)
    return g(x, y, k, s + oval(18, -20, 6, 4.5, 1.2, SLATE, 1, GREY), flip)


def fern(x, y, h, lean=0, k=1):
    """One frond, root at (x, y), bending by `lean`."""
    s = p(f'M0 0Q0 {f(-h * .6)} {lean} {-h}', 1.8)
    for i in range(1, 7):
        u = i / 7
        cx, cy, w = lean * u * u, -h * (1.2 * u - .2 * u * u), 12 * (1 - u) + 3
        s += p(f'M{f(cx - w)} {f(cy - 3)}L{f(cx)} {f(cy)}L{f(cx + w)} {f(cy - 3)}', 2)
    return g(x, y, k, s)


# ---- motifs, 100 wide and 80 high ----

def m_sun():
    s = disc(50, 40, 19, 1.8, GOLD, 1, INK)
    return s + ''.join(p(f'M{f(50 + 25 * math.cos(a))} {f(40 + 25 * math.sin(a))}L{f(50 + r * math.cos(a))} {f(40 + r * math.sin(a))}', 2.4) for a, r in [(i * math.pi / 6, 36 if i % 2 == 0 else 31) for i in range(12)])


def m_moon():
    return p('M58 6A35 35 0 1 0 82 58A29 29 0 0 1 58 6Z', 1.8, CREAM, 1, INK) + ''.join(p(f'M{x} {y - 5}V{y + 5}M{x - 5} {y}H{x + 5}', 1.8, col=GOLD) for x, y in ((78, 22), (90, 42)))


def m_trees():
    return p('M4 78H96', 1.6) + g(40, 78, .92, tree(True)) + g(80, 78, .5, tree(True)) + sheep(24, 78, .72) + sheep(62, 78, .62, -1)


def m_daff():
    return p('M8 78H92', 1.6) + daffodil(28, 78, 42, 1) + daffodil(52, 78, 56, 1.05) + daffodil(76, 78, 38, .95)


def m_rill():
    s = tint('M40 2C60 16 26 30 44 44C62 58 30 66 38 80H70C64 66 88 56 70 42C54 30 78 14 62 2Z', .28, 1.6)
    s += p('M52 8q6 8-2 16M56 34q14 8 2 20M52 62q-4 6 0 12', 1.6)
    return s + fern(22, 60, 46, 22) + fern(14, 78, 40, 18) + fern(84, 66, 48, -20) + fern(92, 80, 36, -14)


def m_rose():
    s = fern(16, 80, 52, -8) + fern(86, 80, 54, 8) + p('M50 80C40 60 62 50 50 22M47 58Q32 50 28 36M54 44Q70 40 74 24', 2.2)
    return s + leaf(48, 66, -30) + leaf(50, 52, 200, .8) + rose(50, 18, 1.05) + rose(27, 34, .95) + rose(75, 24, .95)


def m_dead():
    """A stone figure with a sword on a plinth, laurel round it."""
    s = tint('M30 80V64H70V80Z', .5, 1.8) + p('M36 72H64', 1.4) + person(50, 64, .92, .8) + p('M66 30V62M61 38H71', 2.6)
    for i in range(6):
        a = math.radians(100 + i * 24)
        x, y = 38 * math.cos(a), 34 * math.sin(a)
        s += f'<g transform="translate({f(50 + x)} {f(42 - y)}) rotate({f(-math.degrees(a) - 60)})">' + p('M0 0C3-5 9-5 13 0C9 5 3 5 0 0Z', 1.1, GOLD, 1, INK) + '</g>'
        s += f'<g transform="translate({f(50 - x)} {f(42 - y)}) rotate({f(math.degrees(a) - 120)})">' + p('M0 0C3-5 9-5 13 0C9 5 3 5 0 0Z', 1.1, GOLD, 1, INK) + '</g>'
    return s


def m_tale():
    s = p('M50 34C38 24 20 24 6 30V74C20 68 38 68 50 78C62 68 80 68 94 74V30C80 24 62 24 50 34Z', 2, CREAM, 1, INK) + p('M50 34V78', 1.6, col=INK)
    s += p('M14 40Q28 36 42 42M14 49Q28 45 42 51M14 58Q28 54 42 60M58 42Q72 36 86 40M58 51Q72 45 86 49M58 60Q72 54 86 58', 1.4, col=GREY)
    return s + ''.join(p(f'M{x} {y - k}L{x + k * .3:g} {y - k * .3:g}L{x + k} {y}L{x + k * .3:g} {y + k * .3:g}L{x} {y + k}L{x - k * .3:g} {y + k * .3:g}L{x - k} {y}L{x - k * .3:g} {y - k * .3:g}Z', 1, GOLD, 1, INK) for x, y, k in ((50, 12, 10), (28, 14, 6), (72, 14, 6)))


def m_bower():
    s = p('M4 78H96', 1.6) + p('M14 78V40Q14 6 50 6T86 40V78', 3)
    for i in range(11):
        a = math.pi * (1 - i / 10)
        s += leaf(50 + 36 * math.cos(a), 40 - 33 * math.sin(a), -math.degrees(a) + (60 if i % 2 else -130), .85, .6)
    for y in (52, 66):
        s += leaf(14, y, 190, .7, .6) + leaf(86, y, -10, .7, .6)
    s += tint('M24 72H78V78H24Z', .6, 1.4) + disc(32, 64, 6, 1.5, 'currentColor', .8) + p('M38 71C44 58 66 60 78 71Z', 1.5, 'currentColor', .45)
    return s + t(46, 52, 'z', 13, col=GOLD, extra=BOLD) + t(55, 42, 'z', 16, col=GOLD, extra=BOLD)


def m_band():
    s = oval(50, 42, 36, 30, 3.2)
    for i in range(16):
        a = i * math.pi / 8
        s += leaf(50 + 36 * math.cos(a), 42 + 30 * math.sin(a), math.degrees(a) + 60, .75)
    return s + ''.join(rose(50 + 36 * math.cos(a), 42 + 30 * math.sin(a), .85) for a in [i * math.pi / 3 + .3 for i in range(6)])


def m_pall():
    s = disc(76, 18, 11, 1.4, GOLD, 1, INK) + p('M60 12L54 8M60 24L53 26M92 24l6 3M92 12l6-3', 2, col=GOLD)
    s += tint('M8 78V60H92V78Z', .25, 1.6)
    return s + p('M4 78V44Q24 32 44 40Q58 40 66 28Q74 40 68 54Q60 66 64 78Q56 74 50 78Q42 73 34 78Q24 73 18 78Q10 74 4 78Z', 1.6, SLATE, 1, GREY) + p('M20 74Q18 58 26 48M40 74Q40 60 50 50', 1.4, col=GREY)


def m_fountain():
    s = p('M8 14C12 2 28 2 34 8C42 0 58 0 64 8C72 2 88 4 92 14Z', 1.6, CREAM, 1, INK)
    s += p('M34 15C36 36 30 50 18 60M46 15C47 38 44 50 38 60M56 15C55 38 58 50 62 60M66 15C66 36 72 50 82 60', 3, col=GOLD)
    return s + tint('M8 60H92Q88 78 50 78T8 60Z', .5, 1.8) + p('M20 66Q50 72 80 66', 1.4)


def m_bloom():
    return p('M20 78H80', 1.6) + g(50, 78, 1.25, leaf(0, -14, -30, .8) + leaf(0, -20, 210, .8) + p('M0 0V-40', 2.4) + rose(0, -42, 1.05)) + ''.join(p(f'M50 26m-{r} 0a{r} {r} 0 0 1 {2 * r} 0', 2, col=GOLD, extra=DASH if r > 30 else '') for r in (24, 32))


# ---- figures ----

def tag(x, y, s, w=None):
    w = w or len(s) * 7 + 12
    return p(f'M{f(x - w / 2)} {f(y - 13)}h{f(w)}v18h-{f(w)}Z', 1.2, CREAM, 1, INK) + t(x, y + .5, s, 12.5, col=INK, extra=BOLD)


def garland():
    cx, cy, rx, ry = 170, 200, 122, 150
    items = ((m_sun, 'the sun'), (m_moon, 'the moon'), (m_trees, 'shady trees'), (m_daff, 'daffodils'), (m_rill, 'clear rills'), (m_rose, 'musk-roses'), (m_dead, 'mighty dead'), (m_tale, 'lovely tales'))
    s = oval(cx, cy, rx, ry, 9, 'none', None, GOLD) + oval(cx, cy, rx, ry, 1.4)
    for i in range(56):
        a = i * 2 * math.pi / 56
        s += leaf(cx + rx * math.cos(a), cy + ry * math.sin(a), math.degrees(a) + (50 if i % 2 else 140), .62, .7)
    s += disc(cx, cy + 78, 36, 1.8, 'currentColor', .3) + p(f'M{cx - 26} {cy + 62}q14-14 24-4t18 8q-2 14-16 18-20-2-26-22ZM{cx + 8} {cy + 96}q12-10 20-4-4 12-14 14Z', 1.2, 'currentColor', .4)
    s += person(cx, cy + 43, 1.05, .75) + t(cx, cy - 46, 'what binds us', 14, extra=HAND) + t(cx, cy - 30, 'to the earth', 14, extra=HAND)
    for i, (fn, n) in enumerate(items):
        a = math.radians(i * 45 - 90)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        s += disc(x, y, 34, 2, BG, 1) + g(x - 26, y - 25, .52, fn()) + tag(x, y + 43, n)
    return svg(340, 392, 'A garland of eight flowers round a person standing on the Earth: the sun, the moon, shady trees, daffodils, clear rills, musk-roses, the mighty dead and lovely tales', s, 10)


def grid(items, w, h, k, x0, dx, dy, label, size=12.5, steps=False, y0=0):
    s = ''
    for i, (fn, n) in enumerate(items):
        x, y = x0 + (i % 3) * dx, 10 + (i // 3) * dy
        c = g(x, y, k, fn()) + t(x + 50 * k, y + 80 * k + 17, f'{i + 1}. {n}' if steps else n, size, extra=BOLD)
        s += f'<g data-step="{i + 1}">{c}</g>' if steps else c
    return svg(w, h, label, s, y0)


def beats():
    return grid(((m_bloom, 'joy for ever'), (m_bower, 'its gifts'), (m_band, 'flowery band'), (m_pall, 'pall lifted'), (m_daff, 'the proofs'), (m_fountain, 'the fountain')), 340, 240, 1, 8, 112, 118,
                'The argument in six beats: a flower whose glow spreads, a sleeper in a bower, a ring of flowers, a dark cloth drawn back, daffodils, and a fountain pouring from the clouds', 11.8, True)


def images():
    return grid(((m_bower, 'bower'), (m_band, 'flowery band'), (m_pall, 'pall'), (m_moon, 'the moon'), (m_rill, 'cooling covert'), (m_fountain, 'endless fountain')), 340, 236, .94, 14, 109, 118,
                'Six images: a sleeper in a leafy bower, a ring of flowers, a dark cloth drawn back, the moon, a stream hidden under ferns, a fountain pouring from the clouds', 12, False, 4)


def tether():
    words = (('despond-', 'ence'), ('few noble', 'natures'), ('gloomy', 'days'), ('unhealthy', 'ways'))
    s = p('M2 292Q170 244 338 292Z', 0, 'currentColor', .35, extra=' class="uf"') + p('M2 292Q170 244 338 292', 2)
    for i, (a, b) in enumerate(words):
        x, y = 44 + i * 84, 44 + (0 if i in (1, 2) else 14)
        s += p(f'M{x} {y + 34}Q{f((x + 170) / 2)} 112 {170 + (i - 1.5) * 8:g} 134', 1.3) + oval(x, y, 39, 32, 1.4, SLATE, 1, GREY) + p(f'M{x - 5} {y + 38}L{x} {y + 31}L{x + 5} {y + 38}Z', 1.2, SLATE, 1, GREY)
        s += t(x, y - 1, a, 12.5, col=CREAM) + t(x, y + 14, b, 12.5, col=CREAM)
    s += g(170, 196, 1, person(0, 0, 1, .8, arms='M-7-34L-16-20M7-34L16-20'))
    pts = [(170 + 30 * math.sin(i / 14 * math.pi * 2), 172 + i * 6.8) for i in range(15)]
    d = f'M{f(pts[0][0])} {f(pts[0][1])}' + ''.join(f'L{f(x)} {f(y)}' for x, y in pts[1:])
    s += p(d, 5, col=GOLD) + p(d, 1.2) + ''.join(leaf(x, y, (i * 70) % 360, .6) for i, (x, y) in enumerate(pts)) + ''.join(rose(*pts[i], .72) for i in (2, 6, 10, 14))
    s += t(214, 218, 'the flowery band', 14, 'start', extra=HAND)
    return svg(340, 286, 'Four dark balloons, despondence, few noble natures, gloomy days and unhealthy ways, try to carry a person off; a garland of flowers holds the person to the Earth', s, 6)


def bower():
    s = p('M4 150H236', 1.8) + p('M36 150V84Q36 20 120 20T204 84V150', 4)
    for i in range(25):
        a = math.pi * (1 - i / 24)
        s += leaf(120 + 84 * math.cos(a), 84 - 62 * math.sin(a), -math.degrees(a) + (60 if i % 2 else -130), 1.15, .55)
    for i, y in enumerate((96, 108, 120, 132, 144)):
        s += leaf(36, y, 190 if i % 2 else -10, 1, .55) + leaf(204, y, -10 if i % 2 else 190, 1, .55)
    s += ''.join(rose(x, y, .9) for x, y in ((48, 58), (84, 28), (128, 20), (172, 36), (198, 72), (36, 114), (204, 122)))
    s += tint('M66 138H176V146H66Z', .6, 1.6) + p('M74 146V150M168 146V150', 3) + p('M66 138Q70 122 88 126V138Z', 1.6, CREAM, 1, INK)
    s += disc(88, 118, 11, 1.8, 'currentColor', .7) + p('M99 137C108 108 158 112 176 137Z', 1.8, 'currentColor', .4, extra=' class="uf"')
    return svg(240, 152, 'A person asleep on a bench under an arch of leaves and roses', s + t(112, 96, 'z', 15, col=GOLD, extra=BOLD) + t(124, 82, 'z', 19, col=GOLD, extra=BOLD) + t(140, 66, 'z', 23, col=GOLD, extra=BOLD), 2)


def grows():
    s = p('M8 92H332', 1.5)
    for i in range(4):
        x = 48 + i * 82
        s += disc(x, 62, 14 + i * 7.5, 0, GOLD, .32, GOLD) + disc(x, 62, 14 + i * 7.5, 1.6, col=GOLD)
        if i < 3:
            lean = i * 16
            s += p(f'M{x} 92Q{x} {70 + i * 3} {x + lean * .8:g} {60 + i * 8}', 2.4) + leaf(x, 82, -30, .6) + g(x + lean * .8, 58 + i * 8, .85 - i * .12, rose(0, 0))
            if i:
                s += ''.join(oval(x + dx, 90, 4, 2, 1, CREAM, 1, INK) for dx in ((-10, 8) if i == 1 else (-16, -6, 6, 26)))
        s += t(x, 124, ('the first look', 'a week on', 'a winter on', 'years later')[i], 12.5)
    return svg(340, 124, 'A rose fades and falls over four pictures until only the ground is left, while the golden circle of joy round it grows larger each time', s, 10)


def pall():
    s = p('M4 156H236', 1.8) + disc(198, 38, 20, 1.6, GOLD, 1, INK)
    s += ''.join(p(f'M{f(198 + 27 * math.cos(a))} {f(38 + 27 * math.sin(a))}L{f(198 + 38 * math.cos(a))} {f(38 + 38 * math.sin(a))}', 2.4, col=GOLD) for a in (1.7, 2.3, 2.9, 3.5, 4.1))
    s += p('M182 54L128 104L160 156H236V60Z', 0, GOLD, .2) + person(140, 156, 1.5, .55)
    s += p('M14 156C16 104 48 60 96 58C120 56 140 40 160 48C150 60 136 68 128 84C116 108 124 134 116 156Q108 149 98 156Q86 148 74 156Q60 148 46 156Q28 149 14 156Z', 1.8, SLATE, 1, GREY)
    s += p('M44 148Q44 104 78 78M76 148Q74 112 104 84M102 146Q100 118 118 86', 1.5, col=GREY)
    return svg(240, 162, 'A heavy dark cloth is drawn back from a person, and sunlight falls on the face', s, 0)


def shelters():
    items = ((m_bower, 'a bower', 'for our sleep'), (m_trees, 'a shady boon', 'for simple sheep'), (m_rill, 'a cooling covert', 'against the heat'), (m_rose, 'the forest brake', 'full of musk-roses'))
    s = ''
    for i, (fn, a, b) in enumerate(items):
        x, y = 22 + (i % 2) * 170, 8 + (i // 2) * 142
        s += g(x, y, 1.22, fn()) + t(x + 61, y + 115, a, 14, extra=BOLD) + t(x + 61, y + 131, b, 13)
    return svg(336, 284, 'Four sheltered places: a sleeper in a bower, sheep under trees, a stream under ferns, roses among ferns', s, 4)


def tales():
    s = p('M120 104C92 84 50 84 14 98V160C50 146 92 146 120 166C148 146 190 146 226 160V98C190 84 148 84 120 104Z', 2.2, CREAM, 1, INK) + p('M120 104V166', 1.8, col=INK)
    s += p('M28 110Q64 98 104 114M28 122Q64 110 104 126M28 134Q64 122 104 138M136 114Q176 98 212 110M136 126Q176 110 212 122M136 138Q176 122 212 134', 1.6, col=GREY)
    return svg(240, 166, 'Out of an open book rises the statue of a hero with a sword, crowned with laurel', s + g(64, 8, 1.14, m_dead()), 4)


def fountain():
    s = p('M20 40C16 20 44 10 58 22C70 4 106 4 118 20C132 4 168 8 176 24C196 12 224 22 220 40Z', 1.8, CREAM, 1, INK) + p('M12 40H228', 3, col=GOLD)
    for i in range(9):
        x = 68 + i * 13
        s += p(f'M{x} 42C{x + (i - 4) * 1.5:g} 80 {x + (i - 4) * 3} 104 {x + (i - 4) * 5} 132', 2.6, col=GOLD if i % 2 == 0 else GREY)
    s += tint('M36 132H204Q200 164 120 164T36 132Z', .45, 2) + p('M52 140' + waves(0, 136, 0, 17, 4)[4:], 1.6)
    s += person(20, 164, .95, .6, arms='M7-32L22-28') + person(220, 164, .95, .6, arms='M-7-32L-22-28') + p('M4 164H236', 1.8)
    return svg(240, 162, 'From the golden edge of the clouds a fountain pours without end into a wide bowl; two people reach out to it', s, 6)


ENDS = 'forever never keep sleep breathing wreathing earth dearth days ways all pall moon boon daffodils rills make brake blooms dooms dead read drink brink'.split()


def sentences():
    s, h = '', 14
    y = lambda i: 14 + i * h
    for i, w in enumerate(ENDS):
        n = i + 1
        o = .25 if n <= 5 else .75 if n <= 13 else .45
        if n == 13:
            s += p(f'M96 {y(i)}h44v9h-44Z', 0, 'currentColor', .75, extra=' class="uf"') + p(f'M146 {y(i)}h46v9h-46Z', 0, 'currentColor', .45, extra=' class="uf"') + p(f'M143 {y(i) - 3}v15', 2.4)
        else:
            s += p(f'M96 {y(i)}h96v9h-96Z', 0, 'currentColor', o, extra=' class="uf"')
        s += t(200, y(i) + 8.500, w, 12, 'start', extra=BOLD if n in (5, 6, 13, 14) else '')
    for c in range(12):
        a, b = y(2 * c) + 4.5, y(2 * c + 1) + 4.5
        hot = c in (2, 6)
        s += p(f'M274 {f(a)}Q{290 if not hot else 296} {f((a + b) / 2)} 274 {f(b)}', 4 if hot else 1.6, col=GOLD if hot else GREY)
    for a, b, n, q in ((0, 4, '1. the claim', '5 lines'), (5, 11.6, '2. the reason', '7½ lines'), (12.6, 23, '3. the proof', '11½ lines')):
        m = (y(a) + y(b) + 9) / 2
        s += p(f'M92 {f(y(a))}h-5V{f(y(b) + 9)}h5', 1.4) + t(82, m - 1, n, 12.5, 'end', extra=BOLD) + t(82, m + 15, q, 12.5, 'end')
    s += t(300, y(5) + 1, 'the rhyme', 12.5, 'start', extra=HAND) + t(300, y(5) + 15, 'ties them', 12.5, 'start', extra=HAND) + t(300, y(13) + 1, 'and again', 12.5, 'start', extra=HAND)
    return svg(368, 350, 'The twenty-four lines as bars in three blocks, one for each sentence. The rhymes breathing and wreathing, moon and boon, join one sentence to the next', s, 4)


def scan():
    rows = (('The band line', 'A flow’ ry band to bind us to the earth'), ('First try', 'A thing of beau ty is a con stant joy'), ('The line we know', 'A thing of beau ty is a joy for ev er'))
    s = ''
    for r, (n, line) in enumerate(rows):
        y = 18 + r * 78
        syl = line.split()
        s += t(6, y, f'{n}: {len(syl)} syllables', 13, 'start', extra=BOLD)
        for i, w in enumerate(syl):
            x = 20 + i * 31.5
            s += (disc(x, y + 22, 9.5, 1.6, GOLD, 1, INK) if i % 2 else disc(x, y + 22, 4.5, 1.5, 'currentColor' if i < 10 else 'none', .4)) + t(x, y + 47, w, 12.5)
    return svg(360, 226, 'Soft and strong beats drawn as small and large dots for three lines; the famous line has one extra soft beat at the end', s, 2)


def window():
    s = ''
    for i, (x, n) in enumerate(((8, 'a view of trees'), (178, 'a brick wall'))):
        s += p(f'M{x} 12h154v84h-154Z', 2, BG, 1) + p(f'M{x} 12h154v84h-154Z', 0, 'currentColor', .1, extra=' class="uf"')
        if i == 0:
            s += g(x + 42, 94, .82, tree(True)) + g(x + 112, 94, .92, tree(True)) + p(f'M{x} 94h154', 1.6)
        else:
            for r in range(7):
                s += p(f'M{x} {12 + r * 12}h154' + ''.join(f'M{x + c * 22 + (11 if r % 2 else 0)} {12 + r * 12}v12' for c in range(7) if c * 22 + (11 if r % 2 else 0) > 0), 1.1)
        s += p(f'M{x} 12h154v84h-154ZM{x + 77} 12v84', 3) + t(x + 77, 114, n, 13.5, extra=BOLD)
    for r, (lab, a, b, k) in enumerate((('days in hospital after the operation', 7.96, 8.70, 15), ('worried notes by the nurses, per patient', 1.13, 3.96, 26))):
        y = 140 + r * 62
        s += t(6, y, lab, 12.5, 'start', extra=HAND)
        s += p(f'M6 {y + 8}h{f(a * k)}v14h-{f(a * k)}Z', 1.4, GOLD, 1, INK) + t(12 + a * k, y + 20, f'{a:.2f}  trees', 12.5, 'start', extra=BOLD)
        s += tint(f'M6 {y + 26}h{f(b * k)}v14h-{f(b * k)}Z', .6, 1.4) + t(12 + b * k, y + 38, f'{b:.2f}  wall', 12.5, 'start', extra=BOLD)
    return svg(340, 246, 'Two hospital windows, one with trees and one with a brick wall. Patients who saw trees stayed 7.96 days against 8.70, and had 1.13 worried notes each against 3.96', s, 4)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (garland, beats, images, tether, bower, grows, pall, shelters, tales, fountain, sentences, scan, window):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
