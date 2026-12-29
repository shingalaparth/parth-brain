"""Poornima variation: same picture edit, every line captioned. Small white words appear as she says them, key words big in gold italic under them."""
import re,subprocess
from PIL import ImageFont
C=[ # small words (time each) | key words, key time | end
([(0.10,"shaadi"),(.70,"ke"),(.96,"pehle")],"mahine mein",1.34,2.15),([(2.22,"mujhe")],"ehsaas ho gaya",2.50,3.42),([(3.45,"ki"),(3.6,"ye"),(3.8,"maine")],"kya kar liya?",4.12,5.25),
([(5.38,"ek"),(5.64,"toh"),(5.92,"ab"),(6.12,"har"),(6.46,"koi"),(6.66,"mujhe")],"aunty bolne laga hai",7.0,8.25),
([(8.3,"aur"),(8.6,"doosra,"),(9.42,"roz"),(9.62,"mujhe")],"mangalsutra",9.84,10.42),([(10.46,"pehenna")],"padta hai",10.84,11.7),([(11.76,"ab")],"shaadi ki hai",12.06,12.98),
([(13.06,"toh"),(13.16,"mangalsutra")],"pehenna bhi zaroori hai",13.74,14.85),([(15.92,"aur"),(15.94,"jab"),(15.98,"mangalsutra")],"itne cute ho",16.76,17.9),
([(17.94,"toh"),(18.4,"doosri"),(18.82,"baat")],"itna affect nahi karti",19.02,20.7),([(20.84,"ye")],"Diorin ka",21.22,21.95),([(22.02,"gold"),(22.34,"plated")],"anti-tarnish",22.78,23.66),
([],"mangalsutra hai",23.7,24.5),([(24.56,"ye"),(25.04,"mangalsutra")],"pehenne ke baad",25.62,26.42),([(26.47,"mujhe"),(26.92,"koi")],"aunty bhi nahi bulata",27.12,28.2),
([(28.3,"aur"),(28.86,"sach"),(29.14,"mein"),(29.48,"iski")],"quality superb hai",29.8,31.05),([(31.36,"toh"),(31.88,"agar"),(32.22,"aapki")],"nayi nayi shaadi",32.56,33.45),
([(33.62,"ya"),(33.78,"aapko")],"girlish look",34.54,35.18),([(35.2,"ka"),(35.38,"mangalsutra")],"pehenna pasand hai",35.94,36.56)]
S=[ # over her phone screen: one line, key words in [ ]
([(37.30,"toh"),(37.36,"Diorin"),(37.7,"pe"),(38.0,"[699]"),(39.2,"mein")],39.55),([(39.58,"[2"),(39.82,"mangalsutra]"),(40.36,"mil"),(40.56,"rahe hain")],41.02),
([(41.06,"toh"),(41.32,"[taiyaar]"),(41.88,"ho"),(42.08,"jao")],42.32),([(42.36,"aur"),(42.62,"jaldi"),(42.95,"jaake"),(43.2,"[check"),(43.5,"karo]")],44.2)]
SM=r"\fnMontserrat SemiBold\fsp-1\1c&HFFFFFF&\bord2.4\3c&H181818&\3a&H38&\shad2\4a&H70&\4c&H000000&\blur1.1"
KY=r"\fnGeorgia\b1\i1\fsp-1\1c&H4FC8FF&\bord2.6\3c&H101820&\3a&H20&\shad3\4a&H60&\4c&H000000&\blur1"
BR=r"\1c&H978ABC&\bord4\3c&HFFFFFF&\3a&H00&"      # brand rose #BC8A97 with a white edge, only on the word Diorin
ts=lambda t:"0:%02d:%05.2f"%(t//60,t%60)
def words(ws,t0):return " ".join(r"{\alpha&HFF&\t(%d,%d,\alpha&H00&)}%s"%((t-t0)*1000,(t-t0)*1000+110,w) for t,w in ws)
ev=[]
for ws,key,kt,end in C:
    t0=ws[0][0] if ws else kt;d=lambda st,x:ev.append(f"Dialogue: 0,{ts(st)},{ts(end)},D,,0,0,0,,{x}")
    if ws:d(t0,"{\\an5\\pos(540,1272)\\fs66"+SM+"\\fad(0,90)}"+words(ws,t0).replace("{\\alpha","{\\alpha"))
    fs=120
    while ImageFont.truetype("C:/Windows/Fonts/georgiaz.ttf",fs).getlength(key)>880*1.12:fs-=2      # one line, inside the safe width
    y=1368 if ws else 1330
    d(kt,"{\\an5\\move(540,%d,540,%d,0,160)\\fs%d"%(y+16,y,fs)+KY+"\\fad(110,90)}"+key.replace("Diorin","{"+BR+"}Diorin{\\1c&H4FC8FF&\\bord2.6\\3c&H101820&\\3a&H20&}"))
def phone(ws,end):
    t0=ws[0][0];o="";k=False
    for t,w in ws:
        a="\\alpha&HFF&\\t(%d,%d,\\alpha&H00&)"%((t-t0)*1000,(t-t0)*1000+110)
        if w[0]=="[":k=True
        o+="{\\r\\an5"+((KY+"\\fs84"+BR) if w=="Diorin" else (KY+"\\fs84") if k else (SM+"\\fs64"))+a+"}"+w.strip("[]")+" "
        if w[-1]=="]":k=False
    ev.append(f"Dialogue: 0,{ts(t0)},{ts(end)},D,,0,0,0,,{{\\pos(540,1240)\\fad(0,90)}}"+o.rstrip())
for w,e in S:phone(w,e)
H=open("Poornima.ass",encoding="utf-8").read().split("Dialogue:")[0]
open("Poornima2.ass","w",encoding="utf-8").write(H+"\n".join(ev)+"\n")
src=open("poornima.py",encoding="utf-8").read().replace("ass=Poornima.ass","ass=Poornima2.ass").replace('"../Poornima.mp4"','"../Poornima - all captions.mp4"').replace('open("Poornima.ass","w"','open("_x.ass","w"')
assert "Poornima2.ass" in src and "all captions" in src
exec(compile(src,"p","exec"))
