# 13 story photos with mangalsutra behind (24 Dec 2026). name, chat, last row, 6th shoot clip, zoom, target, share of the clip, card y, card width
import sys;sys.path.insert(0,'code')
from prepm import *
from engine import card
D='../Story photos/'
# the 18 OLD stories: same chats, same card place and size; only the picture behind is a mangalsutra. name, chat, clip, start, end, zoom, target, share, card y, width, last row
S=[('Dinkee bracelet',14,2096,.3,3.1,1.8,(.5,.20),.95,700,800,895),('Ishita earrings',33,2062,.3,3.1,1.9,(.5,.20),.95,730,790,925),('Ria bracelet',6,2003,3.1,4.35,2.1,(.5,.17),.5,620,790,1000),
('Pooja necklace',20,2086,1.6,3.55,2.1,(.5,.21),.5,720,800,895),('Jai Gujarati review',4,2072,.9,1.9,1.7,(.5,.76),.3,240,720,1170),('Banshi order',17,2051,.9,4.2,2.1,(.5,.22),.85,720,800,895),
('Gowthami bracelet',25,2010,.4,4.6,2.2,(.5,.22),.8,720,800,895),('Vedantika necklace',7,2102,1.2,3.6,2.1,(.5,.22),.15,740,800,850),('Karishma earrings',18,2055,.2,2.75,2.1,(.5,.22),.95,720,800,895),
('Priyanshi hand chain',24,2072,.9,1.9,1.9,(.45,.76),.05,240,760,1010),('Aakriti earrings',28,2057,1.0,3.35,2.1,(.5,.20),.5,660,700,1085),('Sancheeta necklace',16,2054,.2,2.6,2.2,(.5,.145),.9,470,620,1395),
('Dr Zill bracelet',9,2061,.3,2.85,2.0,(.5,.17),.95,620,700,1120),('Haripriya necklace',15,2009,2.6,4.25,2.1,(.5,.17),.5,570,680,1200),('Avanti ring',30,2058,.1,1.55,2.0,(.5,.21),.5,700,680,1075),
('Madhubanti ring and necklace',10,2049,.3,3.6,2.2,(.5,.22),.6,730,800,900),('Bhavana order',11,2095,2.0,3.7,2.1,(.5,.22),.04,730,780,920),('Minal necklace',21,2043,.3,3.2,1.9,(.5,.22),.4,740,680,1060)]
def one(k):
    n,i,cl,a,b,z,tg,st,y,w,y1=S[k];f=go('s',cl,a,b,1.0,z,tg,still=st).copy();card(f,i,(1080-w)/2,y,w,66,y1)
    cv2.imencode('.jpg',f,[1,95])[1].tofile(f'{OUT}{k+1:02d} {n}.jpg');print(k+1,n,flush=True)
OUT=sys.argv[1]
if __name__=='__main__':
    for k in map(int,sys.argv[2:]):one(k)
