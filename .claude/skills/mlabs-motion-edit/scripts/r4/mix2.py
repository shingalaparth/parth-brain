"""R4 audio: voice + sound effects from D:\\EDITING raw + Timeless bed (ducked), loudness -14 LUFS.
Cues come from each reel's index.html (scene cuts, pops, big words). Writes out/<r>/mix.wav"""
import re, json, os, subprocess, sys
import numpy as np

SP = r'C:/Users/parth/AppData/Local/Temp/claude/s/511911362224/scratchpad/r4'
SR = 48000
RAW = r"D:\EDITING raw"
MUSIC = r"D:\Downloads\vidssave.com Timeless (Instrumental) 256kbps.webm"
MSTART = 19.5
PRE = RAW + r"\Sound Effects(premium)\Essential SFX"

def load(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t else []) + ["-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()

def sfx(path, peak_db, length=None, fade=0.08, trim=True):
    a = load(path)
    if trim:                                  # start on the sound, not on its silence
        m = np.abs(a).max(1); nz = np.nonzero(m > m.max() * 0.06)[0]
        a = a[max(0, nz[0] - 240):]
    if length:
        a = a[:int(length * SR)]
    n = min(int(fade * SR), len(a)); a[-n:] *= np.linspace(1, 0, n)[:, None]
    return a / (np.abs(a).max() + 1e-9) * 10 ** (peak_db / 20)

S = {
    "whoosh1": sfx(PRE + r"\Small Whoosh\Short Whoosh.wav", -15),
    "whoosh2": sfx(PRE + r"\Small Whoosh\Short Whoosh2.wav", -15),
    "whoosh3": sfx(PRE + r"\Small Whoosh\Short Whoosh3.wav", -15),
    "swoosh":  sfx(PRE + r"\Transition Whoosh\Whoosh.wav", -13),
    "pop1":    sfx(PRE + r"\Pops\pop1.wav", -20, 0.3),
    "pop2":    sfx(PRE + r"\Pops\pop3.wav", -21, 0.3),
    "impact":  sfx(PRE + r"\Risers+Hits\Impact.wav", -12, 1.3, 0.6),
    "thud":    sfx(RAW + r"\Sound Effects\Hits\02 Deep.wav", -13, 0.9, 0.5),
    "cash":    sfx(RAW + r"\Sound Effects\MONEY SFX\MA_Tuttkile_ChaChingCashRegister_1.wav", -17, 1.4, 0.4),
}
riser = load(PRE + r"\Risers+Hits\Riser1.wav")

def add(bus, clip, t):
    i = int(t * SR)
    if i < 0:
        clip = clip[-i:]; i = 0
    n = min(len(clip), len(bus) - i)
    if n > 0:
        bus[i:i + n] += clip[:n]

def rise(bus, end_t, length=1.1, peak_db=-19):
    """the last part of the riser, ending on end_t"""
    m = np.abs(riser).max(1); hot = int(np.argmax(m > m.max() * 0.9))
    seg = riser[max(0, hot - int(length * SR)):hot].copy()
    seg *= np.linspace(0, 1, len(seg))[:, None] ** 1.5
    seg = seg / (np.abs(seg).max() + 1e-9) * 10 ** (peak_db / 20)
    add(bus, seg, end_t - len(seg) / SR)

def save(path, a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", path],
                   input=a.astype(np.float32).tobytes(), check=True)

def mix(r):
    html = open(f"{SP}/out2/{r}/hf/index.html", encoding="utf-8").read()
    dur = float(re.search(r'data-composition-id="r4-reel-\d" data-start="0" data-duration="([\d.]+)"', html).group(1))
    scenes = [float(x) for x in re.findall(r'class="scene [^"]*" data-a="([\d.]+)"', html)]
    pops = sorted(float(x) for x in re.findall(r'data-in="([\d.]+)" data-anim="(?:pop|drop|left|right|sel)"', html))
    bigs = sorted(float(x) for x in re.findall(r'data-in="([\d.]+)" data-anim="big"', html))
    T = json.load(open(f"{SP}/out2/{r}/timing.json", encoding="utf-8"))
    N = int(dur * SR)
    fx = np.zeros((N, 2), np.float32)
    cuts = [t for t in scenes if t > 0.1]
    for i, t in enumerate(cuts):
        first, last = i == 0, t >= cuts[-1] - 0.01
        add(fx, S["swoosh"] if first or last else S[f"whoosh{1 + i % 3}"], t - (0.30 if first or last else 0.10))
    rise(fx, cuts[0])                                   # into the first graphic
    add(fx, S["impact"], cuts[-1] + 0.05)                # end card
    used = [c for c in cuts]
    for i, t in enumerate(pops):
        if t < 0.3 or any(abs(t - u) < 0.2 for u in used):
            continue
        add(fx, S["pop1" if i % 2 else "pop2"], t); used.append(t)
    for t in bigs:
        add(fx, S["thud"], t)
    if r == 1:
        add(fx, S["thud"], 0.62)                        # laptop lid closes
    if r == 2:
        add(fx, S["cash"], 0.05)
        add(fx, S["impact"], next(w["s"] for w in T["words"] if w["t"].lower().startswith("losing")))
    if r == 3:
        add(fx, S["swoosh"], 0.15)                      # hands rush to camera
    if r == 4:
        add(fx, S["pop1"], 0.05); add(fx, S["thud"], next(w["s"] for w in T["words"] if w["t"].startswith("entire")))
    # voice
    vo = load(f"{SP}/out2/{r}/vo.wav")
    vo *= 10 ** ((-17.0 - 10 * np.log10(np.mean(vo[np.abs(vo[:, 0]) > 0.02] ** 2) + 1e-12)) / 20)
    voice = np.zeros((N, 2), np.float32); add(voice, vo, 0)
    # music bed, ducked under the voice
    mu = load(MUSIC, MSTART, dur + 0.5)[:N]
    mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
    mu *= 10 ** ((-29.0 - 10 * np.log10(np.mean(mu ** 2) + 1e-12)) / 20)
    h = 480
    lv = np.sqrt(np.convolve((voice[:, 0] ** 2), np.ones(h) / h, mode="same"))[::h]
    on = (lv > 0.012).astype(np.float32)
    env = np.copy(on)
    for i in range(1, len(env)):                         # quick down, slow back up
        env[i] = env[i - 1] + (on[i] - env[i - 1]) * (0.5 if on[i] > env[i - 1] else 0.06)
    gain = 1.0 - 0.42 * env
    gain = np.interp(np.arange(N), np.arange(len(gain)) * h, gain)
    t = np.arange(N) / SR
    gain *= np.clip(t / 0.25, 0, 1) * np.clip((dur - t) / 1.2, 0, 1)
    gain *= np.where(t < cuts[0], 0.62, 1.0)             # held back under the opening line, lifts on the first graphic
    mu *= gain[:, None].astype(np.float32)
    raw = voice + fx + mu
    raw = np.where(np.abs(raw) > 0.8, np.sign(raw) * (0.8 + 0.2 * np.tanh((np.abs(raw) - 0.8) / 0.2)), raw)
    save(f"{SP}/out2/{r}/mix_raw.wav", raw)
    j = subprocess.run(["ffmpeg", "-v", "info", "-i", f"{SP}/out2/{r}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(j[j.rindex("{"):j.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SP}/out2/{r}/mix_raw.wav", "-af",
                    f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",
                    "-ar", str(SR), f"{SP}/out2/{r}/mix.wav"], check=True)
    print(f"reel {r}: {dur}s, {len(cuts)} cuts, mix {j['input_i']} LUFS -> -14")

for r in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
    mix(r)
