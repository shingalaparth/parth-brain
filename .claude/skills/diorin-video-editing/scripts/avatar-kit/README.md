# _diorin_shared — avatar creative kit (HyperFrames)

Made 2026-12-03 for the six Diorin avatar creatives (Married Women 1-3, Burned Once 1-3). Same idea as the MLabs `_mlabs_shared` kit: **one spec per video -> one command builds the project -> one command renders it.** A change (caption, cut, clip, voice) is a spec edit + re-run; only the changed shots are re-encoded.

## Folder map (`Avatar diorin creatives\`)
| Path | What |
|---|---|
| `Script.txt` | the six scripts (as written by the team) |
| `specs\<id>.json` | one spec per video: caption chunks, shots (clip + start second + which caption it starts on), music, end card |
| `voice\<id>.txt` | the exact words to speak (made from the spec; give this text to the voice tool) |
| `voice\<id>.mp3` | the real voiceover (Palak / ElevenLabs) — drop it here, then `--voice` |
| `projects\<name>\` | one HyperFrames project per video (index.html, public/clips, public/audio/mix.wav, analysis/timeline.json) |
| `source-6th-shoot\` | durable copy of the 20 hands/mangalsutra clips the specs use (the originals sit in temporary `E:\tmp\6th shoot`; `build_video.py` falls back to this copy) |
| `FINAL\` | finished mp4s (-14 LUFS); `FINAL\_qa\` = QA contact sheets |
| `PLAN.md` | generated clip plan + reuse check (`python _diorin_shared\plan_report.py`) |
| `_diorin_shared\` | this kit |

Clip analysis (do not re-watch the footage): `8 Shared\_Project Analysis\footage\track-5-avatars\INDEX.md` and `...\6th-shoot\INDEX.md`.

## Commands (run from `_diorin_shared`, plain `python`)
```
python build_video.py ..\specs\married-1.json --voice ..\voice\married-1.mp3   # new voice: transcribe, align, prep shots, mix, write index.html
python build_video.py ..\specs\married-1.json                                   # after a spec edit (cached, seconds)
bash render.sh "Married 1 - Shine Chali Jati Hai" check                         # hyperframes check only
bash render.sh "Married 1 - Shine Chali Jati Hai"                               # check + render + loudnorm -> ..\FINAL\<name>.mp4  (one render at a time, ~4-5 min)
python qa_sheet.py ..\FINAL\<name>.mp4 ..\FINAL\_qa\<name>                      # 3 fps contact sheets to look at
python plan_report.py                                                           # PLAN.md + reuse + avatar/face checks
```
`bash` = Git Bash. Voice: `voice_prep.py` (mono 48k, edge silence trimmed) + faster-whisper word times (`mlabs-motion-edit/scripts/transcribe_words.py`) + `align.py` (script words <-> heard words, so a mis-heard word never moves a cut).

## Fast flow (2026-12-03, use this; ~4.5 min render per 43 s video)
1. Voice: spell for the ear in `voice/tts/<id>.txt` - brand "Dee-orin", 18K "ay-teen karat", numbers in English words ("one thousand plus", "four point five plus"). New word or number? Make one short ElevenLabs test clip with 2-4 spellings, Parth picks by ear, only then the full takes. Send him the brand/number parts before rendering.
2. Save the ElevenLabs word times of each take as `voice/<id>.words.json` ([[start, end, word], ...]); the build uses them instead of whisper (whisper sometimes translates Hindi to English and breaks caption timing).
3. `bash build_all.sh [ids]` (builds only), then check: `python plan_report.py` = 0 problems and no clip whose seconds overlap in two videos; avatar face at 0 s in every video; look at every changed shot.
4. `bash render_fast.sh <ids>` - one video at a time, 2 Chrome workers, `--no-low-memory-mode` (the renderer would otherwise pick 1 worker on this 8 GB PC), repeat check skipped. Run nothing heavy alongside.
5. `python qa_sheet.py ../FINAL/<name>.mp4 <out> 1` + loudness check (ebur128 Summary) on every file.

## Spec fields
- `chunks`: caption lines in speaking order. `[word]` = rose highlight, `|` = line break. Object form: `{"t": "...", "style": "hook|small|offer", "cap": "top|mid|low", "say": "spoken text if different", "sub": "offer subline"}`.
- `shots`: `{"clip": "t5:IMG_3218" | "6th:IMG_2020", "ss": <start s in the clip>, "chunk": <caption index or its first words>, "speed": 0.8, "cap": "top|low", "zoom": [1.0, 1.08], "origin": "50% 40%", "crop": {"s": 0.55, "x": 0.5, "y": 0.8}}`. A shot lasts until the next shot's caption starts. If the voice makes a shot longer than the clip allows, the builder moves `ss` earlier, then slows down (never below 0.6x), then stops with a message.
- `crop` = tight 9:16 window of the 4K frame (s = fraction of the frame, x/y = its centre): used to remove a face from a hands clip.
- `end`: end card (tear card with a product clip, DIORIN wordmark, line, sub), starts 0.3 s after the last word.
- `music`: track from `Mangalsutra TOFU\_music`, `start` = offset inside the track, `db` = loudness before ducking.

## Rules built in
- Avatar faces only: A clips in A videos, B clips in B videos; hands and mangalsutra from the 6th shoot only where `face_free_cut` is `yes` (or cropped). `plan_report.py` flags a wrong avatar or a foreign face.
- Captions, offer and end card inside y 420-1250 (since 2026-12-03, Parth: one 9:16 file that also works in Feed 4:5 and 1:1; y 420-1500 = middle square, below 1250 = Reels UI). Old reels-only CSS: `kit/avatar.v5-reels.bak.css`. Check: `python square_sheet.py <snapshot dir> <id>` (draws the 1:1/4:5 boxes) and `bash feed_previews.sh <FINAL mp4>` (1:1 and 4:5 preview files). One chunk at a time, entering whole (Diorin rule R2). Check every video's QA sheet for text on the jewellery or on eyes before delivering (rule R1).
- Look and end card come from the TOFU/Katha kit (`kit\katha.*`, `kit\tofu.*`) plus `kit\avatar.*`.
- HDR (HLG) phone clips are tone-mapped to SDR in `prep_shot` (hable, npl 203, light gamma/saturation lift).

## Lessons added 2026-12-10 (Married 5 and 6)
- `render.sh` finds its own folder now; it used to hard-code the old folder name and silently failed after the folder was renamed to "Avatar 1,2 diorin creatives".
- Square brackets `[word]` highlight a word in normal captions only. In `"style": "offer"` chunks they print literally ("KOI BHI [DO],") - write the offer chunk without brackets.
- Parth 2026-12-10: show the avatar's face again in the MIDDLE of every video (about 3 s, eyes down, no smile, no speech in the window), not only in the first second, so people remember the character.
- `plan_report.py`: a shot with `"avatar_ok": true` is allowed to use the other avatar's clip (Parth's OK, e.g. the locker clip IMG_3252 cropped on the safe).
- Stop a running render with TaskStop, then also kill the leftover `hyperframes render` node/cmd processes, or two renders fight for 8 GB RAM.


## Added 2026-12-10 (Married 5-6 v2)
- Parth's pace rule: no shot longer than 3 s, and every shot moves slightly (`"zoom": [1.0, 1.08]` in, `[1.09, 1.0]` out, alternate them).
- Shot `"panels": [{clip, ss, jy, crop, zoom}, {..., "at": s}]`: split screen that grows 1 -> 2 -> 3. `jy` = height of the jewellery in the 1920 px picture. Captions on the seams: chunk `"y": px` plus a solid box in the spec `css`.
- `crop` flags: `"bw": 1` (black and white), `"dull": 1` (lost shine), `"pop": 1` (product sharpening). Spec: `"vo"` voice start, `"css"` extra styles. Chunk `"hold": s` keeps a caption longer.
- Check designs, not only clip numbers: 2075 = 2086, 2080 = 2092, 1966 = 2047 are the same mangalsutra in two shots.
- `bash render_v2_folder.sh "<folder>" "<project>"`: full mix + NO MUSIC file into FINAL\<folder>.
- Music level (Parth 2026-12-10): `"db": -37, "duck": 8` = about 20 dB under the voice. The old -27 / 6 was too loud.

## Changes in the skill copy (2026-12-14)
- Clips of this job: `"job:<file name>"` (index written by `scripts/kit/intake.py`); seconds where someone talks are avoided (`"speech_ok": true` on a shot overrides).
- No sound effects unless the spec has `"sfx": true`.
- Music is read from `8 Shared\_Project Analysis\shared-assets\Mangalsutra-TOFU-music` (the old `Mangalsutra TOFU\_music` folder is gone).

## Added 2026-12-22 (Married Iteration 1-6)
- Clips made in Google Flow go in `source-ai-clips\` with a `probe.json` (list of `file, path, duration_s, display_w, display_h, hdr`) and are used as `"ai:<file name without .mp4>"`.
- When `voice/<id>.words.json` exists, the build skips Whisper (`voice_prep.py --no-words`): saves minutes per video and the ElevenLabs times are exact.
- Many specs at once: write them from one small Python file (`specs/make_iterations.py`), with helpers for a shot, a split screen, a crop and the offer line.
- `plan_report.py` also checks every split-screen panel. A crop that only changes colour (`pop`, `dull`) no longer counts as cropping a person out.
- Flow: "Frames" mode takes a start and an end picture. Shiny to dull was made from one picture and its tarnished edit. The picker list changes order after each send, so look before sending. Download at most 4 clips per tab, then open a new tab (Chrome stops the fifth without a message).
