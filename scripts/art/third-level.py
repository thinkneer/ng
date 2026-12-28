"""Drawings for Class 12 English Core, The Third Level (CLAUDE.md §4c).
python3 scripts/art/third-level.py <out folder> writes crossings, people, beats, roots, evidence, street, bills, post, couch,
witness, postcard and lines .svg. Shared helpers come from last-lesson.py, lost-spring.py and indigo.py."""
import importlib, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, HAND = ig.BOLD, ig.HAND
BG, CREAM, GREY = 'var(--bg, #fff)', '#fbf6e8', '#8b877d'


def arrow(x0, y0, x1, y1, w=2.4, col='currentColor', extra=''):
    """A straight arrow, up or down or sideways."""
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** .5
    ux, uy = dx / n * 8, dy / n * 8
    return p(f'M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}', w, col=col, extra=extra) + p(
        f'M{f(x1 - ux - uy * .6)} {f(y1 - uy + ux * .6)}L{f(x1)} {f(y1)}L{f(x1 - ux + uy * .6)} {f(y1 - uy - ux * .6)}', w, col=col)


# ---- motifs, 100 wide and 80 high ----

def m_hat():
    """Charley's straw hat with the fancy band."""
    s = p('M2 58Q50 80 98 58Q78 46 74 48V26Q50 14 26 26V48Q22 46 2 58Z', 2, CREAM, 1, INK) + p('M26 38Q50 50 74 38V49Q50 61 26 49Z', 1.4, GOLD, 1, INK)
    return s + p('M32 28Q50 20 68 28M18 58Q50 70 82 58', 1, col=GREY)


def m_couch():
    """The psychiatrist's couch and notebook."""
    s = tint('M4 44Q4 28 18 28Q28 28 30 44L90 48Q96 50 96 60H4Z', .55, 2) + p('M10 60V74M90 60V74', 3)
    return s + p('M56 6H84V38H56Z', 1.6, CREAM, 1, INK) + p('M62 14H78M62 21H78M62 28H72', 1.4, col=INK) + p('M90 4L78 32', 3, col=GOLD)


def m_shade():
    """The clerk's green eyeshade at the ticket window."""
    s = p('M8 78V22Q50-8 92 22V78Z', 2, BG, 1) + p('M8 78V22Q50-8 92 22V78Z', 0, 'currentColor', .12, extra=' class="uf"')
    s += disc(50, 42, 15, 1.8, BG, 1) + p('M30 78Q32 60 50 60T70 78Z', 1.8, 'currentColor', .5, extra=' class="uf"')
    s += p('M34 38Q50 22 66 38L72 44Q50 34 28 44Z', 1.6, GOLD, 1, INK) + p('M44 50H56', 1.6)
    return s + ''.join(p(f'M{x} 62V78', 1.6) for x in (16, 84)) + p('M4 78H96', 2.6)


def m_search():
    """Louisa: worried, then searching every weekend."""
    s = p('M66 54L90 76', 8) + p('M66 54L90 76', 4.5, col=GOLD) + disc(46, 34, 28, 4, BG, 1)
    return s + p('M30 48V32Q30 18 46 18T62 32V48', 2.6) + p('M38 48V34Q38 26 46 26T54 34V48Z', 1, 'currentColor', .85)


def m_cover(small=False):
    """The sealed envelope with its brown stamp."""
    s = p('M4 12H96V72H4Z', 2, CREAM, 1, INK) + p('M72 18H90V40H72Z', 1.3, '#8a6a4a', 1, INK) + disc(81, 27, 4, 0, CREAM, 1) + p('M75 37Q81 30 87 37Z', 0, CREAM, 1)
    s += disc(62, 28, 11, 1.6, col=INK) + p('M30 22H46M30 28H48M30 34H46', 1.3, col=INK)
    return s + p('M20 50H64M20 58H56', 2, col=GREY)


def m_album():
    s = tint('M8 12H88Q94 12 94 18V72H14Q8 72 8 66Z', .6, 2) + p('M20 12V72', 1.6)
    return s + ''.join(p(f'M{x} {y}h16v18h-16Z', 1.2, GOLD if (x, y) == (54, 22) else CREAM, 1, INK) for x in (32, 54, 73) for y in (22, 46) if x < 73) + p('M76 22h12v18h-12ZM76 46h12v18h-12Z', 1.2, CREAM, 1, INK)


def m_levels():
    """Two levels, and a dashed golden third."""
    s = tint('M14 30V20L50 4L86 20V30Z', .6, 1.8) + p('M10 34H90M10 50H90', 3.4)
    return s + ''.join(p(f'M{x} 34V50', 1.6) for x in (22, 50, 78)) + p('M10 70H90', 3.4, col=GOLD, extra=' stroke-dasharray="7 6"')


def m_roots():
    s = tint('M30 24V14L50 4L70 14V24Z', .7, 1.8)
    s += p('M40 24C38 44 20 42 10 62M46 24C44 48 36 54 32 76M60 24C62 42 80 40 92 56M10 62L4 70M14 56L22 68M92 56L94 68M78 45L74 58', 2.4)
    return s + p('M53 24C54 44 62 52 64 74', 4, col=GOLD)


def m_gas():
    """An open-flame gaslight."""
    s = p('M50 78V46M32 78H68M50 58H36M50 58H64', 3) + p('M36 44L42 18H58L64 44Z', 1.8, BG, 1) + p('M40 18Q50 4 60 18Z', 1.6, 'currentColor', .85)
    return s + p('M50 42C40 36 46 28 50 21C54 28 60 36 50 42Z', 1.2, GOLD, 1, INK) + p('M22 30L30 32M78 30L70 32M24 16L31 22M76 16L69 22', 2, col=GOLD)


def m_window():
    s = tint('M6 8H94V78H6Z', .6, 1.8) + p('M22 60V32Q50 10 78 32V60Z', 1.6, BG, 1) + ''.join(p(f'M{x} {y}V60', 1.4) for x, y in ((36, 24), (50, 21), (64, 24)))
    return s + p('M2 60H98V67H2Z', 1.6, BG, 1) + p('M34 50H60V60H34Z', 1.4, CREAM, 1, INK) + p('M66 42L84 60M84 42L66 60', 4, col=GOLD)


def m_old():
    s = p('M2 14H98V58H2Z', 2, CREAM, 1, INK) + p('M7 19H93V53H7Z', 1, col=INK) + disc(50, 36, 13, 1.5, GOLD, 1, INK)
    return s + t(50, 41, '$', 15, col=INK, extra=BOLD) + p('M14 28H30M14 36H28M14 44H30M70 28H86M72 36H86M70 44H86', 1.2, col=INK) + p('M10 66H90M16 74H84', 2.4)


def m_spit():
    """A brass spittoon."""
    s = p('M22 24Q50 34 78 24Q74 36 62 40Q82 48 78 64Q74 76 50 76T22 64Q18 48 38 40Q26 36 22 24Z', 2, GOLD, 1, INK) + p('M22 24Q50 14 78 24Q50 34 22 24Z', 1.6, SLATE, 1, INK)
    return s + p('M30 54Q32 48 40 45', 2, col=CREAM)


def m_derby():
    """Derby hat and handlebar moustache."""
    s = p('M26 34Q24 4 50 4T74 34Q92 34 90 28Q88 42 50 42T10 28Q8 34 26 34Z', 1.6, SLATE, 1, GREY) + p('M27 32Q50 40 73 32', 2.4, col=GOLD)
    return s + p('M50 58C44 50 32 54 28 62C24 68 16 66 14 60C14 74 34 78 50 66C66 78 86 74 86 60C84 66 76 68 72 62C68 54 56 50 50 58Z', 1.4, SLATE, 1, GREY)


def m_loco():
    """A small old engine with a funnel-shaped stack."""
    s = tint('M26 38H72V58H26Z', .6, 1.8) + tint('M70 20H94V60H70Z', .8, 1.8) + p('M66 16H98', 3) + p('M76 26H88V38H76Z', 1.2, GOLD, 1, INK)
    s += tint('M34 38V26L26 10H50L42 26V38Z', .85, 1.7) + p('M26 58L8 72H28Z', 1.6, 'currentColor', .5)
    s += disc(38, 66, 9, 2.6, BG, 1) + disc(60, 66, 9, 2.6, BG, 1) + disc(84, 64, 12, 2.6, BG, 1)
    return s + p('M38 66H84', 2.4) + disc(27, 48, 4, 1.2, GOLD, 1, INK)


def m_paper():
    s = p('M10 6H90V76H10Z', 1.8, CREAM, 1, INK) + t(50, 24, 'The World', 14.5, col=INK, extra=BOLD) + p('M16 30H84', 1.6, col=INK)
    return s + p('M16 38H46V58H16Z', 1.2, GREY, .6, INK) + p('M52 40H84M52 47H84M52 54H76M16 65H84M16 71H70', 1.4, col=INK)


def plain_paper():
    return m_paper().replace(t(50, 24, 'The World', 14.5, col=INK, extra=BOLD), p('M20 18H80', 7, col=INK))


def house(x, y, k=1, col='currentColor'):
    s = p('M0 0V-26L18-42L36-26V0Z', 1.8, GOLD if col == GOLD else BG, 1, INK if col == GOLD else 'currentColor') + ('' if col == GOLD else p('M0 0V-26L18-42L36-26V0Z', 0, 'currentColor', .45, extra=' class="uf"'))
    s += p('M14 0V-14H22V0M6-22H12V-15H6ZM24-22H30V-15H24Z', 1.3, col=INK if col == GOLD else 'currentColor')
    return g(x, y, k, s)


# ---- figures ----

def crossings():
    s = ''
    cols = ((44, 'Charley', m_hat, 'returned'), (128, 'his bills', m_old, 'refused'), (212, 'Sam', m_couch, 'remained'), (296, 'Sam’s letter', m_cover, 'reached us'))
    for x, n, fn, v in cols:
        s += g(x - 22, 6, .44, fn()) + t(x, 60, n, 12.5, extra=BOLD) + t(x, 212, v, 13.5, extra=BOLD)
    s = s.replace(t(50, 41, '$', 15, col=INK, extra=BOLD), '')
    s += p('M2 68H338V86H2Z', 0, SLATE, 1) + t(170, 82, 'New York, now', 13, col=CREAM, extra=BOLD)
    s += p('M2 176H338V194H2Z', 0, GOLD, 1) + t(170, 190, 'the third level, 1894', 13, col=INK, extra=BOLD)
    s += arrow(34, 90, 34, 171) + arrow(54, 172, 54, 91)
    s += p('M118 90V128', 2.4) + p('M104 134H152', 5) + arrow(118, 128, 138, 92)
    s += arrow(212, 90, 212, 136) + house(195, 174, .92, GOLD)
    s += arrow(296, 172, 296, 91, 2.8, GOLD, ' stroke-dasharray="3 6"')
    return svg(340, 214, 'Four travellers between New York now and the third level in 1894. Charley goes down and returned. His bills are refused at a bar. Sam goes down to a house and remained. Sam’s letter comes up by a long dotted way and reached us', s, 4)


def people():
    cells = (('Charley', m_hat), ('Louisa', m_search), ('Sam', m_couch), ('the clerk', m_shade), ('Granddad', m_album))
    s = ''
    for i, (n, fn) in enumerate(cells):
        x, y = (14 + i * 110 if i < 3 else 66 + (i - 3) * 116), (10 if i < 3 else 118)
        s += g(x, y, .92, fn()) + t(x + 46, y + 92, n, 13, extra=BOLD)
    return svg(340, 212, 'Five people by their things: a straw hat, a magnifying glass over a dark doorway, a couch and notebook, an eyeshade at a ticket window, a stamp album', s, 4)


def beats():
    items = (('two levels?', m_levels), ('lost', m_roots), ('gaslight', m_gas), ('refused', m_window), ('old money', m_old), ('the letter', m_cover))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 8 + (i // 3) * 112
        s += f'<g data-step="{i + 1}">' + g(x, y, 1, fn()) + t(x + 50, y + 98, f'{i + 1}. {n}', 13, extra=BOLD) + '</g>'
    return svg(340, 222, 'The Third Level in six beats: two levels and a dashed third, roots under a station, a gaslight, a barred ticket window, an old banknote, an envelope', s)


def roots():
    s = tint('M84 44V30L120 12L156 30V44Z', .7, 2) + ''.join(p(f'M{x} 44V32', 1.6, col=BG) for x in (98, 109, 120, 131, 142)) + p('M4 46H236', 2.6)
    s += p('M100 46C98 70 64 66 40 92C30 104 18 106 8 120M64 74C58 88 62 96 54 112M40 92L48 104M140 46C146 66 176 66 200 84C214 96 226 98 234 112M180 72C178 88 188 96 184 110', 3.4)
    s += p('M118 46C118 78 108 92 116 116C120 128 122 134 120 146', 6, col=GOLD) + p('M78 146H162V186H78Z', 2, GOLD, .3, GOLD) + p('M92 186V166Q92 156 102 156T112 166V186M128 186V166Q128 156 138 156T148 166V186', 2, col='currentColor')
    s += t(120, 204, '1894', 14, extra=BOLD)
    s += t(6, 138, 'a hotel lobby', 12.5, 'start') + t(234, 130, 'an office block', 12.5, 'end')
    return svg(240, 204, 'Grand Central drawn as a tree: roots run to a hotel lobby and an office block, and one golden root goes down to 1894', s, 6)


def evidence():
    cells = (('gaslights', m_gas), ('spittoons', m_spit), ('eyeshade', m_shade), ('derby hats', m_derby), ('small engine', m_loco), ('The World', plain_paper))
    s = ''
    for i, (n, fn) in enumerate(cells):
        x, y = 12 + (i % 3) * 112, 8 + (i // 3) * 108
        s += g(x, y, .92, fn()) + t(x + 46, y + 92, n, 13, extra=BOLD)
    return svg(340, 214, 'Six things Charley saw: an open-flame gaslight, a brass spittoon, a clerk in an eyeshade, a derby hat over a handlebar moustache, a small engine with a funnel-shaped stack, a newspaper', s)


def street():
    s = p('M4 4H336V148H4Z', 0, SLATE, 1)
    for x, k in ((30, 1.25), (88, .9), (232, .9), (270, 1.25)):
        base = 128 if k > 1 else 104
        s += g(x if k > 1 else x, base, k, p('M0 0V-26L18-42L36-26V0Z', 1.4, '#55514a', 1, GREY) + p('M6-20H13V-11H6ZM23-20H30V-11H23Z', 0, GOLD, 1))
    s += p('M150 74H190L236 148H104Z', 0, '#4a463f', 1)
    for x0, y0, x1, y1, w in ((12, 146, 22, 18, 7), (328, 146, 318, 18, 7), (132, 100, 136, 44, 4), (208, 100, 204, 44, 4)):
        s += p(f'M{x0} {y0}Q{x0} {(y0 + y1) // 2} {x1} {y1}', w, col=GREY)
    s += p('M6 10H334V26Q300 52 262 32Q236 58 206 40Q170 60 134 40Q104 58 78 32Q40 52 6 26Z', 1.4, '#6d695f', 1, GREY)
    s += ''.join(disc(x, y, 2.2, 0, GOLD, 1) for x, y in ((62, 66), (104, 122), (126, 70), (160, 92), (178, 126), (216, 70), (232, 118), (286, 62), (152, 136), (196, 104)))
    return svg(340, 148, 'Galesburg on a summer evening: big frame houses with lit windows, trees meeting over the street like a roof, and golden fireflies', s, 4)


def bills():
    """Both notes to one scale: 7.375 by 3.125 inches and 6.14 by 2.61 inches, 34 units an inch."""
    k = 34
    w, h, a, b = 7.375 * k, 3.125 * k, 6.14 * k, 2.61 * k
    s = p(f'M8 8h{f(w)}v{f(h)}h{f(-w)}Z', 2, CREAM, 1, INK) + p(f'M14 14h{f(w - 12)}v{f(h - 12)}h{f(-w + 12)}Z', 1, col=INK)
    y = 8 + h - b
    s += p(f'M8 {f(y)}h{f(a)}v{f(b)}h{f(-a)}Z', 2.2, GOLD, .55, INK, DASH)
    s += t(112, 76, 'Charley’s bill', 14, col=INK, extra=BOLD)
    s += arrow(290, 36, 262, 36, 1.8) + t(294, 34, 'the', 12.5, 'start') + t(294, 49, 'money', 12.5, 'start') + t(294, 64, 'of 1894', 12.5, 'start')
    return svg(340, 122, 'Two banknotes to one scale, the dashed golden one of Charley’s time lying inside the larger note of 1894', s)


def post():
    s = t(40, 16, 'July 1894', 13, extra=BOLD) + t(290, 16, 'now', 13, extra=BOLD)
    s += house(16, 84, 1.3) + t(40, 103, 'Sam posts it', 12.5) + arrow(70, 60, 98, 60)
    s += g(104, 26, .78, m_album()) + t(146, 103, 'Granddad keeps it', 12.5)
    s += arrow(186, 60, 236, 60, 3, GOLD, ' stroke-dasharray="3 6"') + t(210, 48, 'years', 12.5, extra=HAND)
    s += g(246, 24, .86, m_cover()) + t(286, 103, 'Charley opens it', 12.5)
    return svg(340, 110, 'The road of the letter: Sam posts it in July 1894 to Granddad in the same town; it waits in his album for years; Charley opens it', s)


def couch():
    s = p('M4 6H236V136H4Z', 0, 'currentColor', .1, extra=' class="uf"') + p('M4 136H236', 2.4)
    s += p('M164 136V30H218V136Z', 1.8, GOLD, .85, INK) + p('M164 136L138 148V40L164 30Z', 1.8, 'currentColor', .55, extra=' class="uf"') + house(173, 134, .98, GOLD)
    s += p('M164 136H218L236 158H138Z', 0, GOLD, .4)
    s += tint('M16 100Q16 80 32 80Q44 80 46 100L118 106Q126 108 126 122H16Z', .6, 2) + p('M24 122V136M118 122V136', 3.6)
    s += p('M66 88L92 92L88 106L62 102Z', 1.4, CREAM, 1, INK) + p('M69 93L86 96M68 98L80 100', 1.2, col=INK) + p('M98 88L84 102', 2.6, col=GOLD)
    s += p('M22 20H92V56H22Z', 1.6, BG, 1) + t(57, 36, 'Dr Weiner', 12.5, extra=BOLD) + t(57, 50, 'away', 12.5, extra=HAND)
    return svg(240, 154, 'An empty couch with a notebook left on it. The door stands open on golden light and a small house. The sign says Dr Weiner, away', s, 4)


def witness():
    items = (('front page', plain_paper), ('letter', m_cover), ('Sam is gone', m_couch), ('coin dealer', m_old))
    s = disc(170, 92, 34, 2, GOLD, 1, INK) + g(148, 62, .44, m_hat()) + t(170, 114, 'Charley', 13, col=INK, extra=BOLD)
    for (n, fn), (x, y, a) in zip(items, ((8, 4, (92, 46, 138, 74)), (256, 4, (248, 46, 202, 74)), (8, 112, (92, 136, 138, 110)), (256, 112, (248, 136, 202, 110)))):
        s += g(x, y, .74, fn()) + t(x + 37, y + 74, n, 12.5, extra=BOLD) + arrow(*a)
    s += arrow(170, 130, 170, 170, 3.4, GOLD) + t(170, 190, 'us', 14, extra=BOLD)
    return svg(340, 194, 'Four proofs, a front page, a letter, a missing man and a coin dealer, all reach us through one man, Charley', s)


def postcard():
    s = p('M6 8H168V118H6Z', 2, CREAM, 1, INK) + p('M12 14H162V96H12Z', 0, '#e9dfc4', 1) + disc(134, 36, 12, 0, GOLD, 1) + p('M12 96V80Q60 70 162 84V96Z', 0, '#b9b08f', 1)
    s += g(46, 88, 1.15, p('M0 0V-26L18-42L36-26V0Z', 1.5, '#cdbf98', 1, INK) + p('M14 0V-14H22V0M6-22H12V-15H6ZM24-22H30V-15H24Z', 1.2, col=INK)) + p('M112 90V58', 3, col=INK) + disc(112, 50, 15, 1.4, '#a59b78', 1, INK)
    s += t(87, 112, 'Galesburg, 1894', 12.5, col=INK, extra=HAND)
    s += p('M180 30H336V140H180Z', 2, SLATE, 1, GREY) + t(258, 50, 'on the back', 12.5, col=GOLD, extra=HAND)
    for i, w in enumerate(('banks closing', 'men out of work', 'trains on strike', 'troops in Chicago')):
        s += t(258, 72 + i * 18, w, 13, col=CREAM)
    return svg(340, 144, 'A sunny postcard of Galesburg in 1894, and its dark back: banks closing, men out of work, trains on strike, troops in Chicago', s)


def lines():
    s = t(80, 18, 'The Third Level', 13, extra=BOLD) + t(258, 18, 'The Adventure', 13, extra=BOLD)
    s += p('M12 96H150', 3) + disc(26, 96, 5, 1.6, GOLD, 1) + disc(140, 96, 5, 1.6, BG, 1) + p('M138 86C120 36 48 36 29 84', 2.6, col=GOLD) + p('M27.5 74L28 86L39 80', 2.6, col=GOLD)
    s += t(28, 118, '1894', 12.5) + t(138, 118, 'now', 12.5) + t(82, 140, 'one line, a way back', 12.5, extra=HAND)
    s += p('M170 34V130', 1, extra=DASH) + p('M184 82H226L256 104H328', 3) + p('M226 82L256 54H328', 3, col=GOLD) + disc(226, 82, 5, 1.6, BG, 1) + arrow(304, 98, 304, 61, 2.4, 'currentColor', DASH)
    s += t(208, 66, '1761', 12.5) + t(291, 46, 'bullet misses', 12.5) + t(291, 122, 'bullet hits', 12.5) + t(256, 140, 'one line that forks', 12.5, extra=HAND)
    return svg(340, 142, 'Two diagrams of time. The Third Level: a single line with a golden way back from now to 1894. The Adventure: a line that forks in 1761, where a bullet hits or misses', s, 4)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (crossings, people, beats, roots, evidence, street, bills, post, couch, witness, postcard, lines):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
