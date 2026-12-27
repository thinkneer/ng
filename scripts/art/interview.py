"""Drawings for Class 12 English Core, The Interview (CLAUDE.md §4c).
python3 scripts/art/interview.py <out folder> writes takegive, people, beats, photo, chairs, torch, windpipe, lift, day, thesis,
rose, crowd, shelf, thread and line .svg. Shared helpers come from last-lesson.py, lost-spring.py, indigo.py and pancakes.py."""
import importlib, math, os, sys
from shapely.geometry import Point, Polygon
from shapely import affinity
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
GOLD, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, PAPER, HAND, head, sheet, lines = ig.BOLD, ig.PAPER, ig.HAND, ll.head, ig.sheet, ig.lines
BG, oval = pc.BG, pc.oval


def path(poly):
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in poly.exterior.coords[:-1]) + 'Z'


def whorl(x, y, k=1, a=0, col=GOLD):
    """A thumbprint."""
    s = oval(0, 0, 13, 18, 1.6, col, .3, col)
    s += p('M-9 9C-11-14 11-14 9 9M-5.500 11C-7-8 7-8 5.500 11M-2 11C-3-2 3-2 2 11', 1.7, col=col) + p('M-10-6Q0-19 10-6', 1.5, col=col)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


# ---- motifs, about 100 wide and 80 high ----

def m_camera():
    s = tint('M8 24H30L38 12H62L70 24H92V74H8Z', .4, 1.8) + disc(50, 48, 20, 1.8, BG, 1) + disc(50, 48, 13, 1.5, GOLD, 1) + disc(50, 48, 5, 0, INK, 1)
    return s + p('M16 32H26', 3)


def m_book():
    """The anthology of interviews."""
    s = tint('M16 6H78V72H16Z', .55, 1.8) + p('M16 72Q10 76 16 80H78V72', 1.6, BG, 1) + p('M22 6V72', 1.2)
    return s + p('M32 18H70V36H56L50 46L46 36H32Z', 1.4, GOLD, 1) + t(51, 32, '?', 16, col=INK, extra=BOLD) + p('M34 56H68M40 63H62', 1.8)


def m_piece():
    """A head with a jigsaw piece missing."""
    s = tint('M30 78V64C14 56 12 34 22 20C34 4 66 2 76 20C82 30 78 36 86 46L78 50C80 60 74 64 62 64V78Z', .4, 1.8)
    s += p('M40 20h9c-3-8 9-8 6 0h9v9c8-3 8 9 0 6v9H40v-9c-8 3-8-9 0-6Z', 1.5, BG, 1)
    return s + f'<g transform="translate(58 -14) rotate(14)">' + p('M0 20h7c-3-7 7-7 5 0h7v7c7-3 7 8 0 5v7H0v-7c-7 3-7-8 0-5Z', 1.4, GOLD, 1) + '</g>'


def m_door():
    """A small locked door."""
    s = tint('M26 78V28C26 0 74 0 74 28V78Z', .5, 2) + p('M34 74V30C34 12 66 12 66 30V74M50 16V74', 1) + p('M14 78H86', 2.2)
    return s + disc(62, 46, 4.6, 1.3, GOLD, 1) + p('M62 51v8', 2.4, col=GOLD)


def m_diary(words=True):
    s = p('M4 18Q28 6 50 16Q72 6 96 18V74Q72 62 50 72Q28 62 4 74Z', 1.8, PAPER, 1) + p('M50 16V72', 1.4)
    s += (t(27, 34, '14 Oct', 12, col=INK, extra=BOLD) if words else p('M14 31Q28 25 40 31', 3.4, col=INK)) + p('M12 42Q28 36 42 42M12 50Q28 44 42 50M12 58Q26 52 34 55', 1.1, col=INK)
    return s + p('M58 32Q72 24 88 32M58 40Q72 32 88 40', 1.1, col=INK) + p('M60 48L86 60M86 46L60 62', 3, col=GOLD)


def m_clock():
    s = disc(50, 40, 34, 2, 'currentColor', .25) + disc(50, 40, 27, 1.2, BG, 1) + ''.join(p(f'M{f(50 + 23 * math.sin(a))} {f(40 - 23 * math.cos(a))}L{f(50 + 27 * math.sin(a))} {f(40 - 27 * math.cos(a))}', 1.4) for a in [i * math.pi / 6 for i in range(12)])
    return s + p('M50 40V20M50 40L64 48', 2.6) + p('M70 40A20 20 0 1 1 58 21.700M58 21.700l-1 9M58 21.700l-9-1', 2.4, col=GOLD) + disc(50, 40, 2.6, 0, 'currentColor', 1)


def m_prints():
    s = tint('M34 0V34C30 48 12 52 2 60V80H98V60C88 52 70 48 66 34V0Z', .3, 1.8) + p('M30 50L50 72L70 50L84 58L64 80H36L16 58Z', 1.6, BG, 1)
    return s + whorl(42, 24, .72, -12) + whorl(59, 24, .72, 12)


def m_torch():
    s = p('M40 34L98 4V76L40 48Z', 0, GOLD, .55) + tint('M4 34H28V48H4Z', .6, 1.7) + tint('M28 34L42 28V54L28 48Z', .8, 1.7) + p('M12 34v-3h7v3', 1.6)
    return s + disc(80, 38, 9, 1.4, BG, 1) + p('M76 36h1M83 36h1M76 42q4 3 8 0', 1.8)


def m_pad():
    s = f'<g transform="rotate(-6 50 40)">' + p('M20 8H76V78H20Z', 1.8, PAPER, 1) + ''.join(p(f'M{x} 3v9', 2) for x in range(27, 74, 9))
    s += t(33, 36, '?', 20, col=INK, extra=BOLD) + p('M44 30H68M44 36H60', 1.2, col=INK) + t(33, 62, '?', 20, col=INK, extra=BOLD) + p('M44 56H68M44 62H64', 1.2, col=INK) + '</g>'
    return s + p('M70 66L92 28L98 31L76 70L69 73Z', 1.4, GOLD, 1)


def m_lift():
    s = tint('M22 2H78V80H22Z', .16, 1.9) + p('M50 2V18', 1.6) + p('M32 18H68V62H32Z', 1.8, BG, 1) + head(50, 32, 6, op=.45) + p('M32 60H68V62H32Z', 1, 'currentColor', .8)
    return s + p('M89 66V20M89 20l-6 9M89 20l6 9', 3, col=GOLD)


def m_rose():
    s = tint('M16 18H74V76H16Z', .55, 1.8) + p('M74 22l6 3v54H22l-6-3', 1.5) + p('M22 18V76', 1.1)
    s += p('M50 72C48 60 50 52 48 44M49 60q9-7 14-3q-4 9-14 3Z', 1.8, BG, 1, BG)
    s += disc(48, 36, 13, 1.3, GOLD, 1) + p('M48 36m-3 0a3 3 0 1 1 5 2M41 36a7 7 0 0 1 13-3M55 34a8 8 0 0 1-11 10M38 32q-1 8 5 12', 1.4, col=INK)
    return s


def m_flag():
    """A crooked path with its wrong turns, and the flag at the end."""
    s = p('M6 74C28 76 30 58 20 50S30 26 48 40S70 70 84 52V34', 3) + p('M20 50L6 38M48 40L58 22', 2.2, extra=DASH)
    s += ''.join(p(f'M{x - 5} {y - 5}l10 10M{x + 5} {y - 5}l-10 10', 2.2) for x, y in ((5, 30), (61, 14)))
    return s + p('M84 36V6L98 13L84 20', 2, GOLD, 1)


def m_sunday(words=True):
    s = p('M12 12H88V78H12Z', 1.8, PAPER, 1) + p('M12 12H88V30H12Z', 1.6, 'currentColor', .75) + p('M28 6v12M72 6v12', 3)
    return s + (t(50, 26, 'SUN', 12.5, col='#fff', extra=BOLD) if words else p('M34 22H66', 4, col='#fff')) + p('M50 38C62 40 70 48 66 60C58 58 52 66 38 72C40 60 40 46 50 38Z', 1.4, GOLD, 1) + p('M34 76C44 60 52 52 60 46', 1.5, col=INK)


# ---- figures ----

def takegive():
    left = ((m_camera, 'a soul', 'old belief'), (m_piece, 'a part of you', 'Naipaul'), (m_door, 'your peace', 'Carroll'), (lambda: m_diary(False), 'a day', 'the Kiplings'), (m_prints, 'your breath', 'Bellow'))
    right = ((m_torch, 'a living face', 'Denis Brian'), (m_lift, 'a secret', 'the gaps'), (m_flag, 'a method', 'the story'), (lambda: m_sunday(False), 'a true self', 'Sundays'), (m_rose, 'a riddle', '3,000 copies'))
    s = p('M150 262H190M170 262V96', 3.4) + tint('M154 40Q170 26 186 40V80Q170 96 154 80Z', .6, 1.8) + p('M156 50H184M155 60H185M156 70H184', 1.3, col=GOLD) + p('M146 66V76Q148 98 170 98T194 76V66', 2.6)
    s += t(58, 16, 'it takes', 14, extra=BOLD) + t(282, 16, 'it gives', 14, extra=BOLD)
    for i in range(5):
        y = 28 + i * 47
        s += g(4, y, .46, left[i][0]()) + t(56, y + 17, left[i][1], 12.5, 'start', extra=BOLD) + t(56, y + 32, left[i][2], 12, 'start')
        s += g(290, y, .46, right[i][0]()) + t(284, y + 17, right[i][1], 12.5, 'end', extra=BOLD) + t(284, y + 32, right[i][2], 12, 'end')
    return svg(340, 268, 'A microphone between two columns. It takes: a soul, a part of you, your peace, a day, your breath. It gives: a living face, a secret, a method, a true self, a riddle', s, 0)


def people():
    cells = (('Silvester', m_book), ('Naipaul', m_piece), ('Lewis Carroll', m_door), ('Kipling', m_diary), ('H. G. Wells', m_clock), ('Saul Bellow', m_prints),
             ('Denis Brian', m_torch), ('Padmanabhan', m_pad), ('Umberto Eco', m_lift))
    s = ''
    for i, (n, fn) in enumerate(cells):
        x, y = 16 + (i % 3) * 112, 12 + (i // 3) * 98
        s += g(x, y, .84, fn()) + t(x + 42, y + 84, n, 12.5, extra=BOLD)
    return svg(340, 302, 'Nine people by their things: a book of interviews, a head with a piece missing, a locked door, a diary, a clock, a throat with thumbprints, a torch, a notepad, a lift', s, 2)


def beats():
    items = (('truth or theft?', m_camera), ('five protests', m_prints), ('its power', m_torch), ('the gaps', m_lift), ('told as a story', m_flag), ('the riddle', m_rose))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}">' + g(x, y, 1, fn()) + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'The Interview in six beats: a camera, a throat with thumbprints, a torch, a lift, a crooked path with a flag, a book with a rose', s)


def photo():
    s = p('M44 92L24 164M60 92L60 164M76 92L96 164', 3.4) + g(8, 14, 1.02, m_camera())
    s += p('M150 166H228M160 118H218V126H160ZM164 126V166M214 126V166', 2.2)
    man = 'M168 126C164 96 172 82 189 82S214 96 210 126Z'
    s += tint(man, .45, 1.7) + disc(189, 64, 14, 1.6, 'currentColor', .25) + p('M174 60C172 42 206 42 204 60Q189 52 174 60Z', 1, 'currentColor', .85) + p('M184 65h1M194 65h1M184 72q5-3 10 0', 1.9)
    for x, k, op in ((150, .82, .5), (122, .6, .75), (102, .42, 1)):
        s += g(x, 68 - 4 * k, k, p('M-20 58C-24 30-16 18 0 18S24 30 20 58', 2, GOLD, op * .35, GOLD, DASH) + disc(0, 0, 13, 2, GOLD, op * .5, GOLD))
    return svg(240, 170, 'An old camera on a stand; pale golden copies of the sitter drift from his chair into the lens', s, 0)


def chairs():
    def panel(x, y, year, a, b, asks_left, word):
        s = p(f'M{x} {y}h160v104h-160Z', 1.6, 'currentColor', .04) + t(x + 80, y + 17, year, 14, extra=BOLD)
        s += head(x + 36, y + 47, 7.6, op=.55) + head(x + 124, y + 47, 7.6, op=.14)
        s += p(f'M{x + 80} {y + 84}V{y + 52}M{x + 70} {y + 84}h20', 1.8) + tint(f'M{x + 76} {y + 44}q4-4 8 0v9h-8Z', .8, 1.2)
        s += t(x + 36, y + 99, a, 12.5, extra=BOLD) + t(x + 124, y + 99, b, 12.5)
        bx = x + 60 if asks_left else x + 100
        s += disc(bx, y + 34, 10, 1.4, GOLD, 1) + t(bx, y + 39.500, '?', 15, col=INK, extra=BOLD)
        return s + (t(x + 34, y + 33, word, 12.500, extra=HAND) if word else '')
    s = panel(6, 4, '1889', 'Kipling', 'Twain', True, '') + panel(174, 4, '1892', 'Kipling', 'reporters', False, 'assault!')
    s += panel(6, 116, '1894', 'Wells', 'reporter', False, 'an ordeal') + panel(174, 116, '1934', 'Wells', 'Stalin', True, '')
    return svg(340, 224, 'Four scenes. 1889, Kipling asks Mark Twain. 1892, reporters ask Kipling and he cries assault. 1894, Wells speaks of an ordeal. 1934, Wells asks Stalin', s, 0)


def torch():
    face = affinity.scale(Point(172, 78).buffer(1, 24), 46, 60)
    beam = Polygon([(52, 92), (240, 16), (240, 92), (52, 104)])
    s = p('M52 92L240 16V92L52 104Z', 0, GOLD, .28)
    s += p(path(face), 2, '#33312c') + p(path(face.intersection(beam)), 0, '#f6df8a', 1)
    s += disc(155, 70, 4, 0, INK, 1) + disc(190, 66, 4, 0, INK, 1) + p('M146 60q9-6 17-2M182 55q9-3 16 3', 2.4, col=INK) + p('M172 72l-6 18', 1.8, col=INK)
    s += p('M154 106q18 12 36 0', 2.2, col='#8b877d')
    s += tint('M14 90H40V106H14Z', .7, 1.8) + tint('M40 90L54 84V112L40 106Z', .9, 1.8) + p('M4 130C6 110 12 104 22 106L36 112Q32 120 22 118C18 124 15 134 14 146', 1.8, 'currentColor', .3)
    s += t(120, 162, 'What the torch misses stays dark.', 12.5, extra=HAND)
    return svg(240, 156, 'A hand holds a torch. Its beam lights the eyes of a large face and leaves the mouth and chin dark', s, 14)


def windpipe():
    s = p('M52 170C56 136 92 134 100 118V60H140V118C148 134 184 136 188 170Z', 0, 'currentColor', .22, extra=' class="uf"') + p('M52 170C56 136 92 134 100 118V60M140 60V118C148 134 184 136 188 170', 2)
    s += p('M78 14C74 62 98 84 120 84S166 62 162 14', 2, BG, 1) + p('M104 50Q120 42 136 50Q120 60 104 50Z', 1.5, 'currentColor', .5) + p('M120 24l-6 12h10', 1.6)
    s += p('M84 136L120 160L156 136L170 144L144 170H96L70 144Z', 1.8, BG, 1)
    s += whorl(109, 108, .9, -14) + whorl(132, 108, .9, 14)
    s += p('M30 84L88 103M210 84L152 103', 1.6, extra=DASH) + t(28, 78, 'question', 12.5, extra=HAND) + t(212, 78, 'question', 12.5, extra=HAND)
    return svg(240, 158, 'A throat above an open collar, with two golden thumbprints pressed on the windpipe', s, 13)


def lift():
    s = tint('M58 8H232V166H58Z', .05, 2)
    for y in (60, 113):
        s += p(f'M58 {y}H108M150 {y}H232', 2)
    s += p('M108 8V166M150 8V166', 1.8) + p('M129 8V74', 1.5) + p('M111 74H147V112H111Z', 1.8, BG, 1) + head(129, 86, 5, op=.4)
    s += p('M34 160V26M34 26l-7 11M34 26l7 11', 3.4, col=GOLD) + t(82, 38, '3', 17, extra=BOLD) + t(82, 92, '2', 17, extra=BOLD) + t(82, 146, '1', 17, extra=BOLD)
    s += head(178, 28, 6, op=.55) + p('M168 24C166 14 190 14 188 24Q178 19 168 24Z', 1, 'currentColor', .85) + p('M160 45H226V49H160Z', 1.2, 'currentColor', .85) + p('M166 49V60M220 49V60', 1.8)
    s += sheet(190, 32, 20, 13, lines(3, 4, 14, 3, 3.5)) + sheet(208, 20, 18, 24, p('M3 4h12', 2, GOLD, 1, GOLD) + lines(3, 10, 12, 3, 4.5), 8)
    s += p('M4 168H236', 2)
    return svg(240, 168, 'A house cut open. A visitor rides the lift past the second floor while Eco, on the third floor, finishes a page', s, 4)


def day():
    x0, k = 14, 312 / 16.0  # 6 am to 10 pm
    X = lambda h: x0 + (h - 6) * k
    s = p(f'M{x0} 60H{x0 + 312}V96H{x0}Z', 0, 'currentColor', .32, extra=' class="uf"')
    gaps = ((7.25, 7.6, 'bus', 34), (10.9, 11.15, 'canteen queue', 16), (14.2, 14.6, 'bus', 34), (17.3, 17.5, 'waiting to play', 16), (20.2, 20.45, 'before dinner', 34))
    for a, b, n, y in gaps:
        s += p(f'M{f(X(a))} 60H{f(X(b))}V96H{f(X(a))}Z', 0, GOLD, 1) + p(f'M{f((X(a) + X(b)) / 2)} 58V{y + 5}', 1.3) + t((X(a) + X(b)) / 2, y, n, 12.5)
    s += p(f'M{x0} 60H{x0 + 312}V96H{x0}Z', 1.7)
    for h, n in ((6, '6 am'), (10, '10'), (14, '2 pm'), (18, '6'), (22, '10')):
        s += p(f'M{f(X(h))} 96v6', 1.4) + t(X(h), 116, n, 12, 'start' if h == 6 else 'end' if h == 22 else 'middle')
    return svg(340, 118, 'A student’s day as one bar from 6 am to 10 pm, with five thin golden gaps: two bus rides, the canteen queue, waiting to play, before dinner', s, 2)


def thesis():
    s = t(60, 16, 'what others show', 12.5, extra=BOLD) + t(180, 16, 'what Eco showed', 12.5, extra=BOLD)
    s += p('M10 26H110V160H10Z', 1.8, PAPER, 1) + p('M130 26H230V160H130Z', 1.8, PAPER, 1)
    flag = lambda x, y: p(f'M{x} {y}v-26l20 8l-20 8', 2.2, GOLD, 1, INK)
    s += flag(54, 84) + t(60, 104, 'conclusions', 12.5, col=INK, extra=BOLD) + p('M24 114h72M24 122h72M24 130h44', 1.1, col=INK)
    s += p('M144 150C172 152 180 136 160 126S150 100 176 104S212 112 204 88S186 66 196 58', 3, col=INK) + p('M160 126L142 118M176 104L170 84M204 88L220 98', 2, col=INK, extra=DASH)
    s += ''.join(p(f'M{x - 4} {y - 4}l8 8M{x + 4} {y - 4}l-8 8', 2.2, col='#a33') for x, y in ((140, 113), (169, 77), (222, 104))) + flag(196, 60)
    return svg(240, 162, 'Two pages. On the left only the conclusions, with a flag. On the right a winding path with three wrong turns crossed out, and the same flag at the end', s, 2)


def rose():
    s = t(28, 22, 'expected', 12.5, extra=BOLD) + p('M23 32h9v9h-9Z', 1.2, GOLD, 1) + t(28, 58, '3,000', 12.5)
    s += t(196, 22, 'sold in the United States', 12.5, extra=BOLD)
    cell = lambda a, b: ''.join(f'M{f(74 + (i % 40) * 6.4)} {f(32 + (i // 40) * 5.6)}h5v4.400h-5Z' for i in range(a, b))
    s += p(cell(0, 667), 0, 'currentColor', .8, extra=' class="uf"') + p(cell(667, 1000), 0, 'currentColor', .35, extra=' class="uf"')
    s += t(196, 188, 'dark: 2 million · light: up to 3 million', 12.5)
    return svg(340, 188, 'One small golden square for the 3,000 copies expected, and a thousand squares for the copies sold in the United States', s, 6)


def crowd():
    s, n = '', 0
    pts = []
    for r in range(8):
        R = 66 + r * 14.2
        m = (29, 35, 41, 47, 53, 59, 65, 71)[r]
        for i in range(m):
            a = math.pi * (i + .5) / m
            pts.append((170 - R * math.cos(a), 178 - R * math.sin(a)))
    assert len(pts) == 400, len(pts)
    star = pts.pop(29 + 35 + 41 + 47 + 30)
    s = p(''.join(f'M{f(x - 2.7)} {f(y)}a2.700 2.700 0 1 0 5.400 0a2.700 2.700 0 1 0-5.400 0' for x, y in pts), 0, 'currentColor', .55, extra=' class="uf"') + disc(*star, 5, 1.4, GOLD, 1)
    s += t(170, 160, '1 in 400', 21, extra=BOLD) + t(170, 178, 'bought the book', 12.5)
    return svg(340, 180, 'Four hundred people seated in half circles; one of them is golden', s, 4)


def shelf():
    s, x = '', 12
    hs = (38, 44, 40, 47, 36, 42, 45, 39)
    for row in range(2):
        y = 62 + row * 58
        x = 12
        for i in range(20):
            w = (10, 12, 9, 11, 8)[(i * 3 + row) % 5]
            h = hs[(i * 5 + row * 3) % 8]
            s += tint(f'M{x} {y - h}h{w}v{h}h-{w}Z', (.28, .5, .4, .62)[(i + row) % 4], 1.2)
            x += w + .8
        s += p(f'M6 {y}H234', 3)
    y, x = 178, 12
    for i in range(5):
        s += p(f'M{x} {y - hs[i]}h13v{hs[i]}h-13Z', 1.3, GOLD, 1) + p(f'M{x + 3} {y - hs[i] + 8}h7', 1.2, col=INK)
        x += 14
    s += p('M6 178H234', 3) + t(92, 158, 'five novels:', 12.5, 'start') + t(92, 173, 'the Sunday shelf', 12.5, 'start', extra=BOLD)
    return svg(240, 170, 'Two shelves with forty scholarly books, and a third shelf with only five golden novels', s, 12)


def thread():
    rows = (('… the same thing.', 'Which is?'), ('… written an article!', 'Not everyone can …'), ('… taste for narration.', 'Talking about novels'), ('Over 40.', 'Over 40!'), ('… stuff on semiotics.', 'Which brings me to …'))
    s = t(74, 16, 'Eco leaves a word', 12.5, extra=BOLD) + t(258, 16, 'the next question', 12.5, extra=BOLD)
    pts = []
    for i in range(5):
        y = 44 + i * 44
        pts += [(148, y), (182, y)]
    d = f'M{pts[0][0]} {pts[0][1]}'
    for i in range(5):
        y = 44 + i * 44
        d += f'M146 {y}H184' + (f'M258 {y + 13}C258 {y + 26} 74 {y + 18} 74 {y + 31}' if i < 4 else '')
    s += p(d, 2.8, col=GOLD)
    for i, (a, b) in enumerate(rows):
        y = 44 + i * 44
        s += p(f'M4 {y - 13}H146V{y + 13}H4Z', 1.5, BG, 1) + p(f'M4 {y - 13}H146V{y + 13}H4Z', 0, 'currentColor', .22, extra=' class="uf"') + t(75, y + 4.500, a, 12.5)
        s += p(f'M184 {y - 13}H336V{y + 13}H184Z', 1.5, PAPER, 1) + t(260, y + 4.500, b, 12.5, col=INK, extra=BOLD)
    return svg(340, 236, 'Five of Eco’s last words, each joined by a golden thread to the next question: Which is? Not everyone can do that. Talking about novels. Over 40! Which brings me to', s, 2)


def line():
    s = p('M120 8V152', 4, col=GOLD) + t(58, 20, 'ask', 14, extra=BOLD) + t(182, 20, 'do not ask', 14, extra=BOLD)
    # a stage with a speaker's desk
    s += p('M10 112H106V124H10Z', 1.6, 'currentColor', .3) + head(58, 56, 9, op=.5) + p('M38 78H78L74 112H42Z', 1.7, BG, 1) + p('M38 78H78L74 112H42Z', 1.7, 'currentColor', .6) + p('M58 84a8 8 0 1 0 .1 0Z', 1.2, GOLD, 1)
    # a house with a lit window and a closed door
    s += tint('M140 74L182 38L224 74Z', .6, 1.7) + p('M148 74H216V124H148Z', 1.7, 'currentColor', .1) + p('M156 84h20v18h-20Z', 1.4, GOLD, .9) + p('M166 84v18M156 93h20', 1) + tint('M190 86H208V124H190Z', .6, 1.5) + disc(194, 106, 1.8, 0, GOLD, 1)
    s += t(58, 146, 'public work', 12.5) + t(182, 146, 'private life', 12.5)
    return svg(240, 150, 'A golden line. On the left a speaker at a public desk, ask. On the right a house with a closed door, do not ask', s, 4)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (takegive, people, beats, photo, chairs, torch, windpipe, lift, day, thesis, rose, crowd, shelf, thread, line):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
