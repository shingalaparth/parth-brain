"""python make.py a21 [a22 ...]        render + mix into ..\4 Final
python make.py --check a21           text-on-face and text-on-text check only
python make.py --stills a21          contact sheet only"""
import subprocess, sys, os
import numpy as np
from PIL import Image
import engine
from engine import BUILD, OUT, JOB, FPS
from specs_en import SPECS

SR = 48000
VOICE = os.path.join(JOB, "3 Voice", "final")
MUSIC = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 4 status girl\music"


def decode(path, args_before=(), af=None):
    cmd = ["ffmpeg", "-v", "error", *args_before, "-i", path]
    if af:
        cmd += ["-af", af]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


def whoosh(dur=0.34):
    n = int(SR * dur)
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(n + 400)
    out = np.zeros(n)
    for k in (8, 16, 32):  # soft low-passed noise, like fabric moving
        out += np.convolve(noise, np.ones(k) / k, "same")[:n]
    x = np.linspace(0, 1, n)
    env = np.sin(np.pi * x) ** 2
    out = out * env
    out /= np.abs(out).max()
    return (out * 0.075).astype(np.float32)[:, None].repeat(2, 1)


def mix(spec):
    total = int(SR * spec["end"])
    out = np.zeros((total, 2), np.float32)
    voice = decode(rf"{VOICE}\{spec['voice']}.mp3", af=f"atempo={spec['tempo']},loudnorm=I=-16:TP=-1.5:LRA=11")
    out[:min(total, len(voice))] += voice[:total]
    name, start = spec["music"]
    mu = decode(rf"{MUSIC}\{name}.mp3", args_before=("-ss", str(start)), af="loudnorm=I=-35:TP=-6:LRA=9")[:total]
    env = np.ones(len(mu), np.float32)
    fi, fo = int(SR * 0.25), int(SR * 1.2)
    env[:fi] = np.linspace(0, 1, fi)
    env[-fo:] = np.linspace(1, 0, fo)
    tail = len(voice) + int(SR * 0.15)
    if tail < len(mu):  # music lifts once the voice has finished
        ramp = np.ones(len(mu) - tail, np.float32) * 2.2
        ramp[:int(SR * 0.4)] = np.linspace(1, 2.2, int(SR * 0.4))[:len(ramp)]
        env[tail:] *= ramp
    out[:len(mu)] += mu * env[:, None]
    w = whoosh()
    for t in spec.get("whoosh", []):
        a = max(0, int(SR * (t - 0.17)))
        out[a:a + len(w)] += w[:max(0, total - a)]
    wav = rf"{BUILD}\{spec['name']}.f32"
    np.clip(out, -1, 1).tofile(wav)
    return wav


def stills(key):
    spec = SPECS[key]()
    ts = []
    for j, (t0, _) in enumerate(spec["shots"]):
        t1 = spec["shots"][j + 1][0] if j + 1 < len(spec["shots"]) else spec["end"]
        ts.append(t0 + (t1 - t0) * 0.6)
    frames = engine.render(spec, stills=ts)
    cols = 6
    sheet = Image.new("RGB", (cols * 370, ((len(frames) + cols - 1) // cols) * 650), (255, 0, 255))
    for i, im in enumerate(frames):
        sheet.paste(im, ((i % cols) * 370, (i // cols) * 650))
    p = rf"{BUILD}\{key}_stills.jpg"
    sheet.save(p, quality=86)
    print(p, len(frames))


def make(key):
    bad = engine.check(SPECS[key]())
    if bad:
        raise SystemExit(f"{key}: text on a face or on other text, move it (caption opt 'y', or the chip / card y):\n  " + "\n  ".join(bad))
    spec = SPECS[key]()
    silent = engine.render(spec)
    wav = mix(spec)
    final = rf"{OUT}\{spec['name']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-ar", str(SR), "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", final], check=True)
    os.remove(silent)
    os.remove(wav)
    print("DONE", final, flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--check":
        for k in args[1:]:
            bad = engine.check(SPECS[k]())
            print(k, "OK, no text on a face or on text" if not bad else "\n  " + "\n  ".join(bad))
    elif args and args[0] == "--stills":
        for k in args[1:]:
            stills(k)
    else:
        for k in args:
            make(k)
