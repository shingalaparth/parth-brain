# sharpness of the pendant area in every shot of the finished videos. r = fine edge strength against the same edges after a small blur (sharp about 2 and more, soft about 1.3)
import subprocess,numpy as np,cv2,json,os,sys
from mk3 import CUTS2,plan,P,sku
OUT='../../3 Final/'
k,t=int(sys.argv[1]),int(sys.argv[2]);R={}
def sh(g):
    g=g.astype(np.float32);a=cv2.GaussianBlur(g,(0,0),.7);b=cv2.GaussianBlur(g,(0,0),2.2);m=lambda x:cv2.magnitude(cv2.Sobel(x,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(x,cv2.CV_32F,0,1,ksize=3))
    return float(np.percentile(m(a),98)/ (np.percentile(m(b),98)+1e-3))
for n in list(CUTS2)[k::t]:
    f=f"{OUT}{sku[str(n)]} {P[n]['name']}.mp4"
    if not os.path.exists(f):continue
    x,_,_=plan(n);st=[0]
    for q in x:st.append(st[-1]+q[2])
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-an','-vf','crop=640:640:220:660,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);i=0;S=[]
    while True:
        b=p.stdout.read(409600)
        if len(b)<409600:break
        if i%3==0:S.append((i/30,sh(np.frombuffer(b,np.uint8).reshape(640,640))))
        i+=1
    for j,q in enumerate(x):
        v=[s for tt,s in S if st[j]+(.32 if j else 0)<=tt<=st[j+1]-.02];R[f'{n}.{j+1}']=dict(name=P[n]['name'],clip=str(q[0]),t0=round(st[j]+(.3 if j else 0),2),t1=round(st[j+1],2),med=round(float(np.median(v)),2),mn=round(min(v),2),what=q[4],tm=round(min((s,tt) for tt,s in S if st[j]+(.32 if j else 0)<=tt<=st[j+1]-.02)[1],2))
json.dump(R,open(f'blur{k}.json','w'))
