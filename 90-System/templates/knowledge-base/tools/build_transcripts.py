"""Make the readable transcripts: same words, same order, one time mark about every 30 seconds.
The originals in sources/ are only read, never changed."""
import re, sys
from episodes import *
sys.stdout.reconfigure(encoding="utf-8")
STAMP = re.compile(r"^(?:(\d{1,2}):)?(\d{1,3}):(\d{2})(?:\.\d+)?(?=\s|$)")
def fmt(s): return f"{s//3600}:{s%3600//60:02d}:{s%60:02d}"
TRANS.mkdir(exist_ok=True)
for i in EP:
    f = source(i); raw = f.read_text(encoding="utf-8-sig")
    lines = [l for l in raw.splitlines() if not l.startswith("# ")]
    chunks, cur, start, last, allw, back = [], [], None, 0, [], 0
    for l in lines:
        m = STAMP.match(l)
        if m:
            t = int(m[1] or 0)*3600 + int(m[2])*60 + int(m[3])
            if t < last: back += 1
            last = max(last, t)
            if start is None: start = t
            elif t - start >= 30: chunks.append((start, cur)); cur, start = [], t
            l = l[m.end():]
        w = l.split(); cur += w; allw += w
    if start is None: print(i, "NO TIME MARKS in", f.name, "- not built. Get a transcript with times, or tell Parth."); continue
    chunks.append((start, cur))
    body = "\n\n".join(f"[{fmt(s)}] " + " ".join(w) for s, w in chunks if w)
    out = TRANS / f"T{i} {EP[i][2]}.md"
    out.write_text(f"---\ntype: transcript\nepisode_note: \"[[{EP[i][0]}]]\"\nsource_file: \"{f.name}\"\n---\n# Transcript {i} — {EP[i][2]}\n\n{body}\n", encoding="utf-8")
    got = re.sub(r"(?m)^\[\d+:\d\d:\d\d\] ", "", body).split()
    print(i, "same words" if got == allw else "WORDS DIFFER", len(allw), "words", fmt(last), "backsteps", back)
