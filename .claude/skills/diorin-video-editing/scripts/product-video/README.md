# Product videos for the website: tools and steps (Diorin, 2026-12-24)

These are copies of the working files. The live ones, with their data (`prods.json`, `sku.txt`, `music.json`, photos `p\`), are in
`D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Website product videos\_work\clip-check\` and `_work\upload\`. Run them there, not here.

| File | What it does |
|---|---|
| `cuts2.py`, `newc.py` | which clip, from which second, for every shot of every product (`newc.py` = later changes, colour-fixed clips in `GREY`) |
| `pos.py`, `cu.py` | where the pendant is in each shot (framing, close-up path) |
| `mk3.py <product numbers>` | makes the videos, about 45 s each, one at a time |
| `grade.py` | makes `grey.cube`, the colour fix for clips on a grey background (gold looked white) |
| `mus.py` | measures the music (beat, start) |
| `blur.py 0 2` and `1 2`, `look.py` | sharpness of every shot (above 2 sharp, about 1.3 soft) and a picture sheet of the softest |
| `chk.py 0 3` … | size, length, sound, flashes; `qa2.py <out.jpg> <files>` picture sheet |
| `shoot_pdf.py`, `shoot3.py`, `shoot32.py` (newest, 32 products), `pages2.ps1` | shoot list PDF (HTML, then Edge headless), and its pages as pictures to look at |
| `live.py` | every final file against the live product: SKU, name, handle, id, and photo next to video |
| `send.py`, `verify.py` | upload to Shopify, and the check before / after plus all public pages |

## Upload to Shopify (worked for 33 videos on 2026-12-24)
Only on Parth's word. `store_info` first: it must say Diorin.
1. Save the media order of all products (`products(... media(first:15))`) in `_work\upload\`; run `live.py`: 0 problems, no product already has a video, look at the picture sheet.
2. `stagedUploadsCreate`, one input per file: `filename, mimeType "video/mp4", resource VIDEO, fileSize "<bytes>", httpMethod POST`. Ask for the targets twice (alias) so that the answer is big enough to be saved as a file; `send.py` reads that file and posts the videos, 4 at a time (204 = arrived; 32 files, 565 MB, about 2 minutes).
3. `fileCreate(files:[{originalSource:<resourceUrl>, contentType:VIDEO, alt:"<Name> Mangalsutra video"}])`, wait about 40 s until `fileStatus` is READY and `originalSource.fileSize` equals the file on the PC.
4. `fileUpdate(files:[{id, referencesToAdd:[<product id>]}])`, then `productReorderMedia(id, moves:[{id:<video>, newPosition:"0"}])` (errors in `mediaUserErrors`; several products in one call with aliases works).
5. One product first, Parth looks at it himself, then the first 4, then the rest. Never repeat a call whose result is unclear: read the product first.
6. `verify.py`: video first, right size, all old photos in the same order, other products unchanged, every public page has the video with sound; then look at the picture sheet and 3 or 4 pages on phone and desktop size.
Removing a video: `fileDelete` (final; only what he names, and only when the file is still on the PC).

## What the website does
Middle square only (y 420-1500 of 1920), starts muted, loops, **with a sound button**, and a small floating player with the full tall video. In search and lists the product then shows the first picture of the video instead of the model photo.
