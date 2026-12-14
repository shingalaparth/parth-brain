"""Put clean AI takes on real word times without "catching" (Avatar 4, 2026-12-12: this replaced syllable warping).
Each line stays in ONE piece. Real pauses take up the difference first, then vowels; the speed changes gently.
python voice_fit.py <takes dir> <goals.json> <out dir> [--mouth mouth.json]
  takes dir : <line>_1.mp3, <line>_2.mp3 ... and words.json {"L1_1": [[word, start, end], ...]} (ElevenLabs word times)
  goals.json: {"L1": {"words": [start time of every word in the video], "start": s, "end": s, "rms": dB, "kind": "her"}}
  mouth.json: {"L1": [[frame times], [mouth opening per frame]]} for lines where the person is on screen
  out dir   : one wav per line (start it at goals[line].start). The best take is chosen and reported.
If a line needs more than about 1.3x, make a faster take instead of stretching."""
import argparse, json, sys
from pathlib import Path
import numpy as np, librosa, soundfile as sf

SR, HOP = 48000, 240                                                  # 5 ms


def rms_db(y):
    return 20 * np.log10(np.sqrt(np.mean(np.asarray(y, "float64") ** 2)) + 1e-9)


def span(y, floor=.04):
    """first and last moment with speech, ignoring blips shorter than 60 ms"""
    e = librosa.feature.rms(y=y, frame_length=1440, hop_length=480)[0]
    on = e > floor * np.percentile(e, 95)
    i = np.where(np.convolve(on.astype(float), np.ones(6), "same") >= 5)[0]
    return max(0, i[0] * .01 - .03), min(len(y) / SR, i[-1] * .01 + .05)


def wsola(x, tmap_out, tmap_in, n_out):
    N = int(.032 * SR); H = N // 2; S = int(.009 * SR)
    win = np.hanning(N + 1)[:N].astype("float32")
    y = np.zeros(n_out + N, "float32"); w = np.zeros(n_out + N, "float32")
    xp = np.concatenate([np.zeros(N + S, "float32"), x, np.zeros(2 * N + S, "float32")])
    prev = None
    for o in range(0, n_out, H):
        c = int(np.interp((o + H) / SR, tmap_out, tmap_in) * SR) - H + N + S
        c = int(np.clip(c, S, len(xp) - N - S - 1))
        if prev is not None:
            tgt = xp[prev + H:prev + H + N] if prev + H + N < len(xp) else np.zeros(N, "float32")
            reg = xp[c - S:c + S + N]
            cor = np.correlate(reg, tgt, "valid")
            en = np.sqrt(np.maximum(np.convolve(reg ** 2, np.ones(N), "valid"), 1e-6))
            c = c - S + int(np.argmax(cor / en))
        y[o:o + N] += xp[c:c + N] * win; w[o:o + N] += win
        prev = c
    return (y / np.maximum(w, 1e-3))[:n_out]


def quiet_runs(mask):
    i = 0
    while i < len(mask):
        j = i
        while j < len(mask) and mask[j] == mask[i]: j += 1
        yield i, j, bool(mask[i])
        i = j


def weights(x):
    """how freely each 5 ms may be stretched: vowels normally, sharp consonants hardly, a silence under 120 ms (closed lips
    inside a word) hardly, a real pause (3.5) takes up a shortening first"""
    e = librosa.feature.rms(y=x, frame_length=960, hop_length=HOP)[0]
    S = np.abs(librosa.stft(x, n_fft=1024, hop_length=HOP))
    flux = np.concatenate([[0], np.maximum(np.diff(np.log1p(20 * S), axis=1), 0).sum(0)])
    n = min(len(e), len(flux)); e, flux = e[:n], flux[:n]
    w = np.ones(n); w[flux > np.percentile(flux, 80)] = .25
    for i, j, q in quiet_runs(e < .1 * np.percentile(e, 95)):
        if q: w[i:j] = 3.5 if (j - i) * HOP / SR >= .12 else .25
    return w


def place(x, words, goal, closed=()):
    """-> (audio from goal start to goal end, spoken speed 5/50/95 %, worst word-start error in s).
    closed = moments the mouth is shut while on screen: a small silence of the take is pinned onto each"""
    xa, xb = span(x)
    a = [xa] + [w[1] for w in words[1:]] + [xb]
    e = librosa.feature.rms(y=x, frame_length=960, hop_length=HOP)[0]; q = e < .15 * np.percentile(e, 95)
    for k in range(1, len(a) - 1):                  # ElevenLabs can start a word before its sound: move past a real pause
        i = j = min(int(a[k] * SR / HOP), len(q) - 1)
        if not q[i]: continue
        while i > 0 and q[i - 1]: i -= 1
        while j < len(q) - 1 and q[j]: j += 1
        if (j - i) * HOP / SR >= .12: a[k] = j * HOP / SR
    for k in range(1, len(a)): a[k] = max(a[k], a[k - 1] + .02)
    T = [goal["start"]] + goal["words"][1:] + [goal["end"]]
    if len(T) != len(a): raise SystemExit(f"word count differs: take {len(a) - 1}, goal {len(T) - 1}")
    wa, wT = list(a), list(T)
    runs = [(i * HOP / SR, j * HOP / SR) for i, j, quiet in quiet_runs(q)
            if quiet and (j - i) * HOP / SR >= .025 and i * HOP / SR > xa + .05 and j * HOP / SR < xb - .05]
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

    def al(k):                                       # speed change of part k in terms of the unknown inner times
        c = np.zeros(n - 1); k0 = -d[k]
        if k + 1 <= n - 1: c[k] += 1
        else: k0 += T[n]
        if k >= 1: c[k - 1] -= 1
        else: k0 -= T[0]
        return c / W[k], k0 / W[k]
    rows, rhs = [], []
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
        if D < m.sum() * dt and spare > 0:
            base[pause] = dt * (1 - .94 * min(1, (m.sum() * dt - D) / spare))
        wk[pause] = 0 if D < base.sum() else 1
        alpha = (D - base.sum()) / max((wk * dt).sum(), .02)
        q_ = np.where(pause, base * (1 + wk * alpha), np.maximum(dt * (1 + wk * alpha), dt * .45))
        q_ = np.maximum(q_, dt * .05)
        dur[m] = q_ * D / q_.sum()
    dur = np.convolve(np.pad(dur, 6, mode="edge"), np.ones(13) / 13, "valid")
    total = goal["end"] - goal["start"]; dur *= total / dur.sum()
    out_t = np.concatenate([[0], np.cumsum(dur)])
    y = wsola(x, out_t, edges, int(total * SR))
    drift = goal["start"] + np.interp(wa[:-1], edges, out_t) - np.array(wT[:-1])
    spoken = dt / dur[we <= 1]
    return y, np.percentile(spoken, [5, 50, 95]), float(np.abs(drift).max())


def shut(ts, op, goal):
    out = []
    for i, j, is_open in quiet_runs(op):
        if not is_open and j - i >= 2 and ts[i] > goal["start"] + .05 and ts[j - 1] < goal["end"] - .05: out.append((ts[i], ts[j - 1] + 1 / 30))
    return out


def agreement(y, start, ts, op):
    """share of video frames where 'voice is heard' matches 'mouth is open'"""
    tr = np.zeros(int((ts[-1] + 15) * SR), "float32"); i = int(start * SR); n = min(len(y), len(tr) - i)
    tr[i:i + n] += y[:n] * 10 ** ((-20 - rms_db(y)) / 20)
    say = np.array([rms_db(tr[int(t * SR):int((t + 1 / 30) * SR)]) > -38 for t in ts])
    return float((say == op).mean())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("takes"); ap.add_argument("goals"); ap.add_argument("out"); ap.add_argument("--mouth")
    a = ap.parse_args(); takes, out = Path(a.takes), Path(a.out); out.mkdir(parents=True, exist_ok=True)
    meta = json.loads((takes / "words.json").read_text(encoding="utf-8"))
    goals = json.loads(Path(a.goals).read_text(encoding="utf-8"))
    mouths = json.loads(Path(a.mouth).read_text(encoding="utf-8")) if a.mouth else {}
    for name, goal in goals.items():
        ts = op = None
        if name in mouths:
            ts, v = (np.array(z, float) for z in mouths[name])
            m = (ts >= goal["start"] - .15) & (ts < goal["end"] + .2); ts, op = ts[m], v[m] > .05
        best = None
        for key in sorted(k for k in meta if k.rsplit("_", 1)[0] == name):
            x = librosa.load(takes / f"{key}.mp3", sr=SR)[0].astype("float32")
            for closed in ([(), shut(ts, op, goal)] if ts is not None else [()]):
                y, spoken, drift = place(x, meta[key], goal, closed)
                bend = np.abs(np.log(spoken)); score = bend.mean() + .6 * bend.max() + drift / .25
                if ts is not None: score = .3 * score - 6 * agreement(y, goal["start"], ts, op)
                if best is None or score < best[0]: best = (score, key, y, spoken, drift)
        if best is None: print(name, "NO TAKE"); continue
        _s, key, y, spoken, drift = best
        y = y * 10 ** ((goal.get("rms", -20) - rms_db(y)) / 20)
        f = int(.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        sf.write(out / f"{name}.wav", y, SR)
        lips = f"  voice/mouth agree {100 * agreement(y, goal['start'], ts, op):.0f}%" if ts is not None else ""
        flag = "  << make a faster take" if spoken[1] > 1.3 else ""
        print("%-5s %-7s spoken speed %.2f / %.2f / %.2fx  worst word %3d ms%s%s" % (name, key, *spoken, 1000 * drift, lips, flag))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
