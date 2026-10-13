# Sub-agent brief: build ONE Diorin mangalsutra PRODUCT CREATIVE (no footage, made from store images)

You build one 9:16 (1080×1920, 30fps) Meta ad with HyperFrames, made from Diorin's own Shopify product photos and modelled on a reference video's style.

- **Build only.** Do NOT render, do NOT start `hf preview`, do NOT add the end card. The orchestrator appends the common Sanskruti by Diorin end card (2.1s, whoosh) after your last frame.

## Read first

1. `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/SKILL.md`. Rules R1, R2, R4, R6, R7, R9, R10, R12 apply. R3 (raw footage length) does not: there is no footage.
2. `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/agent-brief.md`, the "Done means" lessons (V17, V20 and V24) on contrast, visibility and clip-path.
3. `/Users/mehulkalathiya/.claude/plugins/cache/hyperframes/hyperframes/0.8.149/skills/hyperframes-core/SKILL.md` before writing HTML, plus `references/sub-compositions.md` (each scene should be a sub-composition so Studio shows clean rows).
4. Your reference video. Study it yourself before designing: `ffmpeg` contact sheets of 2–4 fps, scene cuts, motion types, pacing, layout grid. Rebuild its *style and structure*, not its brand.

## Asset pack (store images, already downloaded from diorin.com)

Asset pack folder: `/Users/mehulkalathiya/Downloads/Mangasutra Edit/product-creatives/_assets/`

- `catalog.json`: 42 designs.
  - Fields: `slug`, `title` (real product name), `price` (699), `compare_at` (1099), `url`.
  - Image paths: `packshot` (white-background studio shot, 32 designs), `worn` (neck close-up, every design), `lifestyle` (flat-lay).
- Folders:
  - `packshots/` (900×900, pure white background). Use `mix-blend-mode: multiply` over a light background to "cut out" the white, or keep them on white cards.
  - `worn/`: 900×900 neck close-ups.
  - `lifestyle/`: styled flat-lays.
  - `models/`: 3 editorial portraits (`roshni-gulabi-halo`, `satrangi-leher`, `premdeep-heart`).
- `fonts/`: Inter Regular, Medium and Bold; Times Roman and Italic (.ttf).
- `diorin-icon-white.png`: the ivory Diorin icon, for the trust pill.

Copy what you use into `<project>/assets/` (`cp -c`). Images are 900px, so don't upscale any image above about 1.3× (keep it sharp). Prefer tiles, cards and crops over full-bleed blow-ups.

## Fixed rules

- **Offer and price first (R12):** "Buy 1 Get 1 FREE" and "Any 2 for ₹699" are the message. "Any 2 for ₹699" must be readable by about 1.0–1.5s and held to at least 3.0s, then return and hold to the last frame.
  - Format: ₹699 big; blush `#F6C9D8` on dark, or plum `#2B121E` / deep mauve `#8E4F68` on ivory.
- **Claims allowed only:** Buy 1 Get 1 FREE · Any 2 for ₹699 · Premium quality · Lightweight · Stylish · Elegant · Delicate · Timeless · made for daily wear · Comfortable for all-day wear · COD available · Trusted by 2 Lakh+ customers · Shop now / Order today. Real product names from `catalog.json` are fine.
  - Never: strike prices, design counts ("42 designs"), free delivery, exchange, warranty, anti-tarnish, waterproof, "real gold", Diwali dates.
- **Trust pill** "Trusted by 2 Lakh+ customers" with the icon on screen from frame 0, in a band of its own.
- **Pace (R2):** every message stays on screen at least max(1.3s, words ÷ 3 + 0.6s). Word budget 0–3s: at most 12 words besides the pill. Fast cuts on imagery are fine (the references cut fast); text must stay readable.
- **Product never covered (R1):** no text over a pendant or chain front in any frame.
- **Brand look:**
  - Palette: ivory `#FCF8F1`, blush `#F6C9D8`, mauve `#B87C93`, deep mauve `#8E4F68`, plum `#2B121E`, warm gold accents.
  - Type: Inter plus an optional Times Italic accent.
  - No emoji. No logo image (the brand name as text is OK).
- **Safe zone:** all text within y 250–1536 and x 60–1020. Imagery may go full-bleed.
- **Length:** your target is in your task. Root `data-duration` = that length, in whole 30fps frames (truncate to 3 decimals). Every element must sit in a `.clip` that ends at or before the root end.
- **Determinism:** timeline-driven motion only. Seeded "random" values are allowed if they come from a fixed list. No timers.

## Tools

- HyperFrames CLI (plugin; never `npx hyperframes`): `/Users/mehulkalathiya/Downloads/CoWork/.claude/skills/diorin-video-editing/scripts/hf`.
  - Create the project with `hf init "<dir>" --non-interactive --example=blank --skill=general-video`.
  - Run one check or snapshot at a time.
  - Search the catalog for any named look first: `hf catalog --query "<look>" --json`.
- Paths contain spaces: quote them.

## Done means

1. `hf check` shows 0 errors and 0 warnings, with no contrast ✗.
2. `hf snapshot --at <every scene midpoint + every message settled moment> --no-end --describe false`, and you LOOKED at the frames: products clean and sharp, text readable, nothing covers a pendant, no emoji.
3. `<project>/BRIEF.md` contains:
   - the reference breakdown (what you borrowed)
   - the scene timeline (time · imagery · text · motion)
   - the designs used (slugs)
   - the claims check
   - as its LAST line, `READY` or `BLOCKED: <reason>`
4. Do not touch other folders except your own project.

Return a short report: concept, scene timeline table, designs used, check result, READY or BLOCKED.
