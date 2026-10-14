---
name: mlabs-motion-edit
description: Make MLabs Growth (mlabsgrowth.com) 9:16 motion-graphics reels in the approved "yellow 3D" style. The look is a cream wall with a faint grid, one glossy black/yellow 3D prop per line, big Montserrat words that blur in and out, a voiceover cut tight, and a dark end screen with the wordmark and the audit CTA. The skill covers writing the script (reviewed first), using Parth's ElevenLabs voiceover or a Kokoro Indian female voice, cutting silences, building in HyperFrames + Three.js, and rendering ONE 1080p MP4 with voice and sound effects but no music (Parth adds music in CapCut). Use when Parth asks for an "MLabs motion edit", a "motion graphics video for the agency", "make this kind of video (Klickpin/Pinterest reference) for MLabs", "use this voiceover and make the motion edit", "same style as the last motion edit", or "Motion Edit of MLabs N".
---

# MLabs motion edit

Brand before ads and Motion Edit 1 were approved by Parth (2026-10-13/14): "I think this is the best", "I want the result exactly the same". Edits 2 and 3 were delivered on 2026-10-14 and are waiting for his feedback. Keep the theme and quality of all of them.

| Edit | Folder (`D:\Exported video from capcut\Mehul_labs\Ai edits\`) | Voice | Length |
|---|---|---|---|
| Brand before ads | `Mlabsgrowth-motion-clarity\` | Kokoro `hf_beta` (Indian female), Claude's script | 34.6 s |
| Motion Edit of MLabs 1 (D2C infrastructure) | `Motion Edit of MLabs 1\` | Parth's ElevenLabs VO ("MehulBhai" voice), Parth's Hinglish script | 34.6 s |
| Motion Edit of MLabs 2 (the hiring trap) — delivered 2026-10-14, waiting for Parth's feedback | `Motion Edit of MLabs 2\` | Parth's ElevenLabs VO, Hinglish script | 43.6 s |

| Motion Edit of MLabs 3 (the profit leak) — delivered 2026-10-14, waiting for Parth's feedback | `Motion Edit of MLabs 3\` | Parth's ElevenLabs VO, Hinglish script | 36.6 s |

Edits 2 and 3 show two different ways to keep the series fresh while keeping the theme. See "Variations" below.

Style source: the Klickpin "Solution Wagon" reel, saved in each project's `references\motion-reference.mp4`. Its look is grey 3D props and blur transitions. We recolour it to MLabs yellow and ink.

## Parth's rules (owner-confirmed)
1. **Script.** If Claude writes it, show it as a table first: voiceover / on-screen text / prop. **Do not build until Parth approves.** If Parth gives the script and voiceover, build straight away and save the script in the folder.
2. **Voice.** Use Parth's ElevenLabs file when he gives one. Otherwise use Kokoro `hf_beta`, `-l en-us`, speed 0.95 (`npx hyperframes tts`). He rejected US/UK male voices. Never use `-l hi` for English text, because it adds stray "he/and" sounds.
3. **Cut the silences.** Pauses become 0.11–0.16 s (`tighten_voice.py`). The script prints the *loudest removed frame* and fails if it is above −30 dB, which proves that only silence was cut (Edit 2: −35 dB, 4.3 s removed). Re-transcribing the voiceover is only a rough cross-check, because Whisper randomly skips or translates Hinglish lines.
4. **Wordmark only at the start and end.** Show the MlabsGrowth pill for the first ~3.3 s and on the end screen. Never put it on every frame; Parth said it "does not look good".
5. **One idea per beat.** Each spoken line gets its big word(s) plus a prop, or a callout on the hero object. Text lands on the speech-chunk starts (exact), not on Whisper's word times (they drift).
6. **No invented results, numbers or client claims.** CTA and claims come only from mlabsgrowth.com ("Book your free audit call", "Free 30-minute audit", "Human-led. Brand-focused.") or from Parth's own script (for example "up to 3X more efficiency" in Edit 2, which is owner-supplied). Re-check the site if unsure.
7. **New folder for every edit.** Keep the original voiceover in `source\` and the script in `SCRIPT.md`.
8. **Deliver ONE file: `<Folder-Name>-no-music.mp4`** = picture + voice + sound effects, **no music**, 1080×1920, 30 fps, rendered at `--crf 12`, audio −14 LUFS (Parth 2026-10-14: "every time you export 2, with music and without music, I only need without music, why not just do it"). Parth adds music himself in CapCut. So: **never export a with-music version, never generate music, never ask about music**, and keep the `<audio id="music">` tag out of `index.html`. Do music only if he asks for it (`make_music*.py` stay in the skill for that day; `build_audio.py` builds `music.wav` when `analysis/music-raw.wav` exists). Send that one file when done.
9. Parth is a marketer. Ask only content questions (script, voice, CTA). Don't explain the build. Treat "make video" as approval to render after checks. When the answer to a question is obvious from what he already said, do it instead of asking.
10. **The first 3–5 seconds matter most** (Parth 2026-10-14). The hook text must be fully readable on **frame 0**. Add motion in the first 0.3 s and a payoff beat by ~2 s (a snap, slam, flash or shake with a strong sound effect). Then cut to the story with a clear transition.
11. **Each new edit must look different from the last ones** (Parth 2026-10-14: "make different from old 2 videos") while keeping the theme: yellow, ink, cream, honeycomb, glossy 3D, Montserrat. Change at least the world (cream wall / dark / yellow), the hook idea, the hero props, how scenes connect (scene per line vs one continuous object), the transition device and the end card. Never reuse a hero prop from an earlier edit. Edit 1 used the cream wall with a prop per line, Edit 2 a dark caution-tape hook with yellow wipes and a conveyor, and Edit 3 a dark honeycomb world with one leaking pipe and a flood-to-ticket ending. The next edit needs a fourth world: for example cream-white with big editorial type, a split screen, a camera orbiting around one 3D object, or an isometric city.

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
- **Audio:** the voice and synth sound effects only (whoosh on prop entries, thud on landings, pop on chips and ticks, chime on reveals, boom on the end screen). **No music** (rule 8): Parth adds it in CapCut.

## Variations (proven in Edit 2: use them to keep the series fresh)
- **Dark hook:** an ink radial background, two scrolling yellow/ink caution tapes with the topic words ("⚠ D2C TRAP"), and white plus yellow hook words already on frame 0. A huge payoff word slams in (scale 1.7→1, 0.22 s) with a red offset shadow. At the same moment the 3D prop snaps, the camera shakes (decaying sine on the camera position), a cream flash hits and a red/yellow burst SVG appears.
- **Yellow wipe transition:** a skewed yellow slab with hazard-stripe edges sweeps across (`wipe(cover)`, 0.24 s in, 0.32 s out). Switch the background at the exact cover moment with `tl.set`. Use it 3–4 times, at section changes only.
- **Colour screens:** a full-yellow screen with an ink grid for the big question ("REAL SCALING?", slammed words plus a scribble underline), and a yellow end screen with an ink pill wordmark, an ink CTA button with yellow text, and a 3D ink hexagon with a yellow "M" that sways (it never spins edge-on).
- **Red accent `#FF5A4E`** only for problem moments: cost lines, the "atka" lock, a "+1 hire" badge, the crossed-out hire, the red edge pulse. Yellow stays the solution colour.
- **Seek-safe counters** ("1X→2X→3X"): stack the versions in one spot and switch them with `tl.set` opacity. Never use `tl.call` or textContent.
- **HUD labels:** small ink tags ("ORDERS ↑", "TEAM ↑") and "+1" badges placed at the known pixel positions of the 3D props.

## World B: one continuous diagram (Edit 3: use it as a second recipe)
Instead of one prop per line, build ONE hero object that stays on screen and let the script add parts to it. Edit 3 is a glass pipe that carries ₹ coins (revenue) from a funnel down to a small PROFIT stack, with five joints that leak.
- **Dark honeycomb world:** `#0d0c09` warm radial gradient, a faint yellow hexagon pattern (`<pattern>` path: `M51.96 0 L103.92 30 L103.92 90 L51.96 120 L0 90 L0 30 Z M51.96 120 L51.96 180`, tile 103.92×180) masked to the centre, a hex outline cluster bottom right, a headline scrim (dark gradient behind the top 860 px).
- **Hook = a camera move, not just text:** frame 0 already shows "REVENUE 3X" (huge yellow gradient text with a glow, 380 px), the big funnel with coins raining in, and the wordmark pill. On "3X": text punch, a shock ring, a coin fountain, camera shake. Then the camera dives down the pipe (0.35 → 1.35 s, 360° shutter) to the PROFIT stack, where a dashed level line says the profit has not moved. At 3.0 s it pulls back to the full view as the first leak opens.
- **Callouts that stick to 3D points:** `updateAnchors(t)` projects a local 3D point through the camera and writes `--px/--py` CSS variables on `.anchor` elements (`transform: translate(var(--px), var(--py))`). **Animate only the inner element, never the anchor**: GSAP would overwrite the anchor's CSS transform. Wrappers that centre things (`translateY(-50%)`) also stay un-animated.
- **Accumulating tags with leader lines:** each leak adds a red-outlined ink pill ("HIGH CAC", "LOW ROAS", "HEAVY DISCOUNTS", "RETURNS + RTO", "TEAM & AGENCY COSTS") at its joint, with a leader line. Part 2 of a pill ("+ RTO", "& AGENCY COSTS") grows in with `maxWidth` when that word is spoken. Pills are `max ~465 px` wide at 30 px.
- **"Many brands" beat:** clone the system twice (same builder, different open leaks) and pop the clones in around their centre (`placeMid`), with the headline "Har D2C brand ka LEAK ALAG".
- **Question beat:** "?" badges on every nozzle, a red "?" slam, then the headline words swap to "REVENUE ↑" (yellow) and "COSTS ↑" (red) while the inflow and the jets grow, and a rubber-stamp "ATKA" lands on "PROFIT" with a shake.
- **Audit beat:** a glowing scanner ring slides down the pipe while three zone cards (ADS, SHOPIFY STORE, ORDER OPERATIONS with `glyph()` icons) pop in at the matching joints, then a reticle hops joint to joint and locks on one with the label "WHICH LEAK?". It never claims which leak is first, because that is what the call reveals.
- **Flood-to-ticket ending:** a yellow liquid slab with two sine-wave edges rises over the dark scene (0.5 s), a cream ticket (880×1040, perforation line, side notches cut with a CSS `mask`) drops in with a bounce and fills in sync with the voice (FREE / 30-MINUTE / AUDIT, then the three spoken lines, "Book karo →" button, URL on the yellow below). Fade to black over the last 0.45 s.
- **SFX (and music only if Parth ever asks for it):** the dripping-marimba bed in `make_music_leak.py` (unused by default: drone + riser + heartbeat hook, A-minor ostinato for the leaks, bright arps for "many brands", kicks drop out for the question, rising filter for costs, warm F-C-G-Am for the audit, brighter C-G-Am-F with claps for the ticket). SFX: clank + hiss + coin shower at every leak, ping per scanned zone, liquid whoosh + bubbles on the flood.

## Process
1. **Scaffold:** `bash scripts/new_motion_edit.sh "<Folder Name>" "<voiceover.mp3>" [script.txt]`. This creates the folder from `scripts/template/` and copies three.js, GSAP and the fonts from the last project. It also transcribes the voiceover, tightens it, re-transcribes it and prints the speech chunks. It makes no music.
   - With no voiceover yet: write the script and get approval. Then make the lines with `npx hyperframes tts "<line>" -v hf_beta -l en-us -s 0.95 -o public/audio/lines/NN.wav`. Place them with `build_audio.py` from the Brand-before-ads project (`scripts/props-brand-before-ads/`).
2. **Check the cut:** the scaffold prints "loudest removed frame" (must be below −30 dB) and then the **speech chunks** (exact phrase start/end in video time, from `speech_chunks.py`). Anchor every scene to a chunk start. Use `analysis/words-check.json` only for the order of words inside a chunk: Whisper's word times drift up to 0.3 s late in the clip. Video length = voice length + 0.2 s + ~1.9 s end hold; the scaffold prints it (use it for the root `data-duration` and for `build_audio.py <dur>`).
3. **Plan the beats:** for each line, choose the big word(s), the accent (highlight, strike, chips, ticks) and one prop. Reuse props from the library below before building new ones.
4. **Write `index.html`:** one `<section class="scene">` per line, with timings from the word list. Wordmark `#top` clip 0–3.5 s. End screen clip from the CTA line to the end. Audio clips: voice `data-start="0.2"` and sfx. No music tag.
5. **Write `scene3d.mjs`:** one `xxxAt(t)` per prop, plus `WIN` and `FAST` entries. Everything must be a pure function of `t`: no `Math.random`, use `lcg(seed)`.
6. **Audio:** edit the `events` list in `analysis/build_audio.py` to match the new beats, then run `python analysis/build_audio.py <dur>`. It writes `sfx.wav` and `out/voice-and-sfx-no-music.wav` (voice + sound effects). It builds `music.wav` only if `analysis/music-raw.wav` exists, which is only when Parth asks for music (then run `make_music.py` / `make_music_pulse.py` / `make_music_leak.py <dur>` and put the `<audio id="music">` tag back).
7. **Check:** `npx hyperframes lint` → 0 errors, then `npx hyperframes check` → passed. The full-frame 3D canvas counts as "covering" any text that stays on screen across two check samples. Fix it by **putting all text layers above the canvas in DOM order** (Edit 3), or put `data-layout-allow-occlusion` on **that text element itself** and on any inner `<span>` the check names (Edits 1 and 2; an attribute on an ancestor is not enough). A scrim that sits in the same layer as the labels counts as an opaque cover too: give it its own layer between the canvas and the labels. Use `data-layout-allow-overflow` for intended overflow, including a full-bleed canvas ("canvas content touches the frame edge") and the flood.
8. **Look:** `npx hyperframes snapshot --at <every scene midpoint> --no-end` and read the contact sheets. Fix text that runs off the edge, props that cover text, and empty frames.
9. **Render:** `npx hyperframes render --crf 12 --player-ready-timeout 180000 --output out/hq-render.mp4`, then `bash analysis/finish.sh`. This makes the one deliverable `out/<Folder-Name>-no-music.mp4` (render picture + `voice-and-sfx-no-music.wav`, −14 LUFS) and writes `analysis/final-sheet.jpg` (15 evenly spaced frames). Read the sheet, then send that one MP4.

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
- **Motion Edit of MLabs 2** (`scripts/props-edit-2/scene3d.mjs` and `index.html`):
  - mousetrap that snaps shut on a "D2C" box (hinged steel bar, wooden base)
  - order-box pile plus chess-pawn "people" that pop in with "+1" badges
  - revenue (yellow), cost (red) and profit (ink) lines drawn as tubes with tip balls, plus a padlock on the flat profit line
  - three meshing gears (extruded gear shapes, ratio by teeth)
  - AI workflow: four tiles (box, AI chip, chat, check) on curved tubes with glowing dots flowing along them
  - podium with the team on top and a yellow spotlight glow
  - conveyor belt with accelerating boxes through a yellow "AI" gate, three crew pawns, and a red ghost hire that gets crossed out
  - 3D ink hexagon with a yellow "M" for a light end screen
- **Motion Edit of MLabs 3** (`scripts/props-edit-3/scene3d.mjs` and `index.html`; it uses the template's `textures.mjs`):
  - `buildSystem()`: honey funnel (outer honey, darker inside), glass pipe (transparent cylinder + two partial-cylinder highlight strips), five hollow honey collars with bolts, a red LED ring and a steel nozzle each, a pedestal and a coin stack whose texture repeats with its height, a soft halo sprite, and a scanner ring + disc
  - `CoinSwarm`: ONE `InstancedMesh` (760 ₹ coins) for rain, burst, pipe flow and every jet
  - deterministic particle jets: a coin's launch times are `base + n·P`, its state comes from the leak schedule *at its launch time*, and its flight is closed-form (`x = x0 + vx·age`, `y = y0 + vy·age − ½g·age²`), so jets can open, close and boost at any time with no state
  - flow thinning: a coin is visible if `hash(i) ≤ Π(1 − leak fraction)` for the joints above it, so coins vanish behind the collars; the thinning (not the visible leaks) explains why the PROFIT stack stays the same
  - three systems for "every brand's leak is different", a camera path from keyframes with a focus-on-3D-point helper (`focusCam`), a camera shake list, and floating dust points for parallax during the dive
- **Tile glyphs** (`textures.mjs` → `glyph(kind)`): instagram, facebook, youtube, google, whatsapp, shopify, meta, gads, ads, tracking, automation, fulfilment, data, retention, M, hexlogo, box, ai, chat, check, plus `txt:ANY` (any short word, e.g. `txt:D2C`). `cardFace()`, `coinFace()` and `glowSprite()` are there too.

## Speed lessons (measured on this PC)
- A render takes about 3 min for 35 s at `--crf 12` on the hardware GPU (Intel Iris Xe). Run **one render at a time**. Snapshots take about 1 min.
- `--quality delivery` gave only 2.8 Mbps. Use `--crf 12`, which gives about 4.4 Mbps and ~19 MB.
- Local **MusicGen does not work**: it fails with an access violation or MemoryError on the 2.4 GB weights. If music is ever requested, use the procedural `make_music*.py` scripts instead.
- faster-whisper and kokoro-onnx are in the user site-packages, so use plain `python`, never `python -I`.
- **Whisper prompt for Hinglish** (`transcribe_words.py`):
  - With no prompt, whisper *translates* the Hindi into English.
  - With the script's opening lines as the prompt, it *skips* the first ~11 s and invents words.
  - Use a short Hinglish style hint plus a brand glossary; this is the built-in default. Tested: 100/100 words before and after tightening.
- `new_motion_edit.sh` takes ~80 s: two transcriptions and the cut. `MLABS_EDITS=<dir>` makes it scaffold somewhere else, for example a test folder.
- Moving averages over 1.6 M samples: use cumsum. `np.convolve` with a 12k window hung for more than 5 min.
- `Get-Clipboard` errors in render logs are harmless noise. Before running `finish.sh`, check that `render exit 0` appears and the MP4 exists.
- Hold Studio previews until after the render. The render needs the GPU.

## Build lessons (Edit 3: avoid these mistakes)
- **Solid caps hide the inside:** a joint collar made from a closed cylinder showed a yellow disc and hid the whole pipe and its coins. Collars and end rings must be open-ended (`CylinderGeometry(..., true)` with `DoubleSide`) plus torus flanges.
- **`background-clip: text` + `text-shadow`** paints a dark shadow over the gradient fill (the giant "3X" turned dark olive). Use `text-shadow: none` on the gradient element and put the glow (`filter: drop-shadow`) on a wrapper.
- **Elements whose first tween uses `immediateRender: false`** are visible from frame 0 unless the CSS starts them at `opacity: 0` (the stamp, "?" badges and reticle all showed in the first frame).
- **A CSS `mask` clips `box-shadow`:** give the masked ticket its shadow with `filter: drop-shadow` on the parent.
- **Yellow text on top of a yellow 3D pipe is unreadable.** Use white headlines on the dark scrim there, and keep yellow for the big "3X" and the highlights.
- **Layout:** the tag column at the right needs x ≤ 1015; headline blocks must end ~60 px above the funnel rim (y ≈ 550). Caps text width ≈ chars × 0.7 × font-size.
- **Clipping SFX:** stacked impacts (boom + thud + chime + coin shower) hit 1.0. Keep each impact's total gain below ~0.8 and run a soft limiter (`tanh` above 0.8) over the SFX track before writing it.
- **Camera dive:** use a 360° shutter (`1/30 s`) for the whip, 6 samples. Coins and collars streak; a flat pipe alone barely blurs.
- Render time on this PC (Intel Iris Xe, 1080×1920, 6-sample blur windows, transparent glass, ~700 instanced coins): **3 min 46 s for 36.6 s**, one worker. The file is big (about 60 MB at `--crf 12`) because coins and particles carry a lot of detail; a flat 2D-heavy edit stays near 20 MB.

## Where things are
| What | Path |
|---|---|
| Edit folders | `D:\Exported video from capcut\Mehul_labs\Ai edits\<Folder>\` |
| three.js 0.181.2, GSAP 3.15, fonts | `...\Motion Edit of MLabs 1\public\vendor\`, `...\public\fonts\` (also in Windows user fonts) |
| Whisper model | `D:\AI-Storage\huggingface\hub\models--Systran--faster-whisper-small\` |
| HyperFrames skills | `~/.claude/skills/hyperframes*`, `general-video`, `media-use` |
| Brand facts | mlabsgrowth.com: yellow `rgb(250,204,21)`, Quicksand/Manrope, "Book my free audit call", free 30-min audit |
| Claude memory | `C:\Users\parth\.claude\projects\D--Exported-video-from-capcut-Mehul-labs-Ai-edits\memory\` (mlabs-motion-edit-1, voice-preference) |

Note: `scripts/template/` is still Edit 1 (its `textures.mjs` has the Edit 1 glyphs, `coinFace()`, `glowSprite()`). Start a new edit from it, or copy `scripts/props-edit-2/` or `scripts/props-edit-3/` (index.html + scene3d.mjs + audio scripts) over it for those structures. `props-edit-2/textures.mjs` has the most glyphs. `analysis/make_music_leak.py` and `build_audio.py` from `props-edit-3/` are the newest audio builders: copy `build_audio.py` into the new project's `analysis/` and edit its event times (the music scripts are only for a music request).
