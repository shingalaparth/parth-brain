"""Crop + resize the website's bee mascots for a reel: python prepare_bees.py <project>/public/bees
Source: E:\Business\1 Mehul_labs\Labs\asset\individual-bees (the PNGs used on mlabsgrowth.com, transparent).
Output names: marketing (megaphone), seo (magnifier), social (tablet), shopify (bag + gift), calling (headset),
queen (crown + book = Brand Brain), throne (queen on a flower: end cards). 720 px on the long side.
"""
import sys
from pathlib import Path

from PIL import Image

SRC = Path(r"E:\Business\1 Mehul_labs\Labs\asset\individual-bees")
NAMES = {"01-marketing-brain-no-name.png": "marketing", "02-seo-automation-no-name.png": "seo", "03-social-media-analyser-no-name.png": "social",
         "04-shopify-sales-agent-no-name.png": "shopify", "05-calling-agent-no-name.png": "calling", "06-brand-second-brain-no-name.png": "queen",
         "queen-flower-throne-v1.png": "throne"}
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for src, name in NAMES.items():
    im = Image.open(SRC / src).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
    s = 720 / max(im.size)
    im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS).save(out / f"{name}.png", optimize=True)
    print(name, im.size)
