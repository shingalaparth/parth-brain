# 7 necklace / order stories in the OLD layout: full real screenshot with the half blurred name, mangalsutra picture behind, nothing else
import sys,cv2,numpy as np;sys.path.insert(0,'code')
from engine import card
OUT=sys.argv[1]
# name, chat, picture, zoom, pendant place in the picture, where it goes, card y, width, last row (old values)
S=[('04 Pooja necklace',20,'m2086',1.75,(.59,.47),(.5,.215),720,800,895),('05 Jai Gujarati review',4,'m2096',1.7,(.42,.48),(.5,.155),560,700,1140),('06 Banshi order',17,'m2051',1.9,(.52,.42),(.5,.22),720,800,895),
('08 Vedantika necklace',7,'m2102',1.75,(.52,.485),(.5,.22),740,800,850),('14 Haripriya necklace',15,'m2055',1.8,(.53,.50),(.5,.165),570,680,1200),('17 Bhavana order',11,'m2062',1.75,(.42,.455),(.5,.21),730,780,945),('18 Minal necklace',21,'m2003',1.8,(.55,.43),(.5,.215),740,680,1078)]
for n,i,b,z,f,t,y,w,y1 in S:
    a=cv2.imread(f'storydesign/bg/{b}.png');h,W=a.shape[:2];k=1080*z/W;x0=min(max(f[0]*1080*z-t[0]*1080,0),1080*z-1080);y0=min(max(f[1]*h*k-t[1]*1920,0),h*k-1920)
    o=cv2.warpAffine(a,np.float32([[k,0,-x0],[0,k,-y0]]),(1080,1920),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);card(o,i,(1080-w)/2,y,w,66,y1)
    cv2.imencode('.jpg',o,[1,95])[1].tofile(f'{OUT}/{n}.jpg');print(n,'card ends',round(y+(y1-66)*w/716))
