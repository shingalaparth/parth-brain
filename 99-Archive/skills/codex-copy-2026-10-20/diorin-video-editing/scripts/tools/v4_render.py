"""v4 template (FIX-PLAN 2026-10-13) — one video at a time for review.

  python v4_render.py <ID>      -> _edits/FIXED/<ID>.mp4 + _check-frames/<ID>-1fps.jpg

Single-product layout, all text inside the Instagram Reels safe band (y 270-1250, x 65-1015):
  0 s      hook (Georgia, biggest text) + optional trust pill — visible on frame 0
  ~1.0 s   price pill (live diorin.com price / % OFF), held to >= 3 s, placed per shot
  ~3.4 s   "worth it" value card — features from that product's own page, rows build one by one
  then     price card (name · price · % OFF · COD / Free delivery / 5-day exchange) to the end, placed per shot
  end      current Diorin end card design, re-laid inside the safe band; cards leave before the fade
No logo on the footage. Inter for names/prices/lines, Georgia for hooks. Spec: v4_specs.json.
"""
import json, os, sys
from PIL import Image, ImageDraw
import fix_render as fx            # sets b2.OUT = _edits/FIXED, TMP = _tools/_tmp; overlay / level / sheet / live prices
b2 = fx.b2; r25 = b2.r25
TOOLS = b2.TOOLS
W, H = b2.W, b2.H
ROSE, ROSE_D, CREAM, INK, GREY, WHITE = b2.ROSE, b2.ROSE_D, b2.CREAM, b2.INK, b2.GREY, (255, 255, 255)
SAFE_T, SAFE_B, SAFE_L, SAFE_R = 290, 1230, 65, 1015
FONT = f'{TOOLS}/fonts'
I_MED, I_SB, I_B, I_XB = f'{FONT}/Inter-Medium.ttf', f'{FONT}/Inter-SemiBold.ttf', f'{FONT}/Inter-Bold.ttf', f'{FONT}/Inter-ExtraBold.ttf'
SERIF_B = b2.SERIF_B
font, rrect, rupee, wrap = b2.font, b2.rrect, b2.rupee, b2.wrap
SALE = 'DIWALI SALE'              # one setting: after 31 Oct -> 'SALE'
STRIP = 'COD  ·  Free delivery  ·  5-day exchange'
ALLOWED_FEATURES = {'Anti-tarnish', 'Waterproof', 'Lightweight', 'Everyday wear', 'Adjustable', 'Sweat-proof'}   # Parth 2026-10-13; never Stainless steel / Hypoallergenic


def canvas(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def inside(x0, y0, x1, y1, what):
    assert SAFE_L - 1 <= x0 and x1 <= SAFE_R + 1 and SAFE_T - 1 <= y0 and y1 <= SAFE_B + 1, f'{what} outside safe band: {(x0, y0, x1, y1)}'


def hook_card(text, y):
    """Biggest text in the video: cream card, Georgia Bold, balanced 1-2 lines, small centred rose bar."""
    im = canvas(); d = ImageDraw.Draw(im); size = 96
    while True:
        f = font(SERIF_B, size); lines = wrap(text, f, 860)
        if len(lines) <= 2 or size <= 64: break
        size -= 4
    if len(lines) == 2 and len(lines[1].split()) == 1 and len(text.split()) > 2:      # no orphan word on line 2
        ws = text.split(); lines = [' '.join(ws[:len(ws) // 2]), ' '.join(ws[len(ws) // 2:])]
    lh = int(size * 1.18); tw = max(f.getlength(l) for l in lines)
    bw, bh = int(tw + 120), lh * len(lines) + 78; x0 = (W - bw) // 2
    inside(x0, y, x0 + bw, y + bh, 'hook')
    rrect(d, (x0, y, x0 + bw, y + bh), 36, CREAM + (246,))
    for i, l in enumerate(lines): d.text((W // 2, y + 30 + i * lh), l, font=f, fill=INK, anchor='ma')
    d.rounded_rectangle((W // 2 - 40, y + bh - 22, W // 2 + 40, y + bh - 15), 3, fill=ROSE)
    return b2.shadowed(im), y + bh


def trust_pill(y):
    im = canvas(); d = ImageDraw.Draw(im); f = font(I_SB, 34); t = 'Trusted by 2 Lakh+ customers'
    w = f.getlength(t) + 96; x0 = (W - w) / 2
    inside(x0, y, x0 + w, y + 64, 'trust pill')
    rrect(d, (x0, y, x0 + w, y + 64), 32, ROSE_D + (235,))
    d.ellipse((x0 + 24, y + 22, x0 + 44, y + 42), fill=CREAM)
    d.text((x0 + 58, y + 32), t, font=f, fill=WHITE, anchor='lm')
    return b2.shadowed(im, rad=10, alpha=70)


def price_pill(o, y):
    """Double hook: live price + % OFF from the product page."""
    im = canvas(); d = ImageDraw.Draw(im)
    f1, f2, f3 = font(I_B, 40), font(I_XB, 100), font(I_MED, 50)
    top = f"{SALE}  ·  {o['pct']}% OFF" if o['pct'] else f'{SALE} IS LIVE'
    big, small = rupee(o['price']), (rupee(o['cmp']) if o['pct'] else None)
    w2 = f2.getlength(big) + (f3.getlength(small) + 28 if small else 0)
    bw = int(max(f1.getlength(top), w2) + 120); bh = 214; x0 = (W - bw) // 2
    inside(x0, y, x0 + bw, y + bh, 'price pill')
    rrect(d, (x0, y, x0 + bw, y + bh), 44, ROSE + (250,))
    d.text((W // 2, y + 26), top, font=f1, fill=WHITE, anchor='ma')
    xs = W // 2 - w2 / 2
    d.text((xs, y + 78), big, font=f2, fill=WHITE)
    if small: b2.strike_text(d, (xs + f2.getlength(big) + 28, y + 118), small, f3, (250, 228, 234))
    return b2.shadowed(im)


def check_icon(d, cx, cy, r=26):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ROSE)
    d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=WHITE, width=7, joint='curve')


def value_card(header, rows, y):
    """Returns (base png with header, [row pngs]) so rows can build one by one."""
    fh, fr = font(I_B, 42), font(I_B, 60)
    w = int(max(fh.getlength(header), max(fr.getlength(r) for r in rows) + 92) + 110); x0 = (W - w) // 2
    rh = 92; h = 40 + 56 + 18 + rh * len(rows) + 22
    inside(x0, y, x0 + w, y + h, 'value card')
    base = canvas(); d = ImageDraw.Draw(base)
    rrect(d, (x0, y, x0 + w, y + h), 36, CREAM + (246,))
    d.text((W // 2, y + 40), header, font=fh, fill=ROSE_D, anchor='ma')
    pngs = []
    for i, r in enumerate(rows):
        im = canvas(); dd = ImageDraw.Draw(im); cy = y + 40 + 56 + 18 + rh * i + rh // 2
        check_icon(dd, x0 + 70, cy); dd.text((x0 + 116, cy), r, font=fr, fill=INK, anchor='lm'); pngs.append(im)
    return b2.shadowed(base), pngs, y + h


def price_card(o, pos):
    """Name · colour · price + strike + % OFF badge · COD / Free delivery / 5-day exchange line — one card, inside the safe band."""
    im = canvas(); d = ImageDraw.Draw(im); CH = 300
    y = SAFE_T if pos == 'top' else SAFE_B - CH; x0 = SAFE_L
    fn, fsub, fp, fs, fb, fl = font(I_SB, 48), font(I_MED, 38), font(I_XB, 92), font(I_MED, 46), font(I_B, 40), font(I_SB, 36)
    price = rupee(o['price']); cmp = rupee(o['cmp']) if o['pct'] else None; bt = f"{o['pct']}% OFF" if o['pct'] else None
    row = fp.getlength(price) + ((24 + fs.getlength(cmp) + 26 + fb.getlength(bt) + 44) if cmp else 0)
    w = int(max(fn.getlength(o['name']), fsub.getlength(o['color']), row, fl.getlength(STRIP)) + 76)
    inside(x0, y, x0 + w, y + CH, 'price card')
    rrect(d, (x0, y, x0 + w, y + CH), 30, CREAM + (248,))
    d.text((x0 + 36, y + 22), o['name'], font=fn, fill=INK)
    d.text((x0 + 38, y + 82), o['color'], font=fsub, fill=GREY)
    x = x0 + 34; d.text((x, y + 116), price, font=fp, fill=INK); x += fp.getlength(price) + 24
    if cmp:
        b2.strike_text(d, (x, y + 154), cmp, fs, GREY); x += fs.getlength(cmp) + 26
        bw = fb.getlength(bt) + 44; rrect(d, (x, y + 138, x + bw, y + 202), 32, ROSE); d.text((x + bw / 2, y + 170), bt, font=fb, fill=WHITE, anchor='mm')
    d.line((x0 + 36, y + 228, x0 + w - 36, y + 228), fill=(232, 220, 222), width=2)
    d.text((x0 + 36, y + 264), STRIP, font=fl, fill=INK, anchor='lm')
    return b2.shadowed(im, rad=14, alpha=80)


def end_card(o, still_png, tmp):
    """Current Diorin end card (rose logo, framed product photo, name, price, Shop now, COD line, trust line), fitted inside the safe band."""
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    lg = Image.open(r25.LOGO_ROSE).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((250, 125))
    y = SAFE_T; im.alpha_composite(lg, ((W - lg.width) // 2, y)); y += lg.height + 28
    fnm, fp, fs, fb, fbn = font(SERIF_B, 50), font(I_XB, 80), font(I_MED, 44), font(I_B, 36), font(I_B, 46)
    names = wrap(o['name'], fnm, 900)
    below = 26 + 62 * len(names) + 12 + 96 + 18 + 92 + 26 + 44 + 46           # name + price row + button + COD + trust
    ph = SAFE_B - below - y - 14; pw = int(ph * 0.86)
    st = Image.open(still_png).convert('RGB'); st = st.resize((pw, int(st.height * pw / st.width)))
    top = max(0, int(st.height * 0.42) - ph // 2); top = min(top, st.height - ph); st = st.crop((0, top, pw, top + ph))
    m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw, ph), 34, fill=255)
    px = (W - pw) // 2; rrect(d, (px - 8, y - 8, px + pw + 8, y + ph + 8), 40, ROSE); im.paste(st, (px, y), m); y += ph + 26
    for l in names: d.text((W // 2, y), l, font=fnm, fill=INK, anchor='ma'); y += 62
    y += 12; price = rupee(o['price'])
    if o['pct']:
        cmp = rupee(o['cmp']); bt = f"{o['pct']}% OFF"; tw = fp.getlength(price) + 24 + fs.getlength(cmp) + 24 + fb.getlength(bt) + 40; x = W / 2 - tw / 2
        d.text((x, y), price, font=fp, fill=INK); x += fp.getlength(price) + 24
        b2.strike_text(d, (x, y + 30), cmp, fs, GREY); x += fs.getlength(cmp) + 24
        rrect(d, (x, y + 16, x + fb.getlength(bt) + 40, y + 72), 28, ROSE); d.text((x + (fb.getlength(bt) + 40) / 2, y + 44), bt, font=fb, fill=WHITE, anchor='mm')
    else: d.text((W // 2, y), price, font=fp, fill=INK, anchor='ma')
    y += 96 + 18
    btn = 'Shop now  ·  diorin.com'; bw = fbn.getlength(btn) + 110
    rrect(d, ((W - bw) / 2, y, (W + bw) / 2, y + 92), 46, ROSE); d.text((W // 2, y + 46), btn, font=fbn, fill=WHITE, anchor='mm'); y += 92 + 26
    d.text((W // 2, y), STRIP, font=font(I_SB, 36), fill=INK, anchor='ma'); y += 44
    d.text((W // 2, y), 'Trusted by 2 Lakh+ customers', font=font(I_MED, 34), fill=GREY, anchor='ma'); y += 46
    assert y <= SAFE_B + 4, f'end card overflows: {y}'
    p = f'{tmp}/end.png'; im.convert('RGB').save(p); return p


def render_single4(sp):
    vid = sp['id']; tmp = f'{b2.TMP}/{vid}-v4'; os.makedirs(tmp, exist_ok=True)
    P = fx.live_prices([sp['handle']]); o = b2.pdp_offer(P, sp['handle'], sp['color'], sp['label'])
    for f in sp['value']['rows']: assert f in ALLOWED_FEATURES or f in sp['value'].get('design_facts', []), f'feature not allowed: {f}'
    src = b2.src_path(sp['src']); parts = []
    for j, sh in enumerate(sp['shots']):
        a, b = sh['seg']; parts.append(b2.cut(src, a, b, f'{tmp}/p{j}.mp4', z=(1.12, 1.4) if sh.get('zoom') else None))
    body = b2.concat(parts, f'{tmp}/body.mp4'); d = b2.dur_of(body); stop = d - 0.4      # cards leave as the end-card fade starts
    T = lambda t: d if t is None else t
    ev = []
    hk = sp['hook']; png, _ = hook_card(hk['text'], hk['y']); png.save(f'{tmp}/hook.png'); ev.append((f'{tmp}/hook.png', 0.0, hk['end'], 0, 0, 0))
    if sp.get('trust'):
        tr = sp['trust']; trust_pill(tr['y']).save(f'{tmp}/trust.png'); ev.append((f'{tmp}/trust.png', tr.get('start', 0.0), T(tr['end']), 0, 0, 0))
    for k, pp in enumerate(sp['pill']):
        price_pill(o, pp['y']).save(f'{tmp}/pill{k}.png'); a, b = pp['t']
        ev.append((f'{tmp}/pill{k}.png', a, b, 40 if k == 0 else 0, 0.12 if k == 0 else 0, 0))
    v = sp['value']; base, rows, _ = value_card(v['header'], v['rows'], v['y']); base.save(f'{tmp}/vbase.png'); a, b = v['t']
    ev.append((f'{tmp}/vbase.png', a, b, 30, 0.12, 0))
    for i, r in enumerate(rows):
        r.save(f'{tmp}/vrow{i}.png'); ev.append((f'{tmp}/vrow{i}.png', a + 0.25 + v.get('step', 0.45) * i, b, 24, 0.1, 0))
    for k, pc in enumerate(sp['price']):
        price_card(o, pc['pos']).save(f'{tmp}/price{k}.png'); a, b = pc['t']
        ev.append((f'{tmp}/price{k}.png', a, min(T(b), stop), 40 if k == 0 else 0, 0, 0))
    ovl = fx.overlay(body, ev, f'{tmp}/ov.mp4')
    still = b2.still(src, sp['still'], f'{tmp}/still.png')
    end = end_card(o, still, tmp)
    final, total, off = b2.finish(ovl, end, None, sp['music'], vid, tmp)
    fx.level(final); fx.sheet_1fps(vid, final)
    return dict(id=vid, file=os.path.basename(final), dur=total, music=sp['music'], music_from=off,
                price=f"{rupee(o['price'])} (was {rupee(o['cmp'])}, {o['pct']}% OFF)", features=v['rows'])


if __name__ == '__main__':
    specs = {x['id']: x for x in json.load(open(f'{TOOLS}/v4_specs.json', encoding='utf-8'))}
    for vid in sys.argv[1:]:
        info = {'single4': render_single4}[specs[vid]['fmt']](specs[vid])
        print('OK', json.dumps(info, ensure_ascii=False))
