"""Plans each READY-25 PREMIUM spec from the shot analysis (_edits/_hf/analysis/R25-NN.json) + the copy below.

  python hf_plan.py R25-01 ...   -> _edits/_hf/specs/R25-NN.json (prints any message it could not place)

Timing (Mehul's skill R2/R4/R10/R12): hook on frame 0 (biggest text) -> price readable by 1.0 s, held to >= 3 s ->
"worth it" rows -> optional line -> CTA with COD · Free delivery · 5-day exchange + Shop now, to the last frame.
Each message sits in a band that is free (no product) in EVERY shot it spans, inside y 270-1250; windows snap to cuts.
Our captions never show while a creator caption is on screen (Parth 2026-10-13).
"""
import json, os, sys
ROOT = 'E:/Z temps/Diorin Creative'
HF = f'{ROOT}/_edits/_hf'
TRUST = {'R25-11', 'R25-14', 'R25-15', 'R25-17', 'R25-18', 'R25-19', 'R25-22', 'R25-23', 'R25-24'}     # Parth: some videos, not all
NEED = {'hook2': 175, 'hook1': 112, 'price3': 300, 'price2': 235, 'price1': 140, 'pricecol': 360, 'row': 116, 'rowsH': 116, 'line': 92, 'cta3': 285, 'cta2': 176, 'trust': 72}
MARGIN = 12
SAFE_T, SAFE_B = 280, 1500          # Mehul's skill R7 (y 250-1536); hook/price/proof prefer the upper part
PAD = 40                           # keep text this far from the jewellery

# id: slug, product, music, still?, hook (lead, big), rows (from the product page only; design facts allowed), optional line, move
COPY = {
 'R25-01': dict(slug='SnakeSolitaire-Earrings-Gold', product=dict(handle='snake-and-solitaire-earring-gold', color='Gold', label='Snake & Solitaire Earring Set'), music='mixkit-1001.mp3',
                lead='Snake + solitaire.', big='Dono ek [set] mein.', rows=['Anti-tarnish', 'Waterproof', 'Everyday wear'], move='Proof stack'),
 'R25-02': dict(slug='RoyalGreen-Set-Silver', product=dict(handle='royal-green-square-necklace-silver', color='Silver', label='Royal Green Square Set'), music='mixkit-1030.mp3',
                lead='Ek silver set,', big='[saree] se [suit] tak.', rows=['Anti-tarnish', 'Waterproof', 'Lightweight'], move='Outfit underline sweep', voice=dict(until=7.93)),
 'R25-03': dict(slug='SnakeHead-Cuff-Gold', product=dict(handle='gold-snake-head-cuff-bracelet-gold', color='Gold', label='Snake Head Cuff Bracelet'), music='mixkit-1048.mp3',
                lead='Bold wrist.', big='[Zero] effort.', rows=['Anti-tarnish', 'Waterproof'], move='Proof stack'),
 'R25-04': dict(slug='OceanTail-Necklace-Silver', product=dict(handle='ocean-tail-necklace-silver', color='Silver', label='Ocean Tail Resin Necklace'), music='mixkit-1210.mp3', lead='Gale mein', big='chhoti si [whale]?', rows=['Whale-tail pendant', 'Resin detailing'], facts=['Whale-tail pendant', 'Resin detailing'], move='Question → price pop'),
 'R25-05': dict(slug='PartyLook-Gold', product=dict(collection='best-seller', label='Best sellers'), music='mixkit-288.mp3', lead='Party look,', big='[sorted].', move='Underline sweep'),
 'R25-06': dict(slug='SolitairePendant-Gold', product=dict(handle='brilliant-solitaire-crystal-pendant', color='Gold', label='Brilliant Solitaire Pendant'), music='mixkit-1012.mp3', lead='Close-up mein', big='aur [sundar].', rows=['18K gold plated', 'Anti-tarnish', 'Waterproof'], facts=['18K gold plated'], move='Proof stack'),
 'R25-07': dict(slug='Butterfly-Ring-Silver', product=dict(handle='two-butterfly-resin-ring-silver', color='Silver', label='Two Butterfly Resin Ring'), music='mixkit-480.mp3', lead='Ring pe', big='[butterfly] baitha hai?', rows=['Anti-tarnish', 'Waterproof', 'Everyday wear'], move='Question → price pop'),
 'R25-08': dict(slug='FlowerSolitaire-Necklace-Gold', product=dict(handle='flower-solitaire-necklace-gold', color='Gold', label='Flower Solitaire Necklace'), music='mixkit-872.mp3', lead='Phool sa pendant,', big='[roz] ke liye.', rows=['Lightweight', 'Flower solitaire'], facts=['Flower solitaire'], move='Underline sweep'),
 'R25-09': dict(slug='OpalCuff-Silver-Stack', product=dict(handle='curve-opal-open-cuff-bracelet-silver', color='Silver', label='Curve Opal Open Cuff'), music='mixkit-1029.mp3', lead='Haath pe', big='itna [sab]?', rows=['Anti-tarnish', 'Waterproof'], move='Proof stack'),
 'R25-10': dict(slug='IronDrop-Earrings-Gold', product=dict(handle='iron-drop-earrings-gold', color='Gold', label='Iron Drop Earrings'), music='mixkit-1138.mp3', lead='Blue dress?', big='[Gold] hi pehno.', rows=['Anti-tarnish', 'Waterproof'], move='Underline sweep'),
 'R25-11': dict(slug='Panther-Bracelet-Gold', product=dict(handle='the-empress-panther-duo-chain-gold-bracelet', color='Gold', label='Empress Panther Duo-Chain Bracelet'), music='mixkit-1164.mp3',
                lead='Do chains.', big='Ek [panther].', rows=['Anti-tarnish', 'Waterproof'], move='Proof stack'),
 'R25-12': dict(slug='SunKissedBird-Ring-Gold', product=dict(handle='the-sun-kissed-bird-statement-ring-gold', color='Gold', label='Sun-Kissed Bird Statement Ring'), music='mixkit-131.mp3',
                lead='Look closer.', big="It's a [bird].", rows=['Anti-tarnish', 'Waterproof', 'Everyday wear'], move='Underline sweep'),
 'R25-13': dict(slug='HeartShape-Earrings-Gold', product=dict(handle='heart-shape-earrings-gold', color='Gold', label='Heart Shape Earrings'), music='mixkit-15.mp3',
                lead='Tiny hearts.', big='Look [closer].', rows=['Anti-tarnish', 'Waterproof', 'Everyday wear'], move='Underline sweep'),
 'R25-14': dict(slug='PearlEvilEye-Earrings-Gold', product=dict(handle='pearl-evil-eye-earrings-gold', color='Gold', label='Pearl Evil Eye Earrings'), music='mixkit-416.mp3',
                lead='Meet my', big='everyday [evil eye].', rows=['Anti-tarnish', 'Waterproof', 'Pearl detailing'], facts=['Pearl detailing'], move='Proof stack'),
 'R25-15': dict(slug='Hamsa-Necklace-Gold', product=dict(handle='hamsa-evil-eye-double-layer-necklace-gold', color='Gold', label='Hamsa Evil Eye Layer Necklace'), music='mixkit-201.mp3',
                lead='Hamsa + evil eye.', big='[One] chain.', rows=['Double layer', 'Everyday wear'], facts=['Double layer'], move='Underline sweep', no_name=True),
 'R25-16': dict(slug='OceanGlow-EvilEye-Gold', product=dict(handle='ocean-glow-mandala-evil-eye-necklace-gold', color='Gold', label='Ocean Glow Evil Eye Necklace'), music='mixkit-207.mp3',
                lead='Evil eye pehna,', big='matlab [pata] hai?', rows=['Anti-tarnish', 'Everyday wear'], move='Question → price pop'),
 'R25-17': dict(slug='Hamsa-Necklace-Silver', product=dict(handle='hamsa-evil-eye-necklace-silver', color='Silver', label='Hamsa Evil Eye Layer Necklace'), music='mixkit-228.mp3',
                lead='Hamsa + evil eye,', big='ab [silver] mein.', rows=['Anti-tarnish', 'Lightweight'], move='Underline sweep'),
 'R25-18': dict(slug='OceanGlow-EvilEye-Silver', product=dict(handle='ocean-glow-mandala-evil-eye-necklace-silver', color='Silver', label='Ocean Glow Evil Eye Necklace'), music='mixkit-284.mp3',
                lead='Pasand nahi aaya?', big='[5-day] exchange.', rows=['Lightweight', 'Everyday wear'], move='Proof stack'),
 'R25-19': dict(slug='CrossTag-Necklace-Silver', product=dict(handle='crystal-cross-tag-necklace-gold', color='Silver', label='Crystal Cross Tag Necklace'), music='mixkit-327.mp3',
                lead='Tag + cross =', big='[everyday] glow.', rows=['Crystal cross + tag', 'Everyday wear'], facts=['Crystal cross + tag'], move='Underline sweep'),
 'R25-20': dict(slug='RoyalGreen-Set-Gold', product=dict(handle='royal-green-square-necklace-and-earring-set-gold', color='Gold', label='Royal Green Square Set'), music='mixkit-427.mp3',
                lead='Diwali look,', big='ek [set] mein.', rows=['Necklace + earrings', 'Green square stones'], facts=['Necklace + earrings', 'Green square stones'], move='Proof stack'),
 'R25-21': dict(slug='EvilEye-Pieces', product=dict(collection='evil-eye-collection', label='Evil eye pieces'), music='mixkit-473.mp3', lead='Nazar se door.', big='[Roz].', move='Underline sweep'),
 'R25-22': dict(slug='SunKissedBird-Ring-Silver', product=dict(handle='the-sun-kissed-bird-statement-ring-gold', color='Silver', label='Sun-Kissed Bird Statement Ring'), music='mixkit-476.mp3',
                lead='A bird', big='on your [finger]?', rows=['Anti-tarnish', 'Waterproof', 'Everyday wear'], move='Question → price pop'),
 'R25-23': dict(slug='FairytaleMouse-Bracelet-Gold', product=dict(handle='fairytale-mouse-charm-bracelet-gold', color='Gold', label='Fairytale Mouse Charm Bracelet'), music='mixkit-487.mp3',
                lead='Fairytale charm,', big='[everyday] wear.', rows=['Anti-tarnish', 'Waterproof'], move='Proof stack'),
 'R25-24': dict(slug='NailCuff-Silver', product=dict(handle='modern-nail-design-crystal-cuff-bracelet', color='Silver', label='Nail Design Crystal Cuff'), music='mixkit-523.mp3',
                lead='The nail cuff,', big='in [silver].', rows=['Waterproof', 'Crystal nail design'], facts=['Crystal nail design'], move='Underline sweep'),
 'R25-25': dict(slug='NailCuff-Gold', product=dict(handle='modern-nail-design-crystal-cuff-bracelet', color='Gold', label='Nail Design Crystal Cuff'), music='mixkit-659.mp3',
                lead='Yes,', big="it's a [nail].", rows=['Waterproof', 'Crystal nail design'], facts=['Crystal nail design'], move='Question → price pop'),
}


def shot_free(s, mode='both'):
    """Free y-intervals of one shot: above/below the product's y-range, plus the analyst's own free bands (gaps between pieces)."""
    if mode == 'analyst' and s.get('free_bands'):            # the analyst's bands avoid faces too: try them first
        return sorted((max(SAFE_T, (b['y'] if isinstance(b, dict) else b)[0]), min(SAFE_B, (b['y'] if isinstance(b, dict) else b)[1])) for b in s['free_bands'])
    py = s.get('product_y'); out = []
    parts = s.get('product_parts')
    if parts:                                                  # separate pieces: the gaps between them are free too
        ys = sorted((p['y'] if isinstance(p, dict) else p) for p in parts)
        edge = SAFE_T
        for y0, y1 in ys:
            if y0 - PAD > edge: out.append((edge, y0 - PAD))
            edge = max(edge, y1 + PAD)
        if edge < SAFE_B: out.append((edge, SAFE_B))
        py = None
    elif not py: out.append((SAFE_T, SAFE_B))
    if py:
        if py[0] - PAD > SAFE_T: out.append((SAFE_T, py[0] - PAD))
        if py[1] + PAD < SAFE_B: out.append((py[1] + PAD, SAFE_B))
    for b in s.get('free_bands', []):
        y = b['y'] if isinstance(b, dict) else b
        out.append((max(SAFE_T, y[0]), min(SAFE_B, y[1])))
    out.sort(); merged = []
    for a, b in out:
        if merged and a <= merged[-1][1]: merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        elif b > a: merged.append((a, b))
    return merged


def free_in(shots, t0, t1, mode='both'):
    """Free y-intervals common to every shot overlapping [t0, t1)."""
    cur = [(SAFE_T, SAFE_B)]
    for s in shots:
        if s['t1'] <= t0 + 0.02 or s['t0'] >= t1 - 0.02: continue
        nxt = []
        for a, b in cur:
            for c, d in shot_free(s, mode):
                lo, hi = max(a, c), min(b, d)
                if hi - lo > 0: nxt.append((lo, hi))
        cur = nxt
    return cur


def light(shots, t0, t1, y0, y1):
    for s in shots:
        if s['t1'] <= t0 or s['t0'] >= t1: continue
        for b in s.get('free_bands', []):
            if isinstance(b, dict) and b.get('bg') in ('light', 'mixed') and b['y'][0] < y1 and b['y'][1] > y0: return True
    return False


def place(shots, t0, t1, need, prefer, taken=(), modes=('analyst', 'both')):
    """Pick y,h for a block of height `need` in a band free over [t0,t1); avoid `taken` blocks shown at the same time.
    Pass 1 uses the analyst's free bands (no faces); pass 2 also the space around the product."""
    for mode in modes:
        best = None
        for a, b in free_in(shots, t0, t1, mode):
            a2, b2 = a + MARGIN, b - MARGIN
            segs = [(a2, b2)]
            for (c, d) in taken:
                segs = [x for s0, s1 in segs for x in ((s0, min(s1, c - 20)), (max(s0, d + 20), s1)) if x[1] - x[0] > 0]
            for s0, s1 in segs:
                if s1 - s0 < need: continue
                y = s0 if prefer == 'top' else (s1 - need if prefer == 'bottom' else (s0 + s1 - need) / 2)
                score = {'top': y, 'bottom': -y, 'mid': abs(y + need / 2 - 760)}[prefer]
                if best is None or score < best[0]: best = (score, int(y), int(need))
        if best: return best[1], best[2]
    return None


def snap(cuts, t, lo, hi):
    c = [x for x in cuts if lo <= x <= hi]
    return min(c, key=lambda x: abs(x - t)) if c else t


def plan(vid, hero=None):
    an = json.load(open(f'{HF}/analysis/{vid}.json', encoding='utf-8'))
    cp = dict(COPY[vid]); shots = an['shots']; D = an.get('total') or shots[-1]['t1']
    cuts = sorted({round(s['t0'], 2) for s in shots} | {round(D, 2)})
    product = cp.get('product') or (hero or {}).get('product') or (dict(collection='evil-eye-collection', label='Evil eye pieces') if vid == 'R25-21' else dict(collection='best-seller', label='Best sellers'))
    rows = cp.get('rows') or (hero or {}).get('rows') or []
    col_video = not product.get('handle')
    if col_video and not rows: rows = ['Free delivery', 'COD', '5-day exchange']        # collection: delivery proof rows (skill's proof stack)
    facts = cp.get('facts', []) + (hero or {}).get('facts', [])
    blocked = [(c['t0'], c['t1']) for c in an.get('creator_text', [])]
    msgs, problems = [], []

    def add(mid, kind, t0, t1, need, prefer, taken=(), modes=('analyst', 'both'), **kw):
        for b0, b1 in blocked:                                 # creator caption on screen -> our text waits
            if t0 < b1 and t1 > b0:
                if t0 >= b0: t0 = b1 + 0.1
                else: t1 = b0 - 0.05
        if t1 - t0 < 1.3: return None
        p = place(shots, t0, t1, need, prefer, taken, modes)
        if not p: return None
        m = dict(id=mid, kind=kind, t=[round(t0, 3), round(t1, 3)], y=p[0], h=p[1], **kw)
        m['bg'] = 'light' if light(shots, t0, t1, p[0], p[0] + p[1]) else 'dark'
        msgs.append(m); return m

    def search(mid, kind, starts, lo, hi, target, variants, prefer, taken=(), must_end=None, looks_first=False, cap=None, **kw):
        """Earliest start that fits; for that start the end closest to `target` length (cuts or the given end).
        looks_first: try every size in face-free bands before any size around the product."""
        if looks_first:
            m = _search(mid, kind, starts, lo, hi, target, variants, prefer, taken, must_end, ('analyst',), cap, **kw)
            if m: return m
            m = split(mid, kind, starts, lo, hi, target, variants, prefer, must_end or None, cap=cap, taken=taken, **kw)
            if m: return m
        m = _search(mid, kind, starts, lo, hi, target, variants, prefer, taken, must_end, ('analyst', 'both') if not looks_first else ('both',), cap, **kw)
        if m: return m
        problems.append(f'{mid}: not placed'); return None

    def split(mid, kind, starts, lo, hi, target, variants, prefer, must_end, cap=None, taken=(), **kw):
        """The message moves at the cuts: each shot-part sits in that shot's face-free band (skill R1: a caption may move between shots)."""
        for strict in (True, False):                     # strict: every part in a face-free band
          for t0 in starts[:3]:
            t1 = must_end or min(cap or D, t0 + target)
            edges = [t0] + [c for c in cuts if t0 + 0.05 < c < t1 - 0.05] + [t1]
            for need, ex in variants:
                parts = []
                for a, b in zip(edges, edges[1:]):
                    tk = taken if a < h_end_box[0] else ()
                    p = place(shots, a, b, need, prefer, tk, ('analyst',)) or (None if strict else place(shots, a, b, need, prefer, tk, ('both',)))
                    if not p: break
                    if parts and abs(parts[-1][2] - p[0]) <= 40: parts[-1][1] = b          # same spot: one part
                    else: parts.append([a, b, p[0], p[1]])
                else:
                    if parts[0][1] - parts[0][0] < 1.0 or len(parts) > 2 or min(b - a for a, b, *_ in parts) < 0.8: continue
                    for k, (a, b, y, h) in enumerate(parts):
                        q = dict(kw); q.update(ex)
                        m = dict(id=mid if k == 0 else f'{mid}{k + 1}', kind=kind, t=[round(a, 3), round(b, 3)], y=y, h=h, **q)
                        if k < len(parts) - 1: m['hold'] = True
                        if k > 0: m['cont'] = True
                        m['bg'] = 'light' if light(shots, a, b, y, y + h) else 'dark'
                        msgs.append(m)
                    return msgs[-1]
        return None

    def _search(mid, kind, starts, lo, hi, target, variants, prefer, taken, must_end, modes, cap=None, **kw):
        for t0 in starts:
            ends = [must_end] if must_end else sorted({x for x in cuts if t0 + lo <= x <= t0 + hi} | ({t0 + target} if t0 + target <= D else set()),
                                                      key=lambda x: abs(x - t0 - target))
            if cap: ends = [x for x in ends if x <= cap + 0.01] or [cap]
            for t1 in ends:
                for need, ex in variants:
                    q = dict(kw); q.update(ex)
                    m = add(mid, kind, t0, min(t1, D), need, prefer, taken, modes, **q)
                    if m: return m
        return None

    def starts_from(t, until):
        return [t] + [c + 0.02 for c in cuts if t < c + 0.02 <= until]

    h_end_box = [0.0]
    one = cp['lead'] + ' ' + cp['big']
    hk = search('hook', 'hook', [0.0], 1.8, 3.0, 2.4, [(NEED['hook2'], dict(lead=cp['lead'], big=cp['big'])), (NEED['hook1'], dict(big=one))], 'top', looks_first=True)
    h_end = hk['t'][1] if hk else 0.0
    h_end_box[0] = h_end
    taken = [(hk['y'], hk['y'] + hk['h'])] if hk else []
    tr = None
    if vid in TRUST and hk:
        free0 = free_in(shots, 0, h_end); y_up = hk['y'] - NEED['trust'] - 12; y_dn = hk['y'] + hk['h'] + 12
        if y_up >= SAFE_T and any(a <= y_up and hk['y'] <= b for a, b in free0): tr = dict(y=y_up, end=h_end)
        elif any(a <= y_dn and y_dn + NEED['trust'] <= b for a, b in free0): tr = dict(y=y_dn, end=h_end)
        if tr: taken.append((tr['y'], tr['y'] + NEED['trust']))
    col = not product.get('handle')
    pv = [(NEED['pricecol'], {})] if col else [(NEED['price3'], {}), (NEED['price2'], dict(noname=True)), (NEED['price1'], dict(mini=True))]
    pr = search('price', 'price', [1.0], 2.0, 4.4, 3.4, pv, 'top', taken, tag='', looks_first=True)   # next to the hook, by 1.0 s; face-free first
    if pr: problems.pop() if problems and problems[-1].startswith('price') else None
    if not pr:
        problems.pop() if problems and problems[-1].startswith('price') else None
        pr = search('price', 'price', starts_from(h_end, D - 5.0), 1.4, 3.6, 2.6 if D >= 9.5 else 1.9, pv, 'top', tag='', looks_first=True)
    t = (pr['t'][1] if pr else h_end) + 0.05
    if rows:
        n3 = min(len(rows), 3)
        rv = [(NEED['row'] * n3 + 16 * (n3 - 1), dict(rows=rows[:3])), (NEED['rowsH'], dict(rows=rows[:2], inline=True)), (NEED['row'], dict(rows=[' · '.join(rows[:2])]))]
        rm = search('proof', 'rows', starts_from(t, D - 3.4), 1.4, 3.4, 2.6, rv, 'top', looks_first=True, cap=D - 2.0)
        if rm: t = rm['t'][1] + 0.05
    ctr = dict(ctrust='Trusted by 2 Lakh+ customers') if col_video else {}
    cv = [(NEED['cta3'], dict(ctr)), (NEED['cta2'], dict(ctr, lite=True))]
    if D - t > 4.8 and product.get('handle') and not cp.get('no_name'):                  # long tail: product name line before the CTA
        nm = search('name', 'line', starts_from(t, D - 4.0), 1.5, 2.6, 2.0, [(NEED['line'], dict(text=product.get('label', 'Diorin')))], 'mid', looks_first=True)
        if nm: t = nm['t'][1] + 0.05
        else: problems.pop()
    cm = search('cta', 'cta', [x for x in starts_from(t, D - 1.5) if D - x <= 4.2] or [max(t, D - 3.5)], 0, 99, 99, cv, 'bottom', must_end=D, looks_first=True)
    spec = dict(id=vid, slug=cp['slug'], src=an['src'], segs=an['segs'], product=product, music=cp['music'], still=an.get('still', an['segs'][0][0] + 1.0),
                design_facts=facts, move=cp.get('move'), msgs=msgs)
    if cp.get('voice'): spec['voice'] = cp['voice']
    if tr: spec['trust'] = tr
    os.makedirs(f'{HF}/specs', exist_ok=True)
    json.dump(spec, open(f'{HF}/specs/{vid}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return spec, problems


if __name__ == '__main__':
    heroes = {}
    hp = f'{HF}/analysis/hero-products.json'
    if os.path.exists(hp): heroes = json.load(open(hp, encoding='utf-8')).get('_specs', {})
    for v in sys.argv[1:]:
        try:
            sp, pb = plan(v, heroes.get(v))
            print(v, 'D', sp['segs'], '| msgs:', ', '.join(f"{m['id']} {m['t'][0]}-{m['t'][1]} y{m['y']}+{m['h']}" for m in sp['msgs']), '| PROBLEMS:' if pb else '', '; '.join(pb))
        except FileNotFoundError as e:
            print(v, 'no analysis yet')
