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
1. **Intake:** `bash scripts/kit/new_job.sh "<Job name>" <footage file or folder>`. Read `analysis\INTAKE.md` (what is said, with times; length; HDR; real frame rate) and the frame strips. Do not re-watch or re-guess the footage. Older footage may already be indexed in `Ai edits\8 Shared\_Project Analysis\footage\`.
2. **Look up what is decided:** the voice sheet below, `35-Work-for-Others/diorin/Diorin hot.md`, the avatar's Decision notes.
3. **Ask every question once** (script, voice for a new avatar, offer, how many files) and give a time estimate. List the deliverables and their count.
   **His script is used word for word (Parth 2026-12-22).** Never add, drop, swap or "correct" a word or a line, not even for grammar, a price or a claim. Save his text as `voice\<id>.parth-script.txt`. If something should change, write it to him as "your line -> my suggestion -> why" and wait for his answer to that line; a yes to the whole plan does not cover it unless every change was listed next to his own words. Before making the voice: `python scripts/kit/script_check.py voice\<id>.parth-script.txt voice\<id>.txt` must say "changed places: 0" (or only the changes he approved).
4. **One sample, about 10 s:** real voice, captions, music, 2-3 clips. Send it and wait for his yes.
5. **Build all** (never stop after one when several were approved), check, render, run the checks in section 8, send each file as soon as it is ready, with a copy in `Ai edits\0 TO CHECK` until his yes.
6. **Save** the Decision and the project note **in that video set's own folder** (one thing, one folder): `add.py new decision "…" --project avatar-4-status-girl`; a new avatar or set first gets `add.py new project "Avatar 5 …" --area diorin --match avatar-5`. Delete only what he names.

### A change means the smallest redo
| He changes | Redo | Never |
|---|---|---|
| Voice, music, sound effect, level | new mix + `scripts/kit/swap_audio.py <video> <mix.wav>` | re-render the picture |
| One caption, one clip, one timing | edit the spec, `build_video.py` (cached), render only that video | rebuild the whole batch |
| Look or style | a new sample first | change many before he sees one |

"Do not change anything else" = keep the picture stream and every timing; back up the current file first.

### A set of new ads (Parth 2026-12-30)
New ads for one funnel stage run through `creative-funnel-flow`; this skill then does the video part. Before the sample, show him three things (rules: `.claude/skills/creative-funnel-flow/references/making-rules.md`):
1. **The source of every shot:** our clip, photo, website, motion, AI clip or to film.
2. **The product list for the whole set:** video -> piece(s). Not one mangalsutra in every video.
3. **AI clips:** lips closed, eyes on the hands, premium home, one person through the set, never as proof, and the jewellery is never drawn by AI.

## 3. Folder structure (made by `new_job.sh`)
```
Ai edits\1 Diorin\<Job>\          (layout: 50-How-To/ai-edits-folder-layout-on-d.md)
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
- Never put a "Made with AI" label or any AI tag on a creative (Parth 2026-12-30). A "make it like this reference" clip keeps the reference's own sound unless he says otherwise.
- **AI person acting (Parth 2026-12-30, after two wasted takes):** when he gives a reference, read its face at 4 frames a second first and copy exactly that (mouth, eyes, head, hands). Make the still with that expression first (free) and compare it side by side; dress the person well (no printed nightie look); only then animate, with the same still as first AND last frame, in Flow Veo 3.1 Lite. The motion prompt never mentions speaking, lips or mouth words ("do not speak" made her talk). One take; a second take only after he says yes.
- No emoji in text on his videos; the text boxes sit evenly above the head.
- Text never on a face, body or jewellery. Avatar videos: all text inside y 420-1250 (one file also works in Feed).
- Skin: light clean-up only (version B), real wardrobe and background colours, warm and not dark.
- No flicker or wobble: no moving cut-out masks, check real frame rate before slowing, still background for flat-lays, tone-map HDR.
- 1080p, not 4K. A reference video = copy only the part he names, keep his footage.

### Influencer videos (Parth 2026-12-18)
Their voice and music are never touched (copy the audio). First 3-4 s: no overlays. B-roll only of the same design the creator shows; locker clip cropped to the locker only. Captions: main words only, small clean white sans, one key word in another style, one fixed place (reference `References\\earlier - pin 958422364469848570`). Plan first, start only after his yes. Caption look chosen: bold white Montserrat, dark outline, gold key word (Option 1). Finals keep the creator's file name (no suffix). Run the speech check in the language spoken (Pragati: English mode worked, Hindi mode was garbled). Tool: `scripts/influencer/inf_build.py` (cutaways + captions, audio copied); a render takes about 1-3 minutes per video.

**Customer reviews (Parth 2026-12-23):** show the real WhatsApp screenshot, never drawn or retyped bubbles (they look edited). Soft blur on numbers (phone about 80%, order number) and on half of every customer name, also inside system messages ("Minal uses a default timer"); profile photos stay. Story photos (1080x1920, one chat each) use the same look: `Plan\_project\story.py`. The jewellery behind must match the review (earring review = earring) and show no other brand. Hindi voice for reviews: talk like a friend, no list of "X ji kehti hain". The jewellery video plays full screen and the screenshot is attached on it like an image, never covering the jewellery. No faces in the background: hands, wrist, neck, ear only. **Mangalsutra version (Parth 2026-12-24):** he asks for a new background = change only the background; chats, layout, lines, voice and songs of the liked version stay. Mangalsutra clips behind, big and sharp, only designs live on the site; tool that follows the pendant: `scripts/customer-reviews/prepm.py`. One new word in a liked voice: `joinvoice.py` (new first words joined to the old recording). **Handheld close-ups must be stabilised and measured before sending (Parth 2026-12-24):** `stab.py` locks the pendant and takes every k-th frame of the 100 fps clip (never an uneven speed); `shake.py` must show under about 0.5 px, `jump.py` only the cuts. A start with one plain clip looks too simple: open with 2 or 3 mangalsutras at once, in layers. Never rewrite a customer's message; use another real chat. **Review stories (Parth 2026-12-24):** simple: picture + full screenshot with the half blurred name, nothing else; a ring, earring or bracelet review shows that jewellery, necklace and order reviews a mangalsutra (`storyc.py`). The reply is the biggest thing on screen; move close to it so it can be read (it builds trust). **Instagram layout (Parth 2026-12-23):** the chat sits in the centre, never low. Nothing to read below y 1550 (account name, caption), above y 220, or right of x 950 between y 1000 and 1570 (buttons). Draw these zones over sample frames before sending. Jewellery goes above the chat. **Songs (2026-12-23):** Parth wants modern, English if it fits, and lets me download free-licence music. Never rip commercial songs. Search pixabay.com/music: page data shows `isAiGenerated` and `hasYoutubeContentId` (pick false for ads); artists Rockot and FASSounds fit fashion. Start on the lyrics, lock cuts to the kick drum; music about 14 dB under a voice. Example: `Edit\code\music.py`. Video builder: `Ai edits\1 Diorin\Customer reviews\Edit\code\` (chat card pops in, then moves close to the reply; measure the real bpm with a straight-line fit before cutting on the beat).

**Picture must match her words (Parth 2026-12-23, Poornima):** read the words with times against the frames; when she says mangalsutra, the mangalsutra is on screen, not the box. Fix it with her own clips from later in the video (cropped, so her own burned-in text is out), voice untouched. Examples: `scripts/influencer/voice_match_poornima.py`; black bars, reversed DIORIN and a song under a video with no speech: `border_flip_suhani.py` + `song_suhani.sh`. A commercial song: always give a no-music copy too. Start a song where its lyrics start, not on the quiet intro (Parth 2026-12-23). Adding a song never removes the creator's own sound: her effects stay on top and the song dips under them (Parth 2026-12-23; `suhani_variations.py main`). Full-caption look: small white words as spoken + main words big gold italic (`poornima_all_captions.py`). The word Diorin in captions is always brand rose #BC8A97 with a thin white edge (Parth 2026-12-23).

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
   Then `python scripts/kit/flash_check.py <file>`: two picture jumps within 6 frames = a flash (Poornima 2026-12-23: one old frame between two cuts at 26.4 s, missed on the 2-per-second sheet). Cut by frame number, never by rounded seconds.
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
Simple and short. Answer what he asks, then act. Ask before starting, then finish without stopping (he leaves). A render he stopped, or videos he called good, are not touched again unless he asks: read today's activity log and the project note before restarting any stopped job (2026-12-24). Never write in `E:\Business\Brains\mehul_brain`. Posting, spending and live ad changes need his (and for Meta, Mehul's) OK.

## Matching products to footage (Parth 2026-12-21)
For a product video, a match is the same pendant AND the same bead layout (many vs few). Compare the real pendant at full size for every candidate clip run, never from the notes alone. For each match record how it is shown: **worn on the neck**, **palm / in hand**, or **card / dish only**, with seconds of each. A product video should show the piece worn; palm-only counts as weaker. Example output: `Ai edits\1 Diorin\Website product videos\1 Plan\` (PDF and `product-map.csv`).
- **Compare with every look-alike, not only the product you hope for (2026-12-23):** include products that already have a video and drafts. Narayani was once marked ready with clips of Mahagauri. Count stones and beads, read any name visible on a screen, then get a blind second check. Not sure: ask Parth with the website photo, the clip close-up and the product link. Before saying "no clip exists", open every clip marked unsure second by second at full quality, to its end (2026-12-23: a hand hid Gomati until the last half second).
- **Product videos, making to upload:** all tools and the exact Shopify steps are in [scripts/product-video/README.md](scripts/product-video/README.md); the project page says what is done and what is next: `35-Work-for-Others/diorin/projects/mangalsutra-product-videos/mangalsutra-product-videos.md`.
- **Grey or pale background clips (Parth 2026-12-24):** the gold looks white and soft there. Measure every shot with `blur.py`, colour-fix with `grade.py`, and change a soft shot for a sharp palm or hand shot.
- **Uploading (Parth 2026-12-24):** the files go up exactly as they are in `3 Final\Finals done`, with their music, video first; one product first, he checks it, then the rest.
- **Product page video (seen on diorin.com 2026-12-24):** the gallery shows only the middle square of a 9:16 video, starts muted with a sound button, and loops. Keep the pendant inside y 420-1500 of 1920.
- **Style for these product videos (Parth 2026-12-23):** use many different clips and angles, the best and clearest ones; one real close-up in every video with no quality loss; slight movement; smooth change between clips; **10 s or less**; a **different** feel-good instrumental in each (love, Indian marriage vibe). Music: Pixabay search data shows `isAiGenerated` and `hasYoutubeContentId`, take only tracks where both are false; pick a part without voice, cut on the beat. Tool: `Ai edits\1 Diorin\Website product videos\_work\clip-check\mk3.py` (framing in `pos.py`, checks `chk.py`, picture sheet `qa2.py`) (one resample from 4K, close-up at most 2x, hand shake removed, every third frame of 100 at 90 % speed, 5 % slow zoom, 0.3 s blend; about 60 to 75 s per video, one at a time).
- **New iPhone clips are 4K HLG at real 100 fps:** natural colour came from `zscale=tin=bt709:pin=bt2020:min=bt2020nc:t=bt709:p=bt709:m=bt709:r=tv`; the usual tone maps looked too red. Quick frames: `ffmpeg -skip_frame nokey`.
