"""Draft-convert one NPTEL lesson PDF: figure crops (PNG) + draft text with figure markers.
usage: python3 -I extract.py <pdf> <outdir> <lesson-number>"""
import sys, re, os, pdfplumber
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import build_lines
from PIL import Image
pdf, out, L = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(out, exist_ok=True)
CAP = re.compile(r'^\s*(Fig(ure)?\.?\s*\d+\.\d+[a-z]?)', re.I)
def merge(boxes, gap=14):
    boxes = sorted(boxes, key=lambda b: b[1]); res = []
    for b in boxes:
        if res and b[1] <= res[-1][3] + gap:
            r = res[-1]; res[-1] = (min(r[0], b[0]), r[1], max(r[2], b[2]), max(r[3], b[3]))
        else: res.append(tuple(b))
    return res
md = []; nfig = 0
with pdfplumber.open(pdf) as doc:
    for pi, page in enumerate(doc.pages):
        W, H = page.width, page.height
        tabs = []
        for tb in page.find_tables():
            x0, t, x1, b = tb.bbox
            rows_ = []
            for r in tb.rows:
                row = []
                for cb in r.cells:
                    if cb is None: row.append(''); continue
                    try:
                        cl_ = build_lines(page.crop(cb, strict=False))
                        row.append(' '.join(x['text'] for x in cl_).strip())
                    except Exception:
                        row.append('')
                rows_.append(row)
            cells = [c for r in rows_ for c in r]
            full = [c for c in cells if c]
            good_rows = [r for r in rows_ if sum(1 for c in r if c) >= 2]
            if len(rows_) >= 2 and len(rows_[0]) >= 2 and (b - t) > 20 and cells and len(full) >= 0.6 * len(cells) and len(good_rows) >= 2:
                tabs.append({'box': (x0, t, x1, b), 'rows': rows_})
        def in_tab(x0, t, x1, b):
            return any(tb['box'][0] - 2 <= x0 and x1 <= tb['box'][2] + 2 and tb['box'][1] - 2 <= t and b <= tb['box'][3] + 2 for tb in tabs)
        g = []
        for o in page.images: g.append((o['x0'], o['top'], o['x1'], o['bottom'], 'img'))
        for kind, objs in (('rect', page.rects), ('line', page.lines), ('curve', page.curves)):
            for o in objs:
                x0, t, x1, b = o['x0'], o['top'], o['x1'], o['bottom']
                if (x1 - x0) > 0.8 * W and (b - t) < 3: continue          # header/footer rules
                if t < 40 or b > H - 40: continue
                if in_tab(x0, t, x1, b): continue
                g.append((x0, t, x1, b, kind))
        def merge2(objs, gap=14):
            objs = sorted(objs, key=lambda o: o[1]); res = []
            for o in objs:
                if res and o[1] <= res[-1]['b'][3] + gap:
                    r = res[-1]; bb = r['b']; r['b'] = (min(bb[0], o[0]), bb[1], max(bb[2], o[2]), max(bb[3], o[3])); r['k'].append(o[4]); r['o'].append(o)
                else: res.append({'b': o[:4], 'k': [o[4]], 'o': [o]})
            return res
        lines = build_lines(page)
        caps = [l for l in lines if CAP.match(l['text']) or re.match(r'^\s*Table\s*\d+\.\d+', l['text'])]
        figcaps = [l for l in caps if CAP.match(l['text'])]
        figs = []
        # 1) caption-anchored figures: everything between the last paragraph line above a "Fig" caption and the caption
        def para_line(l):
            t_ = re.sub(r'<[^>]+>', '', l['text']).strip()
            return ((l['x1'] - l['x0']) > 0.5 * W and len(t_) > (l['x1'] - l['x0']) / 6.5) or bool(re.match(r'^\d+(\.\d+)+\.?\s*[A-Z]', t_)) \
                or (l['x0'] < 110 and len(t_) > 12 and t_.endswith(('.', ':', ',')) and len(re.findall(r'[A-Za-z]{3,}', t_)) >= 2)
        for cap in figcaps:
            # only the first line of a multi-line caption starts a figure
            prevl = [l for l in lines if l['bottom'] <= cap['top'] and cap['top'] - l['bottom'] < 3 and CAP.match(l['text'])]
            if prevl: continue
            above = [l for l in lines if l['bottom'] <= cap['top'] - 1 and (para_line(l) or l in caps)]
            top = max([l['bottom'] + 3 for l in above] + [45])
            bot = cap['top'] - 3
            if any(f['box'][1] < bot and f['box'][3] > top for f in figs): top = max(top, max(f['box'][3] for f in figs if f['box'][3] <= bot) + 2) if any(f['box'][3] <= bot for f in figs) else top
            if bot - top < 30: continue
            if not any(c['b'][1] < bot and c['b'][3] > top for c in merge2(g)) and not any(top <= l['top'] and l['bottom'] <= bot for l in lines): continue
            figs.append({'box': (40, top, W - 30, bot), 'cap': cap, 'trim': True})
        for cl in merge2(g):
            c = cl['b']
            if (c[3] - c[1]) <= 25 or (c[2] - c[0]) <= 40: continue
            if any(f.get('trim') and c[1] < f['box'][3] and c[3] > f['box'][1] for f in figs): continue
            inside = [l for l in lines if l['top'] >= c[1] - 2 and l['bottom'] <= c[3] + 2 and l['x0'] >= c[0] - 2 and l['x1'] <= c[2] + 2]
            longl = [l for l in inside if (l['x1'] - l['x0']) > 0.55 * (c[2] - c[0])]
            k = cl['k']
            # a bordered text box (the lesson's Q&A boxes): only a few rects/lines and mostly long text lines
            def on_edge(o):
                return (abs(o[0]-c[0]) < 3 and abs(o[2]-c[0]) < 3) or (abs(o[0]-c[2]) < 3 and abs(o[2]-c[2]) < 3) or (abs(o[1]-c[1]) < 3 and abs(o[3]-c[1]) < 3) or (abs(o[1]-c[3]) < 3 and abs(o[3]-c[3]) < 3)
            if 'img' not in k and 'curve' not in k and all(on_edge(o) for o in cl['o']) and len(inside) >= 2: continue
            below = [l for l in figcaps if 0 <= l['top'] - c[3] <= 70]
            above = [l for l in figcaps if 0 <= c[1] - l['bottom'] <= 30]
            cap = (below or above or [None])[0]
            x0, t, x1, b = c
            for l in lines:
                if l in caps: continue
                if (l['x1'] - l['x0']) > 0.5 * W and len(l['text']) > (l['x1'] - l['x0']) / 6.5: continue   # paragraph lines are never labels
                if l['top'] >= t - 4 and l['bottom'] <= b + 4 and l['x0'] >= x0 - 60 and l['x1'] <= x1 + 60:
                    x0, x1 = min(x0, l['x0']), max(x1, l['x1']); t, b = min(t, l['top']), max(b, l['bottom'])
            # never cut through a caption or a paragraph line
            for l in lines:
                if not (l['bottom'] > t and l['top'] < b): continue
                if l in caps or ((l['x1'] - l['x0']) > 0.5 * W and len(l['text']) > (l['x1'] - l['x0']) / 6.5):
                    mid = (l['top'] + l['bottom']) / 2
                    if mid > (t + b) / 2: b = min(b, l['top'] - 4)
                    else: t = max(t, l['bottom'] + 1)
            if b - t < 30: continue
            figs.append({'box': (max(0, x0 - 6), max(0, t - 4), min(W, x1 + 6), min(H, b + 1)), 'cap': cap})
        # render crops
        im = None
        for f in figs:
            nfig += 1
            if im is None: im = page.to_image(resolution=200).original
            s = 200 / 72; x0, t, x1, b = f['box']
            crop = im.crop((int(x0 * s), int(t * s), int(x1 * s), int(b * s))).convert('L')
            if f.get('trim'):
                from PIL import ImageOps
                bb = ImageOps.invert(crop).point(lambda v: 255 if v > 40 else 0).getbbox()
                if bb: crop = crop.crop((max(0, bb[0] - 8), max(0, bb[1] - 8), min(crop.width, bb[2] + 8), min(crop.height, bb[3] + 8)))
            name = f'fig-{L:02d}-{nfig:02d}.png'
            crop = crop.quantize(16).convert('L') if False else crop
            crop.save(os.path.join(out, name), optimize=True)
            f['name'] = name
        # a "table" that sits inside a figure is the figure's frame, not a table
        tabs[:] = [tb for tb in tabs if not any(f['box'][1] < tb['box'][3] and tb['box'][1] < f['box'][3] and f['box'][0] < tb['box'][2] and tb['box'][0] < f['box'][2] for f in figs)]
        # display equations: centred lines with maths symbols or an equation number; neighbours that are centred short lines join the block
        MATHC = set('=⇒∫∑Σ≈≤≥→∆Δ∂√±×÷∞')
        EQNUM = re.compile(r'\(\s*\d+\s*\.\s*\d+\s*[a-z]?\s*\)\s*$')
        def in_fig(l):
            return any(f['box'][1] - 2 <= l['top'] and l['bottom'] <= f['box'][3] + 2 and l['x0'] >= f['box'][0] - 2 and l['x1'] <= f['box'][2] + 2 for f in figs)
        def is_text_line(l):
            words = set(w.lower() for w in re.findall(r'[A-Za-z]{4,}', re.sub(r'<[^>]+>', '', l['text'])))
            return len(words) >= 6
        cand = []
        for idx, l in enumerate(lines):
            if in_fig(l) or in_tab(l['x0'], l['top'], l['x1'], l['bottom']) or l in caps: continue
            plain = re.sub(r'<[^>]+>', '', l['text'])
            has_num = bool(EQNUM.search(plain))
            mathy = any(ch in MATHC for ch in plain)
            centred = l['x0'] >= 120
            if (has_num and not is_text_line(l)) or (mathy and centred and not is_text_line(l)):
                cand.append(idx)
        blocks = []
        for idx in cand:
            if blocks and idx <= blocks[-1][-1] + 3 and lines[idx]['top'] - lines[blocks[-1][-1]]['bottom'] < 16:
                blocks[-1].extend(range(blocks[-1][-1] + 1, idx + 1))
            else:
                blocks.append([idx])
        # grow each block over neighbouring centred short lines (fraction parts, continuation lines)
        def wordy(l):
            plain = re.sub(r'<[^>]+>', '', l['text'])
            return not any(ch in MATHC for ch in plain) and len(set(w.lower() for w in re.findall(r'[A-Za-z]{4,}', plain))) >= 3
        def joinable(l):
            return l['x0'] >= 120 and not is_text_line(l) and not wordy(l) and not in_fig(l) and l not in caps and not in_tab(l['x0'], l['top'], l['x1'], l['bottom'])
        eqs = []
        used = set()
        for blk in blocks:
            a, b = blk[0], blk[-1]
            while a - 1 >= 0 and joinable(lines[a - 1]) and lines[a]['top'] - lines[a - 1]['bottom'] < 9 and (a - 1) not in used: a -= 1
            while b + 1 < len(lines) and joinable(lines[b + 1]) and lines[b + 1]['top'] - lines[b]['bottom'] < 9: b += 1
            if any(i in used for i in range(a, b + 1)): continue
            used.update(range(a, b + 1))
            eqs.append(lines[a:b + 1])
        eqmarks = []
        for k, ls in enumerate(eqs):
            if im is None: im = page.to_image(resolution=200).original; scale = 200 / 72
            else: scale = im.width / page.width
            chars = [c for l in ls for c in l['chars']]
            numc, mathc = [], []
            for l in ls:
                plain = ''.join(c['text'] for c in l['chars'])
                m = EQNUM.search(plain)
                if m:
                    cut = len(plain.rstrip()) - len(m.group(0).strip())
                    # chars after the last "(" belong to the number
                    pos = max(i for i, c in enumerate(l['chars']) if c['text'] == '(')
                    numc += l['chars'][pos:]; mathc += l['chars'][:pos]
                else:
                    mathc += l['chars']
            def box(cs):
                return (min(c['x0'] for c in cs) - 3, min(c['top'] for c in cs) - 3, max(c['x1'] for c in cs) + 3, max(c['bottom'] for c in cs) + 3)
            # include any drawn fraction bars / radicals inside the block area
            mb = box(mathc) if mathc else box(chars)
            for o in page.lines + page.rects:
                if o['top'] >= mb[1] - 2 and o['bottom'] <= mb[3] + 2 and o['x0'] >= mb[0] - 40 and o['x1'] <= mb[2] + 40 and (o['x1'] - o['x0']) < 0.8 * W:
                    mb = (min(mb[0], o['x0'] - 2), mb[1], max(mb[2], o['x1'] + 2), mb[3])
            top, bot = mb[1], mb[3]
            if numc:
                nb = box(numc); top, bot = min(top, nb[1]), max(bot, nb[3])
            g1 = im.crop((int(mb[0] * scale), int(top * scale), int(mb[2] * scale), int(bot * scale))).convert('L')
            if numc:
                g2 = im.crop((int(nb[0] * scale), int(top * scale), int(nb[2] * scale), int(bot * scale))).convert('L')
                gap = 36
                out_im = Image.new('L', (g1.width + gap + g2.width, g1.height), 255); out_im.paste(g1, (0, 0)); out_im.paste(g2, (g1.width + gap, 0))
            else:
                out_im = g1
            neq = sum(1 for _ in eqmarks) + 1
            name = f'eq-{L:02d}-{pi+1:02d}-{neq:02d}.png'
            out_im.save(os.path.join(out, name), optimize=True)
            alt = ' '.join(re.sub(r'<[^>]+>', '', l['text']) for l in ls)
            eqmarks.append((ls[0]['top'], f"0|0|{round(ls[0]['top'])}|{round(ls[-1]['bottom'])}|[[EQ {name} | {alt}]]"))
            for l in ls: l['_eq'] = True
        # text outside figure boxes, in reading order; figure markers where the figure sits
        items = []
        for l in lines:
            if in_tab(l['x0'], l['top'], l['x1'], l['bottom']) or l.get('_eq'): continue
            if any(f['box'][1] - 2 <= l['top'] and l['bottom'] <= f['box'][3] + 2 and l['x0'] >= f['box'][0] - 2 and l['x1'] <= f['box'][2] + 2 for f in figs): continue
            tx = l['text']
            if re.fullmatch(r'Version 1 ME, IIT Kharagpur\s*\d*|\d+\s*Version 1 ME, IIT Kharagpur|\d{1,3}', tx.strip()): continue
            items.append((l['top'], f"{round(l['x0'])}|{round(l['x1'])}|{round(l['top'])}|{round(l['bottom'])}|{tx}"))
        for f in figs: items.append((f['box'][1], f"0|0|{round(f['box'][1])}|{round(f['box'][3])}|[[FIG {f['name']} | {f['cap']['text'] if f['cap'] else '?'}]]"))
        import json as _j
        items += eqmarks
        for tb in tabs: items.append((tb['box'][1], f"0|0|{round(tb['box'][1])}|{round(tb['box'][3])}|[[TABLE {_j.dumps(tb['rows'], ensure_ascii=False)}]]"))
        items.sort(key=lambda x: x[0])
        md.append(f"0|0|0|0|<!-- page {pi+1} -->\n" + "\n".join(t for _, t in items))
open(os.path.join(out, 'draft.txt'), 'w').write("\n".join(md))
print(pdf, 'figures:', nfig)
