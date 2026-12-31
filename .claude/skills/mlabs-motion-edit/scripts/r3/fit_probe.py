import subprocess, numpy as np
from scipy.ndimage import gaussian_filter1d
R3 = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3"
SR = 16000; HOP = 160   # 10 ms
def dec(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32)
def env(a):
    n = len(a)//HOP
    e = np.sqrt((a[:n*HOP].reshape(n,HOP)**2).mean(1))
    e = 20*np.log10(e+1e-5)
    e = np.clip(e - (e.max()-45), 0, None)           # 45 dB range below peak
    return gaussian_filter1d(e, 3)
orig = env(dec(R3+r"\IMG_3457.MOV"))
print("orig envelope (dB re peak-45) every 100ms:")
print(" ".join(f"{i/10:.1f}:{orig[i*10]:.0f}" for i in range(0,62)))
for k in ("A","B"):
    t = env(dec(R3+rf"\work\voice\hook_{k}.mp3"))
    print(k,"tts every 100ms:"); print(" ".join(f"{i/10:.1f}:{t[i*10]:.0f}" for i in range(0,50)))
