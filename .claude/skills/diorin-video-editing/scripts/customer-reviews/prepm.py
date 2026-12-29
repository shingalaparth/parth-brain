# mangalsutra clips of the 6th shoot: pendant followed and kept at one place, no face. L: name -> clip, start, end (source s), out seconds, zoom, target (x,y), H
import subprocess,sys,numpy as np,cv2,os
P='E:/tmp/6th shoot/IMG_%s.MOV'
# pendant places seen by eye: clip -> duration, {time share:(x,y)}
K={2044:(4.9,{.125:(.52,.48),.875:(.49,.50)}),2096:(3.2,{.125:(.715,.54),.875:(.497,.475)}),2062:(3.2,{.125:(.58,.55),.875:(.45,.51)}),2003:(4.4,{.125:(.48,.515),.875:(.39,.525)}),2010:(4.9,{.125:(.42,.45),.875:(.54,.45)}),
2051:(4.3,{.125:(.45,.46),.875:(.40,.45)}),2086:(3.6,{.125:(.40,.50),.875:(.59,.46)}),2057:(3.4,{.125:(.28,.62),.375:(.32,.64),.875:(.36,.56)}),2055:(2.8,{.125:(.32,.525),.875:(.56,.535)}),
2102:(3.7,{.125:(.715,.555),.375:(.735,.50),.625:(.46,.48),.875:(.39,.48)}),2061:(2.9,{.125:(.335,.457),.875:(.48,.525)}),2049:(3.7,{.125:(.33,.515),.875:(.52,.587)}),2009:(4.3,{.125:(.575,.525),.875:(.355,.46)}),
2058:(4.9,{.125:(.64,.56),.875:(.47,.565)}),2054:(4.6,{.125:(.555,.47),.625:(.39,.46)}),2095:(3.8,{.625:(.50,.555),.875:(.27,.55)}),2019:(3.8,{.125:(.57,.595),.875:(.535,.635)}),2043:(4.2,{.125:(.54,.555),.875:(.48,.53)}),
2039:(4.5,{.125:(.55,.59),.875:(.35,.56)}),2023:(3.6,{.125:(.46,.48),.875:(.48,.565)}),2075:(3.5,{.125:(.50,.84),.375:(.53,.79),.625:(.57,.61),.875:(.62,.355)}),2072:(4.3,{.125:(.41,.58),.375:(.40,.72),.625:(.48,.53),.875:(.45,.37)}),
2037:(5.1,{.125:(.52,.52),.875:(.46,.615)}),2040:(4.4,{.125:(.52,.50),.875:(.41,.56)}),2029:(6.1,{.625:(.50,.45),.875:(.40,.515)}),2036:(3.8,{.125:(.465,.555),.875:(.48,.555)}),2024:(3.4,{.125:(.63,.50),.875:(.32,.555)}),2028:(5.0,{.125:(.35,.47),.375:(.42,.51),.875:(.40,.52)})}
OFF={2037:(.02,.06),2024:(.01,.07),2036:(0,.035),2019:(-.01,0),2049:(.085,-.01),2096:(-.058,.047),2062:(-.035,0),2003:(.077,-.014),2010:(.017,.013),2051:(0,-.032),2086:(.018,.009),2057:(.1,-.027),2055:(.095,.018),2102:(-.045,.005)}
COL="zscale=w=%d:h=%d:f=lanczos:tin=bt709:pin=bt2020:min=bt2020nc:t=bt709:p=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=0.9:saturation=0.93,format=bgr24"
def go(name,clip,a,b,out,z,tg=(.5,.25),H=1920,push=.06,save=True,still=None):
    dur,kp=K[clip];ks=sorted(kp);N=round(out*25);sp=(b-a)/out;t=a+(b-a)*np.arange(N)/N
    ox,oy=OFF.get(clip,(0,0));px=(np.interp(t/dur,ks,[kp[k][0] for k in ks])+ox)*2160;py=(np.interp(t/dur,ks,[kp[k][1] for k in ks])+oy)*3840
    r=min(1.,z*1080/2160);vw,vh=1080/z*2,H/z*2/1920*1920   # view size in source pixels
    vw,vh=2160/z,2160/z*H/1080;M=170
    x0=int(max(0,px.min()-vw*tg[0]-M))//2*2;x1=int(min(2160,px.max()+vw*(1-tg[0])+M))//2*2;y0=int(max(0,py.min()-vh*tg[1]-M))//2*2;y1=int(min(3840,py.max()+vh*(1-tg[1])+M))//2*2
    cw,ch=x1-x0,y1-y0;ow,oh=round(cw*r/2)*2,round(ch*r/2)*2
    p=subprocess.Popen(['ffmpeg','-v','error','-nostdin','-ss',f'{a:.3f}','-t',f'{b-a+.1:.3f}','-i',P%clip,'-an','-vf',f'setpts=(PTS-STARTPTS)/{sp:.5f},fps=25,crop={cw}:{ch}:{x0}:{y0},'+COL%(ow,oh),'-frames:v',str(N),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24)
    F=[]
    while len(F)<N:
        q=p.stdout.read(ow*oh*3)
        if len(q)<ow*oh*3:break
        F.append(np.frombuffer(q,np.uint8).reshape(oh,ow,3))
    p.stdout.close();p.wait();n=len(F);assert n>N*.9,(name,n,N)
    # follow the pendant: small picture, template from the middle, search near the guess
    s=.25;g=[cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for f in F];gx=(px[:n]-x0)*r*s;gy=(py[:n]-y0)*r*s;h=int(78*r*2*s);m=n//2;sc=[]
    def cut(i,x,y):
        x=int(min(max(x,h),g[i].shape[1]-h-1));y=int(min(max(y,h),g[i].shape[0]-h-1));return g[i][y-h:y+h,x-h:x+h],x,y
    X=np.array(gx);Y=np.array(gy)
    for rng in (range(m,n),range(m-1,-1,-1)):
        T,cx,cy=cut(m,gx[m],gy[m]);dx=dy=0
        for i in rng:
            w=int(26*s*4);ax=int(min(max(cx-h-w,0),g[i].shape[1]-2*h-2*w-1));ay=int(min(max(cy-h-w,0),g[i].shape[0]-2*h-2*w-1));ax=max(ax,0);ay=max(ay,0);R=g[i][ay:ay+2*h+2*w,ax:ax+2*h+2*w]
            c=cv2.matchTemplate(R,T,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(c);sc.append(v)
            if v>.45:cx,cy=ax+l[0]+h,ay+l[1]+h
            X[i]=cx+(gx[m]-int(gx[m]));Y[i]=cy+(gy[m]-int(gy[m]))
            if v>.6:T=cv2.addWeighted(T,.8,cut(i,cx,cy)[0],.2,0)
    e=np.exp(-np.arange(-40,41)**2/(2*9.**2));e/=e.sum();sm=lambda q:np.convolve(np.pad(q,40,'reflect',reflect_type='odd'),e,'valid')
    X=sm(X)/s;Y=sm(Y)/s;O=[]
    for i in range(n):
        u=i/max(1,n-1);k=(z*1080/2160/r)*(1+push*(u*u*(3-2*u)));w,hh=1080/k,H/k
        ax=min(max(X[i]-w*tg[0],0),max(0,ow-w));ay=min(max(Y[i]-hh*tg[1],0),max(0,oh-hh))
        O.append(cv2.warpAffine(F[i],np.float32([[k,0,-ax*k],[0,k,-ay*k]]),(1080,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    while len(O)<N:O.append(O[-1])
    if still is not None:return O[int(still*(N-1))]
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'1080x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'clips_m/{name}.mp4'],stdin=subprocess.PIPE)
    for f in O:q.stdin.write(f.tobytes())
    q.stdin.close();q.wait();print(name,clip,n,'match',round(float(np.median(sc)),2),round(float(min(sc)),2),flush=True)
C=(.5,.42);U=(.5,.24)
L={ # video 2: pendant big; first two without chat in the centre
'v2_a':(2096,.3,3.1,2.1,1.9,C),'v2_b':(2062,.3,3.1,3.1,2.0,C),'v2_c':(2003,3.1,4.35,2.5,2.2,U),'v2_d':(2010,.4,4.6,2.8,2.3,U),'v2_e':(2051,.9,4.2,3.4,2.2,U),'v2_f':(2086,1.6,3.55,2.3,2.2,U),'v2_g':(2057,1.0,3.35,2.6,2.2,U),'v2_h':(2055,.2,2.75,1.9,2.2,U),'v2_i':(2102,1.2,3.6,2.0,2.2,U),
# video 1: other clips; cuts on the beat
'v1_a':(2061,.3,2.85,2.45,2.1,(.5,.22)),'v1_b':(2049,.3,3.6,3.65,2.2,U),'v1_c':(2009,2.6,4.25,3.65,2.2,U),'v1_d':(2058,.1,1.55,2.45,2.1,U),'v1_e':(2054,.2,2.6,3.65,2.2,U),'v1_f':(2095,2.0,3.7,2.45,2.1,U),
'v1_g':(2019,.8,3.7,1.85,2.0,U),'v1_h':(2043,.3,3.2,1.85,2.0,U),'v1_i':(2039,.3,3.2,1.85,2.0,(.5,.19)),'v1_j':(2023,.2,2.4,1.85,2.0,(.5,.20)),
# video 3
'v3_a':(2019,.3,3.7,3.2,1.9,(.5,.42)),'v3_b':(2036,1.2,3.75,2.4,1.9,U),'v3_c':(2037,.3,4.2,2.4,1.9,U),'v3_d':(2040,2.6,4.35,1.65,1.9,U),'v3_e':(2024,.2,3.3,1.6,1.9,U),
'v3_f':(2072,.9,1.9,1.15,1.7,(.5,.42)),'v3_g':(2029,3.6,5.9,1.15,1.9,(.5,.42)),'v3_h':(2023,.2,1.4,1.15,1.9,(.5,.42)),
'v3_1':(2055,.2,2.75,3.2,1.8,(.5,.5),640),'v3_2':(2062,1.4,3.1,3.2,1.7,(.5,.5),640),'v3_3':(2086,1.8,3.5,3.2,1.8,(.5,.5),640),
}
# 24 Dec, second round: the OLD videos (same chats, layout, cuts); pendant where the old jewellery was (y about .15, chat starts at y 480)
A=(.5,.145);B=(.5,.135);M_=(.5,.42)
L.update({'n1_a':(2061,.3,2.85,2.9,2.1,A),'n1_b':(2049,.3,3.6,2.9,2.2,A),'n1_c':(2009,2.6,4.25,2.9,2.2,A),'n1_d':(2058,.1,1.55,3.8,2.1,A),'n1_e':(2054,.2,2.6,2.9,2.2,(.45,.10)),'n1_f':(2072,.9,1.9,2.9,1.7,(.5,.74)),
'n1_g':(2019,.8,3.7,1.9,2.3,(.5,.105)),'n1_h':(2043,.3,1.7,1.9,1.9,A),'n1_i':(2040,2.6,4.35,1.9,1.9,(.5,.12)),'n1_j':(2023,.2,1.6,1.9,1.9,(.5,.10)),
'n2_a':(2096,.3,3.1,5.4,2.2,(.5,.18)),'n2_b':(2062,.3,3.1,4.6,2.2,A),'n2_c':(2051,.9,4.2,4.0,2.2,A),'n2_d':(2086,1.6,3.55,3.2,2.2,A),'n2_e':(2057,1.0,3.35,1.9,2.2,A),'n2_f':(2055,.2,2.75,2.0,2.3,A),
'n3_a':(2102,1.2,3.6,2.9,2.0,M_),'n3_b':(2010,.3,4.7,4.6,2.2,B),'n3_g':(2051,.9,4.2,3.85,2.2,(.5,.13)),'n3_h':(2037,.3,1.7,3.8,2.1,(.5,.165)),'n3_d':(2040,2.6,4.35,1.3,1.9,M_),'n3_e':(2023,.2,1.4,1.3,1.9,M_),'n3_i':(2036,2.45,3.7,1.35,1.9,M_)})
if __name__=='__main__':
    for n in sys.argv[1:] or L:go(n,*L[n])
