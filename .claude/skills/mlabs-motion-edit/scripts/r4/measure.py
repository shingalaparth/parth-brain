"""how fast and how animated each read is, next to the filmed intro"""
import sys, subprocess, numpy as np, librosa
def load(p, ss=None, t=None):
    cmd=["ffmpeg","-v","error"]+(["-ss",str(ss),"-t",str(t)] if ss is not None else [])+["-i",p,"-ac","1","-ar","16000","-f","f32le","-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).copy()
def stats(name, a, nwords):
    h=160; db=20*np.log10(np.sqrt(np.mean(a[:len(a)//h*h].reshape(-1,h)**2,axis=1))+1e-9)
    on=db>np.percentile(db,95)-28
    # speaking time = everything except silences longer than 0.25 s
    i=0; silent=0; pauses=[]
    while i<len(on):
        if not on[i]:
            j=i
            while j<len(on) and not on[j]: j+=1
            if j-i>25: silent+=j-i; pauses.append((j-i)/100)
            i=j
        else: i+=1
    speak=(len(on)-silent)/100
    f0,_,_=librosa.pyin(a, fmin=70, fmax=350, sr=16000, frame_length=1024, hop_length=320)
    f0=f0[~np.isnan(f0)]; st=12*np.log2(f0/np.median(f0))
    print(f"{name:8s} len {len(a)/16000:6.2f}s  pace {nwords/speak:4.2f} words/s  pitch median {np.median(f0):5.1f} Hz  pitch swing (10-90%) {np.percentile(st,90)-np.percentile(st,10):5.2f} semitones  pauses {len(pauses)} avg {np.mean(pauses) if pauses else 0:4.2f}s")
for spec in sys.argv[1:]:
    name, path, n, *rng = spec.split("|")
    a = load(path, float(rng[0]), float(rng[1])) if rng else load(path)
    stats(name, a, int(n))
