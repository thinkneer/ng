"""Drawings for Class 12 English Core, Indigo (CLAUDE.md §4c).
python3 scripts/art/indigo.py <out folder> writes trail, swindle, receipt, crowd, pairs, column, prop, lamps, order, doses,
beats, people and sari .svg. Shared helpers come from last-lesson.py and lost-spring.py."""
import importlib, math, os, sys
from shapely.geometry import Polygon
from ink import f, hatch

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
GOLD, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD = ' font-weight="700"'
PAPER = '#fbf6e8'
HAND = ' font-family="Georgia, serif" font-style="italic"'


# ---- people and small things ----

def turban(k=1, col='currentColor', op=.85):
    return g(0, 0, k, p('M-11 1C-14-8-8-14 1-13C10-13 14-7 11 1Q0-4-11 1Z', 1.1, col, op) + p('M-9-3Q0-10 9-9M-6 0Q3-6 11-4', .8, col='var(--bg, #fff)' if col == 'currentColor' else INK))


def man(coat=.4, wrap='currentColor', stoop=0):
    """Standing in turban, long shirt and dhoti; feet at (0, 0), about 104 high."""
    s = tint('M-13-46C-15-28-13-14-10-6H-1L1-28L4-6H12C14-16 15-30 13-46Z', .1, 1.4) + p('M-7-40Q-4-24-6-8M7-40Q6-24 8-8', .8)
    s += p('M-10-2h-5M8-2h7', 3)
    s += tint('M-12-80C-18-72-19-56-17-36Q0-31 17-36C19-56 18-72 12-80Q0-85-12-80Z', coat, 1.6) + p('M0-81V-58', 1)
    s += disc(0, -91, 8.6, 1.3, 'currentColor', .16) + g(0, -94, 1, turban(1, wrap, .95 if wrap == GOLD else .85))
    return s


def topi():
    """A planter's sun helmet, brim centre at (0, 0)."""
    s = p('M-26 3C-20-4-16-5-15-8C-13-26 13-26 15-8C16-5 20-4 26 3C14 9-14 9-26 3Z', 1.4, 'currentColor', .8)
    return s + p('M-15-7Q0-1 15-7', 3, col=GOLD) + disc(0, -23, 2.2, 1, 'currentColor', .8)


def lamp(k=1, lit=True):
    """A clay lamp, foot at (0, 0)."""
    s = tint('M-15-11Q0-6 17-13C15-3 7 0 0 0S-12-3-15-11Z', .55, 1.4 / max(k, .5))
    if lit:
        s += p('M16-14C10-20 14-27 17-33C21-27 24-20 18-14Z', 1.1 / max(k, .5), GOLD, 1)
    return g(0, 0, k, s)


def sprig():
    """An indigo shoot, foot at (0, 0), about 44 high."""
    s = p('M0 0C-1-14 2-28 0-44', 1.6)
    for y, d in ((-10, 1), (-14, -1), (-22, 1), (-26, -1), (-34, 1), (-37, -1)):
        s += tint(f'M0 {y}q{7 * d}-9 {16 * d}-8q{-3 * d} 9 {-16 * d} 8Z', .7, .9)
    return s + tint('M0-42q-5-6 0-12q5 6 0 12Z', .7, .9)


def flask():
    """A chemist's flask of blue dye, foot at (0, 0), 56 high."""
    s = p('M-6-56V-36L-22-6Q-24 0-18 0H18Q24 0 22-6L6-36V-56M-9-56H9', 1.8)
    return s + p('M-14-21H14L22-6Q24 0 18 0H-18Q-24 0-22-6Z', 0, 'currentColor', .75, extra=' class="uf"') + disc(-4, -10, 2, 0, '#fff', .8) + disc(6, -15, 1.6, 0, '#fff', .8)


def coin(x, y, r=7):
    return disc(x, y, r, 1.4, GOLD, 1) + disc(x, y, r * .55, .9, col=INK)


def sheet(x, y, w, h, body='', a=0):
    s = p(f'M0 0H{w}V{h}H0Z', 1.7, PAPER, 1) + body
    return f'<g transform="translate({x} {y}) rotate({a})">{s}</g>'


def lines(x, y, w, n, dy=8, col=INK):
    return p(''.join(f'M{x} {y + i * dy}h{w if i < n - 1 else w * .6:g}' for i in range(n)), 1, col=col)


# ---- motifs, 100 wide and about 80 high ----

def foot(x, y, a):
    return f'<g transform="translate({x} {y}) rotate({a})">' + p('M-4 7C-6 1-5-5-1-7C4-8 6-3 4 1C3 4 4 7 2 9C0 11-3 10-4 7Z', 0, 'currentColor', .8, extra=' class="uf"') + ''.join(disc(x1, y1, 1.2, 0, 'currentColor', 1) for x1, y1 in ((-4, -10), (0, -11.5), (4, -9.5))) + '</g>'


def m_trail():
    s = ''.join(foot(*q) for q in ((10, 70, 60), (24, 54, 50), (42, 58, 62), (52, 40, 40), (70, 42, 50), (76, 24, 30)))
    return s + p('M92 4C99 4 99 14 92 21C85 14 85 4 92 4Z', 1.2, GOLD, 1)


def m_plot():
    s = ''
    for i in range(20):
        x, y = 4 + (i % 5) * 18.6, 4 + (i // 5) * 18
        blue = i in (15, 16, 17)
        s += p(f'M{f(x)} {y}h17v16.500h-17Z', 1, 'currentColor', .85 if blue else .08, extra=' class="uf"' if blue else '')
    return s + p('M2 56.500H60V76H2Z', 2.4, col=GOLD)


def m_receipt():
    return sheet(18, 2, 62, 74, lines(9, 12, 44, 4) + p('M8 46H54', 1, col=INK, extra=DASH) + p('M10 60l8-7l5 8l9-9l5 7l12-6', 1.8, col=INK) + p('M9 68H53', 2.4, col=GOLD), 4) + p('M92 24L66 60l-3 7l6-4L96 28Z', 1.2, 'currentColor', .85)


def m_crowd():
    s = p('M22 34L50 14L78 34ZM26 34V56M38 34V56M50 34V56M62 34V56M74 34V56', 2)
    for j, (y, n, k) in enumerate(((54, 9, .5), (65, 7, .66), (79, 6, .84))):
        for i in range(n):
            x = (i + .5 + .25 * (j % 2)) * 100 / n
            s += g(x, y, k, disc(0, 4, 8, 1.4, 'currentColor', .35) + turban(1, 'currentColor', .9))
    return s


def m_column():
    s = p('M14 78H86', 3) + tint('M32 60H68V76H32Z', .3, 1.6) + tint('M32 26H68V42H32Z', .3, 1.6) + tint('M32 43H68V59H32Z', .1, 1.4)
    s = p('M14 78H86', 3) + tint('M32 60H68V76H32Z', .3, 1.6) + f'<g transform="rotate(9 50 44)">' + tint('M31 24H67V40H31ZM31 41H67V57H31Z', .3, 1.6) + g(53, 17, .8, topi()) + '</g>'
    return s + p('M74 47H96V60H74Z', 1.6, GOLD, 1)


def m_lantern():
    s = p('M38 14Q50-4 62 14', 2) + p('M34 16H66L62 24H38ZM34 66H66V74H34Z', 1.4, 'currentColor', .85) + p('M38 24L34 66M62 24L66 66', 1.8)
    return s + p('M50 60C40 52 46 42 51 32C57 42 60 52 50 60Z', 1.2, GOLD, 1) + p('M20 34l-10-5M18 46H6M80 34l10-5M82 46H94', 1.6, col=GOLD)


def m_purse():
    s = tint('M6 40H52V76H6Z', .35, 1.8) + p('M6 48H52M14 40V76', 1.2) + t(33, 66, 'LAW', 12, extra=BOLD)
    s += tint('M66 34C54 46 52 74 66 77H86C100 74 98 46 86 34Z', .5, 1.8) + p('M66 34q10 5 20 0M66 34l-5-10l10 4l5-6l5 6l10-4l-5 10', 1.6)
    return s + coin(76, 56, 8) + coin(56, 20, 6) + coin(40, 28, 6)


def m_pail():
    """Broom and pail: Kasturbai's lessons in cleanliness."""
    s = tint('M10 40H54L48 76H16Z', .4, 1.8) + p('M10 40Q32 6 54 40', 1.8) + p('M10 40Q32 49 54 40', 1.3)
    s += p('M92 2L78 44', 3.4) + p('M72 42L86 46L84 78L50 72Z', 1.4, GOLD, 1)
    return s + p('M75 50L60 70M79 51L69 73M82 52L77 75', 1.1, col=INK)


def m_ship():
    s = tint('M6 52H94L82 70H18Z', .5, 1.8) + p('M22 52V40H74V52', 1.8) + p('M38 40V18H50V40Z', 1.6, 'currentColor', .8) + p('M38 24H50', 3, col=GOLD)
    s += p('M44 14C40 4 26 8 20 2', 1.6) + ''.join(disc(x, 46, 1.8, 1, 'currentColor', .8) for x in (30, 58, 66))
    return s + p('M0 72q8-6 16 0t16 0t16 0t16 0t16 0t16 0', 1.8)


def m_school():
    s = p('M14 10H86V58H14Z', 3, ll.SLATE) + t(50, 32, 'a  b  c', 15, col='#fff') + t(50, 50, '1  2  3', 15, col=GOLD)
    return s + p('M8 74H92M20 60l-6 14M80 60l6 14', 2.4)


# ---- figures ----

def trail():
    X, Y = lambda lon: 22 + (lon - 72) * 17.2, lambda lat: 128 + (27 - lat) * 18
    P = {'luc': (80.95, 26.85), 'caw': (80.35, 26.45), 'ahm': (72.58, 23.02), 'cal': (88.36, 22.57), 'pat': (85.14, 25.6)}
    q = {k: (X(a), Y(b)) for k, (a, b) in P.items()}
    s = ''
    for a, b, bend in (('luc', 'caw', 0), ('caw', 'ahm', 14), ('ahm', 'cal', -6), ('cal', 'pat', 12)):
        (x0, y0), (x1, y1) = q[a], q[b]
        s += p(f'M{f(x0)} {f(y0)}Q{f((x0 + x1) / 2)} {f((y0 + y1) / 2 + bend)} {f(x1)} {f(y1)}', 2.4, col=GOLD, extra=' stroke-dasharray="1 5"')
    for x, y in q.values():
        s += disc(x, y, 5, 1.5, GOLD, 1)
    x, y = q['luc']; s += t(x - 4, y - 10, '1. Lucknow', 13, 'end', extra=BOLD)
    x, y = q['caw']; s += t(x - 10, y + 2, '2. Cawnpore', 13, 'end')
    x, y = q['ahm']; s += t(x - 20, y + 23, '3. the ashram, Ahmedabad', 13, 'start')
    x, y = q['cal']; s += t(x + 18, y + 23, '4. Calcutta', 13, 'end', extra=BOLD)
    # Bihar, larger
    s += p('M196 6H336V108H196Z', 1.6, 'currentColor', .05) + p(f'M196 108L{f(q["pat"][0] - 6)} {f(q["pat"][1] - 6)}M336 108L{f(q["pat"][0] + 6)} {f(q["pat"][1] - 5)}', .9, extra=DASH)
    IX, IY = lambda lon: 212 + (lon - 84.8) * 48, lambda lat: 38 + (26.65 - lat) * 52
    b = [(IX(85.14), IY(25.6)), (IX(85.39), IY(26.12)), (IX(84.92), IY(26.65))]
    s += p('M' + 'L'.join(f'{f(a)} {f(c)}' for a, c in b), 2.4, col=GOLD, extra=' stroke-dasharray="1 5"')
    s += p('M204 24l8-9l6 6l9-11l9 11l7-8l9 11l8-7l8 7', 1.4)
    for (a, c), n in zip(b, ('5. Patna', '6. Muzzafarpur', '7. Motihari')):
        s += disc(a, c, 5, 1.5, GOLD, 1) + t(a + 9, c + 4, n, 12, 'start')
    return svg(340, 236, 'The road to Champaran: Lucknow, Cawnpore, Ahmedabad, Calcutta, then, in a larger box, Patna, Muzzafarpur and Motihari near the hills', s, 0)


def swindle():
    s = ''
    # 1 the plot
    for i in range(20):
        x, y = 8 + (i % 5) * 18, 20 + (i // 5) * 18
        blue = i in (15, 16, 17)
        s += p(f'M{x} {y}h16.500v16.500h-16.500Z', 1, 'currentColor', .85 if blue else .08, extra=' class="uf"' if blue else '')
    s += p('M6 72H63V92H6Z', 2.4, col=GOLD) + g(35, 71, .5, sprig())
    s += t(52, 114, '1. the clause', 13, extra=BOLD) + t(52, 130, '3 plots in 20', 12.5)
    # 2 the flask
    s += g(170, 90, 1.12, flask()) + t(170, 18, 'Germany', 12.5) + t(170, 114, '2. the news', 13, extra=BOLD) + t(170, 130, 'dye from a factory', 12.5)
    # 3 paying to be free
    s += p('M236 92H332', 1.6) + g(254, 92, .66, man()) + g(312, 92, .66, tint('M-14-80C-20-70-20-50-18-34H18C20-50 20-70 14-80Z', .55, 1.8) + p('M-8-34V-2M8-34V-2', 6) + disc(0, -89, 8.6, 1.4, 'currentColor', .1) + g(0, -96, .62, topi()))
    s += coin(276, 62, 6) + coin(287, 55, 6) + p('M268 76H297M297 76l-7-4M297 76l-7 4', 1.8)
    s += t(284, 114, '3. the swindle', 13, extra=BOLD) + t(284, 130, 'pay to be let off', 12.5)
    return svg(340, 134, 'Three steps: three plots of twenty under indigo; a flask of dye from Germany; a peasant hands coins to a planter to be let off', s, 2)


def receipt():
    s = sheet(34, 10, 172, 92, t(86, 24, 'NOTICE', 15, col=INK, extra=BOLD) + t(86, 48, 'Leave Champaran', 14, col=INK) + t(86, 68, 'at once', 14, col=INK) + p('M58 80h56', 1, col=INK), -2)
    s += sheet(44, 104, 160, 62, t(12, 20, 'received', 12.5, 'start', col=INK) + t(80, 44, 'I will disobey.', 19, col=INK, extra=HAND + BOLD) + p('M18 53Q60 48 142 52', 3, col=GOLD), 2)
    s += p('M226 78L190 132l-4 10l9-6L234 84Z', 1.5, 'currentColor', .85) + p('M186 142l4-3', 1.6, col=GOLD)
    return svg(240, 176, 'An official notice to leave Champaran; on the receipt below it Gandhi has written that he will disobey', s)


def crowd():
    s = p('M4 88H336', 1.2)
    s += tint('M110 44L170 12L230 44Z', .2, 2) + p('M118 44V84M138 44V84M202 44V84M222 44V84M104 86H236', 3) + p('M156 86V56H184V86', 1.6)
    for x in (128, 212):
        s += g(x, 84, .3, disc(0, -86, 10, 3, 'currentColor', .1) + p('M-14-74H14V-30H-14Z', 3, 'currentColor', .8) + p('M-8-30V0M8-30V0', 7) + g(0, -92, .7, topi()))
    s += g(170, 118, .66, man(.18, GOLD)) + tint('M178 62L193 46L198 50L183 70Z', .18, 1.3) + disc(197, 46, 3.4, 1.2, 'currentColor', .16)
    for j, (y, n, k) in enumerate(((104, 17, .56), (120, 14, .7), (140, 11, .9), (165, 9, 1.14))):
        for i in range(n):
            x = 8 + (i + .5 + (.14 if j % 2 else -.1)) * 324 / n
            if j < 2 and abs(x - 170) < 26:
                continue
            tone = (.9, .55, .75)[(i * 2 + j) % 3]
            s += g(x, y, k, p('M-15 22C-15 12-8 10 0 10S15 12 15 22Z', 1, 'currentColor', .3, extra=' class="uf"') + disc(0, 4, 8, 1.2, 'var(--bg, #fff)', 1) + disc(0, 4, 8, 1.2, 'currentColor', .22) + turban(1, 'currentColor', tone))
    return svg(340, 184, 'Thousands of peasants in turbans fill the space round the courthouse; two officials stand at the pillars; Gandhi, in the middle, helps to keep order', s, 6)


def pairs():
    s = sheet(12, 10, 128, 152, t(64, 22, 'to court arrest', 13, col=INK, extra=HAND) + ''.join(
        t(18, 54 + i * 36, f'{i + 1}.', 14, col=INK, extra=BOLD) + ''.join(p(f'M{48 + j * 38 - 13} {64 + i * 36}C{48 + j * 38 - 13} {53 + i * 36} {48 + j * 38 - 6} {51 + i * 36} {48 + j * 38} {51 + i * 36}S{48 + j * 38 + 13} {53 + i * 36} {48 + j * 38 + 13} {64 + i * 36}Z', 1.2, INK, .55, col=INK) + f'<circle cx="{48 + j * 38}" cy="{44 + i * 36}" r="6.500" fill="{INK}" fill-opacity=".25" stroke="{INK}" stroke-width="1.2"/>' for j in (0, 1))
        for i in range(3)), -2)
    s += tint('M172 30H230V160H172Z', .28, 2.4) + p('M182 42H220V84H182Z', 1.4, 'var(--bg, #fff)', 1) + p('M191 42V84M201 42V84M211 42V84', 2.6) + disc(180, 104, 3.4, 1.3, GOLD, 1)
    s += p('M146 96H166M166 96l-8-6M166 96l-8 6', 2.6, col=GOLD) + p('M160 162H238', 2)
    return svg(240, 170, 'A list on paper: three numbered pairs of lawyers, with an arrow to a prison door', s)


def column():
    """A column of four blocks; one quarter comes out and the prestige slides off."""
    s = p('M40 172H222', 3) + tint('M92 138H152V170H92Z', .3, 1.8)
    s += '<g transform="rotate(11 122 122)">' + tint('M90 72H150V103H90ZM90 104H150V135H90ZM90 40H150V71H90Z', .3, 1.8) + g(126, 32, 1.3, topi()) + '</g>'
    s += p('M176 138H222V170H176Z', 1.8, GOLD, 1) + t(199, 159, '25%', 14, col=INK, extra=BOLD) + p('M156 154H172M172 154l-6-4M172 154l-6 4', 1.8)
    s += t(26, 40, 'prestige', 13, 'start', extra=BOLD) + p('M80 36L108 28', 1) + t(12, 112, 'all the', 12.5, 'start') + t(12, 127, 'money', 12.5, 'start') + p('M52 118H84', 1)
    return svg(240, 184, 'A tall column of four blocks. One block, twenty-five per cent, has come out; the column leans and the planter’s sun helmet slides off the top', s, -7)


def prop():
    s = p('M8 162H232M120 20V162', 1.4) + p('M120 20V162', 1, extra=DASH)
    s = p('M8 162H232', 1.8) + p('M120 26V158', 1, extra=DASH)
    s += '<g transform="rotate(16 44 160)">' + g(44, 160, 1.12, man()) + '</g>' + p('M101 160L84 80M74 84L95 77', 4.4, col=GOLD)
    s += g(180, 160, 1.12, man(.4, GOLD)) + p('M166 160h-8M194 160h8', 3)
    s += t(58, 22, 'on a prop', 13.5, extra=BOLD) + t(180, 22, 'on his own feet', 13.5, extra=BOLD)
    return svg(240, 160, 'Left: a man leans on a prop. Right: the same man stands straight on his own feet', s, 8)


def lamps():
    s = ''
    cells = ((60, 78), (170, 78), (280, 78), (60, 206), (170, 206), (280, 206))
    names = (('1. Shukla', 'will not go away'), ('2. the teacher', 'gives a room'), ('3. Gandhi', 'will not leave'), ('4. the crowd', 'comes out'), ('5. the lawyers', 'choose jail'), ('6. ten thousand', 'speak'))
    s += p('M84 64H140M196 64H250M280 116V122Q280 130 270 130H70Q60 130 60 138V150M84 192H140M200 192H246', 1.8, col=GOLD, extra=' stroke-dasharray="1 6"')
    pic = [lamp(1.15), p('M-25-52L0-68L25-52M-19-52V0M19-52V0M-25 0H25', 2) + g(-2, -4, .86, lamp()), g(-22, -54, .62, sheet(0, 0, 62, 60, lines(9, 14, 44, 3) + p('M8 48H54', 5, col=GOLD))) + g(8, 0, 1.05, lamp())]
    c = ''.join(g(x, y, .5, lamp()) for y, xs in ((-30, (-18, 0, 18)), (-15, (-28, -10, 8, 26)), (0, (-34, -16, 2, 20, 36))) for x in xs)
    d = ''.join(g(x, y, .62, lamp()) for y in (-26, 0) for x in (-26, -8, 14, 32)) if False else ''.join(g(x, y, .72, lamp()) for y in (-28, 0) for x in (-16, 12))
    e = ''.join(disc(x + (y % 2) * 3.5, y * 7 - 44, 1.7, .4, GOLD, 1) for y in range(7) for x in range(-34, 35, 7))
    for i, ((x, y), (a, b)) in enumerate(zip(cells, names)):
        s += g(x, y, 1, (pic + [c, d, e])[i]) + t(x, y + 18, a, 12.5, extra=BOLD) + t(x, y + 33, b, 12.5)
    return svg(340, 242, 'Six lamps, each lit from the one before: Shukla, the teacher, Gandhi, the crowd, the lawyers, ten thousand peasants', s, 4)


def order():
    told = ('Sevagram, 1942', 'Lucknow, 1916', 'the court', 'the refund', 'Andrews leaves')
    real = ('Lucknow, 1916', 'the court', 'Andrews leaves', 'the refund', 'Sevagram, 1942')
    s = t(66, 18, 'as Fischer tells it', 13, extra=BOLD) + t(274, 18, 'as it happened', 13, extra=BOLD)
    for i, n in enumerate(told):
        j = real.index(n)
        y0, y1 = 48 + i * 32, 48 + j * 32
        gold = n[0] in 'SA'
        s += p(f'M136 {y0}C166 {y0} 174 {y1} 204 {y1}', 3 if gold else 1.4, col=GOLD if gold else 'currentColor')
        s += disc(136, y0, 3.6, 1.2, GOLD if gold else 'currentColor', 1) + disc(204, y1, 3.6, 1.2, GOLD if gold else 'currentColor', 1)
        s += t(128, y0 + 4, n, 12.5, 'end', extra=BOLD if gold else '')
    for j, n in enumerate(real):
        s += t(212, 52 + j * 32, n, 12.5, 'start', extra=BOLD if n[0] in 'SA' else '')
    return svg(340, 190, 'Two lists joined by lines. Fischer begins with the talk of 1942, which happened last, and ends with Andrews, who left early', s, 4)


def doses():
    def bottle(x, y, name, gold=False):
        b = p('M-9-44H9V-36C16-34 18-28 18-22V0H-18V-22C-18-28-16-34-9-36Z', 1.7, GOLD if gold else 'currentColor', 1 if gold else .2) + p('M-7-52H7V-45H-7Z', 1.2, 'currentColor', .85)
        return g(x, y, 1, b) + (t(x, y + 15, name, 12.5, extra=BOLD) if name else '')
    s = ''
    for i, (sign, other) in enumerate((('coated tongue', None), ('malaria fever', 'quinine'), ('skin eruptions', 'ointment'))):
        x = 57 + i * 113
        s += t(x, 20, sign, 13) + p(f'M{x} 27V36M{x} 36l-4-4M{x} 36l4-4', 1.4)
        if other:
            s += bottle(x - 23, 98, '') + bottle(x + 23, 98, '', True) + t(x - 27, 114, other, 12) + t(x, 80, '+', 16, extra=BOLD)
        else:
            s += bottle(x, 98, '', True)
    s += p('M66 122V130H303V104M194 130V104', 1.4, col=GOLD) + t(190, 146, 'castor oil every time', 13, extra=BOLD)
    s = s.replace('M66 122V130H303V104M194 130V104', 'M57 104V130H306V104M193 104V130')
    return svg(340, 146, 'Three complaints and their doses: coated tongue, castor oil; malaria, quinine and castor oil; skin eruptions, ointment and castor oil', s, 6)


def beats():
    items = (('Shukla follows', m_trail), ('3 plots in 20', m_plot), ('“disobey”', m_receipt), ('the crowd', m_crowd), ('25 per cent', m_column), ('schools', m_school))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'Indigo in six beats: footprints, a plot with three blue squares, a signed receipt, a crowd at a courthouse, a leaning column, a school slate', s)


def people():
    s = ''
    cells = ((14, m_trail, 'Rajkumar Shukla'), (126, m_receipt, 'Gandhi'), (234, m_lantern, 'the hosts'), (14, m_purse, 'the lawyers'), (126, m_pail, 'Kasturbai'), (234, m_ship, 'C. F. Andrews'))
    for i, (x, fn, name) in enumerate(cells):
        y = 20 if i < 3 else 146
        s += f'<g transform="translate({x} {y})">{g(0, 0, .92, fn())}</g>' + t(x + 46, y + 98, name, 12.5, extra=BOLD)
    return svg(340, 254, 'Six by their things: footprints, a signed receipt, a station lantern at midnight, a law book and a purse, one sari on a line, a steamship', s)


def woman():
    """In her one sari; feet at (0, 0), about 100 high."""
    s = tint('M-13-72C-18-50-18-22-20 0H20C18-24 18-50 13-72Q0-78-13-72Z', .3, 1.7)
    s += p('M-12-70C-2-52 10-40 19-30M-6-74C4-58 12-50 18-44', 1.1) + p('M-20-4Q0 1 20-4', 4, col=GOLD) + p('M-2-30L-6-6M8-28L10-6', .8)
    s += disc(0, -86, 9, 1.3, 'currentColor', .16) + tint('M-13-68C-16-88-10-99 1-99C13-98 16-86 13-68C10-76 10-86 6-91C2-94-4-93-7-88C-9-82-9-76-13-68Z', .42, 1.5)
    return s


def sari():
    s = p('M20 162V66L120 22L220 66V162', 2.2) + hatch(Polygon([(20, 66), (120, 22), (220, 66), (206, 66), (120, 32), (34, 66)]), 60, 4.5, .6) + p('M10 164H230', 1.8)
    s += g(72, 162, 1.02, woman()) + p('M116 84Q160 92 206 84', 1.6)
    s += p('M120 112H210V160H120Z', 1.5, extra=DASH) + t(165, 134, 'no box,', 12.5) + t(165, 150, 'no cupboard', 11.5)
    return svg(240, 156, 'Inside a hut: a woman in the one sari she owns, an empty clothes line, and a dashed outline where a box should be', s, 14)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (trail, swindle, receipt, crowd, pairs, column, prop, lamps, order, doses, beats, people, sari):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
