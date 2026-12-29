---
id: 09b2bc03-ae77-4cfa-8bf5-70d08838ffe6
title: "Rumit portfolio Work page leads with Utsav Kamboj"
type: decision
summary: "Work page now opens from the navbar and starts with a featured section for Utsav Kamboj; Email removed from the navbar."
area: rumit-dihora
reason: ""
sources: []
approved_by: Parth Shingala
effective: "2026-12-23"
up: "[[Rumit Dihora portfolio website decisions|Rumit Dihora portfolio website decisions]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[Rumit Dihora portfolio website decisions|Rumit Dihora portfolio website decisions]]

# Rumit portfolio Work page leads with Utsav Kamboj

## Decision
**Owner-confirmed 2026-12-23:** the navbar has no "Email"; "Work" opens the Explore More Edits page (`work.html`). That page follows the structure of https://vidxvisual.framer.website/ (layout only) in the site's own beige, brick and black. It starts with Utsav Kamboj, the client Rumit works on most ([[rumit-dihora-portfolio-website]]).

**Design (AI-made, open to change):** black panel with the name, three fanned videos and results as rising steps, then a film strip of recent videos, then all edits by category. Layout ideas seen on Pinterest 2026-12-23 in Parth's Chrome: stepped number blocks, fanned cards, a film strip. Files: `assets/css/work.css`, `assets/js/feature.js`, `feature` in `data/content.js`.

**State 2026-12-23:** built and tested locally, not pushed. Video cards are empty slots.

**Results shown (reported by Parth):** 350K+ Instagram followers, 50M+ Instagram views, 50K YouTube subscribers.
**Seen 2026-12-23 on the public pages:** https://www.instagram.com/utsav_kamboj 642K followers, bio "Built Desi - 50M+ views"; YouTube @utsav_kamboj 90K subscribers.

**Pinterest references (seen 2026-12-23), Parth to pick:** he finds the first design good but wants it more creative.
1. Retro TV: https://www.pinterest.com/pin/758293656047461680/
2. Architect's drawing: https://www.pinterest.com/pin/1085086104013924262/
3. Newspaper: https://www.pinterest.com/pin/1144969905291754358/
4. Cinema ticket: https://www.pinterest.com/pin/1048353619629919909/
5. Open folder: https://www.pinterest.com/pin/987836499542712826/
6. Scrapbook: https://www.pinterest.com/pin/49750770879654442/
7. Flip book: https://www.pinterest.com/pin/1146377280145445897/
8. Curved film tunnel: https://www.pinterest.com/pin/1148488342520988192/
9. 3D wheel: https://www.pinterest.com/pin/913808580655010576/
10. Dome wall: https://www.pinterest.com/pin/1040190845209758107/
11. Cards orbiting a light: https://www.pinterest.com/pin/926052742156534858/
12. Phone with live reel: https://www.pinterest.com/pin/897271925777975675/
13. Giant number: https://www.pinterest.com/pin/1026328202593376330/
14. Wall of numbers: https://www.pinterest.com/pin/486529566017564918/
15. Huge word: https://www.pinterest.com/pin/244109242302572434/

**Picked from the 15 (owner-confirmed 2026-12-23):** most liked 8 (curved film tunnel), 1 (retro TV), 6 (scrapbook). Also good: 2 (architect's drawing), 5 (open folder), 12 (phone with reel). Rejected: 3, 4, 7, 9, 10, 11, 13, 14, 15. They may also be used on the main page.

**Built from them, replaces the black panel design above (local, not pushed):** Work page = film tunnel, then a house drawing with a retro TV that plays the videos and the results as measurements. Home page = scrapbook board that leads to the Work page. The black panel version is kept in `E:\It-Project\rumit-portfolio-old-versions\2026-12-23-utsav-black-panel`. The 9 videos are samples from Utsav's public YouTube: before publishing, keep only the ones Rumit edited.

**Parth's reaction (owner-confirmed 2026-12-23):** he likes this design a lot ("so much good") and says the main page now looks weak next to it. Main page upgrade proposed, waiting for his yes.

**Confirmed by Parth (2026-12-23, reported from Rumit):** the 350K+ followers, 50M+ views and 50K subscribers are growth while Rumit edited; Rumit edited all of Utsav's shorts, reels and podcast; Utsav is OK with being named. This answers the "Check later" questions below.

**Videos now on the page (seen 2026-12-23):** the 10 most watched Instagram reels that also exist as YouTube Shorts, played from YouTube: Filler slabs 12.2M, rat-trap bond wall 9.7M, red oxide floor 3.5M, Kadapa stone 3.1M, jaali 2.7M, rainwater 2.6M, Athangudi tiles 2.3M, Kota stone 2.3M, brick floors 1.9M, soil blocks 1.8M (views on https://www.instagram.com/utsav_kamboj/reels/). The terracotta reel (4.6M) is left out: no matching Short found for sure. Podcast: the 3 most watched episodes on YouTube (18K, 9.9K, 6.3K). Added "What Rumit did for Utsav" and a podcast row. **Pushed and live 2026-12-23** (commit `b8a8021`, Vercel success). Parth will update the videos later. Still empty: the main page slider and "All my edits".

**Rumit's change requests (2026-12-23, reported by Parth):** bigger video cards and bigger TV in proportion, no view counts on the podcasts; Parth also changed 50M+ to +50M. Done and tested locally, not pushed yet.

**Instagram reels on the site (measured 2026-12-23):** Instagram's own embed of the reels "Filler slabs" and "Rat-trap bond" shows only the cover with "Watch on Instagram" (no video inside), and a tap opens Instagram in a new tab. So the site plays the same reels from YouTube. Options given to Parth: keep YouTube and add a "See it on Instagram" button, or host Rumit's original files. Waiting for his choice.

**TV fix (Parth 2026-12-23, owner-confirmed request):** the voice started seconds before the picture; now both start together (measured gap 0.01 to 0.04 s) and NEXT takes about half a second. TV size is between the first and the bigger version (410 px on a laptop; before 373, then 451). Learned: YouTube shows its own buttons for up to 4 seconds after every start, jump or pause, so those happen only behind the TV static. With Rumit's own MP4 files this wait disappears. Parth pushed this himself (commit `bc4b9e8`, 2026-12-23 12:45); one small fix after it (the TV must not slow the page's loading) is still local.

**Speed (measured on the live site 2026-12-23, phone size, 4x slower processor, 9 Mbps, one run each):** Work page main content 5.2 s before, 1.7 s after; fully loaded 4.0 s before, 2.1 s after; pictures 2.1 MB before, 0.4 MB after. Film tunnel 60 frames per second before and after. Pushed in `e9f212e`. Covers now live in `assets/images/utsav/` (the designed covers, YouTube picture type `oardefault`, not `oar2`, which is a random frame). When a new video is added without a poster, the site takes the cover from YouTube by itself.

## Why
Utsav's results are Rumit's strongest proof, so visitors should see them first and turn into clients (Parth).

## Check later
Are 350K+ and 50K the totals or the growth while Rumit edited? Which videos did Rumit edit (links needed)? Is Utsav fine with being named?
