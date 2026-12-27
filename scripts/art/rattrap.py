"""Drawings for Class 12 English Core, The Rattrap (CLAUDE.md §4c).
python3 scripts/art/rattrap.py <out folder> writes baits, pouch, circles, forge, hats, door, days, gift, letter, five,
beats, people and voices .svg. Shared helpers come from last-lesson.py and lost-spring.py."""
import importlib, math, os, sys
from shapely.geometry import Polygon
from ink import f, hatch

ll = importlib.import_module('last-lesson')
ls = importlib.import_module('lost-spring')
GOLD, svg, p, tint, t, g, disc, DASH, INK = ll.GOLD, ll.svg, ll.p, ll.tint, ll.t, ll.g, ls.disc, ls.DASH, ls.INK
BOLD = ' font-weight="700"'
PAPER = '#fbf6e8'


def cage(door='open', col='currentColor', w=1.5):
    """A wire rattrap, 0..104 wide and 0..70 high; the door is on the left."""
    s = p('M12 26H92V66H12ZM12 26L24 14H104V54L92 66M92 26L104 14', w, col=col)
    s += p(''.join(f'M{x} 26V66M{x} 26l12-12' for x in range(22, 92, 10)) + 'M12 46H92M96 22V62M100 18V58', w * .55, col=col)
    s += p('M50 14q8-10 16 0', w, col=col)
    if door == 'open':
        s += p('M12 26L-14 6M12 26L24 14L-2-6L-14 6M3 19L15 7M-6 12L6 0', w * 1.15, col=GOLD)
    else:
        s += p('M12 26V66M7 30V62M12 36H7M12 46H7M12 56H7', w * 1.5, col=GOLD)
    return s


def note(x, y, k=1, a=0):
    """A ten-kronor note."""
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({k})">' + p('M-17-9H17V9H-17Z', 1.3, GOLD, 1)
            + p('M-13-5H13V5H-13Z', .7, col=INK) + (t(0, 4, '10', 10, col=INK, extra=BOLD) if k >= .9 else p('M-4-3V3M1-3h4v6h-4Z', 1.4, col=INK)) + '</g>')


def slouch(k=1):
    """Soft wide hat, brim centre at (0, 0)."""
    return p('M-21 2C-12-3-12-6-11-13C-9-22 9-23 11-13C12-6 13-4 22 1C10 7-9 7-21 2Z', 1.2, 'currentColor', .88) + p('M-11-7Q0-2 11-7', 1.4, col=GOLD)


def face(hat=True):
    """The peddler's head, chin at y about 26; brim at y = -8."""
    s = disc(0, 0, 13, 1.4, 'currentColor', .14)
    s += p('M-13 2C-13 20-6 36 0 40C6 36 13 20 13 2C8 8 5 6 0 6S-8 8-13 2Z', 1.1, 'currentColor', .62)
    s += '<circle cx="-5" cy="-2" r="1.700"/><circle cx="5" cy="-2" r="1.700"/>' + p('M0-1v5', 1)
    return s + (g(0, -9, .82, slouch()) if hat else p('M-13-1C-14-14-6-17 0-16S14-14 13-1C9-7 6-9 0-9S-9-7-13-1Z', 1, 'currentColor', .75))


def peddler(traps=True, stick=True):
    """Standing, feet at (0, 0), about 112 high."""
    s = p('M-8-34V-2M8-34V-2', 5.5) + p('M-14 0h9M4 0h10', 4)
    s += tint('M-13-80C-20-70-22-50-20-30L-15-34L-11-27L-6-33L0-26L6-33L11-27L16-34L20-29C22-50 20-70 13-80Z', .42, 1.6)
    s += p('M-15-72L-25-46M15-72L26-50', 5.5)
    if stick:
        s += p('M28-64L31 0', 2.2)
    s += g(0, -90, .74, face())
    if traps:
        s += g(-15, -62, .16, cage('shut', w=6)) + g(-3, -53, .17, cage('shut', w=6)) + p('M-10-74L-6-60M8-74L4-52', .9)
    return s


def edla():
    """Feet at (0, 0), about 100 high, facing left."""
    s = tint('M-9-66C-12-50-13-44-13-40C-20-24-24-10-25 0H22C20-14 16-28 11-40C11-48 11-56 9-66Z', .3, 1.6)
    s += p('M-13-40Q0-35 11-40', 1.6, col=GOLD) + p('M-12 0Q-10-20-5-34M8 0Q7-20 4-34', .8)
    s += disc(-1, -78, 9, 1.4, 'currentColor', .14) + p('M8-80C10-90 2-92-3-90C-9-88-10-82-10-80C-4-84 2-84 4-80C4-74 6-70 8-68C12-72 12-78 8-80Z', 1, 'currentColor', .75) + disc(9, -84, 4.4, 1, 'currentColor', .75)
    return s


def ironmaster():
    """Feet at (0, 0), about 116 high."""
    s = p('M-9-40V-2M9-40V-2', 7) + p('M-16 0h10M5 0h11', 4.4)
    s += tint('M-14-84C-24-76-25-56-22-34H22C25-56 24-76 14-84Z', .5, 1.6) + p('M0-80V-36', 1) + ''.join(disc(4, y, 1.5, 0, GOLD, 1) for y in (-72, -62, -52))
    s += disc(0, -95, 10, 1.4, 'currentColor', .14) + p('M-10-94C-9-80-4-76 0-76S9-80 10-94C6-88-6-88-10-94Z', 1, 'currentColor', .35)
    s += '<circle cx="-4" cy="-97" r="1.300"/><circle cx="4" cy="-97" r="1.300"/>'
    return s + p('M-15-103H15M-10-103V-119H10V-103Z', 1.8, 'currentColor', .85)


def trunk(x, y0, y1, w=9, op=.4):
    s = tint(f'M{x - w / 2} {y1}C{x - w * .35} {(y0 + y1) / 2} {x - w * .4} {y0 + 14} {x - w * .3} {y0}H{x + w * .3}C{x + w * .4} {y0 + 14} {x + w * .35} {(y0 + y1) / 2} {x + w * .6} {y1}Z', op, 1.3)
    return s + p(f'M{x} {y0 + 16}l{w * 1.5} -10M{x} {y0 + 30}l{-w * 1.5} -11', 1.4)


# ---- motifs, 100 wide and about 80 high ----

def m_trap():
    return g(10, 8, .86, cage('open')) + p('M58 32v12', 1) + tint('M50 44h17l-4 9h-9Z', .7, 1)


def m_pouch():
    s = p('M8 4H92V76H8ZM50 4V76M8 40H92', 2)
    s += p('M58 14L66 26L60 34M66 26L82 20M66 26L76 37', 1.2)
    s += disc(30, 9, 2, 1, GOLD, 1) + p('M30 10L24 22M30 10L36 22', 1.3) + tint('M20 22H40C46 34 46 48 38 54H22C14 48 14 34 20 22Z', .55, 1.5)
    return s + note(30, 40, .62)


def m_forest():
    s = ''.join(trunk(x, 2, 76, 8) for x in (8, 30, 70, 92)) + p('M0 76H100', 1.6)
    s += p('M50 70C24 72 18 48 40 42C62 36 80 48 72 60C66 70 54 68 48 60', 1.9, col=GOLD, extra=' stroke-dasharray="1 5"')
    return s


def m_forge():
    s = tint('M4 76V28C4 8 58 8 58 28V76Z', .28, 1.8) + p('M14 76V44C14 30 48 30 48 44V76Z', 1.4, GOLD, 1)
    s += p('M20 74C18 62 28 58 27 48C36 54 34 62 38 60C42 66 42 70 41 74Z', 1.1, 'currentColor', .5)
    return s + g(63, 46, .36, ll.anvil() if hasattr(ll, 'anvil') else '') + p('M76 66V76M70 76H88', 3)


def m_door():
    s = tint('M26 4H74V76H26Z', .3, 2) + p('M34 12H66V36H34ZM34 44H66V68H34Z', 1.1) + disc(67, 41, 2.6, 1, GOLD, 1)
    return s + p('M94 30C88 40 84 42 74 41M74 41l8-6M74 41l9 4', 2.2, col=GOLD) + p('M4 76H96', 1.8)


def m_gift():
    return g(8, 8, .86, cage('open')) + note(52, 46, .68, -6) + note(60, 54, .68, 5) + g(72, 22, .5, envelope())


def envelope():
    return p('M0 0H48V32H0Z', 1.8, PAPER, 1) + p('M0 0L24 18L48 0', 1.8, col=INK)


def m_coat():
    """Edla's fur coat."""
    s = tint('M38 8C28 12 18 18 14 30L4 58L16 64L24 46V76H76V46L84 64L96 58L86 30C82 18 72 12 62 8C56 18 44 18 38 8Z', .38, 1.8)
    s += p('M38 8C36 26 44 40 50 46C56 40 64 26 62 8M50 46V76', 1.6)
    d = ''.join(f'M{x} {y}l3 5' for x, y in ((28, 28), (34, 40), (30, 54), (38, 62), (66, 28), (62, 42), (68, 54), (60, 64), (18, 42), (82, 42), (44, 54), (54, 60)))
    return s + p(d, 1.1) + p('M24 76H76', 3.4, col=GOLD)


def m_tophat():
    s = p('M28 8H72L69 54H31Z', 1.4, 'currentColor', .85) + p('M12 56Q50 44 88 56Q50 68 12 56Z', 1.4, 'currentColor', .85)
    return s + p('M31 44Q50 50 69 44', 4, col=GOLD)


def m_cap():
    """An officer's cap with nobody under it."""
    s = tint('M16 40C10 24 24 12 50 12S90 24 84 40Z', .4, 1.8) + p('M20 40H80V52H20Z', 1.4, 'currentColor', .8) + p('M20 52C34 66 66 66 80 52Z', 1.4, 'currentColor', .85)
    return s + disc(50, 34, 6, 1.2, GOLD, 1) + p('M24 46H76', 2.2, col=GOLD) + p('M34 70q16 9 32 0', 1.2, extra=DASH)


# ---- figures ----

def baits():
    s = g(48, 40, 2.25, cage('open', w=1))
    y = 100
    s += p(''.join(f'M{x} 72V{y + h}' for x, h in ((98, 6), (128, 44), (158, 6), (188, 44), (218, 6), (244, 44))), .9)
    s += note(98, y + 12, .72)
    s += g(128, y + 52, .9, p('M-9 4V-8M-9-8L7-12V0', 2) + disc(-12, 5, 3.6, 1, 'currentColor', .9) + disc(4, 1, 3.6, 1, 'currentColor', .9))
    s += tint(f'M145 {y + 20}V{y + 8}L158 {y - 3}L171 {y + 8}V{y + 20}Z', .4, 1.4)
    s += tint(f'M174 {y + 58}C174 {y + 40} 202 {y + 40} 202 {y + 58}Z', .5, 1.4) + p(f'M181 {y + 48}l3 5M188 {y + 46}l3 5', 1)
    s += p(f'M209 {y + 21}C205 {y + 10} 217 {y + 8} 216 {y - 4}C227 {y + 3} 230 {y + 14} 226 {y + 21}Z', 1.2, GOLD, 1)
    s += tint(f'M238 {y + 42}h12l8 7l-5 5l-3-2V{y + 62}H238V{y + 52}l-3 2l-5-5Z', .5, 1.3)
    s += t(164, 208, 'riches · joys · shelter · food · heat · clothing', 13)
    return svg(320, 200, 'A big wire rattrap with its door open. Six baits hang inside: a banknote, a music note, a house, a loaf, a flame and a shirt', s, 16)


def pouch():
    s = p('M10 10H150V186H10ZM80 10V186M10 98H150', 3)
    s += p('M92 30L112 60L96 86M112 60L142 40M112 60L138 84M112 60L122 26', 1.6)
    s += disc(45, 16, 3, 1.2, GOLD, 1) + p('M45 18L30 44M45 18L60 44', 1.8)
    s += tint('M24 44H66C80 68 80 108 62 124H28C10 108 10 68 24 44Z', .5, 2) + p('M24 52H66', 1.4) + note(45, 82, 1) + p('M30 104q15 8 30 0', 1)
    s += tint('M150 96L136 98C126 98 120 92 112 90C106 90 106 96 112 98L122 104L104 100C98 100 98 106 104 108L120 112L108 112C102 114 104 119 110 119L130 120C140 120 144 118 150 118Z', .5, 1.6)
    s += t(208, 56, '1. asks', 13, extra=BOLD) + t(208, 72, 'and is let in', 12) + t(208, 104, '2. hears', 13, extra=BOLD) + t(208, 120, 'of the money', 12) + t(208, 152, '3. breaks in', 13, extra=BOLD) + t(208, 168, 'half an hour later', 12)
    return svg(268, 188, 'A window with one smashed pane; a leather pouch with a banknote hangs on a nail in the frame and a hand reaches in', s, 4)


def circles():
    s = p('M0 176H300', 1.6)
    for i, x in enumerate((22, 50, 82, 220, 252, 278)):
        s += trunk(x, 14 + (i % 2) * 10, 176, 13, .36 if i % 2 else .5)
    s += p('M36 160L84 150M216 166L268 158', 5.5) + p('M34 158l4 6M270 155l-3 7', 1)
    s += p('M150 170C96 172 66 150 84 128C104 106 206 104 224 128C238 150 200 168 160 160C124 152 126 136 150 132', 2.6, col=GOLD, extra=' stroke-dasharray="1 7"')
    s += g(152, 134, .72, peddler(stick=False))
    s += t(150, 28, 'the same part', 13) + t(150, 44, 'of the forest', 13)
    return svg(300, 180, 'The peddler stands among tree trunks that close in like bars; his dotted path goes round and round', s, 6)


def forge():
    s = tint('M6 176V60C6 18 116 18 116 60V176Z', .3, 2) + p('M24 176V92C24 62 98 62 98 92V176Z', 1.6, GOLD, 1)
    s += p('M36 172C30 146 52 136 50 112C70 124 66 142 76 136C88 150 90 162 86 172Z', 1.3, 'currentColor', .5)
    s += hatch(Polygon([(8, 172), (8, 62), (22, 88), (22, 172)]), 50, 5, .6)
    s += p('M4 176H306', 1.8)
    s += g(160, 174, .98, peddler(stick=False))
    s += p('M178 60q5-7 0-13t0-13M190 66q5-7 0-13t0-13', 1.2)
    s += g(254, 174, 1.02, ironmaster())
    s += p('M200 24H298V48H262L254 58L250 48H200Z', 1.3, 'currentColor', .1) + t(249, 41, '“Nils Olof!”', 13.5, extra=BOLD)
    return svg(310, 180, 'By the glow of the furnace the ragged peddler stands steaming; the ironmaster in a tall hat greets him by another man’s name', s, 8)


def hats():
    s = p('M160 12V188', 1, extra=DASH)
    # left: torn off
    s += g(76, 118, 1.35, face(False))
    s += f'<g transform="translate(116 52) rotate(24) scale(1.25)">{slouch()}</g>'
    s += p('M60 84q18-22 34-26M72 88q14-14 26-18', 1.4) + tint('M160 40L146 38C138 32 132 34 134 40L128 42C124 46 128 50 134 49L132 54C134 58 140 56 144 52L160 56Z', .5, 1.4)
    # right: lifted
    s += g(240, 118, 1.35, face(False)) + p('M231 111l5 2M249 111l-5 2', 1.4)
    s += f'<g transform="translate(240 84) rotate(-5) scale(1.2)">{slouch()}</g>'
    s += tint('M306 74L284 80C276 78 268 78 264 82C262 86 268 88 274 87L268 90C268 94 276 94 282 92L306 90Z', .22, 1.4)
    s += t(76, 22, 'he tears it off', 13, extra=BOLD) + t(240, 22, 'she lifts it', 13, extra=BOLD)
    s += t(76, 192, 'sees a captain', 13) + t(240, 192, 'sees fear', 13)
    return svg(320, 194, 'Two pictures of the same bearded face. Left: a hand tears the hat away. Right: a hand lifts the hat gently', s, 6)


def door():
    s = p('M0 178H290', 1.8)
    s += tint('M22 24H106V178H22Z', .26, 2.4) + p('M34 38H94V92H34ZM34 106H94V164H34Z', 1.4) + disc(97, 100, 4, 1.4, GOLD, 1)
    s += g(146, 176, 1.12, edla()) + p('M137 112C126 110 116 106 104 101', 5.4)
    s += g(236, 176, 1.02, peddler(traps=False, stick=False))
    s += t(196, 38, 'shut, so that', 13, extra=BOLD) + t(196, 54, 'he can stay', 13, extra=BOLD)
    return svg(290, 172, 'Edla has pushed the door shut from the inside; the peddler stands behind her, still in the room', s, 12)


def days():
    """From the crofter's evening to the return from church: about 64 hours."""
    x = lambda h: 14 + h * 4.85
    s = ''
    for a, b in ((0, 14), (21, 38), (45, 62)):
        s += p(f'M{f(x(a))} 74H{f(x(b))}V108H{f(x(a))}Z', 0, 'currentColor', .42, extra=' class="uf"')
    s += p(f'M{f(x(0))} 74H{f(x(64))}V108H{f(x(0))}Z', 1.6)
    s += p(''.join(f'M{f(x(h))} 66V116' for h in (6, 30, 54)), 1.1, extra=DASH)
    s += t(x(18), 128, 'day of the theft', 12) + t(x(42), 128, 'Christmas Eve', 12, extra=BOLD) + t(x(59.6), 128, 'Christmas', 12)
    ev = ((2, 44, 'porridge'), (14.6, 58, 'theft'), (23, 26, 'forest'), (26.4, 44, 'forge'), (39, 58, 'breakfast'), (51, 44, 'the suit'), (63, 26, 'the gift'))
    for h, y, n in ev:
        s += p(f'M{f(x(h))} {y + 5}V84', 1.2) + disc(x(h), 90, 5, 1.4, GOLD, 1)
        s += t(max(28, min(x(h), 306)), y, n, 12.5)
    return svg(340, 124, 'A strip from the evening at the cottage to ten on Christmas morning: three dark nights, with porridge, theft, forest, forge, breakfast, the suit and the gift marked', s, 12)


def gift():
    s = g(34, 58, 1.95, cage('open', w=1.05))
    s += note(120, 150, 1.05, -7) + note(156, 158, 1.05, 4) + note(192, 148, 1.05, -3)
    s += g(158, 88, .92, envelope())
    s += t(140, 214, 'door open, bait returned', 13, extra=BOLD)
    return svg(276, 206, 'A small rattrap with its door open; inside lie three ten-kronor notes and a letter', s, 16)


def letter():
    s = p('M22 12H278V172L262 166L246 173L228 166L210 173L190 166L170 173L150 166L130 173L110 166L90 173L70 166L50 173L36 166L22 172Z', 1.6, PAPER, 1, extra='').replace('stroke="currentColor"', f'stroke="{INK}"')
    J = ' font-family="Georgia, serif" font-style="italic"'
    s += t(150, 44, 'as if I was', 15, col=INK, extra=J) + t(150, 72, 'a real captain', 20, col=INK, extra=J + BOLD)
    s += p('M48 92l10-4l6 6l11-6l8 5l10-5M110 92l8-5l9 6l8-6l12 5l7-4M170 91l9-4l8 6l10-6l7 5l12-5l8 4l10-4', 1.5, col=INK)
    s += p('M48 110l9-5l8 6l9-6l12 5M104 110l9-5l9 6l10-6l7 5M156 109l8-5l9 6l10-5l9 5', 1.5, col=INK)
    s += t(166, 144, 'Captain von Stahle', 19, col=INK, extra=J + BOLD) + p('M88 154L100 150L122 156L150 150L186 156L214 150L246 154', 2.6, col=GOLD)
    return svg(300, 172, 'A letter in jagged handwriting that ends with the name Captain von Stahle', s, 6)


def five():
    s = ''
    names = ((6, 8, '1. a joke'), (120, 8, '2. a prison'), (234, 8, '3. a dread'), (62, 134, '4. a warning'), (178, 134, '5. a thank-you'))
    # 1 outside the trap, looking in
    a = g(36, 16, .6, cage('open', w=1.9)) + p('M62 38v7', 1) + tint('M57 45h11l-3 6h-5Z', .8, 1) + g(14, 78, .56, peddler(False, False))
    # 2 the forest as bars
    b = ''.join(trunk(x, 2, 78, 7, .42) for x in (8, 30, 70, 92)) + g(50, 78, .56, peddler(False, False)) + p('M2 78H98', 1.5)
    # 3 the carriage as a cage
    c = tint('M12 14H88L80 56H20Z', .22, 1.8) + p('M30 14L34 56M50 14V56M70 14L66 56', 1) + disc(28, 64, 13, 2) + disc(74, 64, 13, 2)
    c += p('M28 51V77M15 64H41M74 51V77M61 64H87', 1) + g(50, 26, .62, face())
    # 4 the fist on the table, the trap pushed towards the other side
    d = p('M0 56H100M10 56V80M90 56V80', 2.4) + g(33, 24, .42, cage('open', w=2.2)) + p('M4 28L22 46', 6) + tint('M16 42h14v13h-14Z', .7, 1.5)
    d += p('M12 60l-4 6M24 60v7M34 60l4 6', 1.3) + g(91, 60, .46, p('M-15-103H15M-10-103V-119H10V-103Z', 4, 'currentColor', .85) + disc(0, -92, 11, 3, 'currentColor', .14))
    # 5 the gift
    e = g(10, 10, .84, cage('open', w=1.6)) + note(50, 48, .6, -6) + note(62, 55, .6, 5) + g(60, 24, .42, envelope())
    for (x, y, n), pic in zip(names, (a, b, c, d, e)):
        s += f'<g transform="translate({x} {y})">{pic}</g>' + t(x + 50, y + 102, n, 13, extra=BOLD)
    return svg(340, 244, 'The rattrap five times: he looks at a trap from outside; he stands among trees like bars; he sits in a carriage like a cage; his fist hits a table with the trap facing a man in a tall hat; a trap with its door open holds banknotes and a letter', s, 0)


def beats():
    items = (('the theory', m_trap), ('30 kronor', m_pouch), ('the forest', m_forest), ('the forge', m_forge), ('Edla’s door', m_door), ('the gift', m_gift))
    s = ''
    for i, (n, fn) in enumerate(items):
        x, y = 8 + (i % 3) * 112, 10 + (i // 3) * 118
        s += f'<g data-step="{i + 1}"><g transform="translate({x} {y})">{fn()}</g>' + t(x + 50, y + 100, f'{i + 1}. {n}', 12.5, extra=BOLD) + '</g>'
    return svg(340, 240, 'The Rattrap in six beats: an open trap, a pouch on a window nail, a path going round among trees, a furnace and anvil, a door being shut, a trap with money and a letter', s)


def people():
    s = ''
    cells = ((14, m_trap, 'the peddler'), (126, m_pouch, 'the crofter'), (234, m_forge, 'the smiths'), (14, m_tophat, 'the ironmaster'), (126, m_coat, 'Edla'), (234, m_cap, 'the captain'))
    for i, (x, fn, name) in enumerate(cells):
        y = 20 if i < 3 else 146
        s += f'<g transform="translate({x} {y})">{g(0, 0, .92, fn())}</g>' + t(x + 46, y + 98, name, 12.5, extra=BOLD)
    return svg(340, 254, 'Six by their things: a wire trap, a pouch at a window, a furnace and anvil, a tall hat, a fur coat, an officer’s cap with nobody under it', s)


def voices():
    """How warmly he is met, label by label."""
    s = p('M30 14V168H334', 1.5) + p('M30 100H334', 1, extra=DASH)
    pts = ((62, 78, 'guest', 'cottage'), (116, 134, 'intruder', 'smiths'), (170, 44, 'Captain', 'mistake'), (224, 146, 'the tramp', 'breakfast'), (300, 26, 'Captain', 'his letter'))
    s += p('M' + 'L'.join(f'{x} {y}' for x, y, *_ in pts), 2.6, col=GOLD)
    for x, y, a, b in pts:
        s += disc(x, y, 5, 1.4, GOLD, 1) + t(x, y - 10 if y < 100 else y + 18, a, 12.5, extra=BOLD) + t(x, 184, b, 11.5)
    s += f'<text x="20" y="92" font-size="12" text-anchor="middle" fill="currentColor" transform="rotate(-90 20 92)">respect</text>'
    return svg(340, 190, 'A line that rises and falls with the names people give him: guest, intruder, Captain, tramp, and Captain again in his own letter', s, 2)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (baits, pouch, circles, forge, hats, door, days, gift, letter, five, beats, people, voices):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
