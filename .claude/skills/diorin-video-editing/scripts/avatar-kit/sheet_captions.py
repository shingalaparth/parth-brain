# Made for "Married Iteration N" (2026-12-22): change the project folder and name pattern for another set. Sheets go to D:/hf-tmp.
import sys,glob,re,os
from PIL import Image,ImageDraw
n=sys.argv[1]; P=glob.glob(f"D:/Exported video from capcut/1 Mehul_labs/Ai edits/Avatar 1,2 diorin creatives/projects/Married Iteration {n} - *")[0]
D=max(glob.glob(P+"/.hyperframes/artifacts/snapshots/*/"),key=os.path.getmtime)
fs=sorted(glob.glob(D+"frame-*.png")); T=lambda f:float(re.search(r"at-([\d.]+)s",f)[1])
c=9;w,h=243,432;r=-(-len(fs)//c);I=Image.new("RGB",(c*(w+4),r*(h+16)),"white");d=ImageDraw.Draw(I)
for i,f in enumerate(fs):
    x,y=i%c*(w+4),i//c*(h+16);I.paste(Image.open(f).convert("RGB").resize((w,h)),(x,y+16));d.text((x+2,y+2),f"{n}: {T(f):.1f}s",fill="black")
    for yy in (420,1250): d.line((x,y+16+yy*h//1920,x+8,y+16+yy*h//1920),fill="lime",width=2)
I.save(f"D:/hf-tmp/cap{n}.jpg",quality=87);print(n,len(fs),I.size)
