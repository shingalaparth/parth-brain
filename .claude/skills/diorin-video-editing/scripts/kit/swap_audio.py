"""A change in sound only never needs a render: keep the picture, put the new mix on it, -14 LUFS (two passes).
python swap_audio.py <video.mp4> <mix.wav> [out.mp4]      without out.mp4 the video is replaced"""
import json, subprocess, sys
from pathlib import Path


def loudnorm(wav):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    j = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    return ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
            % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"]))


if __name__ == "__main__":
    video, wav = Path(sys.argv[1]), Path(sys.argv[2])
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else video
    tmp = out.with_name("_tmp_" + out.name)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", loudnorm(wav), "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(out)
    print("sound swapped ->", out)
