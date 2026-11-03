"""READY-25 PREMIUM — builds one HyperFrames project per video (Mehul's diorin-video-editing skill look) and renders it.

  python hf_build.py build R25-14        -> _edits/_hf/R25-14/ (raw.mp4, end.png, index.html) + hyperframes check
  python hf_build.py render R25-14       -> render (one at a time: 8 GB RAM) + music/whoosh mix -> _edits/READY-25-PREMIUM/
  python hf_build.py all R25-14 ...      -> build + render

Look (Mehul's skill R1-R10, adapted): captions straight on the footage in ivory Inter with a soft plum shade behind them
(never over the product), blush money word, proof rows as cream pills, trust pill, CTA with an ivory "Shop now" button;
no logo on the footage, no emoji; every caption inside y 270-1250 (Instagram Reels). End: Diorin end card (current design)
with a white flash + whoosh on the cut. Prices live from diorin.com; features only from that product's page
(Parth 2026-10-13: never stainless steel / hypoallergenic).
"""
import html, json, os, re, shutil, subprocess, sys
from PIL import Image
import v4_render as v4
b2, fx, r25 = v4.b2, v4.fx, v4.r25
ROOT = b2.ROOT
HF = f'{ROOT}/_edits/_hf'
OUT = f'{ROOT}/_edits/READY-25-PREMIUM'
CHECK = f'{OUT}/_check-frames'
MUSIC = f'{ROOT}/_edits/_music'
NPX = ['npx.cmd' if os.name == 'nt' else 'npx', '--yes', 'hyperframes@0.8.151']
END = 3.0
SALE = v4.SALE
ALLOWED = v4.ALLOWED_FEATURES
FONTS = {500: 'Inter-Medium.ttf', 600: 'Inter-SemiBold.ttf', 700: 'Inter-Bold.ttf', 800: 'Inter-ExtraBold.ttf'}


RTMP = f'{ROOT}/_edits/_hf/_render-tmp'      # C: is nearly full: HyperFrames temp + frame cache go to E:
ENV = dict(os.environ, TEMP=os.path.normpath(RTMP), TMP=os.path.normpath(RTMP))


def sh(cmd, cwd=None, check=True):
    os.makedirs(RTMP, exist_ok=True)
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', shell=isinstance(cmd, str), env=ENV)
    if check and r.returncode: raise RuntimeError(f'{cmd}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}')
    return r.stdout + r.stderr

def spec(vid): return json.load(open(f'{HF}/specs/{vid}.json', encoding='utf-8'))
def esc(t): return html.escape(t, quote=False)
def frames_dur(p):
    n = int(sh(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', p]).strip())
    return n, int(n / 30 * 1000) / 1000


def offer(sp):
    p = sp['product']
    if p.get('handle'):
        P = fx.live_prices([p['handle']]); o = b2.pdp_offer(P, p['handle'], p['color'], p['label'])
        return o
    d = b2.get(f"https://diorin.com/collections/{p['collection']}/products.json?limit=250")
    frm = min(float(v['price']) for x in d['products'] for v in x['variants'] if v['available'])
    return dict(kind='col', name=p['label'], frm=frm, url=f"https://diorin.com/collections/{p['collection']}", pct=0, price=frm, cmp=0, color='')


def rupee(x): return b2.rupee(x)


def hi(text):
    """[word] -> blush highlight with an underline that sweeps in."""
    out = esc(text)
    return re.sub(r'\[(.+?)\]', r'<span class="hi">\1<i class="bar"></i></span>', out)


def msg_html(m, o, sp):
    k = m['kind']; mid = f"m-{m['id']}"
    t0, t1 = m['t']
    style = f"top:{m['y']}px;height:{m['h']}px"
    if k == 'hook':
        inner = (f'<div class="lead" id="{mid}-lead">{hi(m["lead"])}</div>' if m.get('lead') else '') + f'<div class="big" id="{mid}-big">{hi(m["big"])}</div>'
        if m.get('sub'): inner += f'<div class="lead" id="{mid}-sub">{hi(m["sub"])}</div>'
    elif k == 'price':
        if o['kind'] == 'pdp':
            name = m.get('name', o['name'])
            line = (f'<s>{rupee(o["cmp"])}</s><b>{o["pct"]}% OFF</b>{("<span>" + esc(m.get("tag", SALE.title())) + "</span>") if m.get("tag", SALE.title()) else ""}' if o['pct'] else f'<span>{esc(SALE.title())}</span>')
            if m.get('mini'):     # one row: big price + (strike / % OFF) stacked beside it
                inner = f'<div class="prow"><div class="price" id="{mid}-price">{rupee(o["price"])}</div><div class="pline col" id="{mid}-line">{line}</div></div>'
            else:
                inner = ('' if m.get('noname') else f'<div class="pname" id="{mid}-name">{esc(name)}</div>') + f'<div class="price" id="{mid}-price">{rupee(o["price"])}</div><div class="pline" id="{mid}-line">{line}</div>'
        else:
            inner = f'<div class="pname" id="{mid}-name">{esc(m.get("name", o["name"]))}</div><div class="pfrom" id="{mid}-from">from</div><div class="price" id="{mid}-price">{rupee(o["frm"])}</div><div class="pline" id="{mid}-line"><span>{esc(m.get("tag", SALE.title() + " is live"))}</span></div>'
    elif k == 'rows':
        for r in m['rows']:
            for part in re.split(r'\s*·\s*', r):
                assert part in ALLOWED or part in sp.get('design_facts', []) or part in ('COD', 'Free delivery', '5-day exchange'), f'not allowed on screen: {part}'
        inner = (f'<div class="lead" id="{mid}-lead">{hi(m["lead"])}</div>' if m.get('lead') else '') + f'<div class="rows{" inline" if m.get("inline") else ""}">' + ''.join(
            f'<div class="row" id="{mid}-r{i}"><span class="ico"></span><span>{esc(r)}</span></div>' for i, r in enumerate(m['rows'])) + '</div>'
    elif k == 'line':
        inner = f'<div class="q" id="{mid}-q">{hi(m["text"])}</div>' + (f'<div class="lead" id="{mid}-sub">{hi(m["sub"])}</div>' if m.get('sub') else '')
    elif k == 'cta':
        lead = m.get('lead') or (f'<span>{rupee(o["price"])}</span> <span class="soft">· {o["pct"]}% OFF</span>' if o['kind'] == 'pdp' and o['pct'] else f'<span>{esc(o["name"])}</span> <span class="soft">from {rupee(o["frm"] if o["kind"] == "col" else o["price"])}</span>')
        inner = f'<div class="ctrust" id="{mid}-trust">{esc(m.get("ctrust", "COD · Free delivery · 5-day exchange"))}</div>' + ('' if m.get('lite') else f'<div class="clead" id="{mid}-lead">{lead}</div>') + f'<div class="cbtn" id="{mid}-btn"><span>Shop now</span><span>→</span></div>'
    else: raise ValueError(k)
    shade = '' if k == 'rows' and not m.get('lead') else f'<div class="shade{" strong" if m.get("bg") == "light" else ""}"></div>'
    return f'      <div id="{mid}" class="clip msg {k}" style="{style}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{m.get('_lane', 2)}">{shade}<div class="txt">{inner}</div></div>\n'


def anim_js(m):
    k, mid = m['kind'], f"m-{m['id']}"
    t0, t1 = m['t']; L = []
    a = lambda sel, t, y=26: L.append(f'tl.fromTo("{sel}", {{opacity:0, y:{y}}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {t:.3f});')
    still = t0 < 0.05 or m.get('cont')                      # frame 0 / continuation after a cut: already on screen, no entrance
    if m.get('cont'):
        return '' if m.get('_last') else f'tl.to("#{mid} > *", {{opacity:0, y:-14, duration:0.22, ease:"power2.in"}}, {t1 - 0.24:.3f});'
    if not still and not (k == 'rows' and not m.get('lead')): L.append(f'tl.fromTo("#{mid} .shade", {{opacity:0}}, {{opacity:1, duration:0.3, ease:"power1.out"}}, {t0:.3f});')
    if k == 'hook':
        if not still:
            a(f'#{mid}-lead', t0); a(f'#{mid}-big', t0 + 0.12, 34)
        L.append(f'tl.fromTo("#{mid} .bar", {{scaleX:0}}, {{scaleX:1, duration:0.4, ease:"power2.inOut", stagger:0.3}}, {t0 + 0.55:.3f});')
        if m.get('sub'): a(f'#{mid}-sub', t0 + 0.7)
    elif k == 'price':
        if not m.get('noname') and not m.get('mini') and not m.get('_col'): a(f'#{mid}-name', t0)
        if m.get('_col'): a(f'#{mid}-name', t0)
        if m.get('_col'): a(f'#{mid}-from', t0 + 0.06)
        L.append(f'tl.fromTo("#{mid}-price", {{opacity:0, scale:0.7}}, {{opacity:1, scale:1, duration:0.45, ease:"back.out(1.7)"}}, {t0 + 0.12:.3f});')
        a(f'#{mid}-line', t0 + 0.32, 18)
        L.append(f'tl.to("#{mid}-price", {{scale:1.06, duration:0.25, ease:"sine.inOut", yoyo:true, repeat:1}}, {t0 + 0.95:.3f});')
    elif k == 'rows':
        if m.get('lead'): a(f'#{mid}-lead', t0)
        for i in range(len(m['rows'])):
            L.append(f'tl.fromTo("#{mid}-r{i}", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out"}}, {t0 + (0.2 if m.get("lead") else 0.05) + i * m.get("step", 0.5):.3f});')
    elif k == 'line':
        a(f'#{mid}-q', t0, 30)
        if m.get('sub'): a(f'#{mid}-sub', t0 + 0.35)
    elif k == 'cta':
        a(f'#{mid}-trust', t0 + 0.05, 20)
        if not m.get('lite'): L.append(f'tl.fromTo("#{mid}-lead span", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.4, ease:"power3.out", stagger:0.08}}, {t0 + 0.2:.3f});')
        L.append(f'tl.fromTo("#{mid}-btn", {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:"back.out(2.2)"}}, {t0 + 0.45:.3f});')
        L.append(f'tl.to("#{mid}-btn", {{scale:1.06, duration:0.24, ease:"sine.inOut", yoyo:true, repeat:1}}, {t0 + 1.15:.3f});')
    if not m.get('_last') and not m.get('hold'):
        L.append(f'tl.to("#{mid} > *", {{opacity:0, y:-14, duration:0.22, ease:"power2.in"}}, {t1 - 0.24:.3f});')
    return '\n        '.join(L)


CSS = """
      *{margin:0;padding:0;box-sizing:border-box}
      html,body{width:1080px;height:1920px;overflow:hidden;background:#2b121e}
      #root{position:relative;width:100%;height:100%;overflow:hidden;font-family:"Inter",sans-serif;color:#FCF8F1}
      #raw{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
      .msg{position:absolute;left:65px;right:65px;overflow:visible;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
      .msg .shade{position:absolute;left:-65px;right:-65px;top:-70px;bottom:-70px;pointer-events:none;
        background:radial-gradient(ellipse 66% 60% at 50% 50%,rgba(43,18,30,.55) 0%,rgba(43,18,30,.34) 48%,rgba(43,18,30,0) 76%)}
      .msg .shade.strong{background:radial-gradient(ellipse 70% 64% at 50% 50%,rgba(43,18,30,.72) 0%,rgba(43,18,30,.48) 50%,rgba(43,18,30,0) 80%)}
      .txt{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;text-shadow:0 4px 26px rgba(43,18,30,.6),0 1px 3px rgba(43,18,30,.7)}
      .lead{font-weight:500;font-size:48px;letter-spacing:-.015em;line-height:1.15;white-space:nowrap}
      .big{font-weight:800;font-size:96px;letter-spacing:-.04em;line-height:1.02;white-space:nowrap}
      .q{font-weight:700;font-size:70px;letter-spacing:-.03em;line-height:1.08;white-space:nowrap}
      .hi{position:relative;display:inline-block;color:#F6C9D8}
      .hi .bar{position:absolute;left:0;right:0;bottom:-2px;height:8px;border-radius:4px;background:#F6C9D8;transform-origin:0 50%}
      .pname{font-weight:600;font-size:50px;letter-spacing:-.02em;white-space:nowrap}
      .pfrom{font-weight:500;font-size:44px;opacity:.9}
      .price{font-weight:800;font-size:160px;letter-spacing:-.05em;line-height:.98;color:#F6C9D8;white-space:nowrap}
      .pline{display:flex;gap:22px;align-items:center;font-weight:600;font-size:46px;white-space:nowrap}
      .pline s{opacity:.8;font-weight:500}
      .prow{display:flex;align-items:center;gap:24px}
      .prow .price{font-size:128px}
      .pline.col{flex-direction:column;align-items:flex-start;gap:8px;font-size:40px}
      .pline b{background:#8E4F68;color:#FCF8F1;padding:6px 20px;border-radius:999px;text-shadow:none;font-weight:700}
      .rows{display:flex;flex-direction:column;align-items:stretch;gap:16px;text-shadow:none}
      .row{display:flex;align-items:center;gap:22px;padding:18px 40px;border-radius:26px;background:rgba(252,248,241,.96);color:#8E4F68;
        box-shadow:0 10px 30px rgba(43,18,30,.3);font-weight:700;font-size:54px;letter-spacing:-.02em;white-space:nowrap}
      .row .ico{flex:none;width:20px;height:20px;border-radius:50%;background:#8E4F68}
      .rows.inline{flex-direction:row;gap:14px}
      .rows.inline .row{font-size:46px;padding:18px 30px;gap:16px}
      .ctrust{font-weight:600;font-size:40px;letter-spacing:-.01em;white-space:nowrap}
      .clead{font-weight:800;font-size:76px;letter-spacing:-.035em;white-space:nowrap}
      .clead span{display:inline-block}
      .clead .soft{font-weight:600;font-size:56px;opacity:.95}
      .cbtn{display:flex;align-items:center;gap:22px;margin-top:10px;padding:22px 58px;border-radius:999px;background:#FCF8F1;color:#8E4F68;
        font-weight:800;font-size:58px;letter-spacing:-.03em;text-shadow:none;box-shadow:0 14px 40px rgba(43,18,30,.45);white-space:nowrap}
      #trust{position:absolute;left:0;right:0;display:flex;justify-content:center}
      #trust-pill{display:flex;align-items:center;gap:18px;padding:16px 34px 16px 24px;border-radius:999px;background:#8E4F68;
        box-shadow:0 10px 34px rgba(43,18,30,.35);color:#FCF8F1;font-weight:500;font-size:38px;white-space:nowrap}
      #trust-pill img{display:block;height:40px;width:auto}
      #trust-pill b{font-weight:700}
      #endcard{position:absolute;inset:0;z-index:30;overflow:hidden}
      #endcard img{position:absolute;inset:0;width:100%;height:100%;display:block}
      #flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:31}
"""


# sub-composition CSS: no html/body/* rules (inside a <template> they get scoped onto the layer and make it opaque)
SUBCSS = '\n'.join(l for l in CSS.splitlines() if not l.strip().startswith(('*{', 'html,body{', '#raw{', '#endcard', '#flash'))).replace(
    '#root{position:relative;width:100%;height:100%;overflow:hidden;', '#root{position:absolute;inset:0;')


def build(vid):
    sp = spec(vid); P = f'{HF}/{vid}'; A = f'{P}/assets'
    os.makedirs(f'{A}/fonts', exist_ok=True)
    o = offer(sp)
    for f in sp.get('features_page', []): assert f in ALLOWED, f
    # 1) clean footage (no audio, no speed change) -> raw.mp4
    src = b2.src_path(sp['src']); parts = []
    for j, (a, b) in enumerate(sp['segs']):
        parts.append(b2.cut(src, a, b, f'{A}/_p{j}.mp4'))
    b2.concat(parts, f'{A}/raw.mp4')
    for p in parts: os.remove(p)
    os.remove(f'{A}/raw.mp4.txt') if os.path.exists(f'{A}/raw.mp4.txt') else None
    n, D = frames_dur(f'{A}/raw.mp4')
    # 2) end card (current Diorin design, inside the safe band) + icon + fonts
    still = b2.still(src, sp['still'], f'{A}/_still.png')
    if o['kind'] == 'col':
        o_end = dict(o); o_end['name'] = sp['product'].get('end_name', f"{o['name']}, starting at"); o_end['price'] = o['frm']; o_end['pct'] = 0
    else: o_end = o
    v4.end_card(o_end, still, A); os.remove(still)
    lg = Image.open(r25.LOGO_CREAM).convert('RGBA'); lg = lg.crop(lg.getbbox()); ic = lg.crop((0, 0, lg.width, 425)); ic = ic.crop(ic.getbbox()); ic.thumbnail((160, 160)); ic.save(f'{A}/icon.png')
    for w, f in FONTS.items(): shutil.copy2(f'{v4.FONT}/{f}', f'{A}/fonts/{f}')
    # 3) html
    msgs = sp['msgs']
    for m in msgs:
        if m['t'][1] is None: m['t'][1] = D
        m['t'][1] = min(m['t'][1], D)
        m['_col'] = o['kind'] == 'col'
        assert 270 <= m['y'] and m['y'] + m['h'] <= 1536, f"{m['id']} outside the safe band (Mehul R7: y 250-1536)"
    msgs[-1]['_last'] = True
    T = D + END
    # end card as a short video clip (slow 2.5% push-in), like the skill's end-card clip
    sh(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{END}', '-i', f'{A}/end.png', '-vf',
        f"scale=1080:1920,fps=30,format=yuv420p,zoompan=z='1+0.00028*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30",
        '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-an', f'{A}/end.mp4'])
    os.makedirs(f'{P}/compositions', exist_ok=True)
    faces = ''.join(f'@font-face{{font-family:"Inter";src:url("../assets/fonts/{f}") format("truetype");font-weight:{w}}}\n        ' for w, f in FONTS.items())
    fit = """document.querySelectorAll(".lead,.big,.q,.pname,.price,.pline,.row,.ctrust,.clead,.cbtn,#trust-pill").forEach((el) => {
            let fs = parseFloat(getComputedStyle(el).fontSize);
            while (el.offsetWidth > 940 && fs > 28) { fs -= 2; el.style.fontSize = fs + "px"; }
          });
          document.querySelectorAll(".rows.inline").forEach((box) => {     // a row of pills must fit x 65-1015 too
            let fs = 46;
            while (box.offsetWidth > 940 && fs > 28) { fs -= 2; box.querySelectorAll(".row").forEach((r) => { r.style.fontSize = fs + "px"; }); }
          });"""
    sub = lambda cid, title, markup, js: f"""<!doctype html>
<html lang="en">
  <head><meta charset="UTF-8" /><title>{title}</title></head>
  <body>
    <template>
      <style>
        {faces}{SUBCSS}
      </style>
      <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{markup}      </div>
      <script>
        document.fonts.ready.then(() => {{
          {fit}
          const tl = gsap.timeline({{ paused: true }});
          {js}
          window.__timelines["{cid}"] = tl;
        }});
      </script>
    </template>
  </body>
</html>
"""
    for i, m in enumerate(msgs): m['_lane'] = i + 1          # one lane per caption (lint: timeline_track_too_dense)
    caps = ''.join('  ' + msg_html(m, o, sp) for m in msgs)
    open(f'{P}/compositions/captions.html', 'w', encoding='utf-8', newline='\n').write(
        sub('captions', 'Captions: each message in the empty band of its shot, never on the jewellery', caps, '\n          '.join(anim_js(m) for m in msgs)))
    tr = sp.get('trust'); hosts = ''
    if tr:
        tmk = f'        <div id="trust" style="top:{tr["y"]}px"><div id="trust-pill"><img src="../assets/icon.png" alt="Diorin"><span>Trusted by <b>2 Lakh+</b> customers</span></div></div>\n'
        tjs = f'tl.to("#trust-pill", {{scale:1.05, duration:0.22, ease:"power2.out", yoyo:true, repeat:1}}, 1.2);\n          tl.to("#trust-pill", {{opacity:0, y:-18, duration:0.2, ease:"power2.in"}}, {tr["end"] - 0.22:.3f});'
        open(f'{P}/compositions/trust.html', 'w', encoding='utf-8', newline='\n').write(sub('trust', 'Trust pill: on screen from frame 0', tmk, tjs))
        hosts += f'      <div id="trust" data-composition-id="trust" data-composition-src="compositions/trust.html" data-track-kind="graphics" data-start="0" data-duration="{tr["end"]:.3f}" data-track-index="1" data-width="1080" data-height="1920"></div>\n'
    # captions first, trust after: the trust pill draws on top of the caption shades
    hosts = f'      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-track-kind="captions" data-start="0" data-duration="{D:.3f}" data-track-index="2" data-width="1080" data-height="1920"></div>\n' + hosts
    doc = f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=1080, height=1920">
    <title>Diorin {vid} {esc(sp['slug'])}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #2b121e; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      #raw, #endcard {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #endcard {{ z-index: 30; }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; z-index: 31; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T:.3f}" data-width="1080" data-height="1920">
      <!-- clean footage, normal speed (music is mixed after render) -->
      <video id="raw" class="clip" src="assets/raw.mp4" muted playsinline data-start="0" data-duration="{D:.3f}" data-track-index="0"></video>
{hosts}      <!-- Diorin end card: white flash + whoosh on the cut -->
      <video id="endcard" class="clip" src="assets/end.mp4" muted playsinline data-start="{D:.3f}" data-duration="{END}" data-track-index="3"></video>
      <div id="flash"></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, ease: "power1.in" }}, {D - 0.12:.3f});
      tl.to("#flash", {{ opacity: 0, duration: 0.25, ease: "power2.out" }}, {D:.3f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(f'{P}/index.html', 'w', encoding='utf-8', newline='\n').write(doc)
    if not os.path.exists(f'{P}/hyperframes.json'):
        json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"assets": "assets"}, "media": {"autoProxy": True}}, open(f'{P}/hyperframes.json', 'w'), indent=2)
    meta = dict(id=vid, D=D, frames=n, T=round(T, 3), price=o.get('price'), cmp=o.get('cmp'), pct=o.get('pct'), name=o['name'], url=o['url'], kind=o['kind'])
    json.dump(meta, open(f'{P}/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    res = sh(NPX + ['check', '.'], cwd=P, check=False)
    open(f'{P}/check.txt', 'w', encoding='utf-8').write(res)
    tail = re.sub(r'\x1b\[[0-9;]*m', '', res)
    print(vid, 'built', f'D={D}', 'check:', ' | '.join(l.strip() for l in tail.splitlines() if re.search(r'pass|fail|error|warn|✗|⚠', l, re.I))[:900])
    return meta


def render(vid):
    sp = spec(vid); P = f'{HF}/{vid}'; meta = json.load(open(f'{P}/meta.json', encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True); os.makedirs(CHECK, exist_ok=True)
    vid_out = f'{P}/render.mp4'
    log = sh(NPX + ['render', '.', '-o', vid_out, '--quality', 'delivery', '--workers', '2', '--quiet', '--frames-cache-dir', f'{RTMP}/frames'], cwd=P, check=False)
    open(f'{P}/render.log', 'w', encoding='utf-8').write(log)
    assert os.path.exists(vid_out), log[-2000:]
    total = b2.dur_of(vid_out); D = meta['D']
    trk = f"{MUSIC}/{sp['music']}"; off = r25.music_offset(trk, total)
    wh = f'{P}/assets/_whoosh.wav'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anoisesrc=d=0.8:c=pink:a=0.5', '-af', 'afade=t=in:d=0.35,afade=t=out:st=0.4:d=0.4,highpass=f=700,lowpass=f=9000', '-ac', '2', '-ar', '48000', wh])
    name = f"{vid[4:]}-{sp['slug']}"
    final = f'{OUT}/{name}.mp4'
    ins = ['-i', vid_out, '-i', trk, '-i', wh]
    if sp.get('voice'):                                        # creator's own voice kept (skill R3), music low under it
        vu = sp['voice'].get('until', D)
        src = b2.src_path(sp['src']); vparts = []
        for j, (a0, b0) in enumerate(sp['segs']):
            vp = f'{P}/assets/_v{j}.wav'; sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a0:.3f}', '-to', f'{b0:.3f}', '-i', src, '-vn', '-ac', '2', '-ar', '48000', vp]); vparts.append(vp)
        vin = sum([['-i', v] for v in vparts], [])
        sh(['ffmpeg', '-v', 'error', '-y', *vin, '-filter_complex', ''.join(f'[{k}:a]' for k in range(len(vparts))) + f'concat=n={len(vparts)}:v=0:a=1,afade=t=out:st={vu - 0.35:.2f}:d=0.35,atrim=0:{vu:.3f}', f'{P}/assets/_voice.wav'])
        ins += ['-i', f'{P}/assets/_voice.wav']
        mvol = f"volume='if(lt(t,{vu:.2f}),0.16,0.85)':eval=frame"
        fc = (f"[1:a]atrim=start={off}:duration={total:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.4:.2f}:d=1.4,{mvol}[mu];"
              f"[2:a]adelay={int((D - 0.35) * 1000)}|{int((D - 0.35) * 1000)},volume=0.55,apad=whole_dur={total:.3f}[wh];"
              f"[3:a]loudnorm=I=-16:TP=-2,apad=whole_dur={total:.3f}[vo];"
              f"[vo][mu][wh]amix=inputs=3:duration=longest:normalize=0,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        fc = (f"[1:a]atrim=start={off}:duration={total:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.4:.2f}:d=1.4,volume=0.9[mu];"
              f"[2:a]adelay={int((D - 0.35) * 1000)}|{int((D - 0.35) * 1000)},volume=0.55,apad=whole_dur={total:.3f}[wh];"
              f"[mu][wh]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    sh(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-t', f'{total:.3f}', '-movflags', '+faststart', final])
    sh(['ffmpeg', '-v', 'error', '-y', '-i', final, '-vf', "fps=4,scale=180:320,drawbox=x=0:y=45:w=180:h=1:color=red:t=1,drawbox=x=0:y=208:w=180:h=1:color=red:t=1,"
        "drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='%{pts\\:hms}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=12x6", '-frames:v', '1', f'{CHECK}/{name}-4fps.jpg'])
    lufs = re.findall(r'I:\s+(-?[\d.]+) LUFS', sh(['ffmpeg', '-nostats', '-i', final, '-af', 'ebur128', '-f', 'null', '-'], check=False))
    info = dict(meta, file=os.path.basename(final), total=round(total, 2), music=sp['music'], music_from=off, lufs=lufs[-1] if lufs else None)
    json.dump(info, open(f'{P}/done.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(vid, 'rendered', final, round(total, 1), 's', info['lufs'], 'LUFS')
    return info


if __name__ == '__main__':
    cmd, ids = sys.argv[1], sys.argv[2:]
    for v in ids:
        try:
            if cmd in ('build', 'all'): build(v)
            if cmd in ('render', 'all'): render(v)
        except Exception as e:
            print('FAIL', v, str(e)[-1500:])
