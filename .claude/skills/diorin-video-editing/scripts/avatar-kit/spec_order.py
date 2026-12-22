"""Does every shot start after the one before it? A caption word that appears twice ("Apne", "Lekin") can anchor a shot to the wrong line.
usage: python spec_order.py <id> <id> ...   (seconds; run before build_all.sh)"""
import json, re, sys
from pathlib import Path
SPECS = Path(__file__).resolve().parent.parent / "specs"
bad = 0
for i in sys.argv[1:]:
    s = json.load(open(SPECS / f"{i}.json", encoding="utf-8")); last = -1
    T = [re.sub(r"[\[\]|]", "", c if isinstance(c, str) else c["t"]).lower() for c in s["chunks"]]
    for n, sh in enumerate(s["shots"]):
        c = sh["chunk"]; k = c if isinstance(c, int) else next((j for j, t in enumerate(T) if t.startswith(c.lower())), None)
        if k is None or k <= last:
            bad += 1; print(f"{i} shot {n + 1}: caption {ascii(c)} -> {k}, previous shot is on {last}")
        last = last if k is None else k
print("problems:", bad); sys.exit(bool(bad))
