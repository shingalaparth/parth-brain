"""R3 reel build: hook on camera (Mehul voice, fitted to the real clip) + two-AI screen recording with all numbers blurred.
Usage:  python r3_build.py test T1 T2 ...    -> PNG frames at those reel times (for checking)
        python r3_build.py render             -> full reel (picture only, then muxed with audio.wav)
All sources are in the R3 folder; nothing here reads or writes the brain. Coordinates of the screen recording are
full-frame (1908x1080, left pane x 0-953, right pane x 954-1907)."""
import json, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

R3 = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3"
WORK = R3 + r"\work"; OUT = R3 + r"\out"
SCREEN = R3 + r"\Screen Recording 2026-12-15 123132.mp4"
PERSON = R3 + r"\IMG_3457.MOV"; BRAINCLIP = R3 + r"\IMG_3445.MOV"; ENDCARD = WORK + r"\end_r1.mp4"
W, H, FPS = 1080, 1920, 30
VO0 = 5.5                                    # reel time where the voiceover starts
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
def v2T(v): return VO0 + v

class Stream:
    """screen-recording time-lapse segment: source window (src0,src1) shown over reel time T0..T1"""
    def __init__(self, T0, T1, src0, src1, crop, label, pw=1000, hl=(), blur_until=None):
        self.T0, self.T1, self.src0, self.src1, self.crop, self.label, self.pw, self.hl, self.blur_until = T0, T1, src0, src1, crop, label, pw, hl, blur_until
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
        v, sc, off = view_of(img, (0, 0, self.cw, self.ch), self.pw)
        for (a, b, box) in self.hl:
            s = max(0.0, min(1.0, (T - self.T0 - a) / 0.15, (b - (T - self.T0)) / 0.15))
            draw_hl(v, (box[0] - self.crop[0], box[1] - self.crop[1], box[2] - self.crop[0], box[3] - self.crop[1]), sc, (0, 0), s)
        return v

class Freeze:
    def __init__(self, T0, T1, png, crop, label, blur=(), hl=(), zoom=(1.0, 1.06), focus=(0.5, 0.5), pw=1000):
        self.T0, self.T1, self.label, self.hl, self.zoom, self.focus, self.pw, self.crop = T0, T1, label, hl, zoom, focus, pw, crop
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
    hook = [(0.85, 2.40, "Ye hai mera Business Brain."), (2.55, 3.95, "Aaj main aapko batane wala hoon,"), (3.95, 5.3, "ye kya kar sakta hai.")]
    for a, b, t in hook: CAPS.append((a, b, t))
    segs = [(0.00, 4.71, "Maine ek hi prompt do AI ko diya: DIORIN ke liye is hafte ka creative report."),
            (4.91, 9.88, "Left mein normal AI, right mein mera Business Brain. Normal AI ne report turant bana di."),
            (10.08, 13.23, "Par dekho, khud bol raha hai: Meta ka data mere paas nahi hai,"),
            (13.49, 15.80, "ye sab hypotheses hain. Matlab, andaaze."), (16.06, 16.72, "Ab Brain."),
            (17.09, 19.21, "Ye pehle DIORIN ke apne notes padhta hai:"), (19.36, 21.98, "avatars, purane scripts, ad audit."),
            (22.25, 24.83, "Phir seedha Meta Ads se live data kheenchta hai."), (24.83, 27.99, "Phir report likhta hai, aur seedha Brain mein save kar deta hai."),
            (28.10, 29.52, "Aur har baat par likha hota hai:"), (29.80, 32.76, "ye data se hai, ye notes se, aur ye andaaza hai."),
            (33.04, 34.20, "Kaunsa avatar chal raha hai."), (34.31, 35.53, "Saat creative ideas."), (35.93, 38.43, "Har ek ka hook, script, scene by scene."),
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
        tot = sum(len(c) for c in chunks); t0 = VO0 + a
        for c in chunks:
            d = (b - a) * len(c) / tot; CAPS.append((t0, t0 + d + (0.1 if c is chunks[-1] else 0.04), c)); t0 += d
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
class Reel:
    def __init__(self, rand=False):
        self.rand = rand; self.segs = build_segments(); self.rand = rand
        self.person = None; self.brain_hook = None; self.brain_end = None; self.end = None
        self.END_T0 = v2T(44.8); self.T_END = v2T(51.2)
    def full(self, key, T, ss, vf, dur, clip, T0):
        if self.rand: return still(clip, ss + (T - T0), vf)
        if getattr(self, key) is None: setattr(self, key, FF(clip, ss, dur, vf, W, H))
        return getattr(self, key).get(int(round((T - T0) * FPS)))
    def base(self, T):
        V = lambda x: x
        if T < VO0:                                              # hook on camera, brain clip over "mera business brain"
            if 1.25 <= T < 2.45:
                f = self.full("brain_hook", T, 2.6, f"fps={FPS},scale={W}:{H}", 1.4, BRAINCLIP, 1.25)
                if not self.rand: self.full("person", T, 0.0, f"fps={FPS},scale={W}:{H}", 5.8, PERSON, 0.0)   # keep the picture reader in step
                if f is None: f = np.zeros((H, W, 3), np.uint8)
                a = min((T - 1.25) / 0.08, (2.45 - T) / 0.08, 1.0)
                if a < 1.0:
                    p = self.full("person", T, 0.0, f"fps={FPS},scale={W}:{H}", 5.8, PERSON, 0.0)
                    f = cv2.addWeighted(f, max(a, 0), p, 1 - max(a, 0), 0)
                return f.copy(), None
            f = self.full("person", T, 0.0, f"fps={FPS},scale={W}:{H}", 5.8, PERSON, 0.0)
            return f.copy(), None
        if T >= self.END_T0:
            f = self.full("end", T, 5.4, f"fps={FPS}", 6.8, ENDCARD, self.END_T0)
            return f.copy(), "end"
        for k, (seg, lay) in enumerate(self.segs):
            if seg.T0 <= T < seg.T1 or (k == len(self.segs) - 1 and T < self.END_T0 and T >= seg.T0):
                if k == len(self.segs) - 1 and T >= v2T(42.6):  # brain clip, closing line
                    f = self.full("brain_end", T, 3.6, f"fps={FPS},scale={W}:{H}", 2.4, BRAINCLIP, v2T(42.6))
                    return f.copy(), "brainfull"
                return (seg, lay), "panel"
        return None, None
    def panel(self, seg, lay, T):
        c = BG.copy(); v = seg.frame(T, self.rand)
        ph = v.shape[0]; cy = 880 if ph <= 1000 else 900
        put_panel(c, v, W // 2, cy)
        top = cy - ph // 2
        if lay == "dual":
            blend_rgba(c, CHIP["left"], W // 2 - 250, top - 52); blend_rgba(c, CHIP["right"], W // 2 + 250, top - 52)
        else:
            blend_rgba(c, CHIP[lay], W // 2, top - 58)
        return c
    def frame(self, T):
        b, kind = self.base(T)
        if kind == "panel":
            seg, lay = b
            c = self.panel(seg, lay, T)
            # dissolve at the start of a panel segment
            k = [s for s, _ in self.segs].index(seg)
            if k > 0 and T - seg.T0 < 0.1:
                pseg, play = self.segs[k - 1]; pc = self.panel(pseg, play, seg.T0 - 1 / FPS)
                a = (T - seg.T0) / 0.1; c = cv2.addWeighted(c, a, pc, 1 - a, 0)
            elif k == 0 and T - seg.T0 < 0.1:
                pass
        elif kind == "brainfull":
            c = b; blend_rgba(c, CHIP["brain"], W // 2, 230)
        else:
            c = b if b is not None else BG.copy()
        # panel segment right after the hook: short dissolve from the last hook frame
        if kind == "panel" and T - VO0 < 0.12:
            hf = self.full("person", VO0 - 1 / FPS, 0.0, f"fps={FPS},scale={W}:{H}", 5.8, PERSON, 0.0)
            a = (T - VO0) / 0.12; c = cv2.addWeighted(c, a, hf, 1 - a, 0)
        if kind != "end":
            img, op = cap_for(T)
            if img is not None:
                ycap = 1660 if kind in ("panel", "brainfull") else 1560
                blend_rgba(c, img, W // 2, ycap, op)
        return c

def main():
    mode = sys.argv[1]
    if mode == "test":
        r = Reel(rand=True)
        for t in [float(x) for x in sys.argv[2:]]:
            cv2.imwrite(f"{WORK}\\test_T{t:05.2f}.png", r.frame(t)); print("test frame", t)
        return
    r = Reel(); total = r.T_END; n = int(round(total * FPS))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", WORK + r"\picture.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(r.frame(i / FPS).tobytes())
        if i % 150 == 0: print("frame", i, "/", n, flush=True)
    enc.stdin.close(); enc.wait(); print("picture done", n, "frames", total, "s")

main()
