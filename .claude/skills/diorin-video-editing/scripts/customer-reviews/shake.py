# independent check: how much the pendant area jumps from frame to frame (pixels on the 1080 picture)
import cv2,numpy as np,sys
def m(f,cx,cy):
    c=cv2.VideoCapture(f);p=None;S=[];w=cv2.createHanningWindow((360,360),cv2.CV_32F)
    x0=int(min(max(cx-180,0),720));y0=int(max(cy-180,0))
    while True:
        ok,x=c.read()
        if not ok:break
        g=cv2.cvtColor(x[y0:y0+360,x0:x0+360],cv2.COLOR_BGR2GRAY).astype(np.float32);g=cv2.magnitude(cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1))
        if p is not None:S.append(cv2.phaseCorrelate(p,g,w)[0])
        p=g
    S=np.array(S);return round(float(np.hypot(*S.T).mean()),2),round(float(np.hypot(*np.diff(S,axis=0).T).mean()),2)
for n in 'bcdf':print('n2_'+n,'before: move,shake',m(f'clips_m/n2_{n}.mp4',540,280),' now:',m(f'clips_s/n2_{n}.mp4',540,280))
