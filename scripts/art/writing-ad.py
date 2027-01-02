"""Drawings for Class 11 English Core, writing-ad (CLAUDE.md §4c).
python3 scripts/art/writing-ad.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what the stranger wants to know."""
import importlib.util, os, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box


def bubble(x, y, w, s, gold=False):
    st = f'fill="{GOLD}" fill-opacity="0.5"' if gold else 'fill="none"'
    return f'<path d="M{x+8},{y}H{x+w-8}q8,0 8,8v8q0,8 -8,8H{x+22}l-9,8l1,-8H{x+8}q-8,0 -8,-8v-8q0,-8 8,-8z" {st} stroke-width="1.2"/>' + T(x+w/2, y+16.5, s, 'middle', 12)


def half():
    b = R(8, 8, 160, 118, 'open', 2) + T(88, 28, 'FOR SALE', 'middle', 12.5, True)
    for i, s in enumerate(('Beautiful harmonium', 'for sale. Interested', 'persons may contact', '98XXXXXX10.')): b += T(18, 50+i*19, s)
    b += R(182, 8, 160, 118, 'open', 2) + T(262, 28, 'FOR SALE', 'middle', 12.5, True)
    for i, s in enumerate(('3½ octaves · teak', '8 years old · tuned', '₹9,000, negotiable', 'Mysuru · Sun. 4–7 p.m.')): b += R(188, 36+i*20, 148, 17, 'gold', 2, 0) + T(194, 49+i*20, s)
    for x, y, w, s in ((8, 140, 74, 'How old?'), (88, 140, 80, 'How big?'), (8, 176, 74, 'Working?'), (88, 176, 80, 'How much?'), (8, 212, 74, 'Where?'), (88, 212, 80, 'When?')): b += bubble(x, y, w, s)
    b += bubble(190, 140, 144, 'May I come at five?', True) + T(262, 200, 'one question left:', 'middle') + T(262, 217, 'a useful one', 'middle')
    return svg(350, 250, 'Two advertisements for one harmonium. Under the vague one are six questions from callers. Under the one with facts there is one question: May I come at five?', b)


def parts():
    b = R(8, 8, 290, 200, 'open', 2, 1.8) + T(153, 32, 'FOR SALE', 'middle', 14, True)
    for y, s in ((62, 'For sale, a harmonium,'), (82, '3½ octaves, two sets of reeds, teak body,'), (100, 'eight years old, tuned last month, with cover.'), (130, 'Price ₹9,000, negotiable. Can be seen'), (148, 'on Sundays, 4–7 p.m.'), (178, 'Contact: Kavya Nair, 14 Lake View Road,'), (196, 'Mysuru. Ph. 98XXXXXX10')): b += T(20, y, s)
    for y, x in ((28, 200), (58, 150), (91, 284), (139, 250), (187, 250)): b += P(f'M{x},{y}H316', 1, ' stroke-dasharray="1 3"')
    return svg(350, 224, 'A finished advertisement in a box: the heading For Sale, an opening phrase, the details, price and viewing time, and the contact line', b)


def twins():
    b = T(79, 18, 'I have it', 'middle', 12.5, True) + T(271, 18, 'I need it', 'middle', 12.5, True)
    for i, (m, l, r) in enumerate((('work', ('SITUATION', 'VACANT'), ('SITUATION', 'WANTED')), ('a home', ('TO LET',), ('ACCOMMODATION', 'WANTED')), ('a thing', ('FOR SALE',), ('WANTED', 'TO BUY')), ('a lost thing', ('FOUND',), ('LOST',)))):
        y = 30 + i*56
        b += P(f'M140,{y+20}H210', 3.2, f' style="stroke:{GOLD}"')
        for x, ws in ((8, l), (210, r)):
            b += R(x, y, 132, 40, 'plain')
            for k, w in enumerate(ws): b += T(x+66, y+(25 if len(ws) == 1 else 17+k*15), w, 'middle', 11.5, True)
        b += T(175, y+13, m, 'middle', 11)
    return svg(350, 246, 'Four pairs of headings joined by gold lines: situation vacant and situation wanted, to let and accommodation wanted, for sale and wanted to buy, found and lost', b)


W = {'I': 8, 'have': 31, 'a': 10, 'flat': 23, 'which': 36, 'is': 12, 'on': 17, 'the': 21, 'first': 25, 'floor': 29, 'and': 24, 'it': 10, 'has': 22, 'two': 22, 'bedrooms.': 62, 'want': 29, 'to': 14, 'give': 26, 'rent.': 28}
def cut():
    lines = [['I/2', 'have/2', 'a/2', 'flat', 'which/2', 'is/2', 'on/3', 'the/3', 'first'], ['floor', 'and/2', 'it/2', 'has/2', 'two', 'bedrooms.', 'I/1', 'want/1'], ['to/1', 'give/1', 'it/1', 'on/1', 'rent./1']]
    b, st = '', {1: '', 2: '', 3: ''}
    for r, ln in enumerate(lines):
        x, y = 14, 30 + r*28
        for t in ln:
            w, _, k = t.partition('/')
            if not k: st[3] += R(x-3, y-15, W[w]+8, 21, 'gold', 3, 0) + T(x, y, w, z=13.5)
            b += T(x, y, w, z=13.5)
            if k: st[int(k)] += P(f'M{x-1},{y-4.5}h{W[w]+2}', 1.8)
            x += W[w] + 9
    b += R(14, 108, 300, 62, 'open', 2, 1.4)
    st[1] += T(164, 129, 'TO LET', 'middle', 14, True)
    out = ''.join(f'<g data-step="{k}">{v}</g>' for k, v in st.items())
    out += '<g data-step="4">' + R(54, 138, 220, 23, 'gold', 3, 0) + T(164, 154, 'First-floor, two-bedroom flat', 'middle', 14) + '</g>'
    return svg(330, 180, 'A sentence of twenty-two words. Step by step words are crossed out until only flat, first floor and two bedrooms remain, and the box below reads: To let, first-floor, two-bedroom flat', b + out)


def coach(x, y, w, s, kind='plain', link=True):
    b = R(x, y, w, 30, kind, 4) + T(x+w/2, y+20, s, 'middle', 12.5, kind == 'gold') + ''.join(f'<circle cx="{x+c:g}" cy="{y+35:g}" r="4.5" fill="none" stroke-width="1.3"/>' for c in (13, w-13))
    return b + (P(f'M{x+w},{y+24}h10', 2) if link else '')
def train():
    b = T(10, 18, 'what kind? short words in front', z=12) + coach(10, 28, 46, 'airy') + coach(66, 28, 78, 'first-floor') + coach(154, 28, 94, 'two-bedroom') + coach(258, 28, 62, 'FLAT', 'gold', False)
    b += P('M289,80V92H84V104M88,98l-4,7l-4,-7', 1.2, ' stroke-dasharray="3 3"')
    b += coach(40, 108, 98, 'with balcony') + coach(148, 108, 112, 'near Metro', link=False) + T(10, 168, 'with what? where? longer pieces behind', z=12)
    return svg(330, 178, 'A noun phrase as a train: the coaches airy, first-floor and two-bedroom stand before the gold engine Flat; the coaches with balcony and near Metro follow it', b)


def bag(x, y, gold):
    b = f'<path d="M{x+6},{y+22}q0,-10 10,-10h38q10,0 10,10v46q0,6 -6,6h-46q-6,0 -6,-6z" fill="currentColor" fill-opacity="0.12"/>' + P(f'M{x+24},{y+12}q0,-12 11,-12q11,0 11,12') + P(f'M{x+14},{y+44}h42v22h-42z', 1.2) + P(f'M{x+6},{y+32}h58', 1)
    if gold: b += f'<path d="M{x+56},{y+32}l10,16l-7,-1l-3,7l-4,-22z" fill="{GOLD}" stroke-width="1.2"/><circle cx="{x+56}" cy="{y+32}" r="3.5" fill="{GOLD}" stroke-width="1.2"/>'
    return b
def bags():
    b = ''.join(bag(x, 14, g) for x, g in ((28, False), (138, True), (248, False)))
    b += P('M28,104v8H318v-8', 1.2) + T(173, 130, '“a black school bag”: fits all three', 'middle', 12.5)
    b += P('M173,140v10m-4,-5l4,6l4,-6', 1.2) + T(173, 168, '“yellow ribbon on the strap”: fits one', 'middle', 12.5, True)
    return svg(346, 180, 'Three black school bags that look the same; the middle one has a gold ribbon', b)


def c_dog():
    b = ''
    for i, (a, c) in enumerate((('Has', 'Heading'), ('Our', 'Opening words'), ('Dog', 'Details'), ('Turned up?', 'Terms'), ('Call!', 'Contact'))): b += T(14, 30+i*24, a, z=13.5, b=True) + P(f'M96,{26+i*24}h18m-5,-4l5,4l-5,4', 1.2) + T(124, 30+i*24, c, z=13)
    return svg(240, 142, 'Has our dog turned up? Call! stands for heading, opening words, details, terms, contact', R(4, 6, 232, 130, 'open', 2, 1.8) + b)
def c_hyphen():
    b = box(10, 12, 220, 'The flat has two bedrooms.', 'plain', 13) + T(120, 58, 'two words, plural', 'middle', 11) + box(10, 72, 220, 'a two-bedroom flat', 'gold', 13, True) + T(120, 118, 'one joined word, no s', 'middle', 11)
    return svg(240, 128, 'The flat has two bedrooms, but: a two-bedroom flat, with a hyphen and no s', b)
def c_praise():
    b = T(60, 20, 'praise', 'middle', 12, True) + T(180, 20, 'facts', 'middle', 12, True)
    for i, (a, c) in enumerate((('beautiful', '8 years old'), ('excellent', 'tuned in May'), ('very cheap', '₹9,000'))): b += R(8, 30+i*32, 104, 26, 'gap') + T(60, 47.5+i*32, a, 'middle', 12.5) + box(124, 30+i*32, 108, c, 'gold', 12.5)
    return svg(240, 130, 'Empty dashed boxes of praise, beautiful, excellent, very cheap, beside gold boxes of facts, 8 years old, tuned in May, 9,000 rupees', b)
def c_found():
    b = R(8, 10, 224, 62, 'open', 2, 1.8) + T(120, 30, 'FOUND', 'middle', 13, True) + T(120, 52, 'a wallet, Platform 2, 3 May', 'middle', 12.5) + P('M8,88H232', 1, ' stroke-dasharray="4 3"') + box(28, 98, 184, 'colour? contents? you tell me', 'gold', 12)
    return svg(240, 134, 'A Found advertisement names a wallet, the place and the date. Below a dashed line, kept back: colour and contents', b)
def c_time():
    b = R(14, 40, 60, 34, 'u', 2) + R(74, 40, 121, 34, 'gold', 2) + R(195, 40, 31, 34, 'plain', 2)
    for x, n, s in ((44, '2', 'plan'), (134, '4', 'write'), (210, '1', 'check')): b += T(x, 62, n, 'middle', 15, True) + T(x, 94, s, 'middle', 12)
    return svg(240, 108, 'Seven minutes as a bar: two to plan, four to write, one to check', b + T(120, 26, 'seven minutes', 'middle', 12.5, True))


ALL = {'half': half, 'parts': parts, 'twins': twins, 'cut': cut, 'train': train, 'bags': bags, 'c-dog': c_dog, 'c-hyphen': c_hyphen, 'c-praise': c_praise, 'c-found': c_found, 'c-time': c_time}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in ALL.items(): open(f'{out}/{n}.svg', 'w').write(f())
