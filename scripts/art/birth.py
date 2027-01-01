"""Drawings for Class 11 English Core, snapshots-04 Birth (CLAUDE.md §4c).
python3 scripts/art/birth.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: breath and life coming back.
Skin, enamel, water and paper keep fixed colours, so they read the same on dark paper."""
import importlib, math, os, sys
from ink import f
S = importlib.import_module('snapshots-about')
GOLD, PALE, INK, LINE, svg, text, at, box = S.GOLD, S.PALE, S.INK, S.LINE, S.svg, S.text, S.at, S.box
SKIN, WHITE, BROWN, BLUE, GREY, NIGHT, RED = '#E0B08E', '#EEE7DC', '#7A5A42', '#8CA3B8', '#A9AFB5', '#3B4354', '#B0584A'


def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def both(d, o=.2, w=1.2): return tint(d, o) + ln(d, w)
def fill(d, c, w=1.2): return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def ink(d, w=1.2, c=INK, extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def circ(x, y, r, c, w=1.2): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'
def gold(d, w=3): return ink(d, w + 2) + ink(d, w, GOLD)


def child(x, y, k=1, alive=False, rot=0):
    """newborn in profile, head at (0, 0), body to the right; limp and white, or pink with bent limbs"""
    c = SKIN if alive else WHITE
    if alive:
        b = fill('M7 3C14 -5 30 -6 38 2C42 10 34 16 24 15C15 15 7 12 7 3z', c, 1.1)
        b += fill('M34 2C42 -6 48 -12 43 -16C39 -18 34 -10 29 -3z', c, 1) + fill('M33 11C44 12 50 4 47 1C43 -1 38 6 31 6z', c, 1) + fill('M14 0C14 -10 8 -16 4 -14C2 -11 8 -6 9 2z', c, 1)
    else:
        b = fill('M7 2C16 -3 32 -3 41 2C44 8 38 13 26 13C15 13 7 11 7 2z', c, 1.1)
        b += fill('M38 2C48 4 60 7 62 11C60 14 48 12 36 11z', c, 1) + fill('M15 9C15 18 18 27 21 28C25 27 22 17 22 10z', c, 1)
    b += circ(0, 0, 10, c, 1.1) + ink('M-4 -2.5q2 1.6 4 0', 1) + ink('M-9.4 1.8l-1.6 2l2 .4', .9)
    b += f'<ellipse cx="-5.4" cy="5.6" rx="2.3" ry="1.8" fill="{INK}"/>' if alive else ink('M-7 5.6h3.4', 1)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({k})">{b}</g>'


def basin(x, y, hot=False, k=1):
    """enamel basin, rim centre at x, y"""
    b = fill('M-40 0H40L28 30H-28z', PALE, 1.4) + f'<ellipse cx="0" cy="0" rx="40" ry="9" fill="#9DB7C9" stroke="{INK}" stroke-width="1.4"/>'
    b += ink('M-22 -1q5 -3 10 0t10 0M4 3q5 -3 10 0t10 0', .9, PALE)
    if hot: b += ''.join(ln(f'M{i} -12q-5 -6 0 -12t0 -12', 1.3) for i in (-24, 0, 24))
    return at(x, y, k, b)


def lines():
    """three lives through one night"""
    X = lambda h: {0: 74, 1: 104, 3.5: 170, 4.5: 226, 5: 318}[h]
    s = ''
    for i, (a, b) in enumerate((('Andrew', 'spirit'), ('Susan', 'pulse'), ('the child', 'breath'))):
        y = 30 + i * 76
        s += tint(f'M70 {y}H324V{y+62}H70z', .06 + .05 * (i % 2)) + text(64, y + 28, a, 12.5, 'end', ' font-weight="700"') + text(64, y + 44, b, 12, 'end')
    for h in (3.5, 4.5): s += ln(f'M{X(h)} 26V252', 1, ' stroke-dasharray="3 4"')
    s += ln('M74 62C96 66 120 72 150 74S188 60 226 58', 2) + ln('M226 58C232 84 262 84 276 82', 2) + gold('M276 82C292 80 300 40 318 36', 3)
    s += ln('M74 126C120 126 180 130 226 136', 2) + ln('M226 136C234 162 240 162 246 160', 2) + gold('M246 160C254 156 262 136 318 132', 3)
    s += ln('M74 200C120 200 190 200 226 204', 1.6, ' stroke-dasharray="2 5"') + ln('M226 204V236H282', 2) + gold('M282 236L286 224L290 236L295 218L300 232L306 204L318 196', 3)
    for h, t, a in ((0, '12', 'middle'), (3.5, '3.30', 'middle'), (4.5, '4.30', 'middle'), (5, 'nearly 5', 'end')):
        s += ln(f'M{X(h)} 252v6', 1) + text(X(h) + (8 if a == 'end' else 0), 273, t, 12, a)
    return svg(340, 282, 'Three lines through one night. Andrew’s spirit sinks and then leaps; Susan’s pulse drops after half past four and recovers; the child’s breath lies flat after birth and starts in three jerks', s)


def sit(x, y, k, hair, coat, bow=False, bun=False):
    """seated person seen from the side, facing right"""
    b = fill('M-10 46V16C-10 4 -4 0 4 0C12 2 13 12 13 24L30 26V48H23V34L8 36z', coat, 1.1)
    hx, hy = (10, -7) if bow else (4, -11)
    b += circ(hx, hy, 8, SKIN, 1) + fill(f'M{hx-8} {hy+3}C{hx-11} {hy-10} {hx+2} {hy-12} {hx+7} {hy-5}C{hx} {hy-6} {hx-3} {hy-3} {hx-8} {hy+3}z', hair, .9)
    if bun: b += circ(hx - 8, hy - 2, 3.4, hair, .9)
    return f'<g transform="translate({x} {y}) scale({k} {abs(k)})">{b}</g>'


def house():
    s = f'<path d="M4 4H336V246H4z" fill="{NIGHT}"/>'
    for x, y in ((24, 30), (58, 18), (300, 24), (322, 60), (286, 52)): s += f'<circle cx="{x}" cy="{y}" r="1.4" fill="{PALE}"/>'
    s += fill('M66 46L160 14L254 46V232H66z', '#8B7A6B', 1.4) + fill('M74 50H246V132H74z', PALE, 1.1) + fill('M74 142H246V232H74z', '#D9CBB8', 1.1)
    s += fill('M58 48L160 12L262 48L160 20z', INK)
    # bedroom: lamp, bed
    s += f'<circle cx="100" cy="82" r="24" fill="{GOLD}" fill-opacity=".4"/>' + fill('M92 104H110V132H92z', BROWN, 1) + fill('M96 104V94H106V104z', GREY, 1) + fill('M97 94C93 84 98 80 101 74C104 80 109 84 105 94z', GOLD, 1)
    s += ink('M138 88V132M232 104V132', 2.6) + fill('M138 112H232V124H138z', BLUE, 1) + fill('M164 112C170 100 200 98 232 108V114H164z', RED, 1) + circ(152, 106, 7, SKIN, 1) + fill('M140 110H164V114H140z', PALE, .9)
    # stairs
    s += ink('M214 232V220H222V206H230V192H238V178H246', 1.8)
    # kitchen: fire, clock, two people
    s += fill('M124 176H160V232H124z', BROWN, 1.1) + fill('M130 196H154V232H130z', INK, 1) + f'<path d="M135 230C132 216 140 214 142 202C149 212 153 220 149 230z" fill="{RED}"/>'
    s += circ(142, 160, 9, PALE, 1.1) + ink('M142 160V154M142 160L146 162', 1)
    s += sit(94, 184, 1, BROWN, BLUE, bow=True) + sit(190, 184, -1, GREY, INK, bun=True)
    # street
    s += f'<path d="M4 232H336V246H4z" fill="{INK}"/>'
    b = fill('M-9 40V14C-9 4 9 4 9 14V40z', BROWN, 1) + circ(0, -4, 7, SKIN, 1) + fill('M-9 -5C-9 -14 9 -14 9 -5H13V-3H-9z', INK, .8) + ink('M-4 40L-8 56M4 40L9 56', 3.4)
    s += at(304, 176, 1, f'<circle cx="0" cy="18" r="34" fill="{GREY}" fill-opacity=".28"/>' + b)
    s += f'<path d="M266 240H332" stroke="{PALE}" stroke-width="2.4" stroke-dasharray="6 6"/>'
    return svg(340, 250, 'A narrow house cut open at night: a bedroom with an oil lamp above, a kitchen with a fire, a clock and two people sitting opposite each other below, and a man pacing in the street', s)


def bed():
    """two patients: one on the bed, one beneath it"""
    s = tint('M4 4H336V216H4z', .1) + tint('M4 196H336V216H4z', .2)
    s += ink('M34 46V198M34 52H60M60 46V112M47 52V112', 3.2) + ink('M306 78V198M306 84H286M286 78V112', 3.2)
    s += fill('M34 104H306V124H34z', PALE) + fill('M40 104C40 90 92 88 98 104z', PALE)
    s += fill('M96 106C130 76 176 84 210 88S280 92 306 102V128H96z', BLUE) + ''.join(ink(f'M{x} {y}V126', .8) for x, y in ((130, 92), (168, 86), (206, 88), (246, 91), (282, 95))) + ink('M100 110H304', .8)
    s += circ(74, 88, 13, SKIN) + fill('M61 92C56 70 78 68 88 82C78 78 70 82 61 92z', BROWN, 1) + ink('M76 88q3 2 6 0M79 96h5', 1)
    s += gold('M102 62h10l5 -9l7 16l5 -7h12', 2.4)
    s += f'<path d="M40 128H300V196H40z" fill="{INK}" fill-opacity=".72"/>'
    for d in ('M70 190L96 176L150 182L128 197z', 'M112 184L160 170L196 184L150 197z', 'M176 186L226 172L268 186L214 197z', 'M236 190L262 178L292 194z'): s += fill(d, '#D8CFBF', 1)
    for a, b in ((90, 185), (146, 178), (150, 184), (212, 180), (216, 186)): s += ink(f'M{a} {b}l20 3', .8, GREY)
    s += child(150, 168, 1.1)
    return svg(340, 220, 'A bed from the side: the mother lies under a blue cover with a gold pulse line above her; in the dark beneath the bed a small white body lies on newspapers', s)


def steps():
    s = '<g data-step="1">' + basin(84, 96) + text(84, 148, 'cold', 13, 'middle', ' font-weight="700"') + basin(256, 96, True) + text(256, 148, 'hot', 13, 'middle', ' font-weight="700"') + '</g>'
    s += '<g data-step="2">' + child(62, 82, .95) + '</g>'
    s += '<g data-step="3">' + ln('M104 62C132 28 200 28 226 50', 1.8, ' stroke-dasharray="6 5"') + ln('M218 42l9 9l-12 2', 1.8) + ln('M236 120C206 140 136 140 106 120', 1.8, ' stroke-dasharray="6 5"') + ln('M115 129l-10 -9l12 -3', 1.8) + text(170, 84, '15 minutes', 12.5) + '</g>'
    t = fill('M88 196L250 188L262 226L96 236z', '#D9CBB8') + ''.join(ink(f'M{x} {y}l3 -5M{x+6} {y}l3 -5', .9) for x, y in ((104, 228), (130, 226), (230, 220), (208, 224)))
    t += child(146, 206, 1.35) + fill('M168 180L196 158L208 168L182 196z', SKIN) + fill('M172 226L150 243H176L186 226z', SKIN) + fill('M150 184C156 176 172 176 178 186L182 200C172 196 160 196 152 200z', SKIN) + fill('M160 226C164 234 180 234 186 226L188 216C178 218 168 218 160 218z', SKIN) + ln('M194 196l8 -4M196 214l9 2', 1.6)
    s += f'<g data-step="4">{t}' + text(78, 216, 'rub, press', 12.5, 'end') + text(78, 231, 'and release', 12.5, 'end') + '</g>'
    g = ''.join(gold(f'M{a} {b}q-6 -6 0 -12t0 -12', 2.2) for a, b in ((130, 190), (118, 196))) + f'<circle cx="127" cy="215" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>' + text(274, 200, 'a heave,', 12.5, 'start') + text(274, 215, 'another …', 12.5, 'start') + text(274, 230, 'a cry', 12.5, 'start', ' font-weight="700"')
    return svg(340, 244, 'A cold basin and a steaming one with arrows both ways; below them a child on a rough towel between two hands, with gold breath rising', s + f'<g data-step="5">{g}</g>')


def light():
    """six windows: what we see, what we hear"""
    P = [('midnight', 'footsteps', NIGHT, 0), ('1 to 3', 'a clock', NIGHT, 0), ('3.30', 'a call', '#454E62', 0), ('4.30', 'silence', '#6F7890', .25), ('later', 'a cry', '#A9A3A6', .6), ('nearly 5', 'many steps', '#D9CDB8', 1)]
    s = ''
    for i, (t, h, c, g) in enumerate(P):
        x, y = 12 + (i % 3) * 110, 8 + (i // 3) * 118
        s += fill(f'M{x} {y}H{x+96}V{y+68}H{x}z', c, 1)
        if g: s += f'<path d="M{x+1} {y+67}V{f(y+67-34*g)}Q{x+48} {f(y+55-44*g)} {x+95} {f(y+67-34*g)}V{y+67}z" fill="{GOLD}" fill-opacity="{.35+.5*g}"/>'
        if i < 2: s += f'<circle cx="{x+70}" cy="{y+18}" r="1.6" fill="{PALE}"/><circle cx="{x+24}" cy="{y+14}" r="1.3" fill="{PALE}"/>'
        s += f'<path d="M{x+1} {y+67}V{y+60}l14 -8l12 6l16 -10l18 11l14 -7l20 9V{y+67}z" fill="{INK}"/>'
        s += ink(f'M{x+48} {y}V{y+68}M{x} {y+30}H{x+96}', 3) + ink(f'M{x} {y}H{x+96}V{y+68}H{x}z', 3.6, BROWN)
        s += text(x + 48, y + 86, t, 12, 'middle', ' font-weight="700"') + text(x + 48, y + 101, h, 12)
    return svg(340, 232, 'Six windows in two rows, from a black night to a gold dawn, each with a time and a sound', s)


def dawn():
    s = f'<path d="M4 4H336V186H4z" fill="#C9CBD0"/><path d="M4 118C60 84 120 104 170 92S280 70 336 96V150H4z" fill="{GOLD}" fill-opacity=".55"/>'
    s += f'<path d="M4 132C50 104 92 116 130 106S220 92 260 104S310 100 336 110V186H4z" fill="#6E7684"/>'
    # pit wheel on the hill
    s += ink('M262 106L276 62L290 106M268 88H284', 2.2) + ink('M276 50m-10 0a10 10 0 1 0 20 0a10 10 0 1 0 -20 0M266 50H286M276 40V60', 1.6)
    # terrace
    s += f'<path d="M4 90L150 124V170H4z" fill="{NIGHT}"/><path d="M4 78L150 118V126L4 92z" fill="{INK}"/>'
    for i in range(5):
        x = 14 + i * 28; y = 104 + i * 6.4; h = 22 - i * 2.4
        s += f'<path d="M{x} {f(y)}h{10-i}v{f(h*.6)}h-{10-i}z" fill="{GOLD if i == 1 else GREY}" stroke="{INK}" stroke-width="1"/>'
    s += f'<path d="M4 166H336V186H4z" fill="{INK}"/>'
    def man(x, k, doc=False):
        b = f'<path d="M-9 46V12C-9 3 9 3 9 12V46z" fill="{INK}"/><circle cx="0" cy="-4" r="7" fill="{INK}"/>' + ink('M-3 44L-9 66M3 44L10 65', 5)
        b += f'<path d="M-13 -6C-8 -8 8 -8 13 -6L8 -8V-15C4 -17 -4 -17 -8 -15V-8z" fill="{INK}"/>' if doc else f'<path d="M-9 -5C-9 -14 8 -14 9 -6H14V-3H-9z" fill="{INK}"/>'
        if doc: b += f'<path d="M9 46V12C9 6 5 4 0 4" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/><path d="M7 -3A7 7 0 0 0 5 -9" fill="none" stroke="{GOLD}" stroke-width="2.2" stroke-linecap="round"/>'
        else: b += ink('M8 18L16 30V38', 2.4) + f'<path d="M11 36h10v9h-10z" fill="{INK}"/>'
        return at(x, 176 - 66 * k, k, b)
    return svg(340, 190, 'Dawn over a mining town: a row of houses, a pit wheel on the hill, and a doctor walking among miners with a gold edge of light on him', s + man(128, .84) + man(170, .9) + man(222, 1.06, True) + man(274, .96) + man(312, .84))


def body():
    """organs and tissues that can be given"""
    s = tint('M4 4H336V330H4z', .05)
    s += both('M170 14C188 14 196 28 194 46C193 60 186 68 184 74C186 82 196 86 212 90C234 96 242 110 244 136L254 220C255 232 242 234 240 222L226 150L222 222C222 250 226 290 226 326H114C114 290 118 250 118 222L114 150L100 222C98 234 85 232 86 220L96 136C98 110 106 96 128 90C144 86 154 82 156 74C154 68 147 60 146 46C144 28 152 14 170 14z', .16, 1.5)
    for x in (160, 180): s += f'<path d="M{x-7} 42Q{x} 35 {x+7} 42Q{x} 49 {x-7} 42z" fill="{PALE}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="42" r="3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    s += fill('M162 104C146 100 134 124 132 150C134 158 152 158 162 150z', '#D69C94') + fill('M178 104C194 100 206 124 208 150C206 158 196 158 190 152L178 138z', '#D69C94')
    s += fill('M170 126C178 118 192 126 188 140C184 150 176 154 168 158C160 148 160 132 170 126z', RED)
    s += fill('M130 166C150 158 186 160 200 168C196 180 170 180 156 192C138 200 126 186 130 166z', '#8A4B3C')
    s += fill('M166 194C178 186 198 186 208 192C206 200 184 198 168 202z', '#D9B36A')
    s += fill('M146 204C136 204 134 224 144 228C152 226 146 218 152 214C156 208 152 204 146 204z', '#A3554A') + fill('M196 206C206 206 208 226 198 230C190 228 196 220 190 216C186 210 190 206 196 206z', '#A3554A')
    s += fill('M140 240H200C210 244 208 290 194 296H148C132 290 130 246 140 240z', '#DDB08A') + ink('M144 252H194Q202 260 192 264H150Q140 270 150 276H192', 1.6)
    L = [(48, 'cornea', 156, 42, 0), (112, 'lungs', 136, 132, 0), (172, 'liver', 134, 176, 0), (222, 'kidneys', 140, 216, 0), (132, 'heart', 184, 134, 1), (186, 'pancreas', 200, 192, 1), (270, 'intestine', 202, 268, 1)]
    for y, n, tx, ty, r in L:
        s += ln(f'M{268 if r else 74} {y-4}L{tx} {ty}', 1) + text(272 if r else 70, y, n, 12.5, 'start' if r else 'end')
    return svg(340, 334, 'Outline of a body with labelled organs that can be transplanted: cornea, lungs, heart, liver, pancreas, kidneys and intestine', s)


# ---------- card drawings, 240 wide ----------
def rings():
    s = ''
    for x in (36, 92, 148): s += ln(f'M{x+4} 36A15 15 0 1 0 {x+8} 56', 3) + ln(f'M{x+24} 32A15 15 0 1 1 {x+14} 56', 3)
    s += gold('M102 108m-20 0a20 20 0 1 0 40 0a20 20 0 1 0 -40 0', 3.4) + gold('M130 108m-20 0a20 20 0 1 0 40 0a20 20 0 1 0 -40 0', 3.4)
    return svg(240, 148, 'Three pairs of broken rings above one whole gold pair', s)


def syringe():
    s = f'<g transform="rotate(-24 112 84)">' + fill('M62 70H150V98H62z', PALE, 1.5) + fill('M62 73H118V95H62z', '#9DB7C9', 1) + fill('M118 72H124V96H118z', INK, 1) + ink('M124 84H178M178 70V98M150 64V104', 3) + ink('M62 84H22', 2) + ''.join(ink(f'M{x} 70v8', 1) for x in range(74, 120, 10)) + '</g>'
    s += fill('M186 138V104L192 96H206L212 104V138z', '#C9DCE4', 1.3) + ink('M190 96L194 86L198 93L203 84L208 96', 1.5) + gold('M30 34h16l6 -12l9 22l6 -10h18', 2.6)
    return svg(240, 148, 'A glass syringe, a broken ampoule and a gold pulse line', s)


def half():
    s = circ(120, 74, 62, PALE, 2) + f'<path d="M120 74L120 20A54 54 0 0 1 120 128z" fill="{GOLD}" fill-opacity=".55"/>'
    for i in range(12):
        a = math.radians(i * 30); s += ink(f'M{f(120+54*math.sin(a))} {f(74-54*math.cos(a))}L{f(120+60*math.sin(a))} {f(74-60*math.cos(a))}', 2)
    s += ink('M120 74V24', 3) + ink('M120 74V124', 3, INK, ' stroke-dasharray="4 5"') + circ(120, 74, 4, INK)
    return svg(240, 148, 'A clock face with half an hour shaded in gold', s)


def bubble():
    s = fill('M58 148C58 112 84 98 120 98S182 112 182 148z', PALE, 1.5) + ink('M78 148C88 124 112 112 150 106M100 148C112 132 134 122 168 118', 1)
    for d in (-1, 1): s += f'<g transform="translate(120 0) scale({d} 1)">' + fill('M44 112C58 104 66 88 64 74C62 64 74 62 78 72C80 92 72 114 54 126z', SKIN, 1.4) + circ(71, 66, 9, SKIN, 1.3) + ink('M67 60v8M72 58v9', 1) + '</g>'
    s += circ(82, 64, 6, SKIN) + circ(158, 64, 6, SKIN) + circ(120, 62, 38, SKIN, 1.6) + ink('M112 24C112 14 126 12 126 22C126 28 120 28 120 24', 1.8)
    s += ink('M98 54q7 5 14 0M128 54q7 5 14 0M97 46l13 2M143 46l-13 2', 1.7) + ink('M116 66q4 3 8 0', 1.3) + f'<ellipse cx="120" cy="82" rx="11" ry="9" fill="{INK}"/><path d="M113 87q7 -5 14 0q-7 6 -14 0z" fill="{RED}"/>'
    s += f'<circle cx="131" cy="69" r="6.5" fill="#BFD7DF" stroke="{GOLD}" stroke-width="2.6"/><path d="M128 67a4 4 0 0 1 4 -2" fill="none" stroke="{PALE}" stroke-width="1.6" stroke-linecap="round"/>'
    s += ''.join(gold(f'M{120+d*50} {y}l{d*16} {b}', 2.4) for d in (-1, 1) for y, b in ((36, -9), (22, -14)))
    return svg(240, 150, 'A crying newborn in a blanket with raised fists, a shining bubble at the nose and gold rays', s)


def book():
    s = fill('M14 40C34 30 54 32 66 42C78 32 98 30 118 40V120C98 110 78 112 66 122C54 112 34 110 14 120z', PALE, 1.5) + ink('M66 42V122', 1.4) + ''.join(ink(f'M24 {y}q17 -6 34 2M76 {y+2}q17 -8 34 -2', 1) for y in (56, 68, 80, 92))
    s += basin(182, 88, True, .95) + child(160, 74, .8)
    return svg(240, 148, 'An open textbook on the left and a steaming basin with a child on the right', s)


def wall():
    """the old woman against the wall, hands together"""
    s = tint('M4 4H236V144H4z', .14) + ''.join(ln(f'M{x} 4V144', .6) for x in (34, 64, 176, 206))
    s += fill('M84 144C84 92 96 72 112 68H128C144 72 156 92 156 144z', INK) + circ(120, 46, 19, SKIN) + fill('M101 50C96 18 144 18 139 50C136 34 128 30 120 30S104 34 101 50z', GREY)
    s += circ(113, 46, 1.9, INK, .5) + circ(127, 46, 1.9, INK, .5) + ink('M116 57q4 1.6 8 0', 1.3) + ink('M109 41l7 -1M131 41l-7 -1', 1.2)
    s += fill('M110 112L119 84H121L130 112C126 118 114 118 110 112z', SKIN) + ink('M120 86V114', 1.2)
    return svg(240, 148, 'An old woman in black standing against a wall with her hands together', s)


OUT = dict(lines=lines, house=house, bed=bed, steps=steps, light=light, dawn=dawn, body=body, rings=rings, syringe=syringe, half=half, bubble=bubble, book=book, wall=wall)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in OUT.items(): open(f'{o}/{k}.svg', 'w').write(v())
