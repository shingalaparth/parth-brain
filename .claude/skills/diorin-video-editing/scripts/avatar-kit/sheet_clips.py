# Made for "Married Iteration N" (2026-12-22): change the project folder and name pattern for another set. Sheets go to D:/hf-tmp.
# fast: 3 frames of every prepared shot (start, middle, end), straight from the clip files, 4 at a time
import json,sys,subprocess,io
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
AV=Path("D:/Exported video from capcut/1 Mehul_labs/Ai edits/Avatar 1,2 diorin creatives")
S=Path("D:/hf-tmp")
def grab(a):
    f,t=a
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(t,0):.2f}","-i",str(f),"-frames:v","1","-vf","scale=-2:330","-f","image2pipe","-c:v","mjpeg","-q:v","3","-"],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB") if b else None
import os
WANT=os.environ.get("SHOTS")
for n in sys.argv[1:]:
    P=[p for p in (AV/"projects").glob(f"Married Iteration {n} - *")][0]
    t=json.load(open(P/"analysis/timeline.json",encoding="utf8")); J=[];L=[];H=(P/"index.html").read_text(encoding="utf8")
    if WANT: t["shots"]=[x for x in t["shots"] if str(x["shot"]+1) in WANT.split(",")]
    for s in t["shots"]:
        pn=[dict(file=x) for x in __import__("re").findall(r'<video id="pv%d_\d"[^>]*src="public/clips/([^"]+)"'%s["shot"],H)]
        for k,f in enumerate((.05,s["dur"]/2,s["dur"]-.12)):
            J.append((P/"public/clips"/pn[k]["file"],.4) if k<len(pn) else ((P/"public/clips"/s["file"],f) if s.get("file") and not pn else (P/"none",0)))
        L.append(f"{s['shot']+1} {s['clip'].replace('IMG_','')} {s['at']:.1f} d{s['dur']:.1f}"+(" P" if "panel" in json.dumps(s) else ""))
    with ThreadPoolExecutor(4) as ex: G=list(ex.map(grab,J))
    c=4;w=[186]; r=-(-len(L)//c); I=Image.new("RGB",(c*3*188+c*8,r*348),"white"); d=ImageDraw.Draw(I)
    for i,l in enumerate(L):
        x=i%c*(3*188+8);y=i//c*348; d.text((x+3,y+2),l,fill="black")
        for k in range(3):
            g=G[i*3+k]
            if g: I.paste(g.resize((186,330)) if g.width/g.height<.7 else g.resize((186,int(186*g.height/g.width))),(x+k*188,y+16))
    I.save(S/f"clips{n}.jpg",quality=86); print(n,I.size,[l for l,s in zip(L,t['shots']) if s['dur']>3.05])
