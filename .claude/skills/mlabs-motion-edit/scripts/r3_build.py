"""R3 reel build: hook on camera (Mehul voice, fitted to the real clip) + two-AI screen recording with all numbers blurred.
Usage:  python r3_build.py test T1 T2 ...    -> PNG frames at those reel times (for checking)
        python r3_build.py render             -> full reel (picture only, then muxed with audio.wav)
All sources are in the R3 folder; nothing here reads or writes the brain. Coordinates of the screen recording are
full-frame (1908x1080, left pane x 0-953, right pane x 954-1907)."""
import json, subprocess, sys, os, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

R3 = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3"
WORK = R3 + r"\work"; OUT = R3 + r"\out"
SCREEN = R3 + r"\Screen Recording 2026-12-15 123132.mp4"
PERSON = R3 + r"\IMG_3457.MOV"; BRAINCLIP = R3 + r"\IMG_3445.MOV"; ENDCARD = WORK + r"\end_r1.mp4"
W, H, FPS = 1080, 1920, 30
MAP = json.load(open(WORK + r"\voice\vo2_map.json"))
def mapv(v):
    if MAP.get("ins") and v >= MAP["ins"][0]: v += MAP["ins"][1]       # the re-voiced "Seven creative ideas" is longer: later cues move
    rem = 0.0
    for a, d in MAP["cuts"]:
        if v >= a + d: rem += d
        elif v > a: rem += v - a
    return (v - rem) / MAP["tempo"] - MAP["lead"]
VO0 = 4.9                                    # reel time where the voiceover starts (v2: hook cut by 0.5 s, pauses removed)
HOOK_CUT = 0.5                               # first 0.5 s of the real clip is cut away (Parth: it felt late)
SINGLE_PW = 900; PANEL_CY = 800; CAP_Y = 1440; HOOK_CAP_Y = 1400     # inside the Instagram safe zone (content y 250-1580)
import math
INK = (19, 19, 19); YEL = (21, 204, 250)     # BGR of #131313 and #FACC15
FONT = r"C:\Windows\Fonts\segoeuib.ttf"

# ---------------------------------------------------------------- background, chips, captions
def make_bg():
    y = np.linspace(0, 1, H)[:, None, None]
    top = np.array([234, 241, 246], np.float32); bot = np.array([208, 224, 234], np.float32)   # BGR of #F6F1EA -> #EAE0D0
    bg = (top * (1 - y) + bot * y) * np.ones((1, W, 1), np.float32)
    return bg.astype(np.uint8)
BG = make_bg()

def pill(text, size, fg, bg, pad=(34, 16), alpha=235, radius=None, maxw=None):
    f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    words = text.split(" "); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if maxw and d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lh = int(size * 1.22); tw = max(int(d.textlength(l, font=f)) for l in lines)
    w, h = tw + 2 * pad[0], lh * len(lines) + 2 * pad[1] - int(size * 0.12)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, w - 1, h - 1), radius=radius or min(h // 2, 44), fill=bg + (alpha,))
    for i, l in enumerate(lines):
        lw = d.textlength(l, font=f)
        dr.text(((w - lw) / 2, pad[1] - int(size * 0.06) + i * lh), l, font=f, fill=fg + (255,))
    return np.array(im)

def blend_rgba(canvas, rgba, cx, cy, opacity=1.0):
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb: return
    sub = rgba[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
    a = (sub[..., 3:4] / 255.0) * opacity
    roi = canvas[ya:yb, xa:xb].astype(np.float32)
    canvas[ya:yb, xa:xb] = (roi * (1 - a) + sub[..., 2::-1] * a).astype(np.uint8)   # rgba(RGB order) -> BGR

# ---------------------------------------------------------------- panel drawing
_shadow = {}
def rounded_mask(w, h, r=34):
    m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)): cv2.circle(m, (cx, cy), r, 255, -1)
    return m
def put_panel(canvas, view, cx, cy):
    h, w = view.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    key = (w, h)
    if key not in _shadow:
        sh = np.zeros((h + 160, w + 160), np.float32); sh[80 + 14:80 + 14 + h, 80:80 + w] = rounded_mask(w, h) / 255.0
        _shadow[key] = (cv2.GaussianBlur(sh, (0, 0), 22) * 0.30, rounded_mask(w, h).astype(np.float32)[..., None] / 255.0)
    shadow, m = _shadow[key]
    xa, ya = x0 - 80, y0 - 80
    xs, ys, xe, ye = max(xa, 0), max(ya, 0), min(xa + w + 160, W), min(ya + h + 160, H)
    sub = shadow[ys - ya:ye - ya, xs - xa:xe - xa, None]
    canvas[ys:ye, xs:xe] = (canvas[ys:ye, xs:xe].astype(np.float32) * (1 - sub)).astype(np.uint8)
    roi = canvas[y0:y0 + h, x0:x0 + w].astype(np.float32)
    canvas[y0:y0 + h, x0:x0 + w] = (roi * (1 - m) + view.astype(np.float32) * m).astype(np.uint8)

def view_of(src, win, pw):
    x0, y0, x1, y1 = [int(round(v)) for v in win]
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, src.shape[1]), min(y1, src.shape[0])
    ph = int(round((y1 - y0) * pw / (x1 - x0)))
    v = cv2.resize(src[y0:y1, x0:x1], (pw, ph), interpolation=cv2.INTER_AREA if pw < (x1 - x0) else cv2.INTER_CUBIC)
    return v, pw / (x1 - x0), (x0, y0)

def draw_hl(view, box, scale, off, strength, pad=7):
    """yellow highlight (box in source coords) on an already scaled view"""
    if strength <= 0.01: return
    x0, y0, x1, y1 = box
    a = (int((x0 - off[0]) * scale) - pad, int((y0 - off[1]) * scale) - pad, int((x1 - off[0]) * scale) + pad, int((y1 - off[1]) * scale) + pad)
    a = (max(a[0], 2), max(a[1], 2), min(a[2], view.shape[1] - 3), min(a[3], view.shape[0] - 3))
    if a[2] <= a[0] or a[3] <= a[1]: return
    over = view.copy(); cv2.rectangle(over, a[:2], a[2:], YEL, -1)
    view[:] = cv2.addWeighted(over, 0.16 * strength, view, 1 - 0.16 * strength, 0)
    ov2 = view.copy(); cv2.rectangle(ov2, a[:2], a[2:], YEL, 6, cv2.LINE_AA)
    view[:] = cv2.addWeighted(ov2, min(1.0, 0.95 * strength), view, 1 - min(1.0, 0.95 * strength), 0)

def blur_boxes(img, boxes):
    for (x0, y0, x1, y1) in boxes:
        x0, y0, x1, y1 = max(int(x0), 0), max(int(y0), 0), min(int(x1), img.shape[1]), min(int(y1), img.shape[0])
        if x1 > x0 and y1 > y0:
            roi = img[y0:y1, x0:x1]
            img[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(roi, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA), (0, 0), 3.0) if False else \
                cv2.resize(cv2.GaussianBlur(cv2.resize(roi, (max(roi.shape[1] // 6, 1), max(roi.shape[0] // 6, 1)), interpolation=cv2.INTER_AREA), (0, 0), 1.6), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    return img

# ---------------------------------------------------------------- readers
class FF:
    """monotone frame reader through an ffmpeg pipe"""
    def __init__(self, src, ss, dur, vf, w, h):
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src, "-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10 ** 7); self.w, self.h, self.n, self.cur = w, h, -1, None
    def get(self, idx):
        while self.n < idx:
            raw = self.p.stdout.read(self.w * self.h * 3)
            if len(raw) < self.w * self.h * 3: break
            self.cur = np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3); self.n += 1
        return self.cur
    def close(self):
        try: self.p.kill()
        except Exception: pass

def still(src, t, vf):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-an", "-vf", vf, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)

# ---------------------------------------------------------------- timeline
PICKER = (1225, 352, 1720, 410)          # device name row in the environment picker (right pane, first 9.6 s)
def v2T(v): return VO0 + mapv(v)

class Stream:
    """screen-recording time-lapse segment: source window (src0,src1) shown over reel time T0..T1"""
    def __init__(self, T0, T1, src0, src1, crop, label, pw=None, hl=(), blur_until=None, zoom=(1.0, 1.045)):
        self.T0, self.T1, self.src0, self.src1, self.crop, self.label, self.hl, self.blur_until, self.zoom = T0, T1, src0, src1, crop, label, hl, blur_until, zoom
        self.pw = pw or (1000 if label == "dual" else SINGLE_PW)
        self.rd = None; self.cw, self.ch = crop[2] - crop[0], crop[3] - crop[1]
    def src_t(self, T): return self.src0 + (T - self.T0) / (self.T1 - self.T0) * (self.src1 - self.src0)
    def frame(self, T, rand=False):
        T = min(max(T, self.T0), self.T1 - 1 / FPS)
        if rand:
            img = still(SCREEN, self.src_t(T), f"crop={self.cw}:{self.ch}:{self.crop[0]}:{self.crop[1]}")
        else:
            if self.rd is None:
                k = (self.src1 - self.src0) / (self.T1 - self.T0)
                self.rd = FF(SCREEN, self.src0, self.src1 - self.src0 + 0.1, f"crop={self.cw}:{self.ch}:{self.crop[0]}:{self.crop[1]},setpts=PTS/{k:.5f},fps={FPS}", self.cw, self.ch)
            img = self.rd.get(int(round((T - self.T0) * FPS)))
        img = img.copy(); st = self.src_t(T)
        if self.blur_until and st < self.blur_until:
            blur_boxes(img, [(PICKER[0] - self.crop[0], PICKER[1] - self.crop[1], PICKER[2] - self.crop[0], PICKER[3] - self.crop[1])])
        u = min(max((T - self.T0) / (self.T1 - self.T0), 0), 1); e = u * u * (3 - 2 * u)
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * e
        wx, wy = self.cw / z, self.ch / z; x0, y0 = (self.cw - wx) / 2, (self.ch - wy) / 2
        v, sc, off = view_of(img, (x0, y0, x0 + wx, y0 + wy), self.pw)
        for (a, b, box) in self.hl:
            s_ = max(0.0, min(1.0, (T - self.T0 - a) / 0.15, (b - (T - self.T0)) / 0.15))
            draw_hl(v, (box[0] - self.crop[0], box[1] - self.crop[1], box[2] - self.crop[0], box[3] - self.crop[1]), sc, off, s_)
        return v

class Freeze:
    def __init__(self, T0, T1, png, crop, label, blur=(), hl=(), zoom=(1.0, 1.06), focus=(0.5, 0.5), pw=None):
        self.T0, self.T1, self.label, self.hl, self.zoom, self.focus, self.pw, self.crop = T0, T1, label, hl, zoom, focus, (pw or SINGLE_PW), crop
        img = cv2.imread(png); self.img = blur_boxes(img, blur)
    def frame(self, T, rand=False):
        u = min(max((T - self.T0) / (self.T1 - self.T0), 0), 1); e = u * u * (3 - 2 * u)
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * e
        x0, y0, x1, y1 = self.crop; cw, ch = x1 - x0, y1 - y0
        fx, fy = x0 + cw * self.focus[0], y0 + ch * self.focus[1]
        wx, wy = cw / z, ch / z
        a = (min(max(fx - wx / 2, x0), x1 - wx), min(max(fy - wy / 2, y0), y1 - wy)); win = (a[0], a[1], a[0] + wx, a[1] + wy)
        v, sc, off = view_of(self.img, win, self.pw)
        for (s0, s1, box) in self.hl:
            s = max(0.0, min(1.0, (T - self.T0 - s0) / 0.15, (s1 - (T - self.T0)) / 0.15))
            draw_hl(v, box, sc, off, s)
        return v

# ---- blur boxes (full-frame coordinates of the screen recording); every number / price / metric on a data screen
BL212 = [(1692, 330, 1818, 366), (1637, 656, 1895, 692), (1637, 688, 1895, 722), (1692, 740, 1895, 774), (1637, 771, 1895, 805), (1462, 1000, 1572, 1040), (1448, 448, 1628, 538)]
BL233 = [(1130, 648, 1305, 690)]
BL237 = [(1120, 346, 1290, 382), (1590, 530, 1715, 564), (1566, 566, 1700, 600), (1596, 702, 1745, 734), (1316, 866, 1490, 900), (1130, 897, 1305, 931)]
BL55 = [(20, 300, 330, 350)]          # price row, just in case the crop were widened
def tag_boxes(ocr_png_key):
    """boxes around [DATA]/[VAULT] tags from the OCR file (2x coordinates)"""
    out = []
    for line in open(WORK + r"\freeze\ocr_2x.jsonl", encoding="utf-8"):
        j = json.loads(line); img = j["img"]["value"] if isinstance(j["img"], dict) else j["img"]
        if ocr_png_key not in img: continue
        ws = j["words"]["value"] if isinstance(j["words"], dict) else j["words"]
        for w in ws:
            if w["t"].startswith("[") and ("DATA" in w["t"] or "VAULT" in w["t"]) and w["x"] / 2 > 1500:
                out.append((w["x"] / 2 - 4, w["y"] / 2 - 2, (w["x"] + w["w"]) / 2 + 4, (w["y"] + w["h"]) / 2 + 2))
    return out
TAGS212 = tag_boxes("f2_212"); print("tag boxes found:", len(TAGS212))

def build_segments():
    S = []                                                        # (segment, label, layout)  layout: single | dual
    V = v2T
    S.append((Stream(V(0.00), V(4.91), 0.0, 8.4, (0, 0, 1908, 1080), "dual", blur_until=9.7), "dual"))
    S.append((Stream(V(4.91), V(8.35), 8.4, 11.85, (0, 0, 1908, 1080), "dual", blur_until=9.7,
                     hl=((0.0, 1.44, (0, 0, 950, 1080)), (1.44, 3.44, (958, 0, 1908, 1080)))), "dual"))
    S.append((Stream(V(8.35), V(10.0), 12.0, 36.0, (0, 0, 954, 1080), "normal"), "normal"))
    S.append((Freeze(V(10.0), V(15.9), WORK + r"\freeze\f_55.png", (0, 430, 954, 985), "normal", blur=BL55,
                     hl=((0.3, 2.6, (20, 735, 925, 845)), (2.8, 5.9, (20, 880, 925, 985))), zoom=(1.0, 1.05), focus=(0.5, 0.7)), "normal"))
    S.append((Stream(V(15.9), V(19.2), 19.0, 33.0, (954, 0, 1908, 1080), "brain"), "brain"))
    NB = lambda y: (1096, y - 25, 1852, y + 25)
    S.append((Freeze(V(19.2), V(24.9), WORK + r"\freeze\f_57.png", (1070, 305, 1890, 880), "brain",
                     hl=((0.16, 1.0, NB(567)), (1.0, 1.9, NB(622)), (1.9, 2.8, NB(677)), (3.0, 5.7, (1096, 707, 1852, 813))), zoom=(1.0, 1.1), focus=(0.5, 0.6)), "brain"))
    S.append((Stream(V(24.9), V(26.9), 60.0, 118.0, (954, 0, 1908, 1080), "brain"), "brain"))
    S.append((Freeze(V(26.9), V(28.1), WORK + r"\freeze\f_168.png", (1070, 575, 1880, 805), "brain", hl=((0.1, 1.2, (1096, 650, 1850, 742)),), zoom=(1.0, 1.08)), "brain"))
    S.append((Freeze(V(28.1), V(34.3), WORK + r"\freeze\f_212.png", (1040, 200, 1900, 1075), "brain", blur=BL212,
                     hl=tuple((1.7, 4.7, b) for b in TAGS212) + ((4.9, 6.2, (1136, 322, 1488, 1062)),), zoom=(1.0, 1.04)), "brain"))
    S.append((Freeze(V(34.3), V(35.9), WORK + r"\freeze\f_233.7.png", (1040, 320, 1900, 692), "brain", blur=BL233, hl=((0.1, 1.5, (1076, 340, 1420, 392)),), zoom=(1.0, 1.06)), "brain"))
    S.append((Freeze(V(35.9), V(38.7), WORK + r"\freeze\f_237.9.png", (1040, 250, 1900, 1000), "brain", blur=BL237,
                     hl=((0.0, 1.0, (1134, 532, 1839, 564)), (1.0, 1.75, (1134, 568, 1839, 692)), (1.75, 2.8, (1134, 704, 1839, 825))), zoom=(1.0, 1.04)), "brain"))
    S.append((Freeze(V(38.7), V(40.7), WORK + r"\freeze\f_257.png", (1040, 355, 1900, 975), "brain", hl=((0.15, 2.0, (1081, 425, 1846, 967)),), zoom=(1.0, 1.05)), "brain"))
    S.append((Freeze(V(40.7), V(42.6), WORK + r"\freeze\f_55.png", (0, 600, 954, 985), "normal", blur=BL55, hl=((0.1, 1.9, (20, 880, 925, 985)),), zoom=(1.0, 1.12), focus=(0.5, 0.8)), "normal"))
    return S

# ---------------------------------------------------------------- captions (reel time)
CAPS = []
def add_caps():
    hook = [(0.85 - HOOK_CUT, 2.40 - HOOK_CUT, "Ye hai mera Business Brain."), (2.55 - HOOK_CUT, 3.95 - HOOK_CUT, "Aaj main aapko batane wala hoon,"), (3.95 - HOOK_CUT, 5.3 - HOOK_CUT, "ye kya kar sakta hai.")]
    for a, b, t in hook: CAPS.append((a, b, t))
    segs = [(0.00, 4.71, "Maine ek hi prompt do AI ko diya: DIORIN ke liye is hafte ka creative report."),
            (4.91, 9.88, "Left mein normal AI, right mein mera Business Brain. Normal AI ne report turant bana di."),
            (10.08, 13.23, "Par dekho, khud bol raha hai: Meta ka data mere paas nahi hai,"),
            (13.49, 15.80, "ye sab hypotheses hain. Matlab, andaaze."), (16.06, 16.72, "Ab Brain."),
            (17.09, 19.21, "Ye pehle DIORIN ke apne notes padhta hai:"), (19.36, 21.98, "avatars, purane scripts, ad audit."),
            (22.25, 24.83, "Phir seedha Meta Ads se live data kheenchta hai."), (24.83, 27.99, "Phir report likhta hai, aur seedha Brain mein save kar deta hai."),
            (28.10, 29.52, "Aur har baat par likha hota hai:"), (29.80, 32.76, "ye data se hai, ye notes se, aur ye andaaza hai."),
            (33.04, 34.20, "Kaunsa avatar chal raha hai."), (34.31, 35.56, "Seven creative ideas."), (35.93, 38.43, "Har ek ka hook, script, scene by scene."),
            (38.73, 40.45, "Aur din ke hisaab se production plan."), (40.68, 42.46, "Normal AI andaaza lagata hai."), (42.63, 44.71, "Business Brain aapka business jaanta hai.")]
    import re, math
    for a, b, t in segs:
        raw = [x for x in re.split(r"(?<=[.:,?])\s+", t) if x]; phrases = []
        for x in raw:
            if phrases and len(phrases[-1]) + 1 + len(x) <= 34: phrases[-1] += " " + x
            else: phrases.append(x)
        chunks = []
        for ph in phrases:
            if len(ph) <= 34: chunks.append(ph); continue
            words = ph.split(" "); n = math.ceil(len(ph) / 28); per = len(words) / n
            for i in range(n): chunks.append(" ".join(words[int(round(i * per)):int(round((i + 1) * per))]))
        tot = sum(len(c) for c in chunks); t0 = VO0 + mapv(a)
        for c in chunks:
            d = (mapv(b) - mapv(a)) * len(c) / tot; CAPS.append((t0, t0 + d + (0.1 if c is chunks[-1] else 0.04), c)); t0 += d
add_caps()
CAP_IMG = {}
def cap_for(T):
    for (a, b, t) in CAPS:
        if a - 0.05 <= T <= b:
            if t not in CAP_IMG: CAP_IMG[t] = pill(t, 56, (255, 255, 255), INK, pad=(36, 20), alpha=232, maxw=880)
            op = max(0.0, min(1.0, (T - a + 0.05) / 0.12, (b - T) / 0.1))
            return CAP_IMG[t], op
    return None, 0
CHIP = {"normal": pill("NORMAL AI", 44, (255, 255, 255), INK, pad=(34, 14)), "brain": pill("BUSINESS BRAIN", 44, INK, YEL, pad=(34, 14), alpha=255),
        "left": pill("NORMAL AI", 38, (255, 255, 255), INK, pad=(28, 12)), "right": pill("BUSINESS BRAIN", 38, INK, YEL, pad=(28, 12), alpha=255)}

# ---------------------------------------------------------------- compose
# ---------------------------------------------------------------- v2: grade, zoom, Apple-style background with bees and honeycomb flowers
GRADE = os.environ.get("R3_GRADE", "A")
def _ss(x): return x * x * (3 - 2 * x)
def _look(f, ev=0.0, contrast=0.0, lift=0.0, shoulder=0.82, vib=0.0, sat=0.0, mid_tint=(0, 0, 0), shadow_tint=(0, 0, 0), vignette=0.0):
    """neutral-safe grade: tone curve on luminance only (neutrals stay neutral, no colour speckle), chroma boost only where there is
    colour already and never on skin hue. f BGR uint8."""
    x = np.clip(f.astype(np.float32) / 255.0 * (2.0 ** ev), 0, 1.6)
    Y = 0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2]
    y = np.clip(Y, 0, 1); y = y + contrast * (_ss(y) - y); y = lift + (1 - lift) * y
    over = y > shoulder; y[over] = shoulder + (1 - shoulder) * np.tanh((y[over] - shoulder) / (1 - shoulder))
    y = np.where(Y > 1.0, np.maximum(y, 1.0), y)
    x = x * (y / (Y + 1e-4))[..., None]
    lum = y[..., None]; midw = 4 * lum * (1 - lum); shw = np.clip(1 - lum * 2.2, 0, 1)
    x = np.clip(x + midw * np.array(mid_tint, np.float32) / 255.0 + shw * np.array(shadow_tint, np.float32) / 255.0, 0, 1)
    if vib or sat:
        lab = cv2.cvtColor(x.astype(np.float32), cv2.COLOR_BGR2LAB); a_, b_ = lab[..., 1], lab[..., 2]
        C = np.hypot(a_, b_); ang = np.degrees(np.arctan2(b_, a_)); skin = np.exp(-((ang - 48.0) / 28.0) ** 2)
        k = 1.0 + vib * np.clip((C - 5.0) / 25.0, 0, 1) * (1 - 0.7 * skin) + sat * (1 - 0.5 * skin)
        lab[..., 1], lab[..., 2] = a_ * k, b_ * k; x = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), 0, 1)
    if vignette:
        yy, xx = np.mgrid[0:x.shape[0], 0:x.shape[1]].astype(np.float32); r = np.sqrt(((xx - x.shape[1] / 2) / (x.shape[1] / 2)) ** 2 + ((yy - x.shape[0] / 2) / (x.shape[0] / 2)) ** 2)
        x = x * (1 - vignette * np.clip(r - 0.55, 0, 1)[..., None] ** 1.5)
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)
LOOKS = {   # BGR tints
    "A": dict(ev=0.05, contrast=0.22, lift=0.0, vib=0.35),                                                          # clean natural
    "B": dict(ev=0.05, contrast=0.25, lift=0.025, vib=0.28, mid_tint=(-5, 1, 8), shadow_tint=(3, 0, -2)),           # soft warm, whites stay neutral
    "C": dict(ev=0.15, contrast=0.08, lift=0.04, shoulder=0.72, vib=0.22, sat=-0.04, mid_tint=(2, 0, -1)),            # bright and airy
    "D": dict(ev=0.02, contrast=0.55, lift=0.0, vib=0.5, mid_tint=(-2, 0, 3), shadow_tint=(4, 1, -2), vignette=0.16), # rich contrast
}
def grade(f):
    if GRADE == "N": return f
    return _look(f, **LOOKS[GRADE])

def zoom_img(f, z, cx=0.5, cy=0.5):
    h, w = f.shape[:2]; ww, hh = w / z, h / z
    x0 = min(max(cx * w - ww / 2, 0), w - ww); y0 = min(max(cy * h - hh / 2, 0), h - hh)
    return cv2.warpAffine(f, np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]]), (w, h), flags=cv2.INTER_LINEAR)

def ease_out(u): u = min(max(u, 0.0), 1.0); return 1 - (1 - u) ** 3
def ease_in(u): u = min(max(u, 0.0), 1.0); return u ** 3
def ease_io(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)

def make_bg_apple():
    y = np.linspace(0, 1, H)[:, None, None]
    top = np.array([238, 246, 252], np.float32); bot = np.array([218, 233, 245], np.float32)     # warm white -> soft cream (BGR)
    bg = (top * (1 - y) + bot * y) * np.ones((1, W, 1), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for cx, cy, r, col, a in ((120, 260, 760, (120, 215, 250), 0.34), (980, 1650, 820, (150, 205, 245), 0.28), (900, 700, 520, (255, 255, 255), 0.35)):
        m = (np.clip(1 - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1) ** 2 * a)[..., None]
        bg = bg * (1 - m) + np.array(col, np.float32) * m
    dots = np.zeros((H, W), np.float32)
    for y0 in range(22, H, 40):
        for x0 in range(22, W, 40): cv2.circle(dots, (x0, y0), 2, 1.0, -1, cv2.LINE_AA)
    bg = bg * (1 - 0.30 * dots[..., None]) + np.array([170, 190, 205], np.float32) * 0.30 * dots[..., None]
    return np.clip(bg, 0, 255).astype(np.uint8)
BG = make_bg_apple()

def make_flower(size=900):
    """honeycomb 'flower': 7 rounded hexagons, honey / cream / white, soft emboss. BGRA uint8."""
    R = 150; gap = 14; cols = [(21, 204, 250), (120, 226, 255), (222, 247, 255), (60, 214, 252), (160, 236, 255), (21, 204, 250), (222, 247, 255)]
    cells = [(0, 0)] + [(math.sqrt(3) * (R + gap / 2) * math.cos(math.radians(60 * k + 30)), math.sqrt(3) * (R + gap / 2) * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    img = np.zeros((size, size, 4), np.float32); c0 = size / 2
    for (dx, dy), col in zip(cells, cols):
        m = np.zeros((size, size), np.float32); rr = R - 10
        pts = np.array([(c0 + dx + rr * math.cos(math.radians(60 * k)), c0 + dy + rr * math.sin(math.radians(60 * k))) for k in range(6)], np.int32)
        cv2.fillConvexPoly(m, pts, 1.0, cv2.LINE_AA)
        for (px, py) in pts: cv2.circle(m, (int(px), int(py)), 12, 1.0, -1, cv2.LINE_AA)
        inner = cv2.GaussianBlur(m, (0, 0), 16); shade = 0.78 + 0.22 * np.clip(inner * 1.6, 0, 1) ** 0.6
        hl = np.clip(m - np.roll(np.roll(m, 9, 0), 9, 1), 0, 1) * 0.35
        rgb = np.array(col, np.float32)[None, None, :] * shade[..., None] + 255 * hl[..., None]
        a = cv2.GaussianBlur(m, (0, 0), 1.2)
        for ch in range(3): img[..., ch] = img[..., ch] * (1 - a) + rgb[..., ch] * a
        img[..., 3] = np.maximum(img[..., 3], a * 255)
    return np.clip(img, 0, 255).astype(np.uint8)
FLOWER = make_flower()

def load_bee(name, h=240):
    im = cv2.imread(WORK + rf"\bees\{name}.png", cv2.IMREAD_UNCHANGED)
    return cv2.resize(im, (int(im.shape[1] * h / im.shape[0]), h), interpolation=cv2.INTER_AREA)

def blit_bgra(canvas, sprite, cx, cy, angle=0.0, scale=1.0, opacity=1.0, shadow=0.0):
    sh, sw = sprite.shape[:2]
    M = cv2.getRotationMatrix2D((sw / 2, sh / 2), angle, scale); M[0, 2] += cx - sw / 2; M[1, 2] += cy - sh / 2
    half = int(max(sw, sh) * scale * 0.75) + 6
    x0, y0, x1, y1 = max(int(cx) - half, 0), max(int(cy) - half, 0), min(int(cx) + half, W), min(int(cy) + half, H)
    if x1 <= x0 or y1 <= y0: return
    M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
    out = cv2.warpAffine(sprite, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = (out[..., 3:4].astype(np.float32) / 255.0) * opacity
    roi = canvas[y0:y1, x0:x1].astype(np.float32)
    if shadow > 0:
        sa = cv2.GaussianBlur(a[..., 0], (0, 0), 14)[..., None]
        sh2 = np.zeros_like(sa); sh2[16:, 8:] = sa[:-16, :-8]; sa = sh2
        roi = roi * (1 - shadow * sa)
    canvas[y0:y1, x0:x1] = (roi * (1 - a) + out[..., :3].astype(np.float32) * a).astype(np.uint8)

CORN = {"tl": (-40, 90, -1, -1), "br": (1120, 1840, 1, 1), "tr": (1120, 110, 1, -1), "bl": (-40, 1830, -1, 1)}
FLOWS = []
for k, c in enumerate(["tl", "br", "tr", "bl", "tl", "br", "tr", "bl", "tl", "br"]):
    FLOWS.append((4.6 + k * 5.0, 4.6 + k * 5.0 + 7.6, c, 880 + 40 * (k % 3), (24 if k % 2 == 0 else -28), 40 * k))
BEES = [("seo", 5.0, 14.6, [(0, -190, 150), (1.1, 150, 140), (5.2, 175, 152), (7.0, 160, 138), (9.6, 1320, 40)], 220),
        ("social", 11.0, 21.5, [(0, 1290, 1780), (1.1, 930, 1730), (8.0, 915, 1742), (10.5, -230, 1780)], 230),
        ("marketing", 17.5, 28.5, [(0, 1290, 60), (1.1, 925, 140), (8.5, 940, 152), (11.0, -240, 60)], 220),
        ("calling", 25.0, 35.5, [(0, -230, 1790), (1.1, 150, 1735), (8.5, 168, 1745), (10.5, 1320, 1830)], 225),
        ("shopify", 32.0, 42.5, [(0, -220, 150), (1.1, 140, 138), (8.5, 150, 150), (10.5, 1320, 60)], 230),
        ("queen", 38.0, 49.0, [(0, 1300, 1800), (1.2, 925, 1738), (9.5, 935, 1730), (11.0, -250, 1820)], 240)]
BEE_IMG = {}
def bee_pos(pts, t):
    if t <= pts[0][0]: return pts[0][1], pts[0][2]
    for (ta, xa, ya), (tb, xb, yb) in zip(pts, pts[1:]):
        if ta <= t <= tb:
            u = ease_io((t - ta) / (tb - ta)); return xa + (xb - xa) * u, ya + (yb - ya) * u
    return pts[-1][1], pts[-1][2]

def dashed_rect(canvas, rect, p, color=INK):
    x0, y0, x1, y1 = rect
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; k = ease_out(p)
    x0, x1 = cx + (x0 - cx) * k, cx + (x1 - cx) * k; y0, y1 = cy + (y0 - cy) * k, cy + (y1 - cy) * k
    def dline(a, b):
        n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 14)
        for i in range(0, n, 2):
            p0 = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n); p1 = (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)
            cv2.line(canvas, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), color, 2, cv2.LINE_AA)
    dline((x0, y0), (x1, y0)); dline((x1, y0), (x1, y1)); dline((x1, y1), (x0, y1)); dline((x0, y1), (x0, y0))
    for (px, py) in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        cv2.circle(canvas, (int(px), int(py)), 8, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(canvas, (int(px), int(py)), 8, color, 2, cv2.LINE_AA)
    ax, ay = x1 + 70 * (1 - k) + 4, y1 + 80 * (1 - k) + 4                           # cursor arrow arrives at the bottom-right handle
    arrow = np.array([[0, 0], [0, 34], [9, 26], [16, 42], [23, 39], [16, 24], [28, 24]], np.float32) + np.array([ax, ay], np.float32)
    cv2.fillPoly(canvas, [arrow.astype(np.int32)], (255, 255, 255), cv2.LINE_AA); cv2.polylines(canvas, [arrow.astype(np.int32)], True, INK, 3, cv2.LINE_AA)
    cv2.fillPoly(canvas, [arrow.astype(np.int32)], INK, cv2.LINE_AA)

class Bg:
    def back(self, T):
        c = BG.copy()
        for (t_in, t_out, corner, size, spd, ph) in FLOWS:
            if not (t_in - 0.01 <= T <= t_out): continue
            ax, ay, sx, sy = CORN[corner]
            out = 700 * (1 - ease_out((T - t_in) / 1.2)) + 700 * ease_in((T - (t_out - 0.9)) / 0.9)
            px = ax + sx * out + 26 * math.sin(0.7 * T + ph); py = ay + sy * out + 22 * math.cos(0.55 * T + ph)
            blit_bgra(c, FLOWER, px, py, angle=ph + spd * (T - t_in), scale=size / 900.0, opacity=0.93, shadow=0.18)
        return c
    def front(self, c, T):
        for name, t0, t1, pts, size in BEES:
            if not (t0 <= T <= t1): continue
            if name not in BEE_IMG: BEE_IMG[name] = load_bee(name, size)
            t = T - t0
            for i in range(10, 0, -1):                                              # dotted trail behind the bee
                px, py = bee_pos(pts, max(t - 0.085 * i, 0))
                cv2.circle(c, (int(px), int(py + 6 * math.sin(2 * math.pi * 1.4 * (T - 0.085 * i)))), max(7 - i // 2, 2), (60, 60, 60) if i % 2 == 0 else (21, 204, 250), -1, cv2.LINE_AA)
            x, y = bee_pos(pts, t); y += 11 * math.sin(2 * math.pi * 1.4 * T); ang = 7 * math.sin(2 * math.pi * 0.9 * T + 1.0)
            sc = 1.0 + 0.025 * math.sin(2 * math.pi * 7.0 * T)                         # wing buzz
            blit_bgra(c, BEE_IMG[name], x, y, angle=ang, scale=sc, opacity=1.0, shadow=0.22)

# the booking card shows up in the bee ending at source second 6.75; start the ending so it lands on "Book your free thirty-minute call"
ENDSS = max(0.0, 6.75 - (v2T(MAP["cta_old"] + 1.92) - v2T(44.8)))
# ---------------------------------------------------------------- compose v2
class Reel:
    def __init__(self, rand=False):
        self.rand = rand; self.segs = build_segments(); self.bg = Bg()
        self.person = self.brain_hook = self.brain_end = self.end = None
        self.END_T0 = v2T(44.8); self.T_END = VO0 + MAP['dur'] + 0.9; self.last_hook = None
        self.first_seen = {}
    def full(self, key, T, ss, vf, dur, clip, T0):
        if self.rand: return still(clip, ss + (T - T0), vf)
        if getattr(self, key) is None: setattr(self, key, FF(clip, ss, dur, vf, W, H))
        return getattr(self, key).get(int(round((T - T0) * FPS)))
    def hook_frame(self, T):
        vf = f"fps={FPS},scale={W}:{H}"
        p = self.full("person", T, HOOK_CUT, vf, 5.4, PERSON, 0.0)
        f = grade(p) if p is not None else np.zeros((H, W, 3), np.uint8)
        f = zoom_img(f, 1.0 + 0.07 * ease_io(T / (VO0 - 0.1)), 0.40, 0.54)
        c0, c1 = 1.25 - HOOK_CUT, 2.45 - HOOK_CUT
        if c0 <= T < c1:
            b = self.full("brain_hook", T, 2.6, vf, 1.4, BRAINCLIP, c0)
            if b is not None:
                b = zoom_img(grade(b), 1.0 + 0.07 * (T - c0) / (c1 - c0), 0.5, 0.45)
                a = max(min((T - c0) / 0.08, (c1 - T) / 0.08, 1.0), 0.0); f = cv2.addWeighted(b, a, f, 1 - a, 0)
        self.last_hook = f
        return f
    def panel(self, seg, lay, T, k=None):
        c = self.bg.back(T); v = seg.frame(T, self.rand); ph = v.shape[0]
        cy = 760 if lay == "dual" else (PANEL_CY if ph <= 1030 else 800)
        put_panel(c, v, W // 2, cy); top = cy - ph // 2
        t_loc = T - seg.T0
        if lay == "dual":
            cl, cr = (W // 2 - 250, top - 44), (W // 2 + 250, top - 44)
            blend_rgba(c, CHIP["left"], *cl); blend_rgba(c, CHIP["right"], *cr)
            if t_loc < 1.0 and not self.first_seen.get("dual"): dashed_rect(c, (W // 2 - 430, top - 90, W // 2 + 430, top - 4), t_loc / 0.7)
        else:
            blend_rgba(c, CHIP[lay], W // 2, top - 46)
            h_, w_ = CHIP[lay].shape[:2]
            if t_loc < 0.95 and self.label_changed(seg, lay): dashed_rect(c, (W // 2 - w_ / 2 - 22, top - 46 - h_ / 2 - 14, W // 2 + w_ / 2 + 22, top - 46 + h_ / 2 + 14), t_loc / 0.6)
        self.bg.front(c, T)
        return c
    def label_changed(self, seg, lay):
        i = [s for s, _ in self.segs].index(seg)
        return i == 0 or self.segs[i - 1][1] != lay
    def frame(self, T):
        if T < VO0:
            c = self.hook_frame(T); kind = "hook"
        elif T >= self.END_T0:
            f = self.full("end", T, ENDSS, f"fps={FPS}", 7.5, ENDCARD, self.END_T0); c = f.copy(); kind = "end"
        else:
            kind = None
            for k, (seg, lay) in enumerate(self.segs):
                last = (k == len(self.segs) - 1)
                if seg.T0 <= T < seg.T1 or (last and T >= seg.T0):
                    if last and T >= v2T(42.6):
                        b = self.full("brain_end", T, 3.6, f"fps={FPS},scale={W}:{H}", 2.8, BRAINCLIP, v2T(42.6))
                        c = zoom_img(grade(b), 1.0 + 0.08 * ease_io((T - v2T(42.6)) / (self.END_T0 - v2T(42.6))), 0.5, 0.5)
                        blend_rgba(c, CHIP["brain"], W // 2, 300); kind = "brainfull"
                    else:
                        c = self.panel(seg, lay, T); kind = "panel"
                        if k > 0 and T - seg.T0 < 0.1:
                            pseg, play = self.segs[k - 1]; pc = self.panel(pseg, play, seg.T0 - 1 / FPS)
                            a = (T - seg.T0) / 0.1; c = cv2.addWeighted(c, a, pc, 1 - a, 0)
                        if T - VO0 < 0.12 and self.last_hook is not None:
                            a = (T - VO0) / 0.12; c = cv2.addWeighted(c, a, self.last_hook, 1 - a, 0)
                    break
            if kind is None: c = BG.copy()
        if kind != "end":
            img, op = cap_for(T)
            if img is not None: blend_rgba(c, img, W // 2, HOOK_CAP_Y if kind == "hook" else CAP_Y, op)
        return c

def main():
    mode = sys.argv[1]
    if mode == "test":
        r = Reel(rand=True)
        for t in [float(x) for x in sys.argv[2:]]:
            cv2.imwrite(f"{WORK}\\test_T{t:05.2f}.png", r.frame(t)); print("test frame", t)
        return
    if mode == "gradeclip":
        r = Reel(); n = int(float(sys.argv[2]) * FPS); name = sys.argv[3]
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", sys.argv[4],
                                "-t", str(n / FPS), "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", name], stdin=subprocess.PIPE)
        for i in range(n): enc.stdin.write(r.frame(i / FPS).tobytes())
        enc.stdin.close(); enc.wait(); print("clip", name); return
    r = Reel(); total = r.T_END; n = int(round(total * FPS)); print("duration", round(total, 2), "s")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", WORK + r"\picture2.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(r.frame(i / FPS).tobytes())
        if i % 150 == 0: print("frame", i, "/", n, flush=True)
    enc.stdin.close(); enc.wait(); print("picture done", n, "frames", total, "s")

main()
