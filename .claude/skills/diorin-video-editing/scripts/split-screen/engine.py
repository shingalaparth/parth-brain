"""Shared editor for the 5 script videos (2026-12-12). A spec file (s1.py ... s5.py) fills in voice pauses, shots,
overlays and sounds, then calls run(). Usage: python s1.py stills|render|audio
Rules kept here: voice never changes speed (only pauses added), clip max 3 s, slight zoom on every shot,
music about 20 dB under the voice, 1080x1920, -14 LUFS."""
import sys,json,subprocess,os,numpy as np,cv2,soundfile as sf,librosa,warnings
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt,fftconvolve
warnings.filterwarnings("ignore")
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(os.path.dirname(HERE)); RAW=P+"/raw/"; AE=os.path.dirname(os.path.dirname(P))
M="mangalustra making/IMG_"; R="Rakhdi/IMG_"; Q="QC/IMG_"; N="navratri/IMG_"; VID="Rakhdi/VID20260729105755"
FPS=30; W,H=1080,1920; SR=48000; OW,OH=1296,2304
MUS=AE+"/8 Shared/_Project Analysis/shared-assets/Mangalsutra-TOFU-music/"; SFX="D:/EDITING raw/Sound Effects(premium)/Essential SFX/"
LOGO="D:/Editing Project/Diorin/Logo/"; GF="C:/Windows/Fonts/georgia"
IV=(252,248,241); BL=(255,214,227); WINE=(142,79,104); INK=(43,32,36); CREAM=(251,246,241); GOLD=(214,170,96)
def font(sz,it=False,bold=False): return ImageFont.truetype(GF+("z" if it and bold else "i" if it else "b" if bold else "")+".ttf",sz)
MODE=sys.argv[1] if len(sys.argv)>1 else "stills"
# ---------------------------------------------------------------- voice timeline
def norm(x): return x.lower().replace("...","").strip(".,!?'\"")
class Voice:
    def __init__(s,sid,pauses,beat):
        s.w=json.load(open(f"{P}/voice/new/{sid} - Geet M.words.json")); s.v,_=librosa.load(f"{P}/voice/new/{sid} - Geet M.mp3",sr=SR)
        s.r=librosa.feature.rms(y=s.v,frame_length=960,hop_length=480)[0]
        sp=sorted([(s.idx(p[0],p[1]),)+tuple(p[2:]) for p in pauses]); s.splits=[0]+[x[0] for x in sp]
        s.b=[0.0]+[s.cut(x[0]) for x in sp]+[len(s.v)/SR]; t=.15; s.st=[]; s.out=[]; s.gaps={}; s.gaplen={}
        for k in range(len(s.splits)):
            s.st.append(t); s.out.append((t,s.v[int(s.b[k]*SR):int(s.b[k+1]*SR)])); t+=s.b[k+1]-s.b[k]
            if k<len(sp):
                p=sp[k][1]
                if isinstance(p,tuple):
                    nb=p[1] or max(2,2*round(1.2/beat)); nm=p[2] if len(p)>2 else "gap"; s.gaps[nm]=t-.05; s.gaplen[nm]=nb*beat; t+=nb*beat
                else: t+=p
        s.end=t
    def idx(s,text,n=1):
        c=0
        for i,x in enumerate(s.w):
            if norm(x[2])==norm(text):
                c+=1
                if c==n: return i
        raise SystemExit(f"word not found: {text} #{n}")
    def cut(s,i):
        a,b=s.w[i-1][0]+.1,s.w[i][0]+.25; x=s.r[int(a*100):int(b*100)]; k=np.convolve((x<10**(-42/20)).astype(float),np.ones(9)/9,"same"); return (int(a*100)+int(np.argmax(k-x)))/100
    def at(s,text,n=1,d=-.06):
        i=s.idx(text,n); k=max(j for j,x in enumerate(s.splits) if x<=i); return s.st[k]+s.w[i][0]-s.b[k]+d
    def wend(s,text,n=1):
        i=s.idx(text,n); k=max(j for j,x in enumerate(s.splits) if x<=i); return s.st[k]+s.w[i][1]-s.b[k]
# ---------------------------------------------------------------- shots
def S(t,c,i,sp=1.,crop=(1,.5,.5),z=(1.,1.06),eq=""): return dict(t=t,c=c,i=i,sp=sp,crop=crop,z=z,eq=eq)
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,"
LOOK="eq=gamma=1.04:contrast=1.07:saturation=1.03,colorbalance=rs=.010:bs=-.020:rm=.018:gm=.004:bm=-.024:rh=.02:bh=-.03"
def vf_for(c,sp,crop,ow,oh,eq,look):
    s,x,y=crop; cw=int(2160*s*min(1,(ow/oh)/(9/16)))//2*2; ch=int(cw*oh/ow)//2*2
    if ch>3840: ch=3840; cw=int(ch*ow/oh)//2*2
    X=int(min(max(x*2160-cw/2,0),2160-cw)); Y=int(min(max(y*3840-ch/2,0),3840-ch))
    return f"setpts=PTS/{sp},fps={FPS},crop={cw}:{ch}:{X}:{Y},scale={ow}:{oh}:flags=lanczos,{'' if 'VID' in c else TM}{look}{','+eq if eq else ''},unsharp=5:5:0.35:5:5:0,format=rgb24"
def src(c): return RAW+c+(".mp4" if "VID" in c else ".MOV")
def reader(c,i,sp,dur,crop,ow=OW,oh=OH,eq="",look=LOOK,hw=True):
    p=subprocess.Popen(["ffmpeg","-v","error"]+(["-hwaccel","d3d11va"] if hw else [])+["-ss",f"{i:.3f}","-i",src(c),"-vf",vf_for(c,sp,crop,ow,oh,eq,look),"-frames:v",str(int(dur*FPS)+3),"-f","rawvideo","-"],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    last=None
    while True:
        b=p.stdout.read(ow*oh*3)
        if len(b)<ow*oh*3:
            p.stdout.close(); p.wait()
            if last is None: raise SystemExit("no frames "+c)
            print("  !! clip ran out, holds last frame:",c)
            while True: yield last
        last=np.frombuffer(b,np.uint8).reshape(oh,ow,3); yield last
def one(c,i,sp,el,crop,ow=OW,oh=OH,eq="",look=LOOK):    # single frame for stills
    for k in range(4):
        try: return next(reader(c,i+el*sp,1.,.04,crop,ow,oh,eq,look,hw=k<2))
        except SystemExit:
            if k==3: raise
def band_h(n): return int(1296*(H//n)/1080)//2*2
def SP(t,panels,stagger=.12,arrive=None):       # 2 or 3 clips at once, stacked
    return dict(t=t,c=None,i=0,sp=1.,crop=None,z=(1.,1.04),eq="",split=[(c,i,cr,(arrive[k] if arrive else t+k*stagger)) for k,(c,i,cr) in enumerate(panels)])
def BUILD(t,base,panels):                         # panels arrive one by one (on words) over a base clip
    c,i,cr=base; return dict(t=t,c=c,i=i,sp=1.,crop=cr,z=(1.,1.04),eq="",split=[(c_,i_,cr_,at) for c_,i_,cr_,at in panels])
def zoomed(f,z,ow,oh,w,h):
    k=w/ow*z; A=np.float32([[k,0,w/2-k*ow/2],[0,k,h/2-k*oh/2]]); return cv2.warpAffine(f,A,(w,h),flags=cv2.INTER_LINEAR)
# ---------------------------------------------------------------- text pieces
def rich(d,X,y,tx,size,colors=(IV,BL),fi=None,f=None):
    f=f or font(size); fi=fi or font(size,True)
    for k,p in enumerate(tx.split("*")):
        if p: ff=fi if k%2 else f; d.text((X,y),p,font=ff,fill=(colors[1] if k%2 else colors[0])+(255,)); X+=d.textlength(p,font=ff)
def rwidth(d,tx,size):
    return sum(d.textlength(p,font=font(size,k%2==1)) for k,p in enumerate(tx.split("*")) if p)
def textimg(tx,size,x=540,colors=(IV,BL),lh=1.35):
    L=tx.split("\n"); im=Image.new("RGBA",(W,int(size*lh*len(L))+80)); d=ImageDraw.Draw(im); y=40
    for l in L:
        w=rwidth(d,l,size); X=x-w/2; assert X>=36 and X+w<=W-36,("text too wide",tx,w); rich(d,X,y,l,size,colors); y+=size*lh
    return glowed(np.array(im))
def glowed(a):
    al=a[:,:,3].astype(np.float32); sh=cv2.GaussianBlur(al,(0,0),9)*.95+cv2.GaussianBlur(al,(0,0),2.5)*.5
    return a[:,:,:3].astype(np.float32),al/255,np.clip(sh/255,0,.75)
def put(f,img,yc,o,dy=0,shade=.28,xc=None):
    rgb,a,sh=img; h,w=a.shape; y=int(yc-h/2+dy); x=0 if xc is None else int(xc-w/2)
    if shade: f*=1-(np.exp(-((np.arange(H)-yc)/230.)**2)[:,None,None]*shade*o)
    y0,y1=max(0,y),min(H,y+h); x0,x1=max(0,x),min(W,x+w)
    if y1<=y0 or x1<=x0: return
    z=f[y0:y1,x0:x1]; A=a[y0-y:y1-y,x0-x:x1-x]*o; Sh=sh[y0-y:y1-y,x0-x:x1-x]*o
    z*=1-Sh[...,None]*.8; z*=1-A[...,None]; z+=rgb[y0-y:y1-y,x0-x:x1-x]*A[...,None]
def ease(k): k=min(1,max(0,k)); return 1-(1-k)**3
class Cap:          # small serif caption, italic blush accent words (Artevita style)
    def __init__(s,a,e,tx,y=1150,size=74,x=540,shade=.28): s.a,s.e,s.y,s.shade=a,e,y,shade; s.img=textimg(tx,size,x)
    def draw(s,f,t):
        k=1 if s.a<=0 else ease((t-s.a)/.22+.1); o=min(k,(s.e-t)/.10+.15,1); put(f,s.img,s.y,o,int((1-k)*18),s.shade)
class Bar:          # cream strip with dark text, sits on the seam between split panels
    def __init__(s,a,e,tx,y=960,size=56):
        im=Image.new("RGBA",(W,int(size*1.9))); d=ImageDraw.Draw(im); d.rectangle((0,0,W,im.height),fill=IV+(250,))
        X=540-rwidth(d,tx,size)/2; rich(d,X,im.height/2-size*.62,tx,size,colors=(INK,WINE))
        a_=np.array(im).astype(np.float32); s.rgb=a_[...,:3]; s.al=a_[...,3]/255; s.a,s.e,s.y=a,e,y
    def draw(s,f,t):
        q=ease((t-s.a)/.22) if s.a>0 else 1; o=min(1,(s.e-t)/.10+.1); h=s.al.shape[0]; hh=max(2,int(h*q))//2*2; y0=int(s.y-hh/2)
        c0=(h-hh)//2; z=f[y0:y0+hh]; A=s.al[c0:c0+hh,:,None]*o; z*=1-A; z+=s.rgb[c0:c0+hh]*A
class Pop:          # one big word that pops in (scale)
    def __init__(s,a,e,tx,y,size=118,x=540): s.a,s.e,s.y,s.x=a,e,y,x; s.img=textimg(tx,size,x)
    def draw(s,f,t):
        k=ease((t-s.a)/.16) if s.a>0 else 1; o=min(1,k*1.5,(s.e-t)/.08+.1); sc=.86+.14*k
        rgb,a,sh=s.img; h,w=a.shape; M_=np.float32([[sc,0,s.x*(1-sc)],[0,sc,h/2*(1-sc)]])
        im=(cv2.warpAffine(rgb,M_,(w,h)),cv2.warpAffine(a,M_,(w,h)),cv2.warpAffine(sh,M_,(w,h))); put(f,im,s.y,o,0,.32)
class Typed:        # hook that types itself in (Loca Bonita style)
    def __init__(s,a,e,tx,y=560,size=78,dur=1.2):
        s.a,s.e,s.y,s.dur,s.tx=a,e,y,dur,tx; s.cache={}; s.size=size; s.n=len(tx.replace("*",""))
    def img(s,n):
        if n not in s.cache:
            out=""; c=0
            for ch in s.tx:
                if ch=="*": out+=ch; continue
                if c>=n: break
                out+=ch; c+=1
            if out.count("*")%2: out+="*"
            full=textimg(s.tx,s.size); part=Image.new("RGBA",(W,full[1].shape[0])); d=ImageDraw.Draw(part)
            L=s.tx.split("\n"); Lp=out.split("\n"); y=40
            for l,lp in zip(L,Lp):
                X=540-rwidth(d,l,s.size)/2; rich(d,X,y,lp,s.size); y+=s.size*1.35
            s.cache[n]=glowed(np.array(part))
        return s.cache[n]
    def draw(s,f,t):
        n=s.n if t-s.a>=s.dur else int((t-s.a)/s.dur*s.n)+1; o=min(1,(s.e-t)/.12+.1); put(f,s.img(n),s.y,o,0,.34)
class Counter:      # 2,00,000+ counting up
    def __init__(s,a,e,target,y,label,size=150,dur=1.1): s.a,s.e,s.t_,s.y,s.size,s.dur=a,e,target,y,size,dur; s.lab=textimg(label,64); s.c={}
    def num(s,v):
        x=str(v); x=x if len(x)<=3 else ",".join([x[:-3][::-1][i:i+2][::-1] for i in range(0,len(x)-3,2)][::-1])+","+x[-3:]; return x+"+"
    def draw(s,f,t):
        k=ease((t-s.a)/s.dur); v=int(round(s.t_*k/1000))*1000 if k<1 else s.t_; tx=s.num(v)
        if tx not in s.c: s.c[tx]=textimg(tx,s.size,colors=(IV,IV))
        o=min(1,(t-s.a)/.15+.2,(s.e-t)/.12+.1); put(f,s.c[tx],s.y,o,0,.45); put(f,s.lab,s.y+s.size*.95,o*min(1,max(0,(t-s.a-.35)/.25)),0,0)
def rounded(w,h,r,fill):
    im=Image.new("RGBA",(w,h)); ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),r,fill=fill); return im
class Card:         # cream card with lines: (text,size,color,italic,bold,gap)
    def __init__(s,a,e,lines,y,w=880,pad=54):
        hh=sum(int(l[1]*1.25)+l[5] for l in lines)+2*pad; im=Image.new("RGBA",(W,hh+60)); card=rounded(w,hh,34,CREAM+(245,)); im.paste(card,((W-w)//2,30),card); d=ImageDraw.Draw(im); y_=30+pad
        for tx,sz,col,it,bd,gap in lines:
            ff=font(sz,it,bd); d.text((W/2,y_+sz*.62),tx,font=ff,fill=col+(255,),anchor="mm"); y_+=int(sz*1.25)+gap
        a_=np.array(im); al=a_[:,:,3].astype(np.float32); sh=cv2.GaussianBlur(al,(0,0),22)
        s.img=(a_[:,:,:3].astype(np.float32),al/255,np.clip(sh/255*.55,0,.5)); s.a,s.e,s.y=a,e,y
    def draw(s,f,t):
        k=ease((t-s.a)/.30); o=min(1,k*1.4,(s.e-t)/.10+.1); put(f,s.img,s.y,o,int((1-k)*60),0)
class Img:          # picture overlay (Devanagari titles, logos) with fade and slow scale
    def __init__(s,a,e,rgba,y,x=540,fade=.35,shade=.30):
        a_=np.array(rgba).astype(np.float32); al=a_[:,:,3]; sh=cv2.GaussianBlur(al,(0,0),12)*.9
        s.img=(a_[:,:,:3],al/255,np.clip(sh/255,0,.7)); s.a,s.e,s.y,s.x,s.fade,s.shade=a,e,y,x,fade,shade
    def draw(s,f,t):
        k=ease((t-s.a)/s.fade) if s.a>0 else 1; o=min(k,(s.e-t)/.15+.05,1); sc=.96+.04*k+.02*(t-s.a)/max(.1,s.e-s.a)
        rgb,a,sh=s.img; h,w=a.shape; M_=np.float32([[sc,0,w/2*(1-sc)],[0,sc,h/2*(1-sc)]])
        put(f,(cv2.warpAffine(rgb,M_,(w,h)),cv2.warpAffine(a,M_,(w,h)),cv2.warpAffine(sh,M_,(w,h))),s.y,o,0,s.shade,s.x)
def sanskruti_logo(width=760,color=IV):
    im=Image.open(LOGO+"Sanskruti by diorin transprent.png").convert("RGBA"); im=im.crop(im.getbbox()); im=im.crop((0,0,im.width,int(im.height*.66)))  # name only, no tagline
    a=np.array(im); a[...,:3]=color; im=Image.fromarray(a); im.thumbnail((width,width),Image.LANCZOS)
    c=Image.new("RGBA",(im.width+80,im.height+80)); c.paste(im,(40,40)); return c
def html_png(name,html,w=1080,h=420):
    out=f"{HERE}/assets/{name}.png"
    if not os.path.exists(out):
        os.makedirs(HERE+"/assets",exist_ok=True); p=f"{HERE}/assets/{name}.html"; open(p,"w",encoding="utf-8").write("<!DOCTYPE html><meta charset=utf-8><style>html,body{margin:0;background:transparent}</style>"+html)
        for e in ["C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe","C:/Program Files/Google/Chrome/Application/chrome.exe"]:
            if os.path.exists(e): subprocess.run([e,"--headless","--disable-gpu","--hide-scrollbars",f"--screenshot={out}",f"--window-size={w},{h}","--default-background-color=00000000","file:///"+p.replace("\\","/")],capture_output=True,timeout=60); break
    im=Image.open(out).convert("RGBA"); return im.crop(im.getbbox())
def thumb(clip,t,crop_y=.5,size=150):
    p=f"{P}/analysis/previews/{os.path.basename(clip)}.mp4"
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",p,"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(960,540,3); y=int(min(max(crop_y*960-270,0),960-540)); im=Image.fromarray(a[y:y+540]).resize((size,size),Image.LANCZOS)
    m=Image.new("L",(size,size)); ImageDraw.Draw(m).ellipse((0,0,size-1,size-1),fill=255); o=Image.new("RGBA",(size,size)); o.paste(im,(0,0),m); return o
class BoxSlots:     # "Build your box": slots fill one by one, then free gift ribbon
    def __init__(s,a,e,fills,thumbs,gift_t,y=960,title="BUILD YOUR BOX",sub="2 se 5 pieces, aapki pasand"):
        s.a,s.e,s.fills,s.gift,s.y=a,e,fills,gift_t,y; s.th=[np.array(x).astype(np.float32) for x in thumbs]
        base=rounded(900,700,40,CREAM+(248,)); d=ImageDraw.Draw(base)
        d.text((450,95),title,font=font(60,bold=True),fill=WINE+(255,),anchor="mm"); d.line((300,150,600,150),fill=GOLD+(255,),width=3)
        d.text((450,560),sub,font=font(46,True),fill=INK+(255,),anchor="mm")
        s.pos=[(450+(k-2)*165,330) for k in range(5)]
        for x,y in s.pos: d.ellipse((x-76,y-76,x+76,y+76),outline=GOLD+(255,),width=4)
        s.base=np.array(base).astype(np.float32); gi=rounded(470,96,48,WINE+(255,)); ImageDraw.Draw(gi).text((235,50),"+ FREE GIFT",font=font(50,bold=True),fill=IV+(255,),anchor="mm"); s.gi=np.array(gi).astype(np.float32)
    def draw(s,f,t):
        k=ease((t-s.a)/.30); o=min(1,k*1.3,(s.e-t)/.12+.1); c=s.base.copy()
        for (x,y),ft,th in zip(s.pos,s.fills,s.th):
            q=ease((t-ft)/.22)
            if q>0:
                sc=.6+.4*q+.08*np.sin(min(1,(t-ft)/.35)*np.pi); n=max(2,int(150*sc))//2*2; im=cv2.resize(th,(n,n)); al=im[...,3:]/255*q; y0,x0=y-n//2,x-n//2; z=c[y0:y0+n,x0:x0+n]
                z[...,:3]=z[...,:3]*(1-al)+im[...,:3]*al; z[...,3:]=np.maximum(z[...,3:],im[...,3:]*q)
        q=ease((t-s.gift)/.25)
        if q>0:
            n=max(2,int(470*(.7+.3*q))); m=int(96*n/470); g=cv2.resize(s.gi,(n,m)); x0=450-n//2; y0=650-m//2; al=g[...,3:]/255*q
            if y0+m<=c.shape[0]: z=c[y0:y0+m,x0:x0+n]; z[...,:3]=z[...,:3]*(1-al)+g[...,:3]*al; z[...,3:]=np.maximum(z[...,3:],g[...,3:]*q)
        f*=1-.45*o; al=c[...,3]/255*o; sh=np.clip(cv2.GaussianBlur(c[...,3],(0,0),25)/255*.5,0,.5)*o
        y0=int(s.y-350+(1-k)*60); z=f[y0:y0+700,90:990]; z*=1-sh[...,None]; z*=1-al[...,None]; z+=c[...,:3]*al[...,None]
# ---------------------------------------------------------------- ends
class SanskrutiEnd:
    path=LOGO+"Sanskurti by diorin outro.mp4"
    def frame(s,el):
        el=min(el,2.10); raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{el:.3f}","-i",s.path,"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
        return np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    def stream(s):
        p=subprocess.Popen(["ffmpeg","-v","error","-i",s.path,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE); last=None
        while True:
            b=p.stdout.read(W*H*3)
            if len(b)<W*H*3: break
            n=getattr(s,"_n",0); s._n=n+1
            if n>=63: break                      # the file fades to black after 2.1 s: hold the white logo frame
            last=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32); yield last
        p.kill()
        while True: yield last
class DiorinEnd:
    def __init__(s,line="Visit now",url="diorin.com"):
        logo=Image.open(LOGO+"Logo_Color.png").convert("RGBA").crop((800,1480,3200,2780)); logo.thumbnail((700,700),Image.LANCZOS)
        im=Image.new("RGBA",(W,H)); im.paste(logo,((W-logo.width)//2,620)); d=ImageDraw.Draw(im)
        d.text((W/2,1090),line,font=font(58,True),fill=WINE+(255,),anchor="mm"); d.text((W/2,1190),url.upper(),font=font(46),fill=INK+(235,),anchor="mm")
        d.line((W/2-150,1250,W/2+150,1250),fill=GOLD+(255,),width=3); s.card=np.array(im).astype(np.float32)
    def frame(s,el):
        f=np.empty((H,W,3),np.float32); f[:]=CREAM; k=ease(el/.45); sc=.97+.03*min(1,el/1.8)
        a=cv2.warpAffine(s.card,np.float32([[sc,0,W/2*(1-sc)],[0,sc,900*(1-sc)]]),(W,H)); al=a[...,3:]/255*k; return f*(1-al)+np.where(a[...,3:]>1,a[...,:3],0)*al
    def stream(s):
        k=0
        while True: yield s.frame(k/FPS); k+=1
# ---------------------------------------------------------------- sound helpers
def hp(x,f,o=4): return sosfilt(butter(o,f,"hp",fs=SR,output="sos"),x)
def real(c,a,b,f=1500):
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",src(c),"-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    x=hp(np.frombuffer(raw,np.float32).astype(float),f); n=len(x); e=np.minimum(1,np.minimum(np.arange(n)/(.012*SR),(n-np.arange(n))/(.06*SR))); x=x*e; return x/(abs(x).max()+1e-9)
def lib(p,d=None):
    x,_=librosa.load(SFX+p,sr=SR); x=x/(abs(x).max()+1e-9)
    if d: x=x[:int(d*SR)]; x=x*np.linspace(1,0,len(x))**.5
    return x
def tinkle(n,dur,f0=5200,seed=1):
    q=np.random.default_rng(seed); o=np.zeros(int((dur+.3)*SR))
    for a in np.sort(q.uniform(0,dur,n)):
        f=f0*q.uniform(.8,1.7); L=int(.10*SR); tt=np.arange(L)/SR; x=(np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.51*tt)+.3*np.sin(2*np.pi*f*2.3*tt))*np.exp(-tt*q.uniform(45,90)); i=int(a*SR); o[i:i+L]+=x[:len(o)-i]*q.uniform(.3,1)
    return o/abs(o).max()
def chime(f0=1320,dur=1.4):     # soft bell for the end / offer
    tt=np.arange(int(dur*SR))/SR; x=sum(a*np.sin(2*np.pi*f0*m*tt)*np.exp(-tt*d) for a,m,d in ((1,1,3.2),(.5,2.01,5),(.25,2.98,7),(.15,4.1,9))); return x/abs(x).max()
# ---------------------------------------------------------------- the video
class Video:
    def __init__(v,sid,name,music,pauses,music_at=None,vg=.16,look=LOOK):
        v.sid,v.name,v.look,v.vg=sid,name,look,vg
        m,_=librosa.load(MUS+music,sr=SR,duration=150); tempo,bt=librosa.beat.beat_track(y=m,sr=SR,units="time"); v.m,v.bt=m,bt; v.beat=float(np.median(np.diff(bt)))
        v.vo=Voice(sid,pauses,v.beat); v.music_at=music_at; v.shots=[]; v.ov=[]; v.fx=[]; v.end=None; v.end_t=None
    def finish(v,end_obj,end_t,hold=1.2):
        v.end,v.end_t=end_obj,end_t; v.D=round(max(v.vo.end,end_t+(2.63 if isinstance(end_obj,SanskrutiEnd) else 0))+hold,2)
        for a,c in zip(v.shots,v.shots[1:]+[dict(t=end_t)]): a["e"]=c["t"]
    def report(v):
        print(v.sid,"length",v.D,"voice ends",round(v.vo.end,2),"gaps",{k:round(x,2) for k,x in v.vo.gaps.items()}); bad=0; used={}
        for k,s in enumerate(v.shots):
            d=s["e"]-s["t"]; c=s.get("c"); flag=""
            if d>(4.8 if "split" in s else 3.0): flag+=" LONG"; bad+=1
            if d<.35: flag+=" SHORT"; bad+=1
            if c and c in used: flag+=f" REPEAT of #{used[c]}"; bad+=1
            if c: used.setdefault(c,k+1)
            for p in s.get("split",[]):
                if p[0] in used: flag+=f" REPEAT {p[0]}"; bad+=1
                used.setdefault(p[0],k+1)
            print(f"{k+1:2d} {s['t']:6.2f} {d:5.2f} {c}{flag}")
        print("PROBLEMS:",bad); return bad
    # -------- pictures
    def vign(v):
        if not hasattr(v,"_vg"): yy,xx=np.mgrid[0:H,0:W]; v._vg=(1-v.vg*np.clip(((yy/H-.5)**2+(xx/W-.5)**2)*2-.25,0,1))[...,None].astype(np.float32)
        return v._vg
    def compose(v,t,base,panels=None,s=None):
        u=(t-s["t"])/(s["e"]-s["t"])
        if base is None: f=(v._prev.copy() if getattr(v,"_prev",None) is not None else np.zeros((H,W,3),np.float32))
        else: f=zoomed(base,s["z"][0]+(s["z"][1]-s["z"][0])*u,OW,OH,W,H).astype(np.float32)*v.vign()
        if panels is not None:
            n=len(panels); bh=H//n; ph=band_h(n)
            for m,((c,i,cr,arr,*_),x) in enumerate(zip(s["split"],panels)):
                q=ease((t-arr)/.30)
                if q<=0: continue
                pic=zoomed(x,1+.05*u,1296,ph,W,bh).astype(np.float32); off=int(round((1-q)*W))*(1 if m%2 else -1); y=m*bh
                if off==0: f[y:y+bh]=pic
                elif off>0: f[y:y+bh,off:]=pic[:,:W-off]
                else: f[y:y+bh,:W+off]=pic[:,-off:]
            for k in range(1,n): f[k*bh-4:k*bh+4]=np.array(IV,np.float32)
        for o in v.ov:
            if o.a<=t<o.e: o.draw(f,t)
        return f
    def endframe(v,el,ef,prev):
        q=min(1,el/.25); return ef if prev is None or q>=1 else prev*(1-q)+ef*q
    def frames(v):
        cur=-1; rd=pr=None; prev=None; es=None; n=int(round(v.D*FPS))
        for k in range(n):
            t=k/FPS
            if t>=v.end_t-1e-6:
                if es is None: es=v.end.stream()
                f=v.endframe(t-v.end_t,next(es),prev); yield t,np.clip(f,0,255).astype(np.uint8); continue
            j=max(i for i,s in enumerate(v.shots) if s["t"]<=t+1e-6); s=v.shots[j]; d=s["e"]-s["t"]
            if j!=cur:
                cur=j; rd=reader(s["c"],s["i"],s["sp"],d,s["crop"],eq=s["eq"],look=v.look) if s.get("c") else None
                pr=[reader(c,i,1.,max(.1,s["e"]-arr),cr,1296,band_h(len(s["split"])),look=v.look) for c,i,cr,arr,*_ in s["split"]] if "split" in s else None
            panels=None
            if pr is not None: ph=band_h(len(pr)); panels=[next(x) if t>=s["split"][m][3]-1e-6 else None for m,x in enumerate(pr)]; panels=[p if p is not None else np.zeros((ph,1296,3),np.uint8) for p in panels]
            f=v.compose(t,next(rd) if rd is not None else None,panels,s); prev=f; v._prev=f; yield t,np.clip(f,0,255).astype(np.uint8)
    def frame_at(v,t):
        if t>=v.end_t: return v.endframe(9,v.end.frame(t-v.end_t),None)
        j=max(i for i,s in enumerate(v.shots) if s["t"]<=t+1e-6); s=v.shots[j]; el=t-s["t"]
        base=one(s["c"],s["i"],s["sp"],el,s["crop"],eq=s["eq"],look=v.look) if s.get("c") else None; panels=None
        if "split" in s: panels=[one(c,i,1.,max(0,t-arr),cr,1296,band_h(len(s["split"])),look=v.look) for c,i,cr,arr,*_ in s["split"]]
        return v.compose(t,base,panels,s)
    # -------- sound
    def sound(v):
        n=int(v.D*SR); vo=np.zeros(n); fx=np.zeros(n)
        for a,x in v.vo.out:
            x=x.astype(float).copy(); e=int(.006*SR); x[:e]*=np.linspace(0,1,e); x[-e:]*=np.linspace(1,0,e); i=int(a*SR); vo[i:i+len(x)]+=x[:n-i]
        vo=hp(vo,75); vo*=10**(-19/20)/np.sqrt((vo[abs(vo)>.01]**2).mean())
        for x,t,db in v.fx:
            i=int(t*SR)
            if 0<=i<n: x=x[:n-i]; fx[i:i+len(x)]+=x*10**(db/20)
        bt=v.bt; first=min(v.vo.gaps.values()) if v.vo.gaps else (v.music_at or 1.0)
        want=12+first; st=bt[np.argmin(abs(bt-want))]-first; m=v.m[int(st*SR):int(st*SR)+n].astype(float)
        if len(m)<n: m=np.pad(m,(0,n-len(m)))
        m*=1/np.sqrt((m[:int(min(30,v.D)*SR)]**2).mean()); env=np.sqrt(fftconvolve(vo**2,np.ones(4800)/4800,"same").clip(0)); act=(env>.012).astype(float); L=int(.35*SR)
        act=np.minimum(1,fftconvolve(act,np.hanning(L)/np.hanning(L).sum(),"same")*1.6)
        g=-43*act-30.5*(1-act); g=np.where(np.arange(n)/SR>v.vo.end+.2,-29,g); g=fftconvolve(np.pad(g,9600,"edge"),np.ones(9600)/9600,"same")[9600:-9600]; m*=10**(g/20)
        m*=np.minimum(1,np.arange(n)/(.3*SR))*np.minimum(1,(n-np.arange(n))/(1.4*SR))
        mix=vo+fx+m; sf.write(f"{HERE}/_{v.sid}.wav",np.clip(mix,-.98,.98),SR); sp=act>.9
        print(f"voice {20*np.log10(np.sqrt((vo[sp]**2).mean())):.1f} dB, music under voice {20*np.log10(np.sqrt((m[sp]**2).mean())):.1f} dB, music start {st:.2f}s")
    # -------- run
    def run(v):
        bad=v.report(); os.makedirs(HERE+"/stills",exist_ok=True)
        if MODE=="report": return
        assert MODE in ("stills","still","render","audio"),MODE
        if MODE=="stills":
            want=sorted(set([round(s["t"]+(s["e"]-s["t"])*q,2) for s in v.shots for q in (.2,.85)]+[round(o.a+min(.6,(o.e-o.a)*.6),2) for o in v.ov]+[round(v.end_t+1.5,2)]))
            with ThreadPoolExecutor(2) as ex: fr=list(ex.map(lambda t:np.clip(v.frame_at(t),0,255).astype(np.uint8),want))
            W2=216; tiles=[]
            for t,f in zip(want,fr):
                im=Image.fromarray(f).resize((W2,384),Image.LANCZOS); d=ImageDraw.Draw(im); d.rectangle((0,0,60,18),fill=(0,0,0)); d.text((3,3),f"{t:.2f}",fill=(255,255,0)); tiles.append(im)
            C=10; R_=-(-len(tiles)//C); o=Image.new("RGB",(C*W2,R_*384)); [o.paste(x,((i%C)*W2,(i//C)*384)) for i,x in enumerate(tiles)]; o.save(f"{HERE}/stills/{v.sid}.jpg",quality=86); print("stills saved",len(tiles)); return
        if MODE=="still":     # python sX.py still 12.3 14.0 ...
            for t in map(float,sys.argv[2:]): Image.fromarray(np.clip(v.frame_at(t),0,255).astype(np.uint8)).save(f"{HERE}/stills/{v.sid}_{t:.2f}.jpg",quality=90)
            return
        v.sound(); pic=f"{HERE}/_pic {v.sid}.mp4"
        if MODE=="render":
            p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","format=yuv420p","-c:v","libx264","-preset","medium","-crf","17","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",pic],stdin=subprocess.PIPE)
            for t,f in v.frames(): p.stdin.write(f.tobytes())
            p.stdin.close(); p.wait()
        wav=f"{HERE}/_{v.sid}.wav"; j=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",wav,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex("{"):j.rindex("}")+1])
        ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
        os.makedirs(P+"/FINAL",exist_ok=True)
        subprocess.run(["ffmpeg","-v","error","-y","-i",pic,"-i",wav,"-c:v","copy","-af",ln+",volume=1.2dB,alimiter=limit=0.82:attack=3:release=60:level=disabled","-ar","48000","-c:a","aac","-b:a","256k","-movflags","+faststart",f"{P}/FINAL/{v.name}.mp4"],check=True); print("done",v.name)
