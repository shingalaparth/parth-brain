"""R4 v4 voice. Reels 1-3: one whole-script take each (the one closest to reel 4); the opening is time-warped
syllable by syllable onto the filmed mouth. All four reels then get the same crisp-and-room finish.
Writes out2/<r>/vo.wav (and timing.json for reels 1-3)."""
import os, json, sys, subprocess
import numpy as np, librosa
V4 = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(V4)
src = open(os.path.join(SP, "prep.py"), encoding="utf-8").read()
exec(src.split("for r in [int(x)")[0].replace("SP = os.path.dirname(os.path.abspath(__file__))", f"SP = r'{SP}'"))
p2 = open(os.path.join(SP, "v2", "prep2.py"), encoding="utf-8").read()
ns = {}
exec("HOOK = {" + p2.split("HOOK = {")[1].split("HOOK_BEATS")[0], ns)
HOOK = ns["HOOK"]
HOOK_BEATS = {1: ["hook"] * 9, 2: ["hook"] * 11, 3: ["hook"] * 10 + ["brain"] * 5}
A3 = r"D:\contain creator\Build with Mehul\Content\A3"
OFF = {int(k): v for k, v in json.load(open(os.path.join(SP, "v2", "offsets.json"))).items()}
TAKE4 = {1: "1b", 2: "2b", 3: "3d"}
VISIBLE = {1: 99.0, 2: 1.94, 3: 3.50}            # match the mouth only up to here (after it the mouth is hidden or gone)
PACE = 3.35                                   # words per second of the approved reel 4 body

def pcm(p, ss=None, t=None, af=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss}", "-t", f"{t}"] if ss is not None else []) + ["-i", p, "-map", "0:a:0"] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

def filt(x, af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-f", "f32le", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()

def fade(x, a=0.012, b=0.02):
    n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x

def level(x, db=-19.0):
    act = x[np.abs(x) > 0.015]
    return x * 10 ** ((db - 10 * np.log10(np.mean(act ** 2) + 1e-12)) / 20)

def put(bus, x, t):
    i = int(t * SR); n = min(len(x), len(bus) - i)
    if n > 0:
        bus[i:i + n] += x[:n]

# ---- lip match: sound-to-sound alignment, then a variable-speed stretch that keeps the pitch
def mfcc(x):
    y = librosa.resample(x, orig_sr=SR, target_sr=16000)
    m = librosa.feature.mfcc(y=y, sr=16000, n_mfcc=13, n_fft=400, hop_length=160)[1:]
    m = (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)
    e = librosa.feature.rms(y=y, frame_length=400, hop_length=160)[0]
    e = 20 * np.log10(e + 1e-5); e = np.clip((e - np.percentile(e, 95)) / 30 + 1, 0, 1)
    return np.vstack([m / 3.5, e[None, :m.shape[1]] * 3.0]), e

def time_map(gen, film, anchors):
    """anchors: (film seconds, generated seconds) at word starts. Returns film-time -> generated-time."""
    (A, ea), (B, eb) = mfcc(film), mfcc(gen)
    ta, tb = np.arange(A.shape[1]) * 0.01, np.arange(B.shape[1]) * 0.01
    fa, ga = zip(*anchors)
    prior = np.interp(ta, fa, ga)
    C = np.sqrt(((A[:, :, None] - B[:, None, :]) ** 2).sum(0))
    C = C + 8.0 * np.clip(np.abs(tb[None, :] - prior[:, None]) - 0.10, 0, None)
    _, wp = librosa.sequence.dtw(C=C, step_sizes_sigma=np.array([[1, 1], [1, 2], [2, 1]]), weights_add=np.array([0, 0.25, 0.25]))
    wp = wp[::-1]
    out = np.interp(np.arange(len(ta)), wp[:, 0], tb[wp[:, 1]])
    out = np.convolve(np.pad(out, 15, mode="edge"), np.ones(31) / 31, mode="valid")       # smooth speed changes
    slope = np.clip(np.diff(out), 0.0080, 0.0125)                                          # gentle: between 0.8x and 1.25x
    out = np.concatenate([[out[0]], out[0] + np.cumsum(slope)])
    return ta, out

def warp(x, ta, tg, length):
    """waveform-similarity overlap-add with a changing speed"""
    N = int(0.030 * SR); hop = N // 2; search = int(0.008 * SR)
    win = np.hanning(N)
    out = np.zeros(int(length * SR) + N); norm_ = np.zeros_like(out)
    x = np.concatenate([np.zeros(search + N), x, np.zeros(search + 2 * N)])
    prev = None
    for o in range(0, int(length * SR), hop):
        t = (o + N / 2) / SR
        centre = int(np.interp(t, ta, tg) * SR) - N // 2 + search + N
        centre = max(search, min(centre, len(x) - N - search - 1))
        if prev is None:
            best = centre
        else:
            want = x[prev + hop:prev + hop + N]                # what would have come next
            seg = x[centre - search:centre + search + N]
            corr = np.correlate(seg, want, mode="valid")
            energy = np.sqrt(np.convolve(seg ** 2, np.ones(N), mode="valid")) + 1e-9
            best = centre - search + int(np.argmax(corr / energy))
        out[o:o + N] += x[best:best + N] * win; norm_[o:o + N] += win
        prev = best
    return (out / np.maximum(norm_, 1e-6))[:int(length * SR)].astype(np.float32)

# ---- finish: crisp, then the room he was filmed in
CRISP = ("highpass=f=85,equalizer=f=220:t=q:w=1:g=-3.5,equalizer=f=420:t=q:w=1.2:g=-1.5,"
         "equalizer=f=3400:t=q:w=1:g=3.2,equalizer=f=5600:t=q:w=1.3:g=1.8,"
         "acompressor=threshold=-20dB:ratio=2:attack=12:release=160:makeup=1.4")
rng = np.random.default_rng(3)
L = int(0.38 * SR); t_ = np.arange(L) / SR
ir = rng.standard_normal(L) * np.exp(-6.9 * t_ / 0.38) * 0.17
ir[:int(0.014 * SR)] = 0
for ms, g in [(6, 0.7), (9, -0.55), (13, 0.46), (19, -0.36), (27, 0.28), (38, 0.2), (52, -0.13)]:
    ir[int(ms / 1000 * SR)] += g
X = np.fft.rfft(ir); f_ = np.fft.rfftfreq(len(ir), 1 / SR)
ir = np.fft.irfft(X / (1 + (200 / (f_ + 1)) ** 4) / (1 + (f_ / 6500) ** 4), len(ir))

def room(x, amount=0.18):
    N = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    wet *= amount * np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(wet ** 2)) + 1e-12)
    return x + wet

tone = fade(pcm(os.path.join(A3, "4.MOV"), 0.10, 0.90), 0.15, 0.15)
tone *= 10 ** (-52 / 20) / (np.sqrt(np.mean(tone ** 2)) + 1e-12)

def finish(r, dry):
    x = room(filt(dry, CRISP))
    x = x + np.tile(tone, int(np.ceil(len(x) / len(tone))))[:len(x)]
    x = x * min(1.0, 0.95 / (np.abs(x).max() + 1e-9))
    save(f"{SP}/out2/{r}/vo.wav", x)
    print(f"reel {r}: voice written, {len(x)/SR:.2f}s")

for r in [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]:
    if r == 4:                                   # same words and timing as v3, new finish only
        T = json.load(open(f"{SP}/out2/4/timing.json", encoding="utf-8"))
        bus = np.zeros(int((T["dur"] + 0.4) * SR), np.float32)
        conv = pcm(os.path.join(SP, "v2", "vc", "b.mp3"))
        o = OFF[4]
        put(bus, level(fade(conv[int(o["at"] * SR):int((o["at"] + o["len"]) * SR)])), 0.0)
        put(bus, level(pcm(f"{SP}/out2/4/body.wav")), T["body_at"])
        finish(4, bus)
        continue
    take = TAKE4[r]
    wj = json.load(open(f"{V4}/vo/{take}.{'hi' if r == 1 else 'words'}.json", encoding="utf-8"))
    words = wj["words"]
    disp = [{"t": w, "beat": beat} for beat, text in BEATS[r] for w in text.split()]
    A = "".join(norm(d["t"]) for d in disp)
    spans, k = [], 0
    for d in disp:
        Ln = len(norm(d["t"])); spans.append((k, k + Ln)); k += Ln
    B, owner = "", []
    for wi, w in enumerate(words):
        s_ = norm(w[2]); B += s_; owner += [(wi, c, len(s_)) for c in range(len(s_))]
    res = align(A, B)
    def tchar(j, end=False):
        wi, c, Lw = owner[j]; s, e = words[wi][0], words[wi][1]
        return s + (e - s) * ((c + (1 if end else 0)) / max(Lw, 1))
    matched = 0
    for d, (s, e) in zip(disp, spans):
        hit = [res[i] for i in range(s, e) if res[i] >= 0]
        if len(hit) >= max(1, (e - s) * 0.34):
            d["s"], d["e"] = tchar(hit[0]), tchar(hit[-1], True); matched += 1
    for i, d in enumerate(disp):
        if "s" not in d:
            j = i
            while j < len(disp) and "s" not in disp[j]:
                j += 1
            a0 = disp[i - 1]["e"] if i else 0.0; a1 = disp[j]["s"] if j < len(disp) else wj["dur"]
            c = a0
            for x in disp[i:j]:
                x["s"], x["e"] = c, c + (a1 - a0) / (j - i); c += (a1 - a0) / (j - i)
    n_hook = len(HOOK[r])
    off = OFF[r]
    raw = pcm(f"{V4}/vo/{take}.mp3")

    # opening: the generated words moved onto the filmed mouth
    hook_end_gen = disp[n_hook - 1]["e"] + 0.06
    if n_hook < len(disp):
        hook_end_gen = min(hook_end_gen, disp[n_hook]["s"] - 0.01)
    gen = raw[:int(hook_end_gen * SR)]
    film = pcm(os.path.join(A3, f"{r}.MOV"), off["src_a"], off["len"])
    filmed = [(t, round(s - off["src_a"], 3), round(e - off["src_a"], 3)) for t, s, e in HOOK[r]]
    anchors = [(0.0, 0.0)] + [(fs, disp[i]["s"]) for i, (_, fs, _) in enumerate(filmed)] + [(filmed[-1][2], disp[n_hook - 1]["e"]), (off["len"], hook_end_gen)]
    anchors = [anchors[0]] + [p for i, p in enumerate(anchors[1:], 1) if p[0] > anchors[i - 1][0] + 0.02]
    ta, tg = time_map(gen, film, anchors)
    V = min(VISIBLE[r], off["len"]); t0 = filmed[0][1]
    grid = np.arange(0.0, 9.0, 0.01)
    g_lo, g_hi = float(np.interp(t0, ta, tg)), float(np.interp(V, ta, tg))
    full = np.where(grid < t0, g_lo + (grid - t0), np.where(grid > V, g_hi + (grid - V), np.interp(grid, ta, tg)))
    open_len = V + (hook_end_gen - g_hi)                   # the rest of the line at natural speed
    speed = np.diff(full[(grid >= t0) & (grid <= V)]) / 0.01
    pad = np.concatenate([np.zeros(SR), gen, np.zeros(SR)])
    opening = fade(warp(pad, grid, full + 1.0, open_len))
    if os.environ.get("LIPDEBUG"):
        print("  anchors film->gen:", [(round(p_,2), round(q_,2)) for p_, q_ in anchors])
        print("  map at those film times:", [round(float(np.interp(p_, ta, tg)), 2) for p_, _ in anchors], "| gen end", round(hook_end_gen, 2))
    ef, eo, eg = mfcc(film)[1], mfcc(opening)[1], mfcc(gen[:len(film)] if len(gen) >= len(film) else np.pad(gen, (0, len(film) - len(gen))))[1]
    n = min(len(ef), len(eo), len(eg))
    print(f"reel {r}: lip match (loudness shape against the filmed line) {np.corrcoef(ef[:n], eg[:n])[0,1]:.2f} before, {np.corrcoef(ef[:n], eo[:n])[0,1]:.2f} after; speed {speed.min():.2f}-{speed.max():.2f}")

    # body: the rest of the same take, pauses trimmed, paced like reel 4
    tight, tmap, _ = tighten(raw, keep=0.16, minlen=0.24, thr=-43.0)
    a0 = max(0.0, remap(disp[n_hook]["s"], tmap) - 0.02)
    part = tight[int(a0 * SR):].copy(); fn = int(0.008 * SR); part[:fn] *= np.linspace(0, 1, fn)
    natural = (len(disp) - n_hook) / (len(part) / SR)
    tempo = float(np.clip(PACE / natural, 1.0, 1.16))
    body = filt(part, f"atempo={tempo:.4f}")
    start = max(off["len"], open_len) + 0.06
    out = [{"t": t, "s": s, "e": e, "beat": b} for (t, s, e), b in zip(filmed, HOOK_BEATS[r])]
    for d in disp[n_hook:]:
        out.append({"t": d["t"], "beat": d["beat"], "s": round((remap(d["s"], tmap) - a0) / tempo + start, 3),
                    "e": round((remap(d["e"], tmap) - a0) / tempo + start, 3)})
    for i in range(1, len(out)):
        out[i]["s"] = max(out[i]["s"], out[i - 1]["s"] + 0.02); out[i]["e"] = max(out[i]["e"], out[i]["s"] + 0.05)
    beats = {}
    for d in out:
        b = beats.setdefault(d["beat"], [d["s"], d["e"]]); b[1] = d["e"]
    dur = start + len(body) / SR
    os.makedirs(f"{SP}/out2/{r}", exist_ok=True)
    json.dump({"dur": round(dur, 3), "body_at": round(start, 3), "hook_len": off["len"], "words": out, "beats": beats},
              open(f"{SP}/out2/{r}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"reel {r}: take {take}, words matched {matched}/{len(disp)}, body pace {natural:.2f} -> {natural*tempo:.2f} words/s, {dur:.2f}s")
    bus = np.zeros(int((dur + 0.4) * SR), np.float32)
    put(bus, level(opening), 0.0)
    put(bus, level(body), start)
    finish(r, bus)
