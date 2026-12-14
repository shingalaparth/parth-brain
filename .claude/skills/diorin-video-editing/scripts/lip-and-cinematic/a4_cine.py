"""Cinematic cut of the cafe video (Parth 2026-12-12): voice = Geet, caption style from instagram Dd65SSqz9o3 (small tight
lowercase sans, one colour per speaker, italic for the inner voice), soft word-by-word reveal, a film title to open, and two
versions: with the film colour of instagram DdWeVl1tn9m ("CC") and without. Captions sit at the top, off faces.

`python a4_cine.py stills`  -> a sheet of check frames       `python a4_cine.py`  -> both finals
Needs: voice/ai_tracks/cafe_fitted.wav (a4_fit2.py), projects/v2/out/mix.wav (a4_mix.py v2 fit), _work/cine.cube (a4_grade.py)."""
import json, subprocess, sys, shutil
from pathlib import Path
import a4_fit2 as f
from a4_friend import CUT_A, CUT_B

sys.stdout.reconfigure(encoding="utf-8")
A4 = Path(__file__).resolve().parent.parent; W = A4 / "_work"
RAW = A4 / "Raw/friend grp.mp4"
OLD = W / "cafe_previous.mp4"                    # copy of the last delivered cafe video: its end card is reused
FINAL = A4 / "FINAL"
END_AT, TOTAL = 37.633, 40.333
JEWEL_WORDS = [3.20, 3.36, 3.64, 3.92, 4.32, 4.48, 4.64, 4.933]       # word starts in the re-made phrase
CUT1, IN1_Y = 4.133, 738                         # first cut of the clip; thought line height on the wide shot (above the heads)

# colours are BGR in ASS
HER, FRIEND = "&H002EC2E9", "&H00E2ECF2"
Y = 244                                          # caption height: above her head and sunglasses in every frame (a4_overlap.py)


def stamp(t):
    cs = int(round(max(t, 0) * 100))
    return "%d:%02d:%02d.%02d" % (cs // 360000, cs // 6000 % 60, cs // 100 % 60, cs % 100)


def word_times():
    """the approved caption times (saved by a4_smooth.py snapshot); the new voices are fitted to these same moments"""
    return {n: v["words"] for n, v in json.loads((A4 / "voice/ai_tracks/timing_approved.json").read_text(encoding="utf-8")).items()}


# (line key, first word index, caption text, style) ; "/" = new row ; each token takes the next word time
CAPS = [
    ("IN1", 0, "faltu mein show-off karegi…", "Inner"),
    ("IN1", 4, "poochhu ya nahi?", "Inner"),
    ("L1", 0, "aur bata, kaisa chal raha hai?", "Her"),
    ("R1", 0, "badhiya, badhiya yaar!", "Friend"),
    ("L0b", 0, "zara dikha toh!", "Friend"),
    ("L2", 0, "asli gold ka hai kya?", "Friend"),
    ("L3", 0, "mujhe laga hi tha ki sabko lagega / ye gold ka hai,", "Her"),
    ("L3", 11, "par ye gold ka nahi hai.", "Her"),
    ("IN2", 0, "mujhe toh pata hi hai,", "Inner"),
    ("IN2", 5, "tu gold le sake, / aisa ho hi nahi sakta.", "Inner"),
    ("L4", 0, "waise ye kitne ka hai?", "Friend"),
    ("L5", 0, "arre! price kaun dekhta hai?", "Her"),
    ("L5", 5, "woh toh offer mein tha, / toh le liya.", "Her"),
    ("IN3", 0, "waise bhi offer ke bina, / tu leti hi kahan hai kuch.", "Inner"),
    ("L6", 0, "accha? kya offer tha vaise?", "Friend"),
    ("L7", 0, "diorin ka offer bhi hai,", "Her"),
    ("L7", 5, "build your box ka,", "Her"),
    ("L7", 9, "jo aap log do se paanch jewellery / add kar sakte ho,", "Her"),
    ("L7", 20, "wo bhi discount ke saath.", "Her"),
    ("L7", 25, "tu bhi le le!", "Her"),
]


def events(T):
    ev, starts = [], [T[k][i] for k, i, _t, _s in CAPS]
    for n, (key, i0, text, style) in enumerate(CAPS):
        rows = [r.split() for r in text.split(" / ")]
        count = sum(len(r) for r in rows)
        times = T[key][i0:i0 + count]
        assert len(times) == count, (key, i0, text, len(times), count)
        a = starts[n] - .10
        b = min(starts[n + 1] - .12 if n + 1 < len(CAPS) else END_AT - .05, times[-1] + 1.3)
        if key == "IN1": b = min(b, CUT1 - .03)
        for layer, shadow in ((0, True), (1, False)):
            k, out = 0, []
            for r in rows:
                parts = []
                for w in r:
                    t0 = int(max(0, times[k] - a - .06) * 1000); k += 1
                    if shadow:
                        parts.append("{\\alpha&HFF&\\t(%d,%d,\\alpha&H20&)}%s" % (t0, t0 + 200, w))
                    else:
                        parts.append("{\\alpha&HFF&\\blur5\\t(%d,%d,\\alpha&H00&\\blur0.6)}%s" % (t0, t0 + 200, w))
                out.append(" ".join(parts))
            body = "\\N".join(out)
            tag = "{\\an5\\pos(540,%d)\\fad(0,150)%s}" % (Y if not (key == "IN1") else IN1_Y, "\\bord5\\blur12\\1c&H000000&\\3c&H000000&" if shadow else "")
            ev.append("Dialogue: %d,%s,%s,%s,,0,0,0,,%s%s" % (layer, stamp(a), stamp(b), style, tag, body))
    return ev


def title():
    """opening film poster (Parth's reference: tall yellow condensed serif, small spaced name above): "diorin / That one show-off girl".
    Stays inside the wide shot, above the heads; no sliding bars."""
    ev = []
    rows = (("Brand", 252, "DIORIN", .05), ("Title", 392, "THAT ONE", .12), ("Title", 585, "SHOW-OFF GIRL", .22))
    for style, y, text, t0 in rows:
        for layer, sh in ((2, True), (3, False)):
            look = "\\bord6\\1c&H000000&\\3c&H000000&\\alpha&H58&\\blur18" if sh else "\\blur12\\t(0,550,\\blur0.5)"
            ev.append("Dialogue: %d,%s,%s,%s,,0,0,0,,{\\an5\\move(540,%d,540,%d,0,900)\\fad(260,120)%s}%s"
                      % (layer, stamp(t0), stamp(CUT1 - .03), style, y + 26, y, look, text))
    return ev


def ass():
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Her,Inter 28pt,66,%(her)s,%(her)s,%(her)s,&H00000000,0,0,0,0,100,100,-1.8,0,1,0.8,0,5,20,20,20,1
Style: Friend,Inter 28pt,66,%(fr)s,%(fr)s,%(fr)s,&H00000000,0,0,0,0,100,100,-1.8,0,1,0.8,0,5,20,20,20,1
Style: Inner,Inter 18pt,63,%(fr)s,%(fr)s,%(fr)s,&H00000000,0,-1,0,0,100,100,-1.6,0,1,0.5,0,5,20,20,20,1
Style: Title,Bodoni MT Condensed,214,&H0030D6F6,&H0030D6F6,&H0030D6F6,&H00000000,-1,0,0,0,100,132,0,0,1,0,0,5,10,10,20,1
Style: Brand,Inter 28pt,42,&H0030D6F6,&H0030D6F6,&H0030D6F6,&H00000000,0,0,0,0,100,100,24,0,1,0.9,0,5,10,10,20,1
Style: Small,Inter 28pt,34,%(fr)s,%(fr)s,%(fr)s,&H00000000,0,0,0,0,100,100,9,0,1,0.4,0,5,20,20,20,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" % dict(her=HER, fr=FRIEND)
    T = word_times()
    (W / "cine_words.json").write_text(json.dumps(T, indent=1), encoding="utf-8")
    (W / "caps.ass").write_text(head + "\n".join(title() + events(T)) + "\n", encoding="utf-8")


def run(args):
    subprocess.run(args, check=True, cwd=W)


def chain(cc):
    look = ",lut3d=cine.cube,vignette=PI/7.5,noise=alls=3:allf=t" if cc else ""
    return (f"[0:v]fps=30,trim=0:{END_AT},setpts=PTS-STARTPTS{look},format=yuv420p[a];"
            f"[1:v]fps=30,trim={END_AT}:{TOTAL},setpts=PTS-STARTPTS,format=yuv420p[b];"
            "[a][b]concat=n=2:v=1:a=0[c];movie=scrim.png[sc];"
            f"[c][sc]overlay=0:0:enable='lt(t\\,{CUT1})',ass=caps.ass:fontsdir=fonts,split[p][q];[p]trim=0:{CUT_A:.5f},setpts=PTS-STARTPTS[h];"
            f"[q]trim={CUT_B:.5f}:{TOTAL},setpts=PTS-STARTPTS[t];[h][t]concat=n=2:v=1:a=0[v]")


def loudnorm(wav):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    return ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
            % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"]))


def main():
    if not OLD.exists():
        shutil.copy(FINAL / "Avatar 4 - Friend Meet Cafe.mp4", OLD)
    ass()
    if sys.argv[1:] == ["stills"]:
        times = [1.2, 3.0, 5.2, 9.0, 12.6, 14.6, 17.8, 22.9, 24.4, 29.6, 33.9, 37.2]
        for cc in (True, False):
            sel = "+".join("eq(n\\,%d)" % int(t * 30) for t in times)
            run(["ffmpeg", "-v", "error", "-y", "-i", str(RAW), "-i", str(OLD), "-filter_complex",
                 chain(cc) + f";[v]select='{sel}',scale=360:640,tile=6x2[s]", "-map", "[s]", "-frames:v", "1", "-fps_mode", "vfr",
                 f"stills_{'cc' if cc else 'plain'}.jpg"])
        return
    mix = A4 / "projects/v2/out/mix.wav"; ln = loudnorm(mix)
    for cc, name in ((True, "Diorin - Show-off Girl - 1 Cafe (cinematic).mp4"), (False, "Diorin - Show-off Girl - 1 Cafe (natural).mp4")):
        if "cc" in sys.argv[1:] and not cc: continue
        out = FINAL / name
        run(["ffmpeg", "-v", "error", "-y", "-i", str(RAW), "-i", str(OLD), "-i", str(mix), "-filter_complex", chain(cc) + f";[2:a]{ln}[au]",
             "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", "%.3f" % (TOTAL - (CUT_B - CUT_A)), "-movflags", "+faststart", str(out)])
        print("wrote", out.name, out.stat().st_size // 1_000_000, "MB", flush=True)


if __name__ == "__main__":
    main()
