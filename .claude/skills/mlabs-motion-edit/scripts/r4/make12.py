"""Reels 1 and 2, v3: ONE calm take gives both the opening and the rest, so they sound alike.
Opening phrases are fitted to the filmed timing; the rest is paced like reel 4 v3.
Writes out2/<r>/timing.json, body.wav, vo.wav"""
import os, json, sys
V3 = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(V3)
src = open(os.path.join(SP, "prep.py"), encoding="utf-8").read()
exec(src.split("for r in [int(x)")[0].replace("SP = os.path.dirname(os.path.abspath(__file__))", f"SP = r'{SP}'"))
p2 = open(os.path.join(SP, "v2", "prep2.py"), encoding="utf-8").read()
ns = {}
exec("HOOK = {" + p2.split("HOOK = {")[1].split("HOOK_BEATS")[0], ns)
HOOK = ns["HOOK"]
v2src = open(os.path.join(SP, "v2", "vo2.py"), encoding="utf-8").read()
vo = {"__file__": os.path.join(SP, "v2", "vo2.py")}
exec(v2src.split("import sys\nfor r in")[0], vo)          # load, atempo, fade, level, put, room, tone, OFF

TEMPO = {1: 1.12, 2: 1.05}
PHRASES = {1: [((0, 2), (0.08, 1.12)), ((2, 9), (1.40, 3.00))],          # (script word range), (filmed span, reel time)
           2: [((0, 6), (0.16, 1.07)), ((6, 11), (1.07, 2.20))]}

for r in (1, 2):
    wj = json.load(open(f"{V3}/vo/{r}.{'hi' if r == 1 else 'words'}.json", encoding="utf-8"))
    words = wj["words"]
    disp = [{"t": w, "beat": beat} for beat, text in BEATS[r] for w in text.split()]
    A = "".join(norm(d["t"]) for d in disp)
    spans, k = [], 0
    for d in disp:
        L = len(norm(d["t"])); spans.append((k, k + L)); k += L
    B, owner = "", []
    for wi, w in enumerate(words):
        x = norm(w[2]); B += x; owner += [(wi, c, len(x)) for c in range(len(x))]
    res = align(A, B)
    def tchar(j, end=False):
        wi, c, L = owner[j]; s, e = words[wi][0], words[wi][1]
        return s + (e - s) * ((c + (1 if end else 0)) / max(L, 1))
    matched = 0
    for d, (s, e) in zip(disp, spans):
        hit = [res[i] for i in range(s, e) if res[i] >= 0]
        if len(hit) >= max(1, (e - s) * 0.34):
            d["s"], d["e"] = tchar(hit[0]), tchar(hit[-1], True); matched += 1
    for i, d in enumerate(disp):
        if "s" not in d:
            j = i
            while j < len(disp) and "s" not in disp[j]:
                j += 1
            a0 = disp[i - 1]["e"] if i else 0.0; a1 = disp[j]["s"] if j < len(disp) else wj["dur"]
            c = a0
            for x in disp[i:j]:
                x["s"], x["e"] = c, c + (a1 - a0) / (j - i); c += (a1 - a0) / (j - i)
    n_hook = len(HOOK[r])
    raw = load(f"{V3}/vo/{r}.mp3")
    tight, tmap, removed = tighten(raw, keep=0.16, minlen=0.24, thr=-43.0)
    first = disp[n_hook]
    a0 = max(0.0, remap(first["s"], tmap) - 0.02)
    part = tight[int(a0 * SR):].copy(); f = int(0.008 * SR); part[:f] *= np.linspace(0, 1, f)
    os.makedirs(f"{SP}/out2/{r}", exist_ok=True)
    save(f"{SP}/out2/{r}/tight.wav", part)
    body = load(f"{SP}/out2/{r}/tight.wav", f"atempo={TEMPO[r]}")
    save(f"{SP}/out2/{r}/body.wav", body)
    off = vo["OFF"][r]
    start = off["len"] + 0.08
    out = [{"t": t, "s": round(s - off["src_a"], 3), "e": round(e - off["src_a"], 3), "beat": "hook"} for t, s, e in HOOK[r]]
    for d in disp[n_hook:]:
        out.append({"t": d["t"], "beat": d["beat"],
                    "s": round((remap(d["s"], tmap) - a0) / TEMPO[r] + start, 3), "e": round((remap(d["e"], tmap) - a0) / TEMPO[r] + start, 3)})
    for i in range(1, len(out)):
        out[i]["s"] = max(out[i]["s"], out[i - 1]["s"] + 0.02); out[i]["e"] = max(out[i]["e"], out[i]["s"] + 0.05)
    beats = {}
    for d in out:
        b = beats.setdefault(d["beat"], [d["s"], d["e"]]); b[1] = d["e"]
    dur = start + len(body) / SR
    json.dump({"dur": round(dur, 3), "body_at": round(start, 3), "hook_len": off["len"], "words": out, "beats": beats},
              open(f"{SP}/out2/{r}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    # voice: opening fitted from the same take, then the body, then the same room sound as before
    bus = np.zeros(int((dur + 0.4) * SR), np.float32)
    hook = np.zeros(int(off["len"] * SR) + SR // 2, np.float32)
    mono = vo["load"](f"{V3}/vo/{r}.mp3")
    for (i0, i1), (c, d_) in PHRASES[r]:
        a = max(0.0, disp[i0]["s"] - 0.02); b = disp[i1 - 1]["e"] + 0.03
        if i1 < len(disp):
            b = min(b, disp[i1]["s"])
        speed = (b - a) / (d_ - c)
        vo["put"](hook, vo["fade"](vo["atempo"](mono[int(a * SR):int(b * SR)], speed)), c)
        print(f"reel {r}: opening phrase {a:.2f}-{b:.2f} at speed {speed:.2f}")
    vo["put"](bus, vo["level"](hook), 0.0)
    vo["put"](bus, vo["level"](body), start)
    bus = vo["room"](bus, 0.10)
    bus = bus + np.tile(vo["tone"], int(np.ceil(len(bus) / len(vo["tone"]))))[:len(bus)]
    save(f"{SP}/out2/{r}/vo.wav", bus)
    print(f"reel {r}: {dur:.2f}s, words matched {matched}/{len(disp)}")
    print("   " + " | ".join(f"{k} {v[0]:.2f}" for k, v in beats.items()))
