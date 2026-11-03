"""BATCH-2 renderer: category videos (which / guess / beat), Sets, 15 hook videos, vox pop.

  python batch2_render.py prices          -> live prices -> batch2_prices.json
  python batch2_render.py render ID ...   -> render (or 'all', 'cat', 'hook')
Reuses brand cards from ready25_render.py. Source footage is never written.
"""
import glob, importlib.util, json, os, re, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TOOLS = os.path.dirname(os.path.abspath(__file__))
spec_ = importlib.util.spec_from_file_location('r25', f'{TOOLS}/ready25_render.py'); r25 = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(r25)
ROOT = r25.ROOT
OUT = f'{ROOT}/_edits/BATCH-2'
CHECK = f'{OUT}/_check-frames'
TMP = 'C:/Users/parth/AppData/Local/Temp/claude/E--Z-temps-Diorin-Creative/5efcb415-89ba-4c0f-9d05-9e82abbd2ce2/scratchpad/b2tmp'
MUSIC = f'{ROOT}/_edits/_music'
W, H, FPS, END = 1080, 1920, 30, 3.0
ROSE, ROSE_D, CREAM, INK, GREY, WHITE = r25.ROSE, r25.ROSE_D, r25.CREAM, r25.INK, r25.GREY, (255, 255, 255)
F = 'C:/Windows/Fonts/'
BLACK_F, SERIF_B, SERIF_BI, SANS_B, SANS_SB, SANS = F + 'seguibl.ttf', F + 'georgiab.ttf', F + 'georgiaz.ttf', F + 'segoeuib.ttf', r25.SANS_SB, F + 'segoeui.ttf'
font, run, rrect, shadowed, wrap, strike_text, rupee = r25.font, r25.run, r25.rrect, r25.shadowed, r25.wrap, r25.strike_text, r25.rupee
BANNED = r25.BANNED
UA = {'User-Agent': 'Mozilla/5.0'}
CAT_LABEL = {'ring': 'Rings', 'earrings': 'Earrings', 'necklace': 'Necklaces', 'bracelet': 'Bracelets', 'set': 'Sets', 'best-seller': 'Best sellers'}


def S(): return json.load(open(f'{TOOLS}/batch2_specs.json', encoding='utf-8'))
def all_specs():
    s = S(); return {x['id']: x for x in s['categories'] + s['hooks']}
def src_path(p):
    q = f'{ROOT}/{p}'
    return q if os.path.exists(q) else glob.glob(q)[0]
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))


# ---------------- prices ----------------
def fetch_prices():
    P = {}
    for sp in all_specs().values():
        hs = [i['handle'] for i in sp.get('items', [])] + ([sp['handle']] if sp.get('handle') else [])
        for h in hs:
            if h in P: continue
            d = get(f'https://diorin.com/products/{h}.js')
            P[h] = {'title': re.sub(r'\s+', ' ', d['title']).strip(), 'variants': {v['title']: {'price': v['price'] / 100, 'cmp': (v['compare_at_price'] or 0) / 100, 'available': v['available']} for v in d['variants']}}
    for c in ['ring', 'earrings', 'necklace', 'bracelet', 'best-seller']:
        d = get(f'https://diorin.com/collections/{c}/products.json?limit=250')
        P[f'c:{c}'] = {'min': min(float(v['price']) for p in d['products'] for v in p['variants'] if v['available'])}
    json.dump(P, open(f'{TOOLS}/batch2_prices.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return P

def pdp_offer(P, handle, color, label=None):
    p = P[handle]; v = p['variants'][color]
    pct = int((v['cmp'] - v['price']) / v['cmp'] * 100) if v['cmp'] > v['price'] else 0
    assert v['available'], f'{handle} {color} not available'
    return dict(kind='pdp', name=label or p['title'], color=color, price=v['price'], cmp=v['cmp'], pct=pct, available=True, url=f'https://diorin.com/products/{handle}')

def col_offer(P, c, label):
    return dict(kind='col', name=label, frm=P[f'c:{c}']['min'], url=f'https://diorin.com/collections/{c}')


# ---------------- text styles ----------------
def canvas(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def h1_card(text, style, y=250, sub=None):
    """Returns (rgba, bottom_y). Styles: card | bold | sticker | pov."""
    assert not BANNED.search(text), text
    if style == 'card':
        im, b = r25.card_h1(text, y)
        if sub:
            d = ImageDraw.Draw(im); f = font(SANS_SB, 44); tw = f.getlength(sub) + 60
            rrect(d, ((W - tw) / 2, b + 18, (W + tw) / 2, b + 88), 35, ROSE + (245,))
            d.text((W // 2, b + 53), sub, font=f, fill=WHITE, anchor='mm'); b += 88
        return im, b
    im = canvas(); d = ImageDraw.Draw(im)
    if style == 'bold':
        t = text.upper(); size = 96
        while True:
            f = font(BLACK_F, size); lines = wrap(t, f, 900)
            if len(lines) <= 2 or size <= 64: break
            size -= 6
        lh = int(size * 1.12); yy = y
        for l in lines:
            tw = f.getlength(l)
            rrect(d, ((W - tw) / 2 - 26, yy - 4, (W + tw) / 2 + 26, yy + lh + 2), 14, ROSE + (250,))
            d.text((W // 2, yy + lh / 2 - 4), l, font=f, fill=WHITE, anchor='mm'); yy += lh + 10
        b = yy
        if sub:
            f2 = font(SANS_B, 46); d.text((W // 2, b + 40), sub, font=f2, fill=WHITE, anchor='mm', stroke_width=5, stroke_fill=INK); b += 80
        return shadowed(im, rad=16, alpha=110), b
    if style == 'sticker':
        size = 88; f = font(SERIF_BI, size); lines = wrap(text, f, 820)
        while len(lines) > 2 and size > 60: size -= 6; f = font(SERIF_BI, size); lines = wrap(text, f, 820)
        lh = int(size * 1.2); bw = max(f.getlength(l) for l in lines) + 120; bh = lh * len(lines) + 70 + (70 if sub else 0)
        st = Image.new('RGBA', (int(bw) + 40, int(bh) + 40), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        rrect(sd, (20, 20, 20 + bw, 20 + bh), 48, CREAM + (250,), outline=ROSE, width=8)
        for i, l in enumerate(lines): sd.text((20 + bw / 2, 20 + 35 + i * lh), l, font=f, fill=ROSE_D, anchor='ma')
        if sub: sd.text((20 + bw / 2, 20 + 35 + len(lines) * lh + 8), sub, font=font(SANS_B, 46), fill=INK, anchor='ma')
        st = st.rotate(-4, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(st, ((W - st.width) // 2, y - 10))
        return shadowed(im, rad=18, alpha=100), y - 10 + st.height
    if style == 'pov':
        f = font(SANS_B, 76); lines = wrap(text, f, 940); lh = 94
        bh = lh * len(lines) + 50
        rrect(d, (0, y, W, y + bh), 0, (255, 255, 255, 245))
        for i, l in enumerate(lines): d.text((60, y + 25 + i * lh), l, font=f, fill=INK)
        d.rectangle((0, y + bh - 10, W, y + bh), fill=ROSE)
        if sub:
            d.text((60, y + bh + 20), sub, font=font(SANS_B, 46), fill=WHITE, stroke_width=5, stroke_fill=INK); bh += 80
        return shadowed(im, rad=14, alpha=90), y + bh
    raise ValueError(style)


def item_card(o, num=None, badge='', y=1290, hide_price=False):
    """Bottom card for multi-product formats: number bubble + name + price (or ₹ ? ? ?)."""
    im = canvas(); d = ImageDraw.Draw(im); x0 = 56
    fn, fp, fs = font(SANS_SB, 40), font(SANS_B, 84), font(SANS, 44)
    name = o['name']; sub = o['color'] + ('  ·  18K gold plated' if o['color'] == 'Gold' else '')
    price = '₹ ? ? ?' if hide_price else rupee(o['price'])
    cmp = None if hide_price or not o['pct'] else rupee(o['cmp'])
    w = max(fn.getlength(name), font(SANS, 32).getlength(sub), fp.getlength(price) + (fs.getlength(cmp) + 24 if cmp else 0)) + 80
    off = 130 if num is not None else 0
    rrect(d, (x0 + off, y, x0 + off + w, y + 250), 30, CREAM + (244,))
    d.text((x0 + off + 36, y + 24), name, font=fn, fill=INK)
    d.text((x0 + off + 36, y + 72), sub, font=font(SANS, 32), fill=GREY)
    d.text((x0 + off + 34, y + 108), price, font=fp, fill=ROSE_D if hide_price else INK)
    if cmp:
        strike_text(d, (x0 + off + 34 + fp.getlength(price) + 24, y + 146), cmp, fs, GREY)
        bt = f"{o['pct']}% OFF"; fb = font(SANS_B, 36); bw = fb.getlength(bt) + 44
        rrect(d, (x0 + off + w - bw + 14, y - 30, x0 + off + w + 14, y + 32), 31, ROSE)
        d.text((x0 + off + w - bw / 2 + 14, y + 1), bt, font=fb, fill=WHITE, anchor='mm')
    if num is not None:
        d.ellipse((x0, y + 60, x0 + 118, y + 178), fill=ROSE)
        t = f'{badge}{num}' if not badge else str(num)
        d.text((x0 + 59, y + 119), str(num), font=font(BLACK_F, 74), fill=WHITE, anchor='mm')
        if badge: d.text((x0 + 59, y + 44), badge, font=font(SANS_B, 30), fill=WHITE, anchor='mm', stroke_width=4, stroke_fill=ROSE_D)
    strip = r25.STRIP; fst = font(SANS_SB, 32); sw = fst.getlength(strip) + 64
    rrect(d, (x0, 1580, x0 + sw, 1642), 31, (43, 32, 36, 205)); d.text((x0 + 32, 1611), strip, font=fst, fill=CREAM, anchor='lm')
    lg = Image.open(r25.LOGO_CREAM).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((190, 190))
    im.alpha_composite(lg, (W - lg.width - 56, 1611 - lg.height // 2))
    return shadowed(im, rad=14, alpha=80)

def stamp(text, sub=None, color=ROSE, angle=-8, y=700, size=120):
    im = canvas(); f = font(BLACK_F, size); tw = f.getlength(text)
    while tw > 880 and size > 50: size -= 6; f = font(BLACK_F, size); tw = f.getlength(text)
    st = Image.new('RGBA', (int(tw) + 140, size * 2 + (90 if sub else 0)), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    rrect(d, (10, 10, st.width - 10, st.height - 10), 28, color + (240,), outline=WHITE, width=10)
    d.text((st.width / 2, size * 0.95 + 10), text, font=f, fill=WHITE, anchor='mm')
    if sub: d.text((st.width / 2, size * 1.9 + 20), sub, font=font(SANS_B, 52), fill=WHITE, anchor='mm')
    st = st.rotate(angle, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(st, ((W - st.width) // 2, y)); return shadowed(im, rad=20, alpha=120)

def reveal_card(o, y=760, title='ASLI PRICE'):
    im = canvas(); d = ImageDraw.Draw(im)
    fp, fs, fb, ft = font(BLACK_F, 150), font(SANS, 60), font(SANS_B, 52), font(SANS_B, 46)
    price = rupee(o['price']); cmp = rupee(o['cmp']) if o['pct'] else None
    w = max(fp.getlength(price) + (fs.getlength(cmp) + 30 if cmp else 0), ft.getlength(title)) + 120
    x0 = (W - w) / 2
    rrect(d, (x0, y, x0 + w, y + 330), 44, CREAM + (250,), outline=ROSE, width=10)
    d.text((W / 2, y + 40), title, font=ft, fill=ROSE_D, anchor='ma')
    tw = fp.getlength(price) + (fs.getlength(cmp) + 30 if cmp else 0); xs = W / 2 - tw / 2
    d.text((xs, y + 95), price, font=fp, fill=INK)
    if cmp: strike_text(d, (xs + fp.getlength(price) + 30, y + 175), cmp, fs, GREY)
    if o['pct']:
        bt = f"DIWALI SALE · {o['pct']}% OFF"; bw = fb.getlength(bt) + 70
        rrect(d, ((W - bw) / 2, y + 300, (W + bw) / 2, y + 384), 42, ROSE)
        d.text((W / 2, y + 342), bt, font=fb, fill=WHITE, anchor='mm')
    return shadowed(im, rad=22, alpha=120)

def subtitle(text, y=1180):
    im = canvas(); d = ImageDraw.Draw(im); f = font(BLACK_F, 70)
    for i, l in enumerate(wrap(text, f, 920)):
        d.text((W // 2, y + i * 86), l, font=f, fill=WHITE, anchor='ma', stroke_width=8, stroke_fill=INK)
    return im

def chip(text, y=1440, color=(43, 32, 36)):
    im = canvas(); d = ImageDraw.Draw(im); f = font(SANS_B, 50); tw = f.getlength(text) + 80
    rrect(d, ((W - tw) / 2, y, (W + tw) / 2, y + 90), 45, color + (235,)); d.text((W / 2, y + 45), text, font=f, fill=WHITE, anchor='mm')
    return shadowed(im, rad=10, alpha=80)

def end_card_multi(items, title, sub, url_txt, tmp):
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    lg = Image.open(r25.LOGO_ROSE).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((300, 300))
    im.alpha_composite(lg, ((W - lg.width) // 2, 120)); y = 120 + lg.height + 40
    d.text((W // 2, y), title, font=font(SERIF_B, 58), fill=INK, anchor='ma'); y += 84
    d.text((W // 2, y), sub, font=font(SANS_SB, 40), fill=ROSE_D, anchor='ma'); y += 80
    n = len(items); pw, ph, gap = 300, 420, 30; x = (W - (n * pw + (n - 1) * gap)) // 2
    for k, (still, o) in enumerate(items):
        st = Image.open(still).convert('RGB'); st = st.resize((pw, int(st.height * pw / st.width)))
        top = max(0, (st.height - ph) // 2); st = st.crop((0, top, pw, top + ph))
        m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw, ph), 26, fill=255)
        rrect(d, (x - 6, y - 6, x + pw + 6, y + ph + 6), 30, ROSE); im.paste(st, (x, y), m)
        d.ellipse((x + 14, y + 14, x + 84, y + 84), fill=ROSE); d.text((x + 49, y + 49), str(k + 1), font=font(BLACK_F, 44), fill=WHITE, anchor='mm')
        d.text((x + pw / 2, y + ph + 22), rupee(o['price']), font=font(SANS_B, 52), fill=INK, anchor='ma')
        if o['pct']: d.text((x + pw / 2, y + ph + 88), f"{o['pct']}% OFF", font=font(SANS_B, 34), fill=ROSE_D, anchor='ma')
        x += pw + gap
    y += ph + 160
    btn = 'Shop now  ·  diorin.com'; fbn = font(SANS_B, 46); bw = fbn.getlength(btn) + 110
    rrect(d, ((W - bw) / 2, y, (W + bw) / 2, y + 96), 48, ROSE); d.text((W // 2, y + 48), btn, font=fbn, fill=WHITE, anchor='mm'); y += 128
    d.text((W // 2, y), url_txt, font=font(SANS, 34), fill=GREY, anchor='ma'); y += 56
    d.text((W // 2, y), 'Trusted by 2 Lakh+ customers', font=font(SANS_SB, 36), fill=INK, anchor='ma'); y += 54
    d.text((W // 2, y), r25.STRIP, font=font(SANS, 32), fill=GREY, anchor='ma')
    p = f'{tmp}/end.png'; im.convert('RGB').save(p); return p

def end_card_col(o, still, tmp):
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    lg = Image.open(r25.LOGO_ROSE).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((360, 360))
    im.alpha_composite(lg, ((W - lg.width) // 2, 130))
    st = Image.open(still).convert('RGB'); pw, ph = 620, 760; st = st.resize((pw, int(st.height * pw / st.width)))
    top = max(0, (st.height - ph) // 2); st = st.crop((0, top, pw, top + ph))
    m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw, ph), 36, fill=255)
    px, py = (W - pw) // 2, 130 + lg.height + 50
    rrect(d, (px - 8, py - 8, px + pw + 8, py + ph + 8), 42, ROSE); im.paste(st, (px, py), m); y = py + ph + 46
    d.text((W // 2, y), 'Diwali Sale is live', font=font(SERIF_B, 50), fill=INK, anchor='ma'); y += 74
    d.text((W // 2, y), f"{o['name']} from {rupee(o['frm'])}", font=font(SANS_B, 52), fill=ROSE_D, anchor='ma'); y += 100
    btn = 'Shop now  ·  diorin.com'; fbn = font(SANS_B, 44); bw = fbn.getlength(btn) + 110
    rrect(d, ((W - bw) / 2, y, (W + bw) / 2, y + 92), 46, ROSE); d.text((W // 2, y + 46), btn, font=fbn, fill=WHITE, anchor='mm'); y += 128
    d.text((W // 2, y), 'Trusted by 2 Lakh+ customers', font=font(SANS_SB, 34), fill=INK, anchor='ma'); y += 52
    d.text((W // 2, y), r25.STRIP, font=font(SANS, 32), fill=GREY, anchor='ma')
    p = f'{tmp}/end.png'; im.convert('RGB').save(p); return p


# ---------------- video plumbing ----------------
VF = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}'
def zoom(z0, dur): return f",scale=w='trunc({W}*({z0}-{z0 - 1}*min(t/{dur}\\,1))/2)*2':h=-2:eval=frame,crop={W}:{H}"

def cut(src, a, b, out, z=None, voice=False, mute=False):
    vf = VF + (zoom(*z) if z else '')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-vf', vf, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p']
    cmd += ['-af', 'volume=0' if mute else 'anull', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k'] if voice else ['-an']
    run(cmd + [out]); return out

def freeze(src, t, dur, out, voice=False):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', VF, f'{out}.png']; run(cmd)
    vf = f"scale={W}:{H},fps={FPS},format=yuv420p,zoompan=z='1+0.002*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{dur:.3f}', '-i', f'{out}.png']
    if voice: cmd += ['-f', 'lavfi', '-t', f'{dur:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
    cmd += ['-vf', vf, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p']
    cmd += ['-c:a', 'aac', '-ar', '48000', '-ac', '2', '-shortest'] if voice else []
    run(cmd + [out]); return out

def concat(parts, out):
    lst = out + '.txt'
    with open(lst, 'w') as fh:
        for p in parts: fh.write(f"file '{p}'\n")
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out]); return out

def dur_of(p): return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

def still(src, t, out):
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', VF, out]); return out

def overlay(body, events, out, tmp):
    """events: (png, start, end, slide_px, fade_in)."""
    d = dur_of(body); cmd = ['ffmpeg', '-v', 'error', '-y', '-i', body]; fc, last = [], '0:v'
    for k, (png, a, b, slide, fin) in enumerate(events):
        b = min(b, d)
        cmd += ['-loop', '1', '-t', f'{d:.3f}', '-i', png]
        fades = f"fade=t=in:st={a:.3f}:d={fin}:alpha=1" + (f",fade=t=out:st={b - 0.2:.3f}:d=0.2:alpha=1" if b < d - 0.05 else '')
        fc.append(f"[{k + 1}:v]format=rgba,{fades}[c{k}]")
        y = f"'if(lt(t,{a}),0,{slide}*max(0,1-(t-{a})/0.3))'" if slide else '0'
        fc.append(f"[{last}][c{k}]overlay=x=0:y={y}:shortest=1:enable='between(t,{a:.3f},{b:.3f})'[v{k}]"); last = f'v{k}'
    run(cmd + ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), out])
    return out

def finish(ovl, end_png, voice_src, track, name, tmp, voice_vol=None, sfx=None):
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(END + 0.4), '-i', end_png, '-vf', f"scale={W}:{H},fps={FPS},format=yuv420p,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}", '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', f'{tmp}/end.mp4'])
    d = dur_of(ovl)
    run(['ffmpeg', '-v', 'error', '-y', '-i', ovl, '-i', f'{tmp}/end.mp4', '-filter_complex', f'[0:v][1:v]xfade=transition=fade:duration=0.4:offset={d - 0.4:.3f},format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-r', str(FPS), f'{tmp}/video.mp4'])
    total = dur_of(f'{tmp}/video.mp4'); trk = f'{MUSIC}/{track}'; off = r25.music_offset(trk, total)
    mfil = f"atrim=start={off}:duration={total:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.4:.2f}:d=1.4"
    final = f'{OUT}/{name}.mp4'; ins = ['-i', f'{tmp}/video.mp4', '-i', trk]; fc = f'[1:a]{mfil}'
    if voice_src:
        ins += ['-i', voice_src]
        fc += f",volume={voice_vol or 0.16}[mu];[2:a]apad=whole_dur={total:.3f},loudnorm=I=-15:TP=-1.5[vo]"
        mix = ['[vo]', '[mu]']
    else:
        fc += ',loudnorm=I=-14:TP=-1.5[mu]'; mix = ['[mu]']
    for k, (path, at, vol) in enumerate(sfx or []):
        ins += ['-i', path]; idx = len(ins) // 2 - 1
        fc += f";[{idx}:a]adelay={int(at * 1000)}|{int(at * 1000)},volume={vol},apad=whole_dur={total:.3f}[s{k}]"; mix.append(f'[s{k}]')
    if len(mix) > 1: fc += f";{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.9[a]"
    else: fc = fc.replace('[mu]', '[a]')
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total:.3f}', '-movflags', '+faststart', final])
    return final, round(total, 1), off

def sheet(name, path, ts=None):
    os.makedirs(CHECK, exist_ok=True); d = dur_of(path)
    ts = ts or [0.1, 0.8, 2.0, 3.0, 4.5, d * 0.4, d * 0.6, d - 3.6, d - 1.0]
    tiles = []
    for i, t in enumerate(ts):
        p = f'{TMP}/qa_{i}.png'; run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', path, '-frames:v', '1', '-vf', 'scale=240:426', p]); tiles.append(Image.open(p))
    c = Image.new('RGB', (246 * len(ts), 466), 'white'); dr = ImageDraw.Draw(c)
    for i, (t, im) in enumerate(zip(ts, tiles)): c.paste(im, (i * 246, 40)); dr.text((i * 246 + 6, 8), f'{t:.1f}s', font=font(SANS_B, 24), fill=INK)
    c.save(f'{CHECK}/{name}-check.jpg', quality=88)


# ---------------- formats ----------------
def render_multi(sp, P):
    tmp = f"{TMP}/{sp['id']}"; os.makedirs(tmp, exist_ok=True); fmt = sp['fmt']
    offers = [pdp_offer(P, it['handle'], it['color'], it['label']) for it in sp['items']]
    parts, spans, t = [], [], 0.0
    if fmt == 'beat':
        # interleave ~0.9-s cuts: A B C A B C ... from each item's segments, punch each cut
        pools = []
        for it in sp['items']:
            src = src_path(it['src']); q = []
            for a, b in it['segs']:
                x = a
                while x + 0.9 <= b + 0.01: q.append((src, x, x + 0.9)); x += 0.9
            pools.append(q)
        k = 0
        while any(pools) and t < 11.5:
            i = k % len(pools); k += 1
            if not pools[i]: continue
            src, a, b = pools[i].pop(0)
            parts.append(cut(src, a, b, f'{tmp}/p{len(parts)}.mp4', z=(1.14 if len(parts) == 0 else 1.07, 0.35))); spans.append((i, t, t + 0.9)); t += 0.9
    else:
        for i, it in enumerate(sp['items']):
            src = src_path(it['src']); t0 = t
            for j, (a, b) in enumerate(it['segs']):
                parts.append(cut(src, a, b, f'{tmp}/p{len(parts)}.mp4', z=(1.12, 1.4) if j == 0 else None)); t += b - a
            spans.append((i, t0, t))
    body = concat(parts, f'{tmp}/body.mp4'); d = dur_of(body)
    ev = []; h1, h1b = h1_card(sp['h1'], sp['h1_style'], 250, sp.get('h1_sub')); h1.save(f'{tmp}/h1.png')
    ev.append((f'{tmp}/h1.png', 0.0, 2.4, 0, 0.1))
    stills = []
    if fmt in ('which', 'guess'):
        for i, t0, t1 in spans:
            o = offers[i]; badge = sp.get('badge', '')
            if fmt == 'which':
                item_card(o, i + 1, badge).save(f'{tmp}/ic{i}.png'); ev.append((f'{tmp}/ic{i}.png', max(t0, 0.3) if i else 0.6, t1, 50, 0.2))
            else:
                item_card(o, i + 1, hide_price=True).save(f'{tmp}/q{i}.png'); item_card(o, i + 1).save(f'{tmp}/ic{i}.png')
                rv = t0 + (t1 - t0) * 0.55
                ev.append((f'{tmp}/q{i}.png', max(t0, 0.6), rv, 50, 0.2)); ev.append((f'{tmp}/ic{i}.png', rv, t1, 0, 0.08))
                stamp(f"{o['pct']}% OFF" if o['pct'] else rupee(o['price']), angle=-7, y=820, size=110).save(f'{tmp}/st{i}.png')
                ev.append((f'{tmp}/st{i}.png', rv, min(t1, rv + 1.3), 0, 0.06))
            it = sp['items'][i]; stills.append((still(src_path(it['src']), it['segs'][0][0] + 1.0, f'{tmp}/still{i}.png'), o))
        if fmt == 'which':
            chip('1, 2 ya 3? Comment karo.', 1110).save(f'{tmp}/ask.png'); ev.append((f'{tmp}/ask.png', d - 2.4, d, 30, 0.2))
    else:  # beat
        for i, o in enumerate(offers):
            lab = f"{o['color']} · {o['name']} · {rupee(o['price'])}"
            chip(lab, 1460, ROSE_D).save(f'{tmp}/lab{i}.png')
        for i, a, b in spans:
            if a >= 0.9: ev.append((f'{tmp}/lab{i}.png', a, b, 0, 0.05))
        lo = min(o['price'] for o in offers); hp = max(o['pct'] for o in offers)
        stamp(f'FROM {rupee(lo)}', f'DIWALI SALE · UP TO {hp}% OFF', angle=-5, y=760, size=100).save(f'{tmp}/from.png')
        ev.append((f'{tmp}/from.png', d - 2.2, d, 0, 0.1))
        for i, it in enumerate(sp['items']): stills.append((still(src_path(it['src']), it['segs'][0][0] + 1.0, f'{tmp}/still{i}.png'), offers[i]))
    ovl = overlay(body, ev, f'{tmp}/ov.mp4', tmp)
    cat = sp['cat']; col = 'best-seller' if cat == 'set' else cat
    end = end_card_multi(stills, 'Diwali Sale is live', f"{CAT_LABEL[cat]} · {len(offers)} favourites", f'diorin.com/collections/{col}', tmp)
    final, total, off = finish(ovl, end, None, sp['music'], sp['id'], tmp)
    sheet(sp['id'], final)
    return dict(id=sp['id'], file=os.path.basename(final), fmt=fmt, dur=total, music=sp['music'], music_from=off, h1=sp['h1'] + (' / ' + sp['h1_sub'] if sp.get('h1_sub') else ''),
                landing=f'https://diorin.com/collections/{col}', products=[dict(name=o['name'], color=o['color'], price=o['price'], cmp=o['cmp'], pct=o['pct'], url=o['url'], row=it['row'], src=it['src']) for o, it in zip(offers, sp['items'])])

def render_single(sp, P):
    tmp = f"{TMP}/{sp['id']}"; os.makedirs(tmp, exist_ok=True); src = src_path(sp['src']); voice = sp.get('voice', False)
    o = pdp_offer(P, sp['handle'], sp['color'], sp['label']) if sp.get('handle') else col_offer(P, sp['collection'], sp['col_label'])
    parts = []
    for j, seg in enumerate(sp['segs']):
        a, b = seg[0], seg[1]; mute = len(seg) > 2 and seg[2] == 'mute'
        parts.append(cut(src, a, b, f'{tmp}/p{j}.mp4', z=(1.12, 1.6) if j == 0 else None, voice=voice, mute=mute))
    body = concat(parts, f'{tmp}/body.mp4'); d = dur_of(body)
    h1, b = h1_card(sp['h1'], sp['h1_style'], sp.get('h1_y', 250)); h1.save(f'{tmp}/h1.png')
    r25.card_h2(o, b + 26).save(f'{tmp}/h2.png')
    silver = o.get('color') == 'Silver'
    r25.card_price(o, silver, sp.get('price_pos', 'top'), 0, 300).save(f'{tmp}/price.png')
    ev = [(f'{tmp}/h1.png', 0.0, 3.6, 0, 0.1), (f'{tmp}/h2.png', 1.4, 3.6, 46, 0.3), (f'{tmp}/price.png', 3.8, d, 60, 0.3)]
    if sp.get('payoff'):
        stamp(sp['payoff'].upper(), angle=-6, y=880, size=86).save(f'{tmp}/pay.png'); ev.append((f'{tmp}/pay.png', min(d - 3, 6.0), min(d - 0.5, 8.0), 0, 0.08))
    ovl = overlay(body, ev, f'{tmp}/ov.mp4', tmp)
    st = still(src, sp['segs'][0][0] + 0.8, f'{tmp}/still.png')
    end = end_card_col(o, st, tmp) if o['kind'] == 'col' else (r25.end_card(o, st, silver).convert('RGB').save(f'{tmp}/end.png') or f'{tmp}/end.png')
    final, total, off = finish(ovl, end, body if voice else None, sp['music'], sp['id'], tmp)
    sheet(sp['id'], final)
    prod = [dict(name=o['name'], color=o.get('color', ''), price=o.get('price', o.get('frm')), cmp=o.get('cmp', 0), pct=o.get('pct', 0), url=o['url'], row=sp['row'], src=sp['src'])]
    return dict(id=sp['id'], file=os.path.basename(final), fmt='single', dur=total, music=sp['music'], music_from=off, h1=sp['h1'], landing=o['url'], products=prod, voice=voice)

def sfx(tmp):
    bz, dg, wh = f'{tmp}/buzz.wav', f'{tmp}/ding.wav', f'{tmp}/whoosh.wav'
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.35*sgn(sin(2*PI*110*t))*(lt(t,0.22)+gte(t,0.3)*lt(t,0.55))':s=48000:d=0.6", '-ac', '2', bz])
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.5*sin(2*PI*1568*t)*exp(-5*t)+0.3*sin(2*PI*2093*t)*exp(-6*t)':s=48000:d=1.0", '-ac', '2', dg])
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "anoisesrc=d=0.4:c=pink:a=0.5", '-af', "afade=t=in:d=0.15,afade=t=out:st=0.2:d=0.2,highpass=f=800", '-ac', '2', '-ar', '48000', wh])
    return bz, dg, wh

def render_vox(sp, P):
    tmp = f"{TMP}/{sp['id']}"; os.makedirs(tmp, exist_ok=True); src = src_path(sp['src'])
    o = pdp_offer(P, sp['handle'], sp['color'], sp['label'])
    # (a, b, punch, subtitle lines [(rel_t0, rel_t1, text)]) — host's wrong price (0:12-0:14), the 30% line and meme clips are cut
    plan = [(0.0, 3.0, False, []),
            (7.0, 12.0, False, [(0.0, 2.0, 'Wait… I think 4 to 5000.'), (2.0, 4.0, '4 to 5000?'), (4.0, 5.0, 'I think so.')]),
            ('FREEZE', 14.3, 2.2),
            (14.0, 15.4, True, [(0.0, 1.4, 'NAHI MANTA.')]),
            (16.0, 17.0, False, [(0.0, 0.5, 'Really?'), (0.5, 1.0, 'Yes.')]),
            (19.0, 21.0, True, [(0.0, 1.0, "I don't believe it."), (1.0, 2.0, 'Sachi? Sachi.')]),
            (21.0, 26.6, False, [(0.0, 3.0, "It's very very nice…"), (3.0, 5.6, 'Cute, I can wear it daily too.')])]
    parts, ev, t = [], [], 0.0; marks = {}
    for k, p in enumerate(plan):
        if p[0] == 'FREEZE':
            parts.append(freeze(src, p[1], p[2], f'{tmp}/p{k}.mp4', voice=True)); marks['reveal'] = t; t += p[2]; continue
        a, b, punch, subs = p
        parts.append(cut(src, a, b, f'{tmp}/p{k}.mp4', z=(1.18, 0.35) if punch or k == 0 else None, voice=True))
        for s0, s1, tx in subs:
            png = f'{tmp}/sub{k}_{s0}.png'; subtitle(tx).save(png); ev.append((png, t + s0, t + s1, 0, 0.05))
        if k == 1: marks['guess_end'] = t + (b - a)
        t += b - a
    body = concat(parts, f'{tmp}/body.mp4'); d = dur_of(body)
    h1, b1 = h1_card('Guess the price!', 'sticker', 240, 'Inka guess sun lo…'); h1.save(f'{tmp}/h1.png')
    ev.insert(0, (f'{tmp}/h1.png', 0.0, 3.0, 0, 0.08))
    stamp('GALAT!', angle=-10, y=760, size=150, color=(200, 40, 60)).save(f'{tmp}/galat.png')
    ev.append((f'{tmp}/galat.png', marks['guess_end'] - 0.9, marks['guess_end'], 0, 0.05))
    reveal_card(o).save(f'{tmp}/reveal.png'); ev.append((f'{tmp}/reveal.png', marks['reveal'], marks['reveal'] + 2.2, 40, 0.12))
    r25.card_price(o, False, 'top', 0, 300).save(f'{tmp}/price.png'); ev.append((f'{tmp}/price.png', marks['reveal'] + 2.2, d, 60, 0.3))
    ovl = overlay(body, ev, f'{tmp}/ov.mp4', tmp)
    bz, dg, wh = sfx(tmp)
    st = still(src, 7.5, f'{tmp}/still.png')
    pr = get(f"https://diorin.com/products/{sp['handle']}.js")
    try:
        img = 'https:' + pr['featured_image'] if pr['featured_image'].startswith('//') else pr['featured_image']
        open(f'{tmp}/pdp.jpg', 'wb').write(urllib.request.urlopen(urllib.request.Request(img + ('&' if '?' in img else '?') + 'width=900', headers=UA), timeout=40).read()); st = f'{tmp}/pdp.jpg'
    except Exception: pass
    end = r25.end_card(o, st, False).convert('RGB').save(f'{tmp}/end.png') or f'{tmp}/end.png'
    final, total, off = finish(ovl, end, body, sp['music'], sp['id'], tmp, voice_vol=0.10,
                               sfx=[(bz, marks['guess_end'] - 0.9, 0.55), (wh, marks['reveal'] - 0.1, 0.6), (dg, marks['reveal'] + 0.1, 0.7)])
    sheet(sp['id'], final, [0.1, 1.5, 3.5, marks['guess_end'] - 0.5, marks['reveal'] + 0.6, marks['reveal'] + 1.8, marks['reveal'] + 3.0, total - 4.5, total - 1.0])
    return dict(id=sp['id'], file=os.path.basename(final), fmt='vox', dur=total, music=sp['music'], music_from=off, h1='Guess the price! / Inka guess sun lo…', landing=o['url'],
                products=[dict(name=o['name'], color=o['color'], price=o['price'], cmp=o['cmp'], pct=o['pct'], url=o['url'], row=sp['row'], src=sp['src'])], voice=True)


if __name__ == '__main__':
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'prices': fetch_prices(); print('ok'); sys.exit()
    P = json.load(open(f'{TOOLS}/batch2_prices.json', encoding='utf-8')); A = all_specs(); os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    ids = list(A) if args == ['all'] else [i for i in A if i.startswith('CAT')] if args == ['cat'] else [i for i in A if i.startswith('HOOK')] if args == ['hook'] else args
    for i in ids:
        sp = A[i]
        try:
            info = render_vox(sp, P) if sp['fmt'] == 'vox' else render_single(sp, P) if sp['fmt'] == 'single' else render_multi(sp, P)
            json.dump(info, open(f"{TMP}/{i}/info.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            print('OK', i, info['dur'])
        except Exception as e:
            print('FAIL', i, str(e)[-600:])
