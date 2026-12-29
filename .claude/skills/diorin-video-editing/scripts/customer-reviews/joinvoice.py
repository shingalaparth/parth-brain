# video 2: old recording (take3) kept; only its first words come from a new take that says mangalsutra
import librosa,numpy as np,soundfile as sf
SR=48000;old=librosa.load('voice/take3.mp3',sr=SR)[0]
db=lambda x:20*np.log10(np.sqrt(np.mean(x[np.abs(x)>.01]**2)))
def f0(x):
    y=librosa.resample(x,orig_sr=SR,target_sr=16000);p=librosa.yin(y,fmin=120,fmax=420,sr=16000,frame_length=1024);r=librosa.feature.rms(y=y,frame_length=1024,hop_length=256)[0];n=min(len(p),len(r));return float(np.median(p[:n][r[:n]>.02]))
def cent(x):
    y=librosa.resample(x,orig_sr=SR,target_sr=16000);return float(np.median(librosa.feature.spectral_centroid(y=y,sr=16000)[0][librosa.feature.rms(y=y)[0]>.02]))
def quiet(x,a,b):
    w=int(.02*SR);ks=range(int(a*SR),int(b*SR),w//4);return min(ks,key=lambda k:np.abs(x[k:k+w]).mean())+w//2
o=old[:int(2.1*SR)];print('old',round(db(o),1),round(f0(o)),round(cent(o)));R=[]
for i,(a,b) in {1:(2.33,2.58),2:(2.30,2.50),3:(2.24,2.42)}.items():
    x=librosa.load(f'voice/m{i}.mp3',sr=SR)[0];k=quiet(x,a,b);y=x[:k];print(i,round(k/SR,3),round(db(y),1),round(f0(y)),round(cent(y)));R.append((abs(12*np.log2(f0(y)/f0(o)))+abs(cent(y)-cent(o))/300,i,k,y))
_,i,k,y=min(R,key=lambda r:r[0]);t=quiet(old,2.02,2.2);y=y*10**((db(o)-db(y))/20);y[-480:]*=np.linspace(1,0,480);z=old[t:].copy();z[:480]*=np.linspace(0,1,480);n=np.concatenate([y,z]);sf.write('voice/take3_mangalsutra.wav',n,SR)
print('take',i,'old cut',round(t/SR,3),'later by',round((k-t)/SR,3),'length',round(len(n)/SR,2))
