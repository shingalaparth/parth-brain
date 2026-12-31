import json, subprocess, wave
import numpy as np
from scipy.ndimage import gaussian_filter1d
W = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3\work\voice"
SR = 48000; TEMPO = 1.06
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1)
def wr(p, a):
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def env(a, hop_s=0.01):
    hop = int(SR * hop_s); n = len(a) // hop
    e = 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-5)
    return gaussian_filter1d(np.clip(e - (e.max() - 45), 0, None), 2)
vo = rd(W + r"\vo_clean.wav"); e = env(vo); hop = int(SR * 0.01)
thr = 7.0; quiet = e < thr
runs = []; i = 0; n = len(e)
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * 0.01 >= 0.12 and i > 15 and j < n - 15: runs.append((i, j))
        i = j
    else: i += 1
KEEP = 0.07
cuts = []; segs = []; last = 0; removed_max = -99
for (i, j) in runs:
    a = i * hop + int(KEEP / 2 * SR); b = j * hop - int(KEEP / 2 * SR)
    if b - a > int(0.01 * SR):
        removed_max = max(removed_max, 20 * np.log10(np.abs(vo[a:b]).max() + 1e-9)); segs.append((last, a)); last = b; cuts.append((a / SR, (b - a) / SR))
segs.append((last, len(vo)))
F = int(0.008 * SR); parts = []
for (a, b) in segs:
    s = vo[a:b].copy(); s[:F] *= np.linspace(0, 1, F); s[-F:] *= np.linspace(1, 0, F); parts.append(s)
tight = np.concatenate(parts); wr(W + r"\_v2_pre.wav", tight)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", W + r"\_v2_pre.wav", "-af", f"atempo={TEMPO}", W + r"\_v2_t.wav"], check=True)
out = rd(W + r"\_v2_t.wav"); eo = env(out); act = np.where(eo > thr)[0]
t0 = max(0, act[0] * hop - int(0.02 * SR)); t1 = min(len(out), (act[-1] + 1) * hop + int(0.2 * SR)); out = out[t0:t1]
wr(W + r"\vo2.wav", out)
json.dump({"cuts": cuts, "tempo": TEMPO, "lead": t0 / SR, "dur": len(out) / SR}, open(W + r"\vo2_map.json", "w"))
print("VO %.2f s -> %.2f s | %d more pauses cut (%.2f s total) | tempo %.2f | loudest removed sample %.1f dBFS" % (len(vo) / SR, len(out) / SR, len(cuts), sum(d for _, d in cuts), TEMPO, removed_max))
