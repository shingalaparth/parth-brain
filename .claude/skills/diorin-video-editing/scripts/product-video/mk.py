# one product video: smooth 3-of-100 frame pick, small push in or out, soft 0.3 s change, close-up never above 1:1 of the 4K source
import subprocess,sys,json
from cuts2 import CUTS2
from cu import path
OUT={6:2.1,5:2.4,4:2.9,3:3.2};X=.3;G=1.06
step=lambda sp:3 if sp>=.85 else 2 if sp>=.55 else 1
def pieces(n):
    L=CUTS2[n];T=OUT[len(L)];R=[]
    for c,s,e,sp,l,k in L:
        old=str(c).startswith('PRA');v=1.0 if old else step(sp)*.3
        R.append((c,s,min(T,(e-s)/v),v,l,k))
    return R
def cmd(n,F,out):
    a=['ffmpeg','-v','error','-y'];g=[];R=pieces(n)
    for i,((c,s,t,v,l,k),(x,y,z)) in enumerate(zip(R,F)):
        a+=['-ss',f'{s:.3f}','-t',f'{t*v+.12:.3f}','-i',path(c)]
        z0=z/G;w=int(min(2160,2160/z0))//2*2;h=int(min(3840,3840/z0))//2*2
        px=max(0,min(2160-w,int(x*2160-w/2)))//2*2;py=max(0,min(3840-h,int(y*3840-h/2)))//2*2
        W,H=round(1080*G/2)*2,round(1920*G/2)*2;N=round(t*30);q=f'(on/{N})' if i%2==0 else f'(1-on/{N})'
        dx=f'{(W-W/G)/2:.3f}*{q}';dy=f'{(H-H/G)/2:.3f}*{q}'
        st=step(v) if not str(c).startswith('PRA') else 1
        g.append(f"[{i}:v]select='not(mod(n,{st}))',setpts=N/30/TB,trim=end_frame={N},crop={w}:{h}:{px}:{py},zscale=w={W}:h={H}:f=lanczos:tin=bt709:pin=bt2020:min=bt2020nc:t=bt709:p=bt709:m=bt709:r=tv:d=error_diffusion,format=yuv444p,perspective=x0='{dx}':y0='{dy}':x1='W-{dx}':y1='{dy}':x2='{dx}':y2='H-{dy}':x3='W-{dx}':y3='H-{dy}':interpolation=cubic:eval=frame,scale=1080:1920:flags=lanczos,fps=30,settb=1/30,setsar=1[v{i}]")
    p='v0';o=round(R[0][2]*30)
    for i in range(1,len(R)):
        o-=round(X*30);g.append(f'[{p}][v{i}]xfade=transition=fade:duration={X}:offset={o/30:.4f}[x{i}]');p=f'x{i}';o+=round(R[i][2]*30)
    a+=['-filter_complex',';'.join(g),'-map',f'[{p}]','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','medium','-crf','17','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out];return a,o/30
if __name__=='__main__':
    F=[(.57,.50,1.15),(.61,.57,1.62),(.47,.61,1.42),(.57,.52,1.42),(.52,.60,1.35)]
    a,t=cmd(39,F,'test39.mp4');print(round(t,2));subprocess.run(a,check=True)
