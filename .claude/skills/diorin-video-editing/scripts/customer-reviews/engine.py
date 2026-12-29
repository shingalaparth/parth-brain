import cv2,numpy as np,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,25
F='C:/Windows/Fonts/'
import os
FD=[d for d in ('C:/Windows/Fonts/',os.environ['LOCALAPPDATA']+'/Microsoft/Windows/Fonts/') if os.path.exists(d+'Montserrat-Bold.ttf')][0]
def ease(x): x=min(1,max(0,x));return x*x*(3-2*x)
def out(x): x=min(1,max(0,x));return 1-(1-x)**3
IM={}
def chat(i):
    if i not in IM: IM[i]=cv2.imread(f'shots/real/{i}.jpg')
    return IM[i]
def card(fr,i,x,y,w,y0,y1,a=1.,r=34):
    """real screenshot rows y0..y1 as a rounded card, sub-pixel placed"""
    src=chat(i);s=w/716;h=(y1-y0)*s
    X0,Y0=max(0,int(x)-50),max(0,int(y)-40);X1,Y1=min(W,int(x+w)+50),min(H,int(y+h)+70)
    if X1<=X0 or Y1<=Y0: return
    rw,rh=X1-X0,Y1-Y0
    M=np.float32([[s,0,x-X0],[0,s,y-Y0-y0*s]])
    im=cv2.warpAffine(src,M,(rw,rh),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    m=np.zeros((rh,rw),np.uint8);sh=3;k=1<<sh
    p=lambda v:int(round(v*k))
    l,t,rr,b=x-X0,y-Y0,x-X0+w-1,y-Y0+h-1
    cv2.rectangle(m,(p(l+r),p(t)),(p(rr-r),p(b)),255,-1,cv2.LINE_AA,sh);cv2.rectangle(m,(p(l),p(t+r)),(p(rr),p(b-r)),255,-1,cv2.LINE_AA,sh)
    for cx,cy in((l+r,t+r),(rr-r,t+r),(l+r,b-r),(rr-r,b-r)): cv2.circle(m,(p(cx),p(cy)),p(r),255,-1,cv2.LINE_AA,sh)
    q=cv2.resize(m,(max(1,rw//4),max(1,rh//4)));q=cv2.GaussianBlur(q,(0,0),6);q=cv2.resize(q,(rw,rh));q=np.roll(q,14,0)
    roi=fr[Y0:Y1,X0:X1].astype(np.float32);sd=(q.astype(np.float32)/255*.5*a)[...,None];roi*=1-sd
    mm=(m.astype(np.float32)/255*a)[...,None];fr[Y0:Y1,X0:X1]=np.clip(roi*(1-mm)+im*mm,0,255)
def text(lines,size,color=(255,255,255),font='Montserrat-Bold.ttf',gold=()):
    f=ImageFont.truetype(FD+font if 'Mont' in font else F+font,size);lh=int(size*1.22)
    im=Image.new('RGBA',(W,lh*len(lines)+80),(0,0,0,0));sh=Image.new('L',im.size,0);d=ImageDraw.Draw(im);ds=ImageDraw.Draw(sh);sp=f.getlength(' ')
    for n,l in enumerate(lines):
        ws=l.split(' ');tw=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1);x=(W-tw)/2
        assert tw<960,(l,tw)
        for w in ws:
            c=(246,206,120) if w.strip('.,!?').lower() in gold else color
            ds.text((x,40+n*lh+3),w,font=f,fill=255);d.text((x,40+n*lh),w,font=f,fill=c+(255,));x+=f.getlength(w)+sp
    s=np.asarray(sh.filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255;s=np.clip(s*1.5,0,.85)
    A=np.asarray(im).astype(np.float32);al=A[...,3]/255;o=al+s*(1-al)
    rgb=(A[...,2::-1]*al[...,None])/np.maximum(o,1e-3)[...,None]
    return rgb,o
def put(fr,t,cy,a=1.):
    rgb,al=t;h=rgb.shape[0];y=int(cy-h/2);R=fr[y:y+h].astype(np.float32);m=(al*a)[...,None];fr[y:y+h]=np.clip(R*(1-m)+rgb*m,0,255)
class Clip:
    def __init__(s,p,photo=None):
        s.ph=photo
        if photo is None: s.c=cv2.VideoCapture(p);s.last=None
        else: s.im=cv2.imread(p)
    def get(s,k,n):
        if s.ph is not None:
            (x0,y0,w0),(x1,y1,w1)=s.ph;e=k/max(1,n-1);w=w0*(w1/w0)**e;x=x0+(x1-x0)*e;y=y0+(y1-y0)*e;z=W/w
            return cv2.warpAffine(s.im,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_CUBIC)
        ok,i=s.c.read()
        if ok: s.last=i
        return s.last.copy()
class Three:
    def __init__(s,ps):
        s.c=[Clip(p) for p in ps];s.n=[text([str(i+1)],92) for i in range(3)]
    def get(s,k,n):
        o=np.vstack([c.get(k,n) for c in s.c])
        for i,(rgb,al) in enumerate(s.n):
            h=rgb.shape[0];y=640*i+(270 if i==0 else 120)-h//2;rgb=np.roll(rgb,-430,1);a=np.roll(al,-430,1);R=o[y:y+h].astype(np.float32);o[y:y+h]=np.clip(R*(1-a[...,None])+rgb*a[...,None],0,255)
        o[637:643]=255;o[1277:1283]=255
        return o
class Layers:
    """opening of video 1: two mangalsutras at once from frame 0, the third layer comes up on the beat; slanted edges with a shadow"""
    def __init__(s,ps,beat):
        s.c=[Clip(p) for p in ps];s.b=beat;s.X,s.Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));s.sl=-(s.X-W/2)/(W/2)*46
    def get(s,k,n):
        t=k/FPS;e=ease((t-s.b)/.6);b1=960-320*e;b2=H+70-(H+70-1280)*e;I=[c.get(k,n).astype(np.float32) for c in s.c]
        def place(im,cy,dx=0):
            h=im.shape[0];return cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,cy-h/2]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        o=place(I[0],b1/2+75*e)
        for im,b,cy in ((I[1],b1,(b1+min(b2,H))/2),(I[2],b2,b2+320)):
            d=s.Y-(b+s.sl)
            if d.max()<-60:continue
            sh=np.clip(1+d/46,0,1)*(d<0)*.42;o*=(1-sh)[...,None];m=np.clip(d+.5,0,1)[...,None];o=o*(1-m)+place(im,cy)*m
            g=np.clip(3.2-abs(d-1),0,1)[...,None];o=o*(1-g)+np.float32([178,222,250])*g
        return np.clip(o,0,255).astype(np.uint8)
# per chat: (full y0,y1),(close y0,y1)
R={14:(66,895,488,885),33:(66,920,488,832),6:(66,985,598,985),20:(66,895,488,885),4:(66,1140,742,1132),17:(66,780,488,772),25:(66,900,488,735),7:(66,810,488,808),18:(66,870,488,862),
24:(66,1000,488,900),3:(66,785,488,780),13:(66,785,488,780),23:(66,960,488,900),26:(66,905,488,900),27:(66,900,488,890),21:(66,1080,800,1078),10:(66,900,488,890),11:(66,945,488,940),28:(66,1085,488,960),30:(66,1080,488,1060)}
def drawcard(fr,c,t):
    """c: chat, w, y (full), cw close width, cy close y, pop time or None, zoom time or None"""
    f0,f1,q0,q1=R[c['i']];f0,f1=(q0,q1) if c.get('near') else (f0,f1);a=1;x=(W-c['w'])/2;y=c['y'];w=c['w']
    if c.get('pop') is not None:
        u=(t-c['pop'])/.32
        if u<0:return
        e=out(u);a=min(1,u*1.6);sc=.9+.1*e;y=y+(1-e)*110+(f1-f0)*w/716*(1-sc)/2;w*=sc;x=(W-w)/2
    z=0
    if c.get('zoom') is not None: z=ease((t-c['zoom'])/.7)
    if z>0:
        cw=c.get('cw',1067);v=1-(1-z)**2.6;y0=f0+(q0-f0)*v;y1=f1+(q1-f1)*v
        x=x+(c.get('cx',40)-x)*z;y=y+(c['cy']-y)*z;w=w+(cw-w)*z
    else: y0,y1=f0,f1
    if c.get('pop2'): pass
    card(fr,c['i'],x,y,w,y0,y1,a)
def render(scenes,caps,path,probe=None):
    """scenes: dict(clip,end,cards,texts) ; caps: (img,t0,t1,cy)"""
    p=None
    if probe is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',path],stdin=subprocess.PIPE)
    k=0;st=0;shots=[]
    for s in scenes:
        e=round(s['end']*FPS);n=e-k0 if False else e-k;c=s['clip'];b=k
        for j in range(n):
            t=k/FPS;fr=c.get(j,n);do=probe is None or any(abs(k-round(q*FPS))<1 for q in probe)
            if do:
                for g in s.get('dark',()): fr=(fr*g).astype(np.uint8)
                for cd in s.get('cards',()): drawcard(fr,cd,t)
                for im,t0,t1,cy in caps:
                    if t0<=t<t1: put(fr,im,cy,min(1,(t-t0)/.16+.15))
                if p: p.stdin.write(fr.tobytes())
                else: shots.append((t,fr.copy()))
            k+=1
    if p: p.stdin.close();p.wait()
    return shots
def sheet(shots,path,cols=9,w=270):
    h=w*16//9;t=[]
    for q,f in shots:
        i=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA);cv2.putText(i,'%.2f'%q,(5,18),0,.55,(0,255,255),2);t.append(i)
    while len(t)%cols:t.append(np.zeros_like(t[0]))
    cv2.imwrite(path,np.vstack([np.hstack(t[i:i+cols]) for i in range(0,len(t),cols)]))
