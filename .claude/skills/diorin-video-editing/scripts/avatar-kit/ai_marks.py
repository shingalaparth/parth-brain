"""Maker's marks check (Parth 2026-12-22): the bottom corners of every generated clip a project uses, enlarged. LOOK at the sheet: no star, no "Veo", no logo.
usage: python ai_marks.py "<project folder>" ["<project folder>" ...]   -> D:/hf-tmp/aimarks.jpg   (prefixes checked: ai_, job_ai, flow, veo)"""
import sys, re, io, subprocess, glob
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
jobs = []
for a in sys.argv[1:]:
    for P in map(Path, glob.glob(a)):
        used = sorted(set(re.findall(r'public/clips/((?:ai|job_ai|flow|veo)[^"]*\.mp4)', (P / "index.html").read_text(encoding="utf8"), re.I)))
        jobs += [(P, u) for u in used]
def grab(j):
    P, u = j; f = P / "public" / "clips" / u; out = []
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout or 1)
    for t in (0.05, d / 2, max(d - 0.15, 0)):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(f), "-frames:v", "1", "-vf", "crop=iw:ih*0.22:0:ih*0.78,scale=540:-2", "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "2", "-"], capture_output=True).stdout
        if b:
            im = Image.open(io.BytesIO(b)).convert("RGB"); ImageDraw.Draw(im).text((4, 3), f"{P.name[18:27]} {u[:16]} {t:.1f}s", fill="yellow"); out.append(im)
    return out
with ThreadPoolExecutor(3) as e:
    T = [i for r in e.map(grab, jobs) for i in r]
if not T:
    print("no generated clips used"); sys.exit(0)
c = 3; h = T[0].height; B = Image.new("RGB", (c * 544, -(-len(T) // c) * (h + 4)))
for n, i in enumerate(T):
    B.paste(i, (n % c * 544, n // c * (h + 4)))
B.save("D:/hf-tmp/aimarks.jpg", quality=92); print(len(jobs), "generated clips,", len(T), "tiles ->", "D:/hf-tmp/aimarks.jpg", B.size)
