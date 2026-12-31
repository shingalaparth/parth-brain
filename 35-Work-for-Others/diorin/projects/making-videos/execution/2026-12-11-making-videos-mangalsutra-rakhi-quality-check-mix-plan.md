---
id: 544497a5-15c8-4d66-ac90-0479ad01e10b
title: "Making videos - mangalsutra, rakhi, quality check, mix (plan)"
type: execution
summary: "2026-12-11: 4 making reels made; 2026-12-12: replaced by 5 videos from Parth's own 5 scripts (Geet M voice, brand logo per script), waiting for his review; nothing posted."
area: diorin
up: "[[Making videos execution|Making videos execution]]"
status: active
created: "2026-12-11"
updated: 2026-12-12
visibility: private
---
Up: [[Making videos execution|Making videos execution]]

# Making videos - mangalsutra, rakhi, quality check, mix (plan)

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

## Ask (owner-confirmed, Parth 2026-12-11)
- 4 "making" videos for Diorin from raw clips and 5 Instagram references: mangalsutra, rakhi (own script, engaging like the Kimirica reference), quality checking, and a mix with Navratri products and a brand script about handmade pieces, with an ElevenLabs voice.
- Use the reference audio as it is. Detailed plan saved in the folder, so changes can be remembered. "Do everything" in the project folder.
- Wording about rakhi clips was unclear; read as "mostly the newest (10 Dec) rakhi clips" (interpretation, asked back).

## Where everything is
Folder: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Making videos\`. **Start with `PLAN.html`** (same as `PLAN.md`, with pictures), then `CLIP-LIST.md` (all 83 clips, never re-watch) and `references\REFERENCE-BREAKDOWN.md`.
The shot list is data: `scripts\shots.py`. After a change run `check_plan.py`, `build_docs.py`, `make_plan.py` (in `scripts\`, argument `..\analysis\previews`).

## References (measured 2026-12-11, all 5 downloaded with audio)
| Video | Reference | Length |
|---|---|---|
| 1 Mangalsutra | instagram.com/p/DeRhtwETN7b (Mokshali) | 10.6 s, music |
| 2 Rakhi | /p/Dbh9IrLhc3W (Kimirica, women talk in Hindi 5.8-29.6 s) and /p/DblNXIKAT4f (Tribe Amrapali) | 55.3 s and 13.9 s |
| 3 Quality check | /p/DTQIUA-k8PC (Loca Bonita) | 15.9 s, song |
| 4 Mix | /p/Db3S5z4s8do (Artevita, English voice-over) | 29.1 s |

## Found in the footage (measured from frames)
- 83 clips, 10.1 min: 43 rakhi (9 new of 10 Dec, 34 of July), 26 mangalsutra, 3 quality check, 4 Navratri, 7 factory. iPhone clips are real 4K 100 fps, so slow motion is clean.
- Real proof of handwork: about 8 women making rakhis together (IMG_3511), hands joining mangalsutras, finished pieces on DIORIN cards (IMG_3388).
- IMG_3516: Gujarati handwriting on the board reads "Kiranben" plus a second name. The rakhi script is built on it.
- The 7 factory clips (WhatsApp, 17 June) show machines with Chinese labels; origin unknown, left out of the handmade story.

## Video 4 (mix) made (2026-12-11, waiting for Parth's review, not posted)
- `FINAL\Diorin - Haath Se Bana (mix).mp4`: 35.2 s, 1080x1920, 30 fps, -14.6 LUFS, peak -1.7 dB (measured). 20 shots plus a cream Diorin end card, longest shot 2.8 s, no clip twice. Use: awareness campaign (owner-confirmed).
- Story: Rakhi, Mangalsutra, Navratri, split screen of three, hands, who does what, the group, **a 4-second satisfying part without voice** (scissors, chain, red thread, pearls, cut on the beat, with real sounds from the clips plus light effects), quality check, DIORIN cards.
- Voice Prisha (`JGFeNeKX2sDSABCaHyv9`), not speeded up, only pauses added; same film with Geet M in `FINAL\other voice\`. Music: indian-flute (own library), about 20 dB under the voice.
- Build: `_build\mix.py <voice> render "<name>"`; `stills` = quick check sheet, `audio` = new sound only. About 5 min per render, no Chrome.
- Decision: [[2026-12-11-making-videos-no-person-names-mix-video-approved-for-awarene|no names, mix approved]]. The "Kiran ben" idea below is dropped; the rakhi script is rewritten without a name (plan version 2, old plan in `_old plans\`).

## Videos 1, 2 and 3 made too (2026-12-11, waiting for review, not posted)
Parth's reaction to getting one video: "other 3 videos bro why you make only one?" When he approves a plan of several videos, make all of them in that turn.
| File in `FINAL\` | Length | Sound |
|---|---|---|
| `Diorin - Haathon Se (mangalsutra).mp4` | 10.6 s | Reference audio exactly as it is (same cut beats) |
| `Diorin - Haath Se Bani Rakhi.mp4` | 33.0 s | Voice Prisha, our script without a name; music of the Kimirica reference (only the parts where nobody speaks) |
| `Diorin - What We Check (quality check).mp4` | 15.8 s | Reference audio exactly as it is (same cut times) |
- All 1080x1920, 30 fps, no shot over 3 s, no clip twice in one video (measured from the build lists and frame sheets).
- Build: `_build\three.py <v1|v2|v3> <stills|render|audio> "<name>"`.
- Videos 1, 2 and 3 carry copied reference music: fine for normal posts by his choice, can be muted as a paid ad (told to him). The mix video uses own-library music.
- The quality check video has only 3 real checking clips; the claims on screen ("Every thread", "Equal length", "Same finish") are not confirmed by him one by one.

## Redo: 5 videos from Parth's 5 scripts (2026-12-12, waiting for review, not posted)
**Ask (owner-confirmed, Parth 2026-12-12):** remove the first 4 videos; make one video per script he wrote; voice by AI; match each line to fitting clips first; captions and editing in the style of the 4 references, more creative is welcome; logo per brand from `D:\Editing Project\Diorin\Logo`. → [[2026-12-12-making-videos-redo-5-new-scripts-replace-the-first-4-videos|decision]]
- Old 4 finals moved (not deleted) to `1 Diorin\Making videos\_old versions\2026-12-11 first 4 videos\`.
- Scripts as voiced: `scripts\new\S1...S5 .txt` (spellings Dee-orin, Sanskruti, "terah sau ninyaanve"; script words kept, only spelling and commas changed). Voice Geet M (`MSW4lLtYz03g2rQLpawz`, eleven_v4), never sped up; word times in `voice\new\*.words.json`; `voice\new\brand words check.mp3` (19 s) = the brand words and numbers for Parth's ear.
- Editor: `_build\new\engine.py` + `s1.py`...`s5.py` (`python sN.py report|stills|render|audio`). Every shot <= 3 s (the one 3-panel split excepted), no clip twice in a video, slight zoom on every shot, captions moved off jewellery and faces after frame sheets (`_build\new\stills\`). Reference styles used: typed hook (Loca Bonita), small serif captions with italic accent word (Artevita), single big words (Mokshali), header line (Kimirica), 3-panel split per line, 2,00,000+ counter, offer cards, Build-Your-Box slots, Devanagari titles (हुनर, हमारी संस्कृति), one satisfying craft montage per video (snip, chain pull, loop) on music beats with real clip sounds.
- Endings: scripts 1, 3, 4, 5 end on `Sanskurti by diorin outro.mp4` (its last 0.5 s fades to black, so the editor holds the white logo frame); script 2 ends on the Diorin logo card with "Visit now · diorin.com".

| # | File in `FINAL\` | Length | Music (own library) |
|---|---|---|---|
| 1 | `Sanskruti - 1 Har Festival (offer).mp4` | 49.9 s | punjabi-dhol-fusion |
| 2 | `Diorin - 2 Kitne Haathon Se (build your box).mp4` | 54.8 s | sitar-serenity |
| 3 | `Sanskruti - 3 Rakhi Mein Kitna Pyaar.mp4` | 37.1 s | indian-love |
| 4 | `Sanskruti - 4 Har Raakhi Ki Kahaani.mp4` | 42.3 s | indian-flute |
| 5 | `Sanskruti - 5 Miliye Haathon Se.mp4` | 33.3 s | monsoon-lofi-1min |

Measured on the finals: loudness -14.1 / -14.0 / -14.2 / -14.3 / -14.5 LUFS, peak -1.6 to -1.7 dBFS, music about 23 dB under the voice; every final looked at on a 1-frame-per-second sheet; endings hold the white logo.

**Version 2 (2026-12-12 evening, after Parth's review):** no silent craft break and no sound effects (Parth: remove the silent part and the cutting sound); split screens with 2-3 clips at once and a cream caption strip on the seam; builds kept under 3 s; fewer clips shared between videos (old v1 plans in `_build\new\_v1 specs\`, old v1 videos in `_old versions\2026-12-12 five videos v1\`). Lengths now 48.2 / 52.5 / 35.3 / 40.7 / 30.8 s, loudness -14.0 / -13.9 / -14.2 / -14.2 / -14.4 LUFS (measured); every final checked on a frame sheet, no frozen clips.

**Review of version 2 finals (2026-12-12, frames at 2 fps, not yet fixed):** split panels with no hands or nothing to see (box only, back of a sweater, a bare foot, back of a hand); video 4 shows the same three blue rakhis in both panels; video 5 caption drops the word "Aapne"; video 2 says "raha" for spoken "rahi", repeats "ya function", and shows the sun-pendant mangalsutra three times; pearl pieces and blue rakhis are in all five.

**Open for Parth:** voice and pronunciation (brand words clip); BOGO in script 1 (Shopify 9 Dec: BOGO discount expired 28 May); "2 se 5 + free gift" in script 2 (Shopify: 2-piece box has no free gift); Mehul's rule that the mangalsutra offer and the box offer are never in one ad (script 1 has both); women's OK for faces before ads; no Diwali footage exists, so "Diwali" shows a festive pearl piece.

**Lessons (for the next edit):** clip 0600 has faces at caption height (captions go low); 3513 needs a crop below the face; VID20260729105755 has the thread visible only at 0-1, 6-7, 12-12.5, 20-22 s; parallel 4K decodes on this PC sometimes fail, so stills retry without the GPU.

## State
- All 4 videos are made; none is posted. Three voice tests of 10 s (Geet M, Palak M, Prisha; 186 ElevenLabs credits in total) in `voice-tests\`.
- Learning used: hook check P5 and bridge P6 of [[2026-12-02-meta-ads-creative-strategy-2026-blue-sense-digital|Blue Sense Digital]].

## Waiting for Parth
1. Review of the mix video: look, voice (Prisha or Geet M), end logo (Diorin used; rakhi and Navratri are Sanskruti by Diorin products).
2. OK of the women whose faces are shown, before it runs as an ad.
3. Review of videos 1, 2 and 3.

## Notes for the edit
- Reference 4 has a voice over almost all of it, so it can't go under our voice; video 4 gets a soft track of ours. Reusing copied music in a paid ad can get muted (hypothesis, told to Parth).
- New iPhone clips carry a second (spatial) audio track that breaks ffmpeg: use `-map 0:a:0`.
- Music folder moved to `Ai edits\8 Shared\_Project Analysis\shared-assets\Mangalsutra-TOFU-music`; `MUSICDIR` in the render kit still has the old path.
- The video registry was not found on D: or E: (looked 2026-12-11). Not recreated.

## Learning used
- 2026-12-11: [[2026-12-02-meta-ads-creative-strategy-2026-blue-sense-digital|Meta ads creative strategy 2026 - Blue Sense Digital]], parts P5, P6 (Hook check: visual, copy and audio; grade on clarity, relevance, novelty, specificity, credibility; his 9 hook types; The bridge: move from hook to body to CTA through awareness stages and bring the product in late). Hooks for the rakhi and mix scripts graded on clarity, novelty, specificity and credibility (real name on the board); product shown late, after the makers Log: [[Diorin learning used|Diorin learning used]]
