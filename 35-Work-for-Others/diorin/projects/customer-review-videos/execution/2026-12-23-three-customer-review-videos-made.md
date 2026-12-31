---
id: 09468aab-c59e-4aba-84b8-b954da7e755c
title: "Three customer review videos made"
type: execution
summary: "Version 6 (24 December 2026): mangalsutra behind, stable clips, layered start in video 1, video 3 without ring; waits for his review"
area: diorin
up: "[[Customer review videos execution|Customer review videos execution]]"
status: active
created: "2026-12-23"
updated: "2026-12-24"
visibility: private
---
Up: [[Customer review videos execution|Customer review videos execution]]

# Three customer review videos made

For [[customer-review-videos|Customer review videos]]. Made 2026-12-23, not posted, waiting for Parth's review.

Folder: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Customer reviews\FINAL\`

**Stories, final set (2026-12-24)** ([[2026-12-24-review-videos-done-stories-stay-simple-like-the-old-ones|decision]]), 18 in `Story photos\`: 11 are the old files unchanged (Dinkee, Ishita, Ria, Gowthami, Karishma, Priyanshi, Aakriti, Sancheeta, Dr Zill, Avanti, Madhubanti), 7 have a mangalsutra behind in the same layout (Pooja, Jai, Banshi, Vedantika, Haripriya, Bhavana, Minal; `storyc.py`, only designs live on the site). The earlier 18 with mangalsutra behind all are in `_old versions\v5 ...\`. Not posted.

**Version 6 (2026-12-24), now in `FINAL\`** ([[2026-12-24-review-videos-layered-start-stable-clips-video-3-in-the-mang|decision]]); waits for his review, not posted.
- Video 1 (27.7 s): starts with Vajreshwari and Mahalakshmi together, Mahagauri comes up on beat 2 (slanted layers, `Layers` in `engine.py`); the first chat now comes in the second scene.
- All clips stabilised with `stab.py`: the pendant is tracked and locked in one place, tilt smoothed, every 2nd (some every) frame of the 100 fps original, so the motion is even. Measured at the pendant: frame-to-frame shake 2.6 to 7 px before, 0.1 to 0.35 px now; no jumps except the cuts.
- Video 3 (19.6 s) is now `Review 3 - Mangalsutra designs.mp4`: Bhavana's chat, voice take of 24 December, same song (CRAVE) and look.
- -13.9 to -14.3 LUFS. **Not checked by ear.** Stories unchanged.

**Version 5 (2026-12-24), in `_old versions\v5 (mangalsutra, before stabilising)\`** ([[2026-12-24-review-videos-old-version-kept-only-mangalsutra-behind-and-i|decision]]). Version 3 with mangalsutra behind; waits for his review, not posted.
- Same chats, layout, cuts, captions, voice recording and songs as version 3. Only the first words of video 2 are new ("Online mangalsutra mangwane se pehle", Geet M, joined to the old take 3 in the pause; pitch 284 against 282 Hz, same loudness); everything after them is 0.36 s later, so video 2 is 23.4 s. File name now `Review 2 - Online mangalsutra ka doubt.mp4`.
- Stories: the same 18 as before, mangalsutra behind each (`Story photos\`).
- Measured: 1080x1920, 25 fps, 27.7 / 23.4 / 24.0 s, -13.9 to -14.4 LUFS; no jumps or stuck frames except the cuts; words of video 2 found again by transcription. **Not checked by ear.**
- Code: `videos.py`, `prepm.py` (clips `n1_`, `n2_`, `n3_`), `joinvoice.py`, `music.py`, `storyb.py`.

**Version 4 (2026-12-24), not liked, in `_old versions\v4 (mangalsutra, other chats, not liked)\`: mangalsutra behind, but also other chats, lines and songs** ([[2026-12-24-review-videos-and-stories-show-mangalsutra-new-voice-lines-a|decision]]). Waits for his review, not posted. Version 3 is in `_old versions\v3 (other jewellery)\`.

| Video | Length | Chats | Song (Pixabay, free licence, no YouTube claim shown when listed 2026-12-23) |
|---|---|---|---|
| 1 Ek sawaal | 27.6 s | Pooja, Bhavana, Minal, Shilpa, Jai, Banshi, Vedantika, Shraddha, Blacktorque | Humsafar, ASHUTOSH, 419383, 99.85 bpm, from 8.05 s, every cut on the beat |
| 2 Online jewellery ka doubt | 23.8 s | Pooja, Shilpa, Jai, Bhavana, Minal | Piya, ASHUTOSH, 607828 |
| 3 Naye designs | 19.6 s | Bhavana | Indian Wedding, STAROSTIN, 620932 |

- Voice: Geet M, eleven_v4 (video 2 take 2, video 3 take 1); all words found again by transcription in the right order. **Not checked by ear.**
- Clips: only designs that are live on diorin.com, matched by eye with the shop photo: worn: Vajreshwari 2095, 2096, Mahagauri 2061, 2062, Katyayani 2003, Shailaputri 2009, 2010, Mandakini 2049, 2051, Mahalakshmi 2086, Arundhati 2057, 2058, Shachi 2054, 2055, Aranyani 2102; in the palm: Kaushiki 2019, Satyabhama 2043, Trinayani 2039, 2040, Ashtalakshmi 2023, Padmavati 2037, Savitri 2072, Mandakini 2024, Arundhati 2036, Vajreshwari 2029. Not used, because not live: 1958, 1966, 1975, 1983, 2047, 2090, 2093, 2099, 2105.
- 13 stories with mangalsutra in `Story photos\`; the 10 others in `Story photos\Other jewellery (not changed)\`.
- Measured: 1080x1920, 25 fps, -13.2 to -14.4 LUFS; no flashes (marked moments looked at frame by frame).
- Code: `Edit\code\prepm.py` (follows the pendant and keeps it in one place), `videos.py`, `music.py`, `storym.py`; copies in the video skill, `scripts/customer-reviews/`.
- The two ring photos of the customer are no longer in `Raw\` (31 files instead of 33, seen 24 December); chats are now chosen by name, not by number.

**Version 3 (2026-12-23), new music:** he asked for a modern vibe, an English song if needed, and said I can download it. The famous songs were not taken (copyrighted, and ads can be muted). Free-licence songs from Pixabay instead; files in `Edit\music\`. Version 2 is in `_old versions\v2 (old music)\`.

| Video | Song | Pixabay page says (read 2026-12-23) |
|---|---|---|
| Review 1 | "Escape Your Love", FASSounds, id 412230, 130 bpm, English singing, from 37.4 s | not AI; has a YouTube Content ID, so a claim is possible there |
| Review 2 | "BRAZEN", Rockot, id 654087, 90 bpm, groove, no clear words found | not AI; no Content ID |
| Review 3 | "CRAVE", Rockot, id 559851, 100 bpm, no clear words found | not AI; no Content ID (same audio file as his "Gleam") |

Licence: Pixabay Content License, free, no credit needed; no selling the song on its own. Music sits about 14 dB under the voice (measured); the Hindi words were still transcribed clearly in a test with the music about 20 dB under. Sound script: `Edit\code\music.py`.

**Version 2 (2026-12-23), after his review:** chats moved to the centre in all three (they sat low, under the Instagram account name and caption); Review 3 got a Hindi voice in the style of Review 2. He said "the second video is good" (owner-confirmed); there only the big chat in two scenes is a little smaller, clear of the side buttons. Version 1 is in `_old versions\v1 (chats too low)\`.

| File | Length | Sound |
|---|---|---|
| Review 1 - Ek sawaal | 28 s | song only, cuts on the kick drum |
| Review 2 - Online jewellery ka doubt | 23 s | voice Geet M, eleven_v4 take 3, script word for word, plus BRAZEN |
| Review 3 - Naye designs | 24 s | voice Geet M, eleven_v4 take 1 of 2, plus CRAVE |

Measured: 1080x1920, 25 fps (the model shoot is 25 fps), about -14 LUFS, no flashes. Frames looked at every half second. **Not checked by ear.**

- The famous songs from the plan are not in. If he gives the files, only video 1 needs new cuts.
- On-screen Hindi lines in videos 1 and 3 are mine, not approved: "Humne customers se bas ek sawaal poocha", "Asli customers. Asli messages.", and the Review 3 voice script in [[customer-review-videos-hindi-script]].
- One chat (the ring review) is in both video 2 and video 3.
- Rebuild: `Edit\code\` (`prep.py` clips, `videos.py` timing and text, `engine.py` chat cards, `sound.py` and `sound3.py` sound; version 1 code in `code\_v1\`). `sound.py` also writes the old music-only sound for video 3, so run `sound3.py` after it.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-23-review-video-2-uses-hindi-script-1-online-jewellery-ka-doubt|Review video 2 uses Hindi script 1 Online jewellery ka doubt]]
- [[review-videos-and-stories-with-mangalsutra-behind-plan|Review videos and stories with mangalsutra behind: plan]]
<!-- /links.py -->
