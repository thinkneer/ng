"""Build text lines from characters, keeping small sub/superscript characters with their line."""
import statistics
def build_lines(page):
    chars = [c for c in page.chars if c['text'].strip() or c['text'] == ' ']
    # fake-bold text is drawn twice with a tiny offset: keep one copy
    seen = {}
    uniq = []
    for c in chars:
        k = (c['text'], round(c['x0'] / 1.5), round(c['top'] / 1.5))
        if k in seen: continue
        seen[k] = 1; uniq.append(c)
    chars = uniq
    if not chars: return []
    sizes = [round(c['size'], 1) for c in chars if c['text'].strip()]
    main = statistics.mode(sizes) if sizes else 12
    big = [c for c in chars if c['size'] >= 0.8 * main or not c['text'].strip()]
    small = [c for c in chars if c['size'] < 0.8 * main and c['text'].strip()]
    # group big chars into lines by vertical overlap
    big.sort(key=lambda c: (round(c['top']), c['x0']))
    lines = []
    for c in big:
        for L in lines:
            ov = min(L['bottom'], c['bottom']) - max(L['top'], c['top'])
            if ov > 0.5 * min(L['bottom'] - L['top'], c['bottom'] - c['top']):
                L['chars'].append(c); L['top'] = min(L['top'], c['top']); L['bottom'] = max(L['bottom'], c['bottom']); break
        else:
            lines.append({'top': c['top'], 'bottom': c['bottom'], 'chars': [c]})
    # attach small chars to the nearest line (sub: just below the baseline; sup: just above)
    for c in small:
        best = None; bd = 9e9
        for L in lines:
            if c['x0'] < min(x['x0'] for x in L['chars']) - 30 or c['x0'] > max(x['x1'] for x in L['chars']) + 30: continue
            mid = (c['top'] + c['bottom']) / 2
            d = abs(mid - (L['top'] + L['bottom']) / 2)
            if d < bd: bd, best = d, L
        if best is not None and bd < 0.9 * (best['bottom'] - best['top']) + 2:
            c = dict(c); mid = (c['top'] + c['bottom']) / 2
            c['_k'] = 'sub' if mid > (best['top'] + best['bottom']) / 2 else 'sup'
            best['chars'].append(c)
        else:
            lines.append({'top': c['top'], 'bottom': c['bottom'], 'chars': [c]})
    out = []
    for L in sorted(lines, key=lambda l: l['top']):
        cs = sorted(L['chars'], key=lambda c: c['x0'])
        text = ''; prev = None; mode = None
        for c in cs:
            k = c.get('_k')
            if prev is not None and c['x0'] - prev['x1'] > 0.22 * max(c['size'], prev['size']) and not text.endswith(' ') and c['text'] != ' ':
                if mode: text += f'</{mode}>'; mode = None
                text += ' '
            if k != mode:
                if mode: text += f'</{mode}>'
                if k: text += f'<{k}>'
                mode = k
            text += c['text']; prev = c
        if mode: text += f'</{mode}>'
        text = ' '.join(text.split())
        vis = [c for c in cs if c['text'].strip()] or cs
        if text: out.append({'text': text, 'x0': min(c['x0'] for c in vis), 'x1': max(c['x1'] for c in vis), 'top': min(c['top'] for c in vis), 'bottom': max(c['bottom'] for c in vis), 'chars': vis})
    return out
