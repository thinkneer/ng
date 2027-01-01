"""Drawings for Class 11 English Core, snapshots-03 Mother's Day (CLAUDE.md §4c).
python3 scripts/art/mothers-day.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: firmness, in whichever body it sits. At the end a small spark of it stays with Mrs Pearson.
Faces, cups, paper and glass keep fixed colours, so they read the same on dark paper."""
import importlib, math, os, sys
from ink import f
S = importlib.import_module('snapshots-about')
GOLD, PALE, INK, LINE, svg, text, at, box = S.GOLD, S.PALE, S.INK, S.LINE, S.svg, S.text, S.at, S.box
SKIN, BROWN, BLUE, PLUM, GREY = '#DDB08A', '#7A5A42', '#8CA3B8', '#6A5470', '#A9AFB5'


def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def both(d, o=.2, w=1.2): return tint(d, o) + ln(d, w)
def fill(d, c, w=1.2): return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def ink(d, w=1.2): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def circ(x, y, r, c, w=1.2): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'


FL = 'M0 14C-10 14 -13 4 -7 -4C-5 0 -3 1 -2 -1C-4 -8 0 -14 5 -18C4 -10 13 -5 12 4C11 11 6 14 0 14z'
def flame(x, y, k=1, on=True):
    """on = firmness (gold); off = the same flame, only a dashed outline"""
    b = circ(0, 0, 21, PALE, 1)
    b += f'<path d="{FL}" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>' if on else f'<path d="{FL}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    return at(x, y, k, b)


def pearson(x, y, bold=False):
    """slight, soft hair; brows and mouth belong to whoever is inside"""
    b = fill('M-36 76C-36 38 -24 30 -9 27H9C24 30 36 38 36 76z', BLUE) + fill('M-8 18V30L0 38L8 30V18z', SKIN, 1)
    b += ink('M0 38V76') + circ(3.5, 50, 1.6, PALE, .8) + circ(3.5, 64, 1.6, PALE, .8)
    b += fill('M-21 6C-27 -24 -12 -30 0 -30S27 -24 21 6C23 14 16 17 13 12H-13C-16 17 -23 14 -21 6z', BROWN) + fill('M-15 -8C-15 14 -7 20 0 20S15 14 15 -8C8 -8 3 -12 1 -17C-3 -12 -8 -8 -15 -8z', SKIN, 1)
    b += f'<circle cx="-6" cy="1" r="1.6" fill="{INK}"/><circle cx="6.5" cy="1" r="1.6" fill="{INK}"/>' + ink('M0 3l-1.5 5h3', 1)
    b += (ink('M-10 -6L-3 -3.6M11 -6L4 -3.6M-5 13H6', 1.7) if bold else ink('M-10 -3.5L-3.5 -6.5M11 -3.5L4.5 -6.5', 1.4) + ink('M-5 13Q-2 11 0 13T5 12', 1.3))
    return at(x, y, 1, b)


def fitz(x, y, bold=True):
    """older, heavier, dark hair in a bun, a shawl"""
    b = circ(0, -36, 9, '#3F3A3A') + fill('M-50 78C-50 38 -34 30 -10 26H10C34 30 50 38 50 78z', PLUM) + fill('M-9 18V30L0 36L9 30V18z', SKIN, 1)
    b += ink('M-30 33L0 60L30 33M-24 78L0 60L24 78', 1.2)
    b += fill('M-24 6C-28 -24 -14 -31 0 -31S28 -24 24 6L19 8C20 -6 14 -14 0 -14S-20 -6 -19 8z', '#3F3A3A') + fill('M-19 -4C-21 18 -9 23 0 23S21 18 19 -4C15 -14 8 -16 0 -16S-15 -14 -19 -4z', SKIN, 1)
    b += circ(-21, 13, 3, PALE, 1) + circ(21, 13, 3, PALE, 1)
    b += f'<circle cx="-7" cy="2" r="1.8" fill="{INK}"/><circle cx="7.5" cy="2" r="1.8" fill="{INK}"/>' + ink('M0 4l-2 6h4', 1.1)
    b += (ink('M-13 -4L-3 -3M13 -4L3.5 -3M-7 16H7', 2) if bold else ink('M-12 -3L-4 -6.5M12.5 -3L4.5 -6.5', 1.7) + ink('M-6 16Q-3 13 0 16T6 15', 1.4))
    return at(x, y, 1, b)


def cup(x, y, k=1):
    b = f'<ellipse cx="0" cy="1" rx="15" ry="3.6" fill="{PALE}" stroke="{INK}" stroke-width="1.1"/>' + fill('M-10 -12H10C10 -4 5 0 0 0S-10 -4 -10 -12z', PALE, 1.1) + ink('M10 -10q8 1 1 7', 1.5)
    return at(x, y, k, b)


def card(x, y, a, pip=True, k=1):
    b = f'<rect x="-8" y="-12" width="16" height="24" rx="2" fill="{PALE}" stroke="{INK}" stroke-width="1"/>'
    if pip: b += f'<path d="M0 -5L4 0L0 5L-4 0z" fill="{INK}"/>'
    return f'<g transform="translate({f(x)} {f(y)}) rotate({a}) scale({k})">{b}</g>'


def swap():
    """the spell: two bodies, hands joined over the cards"""
    s = box(2, 2, 336, 196, .05, 1, 4)
    s += fitz(252, 72) + pearson(88, 76)
    s += tint('M14 148H326L338 198H2z', .42) + ln('M14 148H326L338 198H2z', 1.4)
    s += fill('M70 122C92 142 120 148 152 146L154 158C116 164 78 152 60 132z', BLUE, 1.2) + fill('M276 122C250 142 220 148 188 146L186 158C226 166 270 152 290 130z', PLUM, 1.2)
    s += fill('M150 145C158 138 170 140 176 144L192 145C196 152 190 160 182 161L160 161C150 160 146 152 150 145z', SKIN, 1.2) + ink('M170 142C164 148 166 156 173 160M178 147h11M178 152h12M178 157h8', 1)
    s += cup(40, 172) + cup(300, 172)
    for x, y, a in ((136, 180, -14), (158, 183, -4), (180, 183, 5), (202, 180, 14)): s += card(x, y, a, True, .95)
    s += flame(252, 108, .72) + flame(88, 112, .72, False)
    return svg(340, 200, 'Two women hold hands across a small table with two tea cups and playing cards. The heavier woman on the right has a gold flame on her chest, the slight one on the left only a dashed outline', s)


def three():
    """the same two bodies, before, during and after"""
    s = ''
    for i, (a, b, t) in enumerate(((0, 1, '1 · before'), (1, 0, '2 · after the first spell'), (2, 1, '3 · after the second spell'))):
        y = i * 118
        g = text(170, y + 16, t, 13, 'middle', ' font-weight="700"') + box(14, y + 24, 312, 84, .05, 1, 3)
        g += f'<clipPath id="md-t{i}"><rect x="14" y="{y+24}" width="312" height="84"/></clipPath><g>'
        g += at(90, y + 54, .7, pearson(0, 0, a == 1)) + at(250, y + 54, .7, fitz(0, 0, b == 1)) + '</g>'
        g += flame(90, y + 86, .62, a == 1) + flame(250, y + 86, .62, b == 1)
        if a == 2: g += f'<path d="{FL}" transform="translate(90 {y+87}) scale(.3)" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'
        g += text(170, y + 62, ('who is firm?', 'changed', 'changed back')[i], 12) + (ln(f'M146 {y+76}H194M152 {y+70}l-7 6l7 6M188 {y+70}l7 6l-7 6', 1.6) if i else '')
        s += f'<g data-step="{i+1}">{g}</g>'
    return svg(340, 350, 'The same two women drawn three times. The gold flame is first in Mrs Fitzgerald, then in Mrs Pearson, then back in Mrs Fitzgerald while a small gold spark stays with Mrs Pearson', s)


def braid():
    """time runs down; two bodies are the two columns; two minds are the two threads"""
    A, B = 62, 162
    R = [(58, 'cards and advice'), (96, 'first spell'), (128, 'Doris'), (156, 'Cyril'), (184, 'both together'), (212, 'George'), (240, 'neighbour returns'), (284, 'second spell'), (322, 'rummy')]
    s = text(A, 16, 'Mrs Pearson’s', 12) + text(A, 30, 'body', 12) + text(B + 6, 16, 'Mrs Fitzgerald’s', 12) + text(B, 30, 'body', 12)
    for x in (A, B): s += f'<rect x="{x-17}" y="38" width="34" height="300" rx="17" class="uf" fill="currentColor" fill-opacity=".13"/>'
    def thread(a, b): return f'M{a} 46V84C{a} 98 {b} 98 {b} 112V270C{b} 284 {a} 284 {a} 298V332'
    s += ln(thread(A, B), 2.6, ' stroke-dasharray="2 5"') + f'<path d="{thread(B, A)}" fill="none" stroke="{INK}" stroke-width="7.4" stroke-linecap="round"/><path d="{thread(B, A)}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>'
    for y, t in R:
        sp = 'spell' in t
        s += ln(f'M{190 if not sp else 176} {y}H198', 1) + text(203, y + 4.5, t, 12 if not sp else 12.5, 'start', ' font-weight="700"' if sp else '')
    s += circ(A, 322, 5, GOLD, 1.4)
    return svg(340, 346, 'Time runs down. Two columns are the two bodies. A gold thread, the firm mind, and a dotted thread, the gentle mind, cross at the first spell and cross back at the second. A gold dot stays in Mrs Pearson’s column at the end', s)


def stage():
    s = both('M20 30H320V226H20z', .07, 1.8)
    s += f'<path d="M250 30H286" stroke="{INK}" stroke-width="8"/><path d="M252 30H284" stroke="{BROWN}" stroke-width="5.4"/><path d="M20 96V134" stroke="{INK}" stroke-width="8"/><path d="M20 98V132" stroke="{BROWN}" stroke-width="5.4"/>'           # two doors
    s += text(268, 18, 'hall, stairs', 12) + text(30, 119, 'kitchen', 12, 'start')
    s += f'<path d="M320 96V146" stroke="{INK}" stroke-width="6"/><path d="M320 97V145" stroke="{PALE}" stroke-width="3.4"/>'                             # window
    s += both('M66 48H146V76H66z', .4) + ln('M74 48V68H138V48M106 50V68', 1) + text(106, 92, 'settee', 12)
    def chair(x, y, a): return f'<g transform="translate({x} {y}) rotate({a})">' + both('M-15 -14H15V15H-15z', .4) + ln('M-15 -14V9M15 -14V9M-9 -7H9V15', 1) + '</g>'
    s += chair(62, 182, 155) + chair(280, 182, 205) + text(74, 218, 'armchair', 12) + text(268, 218, 'armchair', 12)
    s += both('M150 118H190V152H150z', .4) + both('M122 124H142V146H122z', .22) + both('M198 124H218V146H198z', .22)
    s += card(164, 132, -10, True, .5) + card(174, 138, 12, True, .5) + f'<circle cx="156" cy="146" r="3.4" fill="{PALE}" stroke="{INK}"/><circle cx="184" cy="124" r="3.4" fill="{PALE}" stroke="{INK}"/>'
    s += ln('M20 234H320', 1, ' stroke-dasharray="6 5"') + text(170, 251, 'the audience sits here', 12.5)
    for i in range(9): s += f'<circle cx="{50+i*30}" cy="266" r="6" class="uf" fill="currentColor" fill-opacity=".45"/>'
    s += text(8, 248, 'RIGHT', 12, 'start', ' font-weight="700"') + text(332, 248, 'LEFT', 12, 'end', ' font-weight="700"')
    return svg(340, 276, 'The stage from above. Table with two chairs in the middle, settee at the back, an armchair on each side near the audience, kitchen door on the actors’ right, hall door at the back on the actors’ left', s)


def hours():
    s = text(4, 16, 'Minutes a day, India, 2024', 13, 'start', ' font-weight="700"')
    for y, n, t, c in ((30, 289, 'women who do housework', GOLD), (82, 88, 'men who do housework', None)):
        w = n * .86
        s += text(4, y + 10, t, 12, 'start')
        s += (f'<rect x="4" y="{y+15}" width="{f(w)}" height="22" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' if c else box(4, y + 15, w, 22, .5, 1.2)) + text(4 + w + 8, y + 31, str(n), 14, 'start', ' font-weight="700"')
    return svg(300, 126, 'Two bars: women who do unpaid housework 289 minutes a day, men who do it 88 minutes', s)


def face(x, y, k, big):
    """George: the same face, plain and as a caricature"""
    e = 1 if big else 0
    b = fill(f'M{-34-8*e} 84C{-34-8*e} 52 -18 44 -9 40H9C18 44 {34+8*e} 52 {34+8*e} 84z', GREY) + fill('M-9 40L0 54L9 40z', PALE, 1) + fill(f'M-3 50H3L{5+2*e} {68+4*e}L0 {74+4*e}L{-5-2*e} {68+4*e}z', '#7E4A45', 1)
    b += fill(f'M-20 -6C-22 -30 -12 -36 0 -36S22 -30 20 -6C20 20 {12+14*e} {36+4*e} 0 {38+4*e}S{-20} 20 -20 -6z' if not e else 'M-19 -8C-20 -32 -12 -38 0 -38S20 -32 19 -8C26 6 30 40 0 44S-26 6 -19 -8z', SKIN)
    b += fill('M-20 -10C-25 -12 -25 4 -19 4zM20 -10C25 -12 25 4 19 4z', SKIN, 1)
    b += ink('M-19 -18C-16 -24 -18 -28 -14 -32M19 -18C16 -24 18 -28 14 -32', 2)
    if e:
        b += ink('M-15 -19Q-9 -26 -3 -20M15 -19Q9 -26 3 -20', 3) + ink('M-12 -8H-4M12 -8H4', 2.2)
        b += fill('M-4 -8C-12 8 -14 14 -6 16Q0 19 6 16C14 14 12 8 4 -8z', SKIN, 1.3) + fill('M0 18C-8 14 -22 18 -24 27C-16 29 -6 27 0 23C6 27 16 29 24 27C22 18 8 14 0 18z', BROWN, 1) + ink('M-6 33Q0 30 6 33', 1.5)
    else:
        b += ink('M-12 -12Q-8 -15 -4 -12M12 -12Q8 -15 4 -12', 1.5) + f'<circle cx="-7" cy="-5" r="1.7" fill="{INK}"/><circle cx="7" cy="-5" r="1.7" fill="{INK}"/>' + ink('M0 -4l-3 11h6', 1.2)
        b += fill('M0 13C-4 11 -10 13 -11 17C-7 18 -3 17 0 16C3 17 7 18 11 17C10 13 4 11 0 13z', BROWN, .8) + ink('M-5 23H5', 1.3)
    return at(x, y, k, b)


def caric():
    s = face(84, 62, 1.15, False) + face(252, 62, 1.15, True) + ln('M150 66H184M176 59l9 7l-9 7', 1.8)
    s += text(84, 180, 'a portrait', 13, 'middle', ' font-weight="700"') + text(252, 180, 'a caricature', 13, 'middle', ' font-weight="700"')
    return svg(340, 190, 'The same man twice. On the right the nose, the moustache, the eyebrows and the chin are drawn much too large', s)


def eye(x, y, k=1, shut=False):
    return at(x, y, k, ln('M-13 0Q0 11 13 0M-8 5l-3 5M0 6v6M8 5l3 5', 1.8) if shut else f'<path d="M-13 0Q0 -12 13 0Q0 12 -13 0z" fill="{PALE}" stroke="{INK}" stroke-width="1.5"/><circle r="4.6" fill="{INK}"/>')


def secret():
    s = f'<ellipse cx="124" cy="84" rx="118" ry="68" fill="{GOLD}" fill-opacity=".3"/><ellipse cx="124" cy="84" rx="118" ry="68" fill="none" stroke="{GOLD}" stroke-width="4"/>'
    s += eye(58, 72) + eye(124, 72) + eye(190, 72) + text(58, 100, 'Mrs P.', 13) + text(124, 100, 'we', 13, 'middle', ' font-weight="700"') + text(190, 100, 'Mrs F.', 13) + text(124, 40, 'in on the secret', 12.5)
    for y, t in ((34, 'Doris'), (80, 'Cyril'), (126, 'George')): s += eye(282, y, 1, True) + text(282, y + 25, t, 13)
    return svg(324, 160, 'Inside a gold ring three open eyes: Mrs Pearson, we, Mrs Fitzgerald. Outside it three closed eyes: Doris, Cyril and George', s)


# ---------- cards, 240 wide ----------
def silk():
    s = ln('M20 122H220M44 122L62 148M196 122L178 148', 1.8) + both('M16 114Q16 108 24 108H206Q222 108 222 115Q222 122 206 122H24Q16 122 16 114z', .4)
    d = 'M62 108C66 84 76 72 84 62C78 54 74 42 76 30L86 26C90 36 104 36 108 26L118 30C120 42 116 54 110 62C118 72 130 86 134 108z'
    s += fill(d, '#F0E08A') + ink('M84 62Q97 68 110 62M88 74L80 104M98 74V104M107 74L116 104', .9)
    s += fill('M150 106C150 92 166 86 196 86V106z', GREY) + ink('M160 88C162 66 192 64 194 86', 4) + ink('M160 88C162 66 192 64 194 86', 1)
    s += text(192, 34, '“… iron itself?”', 12)
    return svg(240, 152, 'A yellow silk dress lies on an ironing board beside a cold iron', s)


def clock():
    def arc(r, h, c, w):
        a = h / 24 * 2 * math.pi; x, y = 84 + r * math.sin(a), 76 - r * math.cos(a)
        return f'<path d="M84 {76-r}A{r} {r} 0 {int(h>12)} 1 {f(x)} {f(y)}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    s = f'<circle cx="84" cy="76" r="62" {LINE} stroke-width="1.2" stroke-opacity=".4"/><circle cx="84" cy="76" r="42" {LINE} stroke-width="1.2" stroke-opacity=".4"/>'
    s += arc(62, 16, INK, 15) + arc(62, 16, GOLD, 12) + f'<g class="u">' + arc(42, 8, 'currentColor', 12) + '</g>'
    for h in range(0, 24, 3):
        a = h / 24 * 2 * math.pi; s += ln(f'M{f(84+26*math.sin(a))} {f(76-26*math.cos(a))}L{f(84+31*math.sin(a))} {f(76-31*math.cos(a))}', 1.3)
    s += text(84, 81, '24 h', 13) + text(164, 58, 'Mother:', 13, 'start', ' font-weight="700"') + text(164, 74, '“twice”', 13, 'start') + text(164, 102, 'Doris:', 13, 'start', ' font-weight="700"') + text(164, 118, '8 hours', 13, 'start')
    return svg(240, 152, 'A day as a ring of 24 hours. Doris’s eight hours fill a third of the inner ring; the mother’s twice as many fill two thirds of the outer one in gold', s)


def stout():
    s = tint('M10 128H230V148H10z', .4) + ln('M10 128H230', 1.4)
    s += fill('M70 128V74C70 62 82 62 82 50V26H98V50C98 62 110 62 110 74V128z', '#5A4636') + fill('M81 20H99V28H81z', GREY, 1) + fill('M70 82H110V110H70z', PALE, 1) + f'<text x="90" y="100" font-size="12" text-anchor="middle" fill="{INK}">stout</text>'
    s += fill('M140 60H184L179 128H145z', PALE) + fill('M142.6 94H181.4L179 128H145z', '#3A2C25', 1) + fill('M142 86H182L181.4 96H142.6z', '#EBDCC0', 1)
    return svg(240, 152, 'A bottle of stout and a half-filled glass', s)


def club():
    s = f'<rect x="14" y="18" width="150" height="92" rx="6" fill="{BROWN}" stroke="{INK}" stroke-width="1.4"/><rect x="23" y="27" width="132" height="74" fill="#5C7F68" stroke="{INK}" stroke-width="1"/>'
    for x in (23, 89, 155):
        for y in (27, 101): s += f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>'
    for i in range(4):
        for j in range(i + 1): s += circ(112 + i * 8.4, 64 - i * 4.8 + j * 9.6, 4.4, '#A8473F', .9)
    s += circ(62, 64, 4.8, PALE, 1) + f'<path d="M2 72L54 65" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/><path d="M2 72L54 65" stroke="#D8B98A" stroke-width="2"/>'
    for x, y, r, z in ((196, 36, -8, 15), (202, 70, 6, 18), (194, 104, -5, 14)): s += f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="middle" transform="rotate({r} {x} {y})">ha ha</text>'
    s += text(89, 134, 'Special night tonight', 13)
    return svg(240, 148, 'A snooker table from above, with laughter coming from one side', s)


def hand():
    """firm hand: a raised palm"""
    d = 'M92 138V112C76 100 66 86 60 72C58 64 68 60 73 67L88 86V34C88 25 101 25 101 34V70L103 24C103 15 116 15 116 24V70L120 30C121 21 133 22 132 31L130 74L137 46C139 38 150 41 148 49L142 92C140 106 136 110 134 114V138z'
    s = fill(d, SKIN, 1.4) + ink('M88 90C98 92 106 98 108 106M101 70V76M116 70V76M130 74L129 80', 1) + fill('M84 132H142V150H84z', BLUE)
    for a in (-62, -38, -14, 14, 38, 62):
        t = math.radians(a); s += f'<path d="M{f(108+84*math.sin(t))} {f(88-76*math.cos(t))}L{f(108+98*math.sin(t))} {f(88-84*math.cos(t))}" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
    return svg(216, 152, 'A raised palm with short gold rays', s)


def rummy():
    s = tint('M120 4C192 4 232 36 232 76S192 148 120 148S8 116 8 76S48 4 120 4z', .3) + ln('M120 4C192 4 232 36 232 76S192 148 120 148S8 116 8 76S48 4 120 4z', 1.3)
    for cx, cy, a0, g in ((120, 128, 0, 1), (34, 76, 90, 0), (120, 24, 180, 0), (206, 76, 270, 0)):
        s += f'<g transform="translate({cx} {cy}) rotate({a0})">'
        for i in range(-2, 3):
            s += f'<g transform="rotate({i*13}) translate(0 -18)"><rect x="-8" y="-12" width="16" height="24" rx="2" fill="{GOLD if g and i == 0 else PALE}" stroke="{INK}" stroke-width="1"/>' + (f'<path d="M0 -6C2 -9 7 -8 6 -3C5 1 2 3 0 6C-2 3 -5 1 -6 -3C-7 -8 -2 -9 0 -6z" fill="{"#A8473F"}"/>' if g else f'<path d="M-4 -8H4V8H-4z" fill="none" stroke="{INK}" stroke-width=".8"/>') + '</g>'
        s += '</g>'
    s += card(112, 76, -6, True, .9) + card(128, 76, 8, False, .9)
    return svg(240, 152, 'Four hands of cards round a table; the mother’s hand is face up with one gold card', s)


OUT = dict(swap=swap, three=three, braid=braid, stage=stage, hours=hours, caric=caric, secret=secret, silk=silk, clock=clock, stout=stout, club=club, hand=hand, rummy=rummy)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in OUT.items(): open(f'{o}/{k}.svg', 'w').write(v())
