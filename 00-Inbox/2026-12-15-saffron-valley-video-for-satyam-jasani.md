---
id: 2d4f2cb9-35e8-42bc-883f-6dab45923fa4
title: "Saffron Valley video for Satyam Jasani"
type: note
summary: "Third editing job from Satyam: property video for Saffron Valley (Aakar Corporation, Bhanodra, Surat); footage analysed, waiting for Satyam's OK and 4 road names"
up: "[[Inbox|Inbox]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Inbox|Inbox]]

# Saffron Valley video for Satyam Jasani

**Status (2026-12-15):** Parth said go (9:16, music only; [[2026-12-15-saffron-valley-video-9-16-music-only-music-composed-for-the|decision]]). First cut built: `D:\Editing Project\Satyam jasani\3rd\output\Saffron Valley - video.mp4` (56.25 s, 1080x1920, music only). Not yet seen by Satyam. Waiting for the 4 road names (none shown now). Third job from [[15-People/satyam-jasani|Satyam Jasani]] (first: [[2026-12-06-chintan-impex-reel-for-satyam-jasani-final-2026-12-06|Chintan Impex reel]]). Paid or free is **not decided**, so it sits in the Inbox.

**What it is (read in the brochure and on the office board):** a video for **Saffron Valley**, a row-house project by Aakar Corporation, Bhanodra, Surat. Plot sizes 12x38, 14'6"x38 and 18x38 ft. The PDF file is named "Saffron Homes", but the brochure and the board both say Saffron Valley.

**Files:** `D:\Editing Project\Satyam jasani\3rd`: 5 zips, unpacked to `raw\drone` (40 clips, 4K horizontal, 60 fps) and `raw\camera` (22 clips, 1080x1920 vertical, 50 fps); brochure PDF; `Road names - A to F.jpg`; clip notes in `_edit\analysis\CLIP-NOTES.md`.

## What the client asked (reported: call between the client's person and Satyam, transcript from Parth)
1. Site layout drone shots first, where the work is going on.
2. Then the office shots (Saffron, booking office).
3. Then 2 shots of the kind of house that will be built: the front elevation first, then the drone passing between the two rows.
4. Any 3 of the second link's videos, upright, side by side in one horizontal clip; only the inside of the house.
5. Then the location and road shots; 4 of them carry the road's name. He gives the names when asked.
- He wanted it the same day. He had asked for a reference and did not get one.

## Not known yet
- The 4 road names, and which shots they go on.
- Horizontal or vertical final, length, music, logo and phone number at the end.
- Phone numbers differ between the brochure and the office board (not on the video now: the end card is gone).

## What was built (2026-12-15)
Two versions, both vertical 9:16, 1080p, 56.25 s, cuts on a 96 BPM beat, music only, **no end card** (Parth 2026-12-15). Order: 3 site-layout shots, 2 office, 2 house (front, between the rows), the inside of the house, 5 road shots, ending on the last drone shot with a slow push and the final chord. All text labels and the opening logo text stay (Parth: "just remove the text in the layer shot").
- **A full screen:** `3rd\output\Saffron Valley - A full screen.mp4`; inside the house = 3 full-screen vertical clips one after another (hall, kitchen, bedroom).
- **B split frame:** `3rd\output\Saffron Valley - B split frame.mp4`; inside the house = 3 videos at once, plain (option 1): edge to edge, thin black line between, no text, no frames. Shown twice: set 1 hall, kitchen, bedroom; set 2 other angles (hall 2 with wooden stairs, white kitchen, sunlit bedroom). Older B (rounded frames with room names): `3rd\output\older\`.
- **CapCut:** package `3rd\CapCut import` (every shot as its own clip, music, text list, cut list, all 22 camera clips upright). Real CapCut projects in `D:\CapCut Drafts`: "Saffron Valley - A full screen (fixed)" and "Saffron Valley - B 3 videos (fixed)". In B the 3 videos are separate layers (crop + position), set 1 and set 2 each on its own segment, so Parth can change anything. The first two projects ("Saffron Valley A full screen", "Saffron Valley B split frame") had the main track wrong; Parth had started editing B there, so they were left in place.
Footage is shown as filmed (no grade, no blur). First version (3-in-1 strip + end card with brochure logo, plot sizes, booking numbers): `3rd\_edit\analysis\build_v1_band_endcard.py`. Build: `3rd\_edit\build.py` (`VARIANT=split` for B), music `3rd\_edit\music.py`, CapCut projects `3rd\_edit\make_capcut_drafts.py`, road names `3rd\_edit\road_names.json`.
