"""Scenes for the middle of funnel videos: measuring motion, split comparison, price rows, website size flip."""
from engine import *
import engine
PH = os.path.join(JOB, "1 Footage", "photos")
CREAM, GREY, YEL, INK = (251, 243, 236), (92, 86, 84), (250, 200, 40), (44, 32, 30)
engine.FACES.update({
    "b32": [], "b48": [], "b49": [],
    "b46": [(0, 9, [(0.60, 0.36, 0.86, 0.54)])], "b56": [(0, 9, [(0.60, 0.36, 0.86, 0.54)])],
    "b50": [(0, 9, [(0.20, 0.28, 0.62, 0.50)])],
    "b51": [(0, 9, [(0.72, 0.40, 1.0, 0.56)])],
    "b52": [(0, 9, [(0.18, 0.55, 0.62, 0.82)])],
    "b53": [(0, 9, [(0.16, 0.60, 0.60, 0.84)])],
    "b54": [(0, 9, [(0.18, 0.34, 0.56, 0.56)])],
    "b55": [(0, 9, [(0.48, 0.26, 0.82, 0.46)])],
})


def serif(px): return ImageFont.truetype(r"C:\Windows\Fonts\georgiab.ttf", px)
def ph(t, a, b): return ease((t - a) / (b - a))
def pic(n):
    s = Still(rf"{PH}\{n}" + (".jpg" if n[1:2].isdigit() else ".png"), limit=None)
    if n in ("green", "bed", "lamp", "lining") or n.startswith("b"):  # the store files have a thin white edge
        m = int(s.im.width * .013); s.im = s.im.crop((m, m, s.im.width - m, s.im.height - m)); s.size = s.im.size
    return s
def back(x):  # small overshoot for things that pop in
    x = min(1.0, max(0.0, x)); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


@lru_cache(maxsize=256)
def tag(text, px, bg=RED, fg=(255, 255, 255), f="m"):
    """a rounded label with a soft shadow"""
    fo = font(px) if f == "m" else serif(px)
    d = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    ls = text.split("\n"); tw = max(d.textlength(s, font=fo) for s in ls); lh = int(px * 1.22)
    w, h = int(tw + px * 1.25), int(lh * len(ls) + px * .72)
    if len(text) == 1: w = h = max(w, h)

    def paint(d):
        d.rounded_rectangle([30, 30, 30 + w, 30 + h], h / 2 if len(ls) == 1 else px * .95, fill=bg + (255,))
        for i, s in enumerate(ls):
            d.text((30 + w / 2, 30 + h / 2 + (i - (len(ls) - 1) / 2) * lh), s, font=fo, fill=fg + (255,), anchor="mm")
    return shadowed((w + 60, h + 60), paint, blur=12, alpha=110)


@lru_cache(maxsize=64)
def title(text, px=84, fill=(255, 255, 255), shadow=True):
    fo = serif(px); ls = text.split("\n"); lh = int(px * 1.2)

    def paint(d):
        for i, s in enumerate(ls):
            d.text((W / 2, 30 + lh * (i + .5)), s, font=fo, fill=fill + (255,), anchor="mm")
    return shadowed((W, lh * len(ls) + 60), paint, blur=16, alpha=120 if shadow else 0)


def put(img, layer, cx, cy, u=1.0, s=1.0):
    """u = 0..1 pop-in progress"""
    if u <= 0: return
    k = s * (0.75 + 0.25 * back(u))
    if abs(k - 1) > .003: layer = layer.resize((max(1, int(layer.width * k)), max(1, int(layer.height * k))), Image.BICUBIC)
    a = layer.split()[3]
    if u < .6: a = a.point(lambda v: int(v * u / .6))
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)), a)


# ---------------------------------------------------------------- measuring
class Measure:
    """camera, tapes and labels on the green-wall photo. ev = dict of times (seconds from the start of this shot)"""
    is_ai = False
    world = None

    def __init__(self, ev): self.ev = ev

    @classmethod
    def build(cls):
        P = Image.open(rf"{PH}\b7_0.jpg").convert("RGB"); s = 2048 / 1200
        P = P.crop((0, int(70 * s), 2030, int(1188 * s))).resize((2048, int(1118 * s * 2048 / 2030)), Image.LANCZOS); cls.s = s
        cls.Y0, cls.WW, cls.WH = int(780 * s), 2048, int(2048 * 16 / 9)
        w = Image.new("RGB", (cls.WW, cls.WH))
        w.paste(P.crop((0, 0, 2048, 14)).resize((2048, cls.Y0 + 10), Image.BILINEAR).filter(ImageFilter.GaussianBlur(40)), (0, 0))
        fl = P.crop((int(250 * s), P.height - 24, int(850 * s), P.height - 4)).resize((1, 1), Image.BOX).getpixel((0, 0))
        w.paste(Image.new("RGB", (2048, cls.WH - cls.Y0), fl), (0, cls.Y0)); w.paste(P, (0, cls.Y0))
        for y in (cls.Y0, cls.Y0 + P.height):
            b = w.crop((0, y - 24, 2048, y + 24)).filter(ImageFilter.GaussianBlur(12)); m = Image.new("L", (2048, 48), 0)
            ImageDraw.Draw(m).rectangle((0, 12, 2048, 36), fill=255); w.paste(b, (0, y - 24), m.filter(ImageFilter.GaussianBlur(7)))
        cls.world = w; q = lambda v: cls.Y0 + int((v - 70) * s * 2048 / 2030)
        cls.ROD, cls.FLOOR, cls.TX, cls.X0, cls.X1 = q(96), q(1150), int(608 * s), int(176 * s), int(1033 * s)
        cls.HEM = q(1146)
        h = cls.FLOOR - cls.ROD; ft = h / 7; tw = int(56 * s)
        V = Image.new("RGB", (tw, h), YEL); d = ImageDraw.Draw(V)
        for i in range(85):
            y = i * ft / 12; L = tw if i % 12 == 0 else tw * .48 if i % 6 == 0 else tw * .28
            d.line((0, y, L, y), fill=(40, 30, 10), width=5 if i % 12 == 0 else 3)
            if i % 12 == 0 and 0 < i < 84: d.text((tw * .56, y - 6), str(i // 12), font=font(int(33 * s)), fill=RED, anchor="mb")
        cls.V = V
        L = cls.X1 - cls.X0; th = int(42 * s); T = Image.new("RGB", (L, th), YEL); d = ImageDraw.Draw(T)
        for i in range(73):
            x = i * L / 72; d.line((x, 0, x, th * (.62 if i % 12 == 0 else .42 if i % 6 == 0 else .26)), fill=(40, 30, 10), width=4 if i % 12 == 0 else 3)
        cls.T = T

    def frame(self, i, k, t):
        if Measure.world is None: Measure.build()
        M, e, s = Measure, self.ev, Measure.s
        # camera keys (time, cx, cy, zoom) in photo pixels of the 1200 px version
        C = lambda x, y, z: (x * s, y, z)
        wide, wide2 = C(600, M.WH / 2, 1.0), C(600, M.WH / 2, 1.05)
        rod, floor = C(614, M.ROD + 190 * s, 2.15), C(614, M.FLOOR - 170 * s, 2.15)
        keys = [(0, C(608, M.ROD + 280 * s, 1.35)), (e["two"] - .25, C(600, M.WH / 2, 1.12)), (e["v0"] - .1, wide), (e["h_zoom"], wide2), (e["h_zoom"] + .6, rod), (e["h_run"], rod), (e["h_end"], floor), (e["pick"] - .1, floor), (e["pick"] + .5, wide2),
                (e["short"], wide), (e["short"] + .6, C(330, M.HEM - 230 * s, 1.9)), (e["w_zoom"] - .1, C(330, M.HEM - 230 * s, 1.98)), (e["w_zoom"] + .6, C(420, M.ROD + 150 * s, 1.75)),
                (e["w_run"], C(420, M.ROD + 150 * s, 1.75)), (e["w_end"], C(800, M.ROD + 150 * s, 1.75)), (e["one"], C(800, M.ROD + 150 * s, 1.75)), (e["one"] + .6, wide2), (e["end"], wide)]
        cam = keys[-1][1]
        for (ta, a), (tb, b) in zip(keys, keys[1:]):
            if t <= tb: u = ease((t - ta) / max(.01, tb - ta)); cam = tuple(a[j] + (b[j] - a[j]) * u for j in range(3)); break
        cx, cy, z = cam; hw, hh = M.WW / 2 / z, M.WH / 2 / z
        cx, cy = min(max(cx, hw), M.WW - hw), min(max(cy, hh), M.WH - hh)
        box = (cx - hw, cy - hh, cx + hw, cy + hh); f = W / (2 * hw)
        im = M.world.resize((W, H), Image.BICUBIC, box=box); X = lambda x: (x - box[0]) * f; Y = lambda y: (y - box[1]) * f
        d = ImageDraw.Draw(im, "RGBA")
        # how much of each tape is out
        v = ph(t, e["v0"], e["v0"] + .75) if t < e["h_zoom"] else 0 if t < e["h_run"] else ph(t, e["h_run"], e["h_end"])
        if e["h_zoom"] <= t < e["h_zoom"] + .3: v = 1 - ph(t, e["h_zoom"], e["h_zoom"] + .3)
        if t >= e["short"]: v = 1 - ph(t, e["short"], e["short"] + .3)
        h = ph(t, e["w0"], e["w0"] + .7) if t < e["h_zoom"] else 0 if t < e["w_run"] else ph(t, e["w_run"], e["w_end"])
        if e["h_zoom"] <= t < e["h_zoom"] + .3: h = 1 - ph(t, e["h_zoom"], e["h_zoom"] + .3)
        if v > .004:
            n = max(2, int(M.V.height * v)); x0, w0 = X(M.TX - M.V.width / 2), M.V.width * f; y0, y1 = Y(M.ROD), Y(M.ROD + n)
            a, b = max(0, y0), min(H, y1)
            if b - a > 2:
                d.rectangle((x0 + 7 * f, a, x0 + w0 + 9 * f, b), fill=(0, 0, 0, 70))
                im.paste(M.V.resize((int(w0), int(b - a)), Image.BICUBIC, box=(0, (a - y0) / f, M.V.width, (b - y0) / f)), (int(x0), int(a)))
            if y1 < H: d.rounded_rectangle((x0 - 9, y1 - 12, x0 + w0 + 9, y1 + 5), 5, fill=(150, 152, 158, 255))
        if h > .004:
            yy = M.ROD - 78 * s; n = max(2, int(M.T.width * h)); x0, x1 = X(M.X0), X(M.X0 + n); a, b = max(0, x0), min(W, x1); th = int(M.T.height * f)
            if b - a > 2:
                d.rectangle((a, Y(yy) + 6, b, Y(yy) + th + 8), fill=(0, 0, 0, 60))
                im.paste(M.T.resize((int(b - a), th), Image.BICUBIC, box=((a - x0) / f, 0, (b - x0) / f, M.T.height)), (int(a), int(Y(yy))))
            if x1 < W: d.rounded_rectangle((x1 - 8, Y(yy) - 7, x1 + 8, Y(yy) + th + 7), 5, fill=(150, 152, 158, 255))
        # labels
        if t < e["h_zoom"] + .1:
            if t < e["two"]: put(im, title("Easy to\nmeasure", 118, RED, False), W / 2, 420, (t - .05) / .35)
            else: put(im, title("Just 2 things", 112, RED, False), W / 2, 380, (t - e["two"]) / .35)
            put(im, tag("Height", 62), W / 2 + 205, 1290, (t - e["v0"] - .1) / .3); put(im, tag("Width", 62), W / 2, 590, (t - e["w0"] - .1) / .3)
        elif t < e["pick"]:
            put(im, tag("1  Height", 64), 240, 400, (t - e["h_zoom"] - .3) / .3)
            if t > e["h_run"]:
                n = 7 * ph(t, e["h_run"], e["h_end"]); done = t >= e["h_end"]
                put(im, tag("7 ft" if done else f"{n:.1f} ft", 104 if done else 92, (255, 255, 255), RED), 845, 1040, 1, 1 + .14 * math.sin(math.pi * min(1, max(0, (t - e["h_end"]) / .3))))
        elif t < e["six"]: put(im, tag("Pick 7 ft", 118), W / 2, 420, (t - e["pick"] - .15) / .35)
        elif t < e["short"]:
            sw = e["still"]; q = min(1, max(0, (t - sw) / .3))
            d.rectangle((0, 0, W, H), fill=(20, 14, 14, int(95 * ph(t, e["six"], e["six"] + .25))))
            card = Image.new("RGBA", (760, 470), (0, 0, 0, 0)); cd = ImageDraw.Draw(card); cd.rounded_rectangle((30, 30, 730, 440), 60, fill=(255, 255, 255, 255))
            txt, col, sub = ("6.5 ft", GREY, "Between two sizes?") if q < .5 else ("7 ft", RED, "Take the longer one")
            cd.text((380, 205), txt, font=font(190), fill=col, anchor="mm"); cd.text((380, 365), sub, font=font(46, "SemiBold"), fill=INK, anchor="mm")
            sq = abs(math.cos(math.pi * q)) if 0 < q < 1 else 1
            card = card.resize((max(4, int(760 * sq)), 470), Image.BICUBIC); put(im, card, W / 2, 860, (t - e["six"]) / .3)
        elif t < e["w_zoom"]:
            u = ph(t, e["short"] + .7, e["short"] + 1.4)
            if u > 0:
                yb = Y(M.HEM); yc = yb - 170 * u; xa, xb = X(264 * s), X(553 * s)
                d.rectangle((xa, yc, xb, yb + 8), fill=(132, 18, 40, 70))
                for x in range(int(max(0, xa)), int(min(W, xb)), 44): d.line((x, yc, x + 24, yc), fill=(255, 255, 255, 255), width=9)
                put(im, tag("Extra? Make it shorter", 56), W / 2, 700, (t - e["short"] - .8) / .3)
        elif t < e["one"]:
            put(im, tag("2  Width", 64), 235, 400, (t - e["w_zoom"] - .3) / .3)
            put(im, tag("End to end", 78, (255, 255, 255), RED), W / 2, 1120, (t - e["w_end"] + .5) / .3)
        else:
            u = ph(t, e["one"] + .5, e["one"] + .9)
            if u > 0:
                a, b = X(664 * s), X(1000 * s); d.rectangle((X(600 * s), Y(M.ROD - 14 * s), W, H), fill=(20, 14, 14, int(150 * u)))
                put(im, tag("1 curtain", 62), X(381 * s), 1180, (t - e["one"] - .6) / .3); put(im, tag("?", 150, (255, 255, 255), RED), (a + b) / 2, 1080, (t - e["one"] - .8) / .3)
                put(im, title("May not be enough", 92, RED, False), W / 2, 400, (t - e["one"] - .5) / .35)
        return im


# ---------------------------------------------------------------- website card with changing captures
class Flip:
    """website captures that change at given times; ring stays on one box"""
    is_ai = False
    nologo = True

    def __init__(self, items, y0, ring, bw=1170):
        self.items = [(t, web(n)) for t, n in items]; self.y0, self.ring, self.bw = y0, ring, bw; self.w = Web(self.items[0][1], y0, ring=ring)

    def frame(self, i, k, t):
        cur = max((x for x in self.items if x[0] <= t + 1e-6), key=lambda x: x[0]); self.w.src = cur[1]; self.w.z = (1.0, 1.05)
        im = self.w.frame(i, k, t)
        u = t - cur[0]
        if cur[0] > 0 and u < .16:  # a soft flash on the box when the value changes
            o = Image.new("RGB", (W, H), (255, 255, 255)); im = Image.blend(im, o, .16 * (1 - u / .16))
        return im


class Panel(Shot):
    """a full-screen shot with a serif title or tags on it: tags = [(t0, text, x, y, px, kind)]"""
    def __init__(self, src, cam=ZIN, is_ai=False, tags=()):
        super().__init__(src, cam, is_ai); self.tags = tags

    def frame(self, i, k, t):
        im = super().frame(i, k, t).copy()
        for t0, text, x, y, px, kind in self.tags:
            if t >= t0:
                L = tag(text, px) if kind == "red" else tag(text, px, (255, 255, 255), RED) if kind == "white" else title(text, px)
                put(im, L, x, y, (t - t0) / .3)
        return im


# ---------------------------------------------------------------- split comparison
class Split:
    """local market on the left, Pardewale on the right. head = title; L, R = painter(i, t) -> 537 x PH image;
    lt, rt = (time, words) under each side; la, ra = when each side is the one being talked about"""
    is_ai = False
    nologo = True
    TOP, PW = 470, 537

    def __init__(self, head, L, R, lt, rt, ra, small=None, ty=720, dim=.42):
        self.head, self.L, self.R, self.lt, self.rt, self.ra, self.small = head, L, R, lt, rt, ra, small; self.ty, self.dim = ty, dim

    def frame(self, i, k, t):
        im = Image.new("RGB", (W, H), RED); hgt = H - self.TOP
        on = ph(t, self.ra - .15, self.ra + .15) if self.ra else None
        for j, (p, (tt, words)) in enumerate(((self.L, self.lt), (self.R, self.rt))):
            pn = p(i, k, t, self.PW, hgt)
            if on is not None:
                dim = (on if j == 0 else 1 - on) * self.dim
                if dim > .01: pn = Image.blend(pn, Image.new("RGB", pn.size, (30, 22, 22)), dim)
            sl = int((1 - ease(min(1, t / .3))) * 80); x = j * (self.PW + 6)
            im.paste(pn, (x, self.TOP + sl))
            cx = x + self.PW / 2
            put(im, tag("Local market" if j == 0 else "Pardewale", 44, GREY if j == 0 else RED), cx, self.TOP + 62 + sl)
            if t >= tt: put(im, tag(words, 52, (255, 255, 255), GREY if j == 0 else RED), cx, self.ty, (t - tt) / .3)
        d = ImageDraw.Draw(im)
        px = 96
        while d.textlength(self.head, font=serif(px)) > 960: px -= 2
        fo = serif(px); ls = [self.head]; lg = logo(112); im.paste(lg, ((W - 112) // 2, 178), lg)
        for n, s in enumerate(ls): d.text((W / 2, 382), s, font=fo, fill=(255, 255, 255), anchor="mm")
        if self.small and t >= self.rt[0]: put(im, tag(self.small, 30, CREAM, INK), self.PW * 1.5 + 6, self.ty + 128, (t - self.rt[0] - .3) / .3)
        return im


def side(src, cam=ZIN, slow=1.0):
    return lambda i, k, t, w, h: draw_src(src, int(i / slow), k, w, h, cam)


def scroll(name, y0, y1, a, b):
    s = web(name)

    def f(i, k, t, w, h):
        y = y0 + (y1 - y0) * ph(t, a, b); bh = 1170 * h / w
        return s.im.resize((w, h), Image.BICUBIC, box=(0, y, 1170, y + bh))
    return f


def bills(items, col, src, cam):
    """paper bills that drop in: items = [(time, words)]"""
    def f(i, k, t, w, h):
        im = draw_src(src, i, k, w, h, cam).filter(ImageFilter.GaussianBlur(9)); im = Image.blend(im, Image.new("RGB", im.size, (250, 240, 234)), .38); n = len(items); bh = 260; gap = 46; top = (500 if h < 1600 else 960) - (n * bh + (n - 1) * gap) / 2
        for j, (t0, s) in enumerate(items):
            u = (t - t0) / .35
            if u <= 0: continue
            L = Image.new("RGBA", (430, bh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            d.rounded_rectangle((18, 18, 412, bh + 18), 18, fill=(0, 0, 0, 34)); d.rounded_rectangle((12, 10, 406, bh + 10), 18, fill=(255, 255, 255, 255))
            d.text((209, 72), s, font=font(52), fill=col + (255,), anchor="mm")
            for y in (128, 160): d.line((52, y, 366, y), fill=(214, 208, 204, 255), width=9)
            d.line((236, 216, 366, 216), fill=col + (255,), width=14)
            L = L.rotate((-2.2, 1.8)[j % 2] if n > 1 else 0, Image.BICUBIC, expand=False)
            put(im, L, w / 2, top + j * (bh + gap) + bh / 2 - (1 - ease(min(1, u))) * 70, u)
        return im
    return f


# ---------------------------------------------------------------- lining prices
class Rows:
    """picture on top, three lining prices under it; on = which row is lit (3 = all)"""
    is_ai = False
    ROW = [("No lining", "₹990", ""), ("Semi blackout", "₹1,210", "more privacy"), ("Blackout", "₹1,395", "for sleeping")]

    def __init__(self, src, cam, on, first=False): self.src, self.cam, self.on, self.first = src, cam, on, first

    def frame(self, i, k, t):
        im = Image.new("RGB", (W, H), CREAM); im.paste(draw_src(self.src, i, k, W, 960, self.cam), (0, 0)); d = ImageDraw.Draw(im)
        for j, (a, b, c) in enumerate(self.ROW):
            lit = self.on == 3 or self.on == j; y = 1000 + j * 146; u = ease((t - (.08 * j if self.first else 0)) / .3) if self.first else 1
            g = ease(t / .25) if lit and self.on != 3 else 1; x = int((1 - u) * 90)
            bg = tuple(int((255, 255, 255)[n] + (RED[n] - 255) * g) for n in range(3)) if lit else (255, 255, 255)
            fg = (255, 255, 255) if lit and g > .4 else (150, 140, 136)
            d.rounded_rectangle((60 + x, y, W - 60 + x, y + 126), 34, fill=bg, outline=None if lit else (232, 222, 216), width=3)
            if c: d.text((104 + x, y + 46), a, font=font(50), fill=fg, anchor="lm"); d.text((104 + x, y + 95), c, font=font(31, "SemiBold"), fill=fg, anchor="lm")
            else: d.text((104 + x, y + 63), a, font=font(50), fill=fg, anchor="lm")
            if self.on == 3 or j <= self.on: d.text((W - 104 + x, y + 63), b, font=font(62), fill=fg, anchor="rm")
        d.rectangle((0, 1560, W, H), fill=RED); d.text((W / 2, 1660), "pardewale.in", font=serif(76), fill=(255, 255, 255), anchor="mm")
        d.text((W / 2, 1482), "Dusty Floral, per curtain, 4 ft x 7 ft", font=font(32, "SemiBold"), fill=INK, anchor="mm")
        return im


# ---------------------------------------------------------------- full-screen split (Parth 2026-12-29: no flat colour block on top)
@lru_cache(maxsize=2)
def top_shade():
    m = Image.new("L", (1, 760)); m.putdata([int(135 * (1 - ease(y / 760))) for y in range(760)]); return m.resize((W, 760))


class Full:
    """two pictures fill the whole screen; title, labels and tags lie on them. ra = when the right side starts to be talked about"""
    is_ai = False
    nologo = True

    def __init__(self, head, L, R, lt=None, rt=None, ra=None, ty=1400, dim=.5): self.head, self.L, self.R, self.lt, self.rt, self.ra, self.ty, self.dim = head, L, R, lt, rt, ra, ty, dim

    def frame(self, i, k, t):
        im = Image.new("RGB", (W, H), (255, 255, 255)); on = ph(t, self.ra - .15, self.ra + .15) if self.ra else None
        for j, p in enumerate((self.L, self.R)):
            pn = p(i, k, t, 537, H)
            if on is not None:
                a = (on if j == 0 else 1 - on) * self.dim
                if a > .01: pn = Image.blend(pn, Image.new("RGB", pn.size, (26, 20, 20)), a)
            im.paste(pn, (j * 543, 0))
        im.paste(Image.new("RGB", (W, 760), (24, 12, 14)), (0, 0), top_shade())
        d = ImageDraw.Draw(im); px = 112
        while d.textlength(self.head, font=serif(px)) > 900: px -= 2
        put(im, title(self.head, px), W / 2, 372, (t + .08) / .3)
        for j, (x, s) in enumerate(((268, "Local market"), (811, "Pardewale"))):
            put(im, tag(s, 44, (255, 255, 255) if j == 0 else RED, INK if j == 0 else (255, 255, 255)), x, 520)
            w = (self.lt, self.rt)[j]
            if w and t >= w[0]: put(im, tag(w[1], 50, (255, 255, 255), INK if j == 0 else RED), x, self.ty, (t - w[0]) / .3)
        return im


def cycle(items, first=0.0, cam=(0.5, 0.5, 1.0, 0.5, 0.5, 1.06)):
    """product photos that change: items = [(time, photo, centre x)]"""
    S = [(t0, pic(n), cx) for t0, n, cx in items]

    def f(i, k, t, w, h):
        c = [x for x in S if x[0] <= t + 1e-6] or S[:1]; t0, p, cx = c[-1]; u = min(1, max(0, (t - t0) / .7))
        a = draw_src(p, 0, u, w, h, (cx, .5, 1.0, cx, .5, 1.07))
        if len(c) > 1 and t - t0 < .14:
            q = c[-2]; o = draw_src(q[1], 0, 1, w, h, (q[2], .5, 1.0, q[2], .5, 1.07)); s = int(h * ease((t - t0) / .14)); a2 = o.copy(); a2.paste(a, (0, h - s)); return a2
        return a
    return f
