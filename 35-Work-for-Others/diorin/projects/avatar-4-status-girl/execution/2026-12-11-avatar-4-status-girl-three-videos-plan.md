---
id: 82523e30-38b8-44cc-95a7-da4dd31aa44a
title: "Avatar 4 status girl - three videos plan"
type: execution
summary: "2026-12-11 plan for the 3 Avatar 4 (status girl) raw clips: WhatsApp-notification video, cafe friend-meet lip-sync video, selfie voice clean-up video. All 3 done (Parth 2026-12-12)."
area: diorin
up: "[[Avatar 4 status girl execution|Avatar 4 status girl execution]]"
status: archived
created: "2026-12-11"
updated: "2026-12-12"
visibility: private
---
Up: [[Avatar 4 status girl execution|Avatar 4 status girl execution]]

# Avatar 4 status girl - three videos plan

**Status (2026-12-11, evening): the three videos are built and rendered for Parth to check; nothing posted.** Parth first asked for a plan, then said "do it your way" with the concept: the status girl showing off her jewellery, the feeling of being noticed. Choices below marked "Claude chose" are not Parth's decisions yet.
Raw clips: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 4 status girl\Raw\` (all 1080x1920, 30 fps, SDR). Concept source: [[status-girl-and-outfit-change-creative-plan]] (concept S1/S4 "Kahan se"). Kit to reuse: Avatar 1,2 `_diorin_shared` (HyperFrames) and the Avatar 3 `_tools` (voice fit, lip check, prep); rules in the `diorin-video-editing` skill.

## What the three clips are (measured, 2026-12-11)
| Parth's video | File | Length | What is on it | Audio |
|---|---|---|---|---|
| 1 WhatsApp group | `1211.mp4` | 30.5 s | Yellow top, sofa. 0-5 s clicks a photo of her wrist jewellery, 5-8 s puts the phone down and walks off, 9-15 s phone alone on the sofa (4 s static close-up), 16-18 s comes back and picks it up, 19-25 s reads it, smiles, 26-30 s selfie pose | room tone only (about -40 dB), no speech |
| 2 Friend meet | `friend grp.mp4` | 37.6 s | Cafe terrace. 0-4 s wide shot of both girls, then cuts: brown top (jewellery girl, bangles and rings) and black top (friend) alternate; 9-11 s close-up of her ringed hands by the iced coffee | **real on-set speech and cafe noise** (about -30 dB all through); local Hindi transcript is rough but the speech follows the script order, offer lines at about 30-37 s |
| 3 Selfie | `look at this.mp4` | 20.2 s | Brown top, selfie camera, shows bangles at 4 s, talks straight to camera | **her own voice**, clear Hinglish, about -26 dB with room noise |

## What was built (measured, 2026-12-11)
Finals in `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Avatar 4 status girl\FINAL\` (each also in `NO MUSIC\`; -14 LUFS; no dark flash frames; frame sheets checked; **audio not heard by me**):
| Video | File | Length | What it is |
|---|---|---|---|
| 1 | `Avatar 4 - Photo Group Mein Bheji.mp4` | 25.4 s | She sends a photo, leaves; 6 group-chat banners (Girls Gang, made-up first names) arrive with 4 friend voices and dings; she returns, smiles, thinks in her own voice "Pata tha, sab poochhenge ... thank you Dee-orin, build your box offer"; offer card, end card. |
| 2 | `Avatar 4 - Friend Meet Cafe.mp4` | 39.6 s | Real café picture; new voices lip-fitted to the real mouth windows; 3 inner-thought voice-overs on the listening faces; café bed, ring-tap and swell sounds; offer lines at the end. |
| 3 | `Avatar 4 - Show-off Nahi Karna Chahiye.mp4` | 21.4 s | Her own voice, cleaned (denoise, EQ, level), jump cuts with a zoom change at each, Hinglish captions, offer card, end card. |
Tools and specs: `...\Avatar 4 status girl\_tools\a4_*.py` (build, mix, lip fit, mouth measure). Voice takes in `voice\v1`, `voice\v2`.

**Claude chose (Parth has not confirmed):** status girl voice = Tara (library), friends = Anushri, Simran, Reyanshi, Neha P; no clone of her voice; the offer shown as "Build your own box, 2 se 5 pieces, diorin.com" with no price; script lines kept as given, including "ye gold nahi hai" and "tu gold le sake aisa ho hi nahi sakta" (claim and tone to confirm); inner lines "mann mein" labelled in captions.
**Lip sync, honestly:** window starts and ends follow the real mouths (speech only sped up 0.9-1.2x). The voice-to-mouth match is good on the first line (0.72 envelope match) and weak on others (0.2-0.3; the friend's mouth data is poor), two lines were nudged 0.2-0.25 s. Exact lip match needs ElevenLabs Voice Changer on the real on-set voices (Parth must pick the file in the flow). Parth's ear is the judge.
**Other flags:** the bangle in video 3 and the café clip looks like a famous luxury T-bracelet (check it is Diorin's); the café video is 39 s (long for an ad: trim if wanted); Mehul parked Pack 04 "Status Girl".

## Round 2 - Parth's feedback and what changed (2026-12-11, night)
**Parth (owner-confirmed):** captions covered faces; the café lip sync was bad ("listen to the real voice, make it that way", "I want it perfect"); the chat video started badly, remove the tags, no man's voice when a message arrives; the selfie video must stay natural, uncut, "just add the caption"; no jump-cut style.
**Done:** all captions are now placed by face position (`a4_build.place()`, face boxes from `a4_face.py`) off faces and the bangles, smaller when needed. Selfie: one uncut take, her cleaned voice, captions only (no music, no sound effects, no end card). Chat video: story captions and tags removed, banners only, last part kept; the low voice (Simran, 156 Hz) replaced by Anika (all friend voices now 233-309 Hz). Café: real picture uncut and the girls' **own recorded voices cleaned** (lips match by definition), captions from the real words read with Whisper large-v3 (jewellery girl: "Aur bata, kaisa chal raha hai / Mujhe laga tha ki sabko lagega ye gold ka hai, par ye gold ka nahi hai / price kaun dekhta hai, woh toh offer mein tha toh le liya / Diorin ka offer bhi hai, build your box ... 2 se 5 add kar sakte ho, discount ke saath"; friend: "Asli gold ka hai kya?"; her other two lines could not be read, so no captions there). First versions kept in `FINAL\_old_before_feedback\`.
**Lip-sync research (web, 2026-12-11):** AI lip-sync models (LatentSync needs 8-18 GB graphics memory, Wav2Lip, hosted sync.so) change the mouth to fit new audio; none runs on this PC and the hosted ones need an account. A speech-to-speech voice changer keeps the real timing (ElevenLabs Voice Changer) but Parth must pick the audio file in the flow. Prepared for that: `voice\_for_voice_changer\1 brown top girl - her lines.wav` and `2 black top girl - her lines.wav`; flow `T1fT2F5o6UsnlFSIxRad` has the first empty picker.

## Round 3 plan (2026-12-12, waiting for Parth's OK)
Choice saved: [[2026-12-12-avatar-4-cafe-gets-ai-voices-and-group-chat-gets-whatsapp-st|decision]].

- **Popups:** dark rounded WhatsApp card as in Parth's screenshot (green logo, name, message, "now"), soft drop shadow, slight 3D tilt, pop with overshoot, stacking, one ping each; replaces the white "Girls Gang" card. Still preview first.
- **Cafe voices:** ElevenLabs Voice Changer on the two prepared tracks (keeps her exact timing, picture untouched). Parth picks the two files; 6 s test clip before the full run.
- **Fallback for unclear lines only:** Mahabharat Real Hook method (text to speech, picture retimed syllable by syllable). That reference was 4.25 s from a 100 fps take; the cafe clip is 30 fps, so long retimes would jerk.
- **Footage (artifact-verified):** 9 shots, one face per shot. On-face talking: jewellery girl 4.0-6.3, 10.5-15.2, 21.6-25.1, 30.5-37.6; friend 7.3-8.4, 19.7-21.6, 28.3-30.5. Friend visibly speaks in both lines Whisper could not read.

## Round 3 built (2026-12-12)
- **Group chat (artifact-verified):** dark WhatsApp-style pop-ups (logo, sender, message, shadow, 3D tilt, spring up from the phone, stack; moved lower when she walks back so her face stays clear). `FINAL\Avatar 4 - Photo Group Mein Bheji.mp4` 25.4 s, -13.8 LUFS, not posted. Previous version in `FINAL\_old_before_popups\`.

- **Cafe (2026-12-12, artifact-verified, not heard by ear):** two AI voices, Tara (jewellery girl) and Reyanshi (friend). **ElevenLabs Voice Changer failed on this take** (words came out as gibberish, before and after noise removal), so each line was made with text to speech and time-fitted syllable by syllable to the noise-removed take (`_tools\a4_fit2.py`): every line starts and lines up within 10 ms, local speed mostly 0.6-2x (all within 2x after refitting that last friend line). Picture uncut and untouched; two new captions. Guessed lines where the take could not be read: "Arre, zara dikha toh!" (7.2 s), "Kitne ka hai?" (20.2 s), "Achha, kya offer tha vaise?" (28.6 s), "Arre!" before "price". Real-voice version kept in `FINAL\_old_real_voices\`.

- **Round 4 (2026-12-12, artifact-verified, waiting for Parth):** cafe video in Geet's voice with small cinematic captions (colour per speaker, italic inner voice, soft word-by-word), a "Soft Girl" film title, in `FINAL\Avatar 4 - Cafe - CINEMATIC COLOUR.mp4` and `... - NATURAL COLOUR.mp4` (40.3 s, -14 LUFS, not posted). Built with `_tools\a4_cine.py` (+ `a4_grade.py`). See [[2026-12-12-avatar-4-voice-is-geet-with-small-cinematic-captions-and-a-f|decision]].

- **Round 5 (2026-12-12, artifact-verified, waiting for Parth):** cafe: title "diorin / That one show-off girl" as a yellow film poster, no opening bars, captions above her sunglasses (checked in every frame with `_tools\a4_overlap.py`), friend in the Aisha voice (`_tools\a4_friend.py`), "bas badhiya yaar" reply, "waise ye kitne ka hai"; her Geet lines unchanged. Group chat: new music (Mixkit "Cat Walk"; two other choices in `FINAL\Options (pick)`).

- **Round 6 (2026-12-12, artifact-verified):** friend's words placed on her mouth bursts (94% voice/open-mouth agreement at the start and at 20 s), thoughts in a normal voice, "do se paanch jewellery"; cafe NO MUSIC copies added. Old versions and option files moved to the Recycle Bin, so the `FINAL\_old_*` and `Options (pick)` paths above no longer exist.

- **Round 7 (2026-12-12, artifact-verified):** cafe friend in the Anika voice (clear, speed with atempo), no crowd noise, Mixkit "Smooth Jazz" with soft cup/ice/spoon sounds. Rounds with the "friend lips" and Anika changes had wrongly carried the old echo thought voices and crowd noise (mix bug, fixed).

- **Round 8 (2026-12-12):** cafe jumps from her question straight to Mansi (friend in black), who says "badhiya, badhiya yaar!" on camera; 39.0 s. All finals renamed `Diorin - Show-off Girl - ...` (1 Cafe cinematic/natural, 2 Group Chat, 3 Selfie). Older file names in this note are the earlier ones.

- **Round 9 (2026-12-12):** all cafe voices re-made (voice was catching); one piece per line on the same word times; picture identical. Video swap only, no re-render.

- **Done (2026-12-12, owner-confirmed):** finals are `Avatar 4 - SF Cafe.mp4` (cinematic), `Avatar 4 - SF Group Chat.mp4`, `Avatar 4 - SF  Selfie.mp4`. Posting not confirmed.

## Plan per video (what was planned first)
**Video 1 - WhatsApp group.** Keep the raw shots, shorten to about 22-26 s (no shot longer than 3 s, slight zoom on each). Hook on frame 0 (she clicks the photo). Build the WhatsApp parts in HyperFrames HTML: notification banners sliding in over the phone-on-sofa shot, then a full group-chat insert when she reads (6-7 messages, last two both "kahan se liya?"). Each message has a WhatsApp ding and a different friend voice (different ElevenLabs female voices). The last thought line is in her fixed voice: "Mujhe pata tha ye puchhenge ... thank you Diorin, build your box offer ... aur mangwati hoon", then offer card and end card.
**Video 2 - Friend meet (lip sync is the main job).** Keep the real picture and the real timing. Replace the noisy on-set voices with clean AI voices (one voice per girl) matched to each mouth; inner-thought lines are voice-over only (no lip sync, close-mic, café sound ducked). Add a café bed: murmur, soft café music, cup, straw and ring-clink sounds, soft whoosh at cuts. Captions in the Diorin style, offer card in the last lines.
**Video 3 - Selfie.** Keep her voice. Clean it (noise reduction, EQ, even level, -14 LUFS), no new voice. Hinglish captions in the kit style inside y 420-1250, hook text on frame 0, slight zoom every 2-3 s, offer card at "2 to 5 items", end card "diorin.com". No music or very low music; NO MUSIC copy kept.

## How lip sync will be done (video 2)
1. Word-timed transcript of the real take, aligned to the script (so a mis-heard word never moves a cut).
2. Best method: ElevenLabs Voice Changer (speech to speech) per girl: it keeps the exact timing and acting, so the mouth match is as good as the original take. It needs Parth to pick the cleaned audio file once in the ElevenLabs flow (not possible from here; earlier lesson from Avatar 3).
3. Fallback: ElevenLabs text to speech, each line fitted to the real mouth timing (Avatar 3 method: speech stretch only 1.0-1.17x, never a heavy slow-down), then `a3_lipcheck.py` score per line. Native voice scored 0.87 on a clean line; AI text to speech on Mansi scored 0.27-0.42, so text to speech alone will not be "perfect".
Check = frame sheets at the mouth and the lip-check numbers, but Parth's ear is the final judge (I cannot hear).

## Open points for Parth
1. **Fixed voice for this avatar:** clone her real voice from video 3 (needs her OK and an ElevenLabs voice clone), or pick one library voice that matches her pitch and keep it for every Avatar 4 video. (Not decided.)
2. **Who says what in video 2:** the script labels M1/M2 are mixed (the question "ye gold hai kya?" is under M2, the answer "ye gold nahi hai" under M1). Plan: follow the footage (brown top = jewellery girl, black top = friend asking) unless Parth says otherwise.
3. **Offer on screen:** script says "build your own box, 2 to 5 pieces with discount". Mehul's brief (reported, 2026-12-09) has Pack 04 "Status Girl" parked and Jewelry Box variants 2 / 3 + free / 5 + free at ₹1,299 / ₹1,799 / ₹2,499 (see [[2026-12-09-diorin-box-offers-shopify-9-dec]]). No price is shown until Parth or Mehul confirms the offer line.
4. **Claim line:** "ye gold nahi hai" says it is not gold, which is honest, but "sabko lagega gold hai" is close to the "nobody could tell" claim the brain bans. Suggest softer wording; Parth decides.
5. **WhatsApp screen:** made-up first names only, no phone numbers; the skit must be clearly acted (rule in the status-girl plan).
6. **Message lines for video 1:** draft the 6-7 messages and let Parth approve them before any voice is generated.
7. **Where the finals go:** `...\Avatar 4 status girl\FINAL\` with a NO MUSIC copy of each.

## Learning used
No saved learning applied yet (a plan only; an idea is not a use).

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-12-avatar-4-cafe-cuts-straight-to-mansi-saying-badhiya-and-vide|Avatar 4 cafe cuts straight to Mansi saying badhiya and videos are renamed]]
- [[2026-12-12-avatar-4-cafe-voices-are-all-re-made-because-they-caught-for|Avatar 4 cafe voices are all re-made because they caught for micro seconds]]
- [[2026-12-12-avatar-4-group-chat-background-music-is-replaced|Avatar 4 group chat background music is replaced]]
- [[2026-12-12-avatar-4-lip-sync-approved-voices-sound-ai-captions-go-on-to|Avatar 4 lip sync approved, voices sound AI, captions go on top word by word]]
- [[2026-12-12-avatar-4-old-video-versions-are-removed-only-the-latest-kept|Avatar 4 old video versions are removed, only the latest kept]]
- [[2026-12-12-avatar-4-status-girl-three-videos-are-done|Avatar 4 status girl three videos are done]]
- [[2026-12-13-work-reported-done-11-and-12-dec|Work reported done 11 and 12 Dec]]
<!-- /links.py -->
