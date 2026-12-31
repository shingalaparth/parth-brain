---
name: pardewale-ad-creatives
description: Make or change ad creatives for Pardewale (pardewale.in, curtains, a client of MLabs Growth) - finished 9:16 video ads with AI voice, music, captions, real install footage, live website shots and Google Flow AI b-roll, and static image ads in ChatGPT. Use whenever Parth mentions Pardewale, Hardik, curtain or blind ads, the A2 or A3 avatar, "Pardewale videos / statics / creatives / scripts / b-roll", or wants a new round, a variation or a fix of an earlier Pardewale ad, even if he only pastes a script.
---

# Pardewale ad creatives

Parth approved the round 2 videos on 2026-12-19 ("Well done. All things are good"). This skill is that way of working.

## Part of the creative funnel flow (Parth 2026-12-30)
A set of new ads for one stage runs through `creative-funnel-flow` (11 steps, his choice at each stop); this skill gives it Pardewale's facts, voices, products and build steps. One fix or one single ad: work from here directly. The shared rules (his words, product list, AI clips, sizes, new layout) now live in `.claude/skills/creative-funnel-flow/references/making-rules.md` for every brand; a stricter Pardewale rule below wins.

## Read first
1. `30-Ventures/mlabs-growth/clients/pardewale/Pardewale hot.md`, then `Pardewale.md`.
2. The latest round's project folder in `clients/pardewale/projects/` (round 2: `pardewale-round-2-videos`: scripts, plan, decisions) and the Pardewale decisions. A newer decision beats this file.
3. Client media lives on D:, never in the vault: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Clients\Pardewale\` (below: `PW\`). Anything waiting for Parth's yes also goes to `Ai edits\0 TO CHECK`.

| Folder | What is in it |
|---|---|
| `PW\Data\Raw data\` | the client's install photos, raw videos, zebra blind demo, a PDF. The best proof material |
| `PW\Data\pardewale post\`, `Pardewale GMB creative\` | past posts |
| `PW\Data\AI B-roll\` | 19 AI clips with a README of their good seconds (reuse before making new ones) |
| `PW\Data\logo.jpg` | official logo (the PNG version has see-through letters: use this one) |
| `PW\Batch 1\Hindi\` and `...\English\` | the finished ads of batch 1, each with `Video creatives`, `Static creatives 1x1`, `Static creatives 9x16`. `PW\Batch 1\Working files\` = video projects (footage, voice, `_build` scripts; `PW_BASE` is found automatically, or set it to `PW`), static sources, voices |
| `PW\Batch 1\Working files\Static sources\` | all ChatGPT originals and design references. `PW\Data\Working static creatives\` = statics that already sold |

Never add files into Parth's existing folders; new work gets its own folder. New batches get their own folder (`Batch 2` …) built the same way. On 2026-12-21 Parth deleted `PW\Archive\` for good (old rejected versions); there is none now: make one only if he wants something kept.

## Products and prices (every creative, video and static)
Read them from the store the same day, before any design. Show only products that are on sale (not draft), with the price for the size shown. Method: skill `static-ad-creatives`, `references/store-data.md`.

Snapshot 2026-12-19 (Shopify, 12 months; units in the evidence note "Pardewale best selling curtains and starting prices"). Price is 4ft x 5ft:

| Best seller | From |
|---|---|
| 1 Linen Sheer, Pink Small Flower | Rs 634 |
| 2 Linen Sheer, Pink Floral | Rs 634 |
| 3 Cotton Heavy, Dusty Floral Bikaneri | Rs 789 |
| 4 Linen Sheer, Light Pink Herbs | Rs 634 |
| 5 Stylish Geometric Printed | Rs 629 |
| 6 Linen Sheer, Herbs and Flower | Rs 634 |
| 7 Linen Sheer, Big Pink Rose | Rs 634 |
| 8 Modern Geometric Printed | Rs 629 |
| 9 Classic Line Geometric | Rs 629 |
| 10 Cotton Light, Plain Beige | Rs 669 |

- His line: "Curtains starting from Rs 499" (Blackout Plain, Caramel or Chocolate Brown, 4ft x 5ft). The lowest normal price was Rs 389 (Swiss Magnolia Grey); no best seller is Rs 499.
- Custom size on sheers Rs 3,999. Roller and Roman blinds from about Rs 2,400.
- Not on sale: Tree Emboss in red, pink, cream, maroon, wine, aqua (draft).
- Looked wrong, ask Hardik: Rs 144 (Animated Kids Print) and Rs 259 (Happy Clouds Kids) on one large size.

## Pick the job
| He wants | Read |
|---|---|
| Video ads (new round, new script, fix) | [references/video-build.md](references/video-build.md) |
| New AI b-roll in Google Flow (no Veo text or Gemini star in the final video: zoom or crop that corner out, look at the corners before sending; Parth 2026-12-22) | [references/flow-broll.md](references/flow-broll.md) |
| Static image ads | skill `static-ad-creatives`, then [references/static-ads.md](references/static-ads.md) |

## What he wants from every creative (his words, 2026-12-19)
- **No text on anyone's face** ("many creative it have text on face"). The build enforces it: `python make.py --check <keys>` lists every place text touches a face or other text, and `make.py` will not render until the list is empty.
- Hookable first 3 seconds, full screen, main elements inside the viewer's area, captions and motion that make people watch to the end and visit the website.
- Real footage and real photos whenever "parda / curtain" or "Pardewale" is said. Real data so people can trust us: the live website, published prices.
- Voice subtle, like a person talking, with a little excitement. Not so expressive that it sounds AI.
- **Parth's script is used word for word (Parth 2026-12-22).** Never add, drop, swap or "correct" a word or line. If something should change, tell him "your line -> my suggestion -> why" and wait for his answer on that line. Check before the voice: `python .claude/skills/diorin-video-editing/scripts/kit/script_check.py <his script> <voice text>`.
- Background music in every video, a different track and feel per video, matched to the script.
- No Gemini or Veo logo in the video.
- When he asks for the final result, deliver finished files, not only a sample. A new look or a new voice he has not heard: send a 10-second sample first.
- Fast. Say the plan once, then finish without stopping; ask only what only he can decide.

## Before a set is made (Parth 2026-12-29, owner-confirmed: "make sure this mistake is not done again")
1. **His words beside my script.** A two-column list: his point -> my line. A point changed, softened, added or left out needs his yes before the voice is recorded.
2. **Product list for the whole set.** Video -> curtain(s). No single curtain in every video or static; use the current best sellers with their own page captures and prices. Best sellers, photos and pages: `Batch 2\\Working files\\Video project (7 8 13 14)\\_build\\best.py`.
3. **New layout = one full-size sample to him first.** Pictures fill the screen: no flat colour block at the top or bottom of a split (`Full` in `scripts/scenes_mof.py`, not `Split`).

## Claims (an ad that lies costs the client)
- AI shots show a feeling or a situation. They are never proof of performance, never a customer's home, never a "before and after". No on-screen AI tag (Parth 2026-12-19: "every body know that its ai visuals so remove it"; engine `AI_TAG = False`).
- Workshop, stitching, packing and delivery may be AI when Parth asks (he did, 2026-12-19: "we need to generate with AI so do it"): put no Pardewale name or logo inside the scene, say once that people may take them as the real workshop, and swap in real clips when Hardik sends them.
- A before and after needs a real one: same window, same phone, same minute. None exists yet, so cut the line and say so.
- Prices only from pardewale.in as read that day, marked "per curtain". Never ad spend, sales, ROAS or customer names.
- "Blackout" only for a product whose page says so. Zebra blinds were not on the website on 2026-12-19: confirm before pushing people there.
- Width (store's own guide picture, read 2026-12-29, Hardik to confirm): one 4 ft curtain covers 25 to 30 inches with eyelets, 36 to 40 back loop, 20 to 21 with 3 pinch pleat. So "2 curtains for a door" needs the small words "eyelet, door up to 5 ft wide".
- Before writing that the page lacks something, look at every product picture.
- No customer-review or maker video until real footage exists (Parth 2026-12-29). AI clips never act as a test, a customer or a result.
- Open questions for Hardik (custom-width price, zebra stock, permission for customer homes) are in the Pardewale tasks. Name the ones that touch a creative when you deliver it.

## Avatars and voices
| Avatar | Problem | ElevenLabs voice |
|---|---|---|
| A2 Smart Refresher | wants a new look on a budget, in her window's size | Anushri `H6LOTdJi15VyDWOPCXGZ` |
| A3 Sleep and Light Protector | sun wakes her; wants to control light and privacy | Gauri `eBGZ6ogyEfEpTLS0qE9E` |

Parth picked both voices; which avatar gets which was Claude's mapping, accepted with the videos. Never Mehul's voice. A1 Careful Measurer and A4 Project Buyer have no voice yet: give numbered samples, more female than male.

**HTML plan or research page:** use the fixed format in `50-How-To/creative-plan-page-format.md` (Parth 2026-12-30).

## Before sending
Open the frame sheets and really look: no generator logo, no text cut off, captions not on faces or website titles, no repeated caption on the end card. Run the checks in the video reference. Say what nobody has checked (sound is never heard by Claude). Send the files in chat.

## After
When the videos are accepted, keep the finished files in the batch folder and the working files in `Batch N\Working files\` (Parth 2026-12-21: "those things also in batch 1"). Rejected old versions: ask Parth before deleting; he deleted the old Archive himself on 2026-12-21.

Save in the same turn (brain rules): a new round gets its own project (`add.py new project "Pardewale round 3 videos" --area pardewale --match round-3`, then `--project` on its notes); an execution note, a Decision for what he picked, the hot note line, `learning.py use` for saved learning parts that went in, the log line, `links.py fix`, `brain.py check`. When he corrects something, fix this skill too.

## English versions (2026-12-21)
He wants all creatives in English; the finished set is `PW\Batch 1\English\` (names end in `-EN`; Hindi in `...\Hindi\`).
- **Voice: the exact same voice as the Hindi version** (A2 Anushri, A3 Gauri), never another library voice (Parth 2026-12-21). Model `eleven_v4`, tag with `Indian English accent` added, e.g. `[calm, natural, gentle, Indian English accent]`; this fixed the foreign accent. Not `eleven_multilingual_v2` ("so bad"). Write the brand as पर्देवाले inside the English text.
- **Videos:** write the English script as caption-sized chunks that follow the Hindi captions one to one, generate one voice take, read the chunk start times from the word times, then `scripts/en_convert.py` rebuilds the spec (captions, shots, price cards, chips, whoosh) on those times. Examples: `scripts/specs_en_round2.py`, `scripts/specs_en_round3.py`, `scripts/make_en.py`. Run `make_en.py --check` first, view frame sheets, and expect a few shots under one second.
- **Statics:** change only the words, in the ad's own ChatGPT chat (or attach the pre-logo original in a new chat), then add logo, name and price marks again by code.

## Reading ad results (Parth 2026-12-23: "why you gave me false result?")
Account `act_489915458806587` (Pipeboard, read only) **and** the Shopify store orders (read only), always both:
1. Orders = Shopify (`orders` created today / in the window, with time in IST, value, items). Meta shows only the purchases it can link to an ad, and it lags by hours. Never call Meta's count "the orders".
2. Per ad, per ad set, per campaign: spend, impressions, link clicks, landing page views, add to cart, checkouts, purchases (Meta) with the read time. Check which dates the spend rows really carry (query `today` and `yesterday` too); a "from X to Y" label is not the number of days that spent.
3. Say what is not known (an order with no visit source, an ad with no data yet). Do not write "no sale" or "under-spending" unless both sources and the dates show it. Save a dated read in `clients/pardewale/evidence/` (one note, append the later reads).
