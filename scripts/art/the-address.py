"""Drawings for Class 11 English Core, snapshots-02 The Address (CLAUDE.md §4c).
python3 scripts/art/the-address.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what belongs to the home that is gone.
The cardigan keeps fixed greens; enamel, paper and porcelain keep a pale fill so they stay white on dark paper."""
import importlib, math, os, sys
from ink import catmull, f, rel
S = importlib.import_module('snapshots-about')
GOLD, PALE, INK, LINE, svg, text, at, box = S.GOLD, S.PALE, S.INK, S.LINE, S.svg, S.text, S.at, S.box
GREEN, DEEP, SKIN = '#6F8C62', '#4C6643', '#D2A37C'


def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def both(d, o=.2, w=1.2): return tint(d, o) + ln(d, w)
def fill(d, c, w=1.2): return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def circ(x, y, r, c, w=1.2): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'


# ---------- the things, each around (0, 0) ----------
def pot(k=1, x=0, y=0):
    """white teapot with a gold border on the lid; stands on y = 0"""
    b = fill('M-17 -4C-22 -18 -14 -26 0 -26S22 -18 17 -4C14 0 -14 0 -17 -4z', PALE)
    b += fill('M18 -12C26 -12 24 -22 32 -25L29 -27C20 -25 22 -19 16 -19z', PALE) + f'<path d="M-18 -20C-32 -24 -32 -4 -17 -7" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    b += fill('M-11 -25C-8 -33 8 -33 11 -25z', PALE) + f'<path d="M-11 -25H11" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>' + circ(0, -33, 2.4, PALE)
    return at(x, y, k, b)


def still(x, y, k=1):
    """the painting over the tea-table: an apple on a pewter plate; top left corner at x, y; 60 x 42"""
    b = f'<rect width="60" height="42" fill="#8C6B4F" stroke="{INK}" stroke-width="1.2"/><rect x="5" y="5" width="50" height="32" fill="#4A433B"/>'
    b += f'<path d="M5 29H55V37H5z" fill="#6B6257"/><ellipse cx="30" cy="29" rx="18" ry="4.6" fill="#A9AFB5" stroke="{INK}" stroke-width=".9"/>'
    b += f'<path d="M30 28C22 30 20 19 24 16.5C27 15 29 16.5 30 17.5C31 16.5 33 15 36 16.5C40 19 38 30 30 28z" fill="{GOLD}" stroke="{INK}" stroke-width="1"/><path d="M30 17.5Q30 13.5 32.5 12" fill="none" stroke="{PALE}" stroke-width="1.3"/>'
    return at(x, y, k, b)


def menorah(x, y, k=1, w=2.2):
    """a hanging iron Hanukkah candle-holder, eight lights and the helper; top centre at x, y"""
    b = ln('M0 0V14', w) + ln('M0 14V48', w) + ln('M-13 50H13', w * 1.3)
    for r in (8, 16, 24, 32): b += ln(f'M-{r} 20C-{r} {20+r*.95} {r} {20+r*.95} {r} 20', w)
    for i in range(-4, 5): b += ln(f'M{i*8-2.4} {20 if i else 13}h4.8', w * 1.2)
    return at(x, y, k, b)


def bust(x, y, k=1, hair=INK, body=.5, back=False, bun=False):
    b = both('M-17 30C-17 12 -9 8 0 8S17 12 17 30z', body) + circ(0, -3, 9, hair if back else SKIN)
    if not back: b += f'<path d="M-9.6 0C-11 -14 -4 -14 0 -13.4C5 -14 11 -13 9.6 0C8 -5 4 -7 -2 -7C-6 -6.5 -8 -4 -9.6 0z" fill="{hair}"/>'
    if bun: b += circ(0, -14, 4, hair, .8)
    return at(x, y, k, b)


def cup(x, y, k=1): return at(x, y, k, fill('M-6 -8H6C6 -2 3 0 0 0S-6 -2 -6 -8z', PALE, 1) + f'<path d="M6 -6q5 0 1 4" fill="none" stroke="{INK}" stroke-width="1.1"/>')


def cloth(burn=True):
    """table with the woollen cloth, 120 wide, top at y = 0"""
    s = both('M-56 0H56L64 26C52 32 44 24 32 30S10 24 0 30S-22 24 -32 30S-52 32 -64 26z', .34) + ln('M-58 9H58M-61 18H61', .7, ' stroke-dasharray="5 4"') + ln('M-46 30V46M46 30V46', 2)
    if burn: s += f'<path d="M36 16q3 -5 7 -2q5 1 2 5q-2 4 -6 2q-5 -1 -3 -5z" fill="{INK}" stroke="{GOLD}" stroke-width="1.8"/>'
    return s


def rooms():
    """one table drawn twice: with the family, and among strangers"""
    s = ''
    for i, x in enumerate((4, 173)):
        s += box(x, 8, 163, 150, .07 if i else .03, 1.2, 3)
        if not i: s += f'<path d="M{x+82} 20L{x+20} 118H{x+144}z" fill="{GOLD}" fill-opacity=".34"/>' + ln(f'M{x+82} 8V16', 1.2) + fill(f'M{x+70} 26Q{x+82} 8 {x+94} 26z', GOLD)
        s += still(x + 8, 20, .72) + menorah(x + 135, 20, .58, 2.6)
        if not i: s += bust(x + 72, 84, 1, '#5B4636', .5, bun=True) + bust(x + 108, 88, .92, INK, .3)
        else: s += bust(x + 84, 82, 1.12, '#8C6B4F', .6, back=True)
        s += at(x + 82, 112, 1, cloth()) + pot(.72, x + 42, 113) + cup(x + 82, 112, .9) + (cup(x + 108, 112, .9) if not i else '')
    s += text(86, 178, 'at home, long ago', 13, 'middle', ' font-weight="700"') + text(254, 178, 'in Marconi Street', 13, 'middle', ' font-weight="700"')
    s += text(86, 196, 'the things and the people', 12) + text(254, 196, 'only the things', 12)
    return svg(340, 206, 'The same table, teapot, painting and candle-holder drawn twice: at home under a gold lamp with a mother and a daughter, and in a strange room with a girl seen from behind', s)


def cardigan(w, y0, y1, n):
    s = f'<path d="M-{w} {y1}V{y0+20}Q-{w} {y0+4} -9 {y0}L0 {y0+22}L9 {y0}Q{w} {y0+4} {w} {y0+20}V{y1}z" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>'
    for yy in range(int(y0) + 26, int(y1) - 3, 7):
        for xx in range(-int(w) + 5, int(w) - 2, 8):
            if abs(xx + 3) > 5: s += f'<path d="M{xx} {yy}l3 4l3 -4" fill="none" stroke="{DEEP}" stroke-width="1"/>'
    s += f'<path d="M0 {y0+22}V{y1}" stroke="{DEEP}" stroke-width="1.4"/>'
    for i in range(n): s += circ(4.6, y0 + 32 + i * (y1 - y0 - 40) / max(1, n - 1), 3.7, GOLD, 1)
    return s


def door():
    s = box(0, 0, 300, 284, .1, 0) + tint('M0 284H300V300H0z', .5)
    for y in range(20, 284, 22):
        for x in range(-20 + (y // 22 % 2) * 18, 300, 36):
            if x + 30 < 44 or x > 250: s += ln(f'M{max(0,x)} {y}H{min(300,x+30)}', .6, ' stroke-opacity=".45"')
    s += f'<rect x="58" y="14" width="186" height="270" fill="{INK}"/>'                      # the dark passage
    s += '<clipPath id="ad-gap"><path d="M172 20H232V284H172z"/></clipPath><g clip-path="url(#ad-gap)">'
    s += at(208, 0, 1, f'<path d="M-30 284V186H30V284z" fill="#5B6378" stroke="{INK}"/>' + cardigan(29, 104, 214, 5))
    s += circ(208, 84, 20, SKIN) + f'<path d="M187 88C182 58 200 58 210 60C226 58 234 70 229 90C226 78 220 72 208 72C198 72 192 78 187 88z" fill="#77706A"/>'
    s += f'<path d="M198 83h6M212 83h6" stroke="{INK}" stroke-width="1.5"/><circle cx="201" cy="86" r="1.7" fill="{INK}"/><circle cx="215" cy="86" r="1.7" fill="{INK}"/><path d="M208 87l-2 6h4M202 98h10" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/></g>'
    d = 'M62 20L176 12V290L62 284z'                                                          # the door, a little open
    s += f'<path d="{d}" fill="#7C8A93" stroke="{INK}" stroke-width="1.8"/><path d="M78 40L160 35V128L78 130zM78 150L160 149V262L78 260z" fill="none" stroke="{INK}" stroke-width="1.3"/>' + circ(164, 166, 4.4, '#CFC8B8')
    for i in range(4): s += f'<rect x="166" y="{136+i*7}" width="16" height="6.4" rx="3.2" fill="{SKIN}" stroke="{INK}" stroke-width="1"/>'
    s += f'<rect x="44" y="6" width="18" height="280" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/><rect x="232" y="6" width="18" height="280" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/><rect x="44" y="4" width="206" height="14" fill="{PALE}" stroke="{INK}" stroke-width="1.3"/>'
    s += f'<rect x="84" y="62" width="70" height="25" rx="3" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/><text x="119" y="80" font-size="16" text-anchor="middle" fill="{INK}">Dorling</text>'
    s += f'<rect x="255" y="40" width="34" height="25" rx="3" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/><text x="272" y="58" font-size="16" text-anchor="middle" fill="{INK}">46</text>'
    s += f'<path d="M30 284H264V300H30z" fill="#CFC8B8" stroke="{INK}" stroke-width="1.3"/>'
    return svg(300, 300, 'A house door opened a narrow gap. In the gap stands a woman in a green knitted cardigan with gold buttons, her hand on the door. A name-plate says Dorling, and the number is 46', s)


def order():
    """x = real time, y = the order of telling"""
    X = [36, 100, 168, 236, 304]
    H = [('long', 'ago'), ('in the', 'War'), ('after the', 'War'), ('first', 'visit'), ('second', 'visit')]
    P = [3, 1, 3, 1, 2, 4, 0, 4]
    s = ''
    for x, (a, b) in zip(X, H): s += text(x, 16, a, 12) + text(x, 30, b, 12) + ln(f'M{x} 38V246', .8, ' stroke-dasharray="2 5"')
    pts = [(X[p], 54 + i * 26) for i, p in enumerate(P)]
    s += f'<path d="M{" L".join(f"{x} {y}" for x, y in pts)}" {LINE} stroke-width="1.8"/>'
    for i, (x, y) in enumerate(pts):
        g = P[i] in (0, 1)
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="{GOLD if g else PALE}" stroke="{INK}" stroke-width="1.4"/><text x="{x}" y="{y+4.5}" font-size="13" text-anchor="middle" fill="{INK}">{i+1}</text>'
    return svg(340, 252, 'A zigzag line through five columns of time. The telling goes first visit, War, first visit, War, after the War, second visit, long ago, second visit', s)


def shelf(x, full):
    s = both(f'M{x-8} 44L{x+60} 14L{x+128} 44z', .3) + box(x, 44, 120, 128, .07, 1.3)
    for y in (88, 130, 168): s += ln(f'M{x+8} {y}H{x+112}', 2.2)
    return s


def things(x, ghost):
    w = ' stroke-dasharray="3 3"'
    def g(d): return ln(d, 1, w) if ghost else f'<path d="{d}" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>'
    return [g(f'M{x+14} 88V74H{x+56}V88zM{x+12} 74L{x+18} 66H{x+52}L{x+58} 74z'),
            ''.join(g(f'M{x+a} 74a11 11 0 1 0 22 0a11 11 0 1 0 -22 0z') for a in (62, 88)),
            ''.join(g(f'M{x+a} 130C{x+a-9} 118 {x+a+1} 110 {x+a+1} 102H{x+a+13}C{x+a+13} 110 {x+a+23} 118 {x+a+14} 130z') for a in (22, 72)),
            ''.join(g(f'M{x+a} {y}H{x+a+34}L{x+a+28} {y+6}H{x+a+6}z') for a in (18, 68) for y in (162, 155, 148))]


def moving():
    s = shelf(12, 0) + shelf(208, 1) + text(72, 190, 'our home', 13) + text(268, 190, 'Number 46', 13) + ''.join(things(12, True))
    for i, (b, y) in enumerate(zip(things(208, False), (64, 82, 116, 158))):
        a = f'<path class="flow" d="M142 {y}H198" {LINE} stroke-width="1.6"/>' + ln(f'M192 {y-4}L199 {y}L192 {y+4}', 1.6)
        s += f'<g data-step="{i+1}">{b}{a}</g>'
    return svg(340, 200, 'Two houses. Four kinds of things leave the shelves of one and fill the shelves of the other: silver, plates, vases, crockery', s)


def twenty():
    s = ''
    for i in range(20):
        x, y = 22 + (i % 10) * 29.5, 24 + (i // 10) * 46
        d = f'M{x-9:.1f} {y+27}V{y+20}C{x-9:.1f} {y+11} {x+9:.1f} {y+11} {x+9:.1f} {y+20}V{y+27}z'
        if i < 15: s += f'<circle cx="{x:.1f}" cy="{y}" r="6.6" {LINE} stroke-width="1.1" stroke-dasharray="2.5 2.5"/>' + ln(d, 1.1, ' stroke-dasharray="2.5 2.5"')
        else: s += f'<circle cx="{x:.1f}" cy="{y}" r="6.6" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/><path d="{d}" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>'
    return svg(310, 108, 'Twenty small figures: fifteen are only dashed outlines, five are filled with gold', s)


def fork(x, y, k=1, c=PALE): return at(x, y, k, f'<path d="M-4 -24V-14Q-4 -9 -1.3 -8V22H1.3V-8Q4 -9 4 -14V-24M0 -24V-9" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/><path d="M-4 -24V-14Q-4 -9 0 -8Q4 -9 4 -14V-24M0 -24V22" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>')
def spoon(x, y, k=1, c=PALE): return at(x, y, k, f'<path d="M0 -8V22" stroke="{INK}" stroke-width="4.4" stroke-linecap="round"/><ellipse cy="-16" rx="5.6" ry="8.6" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M0 -9V22" stroke="{c}" stroke-width="2" stroke-linecap="round"/>')
def knife(x, y, k=1, c=PALE): return at(x, y, k, f'<path d="M-2 4V-20Q-2 -25 3 -25V4z" fill="{c}" stroke="{INK}" stroke-width="1.1"/><path d="M-2.4 4H3.4V22H-2.4z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>')


def drawers():
    s = text(112, 18, 'the sideboard, Number 46', 13) + box(8, 30, 208, 96, .3, 1.5, 3) + box(16, 38, 192, 80, .08, 1)
    for i in range(3): s += ln(f'M{16+(i+1)*48} 38V118', .9)
    for i in range(4): s += spoon(26 + i * 9.4, 80, 1.15, GOLD) + fork(74 + i * 9.4, 80, 1.15, GOLD) + knife(122 + i * 9.4, 80, 1.15, GOLD) + spoon(170 + i * 9.4, 80, .9, GOLD)
    s += both('M4 126H220V142H4z', .45, 1.5) + f'<circle cx="112" cy="134" r="4" fill="{PALE}" stroke="{INK}"/>'
    s += text(284, 18, 'her own table', 13) + box(252, 30, 64, 96, .3, 1.5, 3) + box(259, 38, 50, 80, .08, 1) + spoon(272, 80, 1.15) + fork(284, 80, 1.15) + knife(296, 80, 1.15)
    s += both('M248 126H320V142H248z', .45, 1.5) + f'<circle cx="284" cy="134" r="4" fill="{PALE}" stroke="{INK}"/>'
    s += text(112, 162, 'full, and a memory', 12) + text(284, 162, 'a handful', 12)
    return svg(340, 172, 'Two drawers from above. The wide one is full of gold-coloured spoons, forks and knives; the narrow one holds one spoon, one fork and one knife', s)


def woman(x, y, k=1):
    b = fill('M-30 84C-34 50 -36 22 -26 10C-14 2 14 2 26 10C36 22 34 50 30 84z', '#8C6B4F', 1.4) + f'<path d="M0 6V84M-22 20C-16 40 -18 60 -16 84M22 20C16 40 18 60 16 84" fill="none" stroke="{INK}" stroke-width="1"/>'
    b += fill('M-12 84V104H-4V84zM4 84V104H12V84z', INK) + circ(0, -6, 11, '#77706A')
    b += fill('M-20 -8C-16 -14 -14 -26 2 -26S16 -16 21 -9C12 -4 -10 -3 -20 -8z', INK)
    b += fill('M25 12C36 20 40 44 42 62L34 64C30 48 26 34 22 26z', '#8C6B4F', 1.4) + circ(39, 66, 4.4, SKIN)
    b += f'<path d="M30 72q9 -10 18 0" fill="none" stroke="{INK}" stroke-width="2.4"/>' + f'<rect x="14" y="72" width="52" height="34" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/><path d="M26 72V106M54 72V106" stroke="{INK}" stroke-width="1.4"/>'
    return at(x, y, k, b)


def back():
    s = ln('M6 142H234', 1.2) + box(140, 14, 74, 128, .04, 1.4) + both('M214 14L232 6V146L214 142z', .35, 1.3)
    s += tint('M140 92Q176 82 214 90V142H140z', .2) + woman(92, 36, 1)
    s += text(34, 36, 'a broad', 12) + text(34, 51, 'back', 12)
    return svg(240, 150, 'A woman with a broad back, in a brown coat and a shapeless hat, goes to the open door with a heavy gold suitcase', s)


def c_cardigan():
    s = at(74, 0, 1, f'<path d="M-36 40C-58 56 -60 104 -58 128L-42 130C-42 108 -40 84 -32 74zM36 40C58 56 60 104 58 128L42 130C42 108 40 84 32 74z" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>' + cardigan(38, 30, 138, 5))
    s += text(186, 60, 'pale wooden', 13) + text(186, 77, 'buttons', 13) + ln('M82 78C106 70 122 66 142 62', .9, ' stroke-dasharray="2 3"') + text(186, 112, 'my mother’s', 13, 'middle', ' font-weight="700"')
    return svg(240, 148, 'A green knitted cardigan with wooden buttons, coloured gold', s)


def c_men():
    s = menorah(84, 10, 1.9, 1.7) + text(196, 52, 'iron,', 13) + text(196, 69, 'old-fashioned,', 13) + text(196, 86, 'in the passage', 13)
    return svg(250, 120, 'An iron Hanukkah candle-holder with eight arms and a helper in the middle', s)


def c_still(): return svg(240, 150, 'A framed still life: a gold apple on a pewter plate', still(30, 12, 3))


def c_cloth():
    s = at(112, 52, 1.55, cloth()) + pot(1.1, 78, 53) + text(186, 20, 'never repaired', 13) + ln('M184 26L178 70', .9, ' stroke-dasharray="2 3"')
    return svg(240, 130, 'A woollen table-cloth with a small burn mark near the edge, and a white teapot', s)


def c_plate():
    s = f'<rect x="16" y="52" width="140" height="48" rx="5" fill="{PALE}" stroke="{INK}" stroke-width="2"/><text x="86" y="84" font-size="25" text-anchor="middle" fill="{INK}">Dorling</text>'
    s += f'<rect x="172" y="14" width="54" height="40" rx="5" fill="{PALE}" stroke="{INK}" stroke-width="2"/><text x="199" y="42" font-size="23" text-anchor="middle" fill="{INK}">46</text>'
    s += text(120, 124, 'Marconi Street', 14)
    return svg(240, 134, 'A white enamel name-plate that says Dorling, with the number 46 a little higher', s)


def rowcard(rows, label, h=24):
    s = ''
    for i, (a, b) in enumerate(rows):
        y = 8 + i * h
        s += f'<rect x="10" y="{y}" width="20" height="20" rx="5" fill="{GOLD}" fill-opacity=".8"/><text x="20" y="{y+15}" font-size="13.5" text-anchor="middle" fill="{INK}">{a[0]}</text>' + text(38, y + 15, a, 13, 'start', ' font-weight="700"') + text(104, y + 15, b, 13, 'start')
    return svg(240, 12 + len(rows) * h, label, s)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    F = {'rooms': rooms(), 'door': door(), 'order': order(), 'moving': moving(), 'twenty': twenty(), 'drawers': drawers(),
         'c-back': back(), 'c-cardigan': c_cardigan(), 'c-men': c_men(), 'c-still': c_still(), 'c-cloth': c_cloth(), 'c-plate': c_plate(),
         'c-seven': rowcard([('Can', 'cardigan'), ('Home', 'Hanukkah holder'), ('Travel', 'table-cloth'), ('To', 'teapot'), ('Some', 'spoons in a box'), ('Strange', 'still life'), ('Corner', 'cutlery')], 'Can Home Travel To Some Strange Corner: seven things in the order in which she meets them'),
         'c-pps': rowcard([('People', 'they are gone'), ('Place', 'a strange house'), ('Space', 'a narrow drawer')], 'P.P.S.: people, place, space', 28)}
    for k, v in F.items(): open(f'{out}/{k}.svg', 'w').write(v)
    print({k: len(v) for k, v in F.items()})
