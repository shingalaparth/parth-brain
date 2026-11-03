#!/usr/bin/env python3
"""Original, royalty-free background music for Diorin ads (synthesised, seeded, deterministic).

Usage:
  python3 -I make_music.py <out.wav> <seconds> <style>
Styles: pop (playful 112 bpm) · airy (minimal 92 bpm) · groove (104 bpm) · lofi (96 bpm, dusty)
Prints the bpm and the beat grid (first 16 beats), so visual hits can sit on the beat.
Layers: warm e-piano chords (I–vi–IV–V), sub bass, soft kick, clap/snap, hats, pluck arpeggio.
Ends with a 1.2s fade-out; starts with a 0.15s fade-in.
"""
import sys
import wave

import numpy as np

SR = 48000
STYLES = {
    #        bpm  key(Hz root)  drums  arp   swing  bright
    "pop":   (112, 261.63,      1.0,   1.0,  0.00,  1.0),
    "airy":  (92,  293.66,      0.35,  0.8,  0.00,  1.2),
    "groove": (104, 220.00,     0.9,   0.6,  0.12,  0.9),
    "lofi":  (96,  246.94,      0.7,   0.5,  0.18,  0.6),
}
# I – vi – IV – V in semitones from the root (triad + 7th/9th colour)
PROG = [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 5]]


def env(n, a, d, s=0.0):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * (s + (1 - s) * np.exp(-t / max(d, 1e-4)))
    return e


def epiano(f, n, bright):
    t = np.arange(n) / SR
    tone = sum(
        (amp * bright ** (k - 1)) * np.sin(2 * np.pi * f * k * t + 0.3 * k)
        for k, amp in ((1, 1.0), (2, 0.42), (3, 0.16), (4, 0.07))
    )
    tone += 0.25 * np.sin(2 * np.pi * f * 1.003 * t)  # gentle chorus
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.5 * t)
    return tone * trem * env(n, 0.01, 1.6, 0.25)


def pluck(f, n):
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(n, 0.002, 0.18)


def kick(n):
    t = np.arange(n) / SR
    f = 50 + 70 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.22)


def noise_hit(n, rng, decay, hp):
    x = rng.standard_normal(n)
    if hp:
        x = np.diff(x, prepend=0.0)  # crude high-pass for hats
    return x * env(n, 0.0005, decay)


def render(seconds, style, seed=7):
    bpm, root, drums, arp, swing, bright = STYLES[style]
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    n = int(seconds * SR)
    L = np.zeros(n + SR)
    R = np.zeros(n + SR)

    def add(sig, t0, gain=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= len(L):
            return
        sig = sig[: len(L) - i] * gain
        L[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
        R[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))

    bars = int(np.ceil(seconds / (4 * beat))) + 1
    for b in range(bars):
        chord = PROG[b % 4]
        t_bar = b * 4 * beat
        for k, st in enumerate(chord):  # pad/e-piano chord on beats 1 and 3
            f = root * 2 ** (st / 12)
            for hit in (0, 2):
                add(epiano(f, int(2.2 * beat * SR), bright), t_bar + hit * beat, 0.11, -0.3 + 0.2 * k)
        bass_f = root / 2 * 2 ** (chord[0] / 12)
        for e in range(8):  # eighth-note bass, root/fifth
            f = bass_f * (1.5 if e % 4 == 3 else 1.0)
            t = t_bar + e * beat / 2 + (swing * beat / 2 if e % 2 else 0)
            sig = np.tanh(1.6 * np.sin(2 * np.pi * f * np.arange(int(0.45 * beat * SR)) / SR)) * env(int(0.45 * beat * SR), 0.005, 0.25, 0.3)
            add(sig, t, 0.20)
        if drums:
            for q in range(4):
                add(kick(int(0.4 * SR)), t_bar + q * beat, 0.55 * drums)
                if q in (1, 3):
                    add(noise_hit(int(0.25 * SR), rng, 0.07, False), t_bar + q * beat, 0.16 * drums, 0.1)
            for e in range(8):
                t = t_bar + e * beat / 2 + (swing * beat / 2 if e % 2 else 0)
                add(noise_hit(int(0.08 * SR), rng, 0.02, True), t, (0.06 if e % 2 else 0.09) * drums, 0.35)
        if arp:
            tones = [root * 2 * 2 ** (s / 12) for s in chord]
            for s16 in range(16):
                f = tones[(s16 * 3) % len(tones)] * (2 if s16 % 8 == 7 else 1)
                t = t_bar + s16 * beat / 4 + (swing * beat / 4 if s16 % 2 else 0)
                add(pluck(f, int(0.3 * SR)), t, 0.045 * arp, 0.5 if s16 % 2 else -0.5)

    mix = np.stack([L[:n], R[:n]], 1)
    k = int(0.012 * SR)  # tiny room: two short echoes
    mix[k:] += 0.18 * mix[:-k][:, ::-1]
    mix[2 * k:] += 0.09 * mix[:-2 * k]
    fade_in = np.minimum(1, np.arange(n) / (0.15 * SR))
    fade_out = np.clip((n - np.arange(n)) / (1.2 * SR), 0, 1)
    mix *= (fade_in * fade_out)[:, None]
    mix = np.tanh(1.3 * mix / (np.max(np.abs(mix)) + 1e-9))
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 10 ** (-1.5 / 20)
    return mix, bpm, beat


def main():
    out, seconds, style = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    mix, bpm, beat = render(seconds, style)
    pcm = (mix * 32767).astype("<i2")
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    grid = ", ".join(f"{i * beat:.3f}" for i in range(16))
    print(f"{out}: {seconds}s · {style} · {bpm} bpm · beat {beat:.3f}s · beats at {grid}")


if __name__ == "__main__":
    test, _, _ = render(2.0, "pop")
    assert test.shape == (96000, 2) and np.max(np.abs(test)) <= 1.0
    main()
