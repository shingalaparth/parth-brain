"""Square-safe QA: frames from `hyperframes snapshot` -> sheets with the 1:1 box (cyan, y 420-1500),
the 4:5 box (yellow, y 285-1635) and the Reels UI line (red, y 1250) drawn on them.
usage: python square_sheet.py <snapshot dir> <times json id> [scale]"""
import sys, json, re, glob, os
from PIL import Image, ImageDraw, ImageFont
d, vid = sys.argv[1], sys.argv[2]
sc = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
times = json.load(open(os.path.join(os.path.dirname(os.path.dirname(d.rstrip("/\\"))), "square_times.json"), encoding="utf-8"))[vid]["ts"]
files = sorted(glob.glob(os.path.join(d, "frame-*.png")), key=lambda p: int(re.search(r"frame-(\d+)", p).group(1)))
W, H = int(1080 * sc), int(1920 * sc)
try: font = ImageFont.truetype("arial.ttf", 15)
except Exception: font = ImageFont.load_default()
tiles = []
for k, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((W, H))
    dr = ImageDraw.Draw(im)
    y = lambda v: int(v * sc)
    dr.rectangle([1, y(285), W - 2, y(1635)], outline=(255, 220, 0), width=2)
    dr.rectangle([4, y(420), W - 5, y(1500)], outline=(0, 230, 255), width=2)
    dr.line([0, y(1250), W, y(1250)], fill=(255, 40, 40), width=2)
    t = times[k] if k < len(times) else ("?", "?", "")
    lab = f"{k} @{t[0]}s c{t[1]} {t[2][:26]}"
    tile = Image.new("RGB", (W, H + 22), (20, 20, 20)); tile.paste(im, (0, 22))
    ImageDraw.Draw(tile).text((4, 3), lab, fill=(255, 255, 255), font=font)
    tiles.append(tile)
cols, per = 6, 12
for s in range(0, len(tiles), per):
    grp = tiles[s:s + per]; rows = (len(grp) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W + 6), rows * (H + 28)), (0, 0, 0))
    for i, tl in enumerate(grp): sheet.paste(tl, ((i % cols) * (W + 6), (i // cols) * (H + 28)))
    p = os.path.join(d, f"square-{s // per + 1}.jpg"); sheet.save(p, quality=88); print(p)
