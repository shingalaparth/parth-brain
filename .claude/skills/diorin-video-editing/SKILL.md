---
name: diorin-video-editing
description: Edit raw Diorin jewellery footage into premium, scroll-stopping 9:16 Meta/Instagram ads. Two methods — PREMIUM (Mehul's skill look, HyperFrames; Parth's choice since 2026-10-13) and FAST (Pillow text cards + ffmpeg). Live diorin.com prices, hook on frame 0, price by 1 s, "worth it" features from the product page, text never on the jewellery or on eyes, Instagram safe zone, frame-checked, logged in the video registry. Use whenever Parth asks to "edit these videos", "make ads from these clips", "make premium", "use Mehul's skill", "make the next batch", "fix this video", "category / hook / vox pop / motion video", or hands over footage plus hooks.
---

# Diorin video editing

Built over 80 videos (READY-25, BATCH-2, MOTION, READY-25-PREMIUM, 2026-10-12/13). Two ways to make the same ad:

| Method | Look | Speed on this PC | Use when |
|---|---|---|---|
| **PREMIUM** (default for new work) | Mehul's skill: ivory captions on the footage, blush price, cream proof pills, ivory Shop-now button, white flash into the end card | ~3.5 min per video (build + check + render), **one at a time** | Parth asks for premium / Mehul's skill / "best quality" |
| **FAST** | cream cards + rose pills drawn with Pillow | < 1 min per video, parallel OK | quick tests, many variants, category formats (Which one / Guess price / Beat cut / Vox pop), motion promo |

## Where things are (this Windows PC)
| What | Path |
|---|---|
| Footage + Gemini analysis | `E:\Z temps\Diorin Creative\` (Track 1–9, Influencer Reel; `INDEX.md`, `_analysis\`) |
| Tools (working copies) | `E:\Z temps\Diorin Creative\_edits\_tools\` — snapshots in `scripts/tools/` here |
| Premium workspace | `_edits\_hf\` — `ANALYST-BRIEF.md`, `analysis\R25-NN.json` (shot maps), `specs\`, one HyperFrames project per video, `_render-tmp\` |
| Outputs | `_edits\<BATCH>\` (e.g. `READY-25-PREMIUM\`) + `_check-frames\` (4-fps sheets) + `REPORT.md` |
| **Registry of every video** | `_edits\VIDEO-REGISTRY.csv` — **read before choosing footage** |
| Music | `_edits\_music\` (38 Mixkit tracks, all used at least once → reuse across batches, unique within a batch, or `scripts/make_music.py`) |
| Fonts | `_edits\_tools\fonts\` Inter Medium/SemiBold/Bold/ExtraBold (rsms/inter v4.1, OFL); Georgia for FAST hooks |
| Logos | `D:\Editing Project\Diorin\Logo\` (`Logo_Color.png` = rose; `Logo-Black.png` is actually **cream**; icon = top 425 px of it) |
| Brain | `35-Work-for-Others/diorin/` (hot, context, execution, footage map, backlog) |

Tools: ffmpeg/ffprobe, Python 3.12 + Pillow + numpy (`PYTHONIOENCODING=utf-8` — ₹ breaks cp1252), Node 22 + `npx.cmd --yes hyperframes@0.8.151` (HyperFrames skills in `~/.claude/skills/hyperframes*`).

## Rules (check every one before calling a video done)
**R1 · Nothing on the jewellery, nothing on eyes.** Place text **per shot** from a shot map: product y-range (+ `product_parts` when pieces are far apart) and face-free bands. A caption may move at a cut (max 2 positions per message). Chin, neck, forehead, hair are OK; eyes never.

**R2 · First 3 seconds sell it.** Hook fully visible on **frame 0** (no fade-in), biggest text in the video, ≤ 12 words on screen in 0–3 s. **Price readable by ~1 s, held ≥ 3 s** (move it after the hook only when the frame has no room). Each message stays ≥ max(1.3 s, words ÷ 3 + 0.6 s); lines enter whole (rise + fade), never word by word.

**R3 · Message order.** hook → live price (+ strike + % OFF) → "worth it" rows (features from the product page) → `COD · Free delivery · 5-day exchange` + **Shop now →** → Diorin end card. Every message gives a new reason to keep watching; never show the same message 3 times.

**R4 · Prices only from the live site.** `https://diorin.com/products/<handle>.js` on render day; % OFF = (compare − price) / compare **rounded down**; variant `available` in the colour shown. Collections: "<Label>, starting at ₹<lowest available>".

**R5 · Claims (Parth 2026-10-13).** Features **only when that product's own page states them**: Anti-tarnish, Waterproof, Lightweight, Everyday wear, Adjustable (+ plain design facts: "Double layer", "Pearl detailing", "Necklace + earrings"). "18K gold plated" only where the page says it. **Never** Stainless steel, Hypoallergenic, warranty, "lasts / never take off", other lakh numbers, competitor or luxury names, "best / #1" unless proven. (Mehul's relaunch plan bans anti-tarnish/waterproof — Parth chose the website wording for now.) No emoji in our text.

**R6 · Clean cut.** 10–20 s of footage + 3 s end card (8–9 s is acceptable when the source has no more clean footage — never pad with repeats). Best product moment first. Remove: flash shots < 0.4 s (especially at frame 0), split screens / collages / phone mock-ups, light leaks, white flashes, whip / warp / page-curl transitions, black frames, third-party or movie/meme clips, burned prices, readable customer names. Never change speed.

**R7 · Creators.** Their **burned-in captions stay**, and our captions do not show while theirs are on screen. Keep a creator's real voice (music low under it, fade the voice at a sentence end).

**R8 · Safe zone.** Prefer y 270–1250, x 65–1015 (Meta Reels ads: top 14 %, bottom 35 %, sides 6 %). Hard limit y 250–1536 (Mehul's R7) when the jewellery fills the middle.

**R9 · Brand.** No logo on the footage. Premium palette: ivory `#FCF8F1`, blush `#F6C9D8` (money word, over dark shade only), mauve `#8E4F68` (pills, % OFF chip, button text); Diorin rose `#BC8A97`, cream `#FBF6F1`, ink `#2B2024`. End card = current Diorin design (rose logo, framed product still, name, price + strike + % OFF, Shop now · diorin.com, COD line, Trusted by 2 Lakh+), all inside y 290–1230, 3 s, white flash + whoosh on the cut. Never the Sanskruti outro on diorin.com ads.

**R10 · Trust pill** "Trusted by 2 Lakh+ customers" from frame 0 only in **some** videos (Parth) — e.g. same-product pairs with / without it as a test.

**R11 · Variety.** A new video = new footage, a new product or a new format; unique music within a batch; no near-copies. A new motion video must not repeat a piece already in a motion video.

**R12 · Product matching.** Name a product only after comparing frames with the diorin.com photos; unsure → collection landing. Lookbooks get a **hero product** (the piece the hook is about).

**R13 · Dated wording.** "Diwali Sale" one setting (`SALE` in `v4_render.py`) — remove after 31 Oct. Karwa Chauth / Bhai Dooj copy only until their pause dates (brain tasks).

## PREMIUM process (a batch)
1. **Read first:** brain `35-Work-for-Others/diorin/Diorin hot.md`, `VIDEO-REGISTRY.csv`, backlog. Ask Parth everything **before** starting; give him the **exact number** of videos.
2. **Shot maps (parallel agents, read-only):** brief `_edits\_hf\ANALYST-BRIEF.md` → `analysis\<ID>.json` (clean `segs`, shots with product y/x, `product_parts`, `free_bands` + bg, `creator_text` windows, `speech`, end-card `still`). 3 agents × ~8 videos.
3. **Hero products** for lookbooks (one agent): frame vs site photo, live price, page features.
4. **Copy:** add each video to `COPY` in `hf_plan.py` (slug, product, music, lead + big hook with `[highlight]`, rows from the page, optional `voice`, `no_name`).
5. **Plan:** `python hf_plan.py <ID…>` → `specs\<ID>.json`. Read the printed windows; hand-fix a spec when a plan looks wrong (hook/price positions, split CTA `hold` + `cont`).
6. **Pilot one video**, look at its 4-fps sheet + 3 full frames, then build + render the rest **one at a time** in the background: `python -u hf_build.py all <ID…> > run.log`.
7. **QA every 4-fps sheet** (or 2 reviewer agents): nothing on the jewellery, no text on eyes, no overlapping blocks, nothing cut at the edge, caption price = end-card price. Fix → re-plan/patch → re-render only those videos.
8. **Log:** `premium_report.py` (REPORT.md + registry rows), brain execution note + done task + a line in `Diorin hot.md`, `brain.py check` (no git commit unless Parth asks).

## FAST process (a batch)
Spec JSON + `batch2_render.py` (`prices`, `render <ID|all|cat|hook>`) or `ready25_render.py`; one video fix: `fix_render.py` / `v4_render.py` (single product with value card). Same rules R1–R13; QA with a 1-fps sheet + 4 fps around every reveal.

## Keep it fast (lessons 2026-10-13)
- **Get block heights right before rendering:** price ≈ 300 px (name + price + strike line), no-name 235, compact one-row price 140, rows 116 each, CTA 285 (lite 176), hook 175. Under-sizing the price block cost a full 25-video re-render.
- **8 GB RAM → one HyperFrames render at a time** (~2.5 min + ~1 min build/check). 25 videos ≈ 1.5 h.
- **C: is nearly full** → HyperFrames temp + frame cache go to E: (`hf_build.py` sets `TEMP`/`TMP` and `--frames-cache-dir`). Free C: when possible.
- Selfie / portrait shots rarely have a face-free band → end the cut on a close-up so the CTA has room; drop optional name lines over faces.
- Pilot one video, QA, then batch. Fix the planner/template, not one video at a time.
- `hyperframes check` must show 0 errors, 0 warnings, contrast pass — sub-compositions must not carry `html,body` CSS (it makes the layer opaque).

## Working with Parth
- He wants it **simple and premium**, not long plans. Answer exactly what he asks (counts first), then act.
- Ask all questions **before** starting; then work unattended and finish everything (he leaves).
- Show **one video** for review before changing many.
- All videos of a batch **in one folder**; music versions only; names that show the format; a registry row for every video; report with counts at the end.
- Never write in `E:\Business\Brains\mehul_brain` (read-only). Live Meta account changes need Mehul's OK.

## Scripts here
- `scripts/tools/` — snapshots (2026-10-13) of every tool: `hf_plan.py`, `hf_build.py`, `premium_report.py`, `ANALYST-BRIEF.md` (premium); `ready25_render.py`, `batch2_render.py`, `fix_render.py`, `v4_render.py`, `motion_promo.py`, `registry_build.py` (fast). The working copies in `_edits\_tools\` are the ones to run (they import each other: hf_build → v4_render → fix_render → batch2_render → ready25_render).
- `scripts/product_map.py` — shot cuts + a gridded frame per shot.
- `scripts/make_music.py` — synthesized music bed when no licensed track is left.
- The 2026-10-12 HyperFrames mangalsutra template from Mehul's vault is archived in `99-Archive/skills/diorin-video-editing-hyperframes-2026-10-13/` (reference only; the premium look above is built by `hf_build.py`).
