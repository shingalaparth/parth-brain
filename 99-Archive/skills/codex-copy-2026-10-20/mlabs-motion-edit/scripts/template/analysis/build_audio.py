"""Builds public/audio/sfx.wav and out/voice-and-sfx-no-music.wav (music.wav only if music-raw.wav exists; default: no music) for Motion Edit of MLabs 1.
The voiceover (public/audio/voice.wav) comes from analysis/tighten_voice.py and starts at 0.2 s in the edit.
Run: python analysis/build_audio.py   (after python analysis/make_music.py)
"""
from pathlib import Path
import json
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "public" / "audio"
SR = 48000
DURATION = float(sys.argv[1]) if len(sys.argv) > 1 else 34.6  # = root data-duration
VO_START = 0.2
N = int(DURATION * SR)
rng = np.random.default_rng(7)


def place(track, clip, start, gain=1.0):
    i = int(round(start * SR))
    j = min(N, i + len(clip))
    track[i:j] += clip[: j - i] * gain


vo, vsr = sf.read(AUDIO / "voice.wav", dtype="float32")
assert vsr == SR
voice = np.zeros(N, dtype="float32")
place(voice, vo, VO_START)


def env(n, attack, release_curve=4.0):
    a = max(1, int(attack * n))
    e = np.ones(n, dtype="float32")
    e[:a] = np.linspace(0, 1, a) ** 2
    e[a:] = np.exp(-release_curve * np.linspace(0, 1, n - a))
    return e


def band(x, lo, hi):
    sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x).astype("float32")


def whoosh(dur=0.45, lo=300, hi=3200, peak_at=0.6):
    n = int(dur * SR)
    noise = rng.standard_normal(n).astype("float32")
    # sweep: blend of low and high band so the tone rises then falls
    low = band(noise, lo, lo * 3)
    high = band(noise, hi / 3, hi)
    t = np.linspace(0, 1, n)
    mix = low * (1 - t) + high * t
    shape = np.where(t < peak_at, (t / peak_at) ** 2, np.exp(-5 * (t - peak_at) / (1 - peak_at)))
    out = mix * shape
    return out / (np.abs(out).max() + 1e-9)


def pop(f0=520, f1=180, dur=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 40)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 28)).astype("float32")


def thud(f0=110, dur=0.25):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 45 + (f0 - 45) * np.exp(-t * 25)
    ph = 2 * np.pi * np.cumsum(f) / SR
    click = band(rng.standard_normal(n).astype("float32"), 800, 4000) * np.exp(-t * 180) * 0.25
    return (np.sin(ph) * np.exp(-t * 14) + click).astype("float32")


def tick(dur=0.05):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (band(rng.standard_normal(n).astype("float32"), 2000, 9000) * np.exp(-t * 120)).astype("float32")


def clink(base=2300, dur=0.35):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n, dtype="float32")
    for k, a in [(1.0, 1.0), (1.47, 0.6), (2.31, 0.45), (3.12, 0.25)]:
        out += a * np.sin(2 * np.pi * base * k * t) * np.exp(-t * (14 + 6 * k))
    return out / np.abs(out).max()


def chime(f=880, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t) + 0.25 * np.sin(2 * np.pi * f * 2 * t)
    out *= np.exp(-t * 3.2) * np.minimum(1, t * 60)
    return (out / np.abs(out).max()).astype("float32")


def buzz(dur=0.07):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sq = np.sign(np.sin(2 * np.pi * 120 * t)) * 0.5 + band(rng.standard_normal(n).astype("float32"), 1500, 6000) * 0.6
    return (sq * np.exp(-t * 30)).astype("float32")


def riser(dur=0.9):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    noise = band(rng.standard_normal(n).astype("float32"), 400, 7000)
    out = noise * t ** 2.5
    return out / np.abs(out).max()


def boom(dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 38 + 60 * np.exp(-t * 6)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 3)).astype("float32")


sfx = np.zeros(N, dtype="float32")
W = 0.28
events = [
    (0.18, whoosh(0.4, 200, 2400, 0.7), W * 0.8), (0.55, thud(120), 0.30), (0.5, pop(700, 300, 0.08), 0.18),
    (1.05, whoosh(0.4, 300, 3000, 0.6), W * 0.7), (1.42, thud(110), 0.24), (1.58, thud(100), 0.24), (1.38, pop(700, 300, 0.08), 0.18),
    (2.0, pop(560, 220), 0.3), (2.44, pop(700, 300, 0.08), 0.18),
    (3.08, whoosh(0.35, 300, 3000, 0.3), W * 0.5), (3.42, whoosh(0.7, 2400, 300, 0.5), W * 0.7),
    (4.36, whoosh(0.3, 300, 3000, 0.3), W * 0.4),
    (5.84, pop(700, 300, 0.08), 0.22), (5.88, whoosh(0.45, 250, 2600, 0.6), W * 0.6),
    (7.66, pop(700, 300, 0.08), 0.22), (7.66, whoosh(0.45, 250, 3000, 0.6), W * 0.6),
    (8.9, pop(700, 300, 0.08), 0.22), (9.25, thud(120), 0.24), (9.65, thud(110), 0.24), (10.05, thud(100), 0.24),
    (11.34, whoosh(0.5, 200, 2400, 0.6), W * 0.6), (11.82, whoosh(0.4, 500, 6000, 0.4), W * 0.8),
    (12.32, thud(120), 0.28), (13.28, whoosh(0.22, 1500, 8000, 0.5), W * 0.6),
    (13.84, whoosh(0.3, 300, 3000, 0.3), W * 0.4),
    (21.96, whoosh(0.5, 3000, 300, 0.3), W * 0.8), (22.35, thud(90), 0.22), (22.5, thud(80), 0.18),
    (22.86, whoosh(0.3, 300, 3000, 0.3), W * 0.4), (23.2, thud(120), 0.26),
    (24.42, whoosh(0.5, 200, 2400, 0.7), W * 0.8), (24.95, buzz(), 0.18), (25.05, buzz(), 0.14), (25.1, whoosh(0.5, 3000, 250, 0.3), W * 0.7),
    (25.78, whoosh(0.3, 300, 3000, 0.3), W * 0.4),
    (26.96, whoosh(0.5, 250, 3200, 0.6), W * 0.8), (27.32, thud(140), 0.32), (27.62, chime(880, 1.0), 0.10),
    (28.5, riser(0.3), 0.16), (28.78, boom(), 0.42), (28.95, chime(660, 1.8), 0.10),
    (29.6, pop(820, 380, 0.09), 0.22), (30.3, chime(1320, 0.6), 0.05),
]
for k in range(14):  # infrastructure blocks landing
    events.append((14.48 + k * 0.085, thud(150 - k * 3, 0.15), 0.12))
for at in [16.16, 16.84, 17.5, 18.3, 19.1, 20.1]:  # list beats
    events.append((at - 0.06, whoosh(0.32, 400, 4500, 0.55), W * 0.55))
    events.append((at + 0.3, pop(760, 320, 0.07), 0.16))
for start, clip, gain in events:
    place(sfx, clip, start, gain)

# ---------- music ----------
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

sf.write(AUDIO / "sfx.wav", np.clip(sfx, -1, 1), SR)
if music is not None:
    sf.write(AUDIO / "music.wav", music, SR)
(ROOT / "out").mkdir(exist_ok=True)
sf.write(ROOT / "out" / "voice-and-sfx-no-music.wav", np.clip(voice + sfx, -1, 1), SR)
print("audio written", DURATION, "s")
