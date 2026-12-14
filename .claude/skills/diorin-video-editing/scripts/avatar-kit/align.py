"""Align script words to whisper word timings (monotonic DP), so captions/cuts follow the REAL voice.

align(tokens, words) -> [(start, end), ...] one per script token.
  tokens: list[str]            words of the script, in order
  words : [[start, end, text]] whisper output (faster-whisper small, Hinglish prompt)
Unmatched script tokens get interpolated times between their matched neighbours (weighted by length),
so a mis-heard word never breaks the timing of the words around it.
"""
import difflib
import re


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _sim(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def align(tokens, words, gap=-0.55):
    n, m = len(tokens), len(words)
    S = [[0.0] * (m + 1) for _ in range(n + 1)]
    B = [[0] * (m + 1) for _ in range(n + 1)]  # 1 diag, 2 up (skip token), 3 left (skip word)
    for i in range(1, n + 1):
        S[i][0], B[i][0] = i * gap, 2
    for j in range(1, m + 1):
        S[0][j], B[0][j] = j * gap, 3
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = _sim(tokens[i - 1], words[j - 1][2])
            diag = S[i - 1][j - 1] + (2.2 * s - 1.0 if s >= 0.45 else -1.0)
            up = S[i - 1][j] + gap
            left = S[i][j - 1] + gap
            best = max(diag, up, left)
            S[i][j] = best
            B[i][j] = 1 if best == diag else 2 if best == up else 3
    i, j = n, m
    match = [None] * n
    while i > 0 or j > 0:
        b = B[i][j]
        if b == 1:
            if _sim(tokens[i - 1], words[j - 1][2]) >= 0.45:
                match[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif b == 2:
            i -= 1
        else:
            j -= 1
    out = [None] * n
    for k, wi in enumerate(match):
        if wi is not None:
            out[k] = (float(words[wi][0]), float(words[wi][1]))
    # interpolate unmatched runs
    k = 0
    first = float(words[0][0]) if words else 0.0
    last = float(words[-1][1]) if words else 1.0
    while k < n:
        if out[k] is not None:
            k += 1
            continue
        a = k
        while k < n and out[k] is None:
            k += 1
        t0 = out[a - 1][1] if a > 0 else first
        t1 = out[k][0] if k < n else last
        if t1 < t0:
            t1 = t0 + 0.05 * (k - a)
        wts = [max(1, len(norm(tokens[x]))) for x in range(a, k)]
        tot = float(sum(wts))
        t = t0
        for x, w in zip(range(a, k), wts):
            d = (t1 - t0) * w / tot
            out[x] = (t, t + d)
            t += d
    # keep it monotonic
    prev = 0.0
    for x in range(n):
        s, e = out[x]
        s = max(s, prev)
        e = max(e, s + 0.02)
        out[x] = (s, e)
        prev = s
    matched = sum(1 for x in match if x is not None)
    return out, matched


if __name__ == "__main__":
    import json
    import sys

    toks = sys.argv[2].split()
    w = json.load(open(sys.argv[1], encoding="utf8"))
    res, mt = align(toks, w)
    print("matched", mt, "of", len(toks))
    for t, (s, e) in zip(toks, res):
        print(f"{t:>20} {s:6.2f} {e:6.2f}")
