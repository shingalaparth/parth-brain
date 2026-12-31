import json, subprocess, wave, sys
import numpy as np
from scipy.signal import stft, istft
from scipy.ndimage import gaussian_filter1d
R3 = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3"
W = R3 + r"\work\voice"
SR = 48000
S = 0.60   # 60% clean, Parth's pick for this voice (2026-12-13)

def ff(args): subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, check=True)
def decode(path, sr=SR, stream="0:a:0"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", stream, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32)
def wr(p, a):
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1)

def dereverb(x, s, rt60=0.55, floor=0.12, N=1024, HOP=256):
    _, _, X = stft(x, SR, nperseg=N, noverlap=N - HOP)
    Pw = np.abs(X) ** 2
    noise = np.percentile(Pw, 12, axis=1, keepdims=True) * 2.0
    D = 8; alpha = np.exp(-2 * (3 * np.log(10) / rt60) * D * HOP / SR)
    Ps = Pw.copy()
    for t in range(1, Pw.shape[1]): Ps[:, t] = 0.6 * Ps[:, t - 1] + 0.4 * Pw[:, t]
    late = np.zeros_like(Pw); late[:, D:] = alpha * Ps[:, :-D] * 1.4
    bad = late + noise + 1e-12
    G = np.ones_like(Pw); prev = np.zeros(Pw.shape[0])
    for t in range(Pw.shape[1]):
        post = Pw[:, t] / bad[:, t]
        xi = 0.9 * prev / bad[:, t] + 0.1 * np.maximum(post - 1, 0)
        g = np.maximum(xi / (1 + xi), floor); G[:, t] = g; prev = (g ** 2) * Pw[:, t]
    G[1:-1] = 0.25 * G[:-2] + 0.5 * G[1:-1] + 0.25 * G[2:]
    _, y = istft(X * (1 - s * (1 - G)), SR, nperseg=N, noverlap=N - HOP)
    return np.clip(y[:len(x)], -1, 1).astype(np.float32)
def mixv(a, b, s): return a + (b - a) * s
def chain(s):
    e = lambda f, q, g: f"equalizer=f={f}:t=q:w={q}:g={g:.2f}"
    parts = [f"highpass=f={mixv(90, 75, s):.0f}", e(170, 1, mixv(0, 1.5, s)), e(340, 1.1, mixv(-1.5, -3, s)),
             e(3200, 1.1, mixv(2.5, 1.5, s)), f"highshelf=f=9000:g={s:.2f}", "lowpass=f=12500",
             f"deesser=i={mixv(0.0, 0.35, s):.2f}:m=0.5:f=0.55",
             f"agate=threshold=0.012:ratio={1 + 1.2 * s:.2f}:range={mixv(0.5, 0.12, s):.2f}:attack=4:release=110",
             f"acompressor=threshold=-20dB:ratio={1 + 1.2 * s:.2f}:attack=10:release=140:makeup=1", "aresample=48000"]
    return ",".join(parts)
def clean(path, tag, target=-19.0):
    x = dereverb(decode(path), S)
    wr(f"{W}\\_in_{tag}.wav", x)
    ff(["-i", f"{W}\\_in_{tag}.wav", "-af", chain(S), "-ac", "1", "-ar", str(SR), f"{W}\\_out_{tag}.wav"])
    v = rd(f"{W}\\_out_{tag}.wav")
    h = int(0.05 * SR); r = np.sqrt(np.convolve(v ** 2, np.ones(h) / h, "same"))
    voiced = r > r.max() * 0.08
    lvl = 20 * np.log10(np.sqrt(np.mean(v[voiced] ** 2)) + 1e-9)
    return v * 10 ** ((target - lvl) / 20)

def env(a, sr=SR, hop_s=0.01):
    hop = int(sr * hop_s); n = len(a) // hop
    e = np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)); e = 20 * np.log10(e + 1e-5)
    e = np.clip(e - (e.max() - 45), 0, None)
    return gaussian_filter1d(e, 3)

# ---------- 1. hook: fit Mehul's voice to the real clip's speech rhythm ----------
orig = env(decode(R3 + r"\IMG_3457.MOV", 16000), 16000)
hk = clean(W + r"\hook_A.mp3", "hookA")
th = env(hk)
def fit(tw, ow, tempos=np.arange(0.94, 1.16, 0.01), shifts=np.arange(-0.12, 0.121, 0.01)):
    # tts window tw=(a,b) seconds, orig window ow=(a,b); map tts time tau -> orig time ow0 + sh + (tau-tw0)/r
    best = (-9, None, None)
    for r in tempos:
        for sh in shifts:
            taus = np.arange(tw[0], min(tw[1], len(th) / 100 - 0.02), 0.01)
            tt = ow[0] + sh + (taus - tw[0]) / r
            ok = (tt >= 0) & (tt < len(orig) / 100 - 0.01)
            if ok.sum() < 20: continue
            eo = orig[(tt[ok] * 100).astype(int)]; et = th[(taus[ok] * 100).astype(int)]
            c = np.corrcoef(eo, et)[0, 1]
            if c > best[0]: best = (c, r, sh)
    return best
c1 = fit((0.0, 1.85), (0.83, 2.42)); c2 = fit((1.97, 4.94), (2.53, 5.32))
print("C1 corr %.3f tempo %.2f shift %+.2f" % c1); print("C2 corr %.3f tempo %.2f shift %+.2f" % c2)
def place(canvas, x, tw, ow0, r, sh):
    a, b = int(tw[0] * SR), int(tw[1] * SR)
    seg = x[a:b].copy()
    f = int(0.015 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    wr(f"{W}\\_seg.wav", seg)
    ff(["-i", f"{W}\\_seg.wav", "-af", f"atempo={r:.3f}", f"{W}\\_seg_t.wav"])
    s2 = rd(f"{W}\\_seg_t.wav"); i0 = int((ow0 + sh) * SR)
    canvas[i0:i0 + len(s2)] += s2[:len(canvas) - i0]
canvas = np.zeros(int(6.3 * SR), np.float32)
place(canvas, hk, (0.0, 1.85), 0.83, c1[1], c1[2]); place(canvas, hk, (1.97, 4.95), 2.53, c2[1], c2[2])
wr(W + r"\hook_fit.wav", canvas)
fe = env(canvas); n = min(len(fe), len(orig)); print("overall envelope corr fitted vs real: %.3f" % np.corrcoef(fe[:n], orig[:n])[0, 1])
json.dump({"c1": c1, "c2": c2}, open(W + r"\hook_fit.json", "w"))

# ---------- 2. voiceover: clean, then shorten long pauses ----------
vo = clean(W + r"\vo_B.mp3", "voB")
e = env(vo); hop = int(SR * 0.01)
thr = 6.0   # dB above floor in the 45 dB window
quiet = e < thr
cuts = []; i = 0; n = len(e)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * 0.01 >= 0.24 and i > 20 and j < n - 20: cuts.append((i, j))
        i = j
    else: i += 1
keep = 0.15; out = []; mp = []; pos = 0; removed_max = -99; outlen = 0.0
segs = []; last = 0
for (i, j) in cuts:
    a = i * hop + int(keep / 2 * SR); b = j * hop - int(keep / 2 * SR)
    if b > a:
        rem = vo[a:b]; removed_max = max(removed_max, 20 * np.log10(np.abs(rem).max() + 1e-9))
        segs.append((last, a)); last = b; mp.append((a / SR, (b - a) / SR))
segs.append((last, len(vo)))
F = int(0.012 * SR); parts = []
for (a, b) in segs:
    s = vo[a:b].copy(); s[:F] *= np.linspace(0, 1, F); s[-F:] *= np.linspace(1, 0, F); parts.append(s)
tight = np.concatenate(parts)
# trim leading/trailing silence
act = np.where(env(tight) > thr)[0]; t0 = max(0, act[0] * hop - int(0.03 * SR)); t1 = min(len(tight), (act[-1] + 1) * hop + int(0.15 * SR))
tight = tight[t0:t1]
wr(W + r"\vo_clean.wav", tight)
print("VO: %.2f s -> %.2f s; %d pauses shortened; loudest removed sample %.1f dBFS (speech peak %.1f dBFS)" % (len(vo) / SR, len(tight) / SR, len(mp), removed_max, 20 * np.log10(np.abs(vo).max())))
# time map: old time (s) -> new time (s)
def newt(t):
    shift = 0.0
    for (a, dur) in mp:
        if t >= a + dur: shift += dur
        elif t > a: shift += (t - a)
    return t - shift - t0 / SR
json.dump({"cuts": mp, "lead": t0 / SR, "dur": len(tight) / SR}, open(W + r"\vo_map.json", "w"))
segs_old = [(0.0, 4.92), (5.4, 10.62), (11.08, 14.42), (14.68, 17.08), (17.56, 18.22), (18.78, 20.9), (21.26, 23.88), (24.3, 26.88), (26.88, 30.2), (30.46, 31.88), (32.16, 35.12), (35.4, 36.56), (36.9, 38.12), (38.62, 41.12), (41.42, 43.14), (43.54, 45.32), (45.64, 47.72), (48.02, 49.18), (49.64, 51.52), (52.2, 53.32)]
print("new times of whisper segments:"); print([(round(newt(a), 2), round(newt(b), 2)) for a, b in segs_old])
