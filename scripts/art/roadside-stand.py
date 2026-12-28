"""Drawings for Class 12 English Core, A Roadside Stand (CLAUDE.md §4c).
python3 scripts/art/roadside-stand.py <out folder> writes answers, beats, images, stall, spoken, gift, sleep, window, stops, mercy, threads and rupee .svg.
Shared helpers come from last-lesson.py, lost-spring.py, indigo.py, pancakes.py and keeping-quiet.py."""
import importlib, math, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
kq = importlib.import_module('keeping-quiet')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND, BG, oval, CREAM, GREY = ig.BOLD, ig.HAND, pc.BG, pc.oval, kq.CREAM, kq.GREY
person, coin = kq.person, ig.coin


def flip(x, y, s, size, extra=BOLD):
    """One letter painted the wrong way round, its left edge at (x, y)."""
    w = size * .72
    return f'<g transform="translate({f(x + w)} {f(y)}) scale(-1 1)">{t(0, 0, s, size, "start", INK, extra)}</g>'


def sign(x, y, word, size=15, a=0):
    """Hand-painted capitals; every N and S is turned the wrong way."""
    s, cx = '', 0
    for c in word:
        w = size * {'I': .4, ' ': .35, 'W': 1, 'M': .95}.get(c, .76)
        if c in 'NS':
            s += flip(cx, 0, c, size)
        elif c != ' ':
            s += t(cx, 0, c, size, 'start', INK, BOLD)
        cx += w
    b = p(f'M-7 {-size - 3}H{f(cx + 5)}V6H-7Z', 1.6, CREAM, 1, INK)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({a})">{b}{s}</g>'


def car(k=1, flip_=1, gold=False):
    """A shining saloon, wheels on y = 0, about 92 wide, nose to the right."""
    s = tint('M-45-10V-24Q-43-31-30-33L-18-50Q-15-54-9-54H14Q20-54 24-48L33-34Q46-32 46-22V-10Z', .7, 1.8)
    s += p('M-22-34L-12-48H0V-34ZM5-34V-48H14L24-34Z', 1.2, CREAM, 1, INK) + p('M-38-26H-24M30-28H40', 2.2, col=GOLD if gold else CREAM)
    for x in (-25, 26):
        s += disc(x, -9, 9, 1.8, SLATE, 1, GREY) + disc(x, -9, 3, 0, CREAM, 1)
    return f'<g transform="scale({k * flip_:g} {k:g})">{s}</g>'


def squash(x, y, k=1):
    return g(x, y, k, p('M-9 0C-18 0-20-14-10-16C-4-17-3-22-4-28C-5-36 4-38 7-33C9-29 5-27 4-23C2-15 14-14 12-5C10 1-2 1-9 0Z', 1.3, GOLD, 1, INK) + disc(-9, -8, 1.3, 0, INK, .6) + disc(-2, -4, 1.3, 0, INK, .6) + disc(5, -8, 1.3, 0, INK, .6))


def quart(x, y, k=1):
    s = ''.join(disc(dx, dy, 4, .9, SLATE, 1, GREY) for dx, dy in ((-9, -15), (-3, -17), (3, -17), (9, -15), (-6, -20), (0, -22), (6, -20)))
    return g(x, y, k, s + p('M-14-14H14L10 0H-10Z', 1.3, CREAM, 1, INK) + p('M-12-9H12M-11-5H11', .9, col=INK))


def shed(k=1):
    """The little new shed: roof, counter, goods; feet at y = 0, 96 wide."""
    s = p('M-42 0V-62M42 0V-62', 3) + tint('M-52-60L-38-82H38L52-60Z', .6, 1.8)
    s += tint('M-44-26H44V0H-44Z', .3, 1.7) + p('M-48-26H48', 3)
    return f'<g transform="scale({k})">{s}{quart(-28, -27, .9)}{quart(0, -27, .9)}{squash(28, -27, .9)}</g>'


# ---- motifs, 100 wide and 80 high ----

def m_shed():
    return p('M2 78H98', 1.6) + g(50, 78, .9, shed())


def m_glance():
    return p('M2 74H98', 1.8) + g(54, 74, .88, car(gold=True)) + p('M0 34H10M0 44H6M0 54H9', 2, col=GOLD)


def m_buyout():
    """A kind-looking hand lowering a net."""
    s = p('M2 78H98', 1.6) + p('M20 0H52C60 0 62 8 56 12L46 14', 2) + tint('M12 0H50C62 2 60 14 48 13H12Z', .6, 1.6)
    s += p('M44 14L14 60M44 14L86 60M14 60Q50 72 86 60', 2)
    s += p('M34 29Q48 34 58 29M25 44Q48 52 71 44M32 32L30 63M44 14L50 66M57 29L70 64', 1.1, col=GREY)
    return s + person(38, 78, .42, .8) + person(56, 78, .42, .8)


def m_window():
    s = tint('M26 6H74V66H26Z', .16, 0) + p('M26 6H74V66H26ZM20 66H80', 3) + p('M26 6L8 14V74L26 66M74 6L92 14V74L74 66M8 44L26 36M92 44L74 36', 1.8)
    return s + disc(50, 40, 8, 1.6, 'currentColor', .8) + p('M34 65C35 48 65 48 66 65Z', 1.6, 'currentColor', .8, extra=' class="uf"')


def m_grass():
    s = p('M2 70H98', 1.4) + p('M12 78C26 56 40 52 58 56', 4, col=GOLD, extra=' stroke-dasharray="5 4"') + p('M24 80C38 64 48 62 62 64', 4, col=GOLD, extra=' stroke-dasharray="5 4"')
    return s + f'<g transform="translate(62 62) rotate(-8)">{car(.68)}</g>' + ''.join(p(f'M{x} 70l-3-8M{x} 70l0-10M{x} 70l4-8', 1.5) for x in (8, 18, 92))


def m_way():
    s = p('M50 78V10', 4) + p('M18 14H74L88 24L74 34H18Z', 1.8, CREAM, 1, INK) + tint('M82 40H34L20 49L34 58H82Z', .45, 1.7)
    return s + t(48, 31, '?', 19, col=INK, extra=BOLD) + p('M30 78H70', 1.8)


def m_gas():
    s = tint('M26 26H70L78 34V76H26Z', .55, 1.9) + p('M34 26V14H60V26', 3) + p('M70 26L84 12L90 18L78 34', 2.2, CREAM, 1, INK)
    return s + p('M40 40H64V64H40Z', 1.4, CREAM, 1, INK) + t(52, 58, '0', 17, col=INK, extra=BOLD)


def m_mercy():
    """A gentle hand with a pair of scissors at a thread."""
    s = p('M50 0V28M50 48V80', 2.2, extra=DASH) + p('M44 36L84 14M44 40L84 62', 3.4) + p('M44 38L22 26M44 38L22 50', 2.6) + disc(48, 38, 2.4, 1, GOLD, 1, INK)
    return s + oval(14, 21, 9, 7, 2.6) + oval(14, 55, 9, 7, 2.6)


def m_coin():
    return coin(36, 48, 21) + coin(66, 32, 15) + coin(70, 62, 12)


def m_beast():
    """A wrapped gift with a wolf's shadow."""
    s = tint('M24 78V46L14 22L30 32H48L64 18L60 44L88 60L84 68L60 70V78Z', .75, 1.6) + disc(47, 42, 2.8, 0, CREAM, 1) + p('M62 66L66 71L70 66L74 71L78 66', 1.3, CREAM, 1, INK)
    return s + p('M8 56H40V78H8Z', 1.5, CREAM, 1, INK) + p('M24 56V78M8 65H40', 3, col=GOLD) + p('M24 56C14 44 12 54 24 56C36 54 34 44 24 56Z', 1.5, GOLD, 1, INK)


def m_self():
    """The poet meets himself in a mirror."""
    return p('M2 78H98', 1.6) + oval(70, 40, 22, 36, 2.6, 'currentColor', .12) + person(28, 78, 1.05, .8, arms='M6-34L20-38') + person(74, 70, .85, .35, arms='M-6-34L-18-38')


# ---- figures ----

def grid(items, label, steps, k=.94, dx=109, x0=14, h=236, size=12):
    s = ''
    for i, (fn, n) in enumerate(items):
        x, y = x0 + (i % 3) * dx, 10 + (i // 3) * 118
        c = g(x, y, k, fn()) + t(x + 50 * k, y + 80 * k + 18, f'{i + 1}. {n}' if steps else n, size, extra=BOLD)
        s += f'<g data-step="{i + 1}">{c}</g>' if steps else c
    return svg(340, h, label, s, 4)


def beats():
    return grid(((m_shed, 'the shed'), (m_glance, 'a glance'), (m_beast, 'good-doers'), (m_window, 'the window'), (m_grass, 'three stops'), (m_self, 'on himself')),
                'Six beats: a farm stall, a car speeding by, a gift with the shadow of a wolf, a figure waiting at an open window, a car turning on the grass, a man facing his own reflection', True)


def images():
    return grid(((m_shed, 'the stand'), (m_glance, 'polished traffic'), (m_coin, 'city money'), (m_beast, 'beasts of prey'), (m_window, 'open window'), (m_self, 'the poet')),
                'Six images: the farm stall, a shining car, coins, a gift with the shadow of a wolf, an open window with someone waiting, the poet before a mirror', False)


def tag(x, y, s):
    w = len(s) * 7.2 + 12
    return p(f'M{f(x - w / 2)} {f(y - 13)}h{f(w)}v18h-{f(w)}Z', 1.2, CREAM, 1, INK) + t(x, y + .5, s, 12.5, col=INK, extra=BOLD)


def answers():
    """One request in the middle, six answers round it; none is a sale."""
    items = ((m_glance, 'a glance'), (m_buyout, 'a buy-out'), (m_grass, 'torn grass'), (m_way, 'the way?'), (m_gas, 'any gas?'), (m_mercy, 'mercy'))
    cx, cy, s = 170, 196, ''
    for i in range(6):
        a = math.radians(i * 60 - 90)
        x, y = cx + 122 * math.cos(a), cy + 146 * math.sin(a)
        ux, uy = (cx - x), (cy - y)
        d = math.hypot(ux, uy)
        ux, uy = ux / d, uy / d
        x1, y1, x2, y2 = x + 44 * ux, y + 44 * uy, x + 66 * ux, y + 66 * uy
        if i == 0:
            y1, y2 = y + 60, y + 76
        if i == 3:
            y1, y2 = y - 44, y - 58
        s += p(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}', 2.2) + p(f'M{f(x2 - 7 * ux + 5 * uy)} {f(y2 - 7 * uy - 5 * ux)}L{f(x2)} {f(y2)}L{f(x2 - 7 * ux - 5 * uy)} {f(y2 - 7 * uy + 5 * ux)}', 2.2)
    s += g(cx, cy + 34, .92, shed()) + t(cx, cy + 53, 'one customer', 14, extra=HAND) + t(cx, cy + 69, 'please', 14, extra=HAND) + coin(cx, cy - 52, 9)
    for i, (fn, n) in enumerate(items):
        a = math.radians(i * 60 - 90)
        x, y = cx + 122 * math.cos(a), cy + 146 * math.sin(a)
        s += disc(x, y, 38, 2, BG, 1) + g(x - 28, y - 25, .56, fn()) + tag(x, y + 47, n)
    return svg(340, 392, 'A farm stall asks for one customer. Six answers come: a glance from a passing car, a buy-out, torn grass, a question about the way, a request for gas, and a deadly mercy', s, 10)


def stall():
    """The old house, the new shed and its signs."""
    s = p('M0 168H352', 2) + tint('M0 168H352V196H0Z', .5, 0) + p('M8 182H48M72 182H112M136 182H176M200 182H240M264 182H304', 3, col=GOLD)
    s += tint('M24 168V96H104V168Z', .16, 1.7) + tint('M14 98L64 58L114 98Z', .4, 1.7) + p('M80 66V48H92V76', 1.7) + p('M36 112H58V136H36ZM47 112V136M36 124H58', 1.5) + p('M74 168V126H94V168', 1.6)
    s += g(206, 168, 1.32, shed())
    s += sign(162, 50, 'WILD BERRIES', 15, -4) + p('M168 58V48M246 54V44', 0)
    s += sign(172, 154, 'SQUASH', 14, 2)
    s += p('M312 168V92', 3.4) + sign(281, 98, 'SCENE', 14, 5)
    return svg(352, 180, 'A little old house with a little new shed in front of it, at the edge of the road. The shed sells berries and squash. On its hand-painted signs every N and S is the wrong way round', s, 20)


def spoken():
    """What is said is cross; what is unsaid is trusting."""
    def bub(x, y, w, h, a, b):
        return p(f'M{x} {y}H{x + w}V{y + h}H{x + w * .94:g}L{x + w * 1.02:g} {y + h + 14}L{x + w * .8:g} {y + h}H{x}Z', 1.8, CREAM, 1, INK) + t(x + w / 2, y + 21, a, 13, col=INK, extra=BOLD) + t(x + w / 2, y + 38, b, 13, col=INK, extra=BOLD)
    s = t(82, 20, 'said aloud, crossly', 14, extra=HAND) + t(252, 20, 'left unsaid', 14, extra=HAND)
    s += bub(6, 32, 152, 48, 'Keep your money,', 'then. Drive on.') + bub(6, 104, 152, 48, 'We have no gas.', 'Can’t you see?')
    s += ''.join(disc(x, y, r, 0, GOLD, 1, GOLD) for x, y, r in ((200, 74, 22), (228, 62, 25), (268, 60, 28), (306, 76, 25), (302, 108, 26), (256, 116, 28), (214, 106, 25), (252, 86, 36)))
    s += t(253, 74, 'If you would stop,', 13, col=INK, extra=BOLD) + t(253, 92, 'we could live', 13, col=INK, extra=BOLD) + t(253, 110, 'a little more.', 13, col=INK, extra=BOLD)
    s += disc(228, 153, 6, 0, GOLD, 1) + disc(214, 166, 4, 0, GOLD, 1)
    s += person(172, 226, 1.15, .55) + person(200, 226, .95, .35) + p('M60 226H290', 1.8)
    return svg(340, 226, 'Two cross replies in hard-edged speech bubbles on the left; on the right a soft golden thought that is never spoken: if you would stop, we could live a little more. (Our words, not the poem’s.)', s, 4)


def gift():
    """The good-doer brings a present; his shadow is a wolf."""
    s = p('M0 168H240', 1.8)
    s += p('M118 168V120L88 58L126 84H160L196 50L190 104L232 132L226 146L186 150L190 168Z', 1.6, SLATE, 1, GREY) + disc(172, 104, 4.5, 0, GOLD, 1) + p('M190 147L196 156L202 146L208 154L214 145L220 152L225 146', 1.6, CREAM, 1, GREY)
    s += person(92, 168, 1.55, .5, arms='M7-34L22-26M7-30L22-22') + p('M76 78H108M82 78V64H102V78', 1.8, 'currentColor', .85)
    s += p('M112 112H146V140H112Z', 1.7, CREAM, 1, INK) + p('M129 112V140M112 126H146', 3.6, col=GOLD) + p('M129 112C116 98 112 110 129 112C146 110 142 98 129 112Z', 1.6, GOLD, 1, INK)
    s += person(28, 168, .95, .3) + person(50, 168, .8, .3)
    return svg(240, 142, 'A smiling helper in a hat offers a wrapped present towards the reader while two farmers wait behind; the shadow he throws on the wall is a wolf', s, 32)


def sleep():
    """Two days of twenty-four hours, six in the morning to six."""
    s, x0, k = '', 10, 320 / 24
    for r, (n, parts) in enumerate((('the ancient way', ((0, 15, 0), (15, 24, 1))), ('taught to sleep all day', ((0, 2, 0), (2, 13, 1), (13, 24, 2))))):
        y = 30 + r * 72
        s += t(x0, y - 8, n, 14, 'start', extra=HAND)
        for a, b, m in parts:
            X, W = x0 + a * k, (b - a) * k
            s += p(f'M{f(X)} {y}h{f(W)}v28h-{f(W)}Z', 1.6, (CREAM, SLATE, GOLD)[m], 1, INK if m != 1 else GREY)
            if W > 60:
                s += t(X + W / 2, y + 19, ('up and working', 'asleep', 'awake in the dark')[m], 13, col=CREAM if m == 1 else INK, extra=BOLD)
    for h, n in ((0, '6 am'), (6, 'noon'), (12, '6 pm'), (18, 'midnight'), (24, '6 am')):
        X = x0 + h * k
        s += p(f'M{f(X)} 134v6', 1.4) + t(X, 154, n, 12.5, 'start' if h == 0 else 'end' if h == 24 else 'middle')
    return svg(340, 154, 'Two bars of twenty-four hours. In the old way people work by day and sleep all night. Taught to sleep all day, they lie awake in the dark', s, 6)


def window():
    """From inside: someone waits; every car is leaving."""
    s = tint('M46 14H194V108H46Z', .1, 0) + p('M46 84H194', 1.6) + p('M46 84H194V108H46Z', 0, 'currentColor', .3)
    s += p('M54 97H76M88 97H110M122 97H144M156 97H178', 2.4, col=GOLD)
    s += g(84, 92, .5, car()) + g(148, 90, .44, car()) + p('M42 74H56M108 78H120', 1.6, col=GREY)
    s += p('M46 14H194V108H46ZM36 108H204', 4) + p('M46 14L14 26V124L46 108M194 14L226 26V124L194 108M14 74L46 62M226 74L194 62', 2.2)
    s += p('M74 162C76 120 104 128 112 112H128C136 128 164 120 166 162Z', 2, SLATE, 1, GREY) + disc(120, 98, 17, 2, SLATE, 1, GREY)
    return svg(240, 158, 'Seen from inside the house: a dark figure sits at a wide-open window and watches the cars, all of which drive on', s, 6)


def stops():
    s = ''
    for i, (fn, a, b) in enumerate(((m_grass, 'to turn round', 'ploughs up the grass'), (m_way, 'to ask the way', 'to where it was bound'), (m_gas, 'to buy gas', 'which they don’t sell'))):
        y = 8 + i * 88
        s += g(8, y, .92, fn()) + t(118, y + 26, f'Stop {i + 1}: {a}', 14, 'start', extra=BOLD) + t(118, y + 45, b, 13.5, 'start', extra=HAND) + t(118, y + 65, 'squash and berries sold: 0', 13, 'start')
        if i:
            s += p(f'M8 {y - 8}H332', .9, col=GREY)
    return svg(340, 262, 'Three cars stop: one to turn round on the grass, one to ask the way, one to buy gas. At each stop nothing is sold', s, 4)


def mercy():
    """The same offer, turned round."""
    s = ''
    for i, (x, a, b) in enumerate(((0, 'tonight', 'I to them'), (172, 'next day', 'you to me'))):
        s += p(f'M{x + 4} 122H{x + 164}', 1.8) + t(x + 84, 20, a, 14.5, extra=HAND) + t(x + 84, 146, b, 14, extra=BOLD)
        if i == 0:
            s += person(x + 34, 122, 1.25, .85, arms='M7-34L26-36') + person(x + 124, 122, 1.0, .3) + person(x + 146, 122, .85, .3)
            s += p('M66 72H98M90 66L98 72L90 78', 3, col=GOLD)
        else:
            s += person(x + 34, 122, 1.25, .85) + person(x + 134, 122, 1.25, .12, arms='M-7-34L-26-36')
            s += p(f'M{x + 102} 72H{x + 62}M{x + 70} 66L{x + 62} 72L{x + 70} 78', 3, col=GOLD)
    return svg(340, 148, 'Two scenes. Tonight the poet reaches out to end the farmers’ pain. Next day the reader reaches out to end the poet’s', s, 4)


def threads():
    ends = 'shed sped pled bread supports faint ahead sorts paint wrong quarts warts scene mean along complaint unsaid stand hand expand promise us kin in store anymore prey benefits wits day way bear vain there prayer car pass are grass around bound gas see gain found complain be pain sane me pain'.split()
    code = 'aaaabcabcdbbeedcafffgghhiijkkjjlmllnonoppoqmpmqmmqm'
    assert len(ends) == len(code) == 51
    h, s = 8.4, ''
    y = lambda i: 16 + i * h
    blocks = ((0, 21, 'the stand,', 'the traffic'), (22, 30, 'the', 'good-doers'), (31, 40, 'the', 'window'), (41, 42, 'gas', ''), (43, 50, 'country', 'and poet'))
    last = {}
    for i, c in enumerate(code):
        gold = i in (32, 43)
        s += p(f'M96 {f(y(i))}h{f(66 if not gold else 74)}', 3.6 if not gold else 5, col=GOLD if gold else GREY)
        if c in last:
            a, b, hot = last[c], i, last[c] == 32
            r = 10 + (b - a) * 9
            s += p(f'M176 {f(y(a))}Q{f(176 + r)} {f((y(a) + y(b)) / 2)} 176 {f(y(b))}', 4.5 if hot else 1.5, col=GOLD if hot else 'currentColor')
        last[c] = i
    for a, b, n, m in blocks:
        s += p(f'M88 {f(y(a) - 2)}h-5V{f(y(b) + 2)}h5', 1.4)
        c = (y(a) + y(b)) / 2
        s += t(76, c + (4 if not m else -3), n, 12.5, 'end', extra=BOLD) + (t(76, c + 12, m, 12.5, 'end', extra=BOLD) if m else '')
    s += t(246, y(32) + 1, 'vain', 15, 'start', extra=BOLD) + t(246, y(35), 'waits eleven', 13, 'start', extra=HAND) + t(246, y(37), 'lines for', 13, 'start', extra=HAND) + t(246, y(39) + 3, 'gain', 15, 'start', extra=BOLD)
    return svg(340, 440, 'The fifty-one lines as bars, joined on the right by arcs wherever two lines rhyme. Every line has a partner; the longest arc of all joins vain to gain, eleven lines later', s, 6)


def rupee():
    s = t(8, 18, 'a customer pays ₹100', 14, 'start', extra=HAND) + t(332, 18, 'the grower gets', 14, 'end', extra=HAND)
    for i, (n, v) in enumerate((('at the farmer’s own stand', 100), ('tomato, through the market', 33), ('onion, through the market', 36), ('potato, through the market', 37))):
        y = 44 + i * 46
        s += t(8, y - 5, n, 13, 'start', extra=BOLD) + p(f'M8 {y}h264v18h-264Z', 1.3, 'currentColor', .1) + p(f'M8 {y}h{f(v * 2.64)}v18h-{f(v * 2.64)}Z', 1.4, GOLD, 1, INK) + t(332, y + 14, f'₹{v}', 14, 'end', extra=BOLD)
    return svg(340, 204, 'Of every hundred rupees a customer pays, the grower keeps all at his own stand before costs, but about 33 for tomatoes, 36 for onions and 37 for potatoes through the market chain', s, 2)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (answers, beats, images, stall, spoken, gift, sleep, window, stops, mercy, threads, rupee):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
