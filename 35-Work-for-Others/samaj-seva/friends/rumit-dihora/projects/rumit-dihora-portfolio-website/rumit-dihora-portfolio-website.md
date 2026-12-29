---
id: 23003263-9332-4d72-89e9-fa16bd085b0d
title: "Rumit Dihora portfolio website"
type: project
summary: "Video-editing portfolio site for friend Rumit Dihora: live on Vercel; their review changes published 2026-12-13, waiting on their OK and videos."
state: doing
owner: Parth Shingala
area: rumit-dihora
completion: "The site is live at a public address with Rumit's real videos, and Rumit has approved the content."
up: "[[Rumit Dihora — Samaj Seva projects|Rumit Dihora — Samaj Seva projects]]"
status: active
created: "2026-11-30"
updated: "2026-12-23"
visibility: private
---
Up: [[Rumit Dihora — Samaj Seva projects|Rumit Dihora — Samaj Seva projects]]

# Rumit Dihora portfolio website

**Done when:** the site is live at a public address with Rumit's real videos, and Rumit has approved the content.

**For:** [[15-People/rumit-dihora|Rumit Dihora]] (friend) · free work, part of [[35-Work-for-Others/samaj-seva/Samaj Seva|Samaj Seva]]

## What Parth asked for (owner-confirmed 2026-11-30)
- Same layout as the reference https://kuldeepmp4.framer.ai/ but with a white theme; works on phone, tablet and laptop; video categories (Rumit's extra requirement).
- White stays fixed. The orange accent was rejected. Chosen accent: option 5, **Ink Black**, used as gradients, with a futuristic and very aesthetic look.
- Improve the design and structure freely; use Rumit's motion-blur photo; study design references on Pinterest.
- Keep the project code **outside the brain**; save the project details **in the brain**.

## Where it lives
- Project folder: `E:\web-site\rumit-portfolio`. Its `README.md` explains editing, adding videos and publishing.
- GitHub (artifact-verified 2026-11-30): private repo https://github.com/shingalaparth/rumit-portfolio, branch `main`, first commit `79e44ad`. Parth asked for it in "parthshingala6969"; GitHub links the commit email Parthshingala6969@gmail.com to the `shingalaparth` account.
- Vercel (2026-11-30): setup is in `vercel.json` (publishes only the site files; the original photo, README and tools are left out). **Not deployed.** Parth connects the repo in Vercel manually (owner-confirmed). The app's Vercel connector is signed in as Mehul's account: do nothing there (owner-confirmed 2026-11-30).
- Vercel terms (read 2026-11-30, last updated 2026-10-19, https://vercel.com/legal/terms): the free Hobby plan is for personal or non-commercial use, and Hobby content may be used for AI model training unless switched off in Team settings. Whether a portfolio that seeks paid work counts as personal use is not settled (interpretation).
- Plain HTML, CSS and JavaScript with no build step. All editable content is in `data/content.js`.
- Original photo: `assets/images/source/rumit-original.png` (moved from `D:\Downloads` on Parth's instruction).

## Parth's design feedback (owner-confirmed 2026-11-30)
1. A first redesign (busy first screen: large word behind the photo, camera overlays, floating labels, stats, an editing timeline; a bento-grid About; numbered "01 ----" headings with a tall condensed font; photo in the navbar) looked **very bad and messy** in the first screen. He wanted the old navbar without a photo, and the old style for the "3rd section" (the AI read this as About).
2. He sent three AI-style references (a misty motion-blur portrait; a ribbed-glass poster; a blurred crowd with a focus square). The AI built one first screen from each, plus the old one in black.
3. He chose **option 1, "Mist"**.
4. He then asked to remove the numbered "01 ---- Selected work" heading and present it the way About is presented. The AI applied the About style to every heading.

## Update 2026-12-13 (newer than the sections below)
- **Live** (artifact-verified 2026-12-13): https://rumit-portfolio.vercel.app, matching commit `79e44ad`. This replaces "not deployed / not published" below.
- **Project folder is now** `E:\It-Project\rumit-portfolio` (it was `E:\web-site\rumit-portfolio`).
- Rumit reviewed the site; the changes are in [[2026-12-13-rumit-portfolio-content-changes-from-rumit-review|the decision note]].
- **State on 2026-12-13 (artifact-verified):** the changes are pushed (commit `d4873be`) and live. Vercel reported the deployment succeeded, in Parth's own Vercel account. The live site passed 36 of 36 checks on phone and laptop size.
- Footer line and "Surat" in the tab title stay (owner-confirmed 2026-12-13).
- Opening screen added on request (2-second "Rumit / Art Work" on black, then the first screen): **pushed and live** (commit `0c035f7`, artifact-verified 2026-12-13: Vercel deployment succeeded, live checks passed). Files: `assets/css/intro.css`, `assets/js/intro.js`, `index.html`.
- Second review round done and live (commit `bc49c28`, 2026-12-13): new opening line, About redesigned around video editing (`assets/css/about.css`, `assets/js/about.js`), new "How do I get started?" answer. Waiting on Rumit's OK.
- About design is now style B, the compact dark panel with chrome corner (commit `e888aea`, live, 2026-12-13); it replaced the timeline version.
- Third review round (2026-12-14): pushed (commit `0c6855b`); Vercel reported success for the later commit `39e3e79`. See the decision note.
- Work page led by Utsav Kamboj (2026-12-23): live, commit `b8a8021`. See [[2026-12-23-rumit-portfolio-work-page-leads-with-utsav-kamboj]].
- **Paused 2026-12-23 (owner-confirmed):** Parth is happy with everything; waiting until Rumit sends more info. The site is live and complete up to commit `e9f212e`.
- **Needed from Rumit:** videos from other clients with categories (ads, real estate, events, motion graphics), real client messages for the testimonials, original MP4 files of Utsav's top 10 reels.
- **Next when it starts again:** fill the empty video cards (main page slider, "All my edits"), then the main page plan: phone with a live reel (idea 12), folder that opens for the three steps (idea 5), hide the testimonials until there are real ones. Optional: a "See it on Instagram" button. No move to Next.js for now.
- Colour trial from Rumit's message (2026-12-14, reported): beige page, brick-red bold text, black for the rest, colour reference https://www.thecontentsociety.in/. Built **locally only** in `assets/css/theme.css`, not pushed, waiting on the choice between brick red and the reference orange.
- Choice (2026-12-14, owner-confirmed): buttons stay black, cream and white; brick red only on hover and press. Done locally, not pushed.
- Still waiting: Rumit's videos (the cards are placeholders), real client feedback, and their OK on the change list.

## Design now (2026-11-30)
- **First screen, "Mist":** his portrait melts into a sideways motion blur on a pale silver background; name on the chest, two small labels, one headline, one main button.
- **Everything else:** white, clean and minimal; each section starts with a dot label and a centred Inter title. Ink-black gradient is the second colour. Old compact navbar with "RD" initials (no photo).
- **Order:** Mist → Work (category filters, 3D reel slider, wide videos) → Process (three cards) → About (original layout) → Testimonial → FAQ → Contact (dark ink panel) → large name footer. Separate "all edits" and contact pages.
- The Mist picture can be rebuilt from the original photo with `tools/make_hero_image.py` in the project.

## What to reuse next time (interpretation)
- For Parth's design work: one focal point on the first screen and one heading style across the page. Layering many "futuristic" details read as messy.
- Before changing a look he cares about, build the options on the real photo and let him choose.
- Never invent proof: reviews, numbers and videos stay as labelled slots, hidden with one setting before publishing.

## Checked (artifact-verified 2026-11-30, on the design above)
- First screen at 12 window sizes (320x640 to 1920x1080, including 1585x655): the photo loaded, and the navbar, name and headline did not cover the face (automated box check).
- 3 pages at 6 screen widths in Chrome: no console errors, no layout overflow found by the automated check.
- 56 of 56 automated interaction checks passed; simulated finger swipes on the slider passed.
- **Not checked:** a real phone or iPhone Safari; real YouTube, Drive or Instagram playback (those players were stubbed); actually sending a WhatsApp or email message.

## Before publishing (status on 2026-11-30)
- **Not published.** No video from Rumit has been supplied; video and testimonial slots are labelled placeholders (`showEmptySlots: true`; set it to `false` before publishing).
- Not yet confirmed: the 8 categories (proposed by the AI from the CV), the FAQ and process wording, budgets in dollars, whether the phone number is on WhatsApp, showing phone and email publicly, and the web address.
- After publishing, the `og:image` in `index.html` needs the full web address.

## Tasks
Tasks with `project` = this note show on the business page and in the Tasks table.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[portfolio-website|Rumit portfolio website — Samaj Seva note]]
<!-- /links.py -->
