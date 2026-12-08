"""Turn a lesson draft (x0|x1|top|bottom|text lines) into notes.md Markdown.
Equations, tables and odd layouts still need a hand check against the page images.
usage: python3 -I tomd.py <draft.txt> <lesson-number> <title> <img-url-dir> > notes.md"""
import sys, re
draft, L, title, imgurl = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]

rows, page = [], 0
for raw in open(draft).read().split('\n'):
    p = raw.split('|', 4)
    if len(p) < 5:
        continue
    x0, x1, top, bot, t = int(p[0]), int(p[1]), int(p[2]), int(p[3]), p[4].strip()
    if t.startswith('<!-- page'):
        page += 1
        continue
    rows.append(dict(x0=x0, x1=x1, top=top, bot=bot, t=t, page=page))

H = re.compile(r'^(\d+(?:\.\d+)+)\.?\s*([A-Z].+)$')
OPT = re.compile(r'^(\(?(?:[a-h]|[ivx]{1,4})[\.\)])\s+')
NUM = re.compile(r'^(\d{1,2}[\.\)])\s+')
EQN = re.compile(r'\((\d+\.\d+[a-z]?)\)\s*$')


def fix(t):
    t = re.sub(r'(\d)\s?<sup>o</sup>\s?C\b', r'\1 °C', t)
    t = re.sub(r'(\d)\s?o\s?C\b', r'\1 °C', t)
    t = re.sub(r'(\d)\s?[˚º°]\s?C\b', r'\1 °C', t)
    t = re.sub(r'<sup>[o˚º°]</sup>\s?C\b', '°C', t)
    t = re.sub(r'<sup>o</sup>', '°', t)
    t = t.replace('ThÝvenot', 'Thévenot').replace('L(cid:0)f', 'Löf')
    t = re.sub(r'\(cid:0\)\s?(?=\d)', '−', t)
    t = re.sub(r'\s*\(cid:\d+\)', '', t)
    t = re.sub(r'<(sub|sup)>(\w+)([\.,;:])</\1>', r'<\1>\2</\1>\3', t)
    t = re.sub(r'(\w)- (\w)', r'\1-\2', t)
    return t


def is_heading(r):
    m = H.match(r['t'])
    return bool(m) and m.group(1).split('.')[0] == str(L) and len(r['t']) < 110 and not r['t'].rstrip().endswith('.') and r['x1'] < 520


# 1. attach captions to figures, drop the cover page and anything before the objectives
items, i, started = [], 0, False
while i < len(rows):
    r = rows[i]
    if not started:
        if r['t'].startswith('Objectives of the lesson') or is_heading(r):
            started = True
        else:
            i += 1
            continue
    if r['t'].startswith('[[FIG'):
        name = re.match(r'\[\[FIG (\S+)', r['t']).group(1)
        cap, j = '', i + 1
        if j < len(rows) and re.match(r'^\s*Fig', rows[j]['t']) and rows[j]['page'] == r['page']:
            cap, last = rows[j]['t'], rows[j]
            j += 1
            while j < len(rows) and rows[j]['page'] == last['page'] and rows[j]['top'] - last['bot'] < 6 \
                    and not rows[j]['t'].startswith('[[FIG') and not is_heading(rows[j]):
                cap += ' ' + rows[j]['t']
                last = rows[j]
                j += 1
        items.append(dict(kind='fig', name=name, cap=fix(cap)))
        i = j
        continue
    items.append(dict(kind='line', **r))
    i += 1

# 2. lines → blocks (paragraphs, headings, list items, equations)
blocks, cur, prev = [], None, None


def close():
    global cur
    if cur:
        blocks.append(cur)
    cur = None


for it in items:
    if it['kind'] == 'line' and it['t'].startswith('[[EQ '):
        m = re.match(r'\[\[EQ (\S+) \| (.*)\]\]$', it['t'])
        close()
        blocks.append(dict(kind='eq', name=m.group(1), alt=m.group(2)))
        prev = it
        continue
    if it['kind'] == 'line' and it['t'].startswith('[[TABLE '):
        close()
        import json
        blocks.append(dict(kind='table', rows=json.loads(it['t'][8:-2])))
        prev = it
        continue
    if it['kind'] == 'fig':
        close()
        blocks.append(it)
        prev = None
        continue
    t = fix(it['t'])
    if t.startswith('[[FIG'):
        continue
    gap = (it['top'] - prev['bot']) if (prev and prev['page'] == it['page']) else 99
    if is_heading(it):
        close()
        m = H.match(t)
        blocks.append(dict(kind='h', depth=m.group(1).count('.'), num=m.group(1), text=m.group(2).rstrip(':')))
        prev = it
        continue
    starts_q = re.match(r'^(Q\s*\d*\s*[\.:]|Ans\s*[\.:])', t)
    starts_item = OPT.match(t) or NUM.match(t) or re.match(r'^\d+\.\d+(\.\d+)*\.?\s*[A-Z][a-z]', t)
    new_para = (cur is None or starts_q or starts_item or gap > 7 or (cur and cur['lines'][0].startswith('Table') and gap > 2)
                or re.match(r'^(Objectives of the lesson|At the end of the lesson|Questions(\s+and\s+Answers)?\s*:?$|Answers?\s*:?$)', t, re.I)
                or (cur and cur['kind'] == 'p' and cur['lines'][-1].endswith(('.', ':', '?')) and 100 < it['x0'] < 140))
    if gap == 99 and cur and cur['kind'] == 'p' and not (starts_q or starts_item) and not cur['lines'][-1].endswith(('.', ':', '?')) \
            and not re.match(r'^(Questions|Table\s*\d|Fig)', t, re.I) and not cur['lines'][0].startswith('Table'):
        new_para = False            # a paragraph running on to the next page
    if new_para:
        close()
        cur = dict(kind='p', lines=[t], x0=it['x0'])
    else:
        cur['lines'].append(t)
    prev = it
close()

# 3. render
out = [f'# Lesson {L} · {title}', '']


def join(lines):
    s = ''
    for ln in lines:
        if s.endswith('-') and not s.endswith(' -') and ln[:1].islower():
            s = s + ln              # hyphen at a line end: keep the hyphen (most are real compounds)
        else:
            s = (s + ' ' + ln) if s else ln
    return s


inq = False
endq = False
for b in blocks:
    if b['kind'] == 'fig':
        if inq:
            out += [':::', '']
            inq = False
        alt = re.sub(r'<[^>]+>', '', b['cap'] or 'Figure').replace('"', '')
        out += [f'<figure class="fig" id="{b["name"][:-4]}">',
                f'<img src="{imgurl}/{b["name"]}" alt="{alt}" loading="lazy">']
        if b['cap']:
            out.append(f'<figcaption>{b["cap"]}</figcaption>')
        out += ['</figure>', '']
        continue
    if b['kind'] == 'eq':
        alt = re.sub(r'["<>]', '', b['alt'])[:200]
        out += [f'<figure class="fig eq" id="{b["name"][:-4]}"><img src="{imgurl}/{b["name"]}" alt="Equation: {alt}" loading="lazy"></figure>', '']
        continue
    if b['kind'] == 'table':
        if inq:
            out += [':::', '']
            inq = False
        rows_ = [[fix(c).replace('|', '/') or ' ' for c in r] for r in b['rows']]
        n = max(len(r) for r in rows_)
        rows_ = [r + [' '] * (n - len(r)) for r in rows_]
        out += ['| ' + ' | '.join(rows_[0]) + ' |', '|' + '---|' * n]
        out += ['| ' + ' | '.join(r) + ' |' for r in rows_[1:]]
        out += ['']
        continue
    if b['kind'] == 'h':
        if inq:
            out += [':::', '']
            inq = False
        out += ['#' * min(4, b['depth'] + 1) + f" {b['num']} {b['text']}", '']
        continue
    text = join(b['lines'])
    m = re.match(r'^(\d+(?:\.\d+)+)\.?\s*([A-Z][^.:]{3,150}):?$', text)
    if m and len(b['lines']) <= 2 and m.group(1).split('.')[0] == str(L):
        if inq:
            out += [':::', '']
            inq = False
        out += ['#' * min(4, m.group(1).count('.') + 1) + f" {m.group(1)} {m.group(2).rstrip(':')}", '']
        continue
    m = re.match(r'^(\d+\.\d+\.\d+)\.?\s*([A-Z][^:]{2,70}):\s+(.*)$', text)
    if m and m.group(1).split('.')[0] == str(L):
        if inq:
            out += [':::', '']
            inq = False
        out += ['#' * min(4, m.group(1).count('.') + 1) + f" {m.group(1)} {m.group(2)}", '', m.group(3), '']
        continue
    if re.match(r'^(Objectives of the lesson|At the end of the lesson)', text):
        out += [f'**{text}**', '']
        continue
    if re.match(r'^Questions(\s+and\s+Answers)?\s*:?\s*$', text, re.I):
        if inq:
            out += [':::', '']
            inq = False
        out += ['## Questions and answers', '']
        endq = True
        continue
    if re.match(r'^Table\s*\d+\.\d+', text):
        out += [f'*{text}*', '']
        continue
    if re.match(r'^Q\s*\d*\s*[\.:]', text):
        if not inq and not endq:
            out += [':::tip Check yourself', '']
            inq = True
        text = re.sub(r'^Q\s*(\d*)\s*[\.:]\s*', lambda m: f'**Q{m.group(1)}.** ', text)
        out += [text, '']
        continue
    if re.match(r'^Ans\s*[\.:]', text):
        text = re.sub(r'^Ans\s*[\.:]\s*', '**Ans.** ', text)
        out += [text, '']
        continue
    if inq and OPT.match(text):
        out += [text + '  ', '']
        continue
    if inq:
        out += [':::', '']
        inq = False
    out += [text, '']
if inq:
    out += [':::', '']
md = '\n'.join(out)
md = re.sub(r'\n{3,}', '\n\n', md)
print(md)
