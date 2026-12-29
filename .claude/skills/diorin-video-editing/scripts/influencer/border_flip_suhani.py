"""Suhani: black bars -> her own pink border, reversed DIORIN turned right (7.07-10.5, last grid), song from the folder. Second copy keeps her own sound."""
import subprocess,numpy as np
from PIL import Image,ImageFilter
SRC="../raw/Suhani.mov";W,H=108,192
raw=subprocess.run(["ffmpeg","-v","error","-i",SRC,"-vf",f"fps=30,scale={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(int);t=np.arange(len(F))/30
black=(F[:,25:40].max((1,2))<20)&(F[:,150:170].max((1,2))<20)
runs=[];s=None
for i,b in enumerate(list(black)+[False]):
    if b and s is None:s=i
    if not b and s is not None:runs.append((s,i));s=None
print("black-bar frames",[(round(a/30,3),round(b/30,3)) for a,b in runs]);runs=[r for r in runs if r[1]-r[0]>10]
grab=lambda sec:np.array(Image.open(__import__("io").BytesIO(subprocess.run(["ffmpeg","-v","error","-ss",str(sec),"-i",SRC,"-frames:v","1","-f","image2pipe","-c:v","png","-"],capture_output=True,check=True).stdout)).convert("RGB")).astype(float)
ref=grab(13.4)
row=lambda y:ref[y,40:1040].mean(0)
top=next(y for y in range(100,260) if row(y).mean()<200)-3;bot=next(y for y in range(1900,1600,-1) if row(y).mean()<200)+4
print("pink strips end/start",top,bot)
T=ref[:top].copy();T[:,:40]=T[:,40:80][:,::-1];B=ref[bot:].copy()
def soft(row_):return np.array(Image.fromarray(np.tile(row_[None],(8,1,1)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)
k=np.ones(161)/161;sm=lambda a:np.stack([np.convolve(np.pad(a.mean(0)[:,c],80,"edge"),k,"valid") for c in range(3)],1)
a,b=sm(T[-60:]),sm(B[:60]);y=np.linspace(0,1,1920)[:,None,None];bg=a[None]*(1-y)+b[None]*y
fe=lambda n,f:np.minimum(1,np.arange(n,0,-1)/f)[:,None,None]
m=fe(len(T),50);bg[:len(T)]=T*m+bg[:len(T)]*(1-m);m=fe(len(B),50)[::-1];bg[-len(B):]=B*m+bg[-len(B):]*(1-m)
bg+=np.random.default_rng(1).normal(0,1.2,bg.shape);Image.fromarray(bg.clip(0,255).astype(np.uint8)).save("pink.png")
f=["[0:v]fps=30,format=yuv420p,setsar=1,split=6[m][f1][f2]"+"".join(f"[p{i}]" for i in range(len(runs)))+"[x]" if len(runs)==2 else 1/0]
f+=["[x]nullsink","[f1]crop=1080:%d:0:%d,hflip[h1]"%((bot-top)//2*2,top//2*2),"[f2]hflip[h2]",
 "[m][h1]overlay=0:%d:enable='between(t,7.05,10.48)'[a1]"%(top//2*2),"[a1][h2]overlay=enable='between(t,18.45,19.615)'[a2]","[1:v]format=yuv420p,split=2[b0][b1]"]
last="a2"
for i,(s,e) in enumerate(runs):
    g=grab((s+e)/60);lum=g.mean((1,2));ys=np.where(lum>25)[0];y0=int(ys[0])+3;y1=int(ys[-1])-2;y0+=y0%2;h=(y1-y0)//2*2
    print("picture",i,y0,y0+h);en=f"enable='between(t,{s/30-0.01:.3f},{(e-1)/30+0.01:.3f})'"
    f+=[f"[p{i}]crop=1080:{h}:0:{y0}[q{i}]",f"[{last}][b{i}]overlay={en}[r{i}]",f"[r{i}][q{i}]overlay=0:{y0}:{en}[s{i}]"];last=f"s{i}"
subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-loop","1","-framerate","30","-t","20.97","-i","pink.png","-filter_complex",";".join(f),"-map",f"[{last}]","-t","20.967","-c:v","libx264","-preset","fast","-crf","16","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","suhani_v.mp4"],check=True)
