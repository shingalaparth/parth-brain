import sys,json
from engine import *
C=lambda n:Clip(f'clips/{n}.mp4') if n=='z' else Clip('clips_s/n'+n[1:]+'.mp4')   # 24 Dec: mangalsutra behind, all else as version 3
def c(i,w,y,cy,pop,zoom,**k): return dict(i=i,w=w,y=y,cy=cy,pop=pop,zoom=zoom,**k)
DV=.36   # the new first words are this much longer; everything after them moves by it
def v2():
    ins=[(a+DV,d) for a,d in [(4.766,.45),(8.526,.6),(11.9,.6),(14.5,.45)]]
    m=lambda t:t+sum(d for a,d in ins if t>a)
    E=[round(q+DV,2) for q in [4.95,9.45,13.4,16.5,18.3,20.2,23.0]]
    S=[dict(clip=C('v2_a'),end=E[0],cards=[c(6,670,480,560,4.1+DV,None)]),
     dict(clip=C('v2_b'),end=E[1],cards=[c(6,670,480,640,None,5.9+DV)]),
     dict(clip=C('v2_c'),end=E[2],cards=[c(28,600,480,560,E[1],E[1]+1.0)]),
     dict(clip=C('v2_d'),end=E[3],cards=[c(30,600,480,480,E[2],E[2]+.7,cw=1060)]),
     dict(clip=C('v2_e'),end=E[4],cards=[c(11,700,500,680,E[3],None)]),
     dict(clip=C('v2_f'),end=E[5],cards=[c(10,700,500,680,E[4],None)]),
     dict(clip=C('z'),end=E[6])]
    G=('reviews','same','sundar','designs','customers')
    T=[(['Online mangalsutra','mangwane se pehle,'],-.2,2.13,1300),(['aap bhi reviews','padhti ho na?'],2.16,3.72,1300),(['Toh yeh dekho.'],3.76,4.9,1440),
     (['Ek ne likha,'],4.8,5.8,1440),(['jo website pe dikha,'],5.84,7.17,1440),(['same wahi aaya.'],7.2,8.55,1440),(['Ek ne likha,'],8.56,9.57,1440),(['saamne se','aur bhi zyada sundar hai.'],9.6,11.95,1440),
     (['Aur ek ne toh'],12.0,12.78,1440),(['naye designs hi maang liye!'],12.8,14.55,1440),(['Yeh humne nahi likha.'],14.64,16.0,1440),(['Hamare customers ne','likha hai.'],16.0,17.92,1440)]
    T=[(l,a+DV if a>1 else a,b+DV,cy) for l,a,b,cy in T];K_=lambda q:round(q+DV,3)
    fx={4.9:E[0]+.02,8.55:E[1],11.95:E[2],14.55:E[3],17.92:E[5]}
    fx={K_(k):v for k,v in fx.items()};caps=[(text(l,62 if cy==1300 else 54,gold=G),m(a),fx.get(round(b,3),m(b)),cy) for l,a,b,cy in T]
    caps+=[(text(['diorin.com'],54,font='Montserrat-SemiBold.ttf'),E[5]+.7,E[6],1420)]
    return S,caps,E
BAR=lambda bpm:240/bpm
def v1():
    P=60/130;b=4*P;n=[6,6,6,8,6,6,4,4,4,4,6];E=[sum(n[:i+1])*P for i in range(len(n))]
    N='abcdefghij';s=lambda i:E[i-1] if i else 0;S=[]
    def add(k,cards): S.append(dict(clip=C('v1_'+N[k]),end=E[k],cards=cards))
    S.append(dict(clip=Layers([f'clips_s/n1_o{q}.mp4' for q in (1,2,3)],2*P),end=E[0],cards=[]));add(1,[c(14,740,490,640,s(1),s(1)+.95)])
    add(2,[c(33,740,490,670,s(2),s(2)+.9)]);add(3,[c(24,680,490,640,s(3),s(3)+.6)]);add(4,[c(20,740,490,640,s(4),s(4)+.9)])
    add(5,[c(4,600,230,340,s(5),s(5)+.8)])
    for k,i in((6,17),(7,25),(8,7),(9,18)): add(k,[c(i,790,500,0,s(k),None)])
    S.append(dict(clip=C('z'),end=E[10]))
    caps=[(text(['Humne customers se','bas ek sawaal poocha'],68,gold=('sawaal',)),-.2,E[0]-.02,525),
     (text(['Asli customers.','Asli messages.'],64,gold=('asli',)),E[9]+.6,E[10],1240),(text(['diorin.com'],50,font='Montserrat-SemiBold.ttf'),E[9]+1.0,E[10],1385)]
    return S,caps,E
# 24 Dec, third round: a real chat without the word ring (11: "The product is really nice, and the quality also i liked it"), voice says mangalsutra designs
INS3=[(2.79,.2),(4.82,.35),(6.68,.35),(9.56,.35),(12.625,.3),(15.19,.5)]
def v3():
    m=lambda t:t+sum(d for a,d in INS3 if t>a)
    E=[3.04,5.16,7.52,10.68,11.8,12.88,13.96,16.8,19.6];f=c(11,640,440,450,E[0],4.95)
    S=[dict(clip=C('v3_a'),end=E[0]),dict(clip=C('v3_b'),end=E[1],cards=[f]),dict(clip=C('v3_g'),end=E[2],cards=[f]),dict(clip=C('v3_h'),end=E[3],cards=[f]),
     dict(clip=C('v3_d'),end=E[4]),dict(clip=C('v3_e'),end=E[5]),dict(clip=C('v3_i'),end=E[6]),dict(clip=Three([f'clips_s/n3_{k}.mp4' for k in (1,2,3)]),end=E[7]),dict(clip=C('z'),end=E[8])]
    G=('order','jawab','achha','quality','mangalsutra','kaunsi')
    T=[(['Humne bas itna poocha,'],-.2,1.6,1290),(['order kaisa laga?'],1.62,2.78,1290),(['Aur dekho, kya jawab aaya!'],2.8,4.81,1410),(['Product bahut achha hai.'],4.83,6.67,1410),
     (['Aur phir likha,'],6.7,7.68,1410),(['quality bhi mujhe','pasand aayi.'],7.7,9.55,1410),(['Toh lijiye,'],9.6,10.42,1290),(['yeh rahe kuch','mangalsutra designs.'],10.44,12.62,1290),
     (['Ab aap batao,'],12.64,13.58,1185),(['aapko kaunsi pasand aayi?'],13.6,15.18,1185)]
    fx={2.78:E[0],9.55:E[3],12.62:E[6],15.18:E[7]}
    caps=[(text(l,58 if cy==1290 else 54,gold=G),m(a),fx.get(b,m(b)),cy) for l,a,b,cy in T]
    caps+=[(text(['diorin.com'],54,font='Montserrat-SemiBold.ttf'),E[7]+.7,E[8],1330)]
    return S,caps,E
if __name__=='__main__':
    n=sys.argv[1];S,K,E=globals()[n]();print(n,[round(x,2) for x in E])
    if len(sys.argv)>2:
        st=0;q=[]
        for x in E: d=x-st;q+=[st+.12,st+d*.35,x-.08] if d>1.2 else [st+d*.6];st=x
        sheet(render(S,K,None,q),f'tmp/{n}.jpg')
    else: render(S,K,f'tmp/{n}.mp4')
