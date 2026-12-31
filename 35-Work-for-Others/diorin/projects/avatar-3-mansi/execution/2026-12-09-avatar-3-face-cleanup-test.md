---
id: 0162bea8-fe10-45de-8bd2-f523f0c3430f
title: "Avatar 3 face cleanup test"
type: execution
summary: "2026-12-09 test: simple face-skin cleanup on raw clip IMG_1995, two light versions (A, B) after Parth said the first try was too smooth; he picked B on 2026-12-09."
area: diorin
up: "[[Avatar 3 Mansi execution|Avatar 3 Mansi execution]]"
status: active
created: "2026-12-09"
updated: "2026-12-10"
visibility: private
---
Up: [[Avatar 3 Mansi execution|Avatar 3 Mansi execution]]

# Avatar 3 face cleanup test

**Status (2026-12-10):** Parth picked **version B** (owner-confirmed, 2026-12-09: "B is good in look and skin also"). Used in all six Avatar 3 videos → [[2026-12-10-avatar-3-mansi-six-videos]].

## What Parth asked
Raw clip `D:\Editing Project\Diorin\Shoots\Mansi shoot outfits avatar\2026-12-09_+91 99097 52975_001_IMG_1995.MOV.mov`: "can clear model face?" Read as: calm the visible skin marks on the model's face (interpretation, not confirmed). The avatar face stays on screen (avatar-first rule), so the face was not hidden.
**Parth's feedback, same day (owner-confirmed):** the first try (medium and strong smoothing) looked "too much, not good". Keep it **simple and keep the face structure visible**, and give another variation to decide. Rule for the Avatar 3 clips: marks calmer, but skin texture, nose and cheek shading stay.

## The clip (measured)
- 4K portrait (2160x3840), HEVC 10-bit HLG, 30 fps, 196 frames, 6.53 s. Audio very quiet.
- Woman in a red mirror-work kurti, gold hoops, a thin pendant chain (not a mangalsutra); hair and earring poses, turns from side to front. Face visible the whole time.
- Red and brown skin marks clearly visible on forehead and cheeks.

## What was done (measured)
- Same colour path as the Avatar 1,2 kit: scale to 1080x1920, hable tone map, light eq (`TONEMAP` in build_video.py).
- MediaPipe face mesh finds the face in 196 of 196 frames. Mask = face oval minus eyes, eyebrows, lips; very dark pixels (hair, nostrils) ignored. Outside the mask no pixel changes (checked on 2 frames).
- **First try (rejected):** medium and strong. They smoothed brightness, so the skin looked plastic and the nose and cheek lost shape. Kept in `_first_try_too_smooth`.
- **Second try, simple (current):** brightness is mostly left as shot; only small dark spots are lifted and red/brown colour patches are calmed.
  - **A (light):** least change.
  - **B (a bit more):** marks clearly calmer, still natural.
- Frame-to-frame change inside the face stays at or below the original (3.7 original, 3.1 A, 3.0 B), so no flicker was added.

## Files
- Test folder: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 3\_face_test\`: `IMG_1995_simple_A_light.mp4`, `IMG_1995_simple_B_a_bit_more.mp4`, `IMG_1995_compare_original_A_B.mp4`, `IMG_1995_before_after_A_B.png`.
- Tool: `...\Avatar 3 diorin creatives\_tools\retouch_face.py` (system Python with OpenCV and MediaPipe; a small protobuf shim, nothing installed). Presets used: `clean2` = A, `clean` = B. About 2 minutes per 6.5 s clip.
- Test clips are 1080x1920 SDR (already tone mapped), not the 4K original.

## Open
- Parth's pick: done, B (2026-12-09).
- A 4K version is needed only if a shot crops in tight; the tool would then run on the full 4K frame.
- Clip index made 2026-12-10: `8 Shared\_Project Analysis\footage\avatar-3-mansi-shoot\INDEX.md`.
- Related: [[2026-11-27-mangalsutra-video-ads-which-work]].

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-11-avatar-3-outfit-girl-mansi-voice-and-final-videos|Avatar 3 outfit girl Mansi voice and final videos]]
<!-- /links.py -->
