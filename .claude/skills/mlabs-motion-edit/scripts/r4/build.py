"""R4: writes one HyperFrames project per reel (out/<r>/hf) from out/<r>/timing.json. Picture only; audio is mixed by mix.py."""
import json, os, shutil, sys, math

SP = os.path.dirname(os.path.abspath(__file__))
SHARED = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\8 Shared\_mlabs_shared\assets"
SITE = r"E:\Business\1 Mehul_labs\Labs"
HOOK_END = {1: 3.45, 2: 3.60, 3: 3.45, 4: 3.78}
END_HOLD = {1: 1.5, 2: 1.5, 3: 1.5, 4: 2.2}
Y, INK = "#FACC15", "#131313"

# ------------------------------------------------------------------ small html helpers
def box(x, y, w, h=None, cls="", inner="", style="", t=None, anim="rise", d=None, extra=""):
    st = f"left:{x}px;top:{y}px;width:{w}px;" + (f"height:{h}px;" if h else "") + style
    a = f' data-in="{t:.2f}" data-anim="{anim}"' if t is not None else ""
    if d: a += f' data-dur="{d}"'
    return f'<div class="abs {cls}" style="{st}"{a}{extra}>{inner}</div>'

def txt(y, text, size, t=None, weight=800, color=INK, anim="rise", x=60, w=960, cls="", style=""):
    return box(x, y, w, None, "txt " + cls, text, f"font-size:{size}px;font-weight:{weight};color:{color};" + style, t, anim)

def img(src, x, y, w, t=None, anim="pop", float_=True, style=""):
    fl = " data-float" if float_ else ""
    return box(x, y, w, None, "pic", f'<img src="{src}" style="width:100%{";" + style if style else ""}"{fl}>', "", t, anim)

def pill(x, y, text, t, size=40, bg=INK, fg="#fff", anim="pop", w=None, center=True):
    inner = f'<span class="pill" style="font-size:{size}px;background:{bg};color:{fg}">{text}</span>'
    return box(x, y, w or 400, None, "ctr" if center else "", inner, "", t, anim)

def card(x, y, w, h, t, inner="", anim="rise", style="", cls=""):
    return box(x, y, w, h, "card " + cls, inner, style, t, anim)

ICON = {
    "search": '<circle cx="42" cy="42" r="26"/><path d="M62 62 L86 86"/>',
    "doc": '<path d="M26 10 H62 L80 28 V90 H26 Z"/><path d="M38 44 H68 M38 58 H68 M38 72 H56"/>',
    "bulb": '<path d="M50 10 C30 10 22 26 22 38 C22 52 36 56 36 70 H64 C64 56 78 52 78 38 C78 26 70 10 50 10 Z"/><path d="M38 80 H62 M42 90 H58"/>',
    "cal": '<rect x="14" y="18" width="72" height="68" rx="10"/><path d="M14 38 H86 M32 8 V26 M68 8 V26"/><path d="M30 54 H38 M46 54 H54 M62 54 H70 M30 70 H38 M46 70 H54"/>',
    "mega": '<path d="M14 40 H30 L70 16 V80 L30 60 H14 Z"/><path d="M30 60 L38 88 H50 L44 64 M80 36 C88 42 88 56 80 62"/>',
    "chart": '<path d="M12 88 H90"/><path d="M22 88 V58 M44 88 V42 M66 88 V50 M84 88 V22"/>',
    "box": '<path d="M50 8 L88 28 V72 L50 92 L12 72 V28 Z"/><path d="M12 28 L50 48 L88 28 M50 48 V92"/>',
    "globe": '<circle cx="50" cy="50" r="40"/><path d="M10 50 H90 M50 10 C30 30 30 70 50 90 M50 10 C70 30 70 70 50 90"/>',
    "chat": '<path d="M12 18 H88 V68 H46 L26 86 V68 H12 Z"/><path d="M30 38 H70 M30 52 H56"/>',
    "tag": '<path d="M10 50 L50 10 H90 V50 L50 90 Z"/><circle cx="70" cy="30" r="8"/>',
    "shield": '<path d="M50 8 L86 22 V48 C86 70 70 84 50 92 C30 84 14 70 14 48 V22 Z"/><path d="M32 50 L45 63 L69 38"/>',
    "user": '<circle cx="50" cy="34" r="18"/><path d="M16 90 C16 66 32 58 50 58 C68 58 84 66 84 90"/>',
    "users": '<circle cx="36" cy="36" r="15"/><path d="M8 86 C8 66 20 58 36 58 C52 58 64 66 64 86"/><circle cx="70" cy="34" r="12"/><path d="M68 54 C84 54 94 64 94 80"/>',
    "cart": '<path d="M8 14 H22 L34 64 H76 L88 28 H28"/><circle cx="40" cy="82" r="7"/><circle cx="70" cy="82" r="7"/>',
    "gear": '<circle cx="50" cy="50" r="15"/><path d="M50 8 V22 M50 78 V92 M8 50 H22 M78 50 H92 M20 20 L30 30 M70 70 L80 80 M80 20 L70 30 M30 70 L20 80"/>',
    "pen": '<path d="M16 84 L22 62 L66 18 L82 34 L38 78 Z"/><path d="M58 26 L74 42"/>',
    "rocket": '<path d="M50 8 C68 22 70 48 62 68 H38 C30 48 32 22 50 8 Z"/><circle cx="50" cy="36" r="8"/><path d="M38 58 L22 74 V84 L40 72 M62 58 L78 74 V84 L60 72 M46 78 L50 94 L54 78"/>',
    "refresh": '<path d="M82 42 C76 24 62 14 48 16 C30 18 18 32 16 46"/><path d="M84 20 V44 H62"/><path d="M18 58 C24 76 38 86 52 84 C70 82 82 68 84 54"/><path d="M16 80 V56 H38"/>',
    "lock": '<rect x="20" y="44" width="60" height="46" rx="10"/><path d="M32 44 V30 C32 6 68 6 68 30 V44"/>',
}
def icon(name, size=80, color=INK, sw=7):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')

def tile(x, y, s, t, inner, bg="#fff", anim="pop"):
    return box(x, y, s, s, "tile", inner, f"background:{bg};", t, anim)

def lines(paths, t, color=INK, width=5, dur=0.45, dash=False):
    p = "".join(f'<path d="{d}" class="draw" data-in="{t + i * 0.08:.2f}" data-dur="{dur}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>' for i, d in enumerate(paths))
    return f'<svg class="abs" style="left:0;top:0" width="1080" height="1920">{p}</svg>'

def flow_dots(x0, y0, x1, y1, t0, t1, n=5, color=Y):
    out = []
    for i in range(n):
        s = t0 + i * 0.22
        while s + 0.6 < t1:
            out.append(f'<div class="dot" style="left:{x0 - 11}px;top:{y0 - 11}px;background:{color}" data-fly="{s:.2f}" data-dx="{x1 - x0}" data-dy="{y1 - y0}"></div>')
            s += n * 0.22
    return "".join(out)

def hi(y, text, t, size=64, x=80, w=920):
    """selected-text line, like the reference"""
    inner = f'<span class="sel">{text}<i class="h1"></i><i class="h2"></i></span>'
    return box(x, y, w, None, "ctr txt", inner, f"font-size:{size}px;font-weight:700;", t, "sel")

# ------------------------------------------------------------------ captions
def captions(words, skip_until=0.0, maxw=3, maxc=20, cls="cap", y=1388, only=None, single=False):
    groups, cur = [], []
    for w in words:
        if only and w["beat"] not in only: continue
        if cur and (w["beat"] != cur[-1]["beat"] or w["s"] - cur[-1]["e"] > 0.6): groups.append(cur); cur = []
        cur.append(w)
        t = w["t"]
        L = sum(len(x["t"]) + 1 for x in cur)
        if single or len(cur) >= maxw or L >= maxc or t[-1] in ".,?!":
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        a = g[0]["s"] - 0.03
        b = groups[i + 1][0]["s"] - 0.03 if i + 1 < len(groups) else g[-1]["e"] + 0.3
        b = min(b, g[-1]["e"] + 0.45)
        text = " ".join(x["t"] for x in g).rstrip(",.")
        out.append(f'<div class="{cls}" style="top:{y}px" data-a="{max(a,0):.2f}" data-b="{b:.2f}"><span>{text}</span></div>')
    return "".join(out)

# ------------------------------------------------------------------ page
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fbfaf6}
@font-face{font-family:Mont;font-weight:500;src:url(public/fonts/Montserrat-Medium.ttf)}
@font-face{font-family:Mont;font-weight:600;src:url(public/fonts/Montserrat-SemiBold.ttf)}
@font-face{font-family:Mont;font-weight:700;src:url(public/fonts/Montserrat-Bold.ttf)}
@font-face{font-family:Mont;font-weight:800;src:url(public/fonts/Montserrat-ExtraBold.ttf)}
@font-face{font-family:Manrope;font-weight:800;src:url(public/fonts/manrope.woff2)}
@font-face{font-family:Serif;font-weight:700;src:local('Georgia Bold'),local('Georgia-Bold')}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;color:#131313}
.layer{position:absolute;inset:0;overflow:hidden}
.abs{position:absolute}
.scene{position:absolute;inset:0;visibility:hidden;background:#fbfaf6;overflow:hidden}
.scene.clear{background:transparent}
.dots{position:absolute;inset:-40px;background-image:radial-gradient(rgba(19,19,19,.11) 2.4px,transparent 3px);background-size:46px 46px;
 -webkit-mask-image:radial-gradient(ellipse 70% 55% at 50% 50%,#000 30%,transparent 100%)}
.hex{position:absolute;clip-path:polygon(25% 3%,75% 3%,100% 50%,75% 97%,25% 97%,0 50%)}
.txt{text-align:center;letter-spacing:-.035em;line-height:1.06}
.txt b{color:#131313;background:linear-gradient(transparent 62%,#FACC15 62%,#FACC15 92%,transparent 92%)}
.card{background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(30,30,50,.13),0 2px 8px rgba(30,30,50,.08)}
.tile{border-radius:36px;box-shadow:0 18px 44px rgba(30,30,50,.14);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font-weight:700;font-size:31px;text-align:center}
.tile img{width:62%}
.ctr{display:flex;justify-content:center;text-align:center}
.pill{display:inline-block;padding:.34em .85em;border-radius:999px;font-weight:700;letter-spacing:-.02em;white-space:nowrap;box-shadow:0 12px 30px rgba(20,20,30,.2)}
.row{display:flex;align-items:center;gap:24px;padding:0 34px;height:100%;font-weight:700;font-size:40px;letter-spacing:-.025em}
.ib{width:78px;height:78px;border-radius:22px;background:#FACC15;display:flex;align-items:center;justify-content:center;flex:none}
.tagx{margin-left:auto;font-size:28px;padding:8px 20px;border-radius:999px;background:#f1efe8;color:#5d5a52}
.bar{height:20px;border-radius:10px;background:#e8e6df}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;opacity:0;box-shadow:0 0 14px rgba(250,204,21,.9)}
.sel{position:relative;display:inline-block;padding:4px 14px}
.sel::before{content:'';position:absolute;inset:0;background:rgba(250,204,21,.5);transform-origin:left;transform:scaleX(var(--s,0));z-index:-1}
.sel i{position:absolute;width:6px;background:#e0ab00;top:-4px;bottom:-4px}
.sel i::after{content:'';position:absolute;left:-7px;width:20px;height:20px;border-radius:50%;background:#e0ab00}
.sel .h1{left:-3px}.sel .h1::after{top:-12px}.sel .h2{right:-3px}.sel .h2::after{bottom:-12px}
.cap,.word,.serif,.seam{position:absolute;left:40px;width:1000px;text-align:center;opacity:0}
.cap span{display:inline-block;background:rgba(19,19,19,.92);color:#fff;font-weight:700;font-size:46px;letter-spacing:-.02em;padding:14px 30px 16px;border-radius:20px}
.word span{color:#fff;font-weight:700;font-size:72px;letter-spacing:-.03em;text-shadow:0 3px 18px rgba(0,0,0,.65),0 0 4px rgba(0,0,0,.4)}
.serif span{font-family:Serif,Georgia,serif;color:#fff;font-weight:700;font-size:58px;text-shadow:0 3px 16px rgba(0,0,0,.75),0 0 4px rgba(0,0,0,.5)}
.seam span{display:inline-block;background:#1c1c1c;color:#fff;font-weight:800;font-size:40px;text-transform:uppercase;padding:14px 28px;border-radius:14px}
.wm{position:absolute;left:0;width:1080px;top:262px;display:flex;justify-content:center}
.wm span{font-family:Manrope;font-weight:800;font-size:40px;background:#131313;color:#fff;border-radius:999px;padding:10px 30px 13px}
.wm i{font-style:normal;color:#FACC15}
.shadowtxt{text-shadow:0 4px 24px rgba(0,0,0,.55),0 0 3px rgba(0,0,0,.35)}
video{position:absolute;object-fit:cover}
"""

JS = """
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({paused:true});
const DUR = %f;
document.querySelectorAll('.scene').forEach((sc)=>{
  const a=+sc.dataset.a, b=+sc.dataset.b;
  if(a>0.001){ gsap.set(sc,{display:'none'}); }
  tl.set(sc,{display:'block',visibility:'visible'},a); if(b<DUR) tl.set(sc,{display:'none'},b);
  if(a>0.05){ tl.fromTo(sc,{opacity:0,scale:1.07,filter:'blur(16px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:.26,ease:'power2.out',immediateRender:false},a); }
  const dz=sc.querySelector('.cam'); if(dz) tl.fromTo(dz,{scale:1},{scale:1.055,duration:b-a,ease:'none',immediateRender:false},a);
});
const AN={
 rise:[{y:60,opacity:0,filter:'blur(10px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.42,ease:'power3.out'}],
 pop:[{scale:.4,opacity:0},{scale:1,opacity:1,duration:.42,ease:'back.out(1.9)'}],
 big:[{scale:1.7,opacity:0,filter:'blur(18px)'},{scale:1,opacity:1,filter:'blur(0px)',duration:.3,ease:'expo.out'}],
 left:[{x:-520,opacity:0},{x:0,opacity:1,duration:.45,ease:'power3.out'}],
 right:[{x:520,opacity:0},{x:0,opacity:1,duration:.45,ease:'power3.out'}],
 drop:[{y:-500,opacity:0},{y:0,opacity:1,duration:.5,ease:'bounce.out'}],
 fade:[{opacity:0},{opacity:1,duration:.35}],
 sel:[{opacity:0,y:30},{opacity:1,y:0,duration:.3}]
};
document.querySelectorAll('[data-in]:not(.draw)').forEach((el)=>{
  const t=+el.dataset.in, k=el.dataset.anim||'rise', d=AN[k]||AN.rise, to=Object.assign({},d[1]); if(el.dataset.dur) to.duration=+el.dataset.dur;
  if(t<=0.001){ gsap.set(el,d[1]&&{opacity:1}); tl.fromTo(el,{scale:1.08},{scale:1,duration:.5,ease:'power3.out'},0); return; }
  gsap.set(el,{opacity:0}); tl.fromTo(el,d[0],Object.assign(to,{immediateRender:false}),t);
  if(k==='sel'){ const s=el.querySelector('.sel'); tl.fromTo(s,{'--s':0},{'--s':1,duration:.55,ease:'power2.inOut',immediateRender:false},t+.12); }
});
document.querySelectorAll('.draw').forEach((p)=>{
  const L=p.getTotalLength(), t=+p.dataset.in; gsap.set(p,{strokeDasharray:L,strokeDashoffset:L,opacity:0});
  tl.set(p,{opacity:1},t); tl.to(p,{strokeDashoffset:0,duration:+p.dataset.dur,ease:'power2.inOut'},t);
});
document.querySelectorAll('[data-float]').forEach((el,i)=>{
  const sc=el.closest('.scene'); const a=sc?+sc.dataset.a:0, b=sc?+sc.dataset.b:DUR; const n=Math.max(1,Math.ceil((b-a)/1.1));
  tl.fromTo(el,{y:-9,rotation:-1.6},{y:9,rotation:1.6,duration:1.1,ease:'sine.inOut',yoyo:true,repeat:n,immediateRender:false},a+(i%%4)*0.07);
});
document.querySelectorAll('[data-spin]').forEach((el)=>{
  const sc=el.closest('.scene'); const a=sc?+sc.dataset.a:0, b=sc?+sc.dataset.b:DUR;
  tl.fromTo(el,{rotation:0},{rotation:+el.dataset.spin*(b-a),duration:b-a,ease:'none',immediateRender:false},a);
});
document.querySelectorAll('[data-fly]').forEach((el)=>{
  const t=+el.dataset.fly; tl.set(el,{opacity:1},t);
  tl.fromTo(el,{x:0,y:0},{x:+el.dataset.dx,y:+el.dataset.dy,duration:.6,ease:'power1.in',immediateRender:false},t); tl.set(el,{opacity:0},t+.6);
});
document.querySelectorAll('.cap,.word,.serif,.seam').forEach((c)=>{
  const a=+c.dataset.a, b=+c.dataset.b;
  if(a<=0.001){ gsap.set(c,{opacity:1}); } else { tl.fromTo(c,{opacity:0,scale:.86},{opacity:1,scale:1,duration:Math.min(.12,(b-a)*.6),immediateRender:false},a); }
  tl.set(c,{opacity:0},b);
});
tl.set({},{},DUR);
window.__timelines['%s'] = tl;
"""

def deco(seed=0, tone="light"):
    a = (seed * 137) % 90
    return (f'<div class="dots"></div>'
            f'<div class="hex" style="left:{-120 + a}px;top:120px;width:300px;height:270px;background:{Y};opacity:.55" data-spin="7"></div>'
            f'<div class="hex" style="left:{900 - a}px;top:1560px;width:340px;height:300px;background:{INK};opacity:.07" data-spin="-6"></div>'
            f'<div class="hex" style="left:920px;top:{330 + a}px;width:110px;height:98px;background:{Y};opacity:.45" data-spin="14"></div>'
            f'<div class="hex" style="left:60px;top:{1520 - a}px;width:130px;height:116px;background:{Y};opacity:.4" data-spin="-12"></div>')

def scene(a, b, inner, seed=0, cls="", bg=True, cam=True):
    d = deco(seed) if bg else ""
    body = f'<div class="abs cam" style="inset:0">{inner}</div>' if cam else inner
    return f'<div class="scene {cls}" data-a="{a:.2f}" data-b="{b:.2f}">{d}{body}</div>'

def endcard(t, dur, extra=""):
    inner = (box(0, 0, 1080, 1920, "", "", "background:radial-gradient(circle 820px at 540px 900px,#fff3bd 0%,#fbf4dc 45%,#fbfaf6 100%);")
             + img("public/bees/throne.png", 270, 330, 540, t + 0.05)
             + box(90, 900, 900, None, "ctr", '<img src="public/logo/logo.png" style="width:760px">', "", t + 0.18, "rise")
             + txt(1085, "Book your free<br>30-minute call", 78, t + 0.34)
             + pill(190, 1300, "mlabsgrowth.com  →", t + 0.55, 46, INK, Y, w=700) + extra)
    return scene(t, dur, inner, 3)

def page(r, dur, video, scenes, caps, top=""):
    cid = f"r4-reel-{r}"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="public/vendor/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur:.2f}" data-fps="30" data-width="1080" data-height="1920">
{video}
<div id="stage" class="layer clip" data-start="0" data-duration="{dur:.2f}" data-track-index="2" data-layout-allow-overflow data-layout-allow-occlusion>{scenes}</div>
<div id="caps" class="layer clip" data-start="0" data-duration="{dur:.2f}" data-track-index="3" data-layout-allow-overflow data-layout-allow-occlusion>{caps}{top}</div>
</div>
<script>{JS % (dur, cid)}</script>
</body></html>"""

def vid(vid_id, src, start, dur, style, track=1, media_start=0):
    return (f'<video id="{vid_id}" class="clip" src="{src}" data-start="{start:.2f}" data-duration="{dur:.2f}" data-media-start="{media_start}" '
            f'data-track-index="{track}" style="{style}" muted playsinline preload="auto"></video>')

FULL = "left:0;top:0;width:1080px;height:1920px"

# ------------------------------------------------------------------ reel 1 : white motion cards (reference 1)
def reel1(B, W, dur, end):
    s = lambda k: B[k][0]
    W_ = lambda word, beat: next((w["s"] for w in W if w["beat"] == beat and word.lower() in w["t"].lower()), B[beat][0])
    hk = HOOK_END[1]
    S = []
    # hook overlay on the video
    S.append(scene(0, hk, txt(262, "In 2027,", 68, 0, 800, "#fff", cls="shadowtxt")
                   + txt(338, "D2C brand owner?", 80, 0, 800, Y, cls="shadowtxt"), bg=False, cls="clear", cam=False))
    t = hk; e = s("teams")
    S.append(scene(t, e, txt(420, "you only need", 58, t + 0.05, 600)
                   + txt(505, "ONE", 300, W_("one", "one"), anim="big")
                   + img("public/bees/queen.png", 315, 830, 450, t + 0.12)
                   + pill(140, 1270, "AI Business Brain", W_("Business", "one"), 58, INK, Y, w=800), 1))
    t = s("teams"); e = s("store")
    xs = [65, 310, 560, 810]
    tiles = [("Social Media", '<img src="public/bees/social.png">', "Social", "teams"), ("Meta Ads", '<img src="public/logo/meta.svg" style="width:52%">', "Meta", "teams"),
             ("SEO", '<img src="public/bees/seo.png">', "SEO", "teams"), ("Creative", '<img src="public/bees/marketing.png">', "Creative", "teams")]
    inner = txt(300, "One brain.<br>Every team.", 82, t + 0.02) + img("public/bees/queen.png", 370, 480, 340, t + 0.05)
    inner += lines([f"M540 830 C540 950 {x+102} 930 {x+102} 1040" for x in xs], t + 0.15, "#c9c5b8", 6)
    for x, (name, art, key, beat) in zip(xs, tiles):
        inner += tile(x, 1040, 205, W_(key, beat), art) + box(x - 20, 1262, 245, None, "txt", name, "font-size:32px;font-weight:700;", W_(key, beat) + 0.05)
    S.append(scene(t, e, inner, 2))
    t = s("store"); e = s("update")
    rows = [("tag", "Brand offers", W_("offers", "store")), ("shield", "Guidelines", W_("guidelines", "store")),
            ("users", "Customer insights", W_("customer", "store")), ("doc", "Business information", W_("business", "store"))]
    inner = txt(290, "Sab kuch ek<br><b>Brain</b> mein", 80, t + 0.02) + img("public/bees/queen.png", 400, 470, 280, t + 0.1)
    for i, (ic, label, tt) in enumerate(rows):
        inner += card(110, 800 + i * 128, 860, 108, tt, f'<div class="row"><div class="ib">{icon(ic, 52)}</div>{label}<span class="tagx">stored ✓</span></div>', "left" if i % 2 == 0 else "right")
    S.append(scene(t, e, inner, 3))
    t = s("update"); e = s("seo")
    inner = box(250, 520, 580, 580, "", f'<div data-spin="120" style="width:100%;height:100%">{icon("refresh", 580, Y, 4)}</div>', "", t + 0.05, "pop")
    inner += img("public/bees/queen.png", 385, 655, 310, t + 0.1) + txt(1145, "Time to time<br><b>update</b> bhee", 84, t + 0.15)
    S.append(scene(t, e, inner, 4))
    def agent(k, nxt, n, name, bee, body, seed):
        t = s(k); e = s(nxt)
        inner = card(110, 300, 860, 300, t + 0.02, f'<div style="display:flex;align-items:center;height:100%;padding:0 40px;gap:30px"><img data-float src="public/bees/{bee}.png" style="width:240px"><div style="font-weight:800;font-size:62px;letter-spacing:-.035em;line-height:1.08">{n}. {name}<br>Agent</div></div>', "big", f"background:linear-gradient(150deg,#fff8d8,#ffe680);")
        return scene(t, e, inner + body(t), seed)
    def blog(t):
        h = card(160, 660, 760, 660, t + 0.15, "")
        h += box(215, 715, 650, None, "", '<div style="font-weight:800;font-size:46px">Blog draft</div>', "", t + 0.2)
        for i, wdt in enumerate([650, 590, 620, 380, 640, 560, 600, 300]):
            h += box(215, 800 + i * 58 + (20 if i > 3 else 0), wdt, 22, "bar", "", "", t + 0.3 + i * 0.09, "left")
        return h
    def ideas(t):
        h = ""
        for i, (ic, label) in enumerate([("bulb", "Hook ideas"), ("pen", "Content ideas"), ("search", "Research"), ("mega", "Angles")]):
            h += tile(130 + (i % 2) * 430, 670 + (i // 2) * 320, 390, t + 0.15 + i * 0.18, icon(ic, 120) + f'<div style="font-size:40px">{label}</div>').replace("height:390px;", "height:290px;")
        return h
    def calendar(t):
        h = card(110, 660, 860, 660, t + 0.12, "") + box(160, 700, 600, None, "", '<div style="font-weight:800;font-size:46px">Post plan</div>', "", t + 0.18)
        for i in range(15):
            x, y = 160 + (i % 5) * 156, 800 + (i // 5) * 160
            on = i in (0, 2, 4, 6, 8, 11, 13)
            h += box(x, y, 136, 140, "", f'<div style="width:100%;height:100%;border-radius:22px;background:{Y if on else "#f1efe8"};display:flex;align-items:center;justify-content:center">{icon("doc", 62) if on else ""}</div>', "", t + 0.22 + i * 0.045, "pop")
        return h
    def drafts(t):
        h = ""
        for i, (ic, label) in enumerate([("chart", "Campaign draft"), ("users", "Audience draft"), ("mega", "Ad draft"), ("pen", "Ad copy draft")]):
            h += card(110, 670 + i * 165, 860, 140, t + 0.15 + i * 0.2, f'<div class="row"><div class="ib">{icon(ic, 52)}</div>{label}<span class="tagx">Draft</span></div>', "right")
        return h
    S.append(agent("seo", "creative", 1, "SEO", "seo", blog, 5))
    S.append(agent("creative", "social", 2, "Creative", "marketing", ideas, 6))
    S.append(agent("social", "ads", 3, "Social Media", "social", calendar, 7))
    S.append(agent("ads", "same", 4, "Ads", "shopify", drafts, 8))
    t = s("same"); e = s("any")
    pos = [(75, 390, "seo"), (745, 390, "marketing"), (75, 940, "social"), (745, 940, "shopify")]
    inner = lines([f"M{x+130} {y+130} L540 800" for x, y, _ in pos], t + 0.1, "#d8d3c2", 6)
    for x, y, b in pos:
        inner += flow_dots(x + 130, y + 130, 540, 800, t + 0.35, e, 3)
    for i, (x, y, b) in enumerate(pos):
        inner += tile(x, y, 260, t + 0.08 + i * 0.08, f'<img src="public/bees/{b}.png" style="width:88%">')
    inner += img("public/bees/queen.png", 355, 605, 370, t + 0.15)
    inner += txt(260, "Sabhi agents,", 78, t + 0.05) + txt(1262, "<b>ek hi</b> Business Brain", 66, W_("ek", "same"))
    S.append(scene(t, e, inner, 9))
    t = s("any"); e = s("know")
    inner = txt(300, "Ab farak nahi<br>padta", 96, t + 0.02)
    inner += tile(130, 640, 350, W_("Claude", "any"), '<img src="public/logo/claude.svg" style="width:48%"><div style="font-size:46px">Claude</div>')
    inner += tile(600, 640, 350, W_("ChatGPT", "any"), '<img src="public/logo/openai.svg" style="width:48%"><div style="font-size:46px">ChatGPT</div>')
    inner += lines(["M305 990 C305 1080 480 1060 500 1130", "M775 990 C775 1080 600 1060 580 1130"], W_("ChatGPT", "any") + 0.15, "#c9c5b8", 7)
    inner += img("public/bees/queen.png", 390, 1085, 300, W_("ChatGPT", "any") + 0.2)
    S.append(scene(t, e, inner, 10))
    t = s("know"); e = end
    S.append(scene(t, e, hi(640, "Sabhi AI ko", t + 0.02, 92) + hi(800, "already sab kuch", t + 0.35, 92) + hi(960, "pata hoga.", t + 0.7, 92), 11))
    S.append(endcard(end, dur))
    caps = captions(W, single=True, cls="word", y=1270, only={"hook"}) + captions([w for w in W if w["beat"] not in ("hook", "know", "cta")])
    video = vid("hook", "public/video/hook.mp4", 0, hk, FULL)
    return video, S, caps

# ------------------------------------------------------------------ reel 2 : big keyword type + numbered tags (reference 2)
def reel2(B, W, dur, end):
    s = lambda k: B[k][0]
    W_ = lambda word, beat: next((w["s"] for w in W if w["beat"] == beat and word.lower() in w["t"].lower()), B[beat][0])
    hk = HOOK_END[2]
    S = []
    over = (txt(250, "Do you know how much", 58, 0, 700, "#fff", cls="shadowtxt")
            + txt(318, "MONEY", 178, 0, 800, Y, cls="shadowtxt")
            + txt(1215, "your D2C brand is", 60, W_("your", "hook"), 700, "#fff", cls="shadowtxt")
            + txt(1290, "LOSING?", 170, W_("losing", "hook"), 800, "#ff4d3d", anim="big", cls="shadowtxt"))
    S.append(scene(0, hk, over, bg=False, cls="clear", cam=False))
    t = hk; e = s("see")
    inner = txt(280, "because your…", 60, t + 0.02, 600)
    for i, (n, ic, label, tt) in enumerate([(1, "globe", "Website", t + 0.05), (2, "mega", "Marketing", W_("marketing", "mkt")), (3, "box", "Order operations", W_("order", "ops"))]):
        inner += card(120, 420 + i * 210, 840, 170, tt, f'<div class="row"><span class="pill" style="background:{Y};font-size:40px">#{n}</span>{icon(ic, 84)}<span style="font-size:46px">{label}</span></div>', "left" if i % 2 == 0 else "right")
    at = W_("aren't", "auto")
    inner += txt(1070, "aren't working with", 60, at, 700) + txt(1150, "AI AUTOMATIONS", 92, W_("AI", "auto"), 800, anim="big")
    for i in range(3):
        inner += box(880, 390 + i * 210, 90, 90, "", f'<div style="width:90px;height:90px;border-radius:50%;background:#ff4d3d;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:54px">✕</div>', "", at + i * 0.12, "pop")
    S.append(scene(t, e, inner, 1))
    t = s("see"); e = s("behind")
    inner = txt(300, "Getting <b>orders</b><br>is one thing", 86, t + 0.05)
    for i in range(9):
        x, y = 170 + (i % 3) * 260, 1100 - (i // 3) * 220
        inner += box(x, y, 220, 200, "tile", icon("box", 130) , f"background:{Y};", t + 0.15 + i * 0.09, "drop")
    S.append(scene(t, e, inner, 2))
    t = s("behind"); e = s("ads")
    inner = txt(285, "but managing everything<br><b>behind</b> those orders…", 62, t + 0.02)
    inner += box(340, 480, 400, 130, "tile", "ORDERS", f"background:{Y};font-size:58px;font-weight:800;", t + 0.05, "pop")
    inner += box(0, 650, 1080, 7, "", "", f"background:{INK};opacity:.25;", t + 0.2, "fade")
    for i, (ic, label) in enumerate([("chat", "Messages"), ("box", "Packing"), ("refresh", "Returns"), ("users", "Follow-ups"), ("doc", "Records"), ("gear", "Updates")]):
        inner += tile(95 + (i % 3) * 312, 720 + (i // 3) * 300, 266, t + 0.35 + i * 0.16, icon(ic, 110) + f"<div>{label}</div>")
    inner += txt(1320 - 0, "is another.", 70, W_("another", "behind"))
    S.append(scene(t, e, inner, 3))
    t = s("ads"); e = s("convert")
    inner = txt(285, "Creatives ready.", 74, t + 0.02)
    for i in range(3):
        inner += card(95 + i * 312, 420, 266, 350, t + 0.1 + i * 0.1, f'<div style="height:220px;border-radius:26px 26px 0 0;background:linear-gradient(150deg,{Y},#ffe680);display:flex;align-items:center;justify-content:center">{icon(["pen","mega","bulb"][i], 110)}</div><div style="padding:22px"><div class="bar" style="width:200px;margin-bottom:14px"></div><div class="bar" style="width:140px"></div></div>', "drop")
    mt = s("meta")
    inner += card(150, 820, 780, 130, mt, '<div class="row"><img src="public/logo/meta.svg" style="width:80px">Meta ads running<span class="tagx" style="background:#dcf5e3;color:#1c7c3c">● Live</span></div>', "right")
    vt = s("visit")
    inner += card(150, 990, 780, 330, vt, f'<div style="padding:24px 34px;border-bottom:3px solid #eee;font-weight:700;font-size:30px;color:#777">● ● ●   yourbrand.com</div><div style="display:flex;justify-content:space-around;padding:40px 20px">{"".join(icon("user", 96) for _ in range(5))}</div><div style="text-align:center;font-weight:800;font-size:46px">Website gets visitors</div>', "left")
    S.append(scene(t, e, inner, 4))
    t = s("convert"); e = s("save")
    inner = txt(290, "but are they<br>converting into", 80, t + 0.02)
    inner += txt(490, "CUSTOMERS?", 130, W_("customers", "convert"), anim="big")
    inner += box(160, 720, 760, 560, "", f'<svg width="760" height="560" viewBox="0 0 760 560"><path d="M20 20 H740 L470 330 V520 H290 V330 Z" fill="#fff3bd" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/></svg>', "", t + 0.15, "pop")
    for i in range(12):
        inner += f'<div class="dot" style="left:{230 + (i*53)%600}px;top:{700}px" data-fly="{t + 0.3 + i * 0.11:.2f}" data-dx="{540 - (230 + (i*53)%600)}" data-dy="330"></div>'
    inner += box(420, 1290, 240, None, "txt", "?", "font-size:190px;font-weight:800;color:#ff4d3d;", W_("customers", "convert") + 0.2, "drop")
    S.append(scene(t, e, inner, 5))
    t = s("save"); e = s("brain")
    inner = txt(280, "Where is all this<br><b>saved?</b>", 82, t + 0.02)
    spots = [(80, 520, -9, "doc", "Sheet"), (600, 500, 8, "chat", "Chats"), (330, 720, 4, "cart", "Orders"), (70, 940, 7, "chart", "Reports"), (620, 920, -7, "users", "Customers"), (350, 1100, -5, "pen", "Creatives")]
    for i, (x, y, rot, ic, label) in enumerate(spots):
        inner += box(x, y, 380, 150, "", f'<div class="card" style="width:100%;height:100%;transform:rotate({rot}deg)"><div class="row" data-float><div class="ib">{icon(ic, 52)}</div>{label}</div></div>', "", t + 0.1 + i * 0.1, "pop")
    inner += txt(1290, "Working without you?", 66, W_("working", "save"))
    S.append(scene(t, e, inner, 6))
    t = s("brain"); e = s("connect")
    inner = txt(290, "That's why:", 70, t + 0.02, 600) + txt(390, "AI BUSINESS<br>BRAIN", 128, W_("AI", "brain"), anim="big")
    inner += img("public/bees/queen.png", 260, 700, 560, W_("Brain", "brain"))
    inner += pill(140, 1300, "does the automations", W_("automations", "brain"), 52, INK, Y, w=800)
    S.append(scene(t, e, inner, 7))
    t = s("connect"); e = s("cta")
    inner = txt(285, "Everything in<br><b>one brain</b>", 88, t + 0.02)
    inner += card(60, 560, 960, 830, t + 0.08, "", "pop", "background:#f7f7f5;")
    S.append(scene(t, e, inner, 8, cam=False))
    t = s("cta")
    S.append(endcard(t, dur))
    caps = captions([w for w in W if w["beat"] not in ("hook", "cta") and w["s"] >= hk - 0.05])
    video = vid("hook", "public/video/hook.mp4", 0, hk, FULL)
    video += vid("flow", "public/video/queen.mp4", s("connect") + 0.1, s("cta") - s("connect") - 0.1, "left:84px;top:584px;width:912px;height:782px;border-radius:22px;z-index:5", 4)
    return video, S, caps

# ------------------------------------------------------------------ reel 3 : big title + screen above, serif captions (reference 3)
def reel3(B, W, dur, end):
    s = lambda k: B[k][0]
    W_ = lambda word, beat: next((w["s"] for w in W if w["beat"] == beat and word.lower() in w["t"].lower()), B[beat][0])
    hk = HOOK_END[3]
    S = []
    serif = "font-family:Serif,Georgia,serif;letter-spacing:-.01em;"
    over = (box(0, 0, 1080, 610, "", "", "background:#fbfaf6;box-shadow:0 14px 40px rgba(20,20,30,.18);")
            + txt(266, "One AI Business Brain", 82, 0, 700, INK, cls="", style=serif)
            + txt(374, "for your whole", 58, 0, 700, "#6d6a61", style=serif)
            + txt(448, "<b>D2C marketing</b>", 96, 0, 700, INK, style=serif))
    S.append(scene(0, hk, over, bg=False, cls="clear", cam=False))
    t = hk; e = s("uses")
    inner = txt(280, "One central", 66, t + 0.02, 600) + txt(360, "<b>AI Business Brain</b>", 80, t + 0.1)
    inner += card(60, 500, 960, 660, t + 0.05, "", "pop", "background:#f7f7f5;")
    chips = [("Meta Ads", "Meta", 90, 1190), ("Creatives", "creatives", 405, 1190), ("SEO", "SEO", 740, 1190), ("Social media", "social", 150, 1285), ("and many more", "many", 560, 1285)]
    for label, key, x, y in chips:
        inner += box(x, y, 300 if key not in ("social", "many") else 380, None, "ctr", f'<span class="pill" style="font-size:42px;background:{INK};color:{Y}">{label}</span>', "", W_(key, "use"), "pop")
    S.append(scene(t, e, inner, 1, cam=False))
    t = s("uses"); e = s("three")
    inner = txt(285, "Most businesses<br>use AI", 82, t + 0.02)
    inner += card(100, 520, 880, 620, t + 0.1, '<div style="padding:30px 40px;border-bottom:3px solid #eee;font-weight:800;font-size:36px">New chat</div>')
    inner += box(400, 640, 540, None, "", f'<div style="background:{INK};color:#fff;border-radius:30px;padding:26px 32px;font-weight:600;font-size:38px">Write an ad for my brand</div>', "", t + 0.35, "right")
    inner += card(150, 780, 700, 230, t + 0.7, '<div style="padding:36px"><div class="bar" style="width:600px;margin-bottom:24px"></div><div class="bar" style="width:540px;margin-bottom:24px"></div><div class="bar" style="width:580px"></div></div>', "left", "background:#f6f5f0;")
    kt = s("know")
    inner += txt(1045, "which brand? which offer?", 50, kt + 0.2, 700, "#ff4d3d")
    inner += txt(1185, "It doesn't know<br><b>your business</b>", 66, W_("know", "know"))
    S.append(scene(t, e, inner, 2))
    t = s("three"); e = s("p1")
    S.append(scene(t, e, txt(430, "3", 560, t + 0.02, anim="big") + txt(1080, "problems", 120, t + 0.15), 3))
    def head(n, title, t):
        return (box(440, 270, 200, 200, "tile", str(n), f"background:{Y};font-size:120px;font-weight:800;", t, "drop") + txt(500, title, 70, t + 0.08))
    t = s("p1"); e = s("p2")
    inner = head(1, "Repeating your<br>business context", t + 0.02)
    for i, (who, x) in enumerate([("New AI chat", 100), ("Another AI chat", 210), ("New team member", 130)]):
        tt = t + 0.6 + i * 1.15
        inner += card(x, 720 + i * 205, 780, 180, tt, f'<div class="row"><div class="ib">{icon("chat" if i < 2 else "user", 52)}</div><div><div style="font-size:30px;color:#8a877e">{who}</div><div style="font-size:42px">"Let me explain my business…"</div></div></div>', "left" if i % 2 == 0 else "right")
    S.append(scene(t, e, inner, 4))
    t = s("p2"); e = s("p3")
    inner = head(2, "Generic AI<br>responses", t + 0.02)
    inner += card(100, 710, 880, 250, t + 0.5, '<div style="padding:30px 40px"><div style="font-weight:800;font-size:36px;color:#8a877e;margin-bottom:22px">Without your business info</div><div class="bar" style="width:780px;margin-bottom:22px"></div><div class="bar" style="width:640px;margin-bottom:22px"></div><div class="bar" style="width:700px"></div></div>', "left", "background:#f1efe8;")
    at = W_("better", "p2b")
    inner += card(100, 1000, 880, 320, at, f'<div style="padding:30px 40px"><div style="font-weight:800;font-size:36px;margin-bottom:26px">With your information + rules</div><div style="display:flex;flex-wrap:wrap;gap:18px">' + "".join(f'<span class="pill" style="font-size:36px;background:#fff">{c} ✓</span>' for c in ["Your offers", "Your rules", "Your products", "Your tone"]) + '</div></div>', "right", f"background:{Y};")
    S.append(scene(t, e, inner, 5))
    t = s("p3"); e = s("p3c")
    inner = head(3, "Owner<br>dependency", t + 0.02)
    asks = [("Which offer?", 60, 730, "offers"), ("What's the policy?", 590, 720, "policies"), ("Can I approve this?", 40, 1215, "small"), ("Discount?", 700, 1225, "decisions")]
    inner += lines([f"M{x+190} {y+60} L540 1055" for _, x, y, _ in asks], t + 1.0, "#e0dccd", 6)
    inner += tile(415, 930, 250, t + 0.15, icon("user", 130) + "<div>Owner</div>", Y)
    for label, x, y, key in asks:
        inner += box(x, y, 430, None, "ctr", f'<span class="pill" style="font-size:42px;background:#fff;color:{INK}">{label}</span>', "", max(W_(key, "p3b") - 0.05, t + 0.8), "pop")
    S.append(scene(t, e, inner, 6))
    t = s("p3c"); e = s("cta")
    inner = txt(285, "One shared<br><b>Business Brain</b>", 84, t + 0.02) + img("public/bees/queen.png", 320, 540, 440, t + 0.1)
    for i, (ic, label) in enumerate([("tag", "Offers"), ("shield", "Policies"), ("doc", "Decisions")]):
        inner += tile(95 + i * 312, 990, 266, t + 0.5 + i * 0.18, icon(ic, 120) + f"<div>{label}</div>")
    inner += pill(140, 1288, "one place · approved information", W_("approved", "p3c"), 40, INK, Y, w=800)
    S.append(scene(t, e, inner, 7))
    S.append(endcard(s("cta"), dur))
    caps = captions(W, maxw=3, cls="serif", y=1400, only={"hook"}) + captions([w for w in W if w["beat"] not in ("hook", "cta", "use", "p3b", "three")], y=1410)
    video = vid("hook", "public/video/hook.mp4", 0, hk, "left:0;top:610px;width:1080px;height:1310px;object-position:50% 9%")
    video += vid("flow", "public/video/queen.mp4", hk + 0.05, min(7.9, s("uses") - hk - 0.05), "left:156px;top:502px;width:768px;height:656px;border-radius:22px;z-index:5", 4)
    return video, S, caps

# ------------------------------------------------------------------ reel 4 : split screen + progress dots (reference 4)
def reel4(B, W, dur, end):
    s = lambda k: B[k][0]
    W_ = lambda word, beat: next((w["s"] for w in W if w["beat"] == beat and word.lower() in w["t"].lower()), B[beat][0])
    hk = HOOK_END[4]
    S = []
    top = box(0, 0, 1080, 800, "", "", "background:#fbfaf6;") + box(0, 0, 1080, 800, "dots", "", "inset:auto;left:0;top:0;")
    top += txt(268, "Your entire business.", 64, 0, 700) + txt(348, "<b>Automated.</b>", 118, 0)
    ring = (f'<svg width="330" height="330" viewBox="0 0 330 330"><circle cx="165" cy="165" r="146" fill="#fff" stroke="#ece9df" stroke-width="24"/>'
            f'<path class="draw" data-in="0.02" data-dur="{hk - 0.1:.2f}" d="M165 19 A146 146 0 1 1 164.9 19" fill="none" stroke="{Y}" stroke-width="24" stroke-linecap="round"/></svg>')
    top += box(375, 468, 330, 330, "", ring, "", 0, "pop")
    top += box(375, 562, 330, None, "txt", "30<br><span style='font-size:40px;font-weight:700'>minutes</span>", "font-size:100px;font-weight:800;line-height:.9;")
    S.append(scene(0, hk, top, bg=False, cls="clear", cam=False))
    names = [("research", "Research"), ("strategy", "Strategy"), ("creative", "Creative"), ("seo", "SEO"), ("meta", "Meta")]
    def steps(i, t):
        h = ""
        for k, (_, n) in enumerate(names):
            x = 80 + k * 209
            on = k <= i
            h += box(x, 262, 84, 84, "", f'<div style="width:84px;height:84px;border-radius:50%;background:{Y if on else "#e8e6df"};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:38px">{"✓" if k < i else k+1}</div>', "", t if k == i else None, "pop")
            h += box(x - 50, 356, 184, None, "txt", n, f"font-size:28px;font-weight:{800 if k == i else 600};color:{INK if on else '#9b988f'};")
            if k < 4: h += box(x + 92, 300, 109, 8, "", "", f"background:{Y if k < i else '#e8e6df'};border-radius:4px;")
        return h
    def head(name, bee, t):
        return card(90, 430, 900, 260, t + 0.02, f'<div style="display:flex;align-items:center;height:100%;padding:0 40px;gap:30px"><img data-float src="public/bees/{bee}.png" style="width:215px"><div style="font-weight:800;font-size:66px;letter-spacing:-.035em;line-height:1.05">{name}<br>Agent</div></div>', "big", "background:linear-gradient(150deg,#fff8d8,#ffe680);")
    def rows(items, t0, gap, y=730, step=150, h=128):
        out = ""
        for i, (ic, label, tt) in enumerate(items):
            out += card(90, y + i * step, 900, h, tt if tt else t0 + i * gap, f'<div class="row"><div class="ib">{icon(ic, 52)}</div>{label}<span class="tagx">✓</span></div>', "right" if i % 2 else "left")
        return out
    t = s("research"); e = s("strategy")
    inner = steps(0, t + 0.05) + head("Research", "seo", t) + rows([("rocket", "What's trending", W_("trending", "research2")), ("chart", "What's working", W_("working", "research2")), ("users", "Competitors", W_("competitors", "research2"))], t, 0.3)
    S.append(scene(t, e, inner, 1))
    t = s("strategy"); e = s("creative")
    inner = steps(1, t + 0.05) + head("Strategy", "queen", t)
    inner += box(440, 700, 200, 110, "ctr", '<div style="font-size:90px;font-weight:800">↓</div>', "", t + 0.5, "drop")
    at = W_("actionable", "strategy2")
    inner += card(160, 830, 760, 480, t + 0.8, '<div style="padding:40px 50px;font-weight:800;font-size:50px">Marketing strategy</div>')
    for i, label in enumerate(["Who to reach", "What to say", "What to do next"]):
        inner += box(215, 960 + i * 110, 660, None, "", f'<div style="display:flex;gap:24px;align-items:center;font-weight:700;font-size:42px"><span style="width:56px;height:56px;border-radius:16px;background:{Y};display:flex;align-items:center;justify-content:center">✓</span>{label}</div>', "", at + i * 0.3, "left")
    S.append(scene(t, e, inner, 2))
    t = s("creative"); e = s("seo")
    inner = steps(2, t + 0.05) + head("Creative", "marketing", t)
    for i, (ic, label, key) in enumerate([("bulb", "Creative ideas", "ideas"), ("rocket", "Hooks", "hooks"), ("pen", "Scripts", "scripts"), ("doc", "Detailed reports", "reports")]):
        inner += tile(100 + (i % 2) * 460, 730 + (i // 2) * 320, 420, W_(key, "creative2"), icon(ic, 110) + f'<div style="font-size:40px">{label}</div>')
        # keep the grid above the caption line
    inner = inner.replace("height:420px;background:#fff;", "height:290px;background:#fff;")
    S.append(scene(t, e, inner, 3))
    t = s("seo"); e = s("meta")
    inner = steps(3, t + 0.05) + head("SEO", "seo", t)
    inner += card(120, 730, 840, 600, t + 0.2, "")
    bt = W_("writes", "seo2")
    inner += box(180, 780, 720, None, "", '<div style="font-weight:800;font-size:44px"><span style="color:#b38f00">H1</span>  Trending topic</div>', "", bt, "left")
    for i, wd in enumerate([680, 620, 500]):
        inner += box(180, 870 + i * 46, wd, 22, "bar", "", "", bt + 0.15 + i * 0.1, "left")
    for j in range(2):
        y = 1030 + j * 135
        inner += box(180, y, 720, None, "", f'<div style="font-weight:800;font-size:36px"><span style="color:#b38f00">H2</span>  Section {j+1}</div>', "", bt + 0.6 + j * 0.35, "left")
        inner += box(180, y + 60, 660 - j * 90, 22, "bar", "", "", bt + 0.7 + j * 0.35, "left")
    S.append(scene(t, e, inner, 4))
    t = s("meta"); e = s("talk")
    inner = steps(4, t + 0.05) + head("Meta", "shopify", t)
    inner += rows([("chart", "Analyses ad performance", W_("analysing", "meta2")), ("bulb", "Finds winning creatives", W_("winning", "meta2")), ("rocket", "Launches ads", W_("launching", "meta2"))], t, 0.3)
    inner += pill(140, 1215, "handles everything", W_("handles", "meta2"), 48, INK, Y, w=800)
    S.append(scene(t, e, inner, 5))
    t = s("talk"); e = s("brain")
    ring_pos = [(540, 560), (860, 790), (740, 1150), (340, 1150), (220, 790)]
    bees = ["seo", "queen", "marketing", "social", "shopify"]
    inner = txt(262, "But the most<br>interesting part?", 74, t + 0.02)
    cross = [f"M{ring_pos[i][0]} {ring_pos[i][1]} L{ring_pos[(i+k)%5][0]} {ring_pos[(i+k)%5][1]}" for k in (1, 2) for i in range(5)]
    st = s("talk2")
    inner += lines(cross, st, "#e3dfd0", 5)
    for i in range(5):
        j = (i + 2) % 5
        inner += flow_dots(*ring_pos[i], *ring_pos[j], st + 0.2 + i * 0.13, e, 2)
    for i, (x, y) in enumerate(ring_pos):
        inner += tile(x - 115, y - 115, 230, t + 0.1 + i * 0.09, f'<img data-float src="public/bees/{bees[i]}.png" style="width:90%">')
    inner += pill(140, 1300, "same business goals 🎯", W_("goals", "talk2"), 46, INK, Y, w=800)
    S.append(scene(t, e, inner, 6))
    t = s("brain"); e = s("only")
    inner = lines([f"M{x} {y} L540 860" for x, y in ring_pos], t, Y, 9)
    for i, (x, y) in enumerate(ring_pos):
        inner += tile(x - 90, y - 90, 180, t + 0.02 * i, f'<img src="public/bees/{bees[i]}.png" style="width:90%">')
    inner += box(315, 635, 450, 450, "", f'<div style="width:450px;height:450px;border-radius:50%;background:radial-gradient(circle,{Y} 0%,rgba(250,204,21,0) 68%)"></div>', "", t + 0.1, "pop")
    inner += img("public/bees/queen.png", 350, 660, 380, t + 0.15)
    inner += txt(262, "Everything runs from<br><b>one AI Brain</b>", 74, W_("controlled", "brain"))
    S.append(scene(t, e, inner, 7))
    def hexcell(cx, cy, label, on, t, ic):
        bg = Y if on else "#ece9df"
        return box(cx - 170, cy - 150, 340, 300, "", f'<div class="hex" style="width:340px;height:300px;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font-weight:800;font-size:34px;text-align:center;line-height:1.1;position:relative">{icon(ic, 90, INK if on else "#9b988f")}<div style="color:{INK if on else "#9b988f"}">{label}</div></div>', "", t, "pop")
    cells = [(540, 800, "Digital<br>marketing", "mega"), (820, 640, "Sales", "cart"), (820, 960, "Orders", "box"), (540, 1120, "Support", "chat"), (260, 960, "Finance", "chart"), (260, 640, "Team", "users")]
    t = s("only"); e = s("imagine")
    inner = txt(285, "What you just saw was only", 56, t + 0.02, 600) + txt(365, "digital marketing", 92, W_("digital", "only"))
    for i, (x, y, label, ic) in enumerate(cells):
        inner += hexcell(x, y, label, i == 0, t + 0.1 + i * 0.1, ic)
    S.append(scene(t, e, inner, 8))
    t = s("imagine"); e = end
    inner = txt(285, "Imagine it for your", 62, t + 0.02, 600) + txt(370, "<b>entire business</b>", 90, W_("entire", "imagine"))
    for i, (x, y, label, ic) in enumerate(cells):
        inner += hexcell(x, y, label, i == 0, None, ic)
        if i:
            inner += hexcell(x, y, label, True, W_("could", "imagine") + i * 0.22, ic)
    S.append(scene(t, e, inner, 8))
    S.append(endcard(end, dur))
    seam = captions(W, maxw=3, maxc=18, cls="seam", y=800, only={"hook"})
    caps = seam + captions([w for w in W if w["beat"] not in ("hook",)])
    video = vid("hook", "public/video/hook.mp4", 0, hk, "left:0;top:800px;width:1080px;height:1120px;object-position:50% 10%")
    return video, S, caps

REELS = {1: reel1, 2: reel2, 3: reel3, 4: reel4}

def build(r):
    T = json.load(open(f"{SP}/out/{r}/timing.json", encoding="utf-8"))
    B, W = T["beats"], T["words"]
    end = B["cta"][0] if "cta" in B else T["dur"] + 0.25
    if r == 1: end = B["cta"][0]
    dur = round(math.ceil((T["dur"] + END_HOLD[r]) * 30) / 30, 3)
    video, scenes, caps = REELS[r](B, W, dur, end)
    hf = f"{SP}/out/{r}/hf"
    for sub in ("public/vendor", "public/fonts", "public/bees", "public/logo", "public/video"):
        os.makedirs(f"{hf}/{sub}", exist_ok=True)
    shutil.copy(f"{SHARED}/vendor/gsap.min.js", f"{hf}/public/vendor/")
    for f in os.listdir(f"{SHARED}/fonts"): shutil.copy(f"{SHARED}/fonts/{f}", f"{hf}/public/fonts/")
    from PIL import Image
    for src, name in [("01-marketing-brain", "marketing"), ("02-seo-automation", "seo"), ("03-social-media-analyser", "social"),
                      ("04-shopify-sales-agent", "shopify"), ("06-brand-second-brain", "queen")]:
        im = Image.open(f"{SITE}/asset/individual-bees/{src}-no-name.png").convert("RGBA")
        im = im.crop(im.getbbox()); im.thumbnail((640, 640)); im.save(f"{hf}/public/bees/{name}.png")
    im = Image.open(f"{SITE}/asset/individual-bees/queen-flower-throne-v1.png").convert("RGBA"); im = im.crop(im.getbbox()); im.thumbnail((700, 700)); im.save(f"{hf}/public/bees/throne.png")
    im = Image.open(f"{SITE}/asset/logo/mlabsgrowth-logo.png").convert("RGBA"); im.thumbnail((1200, 200)); im.save(f"{hf}/public/logo/logo.png")
    for n in ("meta", "claude", "openai"): shutil.copy(f"{SITE}/public/platforms/{n}.svg", f"{hf}/public/logo/")
    shutil.copy(f"{SP}/out/{r}/hook.mp4", f"{hf}/public/video/hook.mp4")
    shutil.copy(f"{SITE}/public/video/queen-brand-brain.mp4", f"{hf}/public/video/queen.mp4")
    open(f"{hf}/index.html", "w", encoding="utf-8").write(page(r, dur, video, "".join(scenes), caps))
    open(f"{hf}/hyperframes.json", "w").write(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}))
    open(f"{hf}/package.json", "w").write(json.dumps({"name": f"mlabs-r4-{r}", "private": True, "type": "module"}))
    print(f"reel {r}: {dur}s, end card at {end:.2f}")

for r in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
    build(r)
