import io,os,re,json
from PIL import Image
from playwright.sync_api import sync_playwright
out="../1 Footage/photos"; info={}
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True); g=b.new_page(viewport={"width":420,"height":900})
    g.goto("https://pardewale.in/collections/best-selling-collection",wait_until="domcontentloaded",timeout=40000); g.wait_for_timeout(2500)
    L=g.evaluate("()=>[...new Set([...document.querySelectorAll('main a[href*=\"/products/\"]')].map(a=>a.href.split('?')[0]))].slice(0,9)")
    for n,u in enumerate(L):
        if n==2: continue
        g.goto(u,wait_until="domcontentloaded",timeout=30000); g.wait_for_timeout(900)
        im=g.evaluate("()=>[...new Set([...document.querySelectorAll('main .product__media img, main product-gallery img, main [class*=media] img, main [class*=gallery] img')].map(i=>(i.currentSrc||i.src).replace(/[?&]width=\\d+/,'').replace(/&(height|crop)=[^&]*/g,'')).filter(s=>s.includes('/files/')))].slice(0,7)")
        op=g.evaluate("()=>[...document.querySelectorAll('select')].map(s=>[...s.options].map(o=>o.textContent.trim()))")
        info[n]=dict(url=u,title=g.title(),opts=op,imgs=im)
        for k,s in enumerate(im):
            try:
                r=b.contexts[0].request.get(s,timeout=15000); Image.open(io.BytesIO(r.body())).convert("RGB").save(f"{out}/b{n}_{k}.jpg",quality=95)
            except Exception as e: print("x",n,k,str(e)[:60])
    b.close()
json.dump(info,open("best.json","w"),indent=0)
for n,v in info.items(): print(n,v["title"][:60],"|",len(v["imgs"]),"|",[len(o) for o in v["opts"]],[o[:3] for o in v["opts"]][2:],"|",v["opts"][0][-3:])
S=Image.new("RGB",(7*200,8*200),"white")
for r,n in enumerate(info):
    for k in range(7):
        f=f"{out}/b{n}_{k}.jpg"
        if os.path.exists(f): i=Image.open(f); i.thumbnail((198,198)); S.paste(i,(k*200,r*200))
S.save("qa/best.jpg",quality=86)
