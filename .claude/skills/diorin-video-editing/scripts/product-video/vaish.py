# Vaishnavi without the neck shot (Parth 24 Dec 2026); other shots keep their length, framing and zoom direction
import subprocess
s=open('mk3.py',encoding='utf-8').read().split("OUT='../../3 Final/'")[0]
a="z,i%2==0,off)";assert s.count(a)==1
s=s.replace(a,"z,ORI[i]%2==0,off)");exec(compile(s,'mk3v','exec'))
MD='';AN={**AN,MUS[28]:{**AN[MUS[28]],'f':r'D:\Editing Project\Diorin\Zeraki Ads Research\Zerakiofficial\videos\other\1138742695564936.mp4'}}
R0=plan(28);ORI=[0,1,2,4];R1=[R0[0][i] for i in ORI];POS[28]=[POS[28][i] for i in ORI]
for k in list(SPEC):
    if k[0]==28:print('SPEC',k)
SP={(28,j):SPEC[(28,i)] for j,i in enumerate(ORI) if (28,i) in SPEC}
for k in list(SPEC):
    if k[0]==28:del SPEC[k]
SPEC.update(SP);plan=lambda n:(R1,0.,R0[2])
D='../fix-vaishnavi/';t=make(28,D+'pic.mp4');print('picture',t)
d=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',D+'pic.mp4'],capture_output=True,text=True).stdout)
src=r'D:\Editing Project\Diorin\Zeraki Ads Research\Zerakiofficial\videos\other\1138742695564936.mp4'
subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-i',D+'pic.mp4','-i',src,'-map','0:v:0','-map','1:a:0','-c:v','copy','-af',f'atrim=duration={d},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.05,afade=t=out:st={d-.3}:d=0.3','-c:a','aac','-b:a','192k','-t',str(d),'-movflags','+faststart',D+'Mangalsutra_049 Vaishnavi.mp4'],check=True);print('done',d)
