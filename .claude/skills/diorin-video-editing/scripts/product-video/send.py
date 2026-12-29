import json,subprocess,sys,os,re
from concurrent.futures import ThreadPoolExecutor
T=r'C:\Users\parth\.claude\projects\E--Business-Brains-Parth-Brain\72faaa7c-80de-4faa-9ad0-8d8f544a279b\tool-results\toolu_01FdAm6t6w57ZkxFftN1LRLf.txt'
t=open(T,encoding='utf-8').read();j=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]['data']['stagedUploadsCreate'];assert not j['userErrors']
G={re.search(r'/(Mangalsutra_[^?]+)\?',x['resourceUrl']).group(1):x for x in j['stagedTargets']}
L=json.load(open('list32.json'))
for x in L:x['t']=G[x['file'].replace(' ','_')]
assert len({x['t']['resourceUrl'] for x in L})==32
def up(x):
    a=['curl','-sS','-o','NUL','-w','%{http_code} %{time_total}']
    for p in x['t']['parameters']:a+=['--form-string',f"{p['name']}={p['value']}"]
    r=subprocess.run(a+['-F',f"file=@../../3 Final/Finals done/{x['file']};type=video/mp4",x['t']['url']],capture_output=True,text=True);c=r.stdout.split(' ')[0]
    print(x['name'],r.stdout,r.stderr.strip(),flush=True);return c=='204'
with ThreadPoolExecutor(4) as e:ok=list(e.map(up,L))
json.dump([dict(name=x['name'],pid=x['pid'],size=x['size'],url=x['url'],resourceUrl=x['t']['resourceUrl'],sent=o) for x,o in zip(L,ok)],open('sent.json','w'),indent=1)
print('SENT',sum(ok),'of',len(ok))
