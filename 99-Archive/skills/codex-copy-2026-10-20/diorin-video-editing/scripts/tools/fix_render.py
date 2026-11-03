"""Fix pass for existing videos (v2). Re-renders one video from its spec with the review fixes; the original stays untouched.

  python fix_render.py CAT-RING-B-GuessPrice     -> _edits/FIXED/CAT-RING-B-GuessPrice-v2.mp4 + _check-frames (1 fps sheet)

Fixes vs BATCH-2 (review 2026-10-13):
  - no cream logo on the footage (end card keeps the rose logo)
  - hook fully visible on frame 0 (no fade-in); card swaps are instant (no half-faded ghosts)
  - % OFF stamp placed per item in an empty band (stamp_y), never on the product
  - longer guess window + "comment your guess" chip; ding on every reveal
  - bigger small text (name, colour line, strip)
  - overlays end before the cross-fade, so the end card never shows doubled text
  - live prices re-read on render day; temp files in _tools/_tmp (not a session scratchpad)
"""
import json, os, sys
import batch2_render as b2
from PIL import Image, ImageDraw

TOOLS = b2.TOOLS
b2.OUT = f'{b2.ROOT}/_edits/FIXED'
b2.CHECK = f'{b2.OUT}/_check-frames'
b2.TMP = f'{TOOLS}/_tmp'
W, H, CREAM, INK, GREY, ROSE, ROSE_D = b2.W, b2.H, b2.CREAM, b2.INK, b2.GREY, b2.ROSE, b2.ROSE_D
font, rrect, rupee = b2.font, b2.rrect, b2.rupee


def item_card(o, num=None, y=1290, hide_price=False):
    """Bottom product card, v2: no logo, larger name / colour / strip text."""
    im = b2.canvas(); d = ImageDraw.Draw(im); x0 = 56
    fn, fsub, fp, fs = font(b2.SANS_SB, 48), font(b2.SANS, 38), font(b2.SANS_B, 92), font(b2.SANS, 46)
    name = o['name']; sub = o['color'] + ('  ·  18K gold plated' if o['color'] == 'Gold' else '')
    price = '₹ ? ? ?' if hide_price else rupee(o['price'])
    cmp = None if hide_price or not o['pct'] else rupee(o['cmp'])
    w = max(fn.getlength(name), fsub.getlength(sub), fp.getlength(price) + (fs.getlength(cmp) + 24 if cmp else 0)) + 80
    off = 130 if num is not None else 0
    rrect(d, (x0 + off, y, x0 + off + w, y + 270), 30, CREAM + (246,))
    d.text((x0 + off + 36, y + 22), name, font=fn, fill=INK)
    d.text((x0 + off + 36, y + 80), sub, font=fsub, fill=GREY)
    d.text((x0 + off + 34, y + 122), price, font=fp, fill=ROSE_D if hide_price else INK)
    if cmp:
        b2.strike_text(d, (x0 + off + 34 + fp.getlength(price) + 24, y + 166), cmp, fs, GREY)
        bt = f"{o['pct']}% OFF"; fb = font(b2.SANS_B, 40); bw = fb.getlength(bt) + 48
        rrect(d, (x0 + off + w - bw + 14, y - 32, x0 + off + w + 14, y + 34), 33, ROSE)
        d.text((x0 + off + w - bw / 2 + 14, y + 1), bt, font=fb, fill=(255, 255, 255), anchor='mm')
    if num is not None:
        d.ellipse((x0, y + 70, x0 + 118, y + 188), fill=ROSE)
        d.text((x0 + 59, y + 129), str(num), font=font(b2.BLACK_F, 74), fill=(255, 255, 255), anchor='mm')
    strip = b2.r25.STRIP; fst = font(b2.SANS_SB, 38); sw = fst.getlength(strip) + 70
    rrect(d, (x0, 1600, x0 + sw, 1670), 35, (43, 32, 36, 215)); d.text((x0 + 35, 1635), strip, font=fst, fill=CREAM, anchor='lm')
    return b2.shadowed(im, rad=14, alpha=80)


def overlay(body, events, out):
    """events: (png, start, end, slide_px, fade_in, fade_out). fade 0 = hard cut (no ghost frames)."""
    d = b2.dur_of(body); cmd = ['ffmpeg', '-v', 'error', '-y', '-i', body]; fc, last = [], '0:v'
    for k, (png, a, b, slide, fin, fout) in enumerate(events):
        b = min(b, d)
        cmd += ['-loop', '1', '-t', f'{d:.3f}', '-i', png]
        fades = [f'fade=t=in:st={a:.3f}:d={fin}:alpha=1'] if fin else []
        if fout and b < d - 0.05: fades.append(f'fade=t=out:st={b - fout:.3f}:d={fout}:alpha=1')
        fc.append(f"[{k + 1}:v]format=rgba{',' + ','.join(fades) if fades else ''}[c{k}]")
        y = f"'if(lt(t,{a}),0,{slide}*max(0,1-(t-{a})/0.25))'" if slide else '0'
        fc.append(f"[{last}][c{k}]overlay=x=0:y={y}:shortest=1:enable='between(t,{a:.3f},{b - 0.001:.3f})'[v{k}]"); last = f'v{k}'
    b2.run(cmd + ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(b2.FPS), out])
    return out


def sheet_1fps(name, path):
    """QA: one frame per second over the whole video (the 9-frame sheet missed problems)."""
    os.makedirs(b2.CHECK, exist_ok=True)
    b2.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf', "fps=1,scale=270:480,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='%{pts\\:hms}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x4",
            '-frames:v', '1', f'{b2.CHECK}/{name}-1fps.jpg'])


def level(path):
    """Final loudness pass: SFX on top of the music pushed the mix above -14 LUFS."""
    tmp = path[:-4] + '.lvl.mp4'
    b2.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', tmp])
    os.replace(tmp, path)


def live_prices(handles):
    P = {}
    for h in handles:
        dd = b2.get(f'https://diorin.com/products/{h}.js')
        P[h] = {'title': dd['title'], 'variants': {v['title']: {'price': v['price'] / 100, 'cmp': (v['compare_at_price'] or 0) / 100, 'available': v['available']} for v in dd['variants']}}
    return P


def render_guess_v2(sp):
    tmp = f"{b2.TMP}/{sp['id']}"; os.makedirs(tmp, exist_ok=True)
    P = live_prices([it['handle'] for it in sp['items']])
    offers = [b2.pdp_offer(P, it['handle'], it['color'], it['label']) for it in sp['items']]
    parts, spans, t = [], [], 0.0
    for it in sp['items']:
        src = b2.src_path(it['src']); t0 = t
        for j, (a, b) in enumerate(it['segs']):
            parts.append(b2.cut(src, a, b, f'{tmp}/p{len(parts)}.mp4', z=(1.12, 1.4) if j == 0 else None)); t += b - a
        spans.append((t0, t))
    body = b2.concat(parts, f'{tmp}/body.mp4'); d = b2.dur_of(body)
    stop = d - 0.45                                    # overlays leave before the 0.4-s cross-fade into the end card
    h1, _ = b2.h1_card(sp['h1'], sp['h1_style'], 250, sp.get('h1_sub')); h1.save(f'{tmp}/h1.png')
    ev = [(f'{tmp}/h1.png', 0.0, 2.6, 0, 0, 0.15)]    # frame 0 already shows the hook
    b2.chip(sp.get('ask', 'Apna guess comment karo'), 1130, ROSE_D).save(f'{tmp}/ask.png')
    _, dg, wh = b2.sfx(tmp); fx, stills, reveals = [], [], []
    for i, ((t0, t1), o, it) in enumerate(zip(spans, offers, sp['items'])):
        rv = t0 + it['reveal_s'] if 'reveal_s' in it else t0 + (t1 - t0) * it.get('reveal_at', sp.get('reveal_at', 0.64)); end_i = min(t1, stop)
        item_card(o, i + 1, hide_price=True).save(f'{tmp}/q{i}.png'); item_card(o, i + 1).save(f'{tmp}/ic{i}.png')
        ev.append((f'{tmp}/q{i}.png', max(t0, 0.5), rv, 50, 0.15, 0))
        ev.append((f'{tmp}/ask.png', max(t0, 2.6) + 0.2, rv, 30, 0.15, 0))
        ev.append((f'{tmp}/ic{i}.png', rv, end_i, 0, 0, 0.15 if end_i < stop else 0))
        b2.stamp(f"{o['pct']}% OFF" if o['pct'] else rupee(o['price']), angle=-7, y=it.get('stamp_y', 960), size=110).save(f'{tmp}/st{i}.png')
        ev.append((f'{tmp}/st{i}.png', rv, min(end_i, rv + it.get('stamp_s', 1.4)), 0, 0.06, 0.12))
        fx += [(wh, rv - 0.12, 0.45), (dg, rv, 0.6)]; reveals.append(round(rv, 2))
        stills.append((b2.still(b2.src_path(it['src']), it['segs'][0][0] + 1.0, f'{tmp}/still{i}.png'), o))
    ovl = overlay(body, ev, f'{tmp}/ov.mp4')
    cat = sp['cat']; col = 'best-seller' if cat == 'set' else cat
    end = b2.end_card_multi(stills, 'Diwali Sale is live', f"{b2.CAT_LABEL[cat]} · {len(offers)} favourites", f'diorin.com/collections/{col}', tmp)
    final, total, off = b2.finish(ovl, end, None, sp['music'], sp['id'] + '-v2', tmp, sfx=fx)
    level(final)
    sheet_1fps(sp['id'] + '-v2', final)
    return dict(id=sp['id'] + '-v2', file=os.path.basename(final), dur=total, music=sp['music'], music_from=off, reveals=reveals,
                prices=[f"{o['name']} {rupee(o['price'])} (was {rupee(o['cmp'])}, {o['pct']}% OFF)" for o in offers])


# ---------------- v3: Instagram Reels safe layout ----------------
SAFE_T, SAFE_B, SAFE_L, SAFE_R = 290, 1230, 70, 1010     # Meta Reels: keep text out of top 14%, bottom 35%, 6% sides
CARD_H = 300

def item_card_safe(o, num, pos='low', hide_price=False):
    """Product card inside the safe band. The trust line (COD · Free delivery · 5-day exchange) lives INSIDE the card;
    while the price is hidden that line asks for a comment instead. % OFF is a badge inside the card, never floating on the product."""
    im = b2.canvas(); d = ImageDraw.Draw(im)
    y = SAFE_T if pos == 'top' else SAFE_B - CARD_H
    bx0 = SAFE_L; cx = SAFE_L + 132                               # number bubble, then the card
    fn, fsub, fp, fs, fb, fl = font(b2.SANS_SB, 46), font(b2.SANS, 36), font(b2.SANS_B, 90), font(b2.SANS, 44), font(b2.SANS_B, 42), font(b2.SANS_SB, 34)
    name = o['name']; sub = o['color'] + ('  ·  18K gold plated' if o['color'] == 'Gold' else '')
    line = 'Apna guess comment karo' if hide_price else b2.r25.STRIP
    if hide_price: price_w = fp.getlength('₹ ? ? ?')
    else:
        price_w = fp.getlength(rupee(o['price'])) + ((24 + fs.getlength(rupee(o['cmp'])) + 28 + fb.getlength(f"{o['pct']}% OFF") + 44) if o['pct'] else 0)
    # the hidden and revealed cards share one width so the swap doesn't jump
    w_rev = fp.getlength(rupee(o['price'])) + ((24 + fs.getlength(rupee(o['cmp'])) + 28 + fb.getlength(f"{o['pct']}% OFF") + 44) if o['pct'] else 0)
    w = min(SAFE_R - cx, max(fn.getlength(name), fsub.getlength(sub), price_w, w_rev, fl.getlength(b2.r25.STRIP), fl.getlength(line)) + 72)
    rrect(d, (cx, y, cx + w, y + CARD_H), 30, CREAM + (248,))
    d.text((cx + 36, y + 20), name, font=fn, fill=INK)
    d.text((cx + 36, y + 76), sub, font=fsub, fill=GREY)
    if hide_price:
        d.text((cx + 34, y + 112), '₹ ? ? ?', font=fp, fill=ROSE_D)
    else:
        x = cx + 34; d.text((x, y + 112), rupee(o['price']), font=fp, fill=INK); x += fp.getlength(rupee(o['price'])) + 24
        if o['pct']:
            b2.strike_text(d, (x, y + 150), rupee(o['cmp']), fs, GREY); x += fs.getlength(rupee(o['cmp'])) + 28
            bt = f"{o['pct']}% OFF"; bw = fb.getlength(bt) + 44
            rrect(d, (x, y + 134, x + bw, y + 200), 33, ROSE); d.text((x + bw / 2, y + 167), bt, font=fb, fill=(255, 255, 255), anchor='mm')
    d.line((cx + 36, y + 228, cx + w - 36, y + 228), fill=(232, 220, 222), width=2)
    d.text((cx + 36, y + 262), line, font=fl, fill=ROSE_D if hide_price else INK, anchor='lm')
    d.ellipse((bx0, y + 91, bx0 + 118, y + 209), fill=ROSE)
    d.text((bx0 + 59, y + 150), str(num), font=font(b2.BLACK_F, 74), fill=(255, 255, 255), anchor='mm')
    assert cx + w <= SAFE_R + 1 and y >= SAFE_T and y + CARD_H <= SAFE_B
    return b2.shadowed(im, rad=14, alpha=80)


def end_card_multi_safe(items, title, sub, tmp):
    """End card with every element between y 290 and 1230 (the bottom 35% stays empty for Instagram's caption + button)."""
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    lg = Image.open(b2.r25.LOGO_ROSE).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((240, 120))
    y = SAFE_T; im.alpha_composite(lg, ((W - lg.width) // 2, y)); y += lg.height + 26
    d.text((W // 2, y), title, font=font(b2.SERIF_B, 56), fill=INK, anchor='ma'); y += 76
    d.text((W // 2, y), sub, font=font(b2.SANS_SB, 40), fill=ROSE_D, anchor='ma'); y += 66
    n = len(items); pw, ph, gap = 270, 300, 30; x = (W - (n * pw + (n - 1) * gap)) // 2
    for k, (still, o) in enumerate(items):
        st = Image.open(still).convert('RGB'); st = st.resize((pw, int(st.height * pw / st.width)))
        top = max(0, (st.height - ph) // 2); st = st.crop((0, top, pw, top + ph))
        m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw, ph), 26, fill=255)
        rrect(d, (x - 6, y - 6, x + pw + 6, y + ph + 6), 30, ROSE); im.paste(st, (x, y), m)
        d.ellipse((x + 14, y + 14, x + 80, y + 80), fill=ROSE); d.text((x + 47, y + 47), str(k + 1), font=font(b2.BLACK_F, 42), fill=(255, 255, 255), anchor='mm')
        d.text((x + pw / 2, y + ph + 18), rupee(o['price']), font=font(b2.SANS_B, 56), fill=INK, anchor='ma')
        if o['pct']: d.text((x + pw / 2, y + ph + 84), f"{o['pct']}% OFF", font=font(b2.SANS_B, 36), fill=ROSE_D, anchor='ma')
        x += pw + gap
    y += ph + 134
    btn = 'Shop now  ·  diorin.com'; fbn = font(b2.SANS_B, 48); bw = fbn.getlength(btn) + 110
    rrect(d, ((W - bw) / 2, y, (W + bw) / 2, y + 96), 48, ROSE); d.text((W // 2, y + 48), btn, font=fbn, fill=(255, 255, 255), anchor='mm'); y += 120
    d.text((W // 2, y), b2.r25.STRIP, font=font(b2.SANS_SB, 36), fill=INK, anchor='ma'); y += 50
    d.text((W // 2, y), 'Trusted by 2 Lakh+ customers', font=font(b2.SANS, 34), fill=GREY, anchor='ma'); y += 42
    assert y <= SAFE_B + 5, f'end card overflows the safe band: {y}'
    p = f'{tmp}/end.png'; im.convert('RGB').save(p); return p


def render_guess_v3(sp):
    tmp = f"{b2.TMP}/{sp['id']}-v3"; os.makedirs(tmp, exist_ok=True)
    P = live_prices([it['handle'] for it in sp['items']])
    offers = [b2.pdp_offer(P, it['handle'], it['color'], it['label']) for it in sp['items']]
    parts, spans, t = [], [], 0.0
    for it in sp['items']:
        src = b2.src_path(it['src']); t0 = t
        for j, (a, b) in enumerate(it['segs']):
            parts.append(b2.cut(src, a, b, f'{tmp}/p{len(parts)}.mp4', z=(1.12, 1.4) if j == 0 else None)); t += b - a
        spans.append((t0, t))
    body = b2.concat(parts, f'{tmp}/body.mp4'); d = b2.dur_of(body); stop = d - 0.45
    h1, _ = b2.h1_card(sp['h1'], sp['h1_style'], SAFE_T + 10, sp.get('h1_sub')); h1.save(f'{tmp}/h1.png')
    hook_end = sp.get('hook_end', 2.6)
    ev = [(f'{tmp}/h1.png', 0.0, hook_end, 0, 0, 0.15)]
    _, dg, wh = b2.sfx(tmp); fx, stills, reveals = [], [], []
    for i, ((t0, t1), o, it) in enumerate(zip(spans, offers, sp['items'])):
        pos = it.get('card_pos', 'low')
        rv = t0 + it['reveal_s'] if 'reveal_s' in it else t0 + (t1 - t0) * it.get('reveal_at', sp.get('reveal_at', 0.64)); end_i = min(t1, stop)
        item_card_safe(o, i + 1, pos, hide_price=True).save(f'{tmp}/q{i}.png'); item_card_safe(o, i + 1, pos).save(f'{tmp}/ic{i}.png')
        start = max(t0, hook_end if pos == 'top' else 0.5)               # a top card waits until the hook has left
        ev.append((f'{tmp}/q{i}.png', start, rv, 40 if pos == 'low' else -40, 0.15, 0))
        ev.append((f'{tmp}/ic{i}.png', rv, end_i, 0, 0, 0.15 if end_i < stop else 0))
        fx += [(wh, rv - 0.12, 0.45), (dg, rv, 0.6)]; reveals.append(round(rv, 2))
        stills.append((b2.still(b2.src_path(it['src']), it['segs'][0][0] + 1.0, f'{tmp}/still{i}.png'), o))
    ovl = overlay(body, ev, f'{tmp}/ov.mp4')
    end = end_card_multi_safe(stills, 'Diwali Sale is live', f"{b2.CAT_LABEL[sp['cat']]} · {len(offers)} favourites", tmp)
    final, total, off = b2.finish(ovl, end, None, sp['music'], sp['id'] + '-v3', tmp, sfx=fx)
    level(final)
    sheet_1fps(sp['id'] + '-v3', final)
    return dict(id=sp['id'] + '-v3', file=os.path.basename(final), dur=total, music=sp['music'], music_from=off, reveals=reveals,
                prices=[f"{o['name']} {rupee(o['price'])} (was {rupee(o['cmp'])}, {o['pct']}% OFF)" for o in offers])


if __name__ == '__main__':
    specs = {x['id']: x for x in json.load(open(f'{TOOLS}/fix_specs.json', encoding='utf-8'))}
    os.makedirs(b2.OUT, exist_ok=True)
    for vid in sys.argv[1:]:
        sp = specs[vid]
        info = {'guess': render_guess_v3}[sp['fmt']](sp)
        json.dump(info, open(f"{b2.TMP}/{info['id']}/info.json" if os.path.isdir(f"{b2.TMP}/{info['id']}") else f"{b2.TMP}/{vid}-info.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('OK', json.dumps(info, ensure_ascii=False))
