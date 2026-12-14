"""Sound engineering for MLabs Edits 12-18: extra synth SFX + a stereo mixer.

Mix2 (stereo, 48 kHz):
  - voice: 75 Hz high-pass, gentle RMS compressor (3:1 above -20 dBFS), centred
  - SFX: per-event gain + pan (static or a sweep), ducked ~5 dB under the voice envelope
    so hits never mask a word, full level in the gaps
  - master: soft-knee limiter; finish.sh then does two-pass loudnorm to -14 LUFS
Usage in build_audio.py:  m = Mix2(root, dur); A = m.add; A(impact(), 1.2, 0.5, pan=0); m.write()
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

from sfxlib import *  # noqa: F401,F403
from sfxlib import SR, band, noise, norm, soft, Mix

_rng = np.random.default_rng(11)


def _env(x, win):
    c = np.cumsum(np.concatenate([[0.0], x.astype("float64") ** 2]))
    w = max(1, int(win * SR))
    r = np.sqrt(np.maximum(0, (c[w:] - c[:-w]) / w))
    return np.concatenate([r, np.full(len(x) - len(r), r[-1] if len(r) else 0)]).astype("float32")


def _smooth(g, att, rel):
    out = np.empty_like(g)
    a = np.exp(-1 / (att * SR))
    r = np.exp(-1 / (rel * SR))
    v = g[0]
    for i in range(0, len(g), 32):  # block-wise one-pole (fast enough, smooth enough)
        tgt = g[i]
        k = a if tgt < v else r
        v = tgt + (v - tgt) * (k ** 32)
        out[i:i + 32] = v
    return out


# ---------- extra sounds ----------
def impact(dur=1.3):
    """cinematic hit: sub drop + noise crack + short room tail"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 32 + 90 * np.exp(-t * 9)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    crack = band(noise(n), 1200, 9000) * np.exp(-t * 38) * 0.7
    body = band(noise(n), 120, 900) * np.exp(-t * 7) * 0.35
    return norm(sub + crack + body)


def glitch(dur=0.3, seed=3):
    """digital glitch: gated bit-crushed noise + square blips"""
    g = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros(n, "float32")
    i = 0
    while i < n:
        L = int(g.uniform(0.01, 0.045) * SR)
        kind = g.integers(0, 3)
        seg_ = np.arange(min(L, n - i)) / SR
        if kind == 0:
            x = np.sign(np.sin(2 * np.pi * g.uniform(300, 2400) * seg_))
        elif kind == 1:
            x = np.round(noise(len(seg_)) * 4) / 4
        else:
            x = np.zeros(len(seg_))
        out[i:i + len(seg_)] = x * g.uniform(0.4, 1.0)
        i += L
    return norm(band(out, 200, 8000))


def flick(dur=0.35):
    """electric flicker: 100 Hz buzz gated on/off"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    buzz = sum(np.sin(2 * np.pi * 100 * k * t) / k for k in range(1, 14))
    gate = (np.sin(2 * np.pi * 26 * t) > -0.1).astype("float32")
    return norm(band(buzz.astype("float32"), 100, 6000) * gate * np.exp(-t * 3))


def swell(dur=0.8):
    """reverse-cymbal style swell into a hit"""
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    x = band(noise(n), 2500, 12000) * t ** 3
    return norm(x)


def shutter():
    a = band(noise(int(0.03 * SR)), 1500, 9000) * np.exp(-np.arange(int(0.03 * SR)) / SR * 150)
    gap = np.zeros(int(0.06 * SR), "float32")
    return norm(np.concatenate([a, gap, a * 0.7]))


def send():
    """chat 'sent' swoosh-pop"""
    w = whoosh(0.18, 800, 6000, 0.8) * 0.5  # noqa: F405
    p = pop(900, 500, 0.1)  # noqa: F405
    return norm(np.concatenate([w, p]))


def keys(dur=0.8, rate=11, seed=5):
    g = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros(n, "float32")
    t = 0.0
    while t < dur - 0.05:
        i = int(t * SR)
        L = int(0.025 * SR)
        k = band(noise(L), 1500, 7000) * np.exp(-np.arange(L) / SR * 220) * g.uniform(0.5, 1)
        out[i:i + L] += k[: n - i]
        t += 1 / rate * g.uniform(0.7, 1.3)
    return norm(out)


def tock(f=950):
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    return norm(np.sin(2 * np.pi * f * t) * np.exp(-t * 60) + 0.3 * np.sin(2 * np.pi * f * 2.4 * t) * np.exp(-t * 90))


def heartbeat():
    def b(f):
        n = int(0.16 * SR)
        t = np.arange(n) / SR
        return np.sin(2 * np.pi * (f + 30 * np.exp(-t * 30)) * t) * np.exp(-t * 22)
    return norm(np.concatenate([b(55), np.zeros(int(0.12 * SR)), b(48) * 0.7]))


def bassdrop(dur=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 140 * np.exp(-t * 4) + 30
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t * 200) * np.exp(-t * 2.2))


# ---------- stereo mixer ----------
class Mix2(Mix):
    def __init__(self, root, duration, vo_start=0.2, duck_db=5.0, tmap=None):
        super().__init__(root, duration, vo_start)
        # tmap: [(inner_time, video_time), ...] anchors of an English re-voice; event times are written in inner (Hindi) time
        self.tmap = (np.array([a[0] for a in tmap]), np.array([a[1] for a in tmap])) if tmap else None
        self.L = np.zeros(self.N, "float32")
        self.R = np.zeros(self.N, "float32")
        self.duck_db = duck_db

    def add(self, clip, start, gain=0.3, pan=0.0, raw=False):
        if self.tmap is not None and not raw:
            start = float(np.interp(start, self.tmap[0], self.tmap[1], left=start, right=start + self.tmap[1][-1] - self.tmap[0][-1]))
        i = int(round(start * SR))
        if i >= self.N or i + len(clip) <= 0:
            return
        a = max(0, -i)
        i = max(0, i)
        j = min(self.N, i + len(clip) - a)
        c = clip[a: a + j - i] * gain
        if isinstance(pan, (tuple, list)):
            p = np.linspace(pan[0], pan[1], len(c)).astype("float32")
        else:
            p = np.full(len(c), pan, "float32")
        th = (p + 1) * np.pi / 4  # constant-power pan
        self.L[i:j] += c * np.cos(th) * 1.414
        self.R[i:j] += c * np.sin(th) * 1.414

    def write(self):
        sos = butter(2, 75, "highpass", fs=SR, output="sos")
        v = sosfilt(sos, self.voice).astype("float32")
        # gentle compressor
        env = _env(v, 0.02)
        thr = 10 ** (-20 / 20)
        over = np.maximum(env / thr, 1.0)
        gr = over ** (1 / 3 - 1)
        gr = _smooth(gr.astype("float32"), 0.005, 0.12)
        v = v * gr
        v *= 0.8 / max(1e-6, np.abs(v).max())
        # duck SFX under the voice
        venv = _env(v, 0.04)
        act = np.clip(venv / 0.05, 0, 1)
        duck = 1 - (1 - 10 ** (-self.duck_db / 20)) * act
        duck = _smooth(duck.astype("float32"), 0.01, 0.25)
        L = soft(self.L * duck, 0.7)
        R = soft(self.R * duck, 0.7)
        mixL = soft(v + L, 0.85)
        mixR = soft(v + R, 0.85)
        self.audio.mkdir(parents=True, exist_ok=True)
        sf.write(self.audio / "sfx.wav", np.clip(np.stack([L, R], 1), -1, 1), SR)
        (self.root / "out").mkdir(exist_ok=True)
        sf.write(self.root / "out" / "voice-and-sfx-no-music.wav", np.clip(np.stack([mixL, mixR], 1), -1, 1), SR)
        print("audio written", self.dur, "s, sfx peak", round(float(max(np.abs(L).max(), np.abs(R).max())), 3))


# ---------- premium samples (D:/EDITING raw/Sound Effects(premium)) ----------
import hashlib as _hl
import subprocess as _sp

SFXROOT = Path(r"D:/EDITING raw/Sound Effects(premium)")
LIB = {
    "impact": "Essential SFX/Risers+Hits/Impact.wav", "impact1": "Essential SFX/Risers+Hits/Impact1.wav",
    "impact2": "Essential SFX/Risers+Hits/Impact2.wav", "bellimpact": "Essential SFX/Risers+Hits/Bell Impact.wav",
    "revealer": "Essential SFX/Risers+Hits/Revealer.wav", "riser1": "Essential SFX/Risers+Hits/Riser1.wav",
    "riser2": "Essential SFX/Risers+Hits/Riser2.wav", "riser3": "Essential SFX/Risers+Hits/Riser3.wav",
    "lowhit": "Special SFX/171607_Low Hit.mp3", "boomtail": "Special SFX/173973_Bass, Boom, Sub, Very Low, Long Revererbant Tail.mp3",
    "glitchhit": "Special SFX/239891_Glitch Hit Noise Burst and Metallic Tone.mp3", "bassyglitch": "Essential SFX/Glitch/Bassy Glitch.wav",
    "glitch1": "Essential SFX/Glitch/Glitch1.wav", "glitch2": "Essential SFX/Glitch/Glitch2.wav", "glitch3": "Essential SFX/Glitch/Glitch3.wav",
    "glitch4": "Essential SFX/Glitch/Glitch4.wav", "glitch5": "Essential SFX/Glitch/Glitch5.wav",
    "whooshmain": "Essential SFX/Whooshes and whips/Whoosh Main.wav", "whooshmain2": "Essential SFX/Whooshes and whips/Whoosh Main 2.wav",
    "whooshdeep": "Essential SFX/Whooshes and whips/Whoosh Deep Short.wav", "fastwhoosh": "Essential SFX/Whooshes and whips/fastwhoosh.wav",
    "whip1": "Essential SFX/Whooshes and whips/whip1.wav", "whip10": "Essential SFX/Whooshes and whips/whip10.wav",
    "whip11": "Essential SFX/Whooshes and whips/whip11.wav", "whip12": "Essential SFX/Whooshes and whips/whip12.wav",
    "camwhoosh": "Essential SFX/Transition Whoosh/CameraWhoosh.wav", "camwhoosh1": "Essential SFX/Transition Whoosh/CameraWhoosh1.wav",
    "smallwhoosh": "Essential SFX/Small Whoosh/Short Whoosh.wav", "smallwhoosh2": "Essential SFX/Small Whoosh/Short Whoosh2.wav",
    "digiwhoosh": "Essential SFX/Small Whoosh/Digital Small whoosh.wav",
    "pop1": "Essential SFX/Pops/pop1.wav", "pop2": "Essential SFX/Pops/pop2.wav", "pop3": "Essential SFX/Pops/pop3.wav",
    "pop4": "Essential SFX/Pops/pop4.wav", "pop5": "Essential SFX/Pops/pop5.wav", "pop6": "Essential SFX/Pops/pop6.wav",
    "notif1": "Essential SFX/Interface Sounds/Notification1.wav", "notif2": "Essential SFX/Interface Sounds/Notification2.wav",
    "notif3": "Essential SFX/Interface Sounds/Notification3.wav", "notif4": "Essential SFX/Interface Sounds/Notification4.wav",
    "notif5": "Essential SFX/Interface Sounds/Notification5.wav", "notif6": "Essential SFX/Interface Sounds/Notification6.wav",
    "error": "Essential SFX/Interface Sounds/Error2.wav", "ticks": "Essential SFX/Cool SFX/clock tick fast.wav",
    "click": "Essential SFX/Cool SFX/Click.wav", "box": "Essential SFX/Cool SFX/cardboard box1.wav",
    "ding": "Essential SFX/dings_bells_gongs/bell ding1.wav", "cash": "Special SFX/223010_Cash Register, Open.mp3",
    "typing": "Essential SFX/Typing/keyboard type1.wav", "shutter": "Essential SFX/Shutters and other camera sounds/shutter1.wav",
    "camflash": "Essential SFX/Shutters and other camera sounds/cam flash.mp3", "alarm": "Essential SFX/Cool SFX/alarm clock.mp3",
    "counting": "Essential SFX/Data_counting_graphs/counting.mp3", "shine": "Special SFX/Anime Shine 3.mp3",
    "startup": "Essential SFX/Cool SFX/Light Startup.mp3", "icon1": "Essential SFX/digital beeps_clicks_transitions/icon_01.wav",
    "icon5": "Essential SFX/digital beeps_clicks_transitions/icon_05.wav",
}
_CACHE = {}


def _decode(path, stereo=False, t0=0.0, dur=None):
    args = ["ffmpeg", "-v", "error", "-ss", str(t0), "-i", str(path)]
    if dur:
        args += ["-t", str(dur)]
    args += ["-ac", "2" if stereo else "1", "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(_sp.run(args, capture_output=True, check=True).stdout, "float32").copy()
    return x.reshape(-1, 2) if stereo else x


def smp(key, dur=None, tail=False, fade=0.01):
    """premium sample by LIB key, peak-normalised to 0.9. dur trims; tail=True keeps the LAST dur seconds (risers end on the hit)."""
    if key not in _CACHE:
        x = _decode(SFXROOT / LIB[key])
        nz = np.where(np.abs(x) > 0.002)[0]
        x = x[nz[0]:nz[-1] + 1] if len(nz) else x
        _CACHE[key] = x * (0.9 / max(1e-6, np.abs(x).max()))
    x = _CACHE[key]
    if dur:
        n = int(dur * SR)
        x = x[-n:] if tail else x[:n]
    x = x.copy()
    f = min(len(x) // 4, int(fade * SR))
    if f > 0:
        x[-f:] *= np.linspace(1, 0, f)
        if tail:
            x[:f] *= np.linspace(0, 1, f)
    return x


def _pick(keys, *salt):
    h = int(_hl.md5(repr(salt).encode()).hexdigest(), 16)
    return keys[h % len(keys)]


# sample-backed versions of the synth names used in every build_audio event list
_n = {"w": 0, "p": 0, "n": 0, "s": 0}


def whoosh(dur=0.45, lo=300, hi=3200, peak_at=0.6):
    _n["w"] += 1
    if dur >= 0.45:
        return smp(_pick(["whooshmain", "whooshmain2", "camwhoosh", "camwhoosh1", "whooshdeep"], _n["w"]))
    return smp(_pick(["fastwhoosh", "smallwhoosh", "smallwhoosh2", "digiwhoosh", "whip1"], _n["w"]))


def swish(dur=0.3):
    _n["s"] += 1
    return smp(_pick(["whip10", "whip11", "whip12", "smallwhoosh2"], _n["s"]))


def pop(f0=520, f1=180, dur=0.12):
    _n["p"] += 1
    return smp(f"pop{1 + (_n['p'] % 6)}") * 0.8


def impact(dur=1.3):
    return smp(_pick(["impact", "impact1", "impact2"], dur), dur=2.6, fade=0.6)


def boom(dur=1.4):
    return smp("lowhit")


def glitch(dur=0.3, seed=3):
    return smp(_pick(["glitch1", "glitch2", "glitch3", "glitch4", "glitch5", "bassyglitch"], seed))


def riser(dur=0.9):
    return smp(_pick(["riser1", "riser2", "riser3"], round(dur, 2)), dur=dur, tail=True, fade=0.05)


def swell(dur=0.8):
    return smp("riser3", dur=dur, tail=True, fade=0.05)


def notif(f=1760):
    _n["n"] += 1
    return smp(f"notif{1 + (_n['n'] % 6)}")


def send():
    return np.concatenate([smp("digiwhoosh") * 0.6, smp("pop3")])


def keys(dur=0.8, rate=11, seed=5):
    return smp("typing", dur=dur, fade=0.05)


def cash():
    return smp("cash", dur=1.2, fade=0.1)


# ---------- low background music bed (ducked under the voice) ----------
def _music(self, path, offset=0.0, rms_db=-33.0, duck_db=5.0, fade_out=1.4, fade_in=0.0):
    x = _decode(path, stereo=True, t0=offset, dur=self.dur + 0.5)[: self.N]
    if len(x) < self.N:
        x = np.concatenate([x, np.zeros((self.N - len(x), 2), "float32")])
    x = x * (10 ** (rms_db / 20) / (np.sqrt(np.mean(x ** 2)) + 1e-9))
    t = np.arange(self.N) / SR
    env = np.clip((self.dur - t) / fade_out, 0, 1)
    if fade_in:
        env *= np.clip(t / fade_in, 0, 1)
    self.mus = (x * env[:, None]).astype("float32")
    self.mus_duck = duck_db


Mix2.music = _music
_orig_write = Mix2.write


def _write_with_music(self):
    _orig_write(self)
    mus = getattr(self, "mus", None)
    if mus is None:
        return
    mix, _ = sf.read(self.root / "out" / "voice-and-sfx-no-music.wav", dtype="float32")
    voice = sosfilt(butter(2, 75, "highpass", fs=SR, output="sos"), self.voice).astype("float32")
    act = np.clip(_env(voice, 0.05) / 0.04, 0, 1)
    duck = _smooth((1 - (1 - 10 ** (-self.mus_duck / 20)) * act).astype("float32"), 0.03, 0.4)
    out = soft(mix + mus * duck[:, None], 0.9)
    sf.write(self.root / "out" / "final-mix.wav", np.clip(out, -1, 1), SR)
    print("music bed added at", round(20 * np.log10(np.sqrt(np.mean(mus ** 2)) + 1e-9), 1), "dBFS rms before ducking")


Mix2.write = _write_with_music
