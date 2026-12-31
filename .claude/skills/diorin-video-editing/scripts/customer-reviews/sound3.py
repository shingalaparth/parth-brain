import numpy as np,librosa,soundfile as sf,subprocess,sys
SR=48000
def load(f,t=0,d=None): return librosa.load(f,sr=SR,mono=False,offset=t,duration=d)[0]
db=lambda x:10**(x/20)
def rms(x): 
    y=x.mean(0) if x.ndim>1 else x; return 20*np.log10(np.sqrt((y**2).mean())+1e-9)
def st(x): return np.vstack([x,x]) if x.ndim==1 else x
def fade(x,i,o):
    n=x.shape[1];e=np.ones(n);a=int(i*SR);b=int(o*SR)
    if a:e[:a]=np.linspace(0,1,a)
    if b:e[-b:]*=np.cos(np.linspace(0,np.pi/2,b))
    return x*e
B='D:/Exported video from capcut/1 Mehul_labs/Ai edits/8 Shared/_Project Analysis/shared-assets/Mangalsutra-TOFU-music/'
def grid(f,off,dur=25):
    y,s=librosa.load(f,sr=22050,offset=off,duration=dur);t,b=librosa.beat.beat_track(y=y,sr=s,units='time');i=np.arange(len(b));k=np.polyfit(i,b,1);return off+k[1],k[0]
def out(x,n): 
    x=x/max(1e-6,abs(x).max())*.7;sf.write(f'tmp/{n}_raw.wav',x.T,SR)
    import json,re
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f'tmp/{n}_raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'tmp/{n}_raw.wav','-af',f"loudnorm=I=-14:TP=-1.2:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}",'-ar','48000',f'tmp/{n}.wav'],check=True)
def voiced(name,take,ins,L,bed,off,rise):
    v=librosa.load(take,sr=SR)[0];env=np.abs(v);p=[];a=0
    for t,d in ins:
        w=int(.01*SR);ks=range(int((t-.12)*SR),int((t+.09)*SR),w);k=min(ks,key=lambda q:env[q:q+w*2].mean());print('gap',t,round(k/SR,3),'dB',round(rms(v[k:k+w*2])))
        x=v[a:k].copy();f=int(.012*SR);x[-f:]*=np.linspace(1,0,f);p+=[x,np.zeros(int(d*SR))];a=k
    x=v[a:].copy();x[:400]*=np.linspace(0,1,400);p.append(x);x=np.concatenate(p);N=int(L*SR);V=np.zeros(N);V[:min(N,len(x))]=x[:N];print(name,'voice end',round(len(x)/SR,2),'of',L)
    m=st(load(bed,off,L+.1))[:,:N];act=rms(V[np.abs(V)>.01]);g=db(act-19-rms(m));E=np.ones(N);z=int(rise*SR);E[z:z+SR]=np.linspace(1,2.2,SR);E[z+SR:]=2.2
    out(st(V)+fade(m*g*E,.3,1.3),name)
if __name__=='__main__':
    from videos import INS3,v3
    L=round(v3()[2][-1]*25)/25;print('v3 length',L)
    voiced('v3','voice/ring_take1.mp3',INS3,L,B+'indian-love.mp3',8.47,L-2.0)
