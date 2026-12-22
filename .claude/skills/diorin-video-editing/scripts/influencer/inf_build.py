"""Influencer videos: b-roll cutaways + simple captions (Caption Option 1). Audio stream is copied untouched. Rules (Parth 2026-12-18):
nothing added in the first 4 s, b-roll only of the same design (else the creator's own close-up), no trimming, no end card.
python inf_build.py <name> [clean]      clean = low-res render without captions (for the text-on-person check)"""
import subprocess, sys, json, os
from pathlib import Path
W = Path(__file__).resolve().parent; OUT = W.parent; SRC = "D:/Downloads/drive-download-20261216T051444Z-1-001"
S6 = "E:/tmp/6th shoot"; T = "D:/Editing Project/Diorin/Shoots/manglsutra"
TM = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.1:saturation=1.1"
V = {
 "Priya Chadda": dict(file="Priya chadda.mp4", hdr=True, y=1235, cuts=[
    (14.9, 17.4, f"{T}/track 5/IMG_3252.MOV", 4.9, (250, 1380, 592, 1052), True),          # locker only, zoomed
    (24.4, 27.4, f"{S6}/IMG_2076.MOV", 7.9, (746, 1633, 1100, 1956), True)],               # same crossed-twig pendant
  caps=[(6.5, 8.2, "[gold] ke prices"), (9.2, 11.2, "real [gold] mangalsutra"), (12.0, 13.7, "[safety] ka dhyan"), (15.0, 16.9, "[locker] mein"),
        (20.3, 22.9, "polish, durability, [design]"), (24.4, 27.4, "[Diorin] mangalsutra"), (29.2, 30.9, "[gold] plated"), (31.1, 32.9, "[anti-tarnish]")]),
 "Pragati": dict(file="Pragati.mp4", hdr=True, y=1235, cuts=[
    (17.0, 19.2, "SELF", 4.2, (746, 672, 1100, 1956), True)],
  caps=[(6.1, 7.9, "[beautiful] jewellery from Diorin"), (8.8, 10.6, "so [classy] and elegant"), (11.5, 13.2, "[anti-tarnish] jewellery"), (15.2, 16.4, "[everyday] styling"),
        (16.9, 19.0, "daily or special [occasion]"), (19.5, 20.4, "every [look]"), (24.4, 26.3, "looks [beautiful]"), (26.8, 27.95, "check out [Diorin]")]),
 "Priya Rani": dict(file="Priya Rani.mp4", hdr=True, y=1235, cuts=[
    (23.0, 25.5, "SELF", 46.6, (282, 960, 518, 921), True), (26.2, 28.3, "SELF", 50.2, (400, 960, 518, 921), True)],
  caps=[(12.3, 14.2, "[Case] 1"), (21.1, 22.9, "[Case] 2"), (23.3, 25.2, "mangalsutra [mehenga] hoga?"), (34.3, 35.0, "[nahi]"), (35.1, 36.7, "[Case] 3"),
        (36.9, 38.4, "[modern] ke saath bhi"), (45.9, 47.6, "18K [gold] plated"), (47.8, 49.5, "[anti-tarnish]"), (51.6, 54.8, "traditional & [western] outfits"),
        (60.7, 62.6, "[699] mein 2"), (68.2, 69.8, "[Shop now]")]),
 "Shona": dict(file="Shona.mov", hdr=True, y=1235, cuts=[
    (24.0, 25.6, "SELF", 24.0, (154, 810, 600, 1067), True), (27.9, 29.2, "SELF", 27.9, (215, 326, 713, 1267), True)],
  caps=[(15.7, 17.7, "kuch toh [missing] hai"), (29.9, 32.3, "bas ab [look] complete ho gaya")]),
 "Arpita Bhatt": dict(file="Arpita bhatt.mov", hdr=False, y=1235, cuts=[
    (6.5, 9.0, f"{T}/track 6/IMG_3101.MOV", 0.5, (230, 250, 1700, 3022), True)],
  caps=[(7.4, 8.6, "[mangalsutra]"), (20.0, 23.8, "har [occasion] pe style"), (27.6, 30.0, "ek [important] touch"), (30.8, 32.2, "[shaadi] ho rahi hai?"), (35.3, 37.6, "[diorin.com]")]),
 "Shivani Keshwari": dict(file="shivani keshwari.mp4", hdr=False, y=1235, cuts=[
    (7.3, 9.8, f"{S6}/IMG_2041.MOV", 0.4, (365, 880, 1300, 2311), True)],
  caps=[(7.4, 9.0, "beautiful [mangalsutra]"), (9.7, 11.3, "[Diorin] collection"), (13.2, 14.8, "choose your [design]"), (23.5, 25.0, "a [surprise]")]),
}
GOLD = r"{\1c&H8AD0F2&}"; WH = r"{\1c&HFFFFFF&}"
HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: D,Montserrat,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,60,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ts(t): cs = int(round(t * 100)); return "%d:%02d:%02d.%02d" % (cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100)
def run(a): r = subprocess.run(a, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-600:]
def build(name, clean=False):
    v = V[name]; base = f"{SRC}/{v['file']}"; tmp = W / "tmp" / name.replace(" ", "_"); tmp.mkdir(parents=True, exist_ok=True)
    for a, b, *_ in v["cuts"] + [(c[0], c[1]) for c in v["caps"]]: assert a >= 4.0, ("nothing before 4 s", name, a)
    inputs = ["-i", base]; chains = []; last = "b"
    sc = "scale=1080:1920:flags=lanczos,fps=30" if not v["hdr"] else "scale=1080:1920:flags=lanczos,fps=30," + TM
    if name == "Shivani Keshwari": sc = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"
    if name == "Arpita Bhatt": sc = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"
    chains.append(f"[0:v]{sc}[b]")
    for k, (a, b, src, ss, (x, y, w, h), hdr) in enumerate(v["cuts"], 1):
        f = tmp / f"cut{k}.mp4"; s = base if src == "SELF" else src
        vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,fps=30" + ("," + TM if hdr else ",format=yuv420p")
        if not f.exists(): run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", f"{b - a:.3f}", "-i", s, "-vf", vf, "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(f)])
        inputs += ["-i", str(f)]
        chains.append(f"[{k}:v]setpts=PTS-STARTPTS+{a}/TB[c{k}]"); chains.append(f"[{last}][c{k}]overlay=enable='between(t,{a},{b})':eof_action=pass[o{k}]"); last = f"o{k}"
    ev = []
    for a, b, text in v["caps"]:
        t = text.replace("[", GOLD).replace("]", WH)
        ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{{\\an5\\pos(540,{v['y']})\\fnMontserrat Bold\\fs66\\bord3\\3c&H202020&\\3a&H30&\\shad3\\4c&H000000&\\4a&H60&\\blur0.8\\fad(120,80)}}{t}")
    ass = W / f"{name.replace(' ', '_')}.ass"; ass.write_text(HDR + "\n".join(ev) + "\n", encoding="utf-8")
    if not clean: chains.append(f"[{last}]ass={ass.name}:fontsdir=fonts[v]"); last = "v"
    else: chains.append(f"[{last}]scale=540:960[v]"); last = "v"
    out = (W / f"_clean_{name.replace(' ', '_')}.mp4") if clean else OUT / f"{name} - b-roll edit.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(chains), "-map", "[v]", "-map", "0:a", "-c:a", "copy",
           "-c:v", "libx264", "-preset", "veryfast" if clean else "medium", "-crf", "30" if clean else "18", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", str(out)]
    run(cmd) if not clean else subprocess.run(cmd, cwd=W, capture_output=True)
    return out
if __name__ == "__main__":
    n = sys.argv[1]; c = len(sys.argv) > 2 and sys.argv[2] == "clean"
    os.chdir(W); print("wrote", build(n, c), flush=True)
