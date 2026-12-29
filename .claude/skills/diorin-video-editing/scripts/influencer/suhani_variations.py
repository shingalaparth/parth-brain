"""Suhani: her own sound effects + song (song dips under her effects), and 3 creative cuts. python variations.py main|beat|rewind|album"""
import sys,subprocess,wave,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FPS=30;W,H=1080,1920;SR=48000;B=0.625;T0=0.38          # song beat 0.625 s, first strong beat 0.38 s after the song start (9.82 s)
bt=lambda n:T0+n*B
@lru_cache(24)
def fr(i):return cv2.imread("D:/hf-tmp/suh/%04d.jpg"%min(max(int(i),0),628))
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
ORIG,SONG=rd("orig.wav"),rd("song48.wav")
def zoom(im,z,cx=.5,cy=.5):
    if z<=1.001:return im
    w,h=W/z,H/z;x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h)
    return cv2.warpAffine(im,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_CUBIC)
def audio(segs,dur,name):
    """segs = (out start, source start, length): her own sound travels with its picture"""
    n=int(dur*SR);fx=np.zeros((n,2),np.float32);f=int(.008*SR)
    for o,s,l in segs:
        x=ORIG[int(s*SR):int((s+l)*SR)].copy();r=np.linspace(0,1,f)[:,None]
        if len(x)<2*f:continue
        x[:f]*=r;x[-f:]*=r[::-1];a=int(o*SR);x=x[:n-a];fx[a:a+len(x)]+=x
    so=SONG[:n].copy();k=int(1.3*SR);so[-k:]*=(np.linspace(1,0,k)**1.5)[:,None]
    e=np.abs(fx).max(1);m=SR//100;e=e[:len(e)//m*m].reshape(-1,m).max(1);on=(e>.03).astype(float)
    g=np.zeros(len(on));v=0
    for i,o in enumerate(on):v=max(o,v*0.88) if o==0 else min(1,v+.34);g[i]=v
    g=np.interp(np.arange(n),np.arange(len(g))*m,g);so*=(1-.45*g)[:,None]*.75          # song about 5 dB down while her effect plays
    for x,o in((fx+so,name),(fx,name+"_nomusic")):
        raw=f"{o}_raw.wav";w=wave.open(raw,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x/2,-1,1)*32767).astype(np.int16).tobytes());w.close()
        af="volume=6dB,alimiter=limit=0.84:level=false" if o.endswith("nomusic") else "volume=6dB,loudnorm=I=-14:TP=-1.2:LRA=20,aresample=48000"
        subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",af,f"{o}.wav"],check=True)
def write(frames,out,name):
    v=f"{name}_v.mp4";p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","17","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",v],stdin=subprocess.PIPE)
    for im in frames:p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0;mux(v,out,name)
def mux(v,out,name):
    for a,o in((name,f"../{out}.mp4"),(name+"_nomusic",f"../no music/{out}.mp4")):
        subprocess.run(["ffmpeg","-v","error","-y","-i",v,"-i",a+".wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",o],check=True)
def punch(t,amt=.10,d=.38):return 1+amt*max(0,1-t/d)**2                      # small zoom that settles on each beat

def beat():
    # beats, source start, zoom centre x y, base zoom, punch
    S=[(None,.15,.5,.45,1,.05),(2,1.2,.5,.75,1,.10),(2,2.73,.5,.7,1,.10),(1,5.45,.5,.75,1,.08),(1,6.23,.85,.55,1.0,.22),(2,7.07,.25,.65,1.0,.12),(1,8.2,.2,.45,1.45,.12),
       (1,9.0,.2,.5,1,.14),(1,10.55,.75,.5,1,.10),(1,11.7,.5,.5,1.18,.10),(1,13.25,.5,.4,1,.08),(2,16.9,.52,.5,1.22,.12),(1,14.0,.5,.4,1,.08),(1,15.9,.5,.4,1,.08),(2,18.5,.5,.5,1,.07),(2,19.72,.5,.4,1,.05)]
    t=0;L=[]
    for n,s,cx,cy,z,p in S:
        l=(bt(1) if n is None else n*B);L.append((t,s,l,cx,cy,z,p));t+=l
    N=round(t*FPS)
    def g():
        for i in range(N):
            x=i/FPS+1e-6;o,s,l,cx,cy,z,p=[q for q in L if q[0]<=x][-1];u=x-o
            pz=punch(u,p)+(punch(u-B,p*.6)-1 if l>1.0 and u>=B else 0)
            yield zoom(fr(min(round((s+u)*FPS),588) if s==18.5 else round((s+u)*FPS)),z*pz+.012*u,cx,cy)
    ends=[(1.2,2.73),(2.73,4.36),(5.3,6.23),(6.23,7.06),(7.07,8.96),(9.0,10.49),(18.47,19.62),(19.63,20.96)]
    for o,s,l,*_ in L:print(f"{o:5.2f}-{o+l:5.2f} from {s}-{s+l:.2f}")
    audio([(o,s,l) for o,s,l,*_ in L],N/FPS,"beat");write(g(),"Suhani 1 - fast beat cut","beat")

def rewind():
    a=bt(2);b=bt(4)                                                        # look first, then rewind to the box, then her full story
    N1,N2=round(a*FPS),round(b*FPS);body=[(1.2,10.5),(13.1334,16.7),(18.4667,20.967)];seg=[];t=N2
    for s,e in body:n=round((e-s)*FPS);seg.append((t,round(s*FPS),n));t+=n
    def g():
        for i in range(N1):yield zoom(fr(round(16.78*FPS)+i),1.22*punch(i/FPS,.10)+.02*i/N1,.52,.5)
        k0,k1=round(16.7*FPS),round(1.2*FPS)
        for i in range(N2-N1):
            u=lambda q:(lambda x:x*x*(3-2*x))(q/(N2-N1))
            p=[k0+(k1-k0)*u(i+j/4) for j in range(4)]
            im=np.mean([fr(round(q)).astype(np.float32) for q in p],0)
            sh=int(14*np.sin(i*2.1));im=np.roll(im,sh,0);im[::4]*=.90          # soft tape look
            yield im.clip(0,255).astype(np.uint8)
        for o,s,n in seg:
            for i in range(n):yield zoom(fr(s+i),punch(i/FPS,.05))
    audio([(0,16.78,a)]+[(o/FPS,s/FPS,n/FPS) for o,s,n in seg],t/FPS,"rewind");print("length",t/FPS);write(g(),"Suhani 2 - rewind start","rewind")

def album():
    pink=cv2.cvtColor(np.array(Image.open("pink.png").convert("RGB")),cv2.COLOR_RGB2BGR)
    font=ImageFont.truetype("C:/Windows/Fonts/segoescb.ttf",62)
    # on (beat), source start, crop x y w (4:5), label, tilt, collage place x y tilt
    P=[(6,4.90,150,700,860,"the box",-4,300,470,-7),(8,7.07,0,560,1080,"the necklace",3.5,790,560,6),(11,11.40,270,520,704,"putting it on",-3,290,1010,5),(13,16.75,180,520,740,"on me",3,800,1110,-5),(16,14.02,120,330,860,"the look",-2.5,540,1530,3)]
    PW,PH,M,BT=820,1010,34,150;fw,fh=PW+2*M,PH+M+BT                           # photo card
    def card(im,x,y,w,label):
        h=min(round(w*PH/PW),1920-y);c=cv2.resize(im[y:y+h,x:x+w],(PW,PH),interpolation=cv2.INTER_CUBIC)
        k=np.full((fh,fw,3),(247,250,252),np.uint8);k[M:M+PH,M:M+PW]=c
        q=lab[label];s=k[M+PH:M+PH+BT];a=q[...,None]/255.;k[M+PH:M+PH+BT]=(s*(1-a)+np.array([92,60,150])*a).astype(np.uint8);return k
    lab={}
    for p in P:
        q=Image.new("L",(fw,BT),0);ImageDraw.Draw(q).text((fw/2,BT/2-4),p[5],font=font,fill=255,anchor="mm");lab[p[5]]=np.array(q)
    mask=np.full((fh,fw),255,np.uint8);pad=60;shm=cv2.GaussianBlur(cv2.copyMakeBorder(mask,pad,pad,pad,pad,cv2.BORDER_CONSTANT),(0,0),22)
    def put(bg,k,cx,cy,sc,ang,al=1):
        R=cv2.getRotationMatrix2D((fw/2,fh/2),ang,sc);R[:,2]+=[cx-fw/2,cy-fh/2];R2=R.copy();R2[:,2]-=R[:,:2]@[pad,pad];R2[:,2]+=[8,18]
        s=cv2.warpAffine(shm,R2,(W,H)).astype(np.float32)[...,None]/255*.38*al;a=cv2.warpAffine(mask,R,(W,H),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255*al
        c=cv2.warpAffine(k,R,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        o=bg*(1-s);return (o*(1-a)+c*a).clip(0,255).astype(np.uint8)
    ez=lambda x:1-(1-min(max(x,0),1))**3
    st=[round(bt(p[0])*FPS) for p in P];COL=round(bt(19)*FPS);FULL=round(bt(21)*FPS);END=FULL+round(1.30*FPS);last=[]
    SP=[(1.33,)]
    def g():
        for i in range(st[0]):yield fr(i)
        base=pink.copy()
        for j,p in enumerate(P):
            n=(st+[COL])[j+1]-st[j];lim=[1.3,1.88,1.72,1.70,1.62][j]
            for i in range(n):
                k=card(fr(round((p[1]+min(i/FPS,lim))*FPS)),p[2],p[3],p[4],p[5]);e=ez(i/9)
                if j==0 and i<9:                                               # full screen shrinks into the first photo
                    bg=pink
                else:bg=base
                yield put(bg,k,540,900,1.0+.28*(1-e),p[6]*e+(1-e)*-p[6],ez(i/4))
            last.append(k);base=put(base,k,540,900,1.0,p[6])
        for i in range(FULL-COL):
            e=ez(i/16);im=pink.copy()
            for p,k in zip(P,last):im=put(im,k,540+(p[7]-540)*e,900+(p[8]-900)*e,1-.47*e,p[6]+(p[9]-p[6])*e)
            yield im
        for i in range(END-FULL):yield zoom(fr(round(19.6334*FPS)+i),punch(i/FPS,.07),.5,.4)
    segs=[(0,0,st[0]/FPS)]+[(a/FPS,p[1],min(((st+[COL])[j+1]-a)/FPS,[1.3,1.88,1.72,1.70,1.62][j])) for j,(a,p) in enumerate(zip(st,P))]+[(COL/FPS,18.4,1.2),(FULL/FPS,19.6334,1.30)]
    print("length",END/FPS,"photos at",[round(x/FPS,2) for x in st]);audio(segs,END/FPS,"album");write(g(),"Suhani 3 - photo album","album")

if __name__=="__main__":
    k=sys.argv[1]
    if k=="main":
        audio([(0,0,20.96)],20.967,"main");subprocess.run(["ffmpeg","-v","error","-y","-i","../Suhani - no music.mp4","-map","0:v","-c","copy","main_v.mp4"],check=True);mux("main_v.mp4","Suhani","main")
    else:globals()[k]()
