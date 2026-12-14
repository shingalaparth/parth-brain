"""Synth sound effects for the MLabs motion edits (no samples, deterministic). Imported by analysis/build_audio.py.
Edits 4-10 add bee sounds: buzz_by (a bee flying past, with doppler) and buzz_hover.
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(7)


def band(x, lo, hi):
    sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x).astype("float32")


def lowpass(x, f):
    sos = butter(2, f, btype="low", fs=SR, output="sos")
    return sosfilt(sos, x).astype("float32")


def noise(n):
    return rng.standard_normal(n).astype("float32")


def norm(x):
    return (x / (np.abs(x).max() + 1e-9)).astype("float32")


def whoosh(dur=0.45, lo=300, hi=3200, peak_at=0.6):
    n = int(dur * SR)
    low = band(noise(n), lo, lo * 3)
    high = band(noise(n), hi / 3, hi)
    t = np.linspace(0, 1, n)
    mix = low * (1 - t) + high * t
    shape = np.where(t < peak_at, (t / peak_at) ** 2, np.exp(-5 * (t - peak_at) / (1 - peak_at)))
    return norm(mix * shape)


def pop(f0=520, f1=180, dur=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 40)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)).astype("float32")


def thud(f0=110, dur=0.25):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 45 + (f0 - 45) * np.exp(-t * 25)
    click = band(noise(n), 800, 4000) * np.exp(-t * 180) * 0.25
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14) + click).astype("float32")


def tick(dur=0.05):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (band(noise(n), 2000, 9000) * np.exp(-t * 120)).astype("float32")


def clink(base=2300, dur=0.3):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n, dtype="float32")
    for k, a in [(1.0, 1.0), (1.47, 0.6), (2.31, 0.45), (3.12, 0.25)]:
        out += a * np.sin(2 * np.pi * base * k * t) * np.exp(-t * (16 + 6 * k))
    return norm(out)


def chime(f=880, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t) + 0.25 * np.sin(2 * np.pi * f * 2 * t)
    out *= np.exp(-t * 3.2) * np.minimum(1, t * 60)
    return norm(out)


def riser(dur=0.9):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    return norm(band(noise(n), 400, 7000) * t ** 2.5)


def boom(dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 38 + 60 * np.exp(-t * 6)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)).astype("float32")


def blip(f=1320, dur=0.09):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 40) * np.minimum(1, t * 800)).astype("float32")


def sting(dur=0.7):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = (np.sin(2 * np.pi * 466 * t) + np.sin(2 * np.pi * 494 * t) + 0.5 * np.sin(2 * np.pi * 233 * t)) * np.exp(-t * 4) * np.minimum(1, t * 90)
    return norm(out)


def ping(f=1500, dur=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 14)
    return (out * np.minimum(1, t * 800)).astype("float32")


def ring(dur=0.9, f=1250):
    """phone ring: two alternating tones, tremolo"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    trem = (np.sin(2 * np.pi * 20 * t) > 0).astype("float32") * 0.7 + 0.3
    out = (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.26 * t)) * trem
    env = np.minimum(1, t * 80) * np.clip((dur - t) / 0.05, 0, 1)
    return norm(out * env)


def vibrate(dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.4 + band(noise(n), 100, 400)
    env = np.minimum(1, t * 50) * np.clip((dur - t) / 0.05, 0, 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 12 * t))
    return norm(lowpass(out * env, 900))


def notif(f=1760):
    a = blip(f, 0.12)
    b = blip(f * 1.335, 0.18)
    out = np.zeros(int(0.32 * SR), dtype="float32")
    out[: len(a)] += a
    out[int(0.09 * SR): int(0.09 * SR) + len(b)] += b
    return out


def typing(dur=0.6, rate=14):
    n = int(dur * SR)
    out = np.zeros(n, dtype="float32")
    k = 0
    while True:
        i = int((k / rate + rng.uniform(0, 0.02)) * SR)
        if i >= n - 2000:
            break
        c = tick(0.03) * rng.uniform(0.4, 1)
        out[i: i + len(c)] += c
        k += 1
    return out


def stampfx():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (60 + 140 * np.exp(-t * 40)) * t) * np.exp(-t * 18)
    slap = band(noise(n), 600, 5000) * np.exp(-t * 70)
    return norm(body + 0.8 * slap)


def swish(dur=0.3):
    return whoosh(dur, 1500, 7000, 0.5)


def cash():
    """cash-register-ish: two clinks + bell"""
    out = np.zeros(int(0.9 * SR), dtype="float32")
    for i, f in enumerate([2600, 3400]):
        c = clink(f, 0.3)
        j = int(i * 0.06 * SR)
        out[j: j + len(c)] += c * 0.6
    b = chime(1568, 0.8)
    j = int(0.1 * SR)
    out[j: j + len(b)] += b * 0.5
    return out


def buzz_by(dur=0.9, f0=210, pan_doppler=0.12):
    """a bee flying past: sawtooth-ish buzz with vibrato, doppler pitch drop and a swell"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    f = f0 * (1 + pan_doppler * (0.5 - u)) * (1 + 0.02 * np.sin(2 * np.pi * 9 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 12))
    env = np.exp(-((u - 0.5) ** 2) / 0.06)
    out = band(saw.astype("float32"), 150, 4000) * env
    return norm(out)


def buzz_hover(dur=1.2, f0=230):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.03 * np.sin(2 * np.pi * 5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 10))
    env = np.minimum(1, t / 0.15) * np.clip((dur - t) / 0.3, 0, 1) * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * t))
    return norm(band(saw.astype("float32"), 150, 3500) * env)


def rev(clip):
    return clip[::-1].copy()


def soft(x, th=0.8):
    y = x.copy()
    m = np.abs(y) > th
    y[m] = np.sign(y[m]) * (th + (1 - th) * np.tanh((np.abs(y[m]) - th) / (1 - th)))
    return y


class Mix:
    def __init__(self, root, duration, vo_start=0.2):
        self.root = Path(root)
        self.audio = self.root / "public" / "audio"
        self.N = int(duration * SR)
        self.dur = duration
        vo, vsr = sf.read(self.audio / "voice.wav", dtype="float32")
        assert vsr == SR
        self.voice = np.zeros(self.N, dtype="float32")
        self._place(self.voice, vo, vo_start)
        self.sfx = np.zeros(self.N, dtype="float32")

    def _place(self, track, clip, start, gain=1.0):
        i = int(round(start * SR))
        if i >= self.N or i + len(clip) <= 0:
            return
        a = max(0, -i)
        i = max(0, i)
        j = min(self.N, i + len(clip) - a)
        track[i:j] += clip[a: a + j - i] * gain

    def add(self, clip, start, gain=0.3):
        self._place(self.sfx, clip, start, gain)

    def write(self):
        sfx = soft(self.sfx)
        sf.write(self.audio / "sfx.wav", np.clip(sfx, -1, 1), SR)
        (self.root / "out").mkdir(exist_ok=True)
        sf.write(self.root / "out" / "voice-and-sfx-no-music.wav", np.clip(self.voice + sfx, -1, 1), SR)
        print("audio written", self.dur, "s, sfx peak", round(float(np.abs(sfx).max()), 3))
