---
id: e5a888f2-3245-441e-b5a2-96b1ce2c6200
title: "Avatar creatives - 6 Diorin videos (Married x3, Burned Once x3)"
type: execution
summary: "2026-12-03: six avatar videos made and re-made after Parth's review (new clips in Burned 1-3, avatar first in every video, voice fixed: 'Dee-orin', 'ay-teen karat', English numbers); all frame-checked, -14 LUFS, in one FINAL folder; not posted; script claims still need Parth's decision."
area: diorin
up: "[[Avatar 1-2 Married and Burned Once execution|Avatar 1-2 Married and Burned Once execution]]"
status: active
created: "2026-12-03"
updated: "2026-12-03"
visibility: private
---
Up: [[Avatar 1-2 Married and Burned Once execution|Avatar 1-2 Married and Burned Once execution]]

# Avatar creatives - 6 Diorin videos (Married x3, Burned Once x3)

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

## What was asked (owner-confirmed, Parth 2026-12-02 and 2026-12-03)
- Six Diorin "avatar creatives" from `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 1-2\Script.txt`: Married Women Avatar 1-3 (face = `track 5\IMG_3218`), Burned Once Avatar 1-3 (face = `track 5\IMG_3249`). Footage: track 5 (avatars) + hands/mangalsutra from the 6th shoot (no faces). HyperFrames, MLabs method, clips judged by frames, minimal clip reuse.
- Cut every moment where the avatar on screen is speaking; each clip must fit its script line (e.g. `IMG_3210` worn chain on "shine chali jaati hai").
- Review round (Burned 1-3): no smile on a problem line, no blurry clips, design and finishing get different clips, no "2 Lakh" phone screen at 7-9 s, no brand box under the BUY 1 GET 1 FREE line, replace named clips; **show the avatar at the start of every video**; use the Diorin editing skill.
- Voice round: "18K" must sound English, "4.5+" as "four point five plus customer rating", brand said right; check every part before making videos.

## Result (measured: every final file opened as 1 fps contact sheets, loudness measured)
Folder: `Avatar diorin creatives\FINAL\` (1080x1920, 30 fps, H.264 + AAC). Clip plan: `PLAN.md` (83 shots, 73 different clips, 0 problems; 10 clips appear twice, all with different seconds except the B avatar hands-to-chest clip `IMG_3255` in Burned 1 and 2).

| Video | Length | Size | Opens on |
|---|---|---|---|
| Married 1 - Shine Chali Jati Hai | 37.4 s | 88 MB | A face (3218) |
| Married 2 - Box Mein Ya Gale Mein | 42.8 s | 113 MB | A face (3222) |
| Married 3 - Har Look Ke Saath | 48.3 s | 121 MB | A face (3272) |
| Burned 1 - Sirf Design Kaafi Nahi | 42.4 s | 100 MB | B face (3236, cut before her smile) |
| Burned 2 - Photo Mein Kuch Aur | 43.7 s | 109 MB | B face (3278) |
| Burned 3 - Paise Waste Ho Jaayein | 43.7 s | 106 MB | B at her locker (3252, profile) |

- Sizes above = square-safe files (evening round).
- All six: -14.0 LUFS integrated, true peak -1.4 to -1.5 dBFS (measured).
- Voice: ElevenLabs Palak M (`PxwkR1hvdP8F80sNTjMh`, eleven_v4), one take each. Spoken spellings (owner-confirmed by ear from test clips): brand **"Dee-orin"**, 18K **"ay-teen karat"**, "one thousand plus orders", "four point five plus customer rating". Captions keep DIORIN / 18K / 1,000+ / 4.5+. Married 1 got back the script word "uski". Texts sent: `voice\tts\<id>.txt`; ElevenLabs flow "Diorin voice fixes - Married 3 lines for Parth to check".
- Caption timing: whisper alignment 89-106 words per video; Married 1 and Burned 2 use the exact ElevenLabs word times (`voice\<id>.words.json`) because whisper translated their Hindi into English.

## What changed in the review round (measured on frames)
- Burned 1: avatar shot cut at 1.9 s before the smile; design/finishing palm shots (2041, 2012, 2028); phone + card for "expectations"; B hands-to-chest (3255) on "koi fayda nahi"; offer on two Diorin cards (6th 2117), no box.
- Burned 2: avatar opening (3278 with a phone cutaway); "design" = tray of five designs (track 6 `IMG_3122`), "finishing" = bow macro (6th 1977); box-to-tray (t6 3117) on "order ka wait"; 3255 on "rehne do"; bow-knot palm (6th 2026); offer on two cards (6th 2116).
- Burned 3: opening at the locker (3252); tray of designs on "beautiful photos"; unboxing (3285) on "delivery ke baad", cut before she smiles, then a finish macro (6th 2096); pink DIORIN box (t6 3101) on "collection"; 3241 on "do lakh customers khush"; heart pendant (6th 2043) at the end. The phone clip 3247 (first 5 s show "Festival sale ends in 24 hours" and "2 Lakh+") is no longer used there.
- Married 2: opens on the avatar's face (3222) instead of hands.
- Track 6 (26 clips) analysed: `8 Shared\_Project Analysis\footage\track-6\` (no avatar in it; necks of other models, palms, trays, pink boxes). Kit support added (`t6:` clips in `build_video.py`, `plan_report.py`).

## Square-safe round (owner-confirmed ask, Parth 2026-12-03 evening)
- Ask: keep the 9:16 videos, but put every caption, the offer and the end-card text inside the middle 1:1 square, so one file works in Reels (9:16), Feed (4:5) and square (1:1) placements. Landscape left out (a 9:16 crop to landscape keeps only a thin strip).
- Done (measured on snapshots with the 1:1 and 4:5 boxes drawn): all text now sits in y 420-1250 (kit `avatar.css`; old look kept as `avatar.v5-reels.bak.css`). Moved low where text touched jewellery: Burned 1 "gold-plated mangalsutra designs", Burned 3 "order mat kijiye", Married 3 "1,000+ orders" + "4.5+". Offer shots in Married 1 and 3 zoomed in (crop) so the BUY 1 GET 1 FREE box sits above the pouches. Thin chains still pass behind some words in tray/palm shots (same as the approved version).
- Married 2 (Parth's notes, nothing else changed): 6-9 s = IMG_3282 washing at the sink (same clip as Married 1, same seconds); IMG_3217 slowed to 0.7x so it ends before her smile (~13.9 s); 14-16 s = IMG_3229 worried, rubbing her neck.
- Married 3: Parth: Diorin has 1,000+ orders **per day** (owner-confirmed); the line is now "one thousand plus orders per day" - two ElevenLabs takes made for him to pick; Take 1 went into the approved voice with `_diorin_shared/splice_line.py` (only that sentence changed; Parth said "do it fast" without picking, so the assistant chose Take 1). Old voice kept in `voice\_before_splice\`.
- Faces above the square (eyes cut only in the 1:1 view; picture left as is, Parth to decide): Burned 1 27-34 s, Burned 2 36-38 s, Burned 3 4-6, 11-12, 27-30 s, Married 2 33-37 s, Married 3 6-7 s.
- Previews of what Feed shows: `FINAL\_feed-previews\` (1:1 and 4:5, preview quality). Reels-only files kept in `FINAL\_archive\2026-12-03-reels-only-text\`.

## What went wrong and took so long (Parth asked, 2026-12-03) - interpretation, owner to judge
About 5 hours for the change round. Causes:
1. Voice made in full four times: digits "18K" and even "eighteen" were read as Hindi "aathara"; a guess "Diorina" from a voice-typed message; plain "Diorin" said "Daai-orin"/"Deoran". Fix: one short test clip with every brand word and number first, Parth picks, then full takes.
2. Full takes and renders were started before Parth checked the parts; renders had to be stopped.
3. Whisper/Scribe were used to judge pronunciation; they cannot. Only Parth's ear can.
4. Whisper translated two takes into English, breaking caption timing. Fix: always use ElevenLabs word times.
5. Clip problems found after rendering (similar sink clip, smile on "disappointing", repeated close-ups across videos, Married 2 not avatar-first) cost five extra renders. Fix: per-shot frame sheet + `plan_report.py` (no overlapping reuse) + avatar-first check before any render.
6. Renders ran in the renderer's low-memory mode (1 worker) with other heavy jobs alongside. Fix: `build_all.sh` then `render_fast.sh` (2 workers, low-memory mode off): ~4.5 min per 43 s video instead of ~5.5-9.
The checklist is saved for every AI in memory and in the kit README.

## Claims in the scripts (reported: team's wording, kept) - owner decision needed before posting
- "18K gold plating", "anti-tarnish finish": rule R5 allows a feature only when the product page states it; Mehul's relaunch plan bans anti-tarnish. Not checked against product pages.
- "Trusted by 2 lakh+ customers", "1,000+ orders, 4.5+ rating": unverified numbers.
- "Buy 1 Get 1 Free": site offer checked 2026-11-27 was any 2 for ₹699.
- End card: Diorin tear card; brain notes disagree on Diorin vs Sanskruti end cards (R9: never Sanskruti on diorin.com).

## Not done / unknown
- Nothing posted or sent; no Meta upload. Registry rows added (`AV-M1` … `AV-B3`).
- Parth checked the brand/number parts by ear; the full voices were not listened to end to end by the assistant (it cannot hear audio).
- One clip overlap left on purpose (3255 in Burned 1 and 2): no other clean worried shot of avatar B exists.
- No part of `60-Learning` recorded as used for this work.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-10-avatar-3-mansi-six-videos|Avatar 3 Mansi six videos]]
- [[2026-12-09-avatar-ads-meta-results|Avatar ads Meta results]]
- [[2026-12-09-avatar-married-5-and-6-videos|Avatar Married 5 and 6 videos]]
<!-- /links.py -->
