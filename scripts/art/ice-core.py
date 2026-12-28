"""Drawings for Class 12 English Core, Journey to the End of the Earth (CLAUDE.md §4c).
python3 scripts/art/ice-core.py <out folder> writes core, people, beats, jigsaw, clock, walk, chain and co2 .svg,
and the single motifs used on cards as m_<name>.svg. Shared helpers come from aunt-jennifer.py."""
import importlib, math, os, sys
from ink import f

aj = importlib.import_module('aunt-jennifer')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = aj.GOLD, aj.SLATE, aj.svg, aj.p, aj.tint, aj.t, aj.g, aj.disc, aj.DASH, aj.INK
BOLD, HAND, BG, CREAM, GREY, person, oval = aj.BOLD, aj.HAND, aj.BG, aj.CREAM, aj.GREY, aj.person, aj.oval


def ripple(x0, x1, y, step=12, h=3):
    d = f'M{x0} {y}' + ''.join(f'q{step / 2:g} {-h if i % 2 else h} {step} 0' for i in range(int((x1 - x0) / step)))
    return p(d, 1.4)


def seal(k=1, flip=1):
    """A seal lying on the ice, belly on y = 0, about 84 wide."""
    s = p('M-42-2L-50-12L-38-9C-24-20-4-26 14-26C20-36 34-38 41-30L46-25C45-20 38-18 34-17C32-8 24 0 10 0H-26C-34 0-38-1-42-2Z', 1.8, GREY, 1, INK)
    s += p('M8-6C2-2 4 4 14 5C18 2 18-4 14-8Z', 1.5, GREY, 1, INK) + disc(34, -28, 1.9, 0, INK, 1) + p('M44-25h3M38-22l-6 1M38-21l-5 3', 1.2, col=INK)
    return f'<g transform="scale({k * flip:g} {k:g})">{s}</g>'


def krill(x, y, k=1):
    """A krill, about 40 wide, centre at (x, y)."""
    s = p('M-18 6C-14-6 0-12 12-8L18-4L12 0C2-2-6 2-12 10L-20 14Z', 1.5, GOLD, 1, INK) + p('M-9 1L-6 7M-3-3L0 5M4-5L7 3M-12-1l-3-5M12-8L22-16M14-6L26-10', 1.3, col='currentColor')
    return g(x, y, k, s + disc(12, -5, 1.6, 0, INK, 1))


def cell(x, y, r, i=0):
    """A single-celled plant seen through a microscope."""
    s = disc(0, 0, r, 1.6, 'currentColor', .45).replace('<circle', '<circle class="uf"')
    if i % 3 == 0:
        s += ''.join(p(f'M0 0L{f(r * math.cos(a))} {f(r * math.sin(a))}', 1) for a in (j * math.pi / 4 for j in range(8)))
    elif i % 3 == 1:
        s += disc(0, 0, r * .5, 1.2)
    else:
        s += p(f'M{f(-r * .7)} {f(-r * .7)}L{f(r * .7)} {f(r * .7)}M{f(-r)} 0H{f(r)}', 1.1)
    return g(x, y, 1, s)


# ---- motifs, 100 wide and 80 high ----

def m_ship():
    s = p('M2 70L16 54L26 62L36 50L48 70Z', 1.4, CREAM, 1, INK) + p('M58 70L72 56L98 70Z', 1.4, CREAM, 1, INK)
    s += p('M8 44H94L84 66H20Z', 1.8, SLATE, 1, GREY) + p('M30 44V30H70V44M38 30V20H62V30', 1.8, CREAM, 1, INK) + p('M65 30V9H75V30Z', 1.6, GOLD, 1, INK) + p('M50 20V4', 1.8)
    s += ''.join(disc(x, 37, 2.4, 0, INK, 1) for x in (38, 48, 58)) + p('M50 5L62 9L50 13Z', 1, GOLD, 1, INK)
    return s + p('M2 70L12 62L22 70L34 60L44 70L58 63L70 70L84 61L98 70V78H2Z', 1.5, CREAM, 1, INK)


PIECES = {  # rough shapes, drawn joined; not a map
    'sam': 'M8 10L30 4L38 20L34 38L22 56L14 40Z', 'afr': 'M32 4L62 2L66 18L56 34L46 42L36 38L40 20Z',
    'ant': 'M24 58L36 41L46 45L58 37L70 42L84 40L92 52L82 68L58 74L34 70Z', 'ind': 'M68 16L82 14L78 28L70 40L59 35Z', 'aus': 'M84 18L104 14L112 30L100 42L86 38L80 28Z'}


def piece(n, dx=0, dy=0, col='currentColor', op=.4):
    s = p(PIECES[n], 1.7, col, op, 'currentColor' if col == 'currentColor' else INK, ' class="uf"' if col == 'currentColor' else '')
    return f'<g transform="translate({dx} {dy})">{s}</g>' if dx or dy else s


def joined():
    return ''.join(piece(n, col=GOLD if n == 'ind' else CREAM if n == 'ant' else 'currentColor', op=1 if n in ('ind', 'ant') else .4) for n in PIECES)


def m_jig():
    return g(-2, 2, .9, joined())


def m_blanket():
    """The Earth tucked under a blanket, with a thermometer."""
    s = disc(42, 40, 30, 1.8, 'currentColor', .35).replace('<circle', '<circle class="uf"') + p('M24 26Q34 14 46 20Q44 32 34 34T24 26ZM50 44Q62 38 66 48Q60 60 52 56Z', 1.3, 'currentColor', .4)
    s += p('M6 40C6 6 78 6 78 40C70 34 62 46 54 40S38 46 30 40S14 46 6 40Z', 1.8, SLATE, .92, GREY) + p('M18 22l6 6M34 14l4 8M52 14l-2 9M66 24l-5 6', 1.2, col=CREAM)
    return s + p('M86 8Q92 4 98 8V54Q104 62 98 70Q92 76 86 70Q80 62 86 54Z', 1.6, CREAM, 1, INK) + p('M92 24V60', 4.5, col=GOLD) + disc(92, 63, 6, 0, GOLD, 1)


def m_students():
    s = p('M2 78H98', 1.6) + person(24, 78, .95, .45) + person(76, 78, .95, .45) + person(50, 78, 1.08, 1, GOLD)
    return s + p('M50 10V2M38 13L33 6M62 13L67 6', 2.2, col=GOLD)


def m_plankton():
    """Tiny plants under a lens."""
    s = disc(42, 36, 33, 0, 'currentColor', .1).replace('<circle', '<circle class="uf"') + p('M66 60L92 80', 8, col=INK) + p('M66 60L92 80', 5, col=GREY) + disc(42, 36, 33, 3.4)
    return s + ''.join(cell(x, y, r, i) for i, (x, y, r) in enumerate(((34, 24, 9), (56, 30, 7), (28, 46, 6), (46, 50, 9), (58, 14, 4.500), (18, 32, 4))))


def m_walk():
    s = p('M2 54H98V60H2Z', 1.4, CREAM, 1, INK) + tint('M2 60H98V78H2Z', .5, 0) + ripple(4, 96, 69)
    return s + person(22, 54, .74, .45) + person(42, 54, .74, .45) + g(74, 54, .5, seal())


def m_sun():
    """The sun-loving traveller: a sun and an open notebook."""
    s = disc(50, 30, 15, 1.6, GOLD, 1, INK) + ''.join(p(f'M{f(50 + 20 * math.cos(a))} {f(30 + 20 * math.sin(a))}L{f(50 + 27 * math.cos(a))} {f(30 + 27 * math.sin(a))}', 2.6, col=GOLD) for a in (-math.pi * j / 6 for j in range(7)))
    s += p('M50 48Q30 38 8 46V76Q30 68 50 78Q70 68 92 76V46Q70 38 50 48Z', 1.9, CREAM, 1, INK) + p('M50 48V78', 1.5, col=INK)
    return s + p('M16 53Q30 49 43 55M16 61Q30 57 43 63M57 55Q70 49 84 53M57 63Q70 57 84 61', 1.3, col=INK)


def m_compass():
    s = disc(50, 42, 34, 2.4, CREAM, 1, INK) + p('M50 14V20M50 64V70M22 42H28M72 42H78', 2, col=INK)
    return s + p('M50 20L57 42H43Z', 1.4, SLATE, 1, INK) + p('M50 64L57 42H43Z', 1.4, GOLD, 1, INK) + disc(50, 42, 3, 1.2, CREAM, 1, INK) + t(66, 62, 'S', 13, col=INK, extra=BOLD)


def m_glares():
    """Sunglasses and a star: the celebrity passenger."""
    s = p('M8 34H92', 3) + p('M10 34H44Q46 62 28 62T10 34ZM56 34H90Q90 62 72 62T56 34Z', 2, SLATE, 1, GREY) + p('M18 40l8 12M64 40l8 12', 2, col=CREAM)
    pts = ' '.join(f'{"M" if i == 0 else "L"}{f(50 + (13 if i % 2 == 0 else 5.4) * math.sin(i * math.pi / 5))} {f(15 - (13 if i % 2 == 0 else 5.4) * math.cos(i * math.pi / 5))}' for i in range(10))
    return s + p(pts + 'Z', 1.4, GOLD, 1, INK)


def m_wheel():
    s = ''.join(p(f'M50 40L{f(50 + 38 * math.cos(a))} {f(40 + 38 * math.sin(a))}', 4) for a in (j * math.pi / 4 for j in range(8)))
    return s + disc(50, 40, 25, 6) + disc(50, 40, 8, 1.8, GOLD, 1, INK)


def m_seal():
    return p('M4 58L16 50H86L98 60L88 72H14Z', 1.6, CREAM, 1, INK) + ripple(2, 98, 76) + g(50, 54, .88, seal())


# ---- figures ----

def grid(items, label, steps, k=.94):
    s = ''
    for i, (fn, n) in enumerate(items):
        x, y = 14 + (i % 3) * 109, 8 + (i // 3) * 114
        c = g(x, y, k, fn()) + t(x + 47, y + 94, f'{i + 1}. {n}' if steps else n, 12.5, extra=BOLD)
        s += f'<g data-step="{i + 1}">{c}</g>' if steps else c
    return svg(340, 226, label, s, 4)


def people():
    return grid(((m_sun, 'the writer'), (m_compass, 'Geoff Green'), (m_students, 'the students'), (m_glares, 'the celebrities'), (m_wheel, 'the Captain'), (m_seal, 'the seals')),
                'Who is who by one thing each: a sun over a notebook, a compass pointing south, three young people, sunglasses and a star, a ship’s wheel, a seal on a floe', False)


def beats():
    return grid(((m_ship, 'to the ice'), (m_jig, 'Gondwana'), (m_blanket, 'the blanket'), (m_students, 'the young'), (m_plankton, 'sea grasses'), (m_walk, 'the walk')),
                'Six beats: a ship in the ice, joined continents, the Earth under a blanket, three students, tiny plants under a lens, people walking on sea ice', True)


def core():
    """The essay as an ice core: deeper is older, and the top is still open."""
    s = p('M52 62V14Q86 4 120 14V62', 2, extra=DASH) + t(86, 46, '?', 27, col=GOLD, extra=BOLD)
    rows = ((62, 30, GOLD, 1), (92, 34, CREAM, 1), (126, 38, CREAM, 1), (164, 58, '#cfd8d6', 1))
    for y, h, c, o in rows:
        s += p(f'M52 {y}H120V{y + h}H52Z', 1.7, c, o, INK)
    s += p('M66 102h9M94 108h12M72 117h16', 1.3, col=GREY) + p('M60 136h14M88 142h20M66 151h12M98 156h10', 1.3, col=GREY)
    s += ''.join(disc(x, y + 12, r, 1.2, CREAM, 1, INK) for x, y, r in ((64, 164, 3), (84, 172, 4), (106, 162, 2.4), (72, 186, 2.6), (98, 188, 3.6), (112, 200, 2.4), (62, 201, 2)))
    s += '<g transform="translate(0 12)">' + p('M52 210L60 215L72 209L86 216L101 209L112 215L120 210V262H52Z', 1.8, SLATE, 1, GREY) + p('M56 228Q70 220 86 230T116 226M56 244Q74 236 88 246T116 242', 1.6, col=GREY) + '</g>'
    s += p('M22 60V20M22 20l-6 9M22 20l6 9', 2.4, col=GOLD) + p('M22 84V268M22 268l-6-9M22 268l6-9', 2.4)
    s += t(22, 12, 'future', 12.5) + t(22, 286, 'past', 12.5)
    for y, a, b in ((36, 'not written yet', 'her answer: maybe'), (76, 'one day', 'the walk on the ocean'), (109, 'six years', 'Students on Ice'), (145, '12,000 years', 'all our villages and cities'), (193, 'half a million years', 'old air in the ice'), (248, '650 million years', 'Gondwana, in the rock')):
        s += p(f'M124 {y}H138', 1.3) + t(143, y - 2, a, 13, 'start', extra=BOLD) + t(143, y + 13, b, 12.5, 'start')
    return svg(330, 292, 'The essay as an ice core. From the top: an open dashed space for the future, then one day, six years, twelve thousand years, half a million years of ice with bubbles, and rock from 650 million years ago', s)


def jigsaw():
    s = t(62, 14, 'then', 13, extra=BOLD) + g(2, 24, 1, joined())
    s += p('M124 66H146M146 66l-8-5M146 66l-8 5', 2.4)
    s += t(240, 14, 'the pull apart', 13, extra=BOLD)
    out = piece('sam', -16, 2) + piece('afr', -3, -12) + piece('aus', 36, -4) + piece('ant', 6, 32, CREAM, 1) + piece('ind', 14, -14, GOLD, 1)
    s += g(178, 38, 1, out)
    s += p('M250 84L253 72M253 72l-5 5M253 72l3 6', 2.2, col=GOLD)
    s += t(4, 122, 'India beside Antarctica', 12.5, 'start') + t(248, 162, 'Antarctica stays south', 12.5)
    return svg(340, 170, 'Left: five rough pieces joined, with India in gold touching Antarctica. Right: the pieces apart, India moving north and Antarctica left alone in the south', s)


SPAN = 650e6


def at(years_ago):
    return -math.pi / 2 + 2 * math.pi * (1 - years_ago / SPAN)


def clock():
    """650 million years as one day."""
    cx, cy, r = 92, 104, 78
    q = lambda a, k=1.0: (f(cx + r * k * math.cos(a)), f(cy + r * k * math.sin(a)))
    a = at(150e6)
    s = disc(cx, cy, r, 2.4, CREAM, 1, INK)
    s += p(f'M{cx} {cy}V{cy - r}A{r} {r} 0 1 1 {q(a)[0]} {q(a)[1]}Z', 0, 'currentColor', .5, extra=' class="uf"')
    s += ''.join(p(f'M{q(-math.pi / 2 + j * math.pi / 12, .92)[0]} {q(-math.pi / 2 + j * math.pi / 12, .92)[1]}L{q(-math.pi / 2 + j * math.pi / 12)[0]} {q(-math.pi / 2 + j * math.pi / 12)[1]}', 1.4, col=INK) for j in range(24))
    d = at(66e6)
    s += p(f'M{cx} {cy}L{q(d, .9)[0]} {q(d, .9)[1]}', 2.2, col=INK, extra=DASH) + p(f'M{cx} {cy}V{cy - r - 8}', 3, col=GOLD) + disc(cx, cy, 4, 1.4, GOLD, 1, INK)
    s += t(cx, 13, 'midnight', 12.5, extra=BOLD) + t(cx + 26, cy + 34, 'Gondwana', 13, col=INK, extra=BOLD) + t(cx + 26, cy + 50, 'thrives', 13, col=INK)
    for y, h, b in ((34, '00:00', 'Gondwana, 650 million'), (74, '18:28', '500 million years later'), (114, '21:34', 'the dinosaurs vanish'), (154, '23:58:54', 'oldest ice in the essay')):
        s += t(190, y, h, 13.5, 'start', extra=BOLD) + t(190, y + 15, b, 12.5, 'start')
    s += p('M186 180H336V212H186Z', 1.4, GOLD, 1, INK) + t(261, 193, 'the last 1.6 seconds', 12.5, col=INK, extra=BOLD) + t(261, 207, 'every city there ever was', 12, col=INK)
    return svg(340, 218, 'A 24-hour clock for 650 million years. Gondwana thrives until 18:28, dinosaurs vanish at 21:34, the oldest ice in the essay forms at 23:58:54, and all civilisation fits in the last 1.6 seconds', s)


def walk():
    """True to scale: 1 unit is 1 metre. Ice 1, water 180, a person 1.7."""
    top = 30
    s = p(f'M4 {top}H336V{top + 180}H4Z', 0, SLATE, 1) + p(f'M4 {top - .5}H336', 1, col=GREY)
    s += ''.join(p(f'M{f(96 + i * 2.9)} {top - 1}V{top - 2.7}', 1.1, col=GOLD) for i in range(52))
    s += p(f'M172 {top - 6}V16', 1.2) + t(172, 12, '52 people on one metre of ice', 13, extra=BOLD)
    s += p('M54 118C60 112 74 111 82 115L88 110L87 117L89 122L82 119C74 122 60 123 54 118Z', 0, GREY, 1) + t(104, 121, 'a blue whale, 25 m', 12.5, 'start', col=CREAM)
    s += p(f'M306 {top + 4}V{top + 176}M306 {top + 4}l-4 7M306 {top + 4}l4 7M306 {top + 176}l-4-7M306 {top + 176}l4-7', 1.6, col=CREAM)
    s += t(296, 160, '180 metres', 13, 'end', col=CREAM, extra=BOLD) + t(296, 176, 'of living, breathing water', 12.5, 'end', col=CREAM)
    return svg(340, 214, 'Drawn to scale: a thin line of ice one metre thick, fifty-two tiny people on it, and 180 metres of dark water below with a blue whale', s)


def chain():
    arrow = lambda x: p(f'M{x} 66H{x + 20}M{x + 20} 66l-7-5M{x + 20} 66l-7 5', 2.4)
    s = p('M8 14Q170-6 332 14', 5, col=GOLD) + t(170, 28, 'the ozone layer, a sunshade', 12.5)
    s += ''.join(cell(x, y, r, i) for i, (x, y, r) in enumerate(((24, 58, 9), (46, 48, 6), (62, 66, 9), (40, 78, 7), (72, 48, 4.5), (18, 78, 4.5), (62, 86, 5))))
    s += arrow(86) + krill(136, 52, .8) + krill(158, 68, .8) + krill(134, 82, .8) + arrow(184) + g(270, 90, 1.08, seal())
    s += t(46, 112, 'sea grasses', 13, extra=BOLD) + t(147, 112, 'krill', 13, extra=BOLD) + t(270, 112, 'Crabeater seal', 13, extra=BOLD)
    return svg(340, 120, 'Under a golden arc for the ozone layer: single-celled plants feed krill, and krill feed the Crabeater seal', s)


def co2():
    s = p('M8 150H332', 2)
    for i, (n, a, b, c) in enumerate(((174, 'lowest', 'in the ice', 0), (299, 'highest', 'in the ice', 0), (280, 'about', '1750', 0), (427, 'air in', '2025', 1))):
        x, h = 20 + i * 80, n / 427 * 122
        d = f'M{x} 150V{f(150 - h)}H{x + 56}V150Z'
        s += (p(d, 1.6, GOLD, 1, INK) if c else tint(d, .5, 1.4)) + t(x + 28, 144 - h - (9 if n == 280 else 0), str(n), 13.5, extra=BOLD) + t(x + 28, 167, a, 12.5) + t(x + 28, 182, b, 12.5)
    s += p(f'M14 {f(150 - 299 / 427 * 122)}H326', 1.3, extra=DASH)
    return svg(340, 190, 'Carbon dioxide in parts per million: 174 is the lowest and 299 the highest in 800,000 years of ice; about 280 in 1750; 427 in 2025', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (core, people, beats, jigsaw, clock, walk, chain, co2):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
    for fn, lab in ((m_ship, 'A small white ship in thick ice'), (m_blanket, 'The Earth under a dark blanket, beside a thermometer'), (m_students, 'Three young people, one in gold'), (m_plankton, 'Single-celled plants under a lens')):
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(svg(106, 82, lab, g(2, 0, 1, fn())))
