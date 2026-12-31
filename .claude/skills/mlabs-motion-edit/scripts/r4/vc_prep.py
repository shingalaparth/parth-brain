import subprocess, json, numpy as np
A3 = r"D:\contain creator\Build with Mehul\Content\A3"
SR = 48000
SEG = {1: (1.84, 4.99), 2: (0.74, 2.93), 3: (0.78, 5.85), 4: (1.44, 5.53)}
def load(r):
    raw = subprocess.run(["ffmpeg","-v","error","-i",f"{A3}\\{r}.MOV","-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
out, offs, t = [], {}, 0.5
out.append(np.zeros(int(SR*0.5), np.float32))
for r,(a,b) in SEG.items():
    x = load(r)
    h = SR//50
    db = 20*np.log10(np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,axis=1))+1e-9)
    print(r, "edge loudness dB at start/end:", round(float(db[int(a*50)]),1), round(float(db[int(b*50)]),1),
          " near end:", " ".join(f"{(int(b*50)+k)/50:.2f}:{db[int(b*50)+k]:.0f}" for k in range(-6,7,2)))
    s = x[int(a*SR):int(b*SR)].copy(); f = int(SR*0.015); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f)
    offs[r] = {"src_a": a, "src_b": b, "at": round(t,3), "len": round(len(s)/SR,3)}
    out += [s, np.zeros(SR, np.float32)]; t += len(s)/SR + 1.0
y = np.concatenate(out)
y *= 0.7/np.abs(y).max()
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libmp3lame","-b:a","192k",r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R4\PICK THIS FILE - four opening lines.mp3"], input=y.astype(np.float32).tobytes(), check=True)
json.dump(offs, open(__file__.replace("vc_prep.py","offsets.json"),"w"))
print("total", round(len(y)/SR,2), "s", offs)
