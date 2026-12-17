"""R4: opening clip of each reel, retimed so the filmed mouth follows the new voice.
out/<r>/hook.mp4  1080x1920 30 fps, no audio. Also prints a lip check (mouth opening vs voice loudness)."""
import os, sys, glob, subprocess, shutil
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator
from google.protobuf import message_factory, symbol_database
if not hasattr(symbol_database.SymbolDatabase, "GetPrototype"):
    symbol_database.SymbolDatabase.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)
if not hasattr(message_factory.MessageFactory, "GetPrototype"):
    message_factory.MessageFactory.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)
import mediapipe as mp

SP = os.path.dirname(os.path.abspath(__file__))
A3 = r"D:\contain creator\Build with Mehul\Content\A3"
W, H = 1080, 1920
# segments: (voice_t0, voice_t1, [(voice, clip), ...])
SPEC = {
    1: dict(fps=50, zoom=(1.10, 1.17), c=(0.50, 0.47), seg=[(0.0, 3.45, [(0.0, 1.94), (0.06, 2.02), (1.01, 2.96), (1.26, 3.40), (1.93, 4.00), (2.90, 4.76), (3.22, 4.98), (3.45, 5.28)])]),
    2: dict(fps=50, zoom=(1.08, 1.15), c=(0.50, 0.42), seg=[(0.0, 2.78, [(0.0, 0.84), (0.06, 0.90), (0.90, 1.50), (1.28, 1.94), (1.95, 2.50), (2.48, 2.95), (2.78, 3.14)]),
                                                        (2.78, 3.60, [(2.78, 4.66), (3.60, 5.00)])]),
    3: dict(fps=25, zoom=(1.0, 1.08), c=(0.50, 0.42), seg=[(0.0, 3.45, [(0.0, 0.86), (0.06, 0.92), (0.37, 1.10), (0.87, 1.50), (1.38, 2.00), (2.18, 2.60), (2.50, 2.90), (3.11, 3.92), (3.45, 4.34)])]),
    4: dict(fps=25, zoom=(1.0, 1.09), c=(0.50, 0.42), seg=[(0.0, 3.78, [(0.0, 1.50), (0.06, 1.56), (0.37, 1.80), (0.90, 2.26), (1.31, 2.74), (1.55, 3.28), (2.10, 3.92), (2.66, 4.62), (3.22, 4.90), (3.78, 5.36)])]),
}

def look(f, ev=0.05, contrast=0.25, lift=0.02, shoulder=0.84, vib=0.28, mid_tint=(-4, 1, 6), shadow_tint=(2, 0, -2)):
    ss = lambda v: v * v * (3 - 2 * v)
    x = np.clip(f.astype(np.float32) / 255.0 * (2.0 ** ev), 0, 1.6)
    Y = 0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2]
    y = np.clip(Y, 0, 1); y = y + contrast * (ss(y) - y); y = lift + (1 - lift) * y
    over = y > shoulder; y[over] = shoulder + (1 - shoulder) * np.tanh((y[over] - shoulder) / (1 - shoulder))
    y = np.where(Y > 1.0, np.maximum(y, 1.0), y)
    x = x * (y / (Y + 1e-4))[..., None]
    lum = y[..., None]; midw = 4 * lum * (1 - lum); shw = np.clip(1 - lum * 2.2, 0, 1)
    x = np.clip(x + midw * np.array(mid_tint, np.float32) / 255.0 + shw * np.array(shadow_tint, np.float32) / 255.0, 0, 1)
    lab = cv2.cvtColor(x.astype(np.float32), cv2.COLOR_BGR2LAB); a_, b_ = lab[..., 1], lab[..., 2]
    C = np.hypot(a_, b_); ang = np.degrees(np.arctan2(b_, a_)); skin = np.exp(-((ang - 48.0) / 28.0) ** 2)
    k = 1.0 + vib * np.clip((C - 5.0) / 25.0, 0, 1) * (1 - 0.7 * skin)
    lab[..., 1], lab[..., 2] = a_ * k, b_ * k
    x = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), 0, 1)
    return (x * 255 + 0.5).astype(np.uint8)

def dtw_map(r, v0, v1, anchors):
    """voice time -> clip time, from matching the sound of the new voice to the sound actually recorded (MFCC DTW)"""
    import librosa, wave
    def wav(path, sr=16000):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32)
    va, ca = zip(*anchors)
    inner = [(v, c) for v, c in anchors if v > v0 and v < v1]
    vs, cs = max(v0, 0.05), float(np.interp(max(v0, 0.05), va, ca))
    ve, ce = v1, float(ca[-1])
    a = wav(f"{SP}/out/{r}/vo.wav")[int(vs * 16000):int(ve * 16000)]
    b = wav(f"{SP}/a3/{r}.wav")[int(cs * 16000):int(ce * 16000)]
    def feat(x):
        m = librosa.feature.mfcc(y=x.copy(), sr=16000, n_mfcc=13, n_fft=400, hop_length=160)
        e = librosa.feature.rms(y=x.copy(), frame_length=400, hop_length=160)[0]
        e = 20 * np.log10(e + 1e-5); e = np.clip((e - np.percentile(e, 95)) / 30 + 1, 0, 1)
        m = m[1:]; m = (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)
        return np.vstack([m / 3.5, e[None, :] * 3.0])
    A, B = feat(a), feat(b)
    ta, tb = np.arange(A.shape[1]) * 0.01 + vs, np.arange(B.shape[1]) * 0.01 + cs
    C = np.sqrt(((A[:, :, None] - B[:, None, :]) ** 2).sum(0))
    prior = np.interp(ta, va, ca)                         # word anchors keep the path honest
    C = C + 6.0 * np.clip(np.abs(tb[None, :] - prior[:, None]) - 0.12, 0, None)
    D, wp = librosa.sequence.dtw(C=C, step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_add=np.array([0, 0.3, 0.3]))
    wp = wp[::-1]
    out = np.interp(np.arange(len(ta)), wp[:, 0], tb[wp[:, 1]])
    k = 9; out = np.convolve(np.pad(out, k // 2, mode="edge"), np.ones(k) / k, mode="valid")
    out = np.maximum.accumulate(out)
    drift = np.abs(out - prior)
    print(f"   reel {r} sound-match: mean shift from word anchors {drift.mean()*1000:.0f} ms, max {drift.max()*1000:.0f} ms")
    head_v, head_c = [v0], [float(np.interp(v0, va, ca))]
    xs = np.concatenate([head_v, ta[ta > v0 + 0.02]]); ys = np.concatenate([head_c, out[ta > v0 + 0.02]])
    return lambda t: float(np.interp(t, xs, ys))

def extract(r, t0, t1, fps):
    d = f"{SP}/out/{r}/src_{int(t0*100):04d}"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    vf = (f"fps={fps},scale=1440:-2,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
          "zscale=t=bt709:m=bt709:r=tv,format=yuv444p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-i", os.path.join(A3, f"{r}.MOV"), "-t", f"{t1-t0:.3f}",
                    "-map", "0:v:0", "-vf", vf, "-q:v", "2", "-pix_fmt", "yuvj444p", f"{d}/%05d.jpg"], check=True)
    return d, sorted(glob.glob(d + "/*.jpg"))

seg_model = None
def person_mask(f):
    global seg_model
    if seg_model is None:
        seg_model = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
    m = seg_model.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).segmentation_mask
    m = np.clip((m - 0.35) / 0.4, 0, 1)
    return cv2.GaussianBlur(m, (0, 0), 2.0)

def zoom_img(f, z, c):
    h, w = f.shape[:2]                       # source is 1440x2560
    cw, ch = w / z, h / z
    x0 = min(max(c[0] * w - cw / 2, 0), w - cw); y0 = min(max(c[1] * h - ch / 2, 0), h - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_AREA if cw < W else cv2.INTER_CUBIC), M

# ---- rupee coins for reel 2 (behind the speaker)
from PIL import Image, ImageDraw, ImageFont
def coin(sz):
    im = Image.new("RGBA", (sz * 3, sz * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = sz * 3
    d.ellipse([2, 2, s - 3, s - 3], fill=(214, 160, 10, 255)); d.ellipse([s * .06, s * .04, s * .94, s * .9], fill=(250, 204, 21, 255))
    d.ellipse([s * .18, s * .16, s * .82, s * .8], outline=(255, 232, 130, 255), width=max(2, s // 22))
    font = ImageFont.truetype(r"C:\Windows\Fonts\Nirmala.ttc", int(s * .48))
    d.text((s / 2, s * .48), "₹", font=font, anchor="mm", fill=(120, 80, 0, 255))
    return np.array(im.resize((sz, sz), Image.LANCZOS))
rng = np.random.default_rng(7)
COINS = [(float(rng.uniform(20, 1060)), float(rng.uniform(-3200, 700)), float(rng.uniform(620, 1050)), int(rng.integers(70, 130)),
          float(rng.uniform(-240, 240)), float(rng.uniform(0, 6.28))) for _ in range(95)]
CART = {}
def draw_coins(canvas, t):
    for x, y0, v, sz, spin, ph in COINS:
        y = y0 + v * t
        if y < -sz or y > H: continue
        if sz not in CART: CART[sz] = coin(sz)
        c = CART[sz]
        sq = max(0.18, abs(np.cos(t * spin / 40 + ph)))
        cw = max(4, int(sz * sq)); cc = cv2.resize(c, (cw, sz), interpolation=cv2.INTER_AREA)
        x0, yy = int(x - cw / 2), int(y)
        xa, ya, xb, yb = max(x0, 0), max(yy, 0), min(x0 + cw, W), min(yy + sz, H)
        if xb <= xa or yb <= ya: continue
        sub = cc[ya - yy:yb - yy, xa - x0:xb - x0]
        a = sub[..., 3:4].astype(np.float32) / 255
        canvas[ya:yb, xa:xb] = (canvas[ya:yb, xa:xb] * (1 - a) + sub[..., 2::-1] * a).astype(np.uint8)

face_mesh = mp.solutions.face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1, min_detection_confidence=0.4)
def mouth_open(f):
    res = face_mesh.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    if not res.multi_face_landmarks: return np.nan
    p = res.multi_face_landmarks[0].landmark
    d = lambda a, b: np.hypot((p[a].x - p[b].x) * W, (p[a].y - p[b].y) * H)
    return d(13, 14) / (d(61, 291) + 1e-6)

def build(r):
    s = SPEC[r]
    os.makedirs(f"{SP}/out/{r}", exist_ok=True)
    segs = []
    for (v0, v1, anchors) in s["seg"]:
        va, ca = zip(*anchors)
        fn = PchipInterpolator(va, ca) if (r == 2 and v0 > 1) else dtw_map(r, v0, v1, anchors)
        lo = float(min(ca)) - 0.05; hi = float(max(ca)) + 0.15
        d, files = extract(r, lo, hi, s["fps"])
        segs.append((v0, v1, fn, lo, files))
    T = s["seg"][-1][1]
    n = int(round(T * 30))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart",
                            f"{SP}/out/{r}/hook.mp4"], stdin=subprocess.PIPE)
    mouths, cache = [], {}
    for i in range(n):
        t = i / 30
        for v0, v1, fn, lo, files in segs:
            if v0 <= t < v1 or (t >= v1 and v1 == T): break
        ct = float(fn(t))
        k = int(np.clip(round((ct - lo) * s["fps"]), 0, len(files) - 1))
        src = cv2.imread(files[k])
        z = s["zoom"][0] + (s["zoom"][1] - s["zoom"][0]) * (t / T)
        if r == 2 and t >= 2.78: z = 1.34 + 0.05 * (t - 2.78)          # punch in on the head-in-hands
        img, M = zoom_img(src, z, s["c"] if not (r == 2 and t >= 2.78) else (0.5, 0.40))
        img = look(img)
        if r == 3:                                                      # blur the camera screen behind, never the speaker
            # TV box measured on the 540x960 preview (350..500, 358..466) -> 1440x2560 source
            p0 = M @ np.array([350 * 1440 / 540, 356 * 1440 / 540, 1]); p1 = M @ np.array([500 * 1440 / 540, 470 * 1440 / 540, 1])
            x0, y0 = max(0, int(p0[0])), max(0, int(p0[1])); x1, y1 = min(W, int(p1[0])), min(H, int(p1[1]))
            box = np.zeros((H, W), np.float32); box[y0:y1, x0:x1] = 1; box = cv2.GaussianBlur(box, (0, 0), 4)
            keep = person_mask(img)
            a = (box * (1 - keep))[..., None]
            small = cv2.resize(cv2.resize(img, (W // 40, H // 40), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_LINEAR)
            small = cv2.GaussianBlur(small, (0, 0), 9)
            img = (img * (1 - a) + small * a).astype(np.uint8)
        if r == 2 and t < 2.78:
            bg = img.copy(); draw_coins(bg, t + 0.55)
            keep = person_mask(img)[..., None]
            img = (bg * (1 - keep) + img * keep).astype(np.uint8)
        mouths.append(mouth_open(img))
        enc.stdin.write(img.tobytes())
    enc.stdin.close(); enc.wait()
    for d in glob.glob(f"{SP}/out/{r}/src_*"): shutil.rmtree(d, ignore_errors=True)
    # lip check: mouth opening vs voice loudness
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{SP}/out/{r}/vo.wav", "-t", f"{T}", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    env = np.array([np.sqrt(np.mean(a[int(i * 16000 / 30):int((i + 1) * 16000 / 30)] ** 2) + 1e-12) for i in range(n)])
    m = np.array(mouths, np.float64); ok = ~np.isnan(m)
    if r == 2: ok &= np.arange(n) / 30 < 2.78
    best = max((np.corrcoef(np.roll(m[ok], -lag), env[ok])[0, 1], lag) for lag in range(-6, 7))
    print(f"reel {r}: {n} frames, face found {ok.sum()}, mouth/voice correlation {np.corrcoef(m[ok], env[ok])[0,1]:.2f} (best {best[0]:.2f} at {best[1]} frames)")

for r in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
    build(r)
