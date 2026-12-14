"""Replace one sentence of an approved voiceover with a new ElevenLabs take, keep every other second as it was.
Also writes voice/<id>.words.json (old word times outside the cut + the take's exact word times), so the build
uses exact times and never re-guesses them.

usage: python splice_line.py <id> <take.mp3> <take.words.json> <cut_a> <cut_b>
  cut_a / cut_b = seconds inside the silences before and after the old sentence in voice/<id>.mp3
  old voice is kept as voice/_before_splice/<id>.mp3 (and its words as <id>.words-before.json)
Made 2026-12-03 for Married 3 ("1,000+ orders per day")."""
import json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AV = HERE.parent
vid, take, take_words, a, b = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
PAD = 0.30  # silence added before and after the new sentence (old pauses were ~0.36 s and ~0.45 s)

voice = AV / "voice" / f"{vid}.mp3"
keep = AV / "voice" / "_before_splice"; keep.mkdir(exist_ok=True)
if not (keep / f"{vid}.mp3").exists():
    shutil.copy(voice, keep / f"{vid}.mp3")
src = keep / f"{vid}.mp3"
proj_words = None
for p in (AV / "projects").iterdir():
    tl = p / "analysis" / "timeline.json"
    if tl.exists() and json.load(open(tl, encoding="utf-8"))["id"] == vid:
        proj_words = p / "analysis" / "words.json"
if not (keep / f"{vid}.words-before.json").exists():
    shutil.copy(proj_words, keep / f"{vid}.words-before.json")
old_words = json.load(open(keep / f"{vid}.words-before.json", encoding="utf8"))
tw = json.load(open(take_words, encoding="utf8"))

# trim the take's own edge silence, measure how much was cut at the start
tmp = keep / "take_trim.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(take), "-af",
                "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.02,areverse,"
                "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.02,areverse",
                "-ar", "44100", "-ac", "1", str(tmp)], check=True)
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                    capture_output=True, text=True).stdout.strip())
t_len = dur(tmp)
lead_cut = max(0.0, (dur(take) - t_len) - 0.0)  # upper bound; ElevenLabs takes start almost at 0
lead_cut = min(lead_cut, tw[0][0] + 0.05)

# match loudness of the take to the sentence it replaces (RMS in dB)
def rms(f, ss=None, to=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats"] + (["-ss", str(ss), "-to", str(to)] if ss is not None else []) + ["-i", str(f), "-af", "volumedetect", "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True).stderr
    return float(out.split("mean_volume:")[1].split("dB")[0])
gain = rms(src, a, b) - rms(tmp)

out = AV / "voice" / f"{vid}.mp3"
fc = (f"[0:a]atrim=0:{a},asetpts=N/SR/TB[p1];"
      f"[1:a]volume={gain:.2f}dB,adelay={int(PAD * 1000)},apad=pad_dur={PAD}[p2];"
      f"[0:a]atrim={b},asetpts=N/SR/TB[p3];[p1][p2][p3]concat=n=3:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", str(tmp), "-filter_complex", fc, "-map", "[o]",
                "-ar", "44100", "-ac", "1", "-b:a", "192k", str(out)], check=True)

# words: old before a, take shifted, old after b shifted
start_new = a + PAD - lead_cut
new_len = PAD + t_len + PAD
shift_after = (a + new_len) - b
words = [w for w in old_words if w[1] <= a]
words += [[round(s + start_new, 3), round(e + start_new, 3), t] for s, e, t in tw]
words += [[round(w[0] + shift_after, 3), round(w[1] + shift_after, 3), w[2]] for w in old_words if w[0] >= b]
json.dump(words, open(AV / "voice" / f"{vid}.words.json", "w", encoding="utf8"))
print(f"spliced {vid}: cut {a:.2f}-{b:.2f} s, take {t_len:.2f} s at {start_new:.2f} s, gain {gain:+.1f} dB, "
      f"voice now {dur(out):.2f} s (was {dur(src):.2f} s), {len(words)} words")
