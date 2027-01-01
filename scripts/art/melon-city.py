"""Drawings for Class 11 English Core, snapshots-05 The Tale of Melon City (CLAUDE.md §4c).
python3 scripts/art/melon-city.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the crown, wherever it happens to be.
No hanging is drawn: rope lies or ties, and the noose is only a line at a height."""
import importlib, math, os, sys
from ink import f
S = importlib.import_module('snapshots-about')
W = importlib.import_module('white-horse')
GOLD, PALE, INK, LINE, svg, text, at = S.GOLD, S.PALE, S.INK, S.LINE, S.svg, S.text, S.at
SKIN, BROWN, BLUE, GREY, RED, STONE, GREEN, CREAM = '#C99B72', '#7A5A42', '#6F87A6', '#A9AFB5', '#A4493D', '#D8CCB6', '#6E8F5A', '#EFE6D2'
B = ' font-weight="700"'


def ln(d, w=1.2, extra=''): return f'<path d="{d}" {LINE} stroke-width="{w}"{extra}/>'
def tint(d, o=.2): return f'<path d="{d}" class="uf" fill="currentColor" fill-opacity="{o}"/>'
def both(d, o=.2, w=1.2): return tint(d, o) + ln(d, w)
def fill(d, c, w=1.2): return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def ink(d, w=1.2, c=INK, extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def circ(x, y, r, c, w=1.2): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>'
def rot(x, y, a, k, b): return f'<g transform="translate({f(x)} {f(y)}) rotate({a}) scale({k})">{b}</g>'


def crown(x, y, k=1, a=0):
    """centre of the base line at x, y; 32 wide, 20 high"""
    b = fill('M-14 0L-17 -17L-8 -9L0 -21L8 -9L17 -17L14 0C6 3 -6 3 -14 0z', GOLD, 1.4)
    b += ''.join(circ(i, j, 1.7, GOLD, 1) for i, j in ((-17, -18), (0, -22), (17, -18))) + ink('M-13 -4.6C-5 -2 5 -2 13 -4.6', 1)
    return rot(x, y, a, k, b)


def melon(x, y, k=1):
    """centre at x, y; 44 wide, 38 high"""
    b = f'<ellipse cx="0" cy="0" rx="22" ry="19" fill="#DCE5B8" stroke="{INK}" stroke-width="1.5"/>'
    for r in (-16, -8.5, 0, 8.5, 16): b += f'<path d="M0 -18.6C{f(r*1.34)} -9 {f(r*1.34)} 9 0 18.6" fill="none" stroke="{GREEN}" stroke-width="{2.8 if abs(r) < 9 else 2.2}"/>'
    return at(x, y, k, b + ink('M0 -19q-1 -5 3 -7', 1.8))


def man(x, y, k=1, coat=BLUE, hat='cap', legs=True, arms='down', flip=1, beard=None, face='plain', trim=None):
    """standing person seen from the front, feet at x, y; 92 high to the top of the head"""
    b = ''
    if legs: b += fill('M-10 -34H10L9 -3H2L0 -28L-2 -3H-9z', INK, 1) + ink('M-9 -2h-4M9 -2h4', 3)
    if arms == 'down': b += fill('M-12 -66C-19 -60 -20 -46 -18 -34H-12z', coat, 1.1) + fill('M12 -66C19 -60 20 -46 18 -34H12z', coat, 1.1) + circ(-15, -32, 3.2, SKIN, 1) + circ(15, -32, 3.2, SKIN, 1)
    if arms == 'point': b += fill('M-12 -66C-19 -60 -20 -46 -18 -34H-12z', coat, 1.1) + circ(-15, -32, 3.2, SKIN, 1) + fill('M10 -67L34 -62V-55L10 -52z', coat, 1.1) + circ(37, -58, 3.4, SKIN, 1) + ink('M39 -58h6', 2.6, SKIN)
    if arms == 'up': b += fill('M-11 -66L-27 -84L-22 -89L-6 -72z', coat, 1.1) + circ(-26, -89, 3.4, SKIN, 1) + fill('M12 -66C19 -60 20 -46 18 -34H12z', coat, 1.1) + circ(15, -32, 3.2, SKIN, 1)
    if arms == 'shrug': b += ''.join(f'<g transform="scale({s} 1)">' + fill('M9 -68C17 -66 21 -58 22 -50L30 -58L34 -53L22 -41C15 -44 12 -50 11 -56z', coat, 1.1) + circ(34, -58, 3.2, SKIN, 1) + '</g>' for s in (-1, 1))
    b += fill('M-12 -67C-6 -71 6 -71 12 -67L14 -28H-14z', coat, 1.2)
    if trim: b += ink('M0 -69V-28M-14 -31H14', 2.2, trim)
    b += fill('M-4 -74H4V-68C2 -66 -2 -66 -4 -68z', SKIN, 1) + f'<ellipse cx="0" cy="-82" rx="9" ry="10.5" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>'
    if beard: b += fill('M-9 -80C-8 -66 -3 -58 0 -56C3 -58 8 -66 9 -80C5 -76 -5 -76 -9 -80z', beard, 1)
    b += {'plain': ink('M-5 -84h2.6M2.4 -84H5', 1.5) + ink('M-2.6 -77h5.2', 1.1), 'frown': ink('M-6 -87.5l4.4 1.8M6 -87.5l-4.4 1.8', 1.4) + ink('M-4.4 -83.6h1.6M2.8 -83.6h1.6', 1.9) + ink('M-3 -75.8q3 -2.6 6 0', 1.2),
          'shut': ink('M-6 -84q1.8 1.6 3.6 0M2.4 -84q1.8 1.6 3.6 0', 1.1), 'smile': ink('M-5 -84h2M3 -84H5', 1.7) + ink('M-4 -78q4 3.4 8 0', 1.2), 'open': ink('M-5 -85h2M3 -85H5', 1.8) + f'<ellipse cx="0" cy="-77" rx="2.2" ry="2.8" fill="{INK}"/>'}[face]
    H = {'cap': lambda: fill('M-10 -86C-10 -97 10 -97 10 -86z', BROWN, 1.1), 'turban': lambda: fill('M-11 -86C-15 -98 -2 -102 3 -98C14 -98 14 -90 11 -86C4 -90 -4 -90 -11 -86z', PALE, 1.1) + ink('M-9 -90C-2 -97 6 -96 11 -90M-4 -97C2 -94 6 -92 8 -88', .9),
         'hair': lambda: fill('M-10 -82C-13 -98 13 -98 10 -82C8 -90 -8 -90 -10 -82z', INK, 1), 'bald': lambda: '', 'flat': lambda: fill('M-9 -88L-11 -96H11L9 -88z', INK, 1) + fill('M-15 -95L0 -101L15 -95L0 -90z', INK, 1),
         'helmet': lambda: fill('M-10 -84C-11 -99 11 -99 10 -84z', GREY, 1.1) + ink('M0 -96v-5', 2.4), 'crown': lambda: crown(0, -88, .66)}
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(k*flip) if flip < 0 else k} {k})">{b + H[hat]()}</g>'


def arch(x, y, w=150, h=130, ow=92, oh=84, joints=True):
    """triumphal arch, front view, base centre at x, y; ow, oh = the opening"""
    a, o = w / 2, ow / 2; r = o * .62; s = y - oh + r
    b = f'<path d="M{f(x-a)} {y}V{y-h}H{f(x+a)}V{y}H{f(x+o)}V{f(s)}A{f(o)} {f(r)} 0 0 0 {f(x-o)} {f(s)}V{y}z" fill="{STONE}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    b += fill(f'M{f(x-a-5)} {y-h}H{f(x+a+5)}V{y-h-8}H{f(x-a-5)}z', STONE, 1.5)
    if joints:
        for i in range(1, 9):
            t = math.pi * i / 9; c, q = -math.cos(t), -math.sin(t)
            b += ink(f'M{f(x+c*o)} {f(s+q*r)}L{f(x+c*(o+13))} {f(s+q*(r+13))}', 1)
        b += ''.join(ink(f'M{f(x-a)} {yy}H{f(x-o)}M{f(x+o)} {yy}H{f(x+a)}', .8) for yy in range(int(y - 16), int(s) - 4, -16))
        b += ink(f'M{f(x-a+10)} {y-h+8}H{f(x+a-10)}V{y-h+20}H{f(x-a+10)}z', .9)
    return b


def rider(x, y, k=1, bare=True):
    """a king on a walking horse, hooves at y, facing right"""
    b = W.standing()
    b += fill('M66 54H100L104 82H62z', RED, 1.2) + ink('M64 76H103', 1.6, PALE)
    b += fill('M70 60C66 40 68 22 76 14H92C98 24 97 44 94 60z', BLUE, 1.4) + ink('M79 15C77 30 77 46 80 60', 1, PALE)
    b += fill('M78 56L102 62L100 88L92 88L91 70L76 70z', INK, 1) + ink('M92 89h13', 4.4)
    b += fill('M86 24L112 38L109 45L84 38z', BLUE, 1.2) + circ(113, 42, 3.8, SKIN, 1) + ink('M113 42C122 44 134 44 150 42', 1.3)
    b += fill('M79 15V6H88V15z', SKIN, 1) + f'<ellipse cx="84" cy="-4" rx="9.5" ry="11.5" fill="{SKIN}" stroke="{INK}" stroke-width="1.3"/>'
    b += fill('M75 4C76 14 84 18 91 10C92 6 93 3 93 2C88 6 80 6 75 4z', BROWN, 1) + fill('M75 -2C70 -18 92 -22 93 -8C86 -12 79 -10 75 -2z', BROWN, 1) + ink('M88 -7l4 1.6', 1.4) + ink('M89 -3.6h1.8', 1.8)
    return at(x, y - 128 * k, k, b)


def icon(n):
    """small emblems for the ring, in a field of about 36, centre 0, 0"""
    if n == 'builder': return fill('M-3 -4L3 -4L4 16H-4z', BROWN, 1.1) + fill('M-14 -14H10L14 -9V-4H-14z', GREY, 1.1)
    if n == 'workmen': return fill('M-13 -7H9L4 5H-8z', BLUE, 1.1) + ink('M5 1L16 -3M-6 5L-10 13M3 5L6 13', 2) + circ(-10, 10, 4.4, PALE, 1.4)
    if n == 'masons': return fill('M-14 2H14V12H-14z', RED, 1.1) + fill('M-14 -8H-1V2H-14zM-1 -8H14V2H-1z', RED, 1.1)
    if n == 'architect': return fill('M-14 -12H14V12H-14z', CREAM, 1.1) + ink('M-9 9V-1A9 8 0 0 1 9 -1V9', 1.5) + ink('M-11 -8l6 4M11 -8l-6 4', 1.6, RED)
    if n == 'arch': return at(0, 13, .2, arch(0, 0, 150, 120, 84, 78, False).replace('stroke-width="1.6"', 'stroke-width="6"').replace('stroke-width="1.5"', 'stroke-width="6"'))
    if n == 'rod': return fill('M-4 -16H4V15H-4z', PALE, 1.1) + ''.join(ink(f'M-4 {i}h{4 if i % 2 else 6}', 1) for i in range(-12, 15, 5)) + ink('M8 -13H16', 2)


def ring():
    """the blame goes round and comes home"""
    cx, cy, R = 170, 158, 104
    N = [('the King', None), ('chief of builders', 'builder'), ('workmen', 'workmen'), ('masons', 'masons'), ('architect', 'architect'), ('the arch', 'arch'), ('the tallest man', 'rod')]
    P = [(cx + R * math.sin(2 * math.pi * i / 7), cy - R * math.cos(2 * math.pi * i / 7)) for i in range(7)]
    s = ''
    for i in range(7):
        a, b = 2 * math.pi * i / 7 + .27, 2 * math.pi * (i + 1) / 7 - .29
        if i == 0: a += .06
        if i == 6: b -= .06
        p = lambda t, r=R: (cx + r * math.sin(t), cy - r * math.cos(t))
        (x0, y0), (x1, y1) = p(a), p(b); (h0, k0), (h1, k1) = p(b - .09, R + 6), p(b - .09, R - 6)
        s += ln(f'M{f(x0)} {f(y0)}A{R} {R} 0 0 1 {f(x1)} {f(y1)}M{f(h0)} {f(k0)}L{f(x1)} {f(y1)}L{f(h1)} {f(k1)}', 2.2)
    ax, ay = P[4]
    s += ln(f'M{f(ax+10)} {f(ay-24)}L{cx-6} {cy-R+40}M{cx-16} {cy-R+47}l10 -7l2 12', 1.8, ' stroke-dasharray="6 4"')
    for i, ((x, y), (n, ic)) in enumerate(zip(P, N)):
        s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{25 if not i else 21}" fill="{CREAM}" stroke="currentColor" stroke-width="1.5"/>'
        s += at(x, y, .86, icon(ic)) if ic else crown(x, y + 11, 1.05)
    L = [(170, 22, 'the King', 'middle'), (286, 66, 'chief builder', 'middle'), (296, 222, 'workmen', 'middle'), (232, 288, 'masons', 'middle'), (110, 288, 'architect', 'middle'), (40, 222, 'the arch', 'middle'), (54, 66, 'the tallest', 'middle')]
    for x, y, t, a in L: s += text(x, y, t, 13, a, B if t == 'the King' else '')
    s += text(196, 176, 'changed', 12) + text(196, 191, 'the plans', 12)
    return svg(340, 296, 'A ring of blame: an arrow leads from the King to the chief builder, the workmen, the masons, the architect, the arch and the tallest man, and back to the King; a dashed arrow runs straight from the architect to the King', s)


def plate():
    """he rides under it"""
    s = tint('M4 196H336V216H4z', .22) + ''.join(ln(f'M{x} 206h12', .8) for x in range(12, 330, 34))
    s += arch(178, 200, 262, 172, 190, 142)
    s += rider(96, 204, .98)
    for x, c, h in ((16, GREEN, 'hair'), (34, RED, 'turban'), (322, BROWN, 'cap'), (304, GREEN, 'hair')): s += man(x, 214, .6, c, h, face='open')
    s += crown(128, 55, .95, -32)
    s += ink('M163 66L150 60M166 74L150 74M160 58L154 50', 1.8)
    return svg(340, 220, 'A king on a horse rides through a wide stone arch that is too low; his crown is knocked off and tumbles behind him while people look on', s)


def height():
    """one body, two heights"""
    s = tint('M4 226H336V240H4z', .25)
    s += arch(78, 226, 128, 170, 78, 104) + man(78, 226, 1.1, BLUE, 'hair', trim=PALE, face='frown') + crown(112, 90, .62, 38)
    s += ln('M28 122H150', 1.4, ' stroke-dasharray="5 4"')
    for x, h, c, t, kk in ((196, 1, RED, 'cap', .78), (226, 1, GREEN, 'turban', .74), (256, 1, BROWN, 'bald', .84), (308, 1, BLUE, 'crown', 1.1)):
        s += man(x, 226, kk, c, t, trim=PALE if t == 'crown' else None, beard=GREY if t == 'bald' else None, face='frown' if t == 'crown' else 'shut')
    s += ln('M176 136H334', 1.4, ' stroke-dasharray="5 4"')
    s += text(78, 20, 'the arch: too low', 13) + text(252, 20, 'the noose: high', 13) + text(256, 104, 'who reaches?', 12)
    return svg(340, 246, 'On the left a tall king under an arch whose underside is lower than his crown; on the right three short men below a dashed line and the same tall king, who alone reaches it', s)


def scaffold():
    s = tint('M4 190H336V210H4z', .25)
    s += fill('M110 150H296V160H110z', BROWN, 1.4) + ''.join(fill(f'M{x} 160h9v34h-9z', BROWN, 1.2) for x in (118, 198, 280)) + ink('M127 160L198 192M207 192L280 160', 2.2, BROWN)
    for i in range(4): s += fill(f'M{74+i*9} {184-i*8.6}H110V{f(192.6-i*8.6)}H{74+i*9}z', BROWN, 1)
    s += arch(204, 150, 104, 92, 56, 58)
    s += ink('M153 112C160 118 168 118 176 112M152 107C160 113 168 113 177 107', 3.4, '#B98F52') + ink('M152 110C130 118 116 132 92 146', 3, '#B98F52')
    s += man(84, 190, .74, RED, 'helmet', arms='point', face='plain')
    s += man(318, 196, .9, GREEN, 'flat', arms='up', face='open', trim=PALE)
    for i, x in enumerate((14, 34, 54)): s += man(x, 216, .62, (BLUE, BROWN, GREEN)[i], ('turban', 'hair', 'cap')[i], face='open')
    s += ink('M40 132l-4 -9M28 134l-9 -7M52 134l4 -9', 1.8, 'currentColor')
    return svg(340, 218, 'A stone arch stands on a wooden platform with a rope round one leg, pulled by a guard; a small crowd mutters on the left and a councillor raises his hand on the right', s)


def litter(x, y, top, k=1):
    b = ink('M-66 -40H66', 4, BROWN) + fill('M-28 -46H28V-36H-28z', RED, 1.2) + ink('M-26 -36v5M-13 -36v5M0 -36v5M13 -36v5M26 -36v5', 1.4, RED) + top
    for s_ in (-1, 1): b += man(s_ * 54, 8, .68, INK if s_ < 0 else GREEN, 'flat', arms='down', face='shut')
    b += ink('M-66 -40H-44M44 -40H66', 4, BROWN)
    return at(x, y, k, b)


def carried():
    """two who cannot walk and cannot see"""
    old = fill('M-20 -46C-20 -74 -10 -84 0 -84S20 -74 20 -46z', GREY, 1.3) + ink('M-10 -46C-9 -58 -7 -66 -4 -72M10 -46C9 -58 7 -66 4 -72', .9)
    old += f'<ellipse cx="0" cy="-92" rx="11" ry="12.5" fill="{SKIN}" stroke="{INK}" stroke-width="1.3"/>' + fill('M-11 -90C-11 -72 -5 -58 0 -54C5 -58 11 -72 11 -90C6 -85 -6 -85 -11 -90z', PALE, 1.2) + ink('M-7 -95q2.4 1.8 4.8 0M2.2 -95q2.4 1.8 4.8 0', 1.3) + ink('M-8 -99q3 -2 6 0M2 -99q3 -2 6 0', 1.3, PALE) + ink('M-3 -84h6', 1.1)
    new = melon(0, -65, 1) + crown(0, -82, .8)
    s = tint('M4 138H336V152H4z', .22) + litter(86, 134, old) + litter(254, 134, new)
    s += text(86, 172, 'the wisest man', 13) + text(254, 172, 'the new King', 13) + ln('M170 24V160', 1, ' stroke-dasharray="3 5"')
    return svg(340, 180, 'Two litters side by side, each carried by two ministers: on the left a blind old man with a white beard, on the right a melon wearing the crown', s)


def gate():
    s = tint('M4 196H336V214H4z', .22)
    s += fill('M40 200V60H300V200H212V118A42 42 0 0 0 128 118V200z', STONE, 1.5)
    for x0 in (30, 250): s += fill(f'M{x0} 200V40H{x0+60}V200z', STONE, 1.5) + fill(f'M{x0-4} 40V28H{x0+10}V34H{x0+23}V28H{x0+37}V34H{x0+50}V28H{x0+64}V40z', STONE, 1.5) + fill(f'M{x0+24} 92V76A6 6 0 0 1 {x0+36} 76V92z', INK, 1)
    s += fill('M90 60V50H104V56H118V50H132V56H146V50H160V56H174V50H188V56H202V50H216V56H230V50H250V60z', STONE, 1.3)
    s += ''.join(ink(f'M{x} {y}h12', .8) for x, y in ((48, 120), (66, 150), (44, 174), (262, 118), (284, 146), (266, 172), (104, 74), (220, 82), (236, 74)))
    s += man(170, 206, .98, GREEN, 'hair', face='smile', arms='down') + melon(170, 156, .62)
    s += circ(157, 158, 3.4, SKIN, 1) + circ(183, 158, 3.4, SKIN, 1)
    for x, g in ((104, 1), (236, -1)): s += man(x, 208, .9, RED, 'helmet', arms='point', flip=g, face='open')
    s += ink('M92 208V104M248 208V104', 2.6, BROWN) + fill('M92 92L97 106H87z', GREY, 1) + fill('M248 92L253 106H243z', GREY, 1)
    return svg(340, 220, 'A smiling man with a melon in his hands walks through a city gate while two guards with spears point at him', s)


def journey():
    """four places of one crown"""
    X = [44, 128, 212, 296]; s = ''
    T = ['on a head', 'on the road', 'on nobody', 'on a melon']
    b = [man(X[0], 138, 1, BLUE, 'crown', trim=PALE, face='plain'), arch(X[1], 138, 72, 82, 46, 54) + crown(X[1] + 2, 136, .62, 64),
         fill(f'M{X[2]-20} 138V74C{X[2]-20} 54 {X[2]+20} 54 {X[2]+20} 74V138z', RED, 1.4) + fill(f'M{X[2]-26} 138V104H{X[2]-16}V114H{X[2]+16}V104H{X[2]+26}V138z', BROWN, 1.3) + crown(X[2], 42, .8),
         fill(f'M{X[3]-20} 138V74C{X[3]-20} 54 {X[3]+20} 54 {X[3]+20} 74V138z', RED, 1.4) + fill(f'M{X[3]-26} 138V104H{X[3]-16}V114H{X[3]+16}V104H{X[3]+26}V138z', BROWN, 1.3) + melon(X[3], 97, .86) + crown(X[3], 82, .74)]
    for i, (x, t) in enumerate(zip(X, T)):
        s += f'<g data-step="{i+1}">{b[i]}' + ln(f'M{x-36} 139H{x+36}', 1.2) + text(x, 158, t, 12.5) + (ln(f'M{x-42} 100m-5 -5l5 5l-5 5', 2) if i else '') + '</g>'
    return svg(340, 168, 'Four pictures of one crown: on a king, on the road under an arch, in the air above an empty throne, and on a melon on the throne', s)


def verse():
    """couplets as steps, and a sentence that falls through the gap"""
    s = ''
    for i, (y, a) in enumerate(((16, 'a'), (92, 'b'), (168, 'c'))):
        s += both(f'M40 {y}H300V{y+48}H40z', .1 + .05 * i, 1.2)
        for j, w in enumerate((198, 186)): s += ln(f'M{56 if (i, j) != (1, 0) else 128} {y+17+j*17}h{w if (i, j) != (0, 1) and (i, j) != (1, 0) else 120}', 2, ' opacity=".55"')
        s += text(318, y + 21, a, 15, 'middle', B) + text(318, y + 39, a, 15, 'middle', B)
    s += text(190, 54, '… you shall be', 13.5, 'start') + text(52, 82, 'the gap', 12, 'start')
    s += fill('M56 99H116V119H56z', PALE, 1.2) + f'<text x="86" y="114" font-size="14" text-anchor="middle" font-weight="700" fill="{INK}">Hanged</text>'
    s += ln('M276 60C270 84 170 74 124 102M136 103l-12 -1l5 -11', 2.2)
    return svg(340, 226, 'Three boxes of two lines each with rhyme letters aa, bb, cc; an arrow falls from the end of the first box across the gap to the word Hanged in the second', s)


# ---------- card drawings, 240 wide ----------
def faces():
    s = ''
    for i, (x, fc, t) in enumerate(((46, 'plain', 'just'), (120, 'frown', 'angry'), (194, 'plain', 'placid'))):
        s += at(x, 184, 1.5, man(0, 0, 1, BLUE, 'crown' if i != 1 else 'hair', legs=False, trim=PALE, face=fc))
    return svg(240, 140, 'The same king three times: calm with his crown, frowning without it, and calm again', s)


def plans():
    s = fill('M26 14H214V134H26z', CREAM, 1.6) + ink('M60 122V76C60 30 180 30 180 76V122M44 122H196M44 122V26H196V122', 2)
    s += ink('M66 122V92C66 60 174 60 174 92V122', 2.4, RED, ' stroke-dasharray="6 4"') + ink('M120 46V62M114 56l6 8l6 -8', 2.2, RED) + crown(198, 130, .8, 8) + ink('M34 22h22M34 28h14', 1)
    return svg(240, 148, 'A plan of an arch with a lower arch drawn into it as a dashed line, and the crown as a seal in the corner', s)


def crowd():
    s = ''
    for i in range(7): s += man(18 + i * 34, 168, .8, (GREEN, BROWN, GREY, BLUE, RED, BROWN, GREEN)[i], ('hair', 'turban', 'cap', 'hair', 'turban', 'hair', 'cap')[i], face='open', legs=False, arms='up' if i % 2 else 'down')
    for i in range(6): s += man(36 + i * 34, 196, .9, (RED, BLUE, GREEN, BROWN, GREY, BLUE)[i], ('cap', 'hair', 'turban', 'hair', 'cap', 'turban')[i], face='frown' if i % 2 else 'open', legs=False)
    s += fill('M88 8H152V42H126L120 54L114 42H88z', PALE, 1.5) + crown(120, 34, .8)
    return svg(240, 173, 'A restless crowd with open mouths and raised fists; above it a speech bubble with the crown', s)


def shrug():
    s = tint('M4 140H236V150H4z', .2) + both('M76 56L120 34L164 56V60H76z', .2, 1.3) + ''.join(ln(f'M{x} 60V92', 2) for x in (82, 158)) + ln('M70 92H170', 2)
    s += melon(120, 76, .7) + crown(120, 63, .56)
    for x, c, h in ((34, GREEN, 'turban'), (92, BROWN, 'hair'), (148, RED, 'cap'), (206, BLUE, 'hair')): s += man(x, 146, .62 if 60 < x < 180 else .9, c, h, arms='shrug', face='smile')
    return svg(240, 152, 'A crowned melon in a small palace; in front of it four people shrug their shoulders and smile', s)


def goat():
    s = tint('M4 132H236V148H4z', .2)
    for r in range(5):
        for c in range(5 - (r > 2)): s += fill(f'M{18+c*22+(r%2)*9} {120-r*13}h21v12h-21z', RED, 1)
    s += fill('M128 124l20 -7l5 10l-20 7zM112 112l18 4l-3 11l-18 -4zM150 130l18 -2l1 9l-18 1z', RED, 1)
    s += fill('M168 92C176 84 204 84 210 92C214 100 212 112 206 114H174C168 110 166 100 168 92z', PALE, 1.4) + fill('M206 92L214 74L228 80L232 90L222 92L214 104z', PALE, 1.4) + ink('M216 75C212 66 206 64 202 66M220 76C218 68 214 64 210 62', 2.2) + ink('M176 114V132M184 114V132M198 114V132M206 112V132', 3) + circ(221, 83, 1.4, INK, .5) + ink('M224 92q-2 8 -6 9', 2) + ink('M168 94q-6 -4 -7 -9', 2.4)
    s += crown(64, 52, .9, -8)
    return svg(240, 150, 'A half-fallen brick wall, a goat beside it, and a crown on top of the wall', s)


def custom():
    """custom = accident + time"""
    s = melon(44, 66, 1.05) + text(84, 74, '+', 24) + circ(120, 66, 23, PALE, 1.6) + ink('M120 66V49M120 66L132 72', 2) + text(156, 74, '=', 24)
    s += fill('M176 92V54H226V92z', BROWN, 1.4) + fill('M182 54V40H220V54z', RED, 1.3) + crown(201, 86, .9)
    for x, t in ((44, 'accident'), (120, 'years'), (201, 'custom')): s += text(x, 120, t, 14)
    return svg(240, 136, 'A melon plus a clock equals a throne with a crown: accident and years make a custom', s)


OUT = dict(ring=ring, plate=plate, height=height, scaffold=scaffold, carried=carried, gate=gate, journey=journey, verse=verse, faces=faces, plans=plans, crowd=crowd, shrug=shrug, goat=goat, custom=custom)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in OUT.items(): open(f'{o}/{k}.svg', 'w').write(v())
