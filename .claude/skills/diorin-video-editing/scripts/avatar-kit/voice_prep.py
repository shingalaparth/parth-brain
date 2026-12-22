"""Voice file -> project: 48 kHz mono wav (leading/trailing silence trimmed) + word timings.

usage: python voice_prep.py <project-dir> <voice.mp3|wav> [script.txt]
writes <project>/source/voice-original.<ext>, <project>/source/voice.wav, <project>/analysis/words.json
Runs faster-whisper with the Hinglish prompt (transcribe_words.py of the MLabs method) — plain `python`, not `python -I`.
"""
import shutil
import subprocess
import sys
from pathlib import Path

TW = r"E:\Business\Brains\Parth_Brain\.claude\skills\mlabs-motion-edit\scripts\transcribe_words.py"


def main():
    proj, voice = Path(sys.argv[1]), Path(sys.argv[2])
    txt = sys.argv[3] if len(sys.argv) > 3 else ""
    for d in ("source", "analysis"):
        (proj / d).mkdir(parents=True, exist_ok=True)
    shutil.copy(voice, proj / "source" / ("voice-original" + voice.suffix))
    raw = proj / "analysis" / "vo48-raw.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(voice), "-ac", "1", "-ar", "48000", str(raw)], check=True)
    out = proj / "source" / "voice.wav"
    af = ("silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.05,"
          "areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.05,areverse")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", af, "-ar", "48000", "-ac", "1", str(out)], check=True)
    if "--no-words" in sys.argv:   # exact word times exist already (ElevenLabs): skip Whisper, it takes minutes and is not used
        print("voice ready (word times from the voice tool)")
        return
    cmd = ["python", TW, str(out), str(proj / "analysis" / "words.json")] + ([txt] if txt else [])
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    (proj / "analysis" / "words.txt").write_text(r.stdout, encoding="utf-8")
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout.strip()
    print("voice ready", dur, "s ->", out)
    print(r.stdout[:600])
    if r.returncode:
        print(r.stderr[-400:])
        sys.exit(1)


if __name__ == "__main__":
    main()
