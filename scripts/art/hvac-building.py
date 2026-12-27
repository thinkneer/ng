#!/usr/bin/env python3
"""Drawings of the HVAC building (#/hvac/building): the tower cut open, its places, the AHU, the coil's fins, the chiller's compressor and its water end.
Every part that can be tapped is a <g data-part="<id>"> with an invisible .hit area; the app styles its state
(pencil, inked, next). Classes: w = colour wash, p = paper (covers what is behind), t / s = label / small label,
cold / warm / air = water and air lines, flow = moving dashes. Run: python3 scripts/art/hvac-building.py [id …]
writes content/class-hvac/building/<id>.svg. Our own drawings, not to scale."""
import math, os, sys
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'content', 'class-hvac', 'building')
BLUE, TEAL, GREEN, PURPLE, ORANGE, BROWN, STEEL = '#2F7FC4', '#0E8A7E', '#3C8D4A', '#7B56B5', '#C2571A', '#9A6A34', '#5F7D95'

OIL, OILLINE = 'fill="#B98A2E" fill-opacity=".45" stroke="#B98A2E"', 'stroke="#B98A2E" stroke-dasharray="3 3"'

def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def at(c, extra=''): return (f' class="{c}"' if c else '') + (f' {extra}' if extra else '')
def R(x, y, w, h, c='', r=0, e=''): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{n(r)}"' if r else '') + at(c, e) + '/>'
def D(d, c='', e=''): return f'<path d="{d}"' + at(c, e) + '/>'
def C(x, y, r, c='', e=''): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"' + at(c, e) + '/>'
def E(x, y, a, b, c='', e=''): return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(a)}" ry="{n(b)}"' + at(c, e) + '/>'
def T(x, y, s, c='t', a=''): return f'<text x="{n(x)}" y="{n(y)}" class="{c}"' + (f' text-anchor="{a}"' if a else '') + f'>{s}</text>'
def box(x, y, w, h, r=0, c=''): return R(x, y, w, h, 'p', r) + R(x, y, w, h, ('w ' + c).strip(), r)
def P(pid, colour, hit, *body): return f'<g data-part="{pid}" style="--c:{colour}">' + R(*hit, 'hit', 6) + ''.join(body) + '</g>'
def arrow(x0, y0, x1, y1, c='air', h=4):
    a = math.atan2(y1 - y0, x1 - x0); p = [(x1 - h * math.cos(a + s), y1 - h * math.sin(a + s)) for s in (.5, -.5)]
    return D(f'M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}M{n(p[0][0])} {n(p[0][1])}L{n(x1)} {n(y1)}L{n(p[1][0])} {n(p[1][1])}', c)
def fan(x, y, r, c=''):
    b = ''.join(f'M{n(x)} {n(y)}q{n(r*.62*math.cos(t)-r*.3*math.sin(t))} {n(r*.62*math.sin(t)+r*.3*math.cos(t))} {n(r*.86*math.cos(t))} {n(r*.86*math.sin(t))}' for t in [k * math.pi / 3 for k in range(6)])
    return C(x, y, r, ('p ' + c).strip()) + C(x, y, r, 'w') + D(b, 'thin') + C(x, y, r * .16, 'dot')
def vfan(x, y, a): return E(x, y, a, a * .2, 'p') + E(x, y, a, a * .2, 'w') + D(f'M{n(x-a*.8)} {n(y)}H{n(x+a*.8)}', 'thin')
def slab(x, y, w, h=5): return R(x, y, w, h, 'slab')
def hatch(x, y, w, h, g=5):
    d = ''
    k = -h
    while k < w:
        x0, y0, x1, y1 = x + k, y + h, x + k + h, y
        if x0 < x: y0 -= x - x0; x0 = x
        if x1 > x + w: y1 += x1 - (x + w); x1 = x + w
        d += f'M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}'; k += g
    return D(d, 'thin')
def person(x, y, s=1): return C(x, y - 15 * s, 3.4 * s, 'p') + D(f'M{n(x-5*s)} {n(y)}v{n(-6*s)}q0 {n(-5*s)} {n(5*s)} {n(-5*s)}t{n(5*s)} {n(5*s)}v{n(6*s)}', 'p')
def svg(w, h, label, *body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">'
            + ''.join(body) + '</svg>\n')

def ahu_mini(x, y, w, h):
    s = box(x, y, w, h)
    q = lambda f: x + w * f
    s += D(''.join(f'M{n(x+3)} {n(y+5+k*6)}l6 3' for k in range(int((h - 6) / 6))), 'thin')
    s += D('M' + ' '.join(f'{n(q(.16)+(4 if k%2 else 0))} {n(y+3+k*(h-6)/8)}' + ('L' if k < 8 else '') for k in range(9)))
    s += R(q(.28), y + 2, 6, h - 4, '') + D(f'M{n(q(.28)+3)} {n(y+2)}v{n(h-4)}', 'thin')
    s += hatch(q(.42), y + 2, 20, h - 6, 4) + R(q(.42), y + 2, 20, h - 6) + D(f'M{n(q(.4))} {n(y+h-2)}h30', 'cold')
    s += fan(q(.72), y + h / 2, h * .34)
    s += D(f'M{n(q(.86))} {n(y+6)}h{n(w*.09)}M{n(q(.86))} {n(y+h/2)}h{n(w*.09)}M{n(q(.86))} {n(y+h-6)}h{n(w*.09)}')
    return s

def building():
    L, X, W = 8, 118, 220
    def label(y, a, b): return T(L, y, a) + T(L, y + 13, b, 's') + D(f'M{n(L)} {n(y+20)}H112', 'lead')
    b = [C(46, 28, 12, 'sun'), D('M46 11v-6M46 45v6M29 28h-6M63 28h6M34 16l-4-4M58 16l4-4M34 40l-4 4M58 40l4 4', 'sunray')]
    b += [D('M0 466H112M344 466H360', ''), D('M4 474h.1M30 473h.1M62 475h.1M94 474h.1M20 528h.1M54 526h.1M84 529h.1M12 602h.1M58 600h.1M94 602h.1M352 486h.1M350 524h.1M354 560h.1M352 596h.1', 'sand')]
    b += [D('M98 466q-3-20 2-34M100 432q-10-6-15 2M100 432q-9-1-11 8M100 432q8-8 14 0M100 432q9-1 10 8M100 432q-1-10 -8-12', 'far')]
    # chillers on the roof
    ch = ''
    for k in range(2):
        x = 130 + k * 92
        ch += box(x, 80, 84, 28, 2) + ''.join(vfan(x + 14 + j * 28, 79, 11) for j in range(3))
        ch += D('M' + 'L'.join(f'{n(x+4+j*12.7)} {84 if j%2==0 else 98}' for j in range(7))) + R(x + 22, 100, 46, 6, '', 3)
        ch += ''.join(D(f'M{n(x+14+j*28)} 72q-4-5 0-9t0-9', 'warm thin') for j in range(3))
    b += [P('roof', BLUE, (0, 56, 350, 58), label(80, 'Chillers', 'air-cooled, roof'), ch)]
    b += [slab(112, 112, 232, 6)]
    # AHU room
    b += [P('ahu', TEAL, (0, 119, 350, 70), label(146, 'AHU room', 'air handling'), ahu_mini(126, 138, 168, 40), D('M126 184h168', 'thin'),
            D('M294 146h12v50M294 170h4v26', ''), arrow(112, 158, 124, 158))]
    b += [slab(112, 187, 232)]
    # a floor served by ducts, and a floor of rooms with a fan coil each
    r = D('M118 212H338', 'thin') + box(126, 197, 178, 9)
    for x in (150, 210, 270):
        r += D(f'M{x-4} 206l-3 6h14l-3-6') + D(f'M{x-6} 216q-3 8-9 11M{x} 216v13M{x+6} 216q3 8 9 11', 'air')
    r += R(122, 219, 9, 30, 'glass') + D('M160 256h30v-10h-26M176 246v-9h12v9M240 256v-12h44v12M240 244v-8M226 250h9') + person(152, 257) + person(262, 244, .8)
    b += [P('air-side', GREEN, (0, 193, 350, 67), label(224, 'Ducts, rooms', 'air and comfort'), r)]
    r = D('M118 290H338', 'thin') + D('M222 290V335') + R(122, 297, 9, 28, 'glass')
    for x in (138, 240):
        r += box(x, 270, 56, 16, 2) + fan(x + 13, 278, 6) + hatch(x + 27, 272, 11, 12, 3) + R(x + 27, 272, 11, 12) + D(f'M{x+56} 274h12v16M{x+56} 282h5v8') + D(f'M{x+60} 294q-3 7-9 10M{x+65} 294v12M{x+70} 294q3 7 8 10', 'air') + D(f'M{x-6} 304v-9M{x-9} 298l3-3 3 3', 'air')
    r += D('M142 334v-12h52v12M142 322v-7M142 326h52', '') + C(150, 318, 3, 'p') + R(214, 306, 5, 7, 'w') + R(214, 306, 5, 7) + D('M262 334v-14h34v14M268 320v-8h16v8') + person(248, 335)
    b += [P('fcu', BLUE, (0, 267, 350, 68), label(296, 'Fan coils', 'one in each room'), r)]
    b += [slab(112, 261, 232), slab(112, 335, 232)]
    # BMS room
    s = box(150, 350, 74, 30, 2) + D('M158 372l10-10 10 5 12-11 12 8 14-6', 'cold') + D('M187 380v6M172 386h30M140 390H250') + person(262, 393) + D('M254 393h16')
    s += R(286, 348, 24, 42, 'p') + R(286, 348, 24, 42, 'w') + D('M290 356h16M290 364h16M290 372h16', 'thin') + C(292, 381, 1.4, 'dot') + C(298, 381, 1.4, 'dot') + D('M224 358h62', 'dash')
    b += [P('bms', PURPLE, (0, 341, 350, 55), label(364, 'BMS room', 'controls'), s), slab(112, 396, 232)]
    # site office
    s = D('M128 460v-20h70v20M124 440h78') + D('M136 440l8-10h40l-6 10z', 'p') + D('M136 440l8-10h40l-6 10z', 'w') + D('M150 437h22M153 433h20', 'thin')
    s += D('M212 440q0-10 10-10t10 10z', 'p') + D('M212 440q0-10 10-10t10 10zM208 440h28M222 430v-3') + D('M206 460v-20h32v20')
    s += R(250, 410, 40, 30, 'p') + R(250, 410, 40, 30, 'w') + D('M262 440V424h6v-6h6v22M250 440h40', 'thin') + person(266, 461) + D('M300 461V422h16v39', '') + C(312, 442, .8, 'dot')
    b += [P('site-office', ORANGE, (0, 402, 350, 62), label(424, 'Site office', 'Gulf jobs'), s), slab(112, 462, 232, 6)]
    # plant room
    s = ''
    for x in (132, 172, 212):
        s += D(f'M{x-6} 528h30') + C(x + 2, 517, 8, 'p') + C(x + 2, 517, 8, 'w') + C(x + 2, 517, 2.4) + R(x + 10, 511, 14, 11, 'p') + D(f'M{x+13} 511v11M{x+17} 511v11', 'thin') + D(f'M{x+2} 509V492', 'cold')
    s += D('M122 492H262', 'cold') + D('M122 482H262', 'warm') + box(262, 478, 22, 50, 2) + D('M267 480v46M272 480v46M277 480v46', 'thin') + box(292, 474, 22, 54, 8) + D('M292 500h22', 'dash')
    b += [P('plant-room', STEEL, (0, 470, 350, 65), label(494, 'Plant room', 'pumps, the cycle'), s), slab(112, 535, 232)]
    # archive
    s = D('M126 590v-44h188v44M126 568h188M172 546v44M220 546v44M268 546v44')
    s += D('M138 566v-14h8v14M136 552h12M140 552v4M144 552v4') + D('M182 566v-9l6-3 14 2v9l-6 3zM188 554v0M182 557l14 2 6-3M196 559v9', '') + C(238, 557, 7) + D('M238 550v14M231 557h14M250 566v-8h10v8', 'thin') + D('M280 566v-14h22v14M284 556h14M284 560h14', '')
    s += ''.join(D(f'M{x} 588v-{h}h5v{h}') for x, h in ((132, 14), (137, 16), (142, 12), (150, 15), (155, 13), (178, 15), (183, 12), (188, 16), (200, 14), (274, 13), (279, 16), (292, 14), (297, 12))) + D('M232 588v-10q0-6 6-6t6 6v10z')
    b += [P('archive', BROWN, (0, 541, 350, 55), label(562, 'Archive', 'old machines'), s), slab(112, 592, 232, 6)]
    # the water that ties it together: down from the chillers, through the pumps, up to the coil
    b += [R(322, 118, 14, 474, 'shaft'), D('M326 104V492H316', 'cold flow'), D('M332 482V104', 'warm flow back'), D('M326 176H212', 'cold flow'), D('M326 268H170', 'cold flow'),
          R(112, 112, 6, 486, 'slab'), R(338, 112, 6, 486, 'slab')]
    return svg(360, 604, 'A Gulf tower cut open: air-cooled chillers on the roof, AHU room, ducts and rooms, rooms with fan coil units, BMS room, site office, plant room and archive, joined by chilled-water pipes', *b)

def roof():
    b = [D('M0 256H360'), hatch(0, 257, 360, 8, 6)]
    b += [R(18, 58, 324, 170, 'p', 3), R(18, 58, 324, 170, '', 3), D('M30 228v24M330 228v24M180 228v24M22 252h16M172 252h16M322 252h16')]
    f = ''.join(vfan(66 + k * 76, 56, 30) + D(f'M{36+k*76} 56v4h60v-4') + D(f'M{54+k*76} 44q-5-7 0-13t0-13M{78+k*76} 44q-5-7 0-13t0-13', 'warm') for k in range(4))
    b += [P('condenser-fans', ORANGE, (18, 14, 324, 50), f, T(180, 12, 'Condenser fans', 't', 'middle'))]
    v = ''
    for k in range(4):
        x = 32 + k * 76
        v += D(f'M{x} 68l30 66 8 0 30-66h-8l-26 56-26-56z', 'p') + D(f'M{x} 68l30 66 8 0 30-66h-8l-26 56-26-56z', 'w') + D(''.join(f'M{n(x+4+j*4.3)} {n(74+j*9.4)}h7M{n(x+64-j*4.3)} {n(74+j*9.4)}h-7' for j in range(6)), 'thin')
    b += [P('condenser-coil', BLUE, (24, 66, 312, 72), v, T(180, 150, 'Condenser coils, folded in Vs', 't', 'middle'))]
    b += [P('evaporator', TEAL, (96, 176, 140, 48), box(100, 182, 130, 30, 14), D('M108 190h114M108 197h114M108 204h114', 'cold thin'), T(165, 174, 'Evaporator', 't', 'middle'))]
    b += [P('water-connections', STEEL, (104, 212, 64, 42), D('M118 212v40', 'warm fat'), D('M150 212v40', 'cold fat'), D('M113 228h10M145 228h10'), T(134, 280, 'Water in and out', 't', 'middle'), D('M134 270V256', 'lead'))]
    b += [P('compressor', PURPLE, (258, 160, 48, 66), box(262, 176, 38, 38, 9), D('M270 176v-8h22v8M281 184v22M274 188q14 6 0 14M288 188q-14 6 0 14', 'thin'), D('M300 190h12V138', 'warm'), D('M262 200h-32', 'cold'), T(281, 174, '', 's'), T(290, 280, 'Compressor', 't', 'middle'), D('M284 270V216', 'lead'))]
    b += [P('expansion-valve', GREEN, (72, 160, 24, 44), D('M84 138v26M84 184v13h16', 'cold'), D('M77 166l14 16M91 166l-14 16M77 166h14M77 182h14', ''), T(56, 160, '', 's'), D('M84 184v13', 'cold'))]
    b += [T(40, 280, 'Panel', 't', 'middle'), P('chiller-panel', BROWN, (20, 164, 46, 62), box(24, 170, 38, 50, 2), R(30, 176, 16, 10), D('M30 194h24M30 200h24M30 206h24', 'thin'), C(54, 181, 2.2, 'dot'), D('M40 270V222', 'lead'))]
    b += [D('M84 184L76 292H92', 'lead'), T(96, 296, 'Expansion valve')]
    b += [P('refrigerant', '#2B8FA8', (306, 108, 34, 60), D('M320 118v44', 'warm flow'), C(320, 134, 9, 'p'), C(320, 134, 9, 'w'), T(320, 138, 'R', 't', 'middle'), D('M320 144V292H314', 'lead')), T(310, 296, 'Refrigerant', 't', 'end')]
    return svg(360, 304, 'An air-cooled chiller cut open: fans, V-shaped condenser coils, compressor, evaporator, expansion valve, panel and water connections', *b)

def plant_room():
    b = [D('M0 262H360'), hatch(0, 263, 360, 8, 6), D('M6 262V10H354V262')]
    ph = R(22, 24, 100, 66, 'p', 2) + R(22, 24, 100, 66, 'w', 2) + D('M34 80V34M34 80h78') + D('M44 78q14-42 32-42t26 42', 'thin') + D('M52 66h34M52 46h42M86 66l8-20M52 46v20', 'warm') + D('M28 90v0')
    b += [P('refrigeration-cycle', ORANGE, (16, 16, 112, 96), ph, T(72, 105, 'The cycle', 't', 'middle'))]
    ab = box(146, 28, 74, 58, 4) + E(166, 46, 12, 9) + E(200, 46, 12, 9) + E(166, 70, 12, 9) + E(200, 70, 12, 9) + D('M178 46h10M200 55v6M188 70h-10M166 61v-6', 'warm') + D('M183 92q-6-6 0-12 6 6 0 12z', 'warm')
    b += [P('absorption-machine', PURPLE, (138, 16, 90, 96), ab, T(183, 105, 'Absorption', 't', 'middle'))]
    b += [P('thermal-storage', BLUE, (244, 14, 106, 128), box(258, 24, 78, 98, 10), R(258, 78, 78, 44, 'w', 10), D('M258 74q10-5 20 0t20 0 20 0 18 0', 'cold'), T(297, 56, 'warm', 's', 'middle'), T(297, 102, 'cold', 's', 'middle'), T(297, 137, 'Storage tank', 't', 'middle'))]
    b += [P('chw-pipes', STEEL, (12, 132, 226, 34), D('M12 142H238', 'warm fat'), D('M12 158H238', 'cold fat'), D('M60 136v12M60 152v12M180 136v12M180 152v12'), T(16, 130, 'Pipes and headers'))]
    pm = ''
    for k in range(3):
        x = 34 + k * 62
        pm += D(f'M{x} 158v26', 'cold') + D(f'M{x-14} 224h58M{x-10} 224v10h50v-10M{x-12} 252h54v10') + D(f'M{x-6} 234l4 9-4 9M{x+36} 234l4 9-4 9', 'thin') + C(x, 204, 18, 'p') + C(x, 204, 18, 'w') + C(x, 204, 6) + D(f'M{x} 186h10v-6h-20v6h10') + R(x + 18, 194, 24, 20, 'p', 2) + R(x + 18, 194, 24, 20, 'w', 2) + D(f'M{x+23} 194v20M{x+28} 194v20M{x+33} 194v20', 'thin')
    b += [P('chw-pumps', TEAL, (12, 178, 190, 106), pm, T(98, 280, 'Pumps', 't', 'middle'))]
    b += [P('plate-heat-exchanger', GREEN, (276, 164, 72, 120), box(286, 170, 54, 84, 2), ''.join(D(f'M{x} 174v76', 'warm thin' if k % 2 else 'cold thin') for k, x in enumerate(range(294, 336, 6))), D('M286 182h-14M286 242h-14'), T(312, 280, 'Exchanger', 't', 'middle'))]
    b += [P('low-delta-t', BROWN, (212, 170, 58, 114), D('M240 158v26M240 210v24h32', 'cold'), D('M229 186l22 22M251 186l-22 22M229 186h22M229 208h22'), D('M240 197v-0M251 197h8', ''), C(262, 197, 5), T(240, 280, 'Valve', 't', 'middle'), D('M240 268v-28', 'lead'))]
    return svg(360, 290, 'Plant room: pumps, pipes, heat exchanger, storage tank, an absorption machine and the refrigeration cycle on the wall', *b)

def ahu():
    b = [R(10, 150, 340, 104, 'p'), R(34, 52, 190, 90, 'p')]
    # casing: outer and inner line, insulation between
    ins = hatch(34, 44, 190, 8, 4) + hatch(224, 142, 126, 8, 4) + hatch(38, 254, 312, 8, 4)
    b += [P('insulation', GREEN, (148, 34, 80, 22), ins, R(34, 44, 190, 8, 'w'), R(224, 142, 126, 8, 'w'), R(38, 254, 312, 8, 'w'), T(226, 34, 'Insulation', 't', 'end'), D('M190 38v8', 'lead'))]
    b += [P('panel-skins', BROWN, (64, 34, 80, 18), D('M34 44H224V142H350V262H38V150H34z', 'fat'), D('M34 52H216V150H350M38 254H350'), T(66, 34, 'Skins'), D('M82 38v6', 'lead'))]
    b += [P('casing-frame', STEEL, (30, 262, 324, 20), D('M38 264h312v14H38zM264 264v14', ''), R(38, 264, 312, 14, 'w'), D('M52 278v5M340 278v5'), C(46, 271, 2), C(342, 271, 2), T(56, 275, 'Base frame', 's'))]
    b += [P('ahu-controls', PURPLE, (252, 60, 98, 78), box(266, 84, 72, 50, 3), R(274, 92, 30, 16, '', 2), D('M278 102l6-5 6 3 8-6', 'cold'), D('M274 116h56M274 122h56M274 128h40', 'thin'), C(316, 97, 2, 'dot'), C(324, 97, 2, 'dot'), D('M302 134v8M320 134v8', 'dash'), T(302, 76, 'Power, controls', 't', 'middle'))]
    # exhaust stream above
    b += [fan(62, 98, 24), D('M178 58l6 9-6 9 6 9-6 9 6 9-6 9 6 9-6 9', ''), arrow(216, 98, 196, 98, 'warm'), arrow(166, 98, 146, 98, 'warm'), arrow(114, 98, 92, 98, 'warm'), arrow(34, 98, 14, 98, 'warm'), T(42, 137, 'exhaust', 's')]
    b += [P('air-intake', BLUE, (6, 150, 34, 104), R(12, 154, 24, 96, 'w'), ''.join(D(f'M14 {160+k*12}l20 8', '') for k in range(8)), D('M12 154v96M36 154v96'))]
    b += [P('dampers', TEAL, (41, 150, 27, 104), R(44, 154, 20, 96, 'w'), ''.join(C(54, 166 + k * 24, 1.8, 'dot') + D(f'M{54-7} {166+k*24+(8 if k%2 else -8)}L{54+7} {166+k*24-(8 if k%2 else -8)}') for k in range(4)), D('M44 154v96M64 154v96', 'thin'))]
    b += [P('filters', GREEN, (69, 150, 46, 104), R(72, 154, 40, 96, 'w'), D('M74 154l5 6-5 6 5 6-5 6 5 6-5 6 5 6-5 6 5 6-5 6 5 6-5 6 5 6-5 6 5 6-5 6'), D('M88 154v96M88 156l22 9-22 9M88 180l22 9-22 9M88 204l22 9-22 9M88 228l22 9-22 9'))]
    b += [P('heat-recovery', ORANGE, (117, 56, 28, 198), R(121, 58, 20, 190, 'p', 5), R(121, 58, 20, 190, 'w', 5), hatch(122, 60, 18, 186, 6), R(121, 58, 20, 190, '', 5), D('M116 146h30', 'fat'), C(131, 146, 4, 'p'))]
    b += [P('cooling-coil', BLUE, (149, 150, 46, 88), R(152, 154, 38, 82, 'w'), D(''.join(f'M152 {158+k*5}h38' for k in range(16)), 'thin'), ''.join(C(158 + i * 9, 164 + j * 14 + (7 if i % 2 else 0), 3, 'p') for i in range(4) for j in range(5)), R(152, 154, 38, 82), D('M158 150v-6h-6', 'cold'), D('M184 150v-6h6', 'warm'))]
    b += [P('drain-pan', STEEL, (149, 239, 58, 50), D('M148 240v8l50 3v-11', 'fat'), D('M190 251v32q0 6 6 6t6-6v-14h6v18', 'cold'), D('M162 226v6M172 230v6M182 224v6', 'cold'))]
    b += [P('fans', PURPLE, (209, 150, 58, 104), fan(238, 177, 21), fan(238, 227, 21), D('M210 202h54', 'thin'), R(255, 172, 11, 10, 'p'), R(255, 222, 11, 10, 'p'))]
    b += [P('silencers', TEAL, (269, 150, 44, 104), ''.join(R(272, y, 38, 14, 'p', 7) + R(272, y, 38, 14, 'w', 7) + hatch(278, y + 1, 26, 12, 4) for y in (158, 183, 208, 233)))]
    b += [P('fire-dampers', '#C0392B', (316, 150, 40, 104), R(326, 154, 12, 96, 'w'), R(326, 150, 12, 6), D('M326 156v94M338 156v94M332 156v12', ''), C(332, 171, 2.6, 'dot'), D('M328 158h8M328 160.500h8', 'thin'))]
    b += [arrow(1, 202, 10, 202), arrow(196, 202, 207, 202), arrow(340, 202, 357, 202)]
    # names under the machine, in two rows
    names = [('air-intake', 24, 0, 'Intake'), ('dampers', 54, 1, 'Dampers'), ('filters', 92, 0, 'Filters'), ('heat-recovery', 131, 1, 'Wheel'), ('cooling-coil', 160, 0, 'Coil'), ('drain-pan', 202, 1, 'Drain pan'), ('fans', 238, 0, 'Fans'), ('silencers', 288, 0, 'Silencer'), ('fire-dampers', 322, 1, 'Fire damper')]
    for i, x, row, s in names: b += [D(f'M{x} {288 if i=="drain-pan" else 256}V{296+row*17}', 'lead'), f'<g data-label="{i}">' + T(x, 307 + row * 17, s, 't', 'middle') + '</g>']
    return svg(360, 332, 'A fresh-air handling unit cut open in airflow order: intake, dampers, filters, wheel, coil and drain pan, fans, silencer, fire damper, with casing, base frame and controls', *b)

def air_side():
    b = [D('M22 18H338V250H22', ''), slab(22, 12, 322), slab(0, 250, 360, 6), D('M22 96H338', '')]
    b += [P('supply-duct', TEAL, (118, 20, 228, 34), box(120, 28, 218, 22), D('M160 28v22M200 28v22M240 28v22M280 28v22', 'thin'), arrow(334, 39, 306, 39), arrow(270, 39, 246, 39), T(332, 66, 'Supply duct', 't', 'end'))]
    b += [P('vav-box', PURPLE, (112, 54, 66, 34), D('M140 50v10'), box(122, 60, 40, 22, 2), D('M130 78l10-14M137 78l10-14'), C(142, 71, 1.4, 'dot'), T(168, 76, 'VAV'))]
    b += [P('fcu', BLUE, (24, 24, 84, 62), box(32, 48, 62, 28, 3), fan(48, 62, 9), hatch(66, 52, 14, 20, 4), R(66, 52, 14, 20), D('M80 48v-14M88 48v-14', 'cold'), T(34, 42, 'FCU'))]
    b += [P('diffuser', GREEN, (108, 86, 92, 56), D('M142 82v8M136 96l-8 6h40l-8-6zM128 102l5-6M148 96v6M162 102l-5-6', ''), D('M124 104q-14 12-30 16M136 106q-4 14-16 24M160 106q4 14 16 24M172 104q14 12 30 16', 'air'), T(182, 112, 'Diffuser'))]
    b += [P('cooling-load', ORANGE, (0, 100, 66, 92), R(16, 116, 12, 74, 'glass'), D('M16 153h12'), C(-2, 104, 14, 'sun'), D('M30 124l36 30M30 142l30 24M30 160l22 18', 'warm'), T(34, 116, 'Sun, load'))]
    b += [P('envelope', BROWN, (0, 194, 40, 56), R(14, 190, 14, 60, 'p'), hatch(14, 190, 14, 60, 5), R(14, 190, 14, 60, 'w'), R(14, 190, 14, 60), T(34, 244, 'Wall')), R(14, 18, 14, 98, 'p'), hatch(14, 18, 14, 98, 5), R(14, 18, 14, 98)]
    pp = person(150, 249, 2) + D('M124 249v-30h52M124 219v-26') + person(206, 249, 2) + D('M178 224h16v25M184 224v-16h18', '')
    b += [P('comfort', TEAL, (104, 176, 128, 74), pp, T(152, 172, 'People, comfort', 't', 'middle'))]
    b += [P('ventilation', STEEL, (246, 100, 98, 148), D('M262 96v6h40v-6M270 96v6M278 96v6M286 96v6M294 96v6'), D('M282 170q-3-30 0-56M270 172q-8-24 2-54M294 172q8-24-2-54', 'air'), D('M330 249v-60h-34v60M302 220h.1', ''), D('M276 249v-10h8v10M280 239q-10-14-4-26M280 239q0-16 6-24M280 239q9-8 12-18', 'thin'), T(334, 128, 'Fresh air', 't', 'end'))]
    return svg(360, 262, 'A room in section: supply duct, VAV box, fan coil unit, diffuser, fresh air, people, sun through the window and the wall', *b)

def bms():
    b = [D('M0 256H360'), D('M150 176v0')]
    scr = box(92, 20, 176, 104, 6) + R(100, 28, 160, 88, '', 3)
    b += [P('bms-workstation', PURPLE, (84, 12, 192, 118), scr, D('M168 124h24v12h-24zM150 136h60'), T(180, 152, 'The screen', 't', 'middle'))]
    b += [P('sequences', BLUE, (100, 30, 92, 40), R(108, 34, 76, 30, 'p', 2), R(108, 34, 76, 30, 'w', 2), D('M114 56l12-12 12 5 14-9 24 6', 'cold'), T(110, 78, 'Sequences'))]
    b += [P('plant-optimisation', ORANGE, (192, 30, 66, 84), D('M202 104V40M202 104h52', ''), D('M206 50q14 44 46 44', 'warm'), D('M206 98q26-6 46-48', 'cold'), C(226, 78, 3, 'dot'), T(252, 112, '', 's'), T(256, 48, 'Tuning', 't', 'end')), D('M108 104h70M108 96h50M108 88h62', 'thin')]
    b += [P('bacnet-network', GREEN, (12, 160, 336, 24), D('M20 172H340', 'fat'), D('M20 172H340', 'cold flow'), D('M180 156v16M60 172v18M180 172v18M300 172v18'), ''.join(C(x, 172, 3.4, 'dot') for x in (60, 180, 300)), T(340, 164, 'Network', 't', 'end'))]
    b += [P('sensors', TEAL, (14, 188, 92, 64), box(48, 192, 24, 34, 3), D('M60 226v18'), C(60, 246, 3, 'dot'), D('M53 200h14M53 206h9', 'thin'), T(60, 270, 'Sensors', 't', 'middle'))]
    b += [P('ddc-controller', STEEL, (130, 188, 100, 64), box(146, 194, 68, 44, 3), D(''.join(f'M{152+k*8} 194v7M{152+k*8} 238v-7' for k in range(8)), 'thin'), R(166, 208, 28, 14), C(204, 215, 2, 'dot'), T(180, 270, 'Controller', 't', 'middle'))]
    b += [P('actuators', BROWN, (254, 188, 92, 64), box(284, 190, 32, 22, 3), D('M300 212v14M288 226l24 18M312 226l-24 18M288 226h0M288 226v18M312 226v18M270 235h18M312 235h18'), T(300, 270, 'Actuators', 't', 'middle'))]
    b += [arrow(76, 214, 142, 214, 'dash'), arrow(218, 214, 280, 214, 'dash')]
    return svg(360, 278, 'Controls: sensors, controller and actuators on a network, with the operator screen showing sequences and tuning', *b)

def site_office():
    b = [D('M0 240H360'), hatch(0, 241, 360, 8, 6)]
    b += [P('gulf-climate', ORANGE, (10, 12, 98, 104), R(16, 18, 84, 76, 'glass', 2), C(44, 42, 11, 'sun'), D('M16 82q20-12 40-3t44-6', ''), D('M80 84V34q0-5 4-5t4 5v50', 'p'), D('M80 84V34q0-5 4-5t4 5v50'), C(84, 86, 6, 'dot'), D('M84 82V44', 'warm fat'), T(58, 110, '50 °C outside', 't', 'middle'))]
    b += [P('landmark-projects', BLUE, (122, 12, 84, 104), R(130, 18, 68, 76, 'p', 1), R(130, 18, 68, 76, 'w', 1), D('M164 28l4 14v12l5 8v14l6 10M164 28l-4 14v12l-5 8v14l-6 10M140 88h48M164 28v-5', ''), D('M150 76h28M156 60h16', 'thin'), T(164, 110, 'Landmarks', 't', 'middle'))]
    cr = R(222, 18, 126, 76, 'glass', 2) + D('M240 94V26h84M240 40l14-14M240 26l-8 6v8M300 26v22') + D('M300 48l-26 14h52zM274 62v4M326 62v4') + box(272, 66, 56, 18, 1) + D('M286 66v18M302 66v18M314 66v18', 'thin')
    b += [P('factory-delivery', STEEL, (216, 12, 136, 104), cr, T(285, 110, 'Factory and lifting', 't', 'middle'))]
    b += [D('M20 162H340M36 162v78M324 162v78M20 168H340', '')]
    b += [P('codes-rulebook', PURPLE, (20, 120, 72, 112), ''.join(R(30, 152 - k * 9, 50 - k * 4, 9, 'p', 1) + R(30, 152 - k * 9, 50 - k * 4, 9, 'w', 1) for k in range(3)), D('M36 152h0M36 156h20M36 147h16', 'thin'), T(56, 188, 'Codes', 't', 'middle'), D('M56 176v-8', 'lead'))]
    b += [P('submittals', TEAL, (98, 120, 78, 112), D('M108 160l12-32h46l-10 32z', 'p'), D('M108 160l12-32h46l-10 32z', 'w'), D('M124 136h30M122 142h30M120 148h18', 'thin'), D('M142 156q8-8 14-2', 'warm fat'), T(136, 188, 'Submittals', 't', 'middle'), D('M136 176v-8', 'lead'))]
    b += [P('commissioning', GREEN, (184, 120, 82, 112), D('M196 160l8-14h34l8 14zM204 146l-6-20h46l-6 20', 'p'), D('M196 160l8-14h34l8 14zM204 146l-6-20h46l-6 20', 'w'), R(212, 149, 18, 8), D('M206 132q8-6 0-12M222 132q8-6 0-12', 'air'), T(224, 188, 'Balancing', 't', 'middle'), D('M224 176v-8', 'lead'))]
    b += [P('fault-casebook', '#C0392B', (270, 120, 80, 112), D('M276 160q14-8 28 0 14-8 28 0v-26q-14-8-28 0-14-8-28 0z', 'p'), D('M276 160q14-8 28 0 14-8 28 0v-26q-14-8-28 0-14-8-28 0z', 'w'), D('M304 134v26M282 142h16M282 148h16M282 154h10M310 142h16M310 148h10', 'thin'), T(304, 188, 'Fault log', 't', 'middle'), D('M304 176v-8', 'lead'))]
    b += [C(110, 224, 0.1), D('M66 238q0-16 16-16t16 16zM60 238h44M82 222v-4', 'p'), D('M66 238q0-16 16-16t16 16zM60 238h44M82 222v-4M76 224v14M88 224v14', '')]
    return svg(360, 254, 'Site office: the Gulf sun and a thermometer, a landmark tower on the wall, a crane lifting a unit, code books, submittals, an air flow hood and a fault log', *b)

def archive():
    b = [D('M10 8v262M350 8v262M10 8h340M10 96h340M10 104h340M10 182h340M10 190h340M10 270h340M180 8v88M180 104v78M180 190v80')]
    w = D('M58 92V44h36v48M58 44l4-20h28l4 20M66 44V28M76 44V24M86 44V28M58 58h36', 'p') + D('M58 92V44h36v48z', 'w') + D('M58 92V44h36v48M58 44l4-20h28l4 20M66 44V28M76 44V24M86 44V28M58 58h36M40 92q12-22 18-22M94 70q8 2 18 22') + D('M30 34h22M34 40h16', 'air') + D('M76 60v22', 'air')
    b += [P('before-machines', BROWN, (12, 10, 166, 84), w, T(114, 30, 'Before'), T(114, 43, 'machines'))]
    w = D('M206 82V56l16-10 38 4v26l-16 10z', 'p') + D('M206 82V56l16-10 38 4v26l-16 10z', 'w') + D('M206 56l38 4 16-10M244 60v26M206 82l38 4', '') + D('M214 64l8 8M226 64l-6 12M250 62v10', 'thin') + D('M276 84V38q0-4 3.500-4t3.500 4v46') + C(279.5, 86, 5, 'dot') + D('M279.500 82V60', 'cold fat')
    b += [P('ice-and-cold', BLUE, (182, 10, 166, 84), w, T(290, 30, 'Ice and'), T(290, 43, 'science'))]
    w = C(58, 146, 28, 'p') + C(58, 146, 28, 'w') + C(58, 146, 28) + C(58, 146, 23) + D(''.join(f'M58 146L{n(58+23*math.cos(k*math.pi/3))} {n(146+23*math.sin(k*math.pi/3))}' for k in range(6)), 'thin') + D('M58 132l44 4M102 128h22v18h-22zM124 137h12M106 146v30M120 146v30M96 176h34', '')
    b += [P('first-cold-machines', STEEL, (12, 106, 166, 76), w, T(174, 120, 'First machines', 't', 'end'))]
    w = box(200, 128, 66, 46, 2) + D(''.join(f'M{206+k*9} 134v34' for k in range(7)), 'thin') + D('M206 134h54M206 168h54') + fan(286, 154, 15) + D('M266 146h6M266 162h6') + arrow(306, 154, 330, 154)
    b += [P('carrier-and-comfort', TEAL, (182, 106, 166, 76), w, T(200, 120, '1902, cool air'))]
    w = D('M54 266v-34q0-6 6-8v-8h12v8q6 2 6 8v34z', 'p') + D('M54 266v-34q0-6 6-8v-8h12v8q6 2 6 8v34z', 'w') + D('M54 266v-34q0-6 6-8v-8h12v8q6 2 6 8v34zM54 240h24M54 256h24') + D('M94 262a22 22 0 1 1 24-6', '') + D('M108 226q8 6 2 14t4 14', 'thin') + D('M98 212q14-8 28 0', 'warm dash')
    b += [P('ozone-and-climate', GREEN, (12, 192, 166, 76), w, T(174, 207, 'Ozone, climate', 't', 'end'))]
    w = R(206, 218, 56, 46, 'p', 3) + R(206, 218, 56, 46, 'w', 3) + R(206, 218, 56, 46, 'dash', 3) + T(234, 248, '?', 'q', 'middle') + D('M274 262v-22M284 262v-32M294 262v-14M304 262v-38', 'thin')
    b += [P('what-comes-next', PURPLE, (182, 192, 166, 76), w, T(204, 208, 'What comes next'))]
    return svg(360, 278, 'Archive shelves: a windcatcher, ice and a thermometer, a flywheel compressor, a 1902 coil and fan, a refrigerant bottle and the globe, and an unopened box', *b)

def fins():
    b = [T(272, 16, 'air, into the page', 's'), ''.join(C(x + 15.5, y, 4, 'air') + D(f'M{x+12.7} {y-2.8}l5.600 5.600M{x+18.3} {y-2.8}l-5.600 5.600', 'air') for x in [70 + k * 26 for k in range(7)] for y in (112, 138))]
    # a stack of fins seen edge-on, with two tubes passing through them
    xs = [70 + k * 26 for k in range(8)]
    plates = ''.join(R(x, 30, 5, 190, 'p') + R(x, 30, 5, 190, 'w') + R(x, 30, 5, 190) for x in xs)
    b += [R(40, 64, 250, 30, 'p'), R(40, 156, 250, 30, 'p'), D('M40 64h250M40 94h250M40 156h250M40 186h250', ''), D('M40 79h250', 'cold flow'), D('M290 171H40', 'cold flow'), D('M290 64q30 0 30 61t-30 61M290 94q8 0 8 31t-8 31')]
    b += [P('fin-shape', TEAL, (58, 98, 204, 54), plates, T(8, 128, 'Fins'), D('M34 124h34', 'lead'))]
    b += [P('fin-collar', BROWN, (4, 38, 264, 58), ''.join(D(f'M{x+5} 58h9v6M{x+5} 100h9v-6M{x+5} 150h9v6M{x+5} 192h9v-6', 'fat') for x in xs), T(8, 48, 'Collar'), D('M44 50l30 8', 'lead'))]
    b += [P('fin-spacing', PURPLE, (120, 18, 60, 26), D('M127 26h16M148 26h0M127 22v8M148 22v8M127 26h21'), T(156, 22, 'Spacing'))]
    b += [P('condensate-film', BLUE, (60, 194, 210, 46), ''.join(D(f'M{x+8} {200+k%3*4}q-3 5 0 7t0-7z', 'drop') for k, x in enumerate(xs)) + ''.join(D(f'M{x+2.5} 222v{5+k%3*3}', 'cold') for k, x in enumerate(xs)), D('M60 240h206', 'cold'), T(8, 238, 'Water'), D('M42 234h22', 'lead'))]
    z = C(306, 236, 40, 'p') + D('M280 262v-52M294 270v-66', '') + R(280, 206, 14, 60, 'w') + D('M276 262v-52M298 270v-66', 'cold') + hatch(281, 212, 12, 48, 5) + D('M326 266v-60h12', 'thin') + C(306, 236, 40)
    b += [P('fin-coating', GREEN, (264, 194, 90, 90), D('M257 208l14 10', 'lead'), z, T(306, 292, 'Coating', 't', 'middle'))]
    b += [T(318, 60, 'tube', 's'), T(8, 274, 'Seen edge on, not to scale', 's')]
    return svg(360, 300, 'Fins pressed onto two copper tubes, seen edge on, with their collars, spacing, water film and a magnified coating', *b)

def ahu_controls():
    b = [D('M0 214H360'), hatch(0, 215, 360, 8, 6), box(20, 132, 320, 62, 2), D('M20 202h320M40 202v12M320 202v12'), arrow(2, 163, 18, 163), arrow(342, 163, 358, 163)]
    b += [D('M70 134l7 7-7 7 7 7-7 7 7 7-7 7 7 7M112 134v58M126 134v58'), hatch(168, 134, 30, 58, 5), R(168, 134, 30, 58), fan(262, 163, 24), T(183, 212, 'coil', 's', 'middle'), T(262, 212, 'fan', 's', 'middle'), T(74, 212, 'filter', 's', 'middle'), T(119, 212, 'wheel', 's', 'middle')]
    b += [P('unit-panel', PURPLE, (12, 24, 92, 84), box(24, 32, 66, 58, 3), R(32, 40, 26, 14), D('M34 66h46M34 73h46M34 80h30', 'thin'), C(70, 44, 2, 'dot'), C(78, 44, 2, 'dot'), T(57, 104, 'Unit panel', 't', 'middle'))]
    b += [P('points-list', BLUE, (112, 24, 72, 84), box(124, 32, 46, 58, 1), D('M130 42h34M130 50h34M130 58h34M130 66h34M130 74h34M142 36v44M154 36v44', 'thin'), T(148, 104, 'Points', 't', 'middle'))]
    b += [P('fan-drive', ORANGE, (238, 24, 64, 106), box(248, 32, 42, 52, 3), D('M256 62q4-16 8 0t8 0 8 0', 'warm'), R(256, 38, 26, 9), D('M270 84v56', 'dash'), T(274, 100, 'Drive', 't'))]
    b += [P('chw-control-valve', TEAL, (186, 24, 50, 108), D('M208 134V96M208 74V44M196 74l24 22M220 74l-24 22M196 74h24M196 96h24', 'cold'), C(230, 85, 5, 'p'), D('M208 85h17'), T(208, 38, 'Valve', 't', 'middle'))]
    b += [P('dew-point-sensor', GREEN, (204, 134, 28, 60), D('M216 134v26'), C(216, 164, 4.5, 'p'), C(216, 164, 4.5, 'w'), D('M213 176q3-6 3-6t3 6a3 3 0 1 1-6 0z', 'drop'), D('M216 190V228', 'lead')), T(216, 238, 'Dew-point sensor', 't', 'middle')]
    b += [P('duct-smoke-detector', '#C0392B', (300, 24, 56, 170), D('M326 132V112'), box(312, 94, 28, 18, 2), D('M320 160q-4-6 0-10t0-10M330 160q-4-6 0-10t0-10', 'thin'), T(328, 86, 'Smoke', 't', 'middle'))]
    b += [D('M57 32V14H326V94M148 32V14M208 44V14M270 32V14', 'dash')]
    return svg(360, 246, 'The FAHU\'s nervous system: unit panel, points list, valve, dew-point sensor, fan drive and duct smoke detector wired together', *b)

def fcu():
    b = [slab(0, 10, 360, 8), hatch(0, 0, 360, 10, 6), D('M0 150H36M76 150H282M322 150H360', 'fat'), D('M0 262H360'), hatch(0, 263, 360, 8, 6)]
    b += [D('M96 58H264V122H96z', 'p'), D('M96 58H264V122H96zM110 58V18M250 58V18')]
    b += [P('fcu-filter', GREEN, (28, 52, 84, 124), D('M36 150V76q0-8 8-8h52M76 150V112h20'), D('M36 150h40M42 146v8M50 146v8M58 146v8M66 146v8'), R(98, 60, 10, 60, 'w'), D('M98 60l10 6-10 6 10 6-10 6 10 6-10 6 10 6-10 6 10 6-10 6'), arrow(56, 192, 56, 162), arrow(56, 140, 56, 104), T(8, 170, 'Filter'))]
    b += [P('fcu-fan', PURPLE, (114, 54, 58, 72), fan(143, 90, 24), T(143, 44, 'Fan', 't', 'middle'), D('M143 48v16', 'lead'))]
    b += [P('fcu-coil', BLUE, (180, 54, 36, 58), R(184, 62, 28, 46, 'w'), D(''.join(f'M184 {66+k*5}h28' for k in range(9)), 'thin'), R(184, 62, 28, 46), ''.join(C(191 + i * 14, 70 + j * 14, 3, 'p') for i in range(2) for j in range(3)), T(172, 44, 'Coil'), D('M186 48l6 14', 'lead'))]
    b += [P('fcu-valve', TEAL, (218, 20, 138, 36), D('M356 28H198V62', 'cold flow'), D('M208 62V40H356', 'warm flow back'), D('M262 21l16 14M278 21l-16 14M262 21v14M278 21v14', ''), D('M270 28v-7M264 21h12', ''), C(270, 28, 1.6, 'dot'), T(284, 54, 'Valve, pipes'))]
    b += [P('fcu-drain', STEEL, (176, 112, 66, 58), D('M178 110v7l42 3v-10', 'fat'), D('M188 109v4M198 109v5M208 109v5', 'cold'), D('M220 119h16v50', 'cold'), T(232, 184, 'Drain', 't', 'middle'))]
    b += [P('fcu-supply', ORANGE, (248, 60, 88, 150), D('M264 68H314q8 0 8 8V150M264 112H282V150'), D('M276 150l-6 7h64l-6-7M290 150l-2 7M302 150v7M314 150l2 7'), arrow(226, 90, 252, 90), arrow(272, 90, 298, 90), D('M280 164q-6 18-24 28M302 164v34M324 164q6 18 22 28', 'air'), T(302, 212, 'Supply', 't', 'middle'))]
    b += [P('fcu-thermostat', BROWN, (96, 186, 62, 70), box(114, 192, 26, 34, 3), D('M119 199h16v9h-16z', 'thin'), C(127, 217, 3.4), T(127, 242, 'Thermostat', 't', 'middle')), D('M127 192V136H166V26H262', 'dash')]
    b += [person(56, 262, 2.2), D('M196 262v-26h70v26M206 236v-14h26v14', '')]
    return svg(360, 272, 'A fan coil unit above a ceiling: room air rises through the grille and filter, the fan pushes it over the chilled-water coil, and it returns through the supply diffuser; drain, valve and room thermostat', *b)

def compressor():
    """A semi-hermetic twin-screw compressor cut open lengthwise; under it, one pocket of gas at three moments."""
    COLD, MID, HOT = (47, 127, 196), (123, 86, 181), (196, 88, 58)
    def mix(t):
        a, b, u = (COLD, MID, t * 2) if t < .5 else (MID, HOT, t * 2 - 1)
        return '#' + ''.join(f'{round(p + (q - p) * u):02X}' for p, q in zip(a, b))
    def cut(pts, x0, x1): # keep the piece of a groove that lies between the two ends of the rotor
        for lim, keep in ((x0, 1), (x1, -1)):
            out = []
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                ina, inb = (ax - lim) * keep >= 0, (bx - lim) * keep >= 0
                if ina: out.append((ax, ay))
                if ina != inb: out.append((lim, ay + (by - ay) * (lim - ax) / (bx - ax)))
            pts = out
        return pts
    def rotor(x0, x1, y0, y1, lean, pitch, land):
        s = R(x0, y0, x1 - x0, y1 - y0, 'p') + R(x0, y0, x1 - x0, y1 - y0, 'w')
        x = x0 - abs(lean) - pitch
        while x < x1 + abs(lean):
            q = cut([(x, y0), (x + pitch - land, y0), (x + pitch - land + lean, y1), (x + lean, y1)], x0, x1)
            if len(q) > 2:
                t = min(1, max(0, (sum(a for a, _ in q) / len(q) - x0) / (x1 - x0)))
                s += D('M' + 'L'.join(f'{n(a)} {n(b)}' for a, b in q) + 'z', '', f'fill="{mix(t)}" fill-opacity=".55" stroke-width=".9"')
            x += pitch
        return s + R(x0, y0, x1 - x0, y1 - y0)
    # casing, feet, and the ground it stands on
    b = [D('M0 214H360'), hatch(0, 215, 360, 6, 6), D('M62 196v18M52 214h20M232 196v18M222 214h20')]
    b += [D('M22 92q0-14 14-14H326q14 0 14 14V182q0 14-14 14H36q-14 0-14-14z', 'p'), D('M22 92q0-14 14-14H326q14 0 14 14V182q0 14-14 14H36q-14 0-14-14z', 'fat'), D('M254 78V196', 'fat')]
    b += [D('M40 137H250', 'fat'), arrow(40, 98, 40, 118, 'cold'), arrow(122, 88, 138, 88, 'cold')]
    b += [P('suction-end', BLUE, (16, 36, 42, 64), D('M28 60V78M52 60V78M22 60h36', ''), D('M30 82h20M30 87h20M35 78v13M40 78v13M45 78v13', 'thin'), arrow(40, 38, 40, 72, 'cold flow'), T(8, 30, 'Suction'))]
    b += [P('compressor-motor', BROWN, (56, 80, 64, 114), R(62, 96, 52, 20, 'p', 2), R(62, 96, 52, 20, 'w', 2), R(62, 96, 52, 20, '', 2), R(62, 158, 52, 20, 'p', 2), R(62, 158, 52, 20, 'w', 2), R(62, 158, 52, 20, '', 2), ''.join(D(f'M{x} 96v20M{x} 158v20', 'thin') for x in (70, 78, 86, 94, 102, 110)), box(66, 121, 44, 32, 2), D('M66 137h44', 'thin'), T(88, 54, 'Motor', 't', 'middle'), D('M88 58V96', 'lead'))]
    b += [P('screw-rotors', PURPLE, (146, 96, 84, 66), rotor(148, 228, 101, 131, 20, 16, 4), rotor(148, 228, 131, 161, -20, 16, 4), T(188, 54, 'Rotors', 't', 'middle'), D('M188 58V101', 'lead'))]
    b += [P('slide-valve', TEAL, (146, 163, 104, 32), box(158, 166, 56, 12, 1), D('M214 172h16'), box(230, 165, 16, 14, 1), D('M236 165v14', 'thin'), T(190, 236, 'Slide valve', 't', 'middle'), D('M186 226V178', 'lead'))]
    brg = lambda x, y: R(x, y, 10, 15, 'p') + R(x, y, 10, 15, 'w') + R(x, y, 10, 15) + C(x + 5, y + 7.5, 3)
    b += [P('rotor-bearings', STEEL, (126, 98, 18, 78), brg(134, 109), brg(134, 139), T(110, 236, 'Bearings', 't', 'middle'), D('M118 226L138 154', 'lead')), brg(232, 109), brg(232, 139)]
    b += [P('discharge-port', ORANGE, (230, 82, 30, 82), D('M228 98q12-4 26-2M228 104h26', 'warm fat'), R(251, 94, 6, 14, 'p'), arrow(238, 100, 268, 100, 'warm'), T(248, 54, 'Port', 't', 'middle'), D('M248 58V94', 'lead'))]
    b += [P('oil-separator', GREEN, (264, 36, 78, 122), R(276, 92, 12, 60, 'w'), hatch(276, 92, 12, 60, 4), R(276, 92, 12, 60), arrow(292, 112, 316, 112, 'warm'), D('M312 78V60M336 78V60M306 60h36'), arrow(324, 104, 324, 40, 'warm'), D('M279 156q-3 5 0 6t0-6zM287 153q-3 5 0 6t0-6z', '', OIL), T(352, 30, 'Oil separator', 't', 'end'))]
    b += [P('oil-heater', '#C0392B', (264, 160, 76, 36), D('M256 170H338V182q0 12-12 12H256z', '', OIL), D('M340 186H288q-6 0-6-3t6-3h52', 'warm fat'), T(306, 236, 'Oil, heater', 't', 'middle'), D('M306 226V188', 'lead'))]
    b += [D('M262 190H140V178', '', OILLINE), D('M140 178v-8M196 190v-10', '', OILLINE)]
    # one pocket of gas: the same dots, less and less room (volumes to scale: 1, 1/2, 1/4.9)
    b += [D('M0 250H360', 'thin'), T(8, 268, 'One pocket, the same gas (bar absolute):')]
    import random; rnd = random.Random(7)
    for x, w, t, lab in ((8, 150, 0, '3.4 bar'), (184, 75, .5, '6.9 bar'), (286, 150 / 4.9, 1, '16.8 bar')):
        k, rows = 24, 4; cols = k // rows
        b += [R(x, 278, w, 30, '', 3, f'fill="{mix(t)}" fill-opacity=".3"')]
        b += [C(x + w * (i % cols + .5) / cols + rnd.uniform(-.16, .16) * w / cols, 278 + 30 * (i // cols + .5) / rows + rnd.uniform(-1.2, 1.2), 1.5, 'dot') for i in range(k)]
        b += [T(x, 324, lab, 's')]
    b += [arrow(163, 293, 178, 293, ''), arrow(264, 293, 280, 293, '')]
    return svg(360, 332, 'A screw compressor cut open: cold gas enters past a strainer, crosses the motor, is squeezed between two rotors and leaves through the discharge port into the oil separator; slide valve, bearings and oil heater. Below, one pocket of gas shrinking from 3.4 to 16.8 bar', *b)

def water_connections():
    """The water end of an air-cooled chiller, both pipes cut open; under it, what the evaporator's water does when the pump stops."""
    H = 24 # bore of each pipe
    TOP, BOT = 92, 204 # centre lines: cold water out, warm water in
    pipe = lambda y, c: R(88, y - H / 2, 268, H, 'p') + R(88, y - H / 2, 268, H, '', 0, f'fill="var(--{c})" fill-opacity=".13" stroke="none"') + D(f'M88 {y-H/2}H356M88 {y+H/2}H356', 'fat')
    # evaporator: barrel, tubes, refrigerant round them
    b = [D('M88 62H32q-24 0-24 34V200q0 34 24 34H88z', 'p'), D('M88 62H32q-24 0-24 34V200q0 34 24 34H88z', '', f'fill="{TEAL}" fill-opacity=".1" stroke-width="2"')]
    b += [D(''.join(f'M88 {y}H{x}' for y, x in ((84, 40), (92, 36), (100, 32))) + ''.join(f'M88 {y}H{x}' for y, x in ((196, 32), (204, 36), (212, 40))), 'thin'), D('M80 204H40q-14 0-14-14V106q0-14 14-14H80', 'cold flow'), T(56, 146, 'Evapo-', 's', 'middle'), T(56, 159, 'rator', 's', 'middle')]
    b += [pipe(TOP, 'cold'), pipe(BOT, 'warm'), arrow(240, TOP, 268, TOP, 'cold flow'), arrow(216, BOT, 178, BOT, 'warm flow')]
    b += [T(187, TOP + 4, '6 °C', 't', 'middle'), T(292, BOT + 4, '13 °C', 't', 'middle'), T(228, 124, 'to the building', 's', 'middle'), T(240, 184, 'from the building', 's', 'middle')]
    # shut-off valves (butterfly: a disc on a spindle)
    val = lambda y: R(326, y - 17, 10, 34, 'p') + R(326, y - 17, 10, 34, 'w') + R(326, y - 17, 10, 34) + D(f'M325 {y+9}L337 {y-9}', 'fat')
    b += [P('water-valves', STEEL, (314, 74, 34, 150), val(TOP), val(BOT), D(f'M331 {TOP+17}v10M322 {TOP+27}h18M331 {BOT+17}v10M322 {BOT+27}h18'), T(331, 150, 'Valves', 't', 'middle'), D('M331 138V122M331 154V185', 'lead'))]
    # grooved couplings: two pipe ends with a gap, held by a ring
    cup = lambda y: R(144, y - 18, 18, 36, 'p') + R(144, y - 18, 18, 36, 'w') + R(144, y - 18, 18, 36, '', 2) + D(f'M153 {y-11}v22', 'dash') + D(f'M148 {y-18}v-4h10v4M148 {y+18}v4h10v-4')
    b += [P('grooved-coupling', BROWN, (136, 68, 34, 162), cup(TOP), cup(BOT), T(153, 150, 'Couplings', 't', 'middle'), D('M153 138V116M153 154V180', 'lead'))]
    # temperature sensors in the two nozzles
    sen = lambda y, s: D(f'M118 {y-s*30}V{y+s*3}', '', 'stroke-width="3.4"') + R(112, y - s * 38 - 5, 12, 10, 'p', 2) + R(112, y - s * 38 - 5, 12, 10, 'w', 2) + R(112, y - s * 38 - 5, 12, 10, '', 2)
    b += [P('water-temp-sensors', '#C0392B', (104, 26, 28, 84), R(104, 192, 28, 76, 'hit', 6), sen(TOP, 1), sen(BOT, -1), T(118, 38, 'Sensors', 't', 'middle'), D('M118 43v6', 'lead'))]
    # flow switch: a paddle hanging in the stream
    b += [P('water-flow-switch', PURPLE, (192, 26, 58, 82), box(204, 50, 28, 20, 3), D('M210 57h9l5-4M224 60h3', 'thin'), D('M218 70V84'), D('M218 84q1 8 7 14', 'fat'), T(218, 38, 'Flow switch', 't', 'middle'))]
    # insulation, cut back so the pipe shows
    ins = R(276, 66, 36, 14, 'p') + R(276, 66, 36, 14, 'w') + hatch(276, 66, 36, 14, 4) + R(276, 66, 36, 14) + R(276, 104, 36, 14, 'p') + R(276, 104, 36, 14, 'w') + hatch(276, 104, 36, 14, 4) + R(276, 104, 36, 14)
    # strainer: a Y leg with a mesh basket, before the evaporator
    leg = D('M226 216H262L238 252 212 236z', 'p') + D('M226 216H262L238 252 212 236z', 'w') + D('M226 216L212 236L238 252L262 216') + D('M208 232L242 256', 'fat')
    mesh = D('M262 193L232 240M254 192L222 234M262 193L254 192', '') + ''.join(D(f'M{n(262-k*4.3)} {n(193+k*6.7)}l-8.600 -.9', 'thin') for k in range(1, 7))
    dirt = ''.join(C(x, y, 1.5, 'dot') for x, y in ((231, 232), (236, 229), (229, 226), (235, 222), (240, 222)))
    b += [P('water-strainer', GREEN, (196, 190, 76, 84), leg, mesh, dirt, T(268, 262, 'Strainer', 't'), D('M264 258L246 246', 'lead'))]
    b += [P('nozzle-insulation', ORANGE, (264, 26, 48, 94), ins, T(298, 38, 'Insulation', 't', 'middle'), D('M296 43V66', 'lead'))]
    # pressure taps and one gauge reading the difference
    b += [P('pressure-taps', BLUE, (88, 108, 48, 80), D(f'M100 {TOP+12}V136M100 160V{BOT-12}'), R(97, 118, 6, 6, 'p'), R(97, 118, 6, 6), R(97, 174, 6, 6, 'p'), R(97, 174, 6, 6), C(100, 148, 12, 'p'), C(100, 148, 12, 'w'), C(100, 148, 12), D('M100 148l6-6M92 152l1-1M92 143l1 1M100 138v1.500', ''), T(116, 172, 'Δp', 't'))]
    # vent at the top of the barrel, drain at the bottom
    b += [P('water-vent-drain', STEEL, (30, 14, 50, 50), R(30, 230, 50, 44, 'hit', 6), D('M66 62V48M60 40l12 8M72 40l-12 8M60 40v8M72 40v8M66 40V34'), C(60, 30, 1.6), C(68, 26, 2.2), D('M66 234v10M60 244l12 8M72 244l-12 8M60 244v8M72 244v8M66 252v6'), D('M66 260q-3 5 0 7t0-7z', 'drop'), T(28, 30, 'Vent', 't', 'middle'), T(28, 258, 'Drain', 't', 'middle'))]
    # the pump stops and the cooling does not
    b += [D('M0 284H360', 'thin'), T(8, 303, 'The pump stops, the compressor does not:')]
    rate = 1200 / (250 * 4.19)
    for k in range(6):
        t, x = 6 - rate * k, 8 + k * 50
        b += [R(x, 312, 44, 30, '', 3, f'fill="{BLUE}" fill-opacity="{.12+.1*k:.2f}"'), T(x + 22, 331, f'{t:.1f}°' if k else '6°', 't', 'middle'), T(x + 22, 356, f'{k} s', 's', 'middle')]
    b += [R(308, 312, 44, 30, '', 3, f'fill="{BLUE}" fill-opacity=".1"'), D(''.join(f'M330 327l{n(11*math.cos(a))} {n(11*math.sin(a))}M{n(330+7*math.cos(a))} {n(327+7*math.sin(a))}l{n(4*math.cos(a+.8))} {n(4*math.sin(a+.8))}M{n(330+7*math.cos(a))} {n(327+7*math.sin(a))}l{n(4*math.cos(a-.8))} {n(4*math.sin(a-.8))}' for a in [j * math.pi / 3 + math.pi / 6 for j in range(6)]), 'cold'), T(330, 356, 'ice', 's', 'middle')]
    return svg(360, 364, 'The water end of a chiller cut open: warm water returns through a valve, a strainer and a coupling into the evaporator, and cold water leaves past a sensor, a coupling, a flow switch and insulated pipe; gauge taps, vent and drain. Below, the water in the evaporator falls from 6 °C to freezing in about five seconds when the pump stops and the cooling does not', *b)

ALL = {'water-connections': water_connections, 'compressor': compressor, 'fcu': fcu, 'ahu-controls': ahu_controls, 'building': building, 'roof': roof, 'plant-room': plant_room, 'ahu': ahu, 'air-side': air_side, 'bms': bms, 'site-office': site_office, 'archive': archive, 'fins': fins}
if __name__ == '__main__':
    for k in (sys.argv[1:] or ALL):
        s = ALL[k](); open(os.path.join(OUT, k + '.svg'), 'w').write(s); print(k, len(s))
