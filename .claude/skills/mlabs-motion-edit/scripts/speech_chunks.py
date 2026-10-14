"""Exact phrase boundaries of the tightened voiceover, in VIDEO time.

usage: python speech_chunks.py <public/audio/voice.wav> [voice_offset_seconds=0.2]

Why: Whisper word times drift by up to 0.3 s late in a clip (Edit 3: "Free" was 0.36 s late in the remapped list).
The energy envelope does not. A chunk is a stretch of speech between pauses of >= 0.07 s (below -36 dB).
Anchor the scenes to chunk starts, and use the word list only for the order of words inside a chunk.
"""
import sys

import numpy as np
import soundfile as sf

audio, sr = sf.read(sys.argv[1], dtype="float32")
if audio.ndim > 1:
    audio = audio.mean(axis=1)
offset = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
hop = int(0.01 * sr)
n = len(audio) // hop
rms = np.array([np.sqrt((audio[i * hop:(i + 1) * hop] ** 2).mean() + 1e-12) for i in range(n)])
db = 20 * np.log10(rms / rms.max())
quiet = db < -36
chunks, i = [], 0
while i < n:
    if not quiet[i]:
        j = i
        while j < n and not quiet[j]:
            j += 1
        chunks.append([i * 0.01, j * 0.01])
        i = j
    else:
        i += 1
merged = [chunks[0]]
for s, e in chunks[1:]:
    if s - merged[-1][1] < 0.07:
        merged[-1][1] = e
    else:
        merged.append([s, e])
print(f"{len(merged)} speech chunks (video time = voice + {offset} s)")
for s, e in merged:
    print(f"{s + offset:6.2f} - {e + offset:6.2f}  ({e - s:.2f}s)")
