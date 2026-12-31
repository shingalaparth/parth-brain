import sys, json, subprocess, cv2, numpy as np
from google.protobuf import symbol_database, message_factory
symbol_database.SymbolDatabase.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)
import mediapipe as mp
SRC = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3\IMG_3457.MOV"
det = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=.4)
mesh = mp.solutions.face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, refine_landmarks=True, min_detection_confidence=.3)
# decode to 1080x1920 raw at 60 fps through ffmpeg (HEVC 4K -> smaller)
W, H, FPS = 1080, 1920, 60
p = subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-vf",f"fps={FPS},scale={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
n = 0; ts = []; vals = []; boxes = []
while True:
    raw = p.stdout.read(W*H*3)
    if len(raw) < W*H*3: break
    f = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    d = det.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).detections
    val = np.nan
    if d:
        bb = d[0].location_data.relative_bounding_box
        x0, y0 = max(int((bb.xmin - .3*bb.width)*W), 0), max(int((bb.ymin - .3*bb.height)*H), 0)
        x1, y1 = min(int((bb.xmin + 1.3*bb.width)*W), W), min(int((bb.ymin + 1.4*bb.height)*H), H)
        crop = cv2.resize(f[y0:y1, x0:x1], (480, int(480*(y1-y0)/(x1-x0))), interpolation=cv2.INTER_CUBIC)
        r = mesh.process(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))
        if r.multi_face_landmarks:
            pt = r.multi_face_landmarks[0].landmark; h, w = crop.shape[:2]
            q = lambda i: np.array([pt[i].x*w, pt[i].y*h])
            val = float(np.linalg.norm(q(13)-q(14)) / np.linalg.norm(q(61)-q(291)))
        boxes.append((x0, y0, x1, y1))
    ts.append(n/FPS); vals.append(val); n += 1
print("frames", n, "faces", int(np.sum(~np.isnan(vals))), "box", boxes[0] if boxes else None)
json.dump({"t": ts, "v": [None if np.isnan(x) else x for x in vals], "boxes": boxes}, open(sys.argv[1] + "/mouth.json", "w"))
v = np.array(vals)
for i in range(0, n, 6):
    seg = v[i:i+6]; print(f"{i/FPS:4.2f}s {np.nanmean(seg) if np.any(~np.isnan(seg)) else float('nan'):.3f}", end=" | ")
print()
