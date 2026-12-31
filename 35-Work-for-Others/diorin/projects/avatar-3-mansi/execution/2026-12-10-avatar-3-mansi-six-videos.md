---
id: 6e5d6a8c-dc15-4cec-a13c-81fafbbb7c51
title: "Avatar 3 Mansi six videos"
type: execution
summary: "2026-12-10: 3 edits (wedding red, layering blue, college black) each in Mansi's own voice and in ElevenLabs voice Geet M; rendered, not posted, waiting for Parth's review."
area: diorin
up: "[[Avatar 3 Mansi execution|Avatar 3 Mansi execution]]"
status: active
created: "2026-12-10"
updated: "2026-12-10"
visibility: private
---
Up: [[Avatar 3 Mansi execution|Avatar 3 Mansi execution]]

# Avatar 3 Mansi six videos

**Status (2026-12-11):** Parth chose the three "ElevenLabs voice" files as final and removed all other versions → [[2026-12-11-avatar-3-outfit-girl-mansi-voice-and-final-videos|decision]]. Not posted. (2026-12-10: six files rendered, waiting for Parth's review.) Folder: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 3\FINAL\`.

## What Parth asked (owner-confirmed, 2026-12-09/10)
- Three scripts, one per dress: wedding = red kurti, layering = blue dress, college = black top. Look at every clip, find the best voice, add B-roll, captions, skin like face test **version B**, basic colour correction, jewellery looking good.
- Six videos: three with the model's own voice, three with an ElevenLabs voice never used before, the same voice in all three, matched to her, lips in sync. Decide alone, he was asleep.

## Result (measured)
| Edit | Length | Files |
|---|---|---|
| Wedding - Kurti Ke Saath (Red) | 20.7 s | `... - Mansi voice.mp4`, `... - ElevenLabs voice.mp4` |
| Layering - Necklace Layering (Blue) | 23.6 s | same two |
| College - 4 Jewellery Tips (Black) | 30.0 s | same two |

1080x1920, 30 fps, -14 LUFS. The picture is identical in each pair; only the voice changes (a clean voice A/B test). Text sits inside about y 420-1290 (middle square); no price on screen.

## What Mansi really says (reported by Whisper, small model; not checked by ear)
- She speaks all three scripts on camera, so her own takes are the natural voice. She changed some words, and the captions follow what she says:
  - Wedding: hoop earrings, bracelet and **sunflower** necklace (the written script said heart earrings and heart necklace). CTA is "DIORIN ke Build Your Box ke offer ke saath" (the script had a price blank).
  - Layering: CTA "Build Your Box mein mil jayenge, toh jaldi se jao aur buy karo".
  - College: tip 3 is "Life toh khali hai, par apne haathon ko khali mat rakhna". **No CTA was recorded in black**, so the sound of blue clip 2023 ("ye sab aapko ekdam affordable price mein...") plays over black B-roll.

## ElevenLabs voice
- **Geet M - Relatable UGC Influencer** (`MSW4lLtYz03g2rQLpawz`, eleven_v4). Picked from 7 tested voices by pitch and tone against Mansi (pitch 268 Hz vs her 261 Hz, measured). No earlier use found in the project files or brain.
- Same words as Mansi. The brand is written "Dee-orin" for the voice (Parth's approved spelling). About 4,100 credits used.
- Lip sync: the voice is time-fitted to her takes (stretching mostly in pauses). Timing checked by sound bands (best match at about 0 to 30 ms on the talking lines) and by mouth opening in the picture (nearly as close as her own sound on most lines; weaker on the college hook and the blue CTA). Not an AI mouth edit; not judged by ear or playback.
- The voice changer (exact timing) was not possible: it needs a file upload, and ElevenLabs was signed out in the app browser and Chrome was not connected.

## Picture
- Skin: preset `clean` (= version B), now scaled to the size of the face. Colour: automatic face brightness, small white balance and contrast per clip, light sharpening on jewellery shots, green lock tag and green lens flare removed.
- Every product she names is on screen when she names it. Only shots with closed lips are used as B-roll.

## Where things are
- Tools: `...\Avatar 3 diorin creatives\_tools\`: `a3_specs.py` (cuts, captions, crops), `a3_voice.py`, `a3_prep.py`, `a3_build.py`, `a3_render.sh <id>`, `a3_mux.sh`, `a3_lipcheck.py`. Change a cut or caption in the spec, then run prep, build, render (about 3 min per video).
- Footage index (85 clips): `...\Ai edits\8 Shared\_Project Analysis\footage\avatar-3-mansi-shoot\INDEX.md`. The **grey snake-print outfit** (9 clips plus 2 bracelet-stacking clips) has no script yet.
- Check sheets: `FINAL\_qa\`.

## Open
- Parth's ear: both voices, above all how Geet says DIORIN, and her lip sync.
- Landing page should be the jewellery box (`diorin.com/products/diorin-jewelry-box`), not "Any 2 for 699" (Mehul's rule: never together) → [[2026-12-09-diorin-box-offers-shopify-9-dec]]. Whether the exact pieces she wears can be chosen in the box was not checked.
- No part of `60-Learning` was used for this work; the hook check (Blue Sense P5) would fit a next round.
- Related: [[2026-12-09-avatar-3-face-cleanup-test]], [[2026-12-03-avatar-creatives-6-diorin-videos-married-x3-burned-once-x3]].

## Round 2 (2026-12-10, Parth's changes) - rendered, waiting for Parth
Folder (new, inside FINAL, current six untouched): `...\Avatar 3 diorin creatives\FINAL2 - changes 10 Dec\` (+ `NO MUSIC\` copies of every file).
| New file | What changed (owner-confirmed asks, measured result) |
|---|---|
| Layering - Necklace Layering (Blue), both voices | B-roll IMG_2003 on "konse necklace ke saath konsa necklace pehne"; IMG_2037 at about 12 s; IMG_2028 on "necklace visible ho paaye" (it left the "pretty layered necklace" line, IMG_2048 took that). The 1 s flicker was one dark frame at the cut: build rounded the cut time 0.00003 s too late. Fixed in `a3_build.py`; scan of the new files shows no dark frame at any cut. |
| College - 4 Jewellery Tips (Black), both voices | Dead silence of about 50 ms between the hook and tip 1 removed. 3-way mirror split (IMG_2001 red kurti left, current black shot wide centre, IMG_2006 blue right) on "har ek outfit", back to the single shot on "match ho jaate hain". Rings split top/bottom (current 2109 + IMG_2039) with dark knuckles lightened (skin-colour method, no hand detector). 0.5 s zoom-out at the start. The 11 s and 13 s clips were left as they were. |
| College - Boyfriend POV (Black), Mansi voice only | Opens with the man (IMG_2052, his own take 6.05-12.5 s: "Girls, college jaate time agar aapko nahi pata chalta, kaunsi outfit ke saath kaunsi jewellery pehne, toh ye 4 tips aapke liye hain") and the POV chip "POV - Girls, ye dekho", "Boyfriend bata raha hai, college mein kya pehnein". Then the same tips in Mansi's voice. 31.8 s. |
All five: 1080x1920, 30 fps, -14 LUFS, frame sheets looked at.
- **Not checked / for Parth's ear:** the man's words in the captions come from a Whisper transcript (not heard by me); the 0.5 s zoom-out was judged only on stills; no ElevenLabs version of the POV (his lines would need a male voice); other seams in College still have 35-85 ms of digital silence (only the first was asked).
- **Tools:** `_tools3_specs.py` (ids `layering2`, `college2`, `college_pov`), `a3_split.py` (split shots, knuckles), `a3_prep.py`, `a3_build.py`, `a3_mux.sh` (set `OUT` to the output folder; also writes NO MUSIC files). Render: `bash a3_render.sh <id>`.
- First copy of the same files kept in `_old\FINAL_v2_first_copy`.

## Voice options round 2 for Mansi (2026-12-10, owner-confirmed ask: "more options, Palak is already used for Avatar 1-2, try another")
- Palak M is the voice of Avatar 1-2, so Mansi needs another. Round 1 tested Aisha, Anika, Anushri, Geet, Reyanshi, Simran, Tara (Geet was used). **Round 2, six new voices, same line** (the college hook + "Dee-orin ke Build Your Box mein mil jayega"), 12 s each, ElevenLabs flow `VZpHvdr2l5ZvQZ2AchWM`, 92 credits each:
  1. Rida M - Relatable Lifestyle Influencer (`6mlG3zbUEZv45IEhhFjf`) - relaxed, cheerful
  2. Irina - Energetic E-commerce Girl (`o6qTxWUeRyzRYZyUNDVJ`)
  3. Nikita (`7w5JDCUNbeKrn4ySFgfu`) - listed as young and energetic, the name card says calm and smooth
  4. Neha P - Messy, Unpolished & Relatable (`8baRIHZEGj62eS9YHzC6`) - the most "real person" sound on paper
  5. Tara - Hindi Reels Explainer Style (`tA6LGZpsqStKtSaGiXND`) - not the Gen Z Tara of round 1
  6. Gargi - Regional E-com (`P3JECz9WQeXyyodBL3ZD`) - Hindi with a light Gujarati accent
- Parth's ear picks; I cannot hear. Nothing is re-voiced until he picks. The pick should be used for every Mansi video (same voice = the character is remembered).

## Voice test: College with Tara and Gargi (2026-12-10, owner-confirmed ask: "for try in first video use Tara and Gargi, make sure lip sync matches")
- Same picture as `college2` (new cut), voiced by Tara (`tA6LGZpsqStKtSaGiXND`) and Gargi (`P3JECz9WQeXyyodBL3ZD`), each a full ElevenLabs take (262 credits each, ids `college_tara`, `college_gargi` in `voice\eleven\words.json`), time-fitted to Mansi's real timing like the Geet version. Files: `...\Avatar 3 diorin creatives\FINAL\Voice tests - Tara and Gargi (10 Dec)\` (+ `NO MUSIC\`). -14 LUFS. Projects `college2_tara`, `college2_gargi` (copies of `college2`).
- **Measured, speed (honest):** both voices read slower than Mansi (take 31.6 s Tara, 34.1 s Gargi vs about 27 s), so the fit speeds the speech up on some lines. Mean speed on speech: Tara hook 1.34x, tip 4 1.17x, CTA 1.21x; Gargi hook 1.46x, tip 4 1.27x, CTA 1.29x; peaks up to 2x. Parth's rule: a sped-up ElevenLabs voice sounds like AI. So these are tests, not final.
- **Measured, lip sync** (mouth opening vs voice, 4 talking shots, correlation, higher is better; Mansi's own voice gives 0.27 to 0.42): Tara 0.21 / 0.17 / 0.89 / 0.30; Gargi 0.22 / 0.42 / 0.86 / 0.02; Geet 0.08 / 0.14 / 0.49 / 0.20. Weak spots: the first 4.5 s hook (all voices) and, for Gargi, the 3 s tip-3 shot. Not judged by ear.
- **Next if one is picked:** make the other videos in it; if speed is the problem, make faster takes (new takes, not sped up) or shorten the pauses in the picture.
- **Update (2026-12-10, owner-confirmed: "give me final both video"):** the two College videos were handed over as final in `...\Avatar 3 diorin creatives\FINAL\College - Tara and Gargi (final 10 Dec)\` (+ `NO MUSIC\`). They are the **time-fitted versions**: hook about 1.3-1.5x and closing line about 1.2-1.3x speed on the speech (measured), lip match not exact. Line-by-line takes (Tara, hook / tip 3 / tip 4 / CTA, about 600 credits) were no faster (hook 6.3 s vs Mansi 4.5 s, CTA 5.5 s vs 4.3 s), so they were not used. **Exact match is only possible with the Voice Changer** (flow `skOS9aaW7MRroIEBwjMq`, Tara and Gargi nodes ready, waiting for Parth to pick `voice\_for_voice_changer\College - Mansi voice (give to voice changer).mp3` in the upload box).

## Gargi native speed, 3 videos (2026-12-11, owner-confirmed: "other 2 videos in Gargi voice only for try; delete Tara videos")
- **Deleted at Parth's ask:** the 4 Tara voice videos (final and test folders, with and without music). Tara takes stay as audio only.
- **Method that worked:** ElevenLabs' own `speed` setting on the older model Multilingual v2 (`eleven_multilingual_v2`, speed 1.2, language hi, voice Gargi `P3JECz9WQeXyyodBL3ZD`). v4 has no speed setting. Native speed means no big time-stretch afterwards: fit speeds (mean) College hook 1.08x, other lines 0.82-0.94x; Layering hook 1.06x, rest 0.85-1.03x; Wedding 0.90-0.97x (measured). Takes: `college_gargi_native`, `layering_gargi_native`, `wedding_gargi_native` in `voice\eleven\words.json` (about 630 credits). Different model from v4: brand and English words must be checked by ear (not heard by me).
- **Files:** `...\Avatar 3 diorin creatives\FINAL\Gargi voice - 3 videos (11 Dec)\` = College, Layering, Wedding in Gargi native speed + `NO MUSIC\`. All -14 LUFS, no dark frames (Wedding picture re-rendered with the cut-time fix). Lip sync (mouth vs voice) is uneven: good on some lines (College tip 2 0.87, Layering tip 2 0.75), weak on hooks.
- **Still open:** exact lip match needs the Voice Changer (flow `skOS9aaW7MRroIEBwjMq`, waiting for Parth to pick the Mansi file). Parth's ear decides Gargi vs her own voice; Gargi v4 sped-up College stays in `FINAL\College - Tara and Gargi (final 10 Dec)\`.

## Gargi v2: fumble fix and "Aapki" (2026-12-11, owner-confirmed ask: "in all voices something fumbling, pauses inside words, worst in the 2nd video; add Aapki to the College tip 3 line; check and fix")
- **Cause (interpretation, not heard):** the lip-time fit slowed speech by up to 2.5x at some steps (reported min speed 0.37-0.5), which breaks words (WSOLA stretch artifacts). Layering had the most.
- **Fix:** (1) fit rule changed in `a3_voice.py`: speech may only play at 1.0-1.17x (never slowed), pauses take the rest; (2) the voice takes use ElevenLabs native speed 1.2 (`layering_gargi_native`, `wedding_gargi_native`, `college_gargi_n3`) so the voice is never slower than Mansi. A rough check for dips inside words found fewer in the native-speed takes (Layering 26 vs 42 for v4) but cannot prove the fumble is gone; Parth's ear decides.
- **Trade-off (measured):** speech now at 0.92-1.12x mean; sync drifts on some lines (best lag up to 0.12-0.24 s: College tip 1 and 3 and closing line, Layering hook and closing line, Wedding tip 4). A middle setting (speech 0.83-1.33x) is the alternative.
- **College tip 3 (Gargi version only):** "Aapki life toh khali hai, par apne haathon ko khali mat rakhna, ek do rings pehen lena" in voice and caption (checked on frames). Mansi-voice versions keep her own words. Read from Parth's note that "ek-do rings" is part of the same line; to confirm with him.
- **Files:** `...\Avatar 3 diorin creatives\FINAL\Gargi voice - 3 videos v2 (11 Dec)\` (College, Layering, Wedding + `NO MUSIC\`), all -14 LUFS, no dark frames. Version 1 kept in `_old\Gargi voice v1 (11 Dec, before fumble fix)`.

## Clean-up of FINAL (2026-12-11, owner-confirmed: "keep these 3, remove all other")
- `...\Avatar 3 diorin creatives\FINAL\` now holds only the three `... - ElevenLabs voice.mp4` files (College and Layering = the 10 Dec new cuts, Wedding = the first cut) + `_qa\` sheets. Deleted at Parth's ask: Mansi-voice versions, all Gargi versions (v2 included), the Tara/Gargi test folders (15 videos). The three kept files use ElevenLabs voice **Geet M** (`MSW4lLtYz03g2rQLpawz`), not Palak M (Palak is the Avatar 1-2 voice); Parth called them "our Palak voice" - to clear up.
- Still on disk (not in FINAL): `_old\` (first-round College/Layering, Gargi v1, first copy of v2), project renders in `projects\*\out\` (picture + mixes, so any version can be rebuilt with `a3_mux.sh`), voice takes in `voice\`.

- **Renamed 2026-12-11 (Parth: "Avatar 3 - topic"):** `FINAL\Avatar 3 - 4 Jewellery Tips.mp4`, `Avatar 3 - Necklace Layering.mp4`, `Avatar 3 - Kurti Ke Saath.mp4` (were College / Layering / Wedding ... ElevenLabs voice).

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-13-work-reported-done-11-and-12-dec|Work reported done 11 and 12 Dec]]
<!-- /links.py -->
