"""Put the real logo (circle) on a finished ad, with the brand name under it.
python add_logo.py IN OUT --logo logo.jpg [--name PARDEWALE] [--at top|top-left|top-right]
  [--size 112] [--color 132,18,40] [--ring] [--fit 1080x1350]
Use --color 255,248,236 --ring on dark pictures."""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps

FONT = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\8 Shared\_mlabs_shared\assets\fonts\Montserrat-Bold.ttf"

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--logo", required=True)
ap.add_argument("--name", default="")
ap.add_argument("--at", choices=["top", "top-left", "top-right"], default="top")
ap.add_argument("--size", type=int, default=112)
ap.add_argument("--color", default="132,18,40")
ap.add_argument("--ring", action="store_true")
ap.add_argument("--fit", default="")
ap.add_argument("--font", default=FONT)
a = ap.parse_args()

im = Image.open(a.src).convert("RGB")
if a.fit:
    w, h = map(int, a.fit.lower().split("x"))
    im = ImageOps.fit(im, (w, h), Image.LANCZOS)
s = a.size
x = {"top": (im.width - s) // 2, "top-left": 36, "top-right": im.width - s - 46}[a.at]
y = 36
d = ImageDraw.Draw(im)
if a.ring:
    d.ellipse([x - 4, y - 4, x + s + 3, y + s + 3], fill=(255, 255, 255))
logo = Image.open(a.logo).convert("RGB").resize((s * 4, s * 4), Image.LANCZOS)
mask = Image.new("L", logo.size, 0)
ImageDraw.Draw(mask).ellipse([8, 8, logo.width - 9, logo.height - 9], fill=255)
logo = logo.convert("RGBA")
logo.putalpha(mask)
logo = logo.resize((s, s), Image.LANCZOS)
im.paste(logo, (x, y), logo)
if a.name:
    f = ImageFont.truetype(a.font, 40)
    gap = 8
    width = sum(d.textlength(c, font=f) for c in a.name) + gap * (len(a.name) - 1)
    cx = min(max(x + s / 2, width / 2 + 30), im.width - width / 2 - 30)
    px = cx - width / 2
    fill = tuple(int(v) for v in a.color.split(","))
    for c in a.name:
        d.text((px, y + s + 52), c, font=f, fill=fill, anchor="ls")
        px += d.textlength(c, font=f) + gap
im.save(a.out, quality=95)
print(a.out, im.size)
