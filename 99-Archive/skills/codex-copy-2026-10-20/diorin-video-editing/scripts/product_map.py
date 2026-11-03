#!/usr/bin/env python3
"""Shot cuts + product map for a raw Diorin clip.

Prints the cut times and the duration, then writes <out>/product-map.png: one frame per shot
(at the shot's midpoint) with 100px gridlines (red every 500px). Read the PNG and write down,
per shot, the y-range the jewellery occupies. Captions then go only in the empty bands.

Usage: python3 -I product_map.py <raw.mp4> <out_dir> [scene_threshold=0.25]
"""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def cuts(video, thr):
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", video, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    return [round(float(t), 3) for t in re.findall(r"pts_time:([0-9.]+)", log)]


def duration(video):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
        capture_output=True, text=True,
    ).stdout
    return float(out.strip())


def shots(cut_times, dur):
    edges = [0.0] + cut_times + [dur]
    return [(edges[i], edges[i + 1]) for i in range(len(edges) - 1)]


def main():
    video, out = sys.argv[1], Path(sys.argv[2])
    thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
    out.mkdir(parents=True, exist_ok=True)
    dur = duration(video)
    sh = shots(cuts(video, thr), dur)
    tiles = []
    for i, (a, b) in enumerate(sh):
        mid = (a + b) / 2
        f = out / f"shot{i + 1}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{mid:.3f}", "-i", video, "-frames:v", "1", str(f)], check=True)
        im = Image.open(f).convert("RGB")
        w, h = im.size
        d = ImageDraw.Draw(im)
        for y in range(100, h, 100):
            d.line([(0, y), (w, y)], fill=(255, 0, 0) if y % 500 == 0 else (255, 255, 0), width=3)
            d.text((6, y - 28), str(y), fill=(255, 255, 0))
        d.text((6, 6), f"shot {i + 1}: {a:.2f}-{b:.2f}s", fill=(255, 255, 255))
        tiles.append(im.resize((w * 400 // h, 400)))
        print(f"shot {i + 1}: {a:.2f}–{b:.2f}s ({b - a:.2f}s)")
    sheet = Image.new("RGB", (sum(t.width for t in tiles), 400))
    x = 0
    for t in tiles:
        sheet.paste(t, (x, 0))
        x += t.width
    sheet.save(out / "product-map.png")
    print(f"duration {dur:.3f}s · cuts {[round(b, 2) for _, b in sh[:-1]]} · sheet {out / 'product-map.png'}")


if __name__ == "__main__":
    assert shots([2.0], 5.0) == [(0.0, 2.0), (2.0, 5.0)]
    main()
