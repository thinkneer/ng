"""Drawings for Class 12 English Core, Going Places (CLAUDE.md §4c).
python3 scripts/art/going-places.py <out folder> writes places, people, beats, signpost, bow, pillion, tellings, secret, goal, stairs,
shadow, voices, bridge and tv .svg. Shared helpers come from last-lesson.py, lost-spring.py, indigo.py and pancakes.py."""
import importlib, os, sys
from ink import f

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
ig = importlib.import_module('indigo')
pc = importlib.import_module('pancakes')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.SLATE, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD, PAPER, HAND, head = ig.BOLD, ig.PAPER, ig.HAND, ll.head
BG, oval = pc.BG, pc.oval
CREAM = '#fbf6e8'


def girl(x, y, k=1, op=.55, col=None, seat=False):
    """Sophie in a flared dress, feet at (x, y), about 60 high."""
    dash = DASH if col else ''
    c = col or 'currentColor'
    body = 'M-5-40Q0-44 5-40L7-24L14-8H-14L-7-24Z'
    s = p(body, 0, c, .25 if col else op, extra='' if col else ' class="uf"') + p(body, 1.8, col=c, extra=dash)
    s += disc(0, -51, 7, 1.8, c, .25 if col else op, c) + ('' if col else p('M-7-50C-10-64 10-64 7-50Q8-44 9-41Q4-46 5-54Q-4-52-7-50Z', 1, 'currentColor', .85))
    s += p('M-5-8V0M5-8V0', 2.4, col=c, extra=dash)
    return f'<g transform="translate({f(x)} {f(y)}) scale({k})">{s}</g>'


def ball(x, y, r):
    s = disc(x, y, r, 1.6, CREAM, 1) + p(f'M{f(x)} {f(y - .42 * r)}l{f(.4 * r)} {f(.3 * r)}l{f(-.15 * r)} {f(.46 * r)}h{f(-.5 * r)}l{f(-.15 * r)} {f(-.46 * r)}Z', 1, INK, 1, INK)
    return s + p(f'M{f(x)} {f(y - .42 * r)}V{f(y - r)}M{f(x + .4 * r)} {f(y - .12 * r)}L{f(x + .95 * r)} {f(y - .3 * r)}M{f(x - .4 * r)} {f(y - .12 * r)}L{f(x - .95 * r)} {f(y - .3 * r)}M{f(x + .25 * r)} {f(y + .34 * r)}L{f(x + .58 * r)} {f(y + .8 * r)}M{f(x - .25 * r)} {f(y + .34 * r)}L{f(x - .58 * r)} {f(y + .8 * r)}', 1.1, col=INK)


def dress(col=GOLD):
    return p('M42 22L46 30H54L58 22L66 26L62 40L74 70H26L38 40L34 26Z', 1.8, col, 1, INK if col == GOLD else 'currentColor') + p('M38 42H62', 1.4, col=INK if col == GOLD else 'currentColor')


# ---- motifs, 100 wide and 80 high ----

def m_street():
    s = tint('M2 78V34L22 18L42 34V78Z', .4, 1.7) + tint('M42 78V34L62 18L82 34V78Z', .22, 1.7) + p('M14 78V56H26V78M54 78V56H66V78M14 40H26V48H14ZM54 40H66V48H54Z', 1.4)
    return s + p('M88 12l-4 10M96 26l-4 10M90 44l-4 10M98 58l-4 10M50 4l-3 8M12 4l-3 8M74 4l-3 8', 1.8)


def m_kitchen():
    s = tint('M6 40H94V78H6Z', .3, 1.7) + p('M20 40Q22 56 38 56T56 40Z', 1.5, BG, 1) + p('M38 40V24Q38 14 48 16V22', 2.4)
    return s + tint('M64 40V26H86V40Z', .7, 1.5) + p('M60 26H90', 2) + p('M68 18q-4-6 0-10M76 18q-4-6 0-10M84 18q-4-6 0-10', 1.6) + p('M12 62H40M62 50V74', 1.3)


def m_goal():
    s = p('M8 78V14H92V78', 3.2) + ''.join(p(f'M{x} 16V76', .9) for x in range(18, 92, 10)) + ''.join(p(f'M10 {y}H90', .9) for y in range(24, 78, 10))
    return s + ball(66, 52, 13)


def m_bench():
    s = p('M78 78C82 58 76 50 78 34', 4) + tint('M78 38C54 40 50 18 66 12C74-2 96 4 96 18C104 32 92 42 78 38Z', .45, 1.7)
    return s + p('M8 54H58M8 44H58M14 40V78M52 40V78M8 58H58', 2.6)


def m_window():
    s = p('M8 14H92V78H8Z', 1.8, BG, 1) + p('M8 14H92V78H8Z', 0, 'currentColor', .14, extra=' class="uf"') + tint('M4 4H96V16H4Z', .75, 1.6) + g(12, 14, .8, dress())
    return s + p('M74 26L64 40M82 26L68 46', 1.3)


def m_boutique():
    s = p('M12 30H88V78H12Z', 1.8, BG, 1) + ''.join(p(f'M{8 + i * 12} 10H{20 + i * 12}V28Q{14 + i * 12} 36 {8 + i * 12} 28Z', 1.3, GOLD if i % 2 == 0 else BG, 1) for i in range(7))
    return s + p('M20 42H58V70H20Z', 1.5) + g(21, 34, .5, dress()) + p('M66 78V44H80V78', 1.6) + disc(77, 62, 1.6, 0, 'currentColor', 1)


def m_road():
    s = p('M44 10H56L94 78H6Z', 1.8, 'currentColor', .2) + p('M50 16V24M50 32V44M50 54V72', 2.6, col=GOLD) + p('M2 10H98', 1.6)
    return s + p('M34 8a16 16 0 0 1 32 0Z', 1.6, GOLD, 1)


def m_heart():
    """A secret glow in a crowd."""
    s = ''.join(disc(12 + 19 * i + (9 if r else 0), 40 + 20 * r, 7, 1.3, 'currentColor', .3) for r in range(2) for i in range(5 - r))
    s += disc(50, 40, 8.5, 1.6, GOLD, 1) + ''.join(p(d, 2.2, col=GOLD) for d in ('M50 8V24M30 14L38 26M70 14L62 26M14 24L28 30M86 24L72 30',))
    return s


def m_comes():
    """A dashed golden figure stepping out of the dark."""
    s = p('M4 4H96V78H4Z', 1.6, SLATE, 1) + disc(50, 24, 9, 2, GOLD, .3, GOLD) + p('M36 70L40 40Q50 32 60 40L64 70', 2.2, GOLD, .25, GOLD, DASH)
    return s + p('M14 14V66M22 14V66M78 14V66M86 14V66', 1.2, col='#8b877d')


def m_eyes():
    s = ''
    for x in (24, 76):
        s += p(f'M{x - 20} 42Q{x} 20 {x + 20} 42Q{x} 60 {x - 20} 42Z', 2, CREAM, 1) + disc(x, 41, 9.5, 1.4, GOLD, 1) + disc(x, 41, 4, 0, INK, 1)
    return s + p('M6 22Q22 12 40 20M60 20Q78 12 94 22', 2.6)


def m_factory():
    s = tint('M4 78V44L26 30V44L48 30V44L70 30V78Z', .5, 1.8) + tint('M76 78V10H88V78Z', .7, 1.8) + p('M82 6q-8-6 2-10', 1.8)
    return s + ''.join(disc(x, 62, 6.5, 1.3, CREAM, 1) + ''.join(disc(x + a, 62 + b, .9, 0, INK, 1) for a, b in ((-2, -2), (2, -1), (0, 2.5))) for x in (18, 37, 56))


def m_spanner():
    """The oily part Geoff works on."""
    s = disc(38, 42, 27, 2.6, 'currentColor', .3) + disc(38, 42, 9, 2.2, BG, 1) + ''.join(p(d, 6) for d in ('M38 10V17M38 67V74M6 42H13M63 42H70M15 19L20 24M56 60L61 65M15 65L20 60M56 24L61 19',))
    return s + p('M66 74L90 34a9 9 0 1 1 7 4L74 78Z', 1.8, GOLD, 1)


def m_tv():
    s = tint('M8 18H92V72H8Z', .75, 1.8) + p('M16 25H70V65H16Z', 1.5, SLATE, 1) + p('M40 18L26 2M44 18L62 2', 1.8) + p('M20 72V79M80 72V79', 2.6) + disc(81, 34, 4.5, 1.3, BG, 1) + disc(81, 50, 4.5, 1.3, BG, 1)
    return s + p('M20 56H66', 1.4, col='#fff') + disc(43, 34, 4, 0, GOLD, 1) + p('M43 38V47L36 56M43 47L51 54M34 40L52 43', 2.6, col=GOLD) + disc(56, 52, 2.6, 0, '#fff', 1)


def m_bow():
    s = p('M50 40C36 20 14 18 14 32S34 52 50 42C66 52 86 46 86 32S64 20 50 40Z', 1.8, GOLD, 1) + p('M47 44C40 58 30 66 26 76M53 44C60 58 70 66 74 76', 3, col=GOLD) + disc(50, 41, 6, 1.6, GOLD, 1)
    return p('M0 38Q50 46 100 38', 2) + s


def m_shoe():
    """Little Derek's shoe on the chair."""
    return tint('M12 30H40Q46 48 74 50Q92 52 92 66H12Z', .55, 1.9) + p('M10 66H94V73H10Z', 1.6, 'currentColor', .85) + p('M40 36L52 30M46 44L58 38M52 48L64 42', 2.2, col=GOLD)


def m_whisper():
    s = head(24, 34, 10, op=.5) + head(78, 34, 10, op=.3)
    return s + p('M38 28q7 6 0 12M45 24q11 10 0 20M52 20q15 14 0 28', 2.4, col=GOLD)


def m_two():
    """Arm in arm."""
    return girl(32, 78, 1.18, .7) + girl(66, 78, 1.18, .25) + p('M41 34Q49 42 57 34', 2.4)


def m_ball():
    return ball(50, 42, 32) + p('M8 24H-6M10 42H-10M8 60H-6', 2.4, col=GOLD)


# ---- figures ----

def places():
    top = (('a boutique', m_boutique), ('open road', m_road), ('a secret', m_heart), ('he comes', m_comes), ('he is here', m_eyes))
    low = (('street', m_street), ('home', m_kitchen), ('ground', m_goal), ('canal', m_bench), ('arcade', m_window))
    s = t(170, 14, 'where her mind goes', 13.5, extra=BOLD)
    for i in range(5):
        x = 7 + i * 67
        s += g(x, 24, .57, top[i][1]()) + t(x + 28, 86, top[i][0], 12) + p(f'M{x + 28} 112V95M{x + 28} 95l-4 6M{x + 28} 95l4 6', 2, col=GOLD)
        s += g(x, 118, .57, low[i][1]()) + t(x + 28, 180, low[i][0], 12.5, extra=BOLD)
    s += p('M4 188H336', 3) + t(170, 208, 'where her feet go', 13.5, extra=BOLD)
    return svg(340, 214, 'Two rows. Where her feet go: street, home, football ground, canal, arcade. Where her mind goes: a boutique, the open road, a secret, he comes, he is here', s)


def people():
    cells = (('Sophie', m_boutique), ('Jansie', m_factory), ('Geoff', m_spanner), ('Father', m_tv), ('Mother', m_bow), ('Derek', m_shoe), ('Frank', m_whisper), ('Danny Casey', m_ball))
    s = ''
    for i, (n, fn) in enumerate(cells):
        x, y = 8 + (i % 4) * 84, 12 + (i // 4) * 94
        s += g(x + (4 if n == 'Danny Casey' else 0), y, .72, fn()) + t(x + 36, y + 76, n, 12.5, extra=BOLD)
    return svg(340, 194, 'Eight people by their things: a boutique, a biscuit factory, a motorcycle part, a television, an apron bow, a small shoe, a whisper, a football', s)


def beats():
    items = (('two friends', m_two), ('home, Geoff', m_spanner), ('the story', m_window), ('match, Jansie', m_goal), ('the canal', m_bench), ('the replay', m_eyes))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}">' + g(x, y, 1, fn()) + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'Going Places in six beats: two friends, a motorcycle part, a shop window, a goal, a bench under an elm, a pair of eyes', s)


def signpost():
    s = p('M120 24V158', 5) + p('M20 158H220', 2)
    s += p('M112 34H34L18 49L34 64H112Z', 2, GOLD, .22, GOLD, DASH) + t(70, 54, 'boutique', 13.5, extra=BOLD)
    s += p('M112 72H34L18 87L34 102H112Z', 2, GOLD, .22, GOLD, DASH) + t(70, 92, 'the stage', 13.5, extra=BOLD)
    s += tint('M128 52H208L224 67L208 82H128Z', .45, 2) + t(172, 72, 'factory', 13.5, extra=BOLD)
    s += girl(152, 158, .88, .7) + girl(182, 158, .88, .25)
    return svg(240, 166, 'A signpost. Two dashed golden arms say boutique and the stage; one solid arm says factory. Two girls stand under it', s)


def bow():
    s = p('M36 12H92V58H36Z', 1.6, SLATE, 1) + p('M64 12V58', 1.4, col='#8b877d')
    s += tint('M10 104H230V164H10Z', .18, 1.8) + p('M10 104H230', 3) + p('M52 104V84Q52 74 62 76V84', 3)
    # the mother from behind, bent to the left over the sink
    s += p('M170 164C176 130 168 108 150 88C140 78 122 74 112 82C104 90 112 104 118 118C122 134 116 150 114 164Z', 2, BG, 1)
    s += p('M170 164C176 130 168 108 150 88C140 78 122 74 112 82C104 90 112 104 118 118C122 134 116 150 114 164Z', 0, 'currentColor', .4, extra=' class="uf"')
    s += disc(98, 72, 14, 1.8, BG, 1) + disc(98, 72, 14, 0, 'currentColor', .5) + disc(110, 62, 7, 1.6, 'currentColor', .8)
    s += p('M116 92C100 100 88 100 76 106', 7) + p('M117 122Q144 130 171 124', 2.4, col=GOLD)
    s += f'<g transform="translate(116 104) scale(.56)">' + m_bow().replace(p('M0 38Q50 46 100 38', 2), '') + '</g>'
    s += p('M200 40q-6-8 0-16M210 40q-6-8 0-16M220 40q-6-8 0-16', 1.6) + tint('M192 104V84H228V104Z', .6, 1.6) + p('M190 84H230', 2)
    return svg(240, 168, 'A tired mother, seen from behind, bends over the sink under a dark window; a delicate golden bow ties her apron', s)


def pillion():
    wheel = lambda x: disc(x, 132, 24, 5) + disc(x, 132, 5, 1.6, 'currentColor', .6) + ''.join(p(f'M{x} 132l{a} {b}', 1) for a, b in ((0, -20), (0, 20), (20, 0), (-20, 0), (14, 14), (-14, -14), (14, -14), (-14, 14)))
    s = p('M4 158H236', 2.4) + wheel(70) + wheel(182)
    s += p('M70 132L104 128L122 104H156L182 132M122 104L112 128H148L156 104M156 104L166 84', 4) + tint('M124 104C126 90 152 90 160 102Z', .8, 1.8) + p('M160 82L172 78', 4)
    s += tint('M112 116H146V134H112Z', .6, 1.8) + p('M108 136L56 142', 4) + p('M76 100H124V106H76Z', 1.5, 'currentColor', .9)
    # Geoff in black leathers
    s += p('M114 100L142 106L136 126', 10.5) + p('M114 100L142 106L136 126', 7.5, col=SLATE) + p('M108 102C104 84 112 68 126 64L138 70L132 88L126 104Z', 1.8, SLATE, 1) + p('M130 72L148 86L164 82', 7.5) + p('M130 72L148 86L162 82.5', 4.5, col=SLATE) + disc(136, 52, 10, 1.6, BG, 1) + p('M126 52C124 38 146 36 147 48L136 50Z', 1, 'currentColor', .9)
    # Sophie, yellow dress and flying cape
    s += p('M92 70C66 58 52 66 22 54C34 70 24 80 14 88C44 92 66 92 88 100Z', 1.8, GOLD, .75, INK) + p('M82 102C82 84 86 74 96 70L106 74L108 90L118 102L112 114H84Z', 1.8, GOLD, 1, INK)
    s += p('M100 78L118 84', 4.500) + disc(98, 58, 9, 1.6, BG, 1) + p('M107 54C104 42 90 44 88 54C80 56 74 52 68 56C76 64 86 62 92 62Z', 1, 'currentColor', .8) + p('M100 112L108 128', 4)
    s += p('M206 40l-8 8M222 60l-10 4M208 24l-2 8M228 34l-8 6', 2.4, col=GOLD) + t(204, 18, 'applause', 12.5, extra=HAND)
    return svg(240, 158, 'Geoff in black leathers rides a motorcycle; Sophie sits behind him in a yellow dress, her cape flying', s, 4)


TELL = (('Geoff', 6, 'eyes'), ('Father', 1, 'a shop'), ('Geoff again', 10, 'a date'), ('Jansie', 2, 'no pen'), ('herself', 11, 'his freckles'))


def tellings():
    s, x = p('M4 118H336', 1.6), 0
    for i, (who, n, w) in enumerate(TELL):
        x = 36 + i * 67
        r = 9.2 * n ** .5
        cy = 108 - r
        gold = i in (2, 4)
        s += p(f'M{x - 5} {f(cy + r - 3)}L{x} 117L{x + 7} {f(cy + r - 4)}Z', 1.4, GOLD if gold else BG, 1)
        s += disc(x, cy, r, 1.7, GOLD if gold else BG, 1) + ('' if gold else disc(x, cy, r, 0, 'currentColor', .3))
        s += t(x, cy + 6, str(n), 16 if n > 1 else 13, col=INK if gold else 'currentColor', extra=BOLD)
        s += t(x, 135, who, 12, extra=BOLD) + t(x, 151, w, 12)
    return svg(340, 120, 'Speech balloons sized by the number of details in each telling: Geoff 6, her father 1, Geoff again 10, Jansie 2, herself 11', s, 38)


def secret():
    s = ''
    pos = {'Sophie': (42, 84), 'Geoff': (136, 84), 'Father': (232, 40), 'Frank': (218, 128), 'Jansie': (302, 128)}
    s += p('M62 78H112M112 78l-7-5M112 78l-7 5', 2.2) + p('M62 92H112M112 92l-7-5M112 92l-7 5', 3, col=GOLD)
    s += p('M156 74L208 50M208 50l-9 0M208 50l-6 7', 2.2) + p('M156 98L194 116M194 116l-9 0M194 116l-6-7', 2.2) + p('M240 128H278M278 128l-7-5M278 128l-7 5', 2.2)
    s += p('M164 62V108', 4, col=GOLD)
    for n, (x, y) in pos.items():
        s += disc(x, y, 18, 1.8, GOLD if n in ('Sophie', 'Geoff') else BG, 1) + t(x, y + 6, n[0], 17, col=INK if n in ('Sophie', 'Geoff') else 'currentColor', extra=BOLD) + t(x, y + 34, n, 12.5, extra=BOLD)
    s += p('M14 24H34M34 24l-7-5M34 24l-7 5', 2.2) + t(40, 28, 'the meeting', 12.5, 'start') + p('M14 44H34M34 44l-7-5M34 44l-7 5', 3, col=GOLD) + t(40, 48, 'the date', 12.5, 'start')
    return svg(340, 160, 'The meeting travels from Sophie to Geoff, then to her father, and to Frank and Jansie. The date goes only from Sophie to Geoff and stops there', s, 10)


def goal():
    s = p('M8 8H208V166H8Z', 0, 'currentColor', .14, extra=' class="uf"') + p('M8 20H208', 2.2) + p('M84 20V10H132V20', 2.6) + p('M28 20V122H188V20M68 20V54H148V20', 1.6) + p('M83 122Q108 146 133 122', 1.6)
    s += p('M32 156C48 140 54 136 66 130C92 116 100 142 122 128C140 116 130 100 116 88', 3, col=GOLD) + p('M116 88L94 24', 2.4, col=GOLD, extra=DASH)
    for x, y in ((80, 142), (122, 108)):
        s += disc(x, y, 8, 1.8, 'currentColor', .75)
    s += disc(114, 30, 7, 1.8, BG, 1) + ball(32, 156, 8) + disc(116, 88, 6, 1.6, GOLD, 1)
    s += p('M168 22V87M168 22l-4 7M168 22l4 7M168 87l-4-7M168 87l4-7', 1.6)
    for y, w, d in ((34, 'goalkeeper', 'M212 30H122'), (62, '12 yards', 'M212 58H169'), (112, 'defender', 'M212 108H131'), (146, 'defender', 'M212 142H89')):
        s += p(d, 1.1, extra=DASH) + t(216, y, w, 12.5, 'start')
    return svg(290, 166, 'The penalty area from above. A golden line runs round two defenders, then a dashed shot goes past the goalkeeper from twelve yards', s, 4)


def stairs():
    steps = ('I see him coming', 'and if he does not?', 'pangs of doubt', 'I can never show them', 'a hard burden')
    s = p('M0 4H340V206H0Z', 0, SLATE, 1)
    for i, w in enumerate(steps):
        x, y = 8 + i * 30, 66 + i * 28
        s += p(f'M{x} {y}H332', 1.6, col='#8b877d') + p(f'M{x} {y}V{y + 28}', 2.4, col=CREAM) + p(f'M{x} {y}H{x + 30}', 2.4, col=CREAM)
        s += t(x + 74, y + 19, w, 13, 'start', col=CREAM)
    s += p('M14 38L148 162', 4, col=GOLD) + ''.join(p(f'M{23 + i * 30} {f(46 + i * 27.8)}V{66 + i * 28}', 2, col=GOLD) for i in range(5))
    s += t(60, 30, '“we know how it was, Danny and me”', 13, 'start', col=GOLD, extra=BOLD) + p('M56 27L26 46', 1.2, col=GOLD, extra=DASH)
    return svg(340, 202, 'Five steps going down in the dark: I see him coming; and if he does not; pangs of doubt; I can never show them; a hard burden. A golden handrail runs all the way: we know how it was, Danny and me', s, 4)


def shadow():
    s = tint('M4 6H236V22H4Z', .75, 1.6) + t(120, 19, "ROYCE'S", 12.5, col='#fff', extra=BOLD) + p('M20 22H220V112H20Z', 1.8, BG, 1) + p('M20 22H220V112H20Z', 0, 'currentColor', .12, extra=' class="uf"')
    s += g(76, 24, .92, dress('var(--bg, #fff)')) + p('M198 30L176 62M208 40L186 72', 1.5)
    s += p('M4 146H236', 0) + p('M4 124H236', 1.6)
    s += p('M70 150L26 164H8L12 160L46 150Z', 0, 'currentColor', .45) + girl(72, 150, 1.3, .7)
    s += disc(170, 78, 10, 2, GOLD, .2, GOLD) + p('M154 150L158 108Q156 94 170 92T182 108L186 150M170 126V150', 2.2, GOLD, .2, GOLD, DASH)
    return svg(240, 164, 'Outside Royce’s window stand Sophie and a dashed golden footballer. Only Sophie has a shadow', s, 4)


def voices():
    s = ''
    names = (('she', 'from outside'), ('I', 'her thoughts'), ('you', 'her dream'), ('she', 'the crowd'))
    for i, (n, w) in enumerate(names):
        x = 4 + i * 84
        s += p(f'M{x} 4H{x + 80}V84H{x}Z', 1.7, SLATE if i in (0, 1) else BG, 1)
        if i == 0:
            s += p(f'M{x + 6} 70H{x + 74}', 1.4, col='#8b877d') + p(f'M{x + 26} 58H{x + 50}M{x + 28} 58V70M{x + 48} 58V70', 2, col=CREAM) + disc(x + 38, 44, 4, 0, CREAM, 1) + p(f'M{x + 34} 58L{x + 36} 49H{x + 40}L{x + 42} 58Z', 1, CREAM, 1, CREAM)
        if i == 1:
            s += disc(x + 40, 40, 20, 1.6, CREAM, 1, CREAM) + p(f'M{x + 6} 84C{x + 8} 62 {x + 72} 62 {x + 74} 84Z', 1, CREAM, 1, CREAM) + p(f'M{x + 19} 42C{x + 14} 8 {x + 66} 8 {x + 61} 42Q{x + 40} 24 {x + 19} 42Z', 1, '#8b877d', 1, '#8b877d') + p(f'M{x + 31} 42q4 3 7 0M{x + 43} 42q4 3 7 0', 1.8, col=INK) + p(f'M{x + 36} 51h9', 1.8, col=INK)
        if i == 2:
            s += g(x + 1, 14, .78, m_eyes())
        if i == 3:
            s += ''.join(disc(x + 9 + c * 10.4 + (5 if r % 2 else 0), 14 + r * 10, 3.6, 0, 'currentColor', .45) for r in range(7) for c in range(6 if r % 2 else 7)) + disc(x + 45.4, 54, 4.6, 1.4, GOLD, 1)
        s += t(x + 40, 104, n, 17, extra=BOLD) + t(x + 40, 121, w, 12.5)
    return svg(340, 128, 'Four pictures. She: a small figure on a bench. I: a close face. You: a pair of eyes. She: one golden dot in a crowd', s)


def bridge():
    s = tint('M0 92H54V150H0Z', .4, 2) + tint('M286 92H340V150H286Z', .4, 2)
    names = (('W', 'wish', 'Sophie'), ('O', 'outcome', 'Sophie'), ('O', 'obstacle', 'Jansie'), ('P', 'plan', 'nobody'))
    for i, (a, n, who) in enumerate(names):
        x = 56 + i * 58
        last = i == 3
        s += p(f'M{x} 84H{x + 54}V104H{x}Z', 2, 'none' if last else GOLD, 1, GOLD if last else INK, DASH if last else '') + t(x + 27, 100, a, 15, col='currentColor' if last else INK, extra=BOLD)
        s += t(x + 27, 122, n, 12.5, extra=BOLD) + t(x + 27, 138, who, 12.5, extra=HAND)
    s += girl(28, 92, .95, .7) + g(290, 52, .48, m_boutique()) + t(28, 24, 'today', 12.5) + t(312, 44, 'boutique', 12)
    return svg(340, 144, 'A bridge from today to a boutique. Sophie supplies the planks wish and outcome, Jansie the obstacle. The last plank, plan, is missing', s, 10)


def tv():
    s = g(22, 14, 1.12, m_tv()) + p('M150 150V104H222V150M142 118V150H230V118', 2.6) + tint('M150 106H222V148H150Z', .3, 1.6)
    s += tint('M160 142C158 104 166 88 186 88S214 104 212 142Z', .6, 1.8) + disc(186, 70, 14, 1.8, 'currentColor', .35) + p('M173 64Q186 50 199 64', 3) + p('M178 80Q186 84 194 80', 2)
    s += p('M4 152H236', 2) + t(76, 126, 'eyes on the hero', 12.5, extra=HAND) + t(186, 34, 'back to Sophie', 12.5, extra=HAND)
    return svg(240, 150, 'Her father sits facing the television, where a small golden footballer runs', s, 8)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (places, people, beats, signpost, bow, pillion, tellings, secret, goal, stairs, shadow, voices, bridge, tv):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
