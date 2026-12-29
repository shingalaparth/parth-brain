"""List picture jumps; two jumps closer than 6 frames = a flash (flicker). python cuts.py <video>"""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);p=None;J=[];i=0
while True:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(54,96),interpolation=cv2.INTER_AREA)[14:60].astype(float)      # above the captions, below the top text
    if p is not None:
        d=np.abs(g-p).mean()
        if d>18:J.append((i,round(i/30,3),round(d)))
    p=g;i+=1
print(sys.argv[1],"jumps:",J);print("FLASHES:",[(a[1],b[1]) for a,b in zip(J,J[1:]) if b[0]-a[0]<6] or "none")
