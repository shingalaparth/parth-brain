"""Build one Diorin avatar creative (HyperFrames project) from a spec.

usage:
  python build_video.py <spec.json> [--voice <voice file>] [--no-prep] [--no-mix]

What it does (every step is cached, so changing a caption or a cut and re-running takes seconds):
  1. project skeleton in projects/<name>/ (kit, fonts, gsap, hyperframes.json) — refreshed from _diorin_shared
  2. --voice: voice -> source/voice.wav + analysis/words.json (voice_prep.py)
  3. aligns the caption chunks to the real word times (align.py) -> cut times follow the voice
  4. preps each shot (trim + HDR->SDR + 1080x1920 + slow-mo) into public/clips/, cached by (clip, window, speed, crop)
  5. writes index.html (paused GSAP timeline) and analysis/timeline.json
  6. mix: voice + music + light SFX -> public/audio/mix.wav
then:  bash render.sh <project>   (check + render + loudnorm -> FINAL)

Spec: see specs/README.md. Clip refs: "t5:IMG_3218" (track 5 avatars), "6th:IMG_2013" (6th shoot hands/mangalsutra).
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AV = HERE.parent
# "Ai edits" is the folder that holds "8 Shared"; a job made elsewhere still finds the shared index and music
AE = next((d for d in AV.parents if (d / "8 Shared").is_dir()),
          Path(r"D:\Exported video from capcut\1 Mehul_labs\Ai edits"))
PA = AE / "8 Shared" / "_Project Analysis" / "footage"
SETS = {"t5": PA / "track-5-avatars", "t6": PA / "track-6", "6th": PA / "6th-shoot", "job": AV / "analysis", "ai": AV / "source-ai-clips"}   # "job:<clip>" = this job's own footage (intake.py)
MUSICDIR = AE / "8 Shared" / "_Project Analysis" / "shared-assets" / "Mangalsutra-TOFU-music"      # moved (found missing 2026-12-14)
if not MUSICDIR.exists():
    MUSICDIR = AE / "Mangalsutra TOFU" / "_music"
sys.path.insert(0, str(HERE))
from align import align  # noqa: E402

VO = 0.2  # voice starts here in the video
TONEMAP = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
_probe = {}


def clip_info(ref):
    key, stem = ref.split(":")
    if key not in _probe:
        rows = json.load(open(SETS[key] / "probe.json", encoding="utf8"))
        _probe[key] = {Path(r["file"]).stem: r for r in rows if "error" not in r}
    info = _probe[key][stem]
    if not Path(info["path"]).exists():  # E:\tmp is temporary: fall back to the copy kept next to the project
        alt = AV / "source-6th-shoot" / Path(info["path"]).name
        if alt.exists():
            info = dict(info, path=str(alt))
    return info


_speech = {}
_face = {}


def speech_windows(ref):
    """Seconds where someone speaks in the clip's own audio (padded), for avatar clips whose face can be on screen.
    Our voiceover plays over the shot, so a visible avatar must not be seen talking: those seconds are never used.
    (speech.json comes from _Project Analysis\\tools\\speech_scan.py; clips with face 'none' are exempt.)"""
    key, stem = ref.split(":")
    if key == "job":                                             # never show someone talking; "speech_ok": true on a shot overrides
        f = AV / "analysis" / "speech.json"
        return json.load(open(f, encoding="utf8")).get(stem, {}).get("windows", []) if f.exists() else []
    if key not in ("t5", "t6"):
        return []
    if key not in _speech:
        p = SETS[key] / "speech.json"
        _speech[key] = json.load(open(p, encoding="utf8")) if p.exists() else {}
    if ref not in _face:
        cj = json.load(open(SETS[key] / "clips" / f"{stem}.json", encoding="utf8"))
        _face[ref] = (cj.get("face") or {}).get("visible", "")
    if _face[ref] == "none":
        return []
    return _speech[key].get(stem, {}).get("windows", [])


def avoid_speech(ref, ss, dur, speed, total):
    sw = speech_windows(ref)
    need = dur * speed
    if not sw or not (any(ss < b and ss + need > a for a, b in sw) or ss + need > total + 0.01):
        return ss, speed
    clean, t = [], 0.0
    for a, b in sorted(sw):
        if a > t:
            clean.append((t, a))
        t = max(t, b)
    if t < total:
        clean.append((t, total))
    best = None
    for a, b in clean:
        sp = min(speed, (b - a) / dur)
        if sp < 0.6:
            continue
        n = dur * sp
        s2 = min(max(ss, a), b - n)
        cost = abs(s2 - ss) + 3 * (speed - sp)
        if best is None or cost < best[0]:
            best = (cost, s2, sp)
    if best is None:
        raise SystemExit(f"{ref}: a {dur:.1f}s shot always overlaps speech (avatar talks); clean parts of the clip: "
                         + ", ".join(f"{a:.1f}-{b:.1f}" for a, b in clean) + " -> pick another clip or shorten the caption span")
    print(f"  note {ref}: speech cut - window moved ss {ss}->{best[1]:.2f}, speed {speed}->{best[2]:.2f} (speech at {sw})")
    return best[1], best[2]


# Generated clips carry the maker's marks in a corner (Google Flow: Gemini star + "Veo" text, bottom right). That corner never enters the picture:
# (x, y) as fractions of the clip = the marks sit right of x AND below y. A new generator = look at its corners, add its set here. (Parth 2026-12-22)
MARKS = {"ai": (0.77, 0.87)}


def prep_shot(proj, ref, ss, dur, speed=1.0, crop=None, speech_ok=False):
    info = clip_info(ref)
    total = info["duration_s"] - 0.06
    if not speech_ok:  # speech_ok: true in a spec shot = checked by eye that no lips are visible in that window
        ss, speed = avoid_speech(ref, ss, dur, speed, total)
    if ss + dur * speed > total:  # not enough clip after ss: start earlier, then slow down (never below 0.6x)
        ss0, sp0 = ss, speed
        ss = max(0.0, total - dur * speed)
        if dur * speed > total:
            speed = max(0.6, total / dur)
            ss = max(0.0, total - dur * speed)
        if ss + dur * speed > total + 0.01:
            raise SystemExit(f"{ref}: needs {dur * speed:.2f}s of source but the clip is {info['duration_s']}s - add a cut or pick a longer clip")
        print(f"  note {ref}: window moved ss {ss0}->{ss:.2f}, speed {sp0}->{speed:.2f} to fit {dur:.2f}s")
    if not speech_ok and any(ss < b - 0.01 and ss + dur * speed > a + 0.01 for a, b in speech_windows(ref)):
        print(f"  WARNING {ref}: final window {ss:.2f}-{ss + dur * speed:.2f}s overlaps speech {speech_windows(ref)}")
    mark = MARKS.get(ref.split(":")[0])
    key = hashlib.md5((f"{ref}|{ss:.3f}|{dur:.3f}|{speed}|{crop}" + (f"|nomark{mark}" if mark else "")).encode()).hexdigest()[:8]
    name = f"{ref.replace(':', '_')}_{key}.mp4"
    out = proj / "public" / "clips" / name
    if out.exists():
        return name, ss, speed
    w, h = info["display_w"], info["display_h"]
    cs = (crop or {}).get("s", 1.0)
    cx, cy = (crop or {}).get("x", 0.5), (crop or {}).get("y", 0.5)
    w0 = min(w, h * 9 / 16)
    cw, ch = int(w0 * cs) // 2 * 2, int(w0 * cs * 16 / 9) // 2 * 2
    X = int(min(max(cx * w - cw / 2, 0), w - cw))
    Y = int(min(max(cy * h - ch / 2, 0), h - ch))
    if mark and X + cw > mark[0] * w and Y + ch > mark[1] * h:   # the crop would show the marks: zoom in a little if needed, then move the window up
        if ch > int(mark[1] * h):
            cs = mark[1] * h / (w0 * 16 / 9)
            cw, ch = int(w0 * cs) // 2 * 2, int(w0 * cs * 16 / 9) // 2 * 2
            X = int(min(max(cx * w - cw / 2, 0), w - cw))
        Y = max(0, min(Y, int(mark[1] * h) - ch))
        if Y + ch > mark[1] * h + 1:
            raise SystemExit(f"{ref}: cannot keep the maker's mark out of this crop")
    vf = []
    if speed != 1.0:
        vf.append(f"setpts=PTS/{speed}")
    vf += ["fps=30", f"crop={cw}:{ch}:{X}:{Y}", "scale=1080:1920:flags=lanczos"]
    if info["hdr"]:
        vf += [TONEMAP, "eq=gamma=1.1:saturation=1.1"]
    else:
        vf += ["eq=saturation=1.05:contrast=1.02"]
    if (crop or {}).get("pop"):   # product shots: light sharpening + a little contrast (2026-12-10)
        vf += ["unsharp=5:5:0.55:5:5:0", "eq=contrast=1.05:saturation=1.05"]
    if (crop or {}).get("dull"):  # lost-shine look: less gold, flatter (2026-12-10)
        vf += ["eq=saturation=0.48:contrast=0.94:brightness=-0.03"]
    if (crop or {}).get("bw"):    # black and white for problem lines (Parth 2026-12-10)
        vf += ["hue=s=0", "eq=contrast=1.18:brightness=-0.03", "vignette=PI/5.5"]
    vf += ["format=yuv420p"]
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-t", f"{dur * speed + 0.35:.2f}", "-i", info["path"], "-vf", ",".join(vf), "-t", f"{dur + 0.05:.2f}",
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-colorspace", "bt709", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not out.exists():
        raise SystemExit(f"prep failed for {ref}: {r.stderr[-300:]}")
    return name, ss, speed


def skeleton(proj, spec):
    for d in ("public/kit", "public/fonts", "public/vendor", "public/clips", "public/audio", "source", "analysis", "out"):
        (proj / d).mkdir(parents=True, exist_ok=True)
    for f in (HERE / "kit").iterdir():
        shutil.copy(f, proj / "public" / "kit" / f.name)
    for f in (HERE / "fonts").iterdir():
        shutil.copy(f, proj / "public" / "fonts" / f.name)
    shutil.copy(HERE / "vendor" / "gsap.min.js", proj / "public" / "vendor" / "gsap.min.js")
    shutil.copy(HERE / "hyperframes.json", proj / "hyperframes.json")
    slug = re.sub(r"[^a-z0-9-]", "", spec["name"].lower().replace(" ", "-"))
    (proj / "package.json").write_text(json.dumps({
        "name": slug, "private": True, "type": "module",
        "scripts": {"dev": "npx --yes hyperframes@0.8.152 preview", "check": "npx --yes hyperframes@0.8.152 check", "render": "npx --yes hyperframes@0.8.152 render"},
        "dependencies": {"gsap": "^3.15.0"}}, indent=2), encoding="utf-8")
    (proj / "meta.json").write_text(json.dumps({"id": slug, "name": spec["name"]}, indent=2), encoding="utf-8")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chunk_html(c, i, pos):
    h = _chunk_html(c, i, pos)
    return h.replace(f'id="c{i}"', f'id="c{i}" style="top:{c["y"]}px;height:auto;display:block"', 1) if c.get("y") else h   # exact caption height for split screens


def _chunk_html(c, i, pos):
    if c.get("style") == "offer":
        sub = f'<span class="sm">{esc(c["sub"])}</span>' if c.get("sub") else ""
        return f'<div class="offer {pos}" id="c{i}"><span class="bx">{esc(c["t"])}</span>{sub}</div>'
    t = esc(c["t"]).replace("[", "<b>").replace("]", "</b>").replace("|", "<br>")
    cls = "cap " + pos + (" hook" if c.get("style") == "hook" else " small" if c.get("style") == "small" else "")
    return f'<div class="{cls}" id="c{i}"><span class="l">{t}</span></div>'


def panels(proj, s, i, t0, t1):
    """Split screen: panel k enters at its "at" second, all panels share the height equally. jy = height of the jewellery in the 1920 px picture."""
    P = s["panels"]; n = len(P); H = 1920; html, js, files = [], [], set()
    ats = [t0] + [p["at"] for p in P[1:]]
    for k, p in enumerate(P):
        name = prep_shot(proj, p["clip"], p["ss"], round(t1 - ats[k], 3), p.get("speed", 1.0), p.get("crop"), True)[0]; files.add(name)
        geo = lambda m: (H / m * k, H / m)                                   # top, height when m panels are on screen
        off = lambda h, jy=p.get("jy", 960): -min(max(jy - h / 2, 0), H - h)  # inner shift so the jewellery sits in the middle of the panel
        top, h = geo(k + 1)
        html.append(f'<div class="pan" id="p{i}_{k}" ><div class="pin" id="q{i}_{k}"><video id="pv{i}_{k}" class="clip" data-start="{round(ats[k], 3)}" '
                    f'data-duration="{round(t1 - ats[k], 3)}" data-track-index="{(1, 2, 3)[k]}" src="public/clips/{name}" muted playsinline></video></div></div>')
        js.append(f"        gsap.set('#p{i}_{k}', {{ y: {0 if k == 0 else H} }}); gsap.set('#q{i}_{k}', {{ y: {off(h)} }});")
        z = p.get("zoom", [1.0, 1.07])   # panels keep their full height, the next one simply slides over: only transforms move, so it stays smooth
        js.append(f"        tl.fromTo('#pv{i}_{k}', {{ scale: {z[0]}, transformOrigin: '50% {round(p.get('jy', 960) / 19.2, 1)}%' }}, {{ scale: {z[1]}, duration: {round(t1 - ats[k], 3)}, ease: 'none', immediateRender: false }}, {round(ats[k], 3)});")
        for m in range(k + 1, n + 1):
            if m == 1:
                continue
            tp, hh = geo(m); at = ats[m - 1]
            js.append(f"        tl.to('#p{i}_{k}', {{ y: {tp}, duration: 0.34, ease: 'power3.out' }}, {round(at, 3)});")
            js.append(f"        tl.to('#q{i}_{k}', {{ y: {off(hh)}, duration: 0.34, ease: 'power3.out' }}, {round(at, 3)});")
    js.append(f"        tl.set('#sh{i}', {{ opacity: 1 }}, {t0}); tl.set('#sh{i}', {{ opacity: 0 }}, {t1});")
    return f'        <div class="shot" id="sh{i}">{"".join(html)}</div>', js, files


def chunk_index(chunks, ref):
    """chunk reference: an int, or the first words of a chunk's text (markup ignored, case ignored)."""
    if isinstance(ref, int):
        return ref
    want = ref.lower().strip()
    for i, c in enumerate(chunks):
        if re.sub(r"[\[\]|]", "", c["t"]).lower().startswith(want):
            return i
    raise SystemExit(f"no caption chunk starts with {ref!r}")


def build(spec_path, voice=None, do_prep=True, do_mix=True):
    global VO
    spec = json.load(open(spec_path, encoding="utf8"))
    VO = spec.get("vo", 0.2)   # voice start; 0.05 = speaks at once
    proj = AV / "projects" / spec["name"]
    skeleton(proj, spec)
    chunks = [{"t": c} if isinstance(c, str) else c for c in spec["chunks"]]
    tokens, owner = [], []
    for ci, c in enumerate(chunks):
        say = c.get("say") or re.sub(r"[\[\]|]", " ", c["t"])
        for w in say.split():
            tokens.append(w)
            owner.append(ci)
    spoken = " ".join(tokens)
    (AV / "voice").mkdir(exist_ok=True)
    (AV / "voice" / f"{spec['id']}.txt").write_text(spoken + "\n", encoding="utf-8")
    wfile = proj / "analysis" / "words.json"
    exact = AV / "voice" / f"{spec['id']}.words.json"  # exact word times from the voice tool: used instead of Whisper
    if voice:
        subprocess.run(["python", str(HERE / "voice_prep.py"), str(proj), voice, str(AV / "voice" / f"{spec['id']}.txt")] + (["--no-words"] if exact.exists() else []), check=True)
    if voice and exact.exists():
        shutil.copy(exact, wfile)
    if not wfile.exists():
        raise SystemExit(f"no voice yet: run with --voice <file> (spoken text is in voice/{spec['id']}.txt)")
    words = json.load(open(wfile, encoding="utf8"))
    times, matched = align(tokens, words)
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(proj / "source" / "voice.wav")],
                                capture_output=True, text=True).stdout.strip())
    cs, ce = {}, {}
    for (s, e), ci in zip(times, owner):
        cs.setdefault(ci, s + VO)
        ce[ci] = e + VO
    nch = len(chunks)
    end = spec.get("end", {})
    end_dur = end.get("dur", 2.8)
    if end.get("chunk") is not None:
        end_at = cs[chunk_index(chunks, end["chunk"])] + end.get("shift", 0.0)
    else:
        end_at = ce[nch - 1] + end.get("after", 0.3)
    D = round(end_at + end_dur, 2)
    # shots
    shots = spec["shots"]
    starts = []
    for i, s in enumerate(shots):
        t0 = 0.0 if i == 0 else (s["at"] if "at" in s else cs[chunk_index(chunks, s["chunk"])] + s.get("shift", 0.0))
        starts.append(round(t0, 2))
    for i in range(1, len(starts)):
        if starts[i] <= starts[i - 1]:
            raise SystemExit(f"shot {i} starts at {starts[i]} which is not after shot {i - 1} ({starts[i - 1]})")
    ends = starts[1:] + [round(end_at, 2)]
    info = []
    html_shots, js = [], []
    used = set()
    pos_of = {}
    for ci, c in enumerate(chunks):
        t = cs[ci]
        k = max(j for j, st in enumerate(starts) if st <= t + 0.03)
        pos_of[ci] = c.get("cap") or shots[k].get("cap", "low")
    for i, s in enumerate(shots):
        t0, t1 = starts[i], ends[i]
        dur = round(t1 - t0, 3)
        if not do_prep and not s.get("speech_ok"):  # --no-prep: only report shots where the avatar would be seen talking
            try:
                avoid_speech(s["clip"], s.get("ss", 0.0), dur, s.get("speed", 1.0), clip_info(s["clip"])["duration_s"] - 0.06)
            except SystemExit as e:
                print(f"  CONFLICT shot {i + 1} ({dur:.1f}s): {e}")
        if s.get("panels"):   # split screen that grows 1 -> 2 -> 3 (Parth 2026-12-10)
            h_, j_, files = panels(proj, s, i, t0, t1)
            html_shots.append(h_); js += j_; used |= files
            info.append({"shot": i, "clip": s["clip"], "ss": s["panels"][0]["ss"], "speed": 1.0, "at": t0, "to": t1, "dur": dur, "file": "panels", "crop": None, "note": s.get("note", "")})
            continue
        name, ss_u, sp_u = prep_shot(proj, s["clip"], s.get("ss", 0.0), dur, s.get("speed", 1.0), s.get("crop"), s.get("speech_ok", False)) if do_prep else ("x.mp4", s.get("ss", 0.0), s.get("speed", 1.0))
        used.add(name)
        poss = {pos_of[ci] for ci in range(nch) if t0 - 0.01 <= cs[ci] < t1}
        shade = ""
        if poss & {"top", "mid"}:
            shade += '<div class="top"></div>'
        if "low" in poss:
            shade += '<div class="lowg"></div>'
        track = 1 + (i % 2)
        html_shots.append(f'        <div class="shot" id="sh{i}"><div class="z fill"><video id="v{i}" class="clip" data-start="{t0}" data-duration="{dur}" data-track-index="{track}" '
                          f'src="public/clips/{name}" muted playsinline></video></div>{shade}</div>')
        z = s.get("zoom", [1.0, 1.07])
        opt = {"s0": z[0], "s1": z[1], "origin": s.get("origin", "50% 45%"), "punch": bool(s.get("punch"))}
        flash = s.get("flash", 0.0 if i == 0 else 0.22)
        if flash:
            opt["flash"] = flash
        js.append(f"        A.shot('#sh{i}', {t0}, {t1}, {json.dumps(opt)});")
        if s.get("first_pull"):
            js.append(f"        tl.fromTo('#sh{i} .z', {{ scale: {z[0] + 0.28:.2f}, transformOrigin: '{opt['origin']}' }}, {{ scale: {z[0]}, duration: 0.5, ease: 'power3.out', immediateRender: false }}, 0);")
        info.append({"shot": i, "clip": s["clip"], "ss": round(ss_u, 2), "speed": round(sp_u, 2), "at": t0, "to": t1, "dur": dur, "file": name, "crop": s.get("crop"), "note": s.get("note", "")})
    # captions
    html_caps = []
    offer_t = None
    for ci, c in enumerate(chunks):
        t0 = round(max(cs[ci] - 0.03, 0), 2)
        nxt = cs[ci + 1] - 0.03 if ci + 1 < nch else ce[ci] + 0.3
        t1 = round(min(nxt, ce[ci] + 0.55), 2)
        if ci + 1 == nch:
            t1 = round(min(t1, end_at), 2)
        t1 = round(min(t1 + c.get("hold", 0.0), end_at), 2)   # hold: keep this caption on screen longer
        html_caps.append("        " + chunk_html(c, ci, pos_of[ci]))
        if c.get("style") == "offer":
            offer_t = t0
            js.append(f"        A.offer('#c{ci}', {t0}, {t1});")
        else:
            js.append(f"        A.cap('#c{ci}', {t0}, {t1}, {str(c.get('style') == 'hook').lower()});")
    # end card
    e_name = prep_shot(proj, end["clip"], end.get("ss", 0.0), end_dur + 0.1, end.get("speed", 0.7), end.get("crop"))[0] if do_prep else "x.mp4"
    used.add(e_name)
    js.append(f"        T.flash({round(end_at, 2)}, 0.6);")
    js.append(f"        T.end({round(end_at, 2)});")
    end_html = (f'        <div class="end" id="end">\n          <div class="cardw ek"><div class="card tear"><div class="ph"><video id="ve" class="clip" data-start="{round(end_at + 0.05, 2)}" '
                f'data-duration="{round(D - end_at - 0.05, 2)}" data-track-index="4" src="public/clips/{e_name}" muted playsinline></video></div>'
                f'<div class="lab"><span class="dv">{esc(end.get("label", "मंगलसूत्र"))}</span><span class="mono">Diorin</span></div></div></div>\n'
                f'          <div class="w">DIORIN</div>\n          <div class="ln">{esc(end.get("line", "Buy 1 Get 1 Free"))}</div>\n'
                f'          <div class="pr">{esc(end.get("sub", "Shop now · diorin.com"))}</div>\n        </div>')
    # stale clips
    for f in (proj / "public" / "clips").glob("*.mp4"):
        if f.name not in used and do_prep:
            f.unlink()
    comp = re.sub(r"[^a-z0-9-]", "", spec["name"].lower().replace(" ", "-"))
    first_bg = "        #sh0 { opacity: 1; }\n        .pan { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; box-shadow: 0 -8px 0 #fff7ef; }\n        .pin { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }\n" + spec.get("css", "")
    html = HTML.replace("%TITLE%", esc(spec["name"])).replace("%COMP%", comp).replace("%D%", str(D)).replace("%FIRSTBG%", first_bg) \
        .replace("%SHOTS%", "\n".join(html_shots)).replace("%CAPS%", "\n".join(html_caps)).replace("%END%", end_html).replace("%JS%", "\n".join(js))
    (proj / "index.html").write_text(html, encoding="utf-8")
    tl = {"id": spec["id"], "name": spec["name"], "duration": D, "voice_s": round(vdur, 2), "end_at": round(end_at, 2), "tokens": len(tokens), "matched": matched,
          "chunks": [{"i": ci, "t": chunks[ci]["t"], "start": round(cs[ci], 2), "end": round(ce[ci], 2), "cap": pos_of[ci]} for ci in range(nch)], "shots": info}
    (proj / "analysis" / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{spec['name']}: {D}s, voice {vdur:.1f}s, {len(shots)} shots, {nch} chunks, aligned {matched}/{len(tokens)} words")
    if do_mix:
        mix(proj, spec, D, starts, end_at, offer_t)
    return proj


HTML = """<!doctype html>
<html lang="hi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>%TITLE%</title>
    <script src="public/vendor/gsap.min.js"></script>
    <script src="public/kit/katha.js"></script>
    <script src="public/kit/tofu.js"></script>
    <script src="public/kit/avatar.js"></script>
    <link rel="stylesheet" href="public/kit/katha.css" />
    <link rel="stylesheet" href="public/kit/tofu.css" />
    <link rel="stylesheet" href="public/kit/avatar.css" />
    <style>
%FIRSTBG%    </style>
  </head>
  <body>
    <div id="root" data-composition-id="%COMP%" data-start="0" data-duration="%D%" data-fps="30" data-width="1080" data-height="1920">
      <div id="scenes" class="layer" data-layout-allow-overflow data-layout-allow-occlusion>
%SHOTS%
%CAPS%
%END%
      </div>
      <div id="fx" class="layer" data-layout-allow-overflow data-layout-allow-occlusion>
        <svg class="grain" id="grain" viewBox="0 0 1120 1960"></svg>
        <div class="fill" id="flash" style="opacity: 0; background: #fff6ea"></div>
      </div>
      <audio id="mix" src="public/audio/mix.wav" data-start="0" data-duration="%D%" data-track-index="7" data-volume="1" preload="auto"></audio>
    </div>
    <script>
      (async () => {
        const KK = window.KathaKit;
        await Promise.all(['700 48px Bahn', '700 48px Kokila', '48px Mono', '600 48px Bodoni'].map((f) => document.fonts.load(f)));
        KK.buildGrain('#grain');
        KK.tear('.tear', 3);
        const tl = gsap.timeline({ paused: true });
        const K = KK.Katha(tl);
        const T = Tofu(tl, K);
        const A = Avatar(tl, K, T);
%JS%
        tl.to({}, { duration: 0.01 }, %D% - 0.02);
        window.__timelines = window.__timelines || {};
        window.__timelines['%COMP%'] = tl;
      })();
    </script>
  </body>
</html>
"""


def mix(proj, spec, D, starts, end_at, offer_t):
    from sfxlib2 import Mix2, smp  # noqa: E402
    aud = proj / "public" / "audio"
    aud.mkdir(parents=True, exist_ok=True)
    shutil.copy(proj / "source" / "voice.wav", aud / "voice.wav")
    m = Mix2(proj, D, vo_start=VO, duck_db=5.0)
    mu = spec.get("music")
    if mu:
        m.music(str(MUSICDIR / (mu["track"] + ".mp3")), mu.get("start", 0.0), rms_db=mu.get("db", -30.0), duck_db=mu.get("duck", 6.0), fade_out=1.4, fade_in=0.5)
    # Parth: no sound effects unless he asks (2026-12-12/13). A spec turns them on with "sfx": true
    A = m.add if spec.get("sfx") else (lambda *x, **k: None)
    for k, t in enumerate(starts[1:], 1):
        A(smp("smallwhoosh" if k % 2 else "smallwhoosh2"), t - 0.08, 0.10, pan=(-0.3 if k % 2 else 0.3))
    if offer_t is not None:
        A(smp("shine"), offer_t, 0.14)
        A(smp("pop3"), offer_t, 0.16)
    A(smp("whooshmain"), end_at - 0.12, 0.2)
    A(smp("shine"), end_at + 0.4, 0.16)
    A(smp("ding"), end_at + 0.75, 0.12)
    m.write()
    src = proj / "out" / ("final-mix.wav" if mu else "voice-and-sfx-no-music.wav")
    shutil.copy(src, aud / "mix.wav")
    (aud / "voice.wav").unlink(missing_ok=True)
    (aud / "sfx.wav").unlink(missing_ok=True)
    print("mix ready", spec["name"], "music", (mu or {}).get("track"))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(1)
    voice = a[a.index("--voice") + 1] if "--voice" in a else None
    build(a[0], voice, "--no-prep" not in a, "--no-mix" not in a)
