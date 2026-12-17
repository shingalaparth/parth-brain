import sys, subprocess, json, os, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs,_ = m.transcribe(a, language="en", word_timestamps=True, condition_on_previous_text=False,
        initial_prompt="Hinglish reel, roman script. D2C brand, AI Business Brain, Meta ads, SEO, agents, Claude, ChatGPT, MLabs Growth.")
    ws=[[round(float(x.start),3), round(float(x.end),3), x.word.strip(), round(float(x.probability),2)] for s in segs for x in s.words]
    json.dump({"dur":len(a)/16000,"words":ws}, open(p[:-4]+".words.json","w",encoding="utf-8"), ensure_ascii=False)
    print("=====", os.path.basename(p), round(len(a)/16000,2), len(ws)); print(" ".join(f"{w[2]}({w[0]:.2f})" for w in ws), flush=True)
