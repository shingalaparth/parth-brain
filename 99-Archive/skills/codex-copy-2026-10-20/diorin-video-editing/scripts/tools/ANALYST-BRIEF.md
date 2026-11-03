# Shot-analysis brief — READY-25 premium remake (2026-10-13)

You prepare the footage plan for Diorin 9:16 jewellery ads. Another step writes the captions; **you decide the clean cut and map where the jewellery is**. You do NOT render ads, do NOT edit any existing file, do NOT touch `E:\Business\Brains\mehul_brain`. Source footage is read-only.

## Inputs
- Project root: `E:\Z temps\Diorin Creative\` (path has spaces — always quote).
- Current cut of each video: `_edits\_tools\ready25_specs.json` (`n`, `src` relative to the root, `segs` = [in, out] in source seconds, play order). The current rendered videos are `_edits\READY-25\NN-<slug>.mp4` (they have old text on top — use them only to see the old cut; analyse the SOURCE file).
- Known problems per video: `_edits\_audit\AUDIT-REPORT.md` (rows R25-NN): flash cuts at the start, split screens, collages, light leaks, blur/warp transitions, black frames, burned-in creator captions, repeated near-identical shots.
- Frame geometry: every source is scaled to **1080×1920** with `scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920` (centre crop). All y/x numbers you report are in that 1080×1920 frame.
- Text safe band (Instagram Reels): **y 270–1250**, x 65–1015.

## What to produce for each video
1. **Clean cut** (`segs`, source seconds, play order), total **10–15 s**:
   - first segment = the strongest, clearest product moment (it carries the hook) and must be a clean shot ≥ 1.5 s — no flash of another shot in the first 0.5 s;
   - remove every problem listed in the audit for that video and anything else you find: flash cuts (< 0.4 s shots), split screens / stacked shots / collages, light leaks / white flashes, blur-whip / warp / page-curl / slide transitions, black or near-black frames, burned-in third-party text, long near-identical repeats;
   - cut on real shot boundaries (use scene detection) or ≥ 0.15 s away from a transition;
   - never change speed. Prefer keeping shots where the product is big and sharp.
2. **Shot map** for the clean cut, in OUTPUT time (0 = start of the clean cut): for every shot — output t0/t1, source range, a short description, the **product's y-range and x-range** (the whole piece: pendant + visible chain front / both earrings / ring / bracelet; not the chain ends), and the **free bands inside y 270–1250** where text could sit without touching the product (leave ≥ 40 px margin). If the product moves inside a shot, give the union over the shot.
3. **Creator text windows**: any burned-in caption / sticker / watermark from the source that is visible in the clean cut — output t0/t1 and its y-range (our captions will not show during those windows).
4. **End-card still**: one source time where the product is large, sharp and fully visible (for the end-card photo).

## Method (do it, don't guess)
- `ffprobe` duration; scene cuts: `ffmpeg -i SRC -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"`.
- Contact sheets of the SOURCE at 4 fps over the parts you consider, with the same scale/crop, tiles 180×320, a timestamp, and grid lines every 120 px, e.g.
  `ffmpeg -v error -y -ss A -t DUR -i SRC -vf "fps=4,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=180:320,drawgrid=w=180:h=20:t=1:c=yellow@0.35,drawbox=x=0:y=45:w=180:h=1:color=red:t=1,drawbox=x=0:y=208:w=180:h=1:color=red:t=1,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='%{pts\:hms}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=8x4" -frames:v 1 OUT.jpg`
  (each grid square = 120 px of the 1080×1920 frame; red lines = y 270 and y 1250). Then **Read** the image and look.
- For every y-range you report, confirm it on at least one full-size frame (`-frames:v 1 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=540:960"`; y in that image × 2).
- Temp files only in your own scratch folder (given in your task).

## Output — one JSON file per video
`E:\Z temps\Diorin Creative\_edits\_hf\analysis\R25-NN.json` (NN two digits):
```json
{
  "id": "R25-NN",
  "src": "<path relative to the project root>",
  "segs": [[a, b], ...],
  "total": 12.4,
  "shots": [
    {"t0": 0.0, "t1": 2.1, "src": [8.5, 10.6], "desc": "ear close-up, earring centre-left",
     "product_y": [865, 1110], "product_x": [380, 700], "free_bands": [{"y": [290, 800], "bg": "light"}]}
  ],
  "creator_text": [{"t0": 3.4, "t1": 9.0, "y": [1500, 1650], "text": "Snake Head cuff Bracelet"}],
  "still": 9.0,
  "removed": "what you cut and why (audit items + anything new)",
  "notes": "anything the caption writer must know (e.g. product only small in shot 3; bright background at top)"
}
```
`bg` per free band = `light` / `dark` / `mixed` (light text needs a shade on bright areas).

Finish with a short report: per video, total length, number of shots, what you removed, any doubt.
