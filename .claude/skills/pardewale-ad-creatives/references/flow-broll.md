# AI b-roll in Google Flow

Parth's Google account (Pro plan), through Claude in Chrome. Look in `PW\Data\AI B-roll\` first: reusing costs nothing.

## Cost and settings (seen 2026-12-19; check again)
| Step | Model | Credits |
|---|---|---|
| Start picture | Nano Banana image | 0 |
| Video from the start frame | Veo 3.1 Lite, 9:16, 720p, 8 s, x1 | 10 |

- Gear icon: "Return silent videos" on (sound is added in the edit; without it, clips whose audio step fails return nothing).
- Before every send, look: Video, **Frames**, 9:16, **Veo 3.1 Lite**, x1, and the right picture in Start. The composer flips to Ingredients or Omni Flash (costs more) after some sends.
- After any glitch read the credit balance (account menu) before saying what was spent.
- Show the detailed prompts and the credit total before spending.
- Never paste a prompt with line breaks: Enter sends it. One line.
- Chrome stops after a few downloads: Parth clicks the blocked-download icon and allows it.

## Start picture prompt
```
Vertical 9:16 candid photograph that looks exactly like a real phone photo in a real Indian home. Natural daylight, natural colours, real skin texture, small everyday details (switchboard, floor tiles, slightly uneven paint), slight grain. No beauty filter, no text, no logo. <scene>
```
Attach the real product photo when a curtain is in the shot and say "copy exactly". For the same room twice, attach the first picture.

## Video prompt (JSON, one line)
```json
{"use":"animate the start frame as real phone footage","scene":"<one line>","action_timeline":{"0-3s":"<action>","3-8s":"<action>"},"camera":"handheld phone held steady, vertical 9:16, very slow push in of about 5 percent, no cuts, no angle change","physics":"indoor air is still, fabric hangs with real weight","keep_identical":"same person, face, clothes, room, curtain colour and print as the start frame","avoid":"no morphing, no extra fingers, no new objects, no text, no music, no speech, no slow motion"}
```

## Workshop and delivery scenes (round 3, came out well)
Start pictures: "small Indian curtain stitching workshop, no text, no signboard, no logo": a tailor cutting on a big table; a tailor at an industrial sewing machine; hands packing a folded curtain into a plain courier bag; a woman receiving a plain parcel at her door; hands comparing fabric swatches; a woman beside a ready-made curtain that ends far above the floor. Name the clip files b22 onward. Watch for extra hands and extra people late in a clip.

## What goes wrong and the words that fix it
| Fault seen | Say |
|---|---|
| "gentle breeze" made curtains flap or cross in front of the sofa | "no wind at all, the curtain does not move" |
| "dust drifts" became smoke | "clean still air, nothing floats, no particles, no smoke" |
| Eyes bulge on "surprised" | ask for a small reaction; cut around the frame |
| Hands slip or fingers bend late in the clip | use the good seconds |
| A product print morphed mid-clip | show the real product photo for the product itself |

## People and homes in clips (Parth 2026-12-29, owner-confirmed)
- **AI clips are welcome where a person helps viewers connect.** Measuring, prices, the product and the website stay real: own photos with motion, page captures.
- **Nobody seems to talk or stares at the camera** ("very annoying and awkward", batch 1). Prefer hands, back view, eyes on the work. In the prompt: "lips closed the whole time, nobody speaks, eyes stay on ..., never looks at the camera".
- **Homes and shops look premium** ("Indian house look very bad"). Words that worked: "elegant, calm, modern Indian apartment, smooth warm white walls, light oak floor, ivory linen sofa, walnut and brass details, one tall plant, clean and uncluttered, no wires, no switchboard, no stains"; shop: "beautiful, well-lit curtain and furnishing shop, long hanging fabrics on wooden rails sorted by colour, oak counter, warm spotlights". Replaces the "small everyday details, uneven paint" wording above.
- **One woman in the whole set:** make her first picture, then attach it to every other start picture ("exactly the same face, hair, earrings and kurta").
- **Check faces at 2.5 frames a second,** zoomed, and write the safe seconds in the README. Seen: a mic appearing on the kurta, a pink pane, lips opening late in the clip. A plain-sentence prompt with "stays in the same place" fixed a clip that a long JSON prompt let wander.
- **Flow, December 2026:** turn the agent switch off; Frames mode; ctrl-click the clips and Download = one zip (Chrome holds back several single downloads).

## Check and file
Make a frame strip of each clip (`ffmpeg -vf "fps=1,scale=270:-1,tile=8x1"`), note the usable seconds, name files `b<nn>_<what>.mp4`, copy to `PW\Data\AI B-roll\` with the README updated.

## The Google marks
Start pictures carry a Gemini star (about x 557-665, y 1130-1200 on 720x1280) and clips a "Veo" word at the bottom right. Parth wants neither in the video. The engine trims them (`AI_CROP`); no tag of our own is added (`AI_TAG = False`, his call on 2026-12-19). Originals in Data keep the marks.
