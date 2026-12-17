"""R4 v2 opening clips: filmed at natural speed (no retiming). Also the brain-graph clip (IMG_3445) per reel.
out2/<r>/hook.mp4, out2/<r>/brain.mp4"""
import os, sys, glob, shutil, subprocess, json
V2 = os.path.dirname(os.path.abspath(__file__))
SP = os.path.dirname(V2)
src = open(os.path.join(SP, "hook.py"), encoding="utf-8").read()
exec(src.split("def build(r):")[0].replace("SP = os.path.dirname(os.path.abspath(__file__))", f"SP = r'{SP}'"))
A2 = r"D:\contain creator\Build with Mehul\Content\A-2\IMG_3445.MOV"
OFF = {int(k): v for k, v in json.load(open(os.path.join(V2, "offsets.json"))).items()}
# (reel time from, clip time from, length)
SEG = {1: [(0.0, OFF[1]["src_a"], 3.15)],
       2: [(0.0, OFF[2]["src_a"], 2.19), (2.19, 4.60, 0.42)],
       3: [(0.0, OFF[3]["src_a"], 3.50)],
       4: [(0.0, OFF[4]["src_a"], 4.09)]}
# punch-ins that change on a spoken word (jump zoom), not a speed change
ZOOM = {1: [(0.0, 1.10, 1.17)], 2: [(0.0, 1.08, 1.15), (2.19, 1.34, 1.37)],
        3: [(0.0, 1.00, 1.04), (1.95, 1.17, 1.21)], 4: [(0.0, 1.02, 1.06), (2.53, 1.20, 1.24)]}
CENTER = {1: (0.50, 0.47), 2: (0.50, 0.42), 3: (0.50, 0.36), 4: (0.50, 0.34)}

def encoder(path):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                             "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart", path],
                            stdin=subprocess.PIPE)

def build(r):
    os.makedirs(f"{SP}/out2/{r}", exist_ok=True)
    out = encoder(f"{SP}/out2/{r}/hook.mp4")
    T = sum(x[2] for x in SEG[r])
    for at, clip_t, length in SEG[r]:
        d = f"{SP}/out2/{r}/src"
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        vf = ("fps=30,scale=1440:-2,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
              "zscale=t=bt709:m=bt709:r=tv,format=yuv444p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{clip_t:.3f}", "-i", os.path.join(A3, f"{r}.MOV"), "-t", f"{length + 0.1:.3f}",
                        "-map", "0:v:0", "-vf", vf, "-q:v", "2", "-pix_fmt", "yuvj444p", f"{d}/%05d.jpg"], check=True)
        files = sorted(glob.glob(d + "/*.jpg"))
        first, last = int(round(at * 30)), int(round((at + length) * 30))
        for i in range(first, last):
            t = i / 30
            z0, z1, z_at = 1.0, 1.0, 0.0
            for za, a, b in ZOOM[r]:
                if t >= za - 1e-6: z_at, z0, z1 = za, a, b
            z = z0 + (z1 - z0) * min(1.0, (t - z_at) / max(0.1, T - z_at))
            img_src = cv2.imread(files[min(i - first, len(files) - 1)])
            img, M = zoom_img(img_src, z, CENTER[r] if not (r == 2 and t >= 2.19) else (0.5, 0.40))
            img = look(img, ev=-0.04, contrast=0.46, lift=0.0, vib=0.36) if r == 4 else look(img)
            if r == 3:
                p0 = M @ np.array([350 * 1440 / 540, 356 * 1440 / 540, 1]); p1 = M @ np.array([500 * 1440 / 540, 470 * 1440 / 540, 1])
                x0, y0 = max(0, int(p0[0])), max(0, int(p0[1])); x1, y1 = min(W, int(p1[0])), min(H, int(p1[1]))
                box = np.zeros((H, W), np.float32); box[y0:y1, x0:x1] = 1; box = cv2.GaussianBlur(box, (0, 0), 4)
                a_ = (box * (1 - person_mask(img)))[..., None]
                small = cv2.GaussianBlur(cv2.resize(cv2.resize(img, (W // 40, H // 40), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 9)
                img = (img * (1 - a_) + small * a_).astype(np.uint8)
            if r == 2 and t < 2.19:
                bg = img.copy(); draw_coins(bg, t + 0.55)
                keep = person_mask(img)[..., None]
                img = (bg * (1 - keep) + img * keep).astype(np.uint8)
            out.stdin.write(img.tobytes())
        shutil.rmtree(d, ignore_errors=True)
    out.stdin.close(); out.wait()
    print(f"reel {r}: opening {T:.2f}s at natural speed")

def brain(r):
    """the brain graph on the office monitor, first ~5 s (no readable names), slowed only if the line is longer"""
    Tm = json.load(open(f"{SP}/out2/{r}/timing.json", encoding="utf-8"))
    B = Tm["beats"]
    if r == 1: a, b = 3.15, B["teams"][0]
    elif r == 2: a, b = B["brain"][0], B["connect"][0]
    elif r == 3: a, b = 3.50, B["uses"][0]
    else: a, b = B["brain"][0], B["only"][0]
    need = b - a + 0.1
    SRC0, SRCLEN = 0.25, 5.1
    speed = min(1.0, SRCLEN / need)
    take = need * speed
    d = f"{SP}/out2/{r}/brain_src"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    vf = (f"setpts=(PTS-STARTPTS)/{speed:.4f},fps=30,scale=1440:-2,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
          "tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv444p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{SRC0}", "-t", f"{take:.3f}", "-i", A2, "-map", "0:v:0", "-vf", vf,
                    "-q:v", "2", "-pix_fmt", "yuvj444p", f"{d}/%05d.jpg"], check=True)
    files = sorted(glob.glob(d + "/*.jpg"))
    out = encoder(f"{SP}/out2/{r}/brain.mp4")
    n = int(round(need * 30))
    for i in range(n):
        u = i / max(1, n - 1)
        img, _ = zoom_img(cv2.imread(files[min(i, len(files) - 1)]), 1.30 + 0.12 * u, (0.45, 0.585))
        img = look(img, ev=0.0, contrast=0.3, lift=0.0, vib=0.45, mid_tint=(0, 0, 0), shadow_tint=(0, 0, 0))
        out.stdin.write(img.tobytes())
    out.stdin.close(); out.wait()
    shutil.rmtree(d, ignore_errors=True)
    print(f"reel {r}: brain clip {need:.2f}s at {speed:.2f}x speed, shown from {a:.2f}")

what = sys.argv[1] if len(sys.argv) > 1 else "all"
for r in [int(x) for x in sys.argv[2:]] or [1, 2, 3, 4]:
    if what in ("all", "hook"): build(r)
    if what in ("all", "brain"): brain(r)
