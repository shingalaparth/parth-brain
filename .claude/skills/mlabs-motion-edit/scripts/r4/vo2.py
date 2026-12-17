"""R4 v2 voice: opening line on the filmed timing + body, then 10% room sound so it feels recorded there.
Reels 3 and 4: ElevenLabs Voice Changer of the filmed line (words came out clear).
Reels 1 and 2: the generated read of the same words, fitted phrase by phrase to the filmed timing (the filmed words are mumbled).
Writes out2/<r>/vo.wav"""
import os, json, subprocess
import numpy as np
V2 = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(V2)
SR = 48000
A3 = r"D:\contain creator\Build with Mehul\Content\A3"
OFF = {int(k): v for k, v in json.load(open(os.path.join(V2, "offsets.json"))).items()}

def load(p, ss=None, t=None, af=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss}", "-t", f"{t}"] if ss is not None else []) + ["-i", p] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

def atempo(x, k):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "f32le", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()

def fade(x, a=0.012, b=0.02):
    n, m = int(a * SR), int(b * SR)
    x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m)
    return x

def level(x, db=-19.0):
    act = x[np.abs(x) > 0.015]
    return x * 10 ** ((db - 10 * np.log10(np.mean(act ** 2) + 1e-12)) / 20)

def put(bus, x, t):
    i = int(t * SR); n = min(len(x), len(bus) - i)
    if n > 0:
        bus[i:i + n] += x[:n]

# phrases: (take start, take end) -> (reel start, reel end)
FIT = {1: ("1a", [((0.00, 1.02), (0.08, 1.12)), ((1.22, 3.02), (1.40, 3.00))]),
       2: ("2b", [((0.00, 1.12), (0.16, 1.07)), ((1.12, 2.58), (1.07, 2.20))])}
CONVERTED = os.path.join(V2, "vc", "b.mp3")

# a small office: a few early reflections and a short tail
rng = np.random.default_rng(3)
L = int(0.32 * SR); t = np.arange(L) / SR
ir = rng.standard_normal(L) * np.exp(-6.9 * t / 0.32) * 0.18
ir[:int(0.012 * SR)] = 0
for ms, g in [(7, 0.55), (11, -0.42), (17, 0.34), (23, -0.27), (31, 0.2), (43, 0.14)]:
    ir[int(ms / 1000 * SR)] += g
def band(x, lo=220, hi=5200):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (lo / (f + 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(X, len(x))
ir = band(ir)

def room(x, amount=0.10):
    n = len(x) + len(ir); N = 1 << int(np.ceil(np.log2(n)))
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    wet *= amount * np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(wet ** 2)) + 1e-12)
    return x + wet

# the room's own quiet, from a silent stretch of the filming
tone = load(os.path.join(A3, "4.MOV"), 0.10, 0.90)
tone = fade(tone, 0.15, 0.15)
tone *= 10 ** (-56 / 20) / (np.sqrt(np.mean(tone ** 2)) + 1e-12)

import sys
for r in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
    T = json.load(open(f"{SP}/out2/{r}/timing.json", encoding="utf-8"))
    bus = np.zeros(int((T["dur"] + 0.4) * SR), np.float32)
    if r in FIT:
        take, phrases = FIT[r]
        raw = load(f"{SP}/vo/{take}.mp3")
        hook = np.zeros(int(T["hook_len"] * SR) + SR // 2, np.float32)
        for (a, b), (c, d) in phrases:
            seg = raw[int(a * SR):int(b * SR)]
            k = (b - a) / (d - c)
            put(hook, fade(atempo(seg, k)), c)
            print(f"reel {r}: phrase speed {k:.2f}")
    else:
        x = load(CONVERTED)
        o = OFF[r]
        hook = fade(x[int(o["at"] * SR):int((o["at"] + o["len"]) * SR)])
        if r == 3:            # the filmed "D2C" comes out wrong in conversion: take "Most D2C brand" from the clear read
            head = atempo(load(f"{SP}/vo/3b.mp3")[:int(1.08 * SR)], 1.12)
            head = level(head, -19.0); hook = level(hook, -19.0)
            join, xf = len(head), int(0.025 * SR)
            out = hook.copy()
            out[:join - xf] = head[:join - xf]
            w = np.linspace(0, 1, xf)
            out[join - xf:join] = head[join - xf:join] * (1 - w) + hook[join - xf:join] * w
            hook = out
    put(bus, level(hook), 0.0)
    put(bus, level(load(f"{SP}/out2/{r}/body.wav")), T["body_at"])
    bus = room(bus, 0.10)
    bed = np.tile(tone, int(np.ceil(len(bus) / len(tone))))[:len(bus)]
    bus = bus + bed
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", f"{SP}/out2/{r}/vo.wav"],
                   input=bus.astype(np.float32).tobytes(), check=True)
    print(f"reel {r}: voice written, {len(bus)/SR:.2f}s")
