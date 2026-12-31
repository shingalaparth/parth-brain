"""Pardewale video engine: PIL compositing, ffmpeg in and out. 1080x1920, 30 fps.
Run through make.py from a round's _build folder (see new_round.py); specs live in specs.py.
"""
import subprocess, sys, glob, os, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H, FPS = 1080, 1920, 30
BUILD = os.path.dirname(os.path.abspath(__file__))  # <round>\_build
JOB = os.path.dirname(BUILD)
def _find_base():  # the client folder that holds Data: PW_BASE, else walk up until a folder with Data is found
    if os.environ.get("PW_BASE"):
        return os.environ["PW_BASE"]
    d = JOB
    while os.path.dirname(d) != d:
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "Data")):
            return d
    return os.path.dirname(JOB)


BASE = _find_base()
AI = os.path.join(JOB, "1 Footage", "AI b-roll")
RAW = next((os.path.join(BASE, "Data", n) for n in ("Raw data", "Rawa data") if os.path.isdir(os.path.join(BASE, "Data", n))), os.path.join(BASE, "Data", "Raw data"))
WEB = os.path.join(JOB, "1 Footage", "website")
OUT = os.path.join(JOB, "4 Final")
FONTS = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\8 Shared\_mlabs_shared\assets\fonts"
RED = (132, 18, 40)
AI_CROP = (45, 0, 630, 1120)  # x, y, w, h on 720x1280: leaves out the generator marks in the lower right
AI_TAG = False  # Parth 2026-12-19: everybody knows these are AI visuals, no on-screen tag
# Parth 2026-12-19: text must never sit on a face. Every AI clip is listed here with where the face is:
# (from_s, to_s, [(x0, y0, x1, y1), ...]) in clip time, as 0..1 of the cropped frame. [] = no face in the clip.
# A new clip must be added (read it off a gridded frame) or the build stops.
FACES = {
    "b01": [], "b02": [], "b03": [], "b12": [], "b14": [], "b23": [], "b26": [],
    "b05": [(0, 9, [(0.42, 0.35, 0.79, 0.60)])],
    "b07": [(0, 3, [(0.26, 0.40, 0.56, 0.63)]), (3, 9, [(0.27, 0.40, 0.58, 0.63)])],
    "b10": [(0, 9, [(0.22, 0.33, 0.57, 0.56)])],
    "b11": [(0, 1.5, [(0.22, 0.68, 0.60, 0.90)]), (1.5, 3.6, [(0.25, 0.60, 0.64, 0.86)]), (3.6, 9, [(0.13, 0.66, 0.62, 0.88)])],
    "b15": [(0, 2.0, [(0.18, 0.68, 0.60, 0.86)]), (2.0, 3.5, [(0.16, 0.62, 0.64, 0.84)]), (3.5, 9, [(0.07, 0.52, 0.64, 0.82)])],
    "b20": [(0, 9, [(0.46, 0.44, 0.80, 0.60)])],
    "b21": [(0, 9, [(0.20, 0.48, 0.40, 0.61)])],
    "b22": [(0, 9, [(0.58, 0.31, 0.83, 0.47)])],
    "b24": [(0, 9, [(0.49, 0.34, 0.72, 0.50)])],
    "b25": [(0, 9, [(0.50, 0.35, 0.76, 0.50)])],
    "b27": [(0, 9, [(0.02, 0.30, 0.32, 0.46), (0.60, 0.32, 0.87, 0.48)])],
}
PHOTOS = sorted(glob.glob(RAW + r"\*.jpg"))


def font(px, weight="ExtraBold"):
    return ImageFont.truetype(rf"{FONTS}\Montserrat-{weight}.ttf", px)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- sources
class Video:
    def __init__(self, path, start=0.0, crop=None, sharpen=False):
        vf = []
        if crop:
            x, y, w, h = crop
            vf.append(f"crop={w}:{h}:{x}:{y}")
        vf.append(f"fps={FPS}")
        p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
        self.size = (crop[2], crop[3]) if crop else (int(p[0]), int(p[1]))
        self.sharpen = sharpen
        self.cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", path, "-vf", ",".join(vf),
                    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        self.proc = None
        self.i = -1
        self.cur = None

    def get(self, i):
        if self.proc is None:
            self.proc = subprocess.Popen(self.cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 7)
        n = self.size[0] * self.size[1] * 3
        while self.i < i:
            b = self.proc.stdout.read(n)
            if len(b) < n:
                break
            im = Image.frombytes("RGB", self.size, b)
            if self.sharpen:
                im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=2))
            self.cur = im
            self.i += 1
        if self.cur is None:
            raise RuntimeError("no frames: " + " ".join(self.cmd))
        return self.cur


class Still:
    def __init__(self, path, limit=3400):
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        if limit and max(im.size) > limit:
            im.thumbnail((limit, limit), Image.LANCZOS)
        self.im = im
        self.size = im.size

    def get(self, i):
        return self.im


def ai(name, start=0.0):
    clip = name.split("_")[0]
    if clip not in FACES:
        raise ValueError(f"mark the face of {name} in engine.FACES ([] if it has none)")
    v = Video(rf"{AI}\{name}.mp4", start, crop=AI_CROP)
    v.clip, v.start = clip, start
    return v


def real(name, start=0.0):
    return Video(rf"{RAW}\{name}.mp4", start, sharpen=True)


def photo(which):
    """a file name (or part of it) is safe; a number is its place in the sorted list"""
    if isinstance(which, int):
        return Still(PHOTOS[which])
    hits = [p for p in PHOTOS if which in os.path.basename(p)]
    if len(hits) != 1:
        raise ValueError(f"photo {which!r} matches {len(hits)} files")
    return Still(hits[0])


def web(name):
    return Still(rf"{WEB}\{name}.png", limit=None)  # page captures keep their pixels


# ---------------------------------------------------------------- camera
def rect(src_size, ow, oh, cx, cy, z):
    """cover-fit box of aspect ow/oh, zoomed by z, centred at (cx, cy) given as 0..1 of the source"""
    sw, sh = src_size
    bw = min(sw, sh * ow / oh)
    bh = bw * oh / ow
    bw, bh = bw / z, bh / z
    x = min(max(cx * sw - bw / 2, 0), sw - bw)
    y = min(max(cy * sh - bh / 2, 0), sh - bh)
    return (x, y, x + bw, y + bh)


def draw_src(src, i, k, ow, oh, cam):
    """cam = (cx0, cy0, z0, cx1, cy1, z1)"""
    cx0, cy0, z0, cx1, cy1, z1 = cam
    k = ease(k) * 0.6 + k * 0.4
    im = src.get(i)
    box = rect(im.size, ow, oh, cx0 + (cx1 - cx0) * k, cy0 + (cy1 - cy0) * k, z0 + (z1 - z0) * k)
    return im.resize((ow, oh), Image.BICUBIC, box=box)


def face_boxes(src, i, k, ow, oh, cam, dx=0, dy=0):
    """where the source's faces land on screen for this frame (same camera maths as draw_src)"""
    if not getattr(src, "clip", None):
        return []
    at = src.start + i / FPS
    found = [b for t0, t1, boxes in FACES[src.clip] if t0 <= at < t1 for b in boxes]
    if not found:
        return []
    cx0, cy0, z0, cx1, cy1, z1 = cam
    k = ease(k) * 0.6 + k * 0.4
    x0, y0, x1, y1 = rect(src.size, ow, oh, cx0 + (cx1 - cx0) * k, cy0 + (cy1 - cy0) * k, z0 + (z1 - z0) * k)
    sx, sy = ow / (x1 - x0), oh / (y1 - y0)
    out = []
    for a, b, c, d in found:
        box = ((a * src.size[0] - x0) * sx, (b * src.size[1] - y0) * sy,
               (c * src.size[0] - x0) * sx, (d * src.size[1] - y0) * sy)
        if box[2] > 0 and box[0] < ow and box[3] > 0 and box[1] < oh:
            out.append((box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy))
    return out


ZIN = (0.5, 0.5, 1.0, 0.5, 0.5, 1.09)
ZOUT = (0.5, 0.5, 1.10, 0.5, 0.5, 1.01)


class Shot:
    def __init__(self, src, cam=ZIN, is_ai=False):
        self.src, self.cam, self.is_ai = src, cam, is_ai

    def frame(self, i, k, t):
        return draw_src(self.src, i, k, W, H, self.cam)

    def faces(self, i, k, t):
        return face_boxes(self.src, i, k, W, H, self.cam)


class Web:
    """a live website capture shown as a card: y0 -> y1 is the scroll in capture pixels, ring = (x, y, w, h) to circle"""
    is_ai = False
    nologo = True
    CW, CH, CX, CY = 960, 1420, 60, 400

    def __init__(self, src, y0, y1=None, z=(1.0, 1.05), ring=None):
        self.src, self.y0, self.y1, self.z, self.ring = src, y0, y0 if y1 is None else y1, z, ring
        self.bg = None

    def frame(self, i, k, t):
        page = self.src.get(i)
        if self.bg is None:
            g = np.linspace(0, 1, H)[:, None, None]
            col = np.array(RED, np.float32)[None, None, :] * (1 - 0.72 * g)
            self.bg = Image.fromarray(np.repeat(col, W, axis=1).astype(np.uint8))
        z = self.z[0] + (self.z[1] - self.z[0]) * k
        bw = page.width / z
        bh = bw * self.CH / self.CW
        x0 = (page.width - bw) / 2
        y = self.y0 + (self.y1 - self.y0) * ease(k)
        y = max(0, min(y, page.height - bh))
        card = page.resize((self.CW, self.CH), Image.BICUBIC, box=(x0, y, x0 + bw, y + bh))
        if self.ring and t > 0.35:
            s = self.CW / bw
            rx, ry, rw, rh = self.ring
            a = [(rx - x0) * s - 14, (ry - y) * s - 12, (rx + rw - x0) * s + 14, (ry + rh - y) * s + 12]
            grow = (1 - ease((t - 0.35) / 0.25)) * 26
            ImageDraw.Draw(card).rounded_rectangle([a[0] - grow, a[1] - grow, a[2] + grow, a[3] + grow], 26,
                                                   outline=(222, 24, 52), width=9)
        mask = Image.new("L", card.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, self.CW - 1, self.CH - 1], 44, fill=255)
        out = self.bg.copy()
        slide = int((1 - ease(min(1.0, t / 0.28))) * 70)
        out.paste(card, (self.CX, self.CY + slide), mask)
        return out


class Stack:
    """2 or 3 panels on top of each other (or side by side)"""
    is_ai = False

    def __init__(self, panels, side=False):
        self.panels, self.side = panels, side

    def frame(self, i, k, t):
        out = Image.new("RGB", (W, H), (255, 255, 255))
        n, gap = len(self.panels), 8
        for j, (src, cam) in enumerate(self.panels):
            slide = int((1 - ease(min(1.0, t / 0.28))) * (90 if j % 2 == 0 else -90))
            if self.side:
                pw = (W - gap * (n - 1)) // n
                out.paste(draw_src(src, i, k, pw, H, cam), (j * (pw + gap), slide))
            else:
                ph = (H - gap * (n - 1)) // n
                out.paste(draw_src(src, i, k, W, ph, cam), (slide, j * (ph + gap)))
        return out

    def faces(self, i, k, t):
        out, n, gap = [], len(self.panels), 8
        for j, (src, cam) in enumerate(self.panels):
            slide = int((1 - ease(min(1.0, t / 0.28))) * (90 if j % 2 == 0 else -90))
            if self.side:
                pw = (W - gap * (n - 1)) // n
                out += face_boxes(src, i, k, pw, H, cam, j * (pw + gap), slide)
            else:
                ph = (H - gap * (n - 1)) // n
                out += face_boxes(src, i, k, W, ph, cam, slide, j * (ph + gap))
        return out


class Zebra:
    """real demo in a large panel, with three live state thumbnails under it"""
    is_ai = False
    nologo = True
    STATES = [(10.5, "FULL LIGHT"), (21.0, "HALF LIGHT"), (24.0, "PRIVACY")]
    PATH = RAW + r"\VID-20260821-WA0019.mp4"
    thumbs = None

    def __init__(self, start, on=None, zoom=(1.0, 1.06), at=(0.56, 0.52)):
        self.at = at
        self.src = Video(self.PATH, start, sharpen=True)
        self.on = on
        self.zoom = zoom
        if Zebra.thumbs is None:
            Zebra.thumbs = []
            for ts, _ in self.STATES:
                Zebra.thumbs.append(Video(self.PATH, ts, sharpen=True).get(0).crop((300, 90, 590, 385)))

    def frame(self, i, k, t):
        im = self.src.get(i)
        bg = im.resize((W, H), Image.BILINEAR, box=rect(im.size, W, H, 0.5, 0.5, 1.0))
        bg = bg.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.42))
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * k
        panel = im.resize((1040, 860), Image.BICUBIC, box=rect(im.size, 1040, 860, self.at[0], self.at[1], z))
        mask = Image.new("L", panel.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, panel.width - 1, panel.height - 1], 36, fill=255)
        bg.paste(panel, (20, 390), mask)
        d = ImageDraw.Draw(bg)
        for j, (th, (_, label)) in enumerate(zip(self.thumbs, self.STATES)):
            on = self.on == j
            size = 250 if on else 210
            x = 180 + j * 360 - size // 2
            y = 1385 - size // 2
            tm = Image.new("L", (size, size), 0)
            ImageDraw.Draw(tm).rounded_rectangle([0, 0, size - 1, size - 1], 30, fill=255)
            small = th.resize((size, size), Image.BICUBIC)
            if not on and self.on is not None:
                small = small.point(lambda v: int(v * 0.55))
            bg.paste(small, (x, y), tm)
            if on:
                d.rounded_rectangle([x - 6, y - 6, x + size + 6, y + size + 6], 34, outline=(255, 255, 255), width=8)
            f = font(30 if on else 26, "Bold")
            tw = d.textlength(label, font=f)
            cx = 180 + j * 360
            ly = y + size + 18
            if on:
                d.rounded_rectangle([cx - tw / 2 - 18, ly - 6, cx + tw / 2 + 18, ly + 44], 24, fill=RED)
            d.text((cx - tw / 2, ly), label, font=f, fill=(255, 255, 255))
        return bg


# ---------------------------------------------------------------- text
def shadowed(layer_size, painter, blur=10, alpha=170):
    top = Image.new("RGBA", layer_size, (0, 0, 0, 0))
    painter(ImageDraw.Draw(top))
    sh = Image.new("RGBA", layer_size, (0, 0, 0, 0))
    a = top.split()[3].point(lambda v: v * alpha // 255)
    sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base = Image.new("RGBA", layer_size, (0, 0, 0, 0))
    base.alpha_composite(sh, (0, 5))
    base.alpha_composite(sh, (0, 5))
    base.alpha_composite(top)
    return base


@lru_cache(maxsize=64)
def caption(text, px=68, maxw=930):
    """words wrapped in *stars* get the brand pill"""
    f = font(px)
    words, hot = [], False
    for w in text.split(" "):
        if w.startswith("*"):
            hot = True
            w = w[1:]
        end = "*" in w
        w = w.replace("*", "")
        words.append((w, hot))
        if end:
            hot = False
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    space = probe.textlength(" ", font=f)
    lines, line, width = [], [], 0
    for w, h in words:
        wl = probe.textlength(w, font=f)
        if line and width + space + wl > maxw:
            lines.append((line, width))
            line, width = [], 0
        width += (space if line else 0) + wl
        line.append((w, h, wl))
    lines.append((line, width))
    lh = int(px * 1.42)
    size = (W, lh * len(lines) + 60)

    def paint(d):
        for li, (ln, wd) in enumerate(lines):
            x = (W - wd) / 2
            y = 30 + li * lh
            run = []
            xx = x
            for w, h, wl in ln:
                if h:
                    run.append((xx, xx + wl))
                xx += wl + space
            if run:
                d.rounded_rectangle([run[0][0] - 16, y - 2, run[-1][1] + 16, y + px * 1.22], 20, fill=RED + (255,))
            for w, h, wl in ln:
                d.text((x, y), w, font=f, fill=(255, 255, 255, 255), stroke_width=0 if h else 3,
                       stroke_fill=(20, 14, 14, 235))
                x += wl + space

    return shadowed(size, paint)


@lru_cache(maxsize=8)
def ai_tag():
    f = font(26, "SemiBold")
    w = int(ImageDraw.Draw(Image.new("RGB", (10, 10))).textlength("AI visual", font=f)) + 36
    im = Image.new("RGBA", (w, 46), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 45], 23, fill=(0, 0, 0, 120))
    d.text((18, 7), "AI visual", font=f, fill=(255, 255, 255, 235))
    return im


@lru_cache(maxsize=8)
def logo(size):
    im = Image.open(BUILD + r"\logo.jpg").convert("RGB").resize((size * 3, size * 3), Image.LANCZOS)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([6, 6, im.width - 7, im.height - 7], fill=255)
    im = im.convert("RGBA")
    im.putalpha(m)
    return im.resize((size, size), Image.LANCZOS)


@lru_cache(maxsize=16)
def price_card(top, big, strike):
    def paint(d):
        ft, fb = font(40, "Bold"), font(118)
        tw, bw = d.textlength(top, font=ft), d.textlength(big, font=fb)
        w = max(tw, bw) + 90
        x = (W - w) / 2
        d.rounded_rectangle([x, 10, x + w, 260], 40, fill=(255, 255, 255, 250))
        d.text(((W - tw) / 2, 38), top, font=ft, fill=(60, 50, 50, 255))
        d.text(((W - bw) / 2, 98), big, font=fb, fill=RED + (255,))
        if strike:
            d.line([(W - bw) / 2 - 14, 196, (W + bw) / 2 + 14, 138], fill=(20, 20, 20, 255), width=14)

    return shadowed((W, 300), paint, blur=16, alpha=120)


@lru_cache(maxsize=32)
def chip(text, ok, struck):
    """a white pill with a red cross or a green tick (ok True / False); struck draws a line through the word"""
    f = font(58)
    tw = ImageDraw.Draw(Image.new("RGB", (10, 10))).textlength(text, font=f)
    w = int(tw + 170)

    def paint(d):
        x = (W - w) / 2
        d.rounded_rectangle([x, 10, x + w, 118], 54, fill=(255, 255, 255, 250))
        cx, cy = x + 62, 64
        d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(31, 140, 74, 255) if ok else RED + (255,))
        if ok:
            d.line([(cx - 18, cy + 1), (cx - 5, cy + 15), (cx + 19, cy - 13)], fill=(255, 255, 255, 255), width=10, joint="curve")
        else:
            d.line([(cx - 14, cy - 14), (cx + 14, cy + 14)], fill=(255, 255, 255, 255), width=10)
            d.line([(cx - 14, cy + 14), (cx + 14, cy - 14)], fill=(255, 255, 255, 255), width=10)
        d.text((x + 120, 27), text, font=f, fill=(40, 28, 28, 255))
        if struck:
            d.line([(x + 112, 66), (x + 128 + tw, 66)], fill=RED + (255,), width=10)

    return shadowed((W, 150), paint, blur=14, alpha=120)


class EndCard:
    is_ai = False

    def __init__(self, src, line1="Apne window size ke hisaab se", line2="price dekhiye"):
        self.bg = draw_src(src, 0, 0, W, H, (0.5, 0.5, 1.02, 0.5, 0.5, 1.02)).filter(ImageFilter.GaussianBlur(20)).point(
            lambda v: int(v * 0.45))
        self.l1, self.l2 = line1, line2

        def paint(d):
            d.rounded_rectangle([90, 20, W - 90, 860], 60, fill=(255, 255, 255, 255))
            f = font(100)
            t = "pardewale.in"
            d.text(((W - d.textlength(t, font=f)) / 2, 470), t, font=f, fill=RED + (255,))
            f2 = font(44, "SemiBold")
            for j, s in enumerate([self.l1, self.l2]):
                d.text(((W - d.textlength(s, font=f2)) / 2, 640 + j * 66), s, font=f2, fill=(45, 35, 35, 255))

        card = shadowed((W, 900), paint, blur=26, alpha=130)
        card.alpha_composite(logo(330), ((W - 330) // 2, 85))
        self.card = card

    def frame(self, i, k, t):
        out = self.bg.copy()
        s = 0.86 + 0.14 * ease(min(1.0, t / 0.35)) + 0.015 * k
        c = self.card.resize((int(W * s), int(900 * s)), Image.BICUBIC)
        out.paste(c, ((W - c.width) // 2, 930 - c.height // 2), c)
        return out


# ---------------------------------------------------------------- render
def overlay(img, layer, cx, cy, t, pop=True):
    s, a = 1.0, 1.0
    if pop:
        u = min(1.0, t / 0.2)
        s = 0.82 + 0.18 * ease(u) + 0.05 * math.sin(math.pi * u)
        a = min(1.0, t / 0.1)
    if abs(s - 1) > 0.002:
        layer = layer.resize((max(1, int(layer.width * s)), max(1, int(layer.height * s))), Image.BICUBIC)
    alpha = layer.split()[3]
    if a < 1:
        alpha = alpha.point(lambda v: int(v * a))
    x, y = int(cx - layer.width / 2), int(cy - layer.height / 2)
    img.paste(layer, (x, y), alpha)
    solid = layer.split()[3].point(lambda v: 255 if v >= 235 else 0).getbbox()  # the words and pills, not the shadow
    return (solid[0] + x, solid[1] + y, solid[2] + x, solid[3] + y) if solid else None


def shot_at(spec, f):
    t = f / FPS
    shots = spec["shots"]
    idx = 0
    for j, (t0, _) in enumerate(shots):
        if t >= t0 - 1e-6:
            idx = j
    t0, shot = shots[idx]
    t1 = shots[idx + 1][0] if idx + 1 < len(shots) else spec["end"]
    lf = f - round(t0 * FPS)
    k = lf / max(1, round((t1 - t0) * FPS) - 1)
    return idx, shot, lf, min(1.0, k)


def punch(idx, shot, lf):
    """the small zoom on the first frames after a cut"""
    return 1 + 0.07 * (1 - ease(lf / 6)) if idx > 0 and lf < 6 and not isinstance(shot, (EndCard,)) else 1.0


def draw_text(img, spec, t, end):
    """puts captions, cards, chips and marks on img; returns (words, box) for each one"""
    placed = []
    for c in ([] if end else spec["captions"]):  # the end card carries its own line
        a, b, text = c[0], c[1], c[2]
        if a <= t < b:
            opt = c[3] if len(c) > 3 else {}
            placed.append((text, overlay(img, caption(text, opt.get("px", 68)), W / 2, opt.get("y", 1330), t - a)))
    for a, b, items, y in spec.get("chips", []):
        if a <= t < b:
            for j, (text, ok) in enumerate(items):
                u = t - a - j * 0.3
                if u >= 0:
                    placed.append((text, overlay(img, chip(text, ok, ok is False and u >= 0.45), W / 2, y + j * 138, u)))
    for a, b, x, y0, y1, label in spec.get("marks", []):
        if a <= t < b:
            u = ease((t - a) / 0.35)
            d = ImageDraw.Draw(img)
            yb = y0 + (y1 - y0) * u
            for yy in range(int(y0), int(yb), 34):
                d.line([(x, yy), (x, min(yy + 20, yb))], fill=(255, 255, 255), width=14)
                d.line([(x, yy + 3), (x, min(yy + 17, yb))], fill=(222, 24, 52), width=8)
            for yy in (y0, yb):
                d.line([(x - 52, yy), (x + 52, yy)], fill=(255, 255, 255), width=16)
                d.line([(x - 48, yy), (x + 48, yy)], fill=(222, 24, 52), width=10)
            if u > 0.9:
                placed.append((label, overlay(img, caption(label, 52), x - 200, (y0 + y1) / 2, t - a - 0.3)))
    for a, b, args, y in spec.get("prices", []):
        if a <= t < b:
            top, big, strike = args
            struck = strike is not None and t >= strike
            placed.append((big, overlay(img, price_card(top, big, struck), W / 2, y, t - a)))
    return placed


def check(spec):
    """stops the build if text touches a face or other text; needs no video decoding"""
    bad = {}
    blank = Image.new("RGB", (W, H))
    for f in range(0, round(spec["end"] * FPS), 2):
        t = f / FPS
        idx, shot, lf, k = shot_at(spec, f)
        faces = getattr(shot, "faces", lambda *a: [])(lf, k, lf / FPS)
        placed = draw_text(blank, spec, t, isinstance(shot, EndCard))
        for n, (w1, a) in enumerate(placed):
            for w2, b in placed[n + 1:]:
                if a and b and a[0] < b[2] and a[2] > b[0] and a[1] < b[3] - 4 and a[3] > b[1] + 4:
                    hit = bad.setdefault(w1 + " + " + w2, [t, t, a, b])
                    hit[1] = t
        if not faces:
            continue
        z = punch(idx, shot, lf)
        faces = [tuple((v - (W if n % 2 == 0 else H) * (1 - 1 / z) / 2) * z for n, v in enumerate(b)) for b in faces]
        for words, box in placed:
            for fx0, fy0, fx1, fy1 in faces:
                if box and box[0] < fx1 + 20 and box[2] > fx0 - 20 and box[1] < fy1 + 20 and box[3] > fy0 - 40:
                    hit = bad.setdefault(words, [t, t, box, (fx0, fy0, fx1, fy1)])
                    hit[1] = t
    return [f"{a:.1f}-{b:.1f}s {w!r}: text y {int(box[1])}-{int(box[3])}, on {'text' if ' + ' in w else 'face'} y {int(fc[1])}-{int(fc[3])} x {int(fc[0])}-{int(fc[2])}"
            for w, (a, b, box, fc) in bad.items()]


def build_frame(spec, f):
    t = f / FPS
    idx, shot, lf, k = shot_at(spec, f)
    img = shot.frame(lf, k, lf / FPS).copy()
    z = punch(idx, shot, lf)
    if z > 1:
        bw, bh = W / z, H / z
        img = img.resize((W, H), Image.BILINEAR, box=((W - bw) / 2, (H - bh) / 2, (W + bw) / 2, (H + bh) / 2))
    end = isinstance(shot, EndCard)
    if AI_TAG and shot.is_ai:
        tag = ai_tag()
        img.paste(tag, (44, 268), tag)
    if not end and not getattr(shot, "nologo", False):
        lg = logo(104)
        img.paste(lg, (W - 148, 236), lg)
    draw_text(img, spec, t, end)
    return img


def render(spec, stills=None):
    os.makedirs(OUT, exist_ok=True)
    total = round(spec["end"] * FPS)
    if stills:
        want = sorted(round(s * FPS) for s in stills)
        res = []
        for f in range(total):
            im = build_frame(spec, f)  # sequential so video sources stay in step
            if f in want:
                res.append(im.resize((360, 640)))
        return res
    silent = rf"{BUILD}\{spec['name']}_silent.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                            "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE, bufsize=10 ** 7)
    for f in range(total):
        enc.stdin.write(build_frame(spec, f).tobytes())
    enc.stdin.close()
    enc.wait()
    return silent
