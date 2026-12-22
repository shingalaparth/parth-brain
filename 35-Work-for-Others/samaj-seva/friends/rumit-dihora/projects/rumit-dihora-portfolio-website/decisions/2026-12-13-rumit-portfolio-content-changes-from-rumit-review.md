---
id: 45001960-c702-400c-951b-2244961dbb95
title: "Rumit portfolio - content changes from Rumit review"
type: decision
summary: "Rumit's review changes (given by Parth 2026-12-13): own About text, no wedding content anywhere, no WhatsApp/phone, Instagram added, Business Speaker category."
area: rumit-dihora
reason: ""
sources: []
approved_by: Parth Shingala
effective: "2026-12-13"
up: "[[Rumit Dihora portfolio website decisions|Rumit Dihora portfolio website decisions]]"
status: active
created: "2026-12-13"
updated: "2026-12-13"
visibility: private
---
Up: [[Rumit Dihora portfolio website decisions|Rumit Dihora portfolio website decisions]]

# Rumit portfolio - content changes from Rumit review

## Decision
Apply Rumit's review to [[35-Work-for-Others/samaj-seva/friends/rumit-dihora/projects/rumit-dihora-portfolio-website/rumit-dihora-portfolio-website|the portfolio]], and change nothing else (owner-confirmed 2026-12-13).

- **About:** only Rumit's own text; experience, skills, education and volunteer work removed.
- **No wedding content anywhere** in the portfolio. "Weddings & Events" became "Events"; the "Wedding documentary" became a "Real estate" video in a new "Real Estate" category.
- **Categories:** "Travel & Vlogs" and "Education & Tech" removed; "Business Speaker" added.
- **First screen:** the headline and the "Weddings · Trailers" label removed.
- **Contact:** WhatsApp, phone number and the "Video Editor - Surat" line removed; Instagram https://www.instagram.com/therumitdihora added. Contact is Instagram, LinkedIn and email.
- **FAQ "How do I get started?":** direct message on Instagram or LinkedIn, or send details by email.

Done by the AI and not marked by Rumit (to confirm with them): the form's "Send on WhatsApp" button was removed and "Book an appointment" now goes to the contact section, because both used the removed number.

**Also decided (owner-confirmed 2026-12-13):** the footer line "Every great story deserves a great editor" stays. "Surat" stays in the browser tab title for now.

**Added later the same day (owner-confirmed 2026-12-13):** a 2-second opening screen with "RUMIT - ART WORK" when the site opens, in the style of https://keshavmedia.vercel.app/.

**Second review round (owner-confirmed 2026-12-13):**
- Opening screen says "Creative stuff takes time" instead of "Loading...".
- About: removed the words "the" (beauty industry) and "pharmaceuticals".
- "How do I get started?" reads: "Fill in the contact form or send a direct message on Instagram, LinkedIn, whichever you feel good. Or send your details via email and a reference video and deadline times."
- About must look creative with strong highlights and match the site's own theme. The picture sent (cream slide with yellow highlights) was only an example, not a design to copy.
- Push straight to the live site.

**My design choice for About (AI-made, open to change):** video-editing theme in black, white and silver: "too complex" struck out and "must-watch." popping in, industries as timeline clips, a paragraph that lights up on scroll, and a black final frame.

**About design picked (owner-confirmed 2026-12-13):** preview B, the dark panel with chrome corner (from style 5, with bright text). Replaces the earlier AI-made timeline design, which I found too big. Picked from six styles and then three previews. Live in commit `e888aea`.

**Third review round (2026-12-14, owner-confirmed request):** shorter cut line on "too complex"; "must-watch" without the dot; "Fashion" replaces "and more."; chrome shape removed; contact card keeps only "Reach me directly" and the form; budget in rupees starting at ₹2,000; Instagram, Email and LinkedIn buttons replaced by one "Reach me directly" button to the form; first screen also shows Fashion, Events, Real estate. Budget ranges above ₹5,000 are the AI's choice, to confirm with Rumit. This ends the earlier plan to show Instagram and LinkedIn as contact buttons.

**Fourth review round (2026-12-21, reported from Rumit, passed on by Parth):**
- The "Explore my video editing work and projects" cards slide on their own (every 4 s; no longer paused by the mouse resting on it, and it also runs on phones with "remove animations").
- Form: the "kind of video" drop-down is a custom drawer that blends with the form (glass, orange highlight); the budget price buttons are replaced by one written line with an underline, hint "(Please write in ₹ INR.)", as in the sample Rumit shared. Budget is optional.
- Footer name "Rumit Dihora" is orange, only R and D capital, and floats letter by letter like the Cosmolyst footer (each letter bobs up and down, 0.2 s behind the one before, 6 s loop). Made from reading its code in `E:\It-Project\cosmolyst_site_html_frontend.zip`, nothing copied.
- Made locally and tested (slider, form, footer, 48 earlier checks); pushed and live 2026-12-21 (commit `db41689`, artifact-verified: Vercel success, live tests 22/22).

## Why
Rumit's review of the live site, passed on by Parth with marked screenshots and their own About text (reported).

## Check later
When Rumit replies to the change list.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[portfolio-website|Rumit portfolio website — Samaj Seva note]]
<!-- /links.py -->
