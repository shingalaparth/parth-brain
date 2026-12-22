"""Compare the script Parth gave with the text sent to the voice. Any added, dropped or changed word fails (exit 1).

  python script_check.py <his_script.txt> <voice_text.txt>

Rule (Parth 2026-12-22): never change his script; tell him what should change and wait for his answer.
Spoken forms (18K, prices, 2) and the spellings in SAME are treated as equal.
"""
import difflib, re, sys
sys.stdout.reconfigure(encoding="utf-8")
SPOKEN = [(r"18k", "ay-teen karat"), (r"dee-orin", "diorin"), (r"₹\s*699|\b699\b", "six ninety-nine"), (r"₹\s*350|\b350\b", "three fifty"),
          (r"\brupees?\b", ""), (r"\b2\b", "do"), (r"\bpahan ne\b", "pehenne")]
# the same word in another spelling; anything not listed here counts as a change
SAME = dict(wakt="waqt", jana="jaana", fir="phir", mai="mein", to="toh", dikte="dikhte", jati="jaati", aek="ek", pehena="pehenna", pahanna="pehenna")
def words(p):
    t = re.sub(r"\[[^\]]*\]", " ", open(p, encoding="utf-8-sig").read().lower())
    for a, b in SPOKEN: t = re.sub(a, b, t)
    return [SAME.get(w, w) for w in re.findall(r"[^\W_]+(?:-[^\W_]+)*", t)]
def main(a, b):
    a, b = words(a), words(b); bad = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal": continue
        x, y = a[i:j], b[k:l]
        bad.append(f"after \"{' '.join(a[max(0, i-3):i])}\": his \"{' '.join(x) or '(nothing)'}\" -> voice \"{' '.join(y) or '(nothing)'}\"")
    for s in bad: print("CHANGED:", s)
    print(f"words: his {len(a)}, voice {len(b)}; changed places: {len(bad)}")
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1], sys.argv[2]))
