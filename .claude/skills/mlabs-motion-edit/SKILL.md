---
name: mlabs-motion-edit
description: Make MLabs Growth (mlabsgrowth.com) 9:16 motion-graphics reels and Meta-ad creatives in the approved "yellow 3D" style. The look is light worlds only (cream wall, yellow honeycomb, or a Surat paper map), glossy black/yellow 3D props, the website's fluffy bee mascots flying with dotted trails, big Montserrat words that blur in and out, a voiceover cut tight, and a light end card with the wordmark and the audit CTA. The skill covers writing the script (reviewed first), using Parth's ElevenLabs voiceover or a Kokoro Indian female voice, cutting silences, building in HyperFrames + Three.js, and rendering ONE 1080p MP4 with voice and sound effects but no music (Parth adds music in CapCut). Use when Parth asks for an "MLabs motion edit", a "motion graphics video for the agency", "make this kind of video (Klickpin/Pinterest reference) for MLabs", "use this voiceover and make the motion edit", "same style as the last motion edit", or "Motion Edit of MLabs N".
---

# MLabs motion edit

Brand before ads and Motion Edit 1 were approved by Parth (2026-10-13/14): "I think this is the best", "I want the result exactly the same". He liked Edits 1 and 2 and **disliked Edit 3** (2026-10-15: "the third video is black, so black things are annoying and look messy; the first video is on a white BG, so it looks good"). Edits 4–10 (2026-10-15, Meta-ad batch, 4 of them for Surat) use the shared **kit** below: light worlds only, the website bees in every reel, three concepts that stay close to Edits 1–2.

| Edit | Folder (`D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\`) | Voice | Length |
|---|---|---|---|
| Brand before ads | `Mlabsgrowth-motion-clarity\` | Kokoro `hf_beta` (Indian female), Claude's script | 34.6 s |
| Motion Edit of MLabs 1 (D2C infrastructure) | `Motion Edit of MLabs 1\` | Parth's ElevenLabs VO ("MehulBhai" voice), Parth's Hinglish script | 34.6 s |
| Motion Edit of MLabs 2 (the hiring trap) — delivered 2026-10-14, waiting for Parth's feedback | `Motion Edit of MLabs 2\` | Parth's ElevenLabs VO, Hinglish script | 43.6 s |

| Motion Edit of MLabs 3 (the profit leak) — **disliked: dark world** | `Motion Edit of MLabs 3\` | Parth's ElevenLabs VO, Hinglish script | 36.6 s |
| Motion Edit of MLabs 4 (AI competitors) — kit concept B | `Motion Edit of MLabs 4\` | Parth's ElevenLabs VO | 31.9 s |
| Motion Edit of MLabs 5 (AI assistant in your pocket) — concept A | `Motion Edit of MLabs 5\` | Parth's ElevenLabs VO | 28.8 s |
| Motion Edit of MLabs 6 (D2C infrastructure gaps, Edit 1 script re-voiced) — concept A | `Motion Edit of MLabs 6\` | Parth's ElevenLabs VO | 35.1 s |
| Motion Edit of MLabs 7 (Surat café, local ad angle; no written script, taken from the VO) — concept C | `Motion Edit of MLabs 7\` | Parth's ElevenLabs VO | 30.4 s |
| Motion Edit of MLabs 8 (Surat D2C: traffic vs orders) — concept C | `Motion Edit of MLabs 8\` | Parth's ElevenLabs VO | 44.7 s |
| Motion Edit of MLabs 9 (Surat doctors: OPD interruptions) — concept C | `Motion Edit of MLabs 9\` | Parth's ElevenLabs VO | 37.5 s |
| Motion Edit of MLabs 10 (Surat: ₹5 lakh service free for the first 2 D2C brands) — concept B | `Motion Edit of MLabs 10\` | Parth's ElevenLabs VO | 44.7 s |

Edits 2 and 3 show two different ways to keep the series fresh. Edits 4–10 show the current way: one shared kit, three light concepts. See "Kit" below.

Style source: the Klickpin "Solution Wagon" reel, saved in each project's `references\motion-reference.mp4`. Its look is grey 3D props and blur transitions. We recolour it to MLabs yellow and ink.

## Parth's rules (owner-confirmed)
1. **Script.** If Claude writes it, show it as a table first: voiceover / on-screen text / prop. **Do not build until Parth approves.** If Parth gives the script and voiceover, build straight away and save the script in the folder. **Parth's script is used word for word (Parth 2026-12-22).** Never add, drop, swap or "correct" a word or line. If something should change, tell him "your line -> my suggestion -> why" and wait for his answer on that line. Check before the voice: `python .claude/skills/diorin-video-editing/scripts/kit/script_check.py <his script> <voice text>`.
2. **Voice.** Use Parth's ElevenLabs file when he gives one. Otherwise use Kokoro `hf_beta`, `-l en-us`, speed 0.95 (`npx hyperframes tts`). He rejected US/UK male voices. Never use `-l hi` for English text, because it adds stray "he/and" sounds.
3. **Cut the silences.** Pauses become 0.11–0.16 s (`tighten_voice.py`). The script prints the *loudest removed frame* and fails if it is above −30 dB, which proves that only silence was cut (Edit 2: −35 dB, 4.3 s removed). Re-transcribing the voiceover is only a rough cross-check, because Whisper randomly skips or translates Hinglish lines.
4. **Wordmark only at the start and end.** Show the MlabsGrowth pill for the first ~3.3 s and on the end screen. Never put it on every frame; Parth said it "does not look good".
5. **One idea per beat.** Each spoken line gets its big word(s) plus a prop, or a callout on the hero object. Text lands on the speech-chunk starts (exact), not on Whisper's word times (they drift).
6. **No invented results, numbers or client claims.** CTA and claims come only from mlabsgrowth.com ("Book your free audit call", "Free 30-minute audit", "Human-led. Brand-focused.") or from Parth's own script (for example "up to 3X more efficiency" in Edit 2, which is owner-supplied). Re-check the site if unsure.
6b. **No real business data in the voice or on screen** (Parth 2026-12-15: "it's personal data and very important data"). Spoken and written numbers are published offers or labelled demo. In any screen recording blur or crop every number and name (spend, purchases, ROAS, cost per purchase, ad names, account IDs, prices in tables, commit codes, device and contact names) and cut popups and notifications. Write a "Show, blur, cut" list into the script note first, apply fixed blur boxes per time range, then read back a frame per second of the render (OCR if available) and fail the render if a digit run is left on a data screen.
7. **New folder for every edit.** Keep the original voiceover in `source\` and a build copy of the script in `SCRIPT.md`. **The script's home is Parth's brain** (Parth 2026-12-14: a business's work lives in its folder): `python 90-System/tools/add.py new note "Motion Edit N - <topic>" --business mlabs-growth --section scripts`, paste the script, link it from `30-Ventures/mlabs-growth/execution/motion-edits.md` and link that note back, then `add.py log` it. Scripts of Edits 1-10 are already there (`30-Ventures/mlabs-growth/scripts/`).
8. **Deliver ONE file: `<Folder-Name>-no-music.mp4`** = picture + voice + sound effects, **no music**, 1080×1920, 30 fps, rendered at `--crf 12`, audio −14 LUFS (Parth 2026-10-14: "every time you export 2, with music and without music, I only need without music, why not just do it"). Parth adds music himself in CapCut. So: **never export a with-music version, never generate music, never ask about music**, and keep the `<audio id="music">` tag out of `index.html`. Do music only if he asks for it (`make_music*.py` stay in the skill for that day; `build_audio.py` builds `music.wav` when `analysis/music-raw.wav` exists). Send that one file when done.
9. Parth is a marketer. Ask only content questions (script, voice, CTA). Don't explain the build. Treat "make video" as approval to render after checks. When the answer to a question is obvious from what he already said, do it instead of asking.
10. **The first 3–5 seconds matter most** (Parth 2026-10-14). The hook text must be fully readable on **frame 0**. Add motion in the first 0.3 s and a payoff beat by ~2 s (a snap, slam, flash or shake with a strong sound effect). Then cut to the story with a clear transition.
11. **Fresh, but not drastically different** (Parth 2026-10-15: "don't make it so different, like you just made a third one"). Each reel gets its own hook idea, hero props and story devices, but stays in one of the three light concepts of the kit (A cream studio, B yellow honeycomb, C Surat map) with the same type, colours, bees and end-card logic. Never reuse a hook from an earlier reel.
12. **Light worlds only.** No black/dark backgrounds (Edit 3 was disliked for it). Ink is for type, pills, chips and props. End cards are cream or yellow, and there is no fade to black: hold the CTA.
13. **Bees in every reel** (Parth 2026-10-15: "first of all, see our website theme. It is inspired by bees"). Use the website mascots (`kit/prepare_bees.py`): marketing (megaphone), seo (magnifier), social (tablet), shopify (bag + gift), calling (headset), queen (Brand Brain, crown + book), throne (queen on a flower, for end cards). Give each bee the role it has on the site (calling bee = COD/reception calls, SEO bee = finding leaks, shopify bee = store, queen = brand brain/hive). Honeycomb cells, hex wipes and the "one hive" orbit (queen + bees on dashed ellipses) are the bee motifs.
14. **Meta-ad hooks: the first 5–6 s decide the spend.** The hook line (or the offer) is fully readable on frame 0, something already moves on frame 0 (no prop mid-fall with a motion-blur smear), a slam/burst/stamp lands by ~3–4 s with a strong sound effect, and the transition after the hook does not cover the payoff word too early.
15. **Surat reels:** "SURAT" big + "સુરત" (Nirmala UI) pill, the stylised Surat map (Tapi river, ring roads, Vesu/Adajan/Pal/Piplode), 3D pins. Parth will send real Surat photos/b-roll later: put them in `public/broll/` and place them in the hook and one story beat. Never download Surat images without asking.

16. **Instagram safe zone** (Parth 2026-12-15, R3): the profile name and caption cover the bottom of the screen. Captions and labels stay inside y 250-1580, caption centre at y 1450 or higher, and content never sits below y 1580 (decoration may).
17. **Start on the first word** (Parth 2026-12-15, R3 "it feels like it starts after some time"): cut the on-camera clip so speech or movement starts within 0.3 s of frame 0; no dead lead-in. Remove voiceover pauses longer than 0.1 s and check that the loudest removed sample is below -30 dBFS.
18. **Screens never sit on a plain background** (Parth 2026-12-15, R3): around every screen panel add slow motion elements that stay out of the text: bees with dotted trails, honeycomb corner shapes drifting and turning, a soft dot grid. Design cue taken from a reference (kinetic-type reel): big shapes sweep in from the corners, slow constant rotation, a dashed selection box with a cursor on the labels. Borrow the idea, not the look.
19. **Music only when asked** (R3 asked for it: "Timeless (Instrumental)" from `D:\Downloads`): put a bed about 26 dB below full scale under the voice with ducking, drop on the story start, fade out at the end. A light colour correction on the on-camera start is fine only when he asks for it; otherwise footage stays as filmed.

20. **Numbers in the voice** (Parth 2026-12-15, R3 "30-minute call" came out as Hindi "tees ..."; he has said this many times): never put digits or Hindi number words (saat, tees, terah ...) in the text sent to ElevenLabs. Write the number as English words: "thirty-minute call", "thirteen din", "seven creative ideas". Run the text through `scripts/r3/tts_numbers.py` (`spell_numbers`, then `check_tts`, which blocks digits and Hindi number words). Captions and screens keep digits. New number or brand word: send Parth a short test clip first (same rule as the Diorin skill). Idioms like "ek hi" stay.
21. **Colour grade** (Parth 2026-12-15: "your colour grade is so bad"): first measure the clip (the R3 wall was already neutral and well exposed, so a global warm tint and saturation boost only made it orange and speckled). Grade with a luminance-only tone curve, keep the wall neutral (+-2 RGB), boost chroma only where colour already exists and never on skin hue (no HSV saturation on near-white walls: it makes pink and yellow blotches). Before the full render make 3-4 looks of the first 3 s (plus the untouched clip) and let Parth pick. Tool: `LOOKS` in `r3_build.py`, `gradeclip` mode.

22. **Filmed first line + generated voice** (Parth 2026-12-17, R4 v2, after he rejected v1): the speaker is on screen only for the first 3-4 s. **Never retime the filmed picture**: play it at its own speed and make the voice follow it. First try ElevenLabs Voice Changer (voice-changer node) on the filmed line (join all lines in one file with 1 s gaps so he picks one file in the upload box); it keeps the timing exactly. Transcribe the result: if a filmed word is mumbled ("D2C", "2027"), use a generated read of the same words fitted phrase by phrase. No speed-up or EQ on the voice. Add about **10% room sound** plus the quiet of the room (replaces "no added reverb" for these reels). First time "Brain" is said, show the brain graph clip (`Content\A-2\IMG_3445.MOV`). **Voice finish (Parth 2026-12-17):** one whole-script take per reel, four takes, pick the one closest to the approved reel; time-warp the opening onto the mouth only while it is visible (speed 0.8-1.25); then crisp EQ (cut 220/420 Hz, lift 3.4 and 5.6 kHz) and about 18% small-room sound with the room's quiet (`scripts/r4/voice.py`). This replaces the earlier 10%. **Use one calm take for the opening and the body** when the opening is a generated read (R4 reels 1 and 2; he approved the calm voice). **The voice after the intro must sound like the intro** (Parth 2026-12-17, reel 4: "so much expression"): no stacked feeling tags; eleven_v4 with one direction `[calm, even, conversational]`; compare median pitch, pitch swing and words per second with the intro (`scripts/r4/measure.py`) and keep the pace close. Openings: face full screen, big title below the chin, no split layouts. Tools: `scripts/r4/`.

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
- **End screen (Edits 1–3 only; from Edit 4 use the light end cards of the kit):** dark radial background, four yellow ripple rings, a hex icon that draws on, the wordmark letter by letter, a yellow CTA pill with a shine sweep, the spoken CTA lines, `www.mlabsgrowth.com` at y 1700, and a fade to black over the last 0.45 s.
- **Audio:** the voice and synth sound effects only (whoosh on prop entries, thud on landings, pop on chips and ticks, chime on reveals, boom on the end screen). **No music** (rule 8): Parth adds it in CapCut.

## Kit (Edits 4–10: start every new reel from it)
`scripts/kit/` is copied into each project by `new_motion_edit.sh` (it also runs `kit/prepare_bees.py` into `public/bees/`). Working examples of every concept are in `scripts/props-edit-4` … `props-edit-10` (index.html + scene3d.mjs + build_audio.py; their scripts live in `30-Ventures/mlabs-growth/scripts/`, the `SCRIPT.md` there only points to it).
- **Three concepts (all light):**
  - **A — cream studio** (Edit 1 family; Edits 5, 6): cream wall + grid + hex corners, one glossy prop per line, bees as characters, blur transitions, cream end card with the throne queen, ink pill wordmark, "Free 30-minute audit", ink "Book karo →" button.
  - **B — yellow honeycomb** (Edit 2 family; Edits 4, 10): yellow honeycomb hook with slammed words, `K.hexWipe(t)` to cream for the story and back to yellow, the "one hive" orbit (queen + five bees on dashed ellipses) carrying into a yellow CTA.
  - **C — Surat map** (Edits 7, 8, 9): paper-white world with `buildSuratMap('#map')`, a top scrim for the text, "SURAT"/"સુરત", 3D pins on `SURAT.areas`, a dim overlay for the end card.
- **`public/kit/kit.js`** (classic script after gsap): `Kit(tl)` → `word, bigIn, slam, out, up, swap, bar, pop, chipIn, slideIn, bubble, stamp, wiggle, flash, draw, shine, stack, hexWipe`; `buildHexWipe('#hexwipe')`; `buildSuratMap(sel)` + `SURAT.areas/river`; `BeeFlight()` → `bees.add(sel, [[t, x, y, scale], …], {size, trail:'#svg', pop, flip, bob, sway, buzz, fadeIn, fadeOut, shrinkOut, until})` and `bees.at(t)` in the `hf-seek` handler (bees are posed per frame, never tween them with GSAP; the dotted trail is pre-sampled from the keys).
- **`public/kit/kit.css`**: worlds (`.bg-base/.bg-grid/.hex-tl`, `.bg-yellow/.bg-comb`, `.bg-paper/.bg-map`), type (`.small/.mid/.big/.ink/.grad/.red`), `.hl-bar` (+ `.redbar`, `.white`), `.strike`, `.chip`, `.tag` (+ `.y`, `.r`), `.bubble` (+ `.them/.me`), `.bee`, `.btn` (+ `.ink/.yel`), `.logo` pill, `.gu` (Gujarati via `local('Nirmala UI')`).
- **`public/motion/kit3d.mjs`**: `createStage({out, cues, fast, shakes})` poses **cues** `{obj, t0, t1, at, enter:'drop'|'fly'|'pop'|'none', exit:'fall'|'up'|'shrink'|'fly'|'left'|'right'|'none', ein, eout, from, to, scale, rot, spin, spinIn, float, wob, focus, fadeOut, blurOut, ghost, update(t, obj)}`; one object can have several cues. It derives the motion-blur windows and the canvas focus-pull from the cues. Builders: `buildBox, buildTile(glyph), buildQuestion, buildHexCell(glyph, 'honey'|'ink'|'red'|'cream', r)` (flat-top; neighbours at 30°+60°k, √3·r apart), `buildCoin, buildCoinBurst(n, seed, {vx, vy0, vy1})`, `buildPhone(paint)` (screen painted per frame: chat, call, store pages), `buildGift` (lid + glow), `buildCup` (white steam), `buildPin`, `buildPencil, buildPaper, buildTruck, buildBulb, buildClock, buildCalendar(paint), buildFunnel, buildBag`. `textures.mjs` glyphs add cart, bag, clock, calendar, pin, cup, web, target, excel, dash, plus, phone, star, user, bolt.
- **Audio:** `analysis/sfxlib.py` (all SFX + `ring, vibrate, notif, typing, stampfx, cash, buzz_by` (bee fly-past with doppler), `buzz_hover`, and `Mix(root, dur)` with `.add(clip, t, gain)` / `.write()`); each reel's `build_audio.py` is just the event list.
- **Finish:** `analysis/finish.sh` now does a two-pass `loudnorm` (lands at about −14.5 LUFS; one pass gave −15.4) and can re-mux an existing final if the raw render is gone.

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
1. **Scaffold:** `bash scripts/new_motion_edit.sh "<Folder Name>" ["<voiceover.mp3>"] [script.txt]`. This creates the folder (or fills Parth's folder that only has the MP3) from `scripts/template/` + `scripts/kit/`, copies three.js, GSAP and the fonts from the last project, and prepares the bees. Then replace `index.html` / `public/motion/scene3d.mjs` / `analysis/build_audio.py` with the closest `props-edit-4…10` example and rewrite them for the new script. It also transcribes the voiceover, tightens it, re-transcribes it and prints the speech chunks. It makes no music.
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

## Build lessons (Edits 4–10)
- **Folders Parth makes himself** contain only the ElevenLabs MP3 and the order of pasted scripts is random: transcribe every MP3 first (`new_motion_edit.sh "<Folder>"` takes the MP3 in the folder) and match scripts by content. A voiceover may have no pasted script (Edit 7): write `SCRIPT.md` from the transcript. If Whisper translates a Hinglish file into English, re-run it with `language="hi"` plus a Hinglish prompt that names the places (Vesu, Adajan…).
- **Frame 0:** an element whose first tween is a `fromTo` is hidden at build time, so a hook word that must show on frame 0 needs a `fromTo` starting at t = 0 (or a pulse with `immediateRender: false` later). A prop that "drops" on frame 0 smears into a grey streak under motion blur: start its cue ~0.6 s before 0 so it has landed.
- **Text width:** big caps ≈ chars × 0.72 × font-size, mixed case ≈ chars × 0.62 × font-size; keep ≤ 960 px. Long lines got clipped in four reels before this was checked.
- **SVG lines with a CSS `stroke-dasharray`** were not hidden by a later `K.draw` fromTo: hide the parent with `tl.set(opacity 0)` until the beat.
- **Lint:** tweening `letterSpacing` is an error (`gsap_non_transform_motion`); use scale. Fonts used in CSS need an `@font-face` (OS fonts: `src: local('Nirmala UI')`).
- **Hex wipe timing:** the wipe needs ~0.36 s to cover; start it after the payoff word has been on screen for ≥ 0.4 s, and keep 3D seats/props alive until the cover moment.
- **Steam / glow sprites:** `glowSprite()` is yellow; for steam use a white radial texture or it reads as a yellow light beam.
- **Speed:** the kit made each reel about 40–60 min (code + snapshots + fixes); renders took ~2 min for 30–45 s on this PC (`--crf 12`, 19–37 MB).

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
| Edit folders | `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\<Folder>\`; a render waiting for Parth's yes also goes to `Ai edits\0 TO CHECK` |
| three.js 0.181.2, GSAP 3.15, fonts | `...\Ai edits\8 Shared\_mlabs_shared\assets\vendor\`, `...\assets\fonts\` (also in Windows user fonts) |
| Shared kit for fast batches (Edits 12-18 + English re-voices) | `...\Ai edits\8 Shared\_mlabs_shared\`: skeleton + assemble.py, kitx (black, flicker, glitch, kinetic hook, WhatsApp CTA), sfxlib2 (stereo mix, premium samples, low ducked music), hookpatch.py, mken.py (English re-voice through time-warp anchors), render_all.sh |
| Delivered videos | `...\Ai edits\9 Archive\ALL FINAL VIDEOS\1 MLabs Growth\` (Hindi, English, older). The old project folders (Edits 1-11, ad-1, ad-4, motion-clarity) were removed on 2026-10-26; their code examples stay in this skill's `scripts/props-*` |
| Editing reference videos | `...\Ai edits\8 Shared\References\` (other creators' reels, one folder each, `README.md` says what to take). Study design and timing only; never put their footage in our videos. Save every new reference Parth gives there |
| Whisper model | `D:\AI-Storage\huggingface\hub\models--Systran--faster-whisper-small\` |
| HyperFrames skills | `~/.claude/skills/hyperframes*`, `general-video`, `media-use` |
| Brand facts | mlabsgrowth.com: yellow `rgb(250,204,21)`, Quicksand/Manrope, "Book my free audit call", free 30-min audit |
| Claude memory | `C:\Users\parth\.claude\projects\D--Exported-video-from-capcut-Mehul-labs-Ai-edits\memory\` (mlabs-motion-edit-1, voice-preference) |

Note: for new reels start from the kit + a `props-edit-4…10` example (A: 5, 6; B: 4, 10; C: 7, 8, 9). `scripts/template/` is still Edit 1 (its `textures.mjs` has the Edit 1 glyphs, `coinFace()`, `glowSprite()`). Start a new edit from it, or copy `scripts/props-edit-2/` or `scripts/props-edit-3/` (index.html + scene3d.mjs + audio scripts) over it for those structures. `props-edit-2/textures.mjs` has the most glyphs. `analysis/make_music_leak.py` and `build_audio.py` from `props-edit-3/` are the newest audio builders: copy `build_audio.py` into the new project's `analysis/` and edit its event times (the music scripts are only for a music request).
