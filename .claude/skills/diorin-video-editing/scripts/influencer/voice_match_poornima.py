"""Poornima: her own clips moved so the picture matches her words. Voice copied untouched, same length. Nothing added before 4 s."""
import subprocess,sys
SRC="../raw/Poornima.mp4"
# (from, to, taken from, crop w:h:x:y)
CUTS=[(15.90,18.85,33.50,"800:1422:250:250"),   # worn close-up on "mangalsutra itne cute ho"
      (22.00,24.53,24.98,"864:1536:0:384"),     # coming out of the box on "gold plated anti tarnish mangalsutra"
      (24.53,26.45,31.42,"972:1728:54:192"),    # mirror, putting on: "ye mangalsutra pehenne ke baad"
      (26.45,28.28,43.50,"972:1728:54:192")]    # mirror, smiling: "mujhe koi aunty nahi bulata"
CAPS=[(6.7,8.2,"[aunty] bolne laga hai"),(9.4,11.2,"roz [mangalsutra] pehenna"),(13.1,14.8,"pehenna bhi [zaroori] hai"),(15.95,17.9,"mangalsutra itne [cute] ho"),
      (22.0,24.4,"[gold] plated, anti-tarnish"),(26.45,27.65,"koi [aunty] nahi bulata"),(29.4,30.95,"[quality] superb hai"),(32.6,33.4,"nayi [shaadi]"),(34.5,36.0,"[girlish] look"),
      (38.0,40.9,"[699] mein 2 mangalsutra"),(42.6,43.9,"jaldi [check] karo")]
GOLD=r"{\1c&H8AD0F2&}";WH=r"{\1c&HFFFFFF&}"
H=open("../../2 - 16 Dec videos/_work/Priya_Rani.ass",encoding="utf-8").read().split("Dialogue:")[0]
ts=lambda t:"0:%02d:%05.2f"%(t//60,t%60)
ev=[f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{{\\an5\\pos(540,1235)\\fnMontserrat Bold\\fs66\\bord3\\3c&H202020&\\3a&H30&\\shad3\\4c&H000000&\\4a&H60&\\blur0.8\\fad(120,80)}}"+x.replace("[",GOLD).replace("]",WH) for a,b,x in CAPS]
open("Poornima.ass","w",encoding="utf-8").write(H+"\n".join(ev)+"\n")
assert min([c[0] for c in CUTS]+[c[0] for c in CAPS])>=4
inp=["-i",SRC];f=["[0:v]fps=30,format=yuv420p[o0]"]
for k,(a,b,s,c) in enumerate(CUTS,1):
    inp+=["-ss",str(s),"-t",f"{b-a+0.1:.2f}","-i",SRC]
    f+=[f"[{k}:v]crop={c},scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1,setpts=PTS-STARTPTS+{round(a*30)}/30/TB[c{k}]",f"[o{k-1}][c{k}]overlay=enable='between(n,{round(a*30)},{round(b*30)-1})':eof_action=pass[o{k}]"]   # by frame number: no gap between two cuts
f+=[f"[o{len(CUTS)}]ass=Poornima.ass:fontsdir=fonts[v]"]
subprocess.run(["ffmpeg","-v","error","-y"]+inp+["-filter_complex",";".join(f),"-map","[v]","-map","0:a","-c:a","copy","-c:v","libx264","-preset","fast","-crf","17","-threads","6","-movflags","+faststart","../Poornima.mp4"],check=True)
