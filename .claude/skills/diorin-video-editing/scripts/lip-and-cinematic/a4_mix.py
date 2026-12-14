"""Sound mixes for Avatar 4. usage: python a4_mix.py v3|v1|v2"""
import shutil, sys, json
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from a4_audio import *
import librosa
from scipy.signal import fftconvolve
from a4_specs import ALL
from sfxlib2 import Mix2, smp, LIB
LIB['steps'] = 'Essential SFX/Steps/steponwood2.mp3'; LIB['steps2'] = 'Essential SFX/Steps/step on wood1.mp3'


def finish(proj, m, D, v, music=True):
    """write voice+sfx (NO MUSIC) and, if the spec has music, the full mix; both to out/"""
    m.write()
    shutil.copy(proj / "out/voice-and-sfx-no-music.wav", proj / "out/nomusic.wav")
    if music and v.get("music"):
        pass
    shutil.copy(proj / "out/final-mix.wav" if (proj / "out/final-mix.wav").exists() and music and v.get("music") else proj / "out/nomusic.wav", proj / "out/mix.wav")


def mix_v3():
    """natural: her real voice, cleaned and levelled, uncut. No music, no sound effects (Parth 2026-12-11: only the captions are added)."""
    v = ALL["v3"]; proj = HERE.parent / "projects" / "v3"; bj = json.load(open(proj / "analysis/timeline.json"))
    D = bj["D"]
    x = load_clean(HERE.parent / "Raw/look at this.mp4")
    y = level(cut_ranges(x, v["ranges"]))
    sf.write(HERE.parent / "voice/v3_voice_clean.wav", y, SR)
    out = np.zeros(int(D * SR), "float32"); out[:len(y)] = y[:len(out)]
    st = np.clip(np.stack([out, out], 1), -.97, .97)
    (proj / "out").mkdir(exist_ok=True)
    sf.write(proj / "out/mix.wav", st, SR)
    (proj / "out/nomusic.wav").unlink(missing_ok=True)


def lib(path):
    y, _ = librosa.load(path, sr=SR); return y.astype("float32")


def phone_voice(y):
    """a friend's voice as it sounds from a phone speaker: band-limited, levelled"""
    from scipy.signal import butter, sosfilt
    y = sosfilt(butter(2, [260, 6500], "bandpass", fs=SR, output="sos"), y).astype("float32")
    return (y * 10 ** ((-21 - rms_db(y)) / 20)).astype("float32")


def mix_v1():
    import librosa
    from a4_specs import V1_MSGS, V1_T
    v = ALL["v1"]; proj = HERE.parent / "projects" / "v1"; bj = json.load(open(proj / "analysis/timeline.json"))
    D, end_at = bj["D"], bj["end_at"]; starts = bj["starts"]
    VO = HERE.parent / "voice/v1"
    voice = np.zeros(int((D + .2) * SR), "float32")
    def put(y, t):
        i = int(t * SR); voice[i:i + len(y)] += y[:len(voice) - i]
    for t, who, txt, vf in V1_MSGS:
        put(phone_voice(lib(VO / f"{vf}.mp3")), t + .04)
    her = lib(VO / "her_close.mp3"); her = level(her)
    put(her, V1_T[8] + .2)
    write_voice(proj, voice)
    m = Mix2(proj, D, vo_start=0.0, duck_db=5.0); mu = v["music"]
    m.music(str(MUSIC / (mu["track"] + ".mp3")), mu["start"], rms_db=mu["db"], duck_db=mu["duck"], fade_out=1.2, fade_in=.3)
    A = m.add
    A(smp("click"), 3.55, .30); A(smp("camflash"), 4.5, .12); A(smp("pop3"), 4.55, .16)       # taps send
    A(smp("click"), 5.4, .35)                                                                  # phone down on the sofa
    A(smp("steps"), 7.35, .22); A(smp("steps2"), 7.72, .18)
    for k, (t, *_r) in enumerate(V1_MSGS):
        A(smp(f"notif{[1, 2, 3, 4, 1, 5][k]}"), t, .34, pan=(-.2 if k % 2 else .2))
    A(smp("steps"), 13.55, .22); A(smp("click"), 14.7, .30)                              # she comes back, picks it up
    for k in (5, 8):
        A(smp("smallwhoosh"), V1_T[k] - .08, .06)
    for t in bj["offer"]:
        A(smp("shine"), t, .10); A(smp("pop3"), t, .12)
    A(smp("whooshmain"), end_at - .12, .16); A(smp("shine"), end_at + .4, .12); A(smp("ding"), end_at + .75, .09)
    finish(proj, m, D, v)


def room(y, t=.18, wet=.1, seed=3, lp=None):
    from scipy.signal import butter, sosfiltfilt
    rng = np.random.default_rng(seed); n = int(t * 1.2 * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (t / 4 * SR)); ir[:int(.006 * SR)] = 0
    ir = sosfiltfilt(butter(2, [300, 5000], "bandpass", fs=SR, output="sos"), ir); ir /= np.sqrt((ir ** 2).sum())
    out = y + wet * fftconvolve(y, ir)[:len(y)]
    if lp:
        out = sosfiltfilt(butter(2, lp, "lowpass", fs=SR, output="sos"), out)
    return out.astype("float32")


def uniform(mp3, words, start_g, end_g, vmax=1.17):
    """off-camera and inner lines: speed up (never slow down) so the speech fits start_g..end_g; first word at start_g"""
    from a4_lipfit import wsola
    x = lib(mp3); ww = [w for w in words if not w[0].startswith("[")]; s0, s1 = ww[0][1], ww[-1][2]
    r = float(np.clip((s1 - s0) / max(end_g - start_g, .1), 1.0, vmax))
    a, b = max(0, s0 - .03), s1 + .12; od = (b - a) / r
    y = wsola(x, np.array([0, od]), np.array([a, b]), int(od * SR))
    return y, start_g - (s0 - a) / r, r


REPLY_AT, REPLY_TEMPO = 6.00, 1.18              # the reply sits between her question (ends 5.83) and the next line (7.19)


def one_sound(name, a, b, peak):
    """a café foley sound, trimmed to a..b seconds, no rumble, set to a low peak"""
    y, _ = librosa.load(HERE.parent / "voice/sfx_cafe" / f"{name}.mp3", sr=SR)
    y = y[int(a * SR):int(b * SR)].astype("float32")
    from scipy.signal import butter, sosfiltfilt
    y = sosfiltfilt(butter(2, 180, "highpass", fs=SR, output="sos"), y).astype("float32")
    f = int(.02 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y * (peak / (np.abs(y).max() + 1e-9))


def cafe_sound(m, D, end_at, at=lambda t: t):
    """Parth 2026-12-12: no background noise (no crowd track), soft café music, a few gentle café sounds, nothing loud.
    Music = Mixkit "Smooth Jazz" (Mixkit Stock Music Free License: online ads allowed, not TV/radio)."""
    path = HERE.parent / "music/mixkit-640-smooth-jazz.mp3"
    y, sr = librosa.load(path, sr=22050, mono=True)
    _t, beats = librosa.beat.beat_track(y=y, sr=sr, units="time"); full = np.sqrt(np.mean(y ** 2))
    start = next((b for b in beats if b < len(y) / sr - D - 2 and np.sqrt(np.mean(y[int(b * sr):int((b + 4) * sr)] ** 2)) >= .9 * full), 0.0)
    m.music(str(path), float(start), rms_db=-33, duck_db=7, fade_out=1.4, fade_in=.6)
    m.add(one_sound("cup", .15, .90, .085), .10)               # cup set down as the scene opens
    m.add(one_sound("ice", .15, 1.20, .055), at(8.42), pan=.2)     # ice in the glass, on the close-up of the hands
    m.add(one_sound("spoon", .45, 1.10, .045), at(19.08), pan=-.2) # one soft stir before the friend speaks
    m.add(one_sound("cup", .15, .70, .045), at(30.30), pan=.15)    # before the offer line
    m.add(smp("whooshmain"), end_at - .12, .08); m.add(smp("shine"), end_at + .4, .06); m.add(smp("ding"), end_at + .75, .045)


def mix_v2(kind="real"):
    """Café video. kind = "real": the girls' own recorded voices, cleaned (their lips match by definition);
       kind = "ai": the two Voice Changer tracks (same timing as the real ones) from voice/ai_tracks/. Inner thoughts and sounds are the same."""
    from a4_lipfit import wsola
    v = ALL["v2"]; proj = HERE.parent / "projects" / "v2"; bj = json.load(open(proj / "analysis/timeline.json"))
    D, end_at = bj["D"], bj["end_at"]
    VO = HERE.parent / "voice/v2"
    voice = np.zeros(int((D + .3) * SR), "float32"); inner = []
    def put(y, t):
        i = int(round(t * SR))
        if i < 0: y = y[-i:]; i = 0
        voice[i:i + len(y)] += y[:len(voice) - i]
    if kind == "fit":                              # main girl: AI lines fitted to her mouth; friend: clean even-speed lines (a4_friend)
        y, _ = sf.read(HERE.parent / "voice/ai_tracks/cafe_fitted.wav", dtype="float32"); put(room(y, .18, .04, lp=14000), 0.0)
        import a4_smooth                             # fresh takes, one piece per line, on the approved word times
        # NOTE: this loop must never reuse the name `kind`: it did once, and the old echo thoughts, the crowd noise and the swells
        # came back into the mix without anyone asking for them (2026-12-12)
        for name, z, t0, line_kind in a4_smooth.friend():
            put(room(z, .16, .03, lp=14000), t0)                  # spoken and thought alike: a normal voice
            if line_kind == "thought": inner.append((t0, t0 + len(z) / SR))
    elif kind == "vc":
        from a4_vc import vc_voice
        put(vc_voice(), 0.0)
    elif kind == "real":
        for f in ("1 brown top girl - her lines.wav", "2 black top girl - her lines.wav"):
            y, _ = sf.read(HERE.parent / "voice/_for_voice_changer" / f, dtype="float32"); put(y, 0.0)
    else:
        for f in ("brown.wav", "black.wav"):
            y, _ = librosa.load(HERE.parent / "voice/ai_tracks" / f, sr=SR); y = y.astype("float32"); put(y * 10 ** ((-19 - rms_db(y)) / 20), 0.0)
    from a4_v2_lines import LINES
    plan = {"IN1": (0.30, 3.75), "IN2": (15.25, 19.65), "IN3": (25.20, 28.40)}
    for k in (() if kind == "fit" else ("IN1", "IN2", "IN3")):
        f, who, win, words = LINES[k]
        y, t, r = uniform(VO / f"{f}.mp3", words, *plan[k]); y = room(level(y, -22), .35, .30, lp=7000); inner.append((t, t + len(y) / SR)); put(y, t)
    at, gap = (lambda t: t), 0.0
    if kind == "fit":
        from a4_friend import CUT_A, CUT_B
        gap = CUT_B - CUT_A; i, j = int(round(CUT_A * SR)), int(round(CUT_B * SR))
        f = int(.008 * SR); head, tail = voice[:i].copy(), voice[j:].copy(); head[-f:] *= np.linspace(1, 0, f); tail[:f] *= np.linspace(0, 1, f)
        voice = np.concatenate([head, tail]); D, end_at = D - gap, end_at - gap
        at = lambda t: t - gap if t >= CUT_B else min(t, CUT_A)
        inner = [(at(a), at(b)) for a, b in inner]
    write_voice(proj, voice)
    m = Mix2(proj, D, vo_start=0.0, duck_db=5.0); mu = v["music"]
    if kind == "fit":
        assert kind == "fit" and len(inner) == 3
        cafe_sound(m, D, end_at, at)
        finish(proj, m, D, v)
        return
    m.music(str(MUSIC / (mu["track"] + ".mp3")), mu["start"], rms_db=mu["db"], duck_db=mu["duck"], fade_out=1.2, fade_in=.3)
    amb = lib(HERE.parent / "voice/sfx/cafe_ambience.mp3"); amb = np.tile(amb, int(np.ceil((D + 1) / (len(amb) / SR))))[:int((D + .2) * SR)]
    amb = amb * 10 ** (((-43 if kind == "fit" else -30) - rms_db(amb)) / 20)
    ev = np.ones(len(amb), "float32")
    for a, b in inner:
        i, j = int(max(a - .15, 0) * SR), int((b + .1) * SR); ev[i:j] *= (.7 if kind == "fit" else .45)
    ev = np.convolve(ev, np.ones(int(.12 * SR)) / int(.12 * SR), "same").astype("float32")
    m.add(amb * ev, 0.0, 1.0)
    m.add(lib(HERE.parent / "voice/sfx/rings_tap.mp3"), 8.85, .22, pan=.15)
    from sfxlib2 import swell
    for a, b in (() if kind == "fit" else inner):
        m.add(swell(.7), a - .55, .10)
    for t in bj["offer"]:
        m.add(smp("shine"), t, .10); m.add(smp("pop3"), t, .12)
    m.add(smp("whooshmain"), end_at - .12, .16); m.add(smp("shine"), end_at + .4, .12); m.add(smp("ding"), end_at + .75, .09)
    finish(proj, m, D, v)


if __name__ == "__main__":
    {"v3": mix_v3, "v1": mix_v1, "v2": lambda: mix_v2(sys.argv[2] if len(sys.argv) > 2 else "real")}[sys.argv[1]]()
