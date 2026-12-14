"""Step 1 for any new footage: what is in every clip, so nothing has to be watched or guessed twice.
python intake.py <job folder> <video file or folder> [...]
Writes <job>/analysis/INTAKE.md (length, size, HDR, real frame rate, what is said, with times) and one frame strip per clip."""
import json, subprocess, sys
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EXT = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}


def run(*a):
    return subprocess.run(a, capture_output=True, check=True).stdout


def probe(f):
    j = json.loads(run("ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(f)))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = next((d.get("rotation", 0) for d in v.get("side_data_list", []) if "rotation" in d), 0)
    w, h = v["width"], v["height"]
    if abs(int(rot)) == 90: w, h = h, w
    num, den = map(int, v["avg_frame_rate"].split("/"))
    return {"sec": float(j["format"]["duration"]), "w": w, "h": h, "fps": num / max(den, 1),
            "hdr": v.get("color_transfer") in ("arib-std-b67", "smpte2084"), "audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def real_fps(f, fps):
    """the header can lie: count frames that really change in the first 3 s"""
    raw = run("ffmpeg", "-v", "error", "-t", "3", "-i", str(f), "-vf", "scale=160:284,format=gray", "-f", "rawvideo", "-")
    a = np.frombuffer(raw, np.uint8).reshape(-1, 284, 160).astype("int16")
    if len(a) < 2: return fps
    changed = (np.abs(np.diff(a, axis=0)).mean((1, 2)) > .35).mean()
    return fps * changed


def main():
    job = Path(sys.argv[1]); out = job / "analysis"; out.mkdir(parents=True, exist_ok=True)
    files = []
    for a in map(Path, sys.argv[2:]):
        files += sorted(p for p in a.rglob("*") if p.suffix.lower() in EXT) if a.is_dir() else [a]
    model = None
    index, speech = [], {}
    rows = ["# Footage intake", ""]
    for i, f in enumerate(files):
        p = probe(f); r = real_fps(f, p["fps"]); tag = f"{i + 1:03d}_{f.stem[:40]}"
        run("ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", f"fps={8 / max(p['sec'], .1):.4f},scale=180:-2,tile=8x1",
            "-frames:v", "1", str(out / f"{tag}.jpg"))
        rows.append(f"## {tag}\n`{f}`\n\n{p['sec']:.1f} s, {p['w']}x{p['h']}, {p['fps']:.0f} fps"
                    + (f" (only {r:.0f} really change: check before slowing)" if r < .75 * p["fps"] else "")
                    + (", HDR (tone-map)" if p["hdr"] else "") + f", strip `{tag}.jpg`")
        index.append({"file": f.name, "path": str(f.resolve()), "duration_s": round(p["sec"], 2), "display_w": p["w"], "display_h": p["h"], "hdr": p["hdr"]})
        if p["audio"]:
            if model is None:
                from faster_whisper import WhisperModel
                model = WhisperModel("small", device="cpu", compute_type="int8", download_root=r"D:\AI-Storage\huggingface\hub")
            segs, _ = model.transcribe(str(f), vad_filter=True, word_timestamps=True, condition_on_previous_text=False)
            segs = list(segs)
            speech[f.stem] = {"windows": [[round(max(s.start - .2, 0), 2), round(s.end + .2, 2)] for s in segs]}
            (out / f"{tag}.words.json").write_text(json.dumps([[w.start, w.end, w.word.strip()] for s in segs for w in s.words],
                                                               ensure_ascii=False), encoding="utf-8")
            rows += [f"- {s.start:.1f}-{s.end:.1f} said: {s.text.strip()}" for s in segs] or ["- no speech"]
        rows.append("")
        print("done", tag, flush=True)
    (out / "probe.json").write_text(json.dumps(index, indent=1), encoding="utf-8")          # the avatar kit reads clips as "job:<name>"
    (out / "speech.json").write_text(json.dumps(speech), encoding="utf-8")
    (out / "INTAKE.md").write_text("\n".join(rows), encoding="utf-8")
    print(len(files), "clips ->", out / "INTAKE.md")


if __name__ == "__main__":
    main()
