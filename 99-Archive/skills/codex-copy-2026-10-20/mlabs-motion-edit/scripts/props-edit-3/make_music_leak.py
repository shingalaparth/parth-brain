"""Music for Motion Edit of MLabs 3 (the profit leak): procedural, deterministic -> public/audio/music-raw.wav

usage: python analysis/make_music_leak.py [duration_seconds]
Sections (video time):  0-3.5 hook: low drone + riser + heartbeat | 3.5-11.9 leaks: A-minor marimba ostinato, kick, ticking hats
| 11.9-14.1 three brands: bright pentatonic arps | 14.1-16.3 exact cause?: kicks drop out, tense cluster + sparse drips
| 16.3-20.6 costs up / profit stuck: kick returns, rising filter, riser into the stamp | 20.6-28.9 audit: warm F-C-G-Am, plucks
| 28.9-end ticket: brighter C-G-Am-F, claps, final chord fades out.   (Local MusicGen cannot load on this PC.)
"""
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, sawtooth

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 36.6
N = int(DUR * SR)
BPM = 100
BEAT = 60 / BPM
rng = np.random.default_rng(31)
t_all = np.arange(N) / SR

HOOK_END, LEAK_END, ALAG_END, SUSP_END, COST_END, AUDIT_END = 3.5, 11.9, 14.1, 16.3, 20.6, 28.9


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc):
    return sosfilt(butter(2, fc, fs=SR, output="sos"), x)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)


pad, bass, pluck, kick, hat, fx = (np.zeros(N) for _ in range(6))


def add(buf, start, sig, gain=1.0):
    i = int(round(start * SR))
    if i >= N or i + len(sig) <= 0:
        return
    j = min(N, i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def pad_chord(start, dur, notes, bright=1300, gain=0.1, trem=0.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    seg = np.zeros(n)
    for m in notes:
        for det in (-0.08, 0.0, 0.08):
            seg += sawtooth(2 * np.pi * midi(m + det) * t + rng.uniform(0, 6.28)) * 0.33
    seg = lp(seg, bright)
    env = np.minimum(1, t / 0.35) * np.clip((dur - t) / 0.7, 0, 1)
    if trem:
        env *= 0.7 + 0.3 * np.sin(2 * np.pi * trem * t)
    add(pad, start, seg * env * gain)


def bass_note(start, dur, m, gain=0.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(m)
    sig = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    add(bass, start, sig * np.exp(-t * 4.0) * np.minimum(1, t * 200) * gain)


def marimba(start, m, gain=0.08):
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    f = midi(m)
    sig = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.45 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 22) + 0.2 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 40)
    add(pluck, start, sig * np.minimum(1, t * 400) * gain)


def pluck_note(start, m, gain=0.06):
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = midi(m)
    sig = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 10)
    add(pluck, start, sig * np.exp(-t * 6.5) * np.minimum(1, t * 400) * gain)


def kick_hit(start, gain=0.45):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 46 + 74 * np.exp(-t * 30)
    add(kick, start, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * gain)


def hat_hit(start, gain=0.05):
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    add(hat, start, bp(rng.standard_normal(n), 6000, 12000) * np.exp(-t * 55) * gain)


def clap_hit(start, gain=0.09):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    env = np.exp(-t * 28) + 0.6 * np.exp(-np.maximum(0, t - 0.02) * 60)
    add(hat, start, bp(rng.standard_normal(n), 1200, 5500) * env * gain)


def drip(start, m, gain=0.07):
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = midi(m) * (1 + 0.5 * np.exp(-t * 45))
    add(fx, start, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * np.minimum(1, t * 600) * gain)


# ---------- hook: drone, riser, heartbeat ----------
drone = (np.sin(2 * np.pi * 55 * t_all) + 0.5 * np.sin(2 * np.pi * 82.4 * t_all) + 0.25 * np.sin(2 * np.pi * 110 * t_all)) * 0.17
drone *= np.clip((HOOK_END + 0.25 - t_all) / 0.25, 0, 1) * np.clip(t_all / 0.05, 0, 1)
noise = lp(rng.standard_normal(N), 6000)
riser = noise * np.clip((t_all - 0.9) / 2.5, 0, 1) ** 2.2 * (t_all < HOOK_END) * 0.11
kick_hit(0.58, 0.75)
for k, bt in enumerate([1.2, 1.8, 2.4, 3.0]):
    kick_hit(bt, 0.28 + 0.04 * k)
for bt, m in [(0.15, 69), (0.9, 72), (1.55, 76), (2.15, 72), (2.75, 76), (3.2, 81)]:
    marimba(bt, m, 0.05)

# ---------- chord grids ----------
AM, F_, DM, E_ = [45, 52, 57, 60], [41, 48, 53, 57], [38, 50, 53, 57], [40, 47, 52, 56]
CM, GM = [48, 55, 60, 64], [43, 50, 55, 59]
ROOT_OF = lambda ch: ch[0] - 12


def chord_run(t0, t1, chords, bright, gain, beats=4):
    t, i = t0, 0
    while t < t1 - 0.05:
        ch = chords[i % len(chords)]
        d = min(beats * BEAT, t1 - t)
        pad_chord(t, d + 0.5, ch, bright, gain)
        i += 1
        t += beats * BEAT


def rhythm(t0, t1, root_m, kick_gain, hat_gain, bass_gain, pattern8=None, root_fn=None):
    beat = 0
    t = t0
    while t < t1 - 0.01:
        kick_hit(t, kick_gain) if kick_gain else None
        r = root_fn(t) if root_fn else root_m
        bass_note(t, BEAT * 0.9, r, bass_gain)
        if hat_gain:
            hat_hit(t + BEAT / 2, hat_gain)
        if pattern8:
            for h in (0, 1):
                m = pattern8[(beat * 2 + h) % len(pattern8)]
                marimba(t + h * BEAT / 2, m, 0.065 if h == 0 else 0.045)
        beat += 1
        t += BEAT


# ---------- leaks: A-minor marimba ostinato ----------
chord_run(HOOK_END, LEAK_END, [AM, F_, DM, E_], 1100, 0.085)
roots = [45, 41, 38, 40]
rhythm(HOOK_END + 0.1, LEAK_END, 33, 0.4, 0.045, 0.16, [69, 72, 76, 79, 76, 72, 76, 72],
       root_fn=lambda t: roots[int((t - HOOK_END) // (4 * BEAT)) % 4] - 12)
for o, m in zip([3.56, 4.66, 5.68, 6.74, 8.72], [88, 91, 93, 95, 96]):
    drip(o, m, 0.09)
drip(11.04, 57, 0.12)

# ---------- three brands: bright pentatonic ----------
chord_run(LEAK_END, ALAG_END, [CM, GM], 2200, 0.08)
rhythm(LEAK_END, ALAG_END, 36, 0.36, 0.05, 0.14, [72, 76, 79, 84, 79, 76, 79, 76])

# ---------- exact cause?: tension ----------
pad_chord(ALAG_END, SUSP_END - ALAG_END + 0.4, [45, 46, 52, 58], 700, 0.11, trem=5.0)
for bt, m in [(14.45, 84), (14.95, 79), (15.35, 86), (15.9, 81)]:
    drip(bt, m, 0.07)

# ---------- costs up / profit stuck: kick returns, filter rises ----------
t = SUSP_END
while t < COST_END - 0.01:
    u = (t - SUSP_END) / (COST_END - SUSP_END)
    kick_hit(t, 0.28 + 0.2 * u)
    bass_note(t, BEAT * 0.5, 33, 0.14)
    bass_note(t + BEAT / 2, BEAT * 0.4, 33, 0.1)
    hat_hit(t + BEAT / 2, 0.04 + 0.03 * u)
    hat_hit(t + BEAT * 0.25, 0.025 + 0.02 * u)
    t += BEAT
chord_run(SUSP_END, COST_END, [AM, F_, AM, E_], 900, 0.09)
sweep_n = int((COST_END - SUSP_END) * SR)
sweep_t = np.arange(sweep_n) / SR
sweep = sawtooth(2 * np.pi * np.cumsum(55 * (1 + 3 * (sweep_t / (COST_END - SUSP_END)) ** 2)) / SR) * 0.06
add(fx, SUSP_END, lp(sweep, 2500) * np.minimum(1, sweep_t / 0.5) * np.clip(((COST_END - SUSP_END) - sweep_t) / 0.2, 0, 1))
riser2 = noise * np.clip((t_all - 18.9) / 1.0, 0, 1) ** 2 * (t_all < 19.62) * 0.1
kick_hit(19.62, 0.8)
for q in (19.62, 19.7):
    bass_note(q, 0.9, 28, 0.3)

# ---------- audit: warm F - C - G - Am ----------
FM, CM2, GM2, AM2 = [53, 57, 60, 65], [48, 55, 60, 64], [43, 50, 55, 59], [45, 52, 57, 60]
chord_run(COST_END, AUDIT_END, [FM, CM2, GM2, AM2], 1600, 0.09)
arp = [65, 69, 72, 77, 72, 69, 72, 69]
rhythm(COST_END, AUDIT_END, 29, 0.3, 0.035, 0.15, arp, root_fn=lambda t: [41, 36, 31, 33][int((t - COST_END) // (4 * BEAT)) % 4] - 0)
for pt in (22.5, 23.2, 24.28):
    drip(pt, 96, 0.08)
for pt in (26.93, 27.2, 27.45, 27.7, 27.95):
    drip(pt, 100, 0.05)
drip(28.05, 105, 0.1)

# ---------- ticket: brighter C - G - Am - F, claps, final chord ----------
chord_run(AUDIT_END, DUR - 1.2, [CM2, GM2, AM2, FM], 2600, 0.085)
arp2 = [72, 76, 79, 84, 79, 76, 84, 79]
rhythm(AUDIT_END, DUR - 1.4, 36, 0.34, 0.045, 0.15, arp2, root_fn=lambda t: [36, 43, 33, 41][int((t - AUDIT_END) // (4 * BEAT)) % 4])
tc = AUDIT_END
while tc < DUR - 1.6:
    if int(round((tc - AUDIT_END) / BEAT)) % 2 == 1:
        clap_hit(tc, 0.08)
    tc += BEAT
pad_chord(DUR - 2.4, 2.4, [48, 55, 60, 64, 67], 2800, 0.1)
for m in (84, 88, 91):
    marimba(DUR - 2.3 + (m - 84) * 0.06, m, 0.06)

mix = pad + bass + pluck + kick + hat + fx + drone + riser + riser2
ir_len = int(1.8 * SR)
ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 3.2)
ir = lp(ir, 6000)
ir /= np.sqrt((ir ** 2).sum())
mix = mix * 0.8 + fftconvolve(mix, ir)[:N] * 0.32
mix = lp(mix, 11000)
mix *= np.minimum(1, t_all / 0.04) * np.clip((DUR - t_all) / 1.4, 0, 1)
mix /= np.abs(mix).max() + 1e-9
sf.write(ROOT / "public" / "audio" / "music-raw.wav", (mix * 0.89).astype("float32"), SR)
print("music written", DUR, "s")
