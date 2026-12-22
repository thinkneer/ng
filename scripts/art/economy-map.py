#!/usr/bin/env python3
"""Drawings of the economy map (#/economics): the whole economy on one page, its places, and three samples of a deeper
level (a price, one share, inflation). Same rules, helpers and classes as hvac-building.py, plus: band = the tint behind a
group of places, b = the group's name, cash = a flow of money. Run: python3 scripts/art/economy-map.py [id …]
writes content/class-economics/map/<id>.svg. Our own drawings, not to scale."""
import importlib.util, os, sys
sys.dont_write_bytecode = True
_s = importlib.util.spec_from_file_location('hb', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hvac-building.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
R, D, C, E, T, P, box, svg, hatch, person, n, arrow = (getattr(_m, k) for k in 'R D C E T P box svg hatch person n arrow'.split())
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'class-economics', 'map')
GREEN, ORANGE, STEEL, TEAL, PURPLE, BROWN, BLUE, ROSE, SEA = '#3C8D4A', '#C2571A', '#5F7D95', '#0E8A7E', '#7B56B5', '#9A6A34', '#2F6FB5', '#B0476B', '#2B8FA8'

def W(d, c=''): return D(d, ('p ' + c).strip()) + D(d, 'w')                       # a closed shape: paper, then its wash
def disc(x, y, r, s='₹'): return C(x, y, r, 'p') + C(x, y, r, 'w') + (T(x, y + 4, s, 't', 'middle') if s else '')
def cash(d): return D(d, 'cash flow')
def head(x, y, way):                                                                # arrow head of a money flow
    dx, dy = {'u': (0, -1), 'd': (0, 1), 'l': (-1, 0), 'r': (1, 0)}[way]
    a, b = (x - 5 * dx - 3.5 * dy, y - 5 * dy - 3.5 * dx), (x - 5 * dx + 3.5 * dy, y - 5 * dy + 3.5 * dx)
    return D(f'M{n(a[0])} {n(a[1])}L{n(x)} {n(y)}L{n(b[0])} {n(b[1])}', 'cash')
def cell(pid, col, x, y, w, h, label, *body, sub=''):                               # a room with its name under it
    return P(pid, col, (x, y, w, h), *body, T(x + w / 2, y + h - (17 if sub else 6), label, 't', 'middle'), T(x + w / 2, y + h - 5, sub, 's', 'middle') if sub else '')
def house(x, y, w=34, h=24): return W(f'M{x} {y}v-{h}l{w/2} -{n(w*.42)} {w/2} {n(w*.42)}v{h}z') + D(f'M{n(x-3)} {n(y-h+2)}L{n(x+w/2)} {n(y-h-w*.42)}L{n(x+w+3)} {n(y-h+2)}M{n(x+w*.4)} {y}v-11h{n(w*.22)}v11') + R(x + w * .14, y - h + 5, 6, 6, 'thin') + R(x + w * .7, y - h + 5, 6, 6, 'thin')
def tree(x, y, s=1): return D(f'M{x} {y}v{n(-10*s)}') + C(x, y - 15 * s, 7 * s, 'p') + C(x, y - 15 * s, 7 * s, 'w')
def stall(x, y, w=38):                                                              # awning, posts, counter with baskets
    k = w / 4
    s = D(f'M{x+2} {y}v-34M{x+w-2} {y}v-34') + R(x, y - 13, w, 13, 'p') + R(x, y - 13, w, 13)
    s += ''.join(D(f'M{n(x+w*f-4)} {y-13}q4-7 8 0', 'thin') for f in (.2, .5, .8))
    return s + W(f'M{x-2} {y-32}l4-10h{w-4}l4 10' + ''.join(f'q{n(-(w+4)/8)} 7 {n(-(w+4)/4)} 0' for _ in range(4)) + 'z') + D(''.join(f'M{n(x+2+j*(w-4)/4)} {y-42}L{n(x-2+j*(w+4)/4)} {y-32}' for j in (1, 2, 3)), 'thin')
def pillars(x, y, w, h, k): return R(x - 3, y - 4, w + 6, 4, 'p') + R(x - 3, y - 4, w + 6, 4) + ''.join(R(x + 3 + j * (w - 12) / (k - 1), y - h, 6, h - 4, 'p') + R(x + 3 + j * (w - 12) / (k - 1), y - h, 6, h - 4) for j in range(k)) + R(x - 2, y - h - 5, w + 4, 5, 'p') + R(x - 2, y - h - 5, w + 4, 5)
def pediment(x, y, w, h): return W(f'M{x-4} {y}L{n(x+w/2)} {y-h}L{x+w+4} {y}z')
def candles(x, y, spec, g=9):
    return ''.join(D(f'M{n(x+i*g+2.5)} {n(y-a-b-4)}v{n(b+8)}') + R(x + i * g, y - a - b, 5, b, 'p' if up else '') + (R(x + i * g, y - a - b, 5, b, 'w') if up else '') + R(x + i * g, y - a - b, 5, b, '' if up else 'ink') for i, (a, b, up) in enumerate(spec))
def coins(x, y, k): return ''.join(E(x, y - i * 4, 9, 3.2, 'p') + E(x, y - i * 4, 9, 3.2, 'w') + E(x, y - i * 4, 9, 3.2) for i in range(k))
def sheet(x, y, w, h, k=4): return R(x, y, w, h, 'p', 1.5) + R(x, y, w, h, 'w', 1.5) + D(''.join(f'M{x+5} {n(y+8+i*(h-12)/k)}h{n(w-10 if i % 2 == 0 else w-18)}' for i in range(k)), 'thin')

def economy():
    b = [R(3, 4, 354, 172, 'band', 10), R(3, 182, 354, 134, 'band', 10), R(3, 322, 354, 164, 'band', 10), R(3, 492, 354, 124, 'band', 10)]
    b += [T(12, 19, 'FROM ABOVE · MACRO', 'b'), T(348, 197, 'MONEY AND SHARES', 'b', 'end'), T(12, 337, 'UP CLOSE · MICRO', 'b'), T(12, 507, 'THE REST OF THE WORLD', 'b')]
    # ground lines
    b += [D('M10 138H350M10 280H350M10 440H350', 'far')]
    # macro: RBI, government, the lookout
    b += [P('central-bank', BROWN, (6, 28, 110, 142), pillars(24, 138, 72, 50, 5), pediment(24, 83, 72, 22), C(60, 76, 6, 'p'), T(60, 80, '₹', 's', 'middle'), D('M18 138h84', 'fat'), T(60, 153, 'RBI', 't', 'middle'), T(60, 165, 'the central bank', 's', 'middle'))]
    b += [P('government', BLUE, (122, 28, 112, 142), pillars(136, 138, 84, 34, 7), R(152, 90, 52, 9, 'p'), R(152, 90, 52, 9, 'w'), R(152, 90, 52, 9), W('M156 90q0-30 22-30t22 30z'), D('M178 60V36M178 37h15v9h-15', ''), D('M167 88q2-20 11-27M189 88q-2-20-11-27', 'thin'), D('M130 138h96', 'fat'), T(178, 153, 'Government', 't', 'middle'), T(178, 165, 'taxes, spending', 's', 'middle'))]
    b += [P('whole-economy', ROSE, (240, 28, 114, 142), W('M246 138q24-34 50-36t52 36z'), R(258, 40, 64, 42, 'p', 3), R(258, 40, 64, 42, 'w', 3), R(258, 40, 64, 42, '', 3), D('M264 74l10-8 9 5 12-17 9 7 12-13', 'fat'), D('M290 82v22'), D('M322 104l14-12 5 5-14 12zM328 108l-5 14M329 108l6 14M329 108v14'), person(316, 122, .7), T(297, 153, 'The lookout', 't', 'middle'), T(297, 165, 'GDP, prices, jobs', 's', 'middle'))]
    # money: banks and the share market
    b += [P('bank', TEAL, (26, 202, 122, 110), pillars(48, 280, 78, 40, 4), pediment(48, 235, 78, 16), W('M77 276v-16q0-10 10-10t10 10v16z'), C(87, 263, 4), T(87, 295, 'Banks', 't', 'middle'), T(87, 307, 'savings and loans', 's', 'middle'))]
    b += [P('shares', PURPLE, (216, 202, 134, 110), box(236, 214, 94, 66, 3), candles(244, 272, [(6, 12, 1), (10, 16, 1), (16, 12, 0), (12, 18, 1), (22, 14, 1), (24, 16, 0), (22, 24, 1), (34, 14, 1)], 10), D('M230 280h106', 'fat'), T(283, 295, 'Share market', 't', 'middle'), T(283, 307, 'owning companies', 's', 'middle'))]
    # micro: homes, market, firms
    b += [P('homes', GREEN, (6, 342, 104, 126), house(14, 440, 40, 28), house(62, 440, 34, 22), tree(56, 440, .9), tree(101, 440, .7), person(38, 446, .8), person(48, 446, .6), T(58, 456, 'Homes', 't', 'middle'))]
    b += [P('market', ORANGE, (124, 342, 112, 126), stall(130, 440, 44), stall(184, 440, 44), person(180, 446, .9), D('M160 372h38v14h-38zM179 372v-8', ''), T(179, 383, '₹ 40', 's', 'middle'), T(180, 456, 'Markets', 't', 'middle'))]
    b += [P('firms', STEEL, (250, 342, 104, 126), W('M258 440v-46l18-12v12l18-12v12l18-12v58z'), R(320, 366, 10, 74, 'p'), R(320, 366, 10, 74, 'w'), R(320, 366, 10, 74), D('M325 360q-6-6 1-10t0-10', 'thin'), R(264, 406, 9, 9, 'thin'), R(281, 406, 9, 9, 'thin'), R(298, 406, 9, 9, 'thin'), D('M276 440v-14h14v14M312 440v-26h32v26z'), T(303, 456, 'Firms', 't', 'middle'))]
    # the sea and the port
    b += [D('M8 592q8-5 16 0t16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0', 'air')]
    crates = ''.join(R(x, y, 15, 9, 'p') + R(x, y, 15, 9, 'w') + R(x, y, 15, 9) for x, y in ((74, 558), (90, 558), (106, 558), (122, 558), (82, 549), (98, 549), (114, 549), (98, 540)))
    b += [P('world', SEA, (6, 512, 348, 100), W('M52 567h104l-12 22H66z'), crates, R(138, 546, 12, 21, 'p'), R(138, 546, 12, 21), D('M236 592v-24h112v24M250 568v-44h38M250 524l-8 10M286 524v18M280 542h12v8h-12zM250 536l20-12', ''), R(300, 556, 18, 12, 'p'), R(300, 556, 18, 12, 'w'), R(300, 556, 18, 12), R(320, 556, 18, 12, 'p'), R(320, 556, 18, 12), R(310, 544, 18, 12, 'p'), R(310, 544, 18, 12, 'w'), R(310, 544, 18, 12), T(180, 608, 'World trade', 't', 'middle'))]
    # the money that ties it together
    b += [cash('M98 404H124'), head(127, 404, 'r'), cash('M234 404H252'), head(256, 404, 'r'), T(114, 397, 'spend', 's', 'middle'),
          cash('M302 460V476H58V464'), head(58, 461, 'u'), T(226, 472, 'wages', 's', 'middle'),
          cash('M106 388V314'), head(106, 312, 'u'), T(101, 358, 'savings', 's', 'end'),
          cash('M130 312V330H268V386'), head(268, 389, 'd'), T(212, 341, 'loans', 's'),
          cash('M318 312V362'), head(318, 364, 'd'), T(314, 354, 'shares', 's', 'end'),
          cash('M172 362V172'), head(172, 171, 'u'), T(168, 252, 'taxes', 's', 'end'), cash('M190 171V360'), head(190, 363, 'd'), T(194, 268, 'spends', 's'),
          D('M60 170V212M56.500 209L60 214L63.500 209', 'warm dash'), T(66, 190, 'interest rate', 's'),
          cash('M172 460V530'), head(172, 533, 'd'), T(168, 524, 'imports', 's', 'end'), cash('M190 534V464'), head(190, 461, 'u'), T(195, 524, 'exports', 's')]
    return svg(360, 622, 'One economy on a page: the RBI, the government and the lookout above; banks and the share market; homes, markets and firms; and world trade below, joined by flows of money', *b)

def homes():
    b = [D('M0 262H360'), hatch(0, 263, 360, 7, 6), W('M14 88L138 24 262 88z'), R(24, 88, 228, 174, 'p'), D('M24 262V88h228v174M24 174h228M138 88v86M104 174v88M184 174v88')]
    b += [cell('skills', BLUE, 24, 88, 114, 86, 'Skills', D('M42 152v-20h50v20M38 132h58'), W('M54 131q8-6 13 0 5-6 13 0v-9q-8-5-13 0-5-5-13 0z'), person(110, 152), D('M36 114h26M38 114v-8M44 114v-6M50 114v-8M56 114v-7', 'thin'))]
    b += [cell('savings', TEAL, 138, 88, 114, 86, 'Savings', box(150, 104, 34, 48, 2), D('M167 104v48M163 126v6M171 126v6'), coins(208, 150, 4), coins(230, 150, 7), D('M208 126q0-6 5-10', 'thin'))]
    b += [cell('unpaid-work', ORANGE, 24, 174, 80, 88, 'Unpaid work', box(32, 214, 34, 26, 1), D('M36 214v-3h10v3M50 214v-8h12v8', ''), D('M54 202q-3-4 0-7M59 202q-3-4 0-7', 'thin'), person(82, 242), D('M76 226l-10-8'))]
    b += [cell('household-budget', GREEN, 104, 174, 80, 88, 'Budget', D('M112 226h64M118 226v16M170 226v16'), sheet(118, 204, 20, 22, 4), W('M146 226v-16q0-4 4-4h10q4 0 4 4v16z'), D('M146 204h18', 'fat'), T(155, 221, '₹', 's', 'middle'))]
    b += [cell('wages', PURPLE, 184, 174, 68, 88, 'Work', D('M218 242v-44h24v44M238 222h.1'), person(200, 244, 1.1), R(206, 232, 9, 7, 'p'), D('M206 232h9v7h-9zM209 232v-2h3v2'))]
    b += [P('choice', ROSE, (264, 150, 92, 112), D('M310 262V170', 'fat'), W('M310 176h30l8 7-8 7h-30z'), W('M310 196h-30l-8 7 8 7h30z'), T(326, 187, 'study', 's', 'middle'), T(293, 207, 'job', 's', 'middle'), person(334, 260), T(310, 164, 'Choice', 't', 'middle'))]
    return svg(360, 272, 'A home cut open: studying, savings, unpaid work in the kitchen, the budget on the table, going out to work, and a signpost where a choice must be made', *b)

def firms():
    b = [D('M0 252H360'), hatch(0, 253, 360, 7, 6), R(12, 64, 336, 188, 'p'), D('M12 252V64l42-34v34l42-34v34l42-34v34l42-34v34l42-34v34l42-34v34l42-34v34l42-34v222M12 158H348M124 64v188M236 64v188'), D('M12 64H348', 'thin')]
    b += [cell('revenue-profit', GREEN, 12, 64, 112, 94, 'Sales and profit', R(30, 84, 22, 52, 'p'), R(30, 84, 22, 52), R(30, 84, 22, 18, 'w'), R(30, 84, 22, 18), T(58, 97, 'profit', 's'), T(58, 124, 'costs', 's'), D('M24 136h76'))]
    b += [cell('new-ideas', PURPLE, 124, 64, 112, 94, 'New ideas, risk', D('M136 136h88M146 136v-14h20v14'), W('M184 118q-12-6-12-17a14 14 0 0 1 28 0q0 11-12 17z'), D('M181 122h10M182 126h8M186 82v-6M168 90l-5-4M204 90l5-4'), D('M150 122v-10h-3l5-10h4l5 10h-3v10', 'thin'))]
    b += [cell('scale', BROWN, 236, 64, 112, 94, 'Size', box(250, 112, 20, 22), box(290, 84, 48, 50), D('M255 134v-9h8v9M296 92h8v8h-8zM310 92h8v8h-8zM324 92h8v8h-8zM296 106h8v8h-8zM310 106h8v8h-8zM324 106h8v8h-8zM309 134v-12h10v12M244 134h98', 'thin'), T(263, 106, '₹10 each', 's', 'middle'), T(314, 80, '₹6 each', 's', 'middle'))]
    b += [cell('inputs-costs', ORANGE, 12, 158, 112, 94, 'Costs', W('M26 230v-22h24v22zM52 230v-22h24v22zM39 208v-20h24v20z'), D('M26 208l24 22M50 208l-24 22M52 208l24 22M76 208l-24 22M39 188l24 20M63 188l-24 20', 'thin'), W('M94 230q-12-2-10-16 4-12 10-12t10 12q2 14-10 16z'), D('M89 202l5 4 5-4'), T(94, 222, '₹', 's', 'middle'))]
    gear = ''.join(D(f'M{n(168+13*c)} {n(198+13*s)}L{n(168+18*c)} {n(198+18*s)}', 'fat') for c, s in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)))
    b += [cell('capital-machines', STEEL, 124, 158, 112, 94, 'Machines', gear, C(168, 198, 13, 'p'), C(168, 198, 13, 'w'), C(168, 198, 5), box(192, 186, 26, 36, 2), D('M196 194h18M196 200h12M134 230h92M140 230v-6h80v6'), D('M181 198h11', ''))]
    b += [cell('hiring', TEAL, 236, 158, 112, 94, 'Workers', person(258, 228, 1.3), person(284, 228, 1.3), person(310, 228, 1.3), D('M326 228v-30M322 206h16v-8h-16', ''), D('M252 208q6-7 12 0M278 208q6-7 12 0M304 208q6-7 12 0', 'fat'))]
    return svg(360, 262, 'A factory cut open: sales and profit, new ideas, size, costs, machines and workers', *b)

def market():
    b = [D('M0 262H360'), hatch(0, 263, 360, 7, 6)]
    b += [P('monopoly', BROWN, (6, 30, 96, 114), box(18, 54, 72, 70, 2), D('M18 70h72M46 124v-26h16v26M26 80h12v12H26zM70 80h12v12H70z'), T(54, 66, 'ONLY SHOP', 's', 'middle'), D('M12 124h84'), T(54, 139, 'One seller', 't', 'middle'))]
    b += [P('price', ORANGE, (112, 14, 136, 118), D('M124 34h112M136 34v14M224 34v14'), R(124, 48, 112, 62, 'p', 4), R(124, 48, 112, 62, 'w', 4), R(124, 48, 112, 62, '', 4), T(180, 66, 'Onions, 1 kg', 's', 'middle'), T(180, 96, '₹ 40', 'q', 'middle'), T(180, 127, 'The price', 't', 'middle'))]
    b += [P('side-effects', ROSE, (258, 30, 98, 114), W('M296 124v-30l14-10v10l14-10v10l14-10v40z'), R(280, 78, 9, 46, 'p'), R(280, 78, 9, 46), D('M284 72q-10-6 0-13t-4-15M288 70q12-6 6-14t10-14', 'warm'), D('M266 124h84'), D('M264 60q6-6 12 0M268 48q6-6 10-1', 'thin'), T(308, 139, 'Side effects', 't', 'middle'))]
    b += [P('supply', GREEN, (6, 156, 104, 106), stall(22, 240, 66), person(55, 226, .8), T(56, 256, 'Sellers', 't', 'middle'))]
    b += [P('demand', BLUE, (118, 156, 112, 106), ''.join(person(x, y, 1.2) for x, y in ((134, 228), (176, 226), (214, 228), (154, 238), (196, 238))), D('M160 234h9v7h-9zM162 234q2-5 5 0', ''), D('M202 234h9v7h-9zM204 234q2-5 5 0', ''), T(175, 256, 'Buyers', 't', 'middle'))]
    b += [P('competition', PURPLE, (238, 156, 118, 106), stall(244, 240, 46), stall(302, 240, 46), R(250, 168, 34, 15, 'p', 2), R(250, 168, 34, 15, '', 2), T(267, 180, '₹ 40', 's', 'middle'), R(308, 168, 34, 15, 'p', 2), R(308, 168, 34, 15, 'w', 2), R(308, 168, 34, 15, '', 2), T(325, 180, '₹ 38', 's', 'middle'), T(297, 256, 'Rivals', 't', 'middle'))]
    return svg(360, 272, 'A market street: sellers, buyers, rival stalls, the only shop of its kind, a price board and a smoking factory', *b)

def price():
    # supply y = 210-.75(x-60), demand y = 60+.75(x-60): cross at x=160, y=135
    b = [D('M50 20V236H262', 'fat'), D('M46 26l4-8 4 8M256 232l8 4-8 4'), T(56, 24, 'Price'), T(262, 252, 'Quantity', 't', 'end')]
    b += [P('shift-demand', BLUE, (186, 176, 84, 50), D('M150 94.500L236 159', 'cold dash'), D('M64 63L228 186', 'cold fat'), D('M184 146l14-9M193 135l6 1-3 6', 'cold'), T(196, 204, 'Buyers want', 's'), T(196, 217, 'more or less', 's'))]
    b += [P('shift-supply', GREEN, (186, 34, 84, 50), D('M150 175.500L236 111', 'grow dash'), D('M64 207L228 84', 'grow fat'), D('M184 124l14 9M193 135l6-2-3-6', 'grow'), T(196, 48, 'Sellers offer', 's'), T(196, 61, 'more or less', 's'))]
    b += [P('price-ceiling', ROSE, (54, 156, 122, 78), D('M54 176H250', 'warm fat'), D('M105 170v12M215 170v12', 'warm'), T(62, 230, 'Held too low', 's'), D('M122 219V180', 'lead'))]
    b += [P('equilibrium', ORANGE, (58, 106, 124, 46), D('M50 135H160M160 135V236', 'dash'), C(160, 135, 7, 'p'), C(160, 135, 7, 'w'), C(160, 135, 7), C(160, 135, 2, 'dot'), T(124, 128, 'They agree', 't', 'end'))]
    b += [P('price-signal', TEAL, (274, 20, 82, 98), C(292, 78, 3.5, 'dot'), D('M300 70a11 11 0 0 1 0 16M307 63a21 21 0 0 1 0 30M314 56a31 31 0 0 1 0 44'), person(338, 90, 1), T(315, 36, 'A price is', 't', 'middle'), T(315, 49, 'a message', 't', 'middle'))]
    b += [P('elasticity', PURPLE, (274, 130, 82, 112), D('M286 150v44h26M322 150v44h26'), D('M292 154l8 36', 'fat'), D('M326 166l20 14', 'fat'), T(299, 208, 'salt', 's', 'middle'), T(335, 208, 'films', 's', 'middle'), T(315, 226, 'How strongly', 't', 'middle'), T(315, 239, 'they react', 't', 'middle'))]
    return svg(360, 258, 'A demand line falling and a supply line rising: they cross at the price where buyers and sellers agree, with shifts of each line, a price held too low, and two goods with steep and flat demand', *b)

def shares():
    b = [box(6, 6, 348, 96, 4), D('M0 290H360')]
    b += [P('stock-index', PURPLE, (10, 10, 236, 88), D('M20 74l18-10 16 6 20-18 16 8 18-14 16 10 20-22 18 8 18-14 16 6 16-10', 'fat'), D('M20 80h212', 'thin'), T(20, 28, 'The index'), T(236, 94, 'many shares, one number', 's', 'end'))]
    b += [P('market-regulator', BROWN, (252, 10, 98, 88), W('M301 26l20 7v13q0 17-20 25-20-8-20-25V33z'), D('M292 48l7 7 12-14', 'fat'), T(301, 90, 'SEBI', 't', 'middle'))]
    b += [cell('ipo', GREEN, 6, 108, 112, 88, 'New shares', W('M16 176v-34l12-8v8l12-8v42z'), D('M44 158h16M56 153l6 5-6 5', ''), sheet(68, 136, 18, 24, 3), sheet(76, 142, 18, 24, 3), sheet(84, 148, 18, 24, 3))]
    b += [cell('trading', BLUE, 124, 108, 112, 88, 'Trading', person(146, 174, 1.3), person(214, 174, 1.3), sheet(168, 128, 14, 18, 3), disc(196, 160, 8), D('M186 137h20M202 133l5 4-5 4M184 160h-24M164 156l-5 4 5 4', ''))]
    b += [cell('one-share', ORANGE, 242, 108, 112, 88, 'One share', R(262, 122, 72, 48, 'p', 3), R(262, 122, 72, 48, 'w', 3), R(262, 122, 72, 48, '', 3), R(267, 127, 62, 38, 'thin', 2), T(298, 143, 'CERTIFICATE', 'b', 'middle'), T(298, 157, '1 share', 's', 'middle'))]
    b += [cell('funds', TEAL, 6, 202, 112, 88, 'Funds', W('M34 244h56l-8 24H42z'), D('M34 244q28-34 56 0'), ''.join(sheet(x, y, 12, 15, 2) for x, y in ((40, 229), (54, 225), (68, 229))), D('M40 252h44M42 260h40', 'thin'))]
    b += [cell('bonds', STEEL, 124, 202, 112, 88, 'Bonds', sheet(146, 216, 34, 46, 5), D('M186 230h22M203 225l6 5-6 5'), ''.join(C(196 + i * 9, 250, 4, 'p') + C(196 + i * 9, 250, 4, 'w') + C(196 + i * 9, 250, 4) for i in range(4)))]
    b += [cell('booms-crashes', ROSE, 242, 202, 112, 88, 'Booms, crashes', D('M254 262q22-2 32-18t14-26q4-6 7 4l6 24 6 6 8-4 9 14', 'fat'), D('M254 268h90', 'thin'))]
    return svg(360, 296, 'Inside the share market: the index board, SEBI, new shares, trading, one share certificate, funds, bonds and a boom that crashes', *b)

def one_share():
    import math
    cx, cy, r = 178, 128, 56
    pt = lambda k, q=r, ox=0, oy=0: (cx + ox + q * math.cos(math.radians(-90 + 36 * k)), cy + oy + q * math.sin(math.radians(-90 + 36 * k)))
    rest = [pt(1), pt(0)]
    b = [P('market-value', PURPLE, (120, 70, 96, 116), W(f'M{cx} {cy}L{n(rest[0][0])} {n(rest[0][1])}A{r} {r} 0 1 1 {n(rest[1][0])} {n(rest[1][1])}z'), D(''.join(f'M{cx} {cy}L{n(pt(k)[0])} {n(pt(k)[1])}' for k in range(2, 10)), 'thin'), T(cx - 14, 204, 'The whole company', 't', 'middle'))]
    ox, oy = 12, -24
    a, c = pt(0, r, ox, oy), pt(1, r, ox, oy)
    b += [P('ownership-slice', ORANGE, (180, 34, 62, 70), W(f'M{cx+ox} {cy+oy}L{n(a[0])} {n(a[1])}A{r} {r} 0 0 1 {n(c[0])} {n(c[1])}z', 'fat'), T(216, 38, '1 of 10'))]
    b += [P('dividend', GREEN, (262, 18, 92, 78), D('M232 66q18-14 34-10', 'cash flow'), head(270, 57, 'r'), disc(290, 60, 10), disc(310, 54, 10), disc(328, 64, 10), T(308, 90, 'Dividend', 't', 'middle'))]
    b += [P('share-price', BLUE, (262, 108, 92, 78), W('M282 132h42l12 13-12 13h-42z'), C(326, 145, 2.4), T(302, 149, '₹ ?', 't', 'middle'), D('M328 145q12-4 14-22', 'thin'), T(308, 178, 'Its price', 't', 'middle'))]
    b += [P('voting', TEAL, (6, 18, 92, 78), box(34, 46, 40, 28, 2), D('M46 46h16', 'fat'), W('M48 44l4-18h14l-4 18z'), D('M52 34l4 4 7-8'), T(52, 90, 'One vote', 't', 'middle'))]
    b += [P('limited-liability', BROWN, (6, 108, 92, 78), W('M52 116l20 7v12q0 15-20 22-20-7-20-22v-12z'), T(52, 142, '₹', 't', 'middle'), T(52, 178, 'Limited loss', 't', 'middle'))]
    b += [P('share-risk', ROSE, (100, 212, 160, 62), D('M118 250h124M180 250l-8 14h16z'), D('M122 236l116 0', 'thin'), D('M124 246q18-24 34-10t28-4 26 6 28-16', 'fat'), T(180, 278, 'It can go to zero', 't', 'middle'))]
    return svg(360, 284, 'A company drawn as a round cake cut into ten: one slice is one share, with its dividend, price, vote, limited loss and risk', *b)

def bank():
    b = [D('M0 268H360'), hatch(0, 269, 360, 7, 6), W('M60 34L208 6 356 34z'), R(66, 34, 284, 234, 'p'), D('M66 268V34h284v234M66 112h284M66 190h284M208 34v78M160 112v78M256 112v78M208 190v78')]
    b += [cell('deposits', GREEN, 66, 34, 142, 78, 'Deposits', D('M112 92V70h64v22'), person(92, 92, 1.1), disc(112, 60, 8), D('M124 60h16M136 55l6 5-6 5'), person(158, 70, .9))]
    b += [cell('loans', ORANGE, 208, 34, 142, 78, 'Loans', D('M222 92V70h56v22'), person(240, 70, .9), person(322, 92, 1.1), disc(290, 58, 8), D('M300 58h14M310 53l6 5-6 5'))]
    b += [cell('interest-margin', PURPLE, 66, 112, 94, 78, 'The margin', D('M113 168V128M89 134l48-10', 'fat'), W('M81 148h16q-1 9-8 9t-8-9z'), W('M129 138h16q-1 9-8 9t-8-9z'), D('M89 134l-8 14M89 134l8 14M137 124l-8 14M137 124l8 14', 'thin'), T(89, 169, '4 %', 's', 'middle'), T(138, 160, '9 %', 's', 'middle'))]
    b += [cell('money-creation', TEAL, 160, 112, 96, 78, 'New money', box(171, 122, 74, 38, 3), T(208, 138, 'Loan ₹1 lakh', 's', 'middle'), T(208, 152, '+ ₹1,00,000', 's', 'middle'), D('M208 160v8M194 168h28'))]
    b += [cell('bad-loans', ROSE, 256, 112, 94, 78, 'Bad loans', sheet(286, 122, 34, 42, 5), D('M283 132l12 6-8 8 16 4-7 9 12 4', 'warm fat'))]
    b += [cell('cash-reserve', BROWN, 66, 190, 142, 78, 'Cash kept ready', box(108, 200, 56, 46, 4), C(136, 223, 14, 'p'), C(136, 223, 14), D('M136 209v28M122 223h28M126 213l20 20M146 213l-20 20', 'thin'), coins(184, 244, 3))]
    b += [cell('deposit-insurance', BLUE, 208, 190, 142, 78, 'Deposit insurance', D('M279 200v36q0 8-7 8t-7-7', ''), W('M247 224q2-24 32-24t32 24q-5-5-10 0-6-5-11 0-6-5-11 0-6-5-11 0-6-5-11 0-5-5-10 0z'), coins(296, 244, 3))]
    b += [P('bank-run', STEEL, (2, 176, 60, 92), person(12, 262, 1.1), person(25, 262, 1.1), person(38, 262, 1.1), person(51, 262, 1.1), D('M6 236l5-9M24 236l5-9M42 236l5-9'), T(31, 200, 'Everyone', 's', 'middle'), T(31, 212, 'at once', 's', 'middle'))]
    return svg(360, 278, 'A bank cut open: deposits, loans, the margin between them, new money made by lending, bad loans, cash kept ready, deposit insurance, and a queue outside', *b)

def central_bank():
    import math
    b = [W('M20 50L180 8 340 50z'), C(180, 34, 9, 'p'), C(180, 34, 9), T(180, 38, '₹', 't', 'middle'), D('M0 262H360'), R(26, 50, 308, 206, 'p'), D('M26 256V50h308v206M26 153h308M129 50v206M231 50v206M18 256h324v6'), ]
    ticks = ''.join(D(f'M{n(77+28*math.cos(math.radians(a)))} {n(112+28*math.sin(math.radians(a)))}L{n(77+33*math.cos(math.radians(a)))} {n(112+33*math.sin(math.radians(a)))}') for a in range(-180, 1, 30))
    b += [cell('repo-rate', ORANGE, 26, 50, 103, 103, 'The repo rate', W('M43 112a34 34 0 0 1 68 0z'), ticks, D('M77 112L94 88', 'fat'), C(77, 112, 3, 'dot'), T(77, 128, 'dearer or cheaper', 's', 'middle'))]
    b += [cell('inflation-target', ROSE, 129, 50, 102, 103, 'The target', R(142, 78, 62, 36, 'w'), D('M142 78h62M142 114h62', 'dash'), D('M142 96h62'), D('M142 104q12-22 22-8t18-2 22-8', 'fat'), T(208, 82, '6 %', 's'), T(208, 100, '4', 's'), T(208, 118, '2', 's'))]
    b += [cell('banknotes', GREEN, 231, 50, 103, 103, 'Notes and coins', *(R(250 + i * 6, 76 + i * 8, 52, 28, 'p', 2) + R(250 + i * 6, 76 + i * 8, 52, 28, 'w', 2) + R(250 + i * 6, 76 + i * 8, 52, 28, '', 2) for i in range(3)), C(288, 106, 7, 'p'), T(288, 110, '₹', 's', 'middle'))]
    bars = ''.join(W(f'M{x} {y}h22l5 9h-32z') for x, y in ((48, 226), (80, 226), (64, 216)))
    b += [cell('forex-reserves', BROWN, 26, 153, 103, 103, 'Reserves', bars, disc(56, 192, 9, '$'), disc(76, 188, 9, '€'), disc(96, 192, 9, '¥'))]
    b += [cell('last-resort', BLUE, 129, 153, 102, 103, 'Lender of last', C(180, 194, 26, 'p'), C(180, 194, 26, 'w'), C(180, 194, 26), C(180, 194, 13, 'p'), C(180, 194, 13), D('M180 168v13M180 207v13M154 194h13M193 194h13', 'fat'), sub='resort')]
    b += [cell('bank-supervision', TEAL, 231, 153, 103, 103, 'Watching banks', pillars(256, 226, 36, 20, 4), pediment(256, 201, 36, 10), C(290, 200, 20, ''), D('M304 214l14 14', 'fat'))]
    return svg(360, 268, 'Inside the central bank: the repo rate dial, the inflation target, notes and coins, reserves of gold and foreign money, a lifebelt for banks and a magnifying glass over a bank', *b)

def government():
    # one rupee in, one rupee out (Union Budget 2026-27, paise): each paisa is 2.4 units tall
    k, top = 2.4, 44
    b = [T(100, 20, 'A rupee comes in', 't', 'middle'), T(262, 20, 'A rupee goes out', 't', 'middle'), T(100, 34, '100 paise', 's', 'middle'), T(262, 34, '100 paise', 's', 'middle')]
    def seg(pid, col, x, y0, v, label, sub, left):
        y, h = top + y0 * k, v * k
        tx, an = (x - 8, 'end') if left else (x + 58, 'start')
        hit = (2, y, x + 48, h) if left else (x - 2, y, 360 - x, h)
        body = R(x, y, 50, h, 'p') + R(x, y, 50, h, 'w') + R(x, y, 50, h) + T(x + 25, y + h / 2 + 4, str(v), 't', 'middle')
        body += T(tx, y + h / 2 + (-1 if sub else 4), label, 't', an) + (T(tx, y + h / 2 + 11, sub, 's', an) if sub else '')
        return P(pid, col, hit, body) if pid else f'<g style="--c:{col}">{body}</g>'
    y = 0
    for pid, col, v, a, c in (('direct-tax', BLUE, 39, 'Direct taxes', 'income, profits'), ('indirect-tax', TEAL, 25, 'Indirect taxes', 'GST, fuel, imports'), (None, STEEL, 12, 'Other', ''), ('fiscal-deficit', ROSE, 24, 'Borrowed', 'the deficit')):
        b += [seg(pid, col, 106, y, v, a, c, True)]; y += v
    y = 0
    for pid, col, v, a, c in (('public-debt', ROSE, 20, 'Interest', 'on old debt'), ('states-share', PURPLE, 29, 'To the states', 'their share'), ('welfare', GREEN, 31, 'Schemes', 'and subsidies'), ('public-goods', ORANGE, 11, 'Defence', ''), (None, STEEL, 9, 'Rest', '')):
        b += [seg(pid, col, 212, y, v, a, c, False)]; y += v
    b += [cash('M160 164H204'), head(207, 164, 'r'), T(180, 302, 'Union Budget 2026–27, paise in each rupee, rounded', 's', 'middle')]
    return svg(360, 310, 'Two bars of 100 paise: where the Union government gets each rupee and where it goes, from the Budget of 2026–27', *b)

def whole_economy():
    b = [R(6, 6, 348, 196, 'p', 6), R(6, 6, 348, 196, '', 6), D('M122 6v196M238 6v196M6 104h348M150 202l-12 40M210 202l12 40M120 242h120'), person(180, 244, 1.5)]
    b += [cell('gdp', GREEN, 6, 6, 116, 98, 'Output: GDP', ''.join(R(20 + i * 17, 78 - h, 12, h, 'p') + R(20 + i * 17, 78 - h, 12, h, 'w') + R(20 + i * 17, 78 - h, 12, h) for i, h in enumerate((18, 24, 29, 36, 45))), D('M14 78h98'))]
    b += [cell('growth', TEAL, 122, 6, 116, 98, 'Growth', D('M134 78h92M134 78V22'), D('M134 74q56-4 84-48', 'fat'), D('M134 62h40v16M134 34h77v44', 'dash'), T(140, 58, '2×', 's'), T(140, 31, '4×', 's'))]
    b += [cell('inflation', ORANGE, 238, 6, 116, 98, 'Prices', W('M262 50h54l-7 28h-40z'), D('M262 50q27-32 54 0M268 59h42M270 68h38', ''), D('M330 74V26M325 32l5-7 5 7', 'warm fat'))]
    b += [cell('unemployment', BLUE, 6, 104, 116, 98, 'Jobs', *(person(20 + i * 15, 176, 1.1) for i in range(4)), D('M82 176v-42h30v42'), T(97, 149, 'jobs', 's', 'middle'))]
    b += [cell('business-cycle', PURPLE, 122, 104, 116, 98, 'Ups and downs', D('M130 168L230 134', 'dash'), D('M130 164q13-28 26-14t24 8 22-26 26 0', 'fat'))]
    b += [cell('inequality', ROSE, 238, 104, 116, 98, 'Who gets what', *(R(250 + i * 19, 176 - h, 15, h, 'p') + R(250 + i * 19, 176 - h, 15, h, 'w') + R(250 + i * 19, 176 - h, 15, h) for i, h in enumerate((5, 9, 13, 20, 48))))]
    return svg(360, 252, 'A person watching six screens: output, growth, prices, jobs, the ups and downs of the economy, and who gets what', *b)

def inflation():
    b = []
    b += [cell('price-basket', ORANGE, 6, 6, 116, 112, 'The basket', W('M24 62h80l-10 34H34z'), D('M24 62q40-46 80 0M30 74h68M33 86h62', ''), C(48, 56, 6, 'p'), C(48, 56, 6), C(62, 54, 7, 'p'), C(62, 54, 7, 'w'), C(62, 54, 7), R(74, 44, 10, 18, 'p'), R(74, 44, 10, 18), D('M77 44v-5h4v5'))]
    b += [cell('demand-pull', BLUE, 128, 6, 110, 112, 'Too much money', *(disc(x, y, 8) for x, y in ((146, 40), (164, 32), (182, 38), (154, 58), (174, 56))), D('M194 48h14M203 43l6 5-6 5'), sheet(214, 38, 14, 18, 2), T(183, 92, 'chasing few goods', 's', 'middle'))]
    b += [cell('cost-push', STEEL, 244, 6, 110, 112, 'Dearer to make', W('M258 88V54q0-4 4-4h20q4 0 4 4v34z'), D('M262 58h16v10h-16zM286 62h7v18q0 5 4 5t4-5V60l-6-8', ''), D('M328 86V40M322 48l6-9 6 9', 'warm fat'), T(270, 46, 'fuel', 's', 'middle'))]
    b += [P('real-value', GREEN, (6, 124, 232, 112), *(R(x, 142 + (50 - h) / 2, w, h, 'p', 2) + R(x, 142 + (50 - h) / 2, w, h, 'w', 2) + R(x, 142 + (50 - h) / 2, w, h, '', 2) + T(x + w / 2, 171, '₹100', 's', 'middle') + T(x + w / 2, 210, t, 's', 'middle') for x, w, h, t in ((10, 84, 48, 'today'), (103, 66, 37.6, '10 years'), (179, 52, 29.5, '20 years'))), T(122, 229, 'What ₹100 buys, at 5 %', 't', 'middle'))]
    b += [P('expectations', PURPLE, (244, 124, 110, 112), person(264, 200, 1.5), W('M282 134h58q6 0 6 6v26q0 6-6 6h-44l-10 9v-9h-4q-6 0-6-6v-26q0-6 6-6z'), T(311, 150, 'prices will', 's', 'middle'), T(311, 163, 'rise, so…', 's', 'middle'), T(299, 229, 'Expecting it', 't', 'middle'))]
    return svg(360, 242, 'Inflation: the shopping basket that measures it, too much money chasing few goods, dearer fuel, a shrinking hundred-rupee note, and a person expecting prices to rise', *b)

def world():
    wave = lambda y: D(f'M4 {y}' + 'q8-5 16 0' + 't16 0' * 21, 'air')
    ship = lambda x, y: W(f'M{x} {y}h82l-10 16H{x+10}z') + ''.join(R(x + 10 + i * 13, y - 8, 12, 8, 'p') + R(x + 10 + i * 13, y - 8, 12, 8, 'w' if i % 2 else '') + R(x + 10 + i * 13, y - 8, 12, 8) for i in range(4)) + R(x + 65, y - 16, 9, 16, 'p') + R(x + 65, y - 16, 9, 16)
    b = [wave(112), wave(222)]
    b += [P('exports', GREEN, (4, 44, 116, 82), ship(14, 90), D('M104 82h14M112 77l6 5-6 5', ''), T(60, 62, 'Exports', 't', 'middle'))]
    b += [P('imports', ORANGE, (126, 44, 116, 82), ship(148, 90), D('M146 82h-14M138 77l-6 5 6 5', ''), T(186, 62, 'Imports', 't', 'middle'))]
    b += [P('tariffs', ROSE, (248, 44, 108, 82), D('M264 112V84', 'fat'), R(258, 84, 12, 28, 'p'), R(258, 84, 12, 28, 'w'), R(258, 84, 12, 28), D('M264 88l78-14', 'fat'), D('M286 84l6-6M306 80l6-6M326 77l6-6', 'warm'), T(302, 62, 'Tariffs', 't', 'middle'))]
    b += [P('exchange-rate', BLUE, (4, 2, 236, 38), box(8, 6, 228, 30, 4), T(20, 26, '1 US dollar = ₹ ?'), D('M150 26l12-6 10 3 14-9 12 5 14-8 14 4', 'fat'))]
    b += [P('balance-of-payments', PURPLE, (246, 2, 110, 38), D('M284 32V14M268 18l32-6', 'fat'), W('M262 24h12q-1 6-6 6t-6-6z'), W('M294 18h12q-1 6-6 6t-6-6z'), T(314, 18, 'In and', 's'), T(314, 30, 'out', 's'))]
    b += [P('oil-imports', STEEL, (4, 142, 116, 94), W('M14 198h86l-10 18H24z'), D('M22 198v-6h56v6M34 192v-6M50 192v-6M66 192v-6', ''), R(82, 180, 10, 18, 'p'), R(82, 180, 10, 18), D('M57 164q-9 10 0 15t0-15z', 'fat'), T(60, 156, 'Oil', 't', 'middle'))]
    b += [P('foreign-investment', TEAL, (126, 142, 116, 94), W('M146 216v-30l14-10v10l14-10v40z'), D('M190 216v-52M176 170h42M190 164l-12 6M190 164l26 6M212 170v14M207 184h10v7h-10z', ''), D('M136 216h96'), T(184, 156, 'Foreign money', 't', 'middle'))]
    b += [P('why-trade', BROWN, (248, 142, 108, 94), W('M252 216q14-22 38-8l6 8z'), W('M308 216q12-24 44-6v6z'), tree(272, 206, .8), D('M326 206v-16h14v16M333 190v-6', ''), D('M282 184q20-14 40 0M317 178l6 6-8 2', ''), D('M318 196q-18 10-34 2M289 202l-6-4 6-4', ''), T(302, 156, 'Why trade?', 't', 'middle'))]
    return svg(360, 240, 'A port: the exchange-rate board, the balance of money in and out, ships of exports and imports, a customs barrier, an oil tanker, a foreign-built factory and two islands trading', *b)

ALL = {'economy': economy, 'homes': homes, 'firms': firms, 'market': market, 'price': price, 'shares': shares, 'one-share': one_share, 'bank': bank, 'central-bank': central_bank, 'government': government, 'whole-economy': whole_economy, 'inflation': inflation, 'world': world}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in (sys.argv[1:] or ALL):
        s = ALL[k](); open(os.path.join(OUT, k + '.svg'), 'w').write(s); print(k, len(s))
