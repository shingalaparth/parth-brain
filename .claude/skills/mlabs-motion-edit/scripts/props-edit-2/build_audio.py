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
DURATION = float(sys.argv[1]) if len(sys.argv) > 1 else 43.6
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


def snap():
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    click = band(rng.standard_normal(n).astype("float32"), 2500, 12000) * np.exp(-t * 90)
    clang = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in [(1870, 18), (2950, 24), (4410, 30)])
    body = np.sin(2 * np.pi * (60 + 120 * np.exp(-t * 30)) * t) * np.exp(-t * 9)
    out = click * 1.0 + clang * 0.35 + body * 0.9
    return (out / np.abs(out).max()).astype("float32")


def blip(f=1320, dur=0.09):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 40) * np.minimum(1, t * 800)).astype("float32")


def lockclick():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    a = band(rng.standard_normal(n).astype("float32"), 3000, 9000) * np.exp(-t * 160)
    b = np.sin(2 * np.pi * 900 * t) * np.exp(-t * 35)
    return ((a + 0.5 * b) / 1.5).astype("float32")


events = [
    (0.0, whoosh(0.6, 200, 3000, 0.25), W * 0.9), (0.0, boom(0.9), 0.25),
    (2.08, snap(), 0.55), (2.08, boom(1.0), 0.35),
    (2.96, whoosh(0.5, 300, 5000, 0.5), W),            # wipe 1
    (3.3, thud(120), 0.22), (3.42, thud(110), 0.22), (3.54, thud(100), 0.22),
    (4.2, pop(620, 260), 0.3), (4.9, thud(120), 0.2), (5.02, thud(110), 0.2), (5.14, thud(100), 0.2),
    (6.07, pop(560, 230), 0.28), (6.16, pop(600, 240), 0.26), (6.25, pop(640, 250), 0.26),
    (6.52, whoosh(0.3, 300, 3000, 0.3), W * 0.4),
    (6.77, whoosh(0.9, 300, 2800, 0.8), W * 0.45), (8.45, whoosh(1.4, 250, 2000, 0.8), W * 0.4),
    (12.04, whoosh(0.8, 300, 1800, 0.6), W * 0.3), (13.74, lockclick(), 0.45), (13.76, thud(70), 0.3),
    (14.36, whoosh(0.5, 300, 5000, 0.5), W),           # wipe 2
    (15.08, boom(0.8), 0.32), (15.5, boom(0.8), 0.32), (15.68, whoosh(0.3, 1500, 7000, 0.5), W * 0.4),
    (15.96, whoosh(0.5, 300, 5000, 0.5), W),           # wipe 3
    (16.15, whoosh(0.6, 200, 2400, 0.6), W * 0.6), (18.88, thud(150), 0.3), (18.9, chime(784, 0.8), 0.08),
    (19.5, whoosh(0.3, 300, 3000, 0.3), W * 0.4),
    (19.76, pop(700, 300, 0.08), 0.2), (20.77, pop(820, 330, 0.09), 0.24), (21.0, pop(700, 300, 0.08), 0.18), (21.15, pop(700, 300, 0.08), 0.18),
    (22.3, whoosh(0.3, 300, 3000, 0.3), W * 0.4), (22.5, whoosh(0.5, 2000, 250, 0.4), W * 0.5),
    (23.28, thud(120), 0.24), (23.43, thud(110), 0.24), (23.58, thud(100), 0.24), (25.2, chime(1047, 1.2), 0.1),
    (25.98, whoosh(0.3, 300, 3000, 0.3), W * 0.4), (26.15, whoosh(0.5, 300, 3000, 0.6), W * 0.6),
    (26.58, thud(120), 0.2), (26.68, thud(110), 0.2), (26.78, thud(100), 0.2),
    (30.2, thud(90), 0.2), (30.94, buzz(0.12), 0.2), (30.94, pop(300, 120, 0.12), 0.25),
    (31.11, whoosh(0.5, 300, 5000, 0.5), W),           # wipe 4
    (31.5, boom(1.2), 0.38), (31.55, chime(660, 1.6), 0.1), (33.76, pop(820, 380, 0.09), 0.22),
    (40.2, blip(880), 0.16), (40.38, blip(1175), 0.16), (40.52, chime(1568, 1.0), 0.12),
]
for k in range(36):  # AI workflow dots arriving
    at = 20.9 + k * 0.37
    if at < 22.3:
        events.append((at, blip(1400 + 200 * (k % 3), 0.06), 0.05))
for k in range(18):  # conveyor ticks, speeding up
    at = 26.6 + 4.4 * (k / 18) ** 0.75
    events.append((at, tick(0.03), 0.12))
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
