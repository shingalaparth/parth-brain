"""QA contact sheets of a rendered video: 3 frames per second with the time burned in, 8 per row.
usage: python qa_sheet.py <video.mp4> [out-prefix] [fps=3]
Writes <prefix>_1.jpg, <prefix>_2.jpg ... (each <= 6 rows). Look at them with the Read tool: text on the jewellery, text on eyes,
foreign faces, cut-off text, caption vs end-card price.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main():
    v = Path(sys.argv[1])
    pre = Path(sys.argv[2]) if len(sys.argv) > 2 else v.with_suffix("")
    fps = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
    W, H, cols, rows = 200, 356, 8, 6
    with tempfile.TemporaryDirectory(dir="E:/") as td:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vf", f"fps={fps},scale={W}:{H}", "-q:v", "3", f"{td}/f_%04d.jpg"], check=True)
        fr = sorted(Path(td).glob("f_*.jpg"))
        try:
            fn = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
        except OSError:
            fn = ImageFont.load_default()
        per = cols * rows
        for k in range(0, len(fr), per):
            grp = fr[k:k + per]
            n = len(grp)
            sheet = Image.new("RGB", (cols * W, ((n + cols - 1) // cols) * H), (20, 20, 20))
            d = ImageDraw.Draw(sheet)
            for i, f in enumerate(grp):
                x, y = (i % cols) * W, (i // cols) * H
                sheet.paste(Image.open(f), (x, y))
                t = (k + i) / fps
                d.rectangle([x, y, x + 62, y + 24], fill=(0, 0, 0))
                d.text((x + 4, y + 2), f"{t:.1f}s", fill=(255, 255, 0), font=fn)
            out = Path(f"{pre}_{k // per + 1}.jpg")
            sheet.save(out, quality=84)
            print(out)


if __name__ == "__main__":
    main()
