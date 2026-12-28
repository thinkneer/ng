"""Drawings for Class 12 English Core, The Enemy (CLAUDE.md §4c).
python3 scripts/art/enemy.py <out folder> writes hands, people, beats, mirror, knew, signals, kidney and captives .svg,
and the single motifs used on cards as m_<name>.svg. Shared helpers come from aunt-jennifer.py and ice-core.py."""
import importlib, math, os, sys
from ink import f

aj = importlib.import_module('aunt-jennifer')
ic = importlib.import_module('ice-core')
GOLD, SLATE, svg, p, tint, t, g, disc, DASH, INK = aj.GOLD, aj.SLATE, aj.svg, aj.p, aj.tint, aj.t, aj.g, aj.disc, aj.DASH, aj.INK
BOLD, HAND, CREAM, GREY, person, oval, ripple, grid = aj.BOLD, aj.HAND, aj.CREAM, aj.GREY, aj.person, aj.oval, ic.ripple, ic.grid
WOOD = '#b98a52'
UF = ' class="uf"'


def lying(k=1, col='currentColor', op=.5):
    """Someone lying on their back, head to the left, about 88 wide; the mat is y = 0."""
    c = '' if col == GOLD else UF
    edge = INK if col == GOLD else 'currentColor'
    s = disc(-36, -9, 8, 1.6, col, op, edge) + p('M-26-3C-26-15-16-17-4-17C10-17 24-14 44-11V-3Z', 1.6, col, op, edge, c)
    return f'<g transform="scale({k:g})">{s}</g>'


def syringe(x, y, a, k=1):
    s = p('M-24-6H10V6H-24Z', 1.7, CREAM, 1, INK) + p('M-14-5H9V5H-14Z', 0, GOLD, 1) + p('M10-3H15V3H10Z', 1.3, GREY, 1, INK) + p('M15 0H34', 1.8) + p('M-24 0H-36M-36-6V6M-24-9V9', 2.4)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


def scalpel(x, y, a, k=1):
    s = p('M-40-3H10V3H-40Q-44 0-40-3Z', 1.6, GREY, 1, INK) + p('M10-3L34-5Q40 2 22 5L10 3Z', 1.6, CREAM, 1, INK) + p('M-30 0H0', 1, col=INK)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


def bullet(x, y, a, k=1):
    s = p('M-10-5H2Q12-4 14 0Q12 4 2 5H-10Z', 1.5, GOLD, 1, INK) + p('M-6-5V5M-3-5V5', 1.1, col=INK)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


def torch(x, y, a=0, k=1, beam=True):
    s = p('M22-10L58-24V24L22 10Z', 0, GOLD, .45) if beam else ''
    s += p('M-24-6H8L20-11V11L8 6H-24Q-28 0-24-6Z', 1.7, SLATE, 1, GREY) + p('M20-11V11', 2.4, col=GOLD) + p('M-8-6h6', 2.4, col=CREAM)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{s}</g>'


# ---- motifs, 100 wide and 80 high ----

def m_moss():
    """Sea moss pressed on a wound."""
    s = p('M4 52C20 34 80 34 96 52V74H4Z', 1.7, 'currentColor', .4, extra=UF) + p('M42 50Q50 44 60 50L56 58H46Z', 0, INK, .85)
    s += ''.join(p(f'M{x} {y}q-7-12-1-20M{x} {y}q1-12 9-17M{x} {y}q-10-6-16-6M{x} {y}q9-5 16-3', 2.6, col=GOLD) for x, y in ((40, 48), (52, 50), (63, 48)))
    return s


def m_knife():
    return scalpel(52, 28, 16) + bullet(50, 62, 0, 1.5)


def m_spoon():
    """Hana's porcelain spoon and a bowl."""
    s = p('M18 48H82Q80 74 58 76H42Q20 74 18 48Z', 1.9, 'currentColor', .5, extra=UF) + oval(50, 48, 32, 6, 1.7, CREAM, 1, INK)
    s += p('M54 46C50 40 58 34 64 36L92 10L97 14L72 42C70 50 58 52 54 46Z', 1.6, GOLD, 1, INK)
    return s + p('M26 34q-5-6 0-12t0-12M40 32q-5-6 0-12t0-12', 1.8)


def m_cap():
    s = p('M10 46C2 26 20 10 50 10S98 26 90 46Z', 1.9, CREAM, 1, INK) + p('M12 44H88V62Q50 72 12 62Z', 1.8, SLATE, 1, GREY)
    return s + t(50, 59.5, 'U.S. NAVY', 12.5, col=GOLD, extra=BOLD) + p('M24 26Q36 18 50 19', 1.2, col=INK) + p('M80 64l8 12M84 63l12 8', 2.4)


def m_medal():
    """The General: a medal on a sick man's pillow."""
    s = p('M6 44Q2 36 14 38Q50 30 86 38Q98 36 94 46Q98 62 94 72Q98 80 84 77Q50 82 16 77Q2 80 6 70Q2 58 6 44Z', 1.8, CREAM, 1, INK)
    s += p('M38 2H62V26L50 34L38 26Z', 1.6, 'currentColor', .55, extra=UF) + p('M46 2V30M54 2V30', 1.4)
    pts = ' '.join(f'{"L" if i else "M"}{f(50 + (17 if i % 2 == 0 else 7.5) * math.sin(i * math.pi / 5))} {f(50 - (17 if i % 2 == 0 else 7.5) * math.cos(i * math.pi / 5))}' for i in range(10))
    return s + p(pts + 'Z', 1.6, GOLD, 1, INK)


def m_mum():
    """A chrysanthemum."""
    s = p('M50 40C48 56 52 66 48 80', 3) + tint('M49 62C38 52 26 54 20 62C30 70 42 70 49 62ZM50 70C60 58 72 60 78 68C68 76 58 76 50 70Z', .5, 1.5)
    for n, r, w in ((16, 27, 4), (12, 18, 3.6)):
        s += ''.join(f'<g transform="translate(50 30) rotate({f(i * 360 / n)})">{p(f"M0 0C{-w} {-r * .6:g} {-w} {-r * .95:g} 0 {-r}C{w} {-r * .95:g} {w} {-r * .6:g} 0 0Z", 1.1, GOLD, 1, INK)}</g>' for i in range(n))
    return s + disc(50, 30, 5, 1.2, CREAM, 1, INK)


def m_bucket():
    """The wooden bucket and the small clean towel."""
    s = p('M20 32H80L74 76H26Z', 1.9, WOOD, 1, INK) + oval(50, 32, 30, 7, 1.8, CREAM, 1, INK) + p('M23 48H77M25 64H75', 2.6, col=INK) + p('M36 39L38 75M50 39V76M64 39L62 75', 1, col=INK)
    s += p('M62 28H94V34L90 58H70L66 34Z', 1.6, CREAM, 1, INK) + p('M69 50H91', 2, col=GOLD)
    return s + p('M34 20q-5-5 0-10t0-9M48 20q-5-5 0-10t0-9', 1.8)


def m_beach():
    """A man face down on the sand, out of the mist."""
    s = p('M0 62Q30 54 100 60V80H0Z', 1.4, CREAM, 1, INK) + p('M0 30C10 20 22 20 28 32C24 28 18 30 20 36C26 44 40 48 54 52Q26 58 0 56Z', 1.6, 'currentColor', .5, extra=UF)
    s += p('M4 12H42M54 12H92M20 22H70M80 24H98', 2.2, col=GREY)
    s += '<g transform="translate(62 70) rotate(4)">' + p('M-26-2C-24-12-8-14 6-12C18-11 26-7 34-5L33 0H-26Z', 1.6, SLATE, 1, GREY) + disc(-33, -4, 7.5, 1.5, GOLD, 1, INK) + p('M-20-4L-40 4', 4, col=GREY) + '</g>'
    return s


def m_drawer():
    """A letter of one line, shut away."""
    s = p('M6 30H94V78H6Z', 1.9, WOOD, 1, INK) + p('M14 52H86V74H14Z', 1.6, WOOD, 1, INK) + p('M10 34H90V48H10Z', 0, INK, .8)
    s += p('M24 4H74V44H24Z', 1.6, CREAM, 1, INK) + p('M31 14H66', 2.4, col=INK) + p('M31 22H52', 2.4, col=INK)
    return s + p('M4 46H96V56H4Z', 1.7, WOOD, 1, INK) + disc(50, 64, 4, 1.4, GOLD, 1, INK)


def m_door():
    """The outer partition, left open on the dark garden."""
    s = p('M6 6H94V74H6Z', 0, SLATE, 1) + p('M40 74q-3-12-9-17M42 74q0-14 5-20M46 74q4-10 11-13M58 74q-1-8-5-12', 1.8, col=GREY)
    s += ''.join(p(f'M{x} 6H{x + 30}V74H{x}Z', 1.8, CREAM, 1, INK) + p(f'M{x + 10} 6V74M{x + 20} 6V74M{x} 29H{x + 30}M{x} 52H{x + 30}', 1.2, col=INK) for x in (0, 70))
    return s + p('M0 4H100M0 76H100', 4) + p('M44 68c3-3 7-3 9 0M55 63c3-3 7-3 9 0', 2.2, col=GOLD)


def boat(k=1):
    """Waterline y = 0, about 80 wide, loaded with quilts."""
    s = p('M-20-14Q-20-26-8-26H12Q22-26 22-14Z', 1.6, 'currentColor', .5, extra=UF) + p('M-20-19H22', 1.4) + p('M-42-16H42L32 4H-32Z', 1.8, WOOD, 1, INK) + p('M-40-9H39', 1.2, col=INK) + p('M-2-24L30 10', 2.6)
    return f'<g transform="scale({k:g})">{s}</g>'


def m_boat():
    return p('M4 24V74', 5, col=WOOD) + p('M5 38Q10 48 16 44', 1.8, col=GOLD) + g(56, 58, .94, boat()) + ripple(0, 98, 66) + ripple(6, 92, 75)


def m_veranda():
    """The dark sea, and no light on the island."""
    s = p('M0 4H100V54H0Z', 0, SLATE, 1) + ''.join(p(f'M{a} {y}H{b}', 1.3, col=GREY) for a, b, y in ((4, 26, 42), (70, 96, 40), (38, 60, 50))) + p('M34 32C40 20 48 24 52 18C58 14 66 24 72 32Z', 0, INK, 1) + p('M34 32H72', 1.2, col=GREY)
    s += disc(53, 11, 5, 1.4, col=GOLD).replace('/>', DASH + '/>')
    return s + p('M0 58H100', 3.4) + ''.join(p(f'M{x} 58V78', 2.4) for x in (8, 24, 60, 76, 92)) + person(42, 79, .66, 1, GOLD)




def m_label():
    """A label is not a man: enemy crossed out, patient written under it."""
    s = p('M22 8H96V56H22L6 32Z', 1.9, CREAM, 1, INK) + disc(20, 32, 4, 1.6, SLATE, 1, INK) + p('M17 34Q2 48 8 72', 2, col=GOLD)
    s += t(60, 28, 'enemy', 14.5, col=INK, extra=BOLD) + p('M36 24H84', 2.2, col=INK) + t(60, 47, 'patient', 14.5, col=INK, extra=HAND) + p('M36 51H84', 2.6, col=GOLD)
    return s + g(52, 78, .82, lying())


# ---- figures ----

def people():
    return grid(((m_knife, 'Dr Sadao'), (m_spoon, 'Hana'), (m_cap, 'Tom'), (m_medal, 'the General'), (m_mum, 'the gardener'), (m_bucket, 'Yumi')),
                'Who is who by one thing each: a surgeon’s knife and a bullet, a porcelain spoon and bowl, a U.S. Navy cap, a medal on a pillow, a chrysanthemum, a wooden bucket and towel', False)


def beats():
    return grid(((m_beach, 'the beach'), (m_bucket, 'the washing'), (m_knife, 'the bullet'), (m_drawer, 'the drawer'), (m_door, 'three nights'), (m_boat, 'the boat')),
                'Six beats: a man face down on the sand, a bucket and towel, a knife and a bullet, a one-line letter in a drawer, a door left open on a dark garden, a loaded boat', True)


def hands():
    """What he says against what his hands do."""
    s = t(82, 14, 'his words', 13, extra=BOLD) + t(258, 14, 'his hands', 13, extra=BOLD)
    rows = ((('Best to put him', 'back in the sea.'), m_moss, 'Moss', 'pack the wound'), (('There is no reason', 'he should live.'), m_knife, 'Knife', 'free the bullet'),
            (('I do not want', 'this man to live.'), lambda: syringe(48, 40, 28, 1.15), 'Needle', 'inject, and he lives'), (('I ought to give', 'you to the police.'), m_drawer, 'Drawer', 'hide the report'),
            (('It is only', 'inconvenient.'), m_boat, 'Boat', 'load it for him'))
    for i, (a, fn, h, b) in enumerate(rows):
        y = 24 + i * 60
        s += p(f'M12 {y}H138Q146 {y} 146 {y + 8}V{y + 18}L160 {y + 24}L146 {y + 30}V{y + 40}Q146 {y + 48} 138 {y + 48}H12Q4 {y + 48} 4 {y + 40}V{y + 8}Q4 {y} 12 {y}Z', 1.6, CREAM, 1, INK)
        s += t(75, y + 21, a[0], 13, col=INK, extra=HAND) + t(75, y + 38, a[1], 13, col=INK, extra=HAND)
        s += g(168, y + 2, .58, fn()) + t(234, y + 21, h, 14, 'start', extra=BOLD) + t(234, y + 38, b, 12.5, 'start')
    return svg(352, 318, 'Two columns. His mouth says: best to put him back in the sea; no reason he should live; I do not want this man to live; I ought to give you to the police; it is only inconvenient. His hands pack the wound, free the bullet, inject, hide the report, load the boat', s)


def mirror():
    s = p('M170 8V150', 1.6, extra=DASH)
    for x, a, nurse, sick in ((86, 'America, then', 'the landlady', 'Sadao'), (256, 'Japan, now', 'Sadao', 'Tom')):
        s += t(x, 18, a, 14, extra=BOLD) + p(f'M{x - 62} 116H{x + 62}V122H{x - 62}Z', 1.4, CREAM, 1, INK)
        flip = 1 if x < 170 else -1
        s += f'<g transform="translate({x - 14 * flip} 115) scale({flip} 1)">{lying(.92, GOLD if sick == "Sadao" else "currentColor", 1 if sick == "Sadao" else .5)}</g>'
        s += person(x + 44 * flip, 115, 1.24, 1 if nurse == 'Sadao' else .5, GOLD if nurse == 'Sadao' else 'currentColor')
        s += t(x - 24 * flip, 84, sick, 13, extra=BOLD) + t(x + 38 * flip, 36, nurse, 13, extra=BOLD)
        s += t(x, 140, 'nursed, and still', 12.5) + t(x, 155, 'repulsive', 13.5, extra=HAND)
    return svg(340, 162, 'Two sickbeds facing each other. In America the landlady nurses Sadao; in Japan Sadao nurses Tom. In both, the kind act does not remove the disgust', s)


def eye(x, y, k=1, on=True):
    if on:
        return g(x, y, k, p('M-15 0Q0-14 15 0Q0 14-15 0Z', 1.6, GOLD, 1, INK) + disc(0, 0, 5, 0, INK, 1))
    return g(x, y, k, p('M-15-2Q0 10 15-2M-9 4l-3 5M0 5V11M9 4l3 5', 1.8, col=GREY))


def knew():
    cols = ('Sadao', 'Hana', 'servants', 'General', 'Tom')
    rows = (('a man is', 'in the house', (1, 1, 1, 1, 1)), ('killers will', 'come at night', (1, 0, 0, 1, 0)), ('the boat', 'is his work', (1, 0, 0, 0, 1)))
    s = ''.join(t(118 + i * 56, 16, c, 12.5, extra=BOLD) for i, c in enumerate(cols))
    for r, (a, b, v) in enumerate(rows):
        y = 26 + r * 50
        s += p(f'M4 {y}H366V{y + 44}H4Z', 0, 'currentColor', .13 if r % 2 == 0 else .05, extra=UF) + t(10, y + 19, a, 12.5, 'start') + t(10, y + 35, b, 12.5, 'start', extra=BOLD)
        s += ''.join(eye(118 + i * 56, y + 22, .95, bool(k)) for i, k in enumerate(v))
    return svg(370, 178, 'Who knew what. All five know a man is in the house. Only Sadao and the General know killers will come. Only Sadao and Tom know the boat is Sadao’s work', s)


def signals():
    s = p('M4 4H336V84H4Z', 0, '#4d4a43', 1) + p('M4 84H336V126H4Z', 0, SLATE, 1)
    s += p('M218 84A22 22 0 0 1 262 84Z', 0, GOLD, 1) + ''.join(p(f'M{a} {y}H{b}', 1.3, col=GREY) for a, b, y in ((110, 146, 100), (214, 264, 96), (150, 190, 114), (270, 320, 112)))
    s += p('M4 126V74L30 62L70 66L92 92L118 126Z', 1.4, GREY, 1, INK) + p('M22 62V42H62V62Z', 1.5, CREAM, 1, INK) + p('M14 44L42 28L70 44Z', 1.5, SLATE, 1, GREY) + p('M34 62V50H46V62', 1.3, col=INK)
    s += p('M142 86C150 72 160 76 168 68C178 62 188 74 200 86Z', 1.4, INK, 1, GREY) + disc(171, 64, 3.6, 0, GOLD, 1) + p('M171 54V48M179 57l5-4M163 57l-5-4', 2, col=GOLD)
    s += p('M286 92H328L320 102H294Z', 1.4, WOOD, 1, INK) + p('M306 92V62M306 64L324 84H306Z', 1.4, CREAM, 1, CREAM)
    s += t(42, 20, 'Sadao', 13, col=CREAM, extra=BOLD) + t(171, 40, 'the island', 13, col=CREAM, extra=BOLD) + t(292, 52, 'Korean boat', 13, col=CREAM, extra=BOLD)
    for i, (n, a, b) in enumerate(((2, 'two flashes', 'my food is gone'), (1, 'one flash', 'all right, still here'), (0, 'no light', 'he has gone'))):
        x = 60 + i * 110
        s += p(f'M{x - 52} 136H{x + 52}V166H{x - 52}Z', 1.3, SLATE, 1, GREY)
        s += ''.join(g(x + dx, 151, 1, disc(0, 0, 5, 0, GOLD, 1) + p('M0-8V-12M0 8V12M8 0H12M-8 0H-12', 1.8, col=GOLD)) for dx in ((-16, 16) if n == 2 else (0,) if n else ()))
        s += t(x, 182, a, 13, extra=BOLD) + t(x, 198, b, 12)
    return svg(340, 204, 'Sadao’s house on the rocks, the dark island with one light, a Korean fishing boat and the sun going under the horizon. Two flashes: my food is gone. One: all right, still here. No light: he has gone', s)


def kidney():
    """The lower back seen from behind, so his right is on our right."""
    s = tint('M58 4C52 40 66 70 62 96C58 118 48 132 46 156H194C192 132 182 118 178 96C174 70 188 40 182 4Z', .2, 2)
    s += ''.join(p(f'M113 {y}H127V{y + 9}H113Z', 1.2, CREAM, 1, INK) for y in range(6, 150, 13))
    s += p('M106 14C90 22 78 38 74 56M108 32C94 40 84 52 82 66M134 14C150 22 162 38 166 56M132 32C146 40 156 52 158 66', 3, col=GREY)
    s += p('M98 62C84 58 78 72 80 84C82 98 94 104 100 98C104 92 96 88 97 82S104 68 98 62Z', 1.7, 'currentColor', .65, extra=UF)
    s += p('M142 68C156 64 162 78 160 90C158 104 146 110 140 104C136 98 144 94 143 88S136 74 142 68Z', 1.7, 'currentColor', .65, extra=UF)
    s += bullet(164, 112, -140, .9)
    s += p('M172 114H204', 1.4) + t(208, 111, 'the bullet: near', 13, 'start', extra=BOLD) + t(208, 127, 'the kidney, not in it', 13, 'start', extra=BOLD)
    s += p('M162 84H204', 1.4) + t(208, 81, 'right kidney', 13, 'start') + t(208, 40, 'the backbone', 13, 'start') + p('M130 36H204', 1.4)
    return svg(344, 160, 'The lower back seen from behind: backbone, two kidneys, and a golden bullet lying just below and outside the right kidney', s)


def captives():
    s = ''
    for x0, n, a, b in ((8, 27, 'held by Japan', '27 in 100 died'), (190, 4, 'held by Germany and Italy', '4 in 100 died')):
        cells = [f'M{x0 + (i % 10) * 14} {6 + (i // 10) * 14}h11v11h-11Z' for i in range(100)]
        s += p(''.join(cells[n:]), 1, 'currentColor', .28, extra=UF) + p(''.join(cells[:n]), 1.4, SLATE, 1, GOLD)
        s += t(x0 + 69, 164, b, 14, extra=BOLD) + t(x0 + 69, 181, a, 12.5)
    return svg(340, 188, 'Two squares of a hundred prisoners. Of those held by Japan 27 in 100 died; of those held by Germany and Italy 4 in 100 died', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (hands, people, beats, mirror, knew, signals, kidney, captives):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
    for fn, lab in ((m_beach, 'A man face down on the sand, a wave and mist behind him'), (m_spoon, 'A porcelain spoon and a steaming bowl'), (m_door, 'A sliding door left open on a dark garden, two footprints outside'),
                    (m_veranda, 'A man on a veranda looks at a dark island with no light'), (m_label, 'A label on which enemy is crossed out and patient is written, above a man lying down')):
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(svg(106, 82, lab, g(2, 0, 1, fn())))
