---
name: mlabs-analytics
description: Fetch MLabs performance from Instagram AND YouTube, pair the same video across both platforms, append a dated snapshot, refresh the per-script performance blocks, and rebuild "what is working". Use when asked to "check MLabs", "fetch Instagram/YouTube analytics", "which video is working", "scan new videos", or "update MLabs numbers".
---

> **Copied into Parth Shingala's brain on 2026-11-03 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

> **Current direction — 2026-09-11:** Read `06-MLabs/business/business-model.md` for positioning. Analytics serves product adoption and brand demand; content questions feed `06-MLabs/business/feedback.md`, not the paused AI-app pipeline. Existing dated snapshots and predictions remain immutable.


# MLabs Analytics Scan (Instagram + YouTube)

The same video ships to both platforms. This scan treats **one video as one row**, joined across platforms by `pair_id`, and turns the numbers into the one decision doc that drives the next script.

Designed to be resumable and idempotent — the index says what has already been scanned.

## Where everything lives

| File | Role |
|---|---|
| `06-MLabs/content/analytics/media-index.csv` | **The ledger.** One row per platform-post. `pair_id` joins the IG post and the YT video of the same content. `last_scanned` + `scan_count` say what's fresh. |
| `06-MLabs/content/analytics/snapshots.csv` | **Append-only time series.** One row per platform-post per scan. Never edit past rows. |
| `06-MLabs/content/analytics/what-is-working.md` | **The center point.** Rebuilt every scan, both platforms in one board. |
| `06-MLabs/content/scripts/NNN-*.md` | Per-script performance block, refreshed in place. |

## Tools

**Instagram** — MCP `mlabs-instagram` (read-only): `ig_get_profile` · `ig_get_media_list` · `ig_get_media_insights` · `ig_get_account_insights`.
Working metric list: `views,reach,saved,shares,likes,comments,reels_skip_rate`.
⚠️ `reposts` 400s the whole call. `impressions`/`video_views` are dead since v22.0 — `views` replaces them.

**YouTube** — MCP `mlabs-youtube` (read-only): `yt_list_videos` · `yt_analytics_summary` · `yt_analytics_report` · `yt_traffic_sources` · `yt_audience_retention` · `yt_video_stats`.
Per-video pull: `yt_analytics_report` with `dimensions:["video"]`, `metrics:["views","averageViewPercentage","averageViewDuration","subscribersGained","shares","likes"]`.
⚠️ `yt_list_videos` returns the **whole channel history** — MLabs videos are 2026-07 onward; everything from 2018–2020 is old college/agency work. Filter by date, and always read `privacyStatus` (an unlisted video looks like a failed video).

## Procedure

### 1. Find what's new
- Instagram: `ig_get_media_list` (limit 50) → compare `id` against the index.
- YouTube: `yt_list_videos` (maxResults 25) → keep 2026-07+ only → compare `id`.
- Nothing new and everything scanned today → say so and stop. No duplicate snapshot rows.

### 2. Pair across platforms
**Join key is the copy, not the date** — YouTube uploads lag Instagram by days and the order differs. An IG caption's first line is usually the exact YouTube title. Same copy → same `pair_id`.

A video that exists on only one platform gets its own `pair_id` and a note. That is a finding, not an error: it usually means an upload was missed.

### 3. Map to a script
1. Caption/title names the script's idea → `confirmed`.
2. Strong but indirect match → `likely`.
3. Order-based guess only → `unconfirmed`.
4. IG caption and YT title point at different scripts → `conflict`. **Flag loudly; do not pick one silently.**
5. No script file → blank `script`, `unmapped`.

### 4. Pull metrics
Instagram per media: the metric list above. YouTube: the per-video report above, plus `yt_analytics_summary` for the channel.
Also `ig_get_account_insights` (`period=day`, last 7 days, `reach,follower_count`) — a dark stretch shows up here first.

### 5. Write
Append snapshot rows · update `last_scanned`/`scan_count`/new rows in the index · refresh each script's performance block (replace, don't stack) · rebuild `what-is-working.md`.

### 6. Scrub for signal
- **Comments** — the count is an engagement signal, not proof of paid demand. Report any movement. IG comment *text* is not yet fetchable (see gaps); YouTube comment text needs a tool that isn't wired.
- **Leads** — bio CTA is `DM "Systems"`. Not measurable through either token. Ask Mehul for the count and log it.
- **Concrete audience/customer problems** go to `06-MLabs/business/feedback.md`; route them into skills, products, brand work or content and record the follow-up.

## How to read the numbers

- **IG `reels_skip_rate`** = % who swiped inside 3s. Lower is better. Under ~50% is working; over ~57% the hook or the length failed.
- **YT `averageViewPercentage`** = the same question from the other side. Over ~60% is strong. **Over 100% means looping** — people rewatched inside one view. That's the best signal Shorts gives you.
- **These two are independent instruments.** When both point the same way, it's a rule. When they disagree, it's platform behaviour, not content quality.
- **IG reach follows saves + shares, not likes.** Rank on `(saves+shares)/reach`.
- **YT subscribers gained per video** is the closest thing to an audience-building score. One video taking most of the subs means the channel has one real asset.
- **Compare like-for-like age** — that's what `days_live` is for. YouTube uploads lag Instagram; never compare a 7-day YT video to an 18-day IG reel without saying so.

## Rules

1. **Never overwrite a snapshot row.** Append only — the trend is the product.
2. **Never invent a mapping or a pairing.** `unmapped`/`conflict` are honest states.
3. **A conclusion needs both platforms, or it's a hypothesis.** Say which it is.
4. **Check `privacyStatus` every scan.** An unlisted or private video is a distribution bug worth more than any optimisation.
5. **`what-is-working.md` is rewritten, not appended to.** History lives in `snapshots.csv`.
6. **Claims about Diorin still obey `verification-before-shipping`.** MLabs' own performance data is free to state; Diorin's business numbers are not.

## Known gaps

| Gap | Fix |
|---|---|
| IG comment **text** — only counts | Add `ig_get_comments` (`GET /{media-id}/comments?fields=text,username,timestamp`) to `~/.mlabs/meta-mcp/` |
| YouTube comment text | Not in the current tool set — add a `commentThreads.list` tool to `~/.mlabs/youtube-mcp/` |
| DM leads | Different permission scope; manual until then |
| IG follower/non-follower split, watch-through | Not exposed by this API version |
| YT traffic sources + retention curves | `yt_traffic_sources` and `yt_audience_retention` exist and are unused — pull them once the sample is bigger than one hit video |
