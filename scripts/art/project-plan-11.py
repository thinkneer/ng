"""Drawings and the model project's numbers for Class 11 English Core, project-plan (CLAUDE.md §4c).
python3 scripts/art/project-plan-11.py <out folder> writes the notes figures and the card drawings as .svg.
Gold has one meaning: the place that is left open for a surprise."""
import importlib.util, os, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, dot = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.dot
# the trial evening: one album of the (invented) model project
PILOT = dict(pictures=40, with_mother=6, held_camera=4, taken_out=9)
NEITHER = PILOT['pictures'] - PILOT['with_mother'] - PILOT['held_camera']


def who(x, y, s=1, cls='class="uf" fill="currentColor" fill-opacity="0.35"', feet=None):
    """a person from the shoulders up (or standing, if feet is given); y = centre of the head"""
    r = 9*s; b = f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" {cls} stroke-width="1.3"/>'
    lo = feet if feet else y+30*s
    b += f'<path d="M{x-15*s:g},{lo:g}V{y+22*s:g}Q{x-14*s:g},{y+12*s:g} {x-4*s:g},{y+11*s:g}H{x+4*s:g}Q{x+14*s:g},{y+12*s:g} {x+15*s:g},{y+22*s:g}V{lo:g}z" {cls} stroke-width="1.3"/>'
    return b


def album():
    b = R(6, 6, 338, 246, 'plain', 4) + P('M175,6V252', 1, ' stroke-opacity="0.25" stroke-dasharray="2 4"')
    b += R(20, 20, 138, 84, 'open', 1, 1.6) + who(62, 48, 1.15, feet=104) + who(98, 62, .9, feet=104) + who(130, 68, .8, feet=104)
    b += T(20, 121, 'Nainital, 1996?', z=12)
    # the empty place
    b += f'<path d="M196,20H330V104H196z" fill="{GOLD}" fill-opacity="0.3" stroke="none"/>'
    for cx, cy, sx, sy in ((196, 20, 1, 1), (330, 20, -1, 1), (196, 104, 1, -1), (330, 104, -1, -1)): b += f'<path d="M{cx},{cy}h{16*sx}L{cx},{cy+16*sy}z" fill="currentColor" fill-opacity="0.5" stroke-width="1"/>'
    # the shadow of the one who takes the picture
    b += R(20, 136, 138, 102, 'open', 1, 1.6) + P('M20,172H158', 1, ' stroke-opacity="0.5"') + who(44, 158, .8, feet=204) + who(134, 158, .8, feet=204)
    b += f'<path d="M70,238V219L58,206L78,196Q78,182 89,182Q100,182 100,196L120,206L108,219V238z" fill="{GOLD}" fill-opacity="0.6" stroke-width="1.2"/><path d="M72,208L80,203M106,208L98,203" stroke-width="1.2"/>'
    # somebody cut off by the edge
    b += R(196, 136, 134, 102, 'open', 1, 1.6) + who(226, 176, 1, feet=238) + who(266, 168, 1.15, feet=238)
    b += f'<path d="M330,190Q312,188 297,186Q286,184 283,190Q284,197 296,197Q312,200 330,204z" fill="{GOLD}" fill-opacity="0.85" stroke-width="1.3"/>'
    return svg(350, 258, 'A page of an old album. Top left, a man and two children, with a date and a question mark. Top right, an empty place where only the four corners are left. Bottom left, two children and the shadow of whoever took the picture. Bottom right, two people, and on one shoulder the hand of somebody outside the frame', b)


def sizes():
    b = R(10, 10, 330, 176, 'plain', 3) + T(22, 32, 'Photography', z=13, b=True) + T(328, 32, 'a library', 'end')
    b += R(40, 46, 270, 128, 'u', 3) + T(52, 68, 'Family photographs in India', z=13, b=True) + T(52, 85, 'a life’s work')
    b += f'<rect x="72" y="98" width="206" height="64" rx="3" fill="{GOLD}" fill-opacity="0.85" stroke-width="1.8"/>' + T(175, 126, 'Four albums on my street:', 'middle', 13, True) + T(175, 145, 'who is missing from them?', 'middle', 13, True)
    return svg(350, 196, 'Three frames, one inside another. Photography is a library. Family photographs in India are a life’s work. Four albums on my street, who is missing from them, is small enough to finish', b)


def rule():
    b = f'<ellipse cx="175" cy="104" rx="165" ry="92" {"stroke-width=" + chr(34) + "1.6" + chr(34)} fill="currentColor" fill-opacity="0.05"/>' + T(175, 46, 'real rule: each number is bigger', 'middle', 12.5, True)
    b += '<ellipse cx="112" cy="112" rx="88" ry="54" class="uf" fill="currentColor" fill-opacity="0.3"/>' + T(112, 86, 'my guess: “add two”', 'middle', 12, True)
    for x, y, s in ((74, 110, '8, 10, 12'), (142, 126, '20, 22, 24'), (92, 144, '1, 3, 5')): b += T(x, y, s, 'middle', 12.5)
    b += R(224, 92, 92, 28, 'gold', 5) + T(270, 111, '1, 2, 50', 'middle', 13.5, True) + T(270, 138, '“Yes, that fits.”', 'middle', 12)
    return svg(350, 204, 'A small oval inside a large one. The small one is my guess, add two, and holds three tests that all got yes. The large one is the real rule. One gold test, 1, 2, 50, lies outside the guess and inside the rule', b)


def around():
    b = R(118, 74, 114, 72, 'open', 1, 1.8) + who(152, 104, 1, feet=146) + who(198, 104, 1, feet=146)
    for x, y, a, s1, s2, k in ((86, 26, 'middle', 'who is in it', '', 'u'), (264, 26, 'middle', 'who held the camera', '', 'u'), (86, 180, 'middle', 'who keeps the album', '', 'u'), (264, 180, 'middle', 'who is not there', '', 'gold')):
        b += R(x-76, y-15, 152, 30, k, 15) + T(x, y+4.5, s1, 'middle', 12.5, True)
    for d in ('M92,44L114,68m-9,-2l9,2l-1,-9', 'M258,44L236,68m9,-2l-9,2l1,-9', 'M92,162L114,150m-8,-1l8,1l-4,7', 'M258,162L236,150m8,-1l-8,1l4,7'): b += P(d, 1.3)
    return svg(350, 204, 'A family photograph in the middle, with four people to ask around it: who is in it, who held the camera, who keeps the album, and, in gold, who is not there', b)


def waffle():
    b = ''; n = 0; w = 26
    for r in range(4):
        for c in range(10):
            k = 'u' if n < PILOT['with_mother'] else 'plain' if n < PILOT['with_mother']+PILOT['held_camera'] else 'gold'
            x, y = 24+c*30.5, 12+r*30.5; b += R(x, y, w, w, k, 3)
            if k == 'plain': b += P(f'M{x+6},{y+10}h3l2,-3h4l2,3h3v9h-14z', 1.1)
            n += 1
    for i, (k, v, s) in enumerate((('u', PILOT['with_mother'], 'she is in the picture'), ('plain', PILOT['held_camera'], 'she held the camera'), ('gold', NEITHER, 'neither: my guess does not reach these'))):
        y = 142+i*24; b += R(24, y, 18, 18, k, 3) + T(74, y+14, str(v), 'end', 13.5, True) + T(84, y+14, s, z=12.5)
    return svg(350, 216, f'Forty small squares, one for each photograph. In {PILOT["with_mother"]} the mother is in the picture, in {PILOT["held_camera"]} she held the camera, and in {NEITHER}, shown in gold, neither is true', b)


DAYS = (('best guess', 33.9, 'plain'), ('“if all goes wrong”', 48.6, 'plain'), ('what it took', 55.5, 'u'))
def late():
    s = 5.3; b = ''
    for i, (lab, d, k) in enumerate(DAYS):
        y = 26+i*50; b += T(20, y, lab, z=13, b=True) + R(20, y+7, d*s, 22, k, 4) + T(20+d*s-8, y+23, f'{d:g} days', 'end', 12.5, True)
        if i == 2: b += f'<rect x="{20+33.9*s:g}" y="{y+7}" width="{(d-33.9)*s:g}" height="22" fill="{GOLD}" fill-opacity="0.85" stroke-width="1.2"/>' + T(20+d*s-8, y+23, f'{d:g} days', 'end', 12.5, True)
    b += P(f'M{20+33.9*s:g},24V158', 1, ' stroke-dasharray="2 4"')
    return svg(350, 166, 'Three bars. Students guessed 33.9 days, and 48.6 days if everything went wrong. It took them 55.5 days', b)


def back():
    """eight weeks before the viva; x for the start of week w (8 = first)"""
    X = lambda w: 20+(8-w)*39; b = P('M20,118H332', 1.2)
    for w in range(8, 0, -1): b += T(X(w)+19.5, 134, str(w), 'middle', 12) + P(f'M{X(w)},114v8', 1.1)
    b += P('M332,114v8', 1.1) + T(175, 152, 'weeks before the viva', 'middle', 12)
    def blk(a, e, s, k, s2=None):
        x0, x1 = X(a), X(e)+39; c = (x0+x1)/2
        return R(x0+1.5, 62, x1-x0-3, 44, k, 4) + (T(c, 88, s, 'middle', 11.5, True) if not s2 else T(c, 81, s, 'middle', 11.5, True) + T(c, 96, s2, 'middle', 11 if a == e else 11.5, True))
    arrow = lambda a, e: P(f'M{X(a)+39-4},50H{X(e)+4}m7,-4l-7,4l7,4', 1.4)
    b += '<g data-step="1">' + blk(1, 1, 'viva', 'u') + '</g>'
    b += '<g data-step="2">' + blk(2, 2, 'free', 'gold') + arrow(1, 2) + '</g>'
    b += '<g data-step="3">' + blk(4, 3, 'write, and', 'u', 'show a draft') + arrow(2, 4) + '</g>'
    b += '<g data-step="4">' + blk(6, 5, 'count,', 'u', 'and talk') + arrow(4, 6) + '</g>'
    b += '<g data-step="5">' + blk(8, 8, 'ask,', 'u', 'guess') + blk(7, 7, 'trial', 'u', 'run') + arrow(6, 8) + T(20, 32, 'Plan from right to left.', z=12.5, b=True) + '</g>'
    return svg(350, 162, 'Eight weeks in a row, filled from the right: the viva, a free week in gold, two weeks to write and show a draft, two weeks to count and talk, a trial evening, and at the start the permissions and the guess', b)


def c_guess():
    b = T(120, 20, 'my guess', 'middle', 13, True) + R(20, 30, 200, 24, 'plain', 5) + T(120, 47, 'She held the camera.', 'middle', 12.5) + P('M120,58V74m-4,-5l4,5l4,-5', 1.4)
    b += R(20, 80, 200, 38, 'gold', 5) + T(120, 96, 'Wrong, if others held it', 'middle', 12.5, True) + T(120, 111, 'and she is still missing.', 'middle', 12.5, True)
    return svg(240, 126, 'A guess, she held the camera, and under it in gold what would prove it wrong: others held it and she is still missing', b)
def c_feb():
    b = R(20, 10, 86, 94, 'plain', 5) + R(20, 10, 86, 22, 'u', 5) + T(63, 26, 'February', 'middle', 12.5, True) + P('M44,52l38,38M82,52l-38,38', 3)
    b += P('M116,60H148m-32,0l8,-5m-8,5l8,5', 1.5) + T(132, 50, 'why?', 'middle', 12.5)
    b += R(156, 10, 72, 94, 'gold', 5) + T(192, 54, 'today:', 'middle', 13, True) + T(192, 72, 'mend it', 'middle', 13, True)
    return svg(240, 114, 'A calendar page for February with a cross, the question why, and an arrow back to today: mend it', b)
def c_wait():
    b = ''
    for i, (s, k) in enumerate((('a teacher’s yes', 'gold'), ('a family’s evening', 'gold'), ('typing the cover', 'plain'))):
        y = 10+i*36; b += R(10, y, 148, 28, k, 5) + T(20, y+19, s, z=13, b=True) + T(168, y+19, 'waits' if k == 'gold' else 'you alone', z=12.5)
    return svg(240, 118, 'Two tasks that wait for other people, a teacher’s yes and a family’s evening, and one that needs only you, typing the cover', b)


FIGS = dict(album=album, sizes=sizes, rule=rule, around=around, waffle=waffle, late=late, back=back, c_guess=c_guess, c_feb=c_feb, c_wait=c_wait)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in FIGS.items(): open(f'{out}/{k}.svg', 'w').write(f())
    print('neither', NEITHER, 'of', PILOT['pictures'], '| ratio', round(55.5/33.9, 2))
