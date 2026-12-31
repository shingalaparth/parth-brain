---
id: 397a5171-c55d-40b5-9d22-f6d835632bbb
title: "R5 reel made - Meet Mehul, the brain for your business"
type: execution
summary: "What was built for R5 on 2026-12-23: script as voiced, files, how it was made, checks and open points"
area: mlabs-growth
up: "[[R5 team intro reel execution|R5 team intro reel execution]]"
status: active
created: "2026-12-23"
updated: "2026-12-24"
visibility: private
---
Up: [[R5 team intro reel execution|R5 team intro reel execution]]

# R5 reel made - Meet Mehul, the brain for your business

Built on 2026-12-23 after Parth's change of brief ([[2026-12-23-r5-reel-is-stand-alone-on-mlabs-with-mehul-only-no-team-intr|decision]]). Script: [[r5-script-three-people-two-parths-team-intro|R5 script as voiced]]. Project: [[r5-team-intro-reel|R5 team intro reel]]. **Not yet reviewed by Parth.**

## The file (measured)
`D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R5 - MLabs brain intro\MLabs R5 - Meet Mehul, the brain for your business.mp4`
1080x1920, 30 fps, 44.2 s, voice and sound effects, no music (Parth adds music himself). 46 MB, about 8.4 Mbps, sound at -14.8 LUFS. A higher-quality master (132 MB) is in `out\`.

## How it was made
| Part | How | Claim |
|---|---|---|
| Voice | ElevenLabs "MehulBhai Voice", eleven_v4, two takes of the whole script (403 credits each, 806 in all, reported by the tool); take A used. Pauses cut from 46.96 s to 41.49 s; loudest removed sample -33.4 dBFS | measured |
| Mehul's face | Seven stills from his own clips `Build with Mehul\Content\A3\3.MOV` and `4.MOV`, background removed, cut at the jaw line. The two clips are taken to be Mehul because the task brief says the folder holds his clips | interpretation for who it is; the rest measured |
| Bodies and outfits | Six full-body pictures generated in Google Flow (Nano Banana 3). The generated heads were erased before use, so only Mehul's real face is on screen | artifact-verified |
| Sets | Eight backgrounds generated in Flow: meadow, lockers, beach, lift, archive, packing room, studio, office. The grid room and the lift doors are drawn in the build | artifact-verified |
| Props | 24 clay-style icons generated in Flow as two sheets and cut apart; the seven bees are the website mascots | artifact-verified |
| Build | One HyperFrames project, 8 scene groups, all times taken from the voice word times (`analysis\build.py`) | artifact-verified |
| Flow credits | The images showed no credit charge on screen; the account balance was not read | not seen |

Counts: 9 sets, 6 body poses, 7 face expressions, 7 bees, about 20 props and cards, about 45 text pieces, 14 cuts (2 slide-ups, 1 door wipe, 1 pose flash, the rest hard cuts with Mehul locked in place).

## Checks done
| Check | Result | Claim |
|---|---|---|
| Every frame read by `analysis\check_final.py` (1,326 frames) | no black frame; the only fast frame changes are the two slide-ups, the door wipe and the one planned pose flash; no stray single-frame flash | measured |
| Sheets at 4 frames a second with the Instagram lines drawn (y 250 and y 1580), looked at by eye | captions at y 1330 and 1392, feet at y 1570, top words start at y 250 or lower; nothing important outside the lines | seen |
| First frame | "Meet Mehul", Mehul and the MlabsGrowth pill are on screen at 0.00 s | seen |
| Picture generator's mark | not visible in the lower right corner of any set after the fix | seen |
| Faces | only Mehul's real face; the generated heads were erased from the body pictures | artifact-verified |
| Numbers and names | no client name, spend, sales or account number on screen; "30-minute" is the published free audit | seen |
| Voice pauses | 26 cuts, 5.47 s removed, loudest removed sample -33.4 dBFS (below -30) | measured |
| HyperFrames lint | 0 errors (warnings are about file size and structure) | measured |
| Listening | not done: the voice was checked by transcript and timing only, nobody has listened to it yet | not checked |

## Faults found and fixed before sending
- The picture generator's small star sat in the lower right corner of every picture: removed from all eight sets (plain floors filled in, grass and lift patched with nearby texture); bodies and props lost it in the cut-out.
- The cut-out tool removed the grey laptop and half of the wooden chair together with the grey backdrop: both put back from the original pictures.
- Big words were hidden behind the head in three scenes: moved above the head or to chest height.
- A 4-pixel strip of the lift door showed at the right edge for 8 s: doors parked further out.
- Paper and pencil icons cut out badly: replaced by drawn paper sheets.

## Version 2 (2026-12-23, after Parth's correction)
Parth: "genrate maehul faec in chat gpt and use that and see ref in micro second u find more edit stuff you ahve to do" ([[2026-12-23-r5-mehul-face-comes-from-a-chatgpt-expression-sheet-made-fro|decision]]).

**File (measured):** same name and place, 1080x1920, 30 fps, 44.2 s, 47 MB, -14.8 LUFS. Version 1 is kept in the project's `Archive\` folder as `MLabs R5 - v1 video-still faces 2026-12-23.mp4`.

**Face:** three real photos of Mehul were uploaded to ChatGPT (Parth's account, his Chrome); it made one sheet of nine expressions (smile, laugh, talking, surprised, thinking, pout, tired, smirk, wink). The nine heads were cut out and replace the video stills everywhere. Sheet: `source\gpt\mehul_faces_sheet.png`; chat title in ChatGPT: "Create Expression Sheet".

**Edit details added from the frame-by-frame watch of the reference** (the full list is in the reference's `README.md`):
| Detail | Where in our reel |
|---|---|
| Colour-negative frames on a cut | lockers to beach (2 + 2 frames), pose change to the chair, lockers swap, last cut to the meadow |
| Soft rising wipe | studio to packing room, lockers to office |
| Big word letters in mixed order, gaps closing | "Brain"; the letters of "Mehul" settle on the first frames |
| Small words entering like stairs and closing up | every caption line |
| Thought cloud grows from dots | brain cloud by his head |
| Cards fan out from behind the head with blur | three business cards before "Brain" |
| A prop lands on the head | sunglasses drop onto his face on the beach |
| Tile pops above the head and flies off | queen-bee tile at "Business Brain" |
| Chat card grows from a dot and wobbles | three "New chat" cards |
| Face changes every quarter second | all scenes while he speaks |
| Doors close with a push-in and a shine | "Plot twist" |
| Stronger slow zoom, mist on the ground, pill from a blur | all scenes, meadow, ending |

**Checks (measured / seen):** all 1,326 frames read; fast changes only at the two slide-ups, the doors and the planned negative frames; sheets at 4 frames a second looked at with the Instagram lines; no generator mark; captions and feet inside the safe zone. Not checked: nobody has listened to the voice yet.

**Open:** the negative frames are dark blue for 2 to 4 frames because our sets are light; that is how the reference does it, but Parth dislikes dark backgrounds, so he should say if they stay. Mehul has not seen the generated faces. The long ground shadow is in the build but hardly visible on the grass.

## Face options (2026-12-24, waiting for Parth's pick)
Parth: "in this i dont think is face is match so i wnaqt fully match face so chekc prompt skill and regernate 3-5 option then i seclect best". The version 2 faces (a ChatGPT sheet of nine) are **not accepted** (owner-confirmed).

One big face per option, from four sharper, medium-distance frames of his clips. Prompts as sent: `source\face_options\prompts.md`; side by side with the real photo: `source\face_options\compare_options.jpg`.

| Option | How | Rough face-shape difference from his real frames (measured by me, lower is closer) |
|---|---|---|
| A | ChatGPT, "edit this photo, do not redraw", plain words | 3.3% |
| B | ChatGPT, JSON prompt | 5.0% |
| C | Google Flow (Nano Banana 3), plain words | 1.9% |
| D | Google Flow (Nano Banana 3), JSON prompt | 3.3% |
| E | His real frame, background removed, only levels and sharpness | his own photo |

The measurement is rough: pose and expression change it. Next: after his pick, make the other expressions from that one face and rebuild the reel.

## Open points (version 1)
- Parth has not approved the script wording, the voice take, the outfits or the look. Take B of the voice is kept in `source\voice\` if he prefers it.
- Language was assumed (Hinglish).
- Who is in the A3 clips was taken from the task brief, not confirmed by Parth.
- The reel says "Business Brain"; the website says "Brand Brain".
- Two Google Flow tabs were left open in Chrome (the browser tool would not close them).
- The lessons from this build could not be written into the `mlabs-motion-edit` skill file: the permission check blocked the edit. They are listed here instead.

## Lessons for the next reel of this kind
- Flow's new screen is a chat: ask for many pictures in one message and start with "still images only, no video".
- Chrome stops Flow downloads after about 4 to 8 files, and a script click blocks the tab: use real clicks and open the project in a new tab to go on. Files land in `D:\Downloads`.
- The generator's star is always at the same place (x 1275, y 2465 on a 1530x2720 picture).
- Check every cut-out against its original: grey objects on a grey backdrop and thin chair legs get lost.
- With a big head, a word behind the head loses its middle letters: keep big words above the head (y 250-480) or at chest height.

## Learning used

## Version 3 (2026-12-24): ChatGPT and your competitor
- File (measured): `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R5 - MLabs brain intro\MLabs R5 - ChatGPT and your competitor.mp4`, 1080x1920, 30 fps, 43.5 s, voice, sound effects and music ([[2026-12-24-r5-reel-uses-the-timeless-instrumental-as-background-music|decision]]); `... (no music).mp4` beside it. Version 2 is in that folder's `Archive\`.
- Script: [[r5-script-three-people-two-parths-team-intro|R5 script]] · decision: [[2026-12-24-r5-new-opening-script-and-calm-face-changes|new opening and calm face]] · face: [[2026-12-24-r5-face-is-option-a|option A]].
- New opening: chat window titled ChatGPT, black "Competitor" silhouette with website bees working for it, "New chat" cards and a spinning clock, black-and-white office with a GENERIC stamp, colour back on "Isiliye".
- Face: nine expressions remade from option A in ChatGPT; one expression per story beat.
- Voice: MehulBhai Voice, take B, pauses cut (the pause after "Isiliye..." kept). Opening words checked against his text: 41 of 41, 0 changed (spelling only: mai said as mein).
- Lessons: check that the big head does not cover words inside pictures; give a peek-in element opacity 0 before its entrance; after a fix in one scene, render only that part and join it (frame-exact).

## Variation H2 (2026-12-24): 2027 your competitor
- File (measured): `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R5 - MLabs brain intro\MLabs R5 - 2027 your competitor.mp4` (with music) and `... (no music).mp4`, 1080x1920, 43.4 s. The ChatGPT version is kept.
- Hook: [[r5-variation-2027-ai-fomo-hook|2027 hook options]] · [[2026-12-24-r5-variation-uses-hook-h2-the-2027-competitor-line|H2 decision]].
- Opening: a 2027 calendar card with the 2026 page falling away, then the competitor silhouette labelled "Competitor 2027" with the website bees.
- Voice: only the new line was generated (MehulBhai Voice, speed 1.10) and joined to the earlier take; the rest of the picture is the same as the ChatGPT version (frame compare).
- Build files now hold H2. The ChatGPT version's are `analysis\build_v3.py`, `analysis\words_v3.json` and `source\voice2\voice_v3_tight.wav`.
