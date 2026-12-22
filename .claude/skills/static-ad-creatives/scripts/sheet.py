"""Numbered contact sheet of images: references to pick from, or an ad beside product photos.
python sheet.py OUT.jpg [--cols 3] [--cell 540] [--labels "a|b|c"] IMG [IMG ...]"""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("images", nargs="+")
ap.add_argument("--cols", type=int, default=3)
ap.add_argument("--cell", type=int, default=540)
ap.add_argument("--labels", default="")
a = ap.parse_args()

labels = a.labels.split("|") if a.labels else []
font = ImageFont.truetype("arialbd.ttf", max(20, a.cell // 18))
h = int(a.cell * 1.28)
rows = (len(a.images) + a.cols - 1) // a.cols
sheet = Image.new("RGB", (a.cols * (a.cell + 12), rows * (h + 12)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for i, path in enumerate(a.images):
    x, y = (i % a.cols) * (a.cell + 12), (i // a.cols) * (h + 12)
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    im.thumbnail((a.cell, h - a.cell // 8), Image.LANCZOS)
    sheet.paste(im, (x, y + a.cell // 8))
    text = f"{i + 1}" + (f"  {labels[i]}" if i < len(labels) else "")
    box = d.textbbox((x + 8, y + 4), text, font=font)
    d.rectangle([box[0] - 8, box[1] - 4, box[2] + 8, box[3] + 4], fill=(0, 0, 0))
    d.text((x + 8, y + 4), text, font=font, fill=(255, 235, 0))
sheet.save(a.out, quality=90)
print(a.out, sheet.size)
