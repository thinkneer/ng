"""Drawings for Class 12 English Core, Keeping Quiet (CLAUDE.md §4c).
python3 scripts/art/keeping-quiet.py <out folder> writes pairs, beats, images, dial, hush, whale, hands, shade, silence, frog, verbs and stairs .svg.
Shared helpers come from last-lesson.py, lost-spring.py, indigo.py, pancakes.py and going-places.py."""
import importlib, math, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
gp = importlib.import_module('going-places')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND, BG, oval, CREAM = ig.BOLD, ig.HAND, pc.BG, pc.oval, gp.CREAM
GREY = '#8b877d'

# Lines in each stanza as the poet breaks them (the book turns three long lines over), 36 in all.
STANZAS = (2, 4, 4, 4, 6, 11, 3, 2)


def person(x, y, k=1, op=.45, col='currentColor', arms=''):
    """A plain standing figure, feet at (x, y), 58 high."""
    s = p(arms, 4, col=col) if arms else ''
    s += p('M-9-38Q0-44 9-38L8 0H1L0-16L-1 0H-8Z', 1.6, 'currentColor' if col == 'currentColor' else col, op, INK if col == GOLD else 'currentColor', '' if col == GOLD else ' class="uf"')
    s += disc(0, -50, 7.5, 1.6, 'currentColor' if col == 'currentColor' else col, op, INK if col == GOLD else 'currentColor')
    return f'<g transform="translate({f(x)} {f(y)}) scale({k})">{s}</g>'


def pause(x, y, k=1):
    return g(x, y, k, p('M-9-13H-3V13H-9ZM3-13H9V13H3Z', 1.4, GOLD, 1, INK))


def whale_shape(eye=True):
    """A whale swimming left, about 96 wide and 44 high, centred on (0, 0)."""
    s = tint('M-46 2C-46-16-24-22-2-20C18-18 28-8 36-10C38-18 34-24 28-28C36-30 42-26 44-20C48-26 54-28 60-24C56-18 48-14 46-6C40 10 16 20-8 20C-30 20-46 14-46 2Z', .55, 1.9)
    s += p('M-45 5C-30 10-14 10-4 5M-38 12C-26 15-14 15-6 11', 1.2) + p('M-10 17C-8 26-2 30 4 31C6 26 4 20 2 18Z', 1.5, 'currentColor', .7)
    return s + (disc(-22, 0, 2, 0, 'currentColor', 1) if eye else '')


def waves(x0, x1, y, step=14, h=4):
    d, x = f'M{f(x0)} {f(y)}', x0
    while x + step <= x1:
        d += f'q{step / 4:g}-{h} {step / 2:g} 0t{step / 2:g} 0'
        x += step
    return d


def palm(k=1):
    """An open hand, fingers up, wrist at (0, 40), marks in gold."""
    s = tint('M-14 40V22C-24 14-30 4-33-6C-34-12-27-14-24-8L-17 4V-28C-17-35-8-35-8-28V-6V-36C-8-43 1-43 1-36V-6V-33C1-40 10-40 10-33V-4V-24C10-31 19-31 19-24V10C19 20 16 24 14 28V40Z', .4, 1.9)
    return f'<g transform="scale({k})">{s}{p("M-8 8L6 2M-4 18L10 12M-28-4L-23 3M-13-16L-11-22M5-20L6-27", 2.6, col=GOLD)}</g>'


def salt(k=1):
    s = p('M-26 0L0-30L26 0Z', 1.7, CREAM, 1) + p('M0-30L8 0H26Z', 0, 'currentColor', .25) + p('M-10-6l4-4M-4-14l3-3M-14-2l2-2', 1.1, col=INK)
    return f'<g transform="scale({k})">{s}</g>'


def tree(green, k=1):
    """Feet at (0, 0), about 84 high; bare, or in leaf."""
    s = p('M0 0V-34M0-30L-16-54M0-34L16-58M-9-44L-24-46M9-46L25-50M0-34V-62M-16-54L-20-68M16-58L14-72', 3)
    if green:
        s = p('M0 0V-40', 4) + tint('M-4-34C-30-28-40-50-24-60C-26-80 0-90 8-78C28-82 38-62 28-52C34-36 14-28-4-34Z', .55, 1.8)
        s += ''.join(oval(x, y, 4, 2.6, 1, GOLD, 1, INK) for x, y in ((-18, -50), (-4, -68), (14, -64), (18, -46), (0, -48)))
    return f'<g transform="scale({k})">{s}</g>'


# ---- motifs, 100 wide and 80 high ----

def m_speech():
    s = tint('M6 8H52V36H28L18 46V36H6Z', .3, 1.8) + p('M44 26H94V56H82V67L70 56H44Z', 1.8, BG, 1) + p('M44 26H94V56H82V67L70 56H44Z', 0, 'currentColor', .12)
    return s + p('M14 17H42M14 26H34', 2.2) + p('M54 36H84M54 46H76', 2.2) + p('M4 60L14 56M6 72L18 66M96 12L86 16M90 2L82 8', 2)


def m_together():
    """People standing all round one Earth, feet on it."""
    s = disc(50, 41, 17, 1.8, 'currentColor', .35) + p('M36 34Q44 30 48 36T58 42Q56 52 48 54M56 26Q64 34 66 40', 1.2)
    for i in range(8):
        s += f'<g transform="rotate({i * 45} 50 41)">' + person(50, 24, .36, .8, GOLD if i % 2 == 0 else 'currentColor') + '</g>'
    return s


def m_harpoon():
    s = p('M8 70L78 16', 3) + p('M92 5L66 13L78 16L83 28Z', 1.6, 'currentColor', .85) + p('M8 70C2 58 16 50 22 58C28 68 14 76 26 78H60', 1.8)
    return s + p('M60 74' + waves(0, 34, 0)[4:], 1.8)


def m_whale():
    return p('M10 20' + waves(0, 84, 0)[4:], 1.8) + g(48, 50, .93, whale_shape()) + p('M27 24C27 14 20 10 15 14M27 24C27 14 34 10 39 14', 2.4, col=GOLD)


def m_rake():
    s = p('M4 76H96', 1.6) + g(28, 76, 1, salt()) + g(74, 76, .8, salt())
    return s + p('M88 6L46 60', 3.4) + p('M34 52L58 70M36 54L32 60M42 58L38 64M48 63L44 69M54 67L50 73', 2.4)


def m_hand():
    return g(50, 44, .92, palm())


def m_weapons():
    s = tint('M14 74V34Q14 22 25 22T36 34V74Z', .6, 1.8) + p('M20 22V14H30V22M14 42H36M14 62H36', 1.6) + p('M25 47V57M20 52H30', 2)
    s += p('M66 78C48 76 46 56 58 44C58 52 62 54 64 52C60 34 72 26 72 14C86 26 94 42 90 58C88 72 80 78 66 78Z', 1.8, 'currentColor', .25) + p('M69 74C60 72 60 62 68 54C70 62 80 60 77 68C76 72 73 74 69 74Z', 1.4, 'currentColor', .6)
    return s


def m_shirt():
    s = p('M36 12L14 24L22 42L30 38V76H70V38L78 42L86 24L64 12Q50 24 36 12Z', 2, CREAM, 1) + p('M50 21V74', 1.2, col=INK) + ''.join(disc(54, y, 1.5, 0, INK, 1) for y in (32, 44, 56, 68))
    return s + p('M4 10l6 6M2 40h8M94 10l-6 6M98 40h-8M50 0v7', 2.4, col=GOLD)


def m_wheel():
    """A person running inside a treadmill wheel."""
    s = disc(50, 41, 35, 3) + ''.join(p(f'M{f(50 + 31 * math.cos(a))} {f(41 + 31 * math.sin(a))}L{f(50 + 38 * math.cos(a))} {f(41 + 38 * math.sin(a))}', 2) for a in [i * math.pi / 8 for i in range(16)])
    s += disc(56, 23, 6, 1.4, 'currentColor', .85) + p('M53 30L46 48M46 48L60 54L56 68M46 48L38 60L26 60M51 36L62 42L70 36M51 36L40 38L36 46', 4)
    return s


def m_mirror():
    s = person(28, 78, 1, .5) + p('M58 4H94V78H58Z', 2, CREAM, .9) + p('M58 4H94V78H58Z', 2.6, col=GOLD)
    return s + g(76, 74, .92, p('M-9-38Q0-44 9-38L8 0H1L0-16L-1 0H-8Z', 1.4, GREY, .8, INK) + disc(0, -50, 7.5, 1.4, GREY, .8, INK) + p('M-3-51h1M2-51h1M-3-46Q0-44 3-46', 1.4, col=INK))


def m_dial():
    s = disc(50, 41, 35, 2.4, 'currentColor', .14)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        s += disc(50 + 28 * math.cos(a), 41 + 28 * math.sin(a), 3.2, 1, GOLD, 1, INK)
    return s + p('M50 41V22', 4.4) + p('M50 41V19', 2) + disc(50, 41, 3.6, 0, 'currentColor', 1)


def m_engine():
    s = tint('M8 62V40H26V22H44V40H70L88 48V62Z', .5, 1.9) + disc(26, 64, 10, 2, BG, 1) + disc(70, 64, 10, 2, BG, 1) + disc(26, 64, 3, 0, 'currentColor', 1) + disc(70, 64, 3, 0, 'currentColor', 1)
    s += p('M60 40V26H67V40', 1.8) + p('M64 18C58 10 70 8 66 0M76 22C72 14 84 12 80 4', 1.8)
    return s + p('M8 10L92 78', 6, col=GOLD) + p('M8 10L92 78', 1, col=INK)


def m_shade():
    s = p('M2 78H98', 1.6) + g(50, 78, .95, tree(True)) + person(24, 78, .74, .7) + person(76, 78, .74, .7, GOLD)
    return s


def m_earth():
    s = p('M2 58H98', 1.8) + p('M2 58H98V80H2Z', 0, 'currentColor', .3, extra=' class="uf"') + g(21, 58, .68, tree(False)) + g(76, 58, .68, tree(True))
    return s + p('M41 40H52M48 36L52 40L48 44', 2.2, col=GOLD)


# ---- figures ----

def pairs():
    rows = ((m_speech, 'speaking', m_together, 'being together'), (m_harpoon, 'harming whales', m_whale, 'the sea at peace'), (m_rake, 'endless labour', m_hand, 'seeing the hurt'),
            (m_weapons, 'making wars', m_shirt, 'a clean start'), (m_wheel, 'rushing on', m_mirror, 'knowing ourselves'))
    s = t(70, 16, 'what stops', 14, extra=HAND) + t(262, 16, 'what begins', 14, extra=HAND) + p('M166 26V566', 1.2, col=GREY, extra=DASH)
    for i, (a, an, b, bn) in enumerate(rows):
        y = 28 + i * 110
        s += g(20, y, 1, a()) + t(70, y + 96, an, 13.5, extra=BOLD) + g(212, y, 1, b()) + t(262, y + 96, bn, 13.5, extra=BOLD) + pause(166, y + 42, 1.25)
    return svg(332, 584, 'Two columns with a golden pause sign between them. Speaking, harming whales, endless labour, making wars and rushing on stop; being together, the sea at peace, seeing the hurt, a clean start and knowing ourselves begin', s)


def beats():
    items = (('count, be still', m_dial), ('no engines', m_engine), ('sea and salt', m_whale), ('no more wars', m_shade), ('know ourselves', m_mirror), ('the Earth’s proof', m_earth))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 11.8, extra=BOLD) + '</g>'
    return svg(340, 240, 'The poem in six beats: a clock at twelve, an engine crossed out, a whale, two people in the shade of a tree, a person at a mirror, a bare tree beside a green one', s)


def images():
    cells = ((14, 14, m_dial, 'count to twelve'), (122, 14, m_whale, 'whales spared'), (232, 14, m_hand, 'hurt hands'), (14, 136, m_shirt, 'clean clothes'), (122, 136, m_earth, 'dead, then alive'), (232, 136, m_engine, 'no engines'))
    s = ''.join(g(x, y, .94, fn()) + t(x + 47, y + 94, n, 12.5, extra=BOLD) for x, y, fn, n in cells)
    return svg(340, 236, 'Six images: a clock at twelve, a whale, an open hand with cuts, a clean shirt, a bare tree beside a green one, an engine crossed out', s, 4)


def dial():
    cx, cy = 120, 122
    s = disc(cx, cy, 108, 2, 'currentColor', .12) + disc(cx, cy, 78, 1.8, BG, 1) + p(f'M{cx} {cy}m-78 0a78 78 0 1 0 156 0a78 78 0 1 0-156 0', 1.8)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = cx + 62 * math.cos(a), cy + 62 * math.sin(a)
        s += t(x, y + 5.5, str(i or 12), 15.5 if i else 19, extra=BOLD)
        b = a + math.radians(15)
        s += t(cx + 93 * math.cos(b), cy + 93 * math.sin(b) + 4.5, ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')[i], 11.5)
        s += p(f'M{f(cx + 78 * math.cos(a))} {f(cy + 78 * math.sin(a))}L{f(cx + 108 * math.cos(a))} {f(cy + 108 * math.sin(a))}', 1)
    s += p(f'M{cx + 25} {cy - 25}A35 35 0 1 1 {cx - 12} {cy - 33}', 4, col=GOLD) + p(f'M{cx - 21} {cy - 42}L{cx - 8} {cy - 34.5}L{cx - 19} {cy - 24}', 4, col=GOLD)
    s += p(f'M{cx} {cy}V{cy - 42}', 6) + p(f'M{cx} {cy}V{cy - 46}', 2.4) + disc(cx, cy, 6, 0, 'currentColor', 1)
    return svg(240, 224, 'A clock face with both hands at twelve; round it a ring with the twelve months; a golden arrow almost closes a full circle', s, 10)


def hush():
    cx, cy = 120, 88
    s = disc(cx, cy, 34, 2, 'currentColor', .3) + p('M92 74Q104 62 114 72T132 82Q130 98 114 106Q100 96 92 74M128 58Q142 64 150 78Q146 88 138 82Z', 1.4, 'currentColor', .35)
    for i in range(12):
        s += f'<g transform="rotate({i * 30} {cx} {cy})">' + person(cx, cy - 34, .72, .8 if i % 3 else 1, GOLD if i % 3 == 0 else 'currentColor') + '</g>'
    return svg(240, 180, 'Twelve people stand all round the Earth, quite still, with their feet on it', s, -2)


def whale():
    s = p('M4 62H236V176H4Z', 0, 'currentColor', .16, extra=' class="uf"') + p('M6 62' + waves(0, 230, 0, 18, 5)[4:], 2)
    s += tint('M126 50H226L214 68H142Z', .7, 1.8) + person(172, 52, .72, .6) + person(196, 52, .72, .6)
    s += p('M150 50L132 42', 2.6) + p('M136 40V52', 1.4)
    s += p('M212 50L230 30', 2.4) + p('M236 23L223 28L230 34Z', 1.2, 'currentColor', .85)
    s += g(88, 116, 1.55, whale_shape()) + p('M54 80C54 62 42 54 32 62M54 80C54 62 66 54 76 62', 3.2, col=GOLD)
    return svg(240, 164, 'A great whale swims past a small boat; the harpoon lies unused and the two fishermen stand still', s, 10)


def hands():
    s = p('M4 156H236', 1.8) + g(36, 156, 1.05, salt()) + g(208, 156, 1.1, salt()) + disc(206, 34, 14, 1.6, GOLD, 1, INK)
    s += tint('M86 156C84 122 88 96 102 86Q120 78 138 86C152 96 156 122 154 156Z', .55, 2)
    s += disc(120, 58, 20, 2, CREAM, 1) + p('M98 52C98 24 142 24 142 52Q120 40 98 52Z', 1.8, SLATE, 1, GREY) + p('M98 52Q92 58 98 66M142 52Q148 58 144 70', 3, col=GREY)
    s += p('M110 63q4 3 8 1M124 64q4 2 8-1', 1.9, col=INK) + p('M114 71Q120 69 126 71', 1.6, col=INK)
    s += p('M90 100C70 116 74 134 94 132M150 100C170 116 166 134 146 132', 9, col='currentColor')
    s += g(104, 122, .52, f'<g transform="rotate(-14)">{palm()}</g>') + g(138, 122, .52, f'<g transform="rotate(14)">{palm()}</g>', -1)
    s += p('M178 150L214 84', 3.2) + p('M168 144L188 155M168 144l-3 6M174.500 147.500l-3 6M181 151l-3 6M188 155l-3 6', 2.2)
    return svg(240, 152, 'A salt worker sits among heaps of salt, the rake on the ground, and looks down at two open hands with golden cuts', s, 10)


def shade():
    s = p('M4 156H236', 1.8) + p('M54 156Q120 140 190 156Z', 0, 'currentColor', .3)
    s += p('M120 156V88', 8) + tint('M112 92C60 104 36 74 60 52C52 22 98 4 122 20C150 2 196 22 184 52C208 76 176 104 128 92Z', .45, 2) + ''.join(oval(x, y, 5, 3.2, 1.1, GOLD, 1, INK) for x, y in ((74, 60), (98, 38), (126, 52), (152, 34), (166, 66), (140, 78), (92, 78)))
    s += person(82, 156, .9, .8) + person(158, 156, .9, 1, GOLD)
    s += g(210, 156, .78, p('M-22 0L18-8L20-3L-20 4Z', 1.4, 'currentColor', .7) + p('M-8 0V-22Q-8-30 0-30T8-22V0Z', 1.6, 'currentColor', .45) + p('M-4-30V-36H4V-30M-8-14H8', 1.5))
    s += p('M22 154C16 140 30 138 26 126C40 134 42 146 36 154Z', 1.5, 'currentColor', .3, extra=DASH)
    return svg(240, 152, 'Two people rest side by side in the shade of a leafy tree; the gas canister and the fire are left behind at the edges', s, 10)


def silence():
    import random
    r = random.Random(7)
    def noise(x0, x1):
        d, x, sg = f'M{x0} 80', x0 + 4, 1
        while x < x1 - 3:
            d += f'L{f(x)} {f(80 - sg * r.uniform(14, 44))}'
            x += 4.6
            sg = -sg
        return d + f'L{x1} 80'
    s = p(noise(6, 112), 2) + p(noise(228, 334), 2) + p('M112 80H228', 4.5, col=GOLD)
    s += person(148, 78, .72, .7) + g(192, 78, .72, p('M-9-38Q0-44 9-38L8 0H1L0-16L-1 0H-8Z', 1.6, 'none', None, 'currentColor', DASH) + disc(0, -50, 7.5, 1.6))
    s += t(170, 24, 'I meet myself', 14, extra=HAND) + t(59, 140, 'our lives moving', 13) + t(170, 108, 'a huge silence', 14, extra=BOLD) + t(281, 140, 'our lives moving', 13)
    return svg(340, 142, 'A jagged line of noise stops, runs flat and golden for a moment while a person meets their own outline, then the noise begins again', s, 6)


def frog_shape(ice):
    """A sitting frog, 60 wide, feet at (0, 0)."""
    s = tint('M-26 0C-32-12-24-24-10-28C-8-38 4-40 8-34C18-36 28-28 28-20C28-14 20-10 14-10L18 0H8L4-8C-4-4-6 0-6 0Z', .25 if ice else .65, 2)
    s += p('M-26 0C-22-14-10-16-4-8M18 0h10M-6 0h-12', 2)
    if ice:
        s += p('M10-27q4 3 8 0', 1.8) + p('M-22-18l8 6M-16-26l4 10M-2-32l2 12M8-14l8-4M-14-4l8-4', 1.2)
    else:
        s += disc(13, -28, 4.6, 1.4, GOLD, 1, INK) + disc(14, -28, 1.8, 0, INK, 1) + p('M15-18Q22-16 27-20', 1.6)
    return s


def frog():
    s = p('M4 12H118V156H4Z', 1.6, SLATE, 1) + p('M122 12H236V156H122Z', 1.6, BG, 1) + p('M122 12H236V156H122Z', 0, 'currentColor', .1, extra=' class="uf"')
    s += f'<g color="{CREAM}">' + g(34, 112, .92, tree(False)) + g(82, 142, .95, frog_shape(True)) + p('M4 112Q60 104 118 112', 1.8) + '</g>'
    s += ''.join(disc(x, y, 1.8, 0, CREAM, 1) for x, y in ((20, 26), (52, 34), (74, 22), (96, 40), (108, 64), (66, 58), (90, 80), (12, 60)))
    s += g(156, 112, .92, tree(True)) + g(190, 142, .95, frog_shape(False)) + p('M122 112Q180 104 236 112', 1.8) + p('M218 106q7-7 0-14M225 110q10-11 0-22', 2, col=GOLD)
    s += t(61, 174, 'seems dead', 14, extra=HAND) + t(179, 174, 'proves alive', 14, extra=HAND)
    return svg(240, 174, 'Left, winter: a bare tree and a frog frozen stiff. Right, spring: the same tree in leaf and the same frog awake and calling', s, 6)


def verbs():
    rows = (('will', 'a plan', 1), ('let’s', 'a request', 0), ('would', 'a dream', 0), ('perhaps, might', 'a hope', 0), ('can', 'a proof', 0), ('will', 'a farewell', 1))
    xs, s = (30, 62, 118, 158, 84, 30), ''
    ys = [30 + 46 * i for i in range(6)]
    s += ''.join(p(f'M{xs[i] + 12} {ys[i]}H188', 1.1, col=GREY, extra=' stroke-dasharray="2 4"') for i in range(6))
    s += p('M' + 'L'.join(f'{xs[i]} {ys[i]}' for i in range(6)), 3.4, col=GOLD)
    s += p('M20 290H172M166 285L172 290L166 295', 1.4) + t(20, 310, 'sure', 13.5, 'start', extra=HAND) + t(176, 310, 'only imagined', 13.5, 'end', extra=HAND)
    for i, (a, b, _) in enumerate(rows):
        s += disc(xs[i], ys[i], 7.5, 1.8, GOLD, 1, INK) + t(196, ys[i] - 1, a, 15, 'start', extra=BOLD) + t(196, ys[i] + 15, b, 13, 'start')
    return svg(336, 304, 'A golden path from will, a plan, through let’s, would, and perhaps or might, the least certain, back through can to will, a farewell', s, 12)


def stairs():
    names = ('the count', 'the request', 'the moment', 'sea and salt', 'the wars', 'not death', 'the Earth', 'goodbye')
    s = ''
    for i, (n, a) in enumerate(zip(STANZAS, names)):
        y = 14 + i * 27
        s += t(94, y + 14, a, 13, 'end') + (p(f'M104 {y}H{104 + n * 18}V{y + 19}H104Z', 1.6, GOLD, 1, INK) if n == 11 else tint(f'M104 {y}H{104 + n * 18}V{y + 19}H104Z', .5, 1.6)) + t(104 + n * 18 + 8, y + 14.5, str(n), 13.5, 'start', extra=BOLD)
    return svg(340, 226, 'Bars for the number of lines in the eight stanzas: 2, 4, 4, 4, 6, 11, 3 and 2. The longest is the stanza that says this is not death', s, 6)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (pairs, beats, images, dial, hush, whale, hands, shade, silence, frog, verbs, stairs):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
