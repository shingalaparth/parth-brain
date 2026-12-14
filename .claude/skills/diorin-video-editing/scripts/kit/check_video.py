"""Run on every file before Parth sees it.
python check_video.py <final.mp4> [--max-shot 3] [--captions caps.ass --clean same_video_without_text.mp4 [--fonts dir]]
Prints size, length, loudness, black / frozen / silent stretches, shots longer than the limit, text on a person, and writes
2-frames-per-second sheets next to the file (folder _qa) which must be looked at."""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def err(*a, cwd=None):
    return subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd).stderr


def text_on_person(video, clean, ass, fonts):
    """caption pixels that fall on a face (grown for hair and sunglasses) or a body, frame by frame"""
    import cv2
    from google.protobuf import symbol_database, message_factory
    symbol_database.SymbolDatabase.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)     # mediapipe + protobuf 6
    import mediapipe as mp
    w, h = 540, 960
    vf = f"ass={ass.name}" + (f":fontsdir={fonts}" if fonts else "") + f",scale={w}:{h},format=gray"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=black:s=1080x1920:r=30", "-vf", vf, "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE, cwd=ass.parent)
    seg = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
    det = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=.4)
    c = cv2.VideoCapture(str(clean)); bad = []; n = 0
    while True:
        ok, f = c.read()
        if not ok: break
        raw = p.stdout.read(w * h)
        if len(raw) < w * h: break
        text = np.frombuffer(raw, np.uint8).reshape(h, w) > 70
        if text.sum() > 30:
            rgb = cv2.cvtColor(cv2.resize(f, (w, h)), cv2.COLOR_BGR2RGB); face = np.zeros((h, w), bool)
            for d in (det.process(rgb).detections or []):
                b = d.location_data.relative_bounding_box
                face[max(int((b.ymin - .65 * b.height) * h), 0):max(int((b.ymin + 1.15 * b.height) * h), 0),
                     max(int((b.xmin - .25 * b.width) * w), 0):max(int((b.xmin + 1.25 * b.width) * w), 0)] = True
            body = seg.process(rgb).segmentation_mask > .6
            if (text & face).sum() / text.sum() > .005 or (text & body).sum() / text.sum() > .06: bad.append(n / 30)
        n += 1
    p.kill()
    return bad


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--max-shot", type=float, default=3.0)
    ap.add_argument("--captions"); ap.add_argument("--clean"); ap.add_argument("--fonts")
    a = ap.parse_args(); v = Path(a.video).resolve()
    if not v.exists(): raise SystemExit(f"no such video: {v}  (the render did not finish: read analysis\\render.log)")
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(v)],
                                  capture_output=True, text=True, encoding="utf-8").stdout)
    s = next(x for x in j["streams"] if x["codec_type"] == "video"); dur = float(j["format"]["duration"])
    look = []
    print(f"{v.name}: {s['width']}x{s['height']} {s['r_frame_rate']} {dur:.2f} s")
    if (s["width"], s["height"]) != (1080, 1920): look.append("not 1080x1920")
    e = err("ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-")
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); pk = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    print(f"loudness {I} LUFS, peak {pk} dBFS")
    if not -15.5 <= I <= -12.5 or pk > -.5: look.append("loudness")
    e = err("ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-vf", "blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-60dB:d=0.5",
            "-af", "silencedetect=noise=-45dB:d=1.0", "-f", "null", "-")
    for key, label in (("black_start", "black frames at"), ("freeze_start", "picture frozen from"), ("silence_start", "1 s or more of silence from")):
        for t in re.findall(key + r"[:=]\s*(-?[\d.]+)", e): look.append(f"{label} {float(t):.2f} s")
    e = err("ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-")
    cuts = [0.0] + [float(t) for t in re.findall(r"pts_time:\s*([\d.]+)", e)] + [dur]
    for x, y in zip(cuts, cuts[1:]):
        if y - x > a.max_shot + .1: look.append(f"one shot for {y - x:.1f} s ({x:.1f}-{y:.1f}); an end card may be fine")
    if a.captions and a.clean:
        bad = text_on_person(v, Path(a.clean).resolve(), Path(a.captions).resolve(), a.fonts)
        if bad: look.append(f"text on a person in {len(bad)} frames, first at {bad[0]:.2f} s")
    qa = v.parent / "_qa"; qa.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vf", "fps=2,scale=180:-2,tile=8x4", "-fps_mode", "passthrough",
                    str(qa / (v.stem + "_%02d.jpg"))], check=True)
    print("look at the sheets in", qa)
    print("TO CHECK:" if look else "no automatic problem found (still look at the sheets and listen)")
    for x in look: print("  -", x)


if __name__ == "__main__":
    main()
