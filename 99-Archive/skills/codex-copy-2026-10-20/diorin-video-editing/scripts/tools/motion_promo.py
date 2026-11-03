"""Diorin motion promo (brand version of the 'Promo 9.9' reference): big live price build, rings drop onto a podium,
sparkle burst, necklace on a bust, Shop-now button morph, logo end card. Frames drawn with Pillow, encoded by ffmpeg.
  python motion_promo.py  -> _edits/MOTION/MOTION-01-Diwali-From399.mp4
"""
import json, math, os, subprocess, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

ROOT = 'E:/Z temps/Diorin Creative'
SP = 'C:/Users/parth/AppData/Local/Temp/claude/E--Z-temps-Diorin-Creative/5efcb415-89ba-4c0f-9d05-9e82abbd2ce2/scratchpad/motion'
OUT = f'{ROOT}/_edits/MOTION'; os.makedirs(OUT, exist_ok=True)
NAME = 'MOTION-01-Diwali-From399'
MUSIC = f'{ROOT}/_edits/_music/mixkit-228.mp3'
LOGO_ROSE, LOGO_CREAM = 'D:/Editing Project/Diorin/Logo/Logo_Color.png', 'D:/Editing Project/Diorin/Logo/Logo-Black.png'
W, H, FPS, DUR = 1080, 1920, 30, 14.5
ROSE, ROSE_D, ROSE_L, CREAM, INK, WHITE = (188, 138, 151), (142, 90, 104), (226, 196, 203), (251, 246, 241), (43, 32, 36), (255, 255, 255)
F = 'C:/Windows/Fonts/'
SERIF_B, SANS_B, SANS_SB, SANS = F + 'georgiab.ttf', F + 'segoeuib.ttf', F + 'seguisb.ttf', F + 'segoeui.ttf'
UA = {'User-Agent': 'Mozilla/5.0'}
def font(p, s): return ImageFont.truetype(p, int(s))

# ---------- live data (only what diorin.com shows) ----------
def pdp(h, color='Gold'):
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://diorin.com/products/{h}.js', headers=UA), timeout=30))
    v = next(x for x in d['variants'] if x['title'] == color); assert v['available']
    p, c = v['price'] / 100, (v['compare_at_price'] or 0) / 100
    return dict(name=' '.join(d['title'].split()), price=p, cmp=c, pct=int((c - p) / c * 100) if c > p else 0)
home = urllib.request.urlopen(urllib.request.Request('https://diorin.com/', headers=UA), timeout=30).read().decode('utf-8', 'ignore')
assert 'jewellery starting at just ₹399' in home, 'site offer changed: update the headline'
RA, RB, NK = pdp('silver-luxe-triple-row-open-ring-gold'), pdp('the-sun-kissed-bird-statement-ring-gold'), pdp('elegant-crystal-drop-necklace-gold')

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def ease_out(x): return 1 - (1 - x) ** 3
def ease_in_out(x): return 3 * x * x - 2 * x * x * x
def back_out(x, s=1.7): x -= 1; return x * x * ((s + 1) * x + s) + 1
def bounce(x):
    if x < 1 / 2.75: return 7.5625 * x * x
    if x < 2 / 2.75: x -= 1.5 / 2.75; return 7.5625 * x * x + .75
    if x < 2.5 / 2.75: x -= 2.25 / 2.75; return 7.5625 * x * x + .9375
    x -= 2.625 / 2.75; return 7.5625 * x * x + .984375

# ---------- static assets ----------
def background():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((x - W * 0.5) / 700) ** 2 + ((y - H * 0.55) / 900) ** 2))
    top = np.array(CREAM, np.float32); glow = np.array((244, 222, 227), np.float32); edge = np.array((233, 205, 212), np.float32)
    v = (y / H)[..., None]
    base = top * (1 - v * 0.35) + edge * (v * 0.35)
    img = base * (1 - g[..., None] * 0.6) + glow * (g[..., None] * 0.6)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
BG = background()

def gradient_text(text, fnt, c1, c2, shine=None):
    """Text filled with a vertical rose-gold gradient, optional diagonal shine band at position shine (0..1)."""
    bb = fnt.getbbox(text); w, h = bb[2] - bb[0] + 20, bb[3] - bb[1] + 20
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).text((10 - bb[0], 10 - bb[1]), text, font=fnt, fill=255)
    yy = np.linspace(0, 1, h)[:, None]
    col = np.array(c1, np.float32) * (1 - yy[..., None]) + np.array(c2, np.float32) * yy[..., None]
    col = np.repeat(col, w, axis=1)
    if shine is not None:
        xx = np.arange(w)[None, :] + np.arange(h)[:, None] * 0.5
        c = shine * (w + h) - h * 0.25
        band = np.clip(1 - np.abs(xx - c) / 70, 0, 1)[..., None]
        col = col * (1 - band * 0.75) + 255 * band * 0.75
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert('RGBA'); im.putalpha(mask)
    return im

def shadow(im, rad=18, off=(0, 14), alpha=110):
    a = im.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new('RGBA', im.size, (60, 30, 40, 0)); sh.putalpha(a)
    pad = rad * 3; big = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(sh.filter(ImageFilter.GaussianBlur(0)), (pad + off[0], pad + off[1])); big = big.filter(ImageFilter.GaussianBlur(rad))
    big.alpha_composite(im, (pad, pad)); return big, pad

def load_cut(p, h):
    im = Image.open(p).convert('RGBA')
    a = np.array(im.split()[3]); rows = np.where(a.max(1) > 40)[0]
    # drop stray specks: keep the tallest connected run of rows
    runs, s = [], rows[0]
    for i in range(1, len(rows)):
        if rows[i] - rows[i - 1] > 6: runs.append((s, rows[i - 1])); s = rows[i]
    runs.append((s, rows[-1])); r0, r1 = max(runs, key=lambda r: r[1] - r[0])
    im = im.crop((0, r0, im.width, r1 + 1)); im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
RING_A, RING_B, NECK = load_cut(f'{SP}/ringA.png', 230), load_cut(f'{SP}/ringB.png', 300), load_cut(f'{SP}/neck.png', 560)
RING_A_S, pa = shadow(RING_A); RING_B_S, pb = shadow(RING_B); NECK_S, pn = shadow(NECK, rad=10, off=(0, 8), alpha=90)

def podium():
    im = Image.new('RGBA', (820, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def tier(cx, top, rx, ry, hgt, shade):
        for k in range(hgt):  # cylinder side, light falloff
            c = tuple(int(v * (0.86 + 0.14 * (1 - k / hgt))) for v in shade)
            d.ellipse((cx - rx, top + k, cx + rx, top + k + ry * 2), fill=c + (255,))
        d.ellipse((cx - rx, top, cx + rx, top + ry * 2), fill=(255, 252, 250, 255), outline=ROSE_L + (255,), width=3)
    tier(410, 140, 400, 70, 110, (240, 228, 230)); tier(410, 70, 300, 52, 70, (247, 238, 240))
    return im
PODIUM, ppad = shadow(podium(), rad=26, off=(0, 20), alpha=70)

def bust():
    w, h = 820, 980; m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((w / 2 - 105, 0, w / 2 + 105, 470), 100, fill=255)          # neck
    d.ellipse((0, 400, w, 760), fill=255); d.rectangle((0, 580, w, h), fill=255)   # shoulders + chest
    d.polygon([(w / 2 - 105, 380), (w / 2 + 105, 380), (w / 2 + 330, 470), (w / 2 - 330, 470)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    light = np.exp(-(((xx - w * 0.42) / 260) ** 2 + ((yy - h * 0.45) / 380) ** 2))
    base = np.array(ROSE_D, np.float32) * 0.9; hi = np.array(ROSE, np.float32) * 1.08
    col = base * (1 - light[..., None]) + hi * light[..., None]
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert('RGBA'); im.putalpha(m)
    base_plate = Image.new('RGBA', (w, 90), (0, 0, 0, 0)); ImageDraw.Draw(base_plate).ellipse((60, 0, w - 60, 90), fill=(120, 76, 88, 255))
    out = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); out.alpha_composite(base_plate, (0, h - 50)); out.alpha_composite(im, (0, 0))
    return out
BUST, bpad = shadow(bust(), rad=30, off=(0, 24), alpha=80)

def star(size, alpha=255, color=WHITE):
    s = int(size); im = Image.new('RGBA', (s * 2 + 4, s * 2 + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s + 2
    pts = [(c, c - s), (c + s * .16, c - s * .16), (c + s, c), (c + s * .16, c + s * .16), (c, c + s), (c - s * .16, c + s * .16), (c - s, c), (c - s * .16, c - s * .16)]
    d.polygon(pts, fill=color + (alpha,)); return im.filter(ImageFilter.GaussianBlur(0.6))

def price_tag(o, short):
    f1, f2, f3 = font(SANS_SB, 30), font(SANS_B, 44), font(SANS, 30)
    p = f"₹{int(o['price']):,}"; c = f"₹{int(o['cmp']):,}" if o['pct'] else ''
    w = int(max(f1.getlength(short), f2.getlength(p) + f3.getlength(c) + 22) + 56); h = 128
    im = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 20, w, 20 + h), 26, fill=(255, 255, 255, 235), outline=ROSE_L + (255,), width=2)
    d.text((28, 34), short, font=f1, fill=INK); d.text((26, 70), p, font=f2, fill=INK)
    if c:
        x = 26 + f2.getlength(p) + 18; d.text((x, 84), c, font=f3, fill=(128, 116, 120)); l, t, r, b = d.textbbox((x, 84), c, font=f3); d.line((l, (t + b) // 2 + 2, r, (t + b) // 2 + 2), fill=(128, 116, 120), width=3)
        bt = f"{o['pct']}% OFF"; fb = font(SANS_B, 26); bw = fb.getlength(bt) + 30
        d.rounded_rectangle((w - bw - 6, 0, w + 4 - 6, 42), 21, fill=ROSE); d.text((w - bw / 2 - 6, 21), bt, font=fb, fill=WHITE, anchor='mm')
    return im
TAG_A, TAG_B, TAG_N = price_tag(RA, 'Luxe Triple-Row Ring'), price_tag(RB, 'Sun-Kissed Bird Ring'), price_tag(NK, 'Elegant Crystal Drop Necklace')

LOGO_SM = Image.open(LOGO_ROSE).convert('RGBA'); LOGO_SM = LOGO_SM.crop(LOGO_SM.getbbox()); LOGO_SM.thumbnail((210, 210))
LOGO_BIG = Image.open(LOGO_ROSE).convert('RGBA'); LOGO_BIG = LOGO_BIG.crop(LOGO_BIG.getbbox()); LOGO_BIG.thumbnail((520, 520))
SPARKS = [(((i * 137) % 1000) / 1000 * W, ((i * 389) % 1000) / 1000 * H, 6 + (i * 53) % 14, (i * 0.37) % 1) for i in range(46)]

def paste(fr, im, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.01 or scale <= 0.01: return
    if scale != 1.0: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- header: "₹399" build ----------
F_BIG = font(SERIF_B, 300)
def header(fr, t, a=1.0):
    if a <= 0: return
    d = ImageDraw.Draw(fr)
    ap = ease_out(prog(t, 0.0, 0.4)) * a
    if ap > 0:
        f = font(SANS_B, 40); txt = 'DIWALI SALE IS LIVE'; tw = f.getlength(txt) + 70
        lay = Image.new('RGBA', (W, 120), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle(((W - tw) / 2, 20, (W + tw) / 2, 92), 36, fill=ROSE + (255,)); ld.text((W / 2, 56), txt, font=f, fill=WHITE, anchor='mm')
        paste(fr, lay, W / 2, 205 - 30 * (1 - ap), ap)
    sub_a = ease_out(prog(t, 0.2, 0.6)) * a
    if sub_a > 0:
        lay = Image.new('RGBA', (W, 80), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((W / 2, 40), 'Jewellery starting at just', font=font(SERIF_B, 50), fill=INK + (255,), anchor='mm')
        paste(fr, lay, W / 2, 315, sub_a)
    chars = ['₹', '3', '9', '9']; widths = [F_BIG.getlength(c) for c in chars]; total = sum(widths); x = W / 2 - total / 2
    sh = (t - 1.3) / 1.6 if t > 1.3 else None
    sh = (sh % 1.6) if sh is not None else None
    for i, ch in enumerate(chars):
        p = prog(t, 0.35 + i * 0.16, 0.35 + i * 0.16 + 0.45)
        if p > 0:
            g = gradient_text(ch, F_BIG, (214, 160, 174), (112, 58, 74), shine=sh if sh is not None and sh < 1 else None)
            y = 520 - 160 * (1 - bounce(p))
            paste(fr, g, x + widths[i] / 2, y, min(1, p * 3) * a)
        x += widths[i]

def sparkles(fr, t, a=1.0):
    for (sx, sy, s, ph) in SPARKS:
        k = (math.sin((t * 1.6 + ph * 6.28) * 2) + 1) / 2
        y = (sy - t * 22) % H
        paste(fr, star(s * (0.5 + 0.5 * k), int(180 * k), (255, 255, 255) if ph > .5 else (232, 196, 205)), sx, y, a)

def frame(t):
    fr = BG.copy(); sparkles(fr, t)
    # logo top
    paste(fr, LOGO_SM, W / 2, 95, ease_out(prog(t, 0, 0.5)) * (1 - prog(t, 11.0, 11.3)))
    head_a = 1 - prog(t, 11.0, 11.3)
    header(fr, t, head_a)
    # ---- scene 2: podium + rings (1.3 - 5.4) ----
    s2 = prog(t, 1.3, 1.9)
    if 1.3 <= t < 5.6:
        zoom = 1 + 0.18 * ease_in_out(prog(t, 3.8, 5.4)); out = 1 - prog(t, 5.25, 5.55)
        py = 1580 + 420 * (1 - ease_out(s2))
        paste(fr, PODIUM, W / 2, py, out, zoom)
        for (im, tag, x0, delay, top) in ((RING_A_S, TAG_A, 390, 1.75, 1495 - 115), (RING_B_S, TAG_B, 700, 2.05, 1495 - 150)):
            p = prog(t, delay, delay + 0.7)
            if p > 0:
                bob = math.sin((t - delay) * 2.4) * 8 * prog(t, delay + 0.7, delay + 1.2)
                y = top - 700 * (1 - bounce(p)) + bob
                cx = W / 2 + (x0 - W / 2) * zoom; cy = 1500 + (y - 1500) * zoom
                paste(fr, im, cx, cy, min(1, p * 2.5) * out, zoom)
                tp = ease_out(prog(t, delay + 0.8, delay + 1.2))
                paste(fr, tag, x0, 1800 + 40 * (1 - tp), tp * (1 - prog(t, 3.7, 3.95)))
    # ---- burst transition (5.3 - 6.0) ----
    if 5.3 <= t < 6.1:
        p = prog(t, 5.3, 6.0)
        for k in range(14):
            ang = k / 14 * 6.283; r = 60 + 620 * ease_out(p)
            paste(fr, star(40 + 30 * (k % 3), int(255 * (1 - p))), W / 2 + math.cos(ang) * r, 1180 + math.sin(ang) * r)
        flash = Image.new('RGBA', (W, H), (255, 255, 255, int(200 * math.sin(p * math.pi)))); fr.alpha_composite(flash)
        paste(fr, star(260 * (1 - abs(p - 0.4)), int(255 * (1 - p))), W / 2, 1180)
    # ---- scene 3: bust + necklace (5.6 - 9.4) ----
    if 5.6 <= t < 9.6:
        out = 1 - prog(t, 9.1, 9.45); zoom = 1 + 0.10 * ease_in_out(prog(t, 7.2, 9.2))
        bp = ease_out(prog(t, 5.6, 6.3))
        paste(fr, BUST, W / 2, 1560 + 500 * (1 - bp), out, zoom)
        npg = prog(t, 6.2, 7.0)
        if npg > 0:
            y = 1215 - 600 * (1 - back_out(npg, 1.2))
            paste(fr, NECK_S, W / 2, 1500 + (y - 1500) * zoom, min(1, npg * 2) * out, zoom)
        tp = ease_out(prog(t, 7.1, 7.5))
        paste(fr, TAG_N, W / 2, 1745 + 40 * (1 - tp), tp * out)
    # ---- scene 4: Shop now -> diorin.com button (9.4 - 11.2) ----
    if 9.35 <= t < 11.3:
        out = 1 - prog(t, 11.0, 11.3)
        lay = Image.new('RGBA', (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        bw, bh = 520, 120; x0, y0 = (W - bw) / 2, 120
        dp = ease_in_out(prog(t, 9.4, 9.9))
        if prog(t, 10.35, 10.6) == 0:
            # outline draws itself, then "Shop now"
            pts = 60; per = []
            for i in range(int(pts * dp) + 1):
                u = i / pts; ang = u * 6.283 - 1.57
                per.append((W / 2 + math.cos(ang) * bw / 2 * 1.02, y0 + bh / 2 + math.sin(ang) * bh / 2 * 1.02))
            if dp < 1 and len(per) > 1: d.line(per, fill=ROSE_D + (255,), width=6)
            if dp >= 1: d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 60, outline=ROSE_D + (255,), width=6)
            ta = ease_out(prog(t, 9.8, 10.1)); d.text((W / 2, y0 + bh / 2), 'Shop now', font=font(SANS_B, 58), fill=ROSE_D + (int(255 * ta),), anchor='mm')
        else:
            mp = ease_out(prog(t, 10.35, 10.7)); w2 = bw + 140 * mp; x2 = (W - w2) / 2
            d.rounded_rectangle((x2, y0, x2 + w2, y0 + bh), 60, fill=ROSE + (int(255 * mp),), outline=ROSE_D + (255,), width=6)
            d.text((W / 2, y0 + bh / 2), 'Shop on diorin.com', font=font(SANS_B, 54), fill=(255, 255, 255, int(255 * mp)), anchor='mm')
        d.text((W / 2, y0 + bh + 70), 'COD  ·  Free delivery  ·  5-day exchange', font=font(SANS_SB, 38), fill=INK + (int(255 * ease_out(prog(t, 9.9, 10.3))),), anchor='mm')
        for k, (im, x) in enumerate(((RING_A, 260), (NECK, 540), (RING_B, 820))):
            pp = back_out(prog(t, 9.4 + k * 0.12, 9.85 + k * 0.12))
            paste(fr, im, x, 900, clamp(pp) * out, (0.62 if im is not NECK else 0.5) * max(pp, 0.01))
        paste(fr, lay, W / 2, 1380, out)
    # ---- scene 5: end card (11.0 - end) ----
    if t >= 11.0:
        p = ease_out(prog(t, 11.0, 11.4)); card = Image.new('RGBA', (W, H), CREAM + (int(255 * p),)); fr.alpha_composite(card)
        lp = prog(t, 11.2, 11.9); paste(fr, LOGO_BIG, W / 2, 860, ease_out(lp), 0.85 + 0.15 * back_out(lp))
        tp = ease_out(prog(t, 11.8, 12.2)); d = ImageDraw.Draw(fr)
        d.text((W / 2, 1180 + 20 * (1 - tp)), 'Trusted by 2 Lakh+ customers', font=font(SANS_SB, 44), fill=INK + (int(255 * tp),), anchor='mm')
        d.text((W / 2, 1250 + 20 * (1 - tp)), 'diorin.com', font=font(SERIF_B, 50), fill=ROSE_D + (int(255 * tp),), anchor='mm')
    return fr.convert('RGB')

if __name__ == '__main__':
    tmpv = f'{SP}/{NAME}-video.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmpv], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 60 == 0: print(f'frame {i}/{n}', flush=True)
    p.stdin.close(); p.wait()
    final = f'{OUT}/{NAME}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpv, '-ss', '0', '-i', MUSIC, '-filter_complex', f'[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=t=in:d=0.2,afade=t=out:st={DUR - 1.5}:d=1.5,loudnorm=I=-14:TP=-1.5[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final], check=True)
    json.dump(dict(file=os.path.basename(final), products=[RA, RB, NK], music=os.path.basename(MUSIC)), open(f'{SP}/{NAME}-info.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('OK', final)
