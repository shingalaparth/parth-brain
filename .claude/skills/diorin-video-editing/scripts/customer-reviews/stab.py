# stabilised clips (24 Dec, third round): pendant locked in one place; every k-th frame of the 100 fps original (even motion); tilt and size changes smoothed out
import subprocess,sys,numpy as np,cv2
from prepm import P,K,OFF,COL
def go(name,clip,a,out,k,z,tg=(.5,.25),H=1920,push=.05,write=True):
    dur,kp=K[clip];ks=sorted(kp);N=round(out*25);b=a+N*k/100;t=a+np.arange(N)*k/100;assert b<=dur+.02,(name,b,dur)
    ox,oy=OFF.get(clip,(0,0));px=(np.interp(t/dur,ks,[kp[q][0] for q in ks])+ox)*2160;py=(np.interp(t/dur,ks,[kp[q][1] for q in ks])+oy)*3840
    r=min(1.,z*.5);vw,vh=2160/z,2160/z*H/1080;M=200
    x0=int(max(0,px.min()-vw*tg[0]-M))//2*2;x1=int(min(2160,px.max()+vw*(1-tg[0])+M))//2*2;y0=int(max(0,py.min()-vh*tg[1]-M))//2*2;y1=int(min(3840,py.max()+vh*(1-tg[1])+M))//2*2
    cw,ch=x1-x0,y1-y0;ow,oh=round(cw*r/2)*2,round(ch*r/2)*2
    p=subprocess.Popen(['ffmpeg','-v','error','-nostdin','-ss',f'{a:.3f}','-i',P%clip,'-an','-vf',f"select='not(mod(n,{k}))',crop={cw}:{ch}:{x0}:{y0},"+COL%(ow,oh),'-fps_mode','passthrough','-frames:v',str(N),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24);F=[]
    while len(F)<N:
        q=p.stdout.read(ow*oh*3)
        if len(q)<ow*oh*3:break
        F.append(np.frombuffer(q,np.uint8).reshape(oh,ow,3))
    p.stdout.close();p.wait();n=len(F);assert n>=N-3,(name,n,N)
    G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F];m=n//2;c0=np.array([(px[m]-x0)*r,(py[m]-y0)*r]);R=330*r*2*.5+90
    # motion of the piece itself: points around the pendant, frame to frame, both ways checked
    A=[None]*n;A[m]=np.eye(3);bad=0
    for seq in (range(m+1,n),range(m-1,-1,-1)):
        for i in seq:
            j=i-1 if i>m else i+1;c=(A[j]@np.array([c0[0],c0[1],1]))[:2];ms=np.zeros_like(G[j]);cv2.circle(ms,(int(c[0]),int(c[1])),int(R),255,-1)
            q=cv2.goodFeaturesToTrack(G[j],220,.01,7,mask=ms);T=None
            if q is not None and len(q)>12:
                u,s1,_=cv2.calcOpticalFlowPyrLK(G[j],G[i],q,None,winSize=(31,31),maxLevel=4);w,s2,_=cv2.calcOpticalFlowPyrLK(G[i],G[j],u,None,winSize=(31,31),maxLevel=4)
                g=(s1.ravel()>0)&(s2.ravel()>0)&(np.linalg.norm((w-q).reshape(-1,2),axis=1)<.7)
                if g.sum()>8:T,_=cv2.estimateAffinePartial2D(q[g],u[g],method=cv2.RANSAC,ransacReprojThreshold=1.2,maxIters=3000,confidence=.995)
            if T is None:T=np.float64([[1,0,0],[0,1,0]]);bad+=1
            A[i]=np.vstack([T,[0,0,1]])@A[j]
    C=np.array([(x@np.array([c0[0],c0[1],1]))[:2] for x in A]);th=np.unwrap([np.arctan2(x[1,0],x[0,0]) for x in A]);sc=np.array([np.hypot(x[0,0],x[1,0]) for x in A])
    def sm(v,s):
        w=int(4*s);e=np.exp(-np.arange(-w,w+1)**2/(2*s*s));e/=e.sum();return np.convolve(np.pad(v,w,'reflect',reflect_type='odd') if len(v)>w else np.pad(v,w,'edge'),e,'valid')
    ts,ss=sm(th,14.),np.exp(sm(np.log(sc),14.));k0=z*.5/r;tx,ty=tg[0]*1080,tg[1]*H
    def mats(tx,ty):
        O=[]
        for i in range(n):
            u=i/max(1,n-1);f=k0*(1+push*(u*u*(3-2*u)))*ss[i]/sc[i];d=-(th[i]-ts[i]);co,si=f*np.cos(d),f*np.sin(d);B=np.array([[co,-si],[si,co]]);v=np.array([tx,ty])-B@C[i];O.append(np.column_stack([B,v]))
        return O
    # keep the picture filled: one fixed shift for the whole clip, never frame by frame
    O=mats(tx,ty);L=[0,0,0,0]
    for x in O:
        e=np.array([[0,0,1],[ow,0,1],[0,oh,1],[ow,oh,1]])@x.T;L[0]=max(L[0],e[0,0],e[2,0]);L[1]=max(L[1],1080-min(e[1,0],e[3,0]));L[2]=max(L[2],e[0,1],e[1,1]);L[3]=max(L[3],H-min(e[2,1],e[3,1]))
    sx=(-L[0] if L[0]>0 else 0)+(L[1] if L[1]>0 else 0);sy=(-L[2] if L[2]>0 else 0)+(L[3] if L[3]>0 else 0);O=mats(tx+sx,ty+sy)
    J=np.diff(C,axis=0);raw=np.abs(np.diff(J,axis=0)).mean()*k0
    W=[cv2.warpAffine(F[i],np.float32(O[i]),(1080,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for i in range(n)]
    while len(W)<N:W.append(W[-1])
    print(name,clip,n,'lost',bad,'| shake before',round(float(raw),2),'px | shift',round(sx),round(sy),'both sides short' if (L[0]>0 and L[1]>0) or (L[2]>0 and L[3]>0) else '',flush=True)
    if not write:return W
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'1080x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'clips_s/{name}.mp4'],stdin=subprocess.PIPE)
    for f in W:q.stdin.write(f.tobytes())
    q.stdin.close();q.wait()
A_=(.5,.145);B_=(.5,.135);M_=(.5,.42);H3=(.5,.5)
L={'n2_a':(2096,.3,5.4,2,2.2,(.62,.175)),'n2_b':(2062,.4,4.6,2,2.2,A_),'n2_c':(2051,2.1,4.0,2,2.2,A_),'n2_d':(2086,1.8,3.2,2,2.2,A_),'n2_e':(2057,2.2,1.9,2,2.2,(.27,.15)),'n2_f':(2055,1.5,2.0,2,2.3,A_),
'n1_o1':(2096,1.4,2.9,2,2.0,H3,1060),'n1_o2':(2086,1.8,2.9,2,2.0,H3,1060),'n1_o3':(2062,1.4,2.9,2,1.9,H3,1060),
'n1_b':(2049,1.0,2.9,2,2.2,A_),'n1_c':(2009,2.7,2.9,2,2.2,A_),'n1_d':(2058,.2,3.8,1,2.1,A_),'n1_e':(2054,.9,2.9,2,2.2,(.45,.12)),'n1_f':(2072,.8,2.9,1,1.7,(.5,.74)),'n1_g':(2019,1.5,1.9,2,2.3,(.5,.12)),'n1_h':(2043,.6,1.9,2,2.3,(.5,.12)),'n1_i':(2040,3.0,1.9,2,1.9,(.5,.12)),'n1_j':(2023,.4,1.9,2,1.9,(.5,.11)),
'n3_a':(2102,1.9,3.2,2,2.0,M_),'n3_b':(2010,3.0,2.3,2,2.2,B_),'n3_g':(2051,2.2,2.5,2,2.2,B_),'n3_h':(2037,.3,3.3,2,2.1,(.5,.15)),'n3_d':(2040,3.2,1.25,2,1.9,M_),'n3_e':(2023,.5,1.25,2,1.9,M_),'n3_i':(2036,2.9,1.25,2,1.9,M_),
'n3_1':(2055,1.0,3.0,2,1.8,H3,640),'n3_2':(2062,.6,3.0,2,1.7,H3,640),'n3_3':(2086,1.8,3.0,2,1.8,H3,640)}
if __name__=='__main__':
    for n in sys.argv[1:]:go(n,*L[n])
