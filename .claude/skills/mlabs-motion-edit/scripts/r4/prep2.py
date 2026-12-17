"""R4 v2 timing: the filmed line plays at its own speed (its voice comes from ElevenLabs Voice Changer, same timing),
then the text-to-speech body follows, unstretched and without EQ. Writes out2/<r>/timing.json and body.wav."""
import os, json, sys
import numpy as np
V2 = os.path.dirname(os.path.abspath(__file__))
SP = os.path.dirname(V2)
src = open(os.path.join(SP, "prep.py"), encoding="utf-8").read()
exec(src.split("for r in [int(x)")[0].replace("SP = os.path.dirname(os.path.abspath(__file__))", f"SP = r'{SP}'"))

OFF = {int(k): v for k, v in json.load(open(os.path.join(V2, "offsets.json"))).items()}
# words as filmed: (shown text, start, end) in clip seconds, from the large speech model
HOOK = {
1: [("In", 1.92, 2.44), ("2027,", 2.44, 2.96), ("if", 3.26, 3.72), ("you", 3.72, 3.84), ("are", 3.84, 3.94), ("a", 3.94, 4.00),
    ("D2C", 4.00, 4.30), ("brand", 4.30, 4.50), ("owner,", 4.50, 4.80)],
2: [("Do", 0.90, 0.98), ("you", 0.98, 1.04), ("know", 1.04, 1.14), ("how", 1.14, 1.28), ("much", 1.28, 1.50), ("money", 1.50, 1.80),
    ("your", 1.80, 1.94), ("D2C", 1.94, 2.24), ("brand", 2.24, 2.50), ("is", 2.50, 2.68), ("losing,", 2.68, 2.90)],
3: [("Most", 0.92, 1.06), ("D2C", 1.06, 1.50), ("brand", 1.50, 1.72), ("owners", 1.72, 2.00), ("don't", 2.00, 2.40), ("realize", 2.40, 2.60),
    ("that", 2.60, 2.90), ("businesses", 2.90, 3.50), ("can", 3.50, 3.92), ("build", 3.92, 4.28), ("one", 4.28, 4.52), ("central", 4.52, 4.76),
    ("AI", 4.76, 4.98), ("Business", 4.98, 5.20), ("Brain", 5.20, 5.60)],
4: [("Give", 1.56, 1.66), ("me", 1.66, 1.78), ("30", 1.78, 1.92), ("minutes,", 1.92, 2.26), ("and", 2.26, 2.74), ("I", 2.74, 3.06), ("will", 3.06, 3.28),
    ("show", 3.28, 3.48), ("you", 3.48, 3.62), ("how", 3.62, 3.92), ("to", 3.92, 4.12), ("automate", 4.12, 4.42), ("your", 4.42, 4.62),
    ("entire", 4.62, 4.86), ("business.", 4.86, 5.20)],
}
HOOK_BEATS = {1: ["hook"] * 9, 2: ["hook"] * 11, 3: ["hook"] * 10 + ["brain"] * 5, 4: ["hook"] * 15}
FIRST_BODY = {1: "then", 2: "because", 3: "and", 4: "This"}       # first word the text-to-speech take says
GAP = 0.12

for r in (1, 2, 3, 4):
    take, kind, _ = TAKE[r]
    wj = json.load(open(f"{SP}/vo/{take}.{'hi' if kind == 'hi' else 'words'}.json", encoding="utf-8"))
    T1 = json.load(open(f"{SP}/out/{r}/timing.json", encoding="utf-8"))
    raw = load(f"{SP}/vo/{take}.mp3")
    tight, tmap, _ = tighten(raw, keep=0.20, minlen=0.32, thr=-43.0)
    # script words and their times inside the trimmed take: undo the v1 speed and lead
    tempo = TAKE[r][2]
    old_raw = load(f"{SP}/vo/{take}.mp3")
    _, omap, _ = tighten(old_raw, keep=0.17, minlen=0.27, thr=-43.0)
    def back(t):                                  # v1 time -> raw take time
        u = (t - 0.06) * tempo
        for s, e, ns in omap:
            if u <= ns + (e - s):
                return s + max(0.0, u - ns)
        return omap[-1][1]
    words = T1["words"]
    k0 = next(i for i, w in enumerate(words) if w["t"].strip(",.") == FIRST_BODY[r] and i >= len(HOOK[r]) - 6)
    body_words = words[k0:]
    a0 = remap(back(body_words[0]["s"]), tmap) - 0.03
    body = tight[max(0, int(a0 * SR)):]
    f = int(0.008 * SR); body[:f] *= np.linspace(0, 1, f)
    hook_len = OFF[r]["len"]
    start = hook_len + GAP
    disp = []
    for (t, s, e), b in zip(HOOK[r], HOOK_BEATS[r]):
        disp.append({"t": t, "s": round(s - OFF[r]["src_a"], 3), "e": round(e - OFF[r]["src_a"], 3), "beat": b})
    for w in body_words:
        disp.append({"t": w["t"], "beat": w["beat"],
                     "s": round(remap(back(w["s"]), tmap) - a0 + start, 3), "e": round(remap(back(w["e"]), tmap) - a0 + start, 3)})
    for i in range(1, len(disp)):
        disp[i]["s"] = max(disp[i]["s"], disp[i - 1]["s"] + 0.02); disp[i]["e"] = max(disp[i]["e"], disp[i]["s"] + 0.05)
    beats = {}
    for d in disp:
        x = beats.setdefault(d["beat"], [d["s"], d["e"]]); x[1] = d["e"]
    os.makedirs(f"{SP}/out2/{r}", exist_ok=True)
    save(f"{SP}/out2/{r}/body.wav", body)
    dur = start + len(body) / SR
    json.dump({"dur": round(dur, 3), "body_at": round(start, 3), "hook_len": hook_len, "words": disp, "beats": beats},
              open(f"{SP}/out2/{r}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"reel {r}: voice {dur:.2f}s, body starts {start:.2f} with '{body_words[0]['t']}'")
    print("   " + " | ".join(f"{k} {v[0]:.2f}" for k, v in beats.items()))
