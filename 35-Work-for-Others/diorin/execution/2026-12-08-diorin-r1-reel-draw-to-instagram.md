---
id: 5ada6fae-0707-4ff8-b9c3-56a76cf3e94a
title: "2026-12-08 Diorin R1 reel - draw to Instagram"
type: execution
summary: "2026-12-08: 11.4 s reel from Parth's drawing clip in the style of a reference; phone screen rebuilt from the real public @diorin.official profile; colour corrected; not posted."
area: diorin
up: "[[Diorin execution|Diorin — Execution]]"
status: active
created: "2026-12-08"
updated: "2026-12-08"
visibility: private
---
Up: [[Diorin execution|Diorin — Execution]]

# 2026-12-08 Diorin R1 reel - draw to Instagram

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

## Ask (owner-confirmed, Parth 2026-12-08)
Edit `D:\Exported video from capcut\Mehul_labs\Ai edits\Content diorin\R 1` (reference + 2 raw WhatsApp clips) like the reference; colour correct the dark clips; the phone screen looked bad, so rebuild it like the reference and fit it properly.

## Result (measured on the final file)
- `R 1\FINAL\Diorin R1 - Draw To Instagram.mp4`: 11.4 s, 1080x1920, 30 fps, -14.0 LUFS, peak -2.1 dBFS. Not posted.
- Drawing from raw clip 1 (frames 28-164), camera locked, flat-field colour correction, faint handwriting removed from the paper.
- Phone screen: an app-style layout built from crops of the public @diorin.official profile (snapshot 2026-12-08: 11.8K followers, 1 following). The "What if, Alia wears Diorin" post is left out of the grid (celebrity likeness).
- Raw clip 2 (website on the phone) not used.
- Music: Mixkit "indian-love" from the TOFU kit; marker, pop, shine and whoosh sounds.
- Rebuild: `R 1\_work\make_screen.py`, then `R 1\_work\build.py render`.

## Round 2 (owner-confirmed ask, Parth 2026-12-08)
- Ask: use the reference's audio; the phone wobbles frame to frame, fix it.
- Audio is now the reference's own (Glossic reel); timing copied from it (screen on 3.7 s, end card 6.3 s). Length 10.3 s, -14.0 LUFS. This replaces the Mixkit music and effects above.
- Wobble cause: per-frame camera correction of the handheld clip. Fix: the background and phone are one still picture; only the hand and the drawn line come from the moving clip. Measured phone movement: 2.5 px mean / 13 px max before, 0.02 px mean after.
- The reference audio is not ours: posting or advertising with it may get muted or flagged (hypothesis, not tested).

## Round 3 (owner-confirmed ask, Parth 2026-12-08)
- Ask: remove the Instagram logo and "@diorin.official" text, also at the end; the first second flickers frame by frame.
- Overlays and the end card removed; the video is now 8.0 s and ends on the scrolling profile.
- Flicker cause: a wide cut-out around the marker carried shaky paper and line from the clip. Fix: the clip is no longer shown; one marker cut-out moves along the traced stroke and the line grows from its tip.
- Measured on the final file (frames 0-3.5 s): 0 pixels change outside the pen and line; no line pixel disappears again. -14.0 LUFS.

## Unknown / to improve
- Raw clips are WhatsApp copies (720x1280); original camera files would give a sharper video.
- The audio was not listened to by the assistant (it cannot hear).
- No part of `60-Learning` was used.
