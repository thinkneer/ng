"""Drawings for Class 12 English Core, The Last Lesson (CLAUDE.md §4c).
python3 scripts/art/last-lesson.py <out folder> writes house, lines, people, notices, bench, coat, key, tomorrow, pigeons and board .svg."""
import os, sys
from shapely.geometry import Polygon, box
from ink import brush, f, hatch

GOLD = '#E0B400'
SLATE = '#33312c'


def svg(w, h, label, body, y0=0):
    body = body.replace('<path stroke-width', '<path fill="none" stroke="currentColor" stroke-width')
    return (f'<svg viewBox="0 {y0} {w} {h}" role="img" aria-label="{label}" fill="currentColor" stroke="none" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def p(d, w=1.4, fill='none', op=None, col='currentColor', extra=''):
    o = f' fill-opacity="{op}"' if op is not None else ''
    s = f' stroke="{col}" stroke-width="{w}"' if w else ' stroke="none"'
    return f'<path d="{d}" fill="{fill}"{o}{s}{extra}/>'


def tint(d, op=.3, w=1.3):
    """A shape in the deck colour with an ink outline."""
    return p(d, 0, 'currentColor', op, extra=' class="uf"') + (p(d, w) if w else '')


def t(x, y, s, size=12, a='middle', col='currentColor', extra=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{a}" fill="{col}"{extra}>{s}</text>'


def g(x, y, k, s, flip=1):
    return f'<g transform="translate({f(x)} {f(y)}) scale({k * flip:g} {k:g})">{s}</g>'


def bird(tone='.45'):
    """A pigeon, feet at (0, 0), looking right."""
    d = 'M-20-9C-13-13-9-19-1-20C2-26 7-29 11-26C14-24 14-21 17-20L13-18C13-9 7-4-3-4C-9-4-13-6-20-9Z'
    s = tint(d, tone, 1.2)
    s += p('M-9-8C-5-15 1-16 5-14C3-9-3-7-9-8Z', 1)
    s += p('M-1-4V0M3-4V0', 1.2) + '<circle cx="10" cy="-22.5" r="1.1"/>'
    return s


def head(x, y, r, body=True, w=1.2, op=.35):
    s = f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="uf" fill="currentColor" fill-opacity="{op}" stroke="currentColor" stroke-width="{w}"/>'
    if body:
        s += tint(f'M{f(x - 1.9 * r)} {f(y + 4.6 * r)}C{f(x - 1.9 * r)} {f(y + 1.6 * r)} {f(x - r)} {f(y + 1.3 * r)} {f(x)} {f(y + 1.3 * r)}'
                  f'S{f(x + 1.9 * r)} {f(y + 1.6 * r)} {f(x + 1.9 * r)} {f(y + 4.6 * r)}Z', op, w)
    return s


def tricorne(x, y, r, w=1.2):
    """Three-cornered hat, brim centre at (x, y)."""
    return p(f'M{f(x - 1.9 * r)} {f(y + .1 * r)}Q{f(x - .9 * r)} {f(y - 1.5 * r)} {f(x)} {f(y - 1.35 * r)}T{f(x + 1.9 * r)} {f(y + .1 * r)}'
             f'Q{f(x)} {f(y - .75 * r)} {f(x - 1.9 * r)} {f(y + .1 * r)}Z', w, 'currentColor', .85)


def house():
    """The schoolhouse cut open: every sign of the day has its place."""
    s = ''
    # roof and upper room
    s += tint('M34 74L150 22L266 74Z', .16, 1.8)
    s += hatch(Polygon([(40, 74), (150, 25), (92, 74)]), 58, 4.2, .45)
    s += p('M52 74V236H250V74', 1.8) + p('M52 118H250', 1.6) + p('M20 236H336', 1.6)
    s += g(120, 34, .62, bird()) + g(146, 24, .62, bird()) + g(190, 38, .62, bird(), -1)
    # sister packing
    s += head(150, 88, 4.2) + tint('M168 104H200V117H168Z', .45) + p('M168 104L174 95H206L200 104M184 104V117', 1.2)
    s += p('M157 98L170 102', 1.3)
    # blackboard and M. Hamel, standing on the platform of his chair
    s += p('M59 138H107V172H59Z', 1.6, SLATE) + t(83, 152, 'Vive La', 11.5, col=GOLD) + t(83, 166, 'France!', 11.5, col=GOLD)
    s += head(119, 153, 5.4, op=.55) + p('M113.8 150.5Q119 143.5 124.2 150.5Z', 1, 'currentColor', .9)
    s += p('M116 178V214M122 178V214', 2.2) + p('M108 214H130M110 214V236M128 214V236M130 214V190', 1.5)
    # desks with the copies like flags, and small heads
    for i, x in enumerate((148, 172, 196)):
        s += head(x, 202, 4, op=.25) + p(f'M{x - 11} 218H{x + 9}M{x - 9} 218V236M{x + 7} 218V236', 1.3)
        s += p(f'M{x - 11} 218V203', 1) + p(f'M{x - 11} 203h9v6h-9Z', .9, GOLD, .9)
    # villagers on the back bench
    s += head(218, 190, 5, op=.5) + tricorne(218, 187, 4.6) + head(236, 193, 4.8, op=.5) + p('M208 218H248M212 218V236M244 218V236', 1.6)
    s += p('M206 206l7 -3l7 3v7l-7 -3l-7 3Z', 1.1, 'currentColor', .12)
    # garden with walnut tree and hopvine; soldiers and trumpet
    s += p('M250 236C256 206 246 180 256 150C260 132 252 110 258 84', 1.5)
    for x, y in ((256, 214), (249, 196), (258, 172), (252, 150), (261, 128), (254, 106)):
        s += tint(f'M{x} {y}q7-7 12 0q-5 7-12 0Z', .5, .8)
    s += p('M308 236V196', 2.6) + tint('M286 190C280 172 292 158 305 160C318 152 334 166 330 180C336 194 320 202 308 198C298 204 288 200 286 190Z', .3, 1.3)
    s += p('M12 226L34 217', 1.8, col='currentColor') + p('M34 217l9-8l3 14l-12-6Z', 1.1, GOLD, .9)
    s += p('M4 212V232M10 208V230', 1.3)
    s += head(10, 206, 4, body=False)
    return svg(340, 248, 'The village schoolhouse cut open: pigeons on the roof, the sister packing upstairs, M. Hamel by the board, children, villagers on the back bench, garden and a Prussian trumpet outside', s, -8)


def lines():
    """Two lines that cross at the announcement."""
    s = p('M34 24V178H326', 1.5)
    s += p('M168 26V178', 1, extra=' stroke-dasharray="4 4"')
    s += p('M40 58C90 48 128 52 150 66C172 82 182 138 214 156C246 168 290 169 320 170', 2.4)
    s += p('M40 160C90 162 130 162 152 146C174 126 186 72 214 56C246 42 290 38 320 34', 3, col=GOLD)
    s += '<circle cx="164.5" cy="98" r="0"/>'
    s += t(42, 44, 'fear of M. Hamel', 13, 'start') + t(42, 148, 'love of French', 13, 'start')
    s += t(168, 18, 'the announcement', 13)
    s += t(64, 196, 'walk to school', 12) + t(180, 196, 'the news', 12) + t(286, 196, 'noon', 12)
    return svg(340, 202, 'Fear of M. Hamel falls and love of French rises; the two lines cross at the announcement', s)


def ruler_cap():
    s = tint('M14 58L112 34L115 45L17 69Z', .4)
    for i in range(11):
        x, y = 22 + i * 8.6, 56 - i * 2.1
        s += p(f'M{f(x)} {f(y)}l{f(1.3 if i % 2 else 2)} {f(5 if i % 2 else 7.6)}', .9)
    s += p('M44 33C42 12 82 4 88 24L45 34Z', 1.4, 'currentColor', .85) + p('M44 34Q66 38 89 25', 2.2, col=GOLD)
    s += p('M52 20q5-6 9 0t9-2t9 0', 1.1, col=GOLD)
    return s


def grammar():
    s = tint('M22 24Q44 14 64 26Q84 14 106 24V68Q84 60 64 70Q44 60 22 68Z', .25)
    s += p('M64 26V70', 1.3)
    for y in (34, 42, 50, 58):
        s += p(f'M30 {y}q14-5 27 2M71 {y + 2}q13-7 27-2', .8)
    s += p('M92 20C98 6 112 0 120 3C117 13 106 20 95 22Z', 1.2, GOLD, .85) + p('M90 32L117 6', 1.1)
    return s


def primer():
    s = tint('M18 30Q42 20 64 32Q86 20 110 30V74Q86 66 64 76Q42 66 18 74Z', .25) + p('M64 32V76', 1.3)
    s += p('M18 60l-3 5l5 4M110 62l4 3l-6 4', 1.1)
    s += t(40, 48, 'ba be', 11.5) + t(88, 48, 'bi bo', 11.5)
    s += f'<g fill="none" stroke="{GOLD}" stroke-width="2.6"><circle cx="49" cy="61" r="9.5"/><circle cx="79" cy="61" r="9.5"/><path d="M58.500 59Q64 55 69.500 59M39.500 59L24 52M88.500 59L104 52"/></g>'
    return s


def anvil():
    s = p('M24 38H104C100 48 88 52 78 53V60H88V68H48V60H58V53C44 52 30 48 24 38Z', 1.4, 'currentColor', .85)
    s += p('M44 30L86 8', 3) + tint('M80 1L92 -5L100 12L88 18Z', .5)
    s += p('M34 30l-6-7M46 25l-2-9M28 33l-9-2', 1.6, col=GOLD)
    return s


def people():
    s = ''
    for x, y, fn, name in ((24, 20, ruler_cap, 'M. Hamel'), (192, 20, grammar, 'Franz'), (24, 126, primer, 'Old Hauser'), (192, 136, anvil, 'Wachter')):
        s += f'<g transform="translate({x} {y})">{fn()}</g>'
        s += t(x + 64, 112 if y < 100 else 224, name, 14, extra=' font-weight="700"')
    return svg(340, 232, 'Four people by their things: ruler and silk cap, grammar book, primer with spectacles, anvil and hammer', s)


def notices():
    s = tint('M40 26H200V122H40Z', .16, 2) + p('M58 122V166M182 122V166', 2.6) + p('M34 26L120 8L206 26', 1.8)
    for x, y, w, a in ((52, 42, 'lost', 'battles'), (104, 40, 'the', 'draft'), (52, 82, 'orders', '')):
        s += p(f'M{x} {y}h42v32h-42Z', 1.1, 'currentColor', .08) + t(x + 21, y + (15 if a else 20), w, 10.5) + (t(x + 21, y + 26, a, 10.5) if a else '')
        s += f'<circle cx="{x + 21}" cy="{y + 2}" r="1.8"/>'
    s += p('M106 78l70-6l4 42l-70 6Z', 1.4, GOLD, .9) + f'<g transform="rotate(-5 143 96)" fill="#1d1b16"><text x="143" y="93" font-size="12.500" text-anchor="middle" fill="#1d1b16">German</text><text x="143" y="108" font-size="12.500" text-anchor="middle" fill="#1d1b16">only</text></g>'
    return svg(240, 176, 'The bulletin board with old notices of lost battles, the draft and orders, and one new notice: German only', s)


def bench():
    """The room as the villagers see it, from the back bench."""
    s = p('M12 24H228M12 24V112M228 24V112', 1) + p('M88 34H142V64H88Z', 1.6, SLATE)
    s += head(158, 46, 5, op=.55) + p('M153.500 43.500Q158 37 162.500 43.500Z', 1, 'currentColor', .9) + p('M155 69V84M161 69V84', 1.8)
    for y, xs, r in ((82, (74, 98, 122, 146, 170), 3.4), (99, (58, 88, 118, 148, 178), 4.4)):
        for x in xs:
            s += head(x, y, r, op=.2, w=1)
    for x in (45, 120, 195):
        s += p(f'M{x - 36} 175.4C{x - 36} 150 {x - 24} 143 {x - 8} 139C{x - 8} 134 {x - 14} 130 {x - 14} 118A14 15 0 0 1 {x + 14} 118C{x + 14} 130 {x + 8} 134 {x + 8} 139'
               f'C{x + 24} 143 {x + 36} 150 {x + 36} 175.4Z', 1, 'currentColor')
    s += p('M92 119Q98 101 112 98Q120 94 128 98Q142 101 148 119Q134 112 120 112T92 119Z', 1.6, GOLD) + p('M112 98Q120 106 128 98', 1.2)
    return svg(240, 176, 'Seen from the back bench: three villagers, one in a three-cornered hat, watch the children and M. Hamel at the board', s)


def coat():
    s = tint('M88 58L104 48H136L152 58C164 76 172 104 176 132L160 136C156 116 154 102 150 92V162H90V92C86 102 84 116 80 136L64 132C68 104 76 76 88 58Z', .45, 1.8)
    s += p('M108 48L120 66L132 48', 1.4) + p('M120 66V160', 1.3)
    s += p('M112 52q-4 6 3 9q-5 5 3 9q-4 5 2 9q6-4 2-9q8-4 3-9q7-3 3-9', 1.3, 'currentColor', .1)
    for y in (96, 114, 132):
        s += f'<circle cx="112" cy="{y}" r="2.200"/><circle cx="128" cy="{y}" r="2.200"/>'
    s += p('M98 34C94 8 144 4 142 32Q120 42 98 34Z', 1.4, 'currentColor', .88)
    s += p('M100 33Q120 40 141 31', 2, col=GOLD) + p('M106 22q5-8 9 0t9-1t9 1', 1.5, col=GOLD)
    s += t(174, 28, 'silk cap', 12, 'start') + p('M148 24H170', .9) + t(178, 72, 'frilled', 12, 'start') + t(178, 85, 'shirt', 12, 'start') + p('M132 72H174', .9)
    s += t(46, 96, 'green', 12, 'end') + t(46, 109, 'coat', 12, 'end') + p('M50 98H72', .9)
    return svg(240, 170, "M. Hamel's Sunday clothes: green coat, frilled shirt and embroidered silk cap", s)


def key():
    """A key whose handle is a speech bubble."""
    s = ''
    for x in (30, 66, 102, 138, 174, 210):
        s += p(f'M{x} 10V164', 5, extra=' stroke-opacity=".55"')
    s += p('M22 10H218M22 164H218', 3, extra=' stroke-opacity=".55"')
    s += p('M44 48Q44 36 58 36H120Q134 36 134 48V84Q134 96 120 96H88L72 112L74 96H58Q44 96 44 84Z', 2, GOLD, 1)
    s += '<text x="89" y="73" font-size="17" text-anchor="middle" fill="#1d1b16">French</text>'
    s += p('M134 60H206V96H194V82H184V92H172V74H134Z', 1.6, GOLD, 1)
    return svg(240, 174, 'Prison bars and a gold key whose handle is a speech bubble', s)


def tomorrow():
    s = ''
    for i, (x, y, a) in enumerate(((10, 18, -4), (78, 14, 3), (146, 18, -2))):
        s += f'<g transform="rotate({a} {x + 30} {y + 26})">' + p(f'M{x} {y}h62v50h-62Z', 1.4, 'currentColor', .08) + p(f'M{x} {y + 12}h62', 1.1) + t(x + 31, y + 36, 'tomorrow', 12) + '</g>'
    s += p('M150 82h72v72h-72Z', 1.8, GOLD, .95) + p('M150 96h72', 1.3)
    s += '<text x="186" y="121" font-size="13" text-anchor="middle" fill="#1d1b16">the last</text><text x="186" y="138" font-size="13" text-anchor="middle" fill="#1d1b16">lesson</text>'
    s += t(76, 126, 'plenty of time …', 13) + p('M34 142H138M138 142l-9-5M138 142l-9 5', 1.4)
    return svg(240, 166, 'Three calendar pages all marked tomorrow, then one gold page: the last lesson', s)


def pigeons():
    s = tint('M16 104L54 78H224L204 104Z', .3, 1.8)
    s += hatch(Polygon([(18, 104), (54, 79), (222, 79), (203, 104)]), 78, 6, .5)
    s += g(88, 78, 1.25, bird('.5')) + g(136, 78, 1.25, bird('.5')) + g(196, 78, 1.25, bird('.5'), -1)
    s += p('M34 104V164M190 104V164', 1.8) + p('M62 116H162V150H62Z', 1.6, SLATE) + t(112, 138, 'German only', 14, col='#fff')
    s += t(112, 24, 'coo … coo', 15, col=GOLD, extra=' font-style="italic"') + p('M100 34Q104 38 104 42M126 34Q132 38 140 42', 1.2, col=GOLD)
    return svg(240, 170, 'The order stops at the school wall; the pigeons on the roof go on cooing', s)


def board():
    s = p('M26 16H214V116H26Z', 0, SLATE) + p('M22 12H218V120H22Z', 3) + p('M54 120L40 166M186 120L200 166M120 120V158', 2.4)
    s += t(120, 58, 'Vive La', 30, col=GOLD) + t(120, 96, 'France!', 30, col=GOLD)
    s += p('M22 126H218', 2.6) + f'<rect x="150" y="121" width="18" height="5" rx="2" fill="{GOLD}"/>'
    return svg(240, 172, 'The blackboard with M. Hamel’s last words, and the chalk', s)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in (house, lines, people, notices, bench, coat, key, tomorrow, pigeons, board):
        v = fn()
        open(os.path.join(out, fn.__name__ + '.svg'), 'w').write(v)
        print(fn.__name__, len(v))
