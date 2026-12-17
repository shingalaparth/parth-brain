# ---------------------------------------------------------------- v2: grade, zoom, Apple-style background with bees and honeycomb flowers
def grade(f):
    """small, warm colour correction for the on-camera clip (Parth 2026-12-15: 'a little bit of colour correction at the start')"""
    x = f.astype(np.float32) / 255.0
    x = np.clip(x * 1.03 + 0.012, 0, 1)
    x = x - 0.20 * np.sin(2 * np.pi * x) / (2 * np.pi)
    x[..., 2] *= 1.025; x[..., 0] *= 0.975
    hsv = cv2.cvtColor((np.clip(x, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.10, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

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
        sa = np.roll(np.roll(sa, 16, 0), 8, 1) if sa.ndim == 3 else sa
        roi = roi * (1 - shadow * sa)
    canvas[y0:y1, x0:x1] = (roi * (1 - a) + out[..., :3].astype(np.float32) * a).astype(np.uint8)

CORN = {"tl": (-40, 90, -1, -1), "br": (1120, 1840, 1, 1), "tr": (1120, 110, 1, -1), "bl": (-40, 1830, -1, 1)}
FLOWS = []
for k, c in enumerate(["tl", "br", "tr", "bl", "tl", "br", "tr", "bl", "tl", "br"]):
    FLOWS.append((4.6 + k * 5.0, 4.6 + k * 5.0 + 7.6, c, 880 + 40 * (k % 3), (24 if k % 2 == 0 else -28), 40 * k))
BEES = [("seo", 5.0, 14.6, [(0, -190, 215), (1.1, 150, 218), (5.2, 175, 232), (7.0, 160, 214), (9.6, 1320, 150)], 220),
        ("social", 11.0, 21.5, [(0, 1290, 1740), (1.1, 930, 1700), (8.0, 915, 1712), (10.5, -230, 1650)], 230),
        ("marketing", 17.5, 28.5, [(0, 1290, 150), (1.1, 925, 205), (8.5, 940, 222), (11.0, -240, 290)], 220),
        ("calling", 25.0, 35.5, [(0, -230, 1730), (1.1, 150, 1695), (8.5, 168, 1708), (10.5, 1320, 1790)], 225),
        ("shopify", 32.0, 42.5, [(0, -220, 220), (1.1, 140, 205), (8.5, 150, 224), (10.5, 1320, 300)], 230),
        ("queen", 38.0, 49.0, [(0, 1300, 1690), (1.2, 925, 1715), (9.5, 935, 1700), (11.0, -250, 1600)], 240)]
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

# ---------------------------------------------------------------- compose v2
class Reel:
    def __init__(self, rand=False):
        self.rand = rand; self.segs = build_segments(); self.bg = Bg()
        self.person = self.brain_hook = self.brain_end = self.end = None
        self.END_T0 = v2T(44.8); self.T_END = v2T(51.2); self.last_hook = None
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
        cy = 760 if lay == "dual" else (PANEL_CY if ph <= 1030 else 790)
        put_panel(c, v, W // 2, cy); top = cy - ph // 2
        t_loc = T - seg.T0
        if lay == "dual":
            cl, cr = (W // 2 - 250, top - 8), (W // 2 + 250, top - 8)
            blend_rgba(c, CHIP["left"], *cl); blend_rgba(c, CHIP["right"], *cr)
            if t_loc < 1.0 and not self.first_seen.get("dual"): dashed_rect(c, (W // 2 - 430, top - 48, W // 2 + 430, top + 30), t_loc / 0.7)
        else:
            blend_rgba(c, CHIP[lay], W // 2, top - 8)
            h_, w_ = CHIP[lay].shape[:2]
            if t_loc < 0.95 and self.label_changed(seg, lay): dashed_rect(c, (W // 2 - w_ / 2 - 22, top - 8 - h_ / 2 - 14, W // 2 + w_ / 2 + 22, top - 8 + h_ / 2 + 14), t_loc / 0.6)
        self.bg.front(c, T)
        return c
    def label_changed(self, seg, lay):
        i = [s for s, _ in self.segs].index(seg)
        return i == 0 or self.segs[i - 1][1] != lay
    def frame(self, T):
        if T < VO0:
            c = self.hook_frame(T); kind = "hook"
        elif T >= self.END_T0:
            f = self.full("end", T, 5.4, f"fps={FPS}", 6.8, ENDCARD, self.END_T0); c = f.copy(); kind = "end"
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
    r = Reel(); total = r.T_END; n = int(round(total * FPS)); print("duration", round(total, 2), "s")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", WORK + r"\picture2.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(r.frame(i / FPS).tobytes())
        if i % 150 == 0: print("frame", i, "/", n, flush=True)
    enc.stdin.close(); enc.wait(); print("picture done", n, "frames", total, "s")

main()
