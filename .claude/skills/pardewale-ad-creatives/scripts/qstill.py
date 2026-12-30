"""quick frames: python qstill.py <key> <out.jpg> [times...]   (default: 2 per shot; Measure and Split shots get more)"""
import sys
from PIL import Image
import engine
from specs_mof import SPECS
k,out=sys.argv[1],sys.argv[2]; sp=SPECS[k](); ts=[float(x) for x in sys.argv[3:]]
if not ts:
    S=sp["shots"]
    for j,(a,s) in enumerate(S):
        b=S[j+1][0] if j+1<len(S) else sp["end"]; n=16 if type(s).__name__=="Measure" else 3 if type(s).__name__=="Split" else 2
        ts+=[a+(b-a)*(q+.75)/n if n>2 else a+(b-a)*(.35,.9)[q] for q in range(n)]
c=8; w,h=226,402; sh=Image.new("RGB",(c*(w+4),-(-len(ts)//c)*(h+4)),"magenta")
for i,t in enumerate(sorted(ts)): sh.paste(engine.build_frame(sp,round(t*30)).resize((w,h),Image.LANCZOS),(i%c*(w+4),i//c*(h+4)))
sh.save(out,quality=88); print(k,len(ts),sh.size)
