"""Parth 2026-12-12: the café voices "catch" (atki atki), for tiny moments. Cause: the syllable-by-syllable warp (speed
jumping between 0.5x and 2x) and lines glued from pieces that each faded to silence. Fix: fresh takes, every line in ONE
piece, put on the same word times as the approved video. The change of length goes mostly into pauses and vowels, and
changes gently from word to word.
`python a4_smooth.py snapshot`  once: remember the approved timings     `python a4_smooth.py`  make the new voices"""
import json, sys
import numpy as np, librosa, soundfile as sf
from a4_vc import A4, SR, rms_db
from a4_lipfit import wsola
from a4_fit2 import span

AI = A4 / "voice/ai_tracks"
APPROVED = AI / "timing_approved.json"
TAKES = A4 / "voice/takes3"
HER = ["L1", "L3", "L5", "L7"]
HOP = 240                                            # 5 ms


def friend():
    """her lines for the mixer: name, audio, start, kind"""
    for n, v in json.loads(APPROVED.read_text(encoding="utf-8")).items():
        if n not in HER:
            y, _ = sf.read(AI / "friend_smooth" / f"{n}.wav", dtype="float32"); yield n, y, v["start"], v["kind"]


def snapshot():
    assert not APPROVED.exists(), "the approved timings are already saved"
    sys.path.insert(0, str(A4 / "_tools"))
    import a4_cine, a4_friend as fr
    T = a4_cine.word_times()
    out = {}
    track, _ = sf.read(AI / "cafe_fitted.wav", dtype="float32")
    for i, n in enumerate(HER):
        a = T[n][0] - .15
        b = min(T[HER[i + 1]][0] - .2 if i + 1 < len(HER) else len(track) / SR, T[n][-1] + 1.2)
        seg = track[int(a * SR):int(b * SR)]; s, e = span(seg, .06)
        out[n] = {"words": T[n], "start": a + s, "end": a + e, "rms": float(rms_db(seg[int(s * SR):int(e * SR)])), "kind": "her"}
    for n, y, start, words, kind in fr.every():
        s, e = span(y, .06)
        out[n] = {"words": words, "start": start + s, "end": start + e, "rms": float(rms_db(y[int(s * SR):int(e * SR)])), "kind": kind}
    APPROVED.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for n, v in out.items(): print("%-4s %5.2f-%5.2f  %2d words" % (n, v["start"], v["end"], len(v["words"])))


def weights(x):
    """how freely each 5 ms of the take may be stretched: vowels normally, sharp consonants hardly. A silence shorter than
    120 ms is the closed lips or tongue inside a word ("cch", "pp"): stretching it would make a hole in the voice, so hardly;
    a real pause (3.5) takes up a shortening first, and a lengthening only a little (see place)"""
    e = librosa.feature.rms(y=x, frame_length=960, hop_length=HOP)[0]
    S = np.abs(librosa.stft(x, n_fft=1024, hop_length=HOP))
    flux = np.concatenate([[0], np.maximum(np.diff(np.log1p(20 * S), axis=1), 0).sum(0)])
    n = min(len(e), len(flux)); e, flux = e[:n], flux[:n]
    w = np.ones(n)
    w[flux > np.percentile(flux, 80)] = .25
    quiet = e < .1 * np.percentile(e, 95)
    i = 0
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]: j += 1
        if quiet[i]: w[i:j] = 3.5 if (j - i) * HOP / SR >= .12 else .25
        i = j
    return w


def place(x, words, goal, closed=()):
    """-> (audio from goal start to goal end, speed per part, how far each word start is from the approved one, in s).
    closed = moments her mouth is shut while she is on screen: a small silence of the take is pinned onto each one"""
    xa, xb = span(x, .04)
    a = [xa] + [w[1] for w in words[1:]] + [xb]
    # ElevenLabs can give a word's start before its sound: if a real pause (0.12 s or more) is there, move to the sound
    e0 = librosa.feature.rms(y=x, frame_length=960, hop_length=HOP)[0]; q0 = e0 < .15 * np.percentile(e0, 95)
    for k in range(1, len(a) - 1):
        i = j = min(int(a[k] * SR / HOP), len(q0) - 1)
        if not q0[i]: continue
        while i > 0 and q0[i - 1]: i -= 1
        while j < len(q0) - 1 and q0[j]: j += 1
        if (j - i) * HOP / SR >= .12: a[k] = j * HOP / SR
    for k in range(1, len(a)): a[k] = max(a[k], a[k - 1] + .02)
    T = [goal["start"]] + goal["words"][1:] + [goal["end"]]
    assert len(T) == len(a), (len(T), len(a))
    wa, wT = list(a), list(T)
    e = librosa.feature.rms(y=x, frame_length=960, hop_length=HOP)[0]; q = e < .15 * np.percentile(e, 95)
    runs, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        r0, r1 = i * HOP / SR, j * HOP / SR
        if q[i] and r1 - r0 >= .025 and r0 > xa + .05 and r1 < xb - .05: runs.append((r0, r1))
        i = j
    used = set()
    for c0, c1 in closed:
        near = [(abs(np.interp((r0 + r1) / 2, wa, wT) - (c0 + c1) / 2), r0, r1) for r0, r1 in runs if (r0, r1) not in used]
        if not near or min(near)[0] > .2: continue
        _d, r0, r1 = min(near); used.add((r0, r1))
        for ta, tv in ((r0, c0), (r1, c1)):
            k = int(np.searchsorted(a, ta))
            if 0 < k < len(a) and a[k - 1] + .02 < ta < a[k] - .02 and T[k - 1] + .03 < tv < T[k] - .03:
                a.insert(k, ta); T.insert(k, tv)
    n = len(a) - 1
    w = weights(x); t = np.arange(len(w)) * HOP / SR; dt = HOP / SR
    d = np.diff(a)
    W = np.array([max(w[(t >= a[k]) & (t < a[k + 1])].sum() * dt, .02) for k in range(n)])
    # unknown: the inner word times; speed change per word al[k] = (tau[k+1] - tau[k] - d[k]) / W[k]; least squares
    rows, rhs = [], []
    def al(k):
        c = np.zeros(n - 1); k0 = -d[k]
        if k + 1 <= n - 1: c[k] += 1
        else: k0 += T[n]
        if k >= 1: c[k - 1] -= 1
        else: k0 -= T[0]
        return c / W[k], k0 / W[k]
    for k in range(n):
        c, k0 = al(k); s = np.sqrt(W[k] / .15) / .18; rows.append(c * s); rhs.append(-k0 * s)
        if k:
            c2, k2 = al(k - 1); rows.append((c - c2) / .16); rhs.append(-(k0 - k2) / .16)
    for k in range(1, n):
        c = np.zeros(n - 1); c[k - 1] = 1 / .045; rows.append(c); rhs.append(T[k] / .045)
    tau = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0] if n > 1 else np.zeros(0)
    tau = np.concatenate([[T[0]], tau, [T[n]]])
    for k in range(1, n + 1): tau[k] = max(tau[k], tau[k - 1] + .3 * d[k - 1])
    edges = np.arange(int(round((xb - xa) / dt)) + 1) * dt + xa
    mid = edges[:-1] + dt / 2
    we = np.interp(mid, t, w); seg = np.clip(np.searchsorted(a, mid, "right") - 1, 0, n - 1)
    dur = np.zeros(len(mid))
    for k in range(n):
        m = seg == k
        if not m.any(): continue
        D = tau[k + 1] - tau[k]; wk = we[m].copy(); base = np.full(len(wk), dt)
        pause = wk > 2; spare = pause.sum() * dt * .94
        if D < m.sum() * dt and spare > 0:                          # too long: close the real pauses first, then the rest
            base[pause] = dt * (1 - .94 * min(1, (m.sum() * dt - D) / spare))
        wk[pause] = 0 if D < base.sum() else 1                      # making it longer: never open up a gap in the middle of talk
        alpha = (D - base.sum()) / max((wk * dt).sum(), .02)
        q = np.where(pause, base * (1 + wk * alpha), np.maximum(dt * (1 + wk * alpha), dt * .45))
        q = np.maximum(q, dt * .05)
        dur[m] = q * D / q.sum()
    dur = np.convolve(np.pad(dur, 6, mode="edge"), np.ones(13) / 13, "valid")          # no sudden change of speed
    total = goal["end"] - goal["start"]; dur *= total / dur.sum()
    out_t = np.concatenate([[0], np.cumsum(dur)])
    y = wsola(x, out_t, edges, int(total * SR))
    drift = goal["start"] + np.interp(wa[:-1], edges, out_t) - np.array(wT[:-1])
    speed = np.array([d[k] / max(np.interp(a[k + 1], edges, out_t) - np.interp(a[k], edges, out_t), 1e-3) for k in range(n)])
    spoken = dt / dur[we <= 1]                                      # speed of the sound itself, pauses left out
    return y, speed, drift, np.percentile(spoken, [5, 50, 95])


MOUTH = {"R1": ("0", 7.30, 8.37), "L4": ("1", 19.0, 21.1), "L6": ("2", 28.0, 30.5)}       # from _work/mouth_friend.json


def mouth(name):
    """-> (frame times, mouth open?) in the window of an on-screen line"""
    key, a, b = MOUTH[name]
    ts, v = json.loads((A4 / "_work/mouth_friend.json").read_text())[key]
    ts, v = np.array(ts), np.array(v, float); m = (ts >= a) & (ts < b)
    return ts[m], v[m] > .05


def shut(ts, op, goal):
    """stretches of at least 2 frames where her mouth is shut in the middle of the line"""
    out, i = [], 0
    while i < len(op):
        j = i
        while j < len(op) and op[j] == op[i]: j += 1
        if not op[i] and j - i >= 2 and ts[i] > goal["start"] + .05 and ts[j - 1] < goal["end"] - .05: out.append((ts[i], ts[j - 1] + 1 / 30))
        i = j
    return out


def agreement(y, start, ts, op):
    tr = np.zeros(int(45 * SR), "float32"); i = int(start * SR); tr[i:i + len(y)] += y * 10 ** ((-20 - rms_db(y)) / 20)
    say = np.array([20 * np.log10(np.sqrt(np.mean(tr[int(t * SR):int((t + 1 / 30) * SR)] ** 2)) + 1e-9) > -38 for t in ts])
    return (say == op).mean()


def build():
    goals = json.loads(APPROVED.read_text(encoding="utf-8"))
    meta = json.loads((TAKES / "words.json").read_text(encoding="utf-8"))
    track = np.zeros_like(sf.read(AI / "cafe_fitted.wav", dtype="float32")[0])
    chosen = {}
    for name, goal in goals.items():
        best = None
        for i in sorted(int(k.rsplit("_", 1)[1]) for k in meta if k.rsplit("_", 1)[0] == name):
            x = librosa.load(TAKES / f"{name}_{i}.mp3", sr=SR)[0].astype("float32")
            ts, op = mouth(name) if name in MOUTH else (None, None)
            for closed in ([(), shut(ts, op, goal)] if name in MOUTH else [()]):
                y, speed, drift, spoken = place(x, meta[f"{name}_{i}"], goal, closed)
                # how hard the take is bent + how far words move; on screen, above all how well it follows her mouth
                bend = np.abs(np.log(speed)); score = bend.mean() + .6 * bend.max() + np.abs(drift).max() / .25
                if name in MOUTH: score = .3 * score - 6 * agreement(y, goal["start"], ts, op)
                if best is None or score < best[0]: best = (score, i, y, speed, drift, spoken)
        _s, i, y, speed, drift, spoken = best; chosen[name] = i
        if name in MOUTH: print("     %s voice and open mouth agree %.0f%%" % (name, 100 * agreement(y, goal["start"], *mouth(name))))
        y = y * 10 ** ((goal["rms"] - rms_db(y)) / 20)
        f = int(.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        if goal["kind"] == "her":
            j = int(goal["start"] * SR); m = min(len(y), len(track) - j); track[j:j + m] += y[:m]
        else:
            sf.write(AI / "friend_smooth" / f"{name}.wav", y, SR)
        print("%-4s take %d  spoken speed %.2f / %.2f / %.2fx (slow end, middle, fast end)  word starts off by max %3d ms" %
              (name, i, *spoken, 1000 * np.abs(drift).max()))
    sf.write(AI / "cafe_fitted.wav", np.clip(track, -.97, .97), SR)
    (TAKES / "chosen.json").write_text(json.dumps(chosen), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    snapshot() if "snapshot" in sys.argv else build()
