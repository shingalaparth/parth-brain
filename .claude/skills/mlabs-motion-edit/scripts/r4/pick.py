"""Which take of each script sounds most like the approved reel 4 voice, and fits the filmed opening.
Usage: pick.py <reel> take1.mp3 take2.mp3 ...   (reference: v3/vo/c1.mp3)"""
import sys, os, json, subprocess
import numpy as np, librosa
V4 = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(V4)

def load(p, sr=16000):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32).copy()

def voice(a):
    a = a[:16000 * 28]
    f0, _, _ = librosa.pyin(a, fmin=70, fmax=350, sr=16000, frame_length=1024, hop_length=320)
    f = f0[~np.isnan(f0)]; med = float(np.median(f)); st = 12 * np.log2(f / med)
    swing = float(np.percentile(st, 90) - np.percentile(st, 10))
    m = librosa.feature.mfcc(y=a, sr=16000, n_mfcc=20, hop_length=320)[1:]
    e = librosa.feature.rms(y=a, hop_length=320)[0]
    keep = e[:m.shape[1]] > np.percentile(e, 45)
    return med, swing, m[:, :len(keep)][:, keep].mean(1)

def pace(a):
    h = 160; db = 20 * np.log10(np.sqrt(np.mean(a[:len(a)//h*h].reshape(-1, h) ** 2, axis=1)) + 1e-9)
    on = db > np.percentile(db, 95) - 28
    i = silent = 0
    while i < len(on):
        if not on[i]:
            j = i
            while j < len(on) and not on[j]: j += 1
            if j - i > 25: silent += j - i
            i = j
        else: i += 1
    return (len(on) - silent) / 100

r = int(sys.argv[1])
ref = voice(load(f"{SP}/v3/vo/c1.mp3"))
print(f"reel 4 (approved): pitch {ref[0]:.0f} Hz, swing {ref[1]:.1f} st, spoken {pace(load(f'{SP}/v3/vo/c1.mp3')):.1f}s for 144 words")
rows = []
for p in sys.argv[2:]:
    a = load(p); med, swing, mf = voice(a)
    dp = abs(12 * np.log2(med / ref[0])); ds = abs(swing - ref[1]); dt = float(np.linalg.norm(mf - ref[2]) / np.sqrt(len(mf)))
    score = dp / 1.0 + ds / 2.0 + dt / 4.0
    rows.append((score, os.path.basename(p)))
    print(f"   {os.path.basename(p):10s} pitch {med:5.0f} Hz  swing {swing:4.1f}  colour distance {dt:5.2f}  speaking {pace(a):5.1f}s  score {score:5.2f}")
print(f"   reel {r} closest: {sorted(rows)[0][1]}")
