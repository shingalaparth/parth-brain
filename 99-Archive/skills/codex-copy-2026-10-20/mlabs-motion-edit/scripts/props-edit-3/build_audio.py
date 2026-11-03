"""Builds public/audio/sfx.wav and out/voice-and-sfx-no-music.wav (music.wav only if music-raw.wav exists; default: no music) for Motion Edit of MLabs 3 (the profit leak).
The voiceover (public/audio/voice.wav) comes from analysis/tighten_voice.py and starts at 0.2 s in the edit.
Run: python analysis/make_music_leak.py 36.6 && python analysis/build_audio.py 36.6
"""
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "public" / "audio"
SR = 48000
DURATION = float(sys.argv[1]) if len(sys.argv) > 1 else 36.6  # = root data-duration
VO_START = 0.2
N = int(DURATION * SR)
rng = np.random.default_rng(7)


def place(track, clip, start, gain=1.0):
    i = int(round(start * SR))
    if i >= N:
        return
    j = min(N, i + len(clip))
    track[i:j] += clip[: j - i] * gain


vo, vsr = sf.read(AUDIO / "voice.wav", dtype="float32")
assert vsr == SR
voice = np.zeros(N, dtype="float32")
place(voice, vo, VO_START)


def band(x, lo, hi):
    sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x).astype("float32")


def noise(n):
    return rng.standard_normal(n).astype("float32")


def whoosh(dur=0.45, lo=300, hi=3200, peak_at=0.6):
    n = int(dur * SR)
    low = band(noise(n), lo, lo * 3)
    high = band(noise(n), hi / 3, hi)
    t = np.linspace(0, 1, n)
    mix = low * (1 - t) + high * t
    shape = np.where(t < peak_at, (t / peak_at) ** 2, np.exp(-5 * (t - peak_at) / (1 - peak_at)))
    out = mix * shape
    return out / (np.abs(out).max() + 1e-9)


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
    return (out / np.abs(out).max()).astype("float32")


def chime(f=880, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t) + 0.25 * np.sin(2 * np.pi * f * 2 * t)
    out *= np.exp(-t * 3.2) * np.minimum(1, t * 60)
    return (out / np.abs(out).max()).astype("float32")


def buzz(dur=0.07):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sq = np.sign(np.sin(2 * np.pi * 120 * t)) * 0.5 + band(noise(n), 1500, 6000) * 0.6
    return (sq * np.exp(-t * 30)).astype("float32")


def riser(dur=0.9):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    out = band(noise(n), 400, 7000) * t ** 2.5
    return (out / np.abs(out).max()).astype("float32")


def boom(dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 38 + 60 * np.exp(-t * 6)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)).astype("float32")


def blip(f=1320, dur=0.09):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 40) * np.minimum(1, t * 800)).astype("float32")


def lockclick():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    a = band(noise(n), 3000, 9000) * np.exp(-t * 160)
    b = np.sin(2 * np.pi * 900 * t) * np.exp(-t * 35)
    return ((a + 0.5 * b) / 1.5).astype("float32")


def clank(f=620, dur=0.5):
    """metal pipe hit: inharmonic ring + noise click + low body"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    ring = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, d in [(1, 14), (1.52, 18), (2.43, 24), (3.7, 30)])
    click = band(noise(n), 1500, 9000) * np.exp(-t * 120)
    body = np.sin(2 * np.pi * (70 + 110 * np.exp(-t * 35)) * t) * np.exp(-t * 12)
    out = ring * 0.35 + click * 0.9 + body * 0.9
    return (out / np.abs(out).max()).astype("float32")


def hiss(dur=0.5, lo=2500, hi=9500):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    env = np.minimum(1, t * 14) * np.exp(-2.2 * t)
    out = band(noise(n), lo, hi) * env
    return (out / np.abs(out).max()).astype("float32")


def ping(f=1500, dur=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 14)
    return (out * np.minimum(1, t * 800)).astype("float32")


def sting(dur=0.7):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = (np.sin(2 * np.pi * 466 * t) + np.sin(2 * np.pi * 494 * t) + 0.5 * np.sin(2 * np.pi * 233 * t)) * np.exp(-t * 4) * np.minimum(1, t * 90)
    return (out / np.abs(out).max()).astype("float32")


def sweep(dur, f0, f1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    env = np.minimum(1, t / 0.15) * np.clip((dur - t) / 0.2, 0, 1)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env).astype("float32")


def liquid(dur=0.6):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    x = noise(n)
    out = np.zeros(n, dtype="float32")
    for k, (lo, hi) in enumerate([(150, 700), (400, 1800), (900, 4200)]):
        seg_env = np.exp(-((t - (0.3 + 0.25 * k)) ** 2) / 0.05)
        out += band(x, lo, hi) * seg_env
    return (out / np.abs(out).max()).astype("float32")


def rev(clip):
    return clip[::-1].copy()


sfx = np.zeros(N, dtype="float32")
W = 0.3


def shower(t0, t1, per_sec, gain):
    """random coin clinks between t0 and t1"""
    cnt = int((t1 - t0) * per_sec)
    for _ in range(cnt):
        place(sfx, clink(1800 + rng.uniform(0, 2200), 0.28), rng.uniform(t0, t1), gain * rng.uniform(0.4, 1.0))


def hiss_bed(t0, t1, gain):
    n = int((t1 - t0) * SR)
    t = np.arange(n) / SR
    mod = 0.65 + 0.35 * np.sin(2 * np.pi * 0.4 * t + 1)
    env = np.minimum(1, t / 0.4) * np.clip(((t1 - t0) - t) / 0.4, 0, 1)
    place(sfx, (band(noise(n), 3000, 9000) * mod * env).astype("float32"), t0, gain)


OPEN = [3.56, 4.66, 5.68, 6.74, 8.72]

# ---------- hook: coin rain, dive, 3X boom, profit stuck, pull back ----------
shower(0.0, 0.58, 16, 0.06)
place(sfx, whoosh(1.0, 300, 6500, 0.55), 0.32, W * 1.3)
place(sfx, boom(1.3), 0.58, 0.4)
place(sfx, thud(85), 0.58, 0.32)
place(sfx, chime(660, 1.4), 0.6, 0.10)
shower(0.6, 1.5, 38, 0.08)
place(sfx, pop(700, 300, 0.08), 1.62, 0.16)
place(sfx, thud(70), 2.12, 0.3)
place(sfx, tick(), 2.45, 0.2)
place(sfx, boom(0.9), 2.62, 0.25)
shower(1.6, 3.4, 8, 0.05)
place(sfx, rev(whoosh(0.95, 300, 3500, 0.5)), 3.0, W * 1.2)

# ---------- the five leaks ----------
for o in OPEN:
    place(sfx, clank(), o, 0.5)
    place(sfx, hiss(0.55), o, 0.22)
    shower(o, o + 0.7, 20, 0.09)
    place(sfx, pop(700, 300, 0.08), o + 0.2, 0.16)
place(sfx, tick(), 7.44, 0.2)
place(sfx, tick(), 9.16, 0.2)
hiss_bed(3.8, 11.9, 0.05)
place(sfx, riser(0.8), 10.25, 0.2)
place(sfx, boom(1.1), 11.04, 0.42)
place(sfx, thud(100), 11.04, 0.3)
place(sfx, buzz(0.15), 11.04, 0.2)

# ---------- three brands ----------
place(sfx, whoosh(0.5, 300, 3500, 0.5), 11.8, W * 0.8)
place(sfx, pop(520, 200), 12.02, 0.25)
place(sfx, pop(560, 220), 12.14, 0.25)
place(sfx, tick(), 13.0, 0.2)
place(sfx, chime(880, 1.0), 13.2, 0.1)
hiss_bed(12.2, 14.0, 0.05)

# ---------- exact cause? / costs up / profit stuck ----------
for i in range(5):
    place(sfx, pop(900, 500, 0.09), 15.0 + i * 0.09, 0.14)
place(sfx, sting(), 15.46, 0.3)
place(sfx, riser(0.9), 16.0, 0.2)
shower(16.3, 17.5, 28, 0.08)
place(sfx, pop(700, 300, 0.08), 16.35, 0.2)
place(sfx, thud(80), 17.42, 0.35)
place(sfx, blip(520, 0.12), 17.42, 0.2)
place(sfx, blip(520, 0.12), 17.66, 0.2)
hiss_bed(14.2, 20.6, 0.07)
place(sfx, tick(), 18.92, 0.2)
place(sfx, thud(60), 19.62, 0.4)
place(sfx, clank(380), 19.62, 0.38)
place(sfx, boom(0.8), 19.62, 0.3)

# ---------- the audit ----------
place(sfx, whoosh(0.5, 300, 3500, 0.5), 20.6, W * 0.6)
place(sfx, sweep(1.1, 220, 1900), 20.95, 0.1)
place(sfx, chime(784, 1.0), 21.0, 0.12)
place(sfx, pop(820, 380), 21.2, 0.2)
for t0 in (22.5, 23.2, 24.28):
    place(sfx, ping(), t0, 0.2)
    place(sfx, pop(700, 300, 0.08), t0 + 0.02, 0.18)
place(sfx, rev(whoosh(0.5, 3000, 300, 0.5)), 25.5, W * 0.7)
for t0 in (26.93, 27.2, 27.45, 27.7, 27.95):
    place(sfx, blip(1100, 0.07), t0, 0.14)
place(sfx, lockclick(), 28.05, 0.4)
place(sfx, chime(1175, 1.2), 28.06, 0.1)
place(sfx, pop(820, 380), 28.02, 0.2)

# ---------- flood -> ticket ----------
place(sfx, liquid(0.6), 28.4, 0.45)
for _ in range(10):
    place(sfx, blip(rng.uniform(400, 1000), 0.06), rng.uniform(28.45, 29.0), 0.1)
place(sfx, whoosh(0.45, 300, 3500, 0.3), 28.62, W * 0.6)
place(sfx, thud(90), 29.22, 0.4)
place(sfx, band(noise(int(0.2 * SR)), 600, 3000) * np.exp(-np.arange(int(0.2 * SR)) / SR * 18), 29.2, 0.2)
place(sfx, pop(640, 280), 28.95, 0.2)
place(sfx, tick(), 29.1, 0.2)
place(sfx, thud(120), 29.68, 0.3)
place(sfx, pop(820, 380), 29.98, 0.22)
place(sfx, chime(1047, 1.0), 29.98, 0.1)
place(sfx, tick(), 30.62, 0.2)
place(sfx, tick(), 31.9, 0.2)
place(sfx, tick(), 33.0, 0.2)
place(sfx, whoosh(0.3, 1500, 7000, 0.5), 33.26, 0.12)
place(sfx, tick(), 34.6, 0.2)
place(sfx, chime(660, 2.5), 34.7, 0.08)

# ---------- music: ducked under the voice ----------
music = None
if (AUDIO / "music-raw.wav").exists():  # default: NO music (Parth adds it in CapCut). Only built when music-raw.wav exists.
    m, msr = sf.read(AUDIO / "music-raw.wav", dtype="float32")
    if m.ndim > 1:
        m = m.mean(axis=1)
    m = resample_poly(m, SR, msr).astype("float32") if msr != SR else m
    m = np.pad(m, (0, max(0, N - len(m))))[:N]
    m /= np.abs(m).max() + 1e-9
    win = int(0.25 * SR)
    cs = np.concatenate([[0.0], np.cumsum(np.abs(voice), dtype="float64")])
    venv = np.interp(np.arange(N), np.arange(N) + win // 2, (cs[np.minimum(np.arange(N) + win, N)] - cs[np.arange(N)]) / win)
    venv = np.clip(venv / (venv.max() + 1e-9) * 4, 0, 1)
    gain = 0.30 - 0.12 * venv
    t = np.arange(N) / SR
    gain *= np.clip(t / 0.6, 0, 1) * np.clip((DURATION - t) / 1.6, 0, 1)
    music = m * gain

def soft(x, th=0.8):
    """smooth limiter: samples above th are compressed toward 1 instead of hard-clipping"""
    y = x.copy()
    m = np.abs(y) > th
    y[m] = np.sign(y[m]) * (th + (1 - th) * np.tanh((np.abs(y[m]) - th) / (1 - th)))
    return y


sfx = soft(sfx)
sf.write(AUDIO / "sfx.wav", np.clip(sfx, -1, 1), SR)
if music is not None:
    sf.write(AUDIO / "music.wav", music, SR)
(ROOT / "out").mkdir(exist_ok=True)
sf.write(ROOT / "out" / "voice-and-sfx-no-music.wav", np.clip(voice + sfx, -1, 1), SR)
print("audio written", DURATION, "s")
