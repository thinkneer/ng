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
            rows_ = [[(c or '').replace('\n', ' ').strip() for c in r] for r in tb.extract()]
            if len(rows_) >= 2 and len(rows_[0]) >= 2 and (b - t) > 20:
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
        for cl in merge2(g):
            c = cl['b']
            if (c[3] - c[1]) <= 25 or (c[2] - c[0]) <= 40: continue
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
            if im is None: im = page.to_image(resolution=160).original
            s = 160 / 72; x0, t, x1, b = f['box']
            crop = im.crop((int(x0 * s), int(t * s), int(x1 * s), int(b * s))).convert('L')
            name = f'fig-{L:02d}-{nfig:02d}.png'
            crop = crop.quantize(16).convert('L') if False else crop
            crop.save(os.path.join(out, name), optimize=True)
            f['name'] = name
        # text outside figure boxes, in reading order; figure markers where the figure sits
        items = []
        for l in lines:
            if in_tab(l['x0'], l['top'], l['x1'], l['bottom']): continue
            if any(f['box'][1] - 2 <= l['top'] and l['bottom'] <= f['box'][3] + 2 and l['x0'] >= f['box'][0] - 2 and l['x1'] <= f['box'][2] + 2 for f in figs): continue
            tx = l['text']
            if re.fullmatch(r'Version 1 ME, IIT Kharagpur\s*\d*|\d+\s*Version 1 ME, IIT Kharagpur|\d{1,3}', tx.strip()): continue
            items.append((l['top'], f"{round(l['x0'])}|{round(l['x1'])}|{round(l['top'])}|{round(l['bottom'])}|{tx}"))
        for f in figs: items.append((f['box'][1], f"0|0|{round(f['box'][1])}|{round(f['box'][3])}|[[FIG {f['name']} | {f['cap']['text'] if f['cap'] else '?'}]]"))
        import json as _j
        for tb in tabs: items.append((tb['box'][1], f"0|0|{round(tb['box'][1])}|{round(tb['box'][3])}|[[TABLE {_j.dumps(tb['rows'], ensure_ascii=False)}]]"))
        items.sort(key=lambda x: x[0])
        md.append(f"0|0|0|0|<!-- page {pi+1} -->\n" + "\n".join(t for _, t in items))
open(os.path.join(out, 'draft.txt'), 'w').write("\n".join(md))
print(pdf, 'figures:', nfig)
