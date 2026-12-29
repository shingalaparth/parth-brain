# close-up crops from the original 4K frame; z = zoom (2.0 = one 4K pixel per screen pixel, no enlarging)
import subprocess,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageStat
from cuts2 import CUTS2
C={(14,4006):(.60,.61,2),(17,4027):(.55,.64,2),(18,3967):(.46,.44,2),(19,3991):(.54,.57,2),(20,'R1-3655'):(.53,.57,1.9),(23,'6th-2069'):(.38,.34,2),(23,'6th-2070'):(.453,.43,2),(24,4002):(.51,.53,2),(28,3849):(.52,.58,2),(29,3928):(.56,.57,2),(33,3920):(.49,.565,2),(34,3944):(.46,.61,2),(34,3946):(.51,.49,2),(35,3973):(.58,.52,2),(37,'T5-3205'):(.32,.50,2),(39,3994):(.60,.59,1.6),(40,3954):(.54,.64,2),(40,3952):(.49,.565,2),(41,3861):(.55,.50,1.6),(43,'R1-3649'):(.46,.56,2),(44,3911):(.66,.485,2),(45,3988):(.43,.71,2),(46,3932):(.56,.50,2),(51,3871):(.58,.51,1.6),(52,3925):(.63,.55,2),(54,'T6-3074'):(.53,.565,2),(55,3947):(.64,.52,2),(57,3940):(.55,.52,2),(58,3910):(.57,.57,2),(59,4022):(.50,.62,1.6),(60,3984):(.53,.72,1.45),(62,3963):(.57,.635,2),(63,3903):(.54,.635,2),(64,3959):(.50,.49,2),(64,3957):(.54,.565,2),(65,3870):(.52,.56,1.6),(68,3851):(.62,.565,2),(69,3883):(.58,.61,1.8),(72,4012):(.55,.61,2),(74,3997):(.60,.51,2)}
D={c['id']:c['path'] for c in json.load(open('../clips.json',encoding='utf-8'))}
def path(c):return f'E:/tmp/New folder/IMG_{c}.MOV' if isinstance(c,int) else D[c]
def box(x,y,z):
    w=int(2160/z)//2*2;h=w*16//9//2*2;return w,h,max(0,min(2160-w,int(x*2160-w/2)))//2*2,max(0,min(3840-h,int(y*3840-h/2)))//2*2
def g(k):
    n,c=k;x,y,z=C[k];s=[t for t in CUTS2[n] if t[0]==c and t[5]=='C'][0];w,h,X,Y=box(x,y,z)
    subprocess.run(['ffmpeg','-v','error','-y','-skip_frame','nokey','-ss',str((s[1]+s[2])/2),'-i',path(c),'-frames:v','1','-vf',f'crop={w}:{h}:{X}:{Y},zscale=tin=bt709:pin=bt2020:min=bt2020nc:t=bt709:p=bt709:m=bt709:r=pc,format=yuv444p,scale=1080:1920:flags=lanczos',f'cu/{n}_{c}.png'],stdin=subprocess.DEVNULL,timeout=60)
if __name__=='__main__':
    assert {(n,x[0]) for n,L in CUTS2.items() for x in L if x[5]=='C'}==set(C)
    with ThreadPoolExecutor(3) as x:list(x.map(g,C))
    P={p['n']:p['name'] for p in json.load(open('prods.json',encoding='utf-8')) if p['n']};F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18)
    K=list(C)
    for s in range(0,len(K),20):
        im=Image.new('RGB',(5*390,4*410),'white');d=ImageDraw.Draw(im)
        for i,k in enumerate(K[s:s+20]):
            a=Image.open(f'cu/{k[0]}_{k[1]}.png').convert('RGB').crop((0,420,1080,1500));e=a.crop((270,270,810,810)).convert('L').filter(ImageFilter.FIND_EDGES);q=ImageStat.Stat(e).stddev[0]
            im.paste(a.resize((386,386),Image.LANCZOS),(i%5*390,i//5*410+22));d.text((i%5*390+3,i//5*410+2),f'{k[0]} {P[k[0]]} {k[1]}  z{C[k][2]} sharp {q:.0f}',font=F,fill='red')
        im.save(f's/cu_{s//20}.jpg',quality=90)
