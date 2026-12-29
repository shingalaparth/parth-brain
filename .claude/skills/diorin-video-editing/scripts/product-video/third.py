import glob,re,json
from PIL import Image,ImageDraw,ImageFont
from cuts import CUTS
P={p['n']:p for p in json.load(open('prods.json',encoding='utf-8')) if p['n']}
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',21);W,H=200,356
def frames(c):return sorted(glob.glob(f'kd/{c}_*.jpg'),key=lambda x:int(re.findall(r'_(\d+)\.jpg',x)[0]))
def pick(c,s,e):
    f=frames(c);t=[(i*.99,x) for i,x in enumerate(f)];w=[x for q,x in t if s-.12<=q<=e+.12] or [min(t,key=lambda a:abs(a[0]-(s+e)/2))[1]]
    return w[0],w[-1]
if __name__=='__main__':
    K=list(CUTS)
    for g in range(0,len(K),5):
        im=Image.new('RGB',(10*W,5*(H+28)),'white');d=ImageDraw.Draw(im)
        for r,n in enumerate(K[g:g+5]):
            y=r*(H+28);d.text((4,y+3),f"{n} {P[n]['name']}",font=F,fill='red')
            for j,k in enumerate((1,4)):
                a=Image.open(f"p/A_{P[n]['name']}_{k}.jpg").convert('RGB');im.paste(a.crop((219,0,781,1000)).resize((W,H),Image.LANCZOS),(j*W,y+28))
            for i,(c,s,e,sp,l) in enumerate(CUTS[n]):
                d.text(((2+2*i)*W+4,y+3),f"{c} {s}-{e}",font=F,fill='blue')
                for j,x in enumerate(pick(c,s,e)):
                    X=(2+2*i+j)*W;im.paste(Image.open(x).resize((W,H),Image.LANCZOS),(X,y+28));d.rectangle((X+1,y+28+78,X+W-2,y+28+278),outline=(0,220,0),width=2)
        im.save(f's/third_{g//5}.jpg',quality=88)
