---
id: 7291abb1-d963-5a3d-a69a-298a8a47092b
title: Rendering toolkit (Windows PC)
type: execution
summary: "How Diorin ads are rendered on this Windows PC, with tools and gotchas."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/execution/Diorin execution|Diorin — Execution]]

# Rendering toolkit

How the Diorin ads are built on this PC, and the gotchas. Up: [[35-Work-for-Others/diorin/Diorin|Diorin]]

## Environment
- Windows 11, Git Bash + PowerShell. ffmpeg/ffprobe via winget (`C:\Users\parth\AppData\Local\Microsoft\WinGet\Links\`) — has `drawtext`/libass, but text is drawn as Pillow PNG cards for full control.
- Python 3.12 + Pillow 12 + numpy. Set `PYTHONIOENCODING=utf-8` (₹ breaks cp1252 printing).
- Background removal: `rembg[cpu]` in a separate venv (scratchpad); model `isnet-general-use` cached at `C:\Users\parth\.rembg\models\`.
- Project `CLAUDE.md` mentions a Mac (Homebrew, `/Users/mehulkalathiya/...`) — those paths are the owner's Mac; on this PC the same folder is `E:\Z temps\Diorin Creative`.

## Scripts — `E:\Z temps\Diorin Creative\_edits\_tools\`
| Script | Does | Run |
|---|---|---|
| `ready25_render.py` | READY-25 single-product template | `python ready25_render.py prices` then `render all` |
| `batch2_render.py` | Category (which / guess / beat), single-hook, vox formats | `python batch2_render.py prices` then `render all` / `render <ID>` |
| `motion_promo.py` | Motion promo, frames drawn in Pillow | `python motion_promo.py` |
| `registry_build.py` | Rebuilds `_edits\VIDEO-REGISTRY.csv` | `python registry_build.py` |
| `ready25_report.py` | READY-25 report + EDIT-LOG rows | — |

Specs (cuts, hooks, card positions, music, product handles) live in `ready25_specs.json` / `batch2_specs.json`; edit those, not the scripts.

## Gotchas
- Track 8 folder name has a hidden trailing character → resolve with glob (`Track 8- Cinematic Shoot*/`).
- `Logo-Black.png` is the cream logo; `Logo_Color.png` is rose.
- Many clips open with split-screen/collage/flash transitions; choose in-points from a 1-fps contact sheet and always QA frame 0.
- Music: start at the first loud part (script finds it); fade out 1.4 s; loudnorm −14 LUFS; voices mixed with music at ~10–16%.
- QA: 8–9 frames per output into `_check-frames\`; check hook readable, product not covered, price = live PDP, no banned words.
- Product matching: download website images, put frame crops next to catalog photos, compare by eye; only use exact matches with the colour in stock.
- Music source: Mixkit (free stock music license, commercial use). Tracks in `_edits\_music\` (38).

- AI skill for this method: `.claude/skills/diorin-video-editing/SKILL.md` (PREMIUM = Mehul look via HyperFrames + our planner/builder; FAST = Pillow + ffmpeg).
