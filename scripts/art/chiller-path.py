#!/usr/bin/env python3
"""Drawings of the air-cooled chiller path (#/hvac/chiller): one thermometer climbed in six levels, Level 1 and its five steps.
Same helpers and classes as hvac-building.py. The two charts are plotted from R-134a properties worked out with CoolProp
(the lists below). Run: python3 scripts/art/chiller-path.py [id …] writes content/class-hvac/chiller/<id>.svg."""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('hb', os.path.join(HERE, 'hvac-building.py'))
hb = importlib.util.module_from_spec(_s); _s.loader.exec_module(hb)
n, R, D, C, E, T, box, P, arrow, fan, vfan, hatch, person, svg = hb.n, hb.R, hb.D, hb.C, hb.E, hb.T, hb.box, hb.P, hb.arrow, hb.fan, hb.vfan, hb.hatch, hb.person, hb.svg
OUT = os.path.join(HERE, '..', '..', 'content', 'class-hvac', 'chiller')
TEAL, GREEN, SAND, ORANGE, RED, PURPLE, BLUE = '#0E8A7E', '#3C8D4A', '#B07D12', '#C2571A', '#B8352A', '#7B56B5', '#2F7FC4'

def mini_chiller(x, y, w=150, h=44):
    s = box(x, y, w, h, 2) + ''.join(vfan(x + w * (k + .5) / 4, y - 2, w / 9.5) for k in range(4))
    s += D('M' + 'L'.join(f'{n(x + 6 + j * (w - 12) / 8)} {n(y + (5 if j % 2 == 0 else 24))}' for j in range(9)))
    return s + R(x + w * .25, y + h - 15, w * .5, 9, '', 4)

def path():
    X, H, y0 = 52, 62, 398
    rows = [  # id, colour, tube label, title, line
        ('level-1', TEAL, '25', '1 · Read the machine', 'a mild morning, first start'),
        ('level-2', GREEN, '35', '2 · Know every part', 'the catalogue’s rating day'),
        ('level-3', SAND, '46', '3 · Select it', 'Dubai’s design day'),
        ('level-4', ORANGE, '48.8', '4 · Run it', 'Al Ain’s design day'),
        ('level-5', RED, '52', '5 · Save it', 'the afternoon it trips'),
        ('level-6', PURPLE, '24', '6 · Defend it', 'the review room, all eyes on you')]
    glyph = {
        'level-1': lambda x, y: R(x - 15, y - 12, 30, 24, '', 7) + C(x + 15, y, 5, 'p') + C(x + 15, y, 5) + D(f'M{x-18} {y-3}l6 6M{x-12} {y-3}l-6 6') + D(f'M{x-6} {y+12}h10', 'cold fat') + D(f'M{x-6} {y-12}h10', 'warm fat'),
        'level-2': lambda x, y: fan(x, y, 15),
        'level-3': lambda x, y: R(x - 12, y - 16, 24, 32, 'p', 2) + R(x - 12, y - 16, 24, 32, 'w', 2) + R(x - 12, y - 16, 24, 32, '', 2) + D(f'M{x-7} {y-8}h14M{x-7} {y-1}h14', 'thin') + D(f'M{x-6} {y+8}l4 4 8-9'),
        'level-4': lambda x, y: R(x - 17, y - 13, 34, 26, 'p', 2) + R(x - 17, y - 13, 34, 26, '', 2) + D(f'M{x-13} {y+4}q4-14 8 0t8 0 8 0', 'warm') + D(f'M{x-13} {y+1}h26', 'dash'),
        'level-5': lambda x, y: C(x, y, 15, 'p') + C(x, y, 15) + D(f'M{x-9} {y+7}A12 12 0 1 1 {x+9} {y+7}', 'thin') + D(f'M{x} {y}L{x+9} {y-3}', 'warm fat') + C(x, y, 1.8, 'dot'),
        'level-6': lambda x, y: person(x - 10, y + 7, .9) + person(x + 10, y + 7, .9) + D(f'M{x-20} {y+7}h40M{x-15} {y+7}v8M{x+15} {y+7}v8') }
    b = []
    for i, (pid, col, deg, t, l) in enumerate(rows):
        y = y0 - (i + 1) * H - (14 if i == 5 else 0)
        s = ''
        if i < 5: s += R(X - 8, y, 16, H, 'w') + D(f'M{X+8} {n(y+H/2)}h9')
        else: s += D(f'M{X+17} {n(y+H/2)}h-17v{n(H/2+8)}', 'dash')
        s += T(X - 14 if i < 5 else X - 6, y + H / 2 + 4, f'{deg}°', 't', 'end') + T(80, y + H / 2 - 3, t) + T(80, y + H / 2 + 13, l, 's') + glyph[pid](322, y + H / 2)
        b.append(P(pid, col, (4, y + 3, 352, H - 6), s))
    top = y0 - 5 * H
    b.append(D(f'M{X-8} {y0}V{top}a8 8 0 0 1 16 0V{y0}'))
    b.append(C(X, y0 + 12, 15, 'p') + D(f'M{X-8} {y0}a15 15 0 1 0 16 0', ''))
    b.append(C(X, y0 + 12, 9, 'dot'))
    b.append(mini_chiller(140, 418) + D('M84 462H352') + ''.join(D(f'M{146+k*37} 410q-4-4 0-8t0-8', 'warm thin') for k in range(4)))
    return svg(360, 474, 'A thermometer beside one air-cooled chiller, climbed in six levels: 25, 35, 46, 48.8 and 52 degrees, then the review room', *b)

def level1():
    b = [D('M96 236H64V178M64 150V70H96M264 70H300V132M300 172V236H264')]
    b += [D('M296 210l4-7 4 7M296 104l4-7 4 7M60 104l4 7 4-7M60 208l4 7 4-7')]
    b += [D('M55 150L73 178M73 150L55 178M55 150H73M55 178H73'), C(300, 152, 20, 'p'), C(300, 152, 20), D('M290 143q12 9 0 18M310 143q-12 9 0 18', 'thin')]
    b += [T(330, 156, 'P', 's'), T(28, 168, 'valve', 's', 'middle')]
    # 1 heat in at the evaporator
    s = box(96, 220, 168, 32, 14) + D('M112 230h136M112 236h136M112 242h136', 'cold thin') + D('M114 294v-42M110 260l4-8 4 8', 'warm fat') + D('M246 252v42M242 286l4 8 4-8', 'cold fat')
    s += T(180, 272, '1 Follow the heat', 't', 'middle') + T(122, 292, '13° in', 's') + T(238, 292, '6° out', 's', 'end')
    b.append(P('two-loops', BLUE, (90, 214, 180, 84), s))
    # 5 the hot afternoon at the condenser
    s = box(96, 54, 168, 32, 3) + D('M' + 'L'.join(f'{104+j*19} {58 if j%2==0 else 82}' for j in range(9))) + ''.join(D(f'M{128+k*52} 50q-5-6 0-11t0-11', 'warm') for k in range(3))
    s += T(180, 20, '5 The hot afternoon', 't', 'middle') + C(40, 26, 11, 'sun') + D('M40 9v-5M40 43v5M23 26h-5M57 26h5M28 14l-4-4M52 14l4-4M28 38l-4 4M52 38l4 4', 'sunray')
    b.append(P('hot-afternoon', RED, (16, 2, 256, 88), s))
    # 2 the gauges
    s = ''
    for y, a in ((112, 20), (194, 200)):
        g = math.radians(a); s += D(f'M300 {y}h16') + C(330, y, 14, 'p') + C(330, y, 14, 'w') + C(330, y, 14) + D(f'M330 {y}l{n(10*math.cos(g))} {n(-10*math.sin(g))}') + C(330, y, 1.6, 'dot')
    s += T(286, 104, '2 Read', 't', 'end') + T(286, 118, 'a gauge', 't', 'end') + D('M289 110h9', 'lead')
    b.append(P('gauges', PURPLE, (230, 92, 126, 124), s))
    # 3 the chart in the middle
    s = R(124, 132, 90, 62, 'p', 3) + R(124, 132, 90, 62, '', 3) + D('M136 186q12-46 34-46 20 0 24 46') + D('M144 174h48l10-24h-52z', 'w') + D('M144 174h48l10-24h-52z', '') + T(169, 208, '3 The chart', 't', 'middle')
    b.append(P('ph-chart', TEAL, (118, 126, 102, 88), s))
    # 4 clamps on the pipes
    s = R(56, 92, 16, 14, 'p', 2) + R(56, 92, 16, 14, 'w', 2) + R(56, 92, 16, 14, '', 2) + D('M72 99h10') + T(86, 103, '4 Two', 't') + T(86, 117, 'thermometers', 't')
    b.append(P('two-readings', GREEN, (48, 90, 118, 34), s))
    b.append(R(292, 220, 16, 12, 'p', 2) + R(292, 220, 16, 12, '', 2))
    return svg(360, 304, 'The refrigerant loop of a chiller with five steps on it: follow the heat, read a gauge, the chart, two thermometers, the hot afternoon', *b)

def two_loops():
    k = .045; q, w = 1200 * k, 465 * k; x = 120
    b = [D('M20 258H340', ''), D('M40 258v-20h26v20M74 258v-32h30v32M112 258v-14h20v14', 'far')]
    b += [f'<g style="--c:{BLUE}">' + D(f'M{x} 256V150H{n(x+q)}V256z', 'w') + D(f'M{x} 256V150M{n(x+q)} 256V150') + '</g>']
    b += [f'<g style="--c:{PURPLE}">' + D(f'M330 {n(150+w)}H{n(x+q)}V150H330z', 'w') + D(f'M330 {n(150+w)}H{n(x+q)}M330 150H{n(x+q+w)}') + D(f'M318 {n(144+w/2)}l-10 {n(6)} 10 6') + '</g>']
    m = x + (q + w) / 2
    b += [f'<g style="--c:{ORANGE}">' + D(f'M{x} 150V62h-22L{n(m)} 18L{n(x+q+w+22)} 62h-22V150z', 'w') + D(f'M{x} 150V62h-22L{n(m)} 18L{n(x+q+w+22)} 62h-22V150') + '</g>']
    b += [D(f'M{x} 150H{n(x+q)}', 'dash'), D(f'M{n(x+q/2-6)} 212l6-9 6 9')]
    b += [T(110, 200, '1,200 kW', 't', 'end'), T(110, 215, 'out of the water', 's', 'end'), T(326, 194, '465 kW', 't', 'end'), T(326, 209, 'the compressors’ power', 's', 'end'), T(212, 100, '1,665 kW', 't'), T(212, 115, 'into the roof air', 's')]
    return svg(360, 270, 'Heat flow of one chiller: 1200 kW from the water and 465 kW of compressor power leave together as 1665 kW into the air', *b)

PT = [2.93, 3.5, 4.15, 4.88, 5.72, 6.65, 7.7, 8.87, 10.17, 11.6, 13.18, 14.92, 16.82, 18.9, 21.17]  # R-134a, bar absolute, 0–70 °C by 5
def gauges():
    X = lambda t: 44 + t * 4.2; Y = lambda p: 236 - p * 9.6
    b = [D(f'M44 20V236H346'), T(44, 12, 'bar, absolute', 's'), T(346, 266, 'temperature inside, °C', 's', 'end')]
    for p in (5, 10, 15, 20): b.append(D(f'M44 {n(Y(p))}H338', 'far') + T(38, Y(p) + 4, str(p), 's', 'end'))
    for t in (0, 10, 20, 30, 40, 50, 60, 70): b.append(D(f'M{n(X(t))} 236v4') + T(X(t), 252, str(t), 's', 'middle'))
    b.append(D('M' + 'L'.join(f'{n(X(i*5))} {n(Y(p))}' for i, p in enumerate(PT)), 'fat'))
    pts = [(4, 3.38, 'cold', 'boiling', 9, 14, ''), (25, 6.65, '', 'stopped, March', -9, -6, 'end'), (46, 11.9, '', 'stopped, June', -9, -6, 'end'), (60, 16.82, 'warm', 'condensing', -10, -6, 'end')]
    for t, p, c, l, dx, dy, a in pts: b.append(D(f'M44 {n(Y(p))}H{n(X(t))}V236', 'dash ' + c) + C(X(t), Y(p), 4.5, 'dot') + T(X(t) + dx, Y(p) + dy, l, 't', a))
    return svg(360, 272, 'Pressure against temperature for R-134a: one curve, with four points a chiller visits', *b)

DOME = [(2.01, 186.7, 392.7), (2.62, 196.0, 396.8), (3.38, 205.4, 400.9), (4.29, 215.0, 404.9), (5.37, 224.7, 408.7), (6.65, 234.5, 412.3), (8.15, 244.6, 415.8), (9.9, 254.9, 419.0), (11.9, 265.5, 421.9), (14.2, 276.3, 424.5), (16.82, 287.5, 426.6), (19.78, 299.1, 428.2), (23.13, 311.3, 429.0), (26.9, 324.3, 428.7), (31.14, 338.5, 426.6), (35.91, 355.2, 420.7), (38.15, 364.5, 415.1), (39.72, 373.3, 407.7), (40.59, 389.6, 389.6)]
HX = lambda h: 34 + (h - 180) * 1.05
PY = lambda p: 214 - (math.log(p) - math.log(2)) * 62
def chart():
    b = [D('M34 12V218H346'), T(40, 14, 'pressure', 's'), T(346, 234, 'heat carried by each kilogram, kJ/kg', 's', 'end')]
    for p in (3, 10, 20): b.append(D(f'M31 {n(PY(p))}h6') + T(28, PY(p) + 4, str(p), 's', 'end'))
    b.append(D('M' + 'L'.join(f'{n(HX(l))} {n(PY(p))}' for p, l, _ in DOME) + 'L' + 'L'.join(f'{n(HX(v))} {n(PY(p))}' for p, _, v in reversed(DOME)), 'thin'))
    return b
def cycle(h1, h2, h3, pe, pc, col, dash=''):
    d = f'M{n(HX(h1))} {n(PY(pe))}L{n(HX(h2))} {n(PY(pc))}H{n(HX(h3))}V{n(PY(pe))}z'
    return f'<g style="--c:{col}">' + D(d, 'w') + f'<path d="{d}" stroke="{col}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/></g>'

def ph_chart():
    b = chart(); pe, pc = 3.38, 16.82
    b.append(cycle(405.5, 454.4, 279.4, pe, pc, TEAL))
    for h, p, t, dx, dy in ((405.5, pe, '1', 6, 13), (454.4, pc, '2', 6, -5), (279.4, pc, '3', -12, -5), (279.4, pe, '4', -12, 12)): b.append(C(HX(h), PY(p), 3.4, 'dot') + T(HX(h) + dx, PY(p) + dy, t, 't'))
    b += [T((HX(279.4) + HX(405.5)) / 2, PY(pe) - 7, 'boils: +126', 't', 'middle'), T((HX(279.4) + HX(454.4)) / 2 - 6, PY(pc) - 7, 'condenses: −175', 't', 'middle')]
    b += [T(HX(434) + 6, PY(7.2), '+49', 't'), T(HX(279.4) - 6, PY(7.6), 'valve: 0', 't', 'end'), T(HX(214), PY(24), 'liquid', 's', 'middle'), T(HX(345), PY(7.6), 'boiling mix', 's', 'middle'), T(HX(458), PY(3.5), 'vapour', 's', 'middle')]
    return svg(360, 240, 'Pressure-enthalpy chart of R-134a with the cycle of a 46 degree day: boils, compressed, condenses, through the valve', *b)

def two_readings():
    def ladder(x, col, title, pr, sat, pipe, name, sup):
        y = lambda t: 128 - (t - (sat + pipe) / 2) * 13
        hi, lo = max(sat, pipe), min(sat, pipe)
        s = f'<g style="--c:{col}">' + D(f'M{x-22} {n(y(hi))}H{x+22}V{n(y(lo))}H{x-22}z', 'w') + '</g>'
        s += D(f'M{x-34} {n(y(sat))}H{x+34}', 'fat') + D(f'M{x-34} {n(y(pipe))}H{x+34}', 'fat ' + ('cold' if sup else 'warm'))
        s += D(f'M{x} {n(y(lo)-4)}V{n(y(hi)+4)}M{x-4} {n(y(hi)+10)}l4-6 4 6M{x-4} {n(y(lo)-10)}l4 6 4-6')
        s += T(x, 24, title, 't', 'middle') + T(x, 40, pr, 's', 'middle') + T(x + 28, 132, '5 K', 't')
        up = lambda t: y(t) - 8 if t == hi else y(t) + 18
        s += T(x, up(sat), f'boiling point {sat}°' if sup else f'condensing point {sat}°', 's', 'middle') + T(x, up(pipe), f'pipe {pipe}°', 't', 'middle')
        return s + T(x, 226, name, 't', 'middle')
    b = [ladder(94, BLUE, 'Leaving the evaporator', 'gauge 2.4 bar', 4, 9, 'Superheat', True), ladder(266, ORANGE, 'Leaving the condenser', 'gauge 15.8 bar', 60, 55, 'Subcooling', False), D('M180 60V230', 'far')]
    b += [T(94, 242, 'proof: no liquid leaves', 's', 'middle'), T(266, 242, 'proof: no vapour leaves', 's', 'middle')]
    return svg(360, 252, 'Two gaps read on a running chiller: superheat, the pipe 5 kelvin above the boiling point; subcooling, the pipe 5 kelvin below the condensing point', *b)

def hot():
    b = chart(); pe = 3.38
    b += [cycle(405.5, 458.6, 289.0, pe, 19.34, RED), cycle(405.5, 446.3, 262.4, pe, 12.85, BLUE, '5 3')]
    b += [T(HX(350), PY(19.34) - 7, '52 °C afternoon', 't', 'middle'), T(HX(345), PY(12.85) + 15, '35 °C rating day', 's', 'middle')]
    y = PY(pe)
    b += [D(f'M{n(HX(262.4))} {n(y+8)}H{n(HX(289))}M{n(HX(262.4))} {n(y+5)}v6M{n(HX(289))} {n(y+5)}v6', 'warm') + T(HX(292), y + 14, 'cooling lost', 's')]
    b += [D(f'M{n(HX(446.3))} {n(PY(19.34)-8)}H{n(HX(458.6))}M{n(HX(446.3))} {n(PY(19.34)-11)}v6M{n(HX(458.6))} {n(PY(19.34)-11)}v6', 'warm') + T(346, PY(19.34) - 18, 'more work', 's', 'end')]
    return svg(360, 240, 'Two cycles on the pressure-enthalpy chart: on a 52 degree afternoon the cooling side is shorter and the work side longer than on a 35 degree day', *b)

ALL = {'path': path, 'level-1': level1, 'two-loops': two_loops, 'gauges': gauges, 'ph-chart': ph_chart, 'two-readings': two_readings, 'hot-afternoon': hot}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in (sys.argv[1:] or ALL):
        s = ALL[k](); open(os.path.join(OUT, k + '.svg'), 'w').write(s); print(k, len(s), end='  ')
    print()
