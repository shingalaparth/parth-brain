---
name: mlabs-motion-edit
description: Make MLabs Growth (mlabsgrowth.com) 9:16 motion-graphics reels in the approved "yellow 3D" style. The look is a cream wall with a faint grid, one glossy black/yellow 3D prop per line, big Montserrat words that blur in and out, a voiceover cut tight, and a dark end screen with the wordmark and the audit CTA. The skill covers writing the script (reviewed first), using Parth's ElevenLabs voiceover or a Kokoro Indian female voice, cutting silences, building in HyperFrames + Three.js, and rendering a 1080p MP4 plus a no-music copy. Use when Parth asks for an "MLabs motion edit", a "motion graphics video for the agency", "make this kind of video (Klickpin/Pinterest reference) for MLabs", "use this voiceover and make the motion edit", "same style as the last motion edit", or "Motion Edit of MLabs N".
---

# MLabs motion edit

Two edits are approved by Parth (2026-10-13/14). Copy their style exactly. Parth said "I think this is the best" and "I want the result exactly the same".

| Edit | Folder (`D:\Exported video from capcut\Mehul_labs\Ai edits\`) | Voice | Length |
|---|---|---|---|
| Brand before ads | `Mlabsgrowth-motion-clarity\` | Kokoro `hf_beta` (Indian female), Claude's script | 34.6 s |
| Motion Edit of MLabs 1 (D2C infrastructure) | `Motion Edit of MLabs 1\` | Parth's ElevenLabs VO ("MehulBhai" voice), Parth's Hinglish script | 34.6 s |

Style source: the Klickpin "Solution Wagon" reel, saved in each project's `references\motion-reference.mp4`. Its look is grey 3D props and blur transitions. We recolour it to MLabs yellow and ink.

## Parth's rules (owner-confirmed)
1. **Script.** If Claude writes it, show it as a table first: voiceover / on-screen text / prop. **Do not build until Parth approves.** If Parth gives the script and voiceover, build straight away and save the script in the folder.
2. **Voice.** Use Parth's ElevenLabs file when he gives one. Otherwise use Kokoro `hf_beta`, `-l en-us`, speed 0.95 (`npx hyperframes tts`). He rejected US/UK male voices. Never use `-l hi` for English text, because it adds stray "he/and" sounds.
3. **Cut the silences.** Pauses become 0.11–0.16 s (`tighten_voice.py`). Then re-transcribe the voiceover and check that **every word survived**.
4. **Wordmark only at the start and end.** Show the MlabsGrowth pill for the first ~3.3 s and on the end screen. Never put it on every frame; Parth said it "does not look good".
5. **One idea per beat.** Each spoken line gets its big word(s) and its own 3D prop. Text lands on the word timestamps.
6. **No invented results, numbers or client claims.** CTA and claims come only from mlabsgrowth.com: "Book your free audit call", "Free 30-minute audit", "Human-led. Brand-focused." Re-check the site if unsure.
7. **New folder for every edit.** Keep the original voiceover in `source\` and the script in `SCRIPT.md`.
8. **Deliver** a 1080×1920 30 fps MP4 rendered at `--crf 12`, audio at −14 LUFS. Also deliver `<name>-no-music.mp4`, because Parth may add music in CapCut. Send both files when done.
9. Parth is a marketer. Ask only content questions (script, voice, CTA, music). Don't explain the build. Treat "make video" as approval to render after checks.

## The look (copy exactly)
- **Canvas:** 1080×1920, 30 fps, ~34–35 s. The voice starts at 0.2 s. Content stays inside y 400–1700 and x 60–1020.
- **Background:** cream radial gradient (`#fdfbf6` → `#d3cab5` edges), a soft white diagonal beam, and a dashed 110 px grid masked to the centre. Ink and yellow honeycomb hexagons sit top-left with a drop shadow. Blurred grey hexes sit bottom-right at 20 % opacity.
- **Colours:** yellow `#FACC15` (site button), ink `#131313`, cream `#F4F1E8`. The wordmark is "Mlabs" in yellow and "Growth" in white, Manrope 800, on an ink pill. Yellow text on cream fails contrast, so never use it.
- **Type:** Montserrat 500/600/700/800 (OFL, `public\fonts\`) and Manrope 800 for the wordmark.
  - Small lead-in: 48 px, 500, `#3a3a3a`.
  - Mid line: 74–84 px, 700.
  - Big word: 100–260 px, 800, −0.04em. It is either ink with a soft shadow, or a grey gradient `#2a2a2a→#777` (`.grad`).
  - Keep a big line ≤ ~950 px wide (chars × 0.62 × font-size).
- **Accents:**
  - A yellow highlighter bar under key words (`.hl-bar`, scaleX 0→1).
  - A yellow strike with a 4 px ink border for "not this" words.
  - Ink chips with a yellow number badge for questions or lists. They wrap at 920 px.
  - Yellow check ticks for "have it" lists.
- **Motion:**
  - Small words: `word()` = rise 30 px + blur 14→0, 0.45 s.
  - Big words: `bigIn()` = scale 0.9→1 + blur 22→0, expo.out.
  - Scene exit: `out()` = blur 20 + fade + scale 1.04, 0.22–0.3 s.
  - Lists: `swap()` one word per beat.
  - Chip block exit: chips whip up (y −320, stagger 0.025).
  - Wordmark: fades out at 3.05 s.
- **3D props** (Three.js, `public\motion\scene3d.mjs`):
  - Glossy ink (clearcoat) and honey yellow materials, RoomEnvironment reflections, NeutralToneMapping.
  - Soft VSM shadows on an invisible wall at z −1.7.
  - Each prop has a `WIN` window: visible from/until, blur-in, blur-out. The canvas gets a CSS focus-pull blur plus a fade.
  - Fast beats get 6-sample sub-frame motion blur (`FAST` list).
  - Positions use pixel coordinates via `V(px, py, z)`.
- **End screen:** dark radial background, four yellow ripple rings, a hex icon that draws on, the wordmark letter by letter, a yellow CTA pill with a shine sweep, the spoken CTA lines, `www.mlabsgrowth.com` at y 1700, and a fade to black over the last 0.45 s.
- **Audio:** the voice, a soft synth music bed (`make_music.py`, ducked under the voice), and synth sound effects (whoosh on prop entries, thud on landings, pop on chips and ticks, chime on reveals, boom on the end screen).

## Process
1. **Scaffold:** `bash scripts/new_motion_edit.sh "<Folder Name>" "<voiceover.mp3>" [script.txt]`. This creates the folder from `scripts/template/` and copies three.js, GSAP and the fonts from the last project. It also transcribes the voiceover, tightens it, re-transcribes it and makes the music.
   - With no voiceover yet: write the script and get approval. Then make the lines with `npx hyperframes tts "<line>" -v hf_beta -l en-us -s 0.95 -o public/audio/lines/NN.wav`. Place them with `build_audio.py` from the Brand-before-ads project (`scripts/props-brand-before-ads/`).
2. **Check the cut:** `analysis/words-check.json` must contain every script word. Video time = voice time + 0.2 s.
3. **Plan the beats:** for each line, choose the big word(s), the accent (highlight, strike, chips, ticks) and one prop. Reuse props from the library below before building new ones.
4. **Write `index.html`:** one `<section class="scene">` per line, with timings from the word list. Wordmark `#top` clip 0–3.5 s. End screen clip from the CTA line to the end. Audio clips: voice `data-start="0.2"`, then music and sfx.
5. **Write `scene3d.mjs`:** one `xxxAt(t)` per prop, plus `WIN` and `FAST` entries. Everything must be a pure function of `t`: no `Math.random`, use `lcg(seed)`.
6. **Audio:** `python analysis/build_audio.py`. Edit its `events` list to match the new beats. It writes `sfx.wav`, `music.wav` and `out/voice-and-sfx-no-music.wav`.
7. **Check:** `npx hyperframes lint` → 0 errors, then `npx hyperframes check` → passed. Mark intended overlaps with `data-layout-allow-occlusion` (on the text layer and canvas) or `data-layout-allow-overflow`.
8. **Look:** `npx hyperframes snapshot --at <every scene midpoint> --no-end` and read the contact sheets. Fix text that runs off the edge, props that cover text, and empty frames.
9. **Render:** `npx hyperframes render --crf 12 --player-ready-timeout 180000 --output out/hq-render.mp4`, then `bash analysis/finish.sh`. This loudnorms to −14 LUFS, makes the no-music copy and writes `analysis/final-sheet.jpg`. Read the sheet, then send both MP4s.

## Prop library (copy builders between projects)
- **Motion Edit of MLabs 1** (`scripts/template/public/motion/scene3d.mjs`):
  - product box (honey with ink tape and a hex logo decal)
  - stacking inventory boxes
  - falling sales chart (tube drawn with `setDrawRange` and bars)
  - Meta tile, gold card, order boxes that wobble, 3D question mark
  - infrastructure blocks (14 cubes drop in order)
  - six system tiles that orbit, collapse and rebuild around a hex core with "M" and connector lines
  - rocket that stalls and falls
- **Brand before ads** (`scripts/props-brand-before-ads/scene3d.mjs`):
  - rocket, plus a magnifier with a DOM lens that magnifies the text under it
  - chat bubbles with typing dots
  - card, platform tile ring
  - light bulb with flicker and room glow
  - question mark, Meta and Google Ads tiles
  - falling ₹ coins
  - seesaw (small yellow ball lifts the big black ball)
- **Tile glyphs** (`textures.mjs` → `glyph(kind)`): instagram, facebook, youtube, google, whatsapp, shopify, meta, gads, ads, tracking, automation, fulfilment, data, retention, M, hexlogo. Plus `cardFace()`, `coinFace()` and `glowSprite()` in the brand-before-ads copy.

## Speed lessons (measured on this PC)
- A render takes about 3 min for 35 s at `--crf 12` on the hardware GPU (Intel Iris Xe). Run **one render at a time**. Snapshots take about 1 min.
- `--quality delivery` gave only 2.8 Mbps. Use `--crf 12`, which gives about 4.4 Mbps and ~19 MB.
- Local **MusicGen does not work**: it fails with an access violation or MemoryError on the 2.4 GB weights. Use `make_music.py` (procedural, deterministic) instead.
- faster-whisper and kokoro-onnx are in the user site-packages, so use plain `python`, never `python -I`.
- **Whisper prompt for Hinglish** (`transcribe_words.py`):
  - With no prompt, whisper *translates* the Hindi into English.
  - With the script's opening lines as the prompt, it *skips* the first ~11 s and invents words.
  - Use a short Hinglish style hint plus a brand glossary; this is the built-in default. Tested: 100/100 words before and after tightening.
- `new_motion_edit.sh` takes ~85 s: two transcriptions, the cut and the music. `MLABS_EDITS=<dir>` makes it scaffold somewhere else, for example a test folder.
- Moving averages over 1.6 M samples: use cumsum. `np.convolve` with a 12k window hung for more than 5 min.
- `Get-Clipboard` errors in render logs are harmless noise. Before running `finish.sh`, check that `render exit 0` appears and the MP4 exists.
- Hold Studio previews until after the render. The render needs the GPU.

## Where things are
| What | Path |
|---|---|
| Edit folders | `D:\Exported video from capcut\Mehul_labs\Ai edits\<Folder>\` |
| three.js 0.181.2, GSAP 3.15, fonts | `...\Motion Edit of MLabs 1\public\vendor\`, `...\public\fonts\` (also in Windows user fonts) |
| Whisper model | `D:\AI-Storage\huggingface\hub\models--Systran--faster-whisper-small\` |
| HyperFrames skills | `~/.claude/skills/hyperframes*`, `general-video`, `media-use` |
| Brand facts | mlabsgrowth.com: yellow `rgb(250,204,21)`, Quicksand/Manrope, "Book my free audit call", free 30-min audit |
| Claude memory | `C:\Users\parth\.claude\projects\D--Exported-video-from-capcut-Mehul-labs-Ai-edits\memory\` (mlabs-motion-edit-1, voice-preference) |
