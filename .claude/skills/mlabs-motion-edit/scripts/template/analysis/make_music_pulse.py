"""Music for Motion Edit of MLabs 2 (procedural, deterministic) -> public/audio/music-raw.wav

usage: python analysis/make_music.py [duration_seconds]
Shape (video time): 0-3.2 hook = low drone + riser into the trap snap | 3.2-14.6 story = Am-F-C-G pads,
soft kick on the beat | 14.6-16.2 "REAL SCALING?" = drop to drone only | 16.2-end solution = same chords
brighter, kick + offbeat pluck arpeggio.  Local MusicGen cannot load on this PC (out of memory).
"""
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, sawtooth

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 43.6
N = int(DUR * SR)
BPM = 104
BEAT = 60 / BPM
rng = np.random.default_rng(23)
t_all = np.arange(N) / SR


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc):
    return sosfilt(butter(2, fc, fs=SR, output="sos"), x)


def env_window(a, b, fade=0.25):
    e = np.clip((t_all - a) / fade, 0, 1) * np.clip((b - t_all) / fade, 0, 1)
    return e


HOOK_END, Q_START, Q_END = 3.2, 14.55, 16.2
CHORDS = [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [48, 52, 55, 60, 64], [43, 50, 55, 59, 62]]  # Am F C G
CHORD_LEN = 4 * BEAT

pad = np.zeros(N)
sub = np.zeros(N)
pluck = np.zeros(N)
kick = np.zeros(N)

# chords from the end of the hook
start = HOOK_END
ci = 0
while start < DUR:
    chord = CHORDS[ci % 4]
    i0 = int(start * SR)
    i1 = min(N, int((start + CHORD_LEN + 1.2) * SR))
    t = np.arange(i1 - i0) / SR
    length = CHORD_LEN + 1.2
    env = np.minimum(1, t / 0.5) * np.clip((length - t) / 1.2, 0, 1)
    seg = np.zeros(i1 - i0)
    for m in chord:
        for det in (-0.08, 0.0, 0.08):
            seg += sawtooth(2 * np.pi * midi(m + det) * t + rng.uniform(0, 6.28)) * 0.33
    bright = 1300 if start < Q_END else 2200
    pad[i0:i1] += lp(seg, bright) * env * 0.1
    sub[i0:i1] += np.sin(2 * np.pi * midi(chord[0] - 12) * t) * env * 0.22
    if start >= Q_END - 0.01:  # solution: offbeat pluck arpeggio
        for k in range(8):
            nt = start + k * BEAT / 2
            if nt >= DUR:
                break
            note = chord[[1, 3, 2, 4, 2, 3, 1, 4][k]] + 12
            j0 = int(nt * SR)
            j1 = min(N, j0 + int(0.7 * SR))
            tt = np.arange(j1 - j0) / SR
            tone = np.sin(2 * np.pi * midi(note) * tt) + 0.3 * np.sin(4 * np.pi * midi(note) * tt) * np.exp(-tt * 10)
            pluck[j0:j1] += tone * np.exp(-tt * 6) * np.minimum(1, tt * 400) * 0.06
    start += CHORD_LEN
    ci += 1

# soft kick on every beat (story + solution), not in the hook or the question drop
bt = HOOK_END
while bt < DUR - 1.0:
    if not (Q_START - 0.05 <= bt < Q_END):
        j0 = int(bt * SR)
        j1 = min(N, j0 + int(0.35 * SR))
        tt = np.arange(j1 - j0) / SR
        f = 48 + 70 * np.exp(-tt * 30)
        kick[j0:j1] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 11) * 0.5
    bt += BEAT

# hook drone + riser into the snap, and the drone under the question
drone = (np.sin(2 * np.pi * 55 * t_all) + 0.5 * np.sin(2 * np.pi * 82.4 * t_all)) * 0.18
drone *= env_window(0, HOOK_END + 0.2, 0.2) + env_window(Q_START, Q_END + 0.1, 0.1)
noise = lp(rng.standard_normal(N), 5000)
riser = noise * np.clip((t_all - 0.6) / 1.5, 0, 1) ** 2 * (t_all < 2.08) * 0.12

mix = pad + sub + pluck + kick + drone + riser
ir_len = int(1.8 * SR)
ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 3.2)
ir = lp(ir, 6000)
ir /= np.sqrt((ir ** 2).sum())
mix = mix * 0.8 + fftconvolve(mix, ir)[:N] * 0.35
mix = lp(mix, 10000)
mix *= np.minimum(1, t_all / 0.05) * np.clip((DUR - t_all) / 1.5, 0, 1)
mix /= np.abs(mix).max() + 1e-9
sf.write(ROOT / "public" / "audio" / "music-raw.wav", (mix * 0.89).astype("float32"), SR)
print("music written", DUR, "s")
