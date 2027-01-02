"""Drawings, the model talk and the model discussion for Class 11 English Core, skills-speaking (CLAUDE.md §4c).
python3 scripts/art/skills-speaking.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: what one speaker gives and the other picks up (in `roko`, the pause that does the work)."""
import importlib.util, os, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, dot = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.dot
U = 'class="u"'


def gap():
    """to scale: 1 second = 150 units; partner stops at x = 200"""
    s = 150; end = 200; g = end+.2*s; pl = g-.6*s
    b = T(14, 22, 'your partner', b=True) + R(14, 30, end-14, 26, 'plain', 5) + T(100, 47.5, 'talking', 'middle', 12.5)
    b += T(336, 22, 'you', 'end', b=True) + R(g, 30, 336-g, 26, 'u', 5) + T((g+336)/2, 47.5, 'answering', 'middle', 12.5)
    b += P(f'M{end},62V150M{g},62V150', 1, ' stroke-dasharray="2 4" stroke-opacity="0.6"')
    b += P(f'M{end},76H{g}', 3) + T((end+g)/2, 168, '0.2 s', 'middle', 13, True) + T((end+g)/2, 184, 'the gap', 'middle', 12)
    b += R(pl, 96, g-pl, 26, 'gold', 5) + T((pl+g)/2, 113.5, '0.6 s', 'middle', 13, True) + T(pl-6, 107, 'finding your', 'end', 12) + T(pl-6, 121, 'first word', 'end', 12)
    b += P(f'M{pl},90V62m-4,6l4,-6l4,6', 1.3)
    return svg(350, 194, 'A line of time. Your partner stops, and a fifth of a second later you begin. Finding the first word takes six tenths of a second, so it must begin while your partner is still talking', b)


def threads():
    b = T(14, 18, 'Your partner says', z=12)
    b += R(10, 28, 82, 28, 'gold', 5) + T(51, 46.5, 'Every June', 'middle', 12.5, True) + T(100, 46.5, 'my grandmother makes', z=12.5)
    b += R(100, 64, 102, 28, 'gold', 5) + T(151, 82.5, 'mango pickle', 'middle', 12.5, True) + R(210, 64, 114, 28, 'gold', 5) + T(267, 82.5, 'on our terrace.', 'middle', 12.5, True)
    for x, y0, y1 in ((38, 60, 122), (151, 96, 152), (290, 96, 182)): b += P(f'M{x},{y0}V{y1}m-4,-7l4,7l4,-7', 1.3)
    b += T(12, 140, 'Why June?', z=12.5, b=True) + T(151, 170, 'Has she taught you?', 'middle', 12.5, True) + T(338, 200, 'Who guards it from the monkeys?', 'end', 12.5, True)
    return svg(350, 212, 'The sentence Every June my grandmother makes mango pickle on our terrace. Three gold parts each lead to a question: Why June? Has she taught you? Who guards it from the monkeys?', b)


def handle():
    b = T(14, 18, '“Do you play cricket?”', z=13, b=True)
    b += R(14, 30, 60, 30, 'plain', 5) + T(44, 50, '“Yes.”', 'middle', 13) + P('M84,24V66', 4) + T(96, 50, 'nothing to hold', z=12.5)
    b += R(14, 84, 322, 58, 'plain', 5) + T(24, 106, '“Yes, in', z=13) + R(70, 91, 62, 22, 'gold', 4) + T(101, 106.5, 'our lane,', 'middle', 13, True) + T(139, 106, 'with a plastic bat.', z=13)
    b += R(21, 116, 60, 22, 'gold', 4) + T(51, 131.5, 'My aunt', 'middle', 13, True) + T(87, 131, 'is the umpire.”', z=13)
    b += P('M101,146V160M51,146V176', 1.3) + T(110, 164, 'In the lane? What about the windows?', z=12) + T(60, 182, 'Is she fair to you?', z=12)
    return svg(350, 196, 'One question, two answers. The answer Yes ends at a wall. The longer answer holds two gold parts, our lane and my aunt, and each leads to another question', b)


def _gate(x, y, down):
    b = P(f'M{x-8},{y+44}H{x+112}', 1.2) + R(x, y, 10, 44, 'plain', 2)
    b += f'<path d="M{x+5},{y+12}' + (f'H{x+104}' if down else f'L{x+56},{y-34}') + '" stroke-width="5"/>'
    b += P(f'M{x-6},{y+12}h10', 7)
    cx = x+74; cy = y+33
    bike = f'<circle cx="{cx-13}" cy="{cy}" r="10" {U} stroke-width="1.6"/><circle cx="{cx+17}" cy="{cy}" r="10" {U} stroke-width="1.6"/>' + f'<path d="M{cx-13},{cy}l9,-14h16l5,14M{cx-4},{cy-14}l6,14l10,-14M{cx-8},{cy-16}h9M{cx+12},{cy-14}l-2,-6h7" {U} stroke-width="1.6"/>'
    return b + bike


def roko():
    def line(y, a, c, mean, d, xg):
        b = T(14, y, a, z=16, b=True) + R(xg, y-17, 9, 24, 'gold', 2) + T(xg+17, y, c, z=16, b=True) + T(14, y+24, mean, z=12.5)
        return b + _gate(222, y-12, d)
    b = line(44, 'Roko,', 'mat jaane do', 'Stop them, don’t let them go.', True, 64)
    b += line(144, 'Roko mat,', 'jaane do', 'Don’t stop them, let them go.', False, 96)
    return svg(350, 186, 'Four Hindi words said twice. With the pause after roko a gate is down in front of a bicycle. With the pause after mat the gate is up', b)


def stapler():
    b = '<path d="M30,92H150q8,0 8,8v6H30q-6,0 -6,-7t6,-7z" fill="currentColor" fill-opacity="0.08"/>' + '<path d="M34,88q-8,-4 -6,-14q2,-10 14,-9L150,44q10,-1 12,8q1,8 -8,11L44,88z" fill="#E0B400" fill-opacity="0.45"/>' + P('M40,92V86M146,62V74', 1.5)
    b += P('M150,74v10m-4,-4l4,4l4,-4', 1.3) + R(176, 84, 60, 8, 'plain', 1, 1) + P('M196,84v-4h20v4', 2)
    b += T(206, 72, '?', 'middle', 20, True)
    for i, (k, s) in enumerate((('kind', 'It’s a small tool on a desk.'), ('use', 'You press it to join papers.'), ('like', 'It bites them, with a bit of wire.'))):
        y = 134+i*22; b += T(66, y, k, 'end', 12.5, True) + T(78, y, s, z=12.5)
    b = f'<g transform="translate(0,-34)">{b}</g>'
    return svg(350, 158, 'A stapler joining two sheets of paper, its name replaced by a question mark. Below, three ways to describe it: what kind of thing it is, what it is for, what it is like', b)


def two():
    x0, s = 15, 320/120
    def seg(a, e, t, k, lab): return R(x0+a*s, 62, (e-a)*s-2, 30, k, 4) + T(x0+(a+e)/2*s, 81.5, lab, 'middle', 12, True)
    b = P(f'M{x0},100H335', 1.2) + ''.join(P(f'M{x0+t*s},96v8', 1.2) + T(x0+t*s, 118, str(t), 'middle', 11.5) for t in (0, 30, 60, 90, 120)) + T(175, 134, 'seconds', 'middle', 11.5)
    b += '<g data-step="1">' + seg(0, 15, 0, 'plain', 'say it') + '</g>'
    b += '<g data-step="2">' + seg(15, 60, 0, 'u', 'two ideas') + P('M75,56C84,36 156,36 166,56', 1.3) + T(120, 34, 'one from each', 'middle', 12) + '</g>'
    b += '<g data-step="3">' + seg(60, 100, 0, 'plain', 'weigh') + P('M228,26V50M210,32H246M210,32l-7,13h14zM246,32l-7,13h14z', 1.3) + '</g>'
    b += '<g data-step="4">' + seg(100, 120, 0, 'gold', 'one') + P('M308,40v14m-4,-4l4,4l4,-4', 1.4) + T(308, 34, 'and why', 'middle', 12) + '</g>'
    return svg(350, 144, 'Two minutes as a strip of 120 seconds: say the problem, two ideas, weigh them, one choice and the reason', b)


DISC = [('Zoya', 'I looked in the bin on Tuesday, and it was mostly rice. So perhaps the plates are simply too full.', None),
        ('Arjun', 'Too full, yes, and we can’t ask for less. What about a half plate, at half the price?', 'too full'),
        ('Zoya', 'Half the price is fair to us. Would the canteen lose money?', 'half price'),
        ('Arjun', 'A little money, perhaps. But it pays for the rice in the bin as well. Did you have another idea?', 'money'),
        ('Zoya', 'Another one, yes: a poster, with the weight of the bin every day. We would all try to beat yesterday’s number.', 'another'),
        ('Arjun', 'I like the number. I’m not so sure about the poster, because nobody reads the ones we have. Could it go on the menu board?', 'the number'),
        ('Zoya', 'The menu board, where we all look. That’s better than mine. So which do we choose?', 'menu board'),
        ('Arjun', 'I’d choose the half plate. It stops the waste before it starts, and the number will show whether it works.', 'choose'),
        ('Zoya', 'Agreed: the half plate first, and the number to test it.', 'half plate')]
def talkmap():
    h = 33; b = T(70, 18, 'Zoya', 'middle', 13, True) + T(280, 18, 'Arjun', 'middle', 13, True) + P('M70,26V318M280,26V318', 1, ' stroke-opacity="0.35"')
    for i, (w, s, p) in enumerate(DISC):
        y = 40+i*h; x = 70 if w == 'Zoya' else 280
        if p:
            px = 350-x; d = 1 if x > px else -1
            ln = len(p)*6.9+14; xa, ya, xb, yb = px+d*12, y-h+3, x-d*14, y-3; yy = lambda q: ya+(yb-ya)*(q-xa)/(xb-xa)
            q1, q2 = 175-d*(ln/2+3), 175+d*(ln/2+3)
            b += P(f'M{xa},{ya}L{q1:.1f},{yy(q1):.1f}M{q2:.1f},{yy(q2):.1f}L{xb},{yb}m{-d*8},-5l{d*8},5l{-d*9},3', 1.3)
            b += R(175-ln/2, y-h/2-11, ln, 21, 'gold', 4, 1) + T(175, y-h/2+4, p, 'middle', 12, True)
        b += f'<circle cx="{x}" cy="{y}" r="11" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1.3"/>' + T(x, y+4.5, str(i+1), 'middle', 12.5, True)
    return svg(350, 326, 'Nine turns between Zoya and Arjun. Between each turn and the next, a gold label shows the words that were picked up: too full, half price, money, another, the number, menu board, choose, half plate', b)


def c_two():
    b = ''
    for i, (a, s) in enumerate((('T', 'two ideas, one from each'), ('W', 'weigh them: cost, people, time'), ('O', 'one choice, and why'))):
        y = 10+i*36; b += R(10, y, 30, 28, 'gold', 4) + T(25, y+20, a, 'middle', 16, True) + T(50, y+19, s, z=12.5)
    return svg(240, 120, 'TWO: two ideas, weigh them, one choice', b)
def c_kind():
    b = T(120, 24, '“Sorry, the word has gone…”', 'middle', 13)
    for i, (a, s) in enumerate((('kind', 'a small tool'), ('use', 'for joining papers'), ('like', 'it bites them'))):
        y = 38+i*28; b += R(24, y, 54, 22, 'gold', 4) + T(51, y+15.5, a, 'middle', 13, True) + T(90, y+15.5, s, z=13)
    return svg(240, 128, 'Three ways round a lost word: what kind of thing, what it is for, what it is like', b)
def c_share():
    b = ''
    for k, (lab, v) in enumerate((('a lecture', (82, 18)), ('a discussion', (54, 46)))):
        y = 14+k*56; b += T(14, y+6, lab, z=13) + R(14, y+14, 2.12*v[0]-2, 22, 'u', 4) + R(14+2.12*v[0], y+14, 2.12*v[1], 22, 'gold', 4) + T(14+1.06*v[0], y+30, 'you', 'middle', 12.5, True) + T(14+2.12*v[0]+1.06*v[1], y+30, 'partner' if v[1] > 30 else '…', 'middle', 12.5, True)
    return svg(240, 120, 'Two strips of time. In a lecture you take nearly all of it. In a discussion the two shares are almost equal', b)
def c_excited():
    b = ''
    for k, (a, c) in enumerate((('“I am calm.”', 'the heart says no'), ('“I am excited.”', 'the heart agrees'))):
        y = 30+k*56; g = k == 1
        b += (R(10, y-18, 128, 26, 'gold', 5) if g else R(10, y-18, 128, 26, 'plain', 5)) + T(74, y, a, 'middle', 14, True)
        b += P(f'M146,{y-5}h14l5,-13l8,26l7,-20l5,7h12l5,-13l8,26l7,-20l5,7h8', 1.6) + T(14, y+24, c, z=12.5)
    return svg(240, 120, 'Two sentences beside the same fast heartbeat. I am calm: the heart says no. I am excited: the heart agrees', b)


TALK = ['There is a pressure cooker in our kitchen that is nine years older than I am. It came with my mother when she married, and it has outlived two stoves and a fridge.',
        'It has a dent on one side. My mother says that I made it, with a spoon, when I was two, and that I was playing the drums.',
        'I used to ask why we didn’t buy a new one. Then last winter the handle broke. The man at the repair shop turned it over and said, “They don’t make this weight any more.” He mended it for forty rupees.',
        'So now I look at new things differently. I don’t ask whether they shine. I ask whether somebody, one day, will be able to mend them.']
FIGS = dict(gap=gap, threads=threads, handle=handle, roko=roko, stapler=stapler, two=two, talkmap=talkmap, c_two=c_two, c_kind=c_kind, c_share=c_share, c_excited=c_excited)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in FIGS.items(): open(f'{out}/{k}.svg', 'w').write(f())
    print('talk', sum(len(p.split()) for p in TALK), 'discussion', sum(len(s.split()) for _, s, _ in DISC))
    for w, s, p in DISC:
        if p: assert all(x in s.lower() for x in p.replace('half price', 'half price' if 'half price' in s.lower() else 'price').split()), (p, s)
