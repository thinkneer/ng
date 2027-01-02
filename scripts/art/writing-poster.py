"""Drawings for Class 11 English Core, writing-poster (CLAUDE.md §4c).
python3 scripts/art/writing-poster.py <out folder> writes the notes figures, the model posters and the card drawings as .svg.
Gold has one meaning: what somebody takes away without stopping."""
import importlib.util, os, sys
_s = importlib.util.spec_from_file_location('gg', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammar-gaps.py'))
gg = importlib.util.module_from_spec(_s); _s.loader.exec_module(gg)
GOLD, T, svg, R, P, box = gg.GOLD, gg.T, gg.svg, gg.R, gg.P, gg.box
G = f'fill="{GOLD}" stroke-width="1.6"'
S = 'fill="currentColor" fill-opacity="0.12" stroke-width="1.8"'


def C(x, y, r, st='fill="none" stroke-width="1.8"'): return f'<circle cx="{x}" cy="{y}" r="{r}" {st}/>'
def A(d, st=S): return f'<path d="{d}" {st}/>'
def L(d, w=1.8): return f'<path d="{d}" stroke-width="{w}"/>'

# each icon lives in a 76 x 76 square
def i_tap(): return A('M4,14H40q12,0 12,12v6h-12v-4q0,-3 -4,-3H4z') + L('M24,14V6M14,6H34') + A('M46,36q5,7 0,10q-5,-3 0,-10z', G) + A('M30,54H64L59,74H35z') + A('M31,58H63L59,74H35z', G)
def i_books(): return A('M8,58H66V70H8z') + A('M12,46H62V58H12z', G) + A('M6,34H58V46H6z') + L('M16,64H30M20,52H34M14,40H28') + L('M24,20Q38,6 52,20M52,20l-1,-9M52,20l-9,-1M24,20l1,-9M24,20l9,-1')
def i_bulb(): return A('M38,8a20,20 0 0 1 11,37q-3,3 -3,9H30q0,-6 -3,-9A20,20 0 0 1 38,8z', G) + L('M31,60H45M33,66H43M36,72H40') + L('M32,54V40L38,34L44,40V54', 1.3)
def i_blood(): return A('M38,6Q60,36 60,50a22,22 0 0 1 -44,0Q16,36 38,6z', G) + L('M38,40V60M28,50H48', 3)
def i_helmet(): return A('M10,46A28,28 0 0 1 66,46z', G) + L('M8,46H68M38,18V46') + L('M18,46Q22,68 38,70Q54,68 58,46') + L('M33,66h10v7h-10z')
def i_sapling(): return L('M38,58V22') + A('M38,36Q20,36 16,18Q34,16 38,36z', G) + A('M38,28Q56,28 60,10Q42,8 38,28z', G) + A('M12,58H64Q58,72 38,72Q18,72 12,58z')
def i_bins(): return A('M6,26H34L31,70H9z', G) + L('M4,20H36M16,15h8') + A('M42,26H70L67,70H45z') + L('M40,20H72M52,15h8') + L('M20,38v20M15,46l5,-6l5,6', 1.5) + L('M49,40h14v16h-14z', 1.5)
def i_note(): return L('M28,56V14L62,8V50', 2.6) + L('M28,24L62,18', 2.6) + C(20, 58, 9, G) + C(54, 52, 9, G)
def i_plate(): return C(38, 40, 24, S) + C(38, 40, 15, G) + L('M6,16V66M2,16v12q0,4 4,4q4,0 4,-4V16M70,66V16q-5,4 -5,20h5')
def i_soap(): return A('M10,44h44q8,0 8,8v10q0,8 -8,8h-44q-8,0 -8,-8v-10q0,-8 8,-8z') + C(28, 28, 10, G) + C(48, 20, 13, G) + C(66, 38, 6, G) + L('M14,57H50', 1.3)
def i_bag(): return A('M12,26H64L60,72H16z', G) + L('M26,26V18a12,12 0 0 1 24,0V26', 2.4) + L('M30,44q8,14 16,0', 2)
def i_cycle(): return C(17, 52, 14, 'fill="none" stroke-width="2.2"') + C(59, 52, 14, 'fill="none" stroke-width="2.2"') + f'<path d="M17,52L30,30H52L38,52H17M30,30L38,52M59,52L50,22h8M25,26h10" stroke-width="2.6" style="stroke:{GOLD}"/>'
def i_flask(): return A('M30,8H46V28L66,66q2,6 -5,6H15q-7,0 -5,-6L30,28z', S) + A('M22,46H54L65,67q1,4 -4,4H15q-5,0 -4,-4z', G) + L('M26,8H50') + C(34, 58, 3) + C(44, 52, 2.4)
def i_sun(): return C(38, 38, 15, G) + ''.join(L(d, 2) for d in ('M38,16V6', 'M38,60V70', 'M16,38H6', 'M60,38H70', 'M22,22L15,15', 'M54,54L61,61', 'M54,22L61,15', 'M22,54L15,61'))
def i_egg(): return A('M38,8Q56,30 56,46A18,18 0 0 1 20,46Q20,30 38,8z', G) + A('M8,48H68L62,72H14z') + L('M8,48q7,8 15,0q7,8 15,0q7,8 15,0q7,8 15,0', 1.5)
ICON = {k[2:]: v for k, v in list(globals().items()) if k.startswith('i_')}
def ic(n, x, y, k=1): return f'<g transform="translate({x},{y}) scale({k})">{ICON[n]()}</g>'


def poster(title, slogan, icon, points, issuer, h=None):
    """One poster as a full-marks answer: title, slogan, picture, points, issued by, all in a box."""
    n = len(points); h = h or max(178, 106 + n*18)
    z = min(21, 290/(len(title)*.70))
    b = R(4, 4, 312, h-8, 'open', 2, 2) + R(12, 13, 296, 29, 'gold', 2, 0) + T(160, 34.5, title, 'middle', round(z, 1), True)
    b += T(160, 61, slogan, 'middle', min(13.5, round(290/(len(slogan)*.55), 1)), True) + ic(icon, 16, 74 + max(0, (h-184)/2))
    for i, s in enumerate(points): b += (f'<circle cx="107" cy="{84+i*18-4}" r="2" fill="currentColor" stroke="none"/>' if s[0] != '+' else '') + T(114, 84+i*18, s.lstrip('+'), z=12)
    b += T(160, h-13, issuer, 'middle', 12)
    return svg(320, h, f'Poster in a box. Title: {title}. Slogan: {slogan} Picture: {icon}. Then the points and who issued it', b)


def lines(x, y, w, n, g=9): return ''.join(f'<path d="M{x},{y+i*g}h{w - (i%3)*9}" stroke-width="2.4" stroke-opacity="0.45"/>' for i in range(n))
def person(x, y):
    return f'<circle cx="{x}" cy="{y}" r="7" fill="currentColor" fill-opacity="0.75" stroke="none"/>' + P(f'M{x},{y+8}V{y+30}M{x},{y+14}l-9,10M{x},{y+14}l9,9M{x},{y+30}l-9,16M{x},{y+30}l10,15', 2.4)
def glance():
    b = R(14, 8, 136, 122, 'open', 2, 1.8) + T(82, 24, 'About our library event', 'middle', 11) + lines(24, 36, 116, 10)
    b += R(200, 8, 136, 122, 'open', 2, 1.8) + R(206, 15, 124, 26, 'gold', 2, 0) + T(268, 34, 'BOOK SWAP', 'middle', 18, True) + T(268, 57, 'Bring one. Take one.', 'middle', 12, True) + ic('books', 210, 66, .72) + lines(274, 82, 52, 4)
    b += person(40, 168) + P('M58,182h22m-5,-4l5,4l-5,4', 1.3) + person(226, 168) + P('M244,182h22m-5,-4l5,4l-5,4', 1.3)
    b += R(74, 142, 92, 26, 'gap') + T(120, 159, 'something?', 'middle', 12)
    b += R(252, 138, 94, 36, 'gold') + T(299, 153, 'a book swap:', 'middle', 11.5) + T(299, 168, 'I bring one', 'middle', 11.5)
    return svg(350, 220, 'Two posters for one event and a person walking past each. From the crowded poster the walker takes only: something? From the poster with a big title and a slogan the walker takes: a book swap, I bring one', b)


SWAP = ('BOOK SWAP', 'Bring one. Take one.', 'books', ['Saturday, 17 April 2027', '9 a.m. to 1 p.m.', 'School Library', 'Books in good condition only', 'Free for all classes'], 'Reading Club, Vidya Public School, Indore')
def parts():
    b = poster(*SWAP, h=200)
    inner = b[b.index('>')+1:-6]
    for y, x in ((27, 308), (57, 250), (94, 250), (189, 300)): inner += P(f'M{x},{y}H334', 1, ' stroke-dasharray="1 3"')
    return svg(358, 204, 'A finished poster in a box: the title Book Swap, a slogan, a picture of books with arrows, five points with date, time and place, and the name of the club', inner)


def sizes():
    def one(x, k):
        on = lambda n: 1 if k >= n else .0
        b = R(x, 10, 100, 118, 'open', 2, 1.8)
        b += R(x+5, 17, 90, 24, 'gold', 2, 0) + T(x+50, 34, 'BOOK SWAP', 'middle', 14, True)
        b += T(x+50, 56, 'Bring one.', 'middle', 11.5, True) + T(x+50, 69, 'Take one.', 'middle', 11.5, True) if k >= 2 else lines(x+16, 54, 72, 2)
        b += ''.join(T(x+50, 88+i*14, s, 'middle', 11) for i, s in enumerate(('Sat 17 April', '9 to 1', 'Library'))) if k >= 3 else lines(x+24, 86, 56, 4)
        return b
    b = P('M10,196H340', 1.2)
    out = ''
    for k, (x, d, w) in enumerate(((8, '10 metres', 'the title'), (125, '5 metres', '+ the slogan'), (242, '2 metres', '+ the details')), 1):
        out += f'<g data-step="{k}">' + one(x, k) + person(x+50, 148) + T(x+50, 214, d, 'middle', 12, True) + T(x+50, 230, w, 'middle', 12) + '</g>'
    return svg(350, 238, 'The same poster seen from ten metres, five metres and two metres. First only the title can be read, then the slogan, then the details', b + out)


def adds():
    b = R(8, 8, 156, 150, 'open', 2, 1.8) + T(86, 32, 'SAVE WATER', 'middle', 16, True) + f'<path d="M86,48Q112,84 112,100a26,26 0 0 1 -52,0Q60,84 86,48z" fill="currentColor" fill-opacity="0.12"/>' + T(86, 148, 'water', 'middle', 12)
    b += R(186, 8, 156, 150, 'open', 2, 1.8) + T(264, 32, 'SAVE WATER', 'middle', 16, True) + ic('tap', 212, 40, 1.2) + T(264, 148, 'one drip, one day', 'middle', 12, True)
    b += T(86, 180, 'says it twice', 'middle', 12.5) + T(264, 180, 'says something new', 'middle', 12.5)
    return svg(350, 190, 'Two posters with the title Save Water. The first shows a plain drop, which repeats the title. The second shows a dripping tap over a full bucket with the words one drip, one day', b)


def icons():
    b = ''
    for i, (n, s) in enumerate((('tap', 'water'), ('sapling', 'trees'), ('helmet', 'roads'), ('blood', 'health'), ('bins', 'waste'), ('bulb', 'power'))):
        x, y = 12 + (i % 3)*114, 8 + (i//3)*116
        b += R(x, y, 100, 106, 'open', 4, 1) + ic(n, x+12, y+6) + T(x+50, y+98, s, 'middle', 12)
    return svg(352, 236, 'Six simple drawings: a dripping tap, a sapling, a helmet, a drop with a cross, two bins and a bulb', b)


def signs():
    b = T(10, 20, 'pieces of wood taken, out of every 100', z=12.5, b=True)
    for y, v, s, k in ((42, 1.67, '“Please do not take the wood.”', 'gold'), (104, 7.92, '“Many visitors have taken wood …”', 'u')):
        b += T(10, y, s, z=12.5) + R(10, y+9, v*34, 26, k, 2) + T(18 + v*34, y+27, str(v), z=14, b=True)
    b += P('M10,48V80M10,110V142', 1)
    return svg(340, 152, 'Two bars. With a sign that only asked people not to take the wood, 1.67 marked pieces in a hundred were taken. With a sign that said many visitors had taken wood, 7.92 in a hundred', b)


def c_signs():
    b = ''
    for i, (a, c) in enumerate((('Tall', 'Title'), ('Signs', 'Slogan'), ('Pull', 'Picture'), ('People', 'Points'), ('In', 'Issued by'))): b += T(16, 30+i*24, a, z=14, b=True) + P(f'M84,{25+i*24}h22m-5,-4l5,4l-5,4', 1.2) + T(118, 30+i*24, c, z=13.5)
    return svg(240, 142, 'Tall signs pull people in stands for title, slogan, picture, points, issued by', R(4, 6, 232, 130, 'open', 2, 1.8) + b)
def c_kinds():
    b = T(60, 20, 'COME', 'middle', 14, True) + T(180, 20, 'CHANGE', 'middle', 14, True) + P('M120,8V130', 1, ' stroke-dasharray="3 3"')
    for i, (a, c) in enumerate((('what?', 'what is wrong?'), ('when, where?', 'why care?'), ('how to join?', 'what can I do?'))): b += box(6, 32+i*34, 106, a, 'gold', 12) + box(128, 32+i*34, 106, c, 'gold', 12)
    return svg(240, 138, 'Two kinds of poster. Come: what, when and where, how to join. Change: what is wrong, why care, what can I do', b)
def c_crisp():
    b = ''
    for i, (a, c, d) in enumerate((('C', 'contrast', 'small strap, big …'), ('R', 'rhyme', 'tight … tonight'), ('I', 'imperative', 'wear it'), ('S', 'same sound', 'heads, helmets'), ('P', 'picture', 'an egg in a box'))): b += T(18, 27+i*24, a, 'middle', 16, True) + T(36, 26+i*24, c, z=12.5) + T(232, 26+i*24, d, 'end', 11.5)
    return svg(240, 138, 'CRISP: contrast, rhyme, imperative, same sound, picture, each with a few words as an example', R(6, 8, 24, 124, 'gold', 4) + b)
def c_shape():
    b = T(60, 20, 'mixed', 'middle', 12.5, True) + T(180, 20, 'one shape', 'middle', 12.5, True)
    for i, (a, c) in enumerate((('closing taps', 'Close taps.'), ('you should mend', 'Mend leaks.'), ('buckets are good', 'Use a bucket.'))): b += R(4, 30+i*32, 110, 26, 'gap') + T(59, 47.5+i*32, a, 'middle', 12) + box(124, 30+i*32, 110, c, 'gold', 12.5)
    return svg(240, 130, 'On the left three points in three different shapes; on the right the same three points, each a command', b)
def c_time():
    b = R(14, 40, 53, 34, 'u', 2) + R(67, 40, 132, 34, 'gold', 2) + R(199, 40, 27, 34, 'plain', 2)
    for x, n, s in ((40, '2', 'plan'), (133, '5', 'write, draw'), (212, '1', 'check')): b += T(x, 62, n, 'middle', 15, True) + T(x, 94, s, 'middle', 12)
    return svg(240, 108, 'Eight minutes as a bar: two to plan, five to write and draw, one to check', b + T(120, 26, 'eight minutes', 'middle', 12.5, True))
def c_drip():
    b = ic('tap', 8, 22, 1.25) + T(168, 50, '1 drip a second', 'middle', 13, True) + T(168, 74, '× 86,400', 'middle', 13) + T(168, 98, '= about 20 litres', 'middle', 13, True)
    return svg(240, 128, 'A dripping tap and a bucket. One drip a second, times 86,400, makes about twenty litres', b)


POSTERS = {
 'swap': SWAP,
 'blood': ('GIVE BLOOD', 'Ten quiet minutes. A life going on.', 'blood', ['Blood Donation Camp', 'Sunday, 18 April 2027, 9 to 2', 'Town Hall, Sitapur', 'Aged 18 to 65 and healthy', 'Eat first. Bring photo ID.'], 'City Hospital and Rotaract Club'),
 'tap': ('ONE DRIP A SECOND', 'By tomorrow, a bucket.', 'tap', ['Close every tap tight.', 'Report leaks the same day.', 'Wash with a mug, not a hose.', 'Reuse rinsing water for plants.'], 'Eco Club, Vidya Public School'),
 'helmet': ('EVEN AN EGG GETS A BOX', 'What does your head get?', 'egg', ['Wear a helmet on every ride.', 'Fasten the strap.', 'Carry one for the pillion too.', 'Replace it after a fall.'], 'Student Council with the Traffic Police, Nashik'),
 'bulb': ('LAST ONE OUT?', 'Lights out. Fans off.', 'bulb', ['Switch off when you leave.', 'Sit near a window by day.', 'Unplug chargers after use.', 'Choose LED bulbs.'], 'Energy Club, Hill View School, Shimla'),
 'sapling': ('PLANT IT. NAME IT. KEEP IT.', 'A hundred saplings need a hundred friends.', 'sapling', ['Tree Plantation Drive', 'Saturday, 10 July 2027, 8 a.m.', 'School ground, Gate 2', 'Saplings and tools provided', 'Names to the Eco Club by 5 July'], 'Green Valley School, Kochi'),
 'bins': ('TWO BINS, ONE HABIT', 'Sort it here, not there.', 'bins', ['Green: peels, food, leaves', 'Blue: paper, metal, clean plastic', 'Empty the bottle before you drop it.', 'Keep both lids closed.'], 'Cleanliness Committee, Orchid School'),
 'note': ('SONGS FOR THE RIVER VILLAGES', 'You listen. They rebuild.', 'note', ['Charity concert for flood relief', 'Friday, 20 August 2027, 6 p.m.', 'School Auditorium, Guwahati', 'Tickets ₹100, at the front office', 'All money goes to the relief fund.'], 'Music Club, Brahmaputra School'),
 'plate': ('TABLE FOR FOUR, NOT FOR PHONES', 'Look up. Somebody is talking.', 'plate', ['Leave phones in another room.', 'Share one story from the day.', 'Eat slowly.', 'Clear the plates together.'], 'Wellness Club, St Mary’s School, Pune'),
 'soap': ('TWENTY SECONDS OF SOAP', 'Germs hate it.', 'soap', ['Wash before you eat.', 'Wash after the toilet.', 'Rub palms, backs, nails, thumbs.', 'Rinse, then dry on a clean towel.'], 'Health Club, Sunrise School, Ranchi'),
 'bag': ('ONE BAG, A THOUSAND TRIPS', 'Carry cloth. Refuse plastic.', 'bag', ['Keep a cloth bag in your satchel.', 'Say no to thin plastic bags.', 'Buy loose vegetables.', 'Wash it and use it again.'], 'Market Association and NSS Unit, Mysuru'),
 'cycle': ('TWO WHEELS, NO SMOKE', 'Cycle to school this Friday!', 'cycle', ['Cycle Day: Friday, 23 April 2027', 'Meet at Nehru Park, 7 a.m.', 'Helmet needed, all ages welcome', 'Ride with a teacher, or a parent'], 'Sports Department, Lake School, Bhopal'),
 'flask': ('PLEASE TOUCH', 'A science show for curious hands', 'flask', ['Annual Science Exhibition', 'Saturday, 11 December 2027', '10 a.m. to 3 p.m., Main Hall', 'Sixty working models', 'Parents welcome, entry free'], 'Science Club, Orchid Public School, Nagpur'),
 'sun': ('NO BELLS. NO BOOKS.', 'Summer Camp at Lake School', 'sun', ['10 to 21 May 2027, 7 to 11 a.m.', 'Swimming, pottery, theatre, chess', 'Ages 10 to 17', 'Fee ₹1,500, tools included', 'Register at the office by 30 April.'], 'The Principal, Lake School, Bhopal'),
}
def words(p): return sum(len([w for w in s.split() if any(c.isalnum() for c in w)]) for s in [p[0], p[1], *p[3], p[4]])
ALL = {'glance': glance, 'parts': parts, 'sizes': sizes, 'adds': adds, 'icons': icons, 'signs': signs, 'c-signs': c_signs, 'c-kinds': c_kinds, 'c-crisp': c_crisp, 'c-shape': c_shape, 'c-time': c_time, 'c-drip': c_drip}
ALL.update({'p-'+k: (lambda v=v: poster(*v)) for k, v in POSTERS.items()})
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in ALL.items(): open(f'{out}/{n}.svg', 'w').write(f())
    import datetime
    for k, v in POSTERS.items(): print(k, words(v), '' if words(v) <= 50 else 'TOO LONG')
