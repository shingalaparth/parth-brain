---
id: a5c789b2-e241-4395-be85-4f21a979d5bf
title: "Many hands cinematic reel"
type: project
summary: "19-second cinematic many-hands film made from one phone clip of Parth, based on a Pixper reel; method and files."
state: verify
owner: Parth Shingala
area: me
completion: "Parth approves the final video (or posts it)."
up: "[[Projects|Projects]]"
status: active
created: "2026-12-11"
updated: "2026-12-11"
visibility: private
---
Up: [[Projects|Projects]]

# Many hands cinematic reel

**Done when:** Parth approves the final video, or posts it.

## What it is (owner-confirmed 2026-12-11)
- Parth asked for the "many hands" opening of the reel https://www.instagram.com/reels/DgxWDyES7EW/ (by the_pixper, caption calls it an experimental sketch), made with his own phone clip, the same music, colour correction, the best quality possible, and a "Christopher Nolan" and "angel-type" look.
- **Interpretation:** "angel-type" was built as both a halo with arm wings and changing camera angles, because the words could mean either.
- Personal work, not an MLabs or Diorin video.

## Source (measured)
- `D:\Exported video from capcut\1 Mehul_labs\Ai edits\3 Personal\Many Hands\1\video_20261211_105429.mp4`: 1920x1080, about 30 fps, 29.3 s. Standing shot 7.4-14.5 s, close-up arm and hand 19-27 s.
- The phone changes its brightness during the clip, so every frame was evened out before the edit.

## Version 2: only the hand part, real room (owner-confirmed request 2026-12-11)
- Parth's feedback on version 1: no full film, no cinematic look, no changed background. Only the first hand part, like the reference frames. **This replaces version 1 as the wanted result.**
- `Parth - Many Hands (first part, real room).mp4`: 5.1 s, 1920x1080, 30 fps, first 5.1 s of the reference music. His original frames are kept (room, colours, shirt logo); 10 extra bare arms are added behind his body from 3.3 s, with a faint shadow on the wall.
- Arms: the sleeve is cut off, skin tone is matched to his real arm in the same shot, and each arm gets its own direction, size, start time and motion blur. Scripts `work\prep2.py` and `work\real.py` (full render about 2 minutes).
- Lesson: when Parth gives a reference, first make only the part he asked for and copy its look; offer any extra style as an option, do not build it.
- Difference from the reference: Parth looks at the camera, the reference actor looks at the hands.

## Version 1: cinematic film, scenes (cut on the reference music)
| Time | Scene |
|---|---|
| 0.0-3.3 s | Dark concrete wall, window light, slow push in |
| 3.3-5.1 s | Real arm swings out, 12 more arms burst out behind it (the music riser) |
| 5.1-8.0 s | Tilted close shot of the face, arms moving out of focus |
| 8.0-12.3 s | Two close shots of the hand, light shafts and dust |
| 12.3-16.4 s | Music boom: halo lights up, arm wings open on both sides, head bows |
| 16.4-19.3 s | Front close-up with the halo, fade to black |

## Method (reusable)
1. **Cut out without a green screen:** build an empty-wall picture from moments when nobody is in front of it, compare each frame with it, and take the edge colours from inside the body so no white line stays. Scripts `matte.py`, `batch.py`, `post.py`.
2. **Many arms from one arm:** different seconds of the close-up hand clip, each with its own angle, size, flip, delay and motion blur, fixed behind the shoulder. Script `film.py`.
3. **New room:** the real room (door, hooks, bulb) is replaced by a drawn concrete wall; light, shadows, rays, halo, dust and film grain are added in `film.py`. The shirt logo is painted out.
4. **Render in 1080p** (owner-confirmed 2026-12-11: "give me 1080, I don't need 4K"): `python render.py 1920 <folder> 3`. Measured: the last 40 frames took about 2 minutes in 1080p; 4K ran at only 4-12 frames a minute. Keep the frames off D: (2.4 GB free on 2026-12-11).
- HyperFrames, Remotion and OpenMotion were not used: they do not cut people out of footage.

## Music
- Taken from the reference reel (first 19.3 s). No track name is given on the reel, so the rights are **unknown**. A no-music copy is kept so the audio can be added inside Instagram instead.

## Files
Folder `D:\Exported video from capcut\1 Mehul_labs\Ai edits\3 Personal\Many Hands\1\` (measured 2026-12-11: 1920x1080, 24 fps, 19.3 s, about 86 MB):
- `Parth - Many Hands Cinematic (1080p).mp4` (with music)
- `Parth - Many Hands Cinematic (1080p) - NO MUSIC.mp4`
- `work\`: scripts and cutouts, needed only for changes (about 1.5 GB).

## Open
- Version 2 delivered 2026-12-11; waiting for feedback.
- Checked on frames, cut timing and full decode. Not checked by listening.
