#!/usr/bin/env python3
"""Append the common brand end card to a HyperFrames ad project (idempotent).

Adds, right after the raw footage ends (at D = raw clip length):
  - assets/endcard-sanskruti.mp4  (2.1s "संस्कृति BY DIORIN" card, muted) on track 0
  - assets/whoosh.wav              (0.8s whoosh, peak lands on the cut) on track 5
  - #endcard-flash                 (white flash 0.12s in / 0.25s out across the cut)
Root data-duration becomes D + 2.1 (raw length itself never changes).

Usage: python3 -I add_endcard.py <project_dir> <common_dir>
  common_dir holds endcard-sanskruti.mp4 and whoosh.wav (~/Downloads/Mangasutra Edit/_common).
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

CARD = 2.1
FILES = ("endcard-sanskruti.mp4", "whoosh.wav")


def fmt(x):
    # whole 30fps frame, truncated to 3 decimals so the renderer never rounds up an extra frame
    f = round(x * 30)
    return f"{int(f / 30 * 1000) / 1000:.3f}".rstrip("0").rstrip(".")


def patch(html, d):
    root = re.search(r'<div[^>]*data-composition-id="main"[^>]*>', html).group(0)
    html = html.replace(root, re.sub(r'data-duration="[0-9.]+"', f'data-duration="{fmt(d + CARD)}"', root), 1)
    if "</video>" in html:
        raw_end = html.index("</video>") + len("</video>")  # first <video> = the raw footage
    else:  # product creative with no footage: put the card right inside the root, after its opening tag
        raw_end = re.search(r'<div[^>]*data-composition-id="main"[^>]*>', html).end()
    block = f"""
      <!-- brand end card (common to every edit): white flash + whoosh on the cut -->
      <video id="endcard" class="clip" src="assets/endcard-sanskruti.mp4" muted playsinline data-start="{fmt(d)}" data-duration="{CARD}" data-track-index="0"></video>
      <audio id="sfx-whoosh" src="assets/whoosh.wav" data-start="{fmt(d - 0.35)}" data-duration="0.8" data-track-index="5" data-volume="0.8"></audio>
      <div id="endcard-flash"></div>"""
    html = html[:raw_end] + block + html[raw_end:]
    css = """      /* end card sits above every overlay (scrim, captions) */
      #endcard {
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        z-index: 30;
      }
      #endcard-flash {
        position: absolute;
        inset: 0;
        background: #fff;
        opacity: 0;
        pointer-events: none;
        z-index: 31;
      }
    </style>"""
    html = html.replace("    </style>", css, 1)
    flash = lambda v: (f"""{v}.fromTo("#endcard-flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, ease: "power1.in" }}, {fmt(d - 0.12)});
      {v}.to("#endcard-flash", {{ opacity: 0, duration: 0.25, ease: "power2.out" }}, {fmt(d)});
      """)
    inline = 'window.__timelines["main"] = gsap.timeline({ paused: true });'
    if inline in html:  # template form
        return html.replace(inline, "const tl = gsap.timeline({ paused: true });\n      " + flash("tl") + 'window.__timelines["main"] = tl;', 1)
    m = re.search(r'window\.__timelines\["main"\]\s*=\s*([A-Za-z_$][\w$]*)\s*;', html)  # agent form: named timeline variable
    assert m, "main timeline registration not found"
    return html[:m.start()] + flash(m.group(1)) + html[m.start():]


def main():
    proj, common = Path(sys.argv[1]), Path(sys.argv[2])
    idx = proj / "index.html"
    html = idx.read_text()
    if 'id="endcard"' in html:
        print(f"{proj.name}: end card already present, skipped")
        return
    root = re.search(r'<div[^>]*data-composition-id="main"[^>]*>', html).group(0)
    d = float(re.search(r'data-duration="([0-9.]+)"', root).group(1))
    for f in FILES:
        dst = proj / "assets" / f
        if not dst.exists():
            subprocess.run(["cp", "-c", str(common / f), str(dst)], check=False) if sys.platform == "darwin" else None
            if not dst.exists():
                shutil.copy2(common / f, dst)
    idx.write_text(patch(html, d))
    print(f"{proj.name}: raw {fmt(d)}s + card {CARD}s = {fmt(d + CARD)}s")


if __name__ == "__main__":
    sample = '<style>\n    </style><div id="root" data-composition-id="main" data-duration="10.6"><video src="a"></video></div><script>window.__timelines["main"] = gsap.timeline({ paused: true });</script>'
    out = patch(sample, 10.6)
    assert 'data-duration="12.7"' in out and 'data-start="10.6"' in out and 'data-start="10.266"' in out and "z-index: 30" in out, out
    named = patch(sample.replace('window.__timelines["main"] = gsap.timeline({ paused: true });', 'const t2 = gsap.timeline({ paused: true }); window.__timelines["main"] = t2;'), 10.6)
    assert 't2.fromTo("#endcard-flash"' in named, named
    nofoot = patch(sample.replace('<video src="a"></video>', '<div class="clip"></div>'), 10.6)
    assert 'id="endcard"' in nofoot and 'data-duration="12.7"' in nofoot, nofoot
    main()
