"""Word-level timings for a voiceover (English / Hinglish) with the local faster-whisper small model.

usage: python transcribe_words.py <audio.wav> <out.json> [script.txt]
Prints "word@start-end" and writes [[start, end, word], ...].
Run with plain `python` (not `python -I`): faster_whisper lives in the user site-packages.

Prompt lesson (tested 2026-10-14 on Motion Edit of MLabs 1):
- no prompt            -> whisper TRANSLATES the Hindi parts into English (useless for timing words)
- the script's opening -> whisper SKIPS the first ~11 s and invents words
- a short Hinglish style hint + brand glossary (below) -> every word, in Roman Hinglish
"""
import json
import os
import re
import sys

os.environ["HF_HUB_OFFLINE"] = "1"
from faster_whisper import WhisperModel  # noqa: E402

MODEL = r"D:\AI-Storage\huggingface\hub\models--Systran--faster-whisper-small\snapshots\536b0662742c02347bc0e980a01041f333bce120"
STYLE = "Hinglish, Roman script: hai, nahi, kaise, karein, kitna, achha, hoga, ke baad, bhi."

audio, out = sys.argv[1], sys.argv[2]
glossary = ["MLabs Growth", "D2C", "Shopify", "Meta Ads"]
if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
    # add brand-like words from the spoken lines (capitalised inside a word or with digits), never whole lines
    for line in open(sys.argv[3], encoding="utf8").read().splitlines():
        if line.startswith("## "):
            break
        if line.strip().startswith(("#", "-", "|", "`", ">")):
            continue
        for tok in re.findall(r"[A-Za-z0-9][A-Za-z0-9'-]*", line):
            if (re.search(r"[a-z][A-Z]|\d", tok) or tok.isupper() and len(tok) > 1) and tok not in " ".join(glossary):
                glossary.append(tok)
prompt = f"{STYLE} {', '.join(glossary[:12])}."

m = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=8)
segs, _ = m.transcribe(audio, language="en", word_timestamps=True, beam_size=5, vad_filter=False, initial_prompt=prompt)
words = [(round(w.start, 2), round(w.end, 2), w.word.strip()) for s in segs for w in s.words]
print(" ".join(f"{w[2]}@{w[0]}-{w[1]}" for w in words))
json.dump(words, open(out, "w", encoding="utf8"), ensure_ascii=False)
