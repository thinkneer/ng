"""Drawings for Class 12 English Core, The Tiger King (CLAUDE.md §4c).
python3 scripts/art/tiger-king.py <out folder> writes truths, people, beats, tally, car, toy, annas and count .svg.
The tiger and the hand come from aunt-jennifer.py; other shared helpers from last-lesson.py, lost-spring.py and indigo.py."""
import importlib, os, sys
from ink import f

aj = importlib.import_module('aunt-jennifer')
ll = importlib.import_module('last-lesson')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = aj.GOLD, aj.SLATE, aj.svg, aj.p, aj.tint, aj.t, aj.g, aj.disc, aj.DASH, aj.INK
BOLD, HAND, BG, CREAM, GREY, tiger, hand, coin = aj.BOLD, aj.HAND, aj.BG, aj.CREAM, aj.GREY, aj.tiger, aj.hand, aj.coin
WOOD = '#b98a52'


def crown(x, y, k=1):
    """Base centre at (x, y), 44 wide."""
    return g(x, y, k, p('M-20 0L-24-26L-11-14L0-32L11-14L24-26L20 0Z', 1.8, GOLD, 1, INK) + p('M-20 0H20V-6H-20Z', 1.4, SLATE, 1, INK) + ''.join(disc(a, b, 2.6, 1.2, CREAM, 1, INK) for a, b in ((-24, -27), (0, -33), (24, -27))))


def gun(x, y, a, k=1):
    """A long gun, muzzle to the right."""
    s = p('M-46 6L-44-4L-22-5L-14-3H48V1H-10L-18 4L-40 12Z', 1.4, SLATE, 1, GREY) + p('M-14 2Q-8 9-3 2', 1.6)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


def faint(k=1):
    """The tiger flat on its back, feet up; the ground is y = 0."""
    return f'<g transform="scale({k:g}) translate(0 -64) rotate(180) translate(0 0)">{tiger()}</g>'


def wooden(k=1, splinters=True):
    """A rough toy tiger on wheels, about 116 wide; the ground is y = 0."""
    s = p('M-52-64L-66-88L-60-90L-44-68Z', 1.6, WOOD, 1, INK)
    s += p('M-52-70L26-72L28-34H-50Z', 2, WOOD, 1, INK) + p('M18-94L58-96L62-60L20-58Z', 2, WOOD, 1, INK) + p('M22-94L24-104L34-95ZM44-95L54-105L56-96Z', 1.6, WOOD, 1, INK)
    s += p('M-46-34H-32V-14H-46ZM10-34H24V-14H10Z', 1.8, WOOD, 1, INK) + p('M-60-14H40V-8H-60Z', 1.6, SLATE, 1, GREY)
    s += disc(-42, -6, 7, 2, CREAM, 1, INK) + disc(22, -6, 7, 2, CREAM, 1, INK) + disc(-42, -6, 1.6, 0, INK, 1) + disc(22, -6, 1.6, 0, INK, 1)
    s += p('M-38-70L-34-50M-22-70L-20-46M-6-71L-6-48M10-71L8-50M28-94L30-84M42-95V-85', 4, col=INK) + disc(48, -80, 2.6, 0, INK, 1) + p('M46-66H60M56-72h5', 2, col=INK)
    if splinters:
        s += p('M-46-70l-3-8M-30-70l3-9M-14-71l-2-9M2-71l4-9M-50-52l-9-3M-49-42l-8 2M28-50l9-3M28-42l8 3', 1.6, col=INK)
    return f'<g transform="scale({k:g})">{s}</g>'


def ring(x, y, k=1):
    s = p('M0-10C-9-10-14-3-14 4S-8 18 0 18S14 11 14 4S9-10 0-10ZM0-5C6-5 9 0 9 4S5 13 0 13S-9 8-9 4S-6-5 0-5Z', 1.3, GOLD, 1, INK, ' fill-rule="evenodd"')
    return g(x, y, k, s + p('M-9-20L-5-25H5L9-20L0-9Z', 1.4, CREAM, 1, INK) + p('M-9-20H9M-3-20L0-9L3-20', .9, col=INK))


# ---- motifs, 100 wide and 80 high ----

def m_king():
    return crown(50, 44, 1.2) + gun(50, 64, -4, 1)


def m_book():
    """The astrologer's book: a bull and a tiger, enemies."""
    s = p('M50 20Q28 8 4 16V72Q28 64 50 76Q72 64 96 72V16Q72 8 50 20Z', 2, CREAM, 1, INK) + p('M50 20V76', 1.6, col=INK)
    s += p('M14 32Q14 22 20 20Q18 30 26 31Q34 30 32 20Q38 22 38 32Q38 40 32 42L31 54Q26 60 21 54L20 42Q14 40 14 32Z', 1.4, SLATE, 1, INK)
    s += p('M22 50h2M28 50h2', 1.4, col=CREAM)
    return s + f'<g transform="translate(76 40)">{face(.62)}</g>'


def face(k=1):
    """A tiger's face, about 44 wide, centre at (0, 0)."""
    s = disc(-15, -15, 7, 1.8, GOLD, 1, INK) + disc(15, -15, 7, 1.8, GOLD, 1, INK)
    s += p('M0-20C16-20 23-8 21 4C19 16 10 22 0 22S-19 16-21 4C-23-8-16-20 0-20Z', 2, GOLD, 1, INK) + p('M-9 8Q0 2 9 8Q9 19 0 19T-9 8Z', 0, CREAM, 1)
    s += p('M0-20V-9M-6-19L-4-11M6-19L4-11M-21-2L-13 0M-20 6L-13 5M21-2L13 0M20 6L13 5', 2.4, col=INK) + disc(-8, -3, 2.2, 0, INK, 1) + disc(8, -3, 2.2, 0, INK, 1)
    return f'<g transform="scale({k:g})">{s}{p("M-4 6H4L0 10ZM0 10V13M0 13Q-4 17-7 14M0 13Q4 17 7 14", 1.6, INK, 1, INK)}</g>'


def m_turban():
    """The dewan's turban, and drops of sweat."""
    s = p('M14 56C4 34 22 8 52 10C80 10 96 34 86 56Q50 42 14 56Z', 2, CREAM, 1, INK) + p('M18 48C30 24 56 14 80 26M16 54C36 34 62 28 88 42M26 26C44 30 70 40 84 56', 1.8, col=INK)
    s += p('M44 30Q50 18 58 30Q56 40 50 40T44 30Z', 1.4, GOLD, 1, INK)
    return s + ''.join(p(f'M{x} {y}q-5 8 0 11q5-3 0-11Z', 1.3, 'currentColor', .6, extra=' class="uf"') for x, y in ((26, 62), (50, 58), (74, 62)))


def m_camera():
    """The officer wants a photograph."""
    s = p('M50 46L26 78M50 46V78M50 46L74 78', 3) + p('M22 14H70V48H22Z', 2, SLATE, 1, GREY) + p('M70 20L88 14V48L70 42Z', 1.8, 'currentColor', .5, extra=' class="uf"') + p('M34 14V8H52V14', 2)
    return s + disc(42, 31, 11, 2, GOLD, 1, INK) + disc(42, 31, 5.5, 1.6, SLATE, 1, INK) + p('M39 28l3-2', 1.6, col=CREAM)


def m_tag():
    """The shopkeeper's price."""
    s = p('M6 40L30 14H94V66H30Z', 2, CREAM, 1, INK) + disc(26, 40, 5, 1.8, BG, 1, INK) + p('M22 38C8 30 14 12 2 8', 2, col=GOLD)
    return s + t(62, 36, 'Rs 300', 15, col=INK, extra=BOLD) + t(62, 56, '2¼ annas', 12.5, col=INK, extra=HAND) + p('M36 52H88', 1.6, col=INK)


def m_toy():
    return p('M2 78H98', 1.6) + g(52, 78, .72, wooden())


def m_cradle():
    """The baby who growls."""
    s = p('M10 44H90Q88 68 68 70H32Q12 68 10 44Z', 2, 'currentColor', .5, extra=' class="uf"') + p('M20 76Q50 86 80 76M30 70L26 78M70 70L74 78', 2.6)
    s += disc(34, 36, 13, 1.8, CREAM, 1, INK) + p('M29 34h2M37 34h2', 2, col=INK) + p('M30 41Q34 46 38 41Z', 1.2, INK, 1, INK) + p('M48 44Q66 32 88 44Z', 1.6, CREAM, 1, INK)
    return s + p('M50 4H96V26H64L52 34L56 26H50Z', 1.6, GOLD, 1, INK) + t(73, 20, 'grrr!', 13.5, col=INK, extra=HAND)


def m_ban():
    """One hunter only: the crown sits on the tiger."""
    return p('M2 78H98', 1.6) + g(46, 78, .72, tiger()) + crown(46, 38, .7)


def m_rings():
    return ''.join(ring(x, y, k) for x, y, k in ((20, 30, .9), (80, 30, .9), (50, 34, 1.15), (32, 64, .72), (68, 64, .72)))


def m_garland():
    """A wedding garland round a tiger."""
    import math
    s = ''.join(disc(50 + 44 * math.sin(a), 40 - 36 * math.cos(a), 5.4, 1.1, 'currentColor' if i % 2 else CREAM, .7 if i % 2 else 1) for i, a in ((i, i * math.pi / 13) for i in range(26)))
    return s.replace('fill="currentColor" fill-opacity="0.7"', 'class="uf" fill="currentColor" fill-opacity="0.7"') + f'<g transform="translate(50 41)">{face(.92)}</g>'


def m_faint():
    s = p('M2 78H98', 1.6) + g(50, 78, .7, faint())
    return s + p('M4 12H60', 2.4, col='currentColor', extra=DASH) + p('M62 8H72Q80 12 72 16H62Z', 1.4, SLATE, 1, GREY)


def m_bars():
    """The People's Park tiger."""
    s = p('M6 12H94V74H6Z', 0, 'currentColor', .14, extra=' class="uf"') + g(48, 70, .62, tiger())
    return s + p('M4 8H96M4 76H96', 4) + ''.join(p(f'M{x} 8V76', 2.6) for x in (8, 25, 42, 59, 76, 92))


# ---- figures ----

def grid(items, label, steps, k=.94):
    s = ''
    for i, (fn, n) in enumerate(items):
        x, y = 14 + (i % 3) * 109, 8 + (i // 3) * 114
        c = g(x, y, k, fn()) + t(x + 47, y + 94, f'{i + 1}. {n}' if steps else n, 12.5, extra=BOLD)
        s += f'<g data-step="{i + 1}">{c}</g>' if steps else c
    return svg(340, 226, label, s, 4)


def people():
    return grid(((m_king, 'the king'), (m_book, 'astrologer'), (m_turban, 'the dewan'), (m_camera, 'the officer'), (m_tag, 'shopkeeper'), (m_toy, 'the prince')),
                'Six people by their things: a crown and a gun, a book with a bull and a tiger, a turban with drops of sweat, a camera, a price tag with 2¼ annas crossed out for 300 rupees, a wooden tiger on wheels', False)


def beats():
    return grid(((m_cradle, 'the baby'), (m_ban, 'his alone'), (m_rings, 'fifty rings'), (m_garland, 'marriage'), (m_faint, 'he misses'), (m_toy, 'the toy')),
                'Six beats: a growling baby in a cradle, a tiger under a crown, diamond rings, a wedding garland round a tiger, a tiger flat on its back with a bullet passing over it, a wooden tiger on wheels', True)


def truths():
    s = t(56, 18, 'he believes', 12.5, extra=HAND) + t(166, 18, 'hidden by', 12.5, extra=HAND) + t(278, 18, 'the truth', 12.5, extra=HAND)
    rows = ((('It is a', 'wild tiger'), 'the dewan', m_bars, 'from the zoo'), (('I shot the', 'hundredth'), 'the hunters', m_faint, 'he missed'), (('The toy', 'is rare'), 'shopkeeper', m_toy, 'cheap, rough'))
    for i, (a, who, fn, b) in enumerate(rows):
        y = 26 + i * 82
        s += p(f'M4 {y + 12}H98L108 {y + 33}L98 {y + 54}H4Z', 1.6, CREAM, 1, INK) + t(50, y + 29, a[0], 12.5, col=INK) + t(50, y + 46, a[1], 12.5, col=INK, extra=BOLD)
        s += p(f'M120 {y}H212V{y + 72}H120Z', 1.4, SLATE, 1, GREY) + p(f'M132 {y + 1}V{y + 71}M150 {y + 1}V{y + 71}M166 {y + 1}V{y + 71}M182 {y + 1}V{y + 71}M200 {y + 1}V{y + 71}', 1.2, col='#4d4a43')
        s += p(f'M116 {y}H216', 4, col=GOLD) + p(f'M122 {y + 25}H210V{y + 47}H122Z', 0, SLATE, 1) + t(166, y + 41, who, 13, col=CREAM, extra=BOLD)
        s += g(246, y - 2, .66, fn()) + t(278, y + 68, b, 12.5, extra=BOLD)
    return svg(340, 268, 'Three curtains between the king and the truth. The dewan hides that the tiger is from the zoo; the hunters hide that he missed; the shopkeeper hides that the toy is cheap and rough', s)


def tally():
    s = ''
    for n in range(100):
        x, y = 6 + (n % 10) * 17, 8 + (n // 10) * 17
        d = f'M{x} {y}h14v14h-14Z'
        s += p(d, 1, 'currentColor', .85, extra=' class="uf"') if n < 70 else p(d, 1.2, 'currentColor', .3, extra=' class="uf"') if n < 99 else p(d, 2.2, GOLD, 1, INK)
    s += t(166, 172, '?', 13, col=INK, extra=BOLD)
    s += t(192, 58, '70', 22, 'start', extra=BOLD) + t(192, 76, 'in his own state,', 12.5, 'start') + t(192, 92, 'in ten years', 12.5, 'start')
    s += t(192, 136, '29', 17, 'start', extra=BOLD) + t(216, 136, 'on visits to his', 12.5, 'start') + t(192, 152, 'wife’s father', 12.5, 'start')
    s += p('M176 168H188', 1.6) + t(192, 172, '1 left to fear', 12.5, 'start', extra=BOLD)
    return svg(316, 182, 'A hundred squares: seventy dark for his own state, twenty-nine light for his father-in-law’s state, and one golden square with a question mark', s)


def car():
    """Midnight: the tiger sits in the car and will not get out."""
    s = p('M4 4H336V150H4Z', 0, SLATE, 1) + disc(296, 34, 15, 0, CREAM, 1) + disc(303, 29, 14, 0, SLATE, 1) + ''.join(disc(x, y, 1.3, 0, CREAM, 1) for x, y in ((40, 24), (88, 40), (132, 18), (214, 22), (252, 52), (22, 62)))
    s += ''.join(p(f'M{x} 128V{y}M{x} {y + 8}Q{x - 26} {y - 6} {x - 14} {y - 26}Q{x} {y - 42} {x + 14} {y - 26}Q{x + 26} {y - 6} {x} {y + 8}Z', 3, '#4d4a43', 1, '#5d594f') for x, y in ((30, 92), (314, 96)))
    s += p('M4 128H336V150H4Z', 0, '#4d4a43', 1)
    s += f'<g transform="translate(150 62)">{face(1.35)}</g>'
    s += p('M126 88Q150 78 174 88V112H126Z', 1.8, GOLD, 1, INK) + p('M134 90L138 104M150 86V102M166 90L162 104', 3, col=INK)
    s += p('M196 88L204 58H208L202 90Z', 1.4, '#8fa3a8', .8, CREAM)
    s += p('M60 92Q62 84 74 84H112V98H190V88H262Q278 90 280 104V120H56Z', 2, CREAM, 1, INK) + p('M112 98V118M190 98V118', 1.6, col=INK) + p('M118 104h8', 2.4, col=INK)
    s += ''.join(disc(x, 122, 16, 4, GREY, 1, INK) + disc(x, 122, 5, 1.6, CREAM, 1, INK) for x in (92, 238)) + disc(282, 98, 6, 1.6, GOLD, 1, INK) + p('M289 95L322 88V112L289 102Z', 0, GOLD, .35)
    s += p('M20 62H92V38H20ZM92 48L114 54L92 56Z', 0, CREAM, 1) + t(56, 54, 'I won’t.', 13, col=INK, extra=HAND)
    return svg(340, 154, 'Midnight in the forest. A tiger sits in an old open car and says, I won’t', s)


def toy():
    s = p('M4 150H336', 2) + g(98, 150, 1.12, wooden())
    s += p('M124 104L212 78', 4.4, col=INK) + p('M124 104L212 78', 2.6, col=GOLD)
    s += f'<g transform="translate(254 88) rotate(-88)">{hand(1.25, False, 2)}</g>'
    s += disc(211, 78, 3.4, 1.2, GOLD, 1, INK)
    s += t(184, 28, 'one sliver', 13, extra=BOLD) + p('M184 34V80', 1.4, extra=DASH)
    return svg(340, 156, 'A rough wooden tiger on wheels, slivers standing up all over it; one golden sliver runs into a hand', s, 4)


def annas():
    """One dot for one anna: 300 rupees are 4,800 annas; the toy is worth 2¼."""
    s = p(''.join(f'M12.5 {f(34 + r * 3.1)}H{f(12.5 + 99 * 3.18 + .1)}' for r in range(48)), 1.9, extra=' stroke-dasharray="0 3.18" stroke-opacity=".62"')
    s += p('M6 28H22V40H6Z', 0, BG, 1) + ''.join(disc(x, 34, 2.4, 0, GOLD, 1) for x in (9.5, 15)) + p('M18 31.6A2.4 2.4 0 0 1 20.4 34H18Z', 0, GOLD, 1)
    s += p('M5 27H23.5V41H5Z', 1.6, col=GOLD) + p('M24 27L36 18', 1.4) + t(40, 18, 'what the toy was worth', 12.5, 'start', extra=BOLD)
    s += t(170, 200, 'all the dots: what the shopkeeper asked', 12.5, extra=BOLD)
    return svg(340, 206, 'Four thousand eight hundred dots, one for each anna in 300 rupees; two and a quarter golden dots in the corner are the real price', s)


def count():
    data = ((1972, 1827), (2006, 1411), (2010, 1706), (2014, 2226), (2018, 2967), (2022, 3682))
    s = p('M8 150H332', 2)
    for i, (y, n) in enumerate(data):
        x, h = 14 + i * 54 + (0 if i == 0 else 4), n / 3682 * 118
        d = f'M{x} 150V{f(150 - h)}H{x + 38}V150Z'
        s += (p(d, 1.6, GOLD, 1, INK) if i == 5 else tint(d, .3 if i == 0 else .65, 1.4)) + t(x + 19, 150 - h - 6, f'{n:,}', 12.5, extra=BOLD) + t(x + 19, 166, str(y), 12.5)
    s += p('M61 140V160', 1.2, extra=DASH)
    return svg(340, 172, 'Tigers counted in India: 1,827 in 1972; 1,411 in 2006; 1,706 in 2010; 2,226 in 2014; 2,967 in 2018; 3,682 in 2022', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (truths, people, beats, tally, car, toy, annas, count):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
