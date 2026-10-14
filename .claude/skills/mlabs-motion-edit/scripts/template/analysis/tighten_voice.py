"""Shortens every pause in the ElevenLabs voiceover and remaps the word timings.

in : analysis/vo48.wav (48 kHz mono of source/voiceover-original.mp3), analysis/words-orig.json
out: public/audio/voice.wav, analysis/words.json, analysis/cuts.json
"""
from pathlib import Path
import json

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "analysis"
audio, sr = sf.read(A / "vo48.wav", dtype="float32")
hop = int(0.01 * sr)
frames = len(audio) // hop
rms = np.array([np.sqrt((audio[i * hop:(i + 1) * hop] ** 2).mean() + 1e-12) for i in range(frames)])
db = 20 * np.log10(rms / rms.max())
quiet = db < -32

# quiet runs (seconds)
runs = []
i = 0
while i < frames:
    if quiet[i]:
        j = i
        while j < frames and quiet[j]:
            j += 1
        runs.append((i * 0.01, j * 0.01))
        i = j
    else:
        i += 1

SHORT, LONG = 0.11, 0.16  # what a pause becomes
cuts = []  # (start, end) removed from the original
for a, b in runs:
    d = b - a
    if a <= 0.001:  # leading silence: keep 0.04 s
        if d > 0.06:
            cuts.append((0.0, d - 0.04))
        continue
    if b >= len(audio) / sr - 0.011:  # trailing silence: keep 0.25 s
        if d > 0.3:
            cuts.append((a + 0.25, b))
        continue
    if d < 0.15:
        continue
    keep = SHORT if d < 0.32 else LONG
    mid = (a + b) / 2
    cuts.append((mid - (d - keep) / 2, mid + (d - keep) / 2))

# build the output with 12 ms crossfades at each splice
xf = int(0.012 * sr)
pieces = []
pos = 0
for a, b in cuts:
    ia, ib = int(a * sr), int(b * sr)
    pieces.append(audio[pos:ia])
    pos = ib
pieces.append(audio[pos:])
out = pieces[0].copy()
for p in pieces[1:]:
    if len(out) > xf and len(p) > xf:
        fade = np.linspace(0, 1, xf, dtype="float32")
        out[-xf:] = out[-xf:] * (1 - fade) + p[:xf] * fade
        out = np.concatenate([out, p[xf:]])
    else:
        out = np.concatenate([out, p])


def remap(t):
    shift = 0.0
    for a, b in cuts:
        if t >= b:
            shift += (b - a) - 0.012
        elif t > a:
            shift += (t - a)
    return round(max(0.0, t - shift), 3)


words = json.loads((A / "words-orig.json").read_text(encoding="utf8"))
mapped = [[remap(s), remap(e), w] for s, e, w in words]
peak = np.abs(out).max()
out = out * (0.89 / peak)
sf.write(ROOT / "public" / "audio" / "voice.wav", out, sr)
(A / "words.json").write_text(json.dumps(mapped, ensure_ascii=False, indent=0), encoding="utf8")
(A / "cuts.json").write_text(json.dumps(cuts, indent=0))
print(f"original {len(audio)/sr:.2f}s -> tightened {len(out)/sr:.2f}s, {len(cuts)} cuts")
# proof that only silence was removed: loudest 10 ms frame inside any cut, relative to the loudest speech frame
loudest = max((db[int(a / 0.01):max(int(a / 0.01) + 1, int(b / 0.01))].max() for a, b in cuts), default=-99.0)
print(f"loudest removed frame {loudest:.1f} dB (speech peak = 0 dB; must stay below -30 dB)")
assert loudest < -30, "a cut removed audible sound - check the threshold"
print(" ".join(f"{w}@{s}" for s, e, w in mapped))
