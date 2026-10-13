# Sub-agent brief: build ONE Diorin mangalsutra ad (batch round)

You build one 9:16 Meta ad with HyperFrames. **Build only: do NOT render, do NOT start `hf preview`, do NOT add the end card** (the orchestrator adds the common Sanskruti by Diorin end card afterwards, R11). Your last caption simply holds to the last raw frame.

Read first, in this order:
1. `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/SKILL.md`. Follow R1–R11 and process steps 1–4.
2. The template: `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/template/` (index.html, compositions/captions.html, trust.html, cta.html).
3. `/Users/mehulkalathiya/.claude/plugins/cache/hyperframes/hyperframes/0.8.149/skills/hyperframes-core/SKILL.md` before writing HTML.
4. One finished example for quality and structure: `/Users/mehulkalathiya/Downloads/Mangasutra Edit/batch/V03/` (BRIEF.md and compositions/captions.html).

## Fixed rules for every clip

- **Length:** root and video `data-duration` = raw frames ÷ 30, truncated to 3 decimals (e.g. 320 frames → 10.666). No trims, no slow-mo.
- **Copy:** use the given hook text (Mehul's FINAL v4). No emoji. Merge or cut lines only to meet R2 pace, and list every cut in BRIEF.md.
- **Claims allowed:** Buy 1 Get 1 FREE · Any 2 for ₹699 · Premium quality · Comfortable for all-day wear · Lightweight · Stylish · Elegant · Delicate · Timeless · made for daily wear · COD available · Trusted by 2 Lakh+ customers (across India) · Diwali offer · Karwa Chauth · "Shop now" / "Order today" style CTAs. Nothing else. Write "Rs 699" as "₹699".
- **Price is mandatory and comes FIRST (R12, cell B, clips 08–25):** "Any 2 for ₹699" must be readable in the first 1–3 seconds: on screen by about 1.0s and held until at least 3.0s, alongside the hook and the trust pill, never over the product. ₹699 is big and blush on a dark chip or band. It then returns with the "Buy 1 Get 1 FREE" offer and holds to the last raw frame. This applies even if your hook copy has no price. Cut a proof line before you cut the price. **Word budget for 0–3s: at most 12 words on screen besides the trust pill** (hook + price together). Trim hook filler to fit, list the trim, and add no extra headings or labels in the opening.
- **Trust pill:** "Trusted by 2 Lakh+ customers" with the Diorin icon, on screen from frame 0, in an empty band (R4).
- **No logo, no emoji.** Blush only over a dark band (R6 note).
- **Product never covered (R1):** run the product map first and write the per-shot y-range table before placing text.

## Tools

- HyperFrames CLI (plugin; never `npx hyperframes`): `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/scripts/hf`. Quote paths: they contain spaces.
- Product map: `python3 -I /Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/scripts/product_map.py "<raw>" "<project>/.map"`, then READ `product-map.png`.
- Assets:
  - Raw: `cp -c` it to `<project>/assets/raw.mp4`.
  - Fonts: from `/Users/mehulkalathiya/Downloads/Diorin/Diorin_Assets/FONT/`.
  - Ivory icon: `/Users/mehulkalathiya/Downloads/Mangasutra Edit/batch/V02/assets/diorin-icon-white.png`.
- Run one hf check or snapshot at a time (memory is tight).
- Before anything else, search the catalog for any named look: `hf catalog --query "<look>" --json`.

## Done means

1. `hf check` passes with 0 errors and 0 warnings, including no contrast ✗. The checker also samples mid-entrance frames; if an opacity fade fails there, reveal the element with a wipe, clip or slide at full opacity instead (V17 lesson). Never `tl.set(el, { visibility: "visible" })`: a child set to visible stays on screen after its track ends and gets buried under the end card. Use `visibility: "inherit"` (V20 lesson). The contrast checker ignores `clip-path`: text inside a box that wipes open is read against the footage mid-wipe. Keep that text hidden (`visibility: hidden`, then `"inherit"`) until its box has fully opened (V24 lesson). Every on-screen element must sit inside a `.clip` that ends at or before the raw length.
2. You ran `hf snapshot --at <every shot midpoint + every message's settled moment> --no-end --describe false` and LOOKED at the frames: product fully visible, text readable, inside y 250–1536, no emoji.
3. `<project>/BRIEF.md` contains:
   - the per-shot product map table
   - the message timeline (time · text · band · shot)
   - every copy cut
   - the signature move
   - the claims check
   - as its LAST line, `READY` or `BLOCKED: <reason>`

Do not edit `EDIT-INDEX.md`, the CoWork vault, or any other clip's folder.

Return a short report: shots/cuts, message timeline table, copy changes, check result, READY or BLOCKED.
