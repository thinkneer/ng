"""Charts, drawings and the carried passage for Class 11 English Core, reading-case (CLAUDE.md §4c).
python3 scripts/art/reading-case.py <out folder> writes the notes figures, the card drawings and the charts of the questions as .svg.
Gold has one meaning: the part of a chart that holds the answer. Charts inside a passage carry no gold, as in an exam.
Every bar, point and slice is drawn from the numbers below; PASSAGE is used by notes.md and question 13."""
import importlib.util, math, os, re, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box, dot = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box, gg.dot

TITLE = 'Counting Stripes'
PASSAGE = [
 "How do you count an animal that does not want to be seen? Forest staff used to trace paw marks in the mud, and one busy tiger could easily be counted twice. For the count of 2006 India changed the method. Cameras were tied to trees in pairs, one on each side of a path. No two tigers wear the same stripes, so a picture of both sides works like a fingerprint.",
 "The count is repeated every four years, and Chart 1 gives the results. The line has never turned down. Yet the report of 2022 does not say that India has exactly 3,682 tigers. It says that the true number probably lies between 3,167 and 3,925. Cameras had photographed 3,080 different animals. The rest were worked out for forests where no camera stood.",
 "The line deserves a second look. In 2018 there were cameras at more than 26,000 places; in 2022, at more than 32,000. A wider net brings up more fish, even from a lake where the fish have not increased. So a part of the rise may belong to the counters and not to the tigers. The chart alone cannot tell us how large that part is.",
 "Nor have the tigers spread evenly. Four states, shown in Table 1, hold nearly two thirds of them. In a few others the cameras found a single tiger, or none. A tiger needs deer to eat, cover to hide in, and a safe path from one forest to the next. The question for the coming years is not only how many. It is where, and whether they can reach one another.",
]
YEARS = [2006, 2010, 2014, 2018, 2022]; TIGERS = [1411, 1706, 2226, 2967, 3682]
STATES = [('Madhya Pradesh', 526, 785), ('Karnataka', 524, 563), ('Uttarakhand', 442, 560), ('Maharashtra', 312, 444)]
SNOW = [('Southwark', 40046, 1263), ('Lambeth', 26107, 98), ('Rest of London', 256423, 1422)]
CENSUS = [1951, 1961, 1971, 1981, 1991, 2001, 2011]; MEN = [27, 40, 46, 56, 64, 75, 82]; WOMEN = [9, 15, 22, 30, 39, 54, 65]
MONTHS = ['Apr', 'May', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; LOANS = [60, 25, 65, 130, 180, 185, 190, 95]
def wc(s): return len([w for w in s.split() if re.search(r'\w', w)])
def n(v): return f'{v:,}'


def frame(w, h, top, step, x0=42, y0=22, y1=None, unit='', fmt=n, base=0):
    """grid and y axis; returns body and the function value → y"""
    y1 = y1 or h-34; f = lambda v: y1-(v-base)/(top-base)*(y1-y0); b = ''; v = base
    while v <= top:
        b += P(f'M{x0},{f(v):.1f}H{w-10}', .7, ' stroke-opacity="0.28"') + T(x0-5, f(v)+4, fmt(v), 'end', 11); v += step
    return b + P(f'M{x0},{y0}V{y1}H{w-10}', 1.3) + (T(4, 12, unit, z=11) if unit else ''), f
def linechart(xs, sets, top, step, unit, label, h=210, vals=True, w=350, gold=None):
    b, f = frame(w, h, top, step, unit=unit); gx = lambda i: 62+i*(w-62-34)/(len(xs)-1)
    for i, x in enumerate(xs): b += T(gx(i), h-18, x, 'middle', 11)
    for k, (name, ys, up) in enumerate(sets):
        b += P('M'+'L'.join(f'{gx(i):.1f},{f(y):.1f}' for i, y in enumerate(ys)), 2.2, ' stroke-dasharray="6 4"' if k else ' class="u"')
        for i, y in enumerate(ys):
            b += f'<circle cx="{gx(i):.1f}" cy="{f(y):.1f}" r="4" ' + (f'fill="{GOLD}"' if gold and i in gold else 'class="uf" fill="currentColor"' if not k else 'fill="currentColor"') + ' stroke-width="1.1"/>'
            if vals: b += T(gx(i)+(13 if not up and not i else 0), f(y)+(-10 if up else 12 if not i else 18), n(y), 'middle', 11)
    return svg(w, h, label, b)
def tiger_line(): return linechart(YEARS, [('', TIGERS, 1)], 4400, 1000, 'tigers', 'Line graph of the estimated number of tigers in India: 1,411 in 2006, 1,706 in 2010, 2,226 in 2014, 2,967 in 2018 and 3,682 in 2022')
def literacy():
    s = linechart(CENSUS, [('m', MEN, 1), ('w', WOMEN, 0)], 100, 20, 'per cent', 'Line graph of literacy in India by census, men and women. Men: 27, 40, 46, 56, 64, 75, 82. Women: 9, 15, 22, 30, 39, 54, 65', 236)
    return s.replace('</svg>', T(66, 60, 'men (solid line)', z=12, b=True) + T(338, 184, 'women (dashed line)', 'end', 12, True) + '</svg>')
def library():
    b, f = frame(350, 210, 220, 50, unit='books')
    for i, (m, v) in enumerate(zip(MONTHS, LOANS)):
        x = 52+i*36; b += R(x, f(v), 24, f(0)-f(v), 'u', 1, 1) + T(x+12, f(v)-5, v, 'middle', 11) + T(x+12, 192, m, 'middle', 11)
    return svg(350, 210, 'Bar chart of books borrowed in each month: April 60, May 25, July 65, August 130, September 180, October 185, November 190, December 95', b)


def pie(parts, label, r=78, cx=100, w=350, h=180, key=196):
    a = -math.pi/2; b = ''; tot = sum(v for _, v, _ in parts); cy = h/2
    sty = ['class="uf" fill="currentColor" fill-opacity="0.75"', 'fill="currentColor" fill-opacity="0.32"', 'class="uf" fill="currentColor" fill-opacity="0.28"', 'fill="currentColor" fill-opacity="0.08"']
    for i, (name, v, s) in enumerate(parts):
        e = a+2*math.pi*v/tot; big = 1 if e-a > math.pi else 0
        b += f'<path d="M{cx},{cy}L{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}A{r},{r} 0 {big} 1 {cx+r*math.cos(e):.1f},{cy+r*math.sin(e):.1f}z" {sty[i]} stroke-width="1.2"/>'
        y = cy-36+i*26; b += f'<rect x="{key}" y="{y-11:g}" width="14" height="14" rx="2" {sty[i]} stroke-width="1"/>' + T(key+22, y, f'{name}: {v}%', z=12.5); a = e
    return svg(w, h, label, b)
BLOOD = [('O', 37, 0), ('B', 32, 0), ('A', 22, 0), ('AB', 9, 0)]
ROAD = [('school bus', 45, 0), ('bicycle', 20, 0), ('on foot', 15, 0), ('car or scooter', 20, 0)]
def blood(): return pie(BLOOD, 'Pie chart of blood groups of 200 donors: O 37 per cent, B 32, A 22, AB 9')
def road(): return pie(ROAD, 'Pie chart of how 120 students came to school: school bus 45 per cent, bicycle 20, on foot 15, car or scooter 20', key=190)


def edges():
    b = R(46, 2, 244, 25, 'gold', 4) + T(168, 19, 'Chart 1: Tigers in India, 2006 to 2022', 'middle', 12, True)
    f0 = lambda v: 176-(v/4000)*116
    b += R(4, 28, 50, 20, 'gold', 4) + T(29, 42, 'tigers', 'middle', 11.5)
    for v in (0, 2000, 4000): b += P(f'M58,{f0(v):.1f}H300', .7, ' stroke-opacity="0.28"') + T(50, f0(v)+4, n(v), 'end', 11)
    b += f'<circle cx="38" cy="176" r="13" fill="{GOLD}" fill-opacity="0.5" stroke-width="1.1"/>' + T(38, 180, '0', 'middle', 11.5, True) + P('M58,60V176H300', 1.3)
    b = b.replace(T(50, 180, '0', 'end', 11), '')
    gx = lambda i: 82+i*48
    b += P('M'+'L'.join(f'{gx(i)},{f0(y):.1f}' for i, y in enumerate(TIGERS)), 2, ' class="u" stroke-opacity="0.6"')
    b += R(62, 184, 234, 20, 'gold', 4)
    for i, y in enumerate(YEARS): b += T(gx(i), 198, y, 'middle', 11.5)
    b += R(14, 214, 292, 36, 'gold', 4) + T(22, 229, 'Each point is an estimate, the middle of a range.', z=11) + T(22, 244, 'Source: Status of Tigers reports.', z=11)
    return svg(350, 256, 'Chart 1 with its edges in gold: the title, the unit, the zero where the scale begins, the years, and the note under the chart', b)


def shapes():
    b = ''
    def cell(x, y, a, c): return R(x, y, 158, 104, 'open', 4, 1.1) + T(x+79, y+80, a, 'middle', 13, True) + T(x+79, y+96, c, 'middle', 11.5)
    b += cell(10, 8, 'line graph', 'how did it change?') + P('M34,64L62,52L90,56L118,34L146,22', 2.2, ' class="u"') + P('M26,16V68H152', 1.2)
    b += cell(182, 8, 'bar chart', 'which is more?') + P('M198,16V68H324', 1.2) + ''.join(R(210+i*38, 68-h, 24, h, 'gold' if i == 1 else 'u', 1, 1) for i, h in enumerate((26, 46, 34)))
    b += cell(10, 122, 'pie chart', 'what share of the whole?') + '<circle cx="89" cy="158" r="28" fill="none" stroke-width="1.3"/>' + f'<path d="M89,158V130A28,28 0 0 1 115.6,166.7z" fill="{GOLD}" fill-opacity="0.6" stroke-width="1.2"/>' + P('M89,158L66,174', 1.2)
    b += cell(182, 122, 'table', 'exactly how much?') + ''.join(R(206+c*38, 132+r*18, 38, 18, 'gold' if (r, c) == (2, 1) else 'plain' if r == 0 or c == 0 else 'open', 0, 1) for r in range(3) for c in range(3))
    return svg(350, 234, 'Four small frames: a line graph shows change, a bar chart compares, a pie chart shows shares of a whole, a table gives exact values', b)


def verbs():
    it = [('rises steadily', 'M0,42L70,8'), ('shoots up', 'M0,42L36,38L50,6L70,2'), ('levels off', 'M0,42L32,12L70,10'), ('reaches a peak', 'M0,40L36,4L70,38'), ('dips, recovers', 'M0,12L34,40L70,8'), ('fluctuates', 'M0,28L12,10L24,36L38,8L52,34L70,14')]
    b = ''
    for i, (s, d) in enumerate(it):
        x = 14+(i % 3)*112; y = 12+(i//3)*92
        b += P(f'M{x+4},{y-4}V{y+50}H{x+92}', 1, ' stroke-opacity="0.45"') + f'<g transform="translate({x+12},{y})">' + P(d, 2.6, ' class="u"') + '</g>' + T(x+49, y+68, s, 'middle', 12.5, True)
    b += dot(62, 108, 5)
    return svg(350, 190, 'Six small lines and their names: rises steadily, shoots up, levels off, reaches a peak, dips and recovers, fluctuates', b)


def more():
    b = ''
    for j, (x, (s, a, c)) in enumerate(((40, STATES[0]), (212, STATES[1]))):
        k = .155; y = 150
        b += R(x, y-a*k, 36, a*k, 'u', 1) + R(x+48, y-a*k, 36, a*k, 'u', 1) + R(x+48, y-c*k, 36, (c-a)*k, 'gold', 1)
        b += T(x+18, y-a*k-6, a, 'middle', 12) + T(x+66, y-c*k-6, c, 'middle', 12) + T(x+18, 166, 2018, 'middle', 11) + T(x+66, 166, 2022, 'middle', 11)
        b += T(x+90, y-(a+c)/2*k+4, f'+{c-a}', z=14, b=True) + T(x+42, 188, s, 'middle', 13, True) + T(x+42, 205, f'about {round((c-a)/a*100)}% more', 'middle', 12)
    b += P('M14,150H336', 1.3)
    return svg(350, 214, 'Bars for two states in 2018 and 2022. Madhya Pradesh 526 to 785, a rise of 259 or 49 per cent. Karnataka 524 to 563, a rise of 39 or 7 per cent', b)


def outof():
    rate = [d/h*10000 for _, h, d in SNOW]; b = ''
    for x, head, vals, top, sub in ((10, 'deaths', [d for *_, d in SNOW], 1500, 'who has most?'), (182, 'deaths for every', rate, 330, '10,000 houses')):
        b += T(x+79, 16, head, 'middle', 12.5, True) + T(x+79, 32, sub, 'middle', 12.5, x > 100) + P(f'M{x},152H{x+158}', 1.3)
        m = max(vals)
        for i, v in enumerate(vals):
            h = v/top*92; X = x+10+i*52
            b += R(X, 152-h, 34, h, 'gold' if v == m else 'u', 1) + T(X+17, 152-h-5, n(round(v)), 'middle', 12)
        for i, s in enumerate((('South-', 'wark'), ('Lam-', 'beth'), ('rest of', 'London'))): b += T(x+27+i*52, 168, s[0], 'middle', 11) + T(x+27+i*52, 181, s[1], 'middle', 11)
    return svg(350, 188, 'The same facts twice. By number of deaths the rest of London is highest with 1,422. By deaths for every 10,000 houses Southwark is far highest with 315, against 38 and 55', b)


def ruler():
    X = lambda v: 24+(v-3000)/1000*302; b = P(f'M{X(3000)},96H{X(4000)}', 1.4)
    for v in range(3000, 4001, 250): b += P(f'M{X(v):.1f},91v10', 1.2) + T(X(v), 116, n(v), 'middle', 11)
    b += f'<rect x="{X(3167):.1f}" y="66" width="{X(3925)-X(3167):.1f}" height="16" rx="8" fill="{GOLD}" fill-opacity="0.5" stroke-width="1.2"/>'
    b += P(f'M{X(3682):.1f},62v24', 3) + T(X(3682), 54, '3,682', 'middle', 13, True) + T(X(3682), 38, 'the middle', 'middle', 11.5)
    b += T(X(3167)+4, 54, 'from 3,167', z=12) + T(X(3925)+4, 54, 'to 3,925', 'end', 12).replace(f'x="{X(3925)+4:g}"', 'x="344"')
    b += P(f'M{X(3080):.1f},124v18', 1.4) + T(X(3080)-20, 156, '3,080 tigers were really photographed', z=12)
    return svg(350, 166, 'A number line from 3,000 to 4,000. A gold bar runs from 3,167 to 3,925 with a mark at 3,682. Below it, 3,080 tigers were really photographed', b)


def push():
    b = ''
    for x, base, top, head in ((10, 0, 4000, 'scale from 0'), (182, 2800, 3800, 'scale from 2,800')):
        f = lambda v: 156-(v-base)/(top-base)*112
        b += T(x+86, 18, head, 'middle', 13, True) + P(f'M{x+42},36V156H{x+158}', 1.3) + T(x+37, 160, n(base), 'end', 11, True) + T(x+37, 48, n(top), 'end', 11)
        for i, (yr, v) in enumerate(((2018, 2967), (2022, 3682))): b += R(x+56+i*50, f(v), 34, 156-f(v), 'u', 1) + T(x+73+i*50, f(v)-5, n(v), 'middle', 11) + T(x+73+i*50, 172, yr, 'middle', 11)
        b += f'<circle cx="{x+(22 if base else 34)}" cy="156" r="{18 if base else 11}" fill="{GOLD}" fill-opacity="0.35" stroke-width="1"/>'
    return svg(350, 184, 'The same two numbers, 2,967 and 3,682, as bars. With a scale from 0 the second bar is a quarter taller. With a scale from 2,800 it looks five times as tall', b)


def block(x, a, c, name, gold):
    f = lambda v: 128-v*1.35
    return P(f'M{x},128h132', 1.3) + R(x+18, f(a), 38, a*1.35, 'u', 1) + R(x+76, f(c), 38, c*1.35, 'gold' if gold else 'u', 1) + T(x+37, f(a)-5, a, 'middle', 12.5) + T(x+95, f(c)-5, c, 'middle', 12.5) + T(x+37, 143, 'before', 'middle', 11.5) + T(x+95, 143, 'after', 'middle', 11.5) + T(x+66, 20, name, 'middle', 13, True)
def link():
    b = '<g data-step="1">' + block(14, 60, 24, 'Block A: cooler mended', True) + '</g>'
    b += '<g data-step="2">' + T(176, 168, 'Or did the days simply get cooler?', 'middle', 13) + '</g>'
    b += '<g data-step="3">' + block(200, 58, 52, 'Block B: not mended', False) + '</g>'
    b += '<g data-step="4">' + T(176, 194, 'A fell by 36, B by 6: about 30 is the cooler’s share', 'middle', 12.5, True) + '</g>'
    return svg(350, 204, 'Bottles in the bins each day. Block A, where the cooler was mended: 60 before, 24 after. Block B, where it was not: 58 before, 52 after', b)


def clock():
    seg = [(2, 'edges', 'gold'), (4, 'read', 'plain'), (2, 'ask', 'u'), (8, 'answer', 'gold'), (2, 'check', 'u')]; k = 17; x = 20; b = ''
    for m, s, c in seg: b += R(x, 26, m*k, 34, c, 0) + T(x+m*k/2, 48, m, 'middle', 14, True) + T(x+m*k/2, 78, s, 'middle', 11.5); x += m*k
    return svg(350, 92, 'Eighteen minutes as a bar: edges 2, read 4, ask 2, answer 8, check 2', b + T(20, 16, 'minutes', z=12))


# card drawings (240 wide)
def c_edges():
    b = R(40, 8, 176, 18, 'gold', 4) + R(8, 34, 34, 16, 'gold', 4) + P('M50,34V104H216', 1.3) + P('M64,92L100,82L136,66L172,54L206,38', 2.2, ' class="u"') + R(54, 110, 158, 16, 'gold', 4) + R(20, 134, 196, 14, 'gold', 4) + f'<circle cx="34" cy="104" r="10" fill="{GOLD}" fill-opacity="0.5" stroke-width="1"/>' + T(34, 108, 0, 'middle', 11)
    return svg(240, 156, 'A chart with its title, unit, zero, axis and note in gold', b)
def c_out():
    b = ''.join(f'<circle cx="{30+(i%10)*13}" cy="{24+(i//10)*13}" r="4.4" ' + (f'fill="{GOLD}"' if i < 8 else 'fill="currentColor" fill-opacity="0.14"') + ' stroke-width="0.8"/>' for i in range(40)) + ''.join(f'<circle cx="{186+(i%3)*13}" cy="{24+(i//3)*13}" r="4.4" ' + (f'fill="{GOLD}"' if i < 6 else 'fill="currentColor" fill-opacity="0.14"') + ' stroke-width="0.8"/>' for i in range(9))
    b += T(88, 92, '8 out of 40', 'middle', 13, True) + T(200, 92, '6 out of 9', 'middle', 13, True) + T(88, 110, 'one in five', 'middle', 12) + T(200, 110, 'two in three', 'middle', 12)
    return svg(240, 118, 'Forty dots with eight in gold, and nine dots with six in gold', b)
def c_cor():
    b = ''
    for i, (s, d) in enumerate((('chance', 'try again'), ('other cause', 'a third thing'), ('reversed', 'B leads to A'))): y = 12+i*40; b += R(14, y, 30, 30, 'gold', 15) + T(29, y+21, 'COR'[i], 'middle', 15, True) + T(56, y+14, s, z=14, b=True) + T(56, y+29, d, z=12)
    return svg(240, 134, 'Three letters C, O, R: chance, other cause, reversed', b)
def c_say():
    b = T(120, 26, 'Madhya Pradesh rose', 'middle', 14) + R(36, 38, 168, 26, 'gold') + T(120, 56, 'by 259 tigers (49%),', 'middle', 14, True) + T(120, 86, 'Karnataka by only 39.', 'middle', 14) + T(120, 112, 'name · number + unit · compared', 'middle', 11.5)
    return svg(240, 122, 'A full answer: name, number with its unit, comparison', b)
def c_slow():
    b = P('M24,12V96H226', 1.2)
    for i, v in enumerate((295, 520, 741, 715)): h = v/741*62; b += R(40+i*46, 96-h, 30, h, 'gold' if i == 3 else 'u', 1) + T(55+i*46, 91-h, f'+{v}', 'middle', 12)
    return svg(240, 122, 'Four bars for the tigers added in each four years: 295, 520, 741 and 715', b + T(126, 114, 'tigers added in four years', 'middle', 12))
def c_push():
    b = ''
    for x, h1, h2, s in ((20, 44, 55, 'from 0'), (132, 13, 69, 'from 2,800')): b += P(f'M{x},12V90H{x+92}', 1.3) + R(x+14, 90-h1, 26, h1, 'u', 1) + R(x+54, 90-h2, 26, h2, 'u', 1) + T(x+46, 108, s, 'middle', 13, True)
    return svg(240, 116, 'The same two numbers on two scales: nearly equal bars, and very unequal bars', b)


ALL = {'rc-tigers': tiger_line, 'rc-edges': edges, 'rc-shapes': shapes, 'rc-verbs': verbs, 'rc-more': more, 'rc-outof': outof, 'rc-ruler': ruler, 'rc-push': push, 'rc-link': link, 'rc-clock': clock,
 'q-literacy': literacy, 'q-library': library, 'q-blood': blood, 'q-road': road, 'c-edges': c_edges, 'c-out': c_out, 'c-cor': c_cor, 'c-say': c_say, 'c-slow': c_slow, 'c-push': c_push}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): open(f'{out}/{k}.svg', 'w').write(f())
    print([wc(p) for p in PASSAGE], sum(map(wc, PASSAGE)))
    print([round(d/h*1e4, 1) for _, h, d in SNOW], [round((b-a)/a*100, 1) for a, b in zip(TIGERS, TIGERS[1:])], sum(s[2] for s in STATES)/3682, sum(s[1] for s in STATES)/2967)
