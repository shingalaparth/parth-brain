---
id: 86a54b8f-d627-4c1c-8619-3a3ba3b0fb6a
title: "Pardewale AI b-roll prompts, Flow, round 2"
type: script
summary: "Prompts for the AI b-rolls of the 4 new videos; b11 wake-up shot waiting for Parth's OK"
area: pardewale
up: "[[Pardewale round 2 videos scripts|Pardewale round 2 videos scripts]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[Pardewale round 2 videos scripts|Pardewale round 2 videos scripts]]

# Pardewale AI b-roll prompts, Flow, round 2

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

Parth's rules (2026-12-19): cheapest model; show him the full prompt before spending credits; fully realistic faces. Flow project "Dec 19 - 12:50" on his account. Model: **Veo 3.1 Lite** (10 credits, 8 s, 720p, 9:16). He asked to zoom the clip to remove Google's mark; Claude did not agree: Flow says a visible watermark is required in India, and it is what tells viewers the shot is AI.

## b11, woman woken by sunlight (A3 script 1). Start frame: `...\Pardewale videos new\1 Footage\AI b-roll\b11_wake-up_start-picture.png`. Not generated yet.
```json
{
 "shot": "b11 wake-up", "format": "9:16 vertical, full screen, 8 seconds, one continuous take",
 "start_frame": "use the uploaded picture exactly; same woman, room, curtain, light",
 "style": "real phone footage of a real Indian home on a Sunday morning, not cinematic, not beauty-filtered",
 "subject": "Indian woman, late twenties, natural skin with pores, loose strands of hair, plain white T-shirt",
 "timeline": [
  {"sec":"0-2","action":"deep asleep, slow breathing, shoulder rises and falls, eyelids still, lips slightly relaxed"},
  {"sec":"2-3.5","action":"the sun bothers her: eyelids flutter, eyebrows pull together, nose wrinkles a little"},
  {"sec":"3.5-5","action":"squeezes eyes tighter, presses lips, small irritated breath out, turns face slightly away"},
  {"sec":"5-6.5","action":"lifts her hand slowly to block the light, opens one eye halfway, annoyed sleepy look"},
  {"sec":"6.5-8","action":"gives up, frowns and buries half her face in the pillow, pulling the sheet up"}
 ],
 "expression": "subtle and human, muscles move gradually, no acting, no smile, no talking",
 "light": "the same warm beam stays on her face until her hand blocks it; dust visible in the beam; rest of room soft",
 "camera": "handheld phone, almost still, very slow push in, eye level with the bed, no cuts, no zoom jumps",
 "background": "curtain moves very slightly in the air; clock, glass, switchboard unchanged",
 "audio": "quiet room, faint birds, sheet rustle, one small sleepy groan; no music, no speech",
 "avoid": "face changing shape, extra or melted fingers, hair turning into lines, curtain pattern changing, objects appearing, slow motion, text, logo"
}
```

## JSON prompts used for the last seven (Veo 3.1 Lite, start frame, one line)
What fixed the faults: say the air is still and the curtain does not move; say nothing floats; give actions a time line.

### b01
```json
{"use": "animate the start frame as real phone footage", "scene": "tired dull living room, nobody in it", "action_timeline": {"0-8s": "nothing moves at all; only the camera drifts very slowly forward; the faded curtain hangs completely still"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight; no wind, the curtain does not move", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b02
```json
{"use": "animate the start frame as real phone footage", "scene": "same living room with new sage green curtains, nobody in it", "action_timeline": {"0-8s": "the green curtains hang straight and still in their place behind the sofa; only the white sheer moves a few millimetres; daylight gets very slightly warmer"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight; no wind, the curtains never cross in front of the sofa", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b12
```json
{"use": "animate the start frame as real phone footage", "scene": "bright morning bedroom with a bare window, nobody in the bed", "action_timeline": {"0-8s": "completely still room; the sharp sun patch stays on the white pillow and slowly grows a little brighter"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight; no dust, no particles, no smoke, no sparkles, nothing floating", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b03
```json
{"use": "animate the start frame as real phone footage", "scene": "a woman measures her window", "action_timeline": {"0-3s": "both hands pull the plain yellow measuring tape straight across the window frame", "3-8s": "the right hand presses the tape end flat on the frame and holds it, fingers adjust once"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b05
```json
{"use": "animate the start frame as real phone footage", "scene": "a woman on her sofa looks at her phone; the screen faces her and is not visible", "action_timeline": {"0-3s": "her eyes move as she reads", "3-5s": "her right thumb scrolls once", "5-8s": "her eyebrows lift and a small pleased smile appears, she keeps looking at the phone"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b07
```json
{"use": "animate the start frame as real phone footage", "scene": "a woman in a furnishing shop holds a blank paper price tag on a curtain", "action_timeline": {"0-2s": "she reads the tag", "2-4s": "her eyes widen and eyebrows rise", "4-6s": "she breathes out and shakes her head slightly", "6-8s": "she lets go of the tag and it swings once"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```
### b10
```json
{"use": "animate the start frame as real phone footage", "scene": "a woman enjoys her new sage green curtain in her living room", "action_timeline": {"0-3s": "she draws the edge of the curtain a few inches with her hand", "3-5s": "she turns her head and looks around the room", "5-8s": "her face opens into a warm relaxed smile"}, "camera": "handheld phone on a steady hand, vertical 9:16, very slow push in of about 5 percent, no zoom jumps, no cuts, no angle change", "physics": "indoor air is still, fabric hangs with real weight", "keep_identical": "same person, face, clothes, room, curtain colour and print as the start frame", "avoid": "no morphing, no extra fingers, no new objects, no text, no captions, no logos, no music, no speech, no slow motion"}
```

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-19-pardewale-ai-b-rolls-generated-in-flow-2026-12-19|Pardewale AI b-rolls generated in Flow 2026-12-19]]
<!-- /links.py -->
