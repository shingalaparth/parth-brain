"""Synthesises a calm, premium ambient bed (warm pads + soft pluck arpeggio + sub) to public/audio/music-raw.wav.
Local MusicGen cannot load on this PC (out of memory), so the bed is generated procedurally. Deterministic.
"""
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, sawtooth

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 35.0  # video length + ~0.4 s
N = int(DUR * SR)
BPM = 96
BEAT = 60 / BPM
rng = np.random.default_rng(11)


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, fs=SR, output="sos"), x)


# D major colour: Dmaj9, Bm9, Gmaj9, Asus2/E — 2 bars each (8 beats)
CHORDS = [
    [50, 57, 61, 64, 66],   # D  A  C# E  F#
    [47, 54, 57, 61, 62],   # B  F# A  C# D
    [43, 50, 54, 57, 59],   # G  D  F# A  B
    [45, 52, 57, 59, 64],   # A  E  A  B  E
]
CHORD_LEN = 8 * BEAT

pad = np.zeros(N)
sub = np.zeros(N)
pluck = np.zeros(N)
t_all = np.arange(N) / SR

n_chords = int(np.ceil(DUR / CHORD_LEN)) + 1
for ci in range(n_chords):
    chord = CHORDS[ci % len(CHORDS)]
    start = ci * CHORD_LEN
    length = CHORD_LEN + 1.6  # overlap for crossfade
    i0 = int(start * SR)
    i1 = min(N, int((start + length) * SR))
    if i0 >= N:
        break
    t = np.arange(i1 - i0) / SR
    env = np.minimum(1, t / 1.1) * np.clip((length - t) / 1.6, 0, 1)
    seg = np.zeros(i1 - i0)
    for m in chord:
        for det in (-0.07, 0.0, 0.07):
            f = midi(m + det)
            seg += sawtooth(2 * np.pi * f * t + rng.uniform(0, 6.28)) * 0.33
    seg = lp(seg, 900)
    pad[i0:i1] += seg * env * 0.11
    # sub root
    f = midi(chord[0] - 12)
    sub[i0:i1] += np.sin(2 * np.pi * f * t) * env * 0.22

    # pluck arpeggio: eighth notes over chord tones an octave up
    pattern = [0, 2, 3, 4, 3, 2, 1, 3]
    for k in range(16):
        nt = start + k * BEAT / 2
        if nt >= DUR:
            break
        if k % 8 == 7:
            continue  # breathing gap
        note = chord[pattern[k % 8]] + 12
        f = midi(note)
        j0 = int(nt * SR)
        L = int(0.9 * SR)
        j1 = min(N, j0 + L)
        tt = np.arange(j1 - j0) / SR
        tone = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 9)
        vel = 0.75 + 0.25 * ((k * 7) % 5) / 4
        pluck[j0:j1] += tone * np.exp(-tt * 5.5) * np.minimum(1, tt * 400) * 0.075 * vel

# feedback delay on the pluck (dotted eighth)
d = int(0.75 * BEAT * SR)
delayed = np.zeros(N)
for rep, g in enumerate((0.35, 0.18, 0.09), start=1):
    delayed[d * rep:] += pluck[: N - d * rep] * g
pluck = lp(pluck + delayed, 5200)

mix = pad + sub + pluck
# small room/plate reverb: decaying filtered-noise impulse response
ir_len = int(2.2 * SR)
ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 2.8)
ir = lp(ir, 6000)
ir /= np.sqrt((ir ** 2).sum())
wet = fftconvolve(mix, ir)[:N]
mix = mix * 0.75 + wet * 0.45
mix = lp(mix, 9000)
mix *= np.minimum(1, t_all / 1.5) * np.clip((DUR - t_all) / 2.0, 0, 1)
mix /= np.abs(mix).max() + 1e-9
mix *= 0.89
sf.write(ROOT / "public" / "audio" / "music-raw.wav", mix.astype("float32"), SR)
print("music written", DUR, "s")
