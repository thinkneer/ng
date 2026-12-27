"""Drawings for Class 12 English Core, My Mother at Sixty-six (CLAUDE.md §4c).
python3 scripts/art/mother-sixty-six.py <out folder> writes turns, beats, images, sleep, window, airport, within, mask, thread, lives and said .svg.
Shared helpers come from last-lesson.py, lost-spring.py, indigo.py, pancakes.py and going-places.py."""
import importlib, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
gp = importlib.import_module('going-places')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND, BG, oval, girl, CREAM = ig.BOLD, ig.HAND, pc.BG, pc.oval, gp.girl, gp.CREAM
GREY = '#8b877d'

# Where the commas and the three buts fall, counted in words from the start of the poem's one sentence (110 words).
WORDS, COMMAS, BUTS = 110, (10, 14, 16, 17, 19, 45, 52, 60, 66, 71, 76, 77, 89, 92, 97, 100, 101), (40, 61, 93)


def oldface(k=1, tilt=12):
    """The mother's face asleep, about 60 wide and 74 high, centred on (0, 0)."""
    s = p('M-24-6C-30-40 30-40 24-6L20 6H-20Z', 1.6, GREY, .55)
    s += p('M-19-10C-21 14-12 30 0 30S21 14 19-10C14-26-14-26-19-10Z', 1.8, CREAM, 1, INK)
    s += p('M-20-6C-16-26-4-24 0-30C4-24 16-26 20-6C26-40-26-40-20-6Z', 1.4, '#c9c5ba', 1, INK)
    s += p('M-13-2q4 4 9 0M4-2q5 4 9 0', 1.8, col=INK) + p('M-14-8q5-4 10-1M4-9q5-3 10 1', 1, col=INK) + p('M0-3L-3 8H2', 1.3, col=INK)
    s += oval(0, 18, 5, 6.5, 1.4, INK, 1, INK) + p('M-12 8q-3 6-1 11M12 8q3 6 1 11M-6-17h12', 1, col=GREY)
    return f'<g transform="rotate({tilt}) scale({k})">{s}</g>'


def tree(x, y, k=1, lean=12):
    s = p('M0 0L2-24', 3.4) + p('M2-22C-18-20-18-44-4-46C0-60 22-56 20-42C30-34 20-20 2-22Z', 1.6, 'currentColor', .5, extra=' class="uf"')
    return f'<g transform="translate({f(x)} {f(y)}) skewX({-lean}) scale({k})">{s}</g>'


def child(x, y, k=1, flip=1, col='currentColor'):
    s = disc(0, -31, 5.5, 0, col, 1, col) + p('M0-25V-13M0-13L-9-2M0-13L7-7L12-1M0-22L-10-28M0-22L10-29', 3.2, col=col)
    return f'<g transform="translate({f(x)} {f(y)}) scale({k * flip} {k})">{s}</g>'


# ---- motifs, 100 wide and 80 high ----

def m_sleep():
    s = tint('M14 80V24Q14 4 34 4H66Q86 4 86 24V80Z', .35, 1.8) + tint('M8 80C10 64 28 62 38 60H62C72 62 90 64 92 80Z', .7, 1.6) + p('M30 80C40 66 54 62 68 62', 3, col=GOLD)
    return s + f'<g transform="translate(50 38)">{oldface(1.02)}</g>'


def m_window():
    s = p('M8 74V24Q8 6 26 6H92V74Z', 2.6, BG, 1) + p('M10 66H92', 1.4) + tree(18, 66, .66) + tree(41, 66, .8) + tree(65, 66, .66)
    return s + p('M14 72H34M42 72H60M68 72H86M12 30H22M36 16H50M66 22H86', 1.6, col=GOLD)


def m_door():
    s = tint('M4 80V34L30 12L56 34V80Z', .3, 1.8) + p('M20 80V46H40V80Z', 1.5, SLATE, 1)
    return s + child(44, 80, .8) + child(66, 80, .92, col=GOLD) + child(89, 80, .74)


def m_moon():
    s = p('M6 4H94V78H6Z', 1.6, SLATE, 1) + disc(62, 30, 17, 0, CREAM, .16, CREAM) + disc(62, 30, 13, 0, CREAM, .75, CREAM)
    s += p('M34 28H60M48 36H88M40 22H54', 2.4, col=SLATE) + p('M34 28H60M48 36H88', 1, col=GREY)
    return s + f'<g transform="translate(28 74) scale(.5)">{wan()}</g>' + p('M10 74H90', 1.4, col=GREY)


def wan():
    """The mother standing, pale; feet at (0, 0), about 100 high."""
    s = p('M-13-72C-18-50-18-22-20 0H20C18-24 18-50 13-72Q0-78-13-72Z', 1.7, CREAM, .8, CREAM) + p('M-12-70C-2-52 10-40 19-30M-20-5Q0 0 20-5', 3, col=GREY)
    return s + disc(0, -86, 10, 1.4, CREAM, 1, CREAM) + p('M-10-86C-10-102 10-102 10-86Q0-96-10-86Z', 1, GREY, 1, GREY)


def m_ache():
    s = tint('M50 78C6 50 4 14 28 8C42 6 50 18 50 24C50 18 58 6 72 8C96 14 94 50 50 78Z', .3, 2)
    return s + g(50, 66, .78, girl(0, 0, 1, 1, GOLD).replace(DASH, '').replace('fill-opacity="0.25"', 'fill-opacity="1"'))


def m_smile():
    s = disc(50, 34, 28, 2, CREAM, 1) + p('M22 36C14-6 86-6 78 36Q66 14 50 14T22 36Z', 1.6, SLATE, 1, GREY)
    s += p('M34 32q5 3 10-1M56 31q5 4 10 1M33 26l9-3M58 23l9 3', 1.9, col=INK) + p('M37 43Q50 56 63 43', 3.6, col=GOLD)
    return s + p('M32 68Q50 78 68 68', 2.8, col=GOLD) + p('M40 75Q50 81 60 75', 2.2, col=GOLD)


def m_car():
    s = p('M0 74H100', 1.8) + tint('M6 62V48Q8 42 20 40L32 22Q34 18 40 18H66Q72 18 76 24L84 40Q96 42 96 50V62Z', .55, 1.9)
    s += p('M28 40L38 25H50V40ZM56 40V25H66L75 40Z', 1.4, CREAM, 1) + disc(26, 63, 9.5, 2, SLATE, 1) + disc(76, 63, 9.5, 2, SLATE, 1) + disc(26, 63, 3, 0, CREAM, 1) + disc(76, 63, 3, 0, CREAM, 1)
    return s + disc(44, 35, 4, 0, GREY, 1) + disc(63, 34, 4, 0, INK, 1) + p('M4 30H18M0 38H10', 2, col=GOLD)


# ---- figures ----

def but(x, y):
    return p(f'M{x - 21} {y - 12}H{x + 21}V{y + 12}H{x - 21}Z', 1.6, GOLD, 1, INK) + t(x, y + 5, 'but', 15, col=INK, extra=BOLD)


def turns():
    s = t(70, 16, 'eyes on her mother', 13, extra=HAND) + t(262, 16, 'eyes elsewhere', 13, extra=HAND) + p('M170 6V346', 1, col=GREY, extra=DASH)
    s += p('M126 66C170 66 160 146 210 146M210 158C160 158 180 226 126 226M126 240C170 240 160 314 210 314', 4, col=GOLD)
    for x, y, fn, a in ((20, 26, m_sleep, 'pain'), (212, 104, m_window, 'escape'), (20, 186, m_moon, 'the old ache'), (212, 264, m_smile, 'a brave smile')):
        s += g(x, y, 1, fn()) + t(x + 50, y + 97, a, 13.5, extra=BOLD)
    return svg(332, 372, 'Two columns joined by a golden path. Left, her mother asleep; but; right, the window; but; left, her mother pale as a moon; but; right, a smile', s + but(168, 106) + but(168, 192) + but(168, 277))


def beats():
    items = (('the drive', m_car), ('the face', m_sleep), ('the window', m_window), ('the moon', m_moon), ('the ache', m_ache), ('the smile', m_smile))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'The poem in six beats: a car, a sleeping face, trees at a window, a pale moon, an old ache, a smile', s)


def images():
    cells = ((14, 18, m_sleep, 'ashen face'), (122, 18, m_moon, 'late winter’s moon'), (232, 18, m_window, 'sprinting trees'), (64, 142, m_door, 'merry children'), (180, 142, m_smile, 'the smile'))
    s = ''.join(g(x, y, .94, fn()) + t(x + 47, y + 96, n, 12.5, extra=BOLD) for x, y, fn, n in cells)
    return svg(340, 236, 'Five images: a sleeping ashen face, a late winter’s moon, trees at a car window, children at a door, a smile', s, 10)


def sleep():
    s = p('M4 12H236V150H4Z', 1.8, 'currentColor', .1) + p('M16 104V46Q16 24 40 24H96V104Z', 2.2, BG, 1) + p('M16 92H96', 1.3) + tree(29, 92, .76) + tree(58, 92, .94)
    s += tint('M112 150V44Q112 18 138 18H190Q216 18 216 44V150Z', .4, 2) + p('M124 44Q124 30 138 30H190Q204 30 204 44', 1.2)
    s += tint('M98 150C102 122 130 118 146 114H182C198 118 226 122 230 150Z', .75, 2) + p('M136 150C146 128 166 118 192 117', 4.5, col=GOLD) + g(164, 74, 1.5, oldface())
    return svg(240, 142, 'The mother asleep in the car seat, grey-haired, her mouth fallen open; young trees at the window beside her', s, 10)


def window():
    s = p('M4 152V44Q4 10 44 10H236V152Z', 4, BG, 1) + p('M4 124H236', 1.6) + tint('M150 124V66L186 38L222 66V124Z', .3, 1.9) + p('M174 124V84H198V124Z', 1.5, SLATE, 1)
    s += tree(34, 124, 1.15, 16) + tree(76, 124, 1.35, 16) + tree(118, 124, 1.1, 16) + p('M10 46H26M46 28H66M92 40H116M12 138H50M64 138H98M112 138H140', 2.2, col=GOLD)
    s += child(172, 144, .95, -1) + child(197, 146, 1.05, col=GOLD) + child(222, 142, .8)
    return svg(240, 150, 'Through the car window: young trees leaning like runners, and children running out of the door of a house', s, 5)


def airport():
    s = p('M4 8H236V154H4Z', 1.8, SLATE, 1) + disc(176, 42, 27, 0, CREAM, .14, CREAM) + disc(176, 42, 20, 0, CREAM, .75, CREAM) + p('M132 38H174M160 48H214M146 30H162', 3.4, col=SLATE) + p('M132 38H174M160 48H214', 1.2, col=GREY)
    s += p('M4 144H236', 1.6, col=GREY) + g(192, 144, .72, wan()) + p('M96 144V112M152 144V112M96 118Q124 132 152 118', 3, col=GREY)
    s += g(48, 144, 1, p('M-13-72C-18-50-18-22-18 0H18C18-24 18-50 13-72Q0-78-13-72Z', 1.6, GOLD, 1, INK) + disc(0, -86, 10, 1.2, CREAM, 1, INK) + p('M-10-84C-13-103 13-103 10-86Q2-95-10-84Z', 1.2, INK, 1, GREY) + disc(-11, -84, 5, 1.2, INK, 1, GREY)) + p('M70 144V118H92V144ZM76 118V110H86V118', 1.8, GREY, .5, CREAM)
    s += p('M70 98H164M76 93L70 98L76 103M158 93L164 98L158 103', 1.4, col=CREAM) + t(118, 88, 'a few yards', 13, col=CREAM, extra=HAND)
    return svg(240, 150, 'At the airport the daughter with her bag looks across a rope at her small pale mother; above the mother hangs a dim moon in mist', s, 6)


def within():
    s = tint('M120 156H58C62 120 62 92 84 76Q102 68 120 68T156 76C178 92 178 120 182 156Z', .55, 2.2)
    s += p('M110 58H130V78Q120 86 110 78Z', 1.8, CREAM, 1) + disc(120, 40, 24, 2, CREAM, 1) + p('M97 46C84 2 156 2 143 46Q136 24 120 24T97 46Z', 1.8, SLATE, 1, GREY) + p('M107 42q5 3 9-1M124 41q5 4 9 1', 1.8, col=INK) + p('M110 52Q120 57 130 52', 1.8, col=INK)
    s += p('M120 146C86 124 86 98 104 95C114 94 120 102 120 107C120 102 126 94 136 95C154 98 154 124 120 146Z', 1.8, SLATE, 1, INK)
    s += g(120, 137, .58, girl(0, 0, 1, 1, GOLD).replace(DASH, '').replace('fill-opacity="0.25"', 'fill-opacity="1"'))
    s += t(212, 84, 'then', 14, extra=HAND) + p('M200 90Q176 112 150 116', 1.4, extra=DASH) + t(30, 34, 'now', 14, extra=HAND) + p('M44 32L90 38', 1.4, extra=DASH)
    return svg(240, 152, 'A grown woman; inside her heart stands a small golden girl. Labels: now, then', s, 6)


def mask():
    s = p('M6 154H234', 1.8) + disc(92, 74, 42, 2.2, 'currentColor', .3) + p('M52 72C40 6 144 6 132 72Q120 38 92 38T52 72Z', 1.8, SLATE, 1, GREY)
    s += p('M66 74q7-5 14 0', 2.2) + p('M66 84q-4 8 0 11q5-3 0-11Z', 1.2, BG, 1) + p('M66 104Q74 96 86 98', 2.6)
    s += p('M106 38C140 32 172 42 172 74C172 104 150 122 128 118C108 112 100 60 106 38Z', 2.2, GOLD, 1, INK) + p('M118 68q7-6 14 0M144 68q7-6 13 0', 2.4, col=INK) + p('M118 88Q138 108 160 88', 3.4, col=INK) + p('M138 119V152', 5, col=GOLD)
    s += t(208, 60, 'shown', 14, extra=HAND) + t(30, 124, 'hidden', 14, extra=HAND) + p('M42 112L62 102M190 66L174 72', 1.4)
    return svg(240, 146, 'A sad face half hidden behind a smiling golden mask. Labels: shown, hidden', s, 14)


def thread():
    per, x0, w, dy = 28, 26, 292, 44
    def at(n):
        r, c = divmod(n, per)
        return (x0 + c / per * w if r % 2 == 0 else x0 + w - c / per * w), 36 + r * dy
    d = f'M{x0} 36'
    for r in range(4):
        n = min(per, WORDS - r * per)
        xe = x0 + n / per * w if r % 2 == 0 else x0 + w - n / per * w
        d += f'H{f(xe)}'
        if r < 3:
            d += f'a{dy / 2} {dy / 2} 0 0 {1 if r % 2 == 0 else 0} 0 {dy}'
    s = p(d, 2.6)
    for n in COMMAS:
        x, y = at(n)
        s += disc(x, y, 4.4, 1.6, BG, 1)
    for n in BUTS:
        x, y = at(n)
        s += disc(x, y, 8.5, 1.8, GOLD, 1, INK) + t(x, y - 13, 'but', 13.5, extra=BOLD)
    x, y = at(WORDS)
    s += ''.join(disc(x - 7 - 7.4 * i, y, 2.2, 0, 'currentColor', 1) for i in range(6))
    s += t(x0, 22, 'Driving', 13, 'start', extra=HAND) + t(x + 4, y + 21, 'smile', 13, extra=HAND)
    s += disc(30, 206, 4.4, 1.6, BG, 1) + t(41, 211, '17 commas', 13, 'start') + disc(138, 206, 7, 1.6, GOLD, 1, INK) + t(151, 211, '3 buts', 13, 'start') + t(232, 211, '0 full stops', 13, 'start')
    return svg(344, 216, 'One winding thread of 110 words with 17 knots for commas and 3 golden knots for but, ending in six dots', s, 4)


def lives():
    def x(y):
        return 14 + (y - 1905) * 2.9
    s = p(f'M{f(x(1905))} 132H{f(x(2013))}', 1.4) + ''.join(p(f'M{f(x(y))} 128V136', 1.4) + t(x(y), 151, str(y), 12) for y in (1910, 1935, 1960, 1985, 2010))
    for y, a, b, n, op in ((44, 1909.55, 2004.75, 'Balamani Amma', .4), (92, 1934.25, 2009.4, 'Kamala Das', .75)):
        s += p(f'M{f(x(a))} {y}H{f(x(b))}V{y + 20}H{f(x(a))}Z', 0, 'currentColor', op, extra=' class="uf"') + p(f'M{f(x(a))} {y}H{f(x(b))}V{y + 20}H{f(x(a))}Z', 1.6) + t(x(a), y - 6, n, 13, 'start', extra=BOLD)
    a, b = x(1975.55), x(2004.75)
    s += p(f'M{f(a)} 44H{f(b)}V64H{f(a)}Z', 1.6, GOLD, 1, INK) + p(f'M{f(a)} 26V122', 1.8, extra=DASH) + t(a, 21, '66', 14, extra=BOLD) + t((a + b) / 2, 59, '29 years', 13, col=INK, extra=BOLD)
    return svg(340, 158, 'Two life lines. Balamani Amma, 1909 to 2004, with her 66th birthday marked in 1975 and 29 golden years after it; Kamala Das, 1934 to 2009', s, 2)


def said():
    s = p('M20 28C30 6 66 10 74 18C92 0 138 4 146 18C176 6 206 26 194 48C214 70 188 96 164 88C150 106 112 106 100 92C80 106 44 102 40 84C10 86 2 52 20 28Z', 2, 'currentColor', .16, extra=' class="uf"')
    s += t(106, 42, 'You are old.', 15, extra=HAND) + t(106, 62, 'I am afraid.', 15, extra=HAND) + t(106, 82, 'Do not go.', 15, extra=HAND) + disc(196, 106, 6, 1.6, 'currentColor', .16) + disc(210, 122, 4, 1.6, 'currentColor', .16)
    s += p('M20 122H168Q176 122 176 130V148Q176 156 168 156H20Q12 156 12 148V130Q12 122 20 122Z', 1.8, GOLD, 1, INK) + p('M175 134L196 142L175 146Z', 1.6, GOLD, 1, INK) + p('M174 135V145', 3, col=GOLD) + t(94, 144, 'see you soon, Amma', 14, col=INK, extra=BOLD)
    s += disc(222, 144, 11, 1.8, 'currentColor', .5) + p('M204 172C206 156 238 156 240 172Z', 1.8, 'currentColor', .5)
    return svg(246, 170, 'A large grey thought cloud: You are old. I am afraid. Do not go. A small golden speech bubble: see you soon, Amma', s, 4)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (turns, beats, images, sleep, window, airport, within, mask, thread, lives, said):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
