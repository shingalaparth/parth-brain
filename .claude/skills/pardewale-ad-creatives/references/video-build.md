# Pardewale video ads: how to build

A video is a spec (shots, captions, music) rendered by `engine.py`: 1080x1920, 30 fps, about 1 to 2 minutes per video on Parth's 8 GB laptop.

## Start a round
```bash
python .claude/skills/pardewale-ad-creatives/scripts/new_round.py "Pardewale videos round 3"
```
It creates `PW\<round>\` with `1 Footage\AI b-roll`, `1 Footage\website`, `2 References`, `3 Voice\final`, `4 Final`, `_build`, and copies the engine, `make.py`, `capture_site.py` and `specs.py` (the approved round 2 specs, as the worked example to edit). Then work inside `_build`:

```bash
python capture_site.py "<product url>" "<search words>"   # website shots
python make.py --stills a21                               # one frame per shot, fast to check
python make.py a21 a22 a31 a32                            # render + mix into 4 Final
```

## Order
1. Script: keep Parth's words. Fix only plain typos and say which. Check every claim (see SKILL.md) before recording.
2. Voice (below), one file per video in `3 Voice\final\`.
3. Footage: look at it before planning (contact sheets). Real photos first, then raw videos, website, AI clips.
4. Website capture.
5. Spec, stills, fix, render, checks, send.

## Voice
- ElevenLabs `creative_generate_speech`, model `eleven_v4`, one take, one light tag at the start: `[friendly, natural, like talking to a friend]` (A2) or `[calm, natural, gentle]` (A3). More tags made it sound acted.
- Spoken text in Devanagari, English words in Devanagari too. Brand `पर्देवाले`, site `पर्देवाले डॉट इन`, prices in words (`दो से तीन हज़ार रुपये`).
- Length runs about 2.7 words a second. Speed with `tempo` in the spec, 1.04 to 1.08 at most.
- The status result gives word times. Use them to place captions and cuts (divide by the tempo).
- Check the words: transcribe with `faster-whisper` small. It sometimes skips whole sentences, so cut out the suspicious stretch and transcribe it alone before believing something is missing.
- Spending: speech needs no confirmation; never repeat a call to "retry".

## Music
The licensed tracks on this PC (Mixkit free licence): `...\Ai edits\1 Diorin\Avatar 4 status girl\music\`. Never the commercial songs in `D:\EDITING raw\bg music`.

| Track | Feel | Used for |
|---|---|---|
| mixkit-1142-gummies | bright, steady (about 117 bpm) | new look |
| mixkit-371-cat-walk | faster, builds; start at 31 s | price |
| mixkit-640-smooth-jazz | slow, warm (about 68 bpm); start at 6 s | Sunday morning, sleep |
| mixkit-729-pop-track-03 | soft mid-tempo; start at 5 s | light control |

A new round needs tracks that differ from each other. If four are not enough, ask before downloading (name, source, size). `make.py` sets music about 19 dB under the voice, lifts it on the end card, adds soft fabric whooshes, and finishes at -14 LUFS.

## Website shots
- `capture_site.py` blocks the signup popup and chat bubble, takes phone-width captures and prints the ring rectangles for the price and the size box. Put those numbers into `PRICE`, `PRICE_TOP`, `SIZE` at the top of `specs.py`: a new page has new positions.
- The store answers 429 to quick repeated requests. One run, then wait.
- A capture can catch a price while it is still updating (it showed Rs 784 where the page really says Rs 4,999). Compare any price you show with the page and `/products/<handle>.js`.
- Show them with `Web(web("name"), y0, y1, ring=...)`: a framed card with the caption above (`TOP`). Full-bleed website shots cut off text and collided with captions.
- Strong proof shots: the price changing with the size box, "Transparency: Blackout", the review stars.

## Spec building blocks
| Block | Use |
|---|---|
| `Shot(ai("b12_sun-on-bed", start), cam, True)` | AI clip; trims the Gemini star and "Veo" text (no on-screen AI tag) |
| `Shot(photo("IMG-20260910-WA0032"), cam)` | a real photo, by file name (a number also works but shifts when photos are added) |
| `Stack([(real(name, start), cam), ...])`, `side=True` | 2 or 3 real clips or photos at once |
| `Zebra(start, on=0/1/2, zoom, at)` | zebra demo with full light / half / privacy thumbnails |
| `Web(...)` | website card |
| `EndCard(photo(..), line1, line2)` | logo, pardewale.in, one line. No "Shop now" button |
| spec `chips=[(from, to, [(text, ok)], y)]` | pills with a red cross or green tick ("Retailer", "Showroom") |
| spec `marks=[(from, to, x, y_top, y_bottom, label)]` | red bracket over a gap; measure x and y on a full frame |
| `Still(path)` | any other photo, for example ones pulled out of the client's PDF (55 install photos inside it) |
| `specs_round3.py` | the manufacturer video: chips, gap mark, price-free custom size shot |
| captions `(from, to, "words with *key words*", {"y":..., "px":...})` | main words only; stars make the red pill |

`cam = (cx0, cy0, zoom0, cx1, cy1, zoom1)`; `ZIN`, `ZOUT` are ready.

## Picture rules that came out of round 2
- A new shot every 2 to 3 seconds; only a continuous demo may run longer, with close-ups cut in.
- Hook: frame 0 already shows the problem and the big caption.
- The raw videos are 848x474: full screen crop looks soft. Stack them 2 or 3 high, or use the high-resolution install photos (many are vertical).
- Caption height: about y=1300 to 1420 on footage, y=290 on website cards and the zebra layout.
- A dull room then the same room with new curtains reads like a result: never label it before/after.

## Scenes from batch 2 (2026-12-29)
Copy `scripts/scenes_mof.py` as `_build/mof.py`, with `specs_mof.py` as the example and `qstill.py` for quick test frames.
`Measure` (tape and zooms on the green-wall photo; a tape with numbers must be to scale) · `Split` (local market | Pardewale; fair pictures only; the price stands next to exactly what it buys) · `Rows` (three lining prices) · `Flip` (website size or lining changing) · `Guide` (the store's width guide). Store photos have a thin white edge: `pic()` crops it.

## Checks
```bash
python .claude/skills/diorin-video-editing/scripts/kit/check_video.py "<PW>\<round>\4 Final\<file>.mp4"
```
(size, loudness, black, frozen, silent gaps, long shots; a long end card is fine). It writes `4 Final\_qa`: move that into `_build` afterwards. Then look at a two-frames-a-second sheet of each video.

## What cost time before
| Happened | Now |
|---|---|
| Round 1: cheap look, flat voice (480p boxed in a frame) | full screen, real photos, chosen voices |
| Tall captures were shrunk on load, rings landed wrong | `web()` keeps their pixels |
| Website popup and chat bubble over the product | blocked in `capture_site.py`; tell the client about a stale popup |
| Caption pill printed a stray `*` | stars may be followed by punctuation |
| A script edit died on the rupee sign | set `PYTHONIOENCODING=utf-8` |

## Text and faces (the build stops on a hit)
- `engine.FACES` holds where the face is in every AI clip, in clip time, as 0..1 of the cropped frame. A new clip is added there first (`[]` if it has no face), read off a frame with a grid drawn on it.
- `python make.py --check a21 ...` needs no video decoding. It reports caption, card, chip and mark boxes that touch a face (40 px above, 20 px other sides) or each other.
- To move text: the caption's `{"y": ...}`, or the y of the chip or price card. Put it on empty wall, curtain or floor, keep y <= 1450. The camera zooms, so a face moves during a shot: check again after every change.
- Sleeping or sitting people: captions go above them (the round 2 sleep video uses y 744-760). Close-up of a standing person: captions on the chest, or above the head if the face is low.
- Real footage with people is not in FACES: look at those frames yourself.
