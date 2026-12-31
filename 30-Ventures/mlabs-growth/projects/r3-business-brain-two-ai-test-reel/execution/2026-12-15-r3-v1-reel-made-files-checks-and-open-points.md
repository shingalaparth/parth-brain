---
id: e14ef426-46f0-444a-96d5-791893dc172d
title: "R3 v1 reel made: files, checks and open points"
type: execution
summary: "R3 v1 (56.7 s, 1080x1920, no music) built from the approved script: files, voice fit, blur method, checks and what is not verified."
area: mlabs-growth
up: "[[R3 Business Brain two AI test reel execution|R3 Business Brain two AI test reel execution]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[R3 Business Brain two AI test reel execution|R3 Business Brain two AI test reel execution]]

# R3 v1 reel made: files, checks and open points

Script: [[r3-script-same-prompt-normal-ai-vs-business-brain|R3 script]] (approved by Parth 2026-12-15). Rule it follows: [[2026-12-15-no-real-business-data-in-public-videos-or-scripts-blur-numbe|no real data in public videos]]. Claims: measured unless marked.

## The file
`D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3\out\MLabs R3 v1 - Same prompt, normal AI vs Business Brain (no music).mp4`. 56.7 s, 1080x1920, 30 fps, -14.1 LUFS, peak -1.5 dBFS, no music (measured). Not yet watched by Parth.

## How it was made
- **Hook (0-5.5 s):** the real clip as filmed (no grade, no retime), Mehul's ElevenLabs voice (take A of 2) cleaned at 60%, fitted to his real speech: two phrases, tempo 1.10 and 1.02, shifts within 0.04 s. The brain clip cuts in over "mera business brain" (1.25-2.45 s).
- **Voiceover (5.5-55.7 s):** one ElevenLabs take (take B of 2), 18 long pauses shortened (53.6 s to 50.2 s; loudest removed sample -48 dBFS), 60% clean, no added reverb, no sound effects.
- **Picture:** screen recording as two panes, left "NORMAL AI", right "BUSINESS BRAIN"; time-lapse where it moves, frozen frames where numbers could show; yellow highlights; captions; the R1 bee ending (from 5.4 s) for the call to action. Build: `.claude/skills/mlabs-motion-edit/scripts/r3_build.py` and `scripts/r3/`.
- **Blur:** boxes over every price, count, metric, percent and the device name, on the freeze frames; the Meta data summary, the spend table and the notification popups are not used at all.
- ElevenLabs credits: about 940 (the unused second hook take and second voiceover take are about half of it).

## Checks
- **Voice:** a transcription of the final audio has every script line in order (measured, local Whisper).
- **Lip fit (measured):** the new voice follows the real voice's loudness shape at 0.92-0.95. Against the mouth opening it agrees as often as the real voice does (66% vs 68% of frames, correlation 0.11 vs 0.10). The mouth measure is weak because his hands cover his mouth in much of the clip, so this proves "no worse than the original", not exact lip sync. Parth has not judged it.
- **Numbers on screen:** OCR of 227 frames (4 per second) found only a model label, step timers, "36 files", and "+147 / +148" line counts; no price, percent or metric. OCR misreads the rupee sign, so the freeze frames were also read by eye (avatar table, concept hook and script, production plan, "Changed 2 files" card).

## Open points (nothing hidden)
- The bee ending's card says "Book your free audit", the voice says "free 30-minute call". Same offer, two words.
- The left app name (model label) stays visible, as decided by default.
- The hook voice is clean but the picture is unchanged, so gestures keep his real timing.
- D: has about 19 GB free (91% full).

## Learning used
See the script note ([[r3-script-same-prompt-normal-ai-vs-business-brain|R3 script]]): Blue Sense P5 and P6.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-15-r3-v2-changes-cut-start-captions-up-bees-music|R3 v2 changes: cut start, captions up, bees, music]]
- [[2026-12-15-r3-v2-reel-made-files-checks-and-open-points|R3 v2 reel made: files, checks and open points]]
- [[2026-12-15-r3-v3-final-made-grade-b-number-lines-re-voiced|R3 v3 FINAL made: grade B, number lines re-voiced]]
<!-- /links.py -->
