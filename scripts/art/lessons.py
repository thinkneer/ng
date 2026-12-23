#!/usr/bin/env python3
"""Drawings of the management lessons (#/management/lessons): one working day in seventeen moments, and one picture for each
book that holds its main idea in a UAE air-conditioning job. Helpers and classes as in value-chain.py; gold = the thing to remember.
Run: python3 scripts/art/lessons.py [id …]   writes content/class-management/lessons/<id>.svg. Our own drawings, not to scale
unless the picture says so."""
import importlib.util, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('vc', os.path.join(HERE, 'value-chain.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
R, D, C, E, T, P, box, svg, hatch, person, n, arrow, W, coins, sheet, house, G, mid, end, ground, note, chiller, truck, shelf, desk = (getattr(_m, k) for k in 'R D C E T P box svg hatch person n arrow W coins sheet house G mid end ground note chiller truck shelf desk'.split())
OUT = os.path.join(HERE, '..', '..', 'content', 'class-management', 'lessons')
BLUE, TEAL, ORANGE, GREEN, STEEL, BROWN, PURPLE, ROSE, GOLD = '#2F6FB5', '#0E8A7E', '#C2571A', '#3C8D4A', '#5F7D95', '#9A6A34', '#7B56B5', '#B0476B', '#B98900'

def bubble(x, y, w, h, tail=10, side='l'):                                                # a speech bubble, its tail under the left or right end
    a = x + 14 if side == 'l' else x + w - 14
    return W(f'M{n(x+6)} {n(y)}H{n(x+w-6)}q6 0 6 6V{n(y+h-6)}q0 6-6 6H{n(a+6)}L{n(a-(4 if side == "l" else -4))} {n(y+h+tail)}L{n(a-6)} {n(y+h)}H{n(x+6)}q-6 0-6-6V{n(y+6)}q0-6 6-6z') + D(f'M{n(x+6)} {n(y)}H{n(x+w-6)}q6 0 6 6V{n(y+h-6)}q0 6-6 6H{n(a+6)}L{n(a-(4 if side == "l" else -4))} {n(y+h+tail)}L{n(a-6)} {n(y+h)}H{n(x+6)}q-6 0-6-6V{n(y+6)}q0-6 6-6z')
def palm(x, y, s=1, c=''):
    fr = ''.join(f'M{n(x+3*s)} {n(y-34*s)}q{n(a*s)} {n(b*s)} {n(c1*s)} {n(d*s)}' for a, b, c1, d in ((-8, -9, -17, -1), (8, -9, 17, -1), (-11, -2, -15, 10), (11, -2, 15, 10), (-3, -10, -8, -13), (4, -10, 9, -12)))
    return D(f'M{n(x)} {n(y)}q{n(-2*s)} {n(-18*s)} {n(3*s)} {n(-34*s)}' + fr, c)
def tower(x, y, w, h, cols=3, rows=5):
    s = box(x, y - h, w, h, 1); g, k = w / cols, (h - 8) / rows
    return s + ''.join(R(x + g * i + g * .25, y - h + 6 + k * j, g * .5, k * .5, 'glass') for i in range(cols) for j in range(rows))
def cup(x, y): return W(f'M{x} {y-12}h16v7q0 5-5 5h-6q-5 0-5-5z') + D(f'M{x} {y-12}h16v7q0 5-5 5h-6q-5 0-5-5zM{x+16} {y-10}q6 0 5 4t-6 3') + D(f'M{x+5} {y-16}q-3-4 0-7M{x+10} {y-16}q-3-4 0-7', 'thin')
def star(x, y, r=2): return D(f'M{x-r} {y}h{2*r}M{x} {y-r}v{2*r}', 'thin')
def clock(x, y, r, h, m):
    a, b = (h % 12 + m / 60) * math.pi / 6 - math.pi / 2, m * math.pi / 30 - math.pi / 2
    return C(x, y, r, 'p') + C(x, y, r, 'w') + C(x, y, r) + D(f'M{n(x)} {n(y)}l{n(r*.5*math.cos(a))} {n(r*.5*math.sin(a))}M{n(x)} {n(y)}l{n(r*.75*math.cos(b))} {n(r*.75*math.sin(b))}', 'fat')

def day():
    X, w, h = 4, 88, 96
    b = []
    def band(y, hh, name, sky): return R(2, y, 356, hh, 'band', 10) + T(10, y + 14, name, 'b') + sky
    def cell(pid, i, y, col, time, label, *body, w=w):
        x = X + i * 88
        return P(pid, col, (x + 1, y, w - 2, h), f'<g transform="translate({n(x + w / 2)} {n(y + 60)})">' + ''.join(body) + '</g>', mid(x + w / 2, y + 76, label), mid(x + w / 2, y + 89, time, 's'))
    y = 4
    b += [band(y, 120, 'EARLY MORNING', D(f'M322 {y+17}h30', 'sunray') + W(f'M329 {y+17}a8 8 0 0 1 16 0z').replace('class="p"', 'class="sun"').replace('class="w"', 'class="sun"') + D(f'M337 {y+6}v-3M327 {y+9}l-3-2M347 {y+9}l3-2', 'sunray'))]
    y += 20
    b += [cell('effective', 0, y, TEAL, '06:30', 'First hour', D('M-34 0h68'), clock(-14, -26, 15, 6, 30), cup(12, 0))]
    b += [cell('goal', 1, y, STEEL, '07:30', 'Factory walk', W('M-34-34h24l8 12h8l8-12h24v30H14L6-16h-8l-8 12h-24z').replace('M-34-34', 'M-36-36'), D('M-36-36h24l8 12h8l8-12h24v30h-24l-8-12h-8l-8 12h-24z'), arrow(-48 + 14, -21, -14, -21), arrow(14, -21, 34, -21))]
    b += [cell('output', 2, y, BLUE, '08:30', 'With the team', person(-24, 0, 1.3), person(-8, 0, 1.3), person(8, 0, 1.3), person(24, 0, 1.3), D('M-34-34h40', 'fat'), D('M-14-34l-5 8h10z'), D('M-32-40v6', 'fat'))]
    b += [cell('spin', 3, y, ORANGE, '10:00', 'On the roof', D('M-36 0h72'), chiller(-34, 0, 42, 18), person(22, 0, 1.3), bubble(6, -48, 28, 18, 7, 'r'), mid(20, -34, '?'))]
    y = 130
    b += [band(y, 120, 'LATE MORNING', C(337, y + 12, 6, 'sun') + D(f'M337 {y+3}v-1M337 {y+21}v2M328 {y+12}h-2M346 {y+12}h2M331 {y+6}l-2-2M343 {y+6}l2-2M331 {y+18}l-2 2M343 {y+18}l2 2', 'sunray'))]
    y += 20
    b += [cell('positioning', 0, y, PURPLE, '11:00', 'Consultant', D('M-10 0v-10q-14-4-14-20 0-18 20-18t20 18q0 6 5 12h-7v10q0 4-8 4'), G(GOLD, D('M-14-14v-26M2-14v-26M-14-20h16M-14-28h16M-14-36h16', 'goldl')))]
    b += [cell('ogilvy', 1, y, ROSE, '11:45', 'The brochure', W('M0-6q-16-8-32-4v-34q16-4 32 4 16-8 32-4v34q-16-4-32 4z'), D('M0-6q-16-8-32-4v-34q16-4 32 4 16-8 32-4v34q-16-4-32 4zM0-6v-34'), D('M-26-36q10-1 20 3', 'fat'), D('M-26-28q10-1 20 3M-26-22q10-1 20 3M6-20q10-5 20-3', 'thin'), R(7, -37, 18, 11, 'thin'))]
    b += [cell('offers', 2, y, GREEN, '12:30', 'The quotation', sheet(-24, -46, 34, 46, 5), D('M14-4l14-24 6 4-14 24-8 4z'), T(-19, -4, 'AED', 's'))]
    b += [cell('adventures', 3, y, BROWN, '13:15', 'Lunch stories', D('M-36 0h72'), E(0, -5, 20, 6, 'p'), E(0, -5, 20, 6, 'w'), E(0, -5, 20, 6), D('M-12-8q12-10 24 0', 'thin'), bubble(-34, -48, 30, 20, 7), bubble(8, -42, 26, 16, 6, 'r'), D('M-28-41h18M-28-35h12M13-34h15', 'thin'))]
    y = 256
    b += [band(y, 120, 'AFTERNOON', D(f'M322 {y+22}h30', 'sunray') + C(337, y + 14, 6, 'sun'))]
    y += 20
    b += [cell('hard', 0, y, STEEL, '14:00', 'A hard talk', person(-24, 0, 1.4), person(24, 0, 1.4), desk(-12, 0, 24), D('M-2-34h4M-2-28h4', 'thin'), D('M0-46v8', 'warm fat'), C(0, -32, 1.4, 'warm'))]
    b += [cell('creativity', 1, y, GREEN, '15:00', 'Design review', D('M-34 0h68'), D('M-30 0v-34M30 0v-34'), W('M-34-34q34-18 68 0-34-6-68 0z'), D('M-34-34q34-18 68 0-34-6-68 0z'), G(GOLD, D('M0 0v-16M0-10q-10-2-10-10 10 0 10 10M0-14q0-9 10-9 0 9-10 9', 'goldl')))]
    b += [cell('innovator', 2, y, ORANGE, '15:45', 'Small rival', box(-34, -36, 40, 36, 2), D('M-28-28h28M-28-20h28M-28-12h28', 'thin'), G(GOLD, box(16, -14, 16, 14, 2), D('M20-7h8', 'goldl')), arrow(24, -20, 24, -40))]
    b += [cell('chasm', 3, y, BROWN, '16:30', 'First buyers', W('M-38-22h22l6 22h-28z'), D('M-38-22h22l6 22M38-22h-18l-8 22'), W('M38-22h-18l-8 22h26z'), person(-28, -22, 1), G(GOLD, D('M-16-22h36', 'goldl')), person(26, -22, .8), person(34, -22, .8))]
    y = 382
    b += [band(y, 224, 'EVENING', D(f'M342 {y+5}a8 8 0 1 0 6 12 7 7 0 0 1-6-12z', 'goldl') + star(318, y + 10) + star(300, y + 16, 1.5) + star(278, y + 8, 1.5))]
    y += 20
    b += [cell('zero', 0, y, STEEL, '17:30', 'Drive home', D('M-8-40L-30 0M8-40L30 0'), D('M0-38v5M0-28v6M0-16v8', 'thin'), tower(-38, -20, 14, 26, 2, 3), tower(24, -20, 14, 20, 2, 3), W('M4-2v-7l3-6h9l3 6v7z'), D('M4-2v-7l3-6h9l3 6v7z'))]
    b += [cell('strategy', 1, y, BLUE, '18:15', 'One-page plan', palm(18, 0, 1.1), D('M-38-10h50M-38-4h50', 'cold'), D('M-38-7h46', 'cold flow'), D('M-26-22v-20M-32-34h12v12h-12z'))]
    b += [cell('powers', 2, y, BROWN, '19:00', 'The old fort', W('M-34 0v-24h6v-14h12v14h32v-14h12v14h6V0z'), D('M-34 0v-24h6v-14h12v14h32v-14h12v14h6V0zM-28-38v-4h4v4M-20-38v-4h4v4M16-38v-4h4v4M24-38v-4h4v4M-6 0v-10q6-8 12 0V0'))]
    b += [cell('outsiders', 3, y, GREEN, '19:45', 'The money', coins(-20, -3, 3), coins(2, -3, 6), G(GOLD, coins(24, -3, 9)), D('M-34 0h68'))]
    y += 102
    b += [P('emyth', PURPLE, (5, y, 350, 94), house(36, y + 66, 66, 42), D(f'M12 {y+66}H150'), R(52, y + 40, 12, 12, 'glass'), person(122, y + 66, 1.4), person(142, y + 66, 1.4), T(172, y + 38, 'Tea with a friend'), T(172, y + 54, '20:45 · his six vans,', 's'), T(172, y + 67, 'and his name in every box', 's'))]
    return svg(360, 610, 'One working day in the UAE in seventeen moments, from the first hour at 06:30 to tea with a friend at 20:45; each moment opens one business book', *b)

def effective():
    b = [mid(180, 16, 'One Tuesday, in half hours')]
    x0, w, y = 20, 20, 34
    kind = 'mmcccmttqqmxxcmm'                                                                # 16 half hours, 8 to 4
    col = dict(m=STEEL, c=BLUE, t=PURPLE, q=GREEN, x=BROWN)
    for i, k in enumerate(kind): b += [G(col[k], box(x0 + i * w, y + (i * 7) % 5, w - 3, 24, 2))]
    b += [mid(180, 80, 'messages, calls, meetings, waiting: all of it in crumbs', 's'), arrow(180, 88, 180, 108)]
    y = 118
    b += [G(GOLD, R(20, y, 77, 34, 'p', 3), R(20, y, 77, 34, 'w', 3), D(f'M23 {y}h71q3 0 3 3v28q0 3-3 3H23q-3 0-3-3v-28q0-3 3-3z', 'goldl'), mid(58, y + 21, 'two hours'))]
    for i in range(12): b += [G(STEEL, box(x0 + (i + 4) * w, y + 5 + (i * 7) % 5, w - 3, 24, 2))]
    b += [T(20, 172, 'First in the day, phone in a drawer:', 's'), T(20, 185, 'the one thing only you can do.', 's')]
    return svg(360, 194, 'A working day cut into sixteen scattered half hours; below, the same day with one unbroken block of two hours placed first', *b)

def goal():
    st = [('Frame', 7), ('Piping', 6), ('Wiring', 6), ('Test bay', 4), ('Packing', 8)]
    b, x, c = [mid(180, 16, 'Chillers a week each step could make')], 14, 96
    top_, bot = [], []
    for i, (_, v) in enumerate(st): top_ += [(x + i * 66 + 6, c - v * 6), (x + i * 66 + 60, c - v * 6)]; bot += [(x + i * 66 + 6, c + v * 6), (x + i * 66 + 60, c + v * 6)]
    d = 'M' + 'L'.join(f'{n(a)} {n(q)}' for a, q in top_) + 'L' + 'L'.join(f'{n(a)} {n(q)}' for a, q in reversed(bot)) + 'z'
    b += [G(BLUE, W(d), D(d))]
    b += [G(GOLD, R(x + 3 * 66 + 6, c - 24, 54, 48, 'w'), D(f'M{x+204} {c-24}h54M{x+204} {c+24}h54', 'goldl'))]
    for i, (s, v) in enumerate(st): b += [mid(x + i * 66 + 33, c + 4, str(v)), mid(x + i * 66 + 33, 164, s, 't' if v == 4 else 's')]
    b += [''.join(chiller(150 + (i % 2) * 30, 50 - (i // 2) * 0, 24, 10) for i in range(2)), T(142, 34, 'the pile', 's')]
    b += [mid(180, 186, 'The whole factory makes 4 a week. One hour lost at the', 's'), mid(180, 199, 'narrow step is an hour lost by everyone: AED 10,750.', 's')]
    return svg(360, 208, 'The factory drawn as a pipe: frame 7, piping 6, wiring 6, test bay 4, packing 8 a week; the test bay is the neck and chillers pile up before it', *b)

def output():
    b = [D('M30 132L334 74', 'fat'), W('M86 122l-14 34h28z'), D('M86 122l-14 34h28z'), ground(156)]
    b += [D('M40 90v34', 'goldl'), D('M35 118l5 7 5-7', 'goldl'), mid(48, 72, 'one hour'), mid(48, 85, 'of yours', 's')]
    for i in range(8): x = 148 + i * 24; b += [person(x, 132 - (x - 30) * 58 / 304 - 2, 1.4)]
    b += [mid(236, 34, '160 hours'), mid(236, 47, 'saved by eight engineers in a year', 's')]
    b += [mid(180, 176, '8 people × ½ hour a week × 40 weeks, from one lesson', 's')]
    return svg(360, 186, 'A lever: one hour of teaching on the short arm lifts eight engineers, 160 hours a year, on the long arm', *b)

def spin():
    b = [ground(204)]
    cx = 98
    for r, col in ((92, ORANGE), (66, ORANGE), (42, ORANGE), (18, ORANGE)): b += [G(col, C(cx, 204 - r, r, 'p'), C(cx, 204 - r, r, 'w'), C(cx, 204 - r, r))]
    b += [mid(cx, 190, 'noise')]
    lab = [(204 - 36, 'Situation, Problem', '“It is a bit noisy.”'), (204 - 84, 'Implication', 'top-floor guests complain'), (204 - 132, 'Implication', '12 rooms shut, 60 nights'), (204 - 184, 'Need-payoff', '12 × 60 × 500 = AED 360,000')]
    for i, (y, a, c) in enumerate(lab):
        b += [D(f'M{cx} {y}L196 {y - 2}', 'lead'), C(cx, y, 2, 'dot'), T(200, y - 2, a), T(200, y + 11, c, 's')]
    b += [mid(180, 226, 'It did not grow. She followed it, and did the sum herself.', 's')]
    return svg(360, 234, 'A small complaint, noise, inside growing circles: guests complain, rooms are not sold, 360,000 dirhams a summer', *b)

def positioning():
    b = [G(PURPLE, W('M96 206v-26q-46-14-46-74 0-76 84-80 78-2 82 70 0 14 14 32 4 8-6 10l-8 2v18q0 16-18 16h-22v32z'), D('M96 206v-26q-46-14-46-74 0-76 84-80 78-2 82 70 0 14 14 32 4 8-6 10l-8 2v18q0 16-18 16h-22v32'))]
    b += [D('M92 44v116M164 44v116', 'fat')]
    for i, s in enumerate(('Brand one', 'Brand two', 'Brand three')): y = 66 + i * 26; b += [R(92, y - 13, 72, 17, 'p'), D(f'M92 {y+4}h72', 'fat'), mid(128, y, s, 's')]
    b += [G(GOLD, R(92, 131, 72, 17, 'w'), D('M92 148h72', 'goldl'), mid(128, 144, '?'))]
    b += [D('M168 142L236 118', 'lead'), T(240, 98, 'The empty rung:'), T(240, 113, '“back by evening”'), T(240, 128, 'Nobody stands there,', 's'), T(240, 141, 'he can check it by', 's'), T(240, 154, 'phone, and it is true.', 's')]
    b += [mid(180, 222, 'The ladder is in the consultant’s head, not in your brochure.', 's')]
    return svg(360, 230, 'A head in outline with a ladder inside: three rungs carry known brands, a fourth is empty and gold', *b)

def ogilvy():
    b = [R(16, 10, 150, 190, 'p', 4), R(16, 10, 150, 190, '', 4), G(GOLD, R(26, 22, 130, 24, 'w', 2), D('M30 30h122M30 39h90', 'goldl'))]
    b += [G(STEEL, R(26, 56, 130, 62, 'w', 2), R(26, 56, 130, 62, '', 2)), chiller(56, 108, 70, 26), G(ROSE, R(26, 123, 130, 12, 'w', 1), D('M30 129h100'))]
    b += [D(''.join(f'M26 {146 + i * 8}h{130 if i % 3 else 112}' for i in range(6)), 'thin')]
    def eyes(x, y, k, of=5): return ''.join(D(f'M{x+i*20} {y}q8-8 16 0-8 8-16 0z', '' if i < k else 'far') + (C(x + 8 + i * 20, y, 2.4, 'dot') if i < k else '') for i in range(of))
    b += [D('M170 34h16', 'lead'), eyes(192, 34, 5), T(192, 54, 'the first line'), T(192, 67, 'what, what changed, by when', 's')]
    b += [D('M170 129h16', 'lead'), eyes(192, 116, 2), T(192, 136, 'the caption'), T(192, 149, 'under every photo', 's')]
    b += [D('M170 170h16', 'lead'), eyes(192, 172, 1), T(192, 192, 'the rest', 's')]
    return svg(360, 208, 'A page with eyes beside it: five readers for the first line, a couple for the caption, one for the rest. The eyes show Ogilvy’s ratio of five to one; the caption’s are a guess', *b)

def offers():
    b = [mid(180, 16, 'What the buyer weighs against AED 400,000')]
    def cellb(x, y, col, a, c, up): return G(col, box(x, y, 132, 44, 4), T(x + 10, y + 19, a), T(x + 10, y + 34, c, 's'), arrow(x + 122, y + (22 if up else 7), x + 122, y + (7 if up else 22), 'fat', 5))
    b += [cellb(20, 28, GREEN, 'The result', 'cold rooms all summer', 1), cellb(160, 28, GREEN, 'How sure it is', 'or a rental, at our cost', 1)]
    b += [D('M14 84H298', 'fat')]
    b += [G(GOLD, D('M20 94h276v52h-276z', 'goldl')), cellb(24, 98, ORANGE, 'The wait', '10 days, not 9 weeks', 0), cellb(160, 98, ORANGE, 'The trouble', 'one phone call', 0)]
    b += [T(304, 58, 'raise', 's'), T(304, 124, 'shrink'), mid(180, 168, 'Every rival shouts about the top line. Work on the bottom one.', 's')]
    return svg(360, 178, 'Value as a fraction: the result and how sure it is on top, the wait and the trouble below; the lower line, in gold, is where to work', *b)

def adventures():
    def fr(x, y, col, a, c, *body): return G(col, R(x, y, 164, 92, 'p', 4), R(x, y, 164, 92, 'w', 4), R(x, y, 164, 92, '', 4), f'<g transform="translate({x + 82} {y + 52})">' + ''.join(body) + '</g>', mid(x + 82, y + 70, a), mid(x + 82, y + 84, c, 's'))
    b = [fr(10, 8, BLUE, 'Right, and too late', 'the Edsel, 1957', D('M-50-4q2-10 14-11l14-13h28l14 12q22 1 24 12z', 'p'), D('M-50-4q2-10 14-11l14-13h28l14 12q22 1 24 12z'), C(-28, -3, 7, 'p'), C(-28, -3, 7), C(26, -3, 7, 'p'), C(26, -3, 7), D('M-18-16h32M-2-27v11', 'thin'))]
    b += [fr(186, 8, ROSE, 'The rule and the wink', 'General Electric, about 1960', sheet(-54, -40, 38, 38, 5), C(28, -20, 17, 'p'), C(28, -20, 17), D('M18-24q4-4 8 0M20-12q8 7 16 0'), C(35, -24, 1.8, 'dot'))]
    b += [fr(10, 108, GREEN, 'Skill walks, secrets stay', 'the space-suit engineer, 1962', person(-34, 2, 1.9), arrow(-20, -14, 4, -14, 'fat', 6), box(24, -30, 32, 26, 3), D('M31-30v-6q0-9 9-9t9 9v6', 'fat'), C(40, -18, 3, 'dot'))]
    b += [fr(186, 108, ORANGE, 'A neighbour’s fire', 'the salad-oil collapse, 1963', box(-52, -36, 28, 36, 1), D('M-46-36q-6-8 2-14 0 6 4 6 0-8 8-12-2 8 4 12 2 4-2 8', 'warm'), box(-14, -30, 28, 30, 1), box(24, -34, 28, 34, 1), D('M-20-24q4-4 4-9M18-20q4-4 4-9', 'warm'))]
    return svg(360, 208, 'Four small pictures for four true stories: a car, a rule beside a winking face, a person walking away from a locked box, and a fire next to other houses', *b)

def hard():
    b = [ground(150)]
    for i in range(6):
        h = 22 + i * 17; x = 34 + i * 48; tilt = 13 - i * 1.5
        b += [f'<g transform="rotate({n(tilt)} {x + 14} 150)">' + G(ORANGE if i else GOLD, box(x, 150 - h, 13 + i, h, 1.5), D(f'M{x} {150-h}h{13+i}v{h}h-{13+i}z', 'goldl') if i == 0 else '') + '</g>']
    b += [T(14, 90, 'one quiet yes'), T(14, 103, 'AED 1,000', 's'), D('M34 106L42 124', 'lead')]
    b += [end(268, 30, 'By Thursday five others know'), end(268, 43, 'AED 72,000 a year', 's')]
    b += [mid(180, 172, 'The shortcut felt like peace. It was the first tile.', 's')]
    return svg(360, 182, 'A row of dominoes, the first small and gold, each next one larger: one secret pay rise pushes over five more', *b)

def creativity():
    b = [G('#D98A1E', C(300, 38, 16, 'sun')), D('M300 14v-8M324 38h8M300 62v8M276 38h-8M317 21l6-6M317 55l6 6M283 21l-6-6M283 55l-6 6', 'sunray'), T(196, 26, 'orders, orders,', 's'), T(196, 39, 'every week', 's')]
    b += [ground(180), D('M54 180V84M196 180V104'), G(GREEN, W('M34 88q60-44 186 14-86-28-186-14z'), D('M34 88q60-44 186 14-86-28-186-14z')), D('M54 84L30 180M196 104l22 76', 'thin')]
    b += [G(GOLD, D('M124 180v-44M124 160q-26-2-26-24 26 0 26 24M124 150q0-24 26-24 0 24-26 24', 'goldl')), D('M112 180q12-7 24 0', 'thin')]
    b += [T(222, 128, 'The first Saturday'), T(222, 142, 'of the month in the', 's'), T(222, 155, 'test bay, never for sale', 's'), mid(180, 202, 'A new idea starts ugly and weak. Give it shade, and an end date.', 's')]
    return svg(360, 210, 'A seedling in gold under a stretched shade sail, while the sun of weekly orders burns beside it', *b)

def innovator():
    b = [D('M36 12V168H340', 'fat'), T(42, 18, 'what it can do', 's'), end(340, 182, 'years', 's')]
    b += [G(STEEL, R(36, 82, 304, 22, 'w')), T(42, 96, 'what an ordinary buyer can use', 's')]
    b += [G(BLUE, D('M40 78Q180 60 330 30', 'fat'), end(330, 22, 'our big chiller'))]
    b += [G(GOLD, D('M60 160Q210 140 330 58', 'goldl'), T(196, 158, 'the small plain module')), D('M191 154L176 142', 'lead')]
    b += [C(278, 97, 5, 'p'), C(278, 97, 5), D('M282 101L292 116', 'lead'), T(262, 128, 'good enough, and cheap', 's')]
    b[-1] = T(238, 128, 'good enough, cheaper', 's')
    return svg(360, 190, 'Two rising lines against a band of what buyers can use: the big chiller is already above it; the small module starts below and climbs into it', *b)

def chasm():
    b = [G(BROWN, W('M0 78h112l10 22-12 26 12 30-6 44H0z'), D('M0 78h112l10 22-12 26 12 30-6 44'), W('M360 78H230l-10 26 14 24-10 30 8 42h128z'), D('M360 78H230l-10 26 14 24-10 30 8 42')), hatch(4, 180, 104, 18, 7), hatch(240, 180, 116, 18, 7)]
    b += [person(28, 78, 1.3), person(48, 78, 1.3), person(68, 78, 1.3), person(88, 78, 1.3)]
    for i in range(12): b += [person(246 + (i % 6) * 19, 78 - (i // 6) * 13, .95)]
    b += [G(GOLD, D('M112 78H230', 'goldl'), D('M112 78q59 44 118 0M140 92v-14M171 100v-22M202 92v-14', 'goldl')), mid(171, 118, 'one hospital'), mid(171, 131, 'that hospitals', 's'), mid(171, 144, 'believe', 's')]
    b += [mid(58, 32, 'Four who love'), mid(58, 45, 'the new', 's'), mid(294, 32, 'Two hundred who ask:'), mid(294, 45, '“Who else has it?”', 's')]
    return svg(360, 204, 'A deep valley between four keen early buyers and a crowd of careful ones; one gold bridge, a hospital that other hospitals believe', *b)

def zero():
    b = [G(STEEL, box(12, 14, 196, 170, 2))]
    for r in range(6):
        for c_ in range(7): x, y = 20 + c_ * 26.5, 22 + r * 26.5; b += [R(x, y, 20, 15, 'p', 1.5), R(x, y, 20, 15, '', 1.5), C(x + 7.5, y + 7.5, 4.8, 'thin'), D(f'M{n(x+15)} {n(y+4)}v8', 'thin')]
    b += [mid(110, 200, 'from one to ten thousand', 's')]
    b += [G(GOLD, W('M264 146V56h40v90z'), D('M264 146V56h40v90M260 56h48M260 48h48v8h-48zM264 104h40M277 62v36M291 62v36M284 56v48', 'goldl')), D('M250 146h68', 'fat'), *(D(f'M{228} {y}q14-6 28 0', 'air') for y in (70, 82, 94)), mid(284, 166, 'the first wind tower'), mid(284, 180, 'Somebody had to be', 's'), mid(284, 193, 'the one to try it.', 's')]
    return svg(360, 208, 'A wall of forty-two identical outdoor units beside one gold wind tower, the first of its kind', *b)

def strategy():
    def oasis(x, title, sub, one):
        s = mid(x + 82, 16, title) + mid(x + 82, 29, sub, 's') + D(f'M{x+14} 40v108M{x+24} 40v108', 'cold')
        s += D(f'M{x+19} 40v106', 'cold flow')
        for i in range(4):
            y = 62 + i * 28; on = one and i == 1
            s += D(f'M{x+24} {y-(4 if on else 1)}h74M{x+24} {y+(4 if on else 1)}h74', 'cold') if (on or not one) else D(f'M{x+24} {y-6}v12', 'fat')
            if on: s += D(f'M{x+26} {y}h70', 'cold flow')
            if on: s += G(GOLD, palm(x + 118, y + 14, 1.25, 'goldl'))
            else: s += palm(x + 118, y + 8, .55, 'far')
        return s
    b = [oasis(6, 'Eleven priorities', 'every gate a little open', 0), D('M180 10V150', 'far'), oasis(186, 'One, now', 'the others wait their turn', 1)]
    b += [mid(180, 172, 'The same water. A plan says which gate stays shut.', 's')]
    return svg(360, 180, 'Two pictures of a falaj: with every gate slightly open no palm grows; with one gate open one palm stands tall in gold', *b)

def powers():
    names = ['scale', 'network', 'a new way', 'hard to leave', 'the name', 'a rare thing', 'process']
    b = [ground(150)]
    for i, s in enumerate(names):
        x = 10 + i * 49; h = 62 + (14 if i == 3 else 0) + (8 if i in (2, 4) else 0)
        last = i == 6
        d = f'M{x} 150l3-{h}h28l3 {h}z'
        m = ''.join(f'M{x+3+j*11} {150-h}v-6h6v6' for j in range(3))
        b += [G(GOLD if last else BROWN, W(d), D(d + m, 'goldl' if last else ''), D(f'M{x+17} {150-h+14}v9', 'fat'))]
        if i < 6: b += [G(BROWN, R(x + 33, 112, 17, 38, 'p'), R(x + 33, 112, 17, 38, 'w'), D(f'M{x+33} 112h17'))]
        b += [mid(x + 17, 168 + (13 if i % 2 else 0), s, 's')]
    b += [mid(180, 18, 'Seven walls that keep others out'), T(196, 40, 'eleven years of a small book', 's'), D('M322 46L326 76', 'lead')]
    return svg(360, 190, 'A mud-brick fort with seven towers named scale, network, a new way, hard to leave, the name, a rare thing and process; the last, slowest one is gold', *b)

def outsiders():
    doors = [('second shift', 'over 300 %', 92, GOLD), ('buy a firm', '18 %', 72, GREEN), ('go abroad', '10 %, perhaps', 50, STEEL), ('repay a loan', '7 %, sure', 40, BLUE), ('bank', '4 %', 28, STEEL)]
    b = [ground(140), mid(180, 14, 'Five doors for the next dirham')]
    for i, (a, c, h, col) in enumerate(doors):
        x = 14 + i * 69
        g = 'goldl' if i == 0 else ''
        b += [G(col, W(f'M{x+10} 140v-{h-12}q18-20 36 0v{h-12}z'), D(f'M{x+10} 140v-{h-12}q18-20 36 0v{h-12}z', g), C(x + 39, 140 - h * .4, 1.8, 'dot')), mid(x + 28, 158, a, 's'), mid(x + 28, 172, c, 't' if i == 0 else 's')]
    b += [mid(180, 194, 'Written side by side, there is little left to argue.', 's')]
    return svg(360, 202, 'Five doors of different height for the next dirham: a second shift returns over 300 per cent, buying a firm 18, going abroad 10, repaying a loan 7, the bank 4', *b)

def emyth():
    b = [D('M180 46v14M62 74v-14h236v14M180 60v14M62 104v16M180 104v16M298 104v16')]
    def bx(x, y, s, who='Rashid', g=0): return G(GOLD if g else STEEL, box(x - 50, y, 100, 30, 3), D(f'M{x-50} {y}h100v30h-100z', 'goldl') if g else '', mid(x, y + 13, s, 's'), mid(x, y + 26, who))
    b += [bx(180, 16, 'the owner'), bx(62, 74, 'sales'), bx(180, 74, 'scheduling', 'someone new', 1), bx(298, 74, 'accounts'), bx(62, 120, 'buying'), bx(180, 120, 'technicians', 'the others'), bx(298, 120, 'quality, hiring')]
    b += [mid(180, 172, 'He had six jobs. Now he has five.'), mid(180, 186, 'Leave one box at a time, with a written page inside it.', 's')]
    return svg(360, 194, 'The boxes of a small AC firm with the name Rashid in nearly all of them; one box, scheduling, is gold and has a new name', *b)

ALL = {f.__name__: f for f in (day, effective, goal, output, spin, positioning, ogilvy, offers, adventures, hard, creativity, innovator, chasm, zero, strategy, powers, outsiders, emyth)}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in (sys.argv[1:] or ALL):
        s = ALL[k](); open(os.path.join(OUT, k + '.svg'), 'w').write(s); print(k, len(s), end='  ')
    print()
