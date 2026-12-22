#!/usr/bin/env python3
"""List a YouTube creator's videos in a date range, then transcribe them.

No API keys: uses the yt-dlp CLI (public pages), YouTube captions first,
local whisper.cpp (whisper-cli) only when a video has no captions.

  creator.py list @handle --since 2026-09-01 [--until 2026-11-30] [--tabs videos,shorts] [--out DIR]
  creator.py transcribe DIR [--lang en]

Output (DIR defaults to 00-Shared/research-raw-content/creator-research/<handle>/):
  videos.json            exact-dated video list
  index.md               month-grouped table, links each transcript
  transcripts/*.md       one verbatim transcript per video (raw capture, never edit)
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, tempfile, urllib.request
from pathlib import Path

VAULT = Path(__file__).resolve().parents[3]
MODEL = Path(os.environ.get("WHISPER_MODEL", Path.home() / ".cache/whisper/ggml-base.en.bin"))
MODEL_URL = "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin"
SLACK = dt.timedelta(days=45)  # flat-list dates are "x weeks ago" approximations


def ytdlp(*args):
    r = subprocess.run(["yt-dlp", "--ignore-errors", "--no-warnings", *args], capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]


def day(s):
    return dt.datetime.strptime(s, "%Y%m%d").date() if s and s.isdigit() else None


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def cmd_list(a):
    handle = a.handle if a.handle.startswith("@") else "@" + a.handle
    since = dt.date.fromisoformat(a.since)
    until = dt.date.fromisoformat(a.until) if a.until else dt.date.today()
    out = Path(a.out or VAULT / "00-Shared/research-raw-content/creator-research" / handle.lstrip("@").lower())
    # ponytail: re-running on an existing folder appends new videos (range widens), never drops old ones
    old = json.loads((out / "videos.json").read_text()) if (out / "videos.json").exists() else None
    known = {v["id"]: v for v in old["videos"]} if old else {}
    ids = []
    for tab in a.tabs.split(","):
        for line in ytdlp("--flat-playlist", "--extractor-args", "youtubetab:approximate_date",
                          "--print", "%(id)s\t%(upload_date)s", f"https://www.youtube.com/{handle}/{tab}"):
            vid, d = line.split("\t")
            d = day(d)
            if vid not in known and (d is None or since - SLACK <= d <= until + SLACK):
                ids.append((vid, tab))
    videos = list(known.values())
    if old:
        since = min(since, dt.date.fromisoformat(old["since"]))
        until = max(until, dt.date.fromisoformat(old["until"]))
    for vid, tab in ids:  # exact date needs one page fetch per candidate
        line = ytdlp("--skip-download", "--sleep-requests", "1", "--print",
                     "%(upload_date)s\t%(duration_string)s\t%(view_count)s\t%(channel)s\t%(title)s",
                     f"https://www.youtube.com/watch?v={vid}")
        if not line:
            print(f"skip {vid}: not fetchable (members-only/removed/blocked)", file=sys.stderr)
            continue
        d, dur, views, channel, title = line[0].split("\t", 4)
        if dt.date.fromisoformat(a.since) <= day(d) <= until:
            videos.append(dict(id=vid, date=f"{d[:4]}-{d[4:6]}-{d[6:]}", duration=dur, views=views,
                               channel=channel, title=title, tab=tab,
                               url=f"https://www.youtube.com/watch?v={vid}"))
    videos.sort(key=lambda v: v["date"], reverse=True)
    out.mkdir(parents=True, exist_ok=True)
    (out / "videos.json").write_text(json.dumps(dict(handle=handle, since=str(since), until=str(until),
                                                     videos=videos), indent=2))
    write_index(out)
    print((out / "index.md").read_text())
    print(f"\nSaved: {out}")


def transcript_name(v):
    return f"{v['date']}-{slug(v['title'])}.md"


def write_index(out):
    data = json.loads((out / "videos.json").read_text())
    vids, channel = data["videos"], (data["videos"][0]["channel"] if data["videos"] else data["handle"])
    lines = ["---", f"title: {channel} ({data['handle']}) video list", "type: creator-index", "status: active",
             f"updated: {dt.date.today()}", "---", "",
             f"Videos from {data['handle']} uploaded {data['since']} to {data['until']} (exact dates). "
             "Up: [creator research](../README.md)", ""]
    month = None
    for v in vids:
        if v["date"][:7] != month:
            month = v["date"][:7]
            lines += ["", f"## {dt.date.fromisoformat(v['date']).strftime('%B %Y')}", "",
                      "| Date | Length | Views | Title | Transcript |", "|---|---|---|---|---|"]
        t = out / "transcripts" / transcript_name(v)
        link = f"[transcript](transcripts/{t.name})" if t.exists() else "—"
        lines.append(f"| {v['date']} | {v['duration']} | {v['views']} | [{v['title']}]({v['url']}) | {link} |")
    if not vids:
        lines.append("No videos in this range.")
    (out / "index.md").write_text("\n".join(lines) + "\n")


def vtt_to_text(path):
    seen, text = set(), []
    for line in Path(path).read_text(errors="ignore").splitlines():
        line = re.sub(r"<[^>]+>", "", line).strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or line.isdigit():
            continue
        if line not in seen:  # auto-captions repeat each line across rolling cues
            seen.add(line)
            text.append(line)
    return " ".join(text)


def whisper(url, tmp):
    if not MODEL.exists():
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        print(f"downloading whisper model to {MODEL}", file=sys.stderr)
        urllib.request.urlretrieve(MODEL_URL, MODEL)
    ytdlp("-x", "--audio-format", "wav", "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1",
          "-o", f"{tmp}/audio.%(ext)s", url)
    subprocess.run(["whisper-cli", "-m", str(MODEL), "-f", f"{tmp}/audio.wav", "-otxt", "-of", f"{tmp}/audio", "-np"],
                   capture_output=True)
    p = Path(tmp) / "audio.txt"
    return " ".join(p.read_text().split()) if p.exists() else ""


def cmd_transcribe(a):
    out = Path(a.dir)
    data = json.loads((out / "videos.json").read_text())
    (out / "transcripts").mkdir(exist_ok=True)
    for v in data["videos"]:
        dest = out / "transcripts" / transcript_name(v)
        if dest.exists():
            continue
        with tempfile.TemporaryDirectory() as tmp:
            ytdlp("--skip-download", "--write-subs", "--write-auto-subs", "--sub-format", "vtt",
                  "--sub-langs", f"{a.lang},{a.lang}-orig,{a.lang}-US,{a.lang}-GB",
                  "--sleep-requests", "1", "-o", f"{tmp}/%(id)s", v["url"])
            vtts = sorted(Path(tmp).glob("*.vtt"))
            text, source = (vtt_to_text(vtts[0]), "youtube-captions") if vtts else (whisper(v["url"], tmp), "whisper.cpp")
        if not text:
            print(f"FAILED {v['id']} {v['title']}", file=sys.stderr)
            continue
        dest.write_text("\n".join([
            "---", f"title: \"{v['title'].replace(chr(34), chr(39))}\"", "type: transcript", "status: active",
            f"updated: {dt.date.today()}", f"channel: \"{v['channel']}\"", f"handle: \"{data['handle']}\"",
            f"source_url: {v['url']}", f"upload_date: {v['date']}", f"duration: \"{v['duration']}\"",
            f"views_at_capture: {v['views']}", f"transcript_source: {source}", "raw_capture: true", "---", "",
            "Raw capture, verbatim. Never edit; notes go elsewhere. Up: [video list](../index.md)", "", text, ""]))
        print(f"ok  {source:16} {dest}")
    write_index(out)
    print(f"\nTranscripts: {out / 'transcripts'}")


def selftest():
    with tempfile.NamedTemporaryFile("w", suffix=".vtt", delete=False) as f:
        f.write("WEBVTT\nKind: captions\n\n00:00:00.000 --> 00:00:02.000\nhello <c>world</c>\n\n"
                "00:00:02.000 --> 00:00:04.000\nhello world\nnext line\n")
    assert vtt_to_text(f.name) == "hello world next line", vtt_to_text(f.name)
    assert slug("How to CRUSH Meta Ads (Post-Andromeda)!") == "how-to-crush-meta-ads-post-andromeda"
    print("selftest ok")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    l = sp.add_parser("list"); l.add_argument("handle"); l.add_argument("--since", required=True)
    l.add_argument("--until"); l.add_argument("--tabs", default="videos"); l.add_argument("--out")
    t = sp.add_parser("transcribe"); t.add_argument("dir"); t.add_argument("--lang", default="en")
    sp.add_parser("selftest")
    a = p.parse_args()
    {"list": cmd_list, "transcribe": cmd_transcribe, "selftest": lambda a: selftest()}[a.cmd](a)
