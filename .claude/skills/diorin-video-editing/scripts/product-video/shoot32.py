# all 32 products to shoot (24 Dec 2026): the 13 of shoot_pdf.py keep numbers 1-13, then the 19 Parth did not approve
import re
s=open('shoot_pdf.py',encoding='utf-8').read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("44:44,","44:44,") if "44:44," in s else None
N=[14,17,19,24,33,37,39,41,45,46,52,54,59,60,63,65,68,72,74]
r("44:65}","44:65,14:21,17:28,19:30,24:40,33:54,37:58,39:60,41:62,45:66,46:67,52:73,54:75,59:108,60:109,63:112,65:114,68:117,72:121,74:123}")
MB="'Many black beads in a row on both sides'";SB="'Single black beads with gaps'"
new=f'''
D.update({{
14:(.518,.79,.36,['Round spinning wheel, open in the middle','<b>Leaf stones all around the outside</b>',{MB}],None,''),
17:(.573,.69,.30,['Open round ring with small stones','<b>Only 3 pointed stones at the bottom</b>, on one side',{MB}],('p/A_Annapurna_1.jpg',.50,.74,.34,'Not this one (Annapurna): 5 round stones at the bottom'),''),
19:(.50,.71,.28,['<b>1 big round stone</b> in a plain gold cup','Nothing else on the pendant',{MB}],None,''),
24:(.50,.72,.28,['<b>1 big rectangle stone</b> in a plain gold frame',{SB}],None,''),
33:(.506,.715,.30,['<b>3 round stones</b> in gold cups, the middle one is bigger',{SB}],('p/A_Siddhi_1.jpg',.50,.67,.42,'Not this one (Siddhi): 7 round stones'),''),
37:(.506,.74,.32,['Bar with small stones on top','<b>6 pear stones hanging: 3, then 2, then 1</b>',{SB}],('p/A_Vasundhara_1.jpg',.50,.53,.36,'Not this one (Vasundhara): flower on the bar, more stones'),'No ring on the fingers near the pendant.'),
39:(.505,.68,.46,['Curved thick bar, <b>full of small stones in the middle</b>','Plain gold at both ends',{MB}],('p/A_Godavari_1.jpg',.508,.70,.44,'Not this one (Godavari): 2 thin lines'),''),
41:(.506,.69,.42,['Curved row of <b>straight sticks</b> pointing down','1 stick with stones, 1 plain gold, and so on',{MB}],('p/A_Sanjna_1.jpg',.518,.73,.36,'Not this one (Sanjna): a fan with round stones at the ends'),''),
45:(.54,.68,.38,['<b>1 V shape full of small stones</b>','1 pear shaped stone inside the V',{SB}],('p/A_Kirti_1.jpg',.50,.69,.36,'Not this one (Kirti): 2 V shapes, round stone'),''),
46:(.50,.67,.42,['Curved line of <b>7 round stones</b> in gold cups','Biggest in the middle, smaller to both sides',{SB}],('p/A_Gayatri_1.jpg',.506,.715,.30,'Not this one (Gayatri): only 3 round stones'),''),
52:(.518,.73,.36,['Open fan with thin gold lines','<b>Round stones at the end of every line</b>',{MB}],('p/A_Bhuvaneshwari_1.jpg',.506,.69,.42,'Not this one (Bhuvaneshwari): straight sticks'),''),
54:(.506,.75,.30,['1 big round stone inside a ring of small stones','<b>3 small stones hanging</b> at the bottom',{SB}],None,''),
59:(.57,.66,.34,['Plain gold curved line','<b>Short second line with round stones</b> inside it',{MB}],('p/A_Shraddha_1.jpg',.505,.68,.46,'Not this one (Shraddha): 1 thick bar full of stones'),''),
60:(.508,.70,.44,['<b>2 long thin curved lines</b>, one under the other','Top line plain gold dots, lower line with stones',{MB}],('p/A_Sarayu_1.jpg',.57,.66,.34,'Not this one (Sarayu): short second line with bigger stones'),''),
63:(.57,.67,.34,['<b>3 flowers in a row</b>','Big flower in the middle, a small one on each side',{MB}],None,''),
65:(.56,.73,.40,['Wave line, one part with stones, one part plain gold','<b>5 round stones hanging</b> under it',{SB}],None,''),
68:(.55,.655,.30,['<b>Triangle pointing down</b>','Small stones in the middle, plain gold V around it',{MB}],None,''),
72:(.50,.685,.32,['Open round ring with <b>black and white stones</b>','5 round stones at the bottom, biggest in the middle',{SB}],('p/A_Annapurna_1.jpg',.50,.74,.34,'Not this one (Annapurna): no black stones in the ring, many beads'),''),
74:(.50,.69,.38,['Infinity shape (like an 8 lying down) with stones','<b>Band of long thin stones across the middle</b>',{SB}],('p/A_Nitya_1.jpg',.50,.68,.40,'Not this one (Nitya): 2 black leaves'),'')}})
O=[15,49,66,70,71,73,75,21,22,30,23,43,44]+{N}
import re as _r
for _k,_v in list(D.items()):
    if _v[4]:
        _t=_r.sub(r', number \\d+','',_v[4][4])
        for _i,_n in enumerate(O):_t=_t.replace('('+P[_n]['name']+')',f"({{P[_n]['name']}}, number {{_i+1}})")
        D[_k]=(*_v[:4],(*_v[4][:4],_t),_v[5])
'''
r("O=[15,49,66,70,71,73,75,21,22,30,23,43,44];nm=",new+"nm=")
r("stand={15:3,66:3}","stand={15:3,66:3,59:3,60:3,63:3,65:3,68:3}")
for a,b in (("fr(4007,2)","1"),("Image.open('cu/14_4006.png')","2"),("fr(4010,6)","3"),("fr(4009,4)","4"),("Image.open('s/sv2.png')","5"),("fr('PRA-4250',1)","6")):r(a,f"Image.open('s/smp{b}.png')")
r("Diorin: 13 mangalsutras to shoot","Diorin: 32 mangalsutras to shoot");r("78 clips in total","192 clips in total")
r("Shoot again: 6 products","Shoot again: 25 products");r("{gr(O[7:],8)}","{gr(O[7:],8)}")
r("Same style as these samples.","Same style as these samples from our approved videos.")
r(".s{{display:grid",".cv .g{{grid-template-columns:repeat(7,minmax(0,1fr));gap:3.2mm 3mm}}.cv .g b{{font-size:8pt;line-height:1.15;white-space:nowrap;letter-spacing:-.1pt}}.cv .g span{{font-size:7.6pt;display:block}}.s{{display:grid")
r("<section><h1>Diorin: 32","<section class=\"cv\"><h1>Diorin: 32");r("'shoot.html'","'shoot32.html'")
exec(compile(s,'shoot32','exec'))
