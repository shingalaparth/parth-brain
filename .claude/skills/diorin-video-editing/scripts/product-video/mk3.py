# final maker: max 10 s, cuts on the beat, pendant followed, tremor removed, one resample from the 4K original, music mixed in
import subprocess,socket,sys,time,json,os,re,numpy as np,cv2
from cuts2 import CUTS2
from cu import path
from mk import step
from pos import POS,Z,SPEC
import cu
from newc import NEW,NPOS,NZ,GREY
for (n_,i_),v_ in NEW.items():CUTS2[n_][i_-1]=v_;POS[n_][i_-1]=NPOS[(n_,i_)]
for (n_,i_),v_ in NZ.items():SPEC[(n_,i_-1)]=v_
cu.C[(45,3985)]=(.5,.6,2)
G=1.05;X=9;W,H=1080,1920;MAXT=9.95
MUS={14:419383,17:652735,18:140472,19:212151,20:113843,23:186668,24:272145,28:157949,29:362651,33:292808,34:652744,35:614904,37:149963,39:607828,40:652733,41:557208,43:13350,44:378444,45:410419,46:652729,51:388187,52:419378,54:377963,55:585642,57:652681,58:217698,59:652739,60:491998,62:652730,63:128460,64:620932,65:652745,68:278547,69:652691,72:140060,74:74577}
AN={int(r['f'].split(' ')[0]):r for r in json.load(open('music_an.json'))};MD='../../Music/all downloaded/'
P={p['n']:p for p in json.load(open('prods.json',encoding='utf-8')) if p['n']}
DUR={c['id']:c['dur'] for c in json.load(open('../clips.json',encoding='utf-8'))}
for l in open('newclips.txt'):
    m=re.match(r'IMG_(\d+)\.MOV ([\d.]+)',l);DUR[int(m[1])]=float(m[2])
CZ={k:v[2] for k,v in cu.C.items()}
sku=dict(l.strip().split('\t') for l in open('sku.txt',encoding='utf-8'))
def plan(n):
    L=CUTS2[n];N=len(L);a=AN[MUS[n]];b=np.array(a['beats']);i0=int(np.argmin(abs(b-a['seg'][0][0])));beat=float(np.median(np.diff(b[i0:i0+24])));hb=beat/2
    while hb<.2:hb*=2
    I=min((MAXT-.3)/N,2.9);k=int(I/hb+1e-6);out=[]
    for (c,s,e,sp,l,kd) in L:
        old=str(c).startswith('PRA');v=1.0 if old else step(sp)*.3;av=(min(e+.12,DUR[c]-.05)-s)/v-.3;ki=min(k,int(av/hb+1e-6));out.append([c,s,max(ki,1)*hb,v,l,kd])
    return out,b[i0]-.15 if b[i0]>.15 else 0.,hb
def srv():
    s=socket.socket();s.setsockopt(socket.SOL_SOCKET,socket.SO_RCVBUF,1<<22);s.bind(('127.0.0.1',0));s.listen(1);s.settimeout(60);return s,s.getsockname()[1]
def shot(c,s,N,v,ps,z,inn,off):
    old=str(c).startswith('PRA');SW,SH=(1080,1920) if old else (2160,3840);r=W*z/SW if old else min(1,W*z/SW);z=max(z,1.06) if old else z
    m=0 if old else int(58*z);hw=SW/z*G/2;hh=SH/z*G/2;(xs,ys,xe,ye)=ps
    mx,my=(xs+xe)/2,(ys+ye)/2;f=.75;ax,bx=(mx+f*(xs-mx))*SW,(mx+f*(xe-mx))*SW;ay,by=(my+f*(ys-my)-off)*SH,(my+f*(ye-my)-off)*SH
    lo=lambda a,h,S:min(max(a,h),S-h) if S>2*h else S/2
    ax,bx=lo(ax,hw,SW),lo(bx,hw,SW);ay,by=lo(ay,hh,SH),lo(by,hh,SH)
    x0=max(0,int(min(ax,bx)-hw-m))//2*2;x1=min(SW,int(max(ax,bx)+hw+m))//2*2;y0=max(0,int(min(ay,by)-hh-m))//2*2;y1=min(SH,int(max(ay,by)+hh+m))//2*2
    cw,ch=x1-x0,y1-y0;ow,oh=round(cw*r/2)*2,round(ch*r/2)*2;st=1 if old else step(v);k,port=srv()
    look='d=error_diffusion,format=yuv444p'
    if c in GREY:look='d=none,format=yuv444p10le,zscale=min=bt709:rin=tv:m=gbr:r=pc,format=gbrp10le,lut3d=file=grey.cube:interp=tetrahedral,zscale=min=gbr:rin=pc:m=bt709:r=tv:d=error_diffusion,format=yuv444p,unsharp=5:5:0.75:5:5:0,unsharp=13:13:0.35:5:5:0'
    elif old:look+=',unsharp=5:5:0.5:5:5:0'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s:.3f}','-t',f'{N/30*v+.15:.3f}','-i',path(c),'-an','-vf',f"select='not(mod(n,{st}))',crop={cw}:{ch}:{x0}:{y0},zscale=w={ow}:h={oh}:f=lanczos:tin=bt709:pin=bt2020:min=bt2020nc:t=bt709:p=bt709:m=bt709:r=tv:{look}",'-fps_mode','passthrough','-frames:v',str(N),'-f','rawvideo',f'tcp://127.0.0.1:{port}'],stdin=subprocess.DEVNULL)
    q,_=k.accept();k.close();n=ow*oh*3;F=[]
    while len(F)<N:
        b=bytearray(n);mv=memoryview(b);g=0
        while g<n:
            a=q.recv_into(mv[g:])
            if not a:break
            g+=a
        if g<n:break
        F.append(np.frombuffer(b,np.uint8).reshape(3,oh,ow))
    p.wait();q.close();M=len(F);assert M>=N-3,(c,M,N)
    yc=int(min(max(((ay+by)/2+off*SH-y0)*r,ow/2),oh-ow/2)) if oh>ow else oh//2;hs=min(ow,oh)//2;a=[]
    for f_ in F:
        q0=cv2.GaussianBlur(cv2.resize(f_[0][max(0,yc-hs):yc+hs,ow//2-hs:ow//2+hs],(480,480),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),1.2);a.append(cv2.magnitude(cv2.Sobel(q0,cv2.CV_32F,1,0),cv2.Sobel(q0,cv2.CV_32F,0,1)))
    w=cv2.createHanningWindow((480,480),cv2.CV_32F);u=2*hs/480
    Q=np.vstack([[0,0],np.cumsum([cv2.phaseCorrelate(a[i],a[i+1],w)[0] for i in range(M-1)],0)*u]);g=np.arange(-30,31);e=np.exp(-g**2/(2*9.**2))
    S=np.stack([np.convolve(np.pad(Q[:,j],30,'reflect',reflect_type='odd'),e/e.sum(),'valid') for j in(0,1)],1);D=np.clip(Q-S,-55,55)
    for i in range(N):
        j_=min(i,M-1);t=i/(N-1);zb=t*t*(3-2*t);zz=1/G+(1-1/G)*(zb if inn else 1-zb);hw_,hh_=W/zz/2,H/zz/2
        X0=min(max(((ax+(bx-ax)*t)-x0)*r+D[j_,0],hw_),max(ow-hw_,hw_));Y0=min(max(((ay+(by-ay)*t)-y0)*r+D[j_,1],hh_),max(oh-hh_,hh_))
        T=np.float32([[1/zz,0,X0-hw_+(1/zz-1)/2],[0,1/zz,Y0-hh_+(1/zz-1)/2]])
        yield np.stack([cv2.warpAffine(F[j_][j],T,(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE) for j in range(3)])
def make(n,out):
    R,m0,hb=plan(n);st=[0]
    for x in R:st.append(st[-1]+x[2])
    fr=[round(a*30) for a in st];TOT=fr[-1]+X;mf=MD+AN[MUS[n]]['f'];T=TOT/30
    j=subprocess.run(['ffmpeg','-hide_banner','-nostats','-ss',f'{m0:.3f}','-t',f'{T:.3f}','-i',mf,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;L=json.JSONDecoder().raw_decode(j[j.rindex('{'):])[0]
    gain=-16-float(L['input_i']);k,port=srv();tmp=out+'.part.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv444p','-s',f'{W}x{H}','-r','30','-color_range','tv','-i',f'tcp://127.0.0.1:{port}','-ss',f'{m0:.3f}','-t',f'{T:.3f}','-i',mf,'-map','0:v','-map','1:a','-af',f'volume={gain:.2f}dB,alimiter=limit=0.84:level=false,afade=t=in:d=0.05,afade=t=out:st={T-.8:.3f}:d=0.8,aresample=48000','-c:a','aac','-b:a','192k','-ac','2','-pix_fmt','yuv420p','-c:v','libx264','-preset','medium','-crf','18','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',tmp],stdin=subprocess.DEVNULL);q,_=k.accept();tail=[];cnt=0
    for i,(c,s,I,v,l,kd) in enumerate(R):
        z=CZ[(n,c)] if kd=='C' else SPEC.get((n,i),Z[kd]);z=1.06 if str(c).startswith('PRA') else z;off={'C':.02,'M':.045,'W':.05}[kd];N=fr[i+1]-fr[i]+X;buf=[]
        for jx,f in enumerate(shot(c,s,N,v,POS[n][i],z,i%2==0,off)):
            if jx<len(tail):a=(jx+1)/(len(tail)+1);a=a*a*(3-2*a);f=cv2.addWeighted(tail[jx].reshape(-1),1-a,f.reshape(-1),a,0).reshape(3,H,W)
            buf.append(f)
            if len(buf)>X:q.sendall(buf.pop(0).tobytes());cnt+=1
        tail=buf
    for f in tail:q.sendall(f.tobytes());cnt+=1
    q.close();e.wait();assert cnt==TOT and e.returncode==0,(cnt,TOT,e.returncode);os.replace(tmp,out);return T
OUT='../../3 Final/'
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);todo=[int(a) for a in sys.argv[1:]] or list(CUTS2)
    for n in todo:
        o=f"{OUT}{sku[str(n)]} {P[n]['name']}.mp4"
        if os.path.exists(o) and len(sys.argv)<2:continue
        t=time.time()
        try:d=make(n,o);print(f"{n} {P[n]['name']} {d:.2f}s made in {time.time()-t:.0f}s",flush=True)
        except Exception as x:print(f"{n} {P[n]['name']} FAILED {x!r}",flush=True)
