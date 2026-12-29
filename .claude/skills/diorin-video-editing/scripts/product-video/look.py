import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from mk3 import P,sku
R={**json.load(open('blur0.json')),**json.load(open('blur1.json'))}
def tile(K,out,cols=7,S=278,c=500):
    F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',14);im=Image.new('RGB',(cols*S,((len(K)+cols-1)//cols)*(S+19)),'white');d=ImageDraw.Draw(im)
    def g(k):
        r=R[k];n=int(k.split('.')[0]);t=(r['t0']+r['t1'])/2;f=f"../../3 Final/{sku[str(n)]} {P[n]['name']}.mp4"
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf',f'crop={c}:{c}:{540-c//2}:{1050-c//2}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;return Image.frombytes('RGB',(c,c),b)
    with ThreadPoolExecutor(3) as x:I=list(x.map(g,K))
    for i,(k,a) in enumerate(zip(K,I)):
        X,Y=i%cols*S,i//cols*(S+19);im.paste(a.resize((S-3,S-3),Image.LANCZOS),(X,Y+19));d.text((X+2,Y+2),f"{k} {R[k]['name'][:11]} {R[k]['clip']} {R[k]['med']}",font=F,fill='red')
    im.save(out,quality=91)
if __name__=='__main__':
    L=sorted(R,key=lambda k:R[k]['med']);tile(L[:42],'s/bl0.jpg')
