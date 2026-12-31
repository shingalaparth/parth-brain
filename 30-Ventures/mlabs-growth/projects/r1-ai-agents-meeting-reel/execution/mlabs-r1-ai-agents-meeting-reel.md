---
id: 3ae4bfdc-eaf8-48ee-90fe-962e44e1b6e4
title: "MLabs R1 AI agents meeting reel"
type: execution
summary: "Edit record for R1: Parth's daily meeting with 4 AI agents, agent answers by ElevenLabs in a room sound, cuts, graphics."
area: mlabs-growth
up: "[[R1 AI agents meeting reel execution|R1 AI agents meeting reel execution]]"
status: active
created: "2026-12-09"
updated: 2026-12-13
visibility: private
---
Up: [[R1 AI agents meeting reel execution|R1 AI agents meeting reel execution]]

# MLabs R1 AI agents meeting reel

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

## What it is (owner-confirmed 2026-12-09)
Raw clip `IMG_3426.MOV` (R1): Parth runs a meeting and asks four agents (SEO, Social Media, Meta Ads, Creative) for an update. The monitor already shows a ring that lights up per agent. Parth asked for: cut the video, write possible answers that look attractive, add the answers in ElevenLabs voices that sound like they are in the room (hall feel, not a speaker), cut what is not needed and cover the whole video, using the HyperFrames workflow of the other projects.

## Build (measured)
- Glow windows measured from the footage: SEO 9.0–16.0 s, Social 26.1–29.1 s, Meta 50.0–58.0 s, Creative 72.8–77.6 s (raw time). Each answer was fitted to its window; first, longer takes were regenerated shorter.
- Answers (ElevenLabs `eleven_v4`, a different voice per agent): SEO "Twelve new pages indexed, three keywords on page one. Two blog drafts ready for review."; Social "Instagram reach is up. Four posts scheduled."; Meta "Three ads live. Two performing well, one tiring, so I paused it. Budget shifts to our top ad."; Creative "Customer stories work best. Five new hooks ready for approval."
- **The figures are made-up demo data** and the card says "Illustrative data". They are not MLabs results. Do not publish them as real numbers.
- Cuts: 81.6 s raw to about 75.6 s (dead air and waits removed).
- Sound: man's room mic cleaned; agent voices band-limited, panned to the monitor and run through one synthetic room reverb (about 0.55 s) so they sit in the same room; soft pings and ticks; no music (Parth adds it).
- Graphics: hook "Daily meeting with my 4 AI agents", question captions, an agent card per answer (stat tiles and word-by-word answer), end card with the free 30-minute call.
- Files: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R1\edit\` (`SCRIPT.md`, `analysis\cut.py`, `analysis\build_audio.py`, `index.html`, `out\`).

## Render (measured 2026-12-09)
`out\MLabs R1 - AI Agents Meeting.mp4`: 75.6 s, 1080x1920, 30 fps, about 294 MB, -14.7 LUFS, no music. Glow and card timing checked on frames. Not listened to by Parth yet; lip-free (nobody mouths the agents), so only the voice-to-glow sync matters.

## Version 2 (Parth's feedback 2026-12-09, owner-confirmed)
Feedback on v1: agent voices good, but the male voice sounded echoey and croaky; remove the motion I added (or make it very simple), captions are good; end the video once the Creative agent is done (no movement of the person); start straight in the meeting, no pause at the start.
What changed in v2:
- **Questions re-voiced** with the ElevenLabs "MehulBhai Voice" (eleven_v4), dry and clear, instead of the raw room mic (that was the echo and croak). **Assumption: the man on camera is Mehul** (folder is Mehul_labs, only custom voice on the account). Say so if wrong.
- **Lip sync:** the picture is retimed to the new voice word by word (Whisper word times of the real speech matched to the ElevenLabs word times, rate kept 0.35–1.8x, small jump cuts inside pauses). Not an AI mouth edit. Checked only with a mouth-motion vs voice correlation (0.36 at lag 0 for the first question; the original clip itself scores only 0.17–0.27 on this measure, so it is a weak test). Not verified by playback.
- **Room sound:** agent voices use a lighter, shorter room (RT60 0.30 s, was 0.55 s), less wet; no whooshes or ticks, only a soft ping per agent.
- **Motion:** removed the bounce, spin, light wedge, cut flashes and the punch-in zooms; graphics are plain fades. Captions kept as they were.
- **Start/end:** the video opens on the first word; it ends 1 s after the Creative answer (end of raw 78.35 s, before he turns to the camera at about 79 s). End card fades in during the last answer.
- Length 68.4 s (was 75.6 s). Files: `analysis\plan.py`, `analysis\retime.py`, `analysis\build_audio2.py`, `public\plan.js`; v1 files kept (`analysis\index-v1-backup.html`, `out\MLabs R1 - AI Agents Meeting.mp4`).

## Version 3: two variations (Parth's feedback 2026-12-09, owner-confirmed)
Feedback on v2: remove all motion; the start is good; captions are good; agent voice is a little crisp, make it clearer/softer; skip the overlays at the top (cards, hook); make two variations: (A) the simple captions already made, (B) captions like two Pinterest references (pins 953637289872814725 and 958422364469848570), with a slight slow zoom in and out over the whole video, optional colour/font-colour change, small sound effects only ("too much is irritating").
- **Reference study (frame by frame):** pin 1 = dark room, kinetic type: small white words around ONE big neon-lime keyword, words popping in one by one (scale-down with blur), a red strike line wiping left to right, glass chips, glitch cut; low thumps and air hits on each keyword pop (about 5 in 5 s). Pin 2 = teal gradient, calm: small white clean captions 1–3 words at a time, key phrases larger with italic serif accents, light clicks. **Chosen: pin 1's hierarchy** (it is the more engaging one), adapted to our bright office.
- **Cut from both versions:** the top agent cards, the hook text and the end card. Agent answers are now shown as captions, tagged with the agent name and colour.
- **Voices:** agent voices softened (warmer, de-essed, no presence boost): the 3–9 kHz vs 150–1200 Hz level fell from about -20 dB to about -26 dB (measured). Question voice unchanged.
- **A (simple captions):** cream pills, yellow underline on the key words, agent tag chip for answers; no zoom, no grade, only a soft ping when an agent lights up.
- **B (reference style):** per phrase, small white lead words, one big keyword (MLabs yellow; agent colour for answers) with ink outline and white rim, small tail words, a black rule that wipes left to right with a yellow point travelling along it, blur-out exit; whole video zooms 1.0 → 1.035 → 1.0 twice, very slowly; light contrast grade and vignette; 15 soft keyword hits plus the agent pings.
- Files: `...\Content Mlabs\R1\v3 - Simple captions\` and `...\R1\v3 - Reference captions\` (index.html, audio.wav, out\). Shared sources in `R1\edit\analysis\` (`caps3.py`, `build_audio3.py`).

## 2026-12-13: version 4, ending and shorter cut (built)
Parth picked the simple captions version and asked for a Business Brain + book-a-call ending and a smaller video ([[2026-12-13-r1-meeting-reel-continues-with-the-simple-captions-version|decision]]). Proposed spoken ending: "All four agents work from one Business Brain. It holds our offers, our customers and our numbers. Want one for your business? Book a free 30-minute audit at mlabsgrowth.com." Proposed shortening: cut whole sentences from the four questions (68.4 s to about 57 s including the ending).

**Built (measured 2026-12-13):** Parth said "do it according to you", so line 1 and the proposed cuts were used. 46.8 s of meeting (question sentences cut, answers untouched) + 11.8 s ending = 58.6 s. Ending: still cream screen with the Business Brain (four agents around it; offers, customers, numbers), a drawn "pick your slot" booking block, "Book your free audit", mlabsgrowth.com; fades only. The day and time chips are decoration, not real availability. The folder is now `...\Content Mlabs\R1 - agent meeting\` (renamed after 2026-12-09); the v4 project is `v4 - Simple captions with CTA\` in it; output `out\MLabs R1 v4 - Meeting + Business Brain.mp4`. The reference-style v3 folder was no longer there when checked on 2026-12-13.

**Checked (measured):** 58.6 s, 1080x1920, 21.8 MB (v3 was about 258 MB), -14.1 LUFS. A transcription of the final audio returned every kept line, including the sentence seams and "mlabsgrowth.com". Not watched or listened to by Parth yet.

## 2026-12-13: clear voice (Parth: "reduce echo, make voice clear and real like a movie")
This replaces the "hall feel" asked on 2026-12-09. Two causes found: the synthetic room reverb I had added, and the MehulBhai cloned voice itself, which carries room sound and noise (quiet parts about 30 dB under speech; agent voices about 60 dB). Fixed: all added reverb removed, the cloned voice de-echoed and de-noised (tail after words about 15 dB to 26 dB under speech, measured), film-dialogue EQ and compression, matched levels, very faint real room tone, -14.1 LUFS. Picture unchanged. Output: `out\MLabs R1 v4 - Meeting + Business Brain - clear voice.mp4` (the first v4 is kept). A transcription returned every line. Not listened to by Parth yet.

## Voice strength variants (Parth: the full clear voice is too much)
[[2026-12-13-r1-meeting-reel-full-voice-cleaning-is-too-much|Decision]]. Made from the first v4 at 40%, 60% and 70% clear (`out\MLabs R1 v4 - Meeting + Business Brain - clear 40/60/70.mp4`, script `analysis\audio_levels.py`). Measured speech over echo tail on the ending line: first v4 12.2 dB, 40% 13.6, 60% 15.1, 70% 16.2, full clear 21.3. All about -14 LUFS; picture unchanged. Not chosen yet.

## Version 5: final voice 60%, bees, first line fixed
[[2026-12-13-r1-meeting-reel-voice-is-final-at-60-percent-clear|Decision]]. First sentence replaced by a new take (of 4) that separates "today's" from "meeting"; the first 2.36 s of picture retimed to it. The transcriber heard the old and new word equally well, so only Parth's ear can confirm. Bees added to the ending: SEO (magnifier), Social, Meta Ads (megaphone), Creative (queen with book), throne queen on the brain, headset bee on the booking block. Voice at 60%. Output `v5 - Final with bees\out\MLabs R1 v5 - Final.mp4`.

## 2026-12-13: only version 5 kept
[[2026-12-13-r1-meeting-reel-keeps-only-version-5|Decision]]. **The older file paths in this note no longer exist on disk**: v1 to v4, the voice-strength copies, part renders and intermediates were moved to the Recycle Bin. Folder: `...\Content Mlabs\R1 - agent meeting\` now holds `raw\`, `edit\` (voice sources and scripts only) and `v5 - Final with bees\` (final: `out\MLabs R1 v5 - Final.mp4`).

## Version 6, trial (2026-12-13)
[[2026-12-13-r1-meeting-reel-trial-version-uses-only-a-pov-line|Decision]]. `v6 - Trial Meeting in 2027\out\MLabs R1 v6 - Meeting in 2027 (trial).mp4`: 55.5 s. One line on screen, "pov: meeting in 2027" (Inter, cafe reel size, yellow, soft word reveal), no other captions. New opening voice (MehulBhai, 1.1x) over one continuous take into the SEO agent (SEO lights at 4.2 s); slow zoom 1.00 to 1.045; 6-frame dissolves on the later old cuts; light shade on the top wall; bee ending as v5. Checked on frames and by transcription; not watched by Parth. Not posted. Built by `build.py` in that folder.

## POV hook for the trial version (2026-12-13)
Asked: white, simple POV text that makes people watch the whole video, best option using Mehul's brain. Method (read-only source): his Hooks Expert Kit (curiosity gap; tease, don't explain; the body must pay off; promise no outcomes) and the MLabs hook rule (first 8 words: a number, a familiar referent, about the viewer, no throat-clearing). Hypotheses, none tested:
1. **"pov: your 2027 meeting has only 1 human"** (on the video; recommended). Gap: who is everyone else; the agents and the Business Brain pay it off.
2. "pov: your 2027 team never asks for leave" (founder pain).
3. "pov: in your 2027 meeting, only you need chai" (humour, shareable).
4. "pov: you run 4 departments without hiring anyone" (boldest; a claim risk, not advised).
Output: `v6 - Trial Meeting in 2027\out\MLabs R1 v6 - POV only 1 human (trial).mp4` (white, on screen from frame 0); the yellow "meeting in 2027" copy is kept.

**2026-12-13, his own hook** ([[2026-12-13-r1-trial-reel-pov-hook-is-meetings-in-2027-and-4-departments|decision]]): "POV: In 2027, meetings look like this / you run 4 departments without hiring anyone", in `MLabs R1 v6 - POV 4 departments (trial).mp4`. It replaces "only 1 human" as the trial pick; the older copies are kept.

## Version 7: real recorded voice, no pings (2026-12-13)
[[2026-12-13-r1-reel-uses-the-real-recorded-voice-and-no-ping-sounds|Decision]]. `v7 - Real voice\out\MLabs R1 v7 - real voice (trial).mp4`, 56.7 s: the man's own recording and picture cut at identical frames (natural speed, so lips match by construction), room echo and noise reduced at 60%, all ping sounds removed, agent voices and ending unchanged, POV hook "In 2027 ... 4 departments". The real questions are used with his wording (he says "Let's start with the SEO first" and "Meta ads side"). A transcription returned every line. Not watched by Parth yet.

## Open
- Parth has not yet listened to the voices or approved the answers.
- Whether the voices are the ones he wants per agent (can be swapped).

## Learning used
- 2026-12-13: [[2026-12-02-meta-ads-creative-strategy-2026-blue-sense-digital|Meta ads creative strategy 2026 - Blue Sense Digital]], parts P5 (Hook check: visual, copy and audio; grade on clarity, relevance, novelty, specificity, credibility; his 9 hook types). Checked the trial reel POV hook for clarity, relevance, novelty, specificity and credibility and picked a curiosity-gap line Log: [[MLabs Growth learning used|MLabs Growth learning used]]
