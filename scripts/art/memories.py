"""Drawings for Class 12 English Core, Memories of Childhood (CLAUDE.md §4c).
python3 scripts/art/memories.py <out folder> writes hands, people, beats, packet, plates and homes .svg,
and the single motifs used on cards as m_<name>.svg. Shared helpers come from enemy.py and ice-core.py."""
import importlib, os, sys

en = importlib.import_module('enemy')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = en.GOLD, en.SLATE, en.svg, en.p, en.tint, en.t, en.g, en.disc, en.DASH, en.INK
BOLD, HAND, CREAM, GREY, WOOD, person, oval, grid, UF = en.BOLD, en.HAND, en.CREAM, en.GREY, en.WOOD, en.person, en.oval, en.grid, en.UF


def braid(x, y, n=6, k=1, cut=False):
    """A braid hanging down from (x, y), each plait 9 high; gold tie at the end."""
    s = ''
    for i in range(n):
        r = 7.4 - i * .45
        s += p(f'M0 {i * 9}C{-r * 1.5:.1f} {i * 9 + 1} {-r * 1.3:.1f} {i * 9 + 10} 0 {i * 9 + 11}C{r * 1.3:.1f} {i * 9 + 10} {r * 1.5:.1f} {i * 9 + 1} 0 {i * 9}Z', 1.3, SLATE, 1, GREY)
        s += p(f'M{-r * .7:.1f} {i * 9 + 3}Q0 {i * 9 + 4} {r * .5:.1f} {i * 9 + 9}', .9, col=GREY)
    y1 = n * 9 + 1
    s += p(f'M-4 {y1}H4V{y1 + 5}H-4Z', 1.1, GOLD, 1, INK) + p(f'M-3 {y1 + 5}l-2 8M0 {y1 + 5}v9M3 {y1 + 5}l2 8', 1.7, col=SLATE)
    return g(x, y, k, s)


def scissors(x, y, a=0, k=1):
    """Open scissors, blades to the right, pivot at (0, 0)."""
    s = p('M-4 2L44-13L46-10L2 5Z', 1.4, GREY, 1, INK) + p('M-4-2L44 13L46 10L2-5Z', 1.4, CREAM, 1, INK)
    s += p('M0 0L-22-9M0 0L-22 9', 3.6, col=INK) + oval(-32, -13, 11, 7.5, 3.6) + oval(-32, 13, 11, 7.5, 3.6) + disc(0, 0, 2.6, 1.1, GOLD, 1, INK)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


def parcel(x, y, k=1):
    """A small packet on a string; the hand holds the string at (0, 0)."""
    s = p('M0 0V20', 1.6) + p('M-21 20H21L24 46H-24Z', 1.7, CREAM, 1, INK) + p('M0 20V46M-23 33H23', 1.6, col=WOOD) + p('M0 20q-9-9-11-3t11 3q9-9 11-3t-11 3', 1.5, col=WOOD)
    s += oval(-12, 40, 5, 3, 0, GOLD, .75, 'none') + oval(13, 27, 4.4, 3, 0, GOLD, .75, 'none')
    return g(x, y, k, s)


def fist(x, y, k=1):
    """A hand from above holding a string that hangs at (0, 0)."""
    return g(x, y, k, p('M-30-22L-8-18Q8-18 10-8Q10 0 0 1Q-12 2-16-5L-36-10Z', 1.6, 'currentColor', .5, extra=UF) + p('M-6-8q7-1 14 1M-7-3q6 0 12 2', 1.2))


def chair(k=1):
    """Feet on y = 0, back on the left, about 34 wide and 62 high."""
    s = p('M-14 0V-62M-14-30H16M16-30V0M-14-52H-12', 4, col=WOOD) + p('M-14-60H-14M-20-62H-8', 4, col=WOOD)
    return f'<g transform="scale({k:g})">{s}</g>'


# ---- motifs, 100 wide and 80 high ----

def m_bells():
    """Three bells: draw, sit, eat."""
    s = ''
    for i, x in enumerate((18, 50, 82)):
        s += p(f'M{x - 13} 50C{x - 9} 44 {x - 10} 22 {x} 20C{x + 10} 22 {x + 9} 44 {x + 13} 50Z', 1.7, GOLD, 1, INK) + disc(x, 54, 3.4, 1.2, SLATE, 1, INK) + p(f'M{x} 20V12M{x - 5} 12H{x + 5}', 2.2) + t(x, 42, str(i + 1), 14, col=INK, extra=BOLD) + t(x, 76, ('draw', 'sit', 'eat')[i], 13)
    return s


def m_braid():
    """A child from behind, two long braids."""
    s = p('M22 80C22 58 36 50 50 50S78 58 78 80Z', 1.8, 'currentColor', .45, extra=UF) + disc(50, 28, 18, 1.8, SLATE, 1, GREY) + p('M50 10V46', 1.2, col=GREY)
    return s + braid(35, 34, 3, .95) + braid(65, 34, 3, .95)


def m_warn():
    """A whisper with a pair of scissors in it."""
    s = p('M20 4H88Q96 4 96 12V46Q96 54 88 54H46L30 70L33 54H20Q12 54 12 46V12Q12 4 20 4Z', 1.8, CREAM, 1, INK)
    return s + scissors(52, 29, 0, .74).replace('stroke="currentColor"', f'stroke="{INK}"') + p('M8 62l-5 4M14 70l-3 7', 2)


def m_bed():
    """A white bed, and somebody under it."""
    s = p('M4 78H98', 1.6) + p('M10 78V22M92 78V34', 4.4, col=GREY) + p('M10 34H92V50H10Z', 1.7, CREAM, 1, INK) + p('M14 24H36V36H14Z', 1.5, CREAM, 1, INK) + p('M12 50H90V77H12Z', 0, SLATE, 1)
    return s + ''.join(oval(x, 63, 5.4, 4, 0, CREAM, 1, 'none') + disc(x + 1, 63, 2.2, 0, INK, 1) for x in (56, 71)) + p('M12 50q6 9 13 0t13 0', 1.4, CREAM, 1, INK)


def m_chair():
    """An empty chair, a rope and a cut braid."""
    s = p('M2 78H98', 1.6) + g(34, 78, 1.12, chair()) + p('M14 44Q36 38 56 44M14 51Q36 45 56 51', 3.4, col=GOLD) + p('M56 44q9 6 4 16M56 51q5 5 2 12', 2.6, col=GOLD)
    return s + f'<g transform="translate(70 74) rotate(-78)">{braid(0, 0, 3, .62)}</g>'


def m_cut():
    """The scissors close on a braid."""
    return braid(66, 2, 6, 1.12) + scissors(36, 38, 0, .82)


def m_street():
    """The cyclist who has not got off for three days, rupee notes on his shirt."""
    s = p('M2 78H98', 1.6)
    for x in (26, 74):
        s += disc(x, 62, 15, 2.4) + p(f'M{x} 47V77M{x - 15} 62H{x + 15}M{x - 10.6} 51.4L{x + 10.6} 72.6M{x - 10.6} 72.6L{x + 10.6} 51.4', .8)
    s += p('M26 62L40 40H64L74 62M40 40L50 62H26M50 62L64 40M36 38H45M64 40L62 32L70 31', 2.4, col=GOLD)
    s += p('M41 36L50 14L64 31M42 36L55 46L50 62', 6) + disc(54, 6, 6, 1.4, 'currentColor', .8)
    return s + ''.join(p(f'M{x} {y}l9 3l-2.4 6l-9-3Z', 1.1, CREAM, 1, INK) for x, y in ((45, 17), (42, 25)))


def m_packet():
    return fist(56, 22, 1.25) + parcel(56, 23, 1.15) + p('M22 40l-9-3M20 52H9M24 64l-8 5', 1.8, col=GREY)


def m_ledge():
    """The landlord on the stone ledge, the elder bowing."""
    s = p('M2 78H98', 1.6) + p('M2 78V52H36V78Z', 1.6, GREY, .7) + p('M2 65H36M18 65V52M10 78V65M28 78V65', 1.1) + p('M0 52Q18 46 38 52V56H0Z', 1.3, WOOD, 1, INK)
    s += p('M20 48V28M20 47H38V66', 7) + disc(20, 18, 7, 1.6, 'currentColor', .75) + p('M20 34L34 36', 4.6)
    s += p('M86 78L84 52L64 40M78 78L82 54', 6, col=INK) + p('M86 78L84 52L64 40M78 78L82 54', 3.6, col=GOLD) + disc(57, 36, 6.4, 1.5, GOLD, 1, INK) + p('M66 43L54 53', 5.4, col=INK) + p('M66 43L54 53', 3, col=GOLD)
    return s + parcel(53, 53, .46)


def m_sign(words=True):
    """Which street? Without words when drawn small."""
    s = p('M2 78H98', 1.6) + p('M50 78V8', 5, col=WOOD) + p('M52 14H88L96 23L88 32H52Z', 1.7, CREAM, 1, INK) + p('M48 36H12L4 45L12 54H48Z', 1.7, CREAM, 1, INK)
    if not words:
        return s + t(29, 53, '?', 24, col=INK, extra=BOLD) + p('M60 23H80', 2.6, col=INK)
    return s + t(72, 28, 'street', 13, col=INK, extra=BOLD) + t(28, 50, 'caste?', 13, col=INK, extra=BOLD)


def m_books():
    s = p('M2 78H98', 1.6) + p('M16 64H84V77H16Z', 1.6, 'currentColor', .6, extra=UF) + p('M24 50H80V63H24Z', 1.6, GOLD, 1, INK) + p('M20 36H74V49H20Z', 1.6, SLATE, 1, GREY)
    s += p('M22 64V77M30 50V63M26 36V49', 1.3)
    return s + p('M50 30C42 22 28 22 20 26V6C28 2 42 2 50 10C58 2 72 2 80 6V26C72 22 58 22 50 30ZM50 10V30', 1.7, CREAM, 1, INK) + p('M26 11q9-2 18 3M26 17q9-2 18 3M56 14q9-5 18-3M56 20q9-5 18-3', 1.1, col=INK)


def m_blanket():
    """A blanket pulled away; soft moccasins on a bare floor."""
    s = p('M2 78H98', 1.6) + p('M8 12Q30 4 52 12T96 10L92 44Q70 52 50 44T12 46Z', 1.8, 'currentColor', .5, extra=UF)
    s += p('M10 22Q30 14 52 22T95 20M11 36Q30 28 51 35T93 34', 3, col=GOLD) + p(''.join(f'M{x} {y}v7' for x, y in ((16, 46), (26, 44), (36, 43), (46, 44), (56, 46), (66, 48), (76, 48), (86, 46))), 1.6)
    return s + ''.join(p(f'M{x} 77V66Q{x + 8} 62 {x + 14} 67Q{x + 26} 69 {x + 27} 77Z', 1.5, WOOD, 1, INK) + disc(x + 17, 71, 1.8, .8, GOLD, 1, INK) for x in (18, 54))


def m_strip():
    """Honour, dignity, respect: three words struck out."""
    s = p('M10 6H90V76H10Z', 1.8, CREAM, 1, INK)
    for i, w in enumerate(('honour', 'dignity', 'respect')):
        s += t(50, 25 + i * 22, w, 15, col=INK, extra=HAND) + p(f'M20 {20 + i * 22}H80', 1.6, col='#b98a52')
    return s


def m_pen():
    s = p('M8 26L74 14L90 62L22 76Z', 1.8, CREAM, 1, INK) + p('M22 36L66 28M25 46L58 40M28 56L48 52', 1.8, col=INK)
    return s + p('M52 52L56 40L88 6L97 14L64 48Z', 1.7, GOLD, 1, INK) + p('M52 52L56 40L64 48Z', 1.3, SLATE, 1, INK)


def m_apple():
    """The promise: red apples for those who pick them."""
    s = p('M50 28C38 18 16 24 18 46C20 66 36 78 50 72C64 78 80 66 82 46C84 24 62 18 50 28Z', 1.9, GOLD, 1, INK) + p('M50 28Q50 16 57 8', 3.4, col=WOOD)
    return s + tint('M56 16C64 6 78 8 82 14C76 22 64 24 56 16Z', .55, 1.5) + p('M27 44Q27 34 36 32', 2.4, col=CREAM)


def m_seed():
    """Karukku: a saw-edged leaf and a seed that sprouts."""
    n = 9
    up = ''.join(f'L{8 + i * 8 + 4} {34 - 12 * (1 - abs(i - 4) / 6):.1f}L{8 + (i + 1) * 8} {38 - 12 * (1 - abs(i + 1 - 4) / 6):.1f}' for i in range(n))
    dn = ''.join(f'L{80 - i * 8 - 4} {46 + 12 * (1 - abs(4 - i) / 6):.1f}L{80 - (i + 1) * 8} {42 + 12 * (1 - abs(4 - i - 1) / 6):.1f}' for i in range(n))
    s = f'<g transform="translate(-2 -12) rotate(-8 50 40)">' + p(f'M2 40L8 38{up}L92 40L80 42{dn}Z', 1.5, 'currentColor', .5, extra=UF) + p('M2 40H92', 1.6) + '</g>'
    return s + p('M4 78H96', 1.4) + oval(72, 72, 9, 6, 1.6, GOLD, 1, INK) + p('M72 66Q72 58 78 54', 2.4) + tint('M78 54Q86 46 92 52Q86 60 78 54Z', .5, 1.3)


# ---- figures ----

def hands():
    """Hands that take hold of one child, hands kept away from the other; both pick up a pen."""
    s = t(86, 14, 'taken hold of', 14, extra=BOLD) + t(264, 14, 'not to be touched', 14, extra=BOLD)
    rows = ((m_blanket, 'Blanket', 'stripped off', m_packet, 'String', 'hand stays off'), (m_chair, 'Chair', 'tied fast', m_ledge, 'Bow', 'to a seated man'),
            (m_cut, 'Scissors', 'a braid gone', lambda: m_sign(False), 'Street', 'to learn caste'), (m_pen, 'Pen', 'articles, 1900', m_pen, 'Pen', 'Karukku, 1992'))
    for i, (a, h1, b1, c, h2, b2) in enumerate(rows):
        y, last = 24 + i * 62, i == 3
        for x, fn, h, b in ((4, a, h1, b1), (182, c, h2, b2)):
            s += p(f'M{x} {y}H{x + 170}V{y + 54}H{x}Z', 1.8 if last else 0, GOLD if last else 'currentColor', .2 if last else .1, GOLD, '' if last else UF)
            s += g(x + 4, y + 5, .56, fn()) + t(x + 66, y + 24, h, 14.5, 'start', extra=BOLD) + t(x + 66, y + 42, b, 12.5, 'start')
    return svg(356, 270, 'Two columns. Taken hold of: blanket stripped off, chair and rope, scissors. Not to be touched: a packet held by its string, a low bow, a question about the street. At the foot of both columns, a pen', s)


def people():
    return grid(((m_braid, 'Zitkala-Sa'), (m_warn, 'Judewin'), (m_bells, 'the school'), (m_seed, 'Bama'), (m_books, 'Annan'), (m_ledge, 'elder, landlord')),
                'Who is who by one thing each: two long braids, a whispered warning, three bells, a saw-edged leaf and a seed, a pile of books, an elder bowing to a seated landlord', False)


def beats():
    return grid(((m_bells, 'three bells'), (m_bed, 'the bed'), (m_cut, 'the braid'), (m_street, 'the street'), (m_packet, 'the packet'), (m_books, 'the books')),
                'Six beats: three bells, eyes under a white bed, scissors at a braid, a cyclist with rupee notes on his shirt, a packet held by its string, a pile of books', True)


def packet():
    """What lies between a hand and a vadai: string, paper, leaf."""
    s = fist(150, 40, 1.5) + p('M150 40V72', 2.2, col=WOOD)
    s += p('M64 72H236L248 176H52Z', 1.9, CREAM, 1, INK) + oval(92, 160, 13, 7, 0, GOLD, .55, 'none') + oval(214, 92, 11, 7, 0, GOLD, .55, 'none')
    s += p('M80 88H220L228 164H72Z', 1.7, 'currentColor', .5, extra=UF) + p('M76 126H224M100 88L96 126M125 88L122 126M150 88V126M175 88L178 126M200 88L204 126M94 164L98 126M124 164V126M176 164V126M206 164L202 126', .9)
    for x, y in ((120, 128), (178, 128)):
        s += disc(x, y, 23, 1.7, GOLD, 1, INK) + disc(x, y, 6.5, 1.5, SLATE, 1, INK) + p(f'M{x - 14} {y - 8}l3-3M{x + 9} {y - 13}l3 2M{x - 11} {y + 12}l3 2M{x + 12} {y + 8}l3-2', 1.6, col=INK)
    s += p('M150 72q-20-17-26-5t26 5q20-17 26-5t-26 5', 2.2, col=WOOD)
    return svg(300, 180, 'The packet cut open: a hand holds the string; under it paper with oil stains, then a banana leaf, then two vadais', s, 4)


def plates():
    """The fairness study: 1 against 4, then 4 against 1."""
    s = ''
    for x, a, b, head, foot in ((86, 1, 4, 'I get less', 'refused in all 7'), (260, 4, 1, 'I get more', 'refused in 3 of 7')):
        s += t(x, 16, head, 14, extra=BOLD)
        for cx, n, who in ((x - 40, a, 'me'), (x + 40, b, 'the other')):
            s += oval(cx, 60, 34, 25, 1.8, CREAM, 1, INK) + oval(cx, 60, 25, 17, 1, 'none', None, GREY)
            pts = ((0, 0),) if n == 1 else ((-10, -6), (10, -6), (-10, 8), (10, 8))
            s += ''.join(disc(cx + dx, 60 + dy, 6, 1.3, GOLD, 1, INK) for dx, dy in pts) + t(cx, 102, who, 13)
        s += t(x, 124, foot, 13.5, extra=BOLD)
    return svg(346, 132, 'Two offers. I get one sweet and the other child four: refused in all seven countries. I get four and the other child one: refused in three of seven', s + p('M173 8V126', 1.4, extra=DASH), 0)


def homes():
    """A hundred homes; twenty-seven admit it."""
    s = ''
    for i in range(100):
        x, y, hit = 8 + (i % 20) * 16.4, 8 + (i // 20) * 19, i < 27
        s += p(f'M{x:.1f} {y + 14}V{y + 6}L{x + 6:.1f} {y}L{x + 12:.1f} {y + 6}V{y + 14}Z', 1.2 if hit else 0, GOLD if hit else 'currentColor', 1 if hit else .3, INK, '' if hit else UF)
    return svg(344, 108, 'A hundred small houses, twenty-seven of them gold', s, 0)


def words():
    """One verb, two losses."""
    s = g(8, 6, 1.12, m_blanket()) + g(156, 6, 1.12, m_strip()) + t(64, 116, 'her shoulders', 13.5) + t(212, 116, 'a whole people', 13.5)
    return svg(276, 124, 'A blanket pulled away, and a card on which the words honour, dignity and respect are struck out', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (hands, people, beats, packet, plates, homes, words):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
    for fn, lab in ((m_bells, 'Three bells: draw, sit, eat'), (m_cut, 'Scissors closing on a long braid'), (m_street, 'A cyclist with rupee notes pinned to his shirt'), (m_bed, 'Two eyes in the dark under a white bed'),
                    (m_ledge, 'An elder bows and holds out a packet to a landlord on a stone ledge'), (m_books, 'An open book on a pile of books'), (m_sign, 'A signpost: street, caste?'), (m_apple, 'A golden apple'),
                    (m_seed, 'A saw-edged palmyra leaf above a sprouting seed'), (m_braid, 'A child from behind with two long braids'), (m_warn, 'A speech bubble with scissors in it'), (m_pen, 'A pen on a written page')):
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(svg(106, 82, lab, g(2, 0, 1, fn())))
