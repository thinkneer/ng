"""Drawings for Class 12 English Core, Poets and Pancakes (CLAUDE.md §4c).
python3 scripts/art/pancakes.py <out folder> writes paint, chain, room, ladder, cubicle, rat, replay, pegs, sunrise, talk,
clues, beats and people .svg. Shared helpers come from last-lesson.py, lost-spring.py and indigo.py."""
import importlib, math, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
GOLD, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, PAPER, HAND, head, sheet, lines = ig.BOLD, ig.PAPER, ig.HAND, ll.head, ig.sheet, ig.lines
BG = 'var(--bg, #fff)'


def oval(x, y, rx, ry, w=1.4, fill='none', op=None, col='currentColor'):
    o = f' fill-opacity="{op}"' if op is not None else ''
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{o} stroke="{col}" stroke-width="{w}"/>'


# ---- motifs, about 100 wide and 80 high ----

def m_tin():
    """An open tin of cake make-up with its sponge."""
    s = tint('M14 52V66C14 82 86 82 86 66V52Z', .5, 1.7) + oval(50, 52, 36, 12, 1.7, GOLD, 1) + p('M28 50Q44 44 64 48', 1.2, col=INK)
    s += f'<g transform="rotate(-14 60 24)">' + oval(60, 24, 32, 17, 1.8, BG, 1) + oval(60, 24, 26, 13, 1.1, 'currentColor', .12) + '</g>'
    return s + tint('M4 40q-4-12 8-14q12-1 11 10q0 9-9 10q-8 0-10-6Z', .3, 1.3)


def m_pot():
    """The giant vessel and the brush."""
    s = tint('M18 40C16 62 24 78 34 78H70C80 78 88 62 86 40Z', .55, 1.8) + oval(52, 40, 34, 9, 1.7, GOLD, 1)
    s += p('M62 40L82 4', 4) + p('M56 48L66 32L74 36L68 52Z', 1.3, 'currentColor', .85) + p('M28 49q2 14 0 18q-3-4 0-18Z', 1, GOLD, 1)
    return s


def m_clap():
    s = tint('M10 34H90V78H10Z', .18, 1.9) + t(50, 62, '4 + 14', 17, extra=BOLD)
    s += '<g transform="rotate(-13 10 32)">' + p('M10 18H90V32H10Z', 1.6, 'currentColor', .85) + ''.join(p(f'M{x} 18h10l-8 14h-10Z', 0, GOLD, 1) for x in (24, 46, 68)) + '</g>'
    return s


def m_reel():
    s = tint('M6 26H94V78H6Z', .28, 1.8)
    for x in (30, 70):
        s += disc(x, 44, 14, 1.6, BG, 1) + ''.join(disc(x + 7.5 * math.cos(a), 44 + 7.5 * math.sin(a), 3.2, 1, 'currentColor', .6) for a in (.5, 2.6, 4.7)) + disc(x, 44, 2, 0, 'currentColor', 1)
    s += p('M22 56L40 67H60L78 56', 1.2) + p('M43 63H57V72H43Z', 1.3, GOLD, 1)
    return s + p('M4 14l7-10l7 14l7-16l7 18l7-14l7 9', 1.8, col=GOLD)


def m_sun():
    s = p('M6 8H94V64H6Z', 1.6, BG, 1) + p('M28 64A22 22 0 0 1 72 64Z', 1.2, GOLD, 1)
    s += ''.join(p(f'M{f(50 + 28 * math.cos(a))} {f(64 - 28 * math.sin(a))}L{f(50 + 38 * math.cos(a))} {f(64 - 38 * math.sin(a))}', 1.8, col=GOLD) for a in (.35, .85, 1.57, 2.29, 2.79))
    s += p('M6 8C12 26 10 48 4 64M94 8C88 26 90 48 96 64', 2.2) + p('M0 64H100L94 78H6Z', 1.6, 'currentColor', .3)
    return s


def m_books():
    s = ''
    for i, (x, y) in enumerate(((12, 66), (16, 54), (10, 42))):
        s += tint(f'M{x} {y}h74v11h-74Z', .5 - .12 * i, 1.4) + p(f'M{x + 60} {y + 3}h10M{x + 60} {y + 7}h10', .8)
    s += f'<g transform="rotate(-9 50 26)">' + p('M20 8H80V38H20Z', 1.6, GOLD, 1) + t(50, 27.500, '50 paise', 13, col=INK, extra=BOLD) + '</g>'
    return s


def m_clip():
    """A newspaper with a hole in it, and the scissors."""
    s = sheet(4, 14, 62, 60, p('M7 8H40', 3.4, col=INK) + lines(7, 17, 22, 5, 8) + p('M35 16H55V42H35Z', 1.3, 'currentColor', .35, extra=DASH), -5)
    s += p('M62 60L92 14M80 62L62 12', 2.8) + disc(60, 68, 7, 2.4) + disc(84, 69, 7, 2.4) + disc(74, 43, 1.8, 0, GOLD, 1)
    return s + sheet(72, 2, 22, 24, lines(4, 7, 14, 3, 6), 12)


def m_tie():
    """The lawyer: coat, white shirt, gold tie."""
    s = tint('M4 78C6 40 22 26 38 22H62C78 26 94 40 96 78Z', .6, 1.8) + p('M37 21L50 58L63 21Q50 27 37 21Z', 1.3, BG, 1)
    s += p('M37 21L30 34L50 60L70 34L63 21', 1.5) + p('M46 26H54L56 32L52 37L56 60L50 70L44 60L48 37L44 32Z', 1.2, GOLD, 1)
    return s + disc(38, 72, 1.7, 0, 'currentColor', 1) + p('M37 21q1-9 5-12h16q4 3 5 12', 1.5)


def m_chair():
    """The Boss: a big empty chair and his weekly."""
    s = tint('M26 6Q50-4 74 6V46H26Z', .5, 1.8) + tint('M20 46H80V60H20Z', .7, 1.6) + p('M22 60V80M78 60V80M14 34H26V48H14M86 34H74V48H86', 2.6)
    return s + sheet(36, 14, 28, 34, p('M4 7H24', 3, GOLD, 1, GOLD) + lines(5, 14, 18, 3, 6), -6)


def m_mic():
    s = tint('M38 4Q50-4 62 4V32Q50 42 38 32Z', .6, 1.6) + p('M39 12H61M38 20H62M39 28H61', 1, col=GOLD) + p('M30 22V30Q32 46 50 46T70 30V22M50 46V76M32 78H68', 2.2)
    return s + t(14, 30, '?', 26, col=GOLD, extra=BOLD) + t(88, 54, '?', 26, col=GOLD, extra=BOLD)


# ---- figures ----

def paint():
    cells = (('office “boy”', 'in his forties', m_pot), ('idle clerk', 'knows the most', m_clip), ('Story Dept.', 'the real No. 2', m_clap),
             ('legal adviser', '“the opposite”', m_tie), ('a circus', 'a political army', m_sun), ('a poet', 'an ex-communist', m_books))
    s = ''
    for i, (label, truth, fn) in enumerate(cells):
        x, y = 58 + (i % 3) * 112, 6 + (i // 3) * 132
        s += p(f'M{x - 48} {y + 60}V{y + 82}C{x - 48} {y + 94} {x + 48} {y + 94} {x + 48} {y + 82}V{y + 60}Z', 1.7, PAPER, 1) + oval(x, y + 60, 48, 7, 1.7, GOLD, 1) + g(x - 32, y + 4, .64, fn())
        s += t(x, y + 82, label, 12.5, col=INK) + t(x, y + 111, truth, 12.5, extra=BOLD)
    return svg(340, 256, 'Six tins of make-up. The label on each says one thing, and what comes out of the tin says another', s, 0)


def chain():
    rows = (('make-up', 'office boy', 'Subbu', 'the lawyer'), ('the poets', 'communism', 'MRA plays', 'the visitor'), ('prose', 'Encounter', 'the book'))
    s, n = '', 0
    pos = []
    for r, names in enumerate(rows):
        for c, name in enumerate(names):
            x = 46 + (c if r != 1 else 3 - c) * 83
            y = 26 + r * 66
            pos.append((x, y, name))
    for (x0, y0, _), (x1, y1, _) in zip(pos, pos[1:]):
        if y0 == y1:
            s += oval((x0 + x1) / 2, y0, 19, 7.5, 3.4, col=GOLD)
        else:
            s += p(f'M{x0 + (24 if x0 > 170 else -24)} {y0 + 6}C{x0 + (46 if x0 > 170 else -44)} {y0 + 22} {x0 + (46 if x0 > 170 else -44)} {y1 - 22} {x0 + (24 if x0 > 170 else -24)} {y1 - 6}', 3.4, col=GOLD)
    for i, (x, y, name) in enumerate(pos):
        last = i == len(pos) - 1
        s += oval(x, y, 26, 15, 3, GOLD if last else BG, 1) + ('' if last else oval(x, y, 26, 15, 0, 'currentColor', .14)) + t(x, y + 5, str(i + 1), 14, col=INK if last else 'currentColor', extra=BOLD) + t(x, y + 31, name, 12.5)
    return svg(340, 196, 'A chain of eleven links that runs right, then left, then right: make-up, office boy, Subbu, the lawyer, the poets, communism, the MRA plays, the visitor from England, prose-writing, Encounter, and the book The God That Failed', s, 2)


def monster(k=1):
    s = p('M-25-6C-26-32 26-32 25-6C25 14 12 28 0 28S-25 14-25-6Z', 1.6, 'currentColor', .8, extra=' class="uf"')
    s += p('M-26-8C-28-38 28-38 26-8C22-20 12-22 0-22S-22-20-26-8Z', 1, 'currentColor', .9)
    s += p('M-17-7l12 3M17-7l-12 3', 3, col='#fff') + oval(-10, 1, 4.5, 2.6, 0, '#fff', 1) + oval(10, 1, 4.500, 2.6, 0, '#fff', 1) + disc(-10, 1, 1.5, 0, INK, 1) + disc(10, 1, 1.5, 0, INK, 1)
    return g(0, 0, k, s + p('M-10 16Q0 10 10 16Q0 22-10 16Z', 1, '#fff', 1, '#fff') + p('M0 3l-3 7h6', 1.2, col='#fff'))


def room():
    s = p('M70 10H170V112H70Z', 2.2, 'currentColor', .06) + g(120, 58, 1.15, monster())
    for x, y in [(78 + i * 21, 10) for i in range(5)] + [(70, 28 + i * 21) for i in range(4)] + [(170, 28 + i * 21) for i in range(4)]:
        s += disc(x, y, 5.6, 1.2, GOLD, 1)
    s += p('M14 118H226', 2.4)
    for x, y in ((38, 117), (38, 98), (38, 79)):
        s += tint(f'M{x - 21} {y - 13}V{y - 4}C{x - 21} {y + 2} {x + 21} {y + 2} {x + 21} {y - 4}V{y - 13}Z', .5, 1.3) + oval(x, y - 13, 21, 4.6, 1.3, GOLD if y == 79 else BG, 1)
    s += t(33, 54, 'Pancake', 12, extra=BOLD)
    # the actor from behind, and the make-up man's arm
    s += p('M86 172C86 148 98 142 112 138V130C98 124 98 98 120 98S142 124 128 130V138C142 142 154 148 154 172Z', 1.4, BG, 1) + tint('M86 172C86 148 98 142 112 138V130C98 124 98 98 120 98S142 124 128 130V138C142 142 154 148 154 172Z', .3, 1.6)
    s += p('M103 116C100 92 140 92 137 116Q120 104 103 116Z', 1, 'currentColor', .85)
    s += tint('M240 150C220 130 190 116 160 112L157 126C186 132 206 146 222 174H240Z', .3, 1.6) + tint('M146 114q12-6 16 4q1 9-8 10q-12 0-8-14Z', .5, 1.4)
    return svg(240, 170, 'An actor sits before a mirror ringed with hot bulbs. The face in the glass is a dark painted mask; tins of Pancake stand at the side', s, 2)


def ladder():
    s = p('M150 12V192M190 12V192', 3.4)
    rows = (('chief make-up man', 'the stars'), ('senior assistant', '“second” leads'), ('junior assistant', 'the comedian'), ('office boy', 'the crowd'))
    for i, (a, b) in enumerate(rows):
        y = 34 + i * 44
        s += p(f'M150 {y}H190', 3.4, col=GOLD if i == 3 else 'currentColor') + t(142, y + 4, a, 12.5, 'end', extra=BOLD if i == 3 else '') + t(198, y + 4, b, 12.5, 'start', extra=BOLD if i == 3 else '')
    star = lambda x, y, r: p('M' + 'L'.join(f'{f(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5))} {f(y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5))}' for k in range(10)) + 'Z', 1.1, GOLD, 1)
    s += star(296, 26, 13) + star(320, 34, 8)
    s += head(308, 70, 5) + head(326, 72, 4.6, op=.2)
    s += disc(312, 122, 11, 1.4, 'currentColor', .18) + disc(312, 123, 2.8, 0, GOLD, 1) + p('M305 118h3M316 118h3M305 127q7 7 14 0', 1.5)
    for j in range(2):
        for i in range(5):
            s += disc(272 + i * 13 + j * 6, 160 + j * 11, 5, 1.1, 'currentColor', .35)
    return svg(340, 192, 'A ladder with four rungs. Chief make-up man, the stars; senior assistant, the second leads; junior assistant, the comedian; office boy, the crowd', s, 6)


def cubicle():
    s = p('M8 14H134V120H8Z', 1.8, 'currentColor', .05) + p('M50 14V120M92 14V120M8 48H134M8 84H134', 1.1)
    s += p('M134 14L156 30V150', 1.8) + p('M4 168H236', 1.6)
    # the author at his desk
    s += disc(66, 84, 11, 0, BG, 1) + p('M45 134C45 102 56 98 66 98S87 102 87 134Z', 0, BG, 1) + head(66, 84, 11) + p('M56 80C54 68 78 68 76 80Q66 74 56 80Z', 1, 'currentColor', .85)
    s += p('M10 124H126V131H10Z', 1.5, 'currentColor', .85) + p('M18 131V168M118 131V168', 2.2)
    s += sheet(44, 104, 44, 24, p('M5 6H26', 2.6, col=INK) + lines(5, 12, 34, 2, 6), -4) + ''.join(sheet(x, y, 16, 12, lines(3, 4, 10, 2, 4), a) for x, y, a in ((94, 110, 14), (22, 112, -12), (30, 146, 20), (62, 150, -8), (86, 144, 16)))
    # the visitor
    s += tint('M178 98C168 102 166 122 168 142H212C214 122 212 102 202 98Q190 94 178 98Z', .45, 1.7) + p('M178 142V167M202 142V167', 6)
    s += disc(190, 80, 11, 1.5, 'currentColor', .18) + p('M179 77C178 62 202 62 201 77Q190 71 179 77Z', 1, 'currentColor', .85) + p('M170 108L152 92M210 108L222 128', 4.6)
    s += g(208, 126, .3, m_pot())
    s += p('M150 4H232V48H196L184 60L184 48H150Z', 1.5, GOLD, 1) + t(191, 23, 'my great', 12.5, col=INK) + t(191, 39, 'talent …', 12.5, col=INK)
    return svg(240, 172, 'A glass-sided cubicle. The author sits among cut newspapers while a man in his forties, paint pot in hand, lectures him about his great talent', s, 0)


def rat(k=1, flip=1, pose='stand'):
    """A motherly rat, feet at (0, 0), about 36 high."""
    s = p('M-12-4C-26 0-30-10-38-6', 1.6) + tint('M-14 0C-20-16-8-28 4-26C6-34 14-36 20-32C28-30 30-24 32-22C28-18 20-18 16-16C18-8 16-2 14 0Z', .4, 1.4)
    s += disc(10, -34, 5, 1.2, 'currentColor', .25) + disc(23, -27, 1.4, 0, 'currentColor', 1) + p('M31-22l5-3M31-21l6 1', .8)
    return g(0, 0, k, s) if flip > 0 else g(0, 0, k, s, -1)


def cub(k=1):
    """A tiger cub sitting, feet at (0, 0), about 34 high."""
    s = p('M-12 0C-16-12-10-18-4-18H6C12-16 14-8 12 0Z', 1.3, GOLD, 1) + disc(0, -24, 10, 1.3, GOLD, 1) + disc(-8, -32, 3.2, 1.1, GOLD, 1) + disc(8, -32, 3.2, 1.1, GOLD, 1)
    s += p('M0-34V-29M-4-33L-3-29M4-33L3-29M-9-12l5 1M-9-6l5 1M11-12l-5 1M11-6l-5 1', 1.4, col=INK) + disc(-4, -25, 1.3, 0, INK, 1) + disc(4, -25, 1.3, 0, INK, 1) + p('M-3-19Q0-17 3-19', 1.1, col=INK)
    return g(0, 0, k, s)


def rat_fig():
    s = ''
    names = ('1. feeds them', '2. tucks them in', '3. sings to them', '4. teaches them')
    for i, n in enumerate(names):
        x, y = 8 + (i % 2) * 122, 6 + (i // 2) * 96
        s += p(f'M{x} {y}h112v70h-112Z', 1.7, 'currentColor', .05) + t(x + 56, y + 85, n, 12.5)
        a, b = x + 42, y + 62
        if i == 0:
            s += g(a, b, 1, rat(1)) + g(x + 88, b, 1, cub(.95)) + p(f'M{a + 18} {b - 10}l12-2v-5h6v5q0 9-9 9q-7 0-9-7Z', 1.2, BG, 1)
        elif i == 1:
            s += g(a - 6, b, 1, rat(1)) + g(x + 86, b, 1, cub(.95)) + tint(f'M{x + 64} {b}C{x + 64} {b - 18} {x + 76} {b - 17} {x + 86} {b - 15}S{x + 106} {b - 17} {x + 107} {b}Z', .55, 1.4)
        elif i == 2:
            s += g(a, b, 1, rat(1)) + g(x + 90, b, 1, cub(.95)) + p(f'M{x + 78} {y + 22}v-12l9-2v12', 1.5) + oval(x + 75.500, y + 22, 3, 2.2, 1, 'currentColor', .9) + oval(x + 84.500, y + 20, 3, 2.2, 1, 'currentColor', .9)
        else:
            s += p(f'M{x + 62} {y + 8}h42v24h-42Z', 1.4, ll.SLATE) + t(x + 83, y + 25, 'swim', 12.5, col='#fff') + g(a - 6, b, 1, rat(1)) + g(x + 88, b + 1, 1, cub(.72))
    for j in range(5):
        s += p(f'M{258 + j * 4} {120 - j * 12}h58v40h-58Z', 1.5, BG, 1) + p(f'M{258 + j * 4} {120 - j * 12}h58v40h-58Z', 1.5, 'currentColor', .08)
    s += p('M274 72h58v40h-58Z', 1.6, GOLD, 1) + t(303, 98, '+ 14', 17, col=INK, extra=BOLD) + t(293, 180, 'more, in', 12.5) + t(293, 195, 'a minute', 12.5)
    return svg(340, 198, 'Four storyboard frames: a small rat feeds a tiger cub, tucks it in, sings to it, and teaches it to swim; beside them a pile of fourteen more', s, 0)


def replay():
    s = g(66, 66, 1.06, m_reel()).replace('M4 14l7-10l7 14l7-16l7 18l7-14l7 9', 'M0 0')
    wave = 'l5-10l6 18l6-26l6 34l6-30l6 24l6-16l5 6'
    s += p('M12 48' + wave, 2.4) + p('M182 48' + wave, 2.4, col=GOLD)
    s += p('M62 60L84 82M84 82l-2-9M84 82l-9-2', 1.8) + p('M156 82L178 60M178 60l-9 2M178 60l-2 9', 1.8, col=GOLD)
    s += t(40, 20, 'she shouts', 12, extra=BOLD) + t(202, 20, 'she hears', 12, extra=BOLD)
    s += head(32, 100, 9, op=.4) + p('M20 100C18 84 46 84 44 100C48 110 46 118 48 124M20 100C16 110 18 118 16 124', 2) + oval(32, 104, 3.6, 4.6, 1.2, 'currentColor', .95) + p('M24 94l6 3M40 94l-6 3', 1.6)
    s += head(208, 100, 9, op=.1) + p('M196 100C194 84 222 84 220 100C224 110 222 118 224 124M196 100C192 110 194 118 192 124', 2) + p('M205 105h6', 1.6)
    return svg(240, 146, 'Left: an actress shouts, and her voice goes into a tape recorder. Right: the same voice comes back, and she stands silent', s, 6)


def pegs():
    s = p('M8 26H232', 3.4)
    for x in (28, 74, 120, 212):
        s += p(f'M{x} 26v9', 2.2)
        s += p(f'M{x - 7} 38C{x - 18} 42 {x - 22} 58 {x - 23} 76L{x - 15} 79L{x - 13} 66C{x - 14} 90 {x - 15} 108 {x - 16} 126Q{x} 131 {x + 16} 126C{x + 15} 108 {x + 14} 90 {x + 13} 66L{x + 15} 79L{x + 23} 76C{x + 22} 58 {x + 18} 42 {x + 7} 38Q{x} 45 {x - 7} 38Z', 1.5, BG, 1)
        s += p(f'M{x} 42V68M{x - 9} 122q9 4 18 0', .9)
    x = 166
    s += p(f'M{x} 26v9', 2.2)
    s += p(f'M{x - 7} 38C{x - 20} 42 {x - 23} 60 {x - 23} 84L{x - 15} 86L{x - 13} 66V130H{x + 13}V66L{x + 15} 86L{x + 23} 84C{x + 23} 60 {x + 20} 42 {x + 7} 38Q{x} 44 {x - 7} 38Z', 1.6, 'currentColor', .88)
    s += p(f'M{x - 6} 39L{x} 72L{x + 6} 39Q{x} 45 {x - 6} 39Z', .8, BG, 1) + p(f'M{x - 3} 44h6l1 5l-2 4l3 22l-5 8l-5-8l3-22l-2-4Z', .9, GOLD, 1) + disc(x, 96, 1.6, 0, BG, 1) + disc(x, 110, 1.6, 0, BG, 1)
    s += t(70, 150, 'loose white khadi', 12.5) + t(186, 150, 'coat and tie', 12.5, extra=BOLD)
    return svg(240, 140, 'A row of pegs: loose white khadi shirts, and among them one dark coat with a tie', s, 16)


def sunrise():
    s = p('M20 12H220V126H20Z', 1.8, BG, 1) + p('M20 126H220L234 156H6Z', 1.8, 'currentColor', .22)
    s += p('M78 126A42 42 0 0 1 162 126Z', 1.4, GOLD, 1)
    s += ''.join(p(f'M{f(120 + 50 * math.cos(a))} {f(126 - 50 * math.sin(a))}L{f(120 + 66 * math.cos(a))} {f(126 - 66 * math.sin(a))}', 2.4, col=GOLD) for a in (.25, .6, .95, 1.3, 1.84, 2.19, 2.54, 2.89))
    s += tint('M20 12C46 12 44 60 26 126H6V12Z', .5, 1.6) + tint('M220 12C194 12 196 60 214 126H234V12Z', .5, 1.6) + p('M4 8H236V16H4Z', 1.4, 'currentColor', .85)
    s += disc(56, 100, 5, 0, BG, 1) + p('M48 107H64V143H48Z', 0, BG, 1) + g(56, 146, .5, ig.man(.55)) + p('M52 104L78 100', 2.8) + p('M66 80v-11l8-2v10', 1.4) + oval(63.5, 80, 2.8, 2, 1, 'currentColor', .9) + oval(71.5, 77, 2.8, 2, 1, 'currentColor', .9)
    return svg(240, 158, 'A bare stage with a white curtain, a golden sun coming up behind it, and one man playing a flute', s, 4)


def talk():
    s = p('M60 100H280V116H60Z', 1.6, 'currentColor', .25)
    def fan(x, y, k):
        return g(x, y, k, p('M0 0V-44M-12 0H12', 2.6) + disc(0, -58, 16, 1.6, BG, 1) + ''.join(p(f'M0-58C{f(4 + 6 * math.cos(a))} {f(-58 + 14 * math.sin(a))} {f(14 * math.cos(a) - 3)} {f(-58 + 14 * math.sin(a))} 0-58Z', .8, 'currentColor', .5) for a in (0, 1.57, 3.14, 4.71)) + disc(0, -58, 2.6, 0, 'currentColor', 1))
    for x, y, k in ((22, 112, 1), (52, 106, .82), (80, 100, .68), (318, 112, 1), (288, 106, .82), (260, 100, .68)):
        s += fan(x, y, k)
    # the tall poet at the microphone
    s += tint('M160 100L157 52C158 44 166 42 172 42S186 44 187 52L184 100Z', .6, 1.6) + disc(172, 31, 8.5, 1.4, 'currentColor', .15) + p('M163 29C162 18 182 18 181 29Q172 23 163 29Z', 1, 'currentColor', .85) + p('M168 43L172 58L176 43', 1.1, GOLD, 1)
    s += p('M196 100V48', 1.8) + tint('M192 38Q196 34 200 38V47H192Z', .8, 1.2)
    s += t(116, 32, 'thrills', 13, col='currentColor', extra=HAND) + t(232, 32, 'travails', 13, extra=HAND)
    for j, (y, n, k) in enumerate(((140, 11, 1), (162, 9, 1.25))):
        for i in range(n):
            x = 10 + (i + .5) * 320 / n
            s += g(x, y, k, p('M-13 20C-13 12-6 10 0 10S13 12 13 20Z', 1, 'currentColor', .35, extra=' class="uf"') + disc(0, 1, 7.4, 1.2, BG, 1) + disc(0, 1, 7.4, 1.2, 'currentColor', .3))
            if (i + j) % 3 == 1 and j == 0:
                s += t(x, y - 9, '?', 15, col=GOLD, extra=BOLD)
    return svg(340, 180, 'A tall man in a tie speaks at a microphone among six pedestal fans; his words float over rows of listeners with question marks above them', s, 8)


def clues():
    s = ''
    heads = (('1. a stranger', 'at the studio'), ('2. a name', 'in the library'), ('3. a reason', 'on the footpath'))
    for i, (a, b) in enumerate(heads):
        x = 57 + i * 113
        s += p(f'M{x - 50} 10h100v116h-100Z', 1.7, 'currentColor', (.5, .2, .04)[i]) + t(x, 146, a, 13, extra=BOLD) + t(x, 162, b, 12.5)
    s += p('M34 126C34 96 44 88 57 84S80 96 80 126Z', 1.4, BG, .35) + disc(57, 66, 15, 1.4, BG, .35) + t(57, 75, '?', 25, col=GOLD, extra=BOLD)
    s += sheet(138, 26, 64, 84, p('M6 6H58V20H6Z', 1, 'currentColor', .85) + t(32, 17.500, 'Encounter', 11, col='#fff') + lines(8, 32, 48, 3, 9) + t(32, 68, 'S. Spender', 10.5, col=INK, extra=BOLD) + p('M6 73H58', 2.6, col=GOLD), -4)
    s += p('M236 114H330', 2.2)
    for i in range(3):
        s += tint(f'M{250 + i * 3} {102 - i * 11}h66v11h-66Z', .45 - .1 * i, 1.4)
    s += '<g transform="rotate(-7 283 50)">' + p('M252 20H314V74H252Z', 1.6, GOLD, 1) + t(283, 39, 'The God', 12, col=INK, extra=BOLD) + t(283, 53, 'That', 12, col=INK, extra=BOLD) + t(283, 67, 'Failed', 12, col=INK, extra=BOLD) + '</g>'
    s += p('M110 66H118M118 66l-4-4M118 66l-4 4M222 66H230M230 66l-4-4M230 66l-4 4', 1.8, col=GOLD)
    return svg(340, 164, 'Three panels that grow lighter: a figure with a question mark, a magazine with the name S. Spender, and a pile of books with The God That Failed on top', s, 4)


def beats():
    items = (('Pancake', m_tin), ('office boy', m_pot), ('Subbu', m_clap), ('the tirade', m_reel), ('MRA plays', m_sun), ('the footpath', m_books))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'Poets and Pancakes in six beats: a make-up tin, a paint pot, a clapperboard, a tape recorder, a stage sunrise, a pile of books', s)


def people():
    s = ''
    cells = ((14, m_clip, 'the author'), (126, m_pot, 'the office boy'), (234, m_clap, 'Subbu'), (14, m_tie, 'the lawyer'), (126, m_chair, 'the Boss'), (234, m_mic, 'Stephen Spender'))
    for i, (x, fn, name) in enumerate(cells):
        y = 20 if i < 3 else 146
        s += f'<g transform="translate({x} {y})">{g(0, 0, .92, fn())}</g>' + t(x + 46, y + 98, name, 12.5, extra=BOLD)
    return svg(340, 254, 'Six by their things: scissors and newspaper, paint pot, clapperboard, coat and tie, a big chair with a weekly, a microphone with question marks', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (paint, chain, room, ladder, cubicle, rat_fig, replay, pegs, sunrise, talk, clues, beats, people):
        v = fn()
        open(os.path.join(out, fn.__name__.replace('_fig', '') + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
