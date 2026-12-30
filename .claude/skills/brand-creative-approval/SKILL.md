---
name: brand-creative-approval
description: Approve, fix or reject a Meta ad creative (video, image, carousel, ad copy or Drive file) for a named brand (any brand with ads brand files, or a new one) using only that brand's own brain files and past ad results. Use when Mehul says "approve this creative", "check this ad before launch", "is this ad good", "creative review", "review these Drive videos", "will this work", or names a brand and gives a creative. Also builds the brand's creative profile on first use and updates it after each launch.
argument-hint: "<brand> <creative: file path | Drive link/folder | Meta ad ID | pasted copy>"
---

> **Copied into Parth Shingala's brain on 2026-12-30 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

# Brand creative approval

Gives each creative one verdict - **APPROVE / FIX / REJECT** - with a one-line reason and the exact fix. It judges against the brand's own profile, never against another brand's data. Read-only on every ad account.

> Written 2026-12-18; brand list moved into the brand files 2026-12-19. Pattern: hard checks plus real failure examples. Numbers pass `verification-before-shipping` before they are reported.

## Hard limits

- **Read-only on Meta.** Never create, edit, duplicate, pause or activate anything. Reads only: `ads_get_ad_entities`, `ads_get_creatives`, `ads_get_ad_videos`.
- **One brand per run.** Never use one brand's results or claims in another's verdict. A result or claim from another brand inside this brand's creative is an automatic REJECT.
- Never delete files. Write only in the brand's own folder (creative folder from the brand file). Work on `main`.
- No credentials, customer names, phone numbers or chat contents in notes. Lead quality only as aggregate counts.

## 0 · Resolve the brand

Then search the vault for `*/ads-skills-context/<brand>.md` (skip `99-Archive/`; standard and templates in `00-Shared/Brain-Team-Workflows/ads-brand-files-template/`). Its **Creative review slots** give the profile file, the brain files to read and any extra brand check skill; its slots give the Meta ad account and connector. If the brand file names a routing note, read it first.

**New brand (no brand file):** create it from the template. Read its `hot.md` → `index.md`/`README.md`, plus its website. Ask for the ad account.

Unclear brand → ask. Never guess.

## 1 · Brand profile (`creative-guidelines.md`)

If the profile exists and `status: confirmed`, load it and go to step 2. If it exists with `status: draft`, show Mehul the rules once and ask him to confirm or correct before any verdict counts; verdicts given on a draft are labelled **PROVISIONAL**.

If it does not exist, build it:

1. **Brain files** (from the brand file): offer, audience, language, CTA/funnel, allowed and blocked claims.
2. **Past ad results**, read-only, `date_preset: maximum`, level `ad`, fields: `name, campaign_name, adset_name, creative_id, amount_spent, impressions, cpm, ctr, results, cost_per_result, video_p25_watched_actions, video_p75_watched_actions, video_thruplay_watched_actions, video_avg_time_watched_actions`. Then `ads_get_creatives` on the top and bottom spenders for body, title, CTA type.
3. **Watch the winners and losers** (step 2 method) so hook type, format and language come from the actual creative, not the ad name.
4. Compute per ad, and recompute by hand: cost per result = spend ÷ results; CPM; p25 ÷ impressions (hook proxy, since 3-sec plays are ad-set level only); hold = p75 ÷ p25; ThruPlay ÷ impressions; results per 1,000 impressions.
5. Only ads with enough spend count as evidence. Default floor: spend ≥ 3× the account's median cost per result, or ≥ 5 results. Below that: "no read", never "loser".
6. Write the profile with these sections, **every rule carrying a source** (file + date, or Meta pull + date) or the label `unverified`:
   - Offer + funnel (what the ad sells, where the CTA lands, CTA wording that matches the ad destination)
   - Audience + language
   - Forbidden and allowed claims
   - What won / what lost (table with the numbers and why)
   - Hook, length, CTA timing, format and safe-zone specs
   - Identity and compliance (page, logo, AI disclosure, third-party marks)
   - Verdict log (step 4)
7. Frontmatter `status: draft`, then ask Mehul to confirm once.

**No ad history yet (new brand, new account):** build from the brain files plus the live website (fetch the home, offer and product pages; quote what you used with the date). Mark the profile `confidence: provisional`; every performance rule reads `unverified - no ad data`. Verdicts can still REJECT on claims, identity and funnel mismatch (those need no history) but only give APPROVE as **PROVISIONAL APPROVE - test at small budget**. Tighten the profile as soon as any ad clears the evidence floor.

## 2 · Read the creative

Say plainly what could not be read. Never score a part you did not see or hear.

| Input | How |
|---|---|
| Video | `ffprobe` (duration, size). Frames: `ffmpeg -i in.mp4 -vf "fps=1,scale=360:-1" f/%02d.jpg`, then a contact sheet `ffmpeg -pattern_type glob -i "f/*.jpg" -vf "scale=180:-1,tile=8x5" -frames:v 1 sheet.jpg` and view it. Look hard at seconds 0-3. Audio: `ffmpeg -i in.mp4 -ar 16000 -ac 1 a.wav`, then `whisper-cli -m ~/.local/share/whisper-models/ggml-large-v3-turbo-q5_0.bin -l hi -f a.wav` (timestamps). Fallback: the `watch` skill or ElevenLabs `creative_transcribe_audio`. |
| Image | View it at full size; read every word on it. |
| Carousel | Each card in order; card 1 is the hook. |
| Copy | As text: every primary text, headline and description option. |
| Drive file | `get_file_metadata`; if visibility is link-shared, `curl -sL -o f.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` into the scratchpad. Otherwise ask Mehul for a local copy. Never pull a large video through `download_file_content` (base64 floods context). |
| Live Meta ad | `ads_get_creatives` for copy and CTA; local source file by name for the video (`download_hd_url` is often null). |

**Transcript trap:** whisper turbo can silently translate Hinglish into English. Cross-check the transcript against the burned-in captions in the frames; captions win on language.

## 3 · Verdict

Score each check PASS / WEAK / FAIL against the profile:

1. **Claims** - every fact maps to an allowed claim. No other brand's results.
2. **Audience + language** fit the proven segment and language.
3. **Hook (0-3 s)** - what is on screen and said; compare with the profile's winning hook type.
4. **Angle vs past winners** - reuse, remake (one change) or new angle (label it a test).
5. **Specs** - aspect, length, text inside safe zones (top ~14% and bottom ~20% of 9:16 kept clear of key text), captions burned in.
6. **CTA + funnel** - spoken and on-screen CTA match the ad's real destination and appear in time.
7. **Identity + compliance** - right page/brand, no misleading AI or third-party marks, AI disclosure if required.

Rules: any FAIL on 1 or 7 → **REJECT**. Any other FAIL, or two WEAKs → **FIX**. All PASS (one WEAK allowed) → **APPROVE**.

Output, always this table, then one line on what could not be read:

| Creative | Verdict | Reason (one line) | Exact fix (FIX only) |
|---|---|---|---|

Before sending: run `verification-before-shipping` on every number in the table.

## 4 · Learning loop

1. Each verdict is appended to the profile's **Verdict log**: date, creative, verdict, predicted outcome (e.g. "cost per result within 1.5× the winner").
2. After launch, once the ad clears the evidence floor, pull its results read-only and fill **Actual** and **Match? (Y/N)**.
3. A miss means a rule was wrong: fix the rule in the profile (with source and date), not the verdict (root `CLAUDE.md` rule 1). Note the change in the profile's change log.
4. If the profile's last change is over 30 days old and new ads have run, refresh step 1.2-1.4 before the next verdict.

## When NOT to use

Not for planning a campaign (`d2c-ads-plan`), launching (`d2c-ads-launch`), or auditing live spend (`paid-ads:ads-audit`). Not for writing new creatives; it only judges them.
