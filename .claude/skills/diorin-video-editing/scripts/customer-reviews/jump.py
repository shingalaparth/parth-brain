import cv2,numpy as np,sys,glob
from concurrent.futures import ThreadPoolExecutor
def one(f):
    c=cv2.VideoCapture(f);p=None;D=[]
    while True:
        ok,x=c.read()
        if not ok:break
        g=cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(135,240),interpolation=cv2.INTER_AREA).astype(np.float32);D.append(0 if p is None else float(np.abs(g-p).mean()));p=g
    D=np.array(D);m=np.array([np.median(D[max(1,i-5):i+6]) for i in range(len(D))]);return f,[(round(i/25,2),round(float(D[i]),1),round(float(m[i]),1)) for i in range(1,len(D)) if D[i]>2.2*m[i]+1.2],[round(i/25,2) for i in range(1,len(D)) if D[i]<.15*m[i] and m[i]>.8]
for f,j,d in ThreadPoolExecutor(3).map(one,sys.argv[1:]):print(f.split('/')[-1],'jumps',j,'| still frames',d[:20])
