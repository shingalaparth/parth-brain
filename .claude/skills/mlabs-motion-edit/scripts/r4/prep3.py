"""reel 4 v3: a calm body read at the intro's rhythm; word times from ElevenLabs. Writes out2/4/timing.json + body.wav"""
import os, json
V3 = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(V3)
src = open(os.path.join(SP, "prep.py"), encoding="utf-8").read()
exec(src.split("for r in [int(x)")[0].replace("SP = os.path.dirname(os.path.abspath(__file__))", f"SP = r'{SP}'"))
p2 = open(os.path.join(SP, "v2", "prep2.py"), encoding="utf-8").read()
ns = {}
exec("HOOK = {" + p2.split("HOOK = {")[1].split("HOOK_BEATS")[0], ns)
HOOK4 = ns["HOOK"][4]
TEMPO = 1.15

# word times as returned with take c1 (start, end), tag words dropped
T = """.081 .161 .241 .321 .401 .481 .561 .961 1.041 1.561 1.761 1.841 1.921 2.481 2.561 2.801 2.961 3.521 3.601 3.761 3.841 4.081 4.161 4.241 4.281 4.321 4.401 4.961 5.081 5.201 5.281 5.361 5.441 5.521 5.601 6.081 6.161 6.241 6.361 6.881
6.961 7.321 7.361 7.521 7.601 7.681 7.761 8.161 8.201 8.481 8.681 9.041 9.081 9.121 9.201 9.281 9.521 9.761 9.841 10.321 10.441 10.561 10.681 10.841 10.881 11.041 11.161 11.521 11.601 11.761 11.881 12.001 12.081 12.561 12.721 12.881 12.961 13.761
13.881 14.001 14.081 14.161 14.281 14.401 14.641 15.041 15.121 15.281 15.481 15.681 15.761 16.001 16.121 16.481 16.641 16.801 16.881 17.601 17.801 18.161 18.401 18.641 18.721 18.961 19.094 19.361 19.561 19.761 19.841 19.921 19.961 20.001 20.081 20.401 20.481 21.041
21.281 21.601 21.721 21.841 21.921 22.241 22.321 22.641 22.721 23.281 23.321 23.681 23.921 24.161 24.241 24.321 24.481 24.641 24.721 25.601 25.681 26.001 26.081 26.161 26.214 26.268 26.321 26.561 26.641 27.441
27.561 27.681 27.801 27.921 28.001 28.241 28.321 28.401 28.561 28.801 29.001 29.521 29.601 29.681 29.801 30.241 30.321 30.401 30.481 31.041 31.081 31.121 31.281 31.761 31.841 32.001 32.081 32.641 32.761 32.881 32.961 33.281 33.521 33.921 34.081 34.401 34.441 34.481 34.561 34.961 35.041 35.841
35.881 35.921 35.961 36.001 36.081 36.241 36.441 36.641 36.721 37.281 37.361 37.441 37.521 37.681 37.881 38.081 38.281 38.641 38.721 38.801 38.881 38.961 39.041 39.441 39.561 39.681 40.001 40.401 40.441 40.481 40.641 40.801 40.841 41.121 41.201 41.361 41.481 41.601 41.681 42.001 42.081 42.641
42.761 42.881 42.961 43.361 43.441 43.521 43.721 43.921 44.001 44.081 44.241 44.401 44.481 44.721 44.801 45.041 45.121 45.761 45.801 45.841 45.921 46.081 46.161 46.321 46.401 46.561 46.641 46.881 46.961 47.201 47.281 47.361 47.521 47.681 47.761 48.081 48.161 48.721
48.961 49.201 49.281 49.361 49.441 49.521 49.601 49.801 49.841 50.081 50.161 50.241 50.321 50.401 50.481 50.561 50.641 50.721 50.881 51.281 51.561 52.081"""
t = [float(x) for x in T.split()]
times = list(zip(t[0::2], t[1::2]))
body_words = [(w, beat) for beat, text in BEATS[4] if beat != "hook" for w in text.split()]
assert len(times) == len(body_words), (len(times), len(body_words))
raw = load(f"{V3}/vo/c1.mp3")
tight, tmap, removed = tighten(raw, keep=0.16, minlen=0.24, thr=-43.0)
os.makedirs(f"{SP}/out2/4", exist_ok=True)
save(f"{SP}/out2/4/tight.wav", tight)
body = load(f"{SP}/out2/4/tight.wav", f"atempo={TEMPO}")
save(f"{SP}/out2/4/body.wav", body)
off = json.load(open(os.path.join(SP, "v2", "offsets.json")))["4"]
start = off["len"] + 0.08
disp = [{"t": w, "s": round(s - off["src_a"], 3), "e": round(e - off["src_a"], 3), "beat": "hook"} for w, s, e in HOOK4]
for (w, beat), (s, e) in zip(body_words, times):
    disp.append({"t": w, "beat": beat, "s": round(remap(s, tmap) / TEMPO + start, 3), "e": round(remap(e, tmap) / TEMPO + start, 3)})
for i in range(1, len(disp)):
    disp[i]["s"] = max(disp[i]["s"], disp[i - 1]["s"] + 0.02); disp[i]["e"] = max(disp[i]["e"], disp[i]["s"] + 0.05)
beats = {}
for d in disp:
    b = beats.setdefault(d["beat"], [d["s"], d["e"]]); b[1] = d["e"]
dur = start + len(body) / SR
json.dump({"dur": round(dur, 3), "body_at": round(start, 3), "hook_len": off["len"], "words": disp, "beats": beats},
          open(f"{SP}/out2/4/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"voice {dur:.2f}s, body {len(body)/SR:.1f}s, pace {len(body_words)/(len(body)/SR):.2f} words/s, loudest removed {removed:.0f} dB")
print(" | ".join(f"{k} {v[0]:.2f}" for k, v in beats.items()))
