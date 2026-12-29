import sound3 as s,numpy as np,librosa
from sound3 import *
from videos import INS3,v1,v3
M='music/'
def smooth(x,n):
    c=np.cumsum(np.concatenate([np.zeros(1),np.pad(x,(n//2,n-n//2-1),'edge')]));return (c[n:]-c[:-n])/n
def voiced(name,take,ins,L,bed,off,rise,under=13):
    v=librosa.load(take,sr=SR)[0];env=np.abs(v);p=[];a=0
    for t,d in ins:
        w=480;ks=range(int((t-.12)*SR),int((t+.09)*SR),w);k=min(ks,key=lambda q:env[q:q+w*2].mean())
        x=v[a:k].copy();x[-576:]*=np.linspace(1,0,576);p+=[x,np.zeros(int(d*SR))];a=k
    x=v[a:].copy();x[:400]*=np.linspace(0,1,400);p.append(x);x=np.concatenate(p);N=int(L*SR);V=np.zeros(N);V[:min(N,len(x))]=x[:N]
    m=st(load(bed,off,L+.1))[:,:N];act=rms(V[np.abs(V)>.01]);g=db(act-under-rms(m))
    # music steps back a little more while she speaks, and comes up in the pauses and at the end
    e=smooth((np.abs(V)>.02).astype(float),SR//3);duck=np.where(e>.02,1.,1.45);duck=smooth(duck,SR//5)
    E=np.ones(N);z=int(rise*SR);E[z:z+SR]=np.linspace(1,2.0,SR);E[z+SR:]=2.0
    out(st(V)+fade(m*g*E*duck,.05,1.3),name);sf.write(f'tmp/{name}_music.wav',(m*g*E*duck).T,SR);print(name,'voice end',round(len(x)/SR,2),'of',L)
L1=round(v1()[2][-1]*25)/25;out(fade(st(load(M+'Escape Your Love - FASSounds (Pixabay 412230).mp3',37.42,L1)),.02,1.3),'v1')
voiced('v2','voice/take3_mangalsutra.wav',[(a+.36,d) for a,d in [(4.766,.45),(8.526,.6),(11.9,.6),(14.5,.45)]],23.36,M+'BRAZEN - Rockot (Pixabay 654087).mp3',10.57-.36,20.9+.36)
L3=round(v3()[2][-1]*25)/25;voiced('v3','voice/mangalsutra_v3_take1.mp3',INS3,L3,M+'CRAVE - Rockot (Pixabay 559851).mp3',24.203,L3-2)
