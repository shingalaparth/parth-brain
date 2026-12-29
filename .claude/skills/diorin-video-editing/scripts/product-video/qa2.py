# light picture sheet: 10 key moments of each video, no full decode at big size
import sys,subprocess,os,json
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',17);out=sys.argv[1];fs=sys.argv[2:];W,H=139,247;N=14
im=Image.new('RGB',(N*W,len(fs)*(H+22)),'white');d=ImageDraw.Draw(im)
for r,f in enumerate(fs):
    t=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    x=subprocess.run(['ffmpeg','-v','error','-i',f,'-an','-vf',f'fps={N}/{t},scale={W}:{H}','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;n=len(x)//(W*H*3);Y=r*(H+22)
    for k in range(n):im.paste(Image.frombytes('RGB',(W,H),x[k*W*H*3:(k+1)*W*H*3]),(k*W,Y+22))
    d.text((3,Y+1),os.path.basename(f)[:-4]+f'  {t:.1f} s',font=F,fill='red')
    for y in (.219,.781):d.line((0,Y+22+H*y,N*W,Y+22+H*y),fill=(0,220,0))
im.save(out,quality=88)
