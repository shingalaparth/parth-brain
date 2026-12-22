---
name: youtube-creator-research
description: Given a YouTube creator handle (@name), list every video they uploaded in a date range (exact dates, grouped by month) and transcribe them to local files for an Obsidian brain vault. No API keys - yt-dlp + YouTube captions, local whisper.cpp fallback. Use when Mehul gives a YouTube handle or creator name, says "latest videos of X", "what did X upload in September/October", "scrape this channel", "transcribe X's videos", or "make a vault from this creator".
---

> **Copied into Parth Shingala's brain on 2026-12-17 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

# YouTube creator research (steps 1 + 2 of 3)

Pipeline Mehul runs per creator:
1. **List** videos in a time range (this skill).
2. **Transcribe** them (this skill).
3. **Build the Obsidian brain vault** from the transcripts - hand off to the `claude-obsidian` skills (`/wiki` → `wiki-ingest`), passing the transcript folder from step 2.

Mehul may ask for one step at a time. Do only the step asked; end each step by offering the next.

## Before step 1 - ask these 3 things (one AskUserQuestion call)

1. **What is the channel about?** Take Mehul's answer, then check it yourself from the video titles (and channel description/thumbnails if unclear). If the handle is a name, not `@handle`, find it: `yt-dlp --flat-playlist --print "%(channel)s | %(uploader_id)s | %(title)s" "ytsearch8:<name> <topic>"` - voice-typed names are often misspelled ("Charlie Chapel" ≠ the creator); confirm the channel with Mehul before scraping.
2. **How much content?** Month(s) or a span: "September and October", "last 3 months", "1 year". Convert to `--since YYYY-MM-DD --until YYYY-MM-DD` (calendar months: first to last day).
3. **Which formats?** Long videos only (default), or also Shorts / Lives (`--tabs videos,shorts,streams`).

## Step 1 - list

```bash
python3 .claude/skills/youtube-creator-research/creator.py list @handle --since 2026-09-01 --until 2026-10-31 [--tabs videos]
```

Saves `00-Shared/research-raw-content/creator-research/<handle>/videos.json` + `index.md`. **Refresh:** re-running `list` on an existing folder appends only new videos (known IDs skipped, range widens, nothing dropped); then run `transcribe`. **Show Mehul the month-grouped table** (Date · Length · Views · linked Title), newest first, plus one line on cadence, the most-viewed video, and whether the channel has Shorts/Lives tabs. Dates are exact (one page fetch per video, ~10 s each); never quote the flat-list "x weeks ago" dates.

## Step 2 - transcribe

```bash
python3 .claude/skills/youtube-creator-research/creator.py transcribe 00-Shared/research-raw-content/creator-research/<handle> [--lang en]
```

YouTube captions first (fast); videos without captions fall back to local `whisper-cli` (model auto-downloads once to `~/.cache/whisper/`). Re-running skips videos already done. Sanity check: words ÷ minutes ≈ 120-220; flag outliers.

**Output to Mehul - always give the absolute paths** (the vault step reads them):
- Transcripts folder: `<vault>/00-Shared/research-raw-content/creator-research/<handle>/transcripts/`
- Video list: `<vault>/00-Shared/research-raw-content/creator-research/<handle>/index.md`
- One line per transcript: file, source (captions/whisper), word count.

## Rules

- Transcripts are **raw captures**: verbatim, never edited; analysis goes in the vault step's notes.
- New creator folder → add one line to `00-Shared/research-raw-content/creator-research/README.md`. Then run `python3 05-Automation/vault-lint.py`.
- After a run, commit only the new creator folder and push (`git add 00-Shared/research-raw-content/creator-research/<handle> && git commit && git push`) so the Mac and the server stay in sync.
- No API keys, no paid scrapers (Apify etc.) - owner decision 2026-11-03.
- **Server (vps, `/home/mehul/CoWork`) is bot-checked by YouTube** (tested 2026-11-03): channel listing works, but every video page fails with `Sign in to confirm you're not a bot`, so exact dates and transcripts fail there. **Owner decision 2026-11-03: the Mac runs steps 1-2 and pushes; the server runs step 3 (vault) after `git pull`.** On the server, never attempt steps 1-2: say they run on the Mac. On any bot-check error: report it, don't loop.
- Self-check after editing the script: `python3 creator.py selftest`.
