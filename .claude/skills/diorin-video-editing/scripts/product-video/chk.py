# checks on finished files: size, length, sound, music different, flashes, even motion, close-up sharpness
import glob,subprocess,json,os,sys,re,numpy as np,cv2
D='../../3 Final/';FL="E:/Business/Brains/Parth_Brain/.claude/skills/diorin-video-editing/scripts/kit/flash_check.py";old=json.load(open('chk.json')) if os.path.exists('chk.json') else {}
part=int(sys.argv[1]);tot=int(sys.argv[2]);J=f'chk{part}.json';old={}
for f in sorted(glob.glob(D+'*.mp4'))[part::tot]:
    b=os.path.basename(f)
    if '.part.' in b or old.get(b,{}).get('mt')==os.path.getmtime(f):continue
    p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True,text=True).stdout);v=[s for s in p['streams'] if s['codec_type']=='video'][0];a=[s for s in p['streams'] if s['codec_type']=='audio']
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1];pk=re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]
    fl=subprocess.run([sys.executable,FL,f],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','crop=1080:1080:0:420,scale=270:270,format=gray','-f','rawvideo','-'],capture_output=True).stdout;x=np.frombuffer(r,np.uint8).reshape(-1,270,270).astype(np.float32);d=np.abs(np.diff(x,axis=0)).mean((1,2))
    old[b]=dict(mt=os.path.getmtime(f),size=f"{v['width']}x{v['height']}",dur=round(float(p['format']['duration']),2),mb=round(int(p['format']['size'])/1e6,1),lufs=float(I),peak=float(pk),audio=len(a),flash=fl[-60:],same=int((d<.02).sum()),jump=round(float(d.max()/np.median(d)),1),dark=int((x.mean((1,2))<45).sum()))
    print(b,{k:w for k,w in old[b].items() if k!='mt'},flush=True)
json.dump(old,open(J,'w'))
