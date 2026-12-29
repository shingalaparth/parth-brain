import json,csv,os,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
R=r'C:\Users\parth\.claude\projects\E--Business-Brains-Parth-Brain\72faaa7c-80de-4faa-9ad0-8d8f544a279b\tool-results\toolu_01BhrmZnxVs9EZUjYP9bz5k7.txt'
t=open(R,encoding='utf-8').read();d=json.loads(t[t.index('{'):t.rindex('}')+1]);N=d['data']['products']['nodes']
by={n['variants']['nodes'][0]['sku']:n for n in N}
V=[n for n in N if any(m['mediaContentType']=='VIDEO' for m in n['media']['nodes'])]
print('active',len(N),'with video',len(V))
from collections import Counter
print('video place',Counter([i+1 for n in V for i,m in enumerate(n['media']['nodes']) if m['mediaContentType']=='VIDEO']))
print('alts',Counter(('name ok' if m['alt']==n['title']+' video' else repr(m['alt'])) for n in V for m in n['media']['nodes'] if m['mediaContentType']=='VIDEO').most_common(5))
S=[m['originalSource'] for n in V for m in n['media']['nodes'] if m['mediaContentType']=='VIDEO'];print('MB',sorted(round(s['fileSize']/1e6,1) for s in S),Counter((s['width'],s['height']) for s in S))
print('layouts',Counter(' '.join('V' if m['mediaContentType']=='VIDEO' else 'B' if 'loved and trusted' in m['alt'] else 'p' for m in n['media']['nodes']) for n in N))
M={r['SKU']:r for r in csv.DictReader(open('1 Plan/product-map.csv',encoding='utf-8-sig'))}
D='3 Final/Finals done/';F=sorted(f for f in os.listdir(D) if f.endswith('.mp4'));bad=0;J=[]
for f in F:
    s,nm=re.match(r'(Mangalsutra_\d+) (.+)\.mp4',f).groups();n=by.get(s);r=M[s];h=r['Live link'].split('/')[-1]
    ok=n and n['title']==nm+' Mangalsutra' and n['handle']==h and n['id'].endswith('/'+r['Shopify product id']) and r['Product']==nm;v=n and any(m['mediaContentType']=='VIDEO' for m in n['media']['nodes'])
    if not ok or v:bad+=1;print('PROBLEM',f,n and n['title'],n and n['handle'],'has video' if v else '')
    J.append((s,nm,f))
print('files',len(F),'problems',bad)
no=[n['title'] for n in N if n not in V and n['variants']['nodes'][0]['sku'] not in {j[0] for j in J}];print('no video, not in folder',len(no),no)
f0=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',19)
def cell(j):
    s,nm,f=j;im=Image.new('RGB',(600,322),'white');dr=ImageDraw.Draw(im);dr.text((4,1),f'{s[-3:]} {nm}',font=f0,fill='red')
    a=Image.open(f'_work/clip-check/p/A_{nm}_1.jpg').convert('RGB');w=a.width;a=a.crop((int(w*.2),int(w*.4),int(w*.8),w)) ;im.paste(a.resize((296,296)),(0,24))
    b=subprocess.run(['ffmpeg','-v','error','-ss','2.9','-i',D+f,'-frames:v','1','-vf','crop=640:640:220:640,scale=296:296','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;im.paste(Image.frombytes('RGB',(296,296),b),(300,24));return im
with ThreadPoolExecutor(3) as x:I=list(x.map(cell,J))
for k in range(2):
    L=I[k*17:(k+1)*17];W=Image.new('RGB',(4*610,((len(L)+3)//4)*326),'white')
    for i,a in enumerate(L):W.paste(a,(i%4*610,i//4*326))
    W.save(f'_work/clip-check/s/live{k}.jpg',quality=90)
