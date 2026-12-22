---
name: diorin-video-editing
description: Make or change any Diorin video fast and right the first time - avatar videos with AI voice (HyperFrames avatar kit, one folder and one spec per video), lip sync of an AI voice on a person, cinematic captions, split-screen making videos, and 9:16 product ads with text cards. One 10-second sample for approval, then finish all; checks before sending; sound changes without re-rendering. Use whenever Parth gives footage or a script, or asks to "edit this video", "make the avatar videos", "add voice", "lip sync", "change the voice / music / captions", "fix this video", "make ads from these clips", "make premium" or "make the next batch".
---

# Diorin video editing

Goal (Parth 2026-12-14): he gives a video, it comes out fast, with few changes. Read this file before touching footage.

## 1. Pick the kind of job
| Job | Method | Tools |
|---|---|---|
| Avatar + AI voiceover over footage (default) | HyperFrames avatar kit: one spec per video builds the project | `scripts/kit/new_job.sh`, `scripts/avatar-kit/` |
| AI voice that must match a person's lips | takes fitted on real word times | `scripts/kit/voice_fit.py`, `scripts/lip-and-cinematic/` |
| Cinematic story look (captions per speaker, film title, grade) | ffmpeg + ASS, renders in minutes | `scripts/lip-and-cinematic/a4_cine.py`, `a4_grade.py` |
| "Making" / craft videos with split screens | Python frame engine | `scripts/split-screen/engine.py`, `s1.py` (spec example) |
| Product ads with text cards (hook, price, end card) | rules R1-R13 | [product-ads.md](product-ads.md) |
| MLabs motion graphics | not this skill | `mlabs-motion-edit` |

`lip-and-cinematic/` and `split-screen/` are working examples made for one job each: copy into the new job and change the lines and paths.

## 2. Order of work (one approval, then finish everything)
1. **Intake:** `bash scripts/kit/new_job.sh "<Job name>" <footage file or folder>`. Read `analysis\INTAKE.md` (what is said, with times; length; HDR; real frame rate) and the frame strips. Do not re-watch or re-guess the footage. Older footage may already be indexed in `Ai edits\_Project Analysis\footage\`.
2. **Look up what is decided:** the voice sheet below, `35-Work-for-Others/diorin/Diorin hot.md`, the avatar's Decision notes.
3. **Ask every question once** (script, voice for a new avatar, offer, how many files) and give a time estimate. List the deliverables and their count.
   **His script is used word for word (Parth 2026-12-22).** Never add, drop, swap or "correct" a word or a line, not even for grammar, a price or a claim. Save his text as `voice\<id>.parth-script.txt`. If something should change, write it to him as "your line -> my suggestion -> why" and wait for his answer to that line; a yes to the whole plan does not cover it unless every change was listed next to his own words. Before making the voice: `python scripts/kit/script_check.py voice\<id>.parth-script.txt voice\<id>.txt` must say "changed places: 0" (or only the changes he approved).
4. **One sample, about 10 s:** real voice, captions, music, 2-3 clips. Send it and wait for his yes.
5. **Build all** (never stop after one when several were approved), check, render, run the checks in section 8, send each file as soon as it is ready.
6. **Save** the Decision and the project note **in that video set's own folder** (one thing, one folder): `add.py new decision "…" --project avatar-4-status-girl`; a new avatar or set first gets `add.py new project "Avatar 5 …" --area diorin --match avatar-5`. Delete only what he names.

### A change means the smallest redo
| He changes | Redo | Never |
|---|---|---|
| Voice, music, sound effect, level | new mix + `scripts/kit/swap_audio.py <video> <mix.wav>` | re-render the picture |
| One caption, one clip, one timing | edit the spec, `build_video.py` (cached), render only that video | rebuild the whole batch |
| Look or style | a new sample first | change many before he sees one |

"Do not change anything else" = keep the picture stream and every timing; back up the current file first.

## 3. Folder structure (made by `new_job.sh`)
```
Ai edits\<Job>\
  raw\              footage, or a note saying where it lives
  analysis\         INTAKE.md, frame strips, word times
  specs\<id>.json   one spec per video: caption chunks, shots, music, end card
  voice\            <id>.txt (spoken spelling), <id>.mp3, <id>.words.json
  projects\<name>\  HyperFrames project: index.html, public\clips, public\audio\mix.wav, analysis\timeline.json, out\
  _diorin_shared\   the kit (build_video.py, render.sh, kit\*.css/js)
  FINAL\            finished files only; _qa\ check sheets; NO MUSIC\ only when he asks
```
Commands, run from `<Job>\_diorin_shared` (details and spec fields: `scripts/avatar-kit/README.md`):
```
python build_video.py ..\specs\<id>.json --voice ..\voice\<id>.mp3    # voice prep, word times, shots, mix, index.html
python plan_report.py                                                 # reuse and avatar-face checks: 0 problems before any render
bash build_all.sh <id> <id> ...                                       # build every video first (always pass the ids)
bash render_fast.sh <id> <id> ...                                     # then render one at a time
```
Footage of this job is used in a spec as `"job:<file name>"`; clips of the older shoots as `t5:`, `t6:`, `6th:`. The kit was made for the married / burned-once avatars: for another avatar check the clip prefixes, end card and fonts in `build_video.py` and `kit\` on the sample.

## 4. Voice sheet (owner-confirmed; never guess)
| Avatar | Voice (ElevenLabs) |
|---|---|
| 1 Married woman, 2 Burned once | Palak |
| 3 Mansi (outfit girl) | Geet M `MSW4lLtYz03g2rQLpawz` (he once called it "Palak": ask before switching) |
| 4 Status girl | Geet M; her friend in black (Mansi): Anika `jUjRbhZWoMK4aDciW36V` |

A new avatar: 2-3 numbered options, he picks by ear; add the row here and record the Decision.

- **Spellings in the spoken text:** `Dee-orin` (never plain Diorin), `ay-teen karat` (never 18K or "eighteen"), `one thousand plus orders per day`, `four point five plus customer rating`. Captions keep DIORIN, 18K, 4.5+. Hindi lines in Devanagari.
- **A new brand word or number:** one short test clip with 2-4 spellings before any full take. His ear decides; Whisper cannot judge pronunciation.
- **Use ElevenLabs word times**, not Whisper (Whisper translates Hinglish and breaks captions).
- **Sound:** clear full voice, no whisper style, no added room echo or "thought" effect. Never stretch syllable by syllable. Over about 1.3x, make a faster take. If a plain speed change is needed use `atempo`, not `rubberband` (breathy).
- **A person on camera:** keep their real recording, cleaned at about 60% strength. AI voice only when he asks or the take is unusable.
- **Music** about 20 dB under the voice (15-19 dB was accepted on Avatar 4). **No sound effects unless asked**; never ping, tick or snip sounds. Final loudness -14 LUFS.

## 5. Lip sync (AI voice on a person)
1. Write the line to fit what the mouth is already doing ("badhiya badhiya" matched Mansi's lips). Ask him if a shot could say something easier.
2. Goals = real word times from the take (intake `*.words.json`). On a noisy take the Voice Changer gave gibberish; new takes fitted to the times worked.
3. Two or more takes per line, then `python voice_fit.py <takes> <goals.json> <out> --mouth <mouth.json>`. It keeps each line in one piece and reports speed, word error and mouth agreement. Mouth openness per frame: `lip-and-cinematic/a4_mouth.py`.
4. Never let a source clip show someone talking over our voiceover: cut those moments.

## 6. Picture rules he has given
- **No AI maker's mark, ever (Parth 2026-12-22):** generated clips (Google Flow: Gemini star + "Veo", bottom right) are zoomed so the mark is out of frame. The kit does it for `ai:` clips (`MARKS` in `build_video.py`); for a new generator look at its corners and add its set there. Before any render run `python ai_marks.py "<projects>\<name>*"` and look at the sheet.
- **One person per avatar (Parth 2026-12-22):** only the avatar's own face is ever shown. Any other woman (6th shoot, the other avatar) is hands or neck only: zoom in until no chin or lips are in frame, and never use her smiling with the parcel at the end. Crop out other brands' names on clothes (Valentino blouse in IMG_3285-3287). Check the avatar's own face shots too: no half-closed eyes, no odd mouth.
- **First clip must be special:** no wide plain shot or basic palm shot as the opening; use a very close shot, a split screen or an unboxing.
- Avatar's face at second 0 and again mid-video (about 3 s, eyes down, no smile, no speech) so people remember the character.
- First line spoken within 3-4 s; hook readable on frame 0. No clip over 3 s; slight smooth zoom, alternating in and out.
- No silent music-only break. No repeated shot or design in a video; give each video its own clips; use 2-3 panel split screens when the footage allows.
- Every clip fits its line: no smile on a problem line, no gift box on an offer line, no phone screen with "2 Lakh+" or a sale timer.
- Text never on a face, body or jewellery. Avatar videos: all text inside y 420-1250 (one file also works in Feed).
- Skin: light clean-up only (version B), real wardrobe and background colours, warm and not dark.
- No flicker or wobble: no moving cut-out masks, check real frame rate before slowing, still background for flat-lays, tone-map HDR.
- 1080p, not 4K. A reference video = copy only the part he names, keep his footage.

### Influencer videos (Parth 2026-12-18)
Their voice and music are never touched (copy the audio). First 3-4 s: no overlays. B-roll only of the same design the creator shows; locker clip cropped to the locker only. Captions: main words only, small clean white sans, one key word in another style, one fixed place (reference `References\\earlier - pin 958422364469848570`). Plan first, start only after his yes. Caption look chosen: bold white Montserrat, dark outline, gold key word (Option 1). Finals keep the creator's file name (no suffix). Run the speech check in the language spoken (Pragati: English mode worked, Hindi mode was garbled). Tool: `scripts/influencer/inf_build.py` (cutaways + captions, audio copied); a render takes about 1-3 minutes per video.

## 7. Speed (this PC: 8 GB RAM, Intel Iris Xe)
| Step | Measured | When |
|---|---|---|
| Avatar video, 42 s: `hyperframes check` | 45 s | 2026-12-14 |
| Avatar video, 42 s: render + loudness | 5 min (2 workers); six in a row were 4.3-4.8 min each | 2026-12-14 / 12-03 |
| Sound-only change (swap, no render) | 3 s | 2026-12-14 |
| New job from 2 raw clips to a checked 9 s sample (intake 57 s, build 50 s, check + render 116 s) | under 4 min | 2026-12-14 |
| MLabs motion video, 30-45 s: render | about 2-4 min | 2026-10 (that skill) |

So six 40-second videos render in about 30 minutes: the rest of the time goes on decisions, which is why the sample comes first.

- One render at a time, 2 workers with `--no-low-memory-mode` (set by `render_fast.sh`); no Whisper or other heavy work beside it; temp files in `D:\hf-tmp`.
- Whisper `large-v3` on this CPU can take over 10 minutes: use `small` for intake and never hold a finished file back for a long check.
- Say the time before starting. Send finished files at once; keep updates to a line.

## 8. Checks before he sees a file
0. Generated clips used? `scripts/avatar-kit/ai_marks.py` sheet looked at: no star, no "Veo", no logo in any corner.
1. `python scripts/kit/check_video.py FINAL\<file>.mp4` (size, loudness, black, frozen, silent gaps, long shots; add `--captions caps.ass --clean <no-text.mp4>` for text on a person).
2. Look at every 2-per-second sheet in `_qa`, and each split panel on its own (hands or product visible, no feet).
3. Captions against the words actually spoken; transcribe the final voice.
4. After a mix change, confirm which files went into the mix (a reused variable once brought back old noise and echo without anyone asking).
5. Say plainly what could not be judged: nothing is checked by ear.
6. **Before any render, look at three frames of every prepared shot (start, middle, end)** straight from `projects\<name>\public\clips`: about 25 s per video. Look for: half-closed eyes, a smile or pout on a problem line, the pink DIORIN box behind a problem line, another brand's name on clothes (VALENTINO top in IMG_3285 to 3287), an empty first half, two similar designs next to each other.
7. `python spec_order.py <ids>` first: a caption word used twice ("Apne", "Lekin") puts a shot on the wrong line and stops the build.
8. Split screens: set `jy` (height of the pendant in the 1920 px picture) for every panel, and bring in panel 2 within 0.3 s when the caption box sits at y 905.
9. **One frame per caption before rendering:** `npx hyperframes snapshot --at <caption times>` in the project, then `sheet_captions.py <n>`. This found 9 problems on 2026-12-22 that the clip sheet did not show: text or the price box on a pendant, a soft-focus opening shot, a locker brand name. `sheet_clips.py <n>` (add `SHOTS=4,7`) makes the clip sheet of step 6.
10. **Each clip against its line (Parth 2026-12-22):** the mangalsutra must be large and clear in any clip that talks about it; the action must match the words (a woman busy at a mirror does not say "roz pehenne ke liye kya?"); a face keeps one calm expression for the whole clip (no look down, up and away).

## 9. What cost hours before
| What happened | Rule now |
|---|---|
| 4 voice rounds: "aathara karat", "Daai-orin" | test clip first; the spellings above |
| Voices he disliked (Tara; a whispery one) | the voice sheet; samples by ear |
| Voice "catching" after syllable stretching and glued pieces | `voice_fit.py`, faster takes |
| Noise and echo came back after a script change | check the mix inputs |
| Text on faces, flicker, repeated clips, silent break, loud SFX | sections 6 and 8 |
| Made 1 video when 3 were asked | list and count deliverables before and after |
| Whole video re-rendered for a sound change | `swap_audio.py` |
| Built a whole new look from a reference | smallest faithful version first |
| Hours passed with no estimate | time first, early sample |
| AI clips went out with the Veo text and Gemini star visible, two in the hook | kit zooms the mark out; `ai_marks.py` sheet before render |
| Browser snapshots and 4K reads beside a build: memory full, builds 4 times slower (2026-12-22) | one heavy job at a time; read prepared clips and the old `sheets\` instead |

## Working with Parth
Simple and short. Answer what he asks, then act. Ask before starting, then finish without stopping (he leaves). Never write in `E:\Business\Brains\mehul_brain`. Posting, spending and live ad changes need his (and for Meta, Mehul's) OK.

## Matching products to footage (Parth 2026-12-21)
For a product video, a match is the same pendant AND the same bead layout (many vs few). Compare the real pendant at full size for every candidate clip run, never from the notes alone. For each match record how it is shown: **worn on the neck**, **palm / in hand**, or **card / dish only**, with seconds of each. A product video should show the piece worn; palm-only counts as weaker. Example output: `Ai edits\Web-videos\Diorin-Mangalsutra-Pending-Videos.html`.
