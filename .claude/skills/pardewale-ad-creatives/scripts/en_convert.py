"""Turns an approved Hindi spec into its English version: new captions on the English voice's own word times,
and every shot, price card, chip and whoosh moved with them (piecewise-linear between sentence starts)."""
import bisect
from engine import *


def make_map(hi, en):
    pts = sorted(zip(hi, en))
    xs = [p[0] for p in pts]

    def f(t):
        if t <= xs[0]:
            return pts[0][1]
        if t >= xs[-1]:
            return pts[-1][1] + (t - xs[-1])
        i = bisect.bisect_right(xs, t) - 1
        (h0, e0), (h1, e1) = pts[i], pts[i + 1]
        return e0 + (t - h0) * (e1 - e0) / (h1 - h0)
    return f


def convert(spec, chunks, starts, voice_end, name, voice, endcard, chips=None, marks=None, lead=0.06):
    caps = spec["captions"]
    assert len(caps) == len(chunks) <= len(starts), (len(caps), len(chunks), len(starts))
    hi = [0.0] + [c[0] for c in caps[1:]] + [caps[-1][1]]
    en = [0.0] + [s - lead for s in starts[1:len(caps)]] + [voice_end + 0.35]
    f = make_map(hi, en)
    out = dict(spec)
    new_caps = []
    for c, text in zip(caps, chunks):
        new_caps.append((round(f(c[0]), 3), round(f(c[1]), 3), text) + tuple(c[3:]))
    out["captions"] = new_caps
    shots = []
    for t0, shot in spec["shots"]:
        if isinstance(shot, EndCard):
            shot = EndCard(*endcard)
        shots.append((round(f(t0), 3), shot))
    out["shots"] = shots
    pr = []
    for a, b, args, y in spec.get("prices", []):
        top, big, strike = args
        pr.append((round(f(a), 3), round(f(b), 3), (top, big, None if strike is None else round(f(strike), 3)), y))
    out["prices"] = pr
    cs = []
    for a, b, items, y in spec.get("chips", []):
        cs.append((round(f(a), 3), round(f(b), 3), [((chips or {}).get(t, t), ok) for t, ok in items], y))
    if cs:
        out["chips"] = cs
    mk = []
    for a, b, x, y0, y1, label in spec.get("marks", []):
        mk.append((round(f(a), 3), round(f(b), 3), x, y0, y1, (marks or {}).get(label, label)))
    if mk:
        out["marks"] = mk
    out["whoosh"] = [round(f(t), 3) for t in spec.get("whoosh", [])]
    out["end"] = round(f(spec["end"]), 3)
    out["name"], out["voice"], out["tempo"] = name, voice, 1.0
    gaps = [(round(b - a, 2), i) for i, ((a, _), (b, _)) in enumerate(zip(shots, shots[1:])) if b - a < 0.9]
    longer = [(i, round((shots[i + 1][0] - shots[i][0]) - (spec["shots"][i + 1][0] - spec["shots"][i][0]), 2))
              for i in range(len(shots) - 1) if (shots[i + 1][0] - shots[i][0]) - (spec["shots"][i + 1][0] - spec["shots"][i][0]) > 0.4]
    print(name, "end", out["end"], "| shots under 0.9 s:", gaps, "| shots longer than before:", longer)
    return out
