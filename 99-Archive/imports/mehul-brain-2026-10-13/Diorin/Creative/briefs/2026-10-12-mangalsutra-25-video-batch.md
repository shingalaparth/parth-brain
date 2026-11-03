---
title: Mangalsutra 25-video ad batch (HyperFrames)
type: creative-brief
status: active
updated: 2026-10-12
---

Index for the 25 mangalsutra ad edits (9:16, Meta) built with the `diorin-video-editing` skill. The media and projects stay outside the vault.
Up: [creative index](../index.md)

## Where things are (local, not in git)

- Projects: `~/Downloads/Mangasutra Edit/batch/V01…V25/`. Each has `BRIEF.md` (shot map, timeline, copy cuts, claims check).
- Tracker: `~/Downloads/Mangasutra Edit/EDIT-INDEX.md` (source of truth). Studio: `sh open-studio.sh` starts one server per project (port 3100+NN); links are in `STUDIO-LINKS.html`.
- Shared end card and whoosh: `_common/`. Renders: `renders/`. Mehul renders; the batch does not.
- Hooks: `~/Downloads/Diorin Creative/_edits/MS-25-hooks.md` (copy v4). Clip NN uses hook NN; V02 uses its own v3 copy.

## Test design: price timing

- **Cell A (V01–V07):** "Any 2 for ₹699" shows after the "Buy 1 Get 1 FREE" offer beat.
- **Cell B (V08–V25):** the price is readable within the first 1–3s, then returns with the offer.

Everything else stays equal: the trust pill from frame 0, the product never covered, readable pace, the Sanskruti by Diorin end card with whoosh, and no emoji. Compare 3-second plays, CTR and CPA by cell after launch. The result is unknown until spend is in.

| Clip | Cell | Signature move / notes | Diwali wording (stop after 31 Oct) |
|---|---|---|---|
| V01 | A | Outfit underline sweep |  |
| V02 | A | Trust pill + question → ₹699 + proof stack (v3) |  |
| V03 | A | Question → offer pop (Buy 1 Get 1 FREE) |  |
| V04 | A | 1 + 1 double reveal | yes |
| V05 | A |  |  |
| V06 | A | Golden shimmer sweep (hook + FREE) | yes |
| V07 | A | Two-tag split → offer tag | yes |
| V08 | B | 'Mil gaya!' stamp. Price chip 0.80–4.17s, returns 6.95s → end. Copy: 'season ke liye perfe |  |
| V09 | B | Kinetic rhyme (pyar/inkar chips). Price chip 0.75–3.83s + offer card to end. Copy: 'Buy 1  |  |
| V10 | B | Chat bubbles (typing dots → hook → reply 'Any 2 for ₹699?!'). Price 1.2–3.9s + 4.8s → end. |  |
| V11 | B | Price counter slam (₹699 counts 0.10–0.60s, slams; repeats on close card). Copy: 'availabl |  |
| V12 | B | Draining deal bar (100%→8%, pulse on 'Diwali only'). Price from 0.75s → end (jumps band on | yes |
| V13 | B | Search bar (typed hook → 'Found it.' card with ₹699, flips to Buy 1 Get 1 FREE). Price 0.8 |  |
| V14 | B | Style toggle (Simple⇄Classic, Daily wear⇄Occasions → fills to Buy 1 Get 1 FREE). Price 0.7 | yes |
| V15 | B | Karwa Chauth moon ring (gold ring draws around ₹699 disc 0.8–1.75s; small ring around FREE |  |
| V16 | B | Style slot reel (minimal/classic/festive/everyday → 'style.' + blush tick at 1.05s). Price |  |
| V17 | B | Double-take echo ('Double' splits + snaps back, then 'One price. |  |
| V18 | B | Gift list tick ('Karwa Chauth gift' card, drawn tick + 'sorted.' stamp). Price 0.42–3.93s  |  |
| V19 | B | Two typefaces meet (Inter 'Modern designs.' ⇄ Times Italic 'Traditional meaning.' + gold h |  |
| V20 | B | Receipt print ('Diwali shopping list / Mangalsutra × 2 / TOTAL Any 2 for ₹699' + DONE stam | yes |
| V21 | B | Split-flap price board ('Diwali price: Any 2 for ₹699' settles 1.06s; flips to FREE at 4.9 | yes |
| V22 | B | Balance scale ('Light / every day' ⇄ 'Pretty / every occasion' tips + levels; ₹699 drops o |  |
| V23 | B | Ticket tear ('Two Mangalsutras |  |
| V24 | B | Happiness gauge (needle 1×→2×, settles 1.15s; resolves to Buy 1 Get 1 FREE). Price 0.9s →  |  |
| V25 | B | Luxury lockup settle (DIORIN / MANGALSUTRA letters glide in from a wide blur, gold rule; p | yes |

## Verified 2026-10-12

All 25 pass `hf check` with 0 errors and 0 warnings, run fresh at the end of the batch. Every project:

- has ₹699 on screen
- has the end card
- keeps the raw video length equal to the raw clip's frame count, with total = raw + 2.1s
- contains no emoji
- has a BRIEF.md ending in `READY`

The V01–V07 renders in `renders/` are older than later fixes, V02's in particular (emoji removed). Re-render before use.

## Unknown

- Meta performance by cell is not measured yet.
- Several clips carry 13–16 words on screen in later shots, over the ~12 guide; each BRIEF.md flags its case.
