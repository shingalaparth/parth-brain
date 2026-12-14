"""Mouth opening per frame for one or two faces (mediapipe with the protobuf-6 patch). usage: python a4_mouth.py <video> <out.json> [faces=2]
output: [[t, [[x_centre_of_face, mouth_open_ratio], ...]], ...] every frame."""
import json, sys
import cv2, numpy as np
from google.protobuf import symbol_database, message_factory
symbol_database.SymbolDatabase.GetPrototype = lambda self, d: message_factory.GetMessageClass(d)
import mediapipe as mp
v, out = sys.argv[1], sys.argv[2]; nf = int(sys.argv[3]) if len(sys.argv) > 3 else 2
fm = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True, max_num_faces=nf, min_detection_confidence=.4)
cap = cv2.VideoCapture(v); res = []; n = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    r = fm.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); vals = []
    if r.multi_face_landmarks:
        for fl in r.multi_face_landmarks:
            l = fl.landmark; d = lambda a, b: np.hypot((l[a].x - l[b].x) * 9, (l[a].y - l[b].y) * 16)
            vals.append([round(float(np.mean([p.x for p in l])), 3), round(float(d(13, 14) / d(10, 152)), 4)])
    res.append([round(n / 30, 3), vals]); n += 1
json.dump(res, open(out, "w"))
print(v, n, "frames, faces seen in", sum(1 for _, x in res if x))
