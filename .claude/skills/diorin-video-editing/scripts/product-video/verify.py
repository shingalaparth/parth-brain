import json,subprocess,io,time,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
A=r'C:\Users\parth\.claude\projects\E--Business-Brains-Parth-Brain\72faaa7c-80de-4faa-9ad0-8d8f544a279b\tool-results\mcp-f2a767ed-0605-4795-b25d-b76aa774e01e-graphql_query-syytserkjbzy.txt'
def ld(p):
    t=open(p,encoding='utf-8').read();return {n['id']:n for n in json.JSONDecoder().raw_decode(t[t.index('{'):])[0]['data']['products']['nodes']}
o,n=ld('photo-order-before-24-dec.json'),ld(A);S=json.load(open('sent.json'));exp={'gid://shopify/Product/'+x['pid']:(x['name'],x['size']) for x in S};exp['gid://shopify/Product/9756463792485']=('Savitri',23995541)
bad=0;ids=lambda p:[m['id'] for m in p['media']['nodes']]
for i,p in n.items():
    if i in exp:
        v=p['media']['nodes'][0];ok=p['title']==exp[i][0]+' Mangalsutra' and v['mediaContentType']=='VIDEO' and v['status']=='READY' and v['originalSource']['fileSize']==exp[i][1] and v['alt']==p['title']+' video' and ids(p)[1:]==ids(o[i]) and p['status']==o[i]['status']
    else:ok=ids(p)==ids(o[i])
    if not ok:bad+=1;print('PROBLEM',p['title'],ids(p),ids(o[i]))
print('products',len(n),'with new video',sum(i in exp for i in n),'all with video',sum(p['media']['nodes'][0]['mediaContentType']=='VIDEO' for p in n.values()),'problems',bad)
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',15)
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
def pub(i):
    p=n[i]
    for k in range(3):
        try:d=json.loads(get(f"https://diorin.com/products/{p['handle']}.js?c={int(time.time())}"));break
        except Exception as e:d=None;time.sleep(2)
    if not d:return p['title'],None,None
    m=d['media'];u=min(s for s in [x['url'] for x in n[i]['media']['nodes'][0]['sources'] if x['height']==480])
    a=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-ss','2.9','-i',u,'-frames:v','1','-vf','crop=iw*.6:iw*.6,scale=220:220','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    im=Image.new('RGB',(446,242),'white');q=[x for x in m if x['media_type']=='image'][0]['src'];q=('https:'+q if q.startswith('//') else q);q+=('&' if '?' in q else '?')+'width=500'
    ph=Image.open(io.BytesIO(get(q))).convert('RGB');w=ph.width;ph=ph.crop((int(w*.2),int(w*.4),int(w*.8),w)).resize((220,220));im.paste(ph,(0,20));im.paste(Image.frombytes('RGB',(220,220),a.stdout),(223,20));ImageDraw.Draw(im).text((3,1),d['title'],font=F,fill='red')
    return p['title'],(m[0]['media_type'],m[0]['alt'],len(m),'Audio' in a.stderr.decode(errors='ignore')),im
with ThreadPoolExecutor(4) as e:R=list(e.map(pub,list(exp)))
g=[r for r in R if r[1] and r[1][0]=='video' and r[1][1]==r[0]+' video' and r[1][3]];print('public page ok, video first, sound inside:',len(g),'of',len(R));print([r[:2] for r in R if r not in g])
W=Image.new('RGB',(6*452,6*246),'white')
for k,r in enumerate(r for r in R if r[2]):W.paste(r[2],(k%6*452,k//6*246))
W.save('live-check-33.jpg',quality=90)
