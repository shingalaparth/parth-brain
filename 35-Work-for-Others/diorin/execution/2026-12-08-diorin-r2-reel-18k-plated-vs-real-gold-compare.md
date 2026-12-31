---
id: 3e65539f-b032-4bcd-93b2-8845625e1af5
title: "Diorin R2 reel - 18K plated vs real gold compare"
type: execution
summary: "2026-12-08: 26 s compare reel from Parth's 10 bust clips in the layout of a reference (7 plated necklaces vs 1 chain); gold grade, reference audio; not posted; header wording and claims need Parth's OK."
area: diorin
up: "[[Diorin execution|Diorin — Execution]]"
status: active
created: "2026-12-08"
updated: "2026-12-08"
visibility: private
---
Up: [[Diorin execution|Diorin — Execution]]

# Diorin R2 reel - 18K plated vs real gold compare

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

## Ask (owner-confirmed, Parth 2026-12-08)
Make R2 like https://www.instagram.com/reel/Df3CX6hNKwV/ (lab vs natural diamond compare), "same, with compare", in Diorin's gold / demi-fine gold theme, mentioning 18K. Raw: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Content reels\R2\Raw` (10 iPhone HDR clips).

## Result (measured on the final file)
- `R2\FINAL\Diorin R2 - Gold Compare.mp4`: 26.28 s, 1080x1920, 30 fps, -14.1 LUFS. Not posted.
- Text (first version): header "Same budget in gold"; tags "18K PLATED" / "REAL GOLD"; "7 necklaces" / "1 chain". All inside the middle 1:1 square.
- HDR converted to SDR, handheld frames aligned (busts within about 1.5 px), one still background, only busts and hand from the clips.
- Audio: the reference reel's own audio.
- Rebuild: `R2\_work\align.py`, `plate.py`, `build.py render` (text and timing in the CONFIG block).

## Round 2 (owner-confirmed, Parth 2026-12-08)
- His notes: the cut-out (masking) flickered; "same budget in gold" does not fit an affordable product; check the reference and fix the mistake at the neck.
- Cut-out removed: whole frames, bust positions pinned across takes (within half a pixel), clean cuts.
- Labels moved above the necks (they covered the neck tops; the reference's never do).
- Header now "Gold look, from ₹399" (lowest necklace price on diorin.com, read 2026-12-08). Wording not yet approved.

## Round 3 (owner-confirmed, Parth 2026-12-09): "wobble too much"
- Measured on the finished video by tracking things that never move (empty right bust, table, drawer lock): they drifted up to 16 px and jumped 8 px at take changes.
- Cause: the frame alignment used the hand-side bust and wall, which the hand disturbs; plus a speed-up that skipped frames in long takes.
- Fix: align on the empty right bust + table top only (`_worklign2.py` -> `align3.npz`), pin busts across takes, play every take at natural speed, hard cuts on the beat.
- After: neck rim drift 16.7 -> 4.2 px, biggest jump 8.3 -> 2.4 px (at a cut); table and lock about 4 px drift, jumps 4.0 -> 1.7 px. Slow drift of a few px remains (camera moved by hand). Raw clips have no repeated frames (checked).
- Parth's fallback: "if not possible, set it cut-wise" (clean cuts between takes) - the cuts are clean cuts already.

## Cut-wise versions (owner-confirmed ask, Parth 2026-12-09: "make one cut-wise" + "one variation")
- Each clip is its own cut (key moment only, natural speed), hard cuts on the beat of the reference audio; steadiness measured on the files (fixed points drift 2-5 px, biggest jump 1.5-2.9 px at cuts).
- A: `Diorin R2 - Gold Compare (cuts, growing counts).mp4`, 16.5 s, 3-beat cuts, counts grow "1 necklace" ... "7 necklaces", "1 chain" at the end, header "Gold look, from ₹399".
- B (variation): `Diorin R2 - Gold Compare (cuts, fast, fixed counts).mp4`, 12.2 s, 2-beat cuts, fixed "7 necklaces" / "1 chain", header "7 layers or 1 chain?".
- Build: `R2\_workuild_cuts.py render A|B`. -13.5 LUFS (single pass), reference audio.
- The continuous 26 s version stays in `FINAL` too.

## Needs Parth's decision before posting
- The header says "from ₹399"; whether the seven necklaces shown are that price is not checked.
- "Real gold" is a staged side: whether that chain is real gold is unknown.
- One of the seven necklaces is silver-coloured, under the "18K PLATED" tag.
- "18K plated" was not checked against each product's page.
- The audio is not ours (may be muted or rejected on upload or in ads; not tested).
- No part of `60-Learning` was used.
