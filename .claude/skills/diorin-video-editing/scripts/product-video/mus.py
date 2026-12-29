import json,glob,sys,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
SR=22050
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-t','240','-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(r,np.float32)
def an(f):
    import librosa
    y=load(f);o=librosa.onset.onset_strength(y=y,sr=SR,hop_length=512);bpm,b=librosa.beat.beat_track(onset_envelope=o,sr=SR,hop_length=512);b=librosa.frames_to_time(b,sr=SR,hop_length=512)
    rms=librosa.feature.rms(y=y,frame_length=4096,hop_length=2205)[0] # 0.1 s
    S=np.abs(librosa.stft(y,n_fft=4096,hop_length=8192));c=librosa.feature.chroma_stft(S=S**2,sr=SR).mean(1)
    Mj=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);Mn=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
    k=[(np.corrcoef(np.roll(m,i),c)[0,1],n) for i in range(12) for m,n in((Mj,'maj'),(Mn,'min'))];cen=float(librosa.feature.spectral_centroid(S=S,sr=SR).mean())
    fr=librosa.fft_frequencies(sr=SR,n_fft=4096);P=(S**2).mean(1);bass=float(P[fr<150].sum()/P.sum());perc=float(o.std()/ (o.mean()+1e-9))
    return dict(f=f.replace('\\','/').split('/')[-1],dur=len(y)/SR,bpm=float(np.atleast_1d(bpm)[0]),beats=[round(float(x),3) for x in b],rms=[round(float(x),4) for x in rms],mode=max(k)[1],cen=round(cen),bass=round(bass,2),perc=round(perc,2),reg=float(np.std(np.diff(b))/np.mean(np.diff(b))) if len(b)>8 else 9)
if __name__=='__main__':
    F=sorted(glob.glob('../../Music/all downloaded/*.mp3'))
    with ProcessPoolExecutor(3) as x:R=list(x.map(an,F))
    json.dump(R,open('music_an.json','w'));print(len(R))
    for r in R:
        m=np.array(r['rms']);print(f"{r['f'][:46]:46} {r['dur']:4.0f}s bpm{r['bpm']:4.0f} {r['mode']} cen{r['cen']:5} bass{r['bass']:.2f} perc{r['perc']:.1f} reg{r['reg']:.2f} first>half {next((i/10 for i,v in enumerate(m) if v>.5*np.percentile(m,90)),0):.0f}s")
