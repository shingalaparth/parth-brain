"""Script 1: Har festival (Sanskruti by Diorin, offer). v2 2026-12-12: no silent break, no SFX, split screens."""
from engine import *
v=Video("S1","Sanskruti - 1 Har Festival (offer)","punjabi-dhol-fusion.mp3",
  [("Har",1,.30),("Koi",1,.25),("Hamari",1,.20),("Lekin",1,.30),("Taaki",1,.15),("Aaj",1,.35),("Aur",1,.25),("Aur",2,.25),("Toh",4,.25),("Visit",1,.30)])
a=v.vo.at
v.shots=[
 S(0,R+"0665",.5,crop=(.90,.5,.5),z=(1.10,1.0)),
 S(a("Mangalsutra"),M+"3529",.80,.72,crop=(.86,.55,.60)),
 S(a("Diwali"),R+"0683",.3,crop=(.90,.5,.5)),
 S(a("Navratri"),N+"3534",6.35,z=(1.06,1.0)),
 SP(a("Har"),[(M+"3402",.5,(.9,.5,.5)),(R+"0674",.8,(.9,.5,.5))]),
 S(a("traditional"),M+"3401",3.0,crop=(.90,.5,.5)),
 SP(a("hum"),[(R+"3511",2.0,(1,.5,.55)),(M+"3400",1.0,(.9,.5,.6))]),
 S(a("Koi"),R+"3515",4.75,crop=(.95,.5,.5),z=(1.06,1.0)),
 BUILD(a("koi",2),(N+"3530",.3,(1,.5,.5)),[(M+"3396",6.0,(.85,.42,.42),a("koi",2)),(N+"3531",2.3,(.75,.48,.5),a("toh"))]),
 S(a("latkan"),N+"3532",1.0,crop=(.85,.5,.5)),
 SP(a("Hamari"),[(M+"3383",.5,(1,.5,.62)),(R+"0597",1.0,(.9,.5,.5))]),
 S(a("apne"),M+"3405",3.0,crop=(.80,.46,.40),z=(1.0,1.08)),
 S(a("Lekin"),M+"3390",1.0),
 SP(a("har",3),[(Q+"3525",7.85,(.8,.5,.56)),(Q+"3523",.5,(.8,.42,.6))]),
 S(a("Taaki"),M+"3391",.5,crop=(.9,.5,.5)),
 S(a("ekdum"),M+"3393",2.2,crop=(.90,.5,.55),z=(1.05,1.0)),
 S(a("Aaj"),R+"3519",.5,z=(1.0,1.05)),
 SP(a("hamare"),[(R+"0600",1.4,(1,.5,.5)),(M+"3388",.3,(.9,.5,.45))]),
 S(a("Aur"),M+"3385",1.0),
 S(a("offer"),M+"3399",2.6,crop=(.80,.5,.42)),
 S(a("Aur",2),M+"3403",.2),
 S(a("sirf",2),M+"3387",1.4,crop=(.70,.55,.42),z=(1.0,1.06)),
 SP(a("Toh",4),[(R+"0673",1.0,(.9,.5,.5)),(M+"3407",2.2,(.85,.45,.5)),(R+"0684",.3,(.9,.5,.55))]),
 S(a("apna"),M+"3389",.5),
]
v.finish(SanskrutiEnd(),a("Visit")-.05)
E=v.end_t
v.ov=[
 Pop(0,a("Mangalsutra"),"Raakhi",1180),Pop(a("Mangalsutra"),a("Diwali"),"Mangalsutra",1600),Pop(a("Diwali"),a("Navratri"),"Diwali",1720),
 Pop(a("Navratri"),a("Har"),"Navratri\nka haar",880,92,500),
 Bar(a("Har"),a("traditional"),"Har *festival* se match"),Cap(a("traditional"),a("hum"),"*traditional* designs",1780),
 Bar(a("hum")+.1,a("Koi"),"*Sanskruti* by Diorin mein banaate hain",960,50),
 Bar(a("Koi"),a("koi",2),"Koi *dhaaga* goonthta hai"),Bar(a("koi",2),a("toh"),"koi *chain* jodta hai"),Bar(a("toh"),a("Hamari"),"toh koi *latkan* lagaata hai"),
 Bar(a("Hamari"),a("apne"),"Hamari *team*"),Cap(a("apne"),a("Lekin"),"har piece *apne haathon* se",470,70),
 Cap(a("Lekin"),a("har",3),"Sirf banaana hi *nahi*",470),Bar(a("har",3),a("Taaki"),"har piece *check* hota hai"),
 Cap(a("Taaki"),a("ekdum"),"taaki aap tak pahunche",1650),Cap(a("ekdum"),a("Aaj"),"ekdum *perfect*",1550,96),
 Counter(a("Aaj")+.05,a("hamare")-.05,200000,420,"customers ka *bharosa*"),Bar(a("hamare"),a("Aur"),"*2 lakh+* customers ka bharosa"),
 Card(a("Buy")-.1,a("Aur",2)-.05,[("OFFER",34,INK,False,False,4),("BUY 1 GET 1",84,WINE,False,True,0),("FREE",110,GOLD,True,True,0)],520),
 Pop(a("Aur",2),a("sirf",2),"5 *Mangalsutra*",300,104),
 Card(a("sirf",2)-.05,a("Toh",4)-.05,[("5 MANGALSUTRA",44,INK,False,True,2),("sirf",48,WINE,True,False,0),("₹1,399",132,WINE,False,True,0)],600),
 Bar(a("Toh",4),a("apna"),"apni *pasand* ki jewellery",640),Cap(a("apna"),E,"apna *box* khud banaaiye",470),
]
v.fx=[]
if __name__=="__main__": v.run()
