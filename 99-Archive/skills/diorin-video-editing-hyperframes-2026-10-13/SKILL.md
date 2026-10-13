---
name: diorin-video-editing
description: Edit raw Diorin (or Sanskruti by Diorin) jewellery footage into a scroll-stopping 9:16 Meta ad with HyperFrames — hook in the first 3s, captions that never cover the product, a pace people can read, and a distinct creative move per test variant. Use whenever Mehul asks to "edit this video", "make an ad from this clip", "add the hook/captions to this video", "make reels/ad creatives from these videos", "make variants for ad set testing", or hands over raw .mp4 footage plus hook copy.
---

> **Copied into Parth Shingala's brain on 2026-10-13 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's `01-Diorin/...` notes → read-only copies in `03-Work/diorin/evidence/sources/mehul-brain-2026-10-13/` (same sub-path, e.g. `01-Diorin/Diorin/context/audience.md` → `.../Diorin/context/audience.md`; old `01-Diorin/context/X` → `.../Diorin/context/X`).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new Diorin work into `03-Work/diorin/` (Parth's brain), tasks into `02-Planning/tasks/`. **Never write into `E:\Business\Brains\mehul_brain`.** Live Meta account changes need Mehul's OK.


> **Vault root:** `/Users/mehulkalathiya/Downloads/CoWork`. Paths below are relative to it unless absolute.

# Diorin Video Editing

Owner rules from Mehul (2026-10-12), learned over three versions of the mangalsutra ad. Each rule exists because a version broke it.

| Version | What went wrong | Rule it created |
|---|---|---|
| v1 | 7 captions in 11s, word-by-word flicker: "too fast, people will scroll" | R2 Readable pace |
| v2 | Slowed the footage to 0.8×; text covered the mangalsutra | R1 Product clear, R3 Keep footage speed |
| v3 ✅ | Captions placed in empty bands per shot, full speed | Reference build: `template/` |

## The rules (check every one before render)

**R1 · The product is never covered.** Before writing any HTML, run `scripts/product_map.py` and write down the y-range the jewellery occupies in every shot. Captions, pills and buttons go only in the empty bands (above the card, under the pendant, on the neck/chin area, on the wall). A caption may move between shots; the product may not be hidden for a single frame. Dangling chain ends and the card's hanger hole are not the product; the pendant, chain front and card face are.

**R2 · Readable pace.** One message per shot, snapped to the footage cuts. Every message stays fully on screen for at least **max(1.3s, words ÷ 3 + 0.6s)**. Lines enter whole (rise + fade, 0.35–0.45s, `power3.out`). Never word-by-word reveals, never grey→white flicker, never more than ~12 words on screen at once. If the copy doesn't fit the clip, **group or cut lines** (show the cut to Mehul). Do not speed the text up.

**R3 · Keep the footage as shot. Never decrease or increase the raw footage length.** The raw video's `data-duration` = the raw clip's duration rounded down to a whole 30fps frame. Original speed, original music bed. No slow-mo, no speed-ups, no trims, no reordering unless Mehul asks. **The only addition is the common brand end card (R11): total = raw frames + 63 frames (2.1s), checked by frame count with ffprobe.**

**R9 · No emoji, anywhere on screen** (owner 2026-10-12), even when the hook copy has them. Use type, colour, a mauve dot or an underline for emphasis instead.

**R11 · Every edit ends on the common brand end card. Mandatory in every video, no exceptions** (owner 2026-10-12, repeated): the 2.1s "संस्कृति BY DIORIN · Traditions that live in our hearts" card cut from `~/Downloads/Track 4 with voice/M ads v1.mp4` (12.10–14.20s), with a 0.12s white flash into it and a whoosh whose peak lands on the cut. Shared files: `~/Downloads/Mangasutra Edit/_common/endcard-sanskruti.mp4` + `whoosh.wav` (seeded synth; regenerate only if lost). Add it with `python3 -I scripts/add_endcard.py <project> <_common dir>` after the build passes `hf check` (idempotent; safe to re-run). Brand flag on file: the card says Sanskruti while the ads run from the Diorin page (owner chose to keep it).

**R12 · The price is mandatory in every video: "Any 2 for ₹699"** (owner 2026-10-12). It is the price point people buy at, so it appears even when the hook copy never mentions a price. ₹699 is a big blush money word over a dark band or chip.
- **Price-timing test (owner 2026-10-12):** cell A = clips **01–07**: price after the offer beat (already built; leave as is). Cell B = clips **08–25**: **"Any 2 for ₹699" is readable within the first 1–3 seconds** (on screen by ~1.0s, held until at least 3.0s, next to the hook and trust pill, never covering the product), then it comes back with the offer and holds to the last raw frame. Meta results will be compared A vs B, so keep the rest of the craft equal. If space is tight, cut a proof line, never the price. Before render, `grep -l "₹699" compositions/*.html` must find it.

**R10 · Engagement first.** The hook is the biggest, clearest text in the video and sits in the first shot's empty band, readable by 0.7s. Every later message gives a new reason to keep watching (question → answer, offer → proof). Lines are short; read the copy aloud and cut filler words before you cut the pace.

**R4 · The first 3 seconds sell what it is and why to trust Diorin.** By 0.7s the viewer can read *what it's for* (e.g. "The mangalsutra that goes with every saree, suit & kurti"). The trust signal ("Trusted by 2 Lakh+ customers") is on screen from **frame 0** (it's also the thumbnail). Goal: 50–60% of viewers still watching at 3s; read it from Meta's 3-second video plays after launch.

**R5 · Every ad has one scroll-stopping signature move**, from the menu below, timed to a moment in the footage. Variants for the same ad-set test must use **different** signature moves or hooks, and change only one thing at a time so the test reads cleanly.

**R6 · Brand.** Ivory text `#FCF8F1`, blush highlight `#F6C9D8` for the money word (price, "2 Lakh+", outfit words), deep mauve `#8E4F68` pills, Inter Medium/Bold from `~/Downloads/Diorin/Diorin_Assets/FONT/`. **No logo by default** (Mehul 2026-10-12); the pill carries the Diorin icon. `Logo_White.png` / `Icon_White.png` are actually **black**: recolour to ivory before use. Text shadow plus a top/bottom shade only where captions sit; the middle of the frame stays untouched.

Blush text only sits over the dark shade or footage darker than mid-grey; over a light dress or wall it fails 3:1 contrast (V03 "?", 2026-10-12). Use ivory there.

**R7 · Safe zones (9:16, 1080×1920).** All text sits between y 250 and y 1536 (Reels top bar above, caption/CTA UI below), x 60–1020.

**R8 · Claims.** Only use claims on the allowed list in `01-Diorin/Diorin/ads-research/Relaunch Plan/01-campaign-plan-full-funnel-inr-account.md` §0 (as of 2026-10-10: 18K gold plated · daily wear · Free delivery · COD · 5-day exchange · Trusted by 2 Lakh+ customers · live price). Never: warranty, anti-tarnish, waterproof, "real gold". Run `verification-before-shipping` on any new number. "Diwali" wording stops after 31 Oct.

## Signature-move menu (R5)

| Move | What it does | Best moment |
|---|---|---|
| Outfit underline sweep | Blush underline draws under each highlighted word, one by one, while the line holds | Hook line with a list (saree / suit / kurti) |
| Question → price pop | Question alone on one shot; on the cut, the price lands big with a back-ease and one pulse | Cut into the jewellery close-up |
| Proof stack | Reasons-to-buy build one by one in ivory rows and stay together | Product-in-hand or neck shot with an empty band |
| Trust pill from frame 0 | Mauve pill with the Diorin icon, one small breath at ~1.2s | Always, for the first shot |
| Strike-through price | MRP crossed out, live price slides in (only if the PDP shows the strike) | Price beat |
| POV line | "POV: …" first-person hook (see Relaunch file 02 hooks) | Opening shot with a person |
| Counter tick | Number counts up to the proof figure (2 Lakh+) | Trust beat with an empty band |
| Pendant spotlight | Soft vignette that darkens around the pendant (never over it) | Neck close-up |

Search the HyperFrames catalog before hand-building a new move: `hf catalog --query "<look>" --json`.

## Process (per raw clip)

0. Load `/hyperframes:hyperframes` (plugin). The CLI wrapper is `node ~/.claude/plugins/cache/hyperframes/hyperframes/<ver>/skills/hyperframes/scripts/plugin-cli.mjs` (call it `hf`). Never `npx hyperframes` directly. Node ≥ 22.
1. **Probe:** `python3 -I .claude/skills/diorin-video-editing/scripts/product_map.py <raw.mp4> <scratch>/map`, then read `product-map.png`. Write a table: shot · time · product y-range · empty bands.
2. **Plan (show Mehul when it's a new hook):** copy lines → messages, one per shot (R2 timing check), the band each sits in (R1), the signature move (R5), and claim check (R8).
3. **Scaffold:** `hf init "<project>" --non-interactive --example=blank --skill=general-video` next to the raw footage (outside the vault). Clone the raw with `cp -c` into `assets/`, copy the fonts, then copy `template/` over the project and edit:
   - `index.html`: root and video `data-duration` = clip length; host `data-start`/`data-duration` = message windows. Tracks: video 0 · graphics 1 (trust, cta) · captions 2.
   - `compositions/captions.html`: one `.msg` clip per message; set each message's `top`/`height` to its empty band.
   - `compositions/trust.html` / `cta.html`: band positions per their shot.
4. **Check:** `hf check` must pass with 0 warnings. Then `hf snapshot --at <every shot's midpoint and every message's settled moment> --no-end --describe false` and **look at the contact sheet**: is the product fully visible, is the text readable, is it inside the safe zones?
5. **Preview:** `hf preview --background`, then open the Studio URL in the browser pane so Mehul can edit.
6. **End card:** `python3 -I .claude/skills/diorin-video-editing/scripts/add_endcard.py "<project>" "~/Downloads/Mangasutra Edit/_common"`, then `hf check` again (R11).
7. **Render:** `hf render --quality delivery -o "<raw folder>/Diorin-<product>-<offer>-<angle>-v<N>.mp4"`. Verify with ffprobe (1080×1920, 30fps, duration = raw, AAC present, loudness ≈ raw), and look at a 1.5fps frame sheet of the **rendered file**.
8. **Log:** a brief in `01-Diorin/Diorin/creative/briefs/YYYY-MM-DD-<topic>.md` (files, per-shot table, claims check, unknowns), plus one line in `creative/index.md`, then run `python3 05-Automation/vault-lint.py`. Media stays out of git.

Studio rewrites files (adds `data-hf-id`, may delete elements Mehul removed). Re-read a file before patching it, and treat a deletion as his edit unless he says otherwise.

## Mangalsutra 25-clip batch (started 2026-10-12)

- **Raw:** `~/Downloads/Mangasutra Edit/NN.mp4` (01–25). **Clip 02 is already edited (v3, now `batch/V02`); never redo its captions.** Old v1–v3 and pre-end-card renders sit in `_superseded/`.
- **Hooks:** `~/Downloads/Diorin Creative/_edits/MS-25-hooks.md`, the **top block "copy v4" (FINAL for the team)**. Video NN uses hook NN. Strip emoji (R9). If 4 lines don't fit the clip at R2 pace, merge or cut lines and record the cut in that project's `BRIEF.md`.
- **Projects:** `~/Downloads/Mangasutra Edit/batch/VNN/` (HyperFrames project; `BRIEF.md` ends with `READY` or `BLOCKED: <reason>`).
- **Renders:** `~/Downloads/Mangasutra Edit/renders/Diorin-MS-VNN-<move>.mp4`.
- **Progress index (single source of truth):** `~/Downloads/Mangasutra Edit/EDIT-INDEX.md`, one row per clip with status `todo → in progress → built (READY) → rendered → approved`, or `blocked`. Only the orchestrator (main session) edits it: mark `in progress` before spawning an agent, update it when the agent returns. After a crash, resume from this file.
- **Rendering is Mehul's (owner 2026-10-12):** the batch does NOT render. Finish each project to `READY` with the end card added and `hf check` passing, and keep the projects open in the Studio browser so he can review and render later. Status stops at `built (READY)`; Mehul moves it to rendered or approved.
- **Studio for Mehul:** one server per project, port 3100 + clip number, started by `sh "~/Downloads/Mangasutra Edit/open-studio.sh" [VNN ...]` (only READY projects; `--stop` stops all). The browser pane holds about 7 tabs, so keep the newest READY projects open there and point Mehul to `STUDIO-LINKS.html` for the rest. **Keep at most ~7 Studio servers running** while sub-agents work (each about 260 MB; swap hit 14 GB with 12 servers plus 3 agents). Stop the ones not in the pane with `hf preview <project> --stop`.
- **"continue" means:** take the next 3 `todo` clips in the index (in number order, skipping 02) and start 3 sub-agents in parallel with this skill. Do not re-ask the brief. When all 3 finish, add the end card (R11) to each, run `hf check`, open them in Studio, update the index, and report a short table (no render). Mehul does not repeat the instructions.
- **Autonomy:** Mehul said (2026-10-12) to keep going round after round without waiting for his prompt until all 25 are built. After each round, report a short table and start the next round straight away.
- **Sub-agent prompt must carry:** the clip path, the full hook text, the project path, the assigned signature move (distinct from the other agents in the same round and from neighbouring clips), this SKILL.md path to read first, the plugin CLI path, and "no render, no preview".

## Batch of many clips (e.g. 22 videos)

**Parallel capacity on Mehul's Mac** (M1 Pro, 10 cores, 16 GB; measured 2026-10-12 on the 11s v3 project):

| Job | Peak RAM | CPU | Time |
|---|---|---|---|
| 1 render, auto (4 workers) | 2.1 GB | ~9 of 10 cores | 28s |
| 2 renders at once, `--workers 2` each | 2.1 GB total | ~9 cores | 48s for both (≈ same throughput as one after the other) |
| `snapshot` (4 frames) / `check` | ~1.3 GB | ~1.6 cores | ~9s |

Swap was already ~14 GB used before any render, so memory is the risk. Rule: **max 3 sub-agents** building at once (4 only with Dia, Brave, Notion and Antigravity closed), **renders one at a time** through a single queue (a parallel render gains about 15% and doubles the memory spike), and **one** `hf preview` server for the whole batch, not one per agent.

**Batch flow: build all, render last** (owner decision 2026-10-12):
1. **Pilot:** build, check and render **one** clip end to end first. Mehul approves it, which proves the template and the pacing before 24 more copies of a mistake exist.
2. **Build phase:** sub-agents (max 3 at a time) do steps 1–4 for every other clip. Steps 5–6 (preview, render) are skipped. Each agent leaves a `snapshots/contact-sheet` and `hf check` passing, and writes `READY` or `BLOCKED: <reason>` at the end of its `BRIEF.md`.
3. **Review phase:** Mehul reviews contact sheets (one per clip) and, for any he doubts, the Studio preview (one server; switch projects in Studio). A fix that applies to many clips is fixed in the template rule here and re-applied, never patched clip by clip.
4. **Render phase:** one queue, one render at a time, only `READY` projects, after Mehul's go. About 30s per 11s clip, so 24 clips ≈ 12–15 min; it can run unattended:
   ```bash
   for p in "<batch folder>"/*/; do grep -q "^READY" "$p/BRIEF.md" && (cd "$p" && hf render --quality delivery -o "$(basename "$p").mp4"); done
   ```
   Then verify every output (ffprobe + a frame sheet of each rendered file) and log one brief for the batch.

Run step 1 for **all** clips first, then group them by shot pattern (card-in-hand opener, model opener, neck close-up, and so on). Give each group a hook × signature-move combination so the set covers distinct test cells. Show Mehul a one-table plan (clip · hook · move · ad-set cell) before building. Then build, check and render clip by clip. The names carry the test cell: `Diorin-MS-Any2-699-<hook>-<move>-v1.mp4`.

## Reference build

v3 mangalsutra ad: `~/Downloads/Mangasutra Edit/batch/V02/` → `renders/Diorin-MS-V02-proof-stack.mp4` (with end card). Brief: `01-Diorin/Diorin/creative/briefs/2026-10-12-mangalsutra-any2-699-hook-video.md`. `template/` here is that build with Studio IDs stripped.
