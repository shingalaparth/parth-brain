import json
from PIL import Image
from third import frames
P={p['n']:p for p in json.load(open('prods.json',encoding='utf-8')) if p['n']}
SKU={15:25,49:70,66:115,70:119,71:120,73:122,75:124,21:32,22:34,30:51,23:36,43:64,44:65}
def sv(im,f,s):im.convert('RGB').resize((s,s*im.height//im.width),Image.LANCZOS).save('img/'+f,quality=86);return 'img/'+f
def crop(f,x,y,w):
    a=Image.open(f).convert('RGB');S=a.width;h=w/2;x=min(max(x,h),1-h);y=min(max(y,h),1-h);return a.crop(tuple(int(S*v) for v in(x-h,y-h,x+h,y+h)))
# n: centre and width of the pendant, points, look-alike (photo, x, y, w, text), what to take care of
D={15:(.50,.80,.36,['Round disc with small stones on the rim','Flower with 6 petals and <b>1 stone in the centre</b>','Many black beads in a row on both sides'],('p/A_Bhagavati_1.jpg',.50,.73,.34,'Not this one (Bhagavati, number 13): its centre is empty'),''),
49:(.52,.66,.36,['2 joined circles: a small one with stones, a big plain gold one','<b>Flower inside the big circle</b>','Many black beads in a row on both sides'],('p/A_Shivakami_1.jpg',.515,.73,.30,'Not this one (Shivakami, number 8): no flower'),''),
66:(.50,.70,.42,['Plain gold bow with 2 ribbons of small stones','Leaf stone in the middle, <b>round stone hanging</b>','Single black beads with gaps'],('p/V_Mahagauri_1.jpg',.51,.70,.34,'Not this one (Mahagauri): bow full of stones, drop is pear shaped'),''),
70:(.50,.70,.30,['<b>Plain gold V, no stones on the V</b>','1 pear shaped stone at the point','Single black beads with gaps'],('p/A_Jaya_1.jpg',.54,.66,.34,'Not this one (Jaya): its V is full of stones'),''),
71:(.50,.69,.36,['<b>2 V shapes:</b> plain gold on top, stones below','1 round stone on top','Many black beads in a row on both sides'],('p/A_Jaya_1.jpg',.54,.66,.34,'Not this one (Jaya): only one V'),''),
73:(.51,.70,.36,['Group of pear shaped stones in a triangle','A curved arm with stones on each side','Many black beads in a row on both sides'],None,''),
75:(.50,.735,.32,['Bow made of long, thin stones','<b>Pear shaped stone hanging</b>','Single black beads with gaps'],None,''),
21:(.515,.73,.30,['2 joined rings: 1 plain gold, 1 with stones','<b>No flower inside</b>','Many black beads in a row on both sides'],('p/A_Sharada_1.jpg',.52,.66,.34,'Not this one (Sharada, number 2): flower inside'),'Old clips are too far away. Come close and hold it still.'),
22:(.51,.75,.32,['Thin bar with stones, like a small branch','2 leaf stones on top, <b>1 pear stone hanging on one side</b>','Single black beads with gaps'],None,'It is small. Come close and keep the front side to the camera, it turns over easily.'),
30:(.50,.665,.34,['Lotus flower, open design with small stones','Single black beads with gaps'],None,'<b>Take it out of the card and plastic.</b> Old clips only show it packed.'),
23:(.50,.74,.34,['Open round ring with small stones','5 bigger round stones at the bottom, <b>biggest in the middle</b>','Many black beads in a row on both sides'],('p/A_Chandraghanta_1.jpg',.495,.69,.34,'Not this one (Chandraghanta): black stones in the ring, single beads'),'Old clips are short and too bright. Use soft light.'),
43:(.50,.71,.36,['V line of round stones','<b>1 pear shaped stone in the centre</b>','Many black beads in a row on both sides'],None,'Only one old clip, with other jewellery behind. Keep the background clean.'),
44:(.515,.72,.34,['Round disc with small stones on the rim','Flower with 6 petals, <b>centre is empty</b>','Many black beads in a row on both sides'],('p/A_Gajalakshmi_1.jpg',.50,.80,.36,'Not this one (Gajalakshmi, number 1): it has a stone in the centre'),'')}
O=[15,49,66,70,71,73,75,21,22,30,23,43,44];nm=lambda n:P[n]['name'];sk=lambda n:f'Mangalsutra_{SKU[n]:03d}';url=lambda n:f"https://diorin.com/products/{P[n]['handle']}"
C={n:sv(crop(f'p/A_{nm(n)}_1.jpg',*D[n][:3]),f'k_{n}.jpg',620) for n in O}
stand={15:3,66:3}
fr=lambda c,q:Image.open(frames(c)[q])
SH=[('Palm','Whole hand open. Move the hand a little, slowly.',fr(4007,2)),('Close-up','Come very near. The pendant is big and sharp. Hold still.',Image.open('cu/14_4006.png')),('Two hands','Other hand holds the chain. Camera slowly comes nearer.',fr(4010,6)),('Finger','Finger touches the pendant, then moves away.',fr(4009,4)),('Hanging','Plain grey wall behind. Tap on the pendant and make the picture a little darker, so the gold does not look white.',Image.open('s/sv2.png')),('On the neck','Worn. Show only the neck and the pendant.',fr('PRA-4250',1))]
sh=''.join(f'<div><img src="{sv(im,f"g_{i}.jpg",420)}"><h3>{i+1}. {t}</h3><p>{d}</p></div>' for i,(t,d,im) in enumerate(SH))
def card(i,n):
    x,y,w,pt,no,care=D[n];s=stand.get(n,4)
    N=f'<div class="no"><img src="{sv(crop(no[0],*no[1:4]),f"no_{n}.jpg",300)}"><p>{no[4]}</p></div>' if no else ''
    c=f'<p class="care">{care}</p>' if care else ''
    return f'''<div class="card"><div class="hd"><span class="num">{i}</span><h2>{nm(n)}</h2><span class="sku">{sk(n)}</span></div>
<div class="ph"><img src="{C[n]}"><img src="{sv(Image.open(f"p/A_{nm(n)}_1.jpg"),f"f_{n}.jpg",620)}"><img src="{sv(Image.open(f"p/A_{nm(n)}_{s}.jpg"),f"t_{n}.jpg",620)}"></div>
<div class="in"><div><ul>{"".join(f"<li>{q}</li>" for q in pt)}</ul>{c}<a href="{url(n)}">See it on diorin.com</a></div>{N}</div>
<div class="tk">{"".join(f"<span><i></i>{t}</span>" for t,_,_ in SH)}</div></div>'''
pg=''.join('<section>'+''.join(card(i+j+1,n) for j,n in enumerate(O[i:i+2]))+'</section>' for i in range(0,len(O),2))
gr=lambda L,a:''.join(f'<div><img src="{C[n]}"><b>{a+j}. {nm(n)}</b><span>{sk(n)}</span></div>' for j,n in enumerate(L))
H=f'''<!doctype html><meta charset="utf-8"><title>Diorin: 13 mangalsutras to shoot</title><style>
@page{{size:A4;margin:11mm 12mm}}*{{box-sizing:border-box;margin:0}}body{{font:12.5pt/1.4 "Segoe UI",Arial;color:#2b2024}}section{{break-after:page}}section:last-child{{break-after:auto}}
h1{{font:600 27pt/1.12 Georgia,serif;color:#8E5A68}}h2{{font:600 19pt/1.1 Georgia,serif;color:#8E5A68}}h3{{font-size:12.5pt;margin-top:1.5mm}}a{{color:#8E5A68}}img{{display:block;border-radius:2mm}}
.lead{{margin:2mm 0 5mm}}.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm 4mm;margin:2mm 0 4mm}}.g img{{width:100%;aspect-ratio:1.18;object-fit:cover}}.g b{{display:block;margin-top:1mm;font-size:12pt}}.g span{{color:#6d5a60;font-size:9.5pt}}
.s{{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 6mm;margin:3mm 0 4mm}}.s img{{height:66mm;width:auto}}.s p{{font-size:11pt;line-height:1.3}}
ul{{padding-left:5.5mm}}li{{margin-bottom:1mm}}.r{{display:grid;grid-template-columns:1fr 1fr;gap:0 8mm;font-size:11.3pt;margin-top:2mm}}
.card{{height:134mm;padding:0 0 4mm;break-inside:avoid}}.card+.card{{border-top:.4mm solid #e3d3d3;padding-top:5mm}}.hd{{display:flex;align-items:baseline;gap:3mm;margin-bottom:2.5mm}}.num{{font:600 19pt/1 Georgia,serif;color:#BC8A97}}.sku{{color:#6d5a60;font-size:11pt}}
.ph{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}.ph img{{width:100%}}.in{{display:grid;grid-template-columns:1fr 66mm;gap:5mm;margin-top:3mm;min-height:33mm;font-size:12pt}}.no{{display:grid;grid-template-columns:26mm 1fr;gap:3mm;align-items:start;font-size:10.2pt;line-height:1.3}}.no img{{width:26mm;outline:.7mm solid #b3403a}}.no p{{color:#8d2f2a}}.care{{margin-bottom:1mm}}
.tk{{display:flex;justify-content:space-between;margin-top:2mm;font-size:10.8pt}}.tk i{{display:inline-block;width:4.2mm;height:4.2mm;border:.35mm solid #6d5a60;border-radius:.8mm;margin-right:1.4mm;vertical-align:-.7mm}}
</style>
<section><h1>Diorin: 13 mangalsutras to shoot</h1><p class="lead">For short product videos on the website. 6 clips for each product, 78 clips in total. The product name and code are on every page.</p>
<h2>New shoot: 7 products</h2><div class="g">{gr(O[:7],1)}</div><h2>Shoot again: 6 products</h2><p style="font-size:11.5pt">We have old clips of these, but they are not good enough.</p><div class="g">{gr(O[7:],8)}</div></section>
<section><h1>The 6 clips for each product</h1><p class="lead" style="margin-bottom:0">Same style as these samples. Each clip 5 to 6 seconds.</p><div class="s">{sh}</div>
<h2>Please follow</h2><div class="r"><ul><li><b>Before each product, film its name</b> on paper for 1 second. Then we never mix them.</li><li>Phone upright. Video in <b>4K at 100 or 120 frames per second</b>.</li><li>Pendant in the <b>middle of the picture</b>, front side to the camera.</li><li>Tap on the pendant so it is sharp. <b>Watch the clip once: if it is blurry, shoot it again.</b></li></ul><ul><li>Move slowly. No fast moves, no shaking.</li><li>Soft daylight, not too bright. Plain light table, clean hands.</li><li>No watch, bracelet or other jewellery close to it.</li><li>One product in one clip. Take it out of the plastic.</li><li>Send the original files, not through WhatsApp video.</li></ul></div></section>{pg}'''
open('shoot.html','w',encoding='utf-8').write(H)
