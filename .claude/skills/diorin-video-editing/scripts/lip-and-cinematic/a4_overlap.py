"""Every frame: does any caption or title pixel sit on a person? Text mask = the .ass rendered on black; people = mediapipe
selfie segmentation + face boxes grown for hair and sunglasses. `python a4_overlap.py`"""
import subprocess, sys
from pathlib import Path
import numpy as np, cv2
from google.protobuf import symbol_database, message_factory
symbol_database.SymbolDatabase.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)
import mediapipe as mp

A4 = Path(__file__).resolve().parent.parent; W = A4 / "_work"
w, h = 540, 960
p = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=black:s=1080x1920:r=30:d=37.633", "-vf",
                      f"ass=caps.ass:fontsdir=fonts,scale={w}:{h},format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, cwd=W)
seg = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
det = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=.4)
c = cv2.VideoCapture(str(A4 / "Raw/friend grp.mp4")); bad = []; n = 0; faces_seen = 0; texted = 0
while True:
    raw = p.stdout.read(w * h); ok, f = c.read()
    if len(raw) < w * h or not ok: break
    text = np.frombuffer(raw, np.uint8).reshape(h, w) > 70
    if text.sum() > 30:
        texted += 1
        rgb = cv2.cvtColor(cv2.resize(f, (w, h)), cv2.COLOR_BGR2RGB)
        face = np.zeros((h, w), bool)
        for d in (det.process(rgb).detections or []):
            b = d.location_data.relative_bounding_box; faces_seen += 1
            x0, y0 = int((b.xmin - .25 * b.width) * w), int((b.ymin - .65 * b.height) * h)
            x1, y1 = int((b.xmin + 1.25 * b.width) * w), int((b.ymin + 1.15 * b.height) * h)
            face[max(y0, 0):max(y1, 0), max(x0, 0):max(x1, 0)] = True
        body = seg.process(rgb).segmentation_mask > .6
        on_face, on_body = (text & face).sum() / text.sum(), (text & body).sum() / text.sum()
        if on_face > .005 or on_body > .06:
            bad.append((n / 30, on_face, on_body))
    n += 1
p.kill()
print("frames checked", n, "| frames with text", texted, "| face detections", faces_seen)
runs = []
for t, a, b in bad:
    if runs and t - runs[-1][1] < .1: runs[-1][1] = t; runs[-1][2] = max(runs[-1][2], a); runs[-1][3] = max(runs[-1][3], b)
    else: runs.append([t, t, a, b])
print("frames with text on a person:", len(bad))
for a, b, f_, bo in runs: print("  %5.2f - %5.2f s   on face %.0f%%  on body %.0f%%" % (a, b, f_ * 100, bo * 100))
