#!/usr/bin/env python3
"""Drawings of the value chain (#/management): the whole idea on one page, the nine activities at an imagined chiller
factory, eight skills, four true cases and the master's test. Helpers and classes as in hvac-building.py and
economy-map.py, plus: gold = the margin, you = our own firm. On skill and case pages the chain stands on its end, so every
row has room for words on a phone. Bars are to scale; everything else is not. Our own drawings.
Run: python3 scripts/art/value-chain.py [id …]   writes content/class-management/map/<id>.svg"""
import importlib.util, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('em', os.path.join(HERE, 'economy-map.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
R, D, C, E, T, P, box, svg, hatch, person, n, arrow, W, coins, sheet, disc, house, stall = (getattr(_m, k) for k in 'R D C E T P box svg hatch person n arrow W coins sheet disc house stall'.split())
OUT = os.path.join(HERE, '..', '..', 'content', 'class-management', 'map')
PLUM, BLUE, TEAL, ORANGE, GREEN, STEEL, BROWN, PURPLE, ROSE, GOLD = '#7A3E57', '#2F6FB5', '#0E8A7E', '#C2571A', '#3C8D4A', '#5F7D95', '#9A6A34', '#7B56B5', '#B0476B', '#B98900'
COL = dict(inbound=BROWN, operations=STEEL, outbound=TEAL, marketing=ORANGE, service=GREEN, infrastructure=BLUE, people=ROSE, technology=PURPLE, procurement=BROWN, margin=GOLD)
NAME = dict(infrastructure='Firm infrastructure', people='People (HR)', technology='Technology', procurement='Procurement', inbound='Inbound logistics', operations='Operations', outbound='Outbound logistics', marketing='Marketing, sales', service='Service')
SUPPORT, PRIMARY = ['infrastructure', 'people', 'technology', 'procurement'], ['inbound', 'operations', 'outbound', 'marketing', 'service']
A = dict(inbound=10, operations=262, outbound=12, marketing=24, service=14, procurement=4, technology=16, people=6, infrastructure=16)     # AED thousand per chiller
B = dict(inbound=6, operations=236, outbound=26, marketing=12, service=8, procurement=3, technology=6, people=3, infrastructure=10)        # the rival
assert sum(A.values()) == 364 and sum(B.values()) == 310

def top(pid, col, hit, *b): return f'<g data-part="{pid}" style="--c:{col}">' + ''.join(b) + R(*hit, 'hit', 3) + '</g>'      # hit area above the shape, so its gold frame shows
def G(col, *b): return f'<g style="--c:{col}">' + ''.join(b) + '</g>'
def mid(x, y, s, c='t'): return T(x, y, s, c, 'middle')
def end(x, y, s, c='s'): return T(x, y, s, c, 'end')
def ground(y, w=360): return D(f'M0 {y}H{w}') + hatch(0, y + 1, w, 6, 6)
def note(x, y, x2, y2, *lines, a=''):                                                      # a label with a leader line to the thing
    return D(f'M{n(x2)} {n(y2)}L{n(x)} {n(y + 3)}', 'lead') + ''.join(T(x, y - 4 - (len(lines) - 1 - i) * 12, s, 't' if i == 0 else 's', a) for i, s in enumerate(lines))
def chiller(x, y, w=84, h=28):
    k = 3
    s = box(x, y - h, w, h, 2) + ''.join(E(x + w * (j + .5) / k, y - h - 1, w / 8, w / 40, 'p') + E(x + w * (j + .5) / k, y - h - 1, w / 8, w / 40) for j in range(k))
    s += D('M' + 'L'.join(f'{n(x + 4 + j * (w - 8) / 8)} {n(y - h + 5 if j % 2 == 0 else y - h * .42)}' for j in range(9)), 'thin')
    return s + R(x + w * .25, y - h * .32, w * .5, h * .2, 'p', 2) + R(x + w * .25, y - h * .32, w * .5, h * .2, '', 2)
def truck(x, y, load=2):                                                                    # bed 118 wide, cab at the right
    s = R(x, y - 16, 128, 5, 'p') + R(x, y - 16, 128, 5) + W(f'M{x + 130} {y - 8}v-30h16l10 14v16z') + D(f'M{x + 135} {y - 34}h9l6 9h-15z', 'thin')
    s += ''.join(chiller(x + 4 + i * 62, y - 16, 56, 20) for i in range(load))
    return s + ''.join(C(x + k, y - 6, 6, 'p') + C(x + k, y - 6, 6) + C(x + k, y - 6, 1.6, 'dot') for k in (18, 34, 104, 142))
def shelf(x, y, w, h, rows=3, fill=.8):
    s = D(f'M{x} {y}v-{h}M{x + w} {y}v-{h}')
    for r in range(rows):
        yy = y - r * h / rows - 3; s += D(f'M{x} {n(yy)}h{w}')
        k = int((w - 6) / 15)
        s += ''.join(box(x + 4 + i * 15, yy - 13, 12, 13) for i in range(k) if (i * 7 + r * 3) % 10 < fill * 10)
    return s
def desk(x, y, w=52): return D(f'M{x} {y - 18}h{w}M{x + 5} {y - 18}v18M{x + w - 5} {y - 18}v18')

def value_chain():
    X, Y, S, H, w, tip = 6, 26, 30, 104, 58, 350
    y_t, mid_, bot = Y, Y + (4 * S + H) / 2, Y + 4 * S + H
    right = X + 5 * w
    b = [R(2, 4, 356, 262, 'band', 10), T(10, 18, 'THE CHAIN', 'b')]
    act = dict(infrastructure='money, planning, law', people='finding, teaching, keeping', technology='know-how, design, software', procurement='choosing who to buy from')
    slope = (tip - right - 14) / (mid_ - y_t)                                               # the arrow's edge, so support strips end on it
    for i, k in enumerate(SUPPORT):
        y = Y + i * S; x0, x1 = right - 14 + (y - y_t) * slope, right - 14 + (y + S - y_t) * slope
        b += [top(k, COL[k], (X, y, right - X, S), W(f'M{X} {y}H{n(x0)}L{n(x1)} {y + S}H{X}z'), D(f'M{X} {y}H{n(x0)}L{n(x1)} {y + S}H{X}z'), T(X + 8, y + 19, NAME[k] if k != 'people' else 'Human resources'), end(right - (18 if i == 0 else 8), y + 19, act[k]))]
    y = Y + 4 * S; f = y + 58
    ic = dict(
        inbound=shelf(X + 10, f, 38, 40, 2, .9),
        operations=box(X + w + 14, f - 24, 30, 24) + ''.join(D(f'M{n(X + w + 29 + 7 * math.cos(t))} {n(f - 12 + 7 * math.sin(t))}l{n(3.4 * math.cos(t))} {n(3.4 * math.sin(t))}', 'fat') for t in [q * math.pi / 4 for q in range(8)]) + C(X + w + 29, f - 12, 6.5, 'p') + C(X + w + 29, f - 12, 6.5) + D(f'M{X + w + 22} {f - 24}v-10h14v10', ''),
        outbound=box(X + 2 * w + 8, f - 28, 26, 20) + W(f'M{X + 2 * w + 34} {f - 8}v-14h8l7 7v7z') + ''.join(C(X + 2 * w + q, f - 5, 4.5, 'p') + C(X + 2 * w + q, f - 5, 4.5) for q in (16, 40)),
        marketing=person(X + 3 * w + 17, f, 1.2) + person(X + 3 * w + 43, f, 1.2) + D(f'M{X + 3 * w + 24} {f - 8}h12') + W(f'M{X + 3 * w + 20} {f - 42}h19q4 0 4 4v6q0 4-4 4h-9l-5 5v-5h-5q-4 0-4-4v-6q0-4 4-4z'),
        service=D(f'M{X + 4 * w + 16} {f - 6}l18-18', 'fat') + C(X + 4 * w + 38, f - 28, 7, 'p') + C(X + 4 * w + 38, f - 28, 7) + W(f'M{X + 4 * w + 36} {f - 30}l8-8 4 4-8 8z') + C(X + 4 * w + 14, f - 4, 3.5))
    lab = dict(inbound=('Inbound', 'logistics'), operations=('Operations', ''), outbound=('Outbound', 'logistics'), marketing=('Marketing', 'and sales'), service=('Service', ''))
    for i, k in enumerate(PRIMARY):
        x = X + i * w; x1 = x + w
        shape = f'M{x} {y}H{n(x1)}V{bot}H{x}z'
        if k == 'service':
            a, c = right - 14 + (y - y_t) * slope, right - 14
            shape = f'M{x} {y}H{n(min(a, tip - 14 - (y - mid_) * slope))}L{n(c)} {bot}H{x}z'
        b += [top(k, COL[k], (x, y, w, H), W(shape), D(shape), ic[k], mid(x + w / 2, y + 78, lab[k][0], 's'), mid(x + w / 2, y + 91, lab[k][1], 's') if lab[k][1] else '')]
    q = f'M{right - 14} {y_t}L{tip - 14} {mid_}L{right - 14} {bot}H{right}L{tip} {mid_}L{right} {y_t}z'
    b += [f'<g data-part="margin" style="--c:{GOLD}">' + R(right + 2, y_t, 56, bot - y_t, 'hit', 6) + D(q, 'p') + D(q, 'gold') + D(q) + '</g>', G(GOLD, end(354, y_t + 10, 'Margin', 't'), D(f'M334 {y_t + 14}L{n(right + 18)} {y_t + 44}', 'lead'))]
    # eight skills
    y0 = 274
    b += [R(2, y0, 356, 196, 'band', 10), T(10, y0 + 14, 'EIGHT SKILLS', 'b')]
    def cell(pid, i, col, label, *body, y=y0 + 20, h=82, w=88): x = 4 + (i % 4) * w; yy = y + (i // 4) * (h + 4); return P(pid, col, (x + 1, yy, w - 2, h), '<g transform="translate(%s %s)">' % (n(x + w / 2), n(yy + h - 24)) + ''.join(body) + '</g>', mid(x + w / 2, yy + h - 8, label))
    b += [cell('cost', 0, BLUE, 'Cost it', *(R(-26, -44 + i * 9, v, 6, 'w') + R(-26, -44 + i * 9, v, 6) for i, v in enumerate((12, 52, 16, 26, 14))))]
    b += [cell('drivers', 1, ORANGE, 'Find causes', D('M-28 0V-46M-28 0H30'), D('M-22-42q6 30 50 34', 'fat'), C(2, -15, 3.5, 'p'), C(2, -15, 3.5, 'w'), C(2, -15, 3.5))]
    b += [cell('links', 2, TEAL, 'See links', *(box(x, -14, 15, 14, 2) for x in (-32, -8, 16)), D('M-24-18q12-24 24-2M0-18q12-24 24-2', ''), D('M-4-24l4 5 3-6M20-24l4 5 3-6'))]
    b += [cell('different', 3, ROSE, 'Be different', *(C(x, -10, 8, 'p') + C(x, -10, 8) for x in (-26, -6)), W('M20-40l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z'), D('M20-40l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z'))]
    b += [cell('system', 4, BLUE, 'The river', *(W(f'M{x} -32h16l7 12-7 12h-16l7-12z') + D(f'M{x} -32h16l7 12-7 12h-16l7-12z') for x in (-38, -18, 2, 22)[:4]))]
    b += [cell('rival', 5, STEEL, 'Face a rival', *(R(-28 + i * 20, -a, 7, a, 'w') + R(-28 + i * 20, -a, 7, a) + R(-20 + i * 20, -c, 7, c, 'p') + R(-20 + i * 20, -c, 7, c) for i, (a, c) in enumerate(((42, 30), (20, 26), (34, 16)))), D('M-34 0h68'))]
    b += [cell('choose', 6, PURPLE, 'Choose', D('M0 0V-18M0-18L-24-40M0-18L24-40', 'fat'), D('M16-41l9 0-1 9'), D('M-30-46l10 10M-20-46l-10 10', 'warm fat'))]
    b += [cell('limits', 7, BROWN, 'Know its limits', C(-6, -26, 15, 'p'), C(-6, -26, 15, 'w'), C(-6, -26, 15), D('M5-15L20 0', 'fat'), mid(-6, -21, '?', 't'))]
    # four true cases
    y1 = 478
    b += [R(2, y1, 356, 108, 'band', 10), T(10, y1 + 14, 'TRUE CASES', 'b')]
    k = dict(y=y1 + 20, h=84)
    b += [cell('ikea', 0, BLUE, 'IKEA', box(-30, -34, 26, 34), D('M-26-30h18M-26-17h18', 'thin'), W('M4-22h28v5H4z'), D('M4-22h28v5H4zM8-17V0M28-17V0'), **k)]
    b += [cell('southwest', 1, ORANGE, 'Southwest', W('M-34-20q4-7 14-7h34q12 0 18 7-8 5-18 5h-40q-8 0-8-5z'), D('M-34-20q4-7 14-7h34q12 0 18 7-8 5-18 5h-40q-8 0-8-5zM-30-24l-6-14h7l9 11M-6-17l-10 14h8l16-14M-34 0h68'), **k)]
    b += [cell('aravind', 2, TEAL, 'Aravind', W('M-30-22q30-28 60 0-30 26-60 0z'), D('M-30-22q30-28 60 0-30 26-60 0z'), C(0, -23, 9, 'p'), C(0, -23, 9), C(0, -23, 3.5, 'dot'), **k)]
    b += [cell('amul', 3, GREEN, 'Amul', W('M-14-30v26q0 4 4 4h20q4 0 4-4v-26l-6-8h-16z'), D('M-14-30v26q0 4 4 4h20q4 0 4-4v-26l-6-8h-16zM-14-30h28M-10-42h20v4h-20z'), **k)]
    y2 = 594
    b += [P('master', PLUM, (2, y2, 356, 64), W(f'M12 {y2 + 2}h336q8 0 8 8v44q0 8-8 8H12q-8 0-8-8v-44q0-8 8-8z'), sheet(18, y2 + 12, 52, 40, 0), D(f'M26 {y2 + 22}h26l8 10-8 10h-26zM35 {y2 + 22}v20M44 {y2 + 22}v20M26 {y2 + 32}h26', 'thin'), D(f'M66 {y2 + 46}l16-22 5 4-16 22-7 3z', ''), T(100, y2 + 28, 'The master’s test'), T(100, y2 + 44, 'a new firm, all eight skills, on paper', 's'))]
    return svg(360, 662, 'The value chain: four support strips over five primary columns, ending in the margin at the point of the arrow; below it eight skills, four true cases and the master’s test', *b)

# ---------- the nine activities, at Barchan ----------
def inbound():
    b = [ground(196), G(BROWN, shelf(146, 196, 108, 96, 4, .9)), G(STEEL, truck(-60, 196, 0)), G(STEEL, box(46, 156, 20, 24), D('M56 156v-8h12', ''))]
    b += [person(112, 196, 1.5), G(BROWN, sheet(121, 172, 13, 17, 3)), G(ORANGE, W('M296 196v-22h26l6 22z'), D('M296 196v-22h26l6 22zM296 192h-16v-52M274 140h12M280 160h-14v14h14'), C(302, 196, 5, 'p'), C(302, 196, 5), C(322, 196, 5, 'p'), C(322, 196, 5))]
    b += [note(8, 136, 50, 154, 'Arrives', 'by sea, by truck'), note(84, 96, 112, 164, 'Checked', 'against the order', a='middle'), note(200, 90, 200, 98, 'Sleeps in the store', 'about seven weeks', a='middle'), note(352, 118, 300, 172, 'To the line', a='end')]
    b += [mid(180, 14, 'AED 6 million of parts, asleep', 't'), mid(180, 28, 'costs AED 480,000 a year at 8 %', 's')]
    return svg(360, 206, 'Inbound logistics: a truck brings parts, they are checked, sleep on shelves for weeks and go to the line by forklift', *b)
def operations():
    b = [ground(190), D('M8 160H352', 'fat'), D('M8 166H352', 'thin'), ''.join(C(x, 172, 5, 'p') + C(x, 172, 5) for x in range(20, 350, 22))]
    b += [G(STEEL, box(18, 146, 62, 12), D('M22 146v-5M76 146v-5')), G(STEEL, box(102, 136, 62, 22), D('M106 142l7 10 7-10 7 10 7-10 7 10 7-10 7 10', 'thin'), D('M172 158v-34l-14 10', 'fat'), D('M156 132l-4 6M160 138l-2 7M152 128l-7 1', 'warm')), G(TEAL, chiller(196, 158, 66, 26), D('M206 124v-10h46v10M229 114v-8', ''), C(229, 98, 9, 'p'), C(229, 98, 9), D('M229 98l5-5', 'fat')), G(GREEN, chiller(284, 158, 62, 24))]
    b += [mid(49, 128, 'Frame'), note(133, 104, 134, 134, 'Pipes and coil', a='middle'), note(229, 78, 229, 88, 'Tested', 'the check', a='middle'), mid(315, 122, 'Packed')]
    b += [G(STEEL, R(20, 24, 320 * 220 / 262, 14, 'w'), R(20, 24, 320 * 220 / 262, 14), R(20 + 320 * 220 / 262, 24, 320 * 42 / 262, 14)), T(20, 16, 'parts 220 (AED thousand)', 's'), end(340, 16, 'our work 42')]
    return svg(360, 200, 'Operations: a line where the frame, the pipes and coil, the test and the packing follow each other; bought-in parts are most of the cost', *b)
def outbound():
    b = [ground(94), G(TEAL, truck(24, 94, 2)), T(206, 58, 'Two on the truck'), T(206, 72, '16,000 ÷ 2 = AED 8,000 each', 's')]
    b += [ground(192), G(ORANGE, truck(24, 192, 1)), D('M94 150h52v24h-52z', 'dash'), T(206, 156, 'One on the truck'), T(206, 170, 'AED 16,000, and half is air', 's')]
    b += [mid(180, 20, 'The same truck, the same driver, the same road', 's')]
    return svg(360, 202, 'Outbound logistics: a truck with two chillers costs half as much for each as a truck with one', *b)
def marketing():
    b = [mid(180, 18, 'Ten quotations at AED 3,000 each'), G(STEEL, *(sheet(24 + i * 32, 28, 22, 30, 4) for i in range(10)))]
    b += [G(GREEN, *(R(24 + i * 32, 28, 22, 30, 'you', 1.5) for i in (3, 7))), *(D(f'M{24 + i * 32 + 11} 62L{180 + (i - 4.5) * 5:.0f} 92', 'lead') for i in range(10))]
    b += [G(ORANGE, W('M140 92h80l-28 34h-24z'), D('M140 92h80l-28 34h-24z')), D('M180 128v14', 'fat'), D('M175 138l5 6 5-6'), mid(180, 162, 'Two orders'), mid(184, 176, 'AED 15,000 of quoting each', 's')]
    b += [person(60, 168, 1.6), person(86, 168, 1.6), G(ORANGE, W('M44 104h56q6 0 6 6v14q0 6-6 6H78l-8 8v-8H44q-6 0-6-6v-14q0-6 6-6z'), D('M44 104h56q6 0 6 6v14q0 6-6 6H78l-8 8v-8H44q-6 0-6-6v-14q0-6 6-6z'), mid(72, 121, 'Prove it', 's'))]
    b += [G(GREEN, sheet(272, 108, 44, 56, 6), C(306, 154, 8, 'p'), C(306, 154, 8, 'w'), C(306, 154, 8), D('M302 154l3 3 5-6')), mid(294, 178, 'a test sheet', 's')]
    return svg(360, 186, 'Marketing and sales: ten quotations go into a funnel and two orders come out; a buyer asks for proof and gets a test sheet', *b)
def service():
    b = [ground(178), G(STEEL, box(196, 96, 156, 82), *(R(210 + i * 28, 112 + j * 30, 14, 16, 'glass') + R(210 + i * 28, 112 + j * 30, 14, 16) for i in range(5) for j in range(2))), G(TEAL, chiller(216, 96, 70, 24)), person(304, 96, 1.4), D('M297 84l-8 6', 'fat')]
    b += [G(GREEN, box(40, 142, 58, 28, 3), W('M98 170v-20h14l10 10v10z'), D('M98 170v-20h14l10 10v10z'), C(56, 172, 6, 'p'), C(56, 172, 6), C(108, 172, 6, 'p'), C(108, 172, 6), mid(69, 160, 'Service', 's'))]
    b += [note(330, 52, 300, 72, 'One visit: AED 30,000', a='end'), mid(100, 26, 'Of 5 chillers, 1 needs a visit')]
    b += [G(ORANGE if i == 4 else STEEL, chiller(18 + i * 34, 62, 28, 13)) for i in range(5)]
    b += [D('M154 72q20 14 30 16', 'warm'), D('M178 83l7 5-8 3', 'warm'), D('M130 136q-4-26 14-30h36', 'air'), D('M174 101l7 5-7 5', 'air'), T(16, 116, 'the news of each fault', 's'), T(16, 129, 'must go back, too', 's')]
    return svg(360, 188, 'Service: a van goes out to a hospital roof where one chiller in five needs a repair visit', *b)
def procurement():
    b = [G(BROWN, desk(20, 160, 72), sheet(36, 118, 20, 24, 4)), person(74, 142, 1.5), ground(160), mid(56, 184, 'Buying work', 't'), mid(56, 197, 'AED 4,000', 's')]
    b += [D('M116 128L332 86', 'fat'), W('M176 160l10-45 10 45z'), D('M176 160l10-45 10 45z'), D('M118 104v18', 'fat'), D('M113 116l5 7 5-7'), G(STEEL, W('M262 100l62-12v-44l-62 12z'), D('M262 100l62-12v-44l-62 12zM283 96v-44M304 92v-44M262 78l62-12')), mid(284, 124, 'Parts', 't'), mid(284, 137, 'AED 220,000', 's')]
    b += [mid(180, 20, 'A small hand on a long lever'), mid(236, 184, '2 % off the parts = AED 4,400', 's'), mid(236, 197, 'more than the whole buying team costs', 's')]
    return svg(360, 206, 'Procurement as a lever: AED 4,000 of buying work moves AED 220,000 of parts', *b)
def technology():
    b = [G(PURPLE, R(108, 56, 144, 84, 'p', 3), R(108, 56, 144, 84, 'w', 3), R(108, 56, 144, 84, '', 3), chiller(138, 122, 84, 34), D('M138 130h84M138 127v6M222 127v6M128 88v34M125 88h6M125 122h6', 'thin')), mid(180, 48, 'One drawing')]
    for x, y, a, s, q in ((12, 28, '', 'fewer kinds to buy', 'M108 70L84 42'), (348, 28, 'end', 'less to store', 'M252 70L278 42'), (12, 176, '', 'quicker to join', 'M108 124L78 162'), (180, 176, 'middle', 'fits the truck', 'M180 140V162'), (348, 176, 'end', 'fewer repairs', 'M252 124L284 162')): b += [T(x, y, s, 't', a), D(q, 'air')]
    b += [mid(180, 200, 'Most of the cost is fixed here, long before the first weld', 's')]
    return svg(360, 208, 'Technology development: one drawing of the chiller changes buying, storing, joining, transport and repairs', *b)
def people():
    b = [ground(168), D('M24 168v-22h66v-22h66v-22h66v-22h110v88', ''), D('M24 146h66M90 124h66M156 102h66', 'fat')]
    b += [G(ROSE, person(54, 146, 1.4), person(118, 124, 1.5), person(184, 102, 1.6), person(262, 80, 1.8)), D('M266 66l14-6', 'fat'), D('M283 56l4-4M284 61l6 0M280 53l1-6', 'warm')]
    b += [T(30, 162, 'week 1', 's'), T(96, 162, 'month 3', 's'), T(162, 162, 'month 8', 's'), T(238, 162, 'one year', 's'), mid(262, 36, 'A brazer whose joints hold'), T(24, 100, 'hired', 's'), T(12, 26, 'What a rival', 't'), T(12, 40, 'cannot buy next month', 's')]
    return svg(360, 178, 'Human resource management: four steps from a new person to a skilled brazer, one year apart', *b)
def infrastructure():
    b = [ground(168)]
    b += [G(BLUE, W('M30 72L180 24 330 72z'), D('M30 72L180 24 330 72zM44 72V168M316 72V168M44 120H316M180 72V168'))]
    b += [G(BLUE, D('M62 106l12-14 11 8 18-18', 'fat'), D('M56 80v28h58', 'thin')), T(124, 92, 'Plan'), T(124, 106, 'next year', 's')]
    b += [G(GREEN, coins(208, 108, 4), coins(230, 108, 6)), T(250, 92, 'Money'), T(250, 106, 'who sees it', 's')]
    b += [G(BROWN, sheet(62, 128, 26, 32, 4), C(82, 152, 6, 'p'), C(82, 152, 6)), T(100, 142, 'Approvals'), T(100, 156, 'to be allowed', 's')]
    b += [G(ORANGE, C(212, 144, 13, 'p'), C(212, 144, 13, 'w'), C(212, 144, 13), D('M212 144v-8M212 144l6 4', 'fat')), T(234, 142, 'Decisions'), T(234, 156, 'a yes waits', 's')]
    b += [mid(180, 60, 'It holds up everything below', 's')]
    return svg(360, 178, 'Firm infrastructure as the frame of a house: plan, money, approvals and decisions', *b)
def margin():
    k, base = .36, 196
    def bar(x, v, col, name, val): return G(col, R(x, base - v * k, 62, v * k, 'p'), R(x, base - v * k, 62, v * k, 'w'), R(x, base - v * k, 62, v * k), mid(x + 31, base - 60, val, 't'), mid(x + 31, base + 16, name, 't'))
    b = [bar(22, 440, GREEN, 'Worth', '440'), bar(112, 400, BLUE, 'Price', '400'), bar(202, 364, STEEL, 'Cost', '364'), D(f'M10 {base}H276', 'fat')]
    yw, yp, yc = (base - v * k for v in (440, 400, 364))
    b += [D(f'M84 {n(yw)}H290M174 {n(yp)}H290M264 {n(yc)}H290', 'dash'), R(276, yp, 8, yc - yp, 'gold'), G(GREEN, R(276, yw, 8, yp - yw, 'w'), R(276, yw, 8, yp - yw)), R(276, yp, 8, yc - yp)]
    b += [T(290, yw - 14, 'Buyer’s gain'), T(290, yw - 1, '40', 's'), T(290, yc + 12, 'Our margin'), T(290, yc + 25, '36', 's'), T(292, 120, 'widen the', 's'), T(292, 132, 'whole gap, not', 's'), T(292, 144, 'only our part', 's'), T(292, 212, 'AED ’000', 's')]
    return svg(368, 220, 'Three heights to scale: worth to the buyer 440, price 400, cost 364 thousand dirhams; the buyer gains 40 and the firm keeps 36', *b)

# ---------- the chain on its end: one row for each activity ----------
def rows(cells, y0=8, h=27, x=6, w=346, lab=121):
    """cells: {activity: (text lines, strong?)} → support rows first, then primary, then the point of the arrow."""
    s, y = '', y0
    for k in SUPPORT + PRIMARY:
        t, on = cells[k]; hh = h if len(t) < 2 else h + 11
        if k == 'inbound': y += 5
        s += G(COL[k], R(x, y, w, hh, 'p'), R(x, y, w, hh, 'w' if on else ''), R(x, y, w, hh), D(f'M{x + lab} {y}v{hh}', 'thin'), T(x + 6, y + hh / 2 + 4, NAME[k], 's' if not on else 't'), *(T(x + lab + 7, y + hh / 2 + 4 - (len(t) - 1) * 6 + i * 12.5, q, 's') for i, q in enumerate(t)))
        y += hh
    return s, y
def point(y, *lines, x=6, w=346, h=44):
    m = x + w / 2
    return D(f'M{x} {y}h{w}L{m} {y + h}z', 'p') + D(f'M{x} {y}h{w}L{m} {y + h}z', 'gold') + D(f'M{x} {y}h{w}L{m} {y + h}z') + ''.join(mid(m, y + 14 + i * 12, q, 't ong' if i == 0 else 's ong') for i, q in enumerate(lines))
def cost():
    b, y, k, x0 = [T(8, 14, 'AED thousand for one chiller', 's')], 22, 196 / 262, 122
    for a in SUPPORT + PRIMARY:
        if a == 'inbound': y += 6
        v = A[a]
        b += [G(COL[a], T(8, y + 14, NAME[a], 's'), R(x0, y + 3, v * k, 14, 'you'), R(x0, y + 3, v * k, 14)), T(x0 + v * k + 5, y + 14, str(v), 't')]
        if a == 'operations': b += [D(f'M{n(x0 + 220 * k)} {y + 3}v14'), mid(x0 + 110 * k, y + 14, 'parts 220', 's')]
        y += 21
    y += 6; b += [D(f'M8 {y}H352'), T(8, y + 16, 'All activities'), T(x0, y + 16, '364'), T(166, y + 16, '+'), R(182, y + 5, 36 * k, 14, 'gold'), R(182, y + 5, 36 * k, 14), T(216, y + 16, 'margin 36  =  price 400')]
    return svg(360, y + 28, 'The cost of each activity for one chiller, drawn to scale: operations 262 of which parts 220, marketing 24, technology 16, infrastructure 16, service 14, outbound 12, inbound 10, people 6, procurement 4', *b)
def drivers():
    X = lambda q: 46 + (q - 80) * 1.42
    Y = lambda v: 196 - (v - 260) * .62
    f = lambda q: 271 + 18600 / q
    b = [D('M46 14V196H352'), *(T(40, Y(v) + 4, str(v), 's', 'end') for v in (300, 350, 400, 450)), *(mid(X(q), 211, str(q), 's') for q in (120, 160, 200, 240, 280)), T(52, 20, 'cost of one, AED ’000', 's'), end(352, 226, 'chillers sold in a year')]
    b += [D(f'M46 {n(Y(271))}H352', 'dash'), T(56, Y(271) - 5, 'comes with each chiller: 271', 's'), D(f'M46 {n(Y(400))}H352', 'goldl'), end(350, Y(400) - 6, 'price 400', 't')]
    q0 = 82
    b += [G(ORANGE, D('M' + 'L'.join(f'{n(X(q))} {n(Y(f(q)))}' for q in [q0 + i * (294 - q0) / 40 for i in range(41)]), 'fat'))]
    for q, dx, dy, a in ((120, 9, 0, ''), (200, 6, -8, ''), (240, 4, -8, '')): b += [G(ORANGE, C(X(q), Y(f(q)), 4.5, 'p'), C(X(q), Y(f(q)), 4.5, 'you'), C(X(q), Y(f(q)), 4.5)), T(X(q) + dx, Y(f(q)) + dy, n(f(q)), 't', a)]
    be = 18600 / 129
    b += [D(f'M{n(X(be))} {n(Y(400))}V196', 'lead'), T(X(be) + 4, 152, 'below 145', 's'), T(X(be) + 4, 164, 'we lose', 's')]
    return svg(360, 232, 'The cost of one chiller against the number sold: 426 at 120 a year, 364 at 200, 348.5 at 240; it crosses the price of 400 at about 145', *b)
def links():
    y = lambda i: 16 + i * 30
    b = []
    for i, k in enumerate(PRIMARY): b += [G(COL[k], R(100, y(i), 122, 24, 'p', 3), R(100, y(i), 122, 24, 'w', 3), R(100, y(i), 122, 24, '', 3), mid(161, y(i) + 16, NAME[k], 's'))]
    b += [T(8, y(1) + 8, 'Full-load test'), T(8, y(1) + 21, '+ AED 2,000', 's'), D(f'M100 {y(1) + 14}h-10', 'warm')]
    b += [G(GREEN, D(f'M222 {y(1) + 12}C278 {y(1) + 12} 278 {y(4) + 12} 226 {y(4) + 12}', 'grow fat'), D(f'M233 {y(4) + 6}l-8 6 8 6', 'grow fat')), T(272, y(3) - 6, 'Fewer visits'), T(272, y(3) + 7, '− AED 4,500', 's')]
    b += [D(f'M98 {y(3) + 14}C70 {y(3) + 10} 70 {y(2) + 14} 96 {y(2) + 14}', 'air fat'), D(f'M89 {y(2) + 8}l8 6-8 6', 'air'), T(8, y(3) + 4, 'Delivery', 's'), T(8, y(3) + 16, 'dates fill', 's'), T(8, y(3) + 28, 'the truck', 's')]
    b += [D(f'M8 {y(5) + 8}H352', 'thin'), mid(180, y(5) + 26, '−2,000 + 4,500 = AED 2,500 better on every chiller')]
    return svg(360, y(5) + 36, 'Links between activities: a test in operations costs 2,000 and saves 4,500 in service; the dates sales agrees decide whether the truck is full', *b)
def different():
    b = [T(10, 16, 'Our chain', 't'), T(190, 16, 'The owner’s chain', 't')]
    ours = (('operations', 'a better coil', 34), ('service', 'an alert by phone', 82), ('technology', 'quiet fans', 130))
    theirs = (('Paying for power', '46,080 less a year', True, BLUE), ('Keeping wards cool', 'no lost days', False, TEAL), ('Letting patients sleep', 'only beside a ward', False, PURPLE))
    for (k, s, y), (t, q, big, c) in zip(ours, theirs):
        b += [G(COL[k], R(8, y, 128, 34, 'p', 3), R(8, y, 128, 34, 'w', 3), R(8, y, 128, 34, '', 3), T(16, y + 15, {'operations': 'Operations', 'service': 'Service', 'technology': 'Technology'}[k]), T(16, y + 28, s, 's')), D(f'M138 {y + 17}h40', 'grow fat'), D(f'M172 {y + 11}l8 6-8 6', 'grow fat'), G(c, R(188, y, 164, 34, 'p', 3), R(188, y, 164, 34, 'w', 3), R(188, y, 164, 34, '', 3), T(196, y + 15, t), T(196, y + 28, q, 's'))]
    b += [D('M8 180H352', 'thin'), T(10, 198, 'Value 46,080 a year', 's'), T(132, 198, 'Extra price 40,000', 's'), end(350, 198, 'Extra cost 18,000')]
    b += [mid(180, 216, 'Paid back to the owner in about ten months')]
    return svg(360, 224, 'Being different: a better coil, a phone alert and quiet fans each touch one activity in the building owner’s own chain', *b)
def system():
    k, top, x = .56, 26, 126
    b, y = [T(x, 16, 'What the owner pays: AED 460,000')], top
    for who, c, m, col, s in (('Part makers', 187, 33, STEEL, 'compressors, coils, fans'), ('Barchan', 144, 36, PLUM, 'our stretch'), ('Contractor', 40, 20, TEAL, 'lifts, joins, hands over')):
        h = (c + m) * k
        b += [G(col, R(x, y, 96, h, 'p'), R(x, y, 96, c * k, 'you' if who == 'Barchan' else 'w'), R(x, y, 96, h)), R(x, y + c * k, 96, m * k, 'gold'), D(f'M{x} {n(y + c * k)}h96', 'thin'), mid(x + 48, y + c * k / 2 + 4, f'costs {c}', 's'), end(x - 8, y + h / 2, who, 't'), T(x + 104, y + c * k + m * k / 2 + 4, f'margin {m}', 't')]
        b += [T(x + 104, y + c * k / 2 + 4, s, 's')]; y += h
    b += [D(f'M{x + 48} {n(y)}v12', 'fat'), D(f'M{x + 42} {n(y + 7)}l6 6 6-6', 'fat'), mid(x + 48, y + 28, 'the owner'), mid(180, y + 46, '371 of costs + 89 of margins = 460', 's')]
    return svg(360, y + 54, 'The value system to scale: part makers cost 187 and margin 33, Barchan 144 and 36, contractor 40 and 20, together the 460 thousand the owner pays', *b)
def rival():
    b, y, k, x0 = [G(PLUM, R(122, 6, 12, 10, 'you'), R(122, 6, 12, 10)), T(139, 15, 'Barchan', 's'), R(196, 6, 12, 10), T(213, 15, 'Lowline', 's'), end(354, 15, 'gap', 's')], 22, 178 / 262, 122
    for a in SUPPORT + PRIMARY:
        if a == 'inbound': y += 6
        u, v = A[a], B[a]; d = u - v
        b += [T(8, y + 15, NAME[a], 's'), G(PLUM, R(x0, y + 2, u * k, 9, 'you'), R(x0, y + 2, u * k, 9)), R(x0, y + 12, v * k, 9), end(354, y + 16, f'{"+" if d > 0 else "−"}{abs(d)}', 't')]
        y += 25
    y += 5; b += [D(f'M8 {y}H354'), T(8, y + 16, 'Cost'), T(x0, y + 16, '364 against 310', 's'), end(354, y + 16, '+54', 't'), T(8, y + 32, 'Price'), T(x0, y + 32, '400 against 340', 's'), end(354, y + 32, '+60', 't'), R(4, y + 38, 352, 20, 'gold', 4), T(8, y + 52, 'Margin', 't ong'), T(x0, y + 52, '36 against 30', 's ong'), end(354, y + 52, '+6', 't ong')]
    return svg(360, y + 64, 'Barchan and Lowline side by side, activity by activity, to scale: Barchan spends 54 thousand more and earns 60 thousand more in price', *b)
def choose():
    N = dict(core=(166, 128, 'Must not fail', 'at 50 °C, by the sea', PLUM), coil=(70, 44, 'One salt-proof', 'coil design', PURPLE), test=(290, 44, 'Every unit tested', 'at 50 °C', STEEL), sell=(302, 128, 'Sold to owners', 'not contractors', ORANGE), stock=(70, 214, 'Compressors', 'always in stock', BROWN), four=(286, 214, 'Repair in four', 'hours', GREEN))
    L = [('core', 'coil'), ('core', 'test'), ('core', 'sell'), ('core', 'stock'), ('core', 'four'), ('coil', 'test'), ('test', 'sell'), ('stock', 'four'), ('four', 'sell')]
    b = [D(f'M{N[a][0]} {N[a][1]}L{N[c][0]} {N[c][1]}', 'fat' if a == 'core' else '') for a, c in L]
    for k, (x, y, s, t, c) in N.items():
        w, h = (134, 48) if k == 'core' else (108, 38)
        b += [G(c, R(x - w / 2, y - h / 2, w, h, 'p', h / 2), R(x - w / 2, y - h / 2, w, h, 'you' if k == 'core' else 'w', h / 2), R(x - w / 2, y - h / 2, w, h, '', h / 2)), mid(x, y - 1, s), mid(x, y + 12, t, 's')]
    return svg(360, 240, 'An activity map: the promise that it never fails at 50 degrees by the sea, joined to a salt-proof coil, a full test, selling to owners, stock and four-hour repairs', *b)
def limits():
    b = []
    q = 'M12 40h72l18 26-18 26h-72z'
    b += [G(STEEL, W(q), D(q), D('M30 40v52M48 40v52M66 40v52', 'thin')), mid(56, 116, 'Chain'), mid(56, 130, 'turns inputs', 's'), mid(56, 142, 'into products', 's'), mid(56, 26, 'a factory', 's')]
    b += [G(TEAL, C(180, 66, 29, 'p'), C(180, 66, 29, 'w'), *(D(f'M{n(180 + 29 * math.cos(a))} {n(66 + 29 * math.sin(a))}A29 29 0 0 1 {n(180 + 29 * math.cos(a + 1.7))} {n(66 + 29 * math.sin(a + 1.7))}', 'fat') for a in (.2, 2.29, 4.39)), person(180, 76, 1.2)), mid(180, 116, 'Shop'), mid(180, 130, 'solves one', 's'), mid(180, 142, 'person’s problem', 's'), mid(180, 26, 'a doctor', 's')]
    pts = [(300, 40), (334, 54), (330, 88), (296, 94), (270, 72), (302, 68)]
    b += [G(PURPLE, *(D(f'M{pts[i][0]} {pts[i][1]}L{pts[j][0]} {pts[j][1]}', 'thin') for i in range(6) for j in range(i)), *(C(x, y, 6, 'p') + C(x, y, 6, 'you') + C(x, y, 6) for x, y in pts)), mid(302, 116, 'Network'), mid(302, 130, 'joins people', 's'), mid(302, 142, 'to each other', 's'), mid(302, 26, 'a bank', 's')]
    return svg(360, 152, 'Three shapes of making value: a chain, a shop that goes round and round one person’s problem, and a network of joined people', *b)

def case(label, cells, *tip):
    s, y = rows(cells); return svg(358, y + 72, label, s, point(y + 5, *tip, h=62))
def ikea():
    return case('IKEA’s chain, standing on its end: what it does differently in each activity', dict(infrastructure=(['long opening hours, one way of working'], 0), people=(['a few helpers, not many salespeople'], 0), technology=(['designs its own flat, simple pieces', 'to suit the box and the price'], 1), procurement=(['large, long orders with chosen makers'], 0), inbound=(['boxes go straight to a store', 'inside the shop'], 1), operations=(['the last step, building it,', 'is left to you'], 1), outbound=(['you find it, carry it and drive it home'], 1), marketing=(['whole rooms on show, clear labels'], 1), service=(['little: play area, café, roof racks'], 0)), 'A lower price', 'because you do part of the work')
def southwest():
    return case('Southwest’s chain in 1996, standing on its end: choices that let a plane leave the gate in fifteen minutes', dict(infrastructure=(['simple rules, few layers'], 0), people=(['well-paid crews who help each other', 'at the gate'], 1), technology=(['ticket machines at the gate'], 0), procurement=(['one type of aircraft, the 737'], 1), inbound=(['no meals to load'], 1), operations=(['short flights, quieter airports,', '15 minutes at the gate'], 1), outbound=(['no bags passed on to other airlines'], 1), marketing=(['low fares, many departures,', 'few travel agents'], 0), service=(['no assigned seats, no classes'], 1)), 'More flights a day', 'from the same plane')
def aravind():
    return case('Aravind’s chain, standing on its end: how a hospital keeps a surgeon’s hour full', dict(infrastructure=(['those who can pay help carry', 'those who cannot'], 1), people=(['trains its own nurses for each task'], 1), technology=(['one careful method, measured always'], 0), procurement=(['makes its own lenses, at Aurolab'], 1), inbound=(['camps bring patients from villages'], 1), operations=(['two tables for one surgeon:', '6 to 8 operations an hour, not 1'], 1), outbound=(['patients go home in groups'], 0), marketing=(['trust, told by one village to the next'], 0), service=(['checks after the operation,', 'glasses fitted'], 0)), 'Sight', 'and enough to serve the next one')
def amul():
    return case('Amul’s chain, standing on its end: a dairy owned by the farmers who bring the milk', dict(infrastructure=(['owned by its farmers:', 'village, district, state'], 1), people=(['managers hired by the farmers'], 0), technology=(['quick tests for fat, cold tanks', 'near the village'], 1), procurement=(['must buy all the milk members bring'], 1), inbound=(['twice a day from lakhs of homes,', 'before it can spoil'], 1), operations=(['milk, butter, powder, cheese'], 0), outbound=(['cold vans and lakhs of shops'], 0), marketing=(['one name for everyone’s milk'], 1), service=(['help for the farmer’s animals'], 0)), 'The margin', 'goes back to the farmer')
def master():
    y0, b = 14, [R(4, 4, 352, 300, 'p', 4), R(4, 4, 352, 300, '', 4), R(8, 8, 344, 292, 'thin', 3)]
    names = ['Firm infrastructure', 'Human resources', 'Technology', 'Procurement', 'Inbound logistics', 'Operations', 'Outbound logistics', 'Marketing, sales', 'Service']
    cost_ = [5, 1, 2, 1, 2, 37, 11, 6, 7]; assert sum(cost_) == 72
    y = 40; b += [T(18, 28, 'Subah Batter'), end(342, 28, 'one pack, sold at ₹80')]
    for s, v in zip(names, cost_):
        b += [T(18, y + 13, s, 's'), D(f'M126 {y + 16}H300', 'far'), T(312, y + 13, f'₹ {v}', 't')]; y += 20
    b += [D(f'M18 {y + 6}H342'), T(18, y + 23, 'Margin'), D(f'M126 {y + 26}H300', 'far'), T(312, y + 23, '₹ ?', 't')]
    y += 40
    for i, s in enumerate(('links', 'drivers', 'buyer', 'rival', 'choice')): b += [R(18 + i * 66, y, 12, 12, '', 2), T(34 + i * 66, y + 10, s, 's')]
    b += [G(GOLD, W(f'M292 {y + 46}l-62-10 2-13 62 10z'), D(f'M292 {y + 46}l-62-10 2-13 62 10zM230 {y + 36}l-14-9 16-4'))]
    b += [T(18, y + 36, 'You draw the bars', 't')]
    return svg(360, 310, 'A blank sheet for the master’s test: the nine costs of one pack of batter, with lines waiting for bars, the margin and five more tasks', *b)

ALL = {'value-chain': value_chain, 'inbound': inbound, 'operations': operations, 'outbound': outbound, 'marketing': marketing, 'service': service, 'infrastructure': infrastructure, 'people': people, 'technology': technology, 'procurement': procurement, 'margin': margin,
       'cost': cost, 'drivers': drivers, 'links': links, 'different': different, 'system': system, 'rival': rival, 'choose': choose, 'limits': limits, 'ikea': ikea, 'southwest': southwest, 'aravind': aravind, 'amul': amul, 'master': master}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in (sys.argv[1:] or ALL):
        s = ALL[k](); open(os.path.join(OUT, k + '.svg'), 'w').write(s); print(k, len(s), end='  ')
    print()
