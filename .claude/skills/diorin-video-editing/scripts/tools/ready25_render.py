"""READY-25 renderer (Windows). Diorin Meta ads: hook + double hook + live offer + Diorin end card.

  python ready25_render.py prices            -> refresh live PDP prices into ready25_prices.json
  python ready25_render.py render 1 2 ...    -> render those spec numbers (or 'all')
  python ready25_render.py sheet 1 2 ...     -> QA frame sheet per output

Text is drawn with Pillow as PNG cards; ffmpeg only overlays them. Source footage is never written.
Prices/discounts come only from diorin.com/products/<handle>.js (the site's own % OFF rounds down).
"""
import glob, json, math, os, re, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = 'E:/Z temps/Diorin Creative'
TOOLS = f'{ROOT}/_edits/_tools'
OUT = f'{ROOT}/_edits/READY-25'
CHECK = f'{OUT}/_check-frames'
MUSIC = sorted(glob.glob(f'{ROOT}/_edits/_music/*.mp3'))
LOGO_DIR = 'D:/Editing Project/Diorin/Logo'
LOGO_ROSE = f'{LOGO_DIR}/Logo_Color.png'
LOGO_CREAM = f'{LOGO_DIR}/Logo-Black.png'   # file names are swapped on disk: this one is cream
TMP = os.environ.get('R25_TMP', 'C:/Users/parth/AppData/Local/Temp/claude/E--Z-temps-Diorin-Creative/30c09a01-a4d3-4bab-9cd8-17e102a7fcef/scratchpad/r25tmp')

W, H, FPS = 1080, 1920, 30
END = 3.0
ROSE, ROSE_D, CREAM, INK, GREY = (188, 138, 151), (142, 90, 104), (251, 246, 241), (43, 32, 36), (128, 116, 120)
F = 'C:/Windows/Fonts/'
SERIF_B, SERIF = F + 'georgiab.ttf', F + 'georgia.ttf'
SANS_B, SANS_SB, SANS = F + 'segoeuib.ttf', F + 'seguisb.ttf', F + 'segoeui.ttf'
if not os.path.exists(SANS_SB): SANS_SB = SANS_B
BANNED = re.compile(r'warrant|tarnish|waterproof|\blasts?\b|lifetime|guarantee', re.I)
STRIP = 'COD  ·  Free delivery  ·  5-day exchange'
UA = {'User-Agent': 'Mozilla/5.0'}


def font(p, s): return ImageFont.truetype(p, s)
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(' '.join(cmd[:6]) + '\n' + r.stderr[-1500:])
    return r.stdout
def specs(): return json.load(open(f'{TOOLS}/ready25_specs.json', encoding='utf-8'))
def src_path(s):
    p = f"{ROOT}/{s['src']}"
    return p if os.path.exists(p) else glob.glob(p)[0]
def rupee(x): return '₹{:,}'.format(int(round(x)))


# ---------------- live prices ----------------
def fetch_prices():
    out = {}
    for s in specs():
        h = s.get('handle')
        if h and h not in out:
            d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://diorin.com/products/{h}.js', headers=UA), timeout=30))
            out[h] = {'title': re.sub(r'\s+', ' ', d['title']).strip(), 'variants': {v['title']: {'price': v['price'] / 100, 'cmp': (v['compare_at_price'] or 0) / 100, 'available': v['available']} for v in d['variants']}}
        c = s.get('collection')
        if c and f'c:{c}' not in out:
            d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://diorin.com/collections/{c}/products.json?limit=250', headers=UA), timeout=30))
            ps = [float(v['price']) for p in d['products'] for v in p['variants'] if v['available']]
            out[f'c:{c}'] = {'min': min(ps)}
    d = json.load(urllib.request.urlopen(urllib.request.Request('https://diorin.com/collections/best-seller/products.json?limit=250', headers=UA), timeout=30))
    out['c:best-seller'] = {'min': min(float(v['price']) for p in d['products'] for v in p['variants'] if v['available'])}
    json.dump(out, open(f'{TOOLS}/ready25_prices.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return out


def offer(s, P):
    """Return dict with everything the cards print, all from the live site."""
    if s.get('handle'):
        p = P[s['handle']]; v = p['variants'][s['color']]
        pct = int((v['cmp'] - v['price']) / v['cmp'] * 100) if v['cmp'] > v['price'] else 0   # site rounds down
        return dict(kind='pdp', name=p['title'], color=s['color'], price=v['price'], cmp=v['cmp'], pct=pct, available=v['available'],
                    url=f"https://diorin.com/products/{s['handle']}")
    c = s.get('collection', 'best-seller')
    return dict(kind='col', name=s.get('collection_label', 'Best sellers'), frm=P[f'c:{c}']['min'], url=f'https://diorin.com/collections/{c}')


# ---------------- drawing helpers ----------------
def rrect(d, box, r, fill, outline=None, width=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def shadowed(img, rad=18, off=(0, 8), alpha=90):
    """Put a soft drop shadow under the non-transparent part of img (RGBA, same canvas)."""
    a = img.split()[3]
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda x: min(alpha, x)))
    sh = sh.filter(ImageFilter.GaussianBlur(rad))
    base = Image.new('RGBA', img.size, (0, 0, 0, 0)); base.alpha_composite(sh, off); base.alpha_composite(img)
    return base

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def canvas(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def card_h1(text, y=250):
    """Hook 1: cream card, serif ink headline, rose accent bar. Top band."""
    im = canvas(); d = ImageDraw.Draw(im)
    size = 78
    while True:
        f = font(SERIF_B, size); lines = wrap(text, f, 860)
        if len(lines) <= 2 or size <= 58: break
        size -= 4
    lh = int(size * 1.22); tw = max(f.getlength(l) for l in lines)
    bw, bh = int(tw + 110), lh * len(lines) + 70
    x0 = (W - bw) // 2
    rrect(d, (x0, y, x0 + bw, y + bh), 34, CREAM + (240,))
    d.rectangle((x0 + 40, y + bh - 16, x0 + 130, y + bh - 10), fill=ROSE)
    for i, l in enumerate(lines):
        d.text((W // 2, y + 34 + i * lh), l, font=f, fill=INK, anchor='ma')
    return shadowed(im), y + bh

def strike_text(d, xy, text, f, fill, anchor='la'):
    d.text(xy, text, font=f, fill=fill, anchor=anchor)
    l, t, r, b = d.textbbox(xy, text, font=f, anchor=anchor)
    yy = (t + b) // 2 + 2; d.line((l - 2, yy, r + 2, yy), fill=fill, width=4)

def card_h2(o, y):
    """Hook 2 (double hook): rose offer pill. Live site offer only."""
    im = canvas(); d = ImageDraw.Draw(im)
    f1, f2, f3 = font(SANS_B, 46), font(SANS_B, 84), font(SANS, 46)
    if o['kind'] == 'pdp' and o['pct']:
        top = f"DIWALI SALE  ·  {o['pct']}% OFF"
        big, small = rupee(o['price']), rupee(o['cmp'])
    elif o['kind'] == 'pdp':
        top, big, small = 'DIWALI SALE IS LIVE', rupee(o['price']), None
    else:
        top, big, small = 'DIWALI SALE IS LIVE', f"{o['name']} from {rupee(o['frm'])}", None
        f2 = font(SANS_B, 60)
    w2 = f2.getlength(big) + (f3.getlength(small) + 26 if small else 0)
    bw = int(max(f1.getlength(top), w2) + 110); bh = 200
    x0 = (W - bw) // 2
    rrect(d, (x0, y, x0 + bw, y + bh), 40, ROSE + (250,))
    d.text((W // 2, y + 22), top, font=f1, fill=(255, 255, 255), anchor='ma')
    xs = W // 2 - w2 / 2
    d.text((xs, y + 76), big, font=f2, fill=(255, 255, 255), anchor='la')
    if small:
        strike_text(d, (xs + f2.getlength(big) + 26, y + 104), small, f3, (250, 228, 234))
    return shadowed(im)

def card_payoff(text, y=250):
    im = canvas(); d = ImageDraw.Draw(im); f = font(SERIF_B, 54)
    lines = wrap(text, f, 860); lh = 68
    bw = int(max(f.getlength(l) for l in lines) + 90); bh = lh * len(lines) + 50; x0 = (W - bw) // 2
    rrect(d, (x0, y, x0 + bw, y + bh), 30, (43, 32, 36, 200))
    for i, l in enumerate(lines): d.text((W // 2, y + 25 + i * lh), l, font=f, fill=CREAM, anchor='ma')
    return shadowed(im)

def card_price(o, silver, pos='bottom', minw=0, ytop=300):
    """Bottom-left price card + strip + small logo, shown after the hook until the end card."""
    im = canvas(); d = ImageDraw.Draw(im)
    x0, y0 = 56, (ytop if pos == 'top' else 1270)
    fn, fp, fs, fb = font(SANS_SB, 40), font(SANS_B, 88), font(SANS, 44), font(SANS_B, 36)
    if o['kind'] == 'pdp':
        name = o['name']
        if fn.getlength(name) > 760: fn = font(SANS_SB, 34)
        if fn.getlength(name) > 860: name = name[:40].rstrip() + '…'
        sub = f"{o['color']}" + ('' if silver or o['color'] != 'Gold' else '  ·  18K gold plated')
        price = rupee(o['price']); cmp = rupee(o['cmp']) if o['pct'] else None
        w = max(fn.getlength(name), font(SANS, 32).getlength(sub), fp.getlength(price) + (fs.getlength(cmp) + 24 if cmp else 0)) + 76
        w = max(w, minw); bh = 262
        rrect(d, (x0, y0, x0 + w, y0 + bh), 30, CREAM + (242,))
        d.text((x0 + 34, y0 + 24), name, font=fn, fill=INK)
        d.text((x0 + 36, y0 + 74), sub, font=font(SANS, 32), fill=GREY)
        d.text((x0 + 34, y0 + 112), price, font=fp, fill=INK)
        if cmp:
            strike_text(d, (x0 + 34 + fp.getlength(price) + 24, y0 + 150), cmp, fs, GREY)
            badge = f"{o['pct']}% OFF"; bw = fb.getlength(badge) + 44
            bx, by = x0 + w - bw + 14, y0 - 30
            rrect(d, (bx, by, bx + bw, by + 62), 31, ROSE)
            d.text((bx + bw / 2, by + 31), badge, font=fb, fill=(255, 255, 255), anchor='mm')
    else:
        t1 = 'DIWALI SALE IS LIVE'; t2 = f"{o['name']} from {rupee(o['frm'])}"; f2 = font(SANS_B, 54)
        w = max(fb.getlength(t1), f2.getlength(t2)) + 76; bh = 170; yy = y0 + (0 if pos == 'top' else 90)
        rrect(d, (x0, yy, x0 + w, yy + bh), 30, CREAM + (242,))
        d.text((x0 + 36, yy + 26), t1, font=fb, fill=ROSE_D)
        d.text((x0 + 36, yy + 74), t2, font=f2, fill=INK)
    # strip
    fst = font(SANS_SB, 32); sw = fst.getlength(STRIP) + 64
    rrect(d, (x0, 1560, x0 + sw, 1622), 31, (43, 32, 36, 205))
    d.text((x0 + 32, 1591), STRIP, font=fst, fill=CREAM, anchor='lm')
    # logo (cream) bottom-right
    lg = Image.open(LOGO_CREAM).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((190, 190))
    im.alpha_composite(lg, (W - lg.width - 56, 1560 + 31 - lg.height // 2))
    return shadowed(im, rad=14, alpha=70)

def end_card(o, still_png, silver):
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    lg = Image.open(LOGO_ROSE).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((360, 360))
    im.alpha_composite(lg, ((W - lg.width) // 2, 130))
    st = Image.open(still_png).convert('RGB')
    pw, ph = 620, 760; st = st.resize((pw, int(st.height * pw / st.width)))
    top = max(0, (st.height - ph) // 2); st = st.crop((0, top, pw, top + ph))
    mask = Image.new('L', (pw, ph), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw, ph), 36, fill=255)
    px, py = (W - pw) // 2, 130 + lg.height + 50
    rrect(d, (px - 8, py - 8, px + pw + 8, py + ph + 8), 42, ROSE)
    im.paste(st, (px, py), mask)
    y = py + ph + 46
    if o['kind'] == 'pdp':
        fnm = font(SERIF_B, 46); nl = wrap(o['name'], fnm, 900)
        for l in nl: d.text((W // 2, y), l, font=fnm, fill=INK, anchor='ma'); y += 58
        y += 16
        price = rupee(o['price']); fp, fs = font(SANS_B, 76), font(SANS, 42)
        if o['pct']:
            cmp = rupee(o['cmp']); badge = f"{o['pct']}% OFF"; fb = font(SANS_B, 34)
            tw = fp.getlength(price) + 24 + fs.getlength(cmp) + 24 + fb.getlength(badge) + 40
            x = W // 2 - tw / 2
            d.text((x, y), price, font=fp, fill=INK); x += fp.getlength(price) + 24
            strike_text(d, (x, y + 30), cmp, fs, GREY); x += fs.getlength(cmp) + 24
            rrect(d, (x, y + 14, x + fb.getlength(badge) + 40, y + 70), 28, ROSE)
            d.text((x + (fb.getlength(badge) + 40) / 2, y + 42), badge, font=fb, fill=(255, 255, 255), anchor='mm')
        else:
            d.text((W // 2, y), price, font=fp, fill=INK, anchor='ma')
        y += 112
    else:
        d.text((W // 2, y), 'Diwali Sale is live', font=font(SERIF_B, 50), fill=INK, anchor='ma'); y += 74
        d.text((W // 2, y), f"{o['name']} from {rupee(o['frm'])}", font=font(SANS_B, 52), fill=ROSE_D, anchor='ma'); y += 100
    btn = 'Shop now  ·  diorin.com'; fbn = font(SANS_B, 44); bw = fbn.getlength(btn) + 110
    rrect(d, ((W - bw) / 2, y, (W + bw) / 2, y + 92), 46, ROSE)
    d.text((W // 2, y + 46), btn, font=fbn, fill=(255, 255, 255), anchor='mm'); y += 128
    d.text((W // 2, y), 'Trusted by 2 Lakh+ customers', font=font(SANS_SB, 34), fill=INK, anchor='ma'); y += 52
    d.text((W // 2, y), STRIP, font=font(SANS, 32), fill=GREY, anchor='ma')
    return im


# ---------------- render ----------------
def music_offset(path, need):
    """Start where the track is already full (skip quiet intros): first 0.5-s window >= 70% of the loudest."""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    win = 4000; n = len(a) // win
    rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1))
    thr = 0.7 * np.percentile(rms, 95)
    for i in range(n):
        t = i * 0.5
        if rms[i] >= thr and t + need < len(a) / 8000 - 1: return t
    return 0.0

def render(s, P):
    os.makedirs(OUT, exist_ok=True); os.makedirs(CHECK, exist_ok=True)
    tmp = f"{TMP}/{s['n']:02d}"; os.makedirs(tmp, exist_ok=True)
    src = src_path(s); o = offer(s, P); silver = s.get('silver') or s.get('color') == 'Silver'
    for t in [s['h1'], s.get('payoff', '')]:
        assert not BANNED.search(t), t
    voice = s.get('voice', False)
    # 1) segments, normalised; first segment gets the hook punch-in (1.12 -> 1.0 over 1.6 s)
    parts = []
    for i, seg in enumerate(s['segs']):
        a, b = seg[0], seg[1]; mute = len(seg) > 2 and seg[2] == 'mute'
        vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}'
        if i == 0:
            vf += f",scale=w='trunc({W}*(1.12-0.12*min(t/1.6\\,1))/2)*2':h=-2:eval=frame,crop={W}:{H}"
        out = f'{tmp}/seg{i}.mp4'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', src, '-vf', vf, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p']
        if voice: cmd += ['-af', 'volume=0' if mute else 'anull', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k']
        else: cmd += ['-an']
        run(cmd + [out]); parts.append(out)
    with open(f'{tmp}/list.txt', 'w') as fh:
        for p in parts: fh.write(f"file '{p}'\n")
    body = f'{tmp}/body.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c', 'copy', body])
    dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', body]))
    # 2) cards
    h1, h1_bottom = card_h1(s['h1']); h1.save(f'{tmp}/h1.png')
    card_h2(o, h1_bottom + 26).save(f'{tmp}/h2.png')
    card_price(o, silver, s.get('price_pos', 'bottom'), s.get('price_minw', 0), s.get('price_y', 300)).save(f'{tmp}/price.png')
    if s.get('payoff'): card_payoff(s['payoff']).save(f'{tmp}/payoff.png')
    still = f'{tmp}/still.png'
    run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['still']), '-i', src, '-frames:v', '1', '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', still])
    end_card(o, still, silver).convert('RGB').save(f'{tmp}/end.png')
    # 3) overlays with fades + slide-ups
    T_H2, T_OUT, T_PRICE = 1.4, 3.6, 3.8
    ov = [('h1.png', 0.0, T_OUT, 0), ('h2.png', T_H2, T_OUT, 46), ('price.png', T_PRICE, dur, 60)]
    if s.get('payoff'): ov.append(('payoff.png', T_PRICE, min(dur, 7.0), 30))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', body]
    fc, last = [], '0:v'
    for k, (png, a, b, slide) in enumerate(ov):
        cmd += ['-loop', '1', '-t', f'{dur:.3f}', '-i', f'{tmp}/{png}']
        fin = 0.12 if a == 0 else 0.3
        fades = f"fade=t=in:st={a}:d={fin}:alpha=1" + (f",fade=t=out:st={b - 0.25:.2f}:d=0.25:alpha=1" if b < dur - 0.05 else '')
        fc.append(f"[{k + 1}:v]format=rgba,{fades}[c{k}]")
        y = f"'if(lt(t,{a}),0,{slide}*max(0,1-(t-{a})/0.35))'" if slide else '0'
        fc.append(f"[{last}][c{k}]overlay=x=0:y={y}:shortest=1[v{k}]"); last = f'v{k}'
    run(cmd + ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), f'{tmp}/ov.mp4'])
    # 4) end card + crossfade
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(END + 0.4), '-i', f'{tmp}/end.png', '-vf', f"scale={W}:{H},fps={FPS},format=yuv420p,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}", '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', f'{tmp}/end.mp4'])
    total = dur + END
    run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/ov.mp4', '-i', f'{tmp}/end.mp4', '-filter_complex', f'[0:v][1:v]xfade=transition=fade:duration=0.4:offset={dur - 0.4:.3f},format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-r', str(FPS), f'{tmp}/video.mp4'])
    total = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{tmp}/video.mp4']))
    # 5) audio
    track = MUSIC[(s['n'] - 1) % len(MUSIC)]; off = music_offset(track, total)
    name = f"{s['n']:02d}-{s['slug']}"
    mfil = f"atrim=start={off}:duration={total:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.4:.2f}:d=1.4"
    final_m, final_n = f'{OUT}/{name}.mp4', f'{OUT}/{name}-NO-MUSIC.mp4'
    vin = ['-i', f'{tmp}/video.mp4']
    if voice:
        # voice from body (pad through the end card), music bed ducked under it
        run(['ffmpeg', '-v', 'error', '-y', *vin, '-i', body, '-i', track, '-filter_complex',
             f"[1:a]apad=whole_dur={total:.3f},loudnorm=I=-15:TP=-1.5[vo];[2:a]{mfil},volume=0.16[mu];[vo][mu]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]",
             '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', final_m])
        run(['ffmpeg', '-v', 'error', '-y', *vin, '-i', body, '-filter_complex', f"[1:a]apad=whole_dur={total:.3f},loudnorm=I=-15:TP=-1.5[a]",
             '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', final_n])
    else:
        run(['ffmpeg', '-v', 'error', '-y', *vin, '-i', track, '-filter_complex', f"[1:a]{mfil},loudnorm=I=-14:TP=-1.5[a]",
             '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', final_m])
        run(['ffmpeg', '-v', 'error', '-y', *vin, '-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo',
             '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', final_n])
    info = dict(n=s['n'], file=f'{name}.mp4', nomusic=f'{name}-NO-MUSIC.mp4', dur=round(total, 1), music=os.path.basename(track), music_from=off,
                landing=o['url'], h1=s['h1'], hook_type=s.get('hook'), offer=o, row=s['row'], src=s['src'], voice=voice)
    json.dump(info, open(f'{tmp}/info.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sheet(s['n'], final_m)
    return info

def sheet(n, path=None):
    path = path or glob.glob(f'{OUT}/{n:02d}-*[!C].mp4')[0]
    d = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))
    ts = [0.1, 0.8, 2.0, 3.0, 4.5, d * 0.55, d - 3.6, d - 1.0]
    tiles = []
    for i, t in enumerate(ts):
        p = f'{TMP}/{n:02d}/qa{i}.png'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', path, '-frames:v', '1', '-vf', 'scale=270:480', p]); tiles.append(Image.open(p))
    c = Image.new('RGB', (270 * 8 + 7 * 6, 480 + 40), 'white'); dr = ImageDraw.Draw(c)
    for i, (t, im) in enumerate(zip(ts, tiles)):
        c.paste(im, (i * 276, 40)); dr.text((i * 276 + 6, 8), f'{t:.1f}s', font=font(SANS_B, 24), fill=INK)
    c.save(f'{CHECK}/{n:02d}-check.jpg', quality=88)


if __name__ == '__main__':
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'prices': print(json.dumps(fetch_prices(), indent=1, ensure_ascii=False)); sys.exit()
    P = json.load(open(f'{TOOLS}/ready25_prices.json', encoding='utf-8'))
    S = {s['n']: s for s in specs()}
    nums = sorted(S) if args == ['all'] else [int(a) for a in args]
    for n in nums:
        if cmd == 'render':
            try: print(json.dumps(render(S[n], P), ensure_ascii=False))
            except Exception as e: print(f'FAIL {n}: {e}')
        elif cmd == 'sheet': sheet(n)
