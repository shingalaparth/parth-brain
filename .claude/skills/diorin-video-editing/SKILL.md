---
name: diorin-video-editing
description: Edit raw Diorin jewellery footage into scroll-stopping 9:16 Meta ad videos — default Pillow text cards + ffmpeg; "premium" = Mehul's skill look built with HyperFrames (see "Premium look"), live diorin.com prices, hook + double hook in the first 3 s, text that never covers the product, frame-checked, logged in the video registry. The method used for the first 54 Diorin videos (READY-25, BATCH-2, MOTION-01). Use whenever Parth asks to "edit these videos", "make ads from these clips", "make the next batch", "category videos", "hook videos", "vox pop edit", "motion video", or hands over footage plus hooks.
---

# Diorin video editing (Pillow + ffmpeg method)

Parth's standard method (2026-10-13). It replaced the HyperFrames workflow from Mehul's vault (archived in `99-Archive/skills/diorin-video-editing-hyperframes-2026-10-13/`). No framework: Python cuts the clips with **ffmpeg**, draws every text card as a **Pillow PNG**, overlays them with ffmpeg, adds a Diorin end card and music, then checks frames. One spec JSON per batch drives everything, so a whole batch renders unattended.

## Where things are (this Windows PC)
| What | Path |
|---|---|
| Footage, analysis, outputs | `E:\Z temps\Diorin Creative\` (Track 1–9, Influencer Reel; `INDEX.md` + `_analysis\` = one Gemini report per clip) |
| Renderers + specs | `E:\Z temps\Diorin Creative\_edits\_tools\` |
| Outputs | `E:\Z temps\Diorin Creative\_edits\<BATCH>\` + `_check-frames\` + `REPORT.md` |
| **Registry of every video made** | `E:\Z temps\Diorin Creative\_edits\VIDEO-REGISTRY.csv` — **read before choosing footage** |
| Music | `E:\Z temps\Diorin Creative\_edits\_music\` (Mixkit free licence; **all 38 used** → download new or use `scripts/make_music.py`) |
| Logos | `D:\Editing Project\Diorin\Logo\` (`Logo_Color.png` = rose; `Logo-Black.png` is actually **cream**) |
| Brain notes | Parth's brain `03-Work/diorin/` (hot, context, execution, footage map, backlog) |

Tools: ffmpeg/ffprobe (winget), Python 3.12 + Pillow + numpy. Run Python with `PYTHONIOENCODING=utf-8` (₹ breaks cp1252). Fonts: Georgia Bold / Bold Italic (hooks), Segoe UI Bold / Semibold / Black (prices, stamps) — Arial has no ₹ on some systems.

## Rules (check every one before calling a video done)
**R1 · The product is never covered.** Before placing text, look at a 1-fps contact sheet (or `scripts/product_map.py`) and choose, per video, whether the price card sits **top or bottom** (`price_pos`, `price_y`). Product clear in every QA frame.

**R2 · Hook + double hook in the first 3–4 s.**
- **H1 0–1.5 s:** the strongest product moment moved to frame 0 + a slow punch-in zoom (1.12→1.0) + a ≤6-word line.
- **H2 1.4–3.6 s:** a second, different reason to stay — the live offer pill "DIWALI SALE · X% OFF ₹price ~~₹compare~~" or proof. Never the same as the strip.
- Then: product on body by 3 s, price card from ~3.8 s to the end card, strip `COD · Free delivery · 5-day exchange`, cream logo bottom-right.

**R3 · Offer and prices only from the live website.** Read `https://diorin.com/products/<handle>.js` on render day (`prices` command). % OFF = (compare − price) / compare **rounded down** (same as the site badges). Collection videos: "<Category> from ₹<lowest available price>". Never invent an offer (e.g. "50% off" did not match the real strikes). Variant must be `available` in the colour shown.

**R4 · Claims (Parth 2026-10-13).** Allowed: Free delivery · COD · 5-day exchange · Trusted by 2 Lakh+ customers · live price/strike/% OFF · product features **only when that product's own diorin.com page states them**: Anti-tarnish, Waterproof, Lightweight, Everyday wear, Adjustable (plus plain design facts like "Double layer", "Pearl detailing"). "18K gold plated" only where the page says it (1 of 57 checked pages does). **Never**: Stainless steel, Hypoallergenic, warranty, "lasts"/"never take off", other lakh numbers, competitor or luxury-brand names, "best/#1/most-ordered" unless proven. (Mehul's relaunch plan bans anti-tarnish/waterproof — Parth chose the website wording for now.) Check burned-in creator captions too (one said "the kind of gift she never takes off" → clip rejected).

**R5 · Cut the footage for the ad.** 10–20 s total (+3 s end card). Move the best moment first, drop dead time, split-screen/collage/blur transitions, burned prices, third-party logos, meme/film clips. Keep a creator's real voice (music low under it); otherwise replace every film/pop song.

**R6 · Brand look.** Rose `#BC8A97` (pills, badges, buttons) · deep rose `#8E5A68` · cream `#FBF6F1` (cards, end card) · ink `#2B2024`. Every video ends on the **Diorin end card** (3 s, cream, rose logo, product still in a rose frame, price + strike + % OFF, "Shop now · diorin.com", "Trusted by 2 Lakh+ customers"). Never the Sanskruti outro on diorin.com ads.

**R7 · Safe zones.** 1080×1920. Key text between y≈240 and y≈1650, x 56–1024; bottom ~15% only for the strip/logo.

**R8 · No emoji on screen.** Use type, colour, stamps, underlines.

**R9 · Variety, not near-copies.** Hook-only swaps on the same footage count as one creative for Meta. A new video needs new footage, a new product or a new format. **Every video gets its own music track.** A new motion video must not repeat a jewellery piece already used in a motion video.

**R10 · Match the product to the website photo.** Before naming a product, put the frame next to the diorin.com catalog photos (download per collection) and only use exact matches. Unsure → land on the collection page instead.

## Formats (pick a different one per video in a batch)
| Format (renderer) | Hook style | What happens |
|---|---|---|
| Single product (`ready25_render.py` / `batch2 single`) | cream serif card | H1 card + offer pill → price card → end card |
| **A · Which one is you?** (`batch2 which`) | bold rose blocks | 3 different products, numbered 1·2·3, each with its own price card; "1, 2 ya 3? Comment karo." |
| **B · Guess the price** (`batch2 guess`) | tilted sticker "Galat hoge." | "₹ ? ? ?" → reveal + rose % OFF stamp per product |
| **C · Gold or silver / beat cut** (`batch2 beat`) | POV bar | 0.9-s cuts across 3 products with label chips, punch on every cut, "FROM ₹X · UP TO Y% OFF" stamp |
| Sets | serif card + sub | like A with "SET" badges |
| **Vox pop guess-the-price** (`batch2 vox`) | sticker | real reactions + big subtitles, zoom punches, red "GALAT!" stamp + synthesized buzzer on the wrong guess, freeze-frame "ASLI PRICE" reveal + ding; cut wrong prices, "30% off" lines, memes |
| Hook styles for singles | `card` · `bold` · `sticker` · `pov` + optional payoff stamp | e.g. "Paisa ya ring?" → "OBVIOUSLY RING." |
| Motion promo (`motion_promo.py`) | big live price builds digit by digit | cut-out website photos on a podium/bust, sparkle burst, button morph, end card. Cut-outs: white-background packshots → flood-fill white matte (or rembg if available). |

Naming: `CAT-<RING|EAR|NECK|BRAC|SET>-<A WhichOne|B GuessPrice|C GoldOrSilver>`, `HOOK-<nn>-<HookIdea>`, `NN-<Product>-<Angle>` (single), `MOTION-<nn>-<Idea>`.

## Process (a batch)
1. **Read first:** brain `03-Work/diorin/hot.md`, the registry CSV, `03-Work/diorin/strategy/remaining-footage-backlog.md`. Pick footage nobody used.
2. **Shortlist:** from `INDEX.md` + `_analysis\` reports (status usable, product clear). Make 1-fps contact sheets of every candidate and **look at them** (transitions, burned text, where the product sits).
3. **Match products** to website photos (R10); get handles + colours; skip out-of-stock colours.
4. **Write the spec JSON** (copy `batch2_specs.json`): per video `id, fmt, h1, h1_style, h1_sub?, payoff?, music (unused), items[{row, src, segs [[in,out],...], handle, color, label}]` or `segs + handle|collection` for singles, `price_pos`, `h1_y`, `voice`.
5. **Prices:** `python batch2_render.py prices` (writes `batch2_prices.json` from the live site).
6. **Test one per format** (`render <ID>`), look at `_check-frames\<ID>-check.jpg` (9 frames: 0.1, 0.8, 2, 3, 4.5 s, middle, before end card, end card). Fix the spec, not the output.
7. **Render all** in the background (`render all`), then **check every sheet**: hook readable, product never covered, first frame clean, price = live PDP, no banned words, stamp fits, end card right.
8. **Verify files:** ffprobe 1080×1920, 30 fps, AAC; loudness ≈ −14 to −18 LUFS mean.
9. **Log:** `REPORT.md` in the batch folder, `python registry_build.py` (registry), EDIT-LOG rows; in the brain: an execution note in `03-Work/diorin/execution/`, a done task with evidence in `02-Planning/tasks/`, update `03-Work/diorin/hot.md`; run `python 90-System/tools/brain.py check`; commit.
10. **Report to Parth:** how many made, where, what to check before spending, how many more fully-different videos remain.

## Premium look — Mehul's skill style (READY-25-PREMIUM, 2026-10-13)
When Parth asks for "premium" / "Mehul's skill": captions straight on the footage (ivory Inter + soft plum shade only behind the text), blush money word, cream proof pills, ivory **Shop now →** button, optional mauve trust pill, no logo on footage, Diorin end card with white flash + whoosh. Built with **HyperFrames** (`npx --yes hyperframes@0.8.151`, skills in `~/.claude/skills/hyperframes*`), driven by our scripts:
1. **Shot maps** (parallel agents, read-only): `_edits\_hf\ANALYST-BRIEF.md` → `_edits\_hf\analysis\R25-NN.json` (clean segments without flashes/collages/leaks, per-shot product y-range, `product_parts`, face-free `free_bands`, creator-text windows, end-card still).
2. **Copy + placement:** `_tools\hf_plan.py` (hook / product / rows per video in `COPY`) → `_edits\_hf\specs\R25-NN.json`. Order: hook on frame 0 → price by 1 s (held ≥ 3 s) → worth-it rows → COD · Free delivery · 5-day exchange + Shop now. Each block goes in a band free in every shot it spans (face-free bands first); it may move at a cut (max 2 positions); Mehul's safe zone y 250–1536.
3. **Build + render:** `_tools\hf_build.py all R25-NN` → HyperFrames project `_edits\_hf\R25-NN\` (captions + trust sub-compositions), `hyperframes check` must pass with 0 warnings and WCAG AA contrast, render, music + whoosh mix, 4-fps sheet. Report: `_tools\premium_report.py`.
4. **QA:** look at every 4-fps sheet (or 2 reviewer agents): nothing on the jewellery, no text on eyes, no overlapping blocks, caption price = end-card price.
Lessons: 8 GB RAM → **one render at a time** (~2.5 min); C: nearly full → HyperFrames temp + frame cache on E: (`_edits\_hf\_render-tmp`, set in `hf_build.py`); reserve each block's real height (price block ≈ 300 px, compact one-row price 140 px) or it overlaps the hook/faces; selfie shots rarely have room — end the cut on a close-up for the CTA.

## Working with Parth
- Ask all questions **before** starting; then work unattended (he leaves). No mid-run questions.
- One output folder per batch; music versions only (unless asked); names that show the format; a CSV/registry row for every video.
- When prices change on the site, re-run `prices` + `render` — specs stay the same.

## Scripts here
- `scripts/product_map.py` — shot cuts + a gridded frame per shot (find empty bands). `python scripts/product_map.py <clip.mp4> <out_dir>`
- `scripts/make_music.py` — synthesized royalty-free music bed (pop / airy / groove / lofi) when no licensed track is left. `python scripts/make_music.py <out.wav> <seconds> <style>`

Renderers (working copies, not duplicated here): `ready25_render.py`, `batch2_render.py`, `motion_promo.py`, `registry_build.py` in `E:\Z temps\Diorin Creative\_edits\_tools\`.
