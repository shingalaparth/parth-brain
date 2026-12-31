---
id: 9c48e8a4-31fd-4769-9b20-d7e339cf8924
title: "Influencer Sakshi video: AI voice replaces low voice"
type: execution
summary: "Influencer video 1 (Sakshi): her quiet voice replaced by an ElevenLabs voice, placed on her caption timing; picture untouched."
area: diorin
up: "[[Diorin execution|Diorin — Execution]]"
status: active
created: "2026-12-11"
updated: "2026-12-11"
visibility: private
---
Up: [[Diorin execution|Diorin — Execution]]

# Influencer Sakshi video: AI voice replaces low voice

**Ask (Parth 2026-12-11, owner-confirmed):** the voice in Influencer video 1 is very low; replace it with the best-matching AI voice, with a very good lip sync and the same dialogue, change nothing else, give a final output.

## Result
- Source: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Influencer\1\FINAL\Sakshi.mp4` (1080x1920, 48.05 s, burned-in Hinglish captions). Original voice: -29 LUFS (measured), median pitch about 205 Hz (measured).
- Final: `...\Influencer\1\Sakshi - AI voice.mp4`. Picture stream is byte-identical to the original (md5 equal, measured); audio is one new track at -16 LUFS, true peak -1.5 dB (measured).
- Voice: ElevenLabs **Diljit - Real, Interactive Creator** (`My0mR3c46zfLzarhcdr6`), model eleven_v4. Chosen over Tara (`aNnO65TW7CZj1Y6Xu59X`) and Anushri (`H6LOTdJi15VyDWOPCXGZ`) because its median pitch (about 241 Hz) was closest to hers (Tara 237, Anushri 269; measured) and its description is a casual, real creator. Chosen by analysis, not by listening. **Parth has not listened yet.**
- Dialogue: follows the burned-in captions (her real words), which differ a little from the pasted script ("of this video", "just send him this reel", "Imagine, you are sending him a cute reel", "Kya different feeling hai", no "bhi" after budget-friendly). The rest follows the script.

## How the lip sync was done (interpretation: good rhythm match, not frame-perfect)
1. Caption words are timed by karaoke highlight; read every 0.5 s from the video as word anchors.
2. Long lines were cut at word boundaries into 23 chunks and each chunk placed at her caption window; tempo only 0.90 to 1.12 with pitch kept (never more, an earlier sped-up voice sounded AI).
3. Each chunk was nudged up to 0.35 s toward where her cleaned original speech energy sits (envelope correlation, measured 0.4 to 0.9 on most chunks; weak on the hand close-ups at 35 to 45 s where her face is not visible).
- Not done: video-based lip-landmark check (landmarks were too noisy), listening check.

## Background music (Parth 2026-12-11: "add same bg music, same beat")
- **Finding (measured):** Sakshi.mp4 has no background music. Under her voice the steady floor is 22 to 30 dB below the average in every band, pauses are -45 to -55 dB, quietest frames -64 dB, stereo is almost mono (side 12 dB under mid), no steady beat. Likely the music is added later in Instagram, or was never there.
- **Option made, not confirmed:** `Sakshi - AI voice + music (india-florinone).mp4`: Diorin ads music `8 Shared\_Project Analysis\shared-assets\Mangalsutra-TOFU-music\india-florinone.mp3`, started at 17.08 s of the track so its real beats (136 bpm) land on most cuts (score 6.9 of 17, only slightly above chance; interpretation), 20.5 dB under the voice (measured), ducked, -16 LUFS. Parth did not choose this track; waiting for his pick.

## Music chosen by Parth (2026-12-11, owner-confirmed): `the_mountain-beat-513151.mp3`
- Parth said Sakshi.mp4's own audio should carry the music; it has none (see above), so he supplied `D:\Downloads\the_mountain-beat-513151.mp3` (88 s, 107.7 bpm, copy in `_project-ai-voice`).
- Final with music: `Influencer\1\Sakshi - AI voice + the mountain beat.mp4`. Track started at 1.14 s so its section change (24.0 s of the track, +5 dB) lands on the box thump at 23.1 s of the video; beats vs visual cuts: 7 of 17 cuts within 120 ms, about what chance gives (interpretation: "same beat" is only partly met). Bed about 15 dB under the voice, ducked while she speaks, -16 LUFS; picture byte-identical.
- The india-florinone option is superseded.

## Project files
`D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Influencer\1\_project-ai-voice\` : generated voice lines, placement list, build script, README. The files stay outside the brain (large media).

## Open
- Parth must listen: voice choice, and the spots where a word may sit about 0.2 to 0.3 s off (10 to 16 s and 43 to 47 s are the least sure).
- Video registry file `E:\Z temps\Diorin Creative\_edits\VIDEO-REGISTRY.csv` was not found at that path on 2026-12-11, so no registry row was added.
- Reusable: [[Diorin hot]] line added.

